import hashlib
import hmac
import os
import time
from pathlib import Path
from urllib.parse import urlparse, urlunparse
import psycopg
import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
MIGRATION_01 = REPO_ROOT / "migrations" / "001_baseline_schema.sql"
MIGRATION_002 = REPO_ROOT / "migrations" / "002_cr1_extensions.sql"
MIGRATION_003 = REPO_ROOT / "migrations" / "003_signed_tenant_context.sql"

ADMIN_DSN = os.getenv(
    "HERMES_TEST_ADMIN_DSN",
    "postgresql://postgres:postgres@127.0.0.1:5432/postgres",
)
FRESH_DB_NAME = "hermes_test_fresh"
TEST_RUNNER_USER = "hermes_test_runner"
TEST_RUNNER_PASS = "hermes_test_pass_local"
TEST_CTX_KEY_ID = "v1"
TEST_CTX_HMAC_SECRET = b"hermes-week0-local-test-hmac-secret-key-2026"


def _build_dsn(base_dsn: str, dbname: str, user: str = None, password: str = None) -> str:
    parsed = urlparse(base_dsn)
    netloc_user = user or parsed.username
    netloc_pass = password or parsed.password
    host = parsed.hostname or "127.0.0.1"
    port = parsed.port or 5432
    netloc = f"{netloc_user}:{netloc_pass}@{host}:{port}"
    return urlunparse((parsed.scheme, netloc, f"/{dbname}", "", "", ""))


def sign_session_context(
    tenant_id: str,
    actor_id: str,
    is_sar_authorized: bool,
    issued_at_epoch: int,
    backend_pid: int,
    secret: bytes = TEST_CTX_HMAC_SECRET,
) -> str:
    payload = (
        f"{tenant_id}|{actor_id}|{'true' if is_sar_authorized else 'false'}|"
        f"{issued_at_epoch}|{backend_pid}"
    ).encode("utf-8")
    return hmac.new(secret, payload, hashlib.sha256).hexdigest()


def bind_tenant_context(
    cur,
    tenant_id: str,
    is_sar_authorized: bool = False,
    actor_id: str = "test-actor",
):
    """Binds tenant & SAR context via SECURITY DEFINER hermes_bind_session_context()."""
    if not tenant_id:
        cur.execute("SELECT set_config('app.current_tenant_id', '', true);")
        cur.execute("SELECT set_config('app.is_sar_authorized', 'false', true);")
        cur.execute("SELECT set_config('app.ctx_verified', 'false', true);")
        return

    cur.execute("SELECT pg_backend_pid(), EXTRACT(EPOCH FROM clock_timestamp())::BIGINT;")
    backend_pid, issued_at = cur.fetchone()
    sig = sign_session_context(
        tenant_id=tenant_id,
        actor_id=actor_id,
        is_sar_authorized=is_sar_authorized,
        issued_at_epoch=issued_at,
        backend_pid=backend_pid,
    )
    cur.execute(
        "SELECT hermes_bind_session_context(%s, %s, %s, %s, %s, %s);",
        (tenant_id, actor_id, is_sar_authorized, issued_at, TEST_CTX_KEY_ID, sig),
    )


@pytest.fixture(scope="session")
def app_dsn():
    """
    1. Drops and recreates a brand-new empty PostgreSQL 16 database (`hermes_test_fresh`).
    2. Applies Migration 001 then Migration 002 on the empty database.
    3. Seeds test HMAC context-signing key `v1` and verifies pgvector + non-superuser role.
    """
    admin_root_dsn = _build_dsn(ADMIN_DSN, "postgres")
    fresh_admin_dsn = _build_dsn(ADMIN_DSN, FRESH_DB_NAME)

    with psycopg.connect(admin_root_dsn, autocommit=True) as conn:
        with conn.cursor() as cur:
            cur.execute(
                f"""
                SELECT pg_terminate_backend(pid)
                FROM pg_stat_activity
                WHERE datname = '{FRESH_DB_NAME}' AND pid <> pg_backend_pid();
                """
            )
            cur.execute(f"DROP DATABASE IF EXISTS {FRESH_DB_NAME};")
            cur.execute(f"CREATE DATABASE {FRESH_DB_NAME};")
            cur.execute(
                f"""
                DO $$
                BEGIN
                    IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = '{TEST_RUNNER_USER}') THEN
                        CREATE ROLE {TEST_RUNNER_USER} LOGIN PASSWORD '{TEST_RUNNER_PASS}'
                            NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS;
                    ELSE
                        ALTER ROLE {TEST_RUNNER_USER} WITH LOGIN PASSWORD '{TEST_RUNNER_PASS}'
                            NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS;
                    END IF;
                END
                $$;
                """
            )

    with psycopg.connect(fresh_admin_dsn, autocommit=True) as conn:
        with conn.cursor() as cur:
            cur.execute(
                "SELECT COUNT(*) FROM information_schema.tables WHERE table_schema = 'public';"
            )
            pre_migration_tables = cur.fetchone()[0]
            assert pre_migration_tables == 0, f"Expected empty DB, found {pre_migration_tables} tables"

            cur.execute(MIGRATION_01.read_text(encoding="utf-8"))
            cur.execute(MIGRATION_002.read_text(encoding="utf-8"))
            cur.execute(MIGRATION_003.read_text(encoding="utf-8"))

            # Seed active test HMAC key for hermes_bind_session_context()
            cur.execute(
                """
                INSERT INTO hermes_internal_ctx_keys (key_id, hmac_secret, is_active)
                VALUES (%s, %s, TRUE)
                ON CONFLICT (key_id) DO UPDATE SET hmac_secret = EXCLUDED.hmac_secret, is_active = TRUE;
                """,
                (TEST_CTX_KEY_ID, TEST_CTX_HMAC_SECRET),
            )

            cur.execute("SELECT version();")
            pg_ver = cur.fetchone()[0].split(",")[0]

            cur.execute("SELECT extversion FROM pg_extension WHERE extname = 'vector';")
            vec_ver = cur.fetchone()[0]
            major, minor = (int(x) for x in vec_ver.split(".")[:2])
            assert (major, minor) >= (0, 7), f"Expected pgvector >= 0.7.0, got {vec_ver}"

            cur.execute(f"GRANT CONNECT ON DATABASE {FRESH_DB_NAME} TO {TEST_RUNNER_USER};")
            cur.execute(f"GRANT hermes_app_role TO {TEST_RUNNER_USER};")

    direct_dsn = _build_dsn(ADMIN_DSN, FRESH_DB_NAME, user=TEST_RUNNER_USER, password=TEST_RUNNER_PASS)

    with psycopg.connect(direct_dsn, autocommit=True) as verify_conn:
        with verify_conn.cursor() as cur:
            cur.execute(
                "SELECT current_user, rolsuper, rolbypassrls FROM pg_roles WHERE rolname = current_user;"
            )
            curr_user, rol_super, rol_bypass = cur.fetchone()
            assert curr_user == TEST_RUNNER_USER
            assert rol_super is False
            assert rol_bypass is False
            print(
                f"\n[CI EVIDENCE] Fresh DB='{FRESH_DB_NAME}' (pre-migration tables={pre_migration_tables}) | "
                f"{pg_ver} | pgvector={vec_ver} | "
                f"current_user='{curr_user}', rolsuper={rol_super}, rolbypassrls={rol_bypass} (inherits hermes_app_role)"
            )

    return direct_dsn


@pytest.fixture()
def app_conn(app_dsn):
    """Connects directly as non-superuser `hermes_test_runner` (inherits `hermes_app_role`)."""
    with psycopg.connect(app_dsn, autocommit=False) as conn:
        yield conn
        conn.rollback()
