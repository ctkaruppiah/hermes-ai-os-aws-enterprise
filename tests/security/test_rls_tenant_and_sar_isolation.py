import uuid
import psycopg
import pytest

from tests.conftest import bind_tenant_context as set_tenant_context

def insert_outbox(cur):
    """Insert the tenant-alpha decision_outbox row a HITL case must reference."""
    request_id = str(uuid.uuid4())
    cur.execute(
        """
        INSERT INTO decision_outbox (
            tenant_id, request_id, idempotency_key, provisional_receipt_hash
        ) VALUES ('tenant-alpha', %s, %s, repeat('a', 64));
        """,
        (request_id, request_id),
    )
    return request_id


def test_cross_tenant_hitl_isolation_and_fail_closed(app_conn):
    case_id = str(uuid.uuid4())
    with app_conn.cursor() as cur:
        # Tenant A inserts a standard case
        set_tenant_context(cur, "tenant-alpha", is_sar_authorized=False)
        request_id = insert_outbox(cur)
        cur.execute(
            """
            INSERT INTO hitl_cases (
                tenant_id, case_id, request_id, task_token_encrypted,
                case_status, priority
            ) VALUES (%s, %s, %s, %s, 'PENDING_REVIEW', 'P2');
            """,
            ("tenant-alpha", case_id, request_id, b"enc-tok"),
        )

        # Tenant B sees 0 rows
        set_tenant_context(cur, "tenant-beta", is_sar_authorized=False)
        cur.execute("SELECT COUNT(*) FROM hitl_cases WHERE case_id = %s;", (case_id,))
        assert cur.fetchone()[0] == 0

        # Empty tenant context fails closed (0 rows)
        set_tenant_context(cur, "", is_sar_authorized=False)
        cur.execute("SELECT COUNT(*) FROM hitl_cases WHERE case_id = %s;", (case_id,))
        assert cur.fetchone()[0] == 0

def test_sar_restrictive_policy_blocks_non_bsa_and_direct_partition(app_conn):
    sar_case_id = str(uuid.uuid4())
    with app_conn.cursor() as cur:
        # BSA officer creates SAR-restricted case
        set_tenant_context(cur, "tenant-alpha", is_sar_authorized=True)
        request_id = insert_outbox(cur)
        cur.execute(
            """
            INSERT INTO hitl_cases (
                tenant_id, case_id, request_id, task_token_encrypted,
                case_status, priority, is_sar_restricted
            ) VALUES (%s, %s, %s, %s, 'PENDING_REVIEW', 'P1', TRUE);
            """,
            ("tenant-alpha", sar_case_id, request_id, b"sar-tok"),
        )

        # Standard investigator in same tenant sees 0 rows via parent AND default partition
        set_tenant_context(cur, "tenant-alpha", is_sar_authorized=False)
        cur.execute("SELECT COUNT(*) FROM hitl_cases WHERE case_id = %s;", (sar_case_id,))
        assert cur.fetchone()[0] == 0

        cur.execute("SELECT COUNT(*) FROM hitl_cases_default WHERE case_id = %s;", (sar_case_id,))
        assert cur.fetchone()[0] == 0

        # BSA officer sees the SAR case
        set_tenant_context(cur, "tenant-alpha", is_sar_authorized=True)
        cur.execute("SELECT COUNT(*) FROM hitl_cases WHERE case_id = %s;", (sar_case_id,))
        assert cur.fetchone()[0] == 1

def test_audit_tables_forbid_delete_by_hermes_app_role(app_conn):
    with app_conn.cursor() as cur:
        set_tenant_context(cur, "tenant-alpha", is_sar_authorized=False)
        with pytest.raises(psycopg.errors.InsufficientPrivilege):
            cur.execute("DELETE FROM hitl_cases;")

    app_conn.rollback()

    with app_conn.cursor() as cur:
        cur.execute("SET LOCAL ROLE hermes_app_role;")
        set_tenant_context(cur, "tenant-alpha", is_sar_authorized=False)
        with pytest.raises(psycopg.errors.InsufficientPrivilege):
            cur.execute("DELETE FROM decision_outbox;")

