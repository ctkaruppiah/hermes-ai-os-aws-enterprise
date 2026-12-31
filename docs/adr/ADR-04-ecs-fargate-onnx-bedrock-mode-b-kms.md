# ADR-04: ECS Fargate In-VPC ONNX (L6) + Bedrock Mode B + Customer-Managed KMS

* **Status:** Approved
* **Domain / Reference:** Infra (Plan §6.2)
* **Baseline:** Hermes AI OS PRD v1.0.7 / Implementation Plan Rev 1.7

## Decision & Governance Rationale
Maintains strict zero-egress AWS VPC isolation, PostgreSQL 16.16 tenant/SAR RLS enforcement, SR 11-7 MRM auditability, and deterministic policy gating.
