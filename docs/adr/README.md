# Hermes AI OS — Consolidated Architecture Decision Record (ADR) Index

| ADR | Decision Title | Domain / Ref | Status |
| :--- | :--- | :--- | :--- |
| [ADR-01](./ADR-01-aurora-serverless-v2-pg16-pgvector-rls.md) | Aurora Serverless v2 PG 16.16 + pgvector 1.0.0 + FORCE RLS | Infra (Plan §6.2) | **Approved** |
| [ADR-02](./ADR-02-valkey-tls-kms-tenant-semantic-cache.md) | Amazon ElastiCache Valkey TLS/KMS Tenant-Prefixed Cache | Infra (Plan §6.2) | **Approved** |
| [ADR-03](./ADR-03-zero-egress-vpc-20-privatelink-endpoints.md) | Zero-Egress VPC with 20 Mandatory PrivateLink Endpoints + S3 Gateway | Infra / CR-2 | **Reconciled** |
| [ADR-04](./ADR-04-ecs-fargate-onnx-bedrock-mode-b-kms.md) | ECS Fargate In-VPC ONNX (L6) + Bedrock Mode B + Customer-Managed KMS | Infra (Plan §6.2) | **Approved** |
| [ADR-05](./ADR-05-three-band-risk-and-canary-abort-gates.md) | 4-Stage Progressive Canary (10->25->50->100%) & Automated Rollback Gates | Governance / CR-4 | **Reconciled** |
| [ADR-06](./ADR-06-hitl-task-token-wipe-and-sar-rls.md) | <=15m HITL Task-Token Wipe & RESTRICTIVE SAR RLS Isolation | Security / CR-1 | **Reconciled** |
| [ADR-07](./ADR-07-worm-lock-and-outbox-immutability.md) | S3 Object Lock WORM (D-6) & Sealed decision_outbox Immutability Trigger | Compliance / CR-1 | **Reconciled** |
| [ADR-08](./ADR-08-private-corp-idp-oidc-zero-cognito.md) | Private Corporate OIDC/SAML 2.0 IdP + Hardware MFA (Zero Cognito) | Identity / CR-3 | **Reconciled** |
| [ADR-09](./ADR-09-hitl-dual-control-and-escalation-lineage.md) | DB-Enforced Maker-Checker Dual Control & Monotonic Escalation Lineage | Governance / CR-1 | **Reconciled** |
| [ADR-10](./ADR-10-ai-dlc-software-factory-and-jev-control-plane.md) | AI-DLC Methodology, Software Factory, Jev CI Supervisor, SDD & MCP/A2A Controls | SDLC / Gate D-10 | **Proposed** |
