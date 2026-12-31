BEGIN;

DO $$
DECLARE t TEXT;
BEGIN
  FOREACH t IN ARRAY ARRAY[
    'pii_token_vault', 'decision_outbox', 'event_inbox', 'tenant_callbacks',
    'compliance_knowledge_chunks', 'compliance_knowledge_chunks_default',
    'checkpoints', 'checkpoint_writes', 'checkpoint_blobs']
  LOOP
    EXECUTE format(
      'CREATE POLICY %I ON %I AS RESTRICTIVE FOR ALL USING (hermes_verify_rls_context(tenant_id::TEXT, FALSE)) WITH CHECK (hermes_verify_rls_context(tenant_id::TEXT, FALSE))',
      t || '_verified_ctx', t);
  END LOOP;
END $$;

COMMIT;
