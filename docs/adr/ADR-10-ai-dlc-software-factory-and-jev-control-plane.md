# ADR-10: AI-DLC Methodology, Agentic Software Factory & Jev Semantic Control Plane

* **Status:** Proposed (Technically Reconciled for PRD v1.0.7 §15.4 / Gate D-10)
* **Date:** December 22, 2026
* **Owner:** Karuppiah Chidambaram (Principal Enterprise Architect / AI Platform Product Owner)
* **Deciders:** Principal Enterprise Architect (`HGD-10`), CISO (`HGD-11`), Model Risk Management Lead (`HGD-13`)
* **Related Artifacts:** `Hermes_AI_OS_AWS_Enterprise_PRD_v1.0.7.md` (§2.2, §3.7.2, §15.4, §16), `ci-bedrock-eval-gate.yaml`, `factory_supervisor/jev_ci_supervisor.py`

---

## 1. Context & Problem Statement
Hermes AI OS requires rapid, iterative delivery of infrastructure-as-code (`infra/terraform/`), OPA policies (`policies/opa/`), database migrations (`migrations/`), and compliance test suites (`tests/security/`) across a 16-week enterprise roadmap. Relying solely on ad-hoc LLM code generation introduces architectural drift, inconsistent test coverage, and expensive frontier-model PR review bottlenecks, while exposing production banking workloads to external SaaS LLM APIs would violate our Zero-Egress AWS PrivateLink invariant (`ADR-03`).

## 2. Decision
We adopt the **AI-Driven Development Life Cycle (AI-DLC)** operationalized through a three-tier **Agentic AI Software Factory** (`factory_supervisor/`) for engineering delivery, strictly decoupled from the live zero-egress production runtime:

1. **AI-DLC Lifecycle Governance (`Inception -> Construction -> Operations`):**
   * **Inception:** Human-led specification elaboration locks PRD requirements, ADRs, and `aidlc_gate_contracts.yaml` before code synthesis.
   * **Construction:** Autonomous coding workers generate code, Terraform, and pytest suites in ephemeral sandboxes using synthetic data only.
   * **Operations:** Continuous CI and production telemetry feed drift and regression signals back into the backlog.
2. **Jev as System One Semantic Supervisor (CI Control Plane):**
   * Integrate **Jev** (`Choice`, `Score`, and `Noul` calibrated probability primitives) inside `factory_supervisor/jev_ci_supervisor.py` and `.github/workflows/ci-bedrock-eval-gate.yaml` to evaluate PR blast radius, detect coding-agent loops (`worker_stuck`), and score test-to-spec completeness (`tests_sufficient`) in `< 500 ms`.
3. **Deterministic Authority & Zero-Egress Runtime Isolation (Gate D-10):**
   * Jev acts strictly as an advisory semantic sensor; deterministic OPA Rego policies, PostgreSQL 16 RLS test suites, and human approvers retain sole merge/release authority.
   * Production runtime routing (Layer 8 `predictive_router`) remains 100% self-hosted in-VPC ONNX. Any live runtime use of Jev requires **Gate D-10** (private VPC/PrivateLink deployment + SR 11-7 MRM validation).

## 3. Alternatives Considered
* **Frontier LLM Judge for Every PR Review:** Rejected due to high latency, non-deterministic prose outputs, and token cost overhead on routine commits.
* **Direct Runtime Calls to External Jev SaaS Endpoint:** Rejected for production data paths because external egress violates `ADR-03` (Zero-Egress VPC) and banking data residency controls.

## 4. Consequences & Guardrails
* **Positive:** Sub-500ms calibrated CI triage, deterministic enforcement of PRD-to-code traceability, and zero exposure of production/BSA/AML data to external SDLC tooling.
* **Guardrails:** Synthetic-only inputs in CI workers; `Gate D-10` hard lock preventing runtime production traffic to Jev until private VPC hosting and MRM sign-off are completed.
