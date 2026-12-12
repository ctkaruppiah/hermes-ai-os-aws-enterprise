# Hermes AI OS — AWS Enterprise Production Blueprint

**Version:** `v1.0.6` (`v1.0.6-design-baseline`)  
**Status:** Approved Release 1.0 / 1.5 Design Baseline (December 10, 2026)  
**Domain:** Regulated Banking, Financial Crime Compliance (BSA/AML, KYC/CDD, SAR Narratives) & Real-Time Sanctions Screening  

---

## Overview

**Hermes AI OS** is an AWS-native, 19-layer enterprise agentic AI operating system designed for regulated financial institutions operating under **SR 11-7 Model Risk Management (MRM)**, **GLBA**, and **FFIEC** governance.

Rather than routing every compliance request through an expensive frontier LLM, Hermes AI OS combines deterministic in-process routing, zero-egress VPC isolation, cryptographic task-token human-in-the-loop (HITL) workflows, and immutable WORM audit lineage to optimize cost, latency, and auditability.

### Core Architectural Pillars
* **Predictive Multi-Tier Routing (Layer 6):** In-process ONNX Complexity & Financial-Crime Risk Classifiers inside ECS Fargate (`< 18 ms` P95) partition traffic across Tier-0 Straight-Through Processing (STP), Tier-1 (`Amazon Nova Micro`), Tier-2 (`Claude Sonnet` + `Cohere Rerank 3.5`), and Tier-3 frontier escalation.
* **Zero-Egress Sovereign VPC Perimeter:** PrivateLink-isolated AWS VPC with zero public Internet egress, tenant-scoped AWS KMS CMKs, Aurora PostgreSQL `FORCE ROW LEVEL SECURITY` (`RLS`), and single-use cryptographic replay defense.
* **Layer 16 HITL Gateway (Superseding Legacy Amazon A2I):** Built on **Amazon SQS FIFO** + **AWS Step Functions Standard (`.waitForTaskToken`)** + a **Thin VPC Investigator Portal** (with pluggable adapters for **NICE Actimize**, **Oracle FCCM**, and **ServiceNow**), enforcing dual-control RBAC (`maker_id != checker_id`) and envelope-encrypted task tokens (`72h` max TTL).
* **Real-Time Grounding & Immutable Audit (Layers 18–19):** Synchronous **Amazon Bedrock Guardrails Contextual Grounding** (`<= 230 ms` sync gate) paired with SHA-256 hash-chained **S3 Object Lock (WORM)** audit receipts.

---

## Release Scope & Phased Execution

| Release | Profile / Capabilities | Target SLA / Cost Posture | Governance Status |
| :--- | :--- | :--- | :--- |
| **Release 1.0** | **Profile C (`Hermes-Sim`)** — Silent Dark Shadow replay, deterministic Tier-0 STP rules, Layer 16 HITL skeleton & WORM audit | Zero live wire impact; `N >= 299` shadow positives | **Approved Design Baseline (`v1.0.6`)** |
| **Release 1.5** | **Profile B (`Hermes-Scribe`)** — BSA/AML alert triage, KYC/CDD synthesis & SAR narrative drafting with L16 HITL Co-Pilot | `P95 <= 6.5 s` (12K token cap); `$1.4815 / 1K` blended LLM inference | **Approved Design Baseline (`v1.0.6`)** |
| **Release 2.0** | **Profile A (`Hermes-Guard`)** — Synchronous wire/payment screening (`Three-Band Risk Policy`) & multi-Region DR | `P95 < 450 ms` | **Contingent / Gated on `D-1`, `D-4`, `D-9` & MRM Sign-Off** |

---

## Canonical Monorepo Structure (§15)

```text
hermes-ai-os-aws-enterprise/
├── docs/
│   └── prd/
│       └── Hermes_AI_OS_AWS_Enterprise_PRD_v1.0.6.md   # Locked v1.0.6 Design Baseline PRD
├── infra/
│   └── terraform/                                      # Zero-egress VPC, Aurora RLS, S3 WORM, Bedrock Guardrails
├── policies/
│   └── opa/                                            # Rego compliance-as-code (tenant isolation & 3-turn hop cap)
├── services/
│   ├── ingress_perimeter/                              # Layers 1–5: API Gateway, WAF, OTel PII scrubber, KMS Vault
│   ├── predictive_router/                              # Layers 6–7: In-process ONNX routers & Tier-0 STP evaluator
│   ├── agent_orchestrator/                             # Layers 8–15: LangGraph supervisor, Bedrock & Cohere Rerank
│   └── governance_audit/                               # Layers 16–19: Grounding gate, Step Functions HITL & WORM signer
└── evals/                                              # N = 1,500 static Golden CI suite & Profile C shadow runner
```

---

## Governance & Traceability

* **Baseline Document:** [`docs/prd/Hermes_AI_OS_AWS_Enterprise_PRD_v1.0.6.md`](docs/prd/Hermes_AI_OS_AWS_Enterprise_PRD_v1.0.6.md)
* **Program & Delivery Governance:** Managed via **Jira Product Discovery + Jira + GitHub** across Product Management (`PO-1..PO-5`), Lead Solutions Architecture, SR 11-7 MRM (`D-1..D-9`), and embedded **Forward Deployed AI Engineering (FDE)** tracks.
* **Change Control:** `main` is protected. Any post-baseline modification requires a Pull Request, architecture/MRM gate review, and an updated entry in **Section 17 (Document Control)**.
