import uuid
import psycopg
import pytest
from tests.conftest import (
    ADMIN_DSN,
    FRESH_DB_NAME,
    TEST_CTX_KEY_ID,
    _build_dsn,
    bind_tenant_context,
    sign_session_context,
)


def _insert_outbox(cur, tenant_id: str = "tenant-alpha", receipt_status: str = "PROVISIONAL"):
    request_id = str(uuid.uuid4())
    cur.execute(
        """
        INSERT INTO decision_outbox (
            tenant_id, request_id, idempotency_key, provisional_receipt_hash, receipt_status
        ) VALUES (%s, %s, %s, repeat('a', 64), %s);
        """,
        (tenant_id, request_id, request_id, receipt_status),
    )
    return request_id


def test_forged_true_ctx_verified_and_tampered_hmac_rejected(app_conn, app_dsn):
    """Test 1/7: Forging app.ctx_verified='true' via set_config fails closed; valid HMAC succeeds while tampered fails."""
    case_id = str(uuid.uuid4())
    request_id = None
    try:
        with app_conn.cursor() as cur:
            bind_tenant_context(cur, "tenant-alpha", is_sar_authorized=True)
            request_id = _insert_outbox(cur)
            cur.execute(
                """
                INSERT INTO hitl_cases (
                    tenant_id, case_id, request_id, task_token_encrypted,
                    case_status, priority, is_sar_restricted
                ) VALUES ('tenant-alpha', %s, %s, %s, 'PENDING_REVIEW', 'P1', TRUE);
                """,
                (case_id, request_id, b"sar-secret-token"),
            )
            cur.execute("SELECT COUNT(*) FROM hitl_cases WHERE case_id = %s;", (case_id,))
            assert cur.fetchone()[0] == 1

        app_conn.commit()

        with app_conn.cursor() as cur:
            cur.execute("SELECT set_config('app.ctx_verified', 'true', true);")
            cur.execute("SELECT set_config('app.current_tenant_id', 'tenant-alpha', true);")
            cur.execute("SELECT set_config('app.is_sar_authorized', 'true', true);")
            cur.execute("SELECT COUNT(*) FROM hitl_cases WHERE case_id = %s;", (case_id,))
            assert cur.fetchone()[0] == 0, "Forged app.ctx_verified='true' must fail closed to 0 rows"

            cur.execute("SELECT pg_backend_pid(), EXTRACT(EPOCH FROM clock_timestamp())::BIGINT;")
            pid, now_epoch = cur.fetchone()
            valid_sig = sign_session_context("tenant-alpha", "analyst-1", True, now_epoch, pid)
            cur.execute(
                "SELECT hermes_bind_session_context(%s, %s, %s, %s, %s, %s);",
                ("tenant-alpha", "analyst-1", True, now_epoch, TEST_CTX_KEY_ID, valid_sig),
            )
            cur.execute("SELECT COUNT(*) FROM hitl_cases WHERE case_id = %s;", (case_id,))
            assert cur.fetchone()[0] == 1

            with pytest.raises(psycopg.errors.InvalidAuthorizationSpecification):
                cur.execute(
                    "SELECT hermes_bind_session_context(%s, %s, %s, %s, %s, %s);",
                    ("tenant-alpha", "analyst-1", True, now_epoch, TEST_CTX_KEY_ID, "0" * 64),
                )
    finally:
        app_conn.rollback()
        if request_id:
            fresh_admin_dsn = _build_dsn(ADMIN_DSN, FRESH_DB_NAME)
            with psycopg.connect(fresh_admin_dsn, autocommit=True) as admin_conn:
                with admin_conn.cursor() as cur:
                    cur.execute("DELETE FROM hitl_cases WHERE case_id = %s;", (case_id,))
                    cur.execute("DELETE FROM decision_outbox WHERE request_id = %s;", (request_id,))


def test_timed_out_and_active_execution_wipe_isolation(app_conn):
    """Test 2/7: Targeted wipe isolates child execution tokens; global sweep wipes TIMED_OUT but spares active PENDING_REVIEW."""
    timed_out_case_id = str(uuid.uuid4())
    active_case_id = str(uuid.uuid4())
    with app_conn.cursor() as cur:
        bind_tenant_context(cur, "tenant-alpha", is_sar_authorized=True)
        req_timed_out = _insert_outbox(cur)
        req_active = _insert_outbox(cur)

        cur.execute(
            """
            INSERT INTO hitl_cases (
                tenant_id, case_id, request_id, task_token_encrypted,
                active_execution_id, case_status, priority, updated_at
            ) VALUES (
                'tenant-alpha', %s, %s, %s,
                'exec-child-2', 'TIMED_OUT', 'P1', NOW() - INTERVAL '2 minutes'
            );
            """,
            (timed_out_case_id, req_timed_out, b"active-child-token"),
        )

        cur.execute(
            """
            INSERT INTO hitl_cases (
                tenant_id, case_id, request_id, task_token_encrypted,
                active_execution_id, case_status, priority, updated_at
            ) VALUES (
                'tenant-alpha', %s, %s, %s,
                'exec-active-1', 'PENDING_REVIEW', 'P2', NOW() - INTERVAL '10 minutes'
            );
            """,
            (active_case_id, req_active, b"active-pending-token"),
        )

        cur.execute(
            "SELECT fn_wipe_terminal_hitl_tokens(INTERVAL '1 minute', %s, %s);",
            (timed_out_case_id, "exec-parent-1"),
        )
        assert cur.fetchone()[0] == 0
        cur.execute(
            "SELECT task_token_encrypted FROM hitl_cases WHERE case_id = %s;",
            (timed_out_case_id,),
        )
        assert bytes(cur.fetchone()[0]) == b"active-child-token"

        cur.execute("SELECT fn_wipe_terminal_hitl_tokens(INTERVAL '1 minute');")
        assert cur.fetchone()[0] >= 1

        cur.execute(
            "SELECT task_token_encrypted, token_wiped_at IS NOT NULL FROM hitl_cases WHERE case_id = %s;",
            (timed_out_case_id,),
        )
        tok_timed_out, wiped_timed_out = cur.fetchone()
        assert tok_timed_out is None
        assert wiped_timed_out is True

        cur.execute(
            "SELECT task_token_encrypted, token_wiped_at FROM hitl_cases WHERE case_id = %s;",
            (active_case_id,),
        )
        tok_active, wiped_active = cur.fetchone()
        assert bytes(tok_active) == b"active-pending-token"
        assert wiped_active is None

        child_case_id = str(uuid.uuid4())
        req_child = _insert_outbox(cur)
        cur.execute(
            """
            INSERT INTO hitl_cases (
                tenant_id, case_id, request_id, task_token_encrypted,
                active_execution_id, case_status, priority
            ) VALUES ('tenant-alpha', %s, %s, %s, 'exec-child-2', 'PENDING_REVIEW', 'P1');
            """,
            (child_case_id, req_child, b"child-2-token"),
        )
        cur.execute(
            "SELECT fn_wipe_terminal_hitl_tokens(INTERVAL '1 minute', %s, %s);",
            (child_case_id, "exec-child-2"),
        )
        assert cur.fetchone()[0] == 1
        cur.execute(
            "SELECT task_token_encrypted FROM hitl_cases WHERE case_id = %s;",
            (child_case_id,),
        )
        assert cur.fetchone()[0] is None


def test_outbox_delete_trigger_allows_unsealed_blocks_sealed(app_dsn):
    """Test 3/7: DELETE on PROVISIONAL row succeeds (RETURN OLD); DELETE on SEALED row raises P0001."""
    fresh_admin_dsn = _build_dsn(ADMIN_DSN, FRESH_DB_NAME)
    with psycopg.connect(fresh_admin_dsn, autocommit=False) as admin_conn:
        with admin_conn.cursor() as cur:
            prov_req_id = _insert_outbox(cur, receipt_status="PROVISIONAL")
            sealed_req_id = _insert_outbox(cur, receipt_status="SEALED")

            cur.execute("DELETE FROM decision_outbox WHERE request_id = %s;", (prov_req_id,))
            assert cur.rowcount == 1

            with pytest.raises(
                psycopg.errors.RaiseException,
                match="Cannot DELETE SEALED decision_outbox row",
            ):
                cur.execute("DELETE FROM decision_outbox WHERE request_id = %s;", (sealed_req_id,))
        admin_conn.rollback()


def test_session_restore_preserves_exact_tenant_and_non_sar_permissions(app_conn):
    """Test 4/7: After a wipe by a non-SAR caller, caller retains exact tenant/non-SAR permissions and never gains SAR or cross-tenant access."""
    sar_case_id = str(uuid.uuid4())
    non_sar_case_id = str(uuid.uuid4())
    other_tenant_case_id = str(uuid.uuid4())

    with app_conn.cursor() as cur:
        bind_tenant_context(cur, "tenant-alpha", is_sar_authorized=True)
        req_sar = _insert_outbox(cur, tenant_id="tenant-alpha")
        req_non_sar = _insert_outbox(cur, tenant_id="tenant-alpha")
        cur.execute(
            """
            INSERT INTO hitl_cases (
                tenant_id, case_id, request_id, task_token_encrypted,
                case_status, priority, is_sar_restricted
            ) VALUES ('tenant-alpha', %s, %s, %s, 'PENDING_REVIEW', 'P1', TRUE);
            """,
            (sar_case_id, req_sar, b"sar-tok"),
        )
        cur.execute(
            """
            INSERT INTO hitl_cases (
                tenant_id, case_id, request_id, task_token_encrypted,
                case_status, priority, is_sar_restricted
            ) VALUES ('tenant-alpha', %s, %s, %s, 'PENDING_REVIEW', 'P2', FALSE);
            """,
            (non_sar_case_id, req_non_sar, b"non-sar-tok"),
        )

        bind_tenant_context(cur, "tenant-beta", is_sar_authorized=False)
        req_beta = _insert_outbox(cur, tenant_id="tenant-beta")
        cur.execute(
            """
            INSERT INTO hitl_cases (
                tenant_id, case_id, request_id, task_token_encrypted,
                case_status, priority, is_sar_restricted
            ) VALUES ('tenant-beta', %s, %s, %s, 'PENDING_REVIEW', 'P2', FALSE);
            """,
            (other_tenant_case_id, req_beta, b"beta-tok"),
        )

        bind_tenant_context(cur, "tenant-alpha", is_sar_authorized=False)
        cur.execute("SELECT fn_wipe_terminal_hitl_tokens(INTERVAL '1 minute');")
        cur.fetchone()

        cur.execute("SELECT COUNT(*) FROM hitl_cases WHERE case_id = %s;", (non_sar_case_id,))
        assert cur.fetchone()[0] == 1

        cur.execute("SELECT COUNT(*) FROM hitl_cases WHERE case_id = %s;", (sar_case_id,))
        assert cur.fetchone()[0] == 0, "Non-SAR caller must never gain SAR visibility after wipe"

        cur.execute("SELECT COUNT(*) FROM hitl_cases WHERE case_id = %s;", (other_tenant_case_id,))
        assert cur.fetchone()[0] == 0, "Caller must never gain cross-tenant visibility after wipe"


def test_targeted_wipe_does_not_leave_sar_proof(app_conn):
    """Test 5/7: Targeted wipe early-return must never leave a SAR proof behind for a non-SAR caller."""
    case_id = str(uuid.uuid4())
    with app_conn.cursor() as cur:
        bind_tenant_context(cur, "tenant-alpha", is_sar_authorized=True)
        request_id = _insert_outbox(cur)
        cur.execute(
            """
            INSERT INTO hitl_cases (
                tenant_id, case_id, request_id, task_token_encrypted,
                case_status, priority, is_sar_restricted
            ) VALUES ('tenant-alpha', %s, %s, %s, 'PENDING_REVIEW', 'P1', TRUE);
            """,
            (case_id, request_id, b"sar-token"),
        )
        bind_tenant_context(cur, "tenant-alpha", is_sar_authorized=False)
        cur.execute(
            "SELECT fn_wipe_terminal_hitl_tokens(INTERVAL '1 minute', %s, %s);",
            (case_id, "exec-none"),
        )
        cur.execute("SELECT set_config('app.is_sar_authorized', 'true', true);")
        cur.execute("SELECT COUNT(*) FROM hitl_cases WHERE case_id = %s;", (case_id,))
        assert cur.fetchone()[0] == 0


def test_wipe_rejects_unverified_spoofed_tenant_id(app_conn):
    """Test 6/7: Spoofing app.current_tenant_id via set_config before calling fn_wipe_terminal_hitl_tokens raises 28000."""
    with app_conn.cursor() as cur:
        bind_tenant_context(cur, "tenant-alpha", is_sar_authorized=False)
        cur.execute("SELECT set_config('app.current_tenant_id', 'tenant-beta', true);")
        with pytest.raises(psycopg.errors.InvalidAuthorizationSpecification):
            cur.execute("SELECT fn_wipe_terminal_hitl_tokens(INTERVAL '1 minute');")


def test_forged_actor_id_invalidates_proof(app_conn):
    """Test 7/7: Binding as analyst-1 and spoofing app.current_actor_id='analyst-2' via set_config invalidates proof."""
    case_id = str(uuid.uuid4())
    with app_conn.cursor() as cur:
        bind_tenant_context(cur, "tenant-alpha", is_sar_authorized=False, actor_id="analyst-1")
        request_id = _insert_outbox(cur)
        cur.execute(
            """
            INSERT INTO hitl_cases (
                tenant_id, case_id, request_id, task_token_encrypted,
                case_status, priority
            ) VALUES ('tenant-alpha', %s, %s, %s, 'PENDING_REVIEW', 'P2');
            """,
            (case_id, request_id, b"tok-1"),
        )
        cur.execute("SELECT COUNT(*) FROM hitl_cases WHERE case_id = %s;", (case_id,))
        assert cur.fetchone()[0] == 1

        cur.execute("SELECT set_config('app.current_actor_id', 'analyst-2', true);")
        cur.execute("SELECT COUNT(*) FROM hitl_cases WHERE case_id = %s;", (case_id,))
        assert cur.fetchone()[0] == 0

def test_all_tenant_tables_reject_unverified_set_local(app_conn):
    """Test 8/8: Forging app.current_tenant_id via set_config fails closed across decision_outbox, pii_token_vault, and checkpoints."""
    with app_conn.cursor() as cur:
        bind_tenant_context(cur, "tenant-alpha", is_sar_authorized=False)
        req_id = _insert_outbox(cur, tenant_id="tenant-alpha")
        tok_id = str(uuid.uuid4())
        cur.execute(
            """
            INSERT INTO pii_token_vault (
                token_id, tenant_id, subject_id, wrapped_subject_dek, ciphertext_payload, expires_at
            ) VALUES (%s, 'tenant-alpha', 'subj-1', %s, %s, NOW() + INTERVAL '1 day');
            """,
            (tok_id, b"dek", b"cipher"),
        )
        cur.execute(
            """
            INSERT INTO checkpoints (
                tenant_id, thread_id, checkpoint_ns, checkpoint_id, checkpoint
            ) VALUES ('tenant-alpha', 'thread-1', '', 'cp-1', '{"ok": true}'::jsonb);
            """
        )
        cur.execute("SELECT COUNT(*) FROM decision_outbox WHERE request_id = %s;", (req_id,))
        assert cur.fetchone()[0] == 1
        cur.execute("SELECT COUNT(*) FROM pii_token_vault WHERE token_id = %s;", (tok_id,))
        assert cur.fetchone()[0] == 1
        cur.execute("SELECT COUNT(*) FROM checkpoints WHERE thread_id = 'thread-1';")
        assert cur.fetchone()[0] == 1

    app_conn.commit()
    try:
        with app_conn.cursor() as cur:
            # Spoof tenant-alpha via raw set_config without hermes_bind_session_context()
            cur.execute("SELECT set_config('app.current_tenant_id', 'tenant-alpha', true);")
            cur.execute("SELECT set_config('app.ctx_verified', 'true', true);")

            cur.execute("SELECT COUNT(*) FROM decision_outbox WHERE request_id = %s;", (req_id,))
            assert cur.fetchone()[0] == 0

            cur.execute("SELECT COUNT(*) FROM pii_token_vault WHERE token_id = %s;", (tok_id,))
            assert cur.fetchone()[0] == 0

            cur.execute("SELECT COUNT(*) FROM checkpoints WHERE thread_id = 'thread-1';")
            assert cur.fetchone()[0] == 0
    finally:
        app_conn.rollback()
        from tests.conftest import ADMIN_DSN, FRESH_DB_NAME, _build_dsn
        with psycopg.connect(_build_dsn(ADMIN_DSN, FRESH_DB_NAME), autocommit=True) as admin_conn:
            with admin_conn.cursor() as cur:
                cur.execute("DELETE FROM checkpoints WHERE thread_id = 'thread-1';")
                cur.execute("DELETE FROM pii_token_vault WHERE token_id = %s;", (tok_id,))
                cur.execute("DELETE FROM decision_outbox WHERE request_id = %s;", (req_id,))

def test_every_tenant_table_has_signed_policy(app_conn):
    """Test 9/9: Catalog invariant — every public table or partition with tenant_id must enforce a RESTRICTIVE hermes_verify_rls_context policy."""
    with app_conn.cursor() as cur:
        cur.execute(
            """
            SELECT c.relname
              FROM pg_class c
              JOIN pg_namespace n ON n.oid = c.relnamespace
              JOIN pg_attribute a ON a.attrelid = c.oid AND a.attname = 'tenant_id'
             WHERE n.nspname = 'public' AND c.relkind IN ('r', 'p') AND NOT a.attisdropped
               AND NOT EXISTS (
                   SELECT 1 FROM pg_policies p
                    WHERE p.schemaname = n.nspname AND p.tablename = c.relname
                      AND p.permissive = 'RESTRICTIVE' AND p.cmd = 'ALL'
                      AND p.qual LIKE '%%hermes_verify_rls_context%%'
                      AND p.with_check LIKE '%%hermes_verify_rls_context%%'
               );
            """
        )
        assert cur.fetchall() == [], "Every tenant-scoped table/partition must have a RESTRICTIVE signed context policy"
