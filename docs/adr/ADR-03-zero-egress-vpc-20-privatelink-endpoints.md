# ADR-03: Zero-Egress VPC with 20 Mandatory PrivateLink Endpoints + S3 Gateway

* **Status:** Reconciled
* **Domain / Reference:** Infra / CR-2
* **Baseline:** Hermes AI OS PRD v1.0.7 / Implementation Plan Rev 1.7

## Decision & Governance Rationale
Maintains strict zero-egress AWS VPC isolation, PostgreSQL 16.16 tenant/SAR RLS enforcement, SR 11-7 MRM auditability, and deterministic policy gating.
