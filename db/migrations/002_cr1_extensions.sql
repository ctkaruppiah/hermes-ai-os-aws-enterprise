-- =============================================================================
-- Hermes AI OS — Migration 002: CR-1 Extensions, Hardened Tenant/SAR Context Gate,
-- Complete HITL Token Wipe & Sealed Outbox Guard (GAP-02, GAP-03, GAP-04)
-- =============================================================================
BEGIN;

-- -----------------------------------------------------------------------------
-- 1. Idempotent Hardening of Non-Login Security Owner Roles (GAP-02 & GAP-04)
-- -----------------------------------------------------------------------------
DO $$
BEGIN
  IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'hermes_token_wipe_owner') THEN
    CREATE ROLE hermes_token_wipe_owner NOLOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS;
  ELSE
    ALTER ROLE hermes_token_wipe_owner WITH NOLOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS;
  END IF;

  IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'hermes_ctx_binder_owner') THEN
    CREATE ROLE hermes_ctx_binder_owner NOLOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS;
  ELSE
    ALTER ROLE hermes_ctx_binder_owner WITH NOLOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS;
  END IF;
END
$$;

-- Internal table storing active session-binding HMAC key reference (populated by Secrets Manager rotation Lambda)
CREATE TABLE IF NOT EXISTS hermes_internal_ctx_keys (
  key_id          TEXT PRIMARY KEY,
  hmac_secret     BYTEA NOT NULL,
  is_active       BOOLEAN NOT NULL DEFAULT TRUE,
  created_at      TIMESTAMPTZ NOT NULL DEFAULT now()
);

REVOKE ALL ON TABLE hermes_internal_ctx_keys FROM PUBLIC;
REVOKE ALL ON TABLE hermes_internal_ctx_keys FROM hermes_app_role;
GRANT SELECT ON TABLE hermes_internal_ctx_keys TO hermes_ctx_binder_owner;

-- -----------------------------------------------------------------------------
-- 2. Cryptographically Verified Session Context Binder (GAP-02)
--    Replaces raw SET LOCAL app.current_tenant_id / app.is_sar_authorized
-- -----------------------------------------------------------------------------
CREATE EXTENSION IF NOT EXISTS pgcrypto;

CREATE OR REPLACE FUNCTION hermes_bind_session_context(
  p_tenant_id         TEXT,
  p_actor_id          TEXT,
  p_sar_authorized    BOOLEAN,
  p_issued_at_epoch   BIGINT,
  p_key_id            TEXT,
  p_hmac_hex          TEXT
)
RETURNS VOID
LANGUAGE plpgsql
SECURITY DEFINER
SET search_path = pg_catalog, public
AS $$
DECLARE
  v_secret        BYTEA;
  v_now_epoch     BIGINT := EXTRACT(EPOCH FROM clock_timestamp())::BIGINT;
  v_payload       TEXT;
  v_expected_hex  TEXT;
BEGIN
  IF p_tenant_id IS NULL OR length(trim(p_tenant_id)) = 0 THEN
    RAISE EXCEPTION 'HERMES_CTX_INVALID_TENANT: tenant_id required' USING ERRCODE = '28000';
  END IF;

  -- Reject stale or clock-skewed context tokens (> 60s window)
  IF abs(v_now_epoch - p_issued_at_epoch) > 60 THEN
    RAISE EXCEPTION 'HERMES_CTX_EXPIRED: context timestamp outside 60s window' USING ERRCODE = '28000';
  END IF;

  SELECT hmac_secret INTO v_secret
    FROM hermes_internal_ctx_keys
   WHERE key_id = p_key_id AND is_active = TRUE;

  IF v_secret IS NULL THEN
    RAISE EXCEPTION 'HERMES_CTX_UNKNOWN_KEY: inactive or unknown key_id %', p_key_id USING ERRCODE = '28000';
  END IF;

  v_payload := concat_ws('|',
    p_tenant_id,
    coalesce(p_actor_id, ''),
    CASE WHEN p_sar_authorized THEN 'true' ELSE 'false' END,
    p_issued_at_epoch::TEXT,
    pg_backend_pid()::TEXT
  );

  v_expected_hex := encode(hmac(convert_to(v_payload, 'UTF8'), v_secret, 'sha256'), 'hex');

  IF v_expected_hex <> lower(p_hmac_hex) THEN
    RAISE EXCEPTION 'HERMES_CTX_HMAC_MISMATCH: spoofed or tampered session context rejected' USING ERRCODE = '28000';
  END IF;

  -- Bind transaction-local GUCs only after cryptographic verification succeeds
  PERFORM set_config('app.current_tenant_id', p_tenant_id, TRUE);
  PERFORM set_config('app.current_actor_id', coalesce(p_actor_id, ''), TRUE);
  PERFORM set_config('app.is_sar_authorized', CASE WHEN p_sar_authorized THEN 'true' ELSE 'false' END, TRUE);
  PERFORM set_config('app.ctx_verified', 'true', TRUE);
END;
$$;

ALTER FUNCTION hermes_bind_session_context(TEXT, TEXT, BOOLEAN, BIGINT, TEXT, TEXT)
  OWNER TO hermes_ctx_binder_owner;
REVOKE ALL ON FUNCTION hermes_bind_session_context(TEXT, TEXT, BOOLEAN, BIGINT, TEXT, TEXT) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION hermes_bind_session_context(TEXT, TEXT, BOOLEAN, BIGINT, TEXT, TEXT) TO hermes_app_role;

-- Harden RLS policies to require verified context flag (app.ctx_verified = 'true')
ALTER TABLE hitl_cases ENABLE ROW LEVEL SECURITY;
ALTER TABLE hitl_cases FORCE ROW LEVEL SECURITY;

DROP POLICY IF EXISTS hitl_cases_tenant_sar_isolation ON hitl_cases;
CREATE POLICY hitl_cases_tenant_sar_isolation ON hitl_cases
  USING (
    current_setting('app.ctx_verified', TRUE) = 'true'
    AND tenant_id = current_setting('app.current_tenant_id', TRUE)
    AND (
      is_sar_restricted = FALSE
      OR current_setting('app.is_sar_authorized', TRUE) = 'true'
    )
  )
  WITH CHECK (
    current_setting('app.ctx_verified', TRUE) = 'true'
    AND tenant_id = current_setting('app.current_tenant_id', TRUE)
    AND (
      is_sar_restricted = FALSE
      OR current_setting('app.is_sar_authorized', TRUE) = 'true'
    )
  );

-- -----------------------------------------------------------------------------
-- 3. HITL Cases Schema & Complete Terminal/Timeout Token Wipe (GAP-03)
-- -----------------------------------------------------------------------------
ALTER TABLE hitl_cases
  ADD COLUMN IF NOT EXISTS active_execution_id TEXT,
  ADD COLUMN IF NOT EXISTS token_issued_at TIMESTAMPTZ,
  ADD COLUMN IF NOT EXISTS token_wiped_at TIMESTAMPTZ;

CREATE OR REPLACE FUNCTION fn_wipe_terminal_hitl_tokens(
  p_target_case_id      UUID DEFAULT NULL,
  p_target_execution_id TEXT DEFAULT NULL
)
RETURNS INTEGER
LANGUAGE plpgsql
SECURITY DEFINER
SET search_path = pg_catalog, public
AS $$
DECLARE
  v_wiped_count INTEGER := 0;
BEGIN
  -- Case A: Targeted wipe for a superseded/timed-out execution during re-dispatch
  IF p_target_case_id IS NOT NULL AND p_target_execution_id IS NOT NULL THEN
    UPDATE hitl_cases
       SET task_token_encrypted = NULL,
           token_wiped_at = now()
     WHERE case_id = p_target_case_id
       AND active_execution_id = p_target_execution_id
       AND task_token_encrypted IS NOT NULL;
    GET DIAGNOSTICS v_wiped_count = ROW_COUNT;
    RETURN v_wiped_count;
  END IF;

  -- Case B: Scheduled sweeper across ALL terminal & timeout states after 1-minute grace window
  UPDATE hitl_cases
     SET task_token_encrypted = NULL,
         token_wiped_at = now()
   WHERE case_status IN ('DISPOSITIONED', 'CANCELLED', 'ESCALATED_SLA', 'TIMED_OUT')
     AND task_token_encrypted IS NOT NULL
     AND updated_at <= (now() - INTERVAL '1 minute');

  GET DIAGNOSTICS v_wiped_count = ROW_COUNT;
  RETURN v_wiped_count;
END;
$$;

ALTER FUNCTION fn_wipe_terminal_hitl_tokens(UUID, TEXT) OWNER TO hermes_token_wipe_owner;
REVOKE ALL ON FUNCTION fn_wipe_terminal_hitl_tokens(UUID, TEXT) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION fn_wipe_terminal_hitl_tokens(UUID, TEXT) TO hermes_app_role;
GRANT UPDATE (task_token_encrypted, token_wiped_at) ON TABLE hitl_cases TO hermes_token_wipe_owner;
GRANT SELECT (case_id, case_status, active_execution_id, task_token_encrypted, updated_at) ON TABLE hitl_cases TO hermes_token_wipe_owner;

-- -----------------------------------------------------------------------------
-- 4. Sealed Transactional Outbox Immutability Trigger (GAP-04 DELETE Fix)
-- -----------------------------------------------------------------------------
CREATE OR REPLACE FUNCTION fn_guard_outbox_sealed()
RETURNS TRIGGER
LANGUAGE plpgsql
AS $$
BEGIN
  IF OLD.worm_sealed_at IS NOT NULL THEN
    RAISE EXCEPTION 'HERMES_OUTBOX_SEALED: cannot % sealed outbox record % (sealed at %)',
      TG_OP, OLD.event_id, OLD.worm_sealed_at
      USING ERRCODE = '55000';
  END IF;

  IF TG_OP = 'DELETE' THEN
    RETURN OLD;
  END IF;
  RETURN NEW;
END;
$$;

DROP TRIGGER IF EXISTS trg_guard_outbox_sealed ON transactional_outbox;
CREATE TRIGGER trg_guard_outbox_sealed
  BEFORE UPDATE OR DELETE ON transactional_outbox
  FOR EACH ROW
  EXECUTE FUNCTION fn_guard_outbox_sealed();

COMMIT;
