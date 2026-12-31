DO $$
BEGIN
    IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'hermes_app_role') THEN
        CREATE ROLE hermes_app_role NOLOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOBYPASSRLS;
    END IF;
END $$;

-- MIGRATION 001: Baseline Schema (from PRD v1.0.7 section 5.1)
BEGIN;

CREATE EXTENSION IF NOT EXISTS vector;

CREATE EXTENSION IF NOT EXISTS pgcrypto;

-- 1. Declarative LIST Partitioning by tenant_id (guarantees local HNSW recall isolation)
CREATE TABLE compliance_knowledge_chunks (
    chunk_id          UUID NOT NULL DEFAULT gen_random_uuid(),
    tenant_id         VARCHAR(64) NOT NULL,
    doc_id            VARCHAR(128) NOT NULL,
    corpus_version    VARCHAR(32) NOT NULL,
    tokenized_content TEXT NOT NULL,
    lexical_tsv       TSVECTOR GENERATED ALWAYS AS (to_tsvector('english', tokenized_content)) STORED,
    embedding         HALFVEC(1024) NOT NULL,
    metadata          JSONB NOT NULL DEFAULT '{}'::jsonb,
    created_at        TIMESTAMPTZ NOT NULL DEFAULT now(),
    PRIMARY KEY (tenant_id, chunk_id)
) PARTITION BY LIST (tenant_id);

-- Default partition for low-volume sandbox tenants (+ dedicated LIST partitions per enterprise tenant)
CREATE TABLE compliance_knowledge_chunks_default
    PARTITION OF compliance_knowledge_chunks DEFAULT;

-- Local per-partition HNSW vector index (using halfvec_cosine_ops) + GIN lexical keyword index
CREATE INDEX idx_chunks_default_hnsw
    ON compliance_knowledge_chunks_default USING hnsw (embedding halfvec_cosine_ops)
    WITH (m = 16, ef_construction = 128);

CREATE INDEX idx_chunks_default_gin
    ON compliance_knowledge_chunks_default USING gin (lexical_tsv);

-- 2. Mandatory Row-Level Security with both USING (read) and WITH CHECK (write) isolation
ALTER TABLE compliance_knowledge_chunks ENABLE ROW LEVEL SECURITY;
ALTER TABLE compliance_knowledge_chunks FORCE ROW LEVEL SECURITY;

CREATE POLICY tenant_isolation_policy ON compliance_knowledge_chunks
    USING (tenant_id = NULLIF(current_setting('app.current_tenant_id', true), ''))
    WITH CHECK (tenant_id = NULLIF(current_setting('app.current_tenant_id', true), ''));
  
-- Core Control-Plane & Compliance Tables (v1.0.7 Baseline Invariant)
CREATE TABLE pii_token_vault (
    token_id UUID PRIMARY KEY,
    tenant_id VARCHAR(64) NOT NULL,
    subject_id VARCHAR(128) NOT NULL,
    wrapped_subject_dek BYTEA NOT NULL,
    ciphertext_payload BYTEA NOT NULL,
    expires_at TIMESTAMPTZ NOT NULL
);
ALTER TABLE pii_token_vault ENABLE ROW LEVEL SECURITY;
ALTER TABLE pii_token_vault FORCE ROW LEVEL SECURITY;
CREATE POLICY pii_vault_tenant_isolation ON pii_token_vault
    FOR ALL USING (tenant_id = NULLIF(current_setting('app.current_tenant_id', true), ''))
    WITH CHECK (tenant_id = NULLIF(current_setting('app.current_tenant_id', true), ''));

CREATE TABLE decision_outbox (
    request_id UUID NOT NULL,
    tenant_id VARCHAR(64) NOT NULL,
    idempotency_key VARCHAR(128) NOT NULL,
    provisional_receipt_hash CHAR(64) NOT NULL,
    worm_sealed_at TIMESTAMPTZ NULL,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    PRIMARY KEY (tenant_id, request_id),
    UNIQUE (tenant_id, idempotency_key)
);

ALTER TABLE decision_outbox ENABLE ROW LEVEL SECURITY;
ALTER TABLE decision_outbox FORCE ROW LEVEL SECURITY;
CREATE POLICY decision_outbox_tenant_isolation ON decision_outbox
    FOR ALL USING (tenant_id = NULLIF(current_setting('app.current_tenant_id', true), ''))
    WITH CHECK (tenant_id = NULLIF(current_setting('app.current_tenant_id', true), ''));

CREATE TABLE hitl_cases (
    case_id UUID NOT NULL,
    tenant_id VARCHAR(64) NOT NULL,
    request_id UUID NOT NULL,
    task_token_encrypted BYTEA NOT NULL,
    maker_id VARCHAR(128) NULL,
    checker_id VARCHAR(128) NULL,
    disposition VARCHAR(32) NOT NULL DEFAULT 'PENDING',
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    PRIMARY KEY (tenant_id, case_id),
    CONSTRAINT fk_hitl_cases_outbox
        FOREIGN KEY (tenant_id, request_id)
        REFERENCES decision_outbox(tenant_id, request_id)
) PARTITION BY LIST (tenant_id);
CREATE TABLE hitl_cases_default PARTITION OF hitl_cases DEFAULT;
ALTER TABLE hitl_cases ENABLE ROW LEVEL SECURITY;
ALTER TABLE hitl_cases FORCE ROW LEVEL SECURITY;
CREATE POLICY hitl_cases_tenant_isolation ON hitl_cases
    FOR ALL USING (tenant_id = NULLIF(current_setting('app.current_tenant_id', true), ''))
    WITH CHECK (tenant_id = NULLIF(current_setting('app.current_tenant_id', true), ''));

-- LangGraph state tables (checkpoints, checkpoint_writes) inherit identical tenant_id + FORCE ROW LEVEL SECURITY policies

-- Enforce iterative HNSW scan when querying shared/filtered partitions
-- Executed inside every tenant-scoped hybrid retrieval transaction on pgvector >= 0.8.2.
SET LOCAL hnsw.iterative_scan = relaxed_order;

COMMIT;
