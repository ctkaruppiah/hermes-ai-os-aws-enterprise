# ADR-05: 4-Stage Progressive Canary (10->25->50->100%) & Automated Rollback Gates

* **Status:** Reconciled
* **Domain / Reference:** Governance / CR-4
* **Baseline:** Hermes AI OS PRD v1.0.7 / Implementation Plan Rev 1.7

## Decision & Governance Rationale
Maintains strict zero-egress AWS VPC isolation, PostgreSQL 16.16 tenant/SAR RLS enforcement, SR 11-7 MRM auditability, and deterministic policy gating.
