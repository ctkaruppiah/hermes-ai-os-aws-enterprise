# Hermes AI OS — AWS Enterprise Governance & Model Routing Kernel

> **Baseline Governance Status:**  
> - **Current Technical Design Baseline:** `v1.0.7` (`PRD v1.0.7` + Amendment `CR-1..CR-8` + Implementation Plan `Rev 1.8` + Week 0 Sign-Off Summary `v5`) — **Technically Reconciled & Sandbox Security Verified (`32/32` passed)**; awaiting formal enterprise ratification (`HGD-01..HGD-13`).  
> - **Prior Approved Baseline:** `v1.0.6` (`PRD v1.0.6`, Dec 10, 2026) — Retained for historical traceability until Tier 3 governance ratification completes.

---

## 1. Overview

**Hermes AI OS** is a no-public-Internet, 19-layer multi-tenant **AWS Governance & Agentic Orchestration Kernel** engineered for regulated banking and financial-crime compliance workflows (BSA/AML alert triage, KYC/SAR investigative synthesis, and sanctions screening).

- **Profile B — `Hermes-Scribe` (Committed Release 1.0 / 1.5):** Asynchronous multi-hop hybrid RAG (`HALFVEC(1024)` + `tsvector` with `hnsw.iterative_scan = relaxed_order`) + cross-encoder re-ranking + LangGraph synthesis (`< 2.5s` P95) with inline faithfulness gating (`>= 0.92`) and Layer 16 Human-in-the-Loop (HITL) investigator workbench.
- **Profile C — `Hermes-Sim` (Committed Release 1.0 / 1.5):** Non-blocking 5% shadow replay, golden dataset benchmarking (`N = 1,500`), and weekly stratified blind QA auditing.
- **Profile A — `Hermes-Guard` (Gated Release 2.0):** Real-time wire/payment screening (`< 450 ms` P95) gated on Phase 3 exit and formal MRM/CISO sign-off (`D-1`, `D-4`, `D-9`).

---

## 2. Verification & Governance Status (Three-Tier Separation)

| Verification Tier | Status | Scope & Verified Evidence |
| :--- | :---: | :--- |
| **Tier 1 — Sandbox Security Verification** | **COMPLETE (`32/32` Passed)** | Fresh empty PostgreSQL `16.14` + `pgvector 0.8.2` server (`CVE-2026-3172` patched), executed under non-superuser `hermes_test_runner` (`rolsuper=False`, `rolbypassrls=False`, inheriting `hermes_app_role`). Verified locally (`2.02s`) and independently in GitHub Actions CI (`0.57s`, PR #1 commit `738ae2e`, Run `52914020250`). Full output archived in `docs/prd/week0_ci_evidence_final.txt`. |
| **Tier 2 — Complete Architecture & Load Verification** | **PENDING (`Weeks 1–16`)** | Per-row `hermes_verify_rls_context()` latency under load on `compliance_knowledge_chunks` and end-to-end AWS runtime integration (`EKS/ECS`, `Bedrock PrivateLink`, `OpenSearch Serverless`, `DynamoDB`, `Step Functions`, `OPA Rego`, `KMS`). |
| **Tier 3 — Formal Enterprise Governance Ratification** | **PENDING (`HGD-01..HGD-13`)** | Formal production authorization awaits CISO (`HGD-03..04`), BSA/AML Compliance (`HGD-05..06`), SR 11-7 Model Risk Management (`HGD-07..08`), DPO (`HGD-09..10`), FinOps (`HGD-11`), HITL Ops (`HGD-12`), and Product Owner (`HGD-13`) sign-offs. |

---

## 3. Database Migrations & Cryptographic SHA-256 Binding (LF-Normalized)

All SQL migrations are line-ending locked (`*.sql -text` in `.gitattributes`) and verified in `docs/prd/week0_ci_evidence_final.txt`:

| Migration File | Security & Schema Controls | LF-Normalized SHA-256 Digest |
| :--- | :--- | :--- |
| `migrations/001_baseline_schema.sql` | Core partitioned vector/relational schema (`HALFVEC(1024)` + `tsvector`), `pii_token_vault`, `decision_outbox`, `hitl_cases`, and idempotent `hermes_app_role` (`NOBYPASSRLS`) bootstrap. | `431568a6d670bec433cb69214d218127b537d4dcd838c2f3555ae6ddbb80cae3` |
| `migrations/002_cr1_extensions.sql` | `pgvector >= 0.8.2` check, `FORCE RLS` across all 9 tenant tables + default partitions, `RESTRICTIVE` SAR RLS, dual-control constraints, legal-hold guards, full-row `SEALED` outbox immutability (`NEW IS DISTINCT FROM OLD`), `TenantAwarePostgresSaver` composite-PK tables, and SAR-safe token wipe (`fn_wipe_terminal_hitl_tokens`) with a hard 1-minute grace floor. | `acce9be149ca90954dad9b56073f98b3a9b0f776b3d6908f0b71136c0ed9185f` |
| `migrations/003_signed_tenant_context.sql` | Cryptographic HMAC session context binding (`hermes_bind_session_context()` & `hermes_verify_rls_context()`), binding `app.current_tenant_id` and `app.current_actor_id` across all tenant tables to prevent actor-spoofing inside pooled transactions. | `594b48605751d9169de6649a83a9ee49e16a645eb1b1b76e729f45dff5a0ee3c` |

---

## 4. Key Architecture, Governance & Verification Artifacts

- **Product Requirements Document (`v1.0.7`):** `docs/prd/Hermes_AI_OS_AWS_Enterprise_PRD_v1.0.7.md`
- **Normative Amendment (`CR-1..CR-8`):** `docs/prd/Hermes_AI_OS_AWS_Enterprise_PRD_v1_0_7_Amendment_CR1-CR8_FINAL.html`
- **Implementation Detail Plan (`Rev 1.8`):** `docs/implementation/Hermes_AI_OS_Implementation_Detail_Plan_Rev1.8.docx`
- **Week 0 Reconciliation & Sign-Off Summary (`v5`):** `docs/implementation/Hermes_AI_OS_Week0_SignOff_and_Commit_Summary-v5.docx`
- **Verified CI & Local Security Evidence (`32/32`):** `docs/prd/week0_ci_evidence_final.txt`
- **CR-8 Design-Specified Baseline (Pending Phase 1 CI):** `docs/prd/week0_cr8_ci_evidence_2026-12-23.txt`

---

## 5. Repository Structure

```text
hermes-ai-os-aws-enterprise/
├── .github/workflows/                 # CI database & security invariant verification workflows
├── docs/
│   ├── prd/
│   │   ├── Hermes_AI_OS_AWS_Enterprise_PRD_v1.0.7.md
│   │   ├── Hermes_AI_OS_AWS_Enterprise_PRD_v1_0_7_Amendment_CR1-CR8_FINAL.html
│   │   ├── week0_ci_evidence_final.txt
│   │   └── week0_cr8_ci_evidence_2026-12-23.txt
│   └── implementation/
│       ├── Hermes_AI_OS_Implementation_Detail_Plan_Rev1.8.docx
│       └── Hermes_AI_OS_Week0_SignOff_and_Commit_Summary-v5.docx
├── infra/terraform/modules/hitl/      # Layer 16 Step Functions zero-SQS-token ASL & HITL infrastructure
├── migrations/
│   ├── 001_baseline_schema.sql
│   ├── 002_cr1_extensions.sql
│   └── 003_signed_tenant_context.sql
├── tests/                             # Tenant-isolation, RLS, token-wipe & catalog invariant suite (32/32)
├── .gitattributes                     # LF normalization lock (*.sql -text) for SQL migrations
├── .gitignore
└── README.md
```
