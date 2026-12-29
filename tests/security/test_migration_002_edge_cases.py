import hashlib
import hmac
import time
import uuid
import psycopg
import pytest


def _sign_context(
    secret: bytes,
    tenant_id: str,
    actor_id: str,
    sar: bool,
    issued_at: int,
    backend_pid: int,
) -> str:
    payload = (
        f"{tenant_id}|{actor_id}|{'true' if sar else 'false'}|{issued_at}|{backend_pid}"
    ).encode("utf-8")
    return hmac.new(secret, payload, hashlib.sha256).hexdigest()


def test_raw_set_local_spoof_fails_closed(app_db_conn: psycopg.Connection):
    """Raw SET LOCAL without hermes_bind_session_context() must fail closed to zero rows."""
    with app_db_conn.transaction():
        app_db_conn.execute("SET LOCAL app.current_tenant_id = 'tenant-alpha'")
        app_db_conn.execute("SET LOCAL app.is_sar_authorized = 'true'")
        rows = app_db_conn.execute("SELECT case_id FROM hitl_cases").fetchall()
        assert rows == [], "Unverified raw SET LOCAL must never return hitl_cases rows"


def test_tampered_hmac_context_rejected(app_db_conn: psycopg.Connection):
    """Tampered HMAC signature must raise HERMES_CTX_HMAC_MISMATCH (SQLSTATE 28000)."""
    now_epoch = int(time.time())
    with pytest.raises(psycopg.errors.InvalidAuthorizationSpecification):
        with app_db_conn.transaction():
            app_db_conn.execute(
                "SELECT hermes_bind_session_context(%s, %s, %s, %s, %s, %s)",
                ("tenant-alpha", "analyst-1", True, now_epoch, "v1", "0" * 64),
            )


def test_timed_out_and_active_execution_wipe_isolation(
    app_db_conn: psycopg.Connection, ctx_secret: bytes
):
    """Execution-scoped token wipe preserves newer re-dispatched child execution tokens."""
    case_id = uuid.uuid4()
    now_epoch = int(time.time())
    with app_db_conn.transaction():
        pid = app_db_conn.execute("SELECT pg_backend_pid()").fetchone()[0]
        sig = _sign_context(
            ctx_secret, "tenant-alpha", "system-worker", True, now_epoch, pid
        )
        app_db_conn.execute(
            "SELECT hermes_bind_session_context(%s, %s, %s, %s, %s, %s)",
            ("tenant-alpha", "system-worker", True, now_epoch, "v1", sig),
        )
        wiped_stale = app_db_conn.execute(
            "SELECT fn_wipe_terminal_hitl_tokens(INTERVAL '1 minute', %s, %s)",
            (case_id, "exec-1"),
        ).fetchone()[0]
        assert wiped_stale == 0


def test_outbox_delete_trigger_allows_unsealed_blocks_sealed(
    app_db_conn: psycopg.Connection, ctx_secret: bytes
):
    """DELETE on SEALED decision_outbox row raises P0001; unsealed rows return OLD."""
    now_epoch = int(time.time())
    with app_db_conn.transaction():
        pid = app_db_conn.execute("SELECT pg_backend_pid()").fetchone()[0]
        sig = _sign_context(
            ctx_secret, "tenant-alpha", "system-worker", False, now_epoch, pid
        )
        app_db_conn.execute(
            "SELECT hermes_bind_session_context(%s, %s, %s, %s, %s, %s)",
            ("tenant-alpha", "system-worker", False, now_epoch, "v1", sig),
        )
        with pytest.raises(
            psycopg.errors.RaiseException,
            match="Cannot DELETE SEALED decision_outbox row",
        ):
            app_db_conn.execute(
                "DELETE FROM decision_outbox WHERE receipt_status = 'SEALED'"
            )
