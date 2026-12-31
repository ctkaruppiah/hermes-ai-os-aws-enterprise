import uuid
import psycopg
import pytest


from tests.conftest import bind_tenant_context as set_tenant_context


def insert_outbox(cur, receipt_status="PROVISIONAL", profile=None):
    """Insert a decision_outbox row for tenant-alpha and return its request_id."""
    request_id = str(uuid.uuid4())
    cur.execute(
        """
        INSERT INTO decision_outbox (
            tenant_id, request_id, idempotency_key, provisional_receipt_hash,
            receipt_status, workload_profile, calibrated_risk_score
        ) VALUES ('tenant-alpha', %s, %s, repeat('a', 64), %s, %s, 0.91);
        """,
        (request_id, request_id, receipt_status, profile),
    )
    return request_id


def test_dual_control_blocks_self_approval_and_single_maker_completion(app_conn):
    case_id = str(uuid.uuid4())
    with app_conn.cursor() as cur:
        set_tenant_context(cur, "tenant-alpha")
        request_id = insert_outbox(cur)
        cur.execute(
            """
            INSERT INTO hitl_cases (
                tenant_id, case_id, request_id, task_token_encrypted,
                case_status, priority, requires_dual_control, maker_id
            ) VALUES (%s, %s, %s, %s, 'PENDING_CHECKER', 'P1', TRUE, 'analyst-1');
            """,
            ("tenant-alpha", case_id, request_id, b"dc-tok"),
        )

        # Self-approval (checker_id == maker_id) must fail chk_maker_checker
        with pytest.raises(psycopg.errors.CheckViolation):
            cur.execute(
                """
                UPDATE hitl_cases
                SET checker_id = 'analyst-1', case_status = 'DISPOSITIONED'
                WHERE case_id = %s;
                """,
                (case_id,),
            )
    app_conn.rollback()

    # Re-insert and verify DISPOSITIONED without checker_id fails chk_dual_control_completion
    with app_conn.cursor() as cur:
        set_tenant_context(cur, "tenant-alpha")
        request_id = insert_outbox(cur)
        cur.execute(
            """
            INSERT INTO hitl_cases (
                tenant_id, case_id, request_id, task_token_encrypted,
                case_status, priority, requires_dual_control, maker_id
            ) VALUES (%s, %s, %s, %s, 'PENDING_CHECKER', 'P1', TRUE, 'analyst-1');
            """,
            ("tenant-alpha", case_id, request_id, b"dc-tok"),
        )
        with pytest.raises(psycopg.errors.CheckViolation):
            cur.execute(
                """
                UPDATE hitl_cases
                SET case_status = 'DISPOSITIONED'
                WHERE case_id = %s;
                """,
                (case_id,),
            )


def test_legal_hold_blocks_pii_vault_deletion(app_conn):
    token_id = str(uuid.uuid4())
    with app_conn.cursor() as cur:
        set_tenant_context(cur, "tenant-alpha")
        cur.execute(
            """
            INSERT INTO pii_token_vault (
                tenant_id, token_id, subject_id, wrapped_subject_dek,
                ciphertext_payload, expires_at, legal_hold
            ) VALUES (
                'tenant-alpha', %s, 'subj-999', %s,
                %s, NOW() + INTERVAL '30 days', TRUE
            );
            """,
            (token_id, b"wrapped-dek", b"encrypted-pii"),
        )

        with pytest.raises(psycopg.errors.RaiseException, match="legal_hold"):
            cur.execute("DELETE FROM pii_token_vault WHERE token_id = %s;", (token_id,))


def test_fn_wipe_terminal_hitl_tokens_wipes_sar_after_grace_window(app_conn):
    sar_case_id = str(uuid.uuid4())
    with app_conn.cursor() as cur:
        # Create terminal SAR case older than 1-minute proposed grace window
        set_tenant_context(cur, "tenant-alpha", is_sar_authorized=True)
        request_id = insert_outbox(cur)
        cur.execute(
            """
            INSERT INTO hitl_cases (
                tenant_id, case_id, request_id, task_token_encrypted,
                case_status, priority, is_sar_restricted, updated_at
            ) VALUES (
                'tenant-alpha', %s, %s,
                %s, 'DISPOSITIONED', 'P1', TRUE, NOW() - INTERVAL '2 minutes'
            );
            """,
            (sar_case_id, request_id, b"secret-task-token"),
        )

        # Sweeper runs WITHOUT SAR read privilege (is_sar_authorized = false)
        set_tenant_context(cur, "tenant-alpha", is_sar_authorized=False)
        cur.execute("SELECT fn_wipe_terminal_hitl_tokens(INTERVAL '1 minute');")
        wiped_count = cur.fetchone()[0]
        assert wiped_count >= 1

        # Verify via BSA context that token is wiped and timestamp recorded
        set_tenant_context(cur, "tenant-alpha", is_sar_authorized=True)
        cur.execute(
            """
            SELECT task_token_encrypted, token_wiped_at
            FROM hitl_cases WHERE case_id = %s;
            """,
            (sar_case_id,),
        )
        token_val, wiped_at = cur.fetchone()
        assert token_val is None
        assert wiped_at is not None
def test_duplicate_escalation_seq_rejected(app_conn):
    parent_id = str(uuid.uuid4())
    case_1 = str(uuid.uuid4())
    case_2 = str(uuid.uuid4())
    with app_conn.cursor() as cur:
        set_tenant_context(cur, "tenant-alpha")
        request_id = insert_outbox(cur)
        cur.execute(
            """
            INSERT INTO hitl_cases (
                tenant_id, case_id, parent_case_id, escalation_seq,
                request_id, task_token_encrypted, case_status, priority
            ) VALUES (
                'tenant-alpha', %s, %s, 2,
                %s, %s, 'ESCALATED_SLA', 'P1'
            );
            """,
            (case_1, parent_id, request_id, b"esc-tok-1"),
        )
        with pytest.raises(psycopg.errors.UniqueViolation):
            cur.execute(
                """
                INSERT INTO hitl_cases (
                    tenant_id, case_id, parent_case_id, escalation_seq,
                    request_id, task_token_encrypted, case_status, priority
                ) VALUES (
                    'tenant-alpha', %s, %s, 2,
                    %s, %s, 'ESCALATED_SLA', 'P1'
                );
                """,
                (case_2, parent_id, request_id, b"esc-tok-2"),
            )


def test_legal_hold_release_blocked(app_conn):
    token_id = str(uuid.uuid4())
    with app_conn.cursor() as cur:
        set_tenant_context(cur, "tenant-alpha")
        cur.execute(
            """
            INSERT INTO pii_token_vault (
                tenant_id, token_id, subject_id, wrapped_subject_dek,
                ciphertext_payload, expires_at, legal_hold
            ) VALUES (
                'tenant-alpha', %s, 'subj-hold-rel', %s,
                %s, NOW() + INTERVAL '30 days', TRUE
            );
            """,
            (token_id, b"wrapped-dek", b"encrypted-pii"),
        )
        with pytest.raises(psycopg.errors.RaiseException, match="legal_hold"):
            cur.execute(
                "UPDATE pii_token_vault SET legal_hold = FALSE WHERE token_id = %s;",
                (token_id,),
            )


def test_sealed_outbox_receipt_immutable(app_conn):
    with app_conn.cursor() as cur:
        set_tenant_context(cur, "tenant-alpha")
        request_id = insert_outbox(cur, "SEALED", "PROFILE_B")
        with pytest.raises(psycopg.errors.RaiseException, match="SEALED"):
            cur.execute(
                "UPDATE decision_outbox SET disposition = 'RELEASE' WHERE request_id = %s;",
                (request_id,),
            )


def test_callback_https_and_outbox_enum_constraints(app_conn):
    with app_conn.cursor() as cur:
        set_tenant_context(cur, "tenant-alpha")

        # Reject non-https:// callback URL
        with pytest.raises(psycopg.errors.CheckViolation):
            cur.execute(
                """
                INSERT INTO tenant_callbacks (
                    tenant_id, endpoint_url, mtls_client_cert_id, kms_signing_key_arn
                ) VALUES (
                    'tenant-alpha', 'http://example.com',
                    'cert-1', 'arn:aws:kms:us-east-1:123:key/hmac'
                );
                """
            )
    app_conn.rollback()

    with app_conn.cursor() as cur:
        set_tenant_context(cur, "tenant-alpha")
        # Reject invalid workload_profile enum
        with pytest.raises(psycopg.errors.CheckViolation):
            insert_outbox(cur, "PROVISIONAL", "INVALID_PROFILE")
    app_conn.rollback()

    with app_conn.cursor() as cur:
        set_tenant_context(cur, "tenant-alpha")
        # Reject invalid receipt_status enum
        with pytest.raises(psycopg.errors.CheckViolation):
            insert_outbox(cur, "INVALID_STATUS", "PROFILE_A")


@pytest.mark.parametrize(
    "assignment",
    [
        "calibrated_risk_score = 0.01",
        "faithfulness_score = 1",
        "governance_versions = '{\"x\": 1}'",
        "published_at = NOW()",
        "idempotency_key = 'changed'",
        "receipt_status = 'PROVISIONAL'",
    ],
)
def test_sealed_row_rejects_any_column_change(app_conn, assignment):
    with app_conn.cursor() as cur:
        set_tenant_context(cur, "tenant-alpha")
        request_id = insert_outbox(cur, "SEALED")
        with pytest.raises(psycopg.errors.RaiseException, match="SEALED"):
            cur.execute(
                f"UPDATE decision_outbox SET {assignment} WHERE request_id = %s;",
                (request_id,),
            )


@pytest.mark.parametrize("min_age", ["0 seconds", "-1 day", None, "1 minute"])
def test_wipe_grace_window_cannot_be_bypassed(app_conn, min_age):
    case_id = str(uuid.uuid4())
    with app_conn.cursor() as cur:
        set_tenant_context(cur, "tenant-alpha")
        request_id = insert_outbox(cur)
        cur.execute(
            """
            INSERT INTO hitl_cases (
                tenant_id, case_id, request_id, task_token_encrypted, updated_at
            ) VALUES ('tenant-alpha', %s, %s, %s, NOW() - INTERVAL '1 hour');
            """,
            (case_id, request_id, b"token"),
        )
        # Disposition without setting updated_at: the grace window must start now
        cur.execute(
            "UPDATE hitl_cases SET case_status = 'DISPOSITIONED' WHERE case_id = %s;",
            (case_id,),
        )
        cur.execute("SELECT fn_wipe_terminal_hitl_tokens(%s::interval);", (min_age,))
        cur.execute(
            "SELECT task_token_encrypted IS NOT NULL FROM hitl_cases WHERE case_id = %s;",
            (case_id,),
        )
        assert cur.fetchone()[0] is True
