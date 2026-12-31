-- ============================================================================
-- MIGRATION 002 (CR-1): PostgreSQL 16-Hardened Operational Extensions & RLS
-- Hardened for GAP-02 (Signed Session Context), GAP-03 (Complete Token Wipe),
-- and GAP-04 (DELETE Trigger RETURN OLD & Idempotent Role Hardening)
-- ============================================================================
BEGIN;

-- 0. Enforce minimum pgvector >= 0.8.2 (CVE-2026-3172 & hnsw.iterative_scan)
DO $$
DECLARE
    v_ver text;
    v_parts int[];
BEGIN
    SELECT extversion INTO v_ver FROM pg_extension WHERE extname = 'vector';
    IF v_ver IS NULL THEN
        RAISE EXCEPTION 'pgvector extension is not installed';
    END IF;
    v_parts := string_to_array(split_part(v_ver, '-', 1), '.')::int[];
    IF (v_parts[1], COALESCE(v_parts[2], 0), COALESCE(v_parts[3], 0)) < (0, 8, 2) THEN
        RAISE EXCEPTION 'pgvector >= 0.8.2 required (found %)', v_ver;
    END IF;
END $$;

-- 0b. Cryptographically Verified Session Context Binder (GAP-02)
--     Replaces raw SET LOCAL app.current_tenant_id / app.is_sar_authorized
DO $$
BEGIN
    IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'hermes_ctx_binder_owner') THEN
        CREATE ROLE hermes_ctx_binder_owner NOLOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS;
    ELSE
        ALTER ROLE hermes_ctx_binder_owner WITH NOLOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS;
    END IF;
END $$;

CREATE TABLE IF NOT EXISTS hermes_internal_ctx_keys (
    key_id          TEXT PRIMARY KEY,
    hmac_secret     BYTEA NOT NULL,
    is_active       BOOLEAN NOT NULL DEFAULT TRUE,
    created_at      TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

REVOKE ALL ON TABLE hermes_internal_ctx_keys FROM PUBLIC;
GRANT SELECT ON TABLE hermes_internal_ctx_keys TO hermes_ctx_binder_owner;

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

    PERFORM set_config('app.current_tenant_id', p_tenant_id, TRUE);
    PERFORM set_config('app.current_actor_id', coalesce(p_actor_id, ''), TRUE);
    PERFORM set_config('app.is_sar_authorized', CASE WHEN p_sar_authorized THEN 'true' ELSE 'false' END, TRUE);
    PERFORM set_config('app.ctx_verified', 'true', TRUE);
    PERFORM set_config(
        'app.ctx_proof',
        encode(hmac(convert_to(concat_ws('|', txid_current()::TEXT, pg_backend_pid()::TEXT, p_tenant_id, CASE WHEN p_sar_authorized THEN 'true' ELSE 'false' END, coalesce(p_actor_id, '')), 'UTF8'), v_secret, 'sha256'), 'hex'),
        TRUE
    );
    PERFORM set_config('app.ctx_key_id', p_key_id, TRUE);
END;
$$;

ALTER FUNCTION hermes_bind_session_context(TEXT, TEXT, BOOLEAN, BIGINT, TEXT, TEXT)
    OWNER TO hermes_ctx_binder_owner;
REVOKE ALL ON FUNCTION hermes_bind_session_context(TEXT, TEXT, BOOLEAN, BIGINT, TEXT, TEXT) FROM PUBLIC;

CREATE OR REPLACE FUNCTION hermes_verify_rls_context(
    p_row_tenant_id     TEXT,
    p_is_sar_restricted BOOLEAN DEFAULT FALSE
)
RETURNS BOOLEAN
LANGUAGE plpgsql
STABLE
SECURITY DEFINER
SET search_path = pg_catalog, public
AS $$
DECLARE
    v_secret      BYTEA;
    v_tenant      TEXT := NULLIF(current_setting('app.current_tenant_id', TRUE), '');
    v_sar         TEXT := COALESCE(current_setting('app.is_sar_authorized', TRUE), 'false');
    v_key_id      TEXT := NULLIF(current_setting('app.ctx_key_id', TRUE), '');
    v_proof       TEXT := NULLIF(current_setting('app.ctx_proof', TRUE), '');
    v_expected    TEXT;
BEGIN
    IF v_tenant IS NULL OR v_key_id IS NULL OR v_proof IS NULL THEN
        RETURN FALSE;
    END IF;
    IF p_row_tenant_id IS DISTINCT FROM v_tenant THEN
        RETURN FALSE;
    END IF;
    IF p_is_sar_restricted AND v_sar <> 'true' THEN
        RETURN FALSE;
    END IF;

    SELECT hmac_secret INTO v_secret
      FROM hermes_internal_ctx_keys
     WHERE key_id = v_key_id AND is_active = TRUE;

    IF v_secret IS NULL THEN
        RETURN FALSE;
    END IF;

    v_expected := encode(
        hmac(
            convert_to(concat_ws('|', txid_current()::TEXT, pg_backend_pid()::TEXT, v_tenant, v_sar, coalesce(current_setting('app.current_actor_id', TRUE), '')), 'UTF8'),
            v_secret,
            'sha256'
        ),
        'hex'
    );
    RETURN v_expected = lower(v_proof);
END;
$$;

ALTER FUNCTION hermes_verify_rls_context(TEXT, BOOLEAN) OWNER TO hermes_ctx_binder_owner;
REVOKE ALL ON FUNCTION hermes_verify_rls_context(TEXT, BOOLEAN) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION hermes_verify_rls_context(TEXT, BOOLEAN) TO hermes_app_role;

-- 1. hitl_cases: <=15m task-token wipe, case_status enum (incl. TIMED_OUT),
--    active_execution_id re-dispatch safety (GAP-03), dual-control, SAR RLS & claim TTL
ALTER TABLE hitl_cases ALTER COLUMN task_token_encrypted DROP NOT NULL;
ALTER TABLE hitl_cases ADD COLUMN active_execution_id VARCHAR(256) NULL;
ALTER TABLE hitl_cases ADD COLUMN token_issued_at TIMESTAMPTZ NULL;
ALTER TABLE hitl_cases ADD COLUMN token_wiped_at TIMESTAMPTZ NULL;
ALTER TABLE hitl_cases ADD COLUMN case_status VARCHAR(32) NOT NULL DEFAULT 'PENDING_REVIEW';
ALTER TABLE hitl_cases ADD COLUMN parent_case_id UUID NULL;
ALTER TABLE hitl_cases ADD COLUMN escalation_seq INTEGER NOT NULL DEFAULT 1;
ALTER TABLE hitl_cases ADD COLUMN row_version INTEGER NOT NULL DEFAULT 1;
ALTER TABLE hitl_cases ADD COLUMN priority VARCHAR(16) NOT NULL DEFAULT 'P2';
ALTER TABLE hitl_cases ADD COLUMN sla_deadline_at TIMESTAMPTZ NULL;
ALTER TABLE hitl_cases ADD COLUMN claimed_by VARCHAR(128) NULL;
ALTER TABLE hitl_cases ADD COLUMN claim_expires_at TIMESTAMPTZ NULL;
ALTER TABLE hitl_cases ADD COLUMN requires_dual_control BOOLEAN NOT NULL DEFAULT FALSE;
ALTER TABLE hitl_cases ADD COLUMN reason_code VARCHAR(64) NULL;
ALTER TABLE hitl_cases ADD COLUMN review_notes_tokenized TEXT NULL;
ALTER TABLE hitl_cases ADD COLUMN is_sar_restricted BOOLEAN NOT NULL DEFAULT FALSE;
ALTER TABLE hitl_cases ADD COLUMN worm_receipt_id VARCHAR(128) NULL;
ALTER TABLE hitl_cases ADD COLUMN updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW();

ALTER TABLE hitl_cases ADD CONSTRAINT chk_hitl_case_status
    CHECK (case_status IN (
        'PENDING_REVIEW', 'IN_REVIEW', 'PENDING_CHECKER',
        'ESCALATED_SLA', 'TIMED_OUT', 'DISPOSITIONED', 'CANCELLED'
    ));
ALTER TABLE hitl_cases ADD CONSTRAINT uq_hitl_cases_escalation
    UNIQUE (tenant_id, request_id, escalation_seq);
ALTER TABLE hitl_cases ADD CONSTRAINT chk_maker_checker
    CHECK (maker_id IS NULL OR checker_id IS NULL OR maker_id <> checker_id);
ALTER TABLE hitl_cases ADD CONSTRAINT chk_dual_control_completion
    CHECK (
        case_status <> 'DISPOSITIONED'
        OR NOT requires_dual_control
        OR (maker_id IS NOT NULL AND checker_id IS NOT NULL)
    );

CREATE INDEX idx_hitl_cases_parent_case ON hitl_cases (tenant_id, parent_case_id);
CREATE INDEX idx_hitl_cases_queue_status ON hitl_cases (tenant_id, case_status, priority, sla_deadline_at);

-- RESTRICTIVE verified-context & SAR DB-level policy on parent hitl_cases (GAP-02)
CREATE POLICY hitl_cases_verified_ctx_and_sar ON hitl_cases
    AS RESTRICTIVE FOR ALL
    USING (current_user = 'hermes_token_wipe_owner' OR hermes_verify_rls_context(tenant_id, is_sar_restricted))
    WITH CHECK (current_user = 'hermes_token_wipe_owner' OR hermes_verify_rls_context(tenant_id, is_sar_restricted));

-- Enforce tenant + verified-context + SAR RLS directly on default partitions
ALTER TABLE hitl_cases_default ENABLE ROW LEVEL SECURITY;
ALTER TABLE hitl_cases_default FORCE ROW LEVEL SECURITY;
CREATE POLICY hitl_cases_default_tenant_isolation ON hitl_cases_default
    FOR ALL USING (tenant_id = NULLIF(current_setting('app.current_tenant_id', true), ''))
    WITH CHECK (tenant_id = NULLIF(current_setting('app.current_tenant_id', true), ''));
CREATE POLICY hitl_cases_default_verified_ctx_and_sar ON hitl_cases_default
    AS RESTRICTIVE FOR ALL
    USING (current_user = 'hermes_token_wipe_owner' OR hermes_verify_rls_context(tenant_id, is_sar_restricted))
    WITH CHECK (current_user = 'hermes_token_wipe_owner' OR hermes_verify_rls_context(tenant_id, is_sar_restricted));

ALTER TABLE compliance_knowledge_chunks_default ENABLE ROW LEVEL SECURITY;
ALTER TABLE compliance_knowledge_chunks_default FORCE ROW LEVEL SECURITY;
CREATE POLICY compliance_chunks_default_tenant_isolation ON compliance_knowledge_chunks_default
    FOR ALL USING (tenant_id = NULLIF(current_setting('app.current_tenant_id', true), ''))
    WITH CHECK (tenant_id = NULLIF(current_setting('app.current_tenant_id', true), ''));

-- 2. decision_outbox: Provisional audit receipt, explainability, and WORM linkage
ALTER TABLE decision_outbox ADD COLUMN decision_id UUID NOT NULL DEFAULT gen_random_uuid();
ALTER TABLE decision_outbox ADD COLUMN workload_profile VARCHAR(16) NULL
    CHECK (workload_profile IN ('PROFILE_A','PROFILE_B','PROFILE_C'));
ALTER TABLE decision_outbox ADD COLUMN status VARCHAR(32) NOT NULL DEFAULT 'PROVISIONAL';
ALTER TABLE decision_outbox ADD COLUMN receipt_status VARCHAR(16) NOT NULL DEFAULT 'PROVISIONAL'
    CHECK (receipt_status IN ('PROVISIONAL','SEALED'));
ALTER TABLE decision_outbox ADD COLUMN disposition VARCHAR(32) NULL;
ALTER TABLE decision_outbox ADD COLUMN reason_code VARCHAR(64) NULL;
ALTER TABLE decision_outbox ADD COLUMN calibrated_risk_score NUMERIC(5,4) NULL;
ALTER TABLE decision_outbox ADD COLUMN faithfulness_score NUMERIC(5,4) NULL;
ALTER TABLE decision_outbox ADD COLUMN threshold_applied JSONB NOT NULL DEFAULT '{}'::jsonb;
ALTER TABLE decision_outbox ADD COLUMN governance_versions JSONB NOT NULL DEFAULT '{}'::jsonb;
ALTER TABLE decision_outbox ADD COLUMN explainability_trace JSONB NOT NULL DEFAULT '{}'::jsonb;
ALTER TABLE decision_outbox ADD COLUMN worm_receipt_id VARCHAR(128) NULL;
ALTER TABLE decision_outbox ADD COLUMN merkle_root_uri VARCHAR(512) NULL;
ALTER TABLE decision_outbox ADD COLUMN published_at TIMESTAMPTZ NULL;
CREATE UNIQUE INDEX uq_decision_outbox_decision ON decision_outbox (tenant_id, decision_id);

-- 3. pii_token_vault: Case linkage, BSA/SAR legal hold protection, and expiry index
ALTER TABLE pii_token_vault ADD COLUMN case_id UUID NULL;
ALTER TABLE pii_token_vault ADD COLUMN legal_hold BOOLEAN NOT NULL DEFAULT FALSE;
CREATE INDEX idx_pii_vault_tenant_subject ON pii_token_vault (tenant_id, subject_id);
CREATE INDEX idx_pii_vault_tenant_expires ON pii_token_vault (tenant_id, expires_at);
CREATE INDEX idx_pii_vault_tenant_case ON pii_token_vault (tenant_id, case_id);

CREATE OR REPLACE FUNCTION fn_block_pii_vault_legal_hold_delete() RETURNS TRIGGER AS $$
BEGIN
    IF OLD.legal_hold THEN
        RAISE EXCEPTION 'Cannot delete pii_token_vault row under active BSA/SAR legal_hold (token_id=%)', OLD.token_id;
    END IF;
    RETURN OLD;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trg_pii_vault_prevent_legal_hold_delete
    BEFORE DELETE ON pii_token_vault
    FOR EACH ROW EXECUTE FUNCTION fn_block_pii_vault_legal_hold_delete();

-- 4. Transactional Event Inbox (§2.8.1)
CREATE TABLE event_inbox (
    tenant_id               VARCHAR(64) NOT NULL,
    consumer_name           VARCHAR(64) NOT NULL,
    event_id                VARCHAR(128) NOT NULL,
    workflow_execution_id   VARCHAR(256) NULL,
    event_seq               BIGINT NULL,
    source_system           VARCHAR(64) NOT NULL,
    payload_hash            CHAR(64) NOT NULL,
    received_at             TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    processed_at            TIMESTAMPTZ NULL,
    PRIMARY KEY (tenant_id, consumer_name, event_id)
);
CREATE INDEX idx_event_inbox_wf_seq ON event_inbox (tenant_id, workflow_execution_id, event_seq);
ALTER TABLE event_inbox ENABLE ROW LEVEL SECURITY;
ALTER TABLE event_inbox FORCE ROW LEVEL SECURITY;
CREATE POLICY event_inbox_tenant_isolation ON event_inbox
    FOR ALL USING (tenant_id = NULLIF(current_setting('app.current_tenant_id', true), ''))
    WITH CHECK (tenant_id = NULLIF(current_setting('app.current_tenant_id', true), ''));

-- 5. Tenant Webhook Callback Registry (§8.5)
CREATE TABLE tenant_callbacks (
    endpoint_id             UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    tenant_id               VARCHAR(64) NOT NULL,
    endpoint_url            VARCHAR(512) NOT NULL,
    mtls_client_cert_id     VARCHAR(256) NOT NULL,
    kms_signing_key_arn     VARCHAR(256) NOT NULL,
    sar_authorized          BOOLEAN NOT NULL DEFAULT FALSE,
    is_active               BOOLEAN NOT NULL DEFAULT TRUE,
    created_at              TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at              TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    CONSTRAINT uq_tenant_callbacks_tenant_endpoint UNIQUE (tenant_id, endpoint_id),
    CONSTRAINT chk_tenant_callbacks_https CHECK (endpoint_url ~* '^https://')
);
ALTER TABLE tenant_callbacks ENABLE ROW LEVEL SECURITY;
ALTER TABLE tenant_callbacks FORCE ROW LEVEL SECURITY;
CREATE POLICY tenant_callbacks_tenant_isolation ON tenant_callbacks
    FOR ALL USING (tenant_id = NULLIF(current_setting('app.current_tenant_id', true), ''))
    WITH CHECK (tenant_id = NULLIF(current_setting('app.current_tenant_id', true), ''));

-- 6. Tenant-Isolated LangGraph Checkpointer Tables (TenantAwarePostgresSaver)
CREATE TABLE checkpoints (
    tenant_id               VARCHAR(64) NOT NULL DEFAULT NULLIF(current_setting('app.current_tenant_id', true), ''),
    thread_id               TEXT NOT NULL,
    checkpoint_ns           TEXT NOT NULL DEFAULT '',
    checkpoint_id           TEXT NOT NULL,
    parent_checkpoint_id    TEXT NULL,
    type                    TEXT NULL,
    checkpoint              JSONB NOT NULL,
    metadata                JSONB NOT NULL DEFAULT '{}'::jsonb,
    created_at              TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    PRIMARY KEY (tenant_id, thread_id, checkpoint_ns, checkpoint_id)
);
ALTER TABLE checkpoints ENABLE ROW LEVEL SECURITY;
ALTER TABLE checkpoints FORCE ROW LEVEL SECURITY;
CREATE POLICY checkpoints_tenant_isolation ON checkpoints
    FOR ALL USING (tenant_id = NULLIF(current_setting('app.current_tenant_id', true), ''))
    WITH CHECK (tenant_id = NULLIF(current_setting('app.current_tenant_id', true), ''));

CREATE TABLE checkpoint_writes (
    tenant_id               VARCHAR(64) NOT NULL DEFAULT NULLIF(current_setting('app.current_tenant_id', true), ''),
    thread_id               TEXT NOT NULL,
    checkpoint_ns           TEXT NOT NULL DEFAULT '',
    checkpoint_id           TEXT NOT NULL,
    task_id                 TEXT NOT NULL,
    task_path               TEXT NOT NULL DEFAULT '',
    idx                     INTEGER NOT NULL,
    channel                 TEXT NOT NULL,
    type                    TEXT NULL,
    blob                    BYTEA NOT NULL,
    PRIMARY KEY (tenant_id, thread_id, checkpoint_ns, checkpoint_id, task_id, idx)
);
ALTER TABLE checkpoint_writes ENABLE ROW LEVEL SECURITY;
ALTER TABLE checkpoint_writes FORCE ROW LEVEL SECURITY;
CREATE POLICY checkpoint_writes_tenant_isolation ON checkpoint_writes
    FOR ALL USING (tenant_id = NULLIF(current_setting('app.current_tenant_id', true), ''))
    WITH CHECK (tenant_id = NULLIF(current_setting('app.current_tenant_id', true), ''));

CREATE TABLE checkpoint_blobs (
    tenant_id               VARCHAR(64) NOT NULL DEFAULT NULLIF(current_setting('app.current_tenant_id', true), ''),
    thread_id               TEXT NOT NULL,
    checkpoint_ns           TEXT NOT NULL DEFAULT '',
    channel                 TEXT NOT NULL,
    version                 TEXT NOT NULL,
    type                    TEXT NOT NULL,
    blob                    BYTEA NULL,
    PRIMARY KEY (tenant_id, thread_id, checkpoint_ns, channel, version)
);
ALTER TABLE checkpoint_blobs ENABLE ROW LEVEL SECURITY;
ALTER TABLE checkpoint_blobs FORCE ROW LEVEL SECURITY;
CREATE POLICY checkpoint_blobs_tenant_isolation ON checkpoint_blobs
    FOR ALL USING (tenant_id = NULLIF(current_setting('app.current_tenant_id', true), ''))
    WITH CHECK (tenant_id = NULLIF(current_setting('app.current_tenant_id', true), ''));
-- 6b. Integrity guards: legal hold, SAR/dual-control flags, and sealed receipts (GAP-04 DELETE fix)
CREATE OR REPLACE FUNCTION fn_guard_pii_vault_legal_hold_release() RETURNS TRIGGER AS $$
BEGIN
    IF OLD.legal_hold AND NOT NEW.legal_hold AND pg_has_role(current_user, 'hermes_app_role', 'MEMBER') THEN
        RAISE EXCEPTION 'legal_hold release on pii_token_vault requires the break-glass DBA path (token_id=%)', OLD.token_id;
    END IF;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trg_pii_vault_guard_legal_hold_release
    BEFORE UPDATE OF legal_hold ON pii_token_vault
    FOR EACH ROW EXECUTE FUNCTION fn_guard_pii_vault_legal_hold_release();

CREATE OR REPLACE FUNCTION fn_guard_hitl_flags() RETURNS TRIGGER AS $$
BEGIN
    IF (OLD.requires_dual_control AND NOT NEW.requires_dual_control)
       OR (OLD.is_sar_restricted AND NOT NEW.is_sar_restricted) THEN
        RAISE EXCEPTION 'requires_dual_control / is_sar_restricted cannot be cleared once set (case_id=%)', OLD.case_id;
    END IF;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trg_hitl_guard_flags
    BEFORE UPDATE ON hitl_cases
    FOR EACH ROW EXECUTE FUNCTION fn_guard_hitl_flags();

CREATE OR REPLACE FUNCTION fn_touch_hitl_status() RETURNS TRIGGER AS $$
BEGIN
    IF NEW.case_status IS DISTINCT FROM OLD.case_status THEN
        NEW.updated_at := NOW();
    END IF;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trg_hitl_touch_status
    BEFORE UPDATE ON hitl_cases
    FOR EACH ROW EXECUTE FUNCTION fn_touch_hitl_status();

-- GAP-04 Fix: Return OLD on DELETE of unsealed rows (returning NEW on DELETE returns NULL and silently aborts DELETE)
CREATE OR REPLACE FUNCTION fn_guard_outbox_sealed() RETURNS TRIGGER AS $$
BEGIN
    IF TG_OP = 'DELETE' THEN
        IF OLD.receipt_status = 'SEALED' THEN
            RAISE EXCEPTION 'Cannot DELETE SEALED decision_outbox row (request_id=%)', OLD.request_id
                USING ERRCODE = 'P0001';
        END IF;
        RETURN OLD;
    END IF;

    IF TG_OP = 'UPDATE' AND OLD.receipt_status = 'SEALED'
       AND NEW IS DISTINCT FROM OLD THEN
        RAISE EXCEPTION 'SEALED decision_outbox row is immutable (request_id=%)', OLD.request_id
            USING ERRCODE = 'P0001';
    END IF;
    RETURN NEW;
END;
$$ LANGUAGE plpgsql;

CREATE TRIGGER trg_outbox_guard_sealed
    BEFORE UPDATE OR DELETE ON decision_outbox
    FOR EACH ROW EXECUTE FUNCTION fn_guard_outbox_sealed();

-- 7. Least-Privilege Non-Superuser Application Role (NOBYPASSRLS)
DO $$
BEGIN
    IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'hermes_app_role') THEN
        CREATE ROLE hermes_app_role NOLOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS;
    ELSE
        ALTER ROLE hermes_app_role NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS;
    END IF;
END $$;

GRANT USAGE ON SCHEMA public TO hermes_app_role;
GRANT EXECUTE ON FUNCTION hermes_bind_session_context(TEXT, TEXT, BOOLEAN, BIGINT, TEXT, TEXT) TO hermes_app_role;
GRANT SELECT, INSERT, UPDATE ON decision_outbox, hitl_cases, hitl_cases_default, tenant_callbacks TO hermes_app_role;
GRANT SELECT, INSERT, UPDATE, DELETE ON compliance_knowledge_chunks, compliance_knowledge_chunks_default, pii_token_vault, event_inbox, checkpoints, checkpoint_writes, checkpoint_blobs TO hermes_app_role;

-- 8. SAR-safe complete token wipe (GAP-03 & GAP-04 idempotent role hardening)
DO $$
BEGIN
    IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'hermes_token_wipe_owner') THEN
        CREATE ROLE hermes_token_wipe_owner NOLOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS;
    ELSE
        ALTER ROLE hermes_token_wipe_owner WITH NOLOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS;
    END IF;
END $$;

GRANT USAGE ON SCHEMA public TO hermes_token_wipe_owner;
GRANT EXECUTE ON FUNCTION hermes_verify_rls_context(TEXT, BOOLEAN) TO hermes_token_wipe_owner;
GRANT SELECT ON hitl_cases TO hermes_token_wipe_owner;
GRANT UPDATE (task_token_encrypted, token_wiped_at) ON hitl_cases TO hermes_token_wipe_owner;

CREATE OR REPLACE FUNCTION fn_wipe_terminal_hitl_tokens(
    p_min_age             INTERVAL DEFAULT INTERVAL '1 minute',
    p_target_case_id      UUID DEFAULT NULL,
    p_target_execution_id TEXT DEFAULT NULL
)
RETURNS INTEGER
LANGUAGE plpgsql
SECURITY DEFINER
SET search_path = public, pg_temp
SET app.ctx_verified = 'true'
AS $$
DECLARE
    v_rows    INTEGER;
    v_tenant  TEXT := NULLIF(current_setting('app.current_tenant_id', true), '');
BEGIN
    IF v_tenant IS NULL THEN
        RAISE EXCEPTION 'app.current_tenant_id must be set before token wipe';
    END IF;

    IF NOT hermes_verify_rls_context(v_tenant, FALSE) THEN
        RAISE EXCEPTION 'unverified session context' USING ERRCODE = '28000';
    END IF;

    -- Targeted execution-scoped wipe during re-dispatch (never wipes a newer active child execution's token)
    IF p_target_case_id IS NOT NULL AND p_target_execution_id IS NOT NULL THEN
        UPDATE hitl_cases
           SET task_token_encrypted = NULL,
               token_wiped_at = NOW()
         WHERE case_id = p_target_case_id
           AND active_execution_id = p_target_execution_id
           AND task_token_encrypted IS NOT NULL;
        GET DIAGNOSTICS v_rows = ROW_COUNT;
        RETURN v_rows;
    END IF;

    -- Scheduled sweep across ALL terminal & timeout states after >= 1-minute grace window
    UPDATE hitl_cases
       SET task_token_encrypted = NULL,
           token_wiped_at = NOW()
     WHERE case_status IN ('DISPOSITIONED', 'CANCELLED', 'ESCALATED_SLA', 'TIMED_OUT')
       AND task_token_encrypted IS NOT NULL
       AND updated_at <= NOW() - GREATEST(COALESCE(p_min_age, INTERVAL '1 minute'), INTERVAL '1 minute');
    GET DIAGNOSTICS v_rows = ROW_COUNT;
    RETURN v_rows;
END;
$$;

ALTER FUNCTION fn_wipe_terminal_hitl_tokens(INTERVAL, UUID, TEXT) OWNER TO hermes_token_wipe_owner;
REVOKE ALL ON FUNCTION fn_wipe_terminal_hitl_tokens(INTERVAL, UUID, TEXT) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION fn_wipe_terminal_hitl_tokens(INTERVAL, UUID, TEXT) TO hermes_app_role;

COMMIT;
