import uuid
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


def test_atomic_claim_and_release_lifecycle(app_conn):
    case_id = str(uuid.uuid4())
    with app_conn.cursor() as cur:
        set_tenant_context(cur, "tenant-alpha")
        request_id = insert_outbox(cur)
        cur.execute(
            """
            INSERT INTO hitl_cases (
                tenant_id, case_id, request_id, task_token_encrypted,
                case_status, priority, row_version
            ) VALUES (
                'tenant-alpha', %s, %s,
                %s, 'PENDING_REVIEW', 'P2', 1
            );
            """,
            (case_id, request_id, b"tok-1"),
        )

        # Investigator 1 acquires atomic claim
        cur.execute(
            """
            UPDATE hitl_cases
            SET claimed_by = 'inv-1',
                claim_expires_at = NOW() + INTERVAL '30 minutes',
                case_status = 'IN_REVIEW',
                row_version = row_version + 1
            WHERE case_id = %s
              AND row_version = 1
              AND (claimed_by IS NULL OR claim_expires_at < NOW());
            """,
            (case_id,),
        )
        assert cur.rowcount == 1

        # Investigator 2 contention fails (0 rows updated -> HTTP 409 Conflict)
        cur.execute(
            """
            UPDATE hitl_cases
            SET claimed_by = 'inv-2',
                claim_expires_at = NOW() + INTERVAL '30 minutes',
                row_version = row_version + 1
            WHERE case_id = %s
              AND row_version = 1
              AND (claimed_by IS NULL OR claim_expires_at < NOW());
            """,
            (case_id,),
        )
        assert cur.rowcount == 0

        # Explicit release returns IN_REVIEW -> PENDING_REVIEW
        cur.execute(
            """
            UPDATE hitl_cases
            SET claimed_by = NULL,
                claim_expires_at = NULL,
                case_status = CASE WHEN case_status = 'IN_REVIEW' THEN 'PENDING_REVIEW' ELSE case_status END,
                row_version = row_version + 1
            WHERE case_id = %s AND claimed_by = 'inv-1';
            """,
            (case_id,),
        )
        assert cur.rowcount == 1


def test_dual_control_maker_checker_and_return_to_maker_flow(app_conn):
    case_id = str(uuid.uuid4())
    with app_conn.cursor() as cur:
        set_tenant_context(cur, "tenant-alpha")
        request_id = insert_outbox(cur)
        cur.execute(
            """
            INSERT INTO hitl_cases (
                tenant_id, case_id, request_id, task_token_encrypted,
                case_status, priority, requires_dual_control, claimed_by,
                claim_expires_at, row_version
            ) VALUES (
                'tenant-alpha', %s, %s,
                %s, 'IN_REVIEW', 'P1', TRUE, 'maker-1',
                NOW() + INTERVAL '30 minutes', 2
            );
            """,
            (case_id, request_id, b"tok-2"),
        )

        # Maker submit -> PENDING_CHECKER (HTTP 202), clears Maker claim
        cur.execute(
            """
            UPDATE hitl_cases
            SET maker_id = 'maker-1',
                claimed_by = NULL,
                claim_expires_at = NULL,
                case_status = 'PENDING_CHECKER',
                row_version = row_version + 1
            WHERE case_id = %s AND claimed_by = 'maker-1' AND row_version = 2;
            """,
            (case_id,),
        )
        assert cur.rowcount == 1

        # Checker RETURN_TO_MAKER resets checker_id = NULL and returns to PENDING_REVIEW
        cur.execute(
            """
            UPDATE hitl_cases
            SET checker_id = NULL,
                claimed_by = NULL,
                claim_expires_at = NULL,
                case_status = 'PENDING_REVIEW',
                review_notes_tokenized = 'Need source-of-funds doc [TOKEN_88]',
                row_version = row_version + 1
            WHERE case_id = %s AND case_status = 'PENDING_CHECKER';
            """,
            (case_id,),
        )
        assert cur.rowcount == 1
