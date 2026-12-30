# ADR-08: Private Corporate OIDC/SAML 2.0 IdP + Hardware MFA (Zero Cognito)

* **Status:** Reconciled
* **Domain / Reference:** Identity / CR-3
* **Baseline:** Hermes AI OS PRD v1.0.7 / Implementation Plan Rev 1.7

## Decision & Governance Rationale
Maintains strict zero-egress AWS VPC isolation, PostgreSQL 16.16 tenant/SAR RLS enforcement, SR 11-7 MRM auditability, and deterministic policy gating.
