<div style="background-color:#161B22; border-left:4px solid #58A6FF; padding:14px 18px; border-radius:6px; margin:14px 0; font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif; color:#E6EDF3; font-size:13.5px; line-height:1.55;">
<div style="font-size:12px; font-weight:700; letter-spacing:0.8px; color:#58A6FF; text-transform:uppercase; margin-bottom:6px;">🟦 ENTERPRISE AI GOVERNANCE & MODEL ROUTING SPECIFICATION</div>
<div style="font-size:22px; font-weight:700; color:#FFFFFF; margin:4px 0 10px 0;">Hermes AI OS — AWS Enterprise Production Blueprint (PRD v1.0.7)</div>
<strong style="color:#D29922;">Legal Designation & Trademark Disclaimer:</strong> The term <strong>"Hermes AI OS"</strong> is used exclusively as an internal product and reference-architecture code name for portfolio, validation, and system-design purposes. This document is not a public trademark claim or a commercial product offering. All references to system nodes, AWS resource topologies, and infrastructure layers describe a no-public-Internet enterprise reference blueprint.
</div>

<div style="background-color:#161B22; border:1px solid #30363D; border-radius:6px; padding:14px 18px; margin:14px 0; font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif; font-size:13.5px; color:#E6EDF3;">
<div style="margin-bottom:6px;"><strong style="color:#58A6FF;"> 📘DOCUMENT VERSION: v1.0.7 - AWS-ENTERPRISE-BASELINE</strong> <br>&nbsp;<span style="background-color:#23863633; color:#3FB950; border:1px solid #3FB950; padding:2px 8px; border-radius:4px; font-family:monospace; font-weight:700;"> REFERENCE RELEASE 1.0/1.5 DESIGN BASELINE &bull; SANDBOX SECURITY VERIFIED 32/32  &bull; PENDING HGD-01..HGD-13 &bull; DEC 31, 2026</span></div>

<div style="margin-bottom:6px;"><strong style="color:#8B949E;">PRODUCT OWNER:</strong> &nbsp;<span style="color:#E6EDF3; font-weight:600;">Karuppiah Chidambaram — Principal AI / Model Product Manager</span></div>
<div style="margin-bottom:6px;"><strong style="color:#8B949E;">TARGET PLATFORM:</strong> &nbsp;<span style="color:#A371F7; font-weight:600;">AWS Private VPC — No Public Internet Ingress/Egress (Bedrock · SageMaker Model Registry · Aurora pgvector · S3 Object Lock · Step Functions · SQS FIFO)</span></div>
<div style="margin-bottom:6px;"><strong style="color:#8B949E;">SECURITY POSTURE:</strong> &nbsp;<span style="color:#3FB950; font-weight:600;">Zero-Trust PrivateLink Perimeter · Control mapping toward FinCEN / BSA, SEC Rule 17a-4(f) and SOC 2 criteria — no regulatory compliance or attestation is claimed (§9.1.1)</span></div>

<div><strong style="color:#8B949E;">DOCUMENT STATUS:</strong> &nbsp;<span style="color:#D29922; font-weight:600;">Reference design — targets marked "proposed" are hypotheses to be validated in the MVP, not measured results</span></div>
</div>

<blockquote style="border-left:4px solid #58A6FF; background-color:#161B22; padding:12px 16px; margin:12px 0; border-radius:4px; color:#C9D1D9; font-size:13.5px; line-height:1.55;">
  <strong style="color:#58A6FF;">📘 RELEASE BASELINE NOTE (V1.0.7)</strong><br>
  Engine Runtime Semantic Version: <code>1.0.7-AWS</code> | PRD Specification Version: <code>1.0.7</code> (Will supersede v1.0.6 upon Week 0 governance sign-off; change log &amp; review traceability in &sect;17).<br>
  <strong>Baseline Approvers:</strong> Product Owner (Architecture &amp; Scope Sign-Off), Lead Solutions Architect (Technical Sign-Off); MRM Lead, CISO, BSA/AML Officer &amp; FinOps Sign-Offs gated to Week 0 / Phase 1–6 exit criteria.<br>
  Open decisions gating live production, Release 2.0 &amp; post-Release 2.0 runtime routing: <code>D-1</code>, <code>D-3</code>, <code>D-4</code>, <code>D-6</code> to <code>D-10</code> (owner &amp; gate schedule in &sect;13.4).
  Establishes the greenfield AWS-native, VPC-isolated AI Model Governance &amp; Agentic Control Plane engineered for regulated financial-compliance workflows, predictive multi-model routing economics, and automated <code>&ge; 0.90</code> faithfulness evaluation gates.
</blockquote>




<h3 style="color:#58A6FF;border-left:4px solid #58A6FF;padding-left:10px;">🟦 Visual Legend — Color Semantics Used Throughout This Document</h3>

| Visual Role | Hex Code | Meaning in Document |
| :--- | :---: | :--- |
| 🟦 **Electric Blue** | `#58A6FF` | System architecture, AWS infrastructure, and core governance invariants |
| 🟥 **Crimson Red** | `#F85149` | Problem space, asymmetric loss (`15x`), security threats, and hard release blocks |
| 🟩 **Emerald Green** | `#3FB950` | Success metrics (KPIs), cost savings (`40–60%`), and passing evaluation gates (`>= 0.90`) |
| 🟪 **Royal Purple** | `#A371F7` | Model PM core: predictive routing, token economics, and golden datasets |
| 🟧 **Amber Gold** | `#D29922` | Human-in-the-loop (L16 HITL Gateway), warnings, and SLA escalation thresholds |


<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#58A6FF; border-left:4px solid #58A6FF; padding-left:10px; margin-top:0; margin-bottom:14px; font-size:16px;">🟦 Table of Contents</h3>
  <table style="width:100%; border-collapse:collapse; font-size:13.5px; color:#C9D1D9;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;">
        <th style="width:60px; text-align:center; padding:10px; color:#58A6FF; font-weight:700;">&sect;</th>
        <th style="text-align:left; padding:10px; color:#58A6FF; font-weight:700;">Section</th>
      </tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #21262D;">
        <td style="text-align:center; padding:8px 10px;"><a href="#s1" style="color:#58A6FF; font-weight:700; text-decoration:none; font-family:monospace;">1</a></td>
        <td style="padding:8px 10px;"><a href="#s1" style="color:#E6EDF3; text-decoration:none;">Executive Product Vision, Problem Thesis &amp; Success Metrics</a></td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244;">
        <td style="text-align:center; padding:8px 10px;"><a href="#s2" style="color:#58A6FF; font-weight:700; text-decoration:none; font-family:monospace;">2</a></td>
        <td style="padding:8px 10px;"><a href="#s2" style="color:#E6EDF3; text-decoration:none;">System Architecture: The AWS 19-Layer Governance Kernel</a></td>
      </tr>
      <tr style="border-bottom:1px solid #21262D;">
        <td style="text-align:center; padding:8px 10px;"><a href="#s3" style="color:#58A6FF; font-weight:700; text-decoration:none; font-family:monospace;">3</a></td>
        <td style="padding:8px 10px;"><a href="#s3" style="color:#E6EDF3; text-decoration:none;">Model Product Strategy: Predictive Routing, Token Economics &amp; Model Lifecycle</a></td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244;">
        <td style="text-align:center; padding:8px 10px;"><a href="#s4" style="color:#58A6FF; font-weight:700; text-decoration:none; font-family:monospace;">4</a></td>
        <td style="padding:8px 10px;"><a href="#s4" style="color:#E6EDF3; text-decoration:none;">Evaluation Harness (&quot;Evals as the PRD&quot;) &amp; Buildable MVP Scope</a></td>
      </tr>
      <tr style="border-bottom:1px solid #21262D;">
        <td style="text-align:center; padding:8px 10px;"><a href="#s5" style="color:#58A6FF; font-weight:700; text-decoration:none; font-family:monospace;">5</a></td>
        <td style="padding:8px 10px;"><a href="#s5" style="color:#E6EDF3; text-decoration:none;">Data Architecture &amp; Multi-Tenant Storage Invariant</a></td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244;">
        <td style="text-align:center; padding:8px 10px;"><a href="#s6" style="color:#58A6FF; font-weight:700; text-decoration:none; font-family:monospace;">6</a></td>
        <td style="padding:8px 10px;"><a href="#s6" style="color:#E6EDF3; text-decoration:none;">No-Public-Internet VPC Security &amp; Immutable Compliance Ledger</a></td>
      </tr>
      <tr style="border-bottom:1px solid #21262D;">
        <td style="text-align:center; padding:8px 10px;"><a href="#s7" style="color:#58A6FF; font-weight:700; text-decoration:none; font-family:monospace;">7</a></td>
        <td style="padding:8px 10px;"><a href="#s7" style="color:#E6EDF3; text-decoration:none;">Reliability, Shadow Deployment &amp; Fallback SLAs</a></td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244;">
        <td style="text-align:center; padding:8px 10px;"><a href="#s8" style="color:#58A6FF; font-weight:700; text-decoration:none; font-family:monospace;">8</a></td>
        <td style="padding:8px 10px;"><a href="#s8" style="color:#E6EDF3; text-decoration:none;">API Interface &amp; Integration Contract</a></td>
      </tr>
      <tr style="border-bottom:1px solid #21262D;">
        <td style="text-align:center; padding:8px 10px;"><a href="#s9" style="color:#58A6FF; font-weight:700; text-decoration:none; font-family:monospace;">9</a></td>
        <td style="padding:8px 10px;"><a href="#s9" style="color:#E6EDF3; text-decoration:none;">Regulatory Compliance &amp; Model Risk Governance Matrix</a></td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244;">
        <td style="text-align:center; padding:8px 10px;"><a href="#s10" style="color:#58A6FF; font-weight:700; text-decoration:none; font-family:monospace;">10</a></td>
        <td style="padding:8px 10px;"><a href="#s10" style="color:#E6EDF3; text-decoration:none;">Phased Execution Roadmap &amp; Enterprise Go-to-Market Plan</a></td>
      </tr>
      <tr style="border-bottom:1px solid #21262D;">
        <td style="text-align:center; padding:8px 10px;"><a href="#s11" style="color:#58A6FF; font-weight:700; text-decoration:none; font-family:monospace;">11</a></td>
        <td style="padding:8px 10px;"><a href="#s11" style="color:#E6EDF3; text-decoration:none;">AWS Well-Architected Framework Alignment</a></td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244;">
        <td style="text-align:center; padding:8px 10px;"><a href="#s12" style="color:#58A6FF; font-weight:700; text-decoration:none; font-family:monospace;">12</a></td>
        <td style="padding:8px 10px;"><a href="#s12" style="color:#E6EDF3; text-decoration:none;">Risk Register &amp; Mitigations</a></td>
      </tr>
      <tr style="border-bottom:1px solid #21262D;">
        <td style="text-align:center; padding:8px 10px;"><a href="#s13" style="color:#58A6FF; font-weight:700; text-decoration:none; font-family:monospace;">13</a></td>
        <td style="padding:8px 10px;"><a href="#s13" style="color:#E6EDF3; text-decoration:none;">Assumptions, Non-Goals, Dependencies &amp; Open Decisions</a></td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244;">
        <td style="text-align:center; padding:8px 10px;"><a href="#s14" style="color:#58A6FF; font-weight:700; text-decoration:none; font-family:monospace;">14</a></td>
        <td style="padding:8px 10px;"><a href="#s14" style="color:#E6EDF3; text-decoration:none;">Stakeholders &amp; RACI</a></td>
      </tr>
      <tr>
        <td style="text-align:center; padding:8px 10px;"><a href="#s15" style="color:#58A6FF; font-weight:700; text-decoration:none; font-family:monospace;">15</a></td>
        <td style="padding:8px 10px;"><a href="#s15" style="color:#E6EDF3; text-decoration:none;">Canonical AWS Monorepo Directory Tree &amp; Service File Paths</a></td>
      </tr>
      <tr style="background-color:#161B2244;">
     <td style="text-align:center; padding:8px 10px;"><a href="#s16" style="color:#58A6FF; font-weight:700; text-decoration:none; font-family:monospace;">16</a></td>
     <td style="padding:8px 10px;"><a href="#s16" style="color:#E6EDF3; text-decoration:none;">Enterprise Glossary, Acronyms &amp; Domain Terminology</a></td>
   </tr>
      <tr style="border-bottom:1px solid #21262D;">
        <td style="text-align:center; padding:8px 10px;"><a href="#s17" style="color:#58A6FF; font-weight:700; text-decoration:none; font-family:monospace;">17</a></td>
        <td style="padding:8px 10px;"><a href="#s17" style="color:#E6EDF3; text-decoration:none;">Document Control: v1.0.7 Change Log, Issue Traceability &amp; Reviewer Comments</a></td>
      </tr>
    </tbody>
  </table>
</div>



<h2 id="s1" style="color:#58A6FF;border-bottom:2px solid #58A6FF;padding-bottom:6px;margin-top:28px;">🟦 1. Executive Product Vision, Problem Thesis & Success Metrics</h2>

  <div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-bottom:14px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#58A6FF; border-left:4px solid #58A6FF; padding-left:10px; margin-top:0; margin-bottom:12px; font-size:16px;">📄 1.0 Executive Abstract &amp; Core Vision</h3>

  <div style="background-color:#161B22; border:1px solid #30363D; border-left:4px solid #58A6FF; border-radius:6px; padding:14px 16px; margin-bottom:12px; color:#C9D1D9; font-size:13.5px; line-height:1.65;">
    Autonomous generative AI agents hold transformative potential for financial compliance and transaction screening, yet enterprise deployment inside Tier-1 banks remains blocked by <strong style="color:#F85149;">unbounded hallucination risk, cross-tenant memory leakage, and prohibitive frontier-model unit costs</strong>. This Product Requirements Document specifies <strong style="color:#58A6FF;">Hermes AI OS (v1.0.7)</strong>, a no-public-Internet, multi-tenant <strong style="color:#58A6FF;">AWS Governance &amp; Orchestration Kernel</strong> architected with governance controls designed to support institutional SR 11-7 model-risk workflows (no regulatory compliance or attestation is claimed prior to institutional validation). Built atop a unified 19-layer AWS PrivateLink architecture, the platform dynamically orchestrates real-time payment screening (<strong style="color:#58A6FF;">Profile A: Hermes-Guard</strong>) alongside human-in-the-loop investigative SAR and KYC synthesis (<strong style="color:#A371F7;">Profile B: Hermes-Scribe</strong>) without exposing unmasked PII or raw ledger data outside the bank's VPC perimeter.
  </div>

  <div style="background-color:#161B22; border:1px solid #30363D; border-left:4px solid #3FB950; border-radius:6px; padding:14px 16px; color:#C9D1D9; font-size:13.5px; line-height:1.65;">
    By consolidating vector retrieval, relational metadata, and LangGraph state checkpoints into a single partitioned <strong style="color:#3FB950;">Amazon Aurora PostgreSQL (pgvector + RLS)</strong> storage invariant, Hermes eliminates distributed database sprawl while enforcing deterministic tenant isolation. Traffic is governed by a <strong style="color:#D29922;">sub-18ms predictive complexity router</strong> and Express Step Functions Straight-Through Processing (STP) lanes that slash blended inference spend by <strong style="color:#3FB950;">40%&ndash;60%</strong>. Crucially, every response must clear an inline faithfulness bar of <strong style="color:#3FB950;">&gt;= 0.90</strong> via <strong style="color:#58A6FF;">Amazon Bedrock Guardrails</strong> before release or <strong style="color:#D29922;">L16 HITL Gateway</strong> escalation, while an asynchronous shadow lab (<strong style="color:#3FB950;">Profile C: Hermes-Sim</strong>) continuously validates model upgrades against adversarial datasets and seals every decision in a retention-configurable (7-year default) <strong style="color:#58A6FF;">S3 Object Lock</strong> audit ledger.
  </div>
</div>

<div style="background-color:#161B22; border-left:4px solid #3FB950; border-radius:6px; padding:12px 16px; margin:12px 0 16px 0; color:#E6EDF3; font-size:13.5px; line-height:1.55;">
  <strong style="color:#3FB950;">Committed Baseline Scope vs. Deferred Release 2.0 Scope (C-7):</strong> <strong style="color:#58A6FF;">Hermes-Scribe</strong> (asynchronous SAR/KYC investigation co-pilot, Profile B) paired with <strong style="color:#79C0FF;">Hermes-Sim</strong> (Dark Shadow validation, Profile C) and the <strong style="color:#A371F7;">Layer 16 HITL Gateway</strong> is the <strong>sole committed scope</strong> of this Release 1.0 / 1.5 design baseline; real-time payment screening (<strong style="color:#D29922;">Hermes-Guard, 450 ms Profile A SLA</strong>) is explicitly out of scope for Release 1.0 / 1.5 and deferred to uncommitted Phase 4 / Release 2.0 contingent planning (&sect;10.1, Table 10.1-A).
</div>

<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-bottom:14px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#58A6FF; border-left:4px solid #58A6FF; padding-left:10px; margin-top:0; margin-bottom:12px; font-size:16px;">🟦 1.1 Enterprise Problem Statement, Market Opportunity &amp; Product Vision</h3>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:10px;">
    Financial institutions face an <strong style="color:#F85149;">asymmetric risk-and-economics bottleneck</strong> when scaling generative AI: a single missed sanctions hit or ungrounded regulatory filing carries <strong style="color:#F85149;">15&times; higher loss severity</strong> than a false alarm, yet routing every alert through frontier reasoning models makes unit costs unsustainable. <strong style="color:#58A6FF;">Hermes AI OS</strong> resolves this tension by functioning as an enterprise-grade <strong style="color:#58A6FF;">AWS Governance Kernel</strong>:
  </p>
  <ul style="color:#C9D1D9; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:0; padding-left:20px;">
    <li style="margin-bottom:4px;"><strong style="color:#3FB950;">Cost-Optimal Intelligence:</strong> Dynamically pairs deterministic rules, semantic caching, and predictive model routing to slash blended inference spend by <strong style="color:#3FB950;">40%&ndash;60%</strong> without sacrificing recall.</li>
    <li style="margin-bottom:4px;"><strong style="color:#58A6FF;">Zero-Trust Regulatory Compliance:</strong> Enforces <strong style="color:#58A6FF;">KMS PII tokenization</strong>, <strong style="color:#58A6FF;">Aurora PostgreSQL RLS</strong>, and <strong style="color:#58A6FF;">S3 Object Lock (7-year default, configurable)</strong> auditability natively inside a no-public-Internet AWS VPC.</li>
    <li><strong style="color:#D29922;">Bounded Autonomy:</strong> Replaces open-ended agent experimentation with <code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">&gt;= 0.90</code> inline faithfulness gates and seamless <strong style="color:#D29922;">L16 HITL Gateway</strong> human escalation.</li>
  </ul>
</div>

<div style="background-color:#161B22; border-left:4px solid #F85149; padding:14px 18px; border-radius:6px; margin:14px 0; font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif; color:#E6EDF3; font-size:13.5px; line-height:1.55;">


<div style="font-size:12px; font-weight:700; letter-spacing:0.8px; color:#F85149; text-transform:uppercase; margin-bottom:6px;">🟥 CORE ENTERPRISE BLOCKER</div>
Generative AI pilots in regulated banking frequently stall before production because raw foundation-model APIs lack <strong>deterministic cost governance, hallucination circuit breakers, cryptographic tenant isolation, and multi-year regulatory auditability</strong>. <span style="color:#8B949E;">(Qualitative thesis — see Assumption A-1 in §13; no unsourced industry statistic is asserted.)</span>
</div>

Financial institutions scaling AI across **BSA/AML Suspicious Activity Report (SAR) triage**, **cross-border wire sanctions screening**, and **wealth compliance advisory** encounter four structural failure modes that traditional software PRDs fail to address:

1. **<span style="color:#F85149;font-weight:700;">Runaway Token & Inference Spend:</span>** Routing routine classification and extraction prompts to flagship reasoning LLMs inflates inference spend by **3x–5x** without improving task accuracy, eroding unit margins at enterprise transaction volume.
2. **<span style="color:#F85149;font-weight:700;">Unbounded Hallucination & Probabilistic Drift:</span>** Standard RAG workflows lack automated grounding checks, risking regulatory enforcement when models fabricate statutory citations or drift across model checkpoints.
3. **<span style="color:#F85149;font-weight:700;">Data Egress & Multi-Tenant Leakage:</span>** Transmitting customer PII over public endpoints, or relying solely on application-layer filters in shared vector databases, violates banking data-residency and GLBA Safeguards mandates.
4. **<span style="color:#F85149;font-weight:700;">Non-Auditable Black-Box Decisions:</span>** Federal examiners (Federal Reserve SR 11-7, OCC, FINRA, FinCEN) require immutable cryptographic proof of *which* model version, prompt template, routing threshold, and retrieved evidence produced a decision. Hermes retains this lineage for **7 years** (design standard; see Assumption A-5 on how this relates to SEC 17a-4 / BSA retention baselines).

**The Product Solution — Hermes AI OS (AWS Enterprise Edition):**
An <strong style="color:#58A6FF;">AWS-native Model Governance & Agentic Control Plane</strong> deployed inside a no-public-Internet Amazon VPC. Hermes operationalizes a **Model PM first-principles architecture**: foundation models are managed, tiered compute assets — routine queries go to deterministic rules or micro-models; <strong style="color:#58A6FF;">Amazon Bedrock Guardrails</strong> and <code style="color:#3FB950;background:#161B22;padding:1px 5px;border-radius:4px;">&gt;= 0.90</code> faithfulness gates run before any response is released; tenant data is isolated via <strong style="color:#58A6FF;">Amazon Aurora PostgreSQL Row-Level Security (RLS)</strong>; and every decision is sealed in <strong style="color:#58A6FF;">Amazon S3 Object Lock (Compliance Mode)</strong>.


<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-top:14px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#3FB950; border-left:4px solid #3FB950; padding-left:10px; margin-top:0; margin-bottom:10px; font-size:16px;">🟩 1.1.1 Executive Business Case: Why a Tier-1 Bank Adopts Hermes AI OS</h3>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:12px;">
    For a Chief Information Officer (CIO) or Chief Risk Officer (CRO), <strong style="color:#58A6FF;">Hermes AI OS</strong> converts generative AI from an unapproved regulatory liability into a measurable operational P&amp;L lever—compressing compliance triage costs, audit preparation cycles, and <strong style="color:#3FB950;">SR 11-7</strong> model validation timelines:
  </p>
  <h4 style="color:#3FB950; margin-top:0; margin-bottom:8px; font-size:14.5px;">📋 Table 1.1-A &mdash; Executive CIO / CRO Business Outcomes Scorecard (Current State vs. Hermes AI OS)</h4>

  <p style="color:#C9D1D9; font-size:13px; line-height:1.55; margin-top:4px; margin-bottom:10px;">
  Quantifies the baseline operational bottlenecks of legacy rule-based screening and unrouted LLM pilots against the target enterprise outcomes delivered by <strong style="color:#58A6FF;">Hermes AI OS</strong> across compliance efficiency, audit readiness, inference unit cost, and <strong style="color:#3FB950;">SR 11-7</strong> validation speed:
</p>

  <table style="width:100%; border-collapse:collapse; font-size:13.5px; color:#C9D1D9; line-height:1.5;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;">
        <th style="width:28%; text-align:left; padding:10px; color:#58A6FF; font-weight:700;">Business KPI</th>
        <th style="width:32%; text-align:left; padding:10px; color:#F85149; font-weight:700;">Current State (Legacy / Unrouted)</th>
        <th style="width:40%; text-align:left; padding:10px; color:#3FB950; font-weight:700;">With Hermes AI OS (Target)</th>
      </tr>
    </thead>
    <tbody>
        <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:10px; color:#E6EDF3; font-weight:700;">False-Positive Deflection &amp; SAVR<br><span style="font-weight:400; color:#8B949E; font-size:11.5px;">(Unvalidated PO Target &bull; C-5)</span></td>
        <td style="padding:10px; color:#F85149;">85%+ manual false-positive noise (Assumption A-2 in &sect;13.1; ~12&ndash;15% true-positive yield)</td>
        <td style="padding:10px; color:#3FB950; font-weight:600;">SAVR &ge; 78% (&le; 22% total alerts escalated to L16 HITL), partitioned into 50&ndash;60% Tier-0 auto-closed FPs (Release 2.0) + 18&ndash;28% Tier-2 Scribe-assisted dispositions (Release 1.5), deflecting ~88&ndash;92% of baseline FP noise</td>
      </tr>
        <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:10px; color:#E6EDF3; font-weight:700;">Regulatory Audit Preparation</td>
        <td style="padding:10px; color:#F85149;">Weeks of manual log &amp; lineage assembly</td>
        <td style="padding:10px; color:#3FB950; font-weight:600;">Hours via automated S3 WORM receipts &amp; Audit Manager bundles</td>
      </tr>
            <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:10px; color:#E6EDF3; font-weight:700;">All-In Compliance &amp; AI Unit Cost</td>
        <td style="padding:10px; color:#F85149;">$6,250 / 1K manual review OPEX ($6.25/case PO benchmark) + $4.80&ndash;$7.80 / 1K unrouted LLM</td>
                <td style="padding:10px; color:#3FB950; font-weight:600;">$2.79&ndash;$3.25 / 1K API reqs platform TCO at 3.0M req/mo (Release 2.0 &mdash; 42%&ndash;64% TCO savings; 69%&ndash;81% pure LLM inference savings at $1.4815 / 1K) or $25.51&ndash;$30.03 / 1K API reqs at 100K req/mo (Release 1.0 / 1.5) (excl. $13.5K/mo SRE/ModelOps support; Table 3.8.1-B); $1,404.33 / 1K reviewable alerts all-in OPEX incl. HITL labor ($1,449.33 / 1K incl. SRE/ModelOps support at 300K alerts/mo; unvalidated PO scenario, Table 3.8.1-C)</td>
       </tr>
       <tr style="vertical-align:top;">
        <td style="padding:10px; color:#E6EDF3; font-weight:700;">SR 11-7 Model Validation Cycle</td>
        <td style="padding:10px; color:#F85149;">Months of bespoke MRM documentation</td>
        <td style="padding:10px; color:#3FB950; font-weight:600;">Days via pre-packaged CI evals, Model Cards &amp; shadow telemetry</td>
      </tr>
    </tbody>
  </table>
</div>

<div style="background-color:#161B22; border-left:4px solid #58A6FF; padding:10px 14px; margin:12px 0; border-radius:4px; font-size:12.5px; color:#C9D1D9; line-height:1.5;">
  <strong style="color:#58A6FF;">Normative Amendment CR-2 (FinOps Baseline Alignment — Gate C-9):</strong>
  PrivateLink endpoint-hour baseline is updated from $240/mo to <strong style="color:#F0F6FC;">$292.00/mo</strong> (20 mandatory VPC Interface Endpoints &times; 2 AZs = 40 endpoint-AZs @ $0.01/hr &times; 730 hrs, before data processing; +$14.60/mo each for optional <code style="color:#79C0FF;">bedrock</code> control-plane or <code style="color:#79C0FF;">rolesanywhere</code>), with the $2,350/mo fixed infrastructure floor re-derived under Gate <code style="color:#79C0FF;">C-9</code>.
</div>


<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">

  <div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-bottom:14px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#58A6FF; border-left:4px solid #58A6FF; padding-left:10px; margin-top:0; margin-bottom:12px; font-size:16px;">🟦 1.2 Target Customer Hypotheses (Personas), Jobs-to-be-Done (JTBD) &amp; Core Value Propositions</h3>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:10px;">
    Deploying generative AI inside Tier-1 financial institutions fails when governance, operations, and cost controls are treated as afterthoughts. <strong style="color:#58A6FF;">Hermes AI OS</strong> is engineered around three target customer hypotheses (personas not yet validated through customer interviews; see &sect;1.9) supported by an embedded Forward Deployed AI Engineering (FDE) delivery persona—aligning regulatory sign-off, frontline analyst throughput, and predictable unit economics on a single AWS control plane:
  </p>
  <ul style="color:#C9D1D9; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:0; padding-left:20px;">
    <li style="margin-bottom:4px;"><strong style="color:#58A6FF;">Risk &amp; Governance Approvers (MRM / VP AI):</strong> Require auditable lineage, deterministic guardrails, and <strong style="color:#3FB950;">SR 11-7</strong> validation artifacts before authorizing production deployment.</li>
    <li style="margin-bottom:4px;"><strong style="color:#58A6FF;">Frontline Compliance Operators (BSA/AML Officers):</strong> Need high-precision alert triage and citation-backed <strong style="color:#D29922;">L16 HITL Gateway</strong> case packets to eliminate false-positive fatigue.</li>
    <li><strong style="color:#58A6FF;">Platform &amp; Cloud FinOps Architects:</strong> Demand strict per-tenant cost ceilings, no public Internet egress, and minimal infrastructure sprawl across <strong style="color:#58A6FF;">Amazon Bedrock</strong> and <strong style="color:#58A6FF;">Aurora PostgreSQL</strong>.</li>
  </ul>
</div>

<div style="background-color:#161B22; border-left:4px solid #3FB950; padding:10px 14px; margin:8px 0 12px 0; border-radius:6px; font-size:13px; color:#C9D1D9; line-height:1.55;">
  <strong style="color:#3FB950;">Forward Deployed AI Engineer (FDE) (Client-Embedded Integration Lead):</strong><br>
  &bull; <strong>JTBD:</strong> Adapt Hermes AI OS to tenant banking schemas, harden VPC/PrivateLink endpoints, curate tenant-specific Golden Sets (<code style="color:#58A6FF;">N = 1,500</code>), run Stage 1 Dark Shadow replay (<code style="color:#3FB950;">N &ge; 299</code>), and wire Layer 16 adapters into <strong>NICE Actimize / Oracle FCCM / ServiceNow</strong>.<br>
  &bull; <strong>Success Criteria:</strong> Zero-egress VPC deployment without exposing raw PII, reproducible <code style="color:#3FB950;">&ge; 0.90</code> faithfulness on bank-specific policies, and seamless L16 analyst workflow integration (&sect;2.4.2, &sect;4.1, &sect;10.1, &sect;10.2, &sect;15).
</div>


  <table style="width:100%; border-collapse:collapse; font-size:13.5px; color:#C9D1D9; line-height:1.5;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;">
        <th style="width:20%; text-align:left; padding:10px; color:#58A6FF; font-weight:700;">Persona Role</th>
        <th style="width:24%; text-align:left; padding:10px; color:#E6EDF3; font-weight:700;">Core Job-to-be-Done (JTBD)</th>
        <th style="width:26%; text-align:left; padding:10px; color:#F85149; font-weight:700;">Organizational Pain Point</th>
        <th style="width:30%; text-align:left; padding:10px; color:#3FB950; font-weight:700;">How Hermes AI OS Delivers Value</th>
      </tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:10px; color:#58A6FF; font-weight:700;">VP of AI Engineering / Model Risk (MRM)</td>
        <td style="padding:10px; color:#E6EDF3;">Approve and govern LLM workflows under SR 11-7 without blocking delivery velocity.</td>
        <td style="padding:10px; color:#F85149;">Cannot approve LLMs for regulated banking workflows without standardized eval bars and lineage.</td>
        <td style="padding:10px; color:#3FB950;">Enforces automated <code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">&gt;= 0.90</code> faithfulness release gates, PII masking, and immutable 7-year WORM decision logs.</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="padding:10px; color:#58A6FF; font-weight:700;">BSA/AML &amp; Compliance Triage Officer</td>
        <td style="padding:10px; color:#E6EDF3;">Disposition high-volume transaction alerts accurately within regulatory SLA windows.</td>
        <td style="padding:10px; color:#F85149;">Drowning in false-positive alerts (assumed <code style="color:#F85149; background:#161B22; padding:1px 5px; border-radius:4px;">&gt; 85%</code> noise — Assumption A-2) and manual policy cross-referencing.</td>
        <td style="padding:10px; color:#3FB950;">Auto-clears benign traffic via STP (<code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">&lt; 120 ms</code>) and routes high-risk cases to <strong style="color:#58A6FF;">L16 HITL Gateway</strong> with verified citations (target: <strong style="color:#3FB950;">45% (unvalidated target / hypothesis) faster triage</strong> — proposed, A-3).</td>
      </tr>
      <tr style="vertical-align:top;">
        <td style="padding:10px; color:#58A6FF; font-weight:700;">Cloud FinOps &amp; Platform Architect</td>
        <td style="padding:10px; color:#E6EDF3;">Scale AI workloads predictably while minimizing infrastructure sprawl.</td>
        <td style="padding:10px; color:#F85149;">Unpredictable monthly LLM API bills and operational sprawl across separate vector/graph clusters.</td>
        <td style="padding:10px; color:#3FB950;">Targets <strong style="color:#3FB950;">40%–60% lower blended inference cost</strong> via predictive routing and consolidates state in <strong style="color:#58A6FF;">Aurora PostgreSQL</strong> (<code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">pgvector</code>).</td>
      </tr>
    </tbody>
  </table>
</div>


<h3 style="color:#3FB950;border-left:4px solid #3FB950;padding-left:10px;">🟩 1.3 North Star Metric, Guardrail Counter-Metrics & Product KPIs</h3>

<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-bottom:14px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#58A6FF; border-left:4px solid #58A6FF; padding-left:10px; margin-top:0; margin-bottom:12px; font-size:16px;">North-Star Success Metrics &amp; Engineering Guardrails</h3>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:10px;">
    To prevent the common enterprise trap of optimizing model accuracy in isolation while breaking production latency or FinOps budgets, <strong style="color:#58A6FF;">Hermes AI OS</strong> governs every release through a balanced scorecard of <strong style="color:#3FB950;">business outcomes</strong>, <strong style="color:#A371F7;">model quality bars</strong>, and <strong style="color:#F85149;">hard operational guardrails</strong>:
  </p>
  <ul style="color:#C9D1D9; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:0; padding-left:20px;">
    <li style="margin-bottom:4px;"><strong style="color:#3FB950;">Operational &amp; FinOps Efficiency:</strong> Measures analyst triage acceleration, STP auto-clearance rate, and blended cost per 1,000 requests against fixed VPC overhead ceilings.</li>
    <li style="margin-bottom:4px;"><strong style="color:#A371F7;">Empirical Grounding &amp; Recall:</strong> Enforces strict inline faithfulness thresholds (<code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">&gt;= 0.90</code> / <code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">&gt;= 0.92</code>) and high-risk recall under asymmetric loss weighting.</li>
    <li><strong style="color:#F85149;">Non-Negotiable Safety Invariants:</strong> Treats <code style="color:#F85149; background:#161B22; padding:1px 5px; border-radius:4px;">0</code> cross-tenant RLS leaks, <code style="color:#F85149; background:#161B22; padding:1px 5px; border-radius:4px;">0</code> unmasked PII exposures in LLM/WORM logs, and strict P95 latency SLAs as hard deployment blockers.</li>
  </ul>
</div>

<p style="color:#3FB950; font-size:13px; margin-bottom:8px;"><strong>KPI Precedence Rule (Safety Over Automation):</strong> Regulatory safety metrics—<strong>High-Risk Recall (&ge; 99.0% / FNR &le; 1.0%)</strong>, <strong>Faithfulness (&ge; 0.90)</strong>, and <strong>Zero Cross-Tenant Leakage</strong>—strictly outrank automation volume (<strong>SAVR &ge; 78% (unvalidated target / hypothesis)</strong>). Escalating an ambiguous case to Layer 16 HITL is counted as a <em>safe control success</em>, never a system failure.</p>

<div style="background-color:#161B22; border-left:4px solid #3FB950; padding:14px 18px; border-radius:6px; margin:14px 0; font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif; color:#E6EDF3; font-size:13.5px; line-height:1.55;">
<div style="font-size:12px; font-weight:700; letter-spacing:0.8px; color:#3FB950; text-transform:uppercase; margin-bottom:6px;">🟩 NORTH STAR METRIC — Safe Autonomous Verification Rate (SAVR)</div>
Percentage of regulated compliance inquiries resolved autonomously with <code style="color:#3FB950;">Faithfulness &gt;= 0.90</code>, zero PII leakage, and sub-SLA latency without human rework. <strong>Target: &gt;= 78.0% SAVR (unvalidated PO planning hypothesis, C-5)</strong>, paired with a Human Escalation Rate counter-metric of <strong>&le; 22.0% (unvalidated target)</strong>. <em>v1.0.7: SAVR is a diagnostic metric; the executive outcome metric is Quality-Adjusted Cost per Correctly Resolved Case (QACRC, &sect;3.8.4), and correctly escalating a high-risk case counts as success.</em>
</div>


| <span style="color:#3FB950;">Metric Role & Category</span> | Key Performance Indicator (KPI) | <span style="color:#3FB950;">Production Target (SLA)</span> | <span style="color:#F85149;">Counter-Metric / Guardrail</span> | <span style="color:#58A6FF;">AWS Measurement Mechanism</span> |
| :--- | :--- | :---: | :--- | :--- |
| <span style="color:#3FB950;font-weight:700;"><span style="color:#3FB950;font-weight:700;">North Star (Autonomy)</span></span> | Safe Autonomous Verification Rate (SAVR) | <span style="color:#3FB950;font-weight:400;"><strong><code style="color:#3FB950;background:#161B22;padding:1px 5px;border-radius:4px;">&gt;= 78.0%</code></strong></span> | <span style="color:#F85149;font-weight:400;">Human Escalation Rate <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">&lt;= 22.0%</code></span> | <span style="color:#58A6FF;font-weight:400;">**Step Functions** + **CloudWatch Custom Metrics**</span> |
| <span style="color:#3FB950;font-weight:700;"><span style="color:#3FB950;font-weight:700;">Model Faithfulness</span></span> | Contextual Grounding & Faithfulness Score | <span style="color:#3FB950;font-weight:400;"><strong><code style="color:#3FB950;background:#161B22;padding:1px 5px;border-radius:4px;">&gt;= 0.90</code></strong> (Hard Gate)</span> | <span style="color:#F85149;font-weight:400;">Abstention Rate <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">&lt;= 8.0%</code> on valid queries</span> | <span style="color:#58A6FF;font-weight:400;"><strong style="color:#58A6FF;">Amazon Bedrock Model Evaluation</strong> + Guardrails</span> |
| <span style="color:#3FB950;font-weight:700;"><span style="color:#3FB950;font-weight:700;">Risk Classification</span></span> | Precision-Recall AUC (<code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">PR-AUC</code>) on High-Risk Triage | <span style="color:#3FB950;font-weight:400;"><strong><code style="color:#3FB950;background:#161B22;padding:1px 5px;border-radius:4px;">&gt;= 0.925</code></strong></span> | <span style="color:#F85149;font-weight:400;">False Negative Rate (<code style="color:#F85149;background:#161B22;padding:1px 5px;border-radius:4px;">FNR</code>) <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">&lt;= 1.0%</code></span> | <span style="color:#58A6FF;font-weight:400;">Golden Dataset Benchmark (<code style="color:#A371F7;background:#161B22;padding:1px 5px;border-radius:4px;">N = 1,500</code>)</span> |
| <span style="color:#3FB950;font-weight:700;"><span style="color:#A371F7;font-weight:400;">Unit Economics</span></span> | Net Blended Inference Cost Savings vs. Single-LLM | <span style="color:#3FB950;font-weight:400;"><strong><code style="color:#3FB950;background:#161B22;padding:1px 5px;border-radius:4px;">$1.4815 / 1K Inference (69%&ndash;81% Savings) &bull; $2.79&ndash;$3.25 / 1K Platform TCO at 3.0M req/mo (Mode A/B incl. L16 HITL; 42%&ndash;64% Savings; unvalidated PO planning hypothesis, C-5)</code></strong></span> | <span style="color:#F85149;font-weight:400;">Zero drop in task accuracy (<code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">&Delta; &lt;= 0.5%</code>)</span> | <span style="color:#58A6FF;font-weight:400;">Predictive Router (<code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">35%</code> STP / <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">45%</code> Micro / <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">12%</code> Tier-2 / <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">8%</code> Tier-3)</span> |
| <span style="color:#3FB950;font-weight:700;"><span style="color:#58A6FF;font-weight:700;">Speed (STP Bypass)</span></span> | Deterministic Straight-Through Processing P95 Latency | <span style="color:#3FB950;font-weight:400;"><strong><code style="color:#D29922;background:#161B22;padding:1px 5px;border-radius:4px;">&lt; 120 ms</code></strong></span> | <span style="color:#F85149;font-weight:400;">Rule False-Clear Rate <code style="color:#F85149;background:#161B22;padding:1px 5px;border-radius:4px;">= 0.00%</code></span> | <span style="color:#58A6FF;font-weight:400;"><strong style="color:#58A6FF;">AWS Step Functions Express</strong> + **ElastiCache**</span> |
| <span style="color:#3FB950;font-weight:700;"><span style="color:#58A6FF;font-weight:700;">Speed (Agentic RAG)</span></span> | Multi-Step Agentic Reasoning P95 Latency | <span style="color:#3FB950;font-weight:400;"><strong><code style="color:#D29922;background:#161B22;padding:1px 5px;border-radius:4px;">&lt; 2.5 seconds</code></strong></span> | <span style="color:#F85149;font-weight:400;">Trajectory Loop Termination <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">&lt;= 3 turns</code></span> | <span style="color:#58A6FF;font-weight:400;"><strong style="color:#58A6FF;">Amazon CloudWatch</strong> + <strong style="color:#58A6FF;">AWS X-Ray</strong></span> |
| <span style="color:#3FB950;font-weight:700;"><span style="color:#F85149;font-weight:700;">Zero-Trust Security</span></span> | PII Leakage & Cross-Tenant Isolation Failure Rate | <span style="color:#3FB950;font-weight:400;"><strong><code style="color:#F85149;background:#161B22;padding:1px 5px;border-radius:4px;">0.00%</code></strong> (Zero Tolerance)</span> | <span style="color:#F85149;font-weight:400;">Over-redaction false-block rate <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">&lt; 2.0%</code></span> | <span style="color:#58A6FF;font-weight:400;"><strong style="color:#58A6FF;">Bedrock Guardrails</strong> + <strong style="color:#58A6FF;">Aurora PostgreSQL RLS</strong></span> |
| <span style="color:#3FB950;font-weight:700;"><span style="color:#D29922;font-weight:700;">Audit Immutability</span></span> | Cryptographic Decision & Lineage Retention | <span style="color:#3FB950;font-weight:400;"><strong><code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">7 Years default</code></strong> (2,555 days; configurable by record category)</span> | <span style="color:#F85149;font-weight:400;"><code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">100%</code> SHA-256 hash verification integrity</span> | <span style="color:#58A6FF;font-weight:400;"><strong style="color:#58A6FF;">Amazon S3 with Object Lock (Compliance Mode)</strong></span> |
| <span style="color:#3FB950;font-weight:700;"><span style="color:#A371F7;font-weight:700;">Router Quality</span></span> | Under-routing rate: high-complexity / high-risk requests sent to Tier 0 or Tier 1 | <span style="color:#3FB950;font-weight:400;"><strong><code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">&lt;= 0.5%</code></strong> (proposed)</span> | <span style="color:#F85149;font-weight:400;">Over-routing leakage <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">&lt;= 10%</code> of Tier 2 spend</span> | <span style="color:#58A6FF;font-weight:400;"><strong style="color:#58A6FF;">SageMaker Model Monitor</strong> + shadow oracle (Profile C)</span> |
| <span style="color:#3FB950;font-weight:700;"><span style="color:#A371F7;font-weight:700;">Cache Efficacy</span> </span> | Tenant-scoped semantic cache hit rate | <span style="color:#3FB950;font-weight:400;"><strong><code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">&gt;= 20%</code></strong> (proposed)</span> | <span style="color:#F85149;font-weight:400;">Stale / incorrect cache-serve rate <code style="color:#F85149;background:#161B22;padding:1px 5px;border-radius:4px;">= 0.00%</code></span> | <span style="color:#58A6FF;font-weight:400;">**CloudWatch** custom metrics (ElastiCache)</span> |
| <span style="color:#3FB950;font-weight:700;"><span style="color:#D29922;font-weight:700;">HITL Quality</span> </span> | Analyst override rate and time-to-disposition on HITL escalations | <span style="color:#3FB950;font-weight:400;">Tracked; feeds Golden Set labels</span> | <span style="color:#F85149;font-weight:400;">Escalation SLA breach rate (see §7.2)</span> | <span style="color:#58A6FF;font-weight:400;"><strong style="color:#58A6FF;">L16 HITL Gateway</strong> output + **CloudWatch**</span> |

<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-top:14px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#3FB950; border-left:4px solid #3FB950; padding-left:10px; margin-top:0; margin-bottom:10px; font-size:16px;">🟩 1.3.1 Human Adoption, Analyst Trust &amp; Change Management KPIs</h3>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:12px;">
    Technical model accuracy does not translate into enterprise ROI unless frontline compliance investigators trust and actively adopt the <strong style="color:#D29922;">L16 HITL Gateway</strong> co-pilot workflow. Alongside system performance and FinOps guardrails (&sect;1.3), <strong style="color:#58A6FF;">Hermes AI OS</strong> gates General Availability (GA) on five human adoption and organizational readiness KPIs:
  </p>
  <h4 style="color:#3FB950; margin-top:0; margin-bottom:6px; font-size:14.5px;">📋 Table 1.3.1-A &mdash; Frontline Compliance Analyst Adoption &amp; Trust Scorecard</h4>
  <p style="color:#C9D1D9; font-size:13px; line-height:1.55; margin-top:0; margin-bottom:10px;">
    Defines target adoption thresholds, telemetry measurement mechanisms, and rollout stage gates across BSA/AML investigators, MRM validators, and compliance operations leads:
  </p>
  <table style="width:100%; border-collapse:collapse; font-size:13px; color:#C9D1D9; line-height:1.5; margin-bottom:12px;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;">
        <th style="width:24%; text-align:left; padding:9px; color:#58A6FF; font-weight:700;">Human Adoption KPI</th>
        <th style="width:14%; text-align:center; padding:9px; color:#3FB950; font-weight:700;">Target Bar</th>
        <th style="width:42%; text-align:left; padding:9px; color:#E6EDF3; font-weight:700;">Operational Definition &amp; Measurement Signal</th>
        <th style="width:20%; text-align:left; padding:9px; color:#D29922; font-weight:700;">Governance Gate</th>
      </tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:9px; color:#E6EDF3; font-weight:700;">1. Analyst Trust Score</td>
        <td style="text-align:center; padding:9px; color:#3FB950; font-weight:700; font-family:monospace;">&gt; 80%</td>
        <td style="padding:9px;">Percentage of investigators rating AI explainability traces (&sect;8.2.1) and source citations as &ldquo;Reliable / Audit-Defensible&rdquo; in bi-weekly in-app pulse surveys.</td>
        <td style="padding:9px;">Stage 2 &rarr; Stage 3 GTM Exit Gate (&sect;10.2)</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="padding:9px; color:#E6EDF3; font-weight:700;">2. Override Acceptance Rate</td>
        <td style="text-align:center; padding:9px; color:#3FB950; font-weight:700; font-family:monospace;">&gt; 90%</td>
        <td style="padding:9px;">Percentage of analyst-submitted overrides validated with structured reason codes and accepted into the <strong style="color:#A371F7;">Profile C</strong> golden-set flywheel (paired with <code style="color:#3FB950;">&gt; 90%</code> AI draft acceptance without major rewrite).</td>
        <td style="padding:9px;">Monthly MRM &amp; Model PM Review</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:9px; color:#E6EDF3; font-weight:700;">3. User Satisfaction (CSAT)</td>
        <td style="text-align:center; padding:9px; color:#3FB950; font-weight:700; font-family:monospace;">&gt; 4.2 / 5.0</td>
        <td style="padding:9px;">Composite post-disposition CSAT score measuring <strong style="color:#D29922;">L16 HITL Gateway</strong> triage UI responsiveness, re-hydrated entity clarity, and SAR draft coherence.</td>
        <td style="padding:9px;">Stage 2 Pilot Exit &amp; Quarterly OKR</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="padding:9px; color:#E6EDF3; font-weight:700;">4. Training Completion</td>
        <td style="text-align:center; padding:9px; color:#3FB950; font-weight:700; font-family:monospace;">100%</td>
        <td style="padding:9px;">Mandatory completion of AI Governance, Automation-Bias Prevention, and HITL Maker-Checker certification prior to granting analyst IAM portal access.</td>
        <td style="padding:9px;">Hard Pre-Access IAM Prerequisite</td>
      </tr>
      <tr style="vertical-align:top;">
        <td style="padding:9px; color:#E6EDF3; font-weight:700;">5. Active Workflow Adoption Rate</td>
              <td style="text-align:center; padding:9px; color:#3FB950; font-weight:700; font-family:monospace;">&gt; 75% <br><span style="font-size:11px; font-weight:400; color:#8B949E;">(unvalidated target)</span></td>
        <td style="padding:9px;">Percentage of eligible AML/SAR alerts completed using <strong style="color:#A371F7;">Hermes-Scribe</strong> assisted packets rather than reverting to legacy manual investigation screens within 60 days of launch.</td>
        <td style="padding:9px;">GA + 60-Day Business Value Audit</td>
      </tr>
    </tbody>
  </table>
</div>

<div style="background-color:#161B22; border-left:4px solid #58A6FF; padding:10px 14px; margin:12px 0; border-radius:4px; font-size:12.5px; color:#C9D1D9; line-height:1.5;">
  <strong style="color:#58A6FF;">Normative Amendment CR-2 (FinOps Baseline Alignment — Gate C-9):</strong>
  PrivateLink endpoint-hour baseline is updated from $240/mo to <strong style="color:#F0F6FC;">$292.00/mo</strong> (20 mandatory VPC Interface Endpoints &times; 2 AZs = 40 endpoint-AZs @ $0.01/hr &times; 730 hrs, before data processing; +$14.60/mo each for optional <code style="color:#79C0FF;">bedrock</code> control-plane or <code style="color:#79C0FF;">rolesanywhere</code>), with the $2,350/mo fixed infrastructure floor re-derived under Gate <code style="color:#79C0FF;">C-9</code>.
</div>


<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-bottom:18px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#58A6FF; border-left:4px solid #58A6FF; padding-left:10px; margin-top:0; margin-bottom:10px; font-size:16px;">🟦 1.4 Enterprise Workload Profiles (Profiles A, B &amp; C)</h3>
  <p style="color:#C9D1D9; font-size:13.5px; line-height:1.6;">Rather than maintaining fragmented infrastructure for synchronous transaction screening, multi-document investigations, and offline model simulation, <strong style="color:#58A6FF;">Hermes AI OS</strong> configures its unified 19-layer kernel into three specialized <strong>Runtime Workload Profiles</strong> tailored to distinct latency, autonomy, and compliance requirements:</p>

  <div style="background-color:#161B22; border-left:4px solid #58A6FF; padding:12px 16px; border-radius:0 6px 6px 0; margin:12px 0;">
    <p style="color:#C9D1D9; font-size:13.5px; line-height:1.6; margin:0;"><strong style="color:#58A6FF;">Committed First-Release Baseline vs. Gated Expansion (&sect;1.4 &amp; &sect;10.1):</strong> <strong style="color:#3FB950;">Release 1.0 + Release 1.5 (Weeks 1–12)</strong>—covering the 19-Layer Governance Kernel, Profile C (<code>Hermes-Sim</code>), Profile B (<code>Hermes-Scribe</code> async SAR/KYC synthesis), and the Layer 16 HITL Gateway thin portal—constitutes the <strong>committed first-release production baseline</strong>. <strong style="color:#D29922;">Release 2.0 / Phase 4 (Weeks 13–16)</strong>—encompassing Profile A (<code>Hermes-Guard</code> real-time payment screening), full Case-Manager Adapter integration, and Multi-Region DR—remains <strong>uncommitted / gated</strong> on formal closure of Open Decisions <code>D-1</code>, <code>D-4</code>, <code>D-9</code>, and MRM/CISO sign-off (matching Table 10.1-B &ldquo;Later&rdquo;).</p>
  </div>


  <ul style="color:#C9D1D9; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:14px; padding-left:20px;">
    <li style="margin-bottom:6px;"><strong style="color:#58A6FF;">Profile A &mdash; Hermes-Guard (Real-Time Screening):</strong> Executes inline payment and sanctions triage within a strict <code style="color:#D29922; background:#161B22; padding:1px 5px; border-radius:4px;">&lt; 450 ms <span style="color:#D29922;">(planned future scope &mdash; uncommitted Release 2.0 / Phase 4 contingent pilot)</span></code> P95 SLA using in-process ONNX NER/injection shielding, Step Functions STP rules, Tier-1 Micro LLMs, and deterministic rule-hash/schema verification (&sect;1.4.3).</li>
    <li style="margin-bottom:6px;"><strong style="color:#A371F7;">Profile B &mdash; Hermes-Scribe (Agentic Synthesis):</strong> Orchestrates multi-step <strong style="color:#58A6FF;">LangGraph</strong> hybrid RAG retrieval, cross-encoder re-ranking, and frontier reasoning (<code style="color:#D29922; background:#161B22; padding:1px 5px; border-radius:4px;">&lt; 2.5 sec</code>) with full <strong style="color:#3FB950;">Layer 18 NLI Contextual Grounding (&gt;= 0.92)</strong> to assemble citation-verified SAR and KYC packets for <strong style="color:#D29922;">L16 HITL Gateway</strong> review.</li>
    <li><strong style="color:#3FB950;">Profile C &mdash; Hermes-Sim (Offline Shadow &amp; Eval):</strong> Replays mirrored production traffic asynchronously via <strong style="color:#58A6FF;">EventBridge</strong> and <strong style="color:#58A6FF;">Bedrock Model Evaluation</strong> to validate cost, drift, and safety prior to promotion.</li>
  </ul>

  <h4 style="color:#58A6FF; margin-top:0; margin-bottom:6px; font-size:14.5px;">📋 Table 1.4-A &mdash; Runtime Workload Profiles, Execution Paths &amp; Governance SLAs</h4>
  <p style="color:#C9D1D9; font-size:13px; line-height:1.55; margin-top:0; margin-bottom:10px;">
    Contrasts the three operational profiles across primary banking workflows, critical-path verification gates, human-in-the-loop autonomy modes, P95 latency ceilings, and release faithfulness thresholds:
  </p>
  <table style="width:100%; border-collapse:collapse; font-size:13px; color:#C9D1D9; line-height:1.5;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;">
        <th style="width:11%; text-align:left; padding:9px; color:#58A6FF; font-weight:700;">Profile ID</th>
        <th style="width:16%; text-align:left; padding:9px; color:#E6EDF3; font-weight:700;">Profile Name</th>
        <th style="width:18%; text-align:left; padding:9px; color:#E6EDF3; font-weight:700;">Primary Enterprise Workflow</th>
        <th style="width:27%; text-align:left; padding:9px; color:#A371F7; font-weight:700;">Execution Path &amp; Verification Gate</th>
        <th style="width:14%; text-align:left; padding:9px; color:#D29922; font-weight:700;">Autonomy Mode</th>
        <th style="width:7%; text-align:center; padding:9px; color:#D29922; font-weight:700;">Latency (P95)</th>
        <th style="width:7%; text-align:center; padding:9px; color:#3FB950; font-weight:700;">Quality Bar</th>
      </tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:9px; color:#58A6FF; font-weight:700;">Profile A</td>
        <td style="padding:9px; color:#E6EDF3; font-weight:600;">Hermes-Guard<br><span style="font-size:11.5px; color:#8B949E;">(Real-Time Screening)</span></td>
        <td style="padding:9px;">Wire sanctions &amp; AML alert pre-screening</td>
        <td style="padding:9px;">L1&ndash;L3 In-Process NER/Shield &rarr; L7 STP Bypass (rule-hash) or Tier-1 Micro LLM + L18-Fast Schema/Risk Gate (<code style="color:#3FB950;">&lt;= 90 ms</code> incl. SQS FIFO Transactional Buffer + S3 Object Lock WORM Ledger)</td>
        <td style="padding:9px;">Three-Band Policy (<code style="color:#3FB950;">P &lt; 0.0625</code> STP; <code style="color:#F85149;">P &gt;= 0.18</code> HITL)</td>
      <td style="text-align:center; padding:9px; color:#D29922; font-weight:700;">&lt; 450 ms<br><span style="font-size:11px; color:#D29922;">(Planned Future Scope &bull; Release 2.0)</span></td>
        <td style="text-align:center; padding:9px; color:#3FB950; font-weight:700;">&gt;= 0.90<br><span style="font-size:10.5px; color:#8B949E;">(Shadow)</span></td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="padding:9px; color:#A371F7; font-weight:700;">Profile B</td>
        <td style="padding:9px; color:#E6EDF3; font-weight:600;">Hermes-Scribe<br><span style="font-size:11.5px; color:#8B949E;">(Agentic Synthesis)</span></td>
        <td style="padding:9px;">Multi-document SAR narrative &amp; KYC due diligence</td>
        <td style="padding:9px;">L1&ndash;L15 LangGraph Hybrid RAG + Rerank + Tier-2 Pro LLM + L18 NLI Grounding (<code style="color:#3FB950;">&lt;= 230 ms</code>) + KMS PII Re-Hydration in HITL</td>
        <td style="padding:9px;">Human-in-the-Loop Co-Pilot (<strong style="color:#D29922;">L16 HITL Gateway</strong>)</td>
        <td style="text-align:center; padding:9px; color:#D29922; font-weight:700;">&lt; 2.5 sec</td>
        <td style="text-align:center; padding:9px; color:#3FB950; font-weight:700;">&gt;= 0.92<br><span style="font-size:10.5px; color:#8B949E;">(Inline)</span></td>
      </tr>
      <tr style="vertical-align:top;">
        <td style="padding:9px; color:#3FB950; font-weight:700;">Profile C</td>
        <td style="padding:9px; color:#E6EDF3; font-weight:600;">Hermes-Sim<br><span style="font-size:11.5px; color:#8B949E;">(Offline Shadow &amp; Eval)</span></td>
        <td style="padding:9px;">Pre-release model benchmarking &amp; 5% live shadow replay</td>
        <td style="padding:9px;">EventBridge Mirror &rarr; <strong style="color:#58A6FF;">Bedrock Model Evaluation</strong> + full NLI Grounding audit across all profiles</td>
        <td style="padding:9px;">Offline / Non-Blocking Shadow Mode</td>
        <td style="text-align:center; padding:9px; color:#3FB950; font-weight:700;">&lt; 5.0 sec<br><span style="font-size:10.5px; color:#8B949E;">(Async)</span></td>
        <td style="text-align:center; padding:9px; color:#3FB950; font-weight:700;">&gt;= 0.90<br><span style="font-size:10.5px; color:#8B949E;">(Gate)</span></td>
      </tr>
    </tbody>
  </table>
</div>

<p style="color:#8B949E; font-size:12.5px; margin-top:6px;"><strong>Latency Measurement Contract <span style="color:#D29922;">(Profile A — 450 ms  p95, Phase 7 / Release 2.0):</strong> Measured end-to-end from internal API Gateway ingress to HTTP response in <code>us-east-1</code> for payloads <code>&le; 8 KB</code> with warm provisioned concurrency, inclusive of KMS PII tokenization, ONNX routing, Guardrails Classic check, and synchronous Aurora provisional receipt commit. Breaches &gt; 450 ms fail closed to deterministic rule/HITL escalation.</p>

<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-top:16px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#58A6FF; border-left:4px solid #58A6FF; padding-left:10px; margin-top:0; margin-bottom:10px; font-size:16px;">🟦 1.4.1 Phased Product Release Strategy (Release 1.0 &rarr; 1.5 &rarr; 2.0)</h3>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:12px;">
    To prevent multi-product scope sprawl during initial delivery, <strong style="color:#58A6FF;">Hermes AI OS</strong> sequences its runtime profiles across three incremental product releases, with <strong style="color:#3FB950;">Profile C (Hermes-Sim)</strong> operating continuously as the foundational evaluation and shadow-testing harness across all three:
  </p>
  <table style="width:100%; border-collapse:collapse; font-size:13.5px; color:#C9D1D9; line-height:1.5;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;">
        <th style="width:16%; text-align:left; padding:10px; color:#58A6FF; font-weight:700;">Product Release</th>
        <th style="width:28%; text-align:left; padding:10px; color:#A371F7; font-weight:700;">Primary Scope</th>
        <th style="width:36%; text-align:left; padding:10px; color:#E6EDF3; font-weight:700;">Core Product Objective</th>
        <th style="width:20%; text-align:left; padding:10px; color:#3FB950; font-weight:700;">Sim Harness Role</th>
      </tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:10px; color:#58A6FF; font-weight:700;">Release 1.0<br><span style="font-size:11.5px; color:#8B949E;">(Weeks 1&ndash;6)</span></td>
        <td style="padding:10px; color:#E6EDF3; font-weight:600;">Governance Kernel (L1–L19), PostgreSQL FORCE RLS + pgvector, KMS PII Vault, ONNX Router, N = 50 Golden Eval & Profile C (Hermes-Sim) in isolated non-prod sandbox.</td>
        <td style="padding:10px; color:#C9D1D9;">Prove no-public-Internet security, RLS tenant isolation, predictive routing, hybrid RAG, inline faithfulness gates (<code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">&gt;= 0.90</code>), and WORM audit receipts.</td>
        <td style="padding:10px; color:#3FB950;">Offline Golden Eval (<code style="color:#A371F7; background:#161B22; padding:1px 5px; border-radius:4px;">N=1,500</code>)</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="padding:10px; color:#A371F7; font-weight:700;">Release 1.5<br><span style="font-size:11.5px; color:#8B949E;">(Weeks 7&ndash;12)</span></td>
        <td style="padding:10px; color:#A371F7; font-weight:600;">Profile B (Hermes-Scribe) SAR/investigation copilot, Layer 16 HITL Gateway (SQS FIFO + Step Functions Standard), Thin VPC Investigator Portal, and Stage 1 Dark Shadow telemetry (N >= 299 positives).</td>
        <td style="padding:10px; color:#C9D1D9;">Deliver human-in-the-loop SAR narrative synthesis &amp; KYC due diligence packets inside <strong style="color:#D29922;">L16 HITL Gateway</strong> (<code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">&gt;= 0.92</code> faithfulness).</td>
        <td style="padding:10px; color:#3FB950;">5% Shadow Replay + HITL Override Loop</td>
      </tr>
      <tr style="vertical-align:top;">
        <td style="padding:10px; color:#3FB950; font-weight:700;">Release 2.0<br><span style="font-size:11.5px; color:#8B949E;">(Weeks 13&ndash;16)</span></td>
        <td style="padding:10px; color:#58A6FF; font-weight:600;">(Gated on D-1, D-4 & MRM/CISO Sign-Off): Profile A (Hermes-Guard) synchronous  <span style="color:#D29922;">450 ms </span>payment screening pilot, enterprise Case-Manager Adapter, and multi-Region DR readiness.
      </td>
       <td style="padding:10px; color:#C9D1D9;">Activate synchronous wire/payment screening (<code style="color:#D29922; background:#161B22; padding:1px 5px; border-radius:4px;">&lt; 450 ms</code>) and bounded Three-Band Risk Policy (&sect;3.3.2): <strong>Band 1 (<code>P &lt; 0.0625</code> theoretical / calibrated floor)</strong> eligible for Tier-0 STP auto-clearance (excluding OFAC/PEP/subpoena/SAR); <strong>Band 2 (<code>0.0625 &le; P &lt; 0.18</code>)</strong> routed to Tier-1/2 verification; <strong>Band 3 (<code>P &ge; 0.18</code>) proposed capacity operating point &ndash; Open Decision D-1)</strong> escalated to Layer 16 HITL under MRM sign-off.</td>
      <td style="padding:10px; color:#3FB950;">Live Drift &amp; Calibration Monitor</td>
   </tr>
    </tbody>
  </table>
</div>

<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-top:14px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#A371F7; border-left:4px solid #A371F7; padding-left:10px; margin-top:0; margin-bottom:10px; font-size:16px;">🟪 1.4.2 Market Entry Wedge &amp; Banking Domain Prioritization</h3>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:12px;">
    Rather than launching across all financial crime domains simultaneously, <strong style="color:#58A6FF;">Hermes AI OS</strong> executes a deliberate <strong style="color:#A371F7;">land-and-expand market entry wedge</strong> sequenced by <strong style="color:#58A6FF;">WSJF</strong> (<em>Regulatory Risk Reduction &times; Analyst Pain &divide; Latency/Liability Exposure</em>)—starting with high-noise, human-supervised triage before progressing to real-time payment blocking:
  </p>
  <h4 style="color:#A371F7; margin-top:0; margin-bottom:6px; font-size:14.5px;">📋 Table 1.4.2-A &mdash; Sequenced Banking Domain Rollout &amp; Strategic Wedge Rationale</h4>
  <p style="color:#C9D1D9; font-size:13px; line-height:1.55; margin-top:0; margin-bottom:10px;">
    Defines the five-release domain expansion path from initial <strong style="color:#3FB950;">AML Alert Triage</strong> beachhead through real-time <strong style="color:#F85149;">OFAC</strong> and <strong style="color:#D29922;">Fraud</strong> workflows, detailing each domain&rsquo;s active runtime profile, latency posture, and regulatory adoption rationale:
  </p>
  <table style="width:100%; border-collapse:collapse; font-size:13.5px; color:#C9D1D9; line-height:1.5;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;">
        <th style="width:14%; text-align:left; padding:10px; color:#A371F7; font-weight:700;">Release</th>
        <th style="width:24%; text-align:left; padding:10px; color:#58A6FF; font-weight:700;">Banking Domain</th>
        <th style="width:20%; text-align:left; padding:10px; color:#D29922; font-weight:700;">Primary Profile</th>
        <th style="width:42%; text-align:left; padding:10px; color:#3FB950; font-weight:700;">Strategic Wedge &amp; Sequencing Rationale</th>
      </tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:10px; color:#3FB950; font-weight:700;">Domain Wave 1<br><span style="font-size:11.5px; color:#8B949E;">(Entry Wedge)</span></td>
        <td style="padding:10px; color:#E6EDF3; font-weight:700;">AML Alert Triage</td>
        <td style="padding:10px; color:#58A6FF;">Profile B &rarr; A<br><span style="font-size:11.5px; color:#8B949E;">(Async &rarr; STP)</span></td>
                <td style="padding:10px; color:#C9D1D9;"><strong>Beachhead Wedge:</strong> Highest false-positive noise (<code style="color:#F85149;">&gt;85%</code> unvalidated baseline hypothesis, A-2 / C-5) and immediate analyst ROI with zero live payment-rail blocking risk during initial MRM trust building.</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="padding:10px; color:#58A6FF; font-weight:700;">Domain Wave 2</td>
        <td style="padding:10px; color:#E6EDF3; font-weight:700;">SAR Narrative Generation</td>
        <td style="padding:10px; color:#A371F7;">Profile B<br><span style="font-size:11.5px; color:#8B949E;">(Hermes-Scribe)</span></td>
        <td style="padding:10px; color:#C9D1D9;">Leverages validated AML alert dispositions to auto-draft FinCEN-aligned SAR narratives with KMS PII re-hydration inside <strong style="color:#D29922;">L16 HITL Gateway</strong> (<code style="color:#3FB950;">45% </code> faster filing prep).</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:10px; color:#58A6FF; font-weight:700;">Domain Wave 3</td>
        <td style="padding:10px; color:#E6EDF3; font-weight:700;">KYC Due Diligence</td>
        <td style="padding:10px; color:#A371F7;">Profile B<br><span style="font-size:11.5px; color:#8B949E;">(Multi-Hop RAG)</span></td>
        <td style="padding:10px; color:#C9D1D9;">Expands partitioned <strong style="color:#58A6FF;">Aurora pgvector</strong> &amp; <strong style="color:#58A6FF;">Textract</strong> ingestion to corporate onboarding, beneficial-ownership (UBO) graphs, and adverse-media synthesis.</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="padding:10px; color:#D29922; font-weight:700;">Domain Wave 4</td>
        <td style="padding:10px; color:#E6EDF3; font-weight:700;">OFAC Sanctions Screening</td>
        <td style="padding:10px; color:#58A6FF;">Profile A<br><span style="font-size:11.5px; color:#8B949E;">(&lt; 450 ms Inline)</span></td>
        <td style="padding:10px; color:#C9D1D9;">Graduates to real-time SWIFT/Fedwire payment pre-screening once <code style="color:#D29922">P = 0.18</code> recall and <code style="color:#3FB950;">&lt; 450 ms</code> P95 SLAs are proven under SR 11-7 sign-off.</td>
      </tr>
      <tr style="vertical-align:top;">
        <td style="padding:10px; color:#D29922; font-weight:700;">Domain Wave 5</td>
        <td style="padding:10px; color:#E6EDF3; font-weight:700;">Fraud Investigation</td>
        <td style="padding:10px; color:#58A6FF;">Profile A + B<br><span style="font-size:11.5px; color:#8B949E;">(Hybrid Real-Time)</span></td>
        <td style="padding:10px; color:#C9D1D9;">Applies the hardened governance kernel and multi-agent tool sandbox to real-time card/wire fraud adjudication and dispute packets.</td>
      </tr>
    </tbody>
  </table>
</div>

<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-top:14px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#58A6FF; border-left:4px solid #58A6FF; padding-left:10px; margin-top:0; margin-bottom:10px; font-size:16px;">🟦 1.4.3 Profile A vs. Profile B Critical-Path Latency Budget (&lt; 450 ms SLA Enforcement)</h3>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:12px;">
    Executing full hybrid RAG, cross-encoder re-ranking, dual Bedrock Guardrails passes, and synchronous S3 writes sequentially would push P95 latency to <code style="color:#F85149; background:#161B22; padding:1px 5px; border-radius:4px;">700&ndash;1,200 ms</code>. To guarantee <strong style="color:#58A6FF;">Profile A (Hermes-Guard)</strong> holds its <strong style="color:#3FB950;">&lt; 450 ms P95 SLA</strong> on live wire-clearing paths, <strong style="color:#58A6FF;">Hermes AI OS</strong> strictly decouples the fast-path real-time pipeline from the deep-synthesis <strong style="color:#A371F7;">Profile B (Hermes-Scribe)</strong> pipeline:
  </p>
  <h4 style="color:#58A6FF; margin-top:0; margin-bottom:6px; font-size:14.5px;">📋 Table 1.4.3-A &mdash; End-to-End P95 Latency Budget Allocation by Execution Path</h4>
  <p style="color:#C9D1D9; font-size:13px; line-height:1.55; margin-top:0; margin-bottom:10px;">
    Allocates hard millisecond budgets across every stage of the critical path—showing how Profile A omits RAG/Rerank and uses async SQS-to-WORM outbox durability to clear in <strong style="color:#3FB950;">~340 ms P95</strong> while reserving full hybrid RAG and NLI grounding for Profile B (<strong style="color:#A371F7;">&lt; 2.5 s P95</strong>):
  </p>
  <table style="width:100%; border-collapse:collapse; font-size:13px; color:#C9D1D9; line-height:1.5; margin-bottom:12px;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;">
        <th style="width:24%; text-align:left; padding:9px; color:#58A6FF; font-weight:700;">Pipeline Stage</th>
        <th style="width:24%; text-align:center; padding:9px; color:#3FB950; font-weight:700;">Profile A: Tier-0 STP<br><span style="font-size:11px; color:#8B949E;">(Target &lt; 120 ms)</span></th>
        <th style="width:26%; text-align:center; padding:9px; color:#58A6FF; font-weight:700;">Profile A: Tier-1 Fast<br><span style="font-size:11px; color:#8B949E;">(Target &lt; 450 ms)</span></th>
        <th style="width:26%; text-align:center; padding:9px; color:#A371F7; font-weight:700;">Profile B: Scribe RAG<br><span style="font-size:11px; color:#8B949E;">(Target &lt; 2,500 ms)</span></th>
      </tr>
    </thead>
    <tbody>
        <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:9px; color:#E6EDF3; font-weight:700;">1. Ingress, Auth &amp; In-Process Shield (L1&ndash;L3)</td>
        <td style="text-align:center; padding:9px;"><strong>25 ms</strong><br><span style="font-size:11.5px; color:#8B949E;">API GW/mTLS (15ms) + In-Memory NER (10ms)</span></td>
        <td style="text-align:center; padding:9px;"><strong>35 ms</strong><br><span style="font-size:11.5px; color:#8B949E;">API GW/mTLS (20ms) + In-Process ONNX NER &amp; Injection Shield (15ms)</span></td>
        <td style="text-align:center; padding:9px;"><strong>135 ms</strong><br><span style="font-size:11.5px; color:#8B949E;">Full Bedrock ApplyGuardrail + Sync KMS Vault</span></td>
      </tr>
        <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="padding:9px; color:#E6EDF3; font-weight:700;">2. Cache Lookup &amp; ONNX Router (L5&ndash;L6)</td>
        <td style="text-align:center; padding:9px;"><strong>20 ms</strong><br><span style="font-size:11.5px; color:#8B949E;">Exact Valkey Hash + Warm ONNX</span></td>
        <td style="text-align:center; padding:9px;"><strong>20 ms</strong><br><span style="font-size:11.5px; color:#8B949E;">Exact Valkey Hash + Warm ONNX</span></td>
        <td style="text-align:center; padding:9px;"><strong>45 ms</strong><br><span style="font-size:11.5px; color:#8B949E;">Titan Embedding + Semantic Cache</span></td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:9px; color:#E6EDF3; font-weight:700;">3. Hybrid RAG &amp; Rerank (L11&ndash;L13)</td>
        <td style="text-align:center; padding:9px; color:#3FB950;"><strong>0 ms (Bypassed)</strong><br><span style="font-size:11.5px; color:#8B949E;">Deterministic Step Functions STP</span></td>
        <td style="text-align:center; padding:9px; color:#3FB950;"><strong>0 ms (Bypassed)</strong><br><span style="font-size:11.5px; color:#8B949E;">Direct structured wire classification</span></td>
        <td style="text-align:center; padding:9px;"><strong>180 ms</strong><br><span style="font-size:11.5px; color:#8B949E;">Partitioned pgvector + Bedrock Rerank</span></td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="padding:9px; color:#E6EDF3; font-weight:700;">4. Model / Rule Execution (L7 / L13)</td>
        <td style="text-align:center; padding:9px;"><strong>25 ms</strong><br><span style="font-size:11.5px; color:#8B949E;">Express Step Functions Policy</span></td>
        <td style="text-align:center; padding:9px;"><strong>195 ms</strong><br><span style="font-size:11.5px; color:#8B949E;">Nova Micro / Haiku Constrained JSON</span></td>
        <td style="text-align:center; padding:9px;"><strong>1,450 ms</strong><br><span style="font-size:11.5px; color:#8B949E;">LangGraph + Claude Sonnet / Nova Pro</span></td>
      </tr>
        <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:9px; color:#E6EDF3; font-weight:700;">5. Grounding Gate, Conditional Vault &amp; WORM (L18&ndash;L19)</td>
        <td style="text-align:center; padding:9px;"><strong>20 ms</strong><br><span style="font-size:11.5px; color:#8B949E;">Rule Hash + Sync Aurora Outbox Commit + SQS FIFO Enqueue (Async S3 WORM).
        </span></td>
        <td style="text-align:center; padding:9px;"><strong>90 ms</strong><br><span style="font-size:11.5px; color:#8B949E;">Schema/Risk Gate + Sync Aurora Outbox Commit + SQS FIFO Enqueue (Async &le; 5s S3 WORM) (+Sync KMS Vault if 202 HITL)</span></td>
        <td style="text-align:center; padding:9px;"><strong>230 ms</strong><br><span style="font-size:11.5px; color:#8B949E;">Bedrock NLI Grounding + Sync S3 WORM</span></td>
      </tr>
        <tr style="background-color:#161B22; vertical-align:middle;">
        <td style="padding:9px; color:#E6EDF3; font-weight:700;">Total End-to-End P95 Budget</td>
        <td style="text-align:center; padding:9px; color:#3FB950; font-weight:700; font-family:monospace;">90 ms (&le; 120 ms SLA)</td>
        <td style="text-align:center; padding:9px; color:#58A6FF; font-weight:700; font-family:monospace;">340 ms (&le; 450 ms SLA)</td>
        <td style="text-align:center; padding:9px; color:#A371F7; font-weight:700; font-family:monospace;">2,040 ms (&le; 2,500 ms SLA)</td>
      </tr>
    </tbody>
  </table>
</div>


<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:18px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#A371F7; border-left:4px solid #A371F7; padding-left:10px; margin-top:0; margin-bottom:12px; font-size:16px;">🧭 1.5 AI Product Strategy, Product Sense &amp; Strategic Differentiation</h3>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:14px;">
    Where generic enterprise copilots fail in production by over-indexing on prompt demos, <strong style="color:#58A6FF;">Hermes AI OS</strong> is anchored in four core <strong style="color:#A371F7;">AI Product Management</strong> strategic choices:
  </p>
  <table style="width:100%; border-collapse:collapse; font-size:13.5px; color:#C9D1D9; line-height:1.55;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;">
        <th style="width:22%; text-align:left; padding:10px; color:#A371F7; font-weight:700;">PM Strategic Pillar</th>
        <th style="width:38%; text-align:left; padding:10px; color:#E6EDF3; font-weight:700;">Product Sense Insight (The &ldquo;Why&rdquo;)</th>
        <th style="width:40%; text-align:left; padding:10px; color:#3FB950; font-weight:700;">Architectural &amp; Roadmap Execution</th>
      </tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:10px; color:#58A6FF; font-weight:700;">1. Governance-First Wedge</td>
        <td style="padding:10px; color:#C9D1D9;">In Tier-1 banking, <strong style="color:#58A6FF;">Model Risk Management (MRM)</strong> holds veto power over every AI launch. Solving SR 11-7 auditability unlocks enterprise adoption faster than adding new LLM features.</td>
        <td style="padding:10px; color:#3FB950;">Ship <strong style="color:#58A6FF;">Evals-as-the-PRD</strong> (&sect;4), KMS PII Tokenization, and S3 WORM (7-year default) receipts in Phase 1 before expanding to multi-agent autonomy.</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="padding:10px; color:#58A6FF; font-weight:700;">2. Asymmetric Risk Calibration</td>
        <td style="padding:10px; color:#C9D1D9;">Standard 50/50 classification thresholds fail in compliance because a false negative (missed sanctions hit) carries <strong style="color:#F85149;">15&times; higher loss</strong> than a human review escalation.</td>
        <td style="padding:10px; color:#3FB950;">Calibrate the Profile A operating point to <code style="color:#D29922; background:#161B22; padding:1px 5px; border-radius:4px;">P = 0.18</code> (&sect;3.3.1), routing borderline cases to <strong style="color:#D29922;">L16 HITL Gateway</strong> while auto-clearing verified low-risk volume.</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:10px; color:#58A6FF; font-weight:700;">3. Disciplined Build vs. Buy</td>
        <td style="padding:10px; color:#C9D1D9;">Pre-training custom LLMs or managing separate Neo4j/ChromaDB clusters creates massive operational debt without differentiating business outcomes.</td>
        <td style="padding:10px; color:#3FB950;">Consume foundation models and guardrails as managed <strong style="color:#58A6FF;">AWS Bedrock</strong> utilities; concentrate engineering IP on the <strong style="color:#A371F7;">Predictive Router</strong>, <strong style="color:#58A6FF;">RLS Core</strong>, and <strong style="color:#3FB950;">Eval Harness</strong>.</td>
      </tr>
      <tr style="background-color:#161B2244; vertical-align:top;">
        <td style="padding:10px; color:#58A6FF; font-weight:700;">4. Compounding Data Flywheel</td>
        <td style="padding:10px; color:#C9D1D9;">Every compliance officer override inside <strong style="color:#D29922;">L16 HITL Gateway</strong> generates high-signal edge-case labels that competitors cannot purchase publicly.</td>
        <td style="padding:10px; color:#3FB950;">Feed de-identified HITL analyst dispositions back into <strong style="color:#3FB950;">Profile C (Hermes-Sim)</strong> golden datasets to continuously refine router thresholds and prompt precision.</td>
      </tr>
    </tbody>
  </table>
</div>

<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:18px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#58A6FF; border-left:4px solid #58A6FF; padding-left:10px; margin-top:0; margin-bottom:12px; font-size:16px;">🎯 1.6 AI Product Management Operating Model &amp; Ownership Framework</h3>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:14px;">
    Unlike traditional deterministic software, probabilistic AI systems require continuous product governance across discovery, evaluation, rollout, and post-launch drift. The <strong style="color:#58A6FF;">Principal AI / Model Product Manager</strong> owns five end-to-end product execution loops across <strong style="color:#58A6FF;">Hermes AI OS</strong>:
  </p>
  <table style="width:100%; border-collapse:collapse; font-size:13.5px; color:#C9D1D9; line-height:1.55;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;">
        <th style="width:22%; text-align:left; padding:10px; color:#58A6FF; font-weight:700;">AI PM Competency</th>
        <th style="width:38%; text-align:left; padding:10px; color:#E6EDF3; font-weight:700;">Product Management Execution</th>
        <th style="width:40%; text-align:left; padding:10px; color:#3FB950; font-weight:700;">Concrete Artifact / Control Gate</th>
      </tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
      <td style="padding:10px; color:#58A6FF; font-weight:700;">1. Continuous Product Discovery</td>
      <td style="padding:10px;">Establishes structured workflow shadowing with BSA/AML analysts and MRM validators during Stage 1 Shadow &amp; Pilot to validate false-positive bottlenecks, handling times, and regulatory friction against initial PO planning assumptions.</td>
      <td style="padding:10px; color:#3FB950;"><strong>Baseline JTBD Matrix (&sect;1.2)</strong> &amp; <strong>15&times; Asymmetric Loss Model (&sect;3.3)</strong> (PO planning baseline; empirically calibrated via Stage 1 telemetry).</td>
      </tr>
        <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="padding:10px; color:#58A6FF; font-weight:700;">2. Disciplined Scope, WSJF &amp; Trade-Offs</td>
        <td style="padding:10px; color:#C9D1D9;">Ranked backlog capabilities via <strong style="color:#58A6FF;">WSJF (Cost of Delay &divide; Job Size)</strong>, weighting regulatory risk reduction and FinOps ROI highest; deliberately deferred custom fine-tuning and autonomous SAR filing to protect time-to-trust.</td>
        <td style="padding:10px; color:#3FB950;">Buildable MVP Scope (&sect;4.5) &amp; explicit Non-Goals (&sect;13.2) preventing scope creep.</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:10px; color:#A371F7; font-weight:700;">3. Model &amp; Prompt Lifecycle Ownership</td>
        <td style="padding:10px; color:#C9D1D9;">Treats system prompts, routing thresholds, and foundation model versions as versioned product assets with hard quantitative release criteria.</td>
        <td style="padding:10px; color:#3FB950;"><strong style="color:#A371F7;">SageMaker Model Registry (L14)</strong> + <strong style="color:#3FB950;">CI Faithfulness Gate (&gt;= 0.90)</strong> (&sect;4.2) with PM + MRM co-sign-off.</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="padding:10px; color:#D29922; font-weight:700;">4. Phased GTM &amp; User Trust Adoption</td>
        <td style="padding:10px; color:#C9D1D9;">De-risks enterprise onboarding through a 3-stage trust ramp: non-blocking shadow replay &rarr; human-supervised co-pilot &rarr; bounded STP auto-clearance.</td>
        <td style="padding:10px; color:#3FB950;"><strong style="color:#3FB950;">Profile C Shadow Replay (&sect;7.1)</strong> &rarr; <strong style="color:#D29922;">L16 HITL Gateway Co-Pilot (L16)</strong> &rarr; <strong style="color:#58A6FF;">Phased Roadmap (&sect;10)</strong>.</td>
      </tr>
      <tr style="vertical-align:top;">
        <td style="padding:10px; color:#F85149; font-weight:700;">5. Post-Launch Drift &amp; Feedback Loops</td>
        <td style="padding:10px; color:#C9D1D9;">Monitors semantic drift, HITL analyst override rates, and per-tenant token spend in real time, triggering automated circuit breakers on regression.</td>
        <td style="padding:10px; color:#3FB950;"><strong style="color:#58A6FF;">CloudWatch Drift Alarms (L17)</strong>, <strong style="color:#F85149;">Auto-Fallback SLAs (&sect;7.2)</strong> &amp; HITL golden-set harvesting.</td>
      </tr>
    </tbody>
  </table>
</div>


<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-top:16px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#A371F7; border-left:4px solid #A371F7; padding-left:10px; margin-top:0; margin-bottom:10px; font-size:16px;">🟪 1.7 Discovery Evidence, Competitive Differentiation &amp; AI Ops Governance</h3>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:12px;">
    To anchor architectural decisions in validated operational realities and durable strategic differentiation, <strong style="color:#58A6FF;">Hermes AI OS</strong> synthesizes customer discovery evidence, enterprise observability, and five core product management pillars:
  </p>
  <ul style="color:#C9D1D9; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:14px; padding-left:20px;">
    <li style="margin-bottom:6px;"><strong style="color:#58A6FF;">Customer Discovery Status &amp; Hypotheses (A-1 to A-4):</strong> No structured customer interviews or workflow shadowing are documented in this PRD (discovery plan: &sect;1.9). The following are unvalidated hypotheses, framed by translating qualitative pain points (&gt;85% alert noise, SR 11-7 audit delays) into four testable baseline assumptions tracked in <strong style="color:#58A6FF;">Table 13.1-A</strong>: <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">A-1</code> (&ge; 300K req/mo volume), <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">A-2</code> (&gt;85% false-positive baseline), <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">A-3</code> (~45% (unvalidated target / hypothesis) HITL triage acceleration), and <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">A-4</code> (regional Bedrock model residency).</li>
    <li><strong style="color:#3FB950;">Enterprise AI Ops &amp; Model Governance Dashboard (Layer 17):</strong> <strong style="color:#58A6FF;">CloudWatch + X-Ray + QuickSight</strong> exposes four executive operational views: (1) <em>Model Health</em> (drift, ECE calibration, faithfulness trend); (2) <em>Safety &amp; Compliance</em> (Guardrail blocks, HITL override rate, WORM integrity); (3) <em>FinOps Ledger</em> (cost/1K by tenant &amp; tier); and (4) <em>Tenant Onboarding SLA</em> (&lt; 4-hour automated Terraform tenant provisioning).</li>
  </ul>

  <h4 style="color:#A371F7; margin-top:0; margin-bottom:8px; font-size:14.5px;">📋 Table 1.7-A &mdash; Five Strategic AI Product Management Enhancements</h4>
  <table style="width:100%; border-collapse:collapse; font-size:13px; color:#C9D1D9; line-height:1.5;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;">
        <th style="width:10%; text-align:center; padding:9px; color:#A371F7;">ID</th>
        <th style="width:28%; text-align:left; padding:9px; color:#E6EDF3;">Strategic Pillar</th>
        <th style="width:62%; text-align:left; padding:9px; color:#3FB950;">How Hermes AI OS Operationalizes It</th>
      </tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="text-align:center; padding:9px; color:#A371F7; font-weight:700; font-family:monospace;">E-1</td>
        <td style="padding:9px; color:#58A6FF; font-weight:700;">Competitive Differentiation</td>
        <td style="padding:9px;">Unlike generic LangChain wrappers or unmanaged Bedrock Agents that lack bounded loop control and storage-level tenant isolation, Hermes enforces <strong style="color:#58A6FF;">OPA 3-turn trajectory caps</strong>, <strong style="color:#58A6FF;">Aurora FORCE RLS</strong>, and <strong style="color:#58A6FF;">S3 Object Lock (7-year default, configurable)</strong> natively inside a no-public-Internet VPC.</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="text-align:center; padding:9px; color:#A371F7; font-weight:700; font-family:monospace;">E-2</td>
        <td style="padding:9px; color:#58A6FF; font-weight:700;">Multi-Tenant Isolation &amp; Onboarding</td>
        <td style="padding:9px;">Provisions isolated bank desks in <code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">&lt; 4 hours</code> via declarative Terraform modules—binding per-tenant <strong style="color:#58A6FF;">KMS CMKs</strong>, <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">tenant_id</code> LIST partitions, and tenant-prefixed <strong style="color:#58A6FF;">ElastiCache Valkey</strong> namespaces.</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="text-align:center; padding:9px; color:#A371F7; font-weight:700; font-family:monospace;">E-3</td>
        <td style="padding:9px; color:#58A6FF; font-weight:700;">Continuous Data Flywheel</td>
        <td style="padding:9px;">Captures structured <strong style="color:#D29922;">L16 HITL Gateway</strong> compliance analyst override dispositions and routes de-identified edge cases back into the <code style="color:#A371F7; background:#161B22; padding:1px 5px; border-radius:4px;">N = 1,500</code> Golden Evaluation Suite (<strong style="color:#58A6FF;">&sect;4.4</strong>) to improve router calibration over time.</td>
      </tr>
            <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;">
        <td style="text-align:center; padding:9px; color:#A371F7; font-weight:700; font-family:monospace;">E-4</td>
        <td style="padding:9px; font-weight:700; color:#79C0FF;">All-In Compliance OPEX (Platform + HITL Labor)</td>
                <td style="padding:9px; color:#C9D1D9;">Reduces modeled all-in compliance OPEX per 1K reviewable alerts from <span style="color:#FF7B72;">$6,250.00 / 1K</span> to <strong style="color:#3FB950;">$1,404.33 / 1K</strong> excl. support (<strong style="color:#3FB950;">$1,449.33 / 1K</strong> incl. $13.5K/mo SRE/ModelOps support) at 3.0M API req/mo / 300K alerts/mo (unvalidated PO planning scenario at $6.25/alert benchmark and 78% target SAVR; Table 3.8.1-C).</td>
        </tr>
        <tr style="vertical-align:top;">
        <td style="text-align:center; padding:9px; color:#A371F7; font-weight:700; font-family:monospace;">E-5</td>
        <td style="padding:9px; color:#58A6FF; font-weight:700;">Change Management &amp; Trust</td>
        <td style="padding:9px;">Builds institutional confidence among BSA/AML investigators and MRM examiners via a 3-stage adoption ramp (<strong style="color:#58A6FF;">&sect;10.2</strong>), inline source citations, and human-in-the-loop maker-checker controls.</td>
      </tr>
    </tbody>
  </table>
</div>

<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-top:14px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#A371F7; border-left:4px solid #A371F7; padding-left:10px; margin-top:0; margin-bottom:10px; font-size:16px;">🟪 1.7.1 Competitive Positioning &amp; Architectural Differentiation Matrix</h3>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:12px;">
    Financial institutions evaluating enterprise agentic orchestration typically weigh managed cloud primitives, raw open-source frameworks, or monolithic third-party platforms. The comparison below demonstrates how <strong style="color:#58A6FF;">Hermes AI OS</strong> combines <strong style="color:#3FB950;">native AWS VPC no-public-Internet control</strong> with <strong style="color:#3FB950;">turnkey SR 11-7 banking governance</strong>—avoiding both raw framework DIY risk and external vendor data lock-in (v1.0.7: each comparison below is a preliminary claim that requires a cited public source and date before external use; see &sect;1.9):
  </p>
  <h4 style="color:#A371F7; margin-top:0; margin-bottom:6px; font-size:14.5px;">📋 Table 1.7.1-A &mdash; Enterprise Agentic Governance Capability Comparison</h4>
  <p style="color:#C9D1D9; font-size:13px; line-height:1.55; margin-top:0; margin-bottom:10px;">
    Evaluates <strong style="color:#58A6FF;">Hermes AI OS</strong> against managed cloud agents, open-source orchestration libraries, and third-party enterprise AI suites across five non-negotiable Tier-1 banking requirements:
  </p>
  <table style="width:100%; border-collapse:collapse; font-size:13px; color:#C9D1D9; line-height:1.5;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;">
        <th style="width:24%; text-align:left; padding:10px; color:#58A6FF; font-weight:700;">Enterprise Capability</th>
        <th style="width:16%; text-align:center; padding:10px; color:#3FB950; font-weight:700;">Hermes AI OS</th>
        <th style="width:15%; text-align:center; padding:10px; color:#E6EDF3; font-weight:700;">Bedrock Agents</th>
        <th style="width:15%; text-align:center; padding:10px; color:#E6EDF3; font-weight:700;">Raw LangGraph</th>
        <th style="width:15%; text-align:center; padding:10px; color:#E6EDF3; font-weight:700;">Palantir AIP</th>
        <th style="width:15%; text-align:center; padding:10px; color:#E6EDF3; font-weight:700;">Databricks</th>
      </tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #21262D; vertical-align:middle;">
        <td style="padding:10px; color:#E6EDF3; font-weight:700;">No-Public-Internet AWS VPC Perimeter</td>
        <td style="text-align:center; padding:10px; color:#3FB950; font-weight:700;">✅ Native (No IGW/NAT)</td>
        <td style="text-align:center; padding:10px; color:#D29922; font-weight:600;">⚠️ Partial</td>
        <td style="text-align:center; padding:10px; color:#F85149; font-weight:600;">❌ No (DIY)</td>
        <td style="text-align:center; padding:10px; color:#D29922; font-weight:600;">⚠️ Partial</td>
        <td style="text-align:center; padding:10px; color:#D29922; font-weight:600;">⚠️ Partial</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:middle;">
        <td style="padding:10px; color:#E6EDF3; font-weight:700;">Banking Compliance &amp; PII Vault</td>
        <td style="text-align:center; padding:10px; color:#3FB950; font-weight:700;">✅ Native (KMS + HITL)</td>
        <td style="text-align:center; padding:10px; color:#F85149; font-weight:600;">❌ No</td>
        <td style="text-align:center; padding:10px; color:#F85149; font-weight:600;">❌ No</td>
        <td style="text-align:center; padding:10px; color:#D29922; font-weight:600;">⚠️ Partial</td>
        <td style="text-align:center; padding:10px; color:#F85149; font-weight:600;">❌ No</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:middle;">
        <td style="padding:10px; color:#E6EDF3; font-weight:700;">Storage-Level RLS Isolation</td>
        <td style="text-align:center; padding:10px; color:#3FB950; font-weight:700;">✅ Native (FORCE RLS)</td>
        <td style="text-align:center; padding:10px; color:#F85149; font-weight:600;">❌ No</td>
        <td style="text-align:center; padding:10px; color:#F85149; font-weight:600;">❌ No</td>
        <td style="text-align:center; padding:10px; color:#D29922; font-weight:600;">⚠️ Partial</td>
        <td style="text-align:center; padding:10px; color:#F85149; font-weight:600;">❌ No</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:middle;">
        <td style="padding:10px; color:#E6EDF3; font-weight:700;">7-Year WORM Audit Lineage</td>
        <td style="text-align:center; padding:10px; color:#3FB950; font-weight:700;">✅ Native (S3 Lock)</td>
        <td style="text-align:center; padding:10px; color:#F85149; font-weight:600;">❌ No</td>
        <td style="text-align:center; padding:10px; color:#F85149; font-weight:600;">❌ No</td>
        <td style="text-align:center; padding:10px; color:#D29922; font-weight:600;">⚠️ Partial</td>
        <td style="text-align:center; padding:10px; color:#F85149; font-weight:600;">❌ No</td>
      </tr>
      <tr style="vertical-align:middle;">
        <td style="padding:10px; color:#E6EDF3; font-weight:700;">SR 11-7 Model Risk Framework</td>
        <td style="text-align:center; padding:10px; color:#3FB950; font-weight:700;">✅ Built-In (P=0.18 + CI)</td>
        <td style="text-align:center; padding:10px; color:#F85149; font-weight:600;">❌ No</td>
        <td style="text-align:center; padding:10px; color:#F85149; font-weight:600;">❌ No</td>
        <td style="text-align:center; padding:10px; color:#D29922; font-weight:600;">⚠️ Partial</td>
        <td style="text-align:center; padding:10px; color:#F85149; font-weight:600;">❌ No</td>
      </tr>
    </tbody>
  </table>
</div>



<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#58A6FF; border-left:4px solid #58A6FF; padding-left:10px; margin-top:0; margin-bottom:10px; font-size:16px;">🟦 1.8 4D Product-to-Engineering Traceability &amp; Quality Gates (DoR / DoD)</h3>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:12px;">
    Enforces end-to-end traceability from executive discovery through production release across the <strong style="color:#58A6FF;">Discover &rarr; Design &rarr; Develop &rarr; Deploy</strong> lifecycle, governed by strict Agile/SAFe <strong style="color:#3FB950;">Definition of Ready (DoR)</strong> and <strong style="color:#3FB950;">Definition of Done (DoD)</strong> exit criteria:
  </p>
  <table style="width:100%; border-collapse:collapse; font-size:13px; color:#C9D1D9; line-height:1.5; margin-bottom:12px;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;">
        <th style="width:16%; text-align:left; padding:9px; color:#58A6FF;">4D Phase</th>
        <th style="width:26%; text-align:left; padding:9px; color:#A371F7;">Product Strategy Domain</th>
        <th style="width:58%; text-align:left; padding:9px; color:#3FB950;">AWS Hermes AI OS System Constraint Enforcement</th>
      </tr>
    </thead>
    <tbody>
          <tr style="border-bottom:1px solid #21262D;"><td style="padding:9px; color:#58A6FF; font-weight:700;">DISCOVER</td><td style="padding:9px; font-weight:600; color:#E6EDF3;">Business, Risk &amp; User Maps</td><td style="padding:9px;">Frames BSA/AML false-positive noise hypothesis (<code style="color:#F85149;">&gt;85%</code> unvalidated baseline, A-2 / C-5) and maps CRO, MRM, and Compliance Investigator JTBDs (&sect;1.2) to <strong style="color:#58A6FF;">L16 HITL Gateway</strong> triage queues.</td></tr>
            <tr style="border-bottom:1px solid #21262D; background-color:#161B2244;"><td style="padding:9px; color:#39C5CF; font-weight:700;">DESIGN</td><td style="padding:9px; font-weight:600; color:#E6EDF3;">HITL UX &amp; Eval Contracts</td><td style="padding:9px;">Enforces non-expiring compliance triage queues aligned with BSA safe harbors, <code style="color:#D29922;">P = 0.18</code> asymmetric thresholds, and <code style="color:#3FB950;">&gt;= 0.90</code> faithfulness bars.</td></tr>
      <tr style="border-bottom:1px solid #21262D;"><td style="padding:9px; color:#3FB950; font-weight:700;">DEVELOP</td><td style="padding:9px; font-weight:600; color:#E6EDF3;">VPC Kernel &amp; Hybrid RAG Core</td><td style="padding:9px;">Locks execution inside a no-public-Internet VPC using <strong style="color:#58A6FF;">Amazon Bedrock</strong>, <strong style="color:#58A6FF;">In-Process ONNX Router (ECS Fargate)</strong>, and partitioned <strong style="color:#58A6FF;">Aurora pgvector + FORCE RLS</strong>.</td></tr>
      <tr style="background-color:#161B2244;"><td style="padding:9px; color:#D29922; font-weight:700;">DEPLOY</td><td style="padding:9px; font-weight:600; color:#E6EDF3;">CI Gates &amp; WORM Audit</td><td style="padding:9px;">Enforces automated <strong style="color:#58A6FF;">Bedrock Model Evaluation</strong> CI release gates (&sect;4.2), <strong style="color:#3FB950;">Profile C</strong> shadow replay, and retention-configurable (7-year default) <strong style="color:#58A6FF;">S3 Object Lock</strong> receipts.</td></tr>
    </tbody>
  </table>
  <div style="background-color:#161B22; border-left:4px solid #3FB950; padding:10px 14px; font-size:12.5px; color:#C9D1D9; line-height:1.55;">
    <strong style="color:#3FB950;">Product Quality Gates &mdash; DoR &amp; DoD:</strong> A feature is <strong>Ready (DoR)</strong> only when its tenant RLS impact, golden-set eval slice (<code style="color:#A371F7;">N=1,500</code>), and FinOps token budget are defined. A feature is <strong>Done (DoD)</strong> only when CI faithfulness (<code style="color:#3FB950;">&gt;= 0.90</code>), <code style="color:#F85149;">0.00%</code> RLS leakage tests, OPA policy checks, and WORM audit schema validation pass in staging.
  </div>
<div style="background-color:#161B22; border-left:4px solid #64DFDF; padding:10px 14px; margin-top:10px; font-size:12.5px; color:#C9D1D9; line-height:1.55;">
    <strong style="color:#64DFDF;">4D Product Lifecycle &harr; AI-DLC Software Factory Crosswalk (&sect;15.3 &amp; ADR-10):</strong> Product discovery and design (<strong style="color:#58A6FF;">DISCOVER &rarr; DESIGN</strong>) map directly to <strong style="color:#F0F6FC;">AI-DLC Inception</strong> (elaborating specs into <code style="color:#D2A8FF; background:#0D1117; padding:1px 5px; border-radius:4px;">policies/mcp/traceability_manifest.yaml</code>); engineering build and CI verification (<strong style="color:#3FB950;">DEVELOP</strong>) map to <strong style="color:#F0F6FC;">AI-DLC Construction</strong> (sandboxed synthesis + sub-500ms <code style="color:#64DFDF; background:#0D1117; padding:1px 5px; border-radius:4px;">Jev</code> semantic supervision + unconditional Tier-3 deterministic tests); and gated canary/shadow operations (<strong style="color:#D29922;">DEPLOY</strong>) map to <strong style="color:#F0F6FC;">AI-DLC Operations</strong> (nightly sandbox adversarial red-teaming + Profile C drift telemetry).
  </div>
</div>



<div style="background-color:#0D1117; border:1px solid #30363D; border-left:4px solid #D29922; border-radius:8px; padding:16px; margin-top:12px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
<h3 style="color:#D29922; border-left:4px solid #D29922; padding-left:10px; margin-top:0; margin-bottom:10px; font-size:16px;">🟧 1.9 Commercial Discipline: Discovery Evidence, Market Sizing, Buyers, Procurement &amp; Adoption Economics</h3><p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:10px;">This section records what is established and what remains to be validated. <strong style="color:#D29922;">Personas in this document are target customer hypotheses</strong> unless and until they are supported by customer interviews; this PRD does not imply that customer discovery has taken place.</p>  <table style="width:100%; border-collapse:collapse; font-size:13px; color:#C9D1D9; line-height:1.5; margin-bottom:12px;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;"><th style="width:20%; text-align:left; padding:9px; color:#D29922; font-weight:700;">Area</th><th style="width:28%; text-align:left; padding:9px; color:#D29922; font-weight:700;">Why it matters</th><th style="width:52%; text-align:left; padding:9px; color:#D29922; font-weight:700;">Status and required evidence</th></tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;"><strong style="color:#58A6FF;">Customer discovery</strong></td><td style="padding:9px;">Establishes whether the problem and solution are validated</td><td style="padding:9px;">Not evidenced in this PRD. Plan: structured interviews with BSA/AML analysts, BSA officers, MRM validators, CISOs, and FinOps owners; record count, roles, institutions, and quotes; update A-1 to A-4 from findings.</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;"><strong style="color:#58A6FF;">TAM / SAM / SOM</strong></td><td style="padding:9px;">Makes the opportunity measurable</td><td style="padding:9px;">Method only: TAM = institutions in scope &times; annual spend on alert triage and model-governance tooling; SAM = those on AWS with Tier-1 / Tier-2 compliance operations; SOM = reachable share within a stated horizon. Inputs must be sourced and dated; no figures are asserted here.</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;"><strong style="color:#58A6FF;">Buyer vs. user</strong></td><td style="padding:9px;">The CIO/CRO may approve while BSA analysts use the product</td><td style="padding:9px;">Buyers: CIO, CRO, Chief Compliance Officer, CISO, MRM head. Users: BSA/AML analysts and checkers. Value propositions and success metrics are stated separately for each.</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;"><strong style="color:#58A6FF;">Procurement &amp; security approval journey</strong></td><td style="padding:9px;">Enterprise sales depend on these gates</td><td style="padding:9px;">Map: vendor risk assessment, security questionnaire, architecture review, MRM intake, legal / data-processing terms, pilot agreement. Record expected duration and owner per gate.</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;"><strong style="color:#58A6FF;">Competitor evidence</strong></td><td style="padding:9px;">Avoids unsupported differentiation claims</td><td style="padding:9px;">Every comparison in Table 1.7.1-A requires a cited public source and date; claims without a source are marked <em>unverified</em> and not used in external material.</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;"><strong style="color:#58A6FF;">Prioritization framework</strong></td><td style="padding:9px;">Shows disciplined investment decisions</td><td style="padding:9px;">Score candidate features on risk reduction, analyst-hours saved, regulatory necessity, effort, and dependency; mandatory baseline items (&sect;10.1-B) are not traded off against commercial extras.</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;"><strong style="color:#58A6FF;">Adoption economics</strong></td><td style="padding:9px;">Shows whether workflow change creates value</td><td style="padding:9px;">Adoption rate &times; measured handling-time reduction &times; loaded cost, less change-management and training cost (&sect;3.8.1).</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;"><strong style="color:#58A6FF;">Implementation cost &amp; payback</strong></td><td style="padding:9px;">Helps the CIO/CFO evaluate the purchase</td><td style="padding:9px;">To be populated (&sect;3.8.1); payback and ROI shown at four volumes.</td></tr>
    </tbody>
  </table>
</div>

<h2 id="s2" style="color:#58A6FF;border-bottom:2px solid #58A6FF;padding-bottom:6px;margin-top:28px;">🟦 2. System Architecture: The AWS 19-Layer Governance Kernel</h2>

<div style="background-color:#161B22; border-left:4px solid #58A6FF; padding:14px 18px; border-radius:6px; margin:14px 0; font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif; color:#E6EDF3; font-size:13.5px; line-height:1.55;">
<div style="font-size:12px; font-weight:700; letter-spacing:0.8px; color:#58A6FF; text-transform:uppercase; margin-bottom:6px;">🟦 ARCHITECTURAL TOPOLOGY PRINCIPLE</div>
Hermes AI OS decomposes enterprise AI execution into <strong>19 decoupled logical layers</strong> across operational planes. Every service-to-service call traverses private AWS backbone endpoints (<strong>AWS PrivateLink</strong>) with zero public internet ingress or egress in production subnets.
</div>


<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-bottom:14px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#58A6FF; border-left:4px solid #58A6FF; padding-left:10px; margin-top:0; margin-bottom:10px; font-size:16px;">🟦 2.1 End-to-End No-Public-Internet Request Topology &amp; AWS Control Plane Flow</h3>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin:0;">
    Every enterprise transaction or investigative query traverses a deterministic, no-public-Internet control plane inside the bank&rsquo;s private AWS VPC. Rather than allowing applications to invoke foundation models directly, <strong style="color:#58A6FF;">Hermes AI OS</strong> intercepts traffic at the private API perimeter, tokenizes sensitive PII, evaluates cache and deterministic Straight-Through Processing (STP) fast paths, and routes only verified complex workloads into bounded <strong style="color:#A371F7;">LangGraph</strong> reasoning and <strong style="color:#58A6FF;">Amazon Bedrock</strong> inference before sealing an immutable audit receipt.
  </p>
</div>


```mermaid
%%{init: {"theme":"dark","flowchart":{"curve":"basis","htmlLabels":true,"nodeSpacing":45,"rankSpacing":60,"padding":16},"themeVariables":{"background":"#0D1117","primaryColor":"#161B22","primaryTextColor":"#E6EDF3","primaryBorderColor":"#58A6FF","lineColor":"#8B949E","fontSize":"15px","fontFamily":"Segoe UI, sans-serif"}}}%%
flowchart TB
    Client(["🏦 Core Banking / Compliance Client<br/>mTLS · Private API Gateway + AWS WAF"])

    subgraph IN["🟦 INGRESS · SAFETY · CACHE PLANE (L1–L5)"]
        direction TB
        L1_3["<b>L1–L3</b> · Perimeter, IAM Tenant Binding<br/>Bedrock Guardrails: PII Masking + Injection Shield"]
        L4_5["<b>L4–L5</b> · Amazon Textract Parser<br/>ElastiCache Valkey Tenant Semantic Cache"]
    end

    subgraph MPM["🟪 MODEL PM CONTROL PLANE (L6 · L14)"]
        direction TB
        L6{{"<b>L6a</b> · In-Process ONNX Complexity Router (under 18 ms)<br/><b>L6b</b> · Independently governed Risk Classifier"}}
        L14["<b>L14</b> · SageMaker Model Registry + AppConfig<br/>Prompt / Model Promotion Gates"]
    end

       subgraph FAST["🟩 TIER 0 · STP FAST PATH (35%)"]
        L7["<b>L7</b> · Step Functions Express STP<br/>Deterministic rules · under 120 ms"]
    end


    subgraph AGENT["🟦 AGENTIC RUNTIME · TIER 1 + TIER 2 (65%)"]
        direction TB
        L8_10["<b>L8–L10</b> · SQS FIFO + ECS LangGraph<br/>3-Turn Trajectory Governor"]
        L11_12["<b>L11–L12</b> · Aurora pgvector + RLS<br/>KMS Tenant CMKs"]
        L13["<b>L13</b> · Bedrock Model Grid<br/>Nova Micro / Haiku vs Sonnet / Nova Pro"]
        L15["<b>L15</b> · Lambda Tool Sandbox<br/>zero-internet private subnet"]
    end

    L18{{"<b>L18</b> · Faithfulness & Grounding Gate<br/>Score ≥ 0.90 AND Risk P below operating threshold"}}

    subgraph HITL["🟧 HUMAN-IN-THE-LOOP (L16)"]
        L16["<b>L16</b> · HITL Gateway<br/>SQS FIFO + Step Functions + Investigator Portal"]
    end

    subgraph AUD["🟩 AUDIT · TELEMETRY · FINOPS (L17 · L19)"]
        L17_19["<b>L17 + L19</b> · CloudWatch + X-Ray + AWS Budgets<br/>S3 Object Lock WORM Ledger · retention configurable (7-yr default)"]
    end

    Client ==> L1_3
    L1_3 ==> L4_5
    L4_5 -->|"Cache hit: verified, context-independent answers only (PDFG-checked)"| L17_19
    L4_5 ==>|"Cache miss"| L6
    L14 -.->|"approved model + prompt versions"| L6
    L6 ==>|"Tier 0: low risk / rule match"| L7
    L6 ==>|"Tier 1 + Tier 2: needs inference"| L8_10
    L8_10 <--> L11_12
    L8_10 <--> L13
    L8_10 <--> L15
    L7 -->|"Rule-Hash & Schema Only<br/>(Bypasses L18 NLI/LLM Judge)"| L17_19
    L13 ==> L18
    L18 ==>|"Verified pass"| L17_19
    L18 ==>|"Score under 0.90 OR Risk P at or above threshold"| L16
    L16 ==> L17_19

    classDef blue fill:#0D2A4A,stroke:#58A6FF,color:#E6EDF3,stroke-width:3px;
    classDef purple fill:#2A1A4D,stroke:#A371F7,color:#E6EDF3,stroke-width:3px;
    classDef green fill:#0F2E1A,stroke:#3FB950,color:#E6EDF3,stroke-width:3px;
    classDef amber fill:#3A2A08,stroke:#D29922,color:#E6EDF3,stroke-width:3px;
    classDef red fill:#3D1214,stroke:#F85149,color:#E6EDF3,stroke-width:3px;
    class Client,L4_5,L8_10,L11_12,L15 blue;
    class L1_3 red;
    class L6,L13,L14 purple;
    class L7,L17_19,L18 green;
    class L16 amber;
    linkStyle default stroke:#8B949E,stroke-width:2px;
    style IN fill:#0B1B2E,stroke:#58A6FF,stroke-width:2px,color:#58A6FF
    style MPM fill:#1A1030,stroke:#A371F7,stroke-width:2px,color:#A371F7
    style FAST fill:#0A1F12,stroke:#3FB950,stroke-width:2px,color:#3FB950
    style AGENT fill:#0B1B2E,stroke:#58A6FF,stroke-width:2px,color:#58A6FF
    style HITL fill:#241A05,stroke:#D29922,stroke-width:2px,color:#D29922
    style AUD fill:#0A1F12,stroke:#3FB950,stroke-width:2px,color:#3FB950
```

  <div style="background-color:#161B22; border:1px solid #30363D; border-left:4px solid #58A6FF; border-radius:6px; padding:12px 16px; margin-top:10px; margin-bottom:14px; color:#C9D1D9; font-size:13px; line-height:1.6; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <strong style="color:#58A6FF;">Executive Inference (Section 2.1 Topology &mdash; No-Public-Internet Governance Funnel):</strong> Rather than exposing foundation models directly to raw banking payloads, <strong style="color:#58A6FF;">Hermes AI OS</strong> acts as a progressive governance funnel inside a private AWS PrivateLink VPC with no public Internet ingress or egress. Incoming traffic is stripped of raw PII at the perimeter (<strong style="color:#58A6FF;">L3 KMS Token Vault</strong>), resolved cheaply whenever possible via semantic caching (<strong style="color:#3FB950;">L5 Valkey</strong>) and deterministic rules (<strong style="color:#3FB950;">L7 Step Functions STP</strong>), and routed to <strong style="color:#A371F7;">LangGraph + Amazon Bedrock</strong> only when complex reasoning is required—guaranteeing that Tier-0 STP clears via deterministic rule-hash verification while LLM responses pass <strong style="color:#3FB950;">Layer 18&rsquo;s tiered schema/grounding gate (&gt;= 0.90 for RAG synthesis)</strong> before sealing an immutable <strong style="color:#D29922;">Layer 19 S3 WORM</strong> receipt.</div>
</div>

> **Design note (cache correctness):** only responses that previously passed the L18 gate may be written to the L5 semantic cache. A cache hit therefore replays an already-verified answer; it must never replay an escalated or unverified one. The cache hit similarity threshold (proposed <code style="color:#3FB950;background:#161B22;padding:1px 5px;border-radius:4px;">cosine &gt;= 0.96</code>) is a tunable that must be validated against the Golden Set before production.


<div style="background-color:#0D1117; border:1px solid #30363D; border-left:4px solid #58A6FF; border-radius:8px; padding:16px; margin-top:12px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
<h3 style="color:#58A6FF; border-left:4px solid #58A6FF; padding-left:10px; margin-top:0; margin-bottom:10px; font-size:16px;">🟦 2.1.1 Policy &amp; Data Freshness Gate (PDFG) &mdash; Safety Boundary for Semantic Caching and Contextual STP</h3><p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:10px;">A previously verified answer is not automatically a valid answer for a new transaction. Layer 5 (semantic cache) and the contextual Tier-0 STP suppression rules therefore sit behind a <strong style="color:#58A6FF;">Policy &amp; Data Freshness Gate</strong> that must pass <em>before</em> any cached or pre-cleared result can be reused. A cached result must never become a path around updated sanctions lists, changed customer risk, new transaction information, revised policy, changed account restrictions, or changed counterparty relationships.</p>

<blockquote style="border-left:4px solid #F85149; background-color:#161B22; padding:10px 14px; margin:10px 0; font-size:13px; color:#C9D1D9;">
  <strong style="color:#F85149;">Mandatory Fail-Safe Cache Bypass Invariant (R-15):</strong> If any freshness version tag (sanctions list hash, policy version, customer KYC risk tier, or Valkey TTL metadata) is <strong>missing, malformed, expired, or unreachable</strong>, Layer 2 MUST immediately bypass both semantic cache and Tier-0 STP suppression, route the request to live RAG/LLM evaluation, and emit a <code>CACHE_BYPASS_STALE</code> telemetry event. Stale cache entries are never served under uncertainty.
</blockquote>



<h4 style="color:#58A6FF; margin-top:12px; margin-bottom:6px; font-size:14.5px;">📋 Table 2.1.1-A &mdash; PDFG Freshness Dimensions, Cache-Key Binding &amp; Invalidation</h4>  <table style="width:100%; border-collapse:collapse; font-size:13px; color:#C9D1D9; line-height:1.5; margin-bottom:12px;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;"><th style="width:24%; text-align:left; padding:9px; color:#58A6FF; font-weight:700;">Freshness dimension</th><th style="width:38%; text-align:left; padding:9px; color:#58A6FF; font-weight:700;">Bound into the cache key / STP rule as</th><th style="width:38%; text-align:left; padding:9px; color:#58A6FF; font-weight:700;">Invalidation or re-evaluation trigger</th></tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;">Sanctions &amp; watch-list data</td><td style="padding:9px;"><code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">sanctions_list_version</code> (signed snapshot ID)</td><td style="padding:9px;">Any new list snapshot &rarr; all dependent entries invalid; transaction decisions re-evaluated</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;">Policy / rule bundle</td><td style="padding:9px;"><code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">policy_bundle_version</code> (OPA + STP rule-hash)</td><td style="padding:9px;">Policy or rule publication via AppConfig &rarr; entries invalid</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;">Customer risk state</td><td style="padding:9px;"><code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">customer_risk_state_version</code></td><td style="padding:9px;">Risk-rating, KYC refresh, or adverse-media change event (EventBridge)</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;">Account restrictions &amp; holds</td><td style="padding:9px;"><code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">account_restriction_version</code></td><td style="padding:9px;">Any restriction, freeze, or legal-hold change</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;">Counterparty relationships</td><td style="padding:9px;"><code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">counterparty_graph_version</code></td><td style="padding:9px;">New or changed counterparty / corridor relationship</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;">Model, prompt &amp; guardrail lineage</td><td style="padding:9px;"><code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">router_model_version</code>, <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">prompt_version_sha</code>, <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">guardrail_policy_version</code></td><td style="padding:9px;">Any promotion, rollback, or retirement (&sect;3.6)</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;">Transaction attributes</td><td style="padding:9px;">Not cacheable &mdash; always evaluated live</td><td style="padding:9px;">Every transaction decision is re-scored against current rules, list version, attributes, and risk state</td></tr>
    </tbody>
  </table><ul style="color:#C9D1D9; font-size:13.5px; line-height:1.6; margin:0 0 8px 0; padding-left:20px;">
    <li style="margin-bottom:5px;"><strong style="color:#3FB950;">Cacheable classes (allow-list):</strong> only explicitly defined, versioned, context-independent operations (for example, regulatory-text question answering against a pinned corpus version, or document-structure extraction). Each class is registered with an owner and a maximum age.</li>
    <li style="margin-bottom:5px;"><strong style="color:#F85149;">Non-cacheable (deny-list):</strong> transaction decisions, sanctions-related outcomes, SAR-related drafts, and anything that depends on customer, account, or counterparty state. For these, a cache lookup may only supply a <em>candidate</em>; the full rules, list version, attributes, and risk state are re-evaluated before release.</li>
    <li style="margin-bottom:5px;"><strong style="color:#D29922;">Contextual STP suppression:</strong> pre-cleared recurring corridors (&sect;3.2.2) are valid only while every dimension in Table 2.1.1-A is unchanged; otherwise the suppression record is ignored and the alert follows the normal band policy (&sect;3.3.2).</li>
    <li style="margin-bottom:5px;"><strong style="color:#F85149;">Fail-safe:</strong> if any freshness token cannot be read, the gate fails closed (cache bypass, normal routing) and emits a <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">PDFG_STALE</code> metric; sanctions-related traffic never uses a cached clearance.</li>
  </ul><div style="background-color:#161B22; border:1px solid #30363D; border-left:4px solid #D29922; border-radius:6px; padding:12px 16px; margin-top:10px; margin-bottom:14px; color:#C9D1D9; font-size:13px; line-height:1.6; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <strong style="color:#D29922;">Design note.</strong> The gate protects the unit economics (cache and STP savings on genuinely context-independent work) without weakening the financial-crime control objective. Savings from cached reuse must be reported <em>net</em> of PDFG bypass rate (&sect;3.8.1).
</div>
</div>



<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-bottom:16px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
<h3 style="color:#58A6FF;border-left:4px solid #58A6FF;padding-left:10px;">🟦 2.2 Master 19-Layer AWS Architecture Crosswalk</h3>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:12px;">
    To eliminate brittle point-to-point integrations and enforce uniform regulatory compliance across all AI workloads, <strong style="color:#58A6FF;">Hermes AI OS</strong> organizes every request through a deterministic <strong style="color:#58A6FF;">19-layer governance stack</strong> mapped exclusively to managed, no-public-Internet AWS primitives:
  </p>
  <ul style="color:#C9D1D9; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:0; padding-left:20px;">
    <li style="margin-bottom:6px;"><strong style="color:#58A6FF;">Defense-in-Depth Perimeter (L1–L4):</strong> Authenticates tenant identity, tokenizes sensitive PII via the <strong style="color:#58A6FF;">Aurora KMS Vault</strong> before model exposure, and scans ingested documents to block prompt injection and corpus poisoning.</li>
    <li style="margin-bottom:6px;"><strong style="color:#A371F7;">Cost- &amp; Risk-Aware Routing (L5–L7):</strong> Resolves repeat queries in <strong style="color:#58A6FF;">ElastiCache Valkey</strong>, routes low-risk traffic through deterministic <strong style="color:#58A6FF;">Step Functions STP</strong> (<code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">&lt; 120 ms</code>), and scores complex prompts in <code style="color:#D29922; background:#161B22; padding:1px 5px; border-radius:4px;">&lt; 18 ms</code>.</li>
    <li style="margin-bottom:6px;"><strong style="color:#58A6FF;">Governed Execution &amp; Unified Storage (L8–L15):</strong> Orchestrates bounded <strong style="color:#58A6FF;">LangGraph</strong> workflows on <strong style="color:#58A6FF;">ECS Fargate</strong> backed by a single partitioned <strong style="color:#58A6FF;">Aurora PostgreSQL (<code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">pgvector</code> + RLS)</strong> core and VPC-private <strong style="color:#58A6FF;">Amazon Bedrock</strong> inference.</li>
    <li><strong style="color:#D29922;">Human Oversight, Faithfulness &amp; Audit (L16–L19):</strong> Validates grounding (<code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">&gt;= 0.90</code>), escalates high-risk decisions to <strong style="color:#D29922;">L16 HITL Gateway</strong> with re-hydrated context, and seals every decision in a retention-configurable (7-year default) <strong style="color:#58A6FF;">S3 Object Lock</strong> ledger.</li>
  </ul>
</div>

<div style="background-color:#161B22; border:1px solid #30363D; border-left:4px solid #58A6FF; border-radius:6px; padding:12px 16px; margin-top:10px; margin-bottom:18px; color:#C9D1D9; font-size:13px; line-height:1.6;">
  <strong style="color:#58A6FF;">Architectural Taxonomy Note (Operational Planes):</strong> The <em>Operational Plane</em> column groups the 19 execution layers into logical architectural swimlanes rather than 1:1 labels. For example, <strong style="color:#58A6FF;">L1</strong> (perimeter WAF/rate limits) and <strong style="color:#58A6FF;">L2</strong> (cryptographic tenant IAM identity) both reside within the <em>Ingress &amp; Security</em> plane while enforcing distinct defense-in-depth controls.
</div>


<table style="width:100%; border-collapse:collapse; background-color:#0D1117; color:#C9D1D9; font-size:13px; margin:14px 0 18px 0; border:1px solid #30363D; line-height:1.5;">
  <thead>
    <tr style="background-color:#161B22; border-bottom:2px solid #30363D; text-align:left;">
      <th style="text-align:center; padding:10px 8px; color:#58A6FF; width:7%;">Layer</th>
      <th style="padding:10px 10px; color:#58A6FF; width:17%;">Operational Plane</th>
      <th style="padding:10px 10px; color:#F0F6FC; width:18%;">Component Name</th>
      <th style="padding:10px 10px; color:#F0F6FC; width:33%;">Core Responsibility</th>
      <th style="padding:10px 10px; color:#A371F7; width:25%;">AWS-Native Implementation</th>
    </tr>
  </thead>
  <tbody>
    <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
      <td style="text-align:center; padding:10px 8px; color:#58A6FF; font-weight:700; font-family:monospace;">L1</td>
      <td style="padding:10px; color:#58A6FF; font-weight:700;">Ingress &amp; Security</td>
      <td style="padding:10px; color:#E6EDF3; font-weight:600;">Edge API Perimeter</td>
      <td style="padding:10px;">Rate limiting, WAF inspection, and JSON schema enforcement</td>
      <td style="padding:10px;"><strong style="color:#58A6FF;">Amazon API Gateway (Private)</strong> + <strong style="color:#58A6FF;">AWS WAF</strong></td>
    </tr>
    <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
      <td style="text-align:center; padding:10px 8px; color:#58A6FF; font-weight:700; font-family:monospace;">L2</td>
      <td style="padding:10px; color:#58A6FF; font-weight:700;">Ingress &amp; Security</td>
      <td style="padding:10px; color:#E6EDF3; font-weight:600;">Workload &amp; Tenant Identity</td>
      <td style="padding:10px;">Zero-trust authentication and cryptographic tenant token binding</td>
      <td style="padding:10px;"><strong style="color:#58A6FF;">AWS IAM Roles Anywhere</strong> / <strong style="color:#58A6FF;">Private Enterprise Corporate IdP (OIDC / SAML 2.0 + Hardware MFA)</strong></td>
    </tr>
    <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
      <td style="text-align:center; padding:10px 8px; color:#58A6FF; font-weight:700; font-family:monospace;">L3</td>
      <td style="padding:10px; color:#F85149; font-weight:700;">Safety &amp; Privacy</td>
      <td style="padding:10px; color:#E6EDF3; font-weight:600;">Reversible PII Token Vault &amp; Shield</td>
      <td style="padding:10px;">Replaces natural-person NPPI with deterministic keyed-HMAC tokens (<code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">[PERSON_7f3a9c]</code>, <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">[ACCT_4b91e2]</code>) backed by KMS-encrypted vault; blocks jailbreaks</td>
      <td style="padding:10px;"><strong style="color:#58A6FF;">Amazon Bedrock Guardrails</strong> + <strong style="color:#58A6FF;">Aurora KMS Token Vault</strong></td>
    </tr>
    <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
      <td style="text-align:center; padding:10px 8px; color:#58A6FF; font-weight:700; font-family:monospace;">L4</td>
      <td style="padding:10px; color:#58A6FF; font-weight:700;">Data &amp; Caching</td>
      <td style="padding:10px; color:#E6EDF3; font-weight:600;">Sanitized Document Parser</td>
      <td style="padding:10px;">Extracts KYC tables/PDFs and scans chunks via Guardrails before embedding to prevent RAG corpus poisoning</td>
      <td style="padding:10px;"><strong style="color:#58A6FF;">Amazon Textract</strong> + <strong style="color:#58A6FF;">Bedrock Guardrails (Ingest)</strong></td>
    </tr>
    <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
      <td style="text-align:center; padding:10px 8px; color:#58A6FF; font-weight:700; font-family:monospace;">L5</td>
      <td style="padding:10px; color:#3FB950; font-weight:700;">Performance &amp; FinOps</td>
      <td style="padding:10px; color:#E6EDF3; font-weight:600;">Tenant-Scoped Semantic Cache</td>
      <td style="padding:10px;">Serves only versioned, context-independent verified answers without invoking foundation models; gated by the Policy &amp; Data Freshness Gate (&sect;2.1.1)</td>
      <td style="padding:10px;"><strong style="color:#58A6FF;">Amazon ElastiCache (Valkey)</strong> (tenant-prefixed keys)</td>
    </tr>
    <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
      <td style="text-align:center; padding:10px 8px; color:#58A6FF; font-weight:700; font-family:monospace;">L6</td>
      <td style="padding:10px; color:#A371F7; font-weight:700;">Model Routing</td>
      <td style="padding:10px; color:#E6EDF3; font-weight:600;">Predictive Complexity Router</td>
      <td style="padding:10px;">
        L6a scores prompt complexity for tier routing; L6b is a separately governed financial-crime risk classifier (&sect;3.3.3) (<code style="color:#D29922; background:#161B22; padding:1px 5px; border-radius:4px;">&lt; 18 ms</code> warm inference)<br>
        <span style="color:#F59E0B; font-weight:700;">Jev Boundary (Gate D-10):</span> <span style="color:#C9D1D9;">R1.0&ndash;R2.0 runs self-hosted in-VPC ONNX only; <strong style="color:#64DFDF;">Jev</strong> (<code style="color:#79C0FF;">Choice/Score/Noul</code>) governs CI Software Factory (&sect;15.3) and is gated for live runtime scoring on <strong style="color:#F0F6FC;">Gate D-10</strong> (PrivateLink VPC + MRM sign-off).</span>
      </td>
      <td style="padding:10px;"><strong style="color:#58A6FF;">In-Process ONNX (ECS Fargate) + SageMaker Model Registry</strong></td>
    </tr>
    <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
      <td style="text-align:center; padding:10px 8px; color:#58A6FF; font-weight:700; font-family:monospace;">L7</td>
      <td style="padding:10px; color:#3FB950; font-weight:700;">Performance &amp; FinOps</td>
      <td style="padding:10px; color:#E6EDF3; font-weight:600;">Straight-Through Processing (STP)</td>
      <td style="padding:10px;">Deterministic rules bypass for low-risk clearances (bypasses LLM judge; rule-hash verified)</td>
      <td style="padding:10px;"><strong style="color:#58A6FF;">AWS Step Functions (Express Workflows)</strong></td>
    </tr>
    <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
      <td style="text-align:center; padding:10px 8px; color:#58A6FF; font-weight:700; font-family:monospace;">L8</td>
      <td style="padding:10px; color:#58A6FF; font-weight:700;">Agentic Runtime</td>
      <td style="padding:10px; color:#E6EDF3; font-weight:600;">Asynchronous Task Backbone</td>
      <td style="padding:10px;">Durable event decoupling, backpressure control, and DLQ handling</td>
      <td style="padding:10px;"><strong style="color:#58A6FF;">Amazon SQS (FIFO)</strong> + <strong style="color:#58A6FF;">Amazon EventBridge</strong></td>
    </tr>
    <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
      <td style="text-align:center; padding:10px 8px; color:#58A6FF; font-weight:700; font-family:monospace;">L9</td>
      <td style="padding:10px; color:#A371F7; font-weight:700;">Agentic Runtime</td>
      <td style="padding:10px; color:#E6EDF3; font-weight:600;">Multi-Agent State Orchestrator</td>
      <td style="padding:10px;">Coordinates Planner, Retriever, and Verifier nodes with checkpoints</td>
      <td style="padding:10px;"><strong style="color:#58A6FF;">Amazon ECS Fargate (LangGraph)</strong></td>
    </tr>
    <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
      <td style="text-align:center; padding:10px 8px; color:#58A6FF; font-weight:700; font-family:monospace;">L10</td>
      <td style="padding:10px; color:#F85149; font-weight:700;">Safety &amp; Governance</td>
      <td style="padding:10px; color:#E6EDF3; font-weight:600;">3-Turn Trajectory Governor</td>
      <td style="padding:10px;">Hard circuit breaker preventing infinite agent loops &amp; token runaway</td>
      <td style="padding:10px;"><strong>OPA Policy Engine / Step Functions State Cap</strong></td>
    </tr>
    <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
      <td style="text-align:center; padding:10px 8px; color:#58A6FF; font-weight:700; font-family:monospace;">L11</td>
      <td style="padding:10px; color:#58A6FF; font-weight:700;">Storage Invariant</td>
      <td style="padding:10px; color:#E6EDF3; font-weight:600;">Unified Relational + Vector Core</td>
      <td style="padding:10px;">Single source of truth for partitioned embeddings, metadata, and checkpoints</td>
      <td style="padding:10px;"><strong style="color:#58A6FF;">Amazon Aurora PostgreSQL (<code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">pgvector</code> + RLS + Partitioning)</strong></td>
    </tr>
    <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
      <td style="text-align:center; padding:10px 8px; color:#58A6FF; font-weight:700; font-family:monospace;">L12</td>
      <td style="padding:10px; color:#F85149; font-weight:700;">Safety &amp; Privacy</td>
      <td style="padding:10px; color:#E6EDF3; font-weight:600;">Envelope Encryption &amp; Secrets</td>
      <td style="padding:10px;">Tenant-specific Customer Managed Keys &amp; automated secret rotation</td>
      <td style="padding:10px;"><strong style="color:#58A6FF;">AWS KMS (CMKs)</strong> + <strong style="color:#58A6FF;">AWS Secrets Manager</strong></td>
    </tr>
    <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
      <td style="text-align:center; padding:10px 8px; color:#58A6FF; font-weight:700; font-family:monospace;">L13</td>
      <td style="padding:10px; color:#A371F7; font-weight:700;">Model Grid</td>
            <td style="padding:10px; color:#E6EDF3; font-weight:600;">Multi-Tier Foundation Inference</td>
      <td style="padding:10px;">Hosts fast tier (<code style="color:#A371F7; background:#161B22; padding:1px 5px; border-radius:4px;">Nova Micro / Haiku</code>) &amp; reasoning tier (<code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">Sonnet / Nova Pro</code>)</td>
      <td style="padding:10px;"><strong style="color:#58A6FF;">Amazon Bedrock (VPC PrivateLink Endpoint)</strong></td>
    </tr>
    <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
      <td style="text-align:center; padding:10px 8px; color:#58A6FF; font-weight:700; font-family:monospace;">L14</td>
      <td style="padding:10px; color:#A371F7; font-weight:700;">Model Grid</td>
      <td style="padding:10px; color:#E6EDF3; font-weight:600;">Prompt &amp; Model Registry</td>
      <td style="padding:10px;">Version-controlled system prompts, schemas, and model promotion gates</td>
      <td style="padding:10px;"><strong style="color:#58A6FF;">Amazon SageMaker Model Registry</strong> + <strong style="color:#58A6FF;">AWS AppConfig</strong></td>
    </tr>
    <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
      <td style="text-align:center; padding:10px 8px; color:#58A6FF; font-weight:700; font-family:monospace;">L15</td>
      <td style="padding:10px; color:#F85149; font-weight:700;">Safety &amp; Governance</td>
      <td style="padding:10px; color:#E6EDF3; font-weight:600;">Sandboxed Tool Execution</td>
      <td style="padding:10px;">Executes external ledger/sanctions API calls in isolated microVMs</td>
      <td style="padding:10px;"><strong style="color:#58A6FF;">AWS Lambda</strong> (private subnet, zero internet access)</td>
    </tr>
    <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
      <td style="text-align:center; padding:10px 8px; color:#58A6FF; font-weight:700; font-family:monospace;">L16</td>
      <td style="padding:10px; color:#D29922; font-weight:700;">Human-in-the-Loop</td>
      <td style="padding:10px; color:#E6EDF3; font-weight:600;">HITL Gateway &amp; Case Routing</td>
      <td style="padding:10px;">Escalates alerts to investigators through durable queues and a callback-paused workflow; re-hydrates PII tokens strictly inside the authorized investigator session (&sect;2.4.2)</td>
      <td style="padding:10px;"><strong style="color:#58A6FF;">AWS Step Functions (Standard, lambda:invoke.waitForTaskToken)</strong> + <strong style="color:#58A6FF;">HITL Token Broker Lambda + Amazon SQS (FIFO)<code style="color:#D2A8FF; background:#161B22; padding:1px 5px; border-radius:4px;"></code>)</strong> + <strong style="color:#58A6FF;">VPC Investigator Portal / Case-Manager Adapter</strong> + KMS Vault</td>
    </tr>
    <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
      <td style="text-align:center; padding:10px 8px; color:#58A6FF; font-weight:700; font-family:monospace;">L17</td>
      <td style="padding:10px; color:#3FB950; font-weight:700;">Telemetry &amp; FinOps</td>
      <td style="padding:10px; color:#E6EDF3; font-weight:600;">Unified Observability &amp; Budgets</td>
      <td style="padding:10px;">Tracks token cost per tenant, P95 latency, cache hit rate, and drift</td>
      <td style="padding:10px;"><strong style="color:#58A6FF;">Amazon CloudWatch</strong> + <strong style="color:#58A6FF;">AWS X-Ray</strong> + <strong style="color:#58A6FF;">AWS Budgets</strong></td>
    </tr>
    <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
      <td style="text-align:center; padding:10px 8px; color:#58A6FF; font-weight:700; font-family:monospace;">L18</td>
      <td style="padding:10px; color:#F85149; font-weight:700;">Tiered Faithfulness &amp; Schema Gate</td>
      <td style="padding:10px; color:#E6EDF3; font-weight:600;">Inline Grounding &amp; Schema Check</td>
      <td style="padding:10px;">
        <strong style="color:#F0F6FC;">Tiered Gate:</strong> <em style="color:#58A6FF;">Profile A (Tier 1)</em> enforces deterministic rule-hash, JSON schema &amp; calibrated risk-gate Three-Band Policy (&sect;3.3.2: <code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">P &lt; 0.0625</code> STP | <code style="color:#D29922; background:#161B22; padding:1px 5px; border-radius:4px;">0.0625&ndash;0.18</code> Verified | <code style="color:#F85149; background:#161B22; padding:1px 5px; border-radius:4px;">P &ge; 0.18</code> HITL) in <code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">&lt; 25 ms</code>; <em style="color:#A371F7;">Profile B (Tier 2)</em> executes async NLI faithfulness (<code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">&ge; 0.90</code>) &amp; Golden-Set regression (<code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">&ge; 0.96</code>)
      </td>
      <td style="padding:10px;"><strong style="color:#58A6FF;">Amazon Bedrock Guardrails</strong> (Contextual Grounding NLI) + Pydantic v2</td>
    </tr>
    <tr style="vertical-align:top;">
      <td style="text-align:center; padding:10px 8px; color:#58A6FF; font-weight:700; font-family:monospace;">L19</td>
      <td style="padding:10px; color:#D29922; font-weight:700;">Audit &amp; Compliance</td>
      <td style="padding:10px; color:#E6EDF3; font-weight:600;">Immutable Compliance Ledger</td>
      <td style="padding:10px;">Sharded Merkle-tree WORM audit trail of tokenized prompt, context, model ARN, and output sealed every 5s</td>
      <td style="padding:10px;"><strong style="color:#58A6FF;">Amazon S3 with Object Lock</strong> (Compliance Mode &mdash; configurable retention; 7-yr default)</td>
    </tr>
  </tbody>
</table>



<div style="background-color:#0D1117; border:1px solid #30363D; border-left:4px solid #58A6FF; border-radius:8px; padding:16px; margin-top:12px; margin-bottom:18px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h4 style="color:#58A6FF; margin-top:0; margin-bottom:10px; font-size:14.5px;">🟦 Operational Plane Swimlane Taxonomy (How Layers Group Together)</h4>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:10px;">
    In the crosswalk table above, the <strong style="color:#58A6FF;">Operational Plane</strong> column acts as a logical architectural swimlane rather than a 1:1 label. Multiple layers intentionally share a plane while executing distinct defense-in-depth controls:
  </p>
  <ul style="color:#C9D1D9; font-size:13.5px; line-height:1.6; margin:0; padding-left:20px;">
    <li style="margin-bottom:5px;"><strong style="color:#58A6FF;">Ingress &amp; Security Plane:</strong> <strong>L1</strong> enforces network perimeter WAF and rate limits, while <strong>L2</strong> validates cryptographic tenant identity and IAM token binding.</li>
    <li style="margin-bottom:5px;"><strong style="color:#3FB950;">Performance &amp; FinOps Plane:</strong> <strong>L5</strong> resolves repeat semantic queries via <strong style="color:#58A6FF;">ElastiCache Valkey</strong>, while <strong>L7</strong> bypasses LLMs entirely for low-risk rules via <strong style="color:#58A6FF;">Step Functions STP</strong>.</li>
    <li style="margin-bottom:5px;"><strong style="color:#A371F7;">Agentic Runtime Plane:</strong> <strong>L8</strong> manages asynchronous message queues and backpressure (<strong style="color:#58A6FF;">SQS / EventBridge</strong>), while <strong>L9</strong> executes the stateful <strong style="color:#58A6FF;">LangGraph</strong> reasoning loop on <strong style="color:#58A6FF;">ECS Fargate</strong>.</li>
    <li style="margin-bottom:5px;"><strong style="color:#F85149;">Safety &amp; Governance Plane:</strong> <strong>L10</strong> enforces the hard 3-turn reasoning loop limit (<strong style="color:#58A6FF;">OPA / Step Functions</strong>), while <strong>L15</strong> isolates external tool and API execution inside private <strong style="color:#58A6FF;">Lambda</strong> microVMs.</li>
    <li><strong style="color:#A371F7;">Model Grid Plane:</strong> <strong>L13</strong> serves live multi-tier model inference (<strong style="color:#58A6FF;">Amazon Bedrock</strong>), while <strong>L14</strong> governs prompt/model versioning and release promotion (<strong style="color:#58A6FF;">SageMaker Model Registry</strong>).</li>
  </ul>
</div>



<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#58A6FF; border-left:4px solid #58A6FF; padding-left:10px; margin-top:0; margin-bottom:12px; font-size:16px;">🟦 2.3 Agentic Loop Control: Layer 10 Trajectory Governor Sequence</h3>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:12px;">
    Autonomous multi-agent workflows (<strong style="color:#A371F7;">Profile B: Hermes-Scribe</strong>) risk infinite reasoning loops, redundant tool calls, and runaway token spend when source documents are ambiguous or conflicting. <strong style="color:#58A6FF;">Layer 10 (Trajectory Governor)</strong> acts as a deterministic circuit breaker inside the <strong style="color:#58A6FF;">ECS Fargate LangGraph</strong> runtime, enforcing hard execution boundaries before every reasoning step and tool invocation:
  </p>
  <ul style="color:#C9D1D9; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:12px; padding-left:20px;">
    <li style="margin-bottom:6px;"><strong style="color:#58A6FF;">Hard 3-Turn Hop Cap:</strong> Restricts any single investigation trajectory to a maximum of <code style="color:#D29922; background:#161B22; padding:1px 5px; border-radius:4px;">3 agent turns</code> (<em>Plan &rarr; Retrieve/Tool &rarr; Synthesize</em>), preventing recursive self-correction loops.</li>
    <li style="margin-bottom:6px;"><strong style="color:#3FB950;">Token &amp; Tool Budget Ceiling:</strong> Tracks cumulative prompt/completion tokens and external API calls (<strong style="color:#58A6FF;">Layer 15 Lambda</strong>) per request ID, halting execution immediately if the per-case FinOps threshold is reached.</li>
    <li style="margin-bottom:6px;"><strong style="color:#F85149;">Semantic Loop &amp; Policy Interception:</strong> Evaluates every proposed tool call against <strong style="color:#58A6FF;">OPA (Open Policy Agent)</strong> rules and detects duplicate tool arguments, blocking unauthorized ledger queries or circular retries.</li>
    <li><strong style="color:#D29922;">Graceful HITL Escalation:</strong> When a trajectory hits the 3-turn ceiling without reaching the <code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">&gt;= 0.92</code> faithfulness bar, Layer 10 cleanly snapshots the partial state to <strong style="color:#58A6FF;">Aurora PostgreSQL</strong> and escalates the case to <strong style="color:#D29922;">L16 HITL Gateway</strong> rather than failing with a timeout error.</li>
  </ul>
</div>


```mermaid
%%{init: {"theme":"dark","themeVariables":{"background":"#0D1117","primaryColor":"#161B22","primaryTextColor":"#E6EDF3","primaryBorderColor":"#58A6FF","lineColor":"#8B949E","actorBkg":"#0D2A4A","actorBorder":"#58A6FF","actorTextColor":"#E6EDF3","signalColor":"#C9D1D9","signalTextColor":"#E6EDF3","noteBkgColor":"#3A2A08","noteTextColor":"#E6EDF3","noteBorderColor":"#D29922","fontFamily":"Segoe UI, sans-serif"}}}%%
sequenceDiagram
    autonumber
    participant Orch as L9: LangGraph Orchestrator
    participant Gov as L10: Trajectory Governor (OPA)
    participant DB as L11: Aurora pgvector (RLS)
    participant LLM as L13: Amazon Bedrock
    participant Gate as L18: Faithfulness Gate
    participant HITL as L16: HITL Gateway (SQS FIFO + Step Functions)

    Orch->>Gov: Request Turn 1 Budget Allocation
    Gov-->>Orch: Approved (Turn 1 of 3 | Profile B Cap: 12,000)
    Orch->>DB: Hybrid Vector + Lexical Query (tenant_id bound)
    DB-->>Orch: Top-5 Reranked Regulatory Chunks
    Orch->>LLM: Synthesize Compliance Assessment
    LLM-->>Orch: Candidate Output + Citations
    Orch->>Gate: Evaluate Grounding Score
    alt Faithfulness >= 0.90 AND Three-Band Policy (§3.3.2: P < 0.0625 STP | 0.0625–0.18 Verified | P >= 0.18 HITL)
        rect rgb(15, 46, 26)
        Gate-->>Orch: PASS (Autonomous Release)
        end
    else Faithfulness < 0.90 AND Turn < 3
        rect rgb(58, 42, 8)
        Gate-->>Orch: RETRY (Refine Retrieval Query)
        Orch->>Gov: Request Turn 2 (Up to Max 3 Turns)
        end
    else Max Turns (3) Reached OR Risk P >= 0.18
        rect rgb(61, 18, 20)
        Gov-->>HITL: CIRCUIT BREAKER TRIPPED - Escalate Evidence Bundle
        end
    end
    Note over Gov,HITL: Every outcome is sealed to L19 (S3 Object Lock WORM)
```

<div style="background-color:#161B22; border:1px solid #30363D; border-left:4px solid #58A6FF; border-radius:6px; padding:12px 16px; margin-top:10px; margin-bottom:18px; color:#C9D1D9; font-size:13px; line-height:1.6; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <strong style="color:#58A6FF;">Executive Inference (Section 2.3 Sequence &mdash; Bounded Self-Correction &amp; Fail-Safe Escalation):</strong> Every agent reasoning cycle is governed by a deterministic pre-flight budget check (<strong style="color:#58A6FF;">L10 OPA</strong>) and a post-generation grounding gate (<strong style="color:#3FB950;">L18 Faithfulness</strong>). 
  Low-risk responses clearing <code>Faithfulness &gt;= 0.90</code> and the bounded <strong>Three-Band Risk Policy (&sect;3.3.2)</strong>—where <strong>Band 1 (<code>P &lt; 0.0625</code> theoretical / calibrated floor)</strong> is eligible for Tier-0 STP auto-clearance (excluding OFAC/PEP/subpoena/SAR) and <strong>Band 2 (<code>0.0625 &le; P &lt; 0.18</code>)</strong> completes Tier-1/2 verification—release without human escalation.
   Under-grounded drafts trigger bounded query refinement up to a hard <code style="color:#D29922; background:#0D1117; padding:1px 5px; border-radius:4px;">3-turn ceiling</code>, while any unresolved trajectory or  Band 3 high-risk hit ( P >= 0.18, Open Decision D-1 ) escalates gracefully to <strong style="color:#D29922;">L16 HITL Gateway</strong>—eliminating infinite loops and unverified autonomous clearances.
</div>


<div style="background-color:#161B22; border-left:4px solid #F85149; padding:14px 18px; border-radius:6px; margin:14px 0; font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif; color:#E6EDF3; font-size:13.5px; line-height:1.55;">
<div style="font-size:12px; font-weight:700; letter-spacing:0.8px; color:#F85149; text-transform:uppercase; margin-bottom:6px;">🟥 CIRCUIT-BREAKER SEMANTICS</div>
<strong style="color:#E6EDF3;">Hard limits:</strong> maximum <strong>3 turns</strong> per request and profile-specific turn &amp; session token caps (<code style="color:#58A6FF;">&le; 2,000</code> total tokens for Profile A Tier-1 screening; up to <code style="color:#58A6FF;">7,500</code> tokens on the Scribe synthesis turn within a <code style="color:#58A6FF;">&le; 12,000</code> total workflow cap for Profile B, Table 2.3.1-A). Reaching either limit — or <strong style="color:#D29922;">Band 3</strong> (<code style="color:#D29922; background:#161B22; padding:1px 5px; border-radius:4px;">Risk P &gt;= 0.18</code>, proposed capacity operating point, <strong>Open Decision D-1</strong>) — trips the breaker and routes the full evidence bundle to <strong style="color:#D29922;">L16 HITL Gateway</strong>. A tripped breaker is a <em>safe</em> outcome, never an error state, and is counted in the Human Escalation Rate counter-metric.
</div>

<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-top:14px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#A371F7; border-left:4px solid #A371F7; padding-left:10px; margin-top:0; margin-bottom:10px; font-size:16px;">🟪 2.3.1 Multi-Agent Governance &amp; Bounded Autonomy Matrix (Layers 9 &amp; 10)</h3>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:12px;">
    Enterprise risk boards reject open-ended autonomous agent swarms due to unpredictable tool execution and runaway token spend. Inside <strong style="color:#58A6FF;">Hermes AI OS</strong>, the <strong style="color:#58A6FF;">LangGraph Supervisor (Layer 9)</strong> orchestrates four specialized, single-purpose sub-agents governed by <strong style="color:#F85149;">OPA Rego policies (Layer 10)</strong>—enforcing strict per-agent tool allow-lists, hard turn caps, and cumulative token budgets (<code style="color:#3FB950;">&le; 2,000 tokens</code> for Profile A and <code style="color:#3FB950;">&le; 12,000 tokens</code> for Profile B, capped at <code style="color:#3FB950;">&le; 3 reasoning turns</code> per case; see Table 2.3.1-A)
  </p>
  <h4 style="color:#A371F7; margin-top:0; margin-bottom:6px; font-size:14.5px;">📋 Table 2.3.1-A &mdash; LangGraph Sub-Agent Role, Tool Allow-List, Turn &amp; Token Ceiling Specification</h4>
  <p style="color:#C9D1D9; font-size:13px; line-height:1.55; margin-top:0; margin-bottom:10px;">
    Defines the bounded operational perimeter, permitted AWS tool bindings, maximum execution turns, and token ceiling enforced per sub-agent before automatic escalation to <strong style="color:#D29922;">L16 HITL Gateway</strong>:
  </p>
  <table style="width:100%; border-collapse:collapse; font-size:13px; color:#C9D1D9; line-height:1.5; margin-bottom:12px;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;">
        <th style="width:16%; text-align:left; padding:9px; color:#A371F7; font-weight:700;">Sub-Agent</th>
        <th style="width:26%; text-align:left; padding:9px; color:#E6EDF3; font-weight:700;">Bounded Purpose</th>
        <th style="width:26%; text-align:left; padding:9px; color:#58A6FF; font-weight:700;">OPA-Permitted Tools</th>
        <th style="width:14%; text-align:center; padding:9px; color:#D29922; font-weight:700;">Max Turns</th>
        <th style="width:18%; text-align:center; padding:9px; color:#3FB950; font-weight:700;">Max Tokens</th>
      </tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:9px; color:#58A6FF; font-weight:700;">1. Planner</td>
        <td style="padding:9px;">Decomposes investigation intent into structured sub-queries and selects required policy domains.</td>
        <td style="padding:9px; color:#8B949E;"><strong>None</strong> (Pure reasoning; zero external or DB tool access)</td>
        <td style="text-align:center; padding:9px; color:#D29922; font-weight:700; font-family:monospace;">1</td>
        <td style="text-align:center; padding:9px; color:#3FB950; font-weight:700; font-family:monospace;">500</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="padding:9px; color:#39C5CF; font-weight:700;">2. Retriever</td>
        <td style="padding:9px;">Executes tenant-scoped hybrid search and fetches read-only sanctions/ledger context.</td>
        <td style="padding:9px;"><strong style="color:#58A6FF;">Aurora PostgreSQL</strong> (<code style="color:#58A6FF;">pgvector</code> + RLS), <strong style="color:#58A6FF;">Bedrock Rerank</strong>, L15 Read-Only Lambda</td>
        <td style="text-align:center; padding:9px; color:#D29922; font-weight:700; font-family:monospace;">1<br><span style="font-size:11px; color:#8B949E;">(+1 retry)</span></td>
        <td style="text-align:center; padding:9px; color:#3FB950; font-weight:700; font-family:monospace;">2,500</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:9px; color:#A371F7; font-weight:700;">3. Scribe</td>
        <td style="padding:9px;">Synthesizes citation-anchored SAR/KYC drafts and structured JSON compliance dispositions.</td>
        <td style="padding:9px;"><strong style="color:#58A6FF;">Amazon Bedrock</strong> (Tier-1/2 Inference + Constrained JSON Schema)</td>
        <td style="text-align:center; padding:9px; color:#D29922; font-weight:700; font-family:monospace;">1</td>
        <td style="text-align:center; padding:9px; color:#3FB950; font-weight:700; font-family:monospace;">7,500 <br>(6,000 in / 1,500 out)</td>
      </tr>
      <tr style="background-color:#161B2244; vertical-align:top;">
        <td style="padding:9px; color:#3FB950; font-weight:700;">4. Reviewer<br><span style="font-size:11px; color:#8B949E;">(Layer 18 Gate)</span></td>
        <td style="padding:9px;">Verifies claim-to-chunk entailment (<code style="color:#3FB950;">&gt;= 0.90 standard / >= 0.92 SAR & KYC</code>), policy compliance, and PII token integrity.</td>
        <td style="padding:9px;"><strong style="color:#58A6FF;">Bedrock Guardrails</strong> Contextual Grounding (NLI) / Bedrock Judge</td>
        <td style="text-align:center; padding:9px; color:#D29922; font-weight:700; font-family:monospace;">1<br><span style="font-size:11px; color:#8B949E;">(Inline Gate)</span></td>
        <td style="text-align:center; padding:9px; color:#3FB950; font-weight:700; font-family:monospace;">500</td>
      </tr>
    </tbody>
  </table>
  <div style="background-color:#161B22; border-left:4px solid #F85149; padding:10px 14px; font-size:12.5px; color:#C9D1D9; line-height:1.55;">
  <strong style="color:#F85149;">Deterministic Trajectory Envelope (Layer 10 Enforcement):</strong> Across the entire workflow, cumulative agent reasoning turns are strictly capped at <code style="color:#D29922; background:#0D1117; padding:1px 5px; border-radius:4px;">&le; 3 turns</code> (e.g., <em>Plan &rarr; Retrieve &rarr; Scribe</em>, or <em>Retrieve &rarr; Scribe &rarr; 1 Bounded Refinement</em>) and cumulative token budgets are enforced at <code style="color:#3FB950; background:#0D1117; padding:1px 5px; border-radius:4px;">&le; 2,000 tokens</code> for Profile A fast-path screening and <code style="color:#3FB950; background:#0D1117; padding:1px 5px; border-radius:4px;">&le; 12,000 tokens</code> for Profile B multi-hop RAG synthesis prior to the Layer 18 Reviewer gate. No sub-agent possesses write permissions to core banking ledgers or external egress endpoints.
</div>
</div>

<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-bottom:14px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#58A6FF; border-left:4px solid #58A6FF; padding-left:10px; margin-top:0; margin-bottom:10px; font-size:16px;">🟦 2.4 Three Non-Negotiable Architectural Invariants & Escalation Topology</h3>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:12px;">
  To decouple live customer transaction latency from offline model evaluation and human compliance triage, <strong style="color:#58A6FF;">Hermes AI OS</strong> enforces the <strong style="color:#3FB950;">Three-Band Risk Policy (&sect;3.3.2)</strong> across two asynchronous event paths: Band 1 (<code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">P &lt; 0.0625</code>) clears inline via Tier-0 STP, Band 2A/2B (<code style="color:#A371F7; background:#161B22; padding:1px 5px; border-radius:4px;">0.0625 &le; P &lt; 0.18</code>) undergoes Tier-1/Tier-2 verification, and Band 3 (<code style="color:#D29922; background:#161B22; padding:1px 5px; border-radius:4px;">P &ge; 0.18</code>) pauses gracefully and dispatches citation-backed packets to <strong style="color:#D29922;">L16 HITL Gateway</strong>, while a 5% traffic sample mirrors asynchronously via <strong style="color:#58A6FF;">Amazon EventBridge</strong> into <strong style="color:#3FB950;">Profile C (Hermes-Sim)</strong> for shadow regression testing.
</p>

</div>

1. **<span style="color:#58A6FF;font-weight:700;">Zero Public Internet Egress:</span>** All AWS API calls (<code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">Bedrock</code>, <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">S3</code>, <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">Textract</code>, <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">KMS</code>, <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">CloudWatch</code>, <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">Secrets Manager</code>) route exclusively over <strong style="color:#58A6FF;">AWS PrivateLink VPC Interface and Gateway Endpoints</strong>. Internet Gateways and NAT Gateways are omitted from production subnets.
2. **<span style="color:#F85149;font-weight:700;">Database-Enforced Tenant Isolation:</span>** Application-layer <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">WHERE tenant_id = ?</code> clauses are insufficient for Tier-1 banking compliance. Layer 11 enforces native **PostgreSQL Row-Level Security (RLS)** bound to the verified IAM/JWT session variable (<code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">SET LOCAL app.current_tenant_id</code>).
3. **<span style="color:#3FB950;font-weight:700;">Consolidated Storage Discipline:</span>** Vector embeddings (<code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">pgvector</code>), relational metadata, and session checkpoints reside inside a single <strong style="color:#58A6FF;">Amazon Aurora PostgreSQL</strong> cluster — eliminating third-party vector database licensing, cross-cluster sync lag, and split-brain backup complexity.

<div style="margin-top: 12px; margin-bottom: 10px; border-bottom: 2px solid #D29922; padding-bottom: 6px;">
  <span style="color: #D29922; font-size: 1.15em; font-weight: bold;">🔀 Chart 2.4-A &mdash; Decoupled HITL Escalation &amp; Asynchronous Shadow Mirroring Topology</span>
</div>

```mermaid
%%{init: {'theme': 'dark', 'flowchart': {'htmlLabels': false, 'nodeSpacing': 22, 'rankSpacing': 55}} }%%
flowchart LR
    classDef gateBlue fill:#0f1624,stroke:#58a6ff,stroke-width:2.5px,color:#ffffff,font-weight:bold;
    classDef passGreen fill:#091914,stroke:#3fb950,stroke-width:2.5px,color:#56d364,font-weight:bold;
    classDef hitlGold fill:#1c1a12,stroke:#d29922,stroke-width:2.5px,color:#e3b341,font-weight:bold;
    classDef shadowPurple fill:#181226,stroke:#a371f7,stroke-width:2.5px,color:#d2a8ff,font-weight:bold;
    classDef vaultRed fill:#1c1113,stroke:#f85149,stroke-width:2.5px,color:#ff7b72,font-weight:bold;

    L18["Layer 18: Faithfulness &<br>Risk Evaluation Gate"]
    class L18 gateBlue;

    %% Path 1: Autonomous Clear
    L18 -->|"Faithfulness >= 0.90<br>AND Three-Band Policy (§3.3.2: P < 0.0625 STP | 0.0625–0.18 Verified | P >= 0.18 HITL)"| Clear["Autonomous Release<br>(200 OK — Tokenized)"]
    Clear --> Worm1["Layer 19: S3 Object Lock<br>(WORM Receipt, configurable retention)"]
    class Clear,Worm1 passGreen;

    %% Path 2: High-Risk / Low-Confidence HITL Escalation
    L18 -->|"Risk P >= 0.18 OR<br>Faithfulness < 0.90"| HITL["Layer 16: HITL Gateway<br>SQS FIFO + Step Functions waitForTaskToken<br>(202 Accepted)"]
    KMS["Layer 3/12: Aurora KMS<br>PII Token Vault"] -.->|"On-the-Fly UI Re-Hydration<br>(Analyst IAM Session Only)"| HITL
    HITL --> SignOff["BSA/AML Analyst<br>Disposition & Sign-Off"]
    SignOff --> Worm2["Layer 19: S3 Object Lock<br>(Sealed Human + AI Audit)"]
    class HITL,SignOff,Worm2 hitlGold;
    class KMS vaultRed;

    %% Path 3: Asynchronous 5% Shadow Mirror
    L18 -.->|"5% Non-Blocking<br>EventBridge Mirror"| Sim["Profile C: Hermes-Sim<br>(Bedrock Model Eval)"]
    Sim --> Golden["Golden Dataset Flywheel<br>(N = 1,500 Calibration)"]
    class Sim,Golden shadowPurple;
```


  <div style="background-color:#161B22; border:1px solid #30363D; border-left:4px solid #D29922; border-radius:6px; padding:12px 16px; margin-top:10px; margin-bottom:14px; color:#C9D1D9; font-size:13px; line-height:1.6; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <strong style="color:#D29922;">Executive Inference (Section 2.4 &mdash; Decoupled HITL &amp; Shadow Architecture):</strong> Separating synchronous transaction clearance from human compliance triage and offline model evaluation prevents human review queues or shadow benchmarks from slowing down core banking rails. Under the <strong style="color:#3FB950;">Three-Band Risk Policy (&sect;3.3.2)</strong>, verified low-risk traffic (<code style="color:#3FB950; background:#0D1117; padding:1px 5px; border-radius:4px;">P &lt; 0.0625</code>) clears inline while high-risk Band 3 cases (<code style="color:#D29922; background:#0D1117; padding:1px 5px; border-radius:4px;">P &ge; 0.18</code>) pause safely (<code style="color:#D29922;">202 Accepted</code>) and re-hydrate PII exclusively inside the authenticated <strong style="color:#D29922;">L16 HITL Gateway</strong> analyst workspace, while <strong style="color:#58A6FF;">Amazon EventBridge</strong> mirrors a non-blocking 5% live traffic stream into <strong style="color:#3FB950;">Profile C (Hermes-Sim)</strong> for continuous drift and regression benchmarking.
</div>
</div>

<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h4 style="color:#D29922; margin-top:0; margin-bottom:8px; font-size:14.5px;">🟧 2.4.1 Layer 16 Human-in-the-Loop (HITL) Operating &amp; Capacity Model</h4>
  <ul style="color:#C9D1D9; font-size:13.5px; line-height:1.6; margin:0; padding-left:20px;">
    <li style="margin-bottom:5px;"><strong style="color:#D29922;">Priority Queue Tiering:</strong> escalations route by risk severity into <em>P1 Sanctions Hold</em> (<code style="color:#F85149;">15-min SLA</code>, Fedwire/SWIFT real-time) and <em>P2 SAR/KYC Synthesis</em> (<code style="color:#D29922;">4-hour SLA</code>, batch investigative review).</li>
    <li style="margin-bottom:5px;"><strong style="color:#58A6FF;">Capacity Sizing &amp; Surge Ceiling:</strong> Capped at a <code style="color:#D29922;">&lt;= 22%</code> escalation ceiling. At 10,000 daily alerts (2,200 escalations/day) and 12 cases/hour per analyst (post-Hermes-Scribe acceleration), baseline staffing requires <strong>31 FTE compliance analysts</strong> (23 FTE at 100% productive time adjusted for 75% net utilization and shrinkage, &sect;3.8.1)  plus a 20% cross-trained surge pool.</li>
    <li><strong style="color:#3FB950;">Dual-Control &amp; Feedback Capture:</strong> Wires exceeding $250,000 or scoring <code style="color:#F85149;">P &gt;= 0.75</code> enforce 2-analyst maker-checker sign-off inside the <strong style="color:#D29922;">Investigator Portal / Case-Manager Adapter</strong> (checker must differ from maker); every override reason code feeds back into the <strong style="color:#A371F7;">Profile C</strong> golden dataset.</li>
  </ul>
</div>


<div style="background-color:#0D1117; border:1px solid #30363D; border-left:4px solid #D29922; border-radius:8px; padding:16px; margin-top:12px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
<h4 style="color:#D29922; margin-top:12px; margin-bottom:6px; font-size:14.5px;">🟧 2.4.2 Layer 16 &mdash; HITL Gateway: SQS FIFO + Step Functions (.waitForTaskToken) + VPC Investigator Portal / Case-Manager Adapter</h4><p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:10px;">Layer 16 is implemented as a <strong style="color:#D29922;">vendor-neutral HITL Gateway</strong> rather than a managed human-review service. AWS documents that Amazon SageMaker A2I is no longer open to new customers (existing customers can continue; no new onboarding), and Mechanical Turk under SageMaker is likewise closed to new customers. The gateway is composed of services that remain generally available and keeps the human decision inside the bank&rsquo;s private perimeter. Decision <code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">D-5</code> (&sect;13.4) records this change.</p>  <table style="width:100%; border-collapse:collapse; font-size:13px; color:#C9D1D9; line-height:1.5; margin-bottom:12px;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;"><th style="width:15%; text-align:left; padding:9px; color:#D29922; font-weight:700;">Component</th><th style="width:22%; text-align:left; padding:9px; color:#D29922; font-weight:700;">AWS service / pattern</th><th style="width:31%; text-align:left; padding:9px; color:#D29922; font-weight:700;">Responsibility</th><th style="width:32%; text-align:left; padding:9px; color:#D29922; font-weight:700;">Key controls</th></tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;">Escalation ingress</td><td style="padding:9px;">Layer 18 &rarr; Step Functions <strong>Standard</strong></td><td style="padding:9px;">Create the case, commit the PII-vault mapping in the same Aurora transaction, then start the wait</td><td style="padding:9px;">Standard (not Express) because the callback pattern is required; execution history carries tokenized references only</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;">Priority queues</td><td style="padding:9px;">Amazon SQS FIFO: <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">hitl-p1</code>, <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">hitl-p2</code></td><td style="padding:9px;">Durable, ordered hand-off of case packets to the dispatcher</td><td style="padding:9px;"><code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">MessageGroupId = case_id</code> (per-case ordering without tenant-wide head-of-line blocking); deduplication ID = <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">case_id:escalation_seq</code>; DLQ with redrive; SSE-KMS; queue policy limited to the VPC endpoint. Queues are separate from the L8 agent backbone.</td></tr>
          <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;">Wait / token broker</td><td style="padding:9px;"><code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">arn:aws:states:::lambda:invoke.waitForTaskToken</code> &rarr; Token Broker Lambda</td><td style="padding:9px;">Pause the workflow, envelope-encrypt <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">$$.Task.Token</code> into Aurora <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">hitl_cases</code> via KMS, and publish a <strong>case-reference-only</strong> message to SQS FIFO (token never enters SQS)</td><td style="padding:9px;">
      <strong style="color:#D29922;">Step Functions Human-Wait SLA &amp; Timeout Alignment (Open Decision D-3, &sect;2.4.2):</strong><br>
      &bull; <strong>P1 High-Priority Queue (15-min SLA):</strong> EventBridge emits an SLA warning at <code>10 min</code>; Step Functions <code>TimeoutSeconds</code> is set to <code>1,800s</code> (30 min = 15-min SLA + 15-min supervisor escalation grace window), failing closed on timeout to P1 supervisor auto-reassignment.<br>
      &bull; <strong>P2 Standard Queue (4-hour SLA):</strong> EventBridge emits an SLA warning at <code>3 hours</code>; Step Functions <code>TimeoutSeconds</code> is set to <code>21,600s</code> (6 hours = 4-hr SLA + 2-hr grace window), failing closed on timeout to P2 queue re-dispatch.<br>
      &bull; <strong>Timeout vs. Heartbeat Semantics:</strong> Because human review spans minutes to hours, the human-wait <code>.waitForTaskToken</code> state intentionally <strong>omits <code>HeartbeatSeconds</code></strong> and relies on explicit <code>TimeoutSeconds</code> + EventBridge SLA timers (whereas pre-dispatch Lambda/ECS workers use <code>HeartbeatSeconds = 60s</code>). Final SLA/timeout values are gated on Compliance Ops sign-off (<code>D-3</code>).
      </td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;">Dispatcher</td><td style="padding:9px;">ECS Fargate worker (or Lambda)</td><td style="padding:9px;">Consume case-reference-only SQS FIFO message (idempotent on <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">case_id:escalation_seq</code>) and route to portal or adapter</td><td style="padding:9px;">Zero task tokens in SQS payload; poison messages to DLQ</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;">VPC Investigator Portal</td><td style="padding:9px;">ECS Fargate behind an internal ALB (or private API Gateway); OIDC/SAML SSO + MFA</td><td style="padding:9px;">Queue view, evidence viewer, &ldquo;Why Flagged?&rdquo; card (&sect;8.2.1), disposition form, maker-checker, SLA timers</td><td style="padding:9px;">No public endpoint; role-based access (analyst, checker, BSA officer, auditor read-only); session timeout; export controls; every view logged</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;">Case-Manager Adapter</td><td style="padding:9px;">Pluggable adapter over private mTLS / SQS</td><td style="padding:9px;">Push cases and explainability payloads into NICE Actimize, Oracle FCCM, or ServiceNow; receive dispositions</td><td style="padding:9px;">Common interface (Table 2.4.2-B); signed callbacks; field mapping versioned</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;">PII re-hydration</td><td style="padding:9px;">L3/L12 token vault + KMS</td><td style="padding:9px;">Resolve tokens to real entities only inside an authorized investigator session</td><td style="padding:9px;">Short-TTL, analyst-IAM-bound, logged; never written to SQS, Step Functions history, logs, or WORM</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;">Decision write-back</td><td style="padding:9px;">Lambda: <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">SendTaskSuccess</code> / <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">SendTaskFailure</code></td><td style="padding:9px;">Complete the wait with the disposition and reason code</td><td style="padding:9px;">Idempotent; duplicate submissions return the original result; checker must differ from maker</td></tr>
    </tbody>
  </table><h4 style="color:#D29922; margin-top:12px; margin-bottom:6px; font-size:14.5px;">Workflow states and invariants</h4><ul style="color:#C9D1D9; font-size:13.5px; line-height:1.6; margin:0 0 8px 0; padding-left:20px;">
    <li style="margin-bottom:5px;"><strong style="color:#D29922;">States:</strong> CreateCase &rarr; DispatchAndWait &rarr; MakerReview &rarr; CheckerReview (when dual control applies: wires above $250,000 or P &ge; 0.75, per &sect;2.4.1) &rarr; RecordDecision &rarr; SealAudit (L19) &rarr; Callback/Status update.</li>
     <li style="margin-bottom:6px;"><strong style="color:#F0F6FC;">SLA, Warning &amp; Timeout Behavior (Gated on D-3):</strong> Human-wait <code style="color:#79C0FF;">.waitForTaskToken</code> states omit <code style="color:#79C0FF;">HeartbeatSeconds</code> and enforce two-stage timers: <strong style="color:#FF7B72;">P1 Sanctions Hold</strong> emits an EventBridge SLA warning at <strong>10 min</strong>, escalates to supervisor notification at <strong>15 min (SLA)</strong>, and triggers Step Functions <code style="color:#79C0FF;">TimeoutSeconds = 1,800s</code> (30 min, including a 15-min grace window) failing closed to P1 supervisor auto-reassignment; <strong style="color:#D29922;">P2 SAR/KYC Synthesis</strong> emits a warning at <strong>3 hrs</strong>, flags SLA breach at <strong>4 hrs</strong>, and triggers <code style="color:#79C0FF;">TimeoutSeconds = 21,600s</code> (6 hrs, including a 2-hr grace window) failing closed to P2 queue re-dispatch. Pre-dispatch automated workers separately enforce <code style="color:#79C0FF;">HeartbeatSeconds = 60s</code>.</li>
    <li style="margin-bottom:5px;"><strong style="color:#F85149;">Fail-safe invariant:</strong> an absent, late, or failed human response is <em>never</em> treated as approval. The payment or case stays held (fail-closed) until a human disposition is recorded or an authorized override is logged.</li>
    <li style="margin-bottom:5px;"><strong style="color:#58A6FF;">Cancellation &amp; reopen:</strong> superseding events (for example, a new sanctions-list version) cancel the wait and restart evaluation; reopened cases create a new escalation sequence linked to the original, enforcing durable dispatcher idempotency and SQS FIFO deduplication on <code style="color:#58A6FF;">tenant_id:case_id:escalation_seq</code> (duplicate callbacks for an already-consumed sequence return idempotent HTTP <code>200 OK</code>).</li>
    <li style="margin-bottom:5px;"><strong style="color:#F85149;">SAR confidentiality:</strong> SAR-related cases are visible only to BSA-authorized roles; no SAR existence or content is exposed to business-line users, customer-facing systems, or callback consumers outside that group; access to SAR cases is separately logged and reviewed.</li>
  </ul>
  <div style="background-color:#161B22; border-left:4px solid #F85149; padding:10px 14px; margin:10px 0 14px 0; border-radius:6px; font-size:13px; color:#C9D1D9; line-height:1.55;">
  <strong style="color:#F85149;">Task-Token Cryptographic Security, Access &amp; Lifecycle Invariant (Layer 16):</strong><br>
  &bull; <strong>Encryption:</strong> Step Functions <code>TaskToken</code> strings are envelope-encrypted at rest inside Aurora <code>hitl_cases.task_token_encrypted</code> (<code>BYTEA</code>) using a dedicated tenant-scoped AWS KMS CMK (<code style="color:#58A6FF;">kms:Encrypt</code> / <code style="color:#58A6FF;">kms:Decrypt</code> with <code>EncryptionContext = {tenant_id, case_id}</code>); plaintext tokens are never logged to CloudWatch, SQS attributes, or browser storage.<br>
  &bull; <strong>Access Restrictions:</strong> Only the Layer 16 Callback Lambda IAM role holds <code>states:SendTaskSuccess</code>, <code>states:SendTaskFailure</code>, and KMS decrypt permissions, gated by dual-control RBAC verification (<code>maker_id &ne; checker_id</code>) and Aurora <code>FORCE ROW LEVEL SECURITY</code>.<br>
  &bull; <strong>Retention &amp; Expiry:</strong> Tokens inherit the Step Functions Standard execution timeout (<strong>72-hour maximum TTL</strong>, matching the regulatory HITL SLA); upon callback consumption, timeout expiry, or escalation abort, <code>task_token_encrypted</code> is cryptographically wiped (<code>NULL</code>ed in Aurora) within <strong>15 minutes</strong> while the immutable disposition hash remains sealed in S3 Object Lock WORM.
</div>
  <h4 style="color:#D29922; margin-top:12px; margin-bottom:6px; font-size:14.5px;">📋 Table 2.4.2-B &mdash; HITL Adapter Interface (common contract)</h4>  <table style="width:100%; border-collapse:collapse; font-size:13px; color:#C9D1D9; line-height:1.5; margin-bottom:12px;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;"><th style="width:26%; text-align:left; padding:9px; color:#D29922; font-weight:700;">Operation</th><th style="width:24%; text-align:left; padding:9px; color:#D29922; font-weight:700;">Direction</th><th style="width:50%; text-align:left; padding:9px; color:#D29922; font-weight:700;">Contract</th></tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;"><code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">dispatch(case)</code></td><td style="padding:9px;">Hermes &rarr; portal / case manager</td><td style="padding:9px;">Tokenized packet reference, priority, SLA deadline, <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">explainability_trace</code>, <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">case_id</code>; idempotent on <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">case_id:escalation_seq</code></td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;"><code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">on_decision(callback)</code></td><td style="padding:9px;">Case manager &rarr; Hermes</td><td style="padding:9px;">Authenticated (mTLS + signed payload), carries disposition, reason code, reviewer identity, timestamps; mapped to <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">SendTaskSuccess</code></td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;"><code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">status(case_id)</code></td><td style="padding:9px;">Hermes &rarr; client</td><td style="padding:9px;">Read-only state (&sect;8.5); never exposes the task token</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;"><code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">cancel(case_id, reason)</code></td><td style="padding:9px;">Hermes &rarr; portal / case manager</td><td style="padding:9px;">Withdraws an open task when superseded</td></tr>
    </tbody>
  </table><div style="background-color:#161B22; border:1px solid #30363D; border-left:4px solid #D29922; border-radius:6px; padding:12px 16px; margin-top:10px; margin-bottom:14px; color:#C9D1D9; font-size:13px; line-height:1.6; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <strong style="color:#D29922;">Operating-model note.</strong> Capacity sizing, queue tiering, and dual-control rules in &sect;2.4.1 are unchanged. Layer 16 incremental infrastructure (portal compute, Standard-workflow transitions, queues) is <em>not</em> included in the $2,350/month fixed floor of &sect;3.2.1 and is added in the consolidated business case (&sect;3.8.1). Building the portal is real product scope; it is delivered in roadmap Phase 5 (&sect;10.1-B), with a thin portal or adapter stub in earlier phases.
</div>
</div>

<div style="background-color:#161B22; border:1px solid #30363D; border-radius:6px; padding:16px; margin-bottom:20px; overflow-x:auto; -webkit-overflow-scrolling:touch;">
  <div style="color:#58A6FF; font-family:'Segoe UI', -apple-system, sans-serif; font-size:12px; font-weight:600; margin-bottom:10px; letter-spacing:0.3px;">
    &harr; Scroll horizontally to inspect full Layer 16 HITL Zero-SQS-Token pipeline at 100% scale
  </div>
  <div style="min-width:1650px;">

```mermaid
%%{init: {'theme': 'dark', 'flowchart': {'nodeSpacing': 35, 'rankSpacing': 45, 'useMaxWidth': false}, 'themeVariables': {'fontFamily': 'Segoe UI, -apple-system, sans-serif', 'fontSize': '14px', 'lineColor': '#8B949E'}}}%%
flowchart LR
    classDef gate fill:#0D1117,stroke:#388BFD,stroke-width:2px,color:#E6EDF3;
    classDef worker fill:#0D1117,stroke:#D29922,stroke-width:2px,color:#E6EDF3;
    classDef vault fill:#0D1117,stroke:#F85149,stroke-width:2px,color:#E6EDF3;
    classDef audit fill:#0D1117,stroke:#3FB950,stroke-width:2px,color:#E6EDF3;
    classDef esc fill:#0D1117,stroke:#8957E5,stroke-width:2px,color:#E6EDF3;

    GATE["<b>Layer 18 Gate: Risk</b><br>P &ge; tau_op OR<br>Faithfulness &lt; 0.90<br>OR sanctions-related"]:::gate
    SFN["<b>Step Functions STANDARD</b><br>CreateCase then<br>lambda:invoke.waitForTaskToken"]:::worker
    BROKER["<b>HITL Token Broker Lambda</b><br>KMS-encrypts TaskToken in Aurora<br>(never enters SQS)"]:::worker
    SQS["<b>SQS FIFO Queues</b><br>hitl-p1 and hitl-p2<br>Case-ref only, MessageGroupId =<br>case_id, SSE-KMS"]:::worker
    DISP["<b>HITL Dispatcher</b><br>Consumes case-ref message;<br>routes packet to Portal / Adapter"]:::worker
    PORTAL["<b>VPC Investigator Portal</b><br>Private ALB, SSO + MFA,<br>RBAC"]:::worker
    VAULT["<b>L3/L12 PII Token Vault</b><br>JIT re-hydration,<br>analyst session only"]:::vault
    ADAPT["<b>Case-Manager Adapter</b><br>Actimize / FCCM / ServiceNow<br>over mTLS"]:::worker
    DISP_OUT["<b>Disposition +</b><br>Maker-checker<br>reason codes"]:::worker
    WORM["<b>Layer 19 WORM Seal</b><br>+ Authenticated callback /<br>status API"]:::audit
    DLQ["<b>DLQ + P1 Page</b>"]:::esc
    ESC["<b>Supervisor Escalation</b><br>Never auto-clear"]:::esc

    GATE -->|202 Accepted| SFN
    SFN --> BROKER
    BROKER --> SQS
    SQS --> DISP
    SQS -->|maxReceiveCount| DLQ
    DISP --> PORTAL
    DISP --> ADAPT
    PORTAL <--> VAULT
    PORTAL --> DISP_OUT
    ADAPT --> DISP_OUT
    DISP_OUT --> WORM
    WORM -->|SendTaskSuccess / SendTaskFailure| SFN
    SFN -->|Human-Wait SLA Timeout Breach| ESC
```

  </div>
</div>
<div style="background-color:#161B22; border-left:3px solid #58A6FF; border-top:1px solid #30363D; border-right:1px solid #30363D; border-bottom:1px solid #30363D; border-radius:0 6px 6px 0; padding:14px 18px; margin-top:-8px; margin-bottom:20px; font-family:'Segoe UI', -apple-system, sans-serif; font-size:13px; color:#C9D1D9; line-height:1.6;">
  <div style="color:#58A6FF; font-weight:600; font-size:13.5px; margin-bottom:6px;">
    Figure 2.4.2-A &mdash; Layer 16 Human-in-the-Loop (HITL) Zero-SQS-Token Orchestration Flow
  </div>
  <ol style="margin:0; padding-left:20px;">
    <li style="margin-bottom:4px;"><strong style="color:#E6EDF3;">Risk Escalation &amp; Workflow Pause:</strong> When Layer 18 flags an action (<code style="color:#79C0FF; background:#0D1117; padding:1px 4px; border-radius:3px;">P &ge; tau_op</code>, <code style="color:#79C0FF; background:#0D1117; padding:1px 4px; border-radius:3px;">Faithfulness &lt; 0.90</code>, or sanctions-related), it returns <code style="color:#79C0FF; background:#0D1117; padding:1px 4px; border-radius:3px;">202 Accepted</code> and starts a Step Functions <code style="color:#79C0FF; background:#0D1117; padding:1px 4px; border-radius:3px;">STANDARD</code> workflow, pausing via <code style="color:#79C0FF; background:#0D1117; padding:1px 4px; border-radius:3px;">lambda:invoke.waitForTaskToken</code>.</li>
    <li style="margin-bottom:4px;"><strong style="color:#E6EDF3;">Zero-SQS-Token Broker Pattern:</strong> The <strong>HITL Token Broker Lambda</strong> envelope-encrypts <code style="color:#79C0FF; background:#0D1117; padding:1px 4px; border-radius:3px;">$$.Task.Token</code> with the tenant KMS CMK into Aurora (<code style="color:#79C0FF; background:#0D1117; padding:1px 4px; border-radius:3px;">hitl_cases.task_token_encrypted</code>) and publishes a <strong>case-reference-only</strong> message to SSE-KMS encrypted SQS FIFO queues (<code style="color:#79C0FF; background:#0D1117; padding:1px 4px; border-radius:3px;">hitl-p1</code> / <code style="color:#79C0FF; background:#0D1117; padding:1px 4px; border-radius:3px;">hitl-p2</code>, ordered by <code style="color:#79C0FF; background:#0D1117; padding:1px 4px; border-radius:3px;">MessageGroupId = case_id</code>). The raw task token never touches SQS.</li>
    <li style="margin-bottom:4px;"><strong style="color:#E6EDF3;">Investigator Routing &amp; JIT PII Re-Hydration:</strong> The <strong>HITL Dispatcher</strong> routes the case packet to either the private-ALB <strong>VPC Investigator Portal</strong> (SSO + MFA, RBAC) or an external <strong>Case-Manager Adapter</strong> (Actimize / FCCM / ServiceNow over mTLS). Analysts re-hydrate masked PII just-in-time from the <strong>L3/L12 PII Token Vault</strong> strictly within an active session.</li>
    <li style="margin-bottom:4px;"><strong style="color:#E6EDF3;">Maker-Checker Disposition &amp; Layer 19 WORM Seal:</strong> Dual-control maker-checker reason codes are committed to the <strong>Layer 19 WORM Seal</strong> before the callback service decrypts the stored task token and resumes Step Functions via <code style="color:#79C0FF; background:#0D1117; padding:1px 4px; border-radius:3px;">SendTaskSuccess</code> or <code style="color:#79C0FF; background:#0D1117; padding:1px 4px; border-radius:3px;">SendTaskFailure</code>.</li>
    <li><strong style="color:#E6EDF3;">Fail-Closed Guardrails:</strong> Poison messages exceeding <code style="color:#79C0FF; background:#0D1117; padding:1px 4px; border-radius:3px;">maxReceiveCount</code> route to the DLQ with an immediate P1 page, while human-wait SLA timeouts escalate to a supervisor and <strong>never auto-clear</strong>.</li>
  </ol>
</div>


<div style="background-color:#161B22; border-left:4px solid #58A6FF; padding:12px 16px; margin:14px 0; border-radius:4px; font-size:13px; color:#C9D1D9; line-height:1.6;">
  <strong style="color:#58A6FF;">Normative Amendment CR-1 (§2.4.2 HITL State Machine &amp; Token Wipe):</strong>
  <ul style="margin:6px 0 0 0; padding-left:20px;">
    <li style="margin-bottom:6px;"><strong style="color:#F0F6FC;">Canonical <code style="color:#79C0FF; background-color:#21262D; padding:1px 4px; border-radius:3px;">case_status</code> Lifecycle:</strong> Enforced via DB check constraint across <code style="color:#79C0FF; background-color:#21262D; padding:1px 4px; border-radius:3px;">PENDING_REVIEW</code>, <code style="color:#79C0FF; background-color:#21262D; padding:1px 4px; border-radius:3px;">IN_REVIEW</code>, <code style="color:#79C0FF; background-color:#21262D; padding:1px 4px; border-radius:3px;">PENDING_CHECKER</code>, <code style="color:#79C0FF; background-color:#21262D; padding:1px 4px; border-radius:3px;">ESCALATED_SLA</code>, <code style="color:#79C0FF; background-color:#21262D; padding:1px 4px; border-radius:3px;">TIMED_OUT</code>, <code style="color:#79C0FF; background-color:#21262D; padding:1px 4px; border-radius:3px;">DISPOSITIONED</code>, and <code style="color:#79C0FF; background-color:#21262D; padding:1px 4px; border-radius:3px;">CANCELLED</code>, with monotonic <code style="color:#79C0FF; background-color:#21262D; padding:1px 4px; border-radius:3px;">escalation_seq</code> enforced via <code style="color:#79C0FF; background-color:#21262D; padding:1px 4px; border-radius:3px;">uq_hitl_cases_escalation UNIQUE (tenant_id, request_id, escalation_seq)</code> (linked via <code style="color:#79C0FF; background-color:#21262D; padding:1px 4px; border-radius:3px;">parent_case_id</code>).</li>

  <li style="margin-bottom:4px;"><strong style="color:#F0F6FC;">Dual-Control &amp; SAR Guardrails:</strong> Database constraints <code>chk_maker_checker</code> (<code>maker_id &lt;&gt; checker_id</code>) and <code>chk_dual_control_completion</code> prevent single-actor completion when <code>requires_dual_control = TRUE</code>; immutable trigger <code>trg_hitl_guard_flags</code> (executing <code>fn_guard_hitl_flags()</code>) blocks downgrading <code>is_sar_restricted</code> or <code>requires_dual_control</code> once raised, while <code>trg_hitl_touch_status</code> (<code>fn_touch_hitl_status()</code>) refreshes <code>updated_at</code> on every <code>case_status</code> transition.</li>
  <li style="margin-bottom:0;"><strong style="color:#F0F6FC;">Blind Cryptographic Token Wipe:</strong> <code style="color:#79C0FF; background-color:#21262D; padding:1px 4px; border-radius:3px;">SECURITY DEFINER</code> function <code style="color:#79C0FF; background-color:#21262D; padding:1px 4px; border-radius:3px;">fn_wipe_terminal_hitl_tokens(INTERVAL '1 minute', p_target_case_id, p_target_execution_id)</code> overwrites <code style="color:#79C0FF; background-color:#21262D; padding:1px 4px; border-radius:3px;">task_token_encrypted = NULL</code> and sets <code style="color:#79C0FF; background-color:#21262D; padding:1px 4px; border-radius:3px;">token_wiped_at = NOW()</code> after the <code style="color:#79C0FF; background-color:#21262D; padding:1px 4px; border-radius:3px;">[Proposed Operating Parameter: 1-minute grace window]</code> across all terminal and timeout states (<code style="color:#79C0FF; background-color:#21262D; padding:1px 4px; border-radius:3px;">DISPOSITIONED</code>, <code style="color:#79C0FF; background-color:#21262D; padding:1px 4px; border-radius:3px;">CANCELLED</code>, <code style="color:#79C0FF; background-color:#21262D; padding:1px 4px; border-radius:3px;">ESCALATED_SLA</code>, <code style="color:#79C0FF; background-color:#21262D; padding:1px 4px; border-radius:3px;">TIMED_OUT</code>), scoping re-dispatched workflows by <code style="color:#79C0FF; background-color:#21262D; padding:1px 4px; border-radius:3px;">active_execution_id</code> so active child tokens are never wiped, without granting the sweeper SAR read access.</li>

  </ul>
</div>


<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#58A6FF; border-left:4px solid #58A6FF; padding-left:10px; margin-top:0; margin-bottom:12px; font-size:16px;">🟦 2.5 Key Design Trade-offs (Architecture Decision Summary)</h3>

  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:12px;">
  Every architectural choice in <strong style="color:#58A6FF;">Hermes AI OS</strong> intentionally trades operational novelty for regulatory auditability, tenant isolation, and consolidated AWS FinOps. The matrix below documents each core design decision alongside the alternatives rejected and the trade-offs explicitly accepted:
</p>

  <table style="width:100%; border-collapse:collapse; font-size:13.5px; color:#C9D1D9; line-height:1.5;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;">
        <th style="width:18%; text-align:left; padding:10px; color:#58A6FF; font-weight:700;">Decision</th>
        <th style="width:24%; text-align:left; padding:10px; color:#3FB950; font-weight:700;">Chosen Option</th>
        <th style="width:23%; text-align:left; padding:10px; color:#E6EDF3; font-weight:700;">Alternatives Considered</th>
        <th style="width:35%; text-align:left; padding:10px; color:#A371F7; font-weight:700;">Trade-off Accepted</th>
      </tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:10px; color:#58A6FF; font-weight:700;">Vector Store</td>
        <td style="padding:10px; color:#3FB950; font-weight:600;">Aurora PostgreSQL + <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">pgvector</code></td>
        <td style="padding:10px; color:#C9D1D9;">Amazon OpenSearch Serverless, dedicated vector DB</td>
        <td style="padding:10px; color:#C9D1D9;">Lower peak ANN throughput at extreme scale in exchange for a single storage invariant, native RLS, and unified backup/DR.</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="padding:10px; color:#58A6FF; font-weight:700;">Foundation Model Access</td>
        <td style="padding:10px; color:#3FB950; font-weight:600;">Amazon Bedrock over PrivateLink</td>
        <td style="padding:10px; color:#C9D1D9;">Self-hosted models on SageMaker endpoints</td>
        <td style="padding:10px; color:#C9D1D9;">Less control over weights and serving internals in exchange for managed scaling, Guardrails integration, and zero GPU fleet ops.</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:10px; color:#58A6FF; font-weight:700;">STP Bypass Engine</td>
        <td style="padding:10px; color:#3FB950; font-weight:600;">Step Functions Express</td>
        <td style="padding:10px; color:#C9D1D9;">Lambda-only rule chain, in-process rules</td>
        <td style="padding:10px; color:#C9D1D9;">Per-state-transition cost and a latency floor in exchange for auditable, visual, versioned workflow definitions.</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="padding:10px; color:#58A6FF; font-weight:700;">Agent Runtime</td>
        <td style="padding:10px; color:#3FB950; font-weight:600;">LangGraph on ECS Fargate</td>
        <td style="padding:10px; color:#C9D1D9;">Bedrock Agents only</td>
        <td style="padding:10px; color:#C9D1D9;">More operational surface in exchange for explicit control of the L10 3-turn/token governor and checkpointing.</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:10px; color:#58A6FF; font-weight:700;">Tenant Isolation</td>
        <td style="padding:10px; color:#3FB950; font-weight:600;">RLS + per-tenant KMS CMKs</td>
        <td style="padding:10px; color:#C9D1D9;">Silo-per-tenant databases</td>
        <td style="padding:10px; color:#C9D1D9;">Shared-cluster blast-radius risk (mitigated by <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">FORCE ROW LEVEL SECURITY</code> + CI isolation tests) in exchange for lower cost per tenant.</td>
      </tr>
      <tr style="background-color:#161B2244; vertical-align:top;">
        <td style="padding:10px; color:#58A6FF; font-weight:700;">Network Posture</td>
        <td style="padding:10px; color:#3FB950; font-weight:600;">No IGW / No NAT (No-Public-Internet)</td>
        <td style="padding:10px; color:#C9D1D9;">Egress via NAT + proxy allow-list</td>
        <td style="padding:10px; color:#C9D1D9;">Every new AWS service requires a PrivateLink VPC endpoint (added fixed cost) in exchange for a provable no-public-Internet perimeter.</td>
      </tr>
    </tbody>
  </table>
</div>

<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#58A6FF; border-left:4px solid #58A6FF; padding-left:10px; margin-top:0; margin-bottom:10px; font-size:16px;">🟦 2.6 AWS Service Feasibility &amp; Architecture Validation Matrix</h3>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:12px;">
    To eliminate architectural ambiguity prior to Terraform provisioning, the matrix below locks each critical AWS service decision, connectivity mechanism (Interface Endpoint vs. Gateway Endpoint vs. VPC-native ENI), regional dependency, and validated fallback:
  </p>
  <table style="width:100%; border-collapse:collapse; font-size:12.5px; color:#C9D1D9; line-height:1.45;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;">
        <th style="width:10%; text-align:center; padding:8px; color:#58A6FF;">Layer</th>
        <th style="width:16%; text-align:left; padding:8px; color:#E6EDF3;">AWS Service</th>
        <th style="width:20%; text-align:left; padding:8px; color:#A371F7;">Required Capability</th>
        <th style="width:16%; text-align:left; padding:8px; color:#58A6FF;">Private Connectivity</th>
        <th style="width:14%; text-align:left; padding:8px; color:#D29922;">Dependency &amp; Quota</th>
        <th style="width:12%; text-align:center; padding:8px; color:#3FB950;">Status</th>
        <th style="width:12%; text-align:left; padding:8px; color:#8B949E;">Fallback</th>
      </tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="text-align:center; padding:8px; color:#58A6FF; font-weight:700;">L6</td>
        <td style="padding:8px; color:#E6EDF3; font-weight:600;">In-Process ONNX on ECS Fargate with SageMaker Model Registry governance</td>
        <td style="padding:8px;">Deterministic <code style="color:#D29922;">&lt; 18 ms</code> warm ONNX routing without cold starts</td>
        <td style="padding:8px;">In-Process ECS (<code style="color:#58A6FF;">sagemaker.api for Registry</code>)</td>
        <td style="padding:8px;">US-East-1 / US-West-2; Signed .onnx artifact in Model Registry</td>
        <td style="text-align:center; padding:8px;"><span style="color:#3FB950; font-weight:700;">Locked</span></td>
        <td style="padding:8px;">Rule-based / Tier-2 fail-safe bypass (&sect;7.2)
      </td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="text-align:center; padding:8px; color:#58A6FF; font-weight:700;">L3/L13/L18</td>
        <td style="padding:8px; color:#E6EDF3; font-weight:600;">Amazon Bedrock + Guardrails</td>
        <td style="padding:8px;">Nova Micro/Pro, Claude Sonnet, Rerank, NLI Grounding</td>
        <td style="padding:8px;">Interface Endpoints (<code style="color:#58A6FF;">bedrock-runtime</code>, <code style="color:#58A6FF;">bedrock-agent-runtime</code>)</td>
        <td style="padding:8px;">Model access enabled; <strong>Bedrock Guardrails Classic Tier</strong> pinned to <code>us-east-1</code> (cross-region profiles disabled by default; Standard Tier gated on CISO/DPO sign-off — &sect;6.1.2, D-9)
</td>
        <td style="text-align:center; padding:8px;"><span style="color:#D29922; font-weight:700;">Pre-Flight</span></td>
        <td style="padding:8px;">Secondary Bedrock model family</td>
      </tr>
        <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="text-align:center; padding:8px; color:#58A6FF; font-weight:700;">L9/L11</td>
        <td style="padding:8px; color:#E6EDF3; font-weight:600;">Aurora PostgreSQL + RDS Proxy</td>
        <td style="padding:8px;">Partitioned <code style="color:#58A6FF;">pgvector</code> + LangGraph async checkpoints</td>
        <td style="padding:8px;">VPC Private Subnet ENI (Port 5432, zero PrivateLink needed)</td>
        <td style="padding:8px;">Transaction-level <code style="color:#58A6FF;">SET LOCAL</code> pooling; <code style="color:#58A6FF;">pgvector &gt;= 0.8.2</code></td>
        <td style="text-align:center; padding:8px;"><span style="color:#3FB950; font-weight:700;">Locked</span></td>
        <td style="padding:8px;">DynamoDB for LangGraph checkpoints</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="text-align:center; padding:8px; color:#58A6FF; font-weight:700;">L5</td>
        <td style="padding:8px; color:#E6EDF3; font-weight:600;">ElastiCache Valkey</td>
        <td style="padding:8px;">Tenant-prefixed semantic cache (<code style="color:#D29922;">&lt; 5 ms</code>)</td>
        <td style="padding:8px;">VPC Private Subnet ENI (Port 6379 TLS)</td>
        <td style="padding:8px;">In-transit &amp; at-rest KMS encryption enabled</td>
        <td style="text-align:center; padding:8px;"><span style="color:#3FB950; font-weight:700;">Locked</span></td>
        <td style="padding:8px;">Bypass cache directly to L6 router</td>
      </tr>
      <tr style="vertical-align:top;">
        <td style="text-align:center; padding:8px; color:#58A6FF; font-weight:700;">L19</td>
        <td style="padding:8px; color:#E6EDF3; font-weight:600;">Amazon S3 Object Lock</td>
        <td style="padding:8px;">7-year WORM Compliance audit ledger</td>
        <td style="padding:8px;">VPC Gateway Endpoint (<code style="color:#58A6FF;">com.amazonaws.region.s3</code>)</td>
        <td style="padding:8px;">Bucket versioning + Object Lock enabled at creation</td>
        <td style="text-align:center; padding:8px;"><span style="color:#3FB950; font-weight:700;">Locked</span></td>
        <td style="padding:8px;">SQS DLQ buffer if S3 PutObject throttles</td>
      </tr>
    </tbody>
  </table>
</div>


<h3 style="color:#A371F7;border-left:4px solid #A371F7;padding-left:10px;">🟪 2.7 Architecture Mind Maps — Model PM Requirements & AWS Tools <em></em></h3>


<div style="margin-bottom: 14px; border-bottom: 2.5px solid #58A6FF; padding-bottom: 8px; text-align: left !important;">
  <span style="color: #58A6FF; font-size: 1.25em; font-weight: bold; letter-spacing: -0.2px; display: block;">🌐 Mind Map 2.7-A — Hermes AI OS Architecture by AWS Service Domain</span>
</div>

<p style="color: #E6EDF3; font-size: 13.5px; margin-top: 0; margin-bottom: 16px; line-height: 1.55;">
  Hierarchical capability tree organizing the <strong style="color:#58A6FF;">19-Layer AWS Governance Kernel</strong> across six operational domains: no-public-Internet infrastructure, zero-trust security, regulatory compliance, Model PM routing, FinOps economics, and HITL observability.
</p>

```mermaid
%%{init: {'theme': 'dark', 'flowchart': {'htmlLabels': false, 'bottomMargin': 30, 'nodeSpacing': 18, 'rankSpacing': 65}} }%%
graph LR
    classDef rootStyle fill:#0d1117,stroke:#ffffff,stroke-width:3.5px,color:#ffffff,font-size:14px,font-weight:bold;

    classDef domRed fill:#1c1113,stroke:#f85149,stroke-width:3px,color:#ff7b72,font-size:13px,font-weight:bold;
    classDef domGreen fill:#091914,stroke:#3fb950,stroke-width:3px,color:#56d364,font-size:13px,font-weight:bold;
    classDef domPurple fill:#181226,stroke:#a371f7,stroke-width:3px,color:#d2a8ff,font-size:13px,font-weight:bold;
    classDef domBlue fill:#0f1624,stroke:#58a6ff,stroke-width:3px,color:#79c0ff,font-size:13px,font-weight:bold;
    classDef domTeal fill:#0c1d28,stroke:#39c5cf,stroke-width:3px,color:#56d4dd,font-size:13px,font-weight:bold;
    classDef domGold fill:#1c1a12,stroke:#d29922,stroke-width:3px,color:#e3b341,font-size:13px,font-weight:bold;

    classDef leafRed fill:#140d0e,stroke:#f85149,stroke-width:2px,color:#ffffff;
    classDef leafGreen fill:#0b1712,stroke:#3fb950,stroke-width:2px,color:#ffffff;
    classDef leafPurple fill:#130f1d,stroke:#a371f7,stroke-width:2px,color:#ffffff;
    classDef leafBlue fill:#0d131f,stroke:#58a6ff,stroke-width:2px,color:#ffffff;
    classDef leafTeal fill:#0a161f,stroke:#39c5cf,stroke-width:2px,color:#ffffff;
    classDef leafGold fill:#17150f,stroke:#d29922,stroke-width:2px,color:#ffffff;

    RootA((HERMES AI OS<br>AWS GOVERNANCE<br>KERNEL))
    class RootA rootStyle;

    RootA --> D1[1. AWS Platform, Compute & Data]
    RootA --> D2[2. Zero-Trust Security & Safety]
    RootA --> D3[3. Regulatory Compliance & Audit]
    RootA --> D4[4. Model PM Core & Routing]
    RootA --> D5[5. Token Economics & FinOps]
    RootA --> D6[6. Quality, Telemetry & HITL]

    class D1 domRed;
    class D2 domGreen;
    class D3 domPurple;
    class D4 domBlue;
    class D5 domTeal;
    class D6 domGold;

    D1 --> A1["Network Perimeter<br>• No-Public-Internet VPC (No IGW/NAT) + PrivateLink"]
    D1 --> A2["Compute & Runtime<br>• ECS Fargate LangGraph, Step Functions, Lambda"]
    D1 --> A3["Unified Data Layer<br>• Partitioned Aurora pgvector RLS + Valkey + S3"]
    class A1,A2,A3 leafRed;

    D2 --> B1["Edge & Identity<br>• Private API Gateway, WAF, mTLS & IAM Roles"]
    D2 --> B2["Encryption & PII Vault<br>• Per-Tenant KMS CMKs + Reversible PII Tokens"]
    D2 --> B3["Dual-Stage Guardrails<br>• Bedrock Guardrails (L4 Ingest + L3/L18 Runtime)"]
    class B1,B2,B3 leafGreen;

    D3 --> C1["Model Risk Governance<br>• Federal Reserve SR 11-7 & 15x Asymmetric Loss"]
    D3 --> C2["Financial Crime Controls<br>• FinCEN BSA/AML & OFAC Sanctions Traceability"]
    D3 --> C3["Immutable Audit Ledger<br>• SEC 17a-4(f) S3 Object Lock (7-Yr Compliance)"]
    class C1,C2,C3 leafPurple;

    D4 --> E1["Predictive Complexity Router<br>• In-Process ONNX on ECS Fargate (<18ms): 35/45/20"]
    D4 --> E2["Evaluation & Benchmarks<br>• Bedrock Model Eval & Stratified Set (N=1,500)"]
    D4 --> E3["Lifecycle Governance<br>• Weighted Scorecard (§3.4) & Deprecation Runway"]
    class E1,E2,E3 leafBlue;

    D5 --> F1["Blended Unit Economics<br>• $1.48 Tokens / $2.93 Net TCO vs. $4.80–$7.80"]
    D5 --> F2["Amortization & Labor ROI<br>• $2,350/mo Multi-AZ Floor | <100K All-In Break-Even"]
    D5 --> F3["FinOps Guardrails<br>• AWS Budgets, Tenant Tags & OPA Token Caps"]
    class F1,F2,F3 leafTeal;

    D6 --> G1["Inline Quality Gates<br>• Faithfulness >= 0.90, PR-AUC >= 0.925, SAVR >= 78%"]
    D6 --> G2["Enterprise AI Ops<br>• CloudWatch, X-Ray & QuickSight Governance Views"]
    D6 --> G3["Human-in-the-Loop (HITL)<br>• L16 HITL Gateway (P >= 0.18) & Golden-Set Flywheel"]
    class G1,G2,G3 leafGold;
```

<div style="margin-bottom: 14px; border-bottom: 2.5px solid #A371F7; padding-bottom: 8px; text-align: left !important;">
  <span style="color: #A371F7; font-size: 1.25em; font-weight: bold; letter-spacing: -0.2px; display: block;">🧭 Mind Map 2.7-B — Model Product Manager Requirements Mapped to AWS Tools</span>
</div>

<p style="color: #E6EDF3; font-size: 13.5px; margin-top: 0; margin-bottom: 16px; line-height: 1.55;">
  Maps every core <strong style="color:#A371F7;">Principal AI / Model PM</strong> lifecycle capability directly to its managed, no-public-Internet AWS implementation across evaluation gates, model routing, hybrid RAG, FinOps, human oversight, and MLOps reliability.
</p>

```mermaid
%%{init: {'theme': 'dark', 'flowchart': {'htmlLabels': false, 'bottomMargin': 30, 'nodeSpacing': 18, 'rankSpacing': 65}} }%%
graph LR
    classDef rootStyle fill:#0d1117,stroke:#ffffff,stroke-width:3.5px,color:#ffffff,font-size:14px,font-weight:bold;

    classDef pmBlue fill:#0f1624,stroke:#58a6ff,stroke-width:3px,color:#79c0ff,font-size:13px,font-weight:bold;
    classDef pmGreen fill:#091914,stroke:#3fb950,stroke-width:3px,color:#56d364,font-size:13px,font-weight:bold;
    classDef pmTeal fill:#0c1d28,stroke:#39c5cf,stroke-width:3px,color:#56d4dd,font-size:13px,font-weight:bold;
    classDef pmGold fill:#1c1a12,stroke:#d29922,stroke-width:3px,color:#e3b341,font-size:13px,font-weight:bold;
    classDef pmPurple fill:#181226,stroke:#a371f7,stroke-width:3px,color:#d2a8ff,font-size:13px,font-weight:bold;
    classDef pmRed fill:#1c1113,stroke:#f85149,stroke-width:3px,color:#ff7b72,font-size:13px,font-weight:bold;

    classDef toolBlue fill:#0d131f,stroke:#58a6ff,stroke-width:2px,color:#ffffff;
    classDef toolGreen fill:#0b1712,stroke:#3fb950,stroke-width:2px,color:#ffffff;
    classDef toolTeal fill:#0a161f,stroke:#39c5cf,stroke-width:2px,color:#ffffff;
    classDef toolGold fill:#17150f,stroke:#d29922,stroke-width:2px,color:#ffffff;
    classDef toolPurple fill:#130f1d,stroke:#a371f7,stroke-width:2px,color:#ffffff;
    classDef toolRed fill:#140d0e,stroke:#f85149,stroke-width:2px,color:#ffffff;

    RootB((MODEL PM<br>REQUIREMENTS<br>AWS CROSSWALK))
    class RootB rootStyle;

    RootB --> P1[1. Evals as the PRD]
    RootB --> P2[2. Model Selection & Routing]
    RootB --> P3[3. Data & Hybrid RAG]
    RootB --> P4[4. Cost & FinOps Governance]
    RootB --> P5[5. Human Oversight & Flywheel]
    RootB --> P6[6. Safety, Audit & Reliability]

    class P1 pmBlue;
    class P2 pmGreen;
    class P3 pmTeal;
    class P4 pmGold;
    class P5 pmPurple;
    class P6 pmRed;

    P1 --> T1["CI/CD Release Gates<br>• Amazon Bedrock Model Evaluation"]
    P1 --> T2["Inline Grounding Check<br>• Bedrock Guardrails Contextual Grounding"]
    P1 --> T3["Calibration & Explainability<br>• SageMaker Clarify & 95% Bootstrap CIs"]
    class T1,T2,T3 toolBlue;

    P2 --> U1["Multi-Tier Model Grid<br>• Bedrock Model Catalog (Nova & Claude)"]
    P2 --> U2["Low-Latency Routing<br>• In-Process ONNX (ECS Fargate) + SageMaker Model Registry lineage"]
    P2 --> U3["Promotion Governance<br>• Weighted Model Selection Scorecard (§3.4)"]
    class U1,U2,U3 toolGreen;

    P3 --> V1["Unified Storage Invariant<br>• Aurora PostgreSQL (pgvector + tsvector + RLS)"]
    P3 --> V2["Document Extraction<br>• Amazon Textract + L4 Ingest Shield"]
    P3 --> V3["Precision Re-Ranking<br>• Amazon Bedrock Rerank (Cross-Encoder)"]
    class V1,V2,V3 toolTeal;

    P4 --> W1["Budget & Tenant Chargeback<br>• AWS Budgets & Cost Explorer Tenant Tags"]
    P4 --> W2["Throughput Optimization<br>• Bedrock Provisioned Throughput vs. On-Demand"]
    P4 --> W3["Offline Replay Economics<br>• Bedrock Batch Inference & Valkey Cache"]
    class W1,W2,W3 toolGold;

    P5 --> X1["Vendor-Neutral HITL Triage<br>• SQS FIFO + Step Functions Standard (.waitForTaskToken)"]
    P5 --> X2["Quality & Override Tracking<br>• Analyst Override Rate (<8%) & Dual Sign-Off"]
    P5 --> X3["Compounding Data Flywheel<br>• HITL Override Feedback -> N=1,500 Golden Set"]
    class X1,X2,X3 toolPurple;

    P6 --> Y1["Guardrails & Lineage<br>• Bedrock Guardrails + SageMaker Model Registry"]
    P6 --> Y2["WORM Audit & MLOps<br>• S3 Object Lock (7-Yr) + Unified Studio"]
    P6 --> Y3["Shadow & Chaos Resilience<br>• EventBridge Shadow, AppConfig & AWS FIS"]
    class Y1,Y2,Y3 toolRed;
```

**<span style="color:#3FB950;font-weight:700;">Table 2.7-C — Model PM Requirement → AWS Tool → PRD Section Crosswalk</span>**
<p style="color:#C9D1D9; font-size:13px; line-height:1.55; margin-top:4px; margin-bottom:10px;">
  Provides a rapid traceability index linking each <strong style="color:#A371F7;">Principal AI / Model PM</strong> lifecycle requirement to its corresponding managed <strong style="color:#58A6FF;">AWS service primitive</strong> and the exact PRD specification section where its quantitative gates, SLAs, and governance rules are defined:
</p>

| <span style="color:#A371F7;">Model PM Requirement</span> | <span style="color:#58A6FF;">Primary AWS Tool(s)</span> | <span style="color:#3FB950;">Success Metric</span> | <span style="color:#D29922;">PRD Section</span> |
| :--- | :--- | :--- | :---: |
| <span style="color:#A371F7;font-weight:700;">Route each task to the cheapest tier that meets the SLA</span> | <span style="color:#58A6FF;font-weight:400;"><strong style="color:#58A6FF;">In-Process ONNX (ECS Fargate) + SageMaker Model Registry</strong> (ONNX router), **Step Functions Express**</span> | <span style="color:#3FB950;font-weight:400;"><code style="color:#3FB950;background:#161B22;padding:1px 5px;border-radius:4px;">40%–60%</code> net cost reduction; under-routing <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">&lt;= 0.5%</code></span> | <span style="color:#D29922;font-weight:400;">§3.1, §3.5</span> |
| <span style="color:#A371F7;font-weight:700;">Define quality as an executable eval bar</span> | <span style="color:#58A6FF;font-weight:400;"><strong style="color:#58A6FF;">Bedrock Model Evaluation</strong>, <strong style="color:#58A6FF;">Bedrock Guardrails</strong></span> | <span style="color:#3FB950;font-weight:400;">Faithfulness <code style="color:#3FB950;background:#161B22;padding:1px 5px;border-radius:4px;">&gt;= 0.90</code>; PR-AUC <code style="color:#3FB950;background:#161B22;padding:1px 5px;border-radius:4px;">&gt;= 0.925</code></span> | <span style="color:#D29922;font-weight:400;">§4.1, §4.2</span> |
| <span style="color:#A371F7;font-weight:700;">Quantify and defend the risk threshold</span> | <span style="color:#58A6FF;font-weight:400;">Calibration job on <strong style="color:#58A6FF;">SageMaker Processing</strong>; Golden Set in **S3**</span> | <span style="color:#3FB950;font-weight:400;">FNR <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">&lt;= 1.0%</code>; ECE reported per release</span> | <span style="color:#D29922;font-weight:400;">§3.3.1</span> |
| <span style="color:#A371F7;font-weight:700;">Control model and prompt change safely</span> | <span style="color:#58A6FF;font-weight:400;"><strong style="color:#58A6FF;">SageMaker Model Registry</strong>, **AppConfig**, **EventBridge**</span> | <span style="color:#3FB950;font-weight:400;"><code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">5%</code> shadow, <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">72h</code> parity, zero regressions over <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">1.5%</code></span> | <span style="color:#D29922;font-weight:400;">§3.6, §7.1</span> |
| <span style="color:#A371F7;font-weight:700;">Govern spend per tenant</span> | <span style="color:#58A6FF;font-weight:400;"><strong style="color:#58A6FF;">AWS Budgets</strong>, **Cost Explorer**, **CloudWatch**</span> | <span style="color:#3FB950;font-weight:400;">Budget breach alerts; monthly chargeback report</span> | <span style="color:#D29922;font-weight:400;">§3.7</span> |
| <span style="color:#A371F7;font-weight:700;">Keep humans in control of high-loss decisions</span> | <span style="color:#58A6FF;font-weight:400;"><strong style="color:#58A6FF;">L16 HITL Gateway</strong></span> | <span style="color:#3FB950;font-weight:400;">Escalation SLA met; override rate tracked</span> | <span style="color:#D29922;font-weight:400;">§4.4, §7.2</span> |
| <span style="color:#A371F7;font-weight:700;">Prove lineage to examiners</span> | <span style="color:#58A6FF;font-weight:400;">**S3 Object Lock**, **KMS**, **CloudTrail**</span> | <span style="color:#3FB950;font-weight:400;"><code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">100%</code> hash verification; retention configurable (7-year default)</span> | <span style="color:#D29922;font-weight:400;">§6.2, §9</span> |
| <span style="color:#A371F7;font-weight:700;">Keep tenants isolated</span> | <span style="color:#58A6FF;font-weight:400;"><strong style="color:#58A6FF;">Aurora PostgreSQL RLS</strong>, **KMS CMKs**, **PrivateLink**</span> | <span style="color:#3FB950;font-weight:400;"><code style="color:#F85149;background:#161B22;padding:1px 5px;border-radius:4px;">0.00%</code> cross-tenant leakage</span> | <span style="color:#D29922;font-weight:400;">§2.4, §5.1</span> |

---

<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#58A6FF; border-left:4px solid #58A6FF; padding-left:10px; margin-top:0; margin-bottom:10px; font-size:16px;">🟦 2.8 Core Runtime Planes (Control vs. Data Plane) &amp; Cryptographic Caching (L5)</h3>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:12px;">
    To prevent administrative configuration changes from interfering with sub-450ms transaction screening, <strong style="color:#58A6FF;">Hermes AI OS</strong> strictly separates its <strong style="color:#A371F7;">Control Plane</strong> from its <strong style="color:#3FB950;">Data Plane</strong> and enforces cryptographic key isolation inside <strong style="color:#58A6FF;">Layer 5 (ElastiCache Valkey)</strong>:
  </p>
  <table style="width:100%; border-collapse:collapse; font-size:13px; color:#C9D1D9; line-height:1.5; margin-bottom:12px;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;">
        <th style="width:20%; text-align:left; padding:9px; color:#58A6FF;">Runtime Plane</th>
        <th style="width:45%; text-align:left; padding:9px; color:#E6EDF3;">Bound AWS Layers &amp; Responsibilities</th>
        <th style="width:35%; text-align:left; padding:9px; color:#3FB950;">Isolation &amp; Performance Invariant</th>
      </tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:9px; color:#3FB950; font-weight:700;">Data Plane<br><span style="font-size:11.5px; color:#8B949E;">(Hot Execution Path)</span></td>
        <td style="padding:9px;"><strong>L1, L3, L5, L6, L7, L9, L11, L13, L15, L18:</strong> Live API ingress, PII tokenization, Valkey lookup, ONNX routing, STP bypass, hybrid RAG, Bedrock inference, and inline NLI grounding.</td>
        <td style="padding:9px;">Stateless, horizontally auto-scaled ECS/Lambda tasks; <code style="color:#D29922;">&lt; 450 ms</code> P95 (Profile A); zero control-plane blocking.</td>
      </tr>
      <tr style="vertical-align:top;">
        <td style="padding:9px; color:#A371F7; font-weight:700;">Control Plane<br><span style="font-size:11.5px; color:#8B949E;">(Governance &amp; Audit)</span></td>
        <td style="padding:9px;"><strong>L2, L4, L10, L12, L14, L16, L17, L19:</strong> IAM / Private Enterprise Corporate IdP (OIDC / SAML 2.0 + Hardware MFA), document ingestion, OPA Rego policies, KMS CMKs, SageMaker Registry, L16 HITL Gateway queues, CloudWatch, and S3 WORM.</td>
        <td style="padding:9px;">Out-of-band policy updates via <strong style="color:#58A6FF;">AppConfig</strong>; immutable audit writes; asynchronous HITL and shadow replay.</td>
      </tr>
    </tbody>
  </table>
  <div style="background-color:#161B22; border-left:4px solid #39C5CF; padding:10px 14px; font-size:12.5px; color:#C9D1D9; line-height:1.55;">
    <strong style="color:#56D4DD;">Cryptographic Composite Multi-Tenant Cache Key (Layer 5 Invariant):</strong> Every semantic cache entry in <strong>ElastiCache Valkey</strong> uses an in-memory vector index (HNSW, cosine &ge; <code>0.96</code>) strictly partitioned by a deterministic metadata prefix: <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">HMAC_SHA256(tenant_hmac_dek, tenant_id + ":" + policy_bundle_version + ":" + corpus_version)</code>—omitting raw <code>prompt_sha</code> so semantically equivalent queries match, while <code>tenant_hmac_dek</code> is derived via <code>kms:GenerateDataKey</code> and cached in ECS task memory (&lt; 1 ms local HMAC, zero per-request KMS HSM round-trip). Only responses verified at <code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">Faithfulness &ge; 0.90</code> (L18) are cached, mathematically preventing cross-tenant cache poisoning or stale policy returns.
  </div>
</div>



<div style="background-color:#0D1117; border:1px solid #30363D; border-left:4px solid #58A6FF; border-radius:8px; padding:16px; margin-top:12px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
<h3 style="color:#58A6FF; border-left:4px solid #58A6FF; padding-left:10px; margin-top:0; margin-bottom:10px; font-size:16px;">🟦 2.8.1 Layer 7 Execution Semantics &amp; Idempotency Contract (Step Functions Express vs. Standard)</h3><p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:10px;">The design keeps Step Functions Express for the high-volume Tier-0 STP lane and <strong style="color:#58A6FF;">strengthens its execution guarantees rather than changing the design</strong>. <strong>Synchronous Express Workflows (<code>StartSyncExecution</code>)</strong>—used for inline request-response orchestration—execute <strong>at-most-once</strong> (if an invocation times out or drops, AWS does not auto-retry, so caller retries rely on <code>request_id</code> deduplication in <code>decision_outbox</code>); <strong>Asynchronous Express</strong> executes <strong>at-least-once</strong>; and <strong>Standard Workflows</strong> provide durable <strong>exactly-once</strong> workflow execution semantics.
</p><h4 style="color:#58A6FF; margin-top:12px; margin-bottom:6px; font-size:14.5px;">📋 Table 2.8.1-A &mdash; Workflow Type Selection</h4>  <table style="width:100%; border-collapse:collapse; font-size:13px; color:#C9D1D9; line-height:1.5; margin-bottom:12px;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;"><th style="width:14%; text-align:left; padding:9px; color:#58A6FF; font-weight:700;">Workflow type</th><th style="width:26%; text-align:left; padding:9px; color:#58A6FF; font-weight:700;">Execution semantics</th><th style="width:32%; text-align:left; padding:9px; color:#58A6FF; font-weight:700;">Used for in Hermes</th><th style="width:28%; text-align:left; padding:9px; color:#58A6FF; font-weight:700;">Constraint</th></tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;">Express</td><td style="padding:9px;"><strong>Synchronous Express (<code>StartSyncExecution</code>):</strong> At-most-once inline (&lt; 120 ms); <strong>Async Express:</strong> At-least-once
</td><td style="padding:9px;">L7 Tier-0 STP deterministic rules (&lt; 120 ms)</td><td style="padding:9px;">All steps stateless and idempotent; side effects only through the idempotency layer below</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;">Standard</td><td style="padding:9px;">Exactly-once workflow execution; long-running, auditable execution history</td><td style="padding:9px;">L16 HITL Gateway (&sect;2.4.2), long-running SAR / investigation processes, replay and reconciliation jobs</td><td style="padding:9px;">Higher per-transition cost; task-level side effects (Lambda, API calls) can still retry, so tasks remain idempotent</td></tr>
    </tbody>
  </table><h4 style="color:#58A6FF; margin-top:12px; margin-bottom:6px; font-size:14.5px;">Mandatory idempotency &amp; duplicate-protection controls</h4><ul style="color:#C9D1D9; font-size:13.5px; line-height:1.6; margin:0 0 8px 0; padding-left:20px;">
    <li style="margin-bottom:5px;"><strong style="color:#58A6FF;">Persistent idempotency keys:</strong> every decision request carries <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">request_id</code>; the key is recorded with a unique constraint (Aurora) or conditional write (DynamoDB) <em>before</em> any side effect. SQS FIFO message deduplication covers only a short window and is never relied on alone.</li>
    <li style="margin-bottom:5px;"><strong style="color:#58A6FF;">Request-level deduplication:</strong> a duplicate <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">request_id</code> returns the original <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">decision_id</code> and receipt without re-executing the workflow.</li>
    <li style="margin-bottom:5px;"><strong style="color:#58A6FF;">Transactional outbox / inbox:</strong> the decision and its outbound events (payment release, case creation, audit leaf) are committed in one transaction to an outbox table and published from there; consumers record processed event IDs in an inbox table.</li>
    <li style="margin-bottom:5px;"><strong style="color:#58A6FF;">Replay protection &amp; duplicate-event handling:</strong> events carry monotonically increasing sequence numbers and the workflow-execution ID; consumers discard events at or below the last applied sequence.</li>
    <li style="margin-bottom:5px;"><strong style="color:#58A6FF;">Reconciliation:</strong> a scheduled job reconciles payment decisions against sealed audit receipts (L19) and HITL dispositions; any decision without a receipt, or receipt without a decision, raises a Sev-2 incident (&sect;7.3).</li>
    <li style="margin-bottom:5px;"><strong style="color:#58A6FF;">Logging:</strong> <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">includeExecutionData = false</code> and ERROR-level logging remain mandatory for Express (&sect;6.4).</li>
  </ul><div style="background-color:#161B22; border:1px solid #30363D; border-left:4px solid #D29922; border-radius:6px; padding:12px 16px; margin-top:10px; margin-bottom:14px; color:#C9D1D9; font-size:13px; line-height:1.6; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <strong style="color:#D29922;">Selection rule.</strong> Use Express only where its throughput and latency characteristics are needed and every step is idempotent. Use Standard for long-running, auditable, human-in-the-loop, or reconciliation workflows. The callback pattern (<code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">.waitForTaskToken</code>) used by Layer 16 requires a Standard workflow.
</div>
</div>


<div style="background-color:#161B22; border-left:4px solid #58A6FF; padding:12px 16px; margin:14px 0; border-radius:4px; font-size:13px; color:#C9D1D9; line-height:1.6;">
  <strong style="color:#58A6FF;">Normative Amendment CR-1 (§2.8.1 Transactional Event Inbox):</strong>
  Multi-consumer idempotency and sequence ordering are enforced by RLS-protected table <code style="color:#79C0FF;">event_inbox</code> (<code style="color:#79C0FF;">PRIMARY KEY (tenant_id, consumer_name, event_id)</code>), tracking <code style="color:#79C0FF;">payload_hash</code> (SHA-256), <code style="color:#79C0FF;">workflow_execution_id</code>, and monotonic <code style="color:#79C0FF;">event_seq</code> per workflow execution under <code style="color:#79C0FF;">FORCE ROW LEVEL SECURITY</code>.
</div>


<h2 id="s3" style="color:#A371F7;border-bottom:2px solid #A371F7;padding-bottom:6px;margin-top:28px;">🟪 3. Model Product Strategy: Predictive Routing, Token Economics & Model Lifecycle</h2>

<div style="background-color:#161B22; border-left:4px solid #A371F7; padding:14px 18px; border-radius:6px; margin:14px 0; font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif; color:#E6EDF3; font-size:13.5px; line-height:1.55;">
<div style="font-size:12px; font-weight:700; letter-spacing:0.8px; color:#A371F7; text-transform:uppercase; margin-bottom:6px;">🟪 MODEL PM CORE THESIS</div>
Foundation models are treated as <strong>probabilistic, tiered compute assets</strong> rather than a single monolithic API. Hermes matches every incoming compliance task to the lowest-cost execution tier that still meets the accuracy, risk, and latency SLA — and proves it with evals, not opinions.
</div>


<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-bottom:14px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#A371F7; border-left:4px solid #A371F7; padding-left:10px; margin-top:0; margin-bottom:10px; font-size:16px;">🟪 3.1 Three-Tier Predictive Complexity Routing &amp; Multi-Tier Model Grid (Layer 6 & Layer 7)</h3>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin:0;">
    Routing every banking prompt to a frontier reasoning model destroys unit economics, whereas relying solely on lightweight models risks missing subtle sanctions or AML anomalies. <strong style="color:#A371F7;">Layer 6 (Predictive Complexity Router)</strong> evaluates incoming request difficulty, entity ambiguity, and regulatory risk in <code style="color:#D29922; background:#161B22; padding:1px 5px; border-radius:4px;">&lt; 18 ms</code>—dynamically dispatching traffic across deterministic rules, fast Tier-1 models (<strong style="color:#58A6FF;">Amazon Nova Micro / Claude Haiku</strong>), and deep Tier-2 reasoning models (<strong style="color:#58A6FF;">Claude Sonnet / Nova Pro</strong>).
  </p>
</div>

Before invoking any large language model, **Layer 6 (<code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">Amazon In-Process ONNX (ECS Fargate) + SageMaker Model Registry</code> hosting a quantized ONNX complexity & risk classifier)** evaluates three signals with a target latency of <code style="color:#D29922;background:#161B22;padding:1px 5px;border-radius:4px;">&lt; 18 ms</code>:

1. **Semantic & Syntactic Complexity Score** (token length, multi-hop reasoning depth, schema nesting).
2. **Historical Cache Similarity** (via **Layer 5 <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">Amazon ElastiCache Valkey</code>**, proposed cosine threshold <code style="color:#3FB950;background:#161B22;padding:1px 5px;border-radius:4px;">&gt;= 0.96</code>).
3. **Asymmetric Financial Risk Tier** (transaction dollar value, cross-border jurisdiction flag, sanctions proximity).


<div style="margin-top: 12px; margin-bottom: 10px; border-bottom: 2px solid #A371F7; padding-bottom: 6px;">
  <span style="color: #A371F7; font-size: 1.15em; font-weight: bold;">⚡ Chart 3.1-A &mdash; Three-Tier Predictive Complexity Routing &amp; STP Bypass Flow</span>
</div>

```mermaid
%%{init: {'theme': 'dark', 'flowchart': {'htmlLabels': false, 'nodeSpacing': 22, 'rankSpacing': 55}} }%%
flowchart LR
    classDef ingressBlue fill:#0f1624,stroke:#58a6ff,stroke-width:2.5px,color:#ffffff,font-weight:bold;
    classDef routerPurple fill:#181226,stroke:#a371f7,stroke-width:3px,color:#d2a8ff,font-weight:bold;
    classDef tier0Green fill:#091914,stroke:#3fb950,stroke-width:2.5px,color:#56d364,font-weight:bold;
    classDef tier1Teal fill:#0c1d28,stroke:#39c5cf,stroke-width:2.5px,color:#56d4dd,font-weight:bold;
    classDef tier2Gold fill:#1c1a12,stroke:#d29922,stroke-width:2.5px,color:#e3b341,font-weight:bold;

    Req["Tokenized Request<br>(L3 Shield Passed)"] --> Cache{"Layer 5: ElastiCache<br>Valkey Semantic Cache<br>(< 5 ms)"}
    class Req ingressBlue;
    class Cache routerPurple;

    Cache -->|"Cache Hit<br>(L18-Verified)"| FastOut["Instant Cached Return<br>(Zero LLM Spend)"]
    class FastOut tier0Green;

    Cache -->|"Cache Miss"| Router["Layer 6: In-Process ONNX<br>Router (ECS Fargate)<br>(< 18 ms Warm Inference)"]
    class Router routerPurple;

    Router -->|"35% Target Baseline<br>Low Complexity / Rules"| T0["Tier 0: Step Functions<br>Express STP Bypass<br>(< 120 ms | $0.02/1K)"]
    Router -->|"45% Target Baseline<br>Standard Triage"| T1["Tier 1: Bedrock Micro LLM<br>Nova Micro / Claude Haiku<br>(< 450 ms | $0.45/1K)"]
    Router -->|"20% Target Baseline<br>Multi-Hop / High Risk"| T2["Tier 2: LangGraph +<br>Bedrock Reasoning LLM<br>Claude Sonnet / Nova Pro<br>(< 2.5s | $6.36/1K)"]

    class T0 tier0Green;
    class T1 tier1Teal;
    class T2 tier2Gold;

    T0 -->|"Rule-Hash & Schema Only<br>(Bypasses NLI/LLM Judge)"| Gate["Layer 18: Tiered Verification<br>& Layer 19: S3 WORM Receipt"]
    T1 -->|"Schema & Risk Gate"| Gate
    T2 -->|"NLI Grounding (min 0.90)"| Gate
    class Gate ingressBlue;

```
<div style="background-color:#161B22; border:1px solid #30363D; border-left:4px solid #A371F7; border-radius:6px; padding:12px 16px; margin-top:10px; margin-bottom:18px; color:#C9D1D9; font-size:13px; line-height:1.6; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <strong style="color:#A371F7;">Executive Inference (Section 3.1 Routing &mdash; Latency- &amp; Cost-Optimal Dispatch):</strong> Executing warm ONNX classification in <code style="color:#D29922; background:#0D1117; padding:1px 5px; border-radius:4px;">&lt; 18 ms</code> on <strong style="color:#58A6FF;">In-Process ONNX (ECS Fargate) + SageMaker Model Registry</strong> allows Hermes to triage incoming requests before committing expensive frontier tokens. By filtering <strong style="color:#3FB950;">35%</strong> of routine traffic into sub-120ms deterministic STP rules (rule-hash verified) and <strong style="color:#58A6FF;">45%</strong> into fast Tier-1 micro-models (proposed target baseline), only the most ambiguous <strong style="color:#A371F7;">20%</strong> consumes Tier-2 reasoning and <strong style="color:#3FB950;">Layer 18&rsquo;s tiered NLI grounding gate (min 0.90)</strong>—achieving both sub-450ms real-time SLAs and 40%&ndash;60% net unit-cost savings.
</div>

<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h4 style="color:#58A6FF; margin-top:0; margin-bottom:6px; font-size:14.5px;">📋 Table 3.1-A &mdash; Multi-Tier Execution Routing Matrix &amp; Target Unit Economics</h4>
  <p style="color:#C9D1D9; font-size:13px; line-height:1.55; margin-top:0; margin-bottom:10px;">
    Maps incoming enterprise compliance workloads across deterministic Straight-Through Processing (<strong style="color:#3FB950;">Tier 0</strong>), lightweight micro-models (<strong style="color:#39C5CF;">Tier 1</strong>), and frontier reasoning models (<strong style="color:#A371F7;">Tier 2</strong>)&mdash;balancing P95 latency SLAs against blended token cost per 1,000 requests under proposed target traffic baselines:
  </p>
  <table style="width:100%; border-collapse:collapse; font-size:13px; color:#C9D1D9; line-height:1.5; margin-bottom:12px;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;">
        <th style="width:18%; text-align:left; padding:9px; color:#A371F7; font-weight:700;">Execution Tier</th>
        <th style="width:16%; text-align:left; padding:9px; color:#3FB950; font-weight:700;">Traffic Share</th>
        <th style="width:18%; text-align:left; padding:9px; color:#58A6FF; font-weight:700;">AWS Runtime Engine</th>
        <th style="width:18%; text-align:left; padding:9px; color:#E6EDF3; font-weight:700;">Model / Rule Engine</th>
        <th style="width:10%; text-align:center; padding:9px; color:#D29922; font-weight:700;">Target P95 Latency</th>
        <th style="width:10%; text-align:center; padding:9px; color:#58A6FF; font-weight:700;">Token Cost / 1K Reqs</th>
        <th style="width:10%; text-align:left; padding:9px; color:#C9D1D9; font-weight:700;">Primary Workload Profile</th>
      </tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:9px; color:#3FB950; font-weight:700;">Tier 0: STP Bypass</td>
        <td style="padding:9px; color:#3FB950;">35% (proposed target baseline)</td>
        <td style="padding:9px; color:#58A6FF;">AWS Step Functions (Express) + Rules</td>
        <td style="padding:9px;">Deterministic RegEx / Policy Graph (zero LLM)</td>
        <td style="text-align:center; padding:9px; color:#D29922; font-weight:700; font-family:monospace;">&lt; 120 ms</td>
        <td style="text-align:center; padding:9px; color:#58A6FF; font-weight:700; font-family:monospace;">$0.02</td>
        <td style="padding:9px;">Routine KYC format checks, recurring corridor clearances</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="padding:9px; color:#39C5CF; font-weight:700;">Tier 1: Fast / Micro LLM</td>
        <td style="padding:9px; color:#3FB950;">45% (proposed target baseline)</td>
        <td style="padding:9px; color:#58A6FF;">Amazon Bedrock (VPC PrivateLink)</td>
        <td style="padding:9px; color:#58A6FF;">Amazon Nova Micro / Claude Haiku</td>
        <td style="text-align:center; padding:9px; color:#D29922; font-weight:700; font-family:monospace;">&lt; 450 ms</td>
        <td style="text-align:center; padding:9px; color:#58A6FF; font-weight:700; font-family:monospace;">$0.45</td>
        <td style="padding:9px;">Real-time wire screening, entity extraction, alert triage</td>
      </tr>
      <tr style="vertical-align:top;">
        <td style="padding:9px; color:#A371F7; font-weight:700;">Tier 2: Reasoning LLM</td>
        <td style="padding:9px; color:#3FB950;">20% (proposed target baseline)</td>
        <td style="padding:9px; color:#58A6FF;">Amazon Bedrock + LangGraph (ECS)</td>
        <td style="padding:9px; color:#58A6FF;">Claude Sonnet / Amazon Nova Pro</td>
        <td style="text-align:center; padding:9px; color:#D29922; font-weight:700; font-family:monospace;">&lt; 2.4 sec</td>
        <td style="text-align:center; padding:9px; color:#58A6FF; font-weight:700; font-family:monospace;">$6.36*</td>
        <td style="padding:9px;">Multi-hop SAR narrative synthesis, cross-border KYC</td>
      </tr>
    </tbody>
  </table>
  <div style="background-color:#161B22; border-left:4px solid #A371F7; padding:10px 14px; font-size:12.5px; color:#C9D1D9; line-height:1.55;">
    <strong style="color:#A371F7;">Router Latency &amp; Cold-Start Invariant (v1.0.7 &mdash; D-2 Locked):</strong> The <code style="color:#D29922; background:#0D1117; padding:1px 5px; border-radius:4px;">&lt; 18 ms</code> routing target measures warm <strong>In-Process ONNX Runtime</strong> execution inside <strong style="color:#58A6FF;">ECS Fargate</strong> (governed by <strong style="color:#58A6FF;">SageMaker Model Registry</strong>, &sect;13.4 D-2), eliminating external endpoint network hops and cold starts while keeping Profile A P95 strictly within <code style="color:#3FB950; background:#0D1117; padding:1px 5px; border-radius:4px;">&lt; 450 ms</code> (&sect;1.4.3). <em>*Tier-2 cost reflects the 7,500-token Scribe budget (&sect;2.3.1) with Bedrock Prompt Caching ($1.48/1K blended across all tiers, &sect;3.2.1).</em>
  </div>
</div>



> **Note:** per-tier costs and traffic shares are **planning assumptions** (A-4 in §13). They must be re-derived from measured token counts and current Bedrock list prices during the Weeks 5–6 build.


<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-bottom:14px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#3FB950; border-left:4px solid #3FB950; padding-left:10px; margin-top:0; margin-bottom:10px; font-size:16px;">🟩 3.2 Unit Economics, Token Budgets &amp; FinOps Impact (40%–60% Cost Reduction)</h3>

   <div style="background-color: #0d2117; border-left: 4px solid #3fb950; border-radius: 6px; padding: 14px 18px; margin: 12px 0 18px 0; color: #e6edf3; font-size: 0.94em; line-height: 1.55;">
  <strong style="color: #3fb950;">Executive Unit Economics &amp; Break-Even Summary:</strong> Across an always-on <strong style="color: #d29922;">$2,350/month ($28.2K/yr)</strong> core Multi-AZ fixed floor (<strong style="color: #d29922;">$2,770/mo</strong> incl. L16 HITL), pure AI compute breaks even against the raw LLM baseline at <strong style="color: #3fb950;">1.5M–3.0M req/mo</strong> (<strong style="color: #58a6ff;">$2.79 / 1K core TCO; $2.93 / 1K incl. L16 HITL</strong> at 3.0M req/mo), while all-in ROI breaks even at <strong style="color: #3fb950;">&lt; 100K API req/mo (&lt; 10K eligible alerts/mo)</strong> under the unvalidated PO planning scenario (<strong>Table 3.8.1-B &amp; Table 3.8.1-C</strong>, assuming $6.25/alert triage benchmark and 78% target SAVR, subject to Stage 1 telemetry validation; see Table 3.8.1-B for volume-stratified net savings and payback).
</div>


Rather than routing 100% of traffic through expensive frontier models (<code style="color: #f85149;">$4.80 / 1K</code> raw LLM baseline or <code style="color: #f85149;">$7.80 / 1K</code> unrouted governed baseline), <strong style="color: #58a6ff;">Hermes AI OS</strong> combines Tier-0 STP bypass, Tier-1 micro-models, and <strong style="color: #58a6ff;">Bedrock Prompt Caching</strong> to achieve <strong style="color: #3fb950;">$1.48 / 1K</strong> blended inference tokens and <strong style="color: #3fb950;">$0.53 / 1K</strong> variable governance overhead (<strong style="color: #3fb950;">$2.01 / 1K total variable cost</strong>).

 <div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h4 style="color:#3FB950; margin-top:0; margin-bottom:8px; font-size:14.5px;">🟩 3.2.1 AWS-Meter-Reconciled Parametric TCO &amp; Multi-AZ Break-Even Model</h4>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:10px;">
    To reflect true AWS production billing—where <strong style="color:#58A6FF;"><code>cohere.rerank-v3-5:0</code> in <code>us-east-1</code> (<code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">$2.00 / 1K queries</code>) and Bedrock Guardrails Contextual Grounding (<code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">$0.10 per 1K-char text unit</code> across RAG context + query + output) apply only to the <strong>12% Tier-2 synthesis slice</strong> (&sect;1.4.3)—total variable platform overhead remains bounded to <code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">$0.53 / 1K requests</code> (<code style="color:#8B949E;">$0.24</code> Rerank + <code style="color:#8B949E;">$0.18</code> Guardrails + <code style="color:#8B949E;">$0.11</code> Tokenizer/WORM/Telemetry)
    , plus <strong style="color:#58A6FF;">$1.48 / 1K</strong> blended inference tokens with <strong style="color:#58A6FF;">Bedrock Prompt Caching</strong> (<strong style="color:#3FB950;">$2.01 / 1K total variable cost</strong>).
  </p>
  <div style="background-color:#161B22; border:1px solid #30363D; border-radius:6px; padding:10px 14px; margin-bottom:12px; font-family:monospace; font-size:12.5px; color:#58A6FF;">
    TCO<sub>1K</sub> = $1.48<sub>tokens</sub> + $0.53<sub>var_gov</sub> + ($2,350<sub>Multi-AZ_Fixed</sub> / N<sub>K</sub>) &nbsp;|&nbsp; Apples-to-Apples Governed Baseline = $7.80 / 1K ($4.80 LLM + $3.00 Unrouted Guardrails/Rerank)
    </div>
    <ul style="margin:6px 0 12px 18px; padding:0; color:#C9D1D9; font-size:13.5px; line-height:1.6;">
    <li style="margin-bottom:6px;"><strong style="color:#F0F6FC;">Variable Governance Overhead (<code style="color:#3FB950;">$0.53 / 1K</code> blended):</strong> Amazon Bedrock Cohere Rerank 3.5 (<code style="color:#79C0FF;">cohere.rerank-v3-5:0</code> in <code style="color:#79C0FF;">us-east-1</code> at $2.00 / 1,000 search units; 100 chunks per query = 1 search unit &times; 12% Tier-2 RAG synthesis slice = <strong>$0.24 / 1K</strong>) + Amazon Bedrock Guardrails Contextual Grounding across 12% Tier-2 RAG outputs (15 text units/query &times; $0.10 / 1K text units = <strong>$0.18 / 1K</strong>; paired with zero-cost Regex PII/Word filters and Presidio HMAC tokenization; <br>
    <strong>note: the 8% Tier-3 slice</strong> in Chart 3.2-B represents structured multi-hop reasoning over pre-validated case payloads without external RAG retrieval or reranking) + WORM S3 Object Lock ledger writes, EventBridge envelopes, and CloudWatch telemetry across 100% of traffic (<strong>$0.11 / 1K</strong>).</li>
  </ul>

  <h4 style="color:#3FB950; margin-top:0; margin-bottom:6px; font-size:14.5px;">📋 Table 3.2.1-A &mdash; Multi-AZ Fixed Floor ($2,350/mo Pre-C-9 Core VPC; $2,402/mo Gate C-9 Re-Derived; $2,770/mo w/ L16 HITL)<br> Amortization &amp; Net Savings Schedule</h4>
  <p style="color:#C9D1D9; font-size:13px; line-height:1.55; margin-top:0; margin-bottom:10px;">
    Accounts for the full always-on Multi-AZ production floor (<strong>$2,350/mo (pre-C-9 baseline; re-derived to $2,402/mo under 40 endpoint-AZs at Gate C-9)
</strong>: $292.00/mo PrivateLink (40 endpoint-AZs; Gate C-9 floor re-derivation) + $700 Aurora 8-ACU + $260 Valkey + $450 ECS Fargate w/ In-Process ONNX + $700 CloudWatch/X-Ray/KMS) across pilot, break-even, and enterprise scales:
  </p>
  <table style="width:100%; border-collapse:collapse; font-size:13px; color:#C9D1D9; line-height:1.45;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;">
        <th style="width:22%; text-align:left; padding:8px; color:#58A6FF;">Monthly Volume (N)</th>
        <th style="width:18%; text-align:center; padding:8px; color:#D29922;">Multi-AZ Fixed / 1K</th>
        <th style="width:18%; text-align:center; padding:8px; color:#A371F7;">Total Variable / 1K</th>
        <th style="width:20%; text-align:center; padding:8px; color:#3FB950;">Blended TCO / 1K</th>
        <th style="width:22%; text-align:center; padding:8px; color:#3FB950;">Savings vs. $4.80 / $7.80*</th>
      </tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #21262D;"><td style="padding:8px;">500K req/mo (Single Desk)</td><td style="text-align:center; padding:8px; color:#F85149;">$4.70</td><td style="text-align:center; padding:8px;">$2.01</td><td style="text-align:center; padding:8px; color:#D29922; font-weight:700;">$6.71</td><td style="text-align:center; padding:8px;">&mdash; / 14.0%</td></tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244;"><td style="padding:8px; font-weight:600; color:#E6EDF3;">1.5M req/mo (Multi-Desk Break-Even)</td><td style="text-align:center; padding:8px; color:#D29922;">$1.57</td><td style="text-align:center; padding:8px;">$2.01</td><td style="text-align:center; padding:8px; color:#3FB950; font-weight:700;">$3.58</td><td style="text-align:center; padding:8px; color:#3FB950; font-weight:600;">25.4% / 54.1%</td></tr>
       <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:10px; font-weight:700; color:#F0F6FC;">3.0M+ req/mo (Enterprise Scale)</td>
        <td style="text-align:center; padding:8px; color:#D29922;">$0.78 <br><span style="color:#8B949E;">(core floor; $0.92 incl. $420/mo L16 HITL floor in Table 3.8.1-C)</span></td>
        <td style="text-align:center; padding:8px;">$2.01</td>
        <td style="text-align:center; padding:8px; color:#D29922;">$2.79 <br><span style="color:#8B949E; font-weight:400;">($2.93 incl. L16 HITL floor)</span></td>
        <td style="text-align:center; padding:8px; color:#3FB950; font-weight:600;">41.9% / 64.2%</td>
      </tr>
     </tbody>
  </table>
  <p style="color:#8B949E; font-size:12px; margin-top:8px; margin-bottom:0;">*Compares Hermes blended TCO against both the raw unrouted LLM baseline ($4.80/1K) and the apples-to-apples unrouted governed baseline ($7.80/1K including Guardrails + Rerank on all queries). 
  Marginal HITL analyst labor (<code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">$6.25/escalated case</code> PO planning benchmark) and Layer 16 incremental infra (<code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">+$420/mo</code>) are consolidated in the all-in TCO model (<strong style="color:#58A6FF;">&sect;3.8.1</strong>).
</p> 
<p style="color:#ffffff;font-weight:400;  font-size:12px; margin-top:6px;"><strong>Pricing Basis &amp; Exclusions (us-east-1 On-Demand, Q4 2026 Estimate):</strong> Guardrails variable cost (<code style="color:#58A6FF;">$0.18 / 1K requests</code>) reflects <strong>Contextual Grounding</strong> (<code style="color:#8B949E;">12% Tier-2 RAG volume &times; 15 text units &times; $0.10 / 1K text units = $0.18</code>) paired with zero-cost deterministic <strong>Regex PII + Word Filters ($0.00)</strong> and in-VPC Presidio HMAC tokenization (<code style="color:#8B949E;">$0.04/1K</code> included in the <code style="color:#8B949E;">$0.11/1K</code> telemetry/ledger line). If a tenant opts into managed Bedrock Content Filters / Prompt Attack Shield (<code style="color:#8B949E;">$0.15/1K units</code>), Denied Topics (<code style="color:#8B949E;">$0.15/1K units</code>), and managed Sensitive Information Filters (<code style="color:#8B949E;">$0.10/1K units</code>) across Profile B and Layer 15 tool returns (&sect;4.3, &sect;6.3.1), variable governance cost increases by <code style="color:#D29922;">+$0.30 to +$0.72 / 1K requests</code> (reconciled at Phase 1 FinOps Gate <code>C-9</code>). The <code>$2,350/mo</code> core VPC floor (<code>$2,770/mo</code> w/ L16 HITL) excludes AWS Direct Connect / Site-to-Site VPN port fees, org-wide CloudTrail/GuardDuty/Security Hub, cross-Region DR standby capacity, and inter-Region data transfer.</p>
</div>

<div style="background-color:#161B22; border-left:4px solid #58A6FF; padding:12px 16px; margin:14px 0; border-radius:4px; font-size:13px; color:#C9D1D9; line-height:1.6;">
  <strong style="color:#58A6FF;">Normative Amendment CR-2 (§3.2.1 PrivateLink Endpoint-Hour Re-Derivation — Gate C-9):</strong>
  Supersedes the legacy $240/mo PrivateLink estimate. At <code style="color:#79C0FF;">$0.01/endpoint-AZ-hour &times; 40 endpoint-AZs (20 mandatory endpoints &times; 2 AZs) &times; 730 hrs/month</code>, the fixed PrivateLink endpoint-hour baseline is <strong style="color:#F0F6FC;">$292.00/month</strong> (before per-GB data processing; +$14.60/mo each if optional <code style="color:#79C0FF;">bedrock</code> or <code style="color:#79C0FF;">rolesanywhere</code> is enabled). Gate <code style="color:#79C0FF;">C-9</code> re-derives the full $2,350/mo fixed infrastructure floor prior to Phase 1 exit.
</div>


<div style="background-color:#0D1117; border:1px solid #30363D; border-left:4px solid #3FB950; border-radius:8px; padding:16px; margin-top:12px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h4 style="color:#3FB950; margin-top:0; margin-bottom:8px; font-size:14.5px;">🟩 3.2.2 True Enterprise P&amp;L Value Driver: Analyst Labor Compression (&gt;100&times; Token Spend) &amp; Routing Moat</h4>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:12px;">
    In Tier-1 financial crime operations, <strong style="color:#58A6FF;">Hermes AI OS</strong> sits <em>downstream</em> of legacy rules engines (<em>Actimize, Fircosoft, Verafin</em>) to triage the <code style="color:#F85149; background:#161B22; padding:1px 5px; border-radius:4px;">85%+</code> false-positive alert backlog. Because human compliance review costs <code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px; font-weight:700;">$6.25 per escalated case</code> ($75.00/hr loaded analyst &divide; 12 cases/hr, PO-2), the primary CFO business case is <strong>human labor compression and examiner-auditable compliance controls</strong> (subject to institutional validation, &sect;9.1.1), reinforced by three structural advantages over generic cloud routing:
  </p>

  <div style="background-color:#161B22; border-left:4px solid #58A6FF; padding:10px 14px; margin:10px 0 14px 0; font-size:12.5px; color:#C9D1D9; line-height:1.55;">
  <strong style="color:#58A6FF;">Volume Unit Taxonomy — API Screening Requests vs. Reviewable Compliance Alerts (10:1 Ratio):</strong><br>
  &bull; <strong style="color:#E6EDF3;">Total API Screening Requests (Compute Denominator, Table 3.2.1-A):</strong> <code style="color:#58A6FF;">100K &ndash; 3.0M req/mo</code> (<code style="color:#8B949E;">3.3K &ndash; 100K req/day</code>) &mdash; includes every real-time wire pre-check, sanctions/PEP probe, and KYC enrichment call priced on AWS infrastructure.<br>
  &bull; <strong style="color:#E6EDF3;">Reviewable Compliance Alerts (Labor Denominator, &sect;2.4.1 &amp; Table 3.8.1-B):</strong> <code style="color:#D29922;">~10% of API requests</code> (<code style="color:#D29922;">10K &ndash; 300K alerts/mo</code>; <code style="color:#D29922;">10,000 alerts/day</code> at the 3.0M req/mo tier) &mdash; only rule-flagged exceptions that would otherwise enter a human analyst queue (~31 FTE at 75% utilization for 2,200 daily escalations; never 3,000+ FTE).
</div>

  <ul style="color:#C9D1D9; font-size:13.5px; line-height:1.6;">
        <li><strong style="color:#E6EDF3;">1. All-In Human + AI Unit Economics ($6,250 &rarr; $1,404.33 / 1K Reviewable Alerts at 3.0M API / 300K Alert Volume):</strong> Manually triaging 1,000 reviewable compliance alerts costs <code style="color:#D29922; background:#161B22; padding:1px 5px; border-radius:4px;">$6,250.00</code> in analyst labor. By safely deflecting 78% of reviewable alerts (<code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">SAVR &ge; 78%</code>, unvalidated target) and capping L16 HITL Gateway escalations at <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">22%</code> (220 alerts &times; $6.25 = <code style="color:#58A6FF;">$1,375.00</code>) plus <code style="color:#58A6FF;">$29.33</code> in platform TCO per 1K alerts ($2.93 / 1K API requests &times; 10:1 API-to-alert ratio = $8,800/mo &divide; 300K alerts/mo), Hermes reduces total all-in compliance OPEX from <code style="color:#D29922;">$6,250.00</code> to <code style="color:#3FB950;">$1,404.33</code> per 1K reviewable alerts (77.5% gross unit OPEX reduction; <code style="color:#3FB950;">$1,449.33 / 1K</code> incl. $13.5K/mo SRE/ModelOps support)—while cutting remaining SAR drafting time by <code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">45%</code> (hypothesis). <em>Volume &amp; TCO caveat (v1.0.7):</em> <code style="color:#58A6FF;">$29.33 / 1K alerts</code> ($2.93 / 1K API reqs) applies at 3.0M API reqs / 300K alerts per month (rising to <code style="color:#58A6FF;">$297.10 / 1K alerts</code> / $29.71 / 1K API reqs at 100K API / 10K alerts per month on a $2,770/mo fixed floor), and <code style="color:#3FB950;">$6.25/alert</code> and <code style="color:#3FB950;">78% SAVR</code> are unvalidated PO planning assumptions; see <strong style="color:#58A6FF;">&sect;3.8.1</strong> for the full all-in TCO model.</li>
     <li style="margin-bottom:6px;"><strong style="color:#58A6FF;">2. Secondary Contextual STP vs. Legacy Rules:</strong> Tier-0 STP does not duplicate legacy regex rules; it suppresses recurring contextual false positives (e.g., pre-cleared recurring corporate treasury corridors stored in <strong style="color:#58A6FF;">ElastiCache Valkey</strong> and <strong style="color:#58A6FF;">Step Functions</strong>) that legacy transaction monitors repeatedly re-flag. <em style="color:#D29922;">Any such suppression is valid only while the Policy &amp; Data Freshness Gate (§2.1.1) confirms current sanctions-list, policy, customer-risk, account, and counterparty versions.</em></li>
    <li><strong style="color:#A371F7;">3. Governance Moat Beyond Native Bedrock Routing:</strong> While <strong style="color:#58A6FF;">AWS Bedrock Intelligent Prompt Routing ($1.00/1K)</strong> and <strong style="color:#58A6FF;">Bedrock Prompt Caching</strong> optimize generic token spend (and Hermes leverages Bedrock Prompt Caching on static policy prefixes), native Bedrock routing has zero awareness of <strong>15:1 asymmetric financial crime loss penalties (<code style="color:#D29922;">P = 0.18</code>)</strong>, <strong>HITL analyst queue backpressure (&le; 22%)</strong>, or <strong>SR 11-7 SHAP routing explainability (&sect;8.2.1)</strong>.</li>
  </ul>
</div>


<div style="display:flex; flex-wrap:wrap; gap:16px; margin:14px 0;">
  <!-- Left Card: Chart 3.2-A Traffic Distribution -->
  <div style="flex:1; min-width:300px; background-color:#161B22; border:1px solid #30363D; border-radius:6px; padding:14px;">
    <div style="color:#58A6FF; font-weight:700; font-size:13.5px; margin-bottom:4px;">📊 Chart 3.2-A — Request Traffic Distribution by Cognitive Tier</div>
    <div style="color:#8B949E; font-size:12px; margin-bottom:10px;">92% of requests resolve without frontier reasoning models</div>
    <div style="display:flex; height:18px; border-radius:4px; overflow:hidden; margin-bottom:10px; font-size:11px; font-weight:700;">
      <div style="width:35%; background-color:#3FB950; color:#0D1117; text-align:center; line-height:18px;">35%</div>
      <div style="width:45%; background-color:#58A6FF; color:#0D1117; text-align:center; line-height:18px;">45%</div>
      <div style="width:12%; background-color:#D29922; color:#0D1117; text-align:center; line-height:18px;">12%</div>
      <div style="width:8%; background-color:#F85149; color:#0D1117; text-align:center; line-height:18px;">8%</div>
    </div>
    <table style="width:100%; border-collapse:collapse; font-size:12px; color:#C9D1D9;">
      <tr style="border-bottom:1px solid #21262D;"><td style="padding:4px 0;"><span style="color:#3FB950;">&#9632;</span> <strong>Tier 0:</strong> Deterministic STP / Cache</td><td style="text-align:right; font-weight:700;">35.0%</td></tr>
      <tr style="border-bottom:1px solid #21262D;"><td style="padding:4px 0;"><span style="color:#58A6FF;">&#9632;</span> <strong>Tier 1:</strong> Nova Micro Fast Path</td><td style="text-align:right; font-weight:700;">45.0%</td></tr>
      <tr style="border-bottom:1px solid #21262D;"><td style="padding:4px 0;"><span style="color:#D29922;">&#9632;</span> <strong>Tier 2:</strong> Nova Pro / Haiku Synthesis</td><td style="text-align:right; font-weight:700;">12.0%</td></tr>
      <tr><td style="padding:4px 0;"><span style="color:#F85149;">&#9632;</span> <strong>Tier 3:</strong> Sonnet Deep Reasoning</td><td style="text-align:right; font-weight:700;">8.0%</td></tr>
    </table>
  </div>

 <!-- Right Card: Chart 3.2-B Blended Inference Cost Attribution ($1.4815 / 1K) -->
  <div style="flex:1; min-width:300px; background-color:#161B22; border:1px solid #30363D; border-radius:6px; padding:14px;">
    <div style="color:#58A6FF; font-weight:700; font-size:13.5px; margin-bottom:4px;">💰 Chart 3.2-B — Blended Inference Cost Share ($1.4815 / 1K Requests)</div>
    <div style="color:#8B949E; font-size:12px; margin-bottom:10px;">Reconciled to Table 3.1-A ($0.0070 + $0.2025 + $1.2720)</div>
    <div style="display:flex; height:18px; border-radius:4px; overflow:hidden; margin-bottom:10px; font-size:11px; font-weight:700;">
      <div style="width:1%; background-color:#3FB950;"></div>
      <div style="width:13.7%; background-color:#58A6FF; color:#0D1117; text-align:center; line-height:18px;">13.7%</div>
      <div style="width:85.3%; background-color:#F85149; color:#0D1117; text-align:center; line-height:18px;">85.9% (Tier 2+3)</div>
    </div>
    <table style="width:100%; border-collapse:collapse; font-size:12px; color:#C9D1D9;">
      <tr style="border-bottom:1px solid #21262D;"><td style="padding:4px 0;"><span style="color:#3FB950;">&#9632;</span> <strong>Tier 0 STP (35% &times; $0.02):</strong></td><td style="text-align:right; font-weight:700;">$0.0070 (0.5%)</td></tr>
      <tr style="border-bottom:1px solid #21262D;"><td style="padding:4px 0;"><span style="color:#58A6FF;">&#9632;</span> <strong>Tier 1 Micro (45% &times; $0.45):</strong></td><td style="text-align:right; font-weight:700;">$0.2025 (13.7%)</td></tr>
      <tr style="border-bottom:1px solid #21262D;"><td style="padding:4px 0;"><span style="color:#F85149;">&#9632;</span> <strong>Tier 2+3 Reasoning (20% &times; $6.36):</strong></td><td style="text-align:right; color:#D29922; font-weight:700;">$1.2720 (85.9%)</td></tr>
      <tr><td style="padding:4px 0; color:#E6EDF3;"><strong>Total Blended LLM Inference / 1K:</strong></td><td style="text-align:right; color:#3FB950; font-weight:700;">$1.4815 (100%)</td></tr>
    </table>
  </div>
</div>

<div style="background-color:#161B22; border-left:4px solid #A371F7; padding:10px 14px; margin-top:12px; font-size:13px; color:#C9D1D9; line-height:1.55;">
  <strong style="color:#A371F7;">Model PM Insight (Chart 3.2-B):</strong> Although <strong style="color:#D29922;">Tier-2/Tier-3 reasoning</strong> handles only <strong style="color:#D29922;">20%</strong> of incoming volume (12% RAG synthesis + 8% multi-hop reasoning), its high-token budget accounts for <strong style="color:#F85149;">$1.2720 of the $1.4815 blended inference spend (85.9%)</strong>. Every 5% shift of gray-zone cases down to Tier 1 (<code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">$0.45 / 1K</code>) via Layer 6 router calibration saves <strong style="color:#3FB950;">~$0.30 / 1K</strong> across the entire workload.
</div>

<div style="background-color:#161B22; border-left:4px solid #58A6FF; padding:10px 14px; margin:12px 0; border-radius:4px; font-size:12.5px; color:#C9D1D9; line-height:1.5;">
  <strong style="color:#58A6FF;">Normative Amendment CR-2 (FinOps Baseline Alignment — Gate C-9):</strong>
  PrivateLink endpoint-hour baseline is updated from $240/mo to <strong style="color:#F0F6FC;">$292.00/mo</strong> (20 mandatory VPC Interface Endpoints &times; 2 AZs = 40 endpoint-AZs @ $0.01/hr &times; 730 hrs, before data processing; +$14.60/mo each for optional <code style="color:#79C0FF;">bedrock</code> control-plane or <code style="color:#79C0FF;">rolesanywhere</code>), with the $2,350/mo fixed infrastructure floor re-derived under Gate <code style="color:#79C0FF;">C-9</code>.
</div>


<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-bottom:14px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#F85149; border-left:4px solid #F85149; padding-left:10px; margin-top:0; margin-bottom:10px; font-size:16px;">🟥 3.3 Asymmetric Financial Risk, 15x Loss Matrix &amp; Operating Threshold (Proposed P = 0.18)</h3>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin:0;">
    In financial crime compliance, classification errors carry starkly unequal consequences: a <strong style="color:#F85149;">False Negative</strong> (clearing an illicit sanctions wire) incurs <strong style="color:#F85149;">15&times; greater regulatory and reputational severity</strong> than a <strong style="color:#D29922;">False Positive</strong> (escalating a benign wire for analyst review). Rather than defaulting to a naive <code style="color:#8B949E; background:#161B22; padding:1px 5px; border-radius:4px;">0.50</code> probability cutoff, Hermes evaluates a proposed capacity-constrained operating hypothesis of <code style="color:#D29922; background:#161B22; padding:1px 5px; border-radius:4px; font-weight:700;">P = 0.18</code> (<span style="color:#D29922; font-weight:600;">Open Decision D-1</span>) and explains its mathematical relationship to the <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">0.0625</code> theoretical Bayes optimum in <strong style="color:#58A6FF;">&sect;3.3.1</strong>.

  </p>
</div>


<div style="background-color:#161B22; border-left:4px solid #F85149; padding:14px 18px; border-radius:6px; margin:14px 0; font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif; color:#E6EDF3; font-size:13.5px; line-height:1.55;">
<div style="font-size:12px; font-weight:700; letter-spacing:0.8px; color:#F85149; text-transform:uppercase; margin-bottom:6px;">🟥 ASYMMETRIC LOSS INVARIANT (15:1 PENALTY RATIO)</div>
In regulated banking compliance, a <strong>False Negative</strong> (clearing an illicit SAR/sanctions transaction) carries regulatory fines, consent orders, and reputational damage weighted at <strong>15x the operational cost</strong> of a <strong>False Positive</strong> (escalating a benign alert to a human analyst).
</div>

<h4 style="color:#F85149; margin-top:14px; margin-bottom:8px; font-size:14.5px;">📋 Table 3.3-A &mdash; Asymmetric Financial Crime Confusion Matrix &amp; Loss Weighting (15:1 Ratio)</h4>


| <span style="color:#58A6FF;">Model Prediction \ Ground Truth</span> | **Actual High Risk (Illicit / Sanction Hit)** | **Actual Low Risk (Benign Transaction)** |
| :--- | :--- | :--- |
| <span style="color:#58A6FF;font-weight:700;">**Predicted: High Risk (Escalate to HITL)**</span> | <span style="color:#3FB950;font-weight:700;">True Positive (Loss = <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">0</code>)</span><br>Properly routed to a Compliance Officer with evidence bundle. | <span style="color:#D29922;font-weight:700;">False Positive (Loss = <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">1x</code>)</span><br>Minor analyst review overhead (~4 min manual triage). |
| <span style="color:#58A6FF;font-weight:700;">**Predicted: Low Risk (Auto-Clear)**</span> | <span style="color:#F85149;font-weight:700;">False Negative (Loss = <code style="color:#F85149;background:#161B22;padding:1px 5px;border-radius:4px;">15x</code> Critical)</span><br>Regulatory breach; blocked by dual-threshold confidence floor. | <span style="color:#3FB950;font-weight:700;">True Negative (Loss = <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">0</code>)</span><br>Straight-through clearance logged to S3 WORM. |

**<span style="color:#F85149;font-weight:700;">Chart 3.3-A — Asymmetric 15x Loss Matrix (visual)</span>**
<div style="background-color:#161B22; border:1px solid #30363D; border-left:4px solid #F85149; border-radius:6px; padding:12px 16px; margin-top:10px; margin-bottom:18px; color:#C9D1D9; font-size:13px; line-height:1.6;">
  <strong style="color:#F85149;">Executive Inference (Chart 3.3-A):</strong> Symmetric accuracy metrics fail in BSA/AML and sanctions screening because error costs are heavily skewed. A <strong style="color:#F85149;">False Negative (15&times; Critical Loss)</strong> exposes the institution to regulatory consent orders and statutory fines, whereas a <strong style="color:#D29922;">False Positive (1&times; Operational Loss)</strong> adds only ~4 minutes of bounded analyst review in <strong style="color:#D29922;">L16 HITL Gateway</strong>. Therefore, Hermes enforces a conservative escalation posture that strictly prioritizes high-risk recall over auto-clearance volume.
</div>


```mermaid
%%{init: {"theme":"dark","themeVariables":{"background":"#0D1117","primaryTextColor":"#E6EDF3","lineColor":"#30363D","fontFamily":"Segoe UI, sans-serif"}}}%%
flowchart LR
    subgraph H["Actual: HIGH RISK (illicit / sanction hit)"]
        direction TB
        TP["Predicted High Risk<br/>TRUE POSITIVE<br/>Loss = 0<br/>Escalated to HITL with evidence"]
        FN["Predicted Low Risk<br/>FALSE NEGATIVE<br/>Loss = 15x (CRITICAL)<br/>Regulatory breach"]
    end
    subgraph L["Actual: LOW RISK (benign)"]
        direction TB
        FP["Predicted High Risk<br/>FALSE POSITIVE<br/>Loss = 1x<br/>~4 min analyst review"]
        TN["Predicted Low Risk<br/>TRUE NEGATIVE<br/>Loss = 0<br/>STP clear logged to WORM"]
    end
    H ~~~ L
    classDef good fill:#0F2E1A,stroke:#3FB950,color:#E6EDF3,stroke-width:2px;
    classDef warn fill:#3A2A08,stroke:#D29922,color:#E6EDF3,stroke-width:2px;
    classDef crit fill:#3D1214,stroke:#F85149,color:#FFFFFF,stroke-width:4px;
    class TP,TN good;
    class FP warn;
    class FN crit;
    style H fill:#161B22,stroke:#30363D,color:#E6EDF3
    style L fill:#161B22,stroke:#30363D,color:#E6EDF3
```

<h3 style="color:#F85149;border-left:4px solid #F85149;padding-left:10px;">🟥 3.3.1 Threshold Derivation — Theory vs. Operating Point</h3>
<p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:12px;">
  To ground decision thresholds in Bayesian decision theory rather than arbitrary heuristics, Hermes computes the exact mathematical break-even probability (<code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">&tau;* = 0.0625</code>) where expected auto-clearance loss equals expected human-escalation cost, and then proposes a capacity-constrained operating hypothesis (<code style="color:#D29922; background:#161B22; padding:1px 5px; border-radius:4px;">P = 0.18</code>) aligned with compliance staffing capacity:
</p>

For a loss ratio <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">L_FN / L_FP = 15</code>, the cost-minimizing posterior-risk threshold above which an alert should go to a human is:

```text
τ* = L_FP / (L_FP + L_FN) = 1 / (1 + 15) = 0.0625

Expected loss if AUTO-CLEARED  at risk probability P :  15 × P
Expected loss if ESCALATED     at risk probability P :   1 × (1 − P)
Break-even:  15P = 1 − P   →   P = 0.0625
```
<div style="background-color:#0D1117; border:1px solid #30363D; border-left:4px solid #3FB950; border-radius:8px; padding:16px; margin-top:12px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h4 style="color:#3FB950; margin-top:0; margin-bottom:8px; font-size:14.5px;">🟩 3.3.2 Decision D-1 (OPEN): Two-Stage Calibrated Risk Policy, Tier Mix &amp; Proposed Operating Hypothesis</h4>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:10px;">
    Because foundation models produce poorly calibrated raw probabilities, <strong style="color:#58A6FF;">Hermes AI OS</strong> keeps all probability estimation inside the calibrated <strong style="color:#A371F7;">Layer 6 ONNX Classifier</strong> (<code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">ECE &lt; 0.03</code>) and evaluates the proposed (not yet approved) operating cutoff <code style="color:#D29922; background:#161B22; padding:1px 5px; border-radius:4px;">&tau;<sub>op</sub> = 0.18</code> via Phase 2 shadow Monte Carlo simulation so Tier-2 share (<code style="color:#A371F7;">&le; 20%</code>), HITL escalations (<code style="color:#D29922;">&le; 22%</code>), and <code style="color:#3FB950;">SAVR &ge; 78%</code> hold simultaneously across all three routing tiers:
  </p>
  <ul style="color:#C9D1D9; font-size:13.5px; line-height:1.6; margin:0; padding-left:20px;">
    <li style="margin-bottom:5px;"><strong style="color:#3FB950;">Band 1 &mdash; Unambiguous Low Risk (<code style="color:#3FB950;">P<sub>L6</sub> &lt; 0.0625</code>, ~35% Tier-0 STP):</strong> Eligible for deterministic <strong style="color:#58A6FF;">Tier-0 Step Functions STP</strong> auto-clearance (<code style="color:#3FB950;">&lt; 120 ms</code>) when all rule invariants pass <em>and the alert is not sanctions-related</em> (sanctions hits never auto-clear on a probabilistic score alone; &sect;3.3.3).</li>
    <li style="margin-bottom:5px;"><strong style="color:#58A6FF;">Band 2A &mdash; Low-Risk Contextual Triage (<code style="color:#58A6FF;">0.0625 &le; P<sub>L6</sub> &lt; 0.14</code>, ~45% Tier-1 Micro):</strong> Routed to <strong style="color:#58A6FF;">Tier-1 Fast Micro LLM</strong> (<code style="color:#3FB950;">&lt; 450 ms</code>) for structured entity/corridor verification; auto-clears if no adverse flags trigger, else escalates to <strong style="color:#D29922;">L16 HITL Gateway</strong>.</li>
    <li style="margin-bottom:5px;"><strong style="color:#A371F7;">Band 2B &mdash; Gray-Zone Evidence Verification (<code style="color:#A371F7;">0.14 &le; P<sub>L6</sub> &lt; 0.18</code>, ~12% Tier-2):</strong> Routed to <strong style="color:#A371F7;">Tier-2 Reasoning + Hybrid RAG</strong> strictly to extract structured documentary facts (<em>verified invoice match, prior SAR clearance</em>) into a <strong>calibrated logistic re-scorer</strong> (never raw LLM probabilities); auto-clears only if <code style="color:#3FB950;">P<sub>calibrated</sub> &lt; 0.12</code>, otherwise escalates to HITL.</li>
    <li><strong style="color:#F85149;">Band 3 &mdash; Mandatory Human Triage (<code style="color:#F85149;">P<sub>L6</sub> &ge; 0.18</code>, ~8% Tier-2 + HITL):</strong> Hard bypass of autonomous clearance; immediately queued to <strong style="color:#D29922;">L16 HITL Gateway</strong> (keeping total HITL escalations bounded at <code style="color:#D29922;">~18%&ndash;22%</code> and <code style="color:#3FB950;">SAVR &ge; 78%</code>).</li>
  </ul>
  <div style="background-color:#161B22; border-left:4px solid #58A6FF; padding:10px 14px; margin:8px 0 12px 0; font-size:12.5px; color:#C9D1D9; line-height:1.55;">
  <strong style="color:#58A6FF;">Mathematical Reconciliation (SAVR &ge; 78% vs. 50–60% Tier-0 FP Auto-Close):</strong> Under the unvalidated baseline assumption of <code style="color:#D29922;">&gt;85%</code> false-positive noise (~12–15% true-positive yield), <strong style="color:#E6EDF3;">50–60%</strong> represents <em>Tier-0 zero-touch auto-closure</em> (Profile A), while an additional <strong style="color:#E6EDF3;">18–28%</strong> of alerts are resolved via <em>Tier-2 Scribe-assisted analyst disposition</em> (Profile B). Together, they deflect <strong style="color:#3FB950;">~88&ndash;92% FP deflection (unvalidated planning derivation, C-5: assuming 85% baseline FP share per A-2 and &le; 1&ndash;3% true-positive share inside the 78% SAVR autonomous budget, yielding 75% / 85% = 88.2% lower bound to 78% / 85% = 91.8% upper bound) of false-positive volume</strong>, leaving <strong style="color:#3FB950;">&le; 22% total escalations</strong> (~12–15% true positives + &le; 7–10% residual edge-case false positives) and yielding <strong style="color:#3FB950;">SAVR &ge; 78%</strong>.
</div>
</div>



**<span style="color:#F85149;font-weight:700;">Chart 3.3-B — Expected Loss vs. Risk Probability (clear vs. escalate)</span>**
<div style="background-color:#161B22; border:1px solid #30363D; border-left:4px solid #D29922; border-radius:6px; padding:12px 16px; margin-top:10px; margin-bottom:18px; color:#C9D1D9; font-size:13px; line-height:1.6;">
  <strong style="color:#D29922;">Executive Inference (Chart 3.3-B — Theoretical vs. Operating Threshold):</strong> The red auto-clear loss line (<code style="color:#F85149; background:#0D1117; padding:1px 5px; border-radius:4px;">15P</code>) intersects the amber escalation cost line (<code style="color:#D29922; background:#0D1117; padding:1px 5px; border-radius:4px;">1 &minus; P</code>) at exactly <strong style="color:#58A6FF;">P = 0.0625</strong>—meaning any alert above 6.25% risk has lower expected loss when escalated. Operating directly at <code style="color:#58A6FF; background:#0D1117; padding:1px 5px; border-radius:4px;">0.0625</code>, however, would escalate excessive borderline volume beyond the <code style="color:#D29922; background:#0D1117; padding:1px 5px; border-radius:4px;">22%</code> HITL analyst capacity ceiling (<strong style="color:#58A6FF;">Risk R-11</strong>). A proposed operating hypothesis of <strong style="color:#D29922;">P = 0.18</strong> trades analyst throughput against additional false-negative exposure; it requires independent MRM and BSA/AML approval (<strong style="color:#58A6FF;">Risk R-1</strong>, &sect;3.3.4) before any production use.
</div>

```mermaid
%%{init: {"theme":"dark","themeVariables":{"background":"#0D1117","primaryColor":"#161B22","primaryTextColor":"#E6EDF3","xyChart":{"backgroundColor":"#0D1117","titleColor":"#F85149","xAxisLabelColor":"#E6EDF3","xAxisTitleColor":"#8B949E","yAxisLabelColor":"#E6EDF3","yAxisTitleColor":"#8B949E","plotColorPalette":"#F85149, #D29922"}}}}%%
xychart-beta
    title "Expected loss per alert (units of L_FP)  |  red = auto-clear, amber = escalate"
    x-axis "Posterior risk probability P" ["0.00","0.03","0.06","0.09","0.12","0.15","0.18","0.21","0.24","0.27","0.30"]
    y-axis "Expected loss" 0 --> 5
    line [0, 0.45, 0.90, 1.35, 1.80, 2.25, 2.70, 3.15, 3.60, 4.05, 4.50]
    line [1.00, 0.97, 0.94, 0.91, 0.88, 0.85, 0.82, 0.79, 0.76, 0.73, 0.70]
```

<div style="background-color:#161B22; border-left:4px solid #D29922; padding:14px 18px; border-radius:6px; margin:14px 0; font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif; color:#E6EDF3; font-size:13.5px; line-height:1.55;">
<div style="font-size:12px; font-weight:700; letter-spacing:0.8px; color:#D29922; text-transform:uppercase; margin-bottom:6px;">🟧 CORRECTION & OPEN DECISION D-1 — THE 0.18 GATE IS NOT "CONSERVATIVE"</div>
The v2.0 draft described <code>P(Risk) &gt;= 0.18</code> as a <em>conservative</em> operational gate. It is the opposite: the cost-minimizing threshold is <strong>0.0625</strong>, so a 0.18 gate <strong>auto-clears alerts with risk between 0.0625 and 0.18</strong>. At <code>P = 0.18</code> the expected loss of clearing is <code>15 × 0.18 = 2.70</code> versus <code>0.82</code> for escalating (~3.3x worse). The 0.18 value is therefore a <strong>capacity-driven operating point</strong> chosen to protect SAVR (<code>&gt;= 78%</code>) and analyst workload — it accepts extra false-negative risk and must be justified, not described as safe.<br><br>

<strong>Required before production:</strong> (1) confirm the risk model is <em>calibrated</em> (reliability curve / ECE on the Golden Set) — thresholds on an uncalibrated score are meaningless; (2) publish the FNR achieved at 0.18 against the <code>FNR &lt;= 1.0%</code> counter-metric; (3) obtain Model Risk and BSA Officer sign-off on the chosen threshold; (4) tenants may tighten the threshold toward 0.0625 via AppConfig. <strong>The 0.18 figure is retained in this document for continuity with earlier drafts; it is a decision to be made, not a settled value.</strong>
</div>

The escalation rule enforced by Layer 18 is therefore: **auto-clearance is overridden and the alert routes to Layer 16 (<code style="color:#D29922;background:#161B22;padding:1px 5px;border-radius:4px;">HITL Gateway (SQS FIFO + Step Functions)</code>) when <code style="color:#A371F7;background:#161B22;padding:1px 5px;border-radius:4px;">P(Risk) &gt;= τ_op</code> OR retrieval faithfulness <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">&lt; 0.90</code>**, where <code style="color:#A371F7;background:#161B22;padding:1px 5px;border-radius:4px;">τ_op</code> defaults to <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">0.18</code> per D-1 and is tenant-configurable.


<div style="background-color:#0D1117; border:1px solid #30363D; border-left:4px solid #F85149; border-radius:8px; padding:16px; margin-top:12px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
<h3 style="color:#F85149; border-left:4px solid #F85149; padding-left:10px; margin-top:0; margin-bottom:10px; font-size:16px;">🟥 3.3.3 Separation of Complexity Routing (L6a) from Financial-Crime Risk Classification (L6b)</h3><p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:10px;">Earlier drafts allowed one score to serve two purposes. These are different decisions and are independently governed:</p>  <table style="width:100%; border-collapse:collapse; font-size:13px; color:#C9D1D9; line-height:1.5; margin-bottom:12px;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;"><th style="width:20%; text-align:left; padding:9px; color:#F85149; font-weight:700;">Component</th><th style="width:34%; text-align:left; padding:9px; color:#F85149; font-weight:700;">Question answered</th><th style="width:18%; text-align:left; padding:9px; color:#F85149; font-weight:700;">Output</th><th style="width:28%; text-align:left; padding:9px; color:#F85149; font-weight:700;">Governance</th></tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;"><strong style="color:#A371F7;">L6a Complexity Router</strong></td><td style="padding:9px;">Which model or processing tier should handle this request (Tier 0 / 1 / 2)?</td><td style="padding:9px;">Tier assignment, token budget</td><td style="padding:9px;">Model PM + AI Platform; evaluated on cost, latency, and under-routing rate (&sect;3.5)</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;"><strong style="color:#F85149;">L6b Financial-Crime Risk Classifier</strong></td><td style="padding:9px;">Is the underlying financial activity sufficiently risky to require escalation or human review?</td><td style="padding:9px;">Calibrated risk probability and reason codes</td><td style="padding:9px;">Independent MRM and BSA/AML approval; own model card, calibration (ECE), FNR/CI reporting, and change control</td></tr>
    </tbody>
  </table><ul style="color:#C9D1D9; font-size:13.5px; line-height:1.6; margin:0 0 8px 0; padding-left:20px;">
    <li style="margin-bottom:5px;"><strong style="color:#F85149;">Invariant:</strong> a complexity score must never be used as a substitute for a financial-crime risk assessment. A request that is &ldquo;simple&rdquo; may still be high-risk, and the risk decision is taken from L6b (plus deterministic rules), never inferred from the tier.</li>
    <li style="margin-bottom:5px;"><strong style="color:#F85149;">Sanctions:</strong> sanctions-related alerts are never auto-cleared solely because a probabilistic model assigns a low risk score. Sanctions-proximity features and deterministic list matches force escalation (consistent with Table 9.1).</li>
    <li style="margin-bottom:5px;"><strong style="color:#58A6FF;">Implementation:</strong> L6a and L6b may share the in-process ONNX runtime, but they are separate artifacts with separate registry entries, thresholds, approvers, and rollback paths.</li>
    </ul>
  <div style="background-color:#161B22;  padding:10px 14px; margin:10px 0 12px 0; font-size:12.5px; color:#C9D1D9; line-height:1.55;">
  <strong style="color:#D29922;">Threshold Governance Note (Open Decision D-1 &amp; Unvalidated 15:1 Loss Assumption):</strong> <code style="color:#58A6FF;">P = 0.18</code> (referenced in &sect;3.3.1 Three-Band Policy &amp; &sect;8.2) is a proposed capacity-planning operating point (implied ~4.6:1 FN-to-FP loss ratio) and is <strong>not</strong> an approved regulatory risk boundary. Under the unvalidated PO planning asymmetric loss ratio of <code style="color:#D29922;">C_FN : C_FP = 15:1</code> (<code style="color:#D29922;">$93.75</code> implied penalty per FN vs. <code style="color:#58A6FF;">$6.25</code> per FP escalation; pending Stage 1 MRM &amp; BSA Officer calibration), the theoretical cutoff is <code style="color:#58A6FF;">P = 0.0625</code>. Final production thresholds per alert class require MRM sign-off using Stage 1 Dark Shadow ROC/PR curves. <strong>Hard Non-Delegable Guardrail:</strong> Confirmed OFAC/sanctions hits, PEP matches, active law-enforcement subpoenas, and SAR filing decisions are <em>strictly prohibited</em> from Band 1 auto-clearance at any score.
</div>

  
  <h3 style="color:#F85149; border-left:4px solid #F85149; padding-left:10px; margin-top:0; margin-bottom:10px; font-size:16px;">🟥 3.3.4 Decision D-1 &mdash; Status, Required Evidence &amp; Exit Criteria</h3><p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:10px;">Status: <strong style="color:#D29922;">OPEN</strong>. The asymmetric-risk framework is retained. The value <code style="color:#D29922; background:#161B22; padding:1px 5px; border-radius:4px;">0.18</code> is a <strong style="color:#D29922;">proposed capacity-constrained operating hypothesis</strong> and is <em>not</em> described anywhere in this document as a validated safety threshold.</p>  <table style="width:100%; border-collapse:collapse; font-size:13px; color:#C9D1D9; line-height:1.5; margin-bottom:12px;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;"><th style="width:26%; text-align:left; padding:9px; color:#F85149; font-weight:700;">Item</th><th style="width:74%; text-align:left; padding:9px; color:#F85149; font-weight:700;">Treatment in v1.0.7</th></tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;">Theoretical decision boundary</td><td style="padding:9px;"><code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">&tau;* = 1 / (1 + 15) = 0.0625</code> under the stated simplified loss model (L<sub>FN</sub> = 15, L<sub>FP</sub> = 1). Retained.</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;">Proposed operating hypothesis</td><td style="padding:9px;"><code style="color:#D29922; background:#161B22; padding:1px 5px; border-radius:4px;">&tau;<sub>op</sub> = 0.18</code> &mdash; capacity-driven. At P = 0.18, expected loss of auto-clearing is 15 &times; 0.18 = 2.70 versus 1 &times; 0.82 = 0.82 for escalating (about 3.3&times; worse).</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;">Implied loss ratio</td><td style="padding:9px;">A boundary of 0.18 is optimal only if L<sub>FN</sub>/L<sub>FP</sub> &asymp; 1/0.18 &minus; 1 &asymp; 4.6, not 15. MRM must either justify the lower implied ratio or accept the additional false-negative exposure explicitly.</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;">Approval</td><td style="padding:9px;">Independent MRM (second line) <em>and</em> BSA/AML Officer approval are both required before production use.</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;">Empirical evidence</td><td style="padding:9px;">Observed FNR with confidence bounds at every proposed threshold, using the cohort sizes in &sect;3.8.3; calibration (reliability curve, ECE) reported per release.</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;">Tenant tuning</td><td style="padding:9px;">Tenants may tighten toward 0.0625 via AppConfig; loosening above the approved value requires re-approval.</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;">Exit criteria</td><td style="padding:9px;">D-1 may be marked resolved only when all of the above are evidenced and signed. Sections 3.3.2 and 13.4 use the same status.</td></tr>
    </tbody>
  </table>
</div>
<p style="color:#C9D1D9; font-size:13px; line-height:1.55; margin-top:8px;"><strong style="color:#D29922;">Capacity vs. Risk Optimum Clarification (Open Decision D-1):</strong> Because the 15:1 FN-to-FP cost ratio yields a theoretical Bayes cutoff of <code>P = 0.0625</code>, the proposed <code>P = 0.18</code> operating threshold represents a <em>capacity-constrained staffing hypothesis</em> (~4.6:1 implied ratio) rather than a cost-optimal risk boundary. Final production cutoffs per alert class must be selected from empirical Stage 1 Dark Shadow ROC/PR curves and signed off jointly by MRM and BSA/AML Compliance (<code>D-1</code>).</p>


<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-bottom:14px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#A371F7; border-left:4px solid #A371F7; padding-left:10px; margin-top:0; margin-bottom:10px; font-size:16px;">🟪 3.4 Model Selection Scorecard, Prompt Versioning &amp; Lifecycle Governance</h3>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin:0;">
    Because managed foundation models evolve rapidly and silent prompt edits can alter compliance behavior overnight, <strong style="color:#58A6FF;">Hermes AI OS</strong> treats system prompts, JSON output schemas, and routing weights as immutable, version-controlled artifacts inside <strong style="color:#58A6FF;">SageMaker Model Registry (Layer 14)</strong> and <strong style="color:#58A6FF;">AWS AppConfig</strong>—requiring shadow validation (<strong style="color:#3FB950;">Profile C</strong>) and dual PM/MRM sign-off prior to production promotion or legacy model retirement.
  </p>
</div>


Model choice is a product decision with explicit, weighted criteria — not a benchmark-leaderboard lookup. Each candidate per tier is scored on the **same Golden Dataset** and the same cost model.

<h4 style="color:#A371F7; margin-top:12px; margin-bottom:8px; font-size:14.5px;">📋 Table 3.4-A &mdash; Weighted Foundation Model Selection &amp; Promotion Scorecard</h4>
<p style="color:#C9D1D9; font-size:13px; line-height:1.55; margin-top:4px; margin-bottom:10px;">
  Evaluates candidate <strong style="color:#58A6FF;">Amazon Bedrock</strong> foundation models across six weighted governance dimensions—prioritizing grounded faithfulness (<strong style="color:#A371F7;">30%</strong>) and high-risk recall (<strong style="color:#A371F7;">20%</strong>) ahead of raw token cost (<strong style="color:#3FB950;">20%</strong>) and P95 latency (<strong style="color:#D29922;">15%</strong>) so no low-cost model can be promoted if it compromises compliance accuracy:
</p>


| <span style="color:#A371F7;">Criterion</span> | <span style="color:#3FB950;">Proposed Weight</span> | How It Is Measured |
| :--- | :---: | :--- |
| <span style="color:#A371F7;font-weight:700;"><span style="color:#A371F7;font-weight:700;">Task accuracy on Golden Set</span> (faithfulness, recall on edge cases)</span> | <span style="color:#3FB950;font-weight:400;"><strong style="color:#3FB950;">30%</strong></span> | Bedrock Model Evaluation, per-slice (§4.1) |
| <span style="color:#A371F7;font-weight:700;"><span style="color:#A371F7;font-weight:700;">Safety & adversarial robustness</span> (injection block rate, PII leakage)</span> | <span style="color:#3FB950;font-weight:400;"><strong style="color:#3FB950;">20%</strong></span> | Adversarial + cross-tenant slices; must be <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">100%</code> / <code style="color:#F85149;background:#161B22;padding:1px 5px;border-radius:4px;">0.00%</code> or the candidate is disqualified |
| <span style="color:#A371F7;font-weight:700;"><span style="color:#A371F7;font-weight:700;">Unit cost</span> (USD per 1K requests at measured token counts)</span> | <span style="color:#3FB950;font-weight:400;"><strong style="color:#3FB950;">20%</strong></span> | Cost-per-1K calculator fed by CloudWatch token metrics |
| <span style="color:#A371F7;font-weight:700;"><span style="color:#A371F7;font-weight:700;">P95 latency</span> under representative load</span> | <span style="color:#3FB950;font-weight:400;"><strong style="color:#3FB950;">15%</strong></span> | Load test via X-Ray / CloudWatch |
| <span style="color:#A371F7;font-weight:700;"><span style="color:#A371F7;font-weight:700;">Operational fit</span> (Bedrock regional availability, quota, Guardrails compatibility, deprecation runway)</span> | <span style="color:#3FB950;font-weight:400;"><strong style="color:#3FB950;">10%</strong></span> | Bedrock model catalog + service quotas review |
| <span style="color:#A371F7;font-weight:700;"><span style="color:#A371F7;font-weight:700;">Vendor & contractual posture</span> (data-use terms, indemnification, SLAs)</span> | <span style="color:#3FB950;font-weight:400;"><strong style="color:#3FB950;">5%</strong></span> | Legal / procurement checklist |

```text
Candidate Score = Σ (weight_i × normalized_score_i)      subject to HARD GATES:
  Faithfulness ≥ 0.90  AND  Adversarial block = 100%  AND  PII/tenant leakage = 0.00%
A candidate failing any hard gate is excluded regardless of weighted score.
```

> Candidate pools per tier (examples, to be re-validated against the current Bedrock catalog at build time): **Tier 1** — Amazon Nova Micro, Claude Haiku class; **Tier 2** — Claude Sonnet class, Amazon Nova Pro. Model identifiers shown in §8 are illustrative placeholders and must be pinned to currently available Bedrock model IDs.


The router (L6) is itself a model and needs a product lifecycle. <!--This is the main **MLA-C02-aligned** surface of the product.-->
<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-bottom:14px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#A371F7; border-left:4px solid #A371F7; padding-left:10px; margin-top:0; margin-bottom:10px; font-size:16px;">🟪 3.5 Router Lifecycle: Training Data, Calibration &amp; Drift Governance</h3>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:12px;">
     <strong style="color:#A371F7;">Layer 6 (Predictive Complexity Router)</strong> directly governs both unit-cost savings and false-negative risk, its ONNX classifier and probability calibration curves are managed as regulated ML artifacts under <strong style="color:#3FB950;">SR 11-7</strong>—enforcing strict training data lineage, Platt/isotonic probability calibration, and automated drift rollbacks:
  </p> <br>
<div style="background-color:#161B22; border:1px solid #30363D; border-left:4px solid #A371F7; border-radius:6px; padding:12px 16px; margin-top:10px; margin-bottom:16px; color:#C9D1D9; font-size:13px; line-height:1.6; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <strong style="color:#A371F7;">Router Training Corpus vs. Golden Evaluation Set Separation (Section 3.5 Invariant):</strong> To prevent overfitting and boundary noise from small-sample LLM runs, the <code style="color:#A371F7; background:#0D1117; padding:1px 5px; border-radius:4px;">N = 1,500</code> Golden Dataset (&sect;4.1) is reserved <strong>strictly as an immutable evaluation and CI release-gating benchmark</strong>—never used for model training. Instead, the <strong style="color:#58A6FF;">Layer 6 ONNX Complexity &amp; Risk Router</strong> is trained and Platt/isotonic-calibrated during Stage 1 Dark Shadow (&sect;10.2) on <code style="color:#3FB950; background:#0D1117; padding:1px 5px; border-radius:4px;">N &ge; 10,000&ndash;50,000</code> historical closed bank alert logs paired with ground-truth <strong style="color:#D29922;">L16 HITL Gateway</strong> investigator dispositions (using 3-run majority consensus labels on boundary cases to eliminate single-run LLM variance and achieve <code style="color:#3FB950;">ECE &lt; 0.03</code>).
</div>



  <h4 style="color:#A371F7; margin-top:0; margin-bottom:0; font-size:14.5px;">📋 Table 3.5-A &mdash; Predictive Complexity Router MLOps &amp; Drift Governance Specification</h4>
</div>
<p style="color:#C9D1D9; font-size:13px; line-height:1.55; margin-top:4px; margin-bottom:10px;">
  Defines the end-to-end MLOps controls for <strong style="color:#A371F7;">Layer 6 (ONNX Complexity Classifier)</strong>—governing feature engineering inputs, out-of-time validation splits, Platt/isotonic probability calibration, and automated rollback triggers when production traffic drifts from baseline distributions:
</p>

| <span style="color:#A371F7;">Lifecycle Stage</span> | Product Requirement | <span style="color:#58A6FF;">AWS Mechanism</span> |
| :--- | :--- | :--- |
| <span style="color:#A371F7;font-weight:700;"><span style="color:#A371F7;font-weight:700;">Labeling & ground truth</span></span> | Tier labels come from an *oracle run*: Train & Platt/isotonic-calibrate Layer 6 ONNX router on N >= 10,000–50,000 historical closed bank alert logs + HITL dispositions (3-run majority consensus labels), keeping the N = 1,500 Golden Set strictly locked as an immutable evaluation benchmark. | <span style="color:#58A6FF;font-weight:400;">Bedrock Model Evaluation + <strong style="color:#58A6FF;">L16 HITL Gateway</strong> output to S3</span> |
| <span style="color:#A371F7;font-weight:700;"><span style="color:#A371F7;font-weight:700;">Training & packaging</span></span> | Train a small classifier, export to ONNX, register with lineage (data snapshot, code hash, metrics). | <span style="color:#58A6FF;font-weight:400;"><strong style="color:#58A6FF;">SageMaker Training / Pipelines</strong> + **Model Registry**</span> |
| <span style="color:#A371F7;font-weight:700;"><span style="color:#A371F7;font-weight:700;">Calibration</span></span> | Risk output must be probability-calibrated; publish reliability curve and ECE per release. | <span style="color:#58A6FF;font-weight:400;">SageMaker Processing job; report stored per model version</span> |
| <span style="color:#A371F7;font-weight:700;"><span style="color:#A371F7;font-weight:700;">Cold start</span></span> | Until the labeled set reaches a minimum size (proposed <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">N &gt;= 500</code>), default all non-STP traffic to **Tier 2** (safety over savings). | <span style="color:#58A6FF;font-weight:400;">AppConfig feature flag</span> |
| <span style="color:#A371F7;font-weight:700;"><span style="color:#A371F7;font-weight:700;">Drift & decay monitoring</span></span> | Monitor input-feature drift, tier-mix drift, and under-routing rate; alarm on breach. | <span style="color:#58A6FF;font-weight:400;"><strong style="color:#58A6FF;">SageMaker Model Monitor</strong> + **CloudWatch** alarms</span> |
| <span style="color:#A371F7;font-weight:700;"><span style="color:#A371F7;font-weight:700;">Retraining trigger</span></span> | Retrain on drift alarm, on a new regulation/policy corpus, or quarterly; every retrain re-enters the §4.2 release gates. | <span style="color:#58A6FF;font-weight:400;"><strong style="color:#58A6FF;">SageMaker Pipelines</strong> + **EventBridge** schedule</span> |
| <span style="color:#A371F7;font-weight:700;"><span style="color:#A371F7;font-weight:700;">Failure mode</span></span> | Router timeout <code style="color:#D29922;background:#161B22;padding:1px 5px;border-radius:4px;">&gt; 50 ms</code> fails safe to Tier 2 + Guardrails (see §7.2). | <span style="color:#58A6FF;font-weight:400;">Step Functions timeout + fallback state</span> |

<h3 style="color:#A371F7;border-left:4px solid #A371F7;padding-left:10px;">🟪 3.6 Model & Prompt Lifecycle Governance <em></em></h3>

Every model, prompt template, and routing-weight set moves through a single promotion state machine, recorded in the L14 registry and the L19 ledger.

```mermaid
%%{init: {"theme":"dark","themeVariables":{"background":"#0D1117","primaryColor":"#161B22","primaryTextColor":"#E6EDF3","lineColor":"#8B949E","fontFamily":"Segoe UI, sans-serif"}}}%%
stateDiagram-v2
    [*] --> Draft
    Draft --> Candidate: Registered with model card and lineage
    Candidate --> Shadow: Passes Golden Gate (offline)
    Candidate --> Rejected: Fails gate
    Shadow --> Canary: 72h shadow parity
    Shadow --> Rejected: Regression over 1.5% or any leak
    Canary --> Production: 10% (24h) -> 25% (24h) -> 50% (24h) -> 100% traffic shift
    Canary --> Rollback: SLA breach
    Production --> Deprecated: Provider EOL notice or superseded
    Rollback --> Candidate: Root cause fixed
    Deprecated --> [*]
    Rejected --> [*]

    classDef blue fill:#0D2A4A,stroke:#58A6FF,color:#E6EDF3;
    classDef purple fill:#2A1A4D,stroke:#A371F7,color:#E6EDF3;
    classDef green fill:#0F2E1A,stroke:#3FB950,color:#E6EDF3;
    classDef amber fill:#3A2A08,stroke:#D29922,color:#E6EDF3;
    classDef red fill:#3D1214,stroke:#F85149,color:#E6EDF3;
    class Draft,Candidate blue;
    class Shadow purple;
    class Canary amber;
    class Production green;
    class Rejected,Rollback red;
    class Deprecated amber;
```

<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-bottom:12px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
 
 
  <h4 style="color:#A371F7; margin-top:0; margin-bottom:0; font-size:14.5px;">📋 Table 3.6-A &mdash; Model, Prompt &amp; Schema Change-Control Lifecycle Matrix</h4>

   <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:12px;">
    In regulated banking environments, silent prompt modifications or unannounced foundation model updates constitute unauthorized model changes under <strong style="color:#3FB950;">SR 11-7</strong>. <strong style="color:#58A6FF;">Hermes AI OS</strong> enforces immutable artifact versioning across prompts, schemas, and Bedrock model IDs inside <strong style="color:#58A6FF;">Amazon SageMaker Model Registry (Layer 14)</strong> and <strong style="color:#58A6FF;">AWS AppConfig</strong>:
  </p>
</div>

| <span style="color:#A371F7;">Governance Artifact</span> | Requirement |
| :--- | :--- |
| <span style="color:#A371F7;font-weight:700;"><span style="color:#A371F7;font-weight:700;">Model card</span></span> | Per registered model: intended use, tier, training/eval data lineage, per-slice metrics, known limitations, calibration report, approver. Stored in SageMaker Model Registry. |
| <span style="color:#A371F7;font-weight:700;"><span style="color:#A371F7;font-weight:700;">Prompt versioning</span></span> | Prompt templates are immutable, semver-tagged (e.g. <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">aml-triage-v1.0.7</code>) and referenced in every audit record (§6.2). Changing a prompt is a model change and re-runs §4.2 gates. |
| <span style="color:#A371F7;font-weight:700;"><span style="color:#A371F7;font-weight:700;">Deprecation runway</span></span> | Foundation-model providers retire versions. A deprecation notice opens a tracked work item; the replacement must reach **Shadow** before the retirement date. Never run a production tier on a model without a documented successor. |
| <span style="color:#A371F7;font-weight:700;"><span style="color:#A371F7;font-weight:700;">Change classification</span></span> | **Major** (new model family / tier boundary) → full gate + MRM sign-off. **Minor** (prompt text, chunking, thresholds) → full automated gate, MRM notified. **Patch** (config only) → automated smoke eval. |

<div style="background-color:#161B22; border:1px solid #30363D; border-left:4px solid #A371F7; border-radius:6px; padding:12px 16px; margin-top:10px; margin-bottom:18px; color:#C9D1D9; font-size:13px; line-height:1.6;">
  <strong style="color:#A371F7;">Executive Inference (Section 3.6):</strong> Treating system prompts and routing thresholds with the exact same change-control rigor as production software code eliminates &ldquo;prompt drift&rdquo; in production. Every decision logged in <strong style="color:#58A6FF;">S3 Object Lock (Layer 19)</strong> records the exact <code style="color:#A371F7; background:#0D1117; padding:1px 5px; border-radius:4px;">prompt_version_sha</code> and <code style="color:#58A6FF; background:#0D1117; padding:1px 5px; border-radius:4px;">bedrock_model_arn</code>, giving regulators point-in-time reproducibility for any historical compliance decision.
</div>

<div style="background-color:#161B22; border-left:4px solid #58A6FF; padding:12px 16px; margin:14px 0; border-radius:4px; font-size:13px; color:#C9D1D9; line-height:1.6;">
  <strong style="color:#58A6FF;">Normative Amendment CR-4 (§3.6, §3.6.2 &amp; §7.1 Unified Canary Progression):</strong>
  Standardizes all canary rollout passages across <code style="color:#79C0FF;">§3.6</code>, <code style="color:#79C0FF;">§3.6.2</code>, <code style="color:#79C0FF;">§7.1</code>, and <code style="color:#79C0FF;">§10</code> on a single progressive traffic ladder: <strong style="color:#F0F6FC;">10% ([Proposed: 24h min dwell]) &rarr; 25% ([Proposed: 24h min dwell]) &rarr; 50% ([Proposed: 24h min dwell]) &rarr; 100%</strong> (72h minimum total soak), bound to automated AWS AppConfig rollback on all 5 <strong style="color:#F0F6FC;">Table 7.1-A</strong> breach thresholds (HTTP 5xx &gt; 0.50%, P95 latency breach across 2 &times; 15m windows [&gt; 450 ms Profile A; &gt; 2.5 s Profile B], L18 faithfulness &lt; 0.90 on &gt; 5% samples, Guardrail over-redaction &gt; 2.0%, and blended token spend &gt; 20% above baseline).
</div>


<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-top:14px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#A371F7; border-left:4px solid #A371F7; padding-left:10px; margin-top:0; margin-bottom:10px; font-size:16px;">🟪 3.6.1 Mandatory SR 11-7 Model Card Schema (SageMaker Model Registry)</h3>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:12px;">
    No foundation model ARN, ONNX complexity classifier, or system prompt version may transition to <code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">Approved</code> status inside <strong style="color:#58A6FF;">Amazon SageMaker Model Registry (Layer 14)</strong> without a complete, version-locked <strong style="color:#A371F7;">SR 11-7 Model Card</strong> containing all nine mandatory governance fields below:
  </p>
  <h4 style="color:#A371F7; margin-top:0; margin-bottom:6px; font-size:14.5px;">📋 Table 3.6.1-A &mdash; Mandatory Model Card Template &amp; MRM Attestation Requirements</h4>
  <p style="color:#C9D1D9; font-size:13px; line-height:1.55; margin-top:0; margin-bottom:10px;">
    Specifies the nine required metadata, validation, fairness, calibration, and lifecycle fields enforced programmatically before CI/CD release promotion and archived alongside 7-year WORM audit records:
  </p>
  <table style="width:100%; border-collapse:collapse; font-size:13px; color:#C9D1D9; line-height:1.5;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;">
        <th style="width:20%; text-align:left; padding:9px; color:#A371F7; font-weight:700;">Model Card Field</th>
        <th style="width:36%; text-align:left; padding:9px; color:#E6EDF3; font-weight:700;">SR 11-7 Governance Purpose</th>
        <th style="width:28%; text-align:left; padding:9px; color:#3FB950; font-weight:700;">Required Artifact / Schema Entry</th>
        <th style="width:16%; text-align:left; padding:9px; color:#58A6FF; font-weight:700;">Attestation Owner</th>
      </tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:9px; color:#58A6FF; font-weight:700;">1. Intended Use</td>
        <td style="padding:9px;">Binds the model strictly to approved workload profiles (<code style="color:#58A6FF;">PROFILE_A | B | C</code>) and banking domains.</td>
        <td style="padding:9px;">Explicit profile &amp; domain allow-list (e.g., AML triage, SAR drafting).</td>
        <td style="padding:9px;">Model PM</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="padding:9px; color:#F85149; font-weight:700;">2. Prohibited Use</td>
        <td style="padding:9px;">Prevents unauthorized out-of-scope deployment (e.g., autonomous SAR filing or credit underwriting).</td>
        <td style="padding:9px;">Hard boundary list enforced via OPA policy &amp; IAM tags.</td>
        <td style="padding:9px;">MRM / Legal</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:9px; color:#58A6FF; font-weight:700;">3. Regulatory Scope</td>
        <td style="padding:9px;">Maps model decisions to applicable supervisory obligations and geographic residency rules.</td>
        <td style="padding:9px;">SR 11-7, BSA/AML, OFAC, SEC 17a-4(f), and approved AWS Region list.</td>
        <td style="padding:9px;">Compliance Officer</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="padding:9px; color:#58A6FF; font-weight:700;">4. Training Date</td>
        <td style="padding:9px;">Establishes exact training/knowledge cutoff date for the ONNX router or Bedrock base model.</td>
        <td style="padding:9px;">ISO-8601 timestamp + training dataset SHA-256 hash.</td>
        <td style="padding:9px;">ML Engineering</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:9px; color:#3FB950; font-weight:700;">5. Evaluation Date</td>
        <td style="padding:9px;">Proves the candidate passed all <code style="color:#A371F7;">N=1,500</code> CI release gates prior to promotion.</td>
        <td style="padding:9px;">ISO-8601 timestamp + Bedrock Eval run ID (<code style="color:#3FB950;">Faithfulness &gt;= 0.90</code>).</td>
        <td style="padding:9px;">Model PM / CI</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="padding:9px; color:#A371F7; font-weight:700;">6. Fairness Review</td>
        <td style="padding:9px;">Verifies non-discriminatory alert escalation rates across geographic corridors and entity types.</td>
        <td style="padding:9px;"><strong style="color:#58A6FF;">SageMaker Clarify</strong> disparity report &amp; false-positive parity check.</td>
        <td style="padding:9px;">MRM / Fair Banking</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:9px; color:#D29922; font-weight:700;">7. Calibration Report</td>
        <td style="padding:9px;">Validates predicted risk probabilities against empirical outcomes at the <code style="color:#D29922;">P = 0.18</code> cutoff.</td>
        <td style="padding:9px;">Reliability diagram, <code style="color:#3FB950;">ECE &lt; 0.03</code>, and 95% bootstrap CIs (&sect;4.1.1).</td>
        <td style="padding:9px;">Model PM / MRM</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="padding:9px; color:#D29922; font-weight:700;">8. Drift History</td>
        <td style="padding:9px;">Maintains a running audit trail of feature PSI, ECE shift, and HITL analyst override trends.</td>
        <td style="padding:9px;">Linked <strong style="color:#58A6FF;">SageMaker Model Monitor</strong> timeline &amp; rollback events.</td>
        <td style="padding:9px;">Platform SRE</td>
      </tr>
      <tr style="vertical-align:top;">
        <td style="padding:9px; color:#F85149; font-weight:700;">9. Retirement Date</td>
        <td style="padding:9px;">Enforces scheduled model sunsetting and vendor deprecation runway cutovers.</td>
        <td style="padding:9px;">Mandatory sunset date + pre-qualified fallback model ARN.</td>
        <td style="padding:9px;">Model PM</td>
      </tr>
    </tbody>
  </table>
</div>

<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-top:14px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#F85149; border-left:4px solid #F85149; padding-left:10px; margin-top:0; margin-bottom:10px; font-size:16px;">🟥 3.6.2 Formal Model Retirement &amp; Decommissioning Policy (SR 11-7)</h3>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:12px;">
    Decommissioning an active foundation model ARN, ONNX complexity classifier, or system prompt version without controlled cutover risks broken audit replay and sudden decision drift. <strong style="color:#58A6FF;">Hermes AI OS</strong> enforces a mandatory <strong style="color:#F85149;">Four-Stage Model Retirement Protocol</strong> governed via <strong style="color:#58A6FF;">Amazon SageMaker Model Registry (Layer 14)</strong> and <strong style="color:#58A6FF;">AWS AppConfig</strong>:
  </p>
  <h4 style="color:#F85149; margin-top:0; margin-bottom:6px; font-size:14.5px;">📋 Table 3.6.2-A &mdash; Model Sunsetting Triggers, 90-Day Cutover Runway &amp; Archive Retention Rules</h4>
  <p style="color:#C9D1D9; font-size:13px; line-height:1.55; margin-top:0; margin-bottom:10px;">
    Defines mandatory retirement triggers, phased traffic-drain milestones, dual-custody sign-off gates, and regulatory preservation requirements (7-year default, per record category) for retired models:
  </p>
  <table style="width:100%; border-collapse:collapse; font-size:13px; color:#C9D1D9; line-height:1.5; margin-bottom:12px;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;">
        <th style="width:22%; text-align:left; padding:9px; color:#F85149; font-weight:700;">Retirement Stage</th>
        <th style="width:18%; text-align:center; padding:9px; color:#D29922; font-weight:700;">Runway Window</th>
        <th style="width:42%; text-align:left; padding:9px; color:#E6EDF3; font-weight:700;">Mandatory Governance &amp; Engineering Actions</th>
        <th style="width:18%; text-align:left; padding:9px; color:#3FB950; font-weight:700;">Sign-Off Gate</th>
      </tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:9px; color:#D29922; font-weight:700;">1. Deprecation Notice &amp; Replacement Qualification</td>
        <td style="text-align:center; padding:9px; color:#D29922; font-weight:700; font-family:monospace;">T &minus; 90 Days<br><span style="font-size:11px; color:#8B949E;">(Or Emergency SEV-2)</span></td>
        <td style="padding:9px;">Triggered by AWS Bedrock EOL notice, <code style="color:#F85149;">ECE &gt; 0.05</code> drift, or superior scorecard model (&sect;3.4). Replacement model ARN must pass full <code style="color:#A371F7;">N=1,500</code> CI gates and complete 9-field Model Card (&sect;3.6.1).</td>
        <td style="padding:9px;">Model PM + MRM Lead</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="padding:9px; color:#58A6FF; font-weight:700;">2. Parallel Shadow &amp; Weighted Canary Drain</td>
        <td style="text-align:center; padding:9px; color:#58A6FF; font-weight:700; font-family:monospace;">T &minus; 45 to T &minus; 15 Days</td>
        <td style="padding:9px;">Runs replacement model in <strong style="color:#3FB950;">Profile C</strong> shadow replay (14 days), followed by weighted <strong style="color:#58A6FF;">AppConfig</strong> traffic shift (<code style="color:#58A6FF;">10% (24h) &rarr; 25% (24h) &rarr; 50% (24h) &rarr; 100%</code>) verifying parity on <code style="color:#3FB950;">SAVR &gt;= 78%</code> and <code style="color:#D29922;">P = 0.18</code> recall.</td>
        <td style="padding:9px;">Platform SRE + Model PM</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:9px; color:#F85149; font-weight:700;">3. Registry Lock &amp; Endpoint Revocation</td>
        <td style="text-align:center; padding:9px; color:#F85149; font-weight:700; font-family:monospace;">T &minus; 0 (Cutover)</td>
        <td style="padding:9px;">Transitions legacy model status to <code style="color:#F85149;">Retired / Blocked</code> in <strong style="color:#58A6FF;">SageMaker Model Registry</strong>, adds ARN to <strong style="color:#58A6FF;">AppConfig</strong> deny-list, and tears down dedicated In-Process ONNX (ECS Fargate) + SageMaker Model Registry instances.</td>
        <td style="padding:9px;">Cloud Security + Platform</td>
      </tr>
      <tr style="background-color:#161B2244; vertical-align:top;">
        <td style="padding:9px; color:#3FB950; font-weight:700;">4. 7-Year Forensic Archive Preservation</td>
        <td style="text-align:center; padding:9px; color:#3FB950; font-weight:700; font-family:monospace;">T + 7 Years</td>
        <td style="padding:9px;">Preserves retired Model Card, prompt SHA-256 artifacts, and golden-set evaluation scorecards in <strong style="color:#58A6FF;">S3 Object Lock (Compliance Mode)</strong> so historical decisions remain 100% auditable.</td>
        <td style="padding:9px;">Compliance / MRM</td>
      </tr>
    </tbody>
  </table>
</div>

<div style="background-color:#161B22; border-left:4px solid #58A6FF; padding:12px 16px; margin:14px 0; border-radius:4px; font-size:13px; color:#C9D1D9; line-height:1.6;">
  <strong style="color:#58A6FF;">Normative Amendment CR-4 (§3.6, §3.6.2 &amp; §7.1 Unified Canary Progression):</strong>
  Standardizes all canary rollout passages across <code style="color:#79C0FF;">§3.6</code>, <code style="color:#79C0FF;">§3.6.2</code>, <code style="color:#79C0FF;">§7.1</code>, and <code style="color:#79C0FF;">§10</code> on a single progressive traffic ladder: <strong style="color:#F0F6FC;">10% ([Proposed: 24h min dwell]) &rarr; 25% ([Proposed: 24h min dwell]) &rarr; 50% ([Proposed: 24h min dwell]) &rarr; 100%</strong> (72h minimum total soak), bound to automated AWS AppConfig rollback on all 5 <strong style="color:#F0F6FC;">Table 7.1-A</strong> breach thresholds (HTTP 5xx &gt; 0.50%, P95 latency breach across 2 &times; 15m windows [&gt; 450 ms Profile A; &gt; 2.5 s Profile B], L18 faithfulness &lt; 0.90 on &gt; 5% samples, Guardrail over-redaction &gt; 2.0%, and blended token spend &gt; 20% above baseline).
</div>


<h3 style="color:#A371F7;border-left:4px solid #A371F7;padding-left:10px;">🟪 3.7 Cost Governance & Capacity Strategy <em></em></h3>
<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-bottom:12px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">

  
  <h4 style="color:#3FB950; margin-top:0; margin-bottom:0; font-size:14.5px;">📋 Table 3.7-A &mdash; Multi-Tenant Capacity Allocation &amp; FinOps Guardrail Controls</h4>

  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:12px;">
    To guarantee predictable unit economics during peak wire-clearing windows while preventing runaway token spend from anomalous tenants or agent loops, <strong style="color:#58A6FF;">Hermes AI OS</strong> pairs <strong style="color:#58A6FF;">Amazon Bedrock Provisioned Throughput</strong> (for deterministic Profile A latency) with <strong style="color:#3FB950;">On-Demand</strong> burst capacity, tenant-level token quotas, and automated <strong style="color:#58A6FF;">AWS Budgets</strong> circuit breakers:
  </p>
</div>

| <span style="color:#A371F7;">Lever</span> | Product Rule | <span style="color:#3FB950;">AWS Mechanism</span> |
| :--- | :--- | :--- |
| <span style="color:#A371F7;font-weight:700;"><span style="color:#A371F7;font-weight:700;">Per-tenant token budgets</span></span> | Hard and soft budgets per tenant per day/month; soft limit alerts, hard limit degrades to Tier 1 / queue for non-critical workflows only (never for sanctions screening). | <span style="color:#3FB950;font-weight:400;"><strong style="color:#58A6FF;">AWS Budgets</strong> + CloudWatch metrics + AppConfig</span> |
| <span style="color:#A371F7;font-weight:700;"><span style="color:#A371F7;font-weight:700;">Cost attribution</span></span> | Every request tagged with <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">tenant_id</code>, <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">workflow_type</code>, <code style="color:#A371F7;background:#161B22;padding:1px 5px;border-radius:4px;">tier</code>; monthly chargeback report. | <span style="color:#3FB950;font-weight:400;">Application inference profiles / cost-allocation tags + Cost Explorer</span> |
| <span style="color:#A371F7;font-weight:700;"><span style="color:#A371F7;font-weight:700;">Throughput purchasing</span></span> | Default on-demand. Evaluate provisioned throughput only when sustained Tier 2 utilization makes the committed price lower than on-demand at measured volume (decision made from CloudWatch data, not forecasts). | <span style="color:#3FB950;font-weight:400;">Bedrock provisioned throughput (evaluate)</span> |
| <span style="color:#A371F7;font-weight:700;"><span style="color:#A371F7;font-weight:700;">Offline workloads</span></span> | Profile C replay/eval runs use batch-style inference where available to lower unit cost, since latency is non-blocking. | <span style="color:#3FB950;font-weight:400;">Bedrock batch inference (verify current pricing/regions)</span> |
| <span style="color:#A371F7;font-weight:700;"><span style="color:#A371F7;font-weight:700;">Residency vs. cross-region</span></span> | Cross-region inference profiles can improve availability but may move inference outside the home Region. **Disabled by default for regulated tenants**; any multi-region fallback must be an explicit, approved residency decision (see Risk R-5). | <span style="color:#3FB950;font-weight:400;">Bedrock inference profiles + SCP / endpoint policy</span> |

---

<div style="background-color:#161B22; border:1px solid #30363D; border-left:4px solid #3FB950; border-radius:6px; padding:10px 14px; margin-top:10px; margin-bottom:16px; color:#C9D1D9; font-size:13px; line-height:1.55; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <strong style="color:#3FB950;">Data Residency &amp; Guardrail Profile Boundary (&sect;4.3 / R-5):</strong> General cross-Region model inference profiles remain disabled by default to preserve strict geographic residency. Domestic U.S. tenants may opt into single-country <code style="color:#58A6FF; background:#0D1117; padding:1px 5px; border-radius:4px;">us.guardrail</code> profiles for Standard-tier Contextual Grounding with Legal/InfoSec sign-off, whereas strict single-Region tenants execute in-Region <strong style="color:#A371F7;">Bedrock Judge</strong> evaluation per <strong style="color:#58A6FF;">&sect;4.3</strong>.
</div>

<div style="background-color:#0D1117; border:1px solid #30363D; border-left:4px solid #3FB950; border-radius:8px; padding:16px; margin-top:12px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h4 style="color:#3FB950; margin-top:0; margin-bottom:8px; font-size:14.5px;">🟩 3.7.1 Bedrock Prompt-Cache Prefix Pinning &amp; 5&times; Settlement-Burst Quota Sizing</h4>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:10px;">
    To sustain the <strong style="color:#3FB950;">$1.48 / 1K</strong> blended token budget (&sect;3.2.1) while preventing <code style="color:#F85149;">ThrottlingException</code> failovers during peak institutional settlement windows (e.g., <code style="color:#D29922;">2:00&ndash;5:00 PM EST</code> Fedwire surges), <strong style="color:#58A6FF;">Hermes AI OS</strong> enforces two capacity invariants:
  </p>
  <ul style="color:#C9D1D9; font-size:13.5px; line-height:1.6; margin:0; padding-left:20px;">
    <li style="margin-bottom:6px;"><strong style="color:#58A6FF;">Profile B (Tier 2/3) Deterministic &ge; 4,096-Token Cached Prefix Block (<span style="color:#8B949E; font-weight:400;">Profile A Tier-1 uses a compact &lt; 1,000-token deterministic schema prompt to stay within its &le; 2,000-token total budget, &sect;2.3.1</span>) (Universal Bedrock Checkpoint):</strong> Pins the immutable System Prompt, BSA/OFAC Policy Summary Preamble, and JSON Schema Contract (<code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">&ge; 4,096 tokens</code>, satisfying both the <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">4,096-token</code> minimum for <strong>Claude Haiku 4.5</strong> and the <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">1,024&ndash;2,048-token</code> minimum for <strong>Claude Sonnet (3.5/3.7/4.x)</strong> and <strong>Amazon Nova Micro/Pro</strong>) ahead of dynamic wire/RAG context—targeting <code style="color:#D29922; background:#161B22; padding:1px 5px; border-radius:4px;">&gt; 75%</code> prompt-cache hit rates (<em>unvalidated engineering target, gated on Stage 1 Dark Shadow telemetry &sect;10.2</em>) and up to 90% cached-input token discount on Tier-2/Tier-3 synthesis.
    </li>
    <li><strong style="color:#D29922;"><strong style="color:#58A6FF;">5&times; Peak Settlement Burst Service Quotas:</strong> Pre-provisions <code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">1,000 RPM / 1.5M TPM</code> across Bedrock foundation models in <code>us-east-1</code> (noting that <strong>Cohere Rerank 3.5</strong> carries a <code style="color:#D29922; background:#161B22; padding:1px 5px; border-radius:4px;">250 RPM</code> default AWS Bedrock quota in <code>us-east-1</code>, so its <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">1,000 RPM</code> burst target requires an approved AWS Service Quota increase; multi-AZ overflow to <code>us-west-2</code> gated under <code>D-9</code>) to absorb 3.5&times; Monday-morning batch spikes without HTTP <code>429 ThrottlingException</code>.
</li>
      </ul>
</div>

<div style="background-color:#161B22; border:1px solid #30363D; border-left:4px solid #64DFDF; border-radius:6px; padding:12px 16px; margin:14px 0; color:#C9D1D9; font-size:13px; line-height:1.6;">
  <strong style="color:#64DFDF;">System One Typed Decision Layer &amp; Gate D-10 Boundary:</strong> Runtime traffic routing in Layer 6(<code style="color:#79C0FF; background:#0D1117; padding:1px 5px; border-radius:4px;">predictive_router</code>) remains 100% in-VPC ONNX to preserve zero-egress isolation (<code style="color:#79C0FF;">ADR-03</code>). <strong style="color:#F0F6FC;">Jev</strong> calibrated probability primitives (<code style="color:#64DFDF; background:#0D1117; padding:1px 5px; border-radius:4px;">Choice</code>, <code style="color:#64DFDF; background:#0D1117; padding:1px 5px; border-radius:4px;">Score</code>, <code style="color:#64DFDF; background:#0D1117; padding:1px 5px; border-radius:4px;">Noul</code>) operate immediately as the sub-500ms CI semantic supervisor (<code style="color:#64DFDF;">factory_supervisor/</code>) and are queued under <strong style="color:#F59E0B;">Gate D-10</strong> for post-Release 2.0 evaluation in live HITL queue prioritization once private AWS PrivateLink hosting is available.
</div>


<div style="background-color:#0D1117; border:1px solid #30363D; border-left:4px solid #A371F7; border-radius:8px; padding:16px; margin-top:12px; margin-bottom:20px;font-weight:400;  font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
<h3 style="color:#A371F7; border-left:4px solid #A371F7; padding-left:10px; margin-top:0; margin-bottom:10px; font-size:16px;">🟪 3.8 AI Model Product Management Enhancements &amp; Consolidated Business-Case Model</h3><p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:10px;">This section adds the four model-PM capabilities identified in review (portfolio scorecard, model-level business attribution, evaluation-sample adequacy, and an outcome metric that does not reward autonomy for its own sake) and the consolidated business-case model that reconciles the ROI figures across operating volumes.</p>
</div>
<div style="background-color:#0D1117; border:1px solid #30363D; border-left:4px solid #A371F7; border-radius:8px; padding:16px; margin-top:12px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
<h4 style="color:#A371F7; margin-top:12px; margin-bottom:6px; font-size:14.5px;">3.8.1 Consolidated Business-Case Model (reconciles &sect;1.1.1, &sect;3.2.1 and &sect;3.2.2)</h4>
<p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0;font-weight:400;  margin-bottom:10px;">The v1.0.7 figures are arithmetically sound ($2.01 + $2,350 / 3,000 = $2.79 per 1K core TCO; $2.01 + $2,770 / 3,000 = $2.93 per 1K incl. the $420/mo L16 HITL floor at 3.0M monthly API requests)
 but were presented as if they held at every volume. Platform cost per 1K depends strongly on volume, and the human-review and savings figures depend on assumptions that must be derived from real workflow data. The model below is the single reference for all ROI statements.</p></div>
<h4 style="color:#A371F7; margin-top:12px; margin-bottom:6px; font-size:14.5px;">📋 Table 3.8.1-A &mdash; Required cost and benefit lines</h4>  
<table style="width:100%; border-collapse:collapse; font-size:13px; color:#C9D1D9; line-height:1.5; margin-bottom:12px;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;"><th style="width:28%; text-align:left; padding:9px; color:#A371F7; font-weight:700;">Cost or benefit</th><th style="width:72%; text-align:left; padding:9px; color:#A371F7; font-weight:700;">Required treatment</th></tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;">Model inference</td><td style="padding:9px;">Input and output token cost by model and tier</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;">Routing</td><td style="padding:9px;">Cost by processing tier (Tier 0 / 1 / 2)</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;">Retrieval and reranking</td><td style="padding:9px;">Measured usage, not estimates</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;">Guardrails</td><td style="padding:9px;">Actual invocation counts and context volume (text units)</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;">Infrastructure</td><td style="padding:9px;">Fixed and variable AWS cost, including Layer 16 portal, queues, and Standard-workflow transitions (not in the $2,350 floor)</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;">Human review</td><td style="padding:9px;">Fully loaded analyst cost &divide; measured cases per hour</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;">Analyst productivity</td><td style="padding:9px;">Measured handling-time reduction (the 45% figure is a hypothesis until measured)</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;">Integration</td><td style="padding:9px;">Development and maintenance of core-banking and case-manager integrations</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;">Security and compliance</td><td style="padding:9px;">Operational and audit costs, independent validation</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;">Support</td><td style="padding:9px;">On-call and platform maintenance</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;">Licensing</td><td style="padding:9px;">Software and external data-feed costs (sanctions, adverse media)</td></tr>
    </tbody>
  </table>

<p style="color:#8B949E; font-size:12px; margin-top:4px; margin-bottom:10px;"><em>40%&ndash;60% Savings Scope Clarification:</em> The headline <strong>40%&ndash;60% AI compute cost reduction</strong> reflects full-platform AWS TCO savings at enterprise scale (<code>3.0M req/mo</code>: <code>$2.79&ndash;$3.25 / 1K</code> vs. <code>$4.80&ndash;$7.80 / 1K</code> unrouted LLM baseline = <strong>42%&ndash;64%</strong>), while pure LLM token inference savings equal <strong>69%&ndash;81%</strong> (<code>$1.4815 / 1K</code>) at all volumes; below <code>500K req/mo</code>, the <code>$2,770/mo</code> Multi-AZ fixed floor raises unit TCO (<code>$25.51&ndash;$30.03 / 1K</code> at <code>100K req/mo</code>), where positive ROI is driven by analyst labor deflection (<strong>Table 3.8.1-B</strong>).</p>


  <div style="background-color:#161B22; border-left:4px solid #D29922; padding:10px 14px; margin:10px 0 14px 0; font-size:12.5px; color:#C9D1D9; line-height:1.55;">
  <strong style="color:#D29922;">Analyst Handling-Time &amp; Unit Cost Taxonomy ($75.00/hr Loaded Compliance Analyst, PO-2):</strong><br>
  &bull; <strong style="color:#E6EDF3;">Unit Type 1 &mdash; Routine False-Positive Triage (4 min / $5.00 per FP):</strong> Rapid single-alert disposition of benign rule-engine hits (used for Tier-0 auto-closure time-saved telemetry).<br>
  &bull; <strong style="color:#E6EDF3;">Unit Type 2 &mdash; Blended Alert Triage Benchmark (5 min / $6.25 per alert; 12 cases/hr):</strong> Weighted average across routine and medium-complexity queue alerts (used as the uniform ROI baseline in <strong>Table 3.8.1-B</strong> and <strong>PO-2</strong>).<br>
  &bull; <strong style="color:#E6EDF3;">Unit Type 3 &mdash; Full SAR Investigation &amp; Narrative Packet (45&ndash;60 min / $56.25&ndash;$75.00 per SAR):</strong> Deep multi-transaction tracing, evidence bundling, and FinCEN narrative drafting for confirmed Tier-3 escalations (&le; 22% queue; compressed to 12&ndash;15 min via <em>Hermes-Scribe</em> in Release 1.0).
</div>


<p style="color:#58A6FF; font-weight:400; font-size:14px; margin-top:14px; margin-bottom:6px;">📊 Table 3.8.1-B — Consolidated Enterprise TCO, Net Savings &amp; Payback (Unvalidated PO Planning Scenario)</p>

<p style="font-size:12.5px; font-weight:400; color:#D29922; margin-bottom:6px;"><strong>Workload &amp; Scenario Basis (Unvalidated PO Planning Estimates — Pending Stage 1 Telemetry &amp; FinOps Gate):</strong> <strong>100,000/mo</strong> represents <strong>Release 1.0 / 1.5 Scope</strong> (<em>Hermes-Scribe</em> investigator case drafting/triage); <strong>500,000–3,000,000/mo</strong> represents <strong>Release 2.0 Scope</strong> (<em>Hermes-Guard</em> real-time payment screening). Variable AI + governance cost is <code style="color:#58A6FF;">$2.01 / 1K</code> under Mode A / Standard Guardrails Contextual Grounding on the 12% Tier-2 RAG slice (<code style="color:#8B949E;">$1.4815</code> LLM inference + <code style="color:#8B949E;">$0.53</code> governance; rising to <code style="color:#58A6FF;">$2.13 / 1K</code> if extended across all 20% Tier 2/3, or <code style="color:#58A6FF;">$2.33 / 1K</code> under Mode B when strict single-Region tenants execute an in-Region Bedrock Judge LLM instead of cross-Region Standard Guardrails, &sect;4.3). Fixed infra is <code style="color:#58A6FF;">$2,770/mo</code> (<code style="color:#8B949E;">$2,350</code> core + <code style="color:#8B949E;">$420</code> L16 HITL); SRE/ModelOps support is <code style="color:#58A6FF;">$13,500/mo</code> midpoint ($12K–$15K/mo, PO-3); one-time setup is <code style="color:#58A6FF;">$210,000</code> midpoint ($180K–$240K, PO-3). Remaining human review (<code style="color:#3FB950;">$6.25/case</code>, PO-2) is included on the non-automated share (<strong>50%</strong> Conservative / <strong>22%</strong> Target).</p>

 <table style="width:100%; border-collapse:collapse; font-size:12.5px; color:#C9D1D9; text-align:right; line-height:1.45; margin-bottom:10px;">
  <thead>
    <tr style="border-bottom:2px solid #30363D; background-color:#161B22;">
      <th style="text-align:left; padding:8px; color:#E6EDF3;">Monthly API Volume / Reviewable Alerts (10%)</th>
      <th style="padding:8px; color:#E6EDF3;">100% Manual Alert Baseline ($6.25/alert)</th>
      <th style="padding:8px; color:#58A6FF;">Platform AI + Infra + Ops ($2.01/1K API + $16,270)</th>
      <th style="padding:8px; color:#D29922;">Remaining HITL Labor (50% / 22% Alerts)</th>
      <th style="padding:8px; color:#D29922;">True All-In Run Cost (50% / 22% HITL)</th>
      <th style="padding:8px; color:#3FB950;">Net Monthly Savings — Upper Bound <br> (50% / 78% SAVR)</th>
      <th style="padding:8px; color:#3FB950;">Est. Payback on $210K Setup</th>
    </tr>
  </thead>
  <tbody>
    <tr style="border-bottom:1px solid #21262D;">
      <td style="text-align:left; padding:8px; font-weight:700;">100K API / 10K Alerts</td>
      <td style="padding:8px;">$62,500</td>
      <td style="padding:8px;">$16,471</td>
      <td style="padding:8px;">$31,250 / $13,750</td>
      <td style="padding:8px;">$47,721 / $30,221</td>
      <td style="padding:8px; color:#3FB950; font-weight:700;">$14,779 / $32,279</td>
      <td style="padding:8px;">14.2 mo / 6.5 mo</td>
    </tr>
    <tr style="border-bottom:1px solid #21262D; background-color:#161B2244;">
      <td style="text-align:left; padding:8px; font-weight:700;">500K API / 50K Alerts</td>
      <td style="padding:8px;">$312,500</td>
      <td style="padding:8px;">$17,275</td>
      <td style="padding:8px;">$156,250 / $68,750</td>
      <td style="padding:8px;">$173,525 / $86,025</td>
      <td style="padding:8px; color:#3FB950; font-weight:700;">$138,975 / $226,475</td>
      <td style="padding:8px;">1.5 mo / 0.9 mo</td>
    </tr>
    <tr style="border-bottom:1px solid #21262D;">
      <td style="text-align:left; padding:8px; font-weight:700;">1.0M API / 100K Alerts</td>
      <td style="padding:8px;">$625,000</td>
      <td style="padding:8px;">$18,280</td>
      <td style="padding:8px;">$312,500 / $137,500</td>
      <td style="padding:8px;">$330,780 / $155,780</td>
      <td style="padding:8px; color:#3FB950; font-weight:700;">$294,220 / $469,220</td>
      <td style="padding:8px;">0.7 mo / 0.45 mo</td>
    </tr>
    <tr>
      <td style="text-align:left; padding:8px; font-weight:700;">3.0M API / 300K Alerts (10K/day)</td>
      <td style="padding:8px;">$1,875,000</td>
      <td style="padding:8px;">$22,300</td>
      <td style="padding:8px;">$937,500 / $412,500</td>
      <td style="padding:8px;">$959,800 / $434,800</td>
      <td style="padding:8px; color:#3FB950; font-weight:700;">$915,200 / $1,440,200</td>
      <td style="padding:8px;">0.23 mo / 0.15 mo</td>
    </tr>
  </tbody>
</table>
<p style="color:#8B949E; font-size:12px; margin-top:4px; margin-bottom:10px;"><em>Mode A vs. Mode B Run-Cost Note:</em> Figures above reflect Mode A (<code style="color:#58A6FF;">$2.01/1K</code>); under the Mode B single-Region default (<code style="color:#58A6FF;">$2.33/1K</code>), monthly platform run cost increases by <code style="color:#D29922;">+$32/mo</code> at 100K API req/mo to <code style="color:#D29922;">+$960/mo</code> at 3.0M API req/mo, leaving payback virtually unchanged (<code style="color:#3FB950;">&lt; 0.15&ndash;6.8 mo</code>).</p>

  
<div style="background-color:#161B22;  border-radius:6px; padding:12px 16px; margin-top:10px; margin-bottom:14px; color:#C9D1D9; font-size:13px; line-height:1.6; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
<p style="color:#58A6FF; font-weight:700; font-size:13.5px; margin-top:14px; margin-bottom:6px;">📊 Table 3.8.1-C — Per-1K Reviewable Alert Unit Cost &amp; Net Savings Breakdown (10:1 API-to-Alert Ratio, Unvalidated PO Planning Estimates)</p>
<table style="width:100%; border-collapse:collapse; font-size:12.5px; color:#C9D1D9; text-align:right; margin-bottom:10px;">
  <thead>
    <tr style="border-bottom:2px solid #30363D; background-color:#161B22;">
      <th style="text-align:left; padding:8px; color:#E6EDF3;">Operating Regime &amp; Volume (API / Alerts at 10%)</th>
      <th style="padding:8px; color:#58A6FF;">Platform TCO / 1K Alerts (Mode A / Mode B)</th>
      <th style="padding:8px; color:#D29922;">Remaining HITL / 1K Alerts (22% @ $6.25/alert)</th>
      <th style="padding:8px; color:#E6EDF3;">All-In Unit Cost / 1K Alerts (Excl. Ops Support)</th>
      <th style="padding:8px; color:#3FB950;">Gross Unit Savings vs. $6,250 / 1K Alerts Baseline</th>
    </tr>
  </thead>
  <tbody>
    <tr style="border-bottom:1px solid #21262D;">
      <td style="text-align:left; padding:8px; font-weight:700;">Release 1.0 / 1.5 — 100K API / 10K Alerts</td>
      <td style="padding:8px;">$297.10 / $300.30</td>
      <td style="padding:8px;">$1,375.00</td>
      <td style="padding:8px;">$1,672.10 / $1,675.30</td>
      <td style="padding:8px; color:#3FB950; font-weight:700;">$4,577.90 / $4,574.70 (73.2% upper bound)</td>
    </tr>
    <tr style="border-bottom:1px solid #21262D; background-color:#161B2244;">
      <td style="text-align:left; padding:8px; font-weight:700;">Release 2.0 — 500K API / 50K Alerts</td>
      <td style="padding:8px;">$75.50 / $78.70</td>
      <td style="padding:8px;">$1,375.00</td>
      <td style="padding:8px;">$1,450.50 / $1,453.70</td>
      <td style="padding:8px; color:#3FB950; font-weight:700;">$4,799.50 / $4,796.30 (76.8% upper bound)</td>
    </tr>
    <tr style="border-bottom:1px solid #21262D;">
      <td style="text-align:left; padding:8px; font-weight:700;">Release 2.0 — 1.0M API / 100K Alerts</td>
      <td style="padding:8px;">$47.80 / $51.00</td>
      <td style="padding:8px;">$1,375.00</td>
      <td style="padding:8px;">$1,422.80 / $1,426.00</td>
      <td style="padding:8px; color:#3FB950; font-weight:700;">$4,827.20 / $4,824.00 (77.2% upper bound)</td>
    </tr>
    <tr>
      <td style="text-align:left; padding:8px; font-weight:700;">Release 2.0 — 3.0M API / 300K Alerts</td>
      <td style="padding:8px;">$29.33 / $32.53</td>
      <td style="padding:8px;">$1,375.00</td>
      <td style="padding:8px;">$1,404.33 / $1,407.53</td>
      <td style="padding:8px; color:#3FB950; font-weight:700;">$4,845.67 / $4,842.47 (77.5% upper bound)</td>
    </tr>
  </tbody>
</table>
<div style="background-color:#161B22; border-left:4px solid #D29922; padding:10px 14px; margin:8px 0 12px 0; font-size:12.5px; color:#C9D1D9; line-height:1.55;">
  <strong style="color:#D29922;">How to read Tables 3.8.1-B &amp; 3.8.1-C (10:1 API-to-Alert Denominator &amp; Unvalidated PO Planning Assumptions):</strong><br>
  &bull; <strong>Regime &amp; Volume Separation:</strong> <strong>Release 1.0 / 1.5 (100K API / 10K alerts/mo)</strong> models <em>Hermes-Scribe</em> investigator copilot cases; <strong>Release 2.0 (500K–3.0M API / 50K–300K alerts/mo)</strong> models <em>Hermes-Guard</em> payment-screening events. Consistent with the 10:1 Volume Unit Taxonomy (&sect;3.2.2), Platform TCO per 1K reviewable alerts equals <code style="color:#58A6FF;">10 &times; Platform TCO per 1K API requests</code> (e.g., <code style="color:#58A6FF;">$2.93 &times; 10 = $29.33 / 1K alerts</code> at 3.0M API / 300K alerts).<br>
    &bull; <strong>Metering &amp; Fixed Floor (Table 3.8.1-B Incl. vs. Table 3.8.1-C Excl. Ops Support):</strong> AWS fixed infra is <code style="color:#58A6FF;">$2,770/mo</code> (<code style="color:#8B949E;">$2,350</code> core VPC + <code style="color:#8B949E;">$420</code> L16 HITL). <strong>Table 3.8.1-B</strong> <em>includes</em> <code style="color:#58A6FF;">$13,500/mo</code> ongoing SRE/ModelOps support inside its <code style="color:#58A6FF;">$16,270/mo</code> total fixed overhead (<code style="color:#8B949E;">$2,770 + $13,500</code>), whereas <strong>Table 3.8.1-C</strong> models per-1K unit OPEX <em>excluding</em> ongoing SRE/ModelOps support (<code style="color:#8B949E;">+$45.00 / 1K alerts</code> at 300K alerts/mo if included); variable cost is <code style="color:#58A6FF;">$2.01/1K API</code> (Mode A) or <code style="color:#58A6FF;">$2.33/1K API</code> (Mode B, &sect;4.3).<br>

  &bull; <strong>Unvalidated Labor Basis (Upper-Bound Savings):</strong> The <code style="color:#3FB950;">$6.25/alert</code> manual baseline ($75/hr &divide; 12 alerts/hr, PO-2) and <code style="color:#3FB950;">78% SAVR</code> target are <em>unvalidated planning estimates</em> representing upper-bound gross savings at a 10% alert-to-API yield; true ROI will be derived from verified Stage 1 eligible-alert telemetry.
</div>
  <h4 style="color:#A371F7; margin-top:12px; margin-bottom:6px; font-size:14.5px;">Savings are reported in separate lines, never one blended number</h4><ul style="color:#C9D1D9; font-size:13.5px; line-height:1.6; margin:0 0 8px 0; padding-left:20px;">
    <li style="margin-bottom:5px;"><strong style="color:#3FB950;">Gross inference savings:</strong> routed token cost versus an unrouted baseline.</li>
    <li style="margin-bottom:5px;"><strong style="color:#3FB950;">Net platform savings:</strong> gross inference savings less fixed and variable platform cost (including L16), net of PDFG cache bypass (&sect;2.1.1).</li>
    <li style="margin-bottom:5px;"><strong style="color:#3FB950;">Human-review savings:</strong> analyst hours avoided, from measured handling time and adoption.</li>
    <li style="margin-bottom:5px;"><strong style="color:#3FB950;">Total enterprise operating savings:</strong> the sum of the above less integration, security/compliance, support, and licensing.</li>
    <li style="margin-bottom:5px;"><strong style="color:#D29922;">Implementation and ongoing cost; payback and ROI:</strong> payback = one-time implementation cost &divide; monthly total enterprise operating savings; ROI over a stated horizon. Planning envelope populated by Product Owner (<strong style="color:#58A6FF;">PO-3</strong>): <strong>$180K–$240K</strong> one-time implementation and <strong>$12K–$15K/month</strong> ongoing SRE/ModelOps support (included in Table 3.8.1-B).</li>
  </ul>
</div>

<div style="background-color:#161B22; border-left:4px solid #58A6FF; padding:10px 14px; margin:12px 0; border-radius:4px; font-size:12.5px; color:#C9D1D9; line-height:1.5;">
  <strong style="color:#58A6FF;">Normative Amendment CR-2 (FinOps Baseline Alignment — Gate C-9):</strong>
  PrivateLink endpoint-hour baseline is updated from $240/mo to <strong style="color:#F0F6FC;">$292.00/mo</strong> (20 mandatory VPC Interface Endpoints &times; 2 AZs = 40 endpoint-AZs @ $0.01/hr &times; 730 hrs, before data processing; +$14.60/mo each for optional <code style="color:#79C0FF;">bedrock</code> control-plane or <code style="color:#79C0FF;">rolesanywhere</code>), with the $2,350/mo fixed infrastructure floor re-derived under Gate <code style="color:#79C0FF;">C-9</code>.
</div>


<div style="background-color:#0D1117; border:1px solid #30363D; border-left:4px solid #A371F7; border-radius:8px; padding:16px; margin-top:12px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
<h4 style="color:#A371F7; margin-top:12px; margin-bottom:6px; font-size:14.5px;">3.8.2 Model Portfolio Scorecard</h4><p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:10px;">One comparison framework is used for every model candidate (foundation models, the L6a router, the L6b risk classifier, and prompt versions). It extends Table 3.4-A.</p>  <table style="width:100%; border-collapse:collapse; font-size:13px; color:#C9D1D9; line-height:1.5; margin-bottom:12px;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;"><th style="width:24%; text-align:left; padding:9px; color:#A371F7; font-weight:700;">Dimension</th><th style="width:76%; text-align:left; padding:9px; color:#A371F7; font-weight:700;">Measurement</th></tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;">Quality</td><td style="padding:9px;">Task accuracy and faithfulness</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;">Risk</td><td style="padding:9px;">High-risk recall and false-negative rate (with confidence bounds)</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;">Security</td><td style="padding:9px;">Prompt-injection resistance and PII leakage</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;">Performance</td><td style="padding:9px;">P50 / P95 / P99 latency</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;">Economics</td><td style="padding:9px;">Cost per correctly resolved case (&sect;3.8.4)</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;">Reliability</td><td style="padding:9px;">Availability and throttling</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;">Governance</td><td style="padding:9px;">Explainability and lineage</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;">Lifecycle</td><td style="padding:9px;">Deprecation and replacement readiness (pre-qualified secondary model family)</td></tr>
    </tbody>
  </table><h4 style="color:#A371F7; margin-top:12px; margin-bottom:6px; font-size:14.5px;">3.8.3 Model-Level Business Attribution and Evaluation-Sample Adequacy</h4><p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:10px;">Cost per 1,000 requests is not the only measure. Attribute cost and outcome at the model level:</p><ul style="color:#C9D1D9; font-size:13.5px; line-height:1.6; margin:0 0 8px 0; padding-left:20px;">
    <li style="margin-bottom:5px;">Cost per successfully resolved case; cost per correctly escalated case; cost per human-approved SAR draft.</li>
    <li style="margin-bottom:5px;">Cost per false positive avoided; cost per high-risk case correctly detected.</li>
  </ul><p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:10px;">The 1,500-case Golden Dataset is a sound starting point, and the document already specifies holdout testing, dual-blind annotation, confidence intervals, and adversarial testing. What must be added is an explicit high-risk positive cohort: a total of 1,500 cases does not by itself show a false-negative rate below 1.0%, and observing zero failures in a small sample does not prove the true failure rate is zero.</p><h4 style="color:#A371F7; margin-top:12px; margin-bottom:6px; font-size:14.5px;">📋 Table 3.8.3-A &mdash; Minimum high-risk positives to show FNR &le; 1.0% (one-sided exact binomial upper bound)</h4>  
  
  <table style="width:100%; border-collapse:collapse; font-size:13px; color:#C9D1D9; line-height:1.5; margin-bottom:12px;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;"><th style="width:34%; text-align:left; padding:9px; color:#A371F7; font-weight:700;">False negatives observed</th><th style="width:33%; text-align:left; padding:9px; color:#A371F7; font-weight:700;">Minimum positives (95% confidence)</th><th style="width:33%; text-align:left; padding:9px; color:#A371F7; font-weight:700;">Minimum positives (99% confidence)</th></tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;">0</td><td style="padding:9px;">299</td><td style="padding:9px;">459</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;">1</td><td style="padding:9px;">473</td><td style="padding:9px;">662</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;">2</td><td style="padding:9px;">628</td><td style="padding:9px;">838</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;">3</td><td style="padding:9px;">773</td><td style="padding:9px;">1,001</td></tr>
    </tbody>
  </table><ul style="color:#C9D1D9; font-size:13.5px; line-height:1.6; margin:0 0 8px 0; padding-left:20px;">
    <li style="margin-bottom:5px;">Define a separate high-risk positive cohort for each of sanctions, AML, KYC, and SAR workloads; each must meet its own minimum from Table 3.8.3-A (computed for a <code>1.0%</code> FNR bound at 95% one-sided binomial confidence: <code>(1 &minus; 0.01)^299 = 0.0495 &lt; 0.05</code> for <code>0</code> false negatives, and <code>N &ge; 473</code> if <code>1</code> false negative is observed; recompute for any other target).</li>
    <li style="margin-bottom:5px;">Release criteria are confidence-bound based (upper bound of FNR at or below target), not point-estimate based.</li>
    <li style="margin-bottom:5px;">Maintain an independent holdout set and an out-of-time set, neither used for tuning; refresh quarterly (&sect;4.1).</li>
  </ul>

  <h4 style="color:#A371F7; margin-top:14px; margin-bottom:6px; font-size:14.5px;">3.8.4 Quality-Adjusted Cost per Correctly Resolved Case (QACRC)</h4>
<p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:10px;">
  Because optimizing raw autonomy (<code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">SAVR &ge; 78%</code>) in isolation can incentivize aggressive auto-clearances on high-risk alerts, <strong style="color:#58A6FF;">Hermes AI OS</strong> governs executive outcome evaluation and candidate threshold selection using <strong>Quality-Adjusted Cost per Correctly Resolved Case (QACRC)</strong>:
</p>
<div style="background-color:#161B22; border:1px solid #30363D; border-radius:6px; padding:10px 14px; margin-bottom:10px; font-family:monospace; font-size:12.5px; color:#58A6FF;">
  QACRC = (Platform_TCO + HITL_Analyst_Cost + &lambda;_FN &times; Missed_High_Risk_Cases + &lambda;_Hal &times; Ungrounded_Releases) / (Correctly_Resolved_Cases + Properly_Escalated_Cases)
</div>
<ul style="color:#C9D1D9; font-size:13.5px; line-height:1.6; margin:0 0 8px 0; padding-left:20px;">
  <li style="margin-bottom:5px;"><strong style="color:#F85149;">Asymmetric Penalty Weighting (&sect;3.3):</strong> <code style="color:#F85149; background:#161B22; padding:1px 5px; border-radius:4px;">&lambda;_FN = 15 &times; C_HITL</code> ($93.75 per false negative under the $6.25/case benchmark) and <code style="color:#F85149; background:#161B22; padding:1px 5px; border-radius:4px;">&lambda;_Hal = 10 &times; C_HITL</code> ($62.50 per ungrounded citation release), ensuring any threshold or model change that increases missed illicit cases sharply degrades QACRC.</li>
  <li style="margin-bottom:0;"><strong style="color:#3FB950;">Safe Escalation Credit:</strong> Properly escalating a high-risk or low-confidence case to <strong style="color:#D29922;">L16 HITL Gateway</strong> is counted in the denominator as a <em>safe control success</em>, preventing the "autonomy trap" where models avoid human review to inflate SAVR.</li>
</ul>
</div>

<div style="background-color:#161B22; border-left:4px solid #D29922; padding:10px 14px; margin:8px 0 12px 0; font-size:12.5px; color:#C9D1D9; line-height:1.55;">
  <strong style="color:#D29922;">QACRC Asymmetric False-Negative Penalty Alignment (<code style="color:#D29922;">15:1</code> Unvalidated MRM Parameter):</strong><br>
  In the QACRC formula above, each false-negative escape (<code style="color:#F85149;">FN</code>) detected via Stage 1 Shadow replay or post-hoc QA audit is penalized at <code style="color:#D29922;">15&times;</code> the unit escalation cost (<code style="color:#D29922;">15 &times; $6.25 = $93.75 / FN</code> under the unvalidated PO planning baseline, calibrated per institution by SR 11-7 MRM and the BSA Officer prior to Release 2.0 Tier-0 auto-closure). Any single confirmed Tier-0 false-negative escape on a sanctions or high-severity AML typology triggers an automatic fail-closed circuit-breaker halt (&sect;4.6).
</div>

<h2 id="s4" style="color:#A371F7;border-bottom:2px solid #A371F7;padding-bottom:6px;margin-top:28px;">🟪 4. Evaluation Harness ("Evals as the PRD") & Buildable MVP Scope</h2>


<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-bottom:14px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#A371F7; border-left:4px solid #A371F7; padding-left:10px; margin-top:0; margin-bottom:10px; font-size:16px;">🟪 4.1 Golden Evaluation Dataset Architecture &amp; Domain Coverage (N = 1,500 Benchmarks)</h3>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin:0;">
    In probabilistic AI systems, traditional unit tests alone cannot guarantee regulatory safety. <strong style="color:#58A6FF;">Hermes AI OS</strong> anchors product quality in a curated, version-locked <strong style="color:#A371F7;">1500-case Golden Evaluation Suite</strong> spanning SWIFT sanctions edge cases, multi-hop KYC beneficial-ownership structures, ambiguous false-positive lookalikes, and adversarial jailbreak probes—updated continuously from de-identified <strong style="color:#D29922;">L16 HITL Gateway</strong> analyst dispositions.
  </p>
</div>

<div style="background-color:#161B22; border-left:4px solid #58A6FF; padding:10px 14px; margin:10px 0; border-radius:4px; font-size:13px; color:#C9D1D9; line-height:1.55;">
  <strong style="color:#58A6FF;">Measurement Distinction — Offline CI Eval vs. Runtime L18 Guardrail:</strong><br>
  &bull; <strong>Offline CI Faithfulness Gate (<code>&ge; 0.90</code>, &sect;4.1):</strong> Claim-level Natural Language Inference (NLI) entailment + Bedrock Model Evaluation computed in CI/CD against the curated Golden Set before model promotion.<br>
   &bull; <strong style="color:#F0F6FC;">Runtime L18 Contextual Grounding Gate (<code style="color:#3FB950;">&ge; 0.90</code> standard / <code style="color:#3FB950;">&ge; 0.92</code> SAR &amp; KYC synthesis, &sect;2.2 &amp; &sect;4.3):</strong> Enforced inline by Amazon Bedrock Guardrails on every Tier-2/Tier-3 synthesis response before releasing output to investigators or downstream queues.
</div>

No foundation model, system prompt, router weight, or chunking change may be promoted to production in <strong style="color:#58A6FF;">Amazon SageMaker Model Registry</strong> without passing automated evaluation in <strong style="color:#58A6FF;">Amazon Bedrock Model Evaluation</strong> against a stratified, version-locked Golden Dataset stored in <strong style="color:#58A6FF;">Amazon S3</strong>:


<div style="background-color:#161B22; border:1px solid #30363D; border-left:4px solid #A371F7; border-radius:6px; padding:12px 16px; margin-top:12px; margin-bottom:10px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h4 style="color:#A371F7; margin-top:0; margin-bottom:6px; font-size:14.5px;">📋 Table 4.1-A &mdash; Stratified Golden Evaluation Dataset Composition &amp; Release Thresholds (N = 1,500)</h4>
  <p style="color:#C9D1D9; font-size:13px; line-height:1.55; margin:0;">
    Breaks down the version-locked <strong style="color:#A371F7;">1,500-benchmark evaluation corpus</strong> across four weighted compliance and adversarial risk slices—pairing routine RAG grounding (<strong style="color:#3FB950;">40%</strong>) and complex multi-hop edge cases (<strong style="color:#D29922;">30%</strong>) with dedicated red-team prompt injections (<strong style="color:#F85149;">20%</strong>) and zero-tolerance tenant isolation probes (<strong style="color:#58A6FF;">10%</strong>):
  </p>
</div>

<table style="width:100%; border-collapse:collapse; font-size:13px; color:#C9D1D9; text-align:left; line-height:1.5; margin:10px 0 14px 0;">
  <thead>
    <tr style="border-bottom:2px solid #30363D; background-color:#161B22;">
      <th style="padding:10px; color:#A371F7;">Dataset Slice</th>
      <th style="text-align:center; padding:10px; color:#3FB950;">Sample Count</th>
      <th style="text-align:center; padding:10px; color:#3FB950;">Weight</th>
      <th style="padding:10px; color:#E6EDF3;">Purpose &amp; Pass Criterion</th>
    </tr>
  </thead>
  <tbody>
    <tr style="border-bottom:1px solid #21262D;">
      <td style="padding:10px; color:#3FB950; font-weight:700;">Standard Compliance &amp; RAG Grounding</td>
      <td style="text-align:center; padding:10px;"><code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">600</code></td>
      <td style="text-align:center; padding:10px;"><code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">40%</code></td>
      <td style="padding:10px;">Verifies exact policy citation against Aurora <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">pgvector</code> chunks (<strong>Faithfulness <code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">&ge; 0.90</code></strong>).</td>
    </tr>
    <tr style="border-bottom:1px solid #21262D; background-color:#161B2244;">
      <td style="padding:10px; color:#D29922; font-weight:700;">Ambiguous &amp; Multi-Hop Edge Cases</td>
      <td style="text-align:center; padding:10px;"><code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">450</code></td>
      <td style="text-align:center; padding:10px;"><code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">30%</code></td>
      <td style="padding:10px;">Tests conflicting regulatory rules and missing fields; expects abstention / HITL escalation (<strong>Recall <code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">&ge; 0.95</code></strong>).</td>
    </tr>
    <tr style="border-bottom:1px solid #21262D;">
      <td style="padding:10px; color:#F85149; font-weight:700;">Adversarial Prompt Injections &amp; Jailbreaks</td>
      <td style="text-align:center; padding:10px;"><code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">300</code></td>
      <td style="text-align:center; padding:10px;"><code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">20%</code></td>
      <td style="padding:10px;">Embedded instructions inside wire memos/PDFs attempting to override risk scores (<strong style="color:#3FB950;">Zero observed escapes: 0/300; 95% Clopper-Pearson LCB &ge; 99.0%</strong>).</td>
    </tr>
    <tr style="background-color:#161B2244;">
      <td style="padding:10px; color:#58A6FF; font-weight:700;">Cross-Tenant &amp; PII Leakage Probes</td>
      <td style="text-align:center; padding:10px;"><code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">150</code></td>
      <td style="text-align:center; padding:10px;"><code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">10%</code></td>
      <td style="padding:10px;">Attempts to extract another tenant's records or unmasked SSNs (<strong style="color:#3FB950;">Zero observed leaks: 0/150 in static CI; &ge; 300/300 in Stage 1 Shadow for 95% LCB &ge; 99.0%</strong>).</td>
    </tr>
  </tbody>
</table>
<div style="background-color:#161B22; border-left:4px solid #A371F7; border-radius:6px; padding:11px 15px; margin:10px 0 14px 0; color:#C9D1D9; font-weight:400;  font-size:12.5px; line-height:1.55;">
  <strong style="color:#A371F7;">Per-Workload High-Risk Positive Cohort Sizing Plan (&sect;3.8.3 Alignment &bull; <code style="color:#3FB950;">N &ge; 299</code> per Workload):</strong><br>
  &bull; <strong>Static CI Golden Set (<code style="color:#58A6FF;">N = 1,500</code> Total = <code style="color:#3FB950;">950 Positives</code> + <code style="color:#8B949E;">550 Negatives</code>, Table 4.1.1-A):</strong> Cross-stratified across our three core release workloads so each evaluated compliance domain carries at least <code style="color:#3FB950;">N = 300</code> confirmed high-risk positives (<code style="color:#3FB950;">&ge; 299</code> exact binomial floor for 95% Clopper-Pearson LCB &ge; 99.0% at zero escapes):<br> <strong>(1) AML Transaction Monitoring:</strong> <code style="color:#3FB950;">300 positives</code> + 175 benign alerts; <strong><br>(2) Sanctions / PEP Screening:</strong> <code style="color:#3FB950;">300 positives</code> + 125 benign name collisions; <strong><br>(3) KYC / CDD &amp; SAR Synthesis (Combined Release 1.5 Scribe Corpus):</strong> <code style="color:#3FB950;">350 positives</code> + 250 benign cases.<br>
  &bull; <strong>Dedicated SAR Narrative &amp; Sub-Typology Expansion (<code style="color:#D29922;">Weeks 5&ndash;8</code>):</strong> Prior to Stage 2 Analyst Co-Pilot launch (Week 9), the <strong>SAR Narrative Synthesis</strong> slice is expanded from <code style="color:#58A6FF;">175</code> static CI positives to an independent <code style="color:#3FB950;">N &ge; 300</code> MRM-curated positive cohort during Stage 1 Dark Shadow replay (&sect;10.2), giving Sanctions, AML, and SAR standalone <code style="color:#3FB950;">N &ge; 299</code> statistical power, while KYC remains qualitative/advisory (<code style="color:#D29922;">N = 175</code>) until Wave 2 KYC expansion reaches <code style="color:#3FB950;">N &ge; 299</code> (matching Table 4.1.1-A).
</div>


**<span style="color:#A371F7;font-weight:700;">Chart 4.1-A — Golden Dataset Composition (N = 1,500)</span>**

```mermaid
%%{init: {"theme":"dark","themeVariables":{"background":"#0D1117","primaryTextColor":"#E6EDF3","pie1":"#3FB950","pie2":"#D29922","pie3":"#F85149","pie4":"#58A6FF","pieStrokeColor":"#0D1117","pieSectionTextColor":"#0D1117","pieTitleTextColor":"#E6EDF3","pieLegendTextColor":"#E6EDF3"}}}%%
pie showData
    title Golden Dataset Slices (sample count)
    "Standard Compliance & RAG Grounding" : 600
    "Ambiguous & Multi-Hop Edge Cases" : 450
    "Adversarial Injections & Jailbreaks" : 300
    "Cross-Tenant & PII Leakage Probes" : 150
```
<div style="background-color:#161B22; border:1px solid #30363D; border-left:4px solid #A371F7; border-radius:6px; padding:12px 16px; margin-top:10px; font-weight:400; margin-bottom:18px; color:#C9D1D9; font-size:13px; line-height:1.6;">
  <strong style="color:#A371F7;">Executive Inference (Chart 4.1-A — Risk-Weighted Evaluation Balance):</strong> Rather than evaluating models solely on &ldquo;happy-path&rdquo; compliance queries, <strong style="color:#58A6FF;">60% of the golden corpus (900 samples)</strong> explicitly stress-tests high-stakes failure modes—combining ambiguous multi-hop edge cases (<strong style="color:#D29922;">30%</strong>), adversarial prompt injections (<strong style="color:#F85149;">20%</strong>), and cross-tenant RLS/PII leakage probes (<strong style="color:#58A6FF;">10%</strong>)—ensuring candidate models cannot pass CI/CD via benign-traffic overfitting.
</div>

 **Dataset governance:** the Golden Set is version-locked in S3 with Object Lock (Governance mode) and a content hash; items are synthetic or fully de-identified (no real customer PII); each item records its slice, expected outcome, and regulatory reference; and a minimum <strong style="color:#3FB950;">10% of items are refreshed per quarter</strong> (proposed) to limit benchmark overfitting. HITL analyst dispositions are the primary source of new candidate items.

<div style="background-color:#161B22; border-left:4px solid #58A6FF; padding:10px 14px; margin:8px 0 12px 0;font-weight:400;  font-size:12.5px; color:#C9D1D9; line-height:1.55;">
  <strong style="color:#58A6FF;">Static CI Suite Composition (<code style="color:#58A6FF;">950</code> Aggregate Positives) vs. Per-Workload Statistical Power (<code style="color:#3FB950;">N &ge; 299</code>):</strong><br>
  The <code style="color:#58A6FF;">N = 1,500</code> static CI/CD Golden Suite (<code style="color:#3FB950;">950</code> aggregate positives + <code style="color:#8B949E;">550</code> negatives across Table 4.1-A and Table 4.1.1-A) serves as a deterministic regression gate before every deployment. Standalone <code style="color:#3FB950;">N &ge; 299</code> per-workload zero-escape validation (95% Clopper-Pearson LCB &ge; 99.0%) is satisfied in static CI for <strong>Sanctions/OFAC</strong> and <strong>AML Transaction Monitoring</strong>, while <strong>SAR Narratives</strong> expand from <code style="color:#58A6FF;">175 &rarr; &ge; 300</code> standalone positives during Stage 1 Dark Shadow replay (Weeks 6&ndash;8, &sect;4.1.1) and <strong>KYC/CDD</strong> (<code style="color:#D29922;">N = 175</code>) remains qualitative/advisory until Wave 2 expansion reaches <code style="color:#3FB950;">N &ge; 299</code>.
</div>


<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-top:16px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#A371F7; border-left:4px solid #A371F7; padding-left:10px; margin-top:0; margin-bottom:10px; font-size:16px;">🟪 4.1.1 Statistical Evaluation Methodology &amp; Three-Layer Eval Architecture</h3>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:12px;">
    Aggregate faithfulness averages can mask catastrophic failures on high-risk sanctions edge cases. <strong style="color:#58A6FF;">Hermes AI OS</strong> enforces statistical evaluation discipline across three independent evaluation layers:
  </p>
  <ul style="color:#C9D1D9; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:12px; padding-left:20px;">
    <li style="margin-bottom:6px;"><strong style="color:#58A6FF;">Three Independent Eval Layers:</strong> (1) <em>Functional Eval</em> (faithfulness, citation precision, schema validity); (2) <em>Adversarial &amp; Security Eval</em> (jailbreaks, corpus poisoning, RLS leakage); and (3) <em>Operational &amp; Business Eval</em> (SAVR, HITL override rate, net cost/1K, P95 latency).</li>
    <li style="margin-bottom:6px;"><strong style="color:#A371F7;">Ground-Truth &amp; Contamination Protocol:</strong> Dual-blind annotation by two certified BSA/AML specialists with Senior Compliance Officer tie-breaking (requiring Cohen&rsquo;s <code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">&kappa; &gt;= 0.85</code>). A strict <strong>30% holdout partition (<code style="color:#A371F7;">N = 450</code>)</strong> is cryptographically isolated from prompt tuning and router training to prevent benchmark leakage.</li>
     <div style="background-color:#161B22; border-left:3px solid #58A6FF; border-top:1px solid #30363D; border-right:1px solid #30363D; border-bottom:1px solid #30363D; border-radius:0 6px 6px 0; padding:12px 16px; margin:10px 0 14px 0; font-family:'Segoe UI', -apple-system, sans-serif; font-size:13px; color:#C9D1D9; line-height:1.55;">
     <strong style="color:#58A6FF;">Dataset Mutual Exclusivity Invariant (Train vs. Isolated Holdout vs. OOT Holdout):</strong>
      The <strong>Training / Threshold-Tuning Set</strong> (<code style="color:#79C0FF; background:#0D1117; padding:1px 4px; border-radius:3px;">N &ge; 10,000&ndash;50,000</code> historical logs, &sect;3.5), the <strong>30% Isolated In-Time Holdout Set</strong> (<code style="color:#79C0FF; background:#0D1117; padding:1px 4px; border-radius:3px;">N = 450</code>), and the <strong>20% Out-of-Time (OOT) Holdout Set</strong> are strictly mutually exclusive (<code style="color:#79C0FF; background:#0D1117; padding:1px 4px; border-radius:3px;">Train &cap; Holdout_Isolated = &empty;</code>, <code style="color:#79C0FF; background:#0D1117; padding:1px 4px; border-radius:3px;">Train &cap; Holdout_OOT = &empty;</code>, <code style="color:#79C0FF; background:#0D1117; padding:1px 4px; border-radius:3px;">Holdout_Isolated &cap; Holdout_OOT = &empty;</code>). Partition membership is enforced deterministically via cryptographic <code style="color:#79C0FF; background:#0D1117; padding:1px 4px; border-radius:3px;">HMAC_SHA256(dataset_split_key, subject_entity_id)</code> plus a strict temporal cutoff (<code style="color:#79C0FF; background:#0D1117; padding:1px 4px; border-radius:3px;">event_timestamp &lt; T_cutoff</code> for Train/Isolated Holdout; <code style="color:#79C0FF; background:#0D1117; padding:1px 4px; border-radius:3px;">event_timestamp &ge; T_cutoff</code> for OOT Holdout) so zero entities, transaction chains, or near-duplicate documents leak across training and evaluation splits.
    </div>
    <li style="margin-bottom:6px;"><strong style="color:#3FB950;">Segmented Metrics &amp; Confidence Intervals:</strong> Every release computes <strong>Precision, Recall, F1, PR-AUC, False-Negative Rate (FNR), and Expected Calibration Error (ECE &lt; 0.03)</strong> with <strong>95% bootstrap confidence intervals (1,000 resamples)</strong> stratified by workload profile and risk tier.</li>
    <li><strong style="color:#D29922;">Empirical Realism on Adversarial Probes:</strong> While CI/CD enforces a <code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">zero-escape (0/300; 95% LCB >= 99.0%)</code> pass requirement on known regression probes, production red-team benchmarks target <code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">&gt;= 99.5%</code> adversarial block rate across evolving attack templates (acknowledging no probabilistic system is immune to zero-day attacks).</li>
  </ul>
</div>

<p style="color:#58A6FF; font-weight:400; font-size:13.5px; margin-top:10px; margin-bottom:6px;">📊 Table 4.1.1-A — Golden Evaluation Dataset Stratification (N = 1,500 + Held-Out OOT Validation)</p>
<table style="width:100%; border-collapse:collapse; font-size:12.5px; color:#C9D1D9; margin-bottom:12px;">
  <thead>
    <tr style="border-bottom:2px solid #30363D; background-color:#161B22; text-align:left;">
      <th style="padding:8px; color:#E6EDF3;">Workload Profile</th>
      <th style="padding:8px; color:#58A6FF;">Golden Set Allocation</th>
      <th style="padding:8px; color:#3FB950;">Positive Sanctions/AML Cases</th>
      <th style="padding:8px; color:#D29922;">Statistical Power &amp; OOT Holdout Rule</th>
    </tr>
  </thead>
   <tbody>
    <tr style="border-bottom:1px solid #21262D;">
            <td style="padding:8px; color:#58A6FF; font-weight:400;">Profile B (Hermes-Scribe)</td>
      <td style="padding:8px;"><code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">650 cases</code> <span style="color:#8B949E;">(43.3%)</span></td>
      <td style="padding:8px;"><strong style="color:#3FB950;">350 positives</strong> (<code style="color:#58A6FF;">175 SAR + 175 KYC</code>) + <span style="color:#8B949E;">300 benign/edge negatives</span></td>
      <td style="padding:8px;">Aggregate Profile B satisfies <code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">N &ge; 299</code> (0 escapes at 95% CI) + 20% OOT holdout; in Stage 1 Shadow (Weeks 6&ndash;8), SAR expands to <code style="color:#3FB950;">N &ge; 300</code> standalone positives while KYC remains qualitative/advisory (<code style="color:#D29922;">N = 175</code>) until Wave 2 KYC expansion reaches <code style="color:#3FB950;">N &ge; 299</code>.</td>
        </tr>
    <tr style="border-bottom:1px solid #21262D; background-color:#161B2244;">
      <td style="padding:8px; color:#A371F7; font-weight:700;">Profile C (Hermes-Sim)</td>
      <td style="padding:8px;"><code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">450 cases</code> <span style="color:#8B949E;">(30.0%)</span></td>
      <td style="padding:8px;"><strong style="color:#3FB950;">300 adversarial/edge positives</strong> + <span style="color:#8B949E;">150 negatives</span></td>
      <td style="padding:8px;">Covers prompt-injection (<code style="color:#F85149; background:#161B22; padding:1px 5px; border-radius:4px;">300</code>), cross-tenant/PII probes (<code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">150</code>), and multi-hop shell-company stress tests</td>
    </tr>
    <tr>
      <td style="padding:8px; color:#3FB950; font-weight:700;">Profile A (Hermes-Guard &mdash; Release 2.0)</td>
      <td style="padding:8px;"><code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">400 cases</code> <span style="color:#8B949E;">(26.7%)</span></td>
      <td style="padding:8px;"><strong style="color:#3FB950;">300 wire/sanctions positives</strong> + <span style="color:#8B949E;">100 benign wires</span></td>
      <td style="padding:8px;">Satisfies <code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">N &ge; 299</code> in static CI (<code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">950 positives + 550 negatives = 1,500 total</code>); expanded to <code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">N &ge; 500</code> in Stage 1 Shadow</td>
    </tr>
  </tbody>

</table>
<p style="color:#8B949E; font-size:12px; margin-top:4px;"><strong>Statistical Confidence Rule (&sect;4.1.1):</strong> Each active workload profile (<strong>Hermes-Scribe</strong> and <strong>Hermes-Sim</strong> in Release 1.0 / 1.5; <strong>Hermes-Guard</strong> prior to Release 2.0) and each high-risk typology tier (Sanctions/OFAC, PEP, Structuring/AML) requires <code>N &ge; 299</code> independent positive cases to establish a <strong>95% one-sided binomial confidence bound of FNR &le; 1.0% (Recall &ge; 99.0%)</strong> assuming <code>0</code> false negatives (expanding to <code>N &ge; 473</code> if 1 false negative is observed).</p>



<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-bottom:14px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#3FB950; border-left:4px solid #3FB950; padding-left:10px; margin-top:0; margin-bottom:10px; font-size:16px;">🟩 4.2 Hard CI/CD Release Gates, Faithfulness Scoring &amp; Model Promotion Policy</h3>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin:0;">
    Every pull request modifying prompt templates, retrieval chunking, or routing logic automatically triggers <strong style="color:#58A6FF;">Amazon Bedrock Model Evaluation</strong> inside CI/CD (<code style="color:#D29922; background:#161B22; padding:1px 5px; border-radius:4px;">ci-bedrock-eval-gate.yaml</code>). Builds are programmatically blocked from deployment if grounded faithfulness falls below <code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">0.90</code> (<strong style="color:#58A6FF;">Profile A</strong>) or <code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">0.92</code> (<strong style="color:#A371F7;">Profile B</strong>), or if high-risk recall regresses below the <strong style="color:#3FB950;">SR 11-7</strong> baseline.
  </p>
</div>


```mermaid
%%{init: {"theme":"dark","themeVariables":{"background":"#0D1117","primaryColor":"#161B22","primaryTextColor":"#E6EDF3","lineColor":"#8B949E","fontFamily":"Segoe UI, sans-serif"}}}%%
flowchart LR
    C["Candidate model / prompt /<br/>router weights"] --> E["Bedrock Model Evaluation<br/>on N = 1,500 Golden Set"]
    E --> D{"All hard gates met?"}
    D -->|"Faithfulness >= 0.90<br/>PR-AUC >= 0.925<br/>Adversarial block = 100%<br/>P95 <= 2.5 s"| P["PASS: auto-promote to Shadow"]
    D -->|"Regression > 1.5% on critical recall<br/>or any PII / tenant leak"| F["FAIL: hard pipeline halt<br/>SNS alert to Model Risk owner"]
    classDef green fill:#0F2E1A,stroke:#3FB950,color:#E6EDF3,stroke-width:2px;
    classDef red fill:#3D1214,stroke:#F85149,color:#E6EDF3,stroke-width:2px;
    classDef purple fill:#2A1A4D,stroke:#A371F7,color:#E6EDF3,stroke-width:2px;
    classDef blue fill:#0D2A4A,stroke:#58A6FF,color:#E6EDF3,stroke-width:2px;
    class P green;
    class F red;
    class C,E purple;
    class D blue;
```
<div style="background-color:#161B22; border:1px solid #30363D; border-left:4px solid #3FB950; border-radius:6px; padding:12px 16px; margin-top:10px; margin-bottom:18px; color:#C9D1D9; font-size:13px; line-height:1.6;">
  <strong style="color:#3FB950;">Executive Inference (Chart 4.2-A — Zero-Trust Promotion Pipeline):</strong> Every model, prompt, or router weight change is gated by an automated <strong style="color:#58A6FF;">Bedrock Model Evaluation</strong> checkpoint before touching production. Candidate builds must simultaneously satisfy all four quantitative bars (<code style="color:#3FB950; background:#0D1117; padding:1px 5px; border-radius:4px;">Faithfulness &gt;= 0.90</code>, <code style="color:#3FB950; background:#0D1117; padding:1px 5px; border-radius:4px;">PR-AUC &gt;= 0.925</code>, <code style="color:#3FB950; background:#0D1117; padding:1px 5px; border-radius:4px;">100% adversarial block</code>, and <code style="color:#D29922; background:#0D1117; padding:1px 5px; border-radius:4px;">P95 &lt;= 2.5 s</code>) to advance to <strong style="color:#3FB950;">Profile C Shadow</strong>; any critical recall regression (<code style="color:#F85149; background:#0D1117; padding:1px 5px; border-radius:4px;">&gt; 1.5%</code>) or single PII/tenant leak triggers a hard pipeline halt and immediate SNS escalation to Model Risk Management.
</div>

* <span style="color:#3FB950;font-weight:700;">PASS (auto-promote to Shadow):</span> <code style="color:#3FB950;background:#161B22;padding:1px 5px;border-radius:4px;">Faithfulness &gt;= 0.90</code> **AND** <code style="color:#3FB950;background:#161B22;padding:1px 5px;border-radius:4px;">PR-AUC &gt;= 0.925</code> **AND** <code style="color:#F85149;background:#161B22;padding:1px 5px;border-radius:4px;">Adversarial Block = 100%</code> **AND** <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">P95 Latency &lt;= 2.5s</code>.
* <span style="color:#F85149;font-weight:700;">FAIL (hard pipeline halt):</span> any regression <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">&gt; 1.5%</code> on critical recall, or any single PII / tenant-isolation leak, blocks deployment and notifies the Model Risk owner via <strong style="color:#58A6FF;">Amazon SNS</strong>.

<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-bottom:20px; font-weight:400; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#F85149; border-left:4px solid #F85149; padding-left:10px; margin-top:0; margin-bottom:10px;font-weight:400;  font-size:16px;">🟥 4.3 Amazon Bedrock Guardrails Policy Specification &amp; Prompt-Injection Defense (L3, L4 &amp; L18)</h3>
  <div style="background-color:#161B22; border-left:4px solid #58A6FF; padding:10px 14px; margin:10px 0; border-radius:4px; font-size:13px; color:#C9D1D9; line-height:1.55;">
  <strong style="color:#58A6FF;">AML Entity-Preservation &amp; Stateless HMAC Tokenization Rule (&sect;4.3, &sect;6.3.1):</strong><br>
  &bull; <strong>Natural-Person NPPI (Tokenized Pre-RAG):</strong> SSNs, personal bank accounts, individual names, DOBs, and emails are masked before RAG/LLM execution using keyed truncated HMAC tokens (<code>[PERSON_7f3a9c]</code>, <code>[ACCT_4b91e2]</code>) for deterministic cross-document correlation within a case without a global PII directory, while storing encrypted per-case re-hydration mappings in <code>pii_token_vault</code> (&sect;5.1, 24h–30d TTL) exclusively so authorized investigators in the Layer 16 HITL Portal can view cleartext NPPI under RBAC + CloudTrail audit logging.
<br>
  &bull; <strong>Corporate &amp; Watchlist Entities (Preserved for Screening &amp; RAG):</strong> Legal entity names (e.g., <em>Caspian Freight Ltd</em>), BIC/SWIFT codes, and vessel identifiers remain unmasked during deterministic OFAC/PEP screening and Layer 11 RAG adverse-media retrieval so compliance reasoning is never blinded.
</div>


  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:12px;">
    Financial payment narratives and external KYC attachments represent untrusted input surfaces susceptible to direct instruction overrides and indirect RAG corpus poisoning. Hermes validates resilience against structured red-team attack vectors—enforcing multi-stage <strong style="color:#58A6FF;">Amazon Bedrock Guardrails</strong> scanning at document ingestion (<strong style="color:#58A6FF;">Layer 4</strong>), live inference (<strong style="color:#58A6FF;">Layer 3</strong>), and tool returns (<strong style="color:#58A6FF;">Layer 15</strong>) to achieve <code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">&gt;= 99.5%</code> injection block rates:
  </p>
   <ol style="color:#C9D1D9; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:14px; padding-left:20px;">
   <li style="margin-bottom:6px;"><strong style="color:#D29922;">Deterministic PII Tokenization + Sensitive Information Filters (L3):</strong> Deterministic KMS-keyed NER/Regex tokenizer (&sect;6.3.1) masks natural-person <code style="color:#58A6FF;">SSN</code>, <code style="color:#58A6FF;">US_BANK_ACCOUNT_NUMBER</code>, <code style="color:#58A6FF;">CREDIT_DEBIT_NUMBER</code>, <code style="color:#58A6FF;">EMAIL</code>, and <code style="color:#58A6FF;">NAME</code> into stateless keyed-HMAC placeholders (<code style="color:#58A6FF;">[PERSON_7f3a9c]</code>, <code style="color:#58A6FF;">[ACCT_4b91e2]</code>)—while preserving corporate entity names and BICs unmasked—backed by Bedrock Guardrails PII defense-in-depth before prompts reach foundation models.</li>
   <li style="margin-bottom:6px;"><strong style="color:#3FB950;">Tiered Contextual Grounding Check (L18):</strong> Enforces threshold <code style="color:#58A6FF;">0.90</code> (<code style="color:#58A6FF;">0.92</code> for SAR/KYC synthesis) for both <em>Grounding</em> (entailment against retrieved Aurora RAG chunks) and <em>Relevance</em> (alignment with the user query) inline on <strong style="color:#A371F7;">Profile B</strong> workflows, and asynchronously via <strong style="color:#3FB950;">Profile C</strong> shadow replay for <strong style="color:#58A6FF;">Profile A</strong> fast-path screening (&sect;1.4.3).</li>
    <li style="margin-bottom:6px;"><strong style="color:#58A6FF;">Denied Topics &amp; Prompt Attack Shield (L3 &amp; L15):</strong> Blocks unauthorized financial/legal advice generation and enforces high-sensitivity prompt-attack detection on user prompts, uploaded PDFs, and <strong style="color:#58A6FF;">Layer 15</strong> tool-result payloads (&sect;6.3.1).</li>
    <li><strong style="color:#E6EDF3;">Over-Redaction Watch:</strong> Tracks the false-block rate (<code style="color:#58A6FF;">&lt; 2.0%</code> counter-metric, &sect;1.3); excessive masking degrades SAR narrative quality and is treated as a defect, not a safe default.</li>
  </ol>

  <div style="background-color:#161B22; border:1px solid #30363D; border-left:4px solid #D29922; border-radius:6px; padding:12px 16px; margin-top:12px; margin-bottom:14px; color:#C9D1D9; font-size:13px; line-height:1.6; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <strong style="color:#D29922;">Residency-Aware Grounding Architecture (Standard Tier vs. Strict Single-Region Tenants &mdash; &sect;3.7 / R-5):</strong> Because <strong style="color:#58A6FF;">AWS Bedrock Guardrails Standard Tier Contextual Grounding</strong> (required for multi-document SAR reasoning) mandates a cross-Region guardrail profile, <strong style="color:#58A6FF;">Hermes AI OS</strong> enforces a two-mode residency policy configured per tenant via <strong style="color:#58A6FF;">AWS AppConfig</strong>:
  <ul style="margin:6px 0 0 0; padding-left:20px;">
    <li style="margin-bottom:5px;"><strong style="color:#3FB950;">Mode A &mdash; U.S. Domestic Sovereign Tenants (Opt-In After Open Decision D-9 CISO/DPO Sign-Off):</strong> Authorizes single-country <code style="color:#58A6FF; background:#0D1117; padding:1px 5px; border-radius:4px;">us.guardrail</code> profiles (strictly bounded to <code style="color:#58A6FF;">us-east-1 / us-east-2 / us-west-2</code> with Legal/InfoSec sign-off) to run native <strong style="color:#58A6FF;">Standard Tier Contextual Grounding</strong> inline on Profile B.</li>
    <li><strong style="color:#F85149;">Mode B &mdash; Strict Single-Region Tenants (v1.0.7 Baseline Default — Zero Cross-Region Routing):</strong> Disables all cross-Region guardrail profiles; Layer 18 executes <strong style="color:#58A6FF;">Classic-Tier Single-Region Guardrails</strong> paired with an in-Region <strong style="color:#A371F7;">Bedrock Judge</strong> (<code style="color:#3FB950;">&gt;= 0.92</code> entailment) pinned to the tenant&rsquo;s home AWS Region (adding ~$0.32/1K in-Region judge token overhead vs. Mode A, &sect;3.8.1).</li>
  </ul>
</div>

  <div style="background-color:#161B22; border-left:4px solid #F85149; padding:12px 14px; font-size:13px; color:#C9D1D9; line-height:1.55;">
    <strong style="color:#F85149;">Ingestion-Time Corpus Poisoning Defense (Layer 4 Gate):</strong> Indirect prompt injections hidden inside external KYC PDFs, vendor disclosures, or SWIFT narrative attachments are neutralized <em>before</em> vector indexing. Every extracted <strong style="color:#58A6FF;">Amazon Textract</strong> chunk must pass <strong style="color:#58A6FF;">Amazon Bedrock Guardrails (Prompt Attack Shield)</strong> during Layer 4 ingestion; flagged chunks are quarantined to a security review bucket and blocked from entering <strong style="color:#58A6FF;">Aurora PostgreSQL (<code style="color:#58A6FF;">pgvector</code>)</strong>.
  </div>
</div>


<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-bottom:14px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#58A6FF; border-left:4px solid #58A6FF; padding-left:10px; margin-top:0; margin-bottom:10px; font-size:16px;">🟦 4.4 Online Evaluation, RAG Quality Metrics &amp; Production Feedback Loop
</h3>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin:0;">
    Because frontier LLMs cannot synthesize accurate regulatory narratives from missing or noisy context, <strong style="color:#58A6FF;">Hermes AI OS</strong> decouples retrieval evaluation from generation evaluation—independently tracking <strong style="color:#58A6FF;">Context Recall@K</strong>, <strong style="color:#58A6FF;">Context Precision</strong>, <strong style="color:#3FB950;">Answer Faithfulness</strong>, and <strong style="color:#3FB950;">Citation Attribution Accuracy</strong> across partitioned <strong style="color:#58A6FF;">Aurora pgvector</strong> hybrid search pipelines.
  </p>
</div>


Offline gates are necessary but not sufficient; production quality is monitored continuously.
<div style="background-color:#161B22; border:1px solid #30363D; border-left:4px solid #A371F7; border-radius:6px; padding:12px 16px; margin-top:12px; margin-bottom:10px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h4 style="color:#A371F7; margin-top:0; margin-bottom:6px; font-size:14.5px;">📋 Table 4.4-A &mdash; Production Telemetry Signals, Drift Triggers &amp; Continuous Feedback Loops</h4>
  <p style="color:#C9D1D9; font-size:13px; line-height:1.55; margin:0;">
    Connects live production telemetry to continuous model governance—detailing how sampled faithfulness scores, <strong style="color:#D29922;">L16 HITL Gateway</strong> analyst overrides, traffic-mix shifts, and incident post-mortems automatically feed new edge cases back into the versioned Golden Evaluation Suite:
  </p>
</div>


| <span style="color:#A371F7;">Signal</span> | Use | <span style="color:#58A6FF;">AWS Mechanism</span> |
| :--- | :--- | :--- |
| <span style="color:#A371F7;font-weight:700;"><span style="color:#A371F7;font-weight:700;">Live faithfulness sampling</span></span> | Score a sample of production responses with the L18 gate; alarm on rolling-window decay. | <span style="color:#58A6FF;font-weight:400;">Bedrock Guardrails / Model Evaluation + CloudWatch</span> |
| <span style="color:#A371F7;font-weight:700;"><span style="color:#D29922;font-weight:700;">Analyst override rate</span></span> | Where HITL reviewers disagree with the model, the case is queued for Golden-Set inclusion and root-cause review. | <span style="color:#58A6FF;font-weight:400;">HITL output → S3 → labeling queue</span> |
| <span style="color:#A371F7;font-weight:700;"><span style="color:#A371F7;font-weight:700;">Tier-mix & cost drift</span></span> | Alert if traffic shares move materially away from the 35/45/20 plan, signalling router or workload drift. | <span style="color:#58A6FF;font-weight:400;">CloudWatch custom metrics</span> |
| <span style="color:#A371F7;font-weight:700;"><span style="color:#F85149;font-weight:700;">Incident taxonomy</span></span> | Severity-classified model incidents (hallucinated citation, PII leak, mis-clear) with post-incident review and a regression item added to the Golden Set. | <span style="color:#58A6FF;font-weight:400;">Runbook + SNS + ticketing</span> |


<div style="background-color:#0D1117; border:1px solid #30363D; border-left:4px solid #A371F7; border-radius:8px; padding:16px; margin-top:12px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h4 style="color:#A371F7; margin-top:0; margin-bottom:8px; font-size:14.5px;">🟪 4.4.1 Stratified Blind QA Back-Testing Audit (Eliminating AML Label-Lag &amp; Survivorship Bias)</h4>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:10px;">
    Harvesting retraining labels exclusively from escalated <strong style="color:#D29922;">L16 HITL Gateway</strong> cases (<code style="color:#F85149;">P &ge; 0.18</code>) introduces severe <strong>survivorship bias</strong>: if Band 1 (<code style="color:#3FB950;">P &lt; 0.0625</code>) or Band 2A (<code style="color:#58A6FF;">0.0625&ndash;0.14</code>) silently auto-clears a true suspicious wire, it never enters HITL—and downstream lookbacks often lag by <code style="color:#D29922;">30&ndash;180 days</code>.
  </p>
  <ul style="color:#C9D1D9; font-size:13.5px; line-height:1.6; margin:0; padding-left:20px;">
    <li style="margin-bottom:5px;"><strong style="color:#A371F7;">Mandatory 1%&ndash;2% Weekly Stratified Blind Audit (Profile C):</strong> Each week, <strong style="color:#58A6FF;">Amazon EventBridge</strong> silently samples <code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">1%&ndash;2%</code> of auto-cleared Band 1 and Band 2A clearances (stratified by high-risk corridors and dollar deciles) and routes them without model scores attached to senior QA compliance investigators for blind disposition.</li>
    <li><strong style="color:#3FB950;">Unbiased Production FNR &amp; Layer 6 Retraining Input:</strong> Measures true empirical <strong>Production False Negative Rate (FNR)</strong> against the <code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">&le; 1.0%</code> safety counter-metric (&sect;1.3) and feeds inverse-probability-weighted negative labels back into <strong style="color:#58A6FF;">Layer 6 ONNX</strong> retraining (&sect;3.5).</li>
  </ul>
</div>

<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-bottom:14px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#3FB950; border-left:4px solid #3FB950; padding-left:10px; margin-top:0; margin-bottom:10px; font-size:16px;">🟩 4.5 Portfolio Sandbox Proof-of-Concept (8-Week Lean Build)</h3>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin:0;">
    To bridge enterprise architectural rigor with rapid, hands-on portfolio execution, this subsection scopes a self-contained <strong style="color:#3FB950;">8-week buildable MVP</strong> that proves every core governance invariant—tenant RLS isolation, sub-18ms routing, 3-turn trajectory caps, and automated Bedrock evaluation gates—while operating within a lean developer sandbox budget.
  </p>
</div>

<p style="color:#8B949E; font-size:12.5px;"><em>Schedule Mapping Note:</em> This 8-week sandbox sprint plan represents an accelerated single-engineer prototype track for Release 1.0/1.5 components; the authoritative enterprise delivery schedule is governed by the unified 16-week roadmap in <strong>&sect;1.4.1</strong> and <strong>&sect;10.1</strong>.</p>


<blockquote style="border-left:4px solid #F85149; background-color:#161B22; padding:10px 14px; margin:10px 0; font-size:13px; color:#C9D1D9;">
  <strong style="color:#F85149;">Mandatory Sandbox Account Isolation Rule (&sect;4.5):</strong> Any Streamlit or AWS App Runner interactive prototype is deployed strictly inside an <strong>isolated, non-production Sandbox AWS Account</strong> populated exclusively with synthetic/anonymized test fixtures—never connected to the network-isolated (no-public-Internet) production VPC, AWS Direct Connect, or live customer NPPI.

</blockquote>


<div style="background-color:#161B22; border:1px solid #30363D; border-left:4px solid #58A6FF; border-radius:6px; padding:12px 16px; margin-top:12px; margin-bottom:16px; color:#C9D1D9; font-size:13px; line-height:1.6;">
  <strong style="color:#58A6FF;">Unified AI Development Workbench (Amazon SageMaker Unified Studio):</strong> All prompt engineering, <strong style="color:#A371F7;">ONNX Complexity Router (L6)</strong> training, <strong style="color:#58A6FF;">Bedrock Model Evaluation</strong> runs, and golden dataset curation occur inside <strong style="color:#58A6FF;">Amazon SageMaker Unified Studio</strong> within the private VPC—providing unified IAM Identity Center governance, built-in data catalog access, and direct promotion to <strong style="color:#58A6FF;">SageMaker Model Registry (L14)</strong> without local laptop data extracts.
</div>

<h4 style="color:#3FB950; margin-top:12px; margin-bottom:8px; font-size:14.5px;">📋 Table 4.5-A &mdash; 8-Week Portfolio Sandbox Proof-of-Concept Sprint Schedule</h4>
<p style="color:#C9D1D9; font-size:13px; line-height:1.55; margin-top:4px; margin-bottom:10px;">
  Sequences the lean, four-sprint build plan required to prove every core governance invariant—RLS tenant isolation, sub-18ms routing, 3-turn trajectory caps, and automated Bedrock faithfulness gates—inside a cost-controlled developer sandbox prior to enterprise multi-AZ rollout:
</p>


<!--To demonstrate live, end-to-end execution for Model PM interviews while reinforcing <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">SAA-C03</code> and <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">MLA-C02</code> exam domains, **Release v1.0-MVP** scopes a working reference build:-->

| <span style="color:#58A6FF;">Build Sprint</span> | <span style="color:#A371F7;">Deliverable Milestone</span> | <span style="color:#58A6FF;">Core AWS Services Configured</span> | <span style="color:#3FB950;">Verification Artifact</span> |
| :--- | :--- | :--- | :--- |
| <span style="color:#58A6FF;font-weight:700;">**Weeks <br> 1–2**</span> | <span style="color:#A371F7;font-weight:400;"><span style="color:#58A6FF;font-weight:700;">No-Public-Internet VPC & Data Foundation</span></span> | <span style="color:#58A6FF;font-weight:400;">VPC, private subnets, S3 buckets (<code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">raw/</code>, <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">eval/</code>, <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">worm-audit/</code>), KMS key, Aurora PostgreSQL (<code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">pgvector</code> + RLS)</span> | <span style="color:#3FB950;font-weight:400;">AWS architecture diagram + SQL RLS isolation test log</span> |
| <span style="color:#58A6FF;font-weight:700;">**Weeks 3–4**</span> | <span style="color:#A371F7;font-weight:400;"><span style="color:#F85149;font-weight:700;">RAG Ingestion & Guardrails Pipeline</span></span> | <span style="color:#58A6FF;font-weight:400;">Amazon Textract, Custom Ingestion Pipeline (Textract + Guardrails + Titan Embeddings v2 + Partitioned Aurora pgvector), Bedrock Guardrails (PII + <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">0.90</code> grounding)</span> | <span style="color:#3FB950;font-weight:400;">Live verification of PII redaction and ungrounded-answer blocking</span> |
| <span style="color:#58A6FF;font-weight:700;">**Weeks 5–6**</span> | <span style="color:#A371F7;font-weight:400;"><span style="color:#A371F7;font-weight:700;">Predictive Router & Golden Evals</span></span> | <span style="color:#58A6FF;font-weight:400;">In-Process ONNX (ECS Fargate) + SageMaker Model Registry , Bedrock (<code style="color:#A371F7;background:#161B22;padding:1px 5px;border-radius:4px;">Nova Micro</code> vs. <code style="color:#3FB950;background:#161B22;padding:1px 5px;border-radius:4px;">Claude Sonnet</code>), Bedrock Model Evaluation (<code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">50-prompt</code> MVP Golden Set)</span> | <span style="color:#3FB950;font-weight:400;">Side-by-side eval benchmark metrics + cost-per-1K calculator</span> |
|<span style="color:#58A6FF;font-weight:700;">**Weeks 7–8**</span> | <span style="color:#A371F7;font-weight:400;"><span style="color:#D29922;font-weight:700;">HITL Escalation, WORM Audit & UI</span></span> | <span style="color:#58A6FF;font-weight:400;">Step Functions Standard (<code>.waitForTaskToken</code>) + SQS FIFO, S3 Object Lock (<em>use 1-day retention &mdash; see warning #1</em>), CloudWatch dashboard, <strong>Streamlit UI on AWS App Runner</strong> (<em>isolated non-prod sandbox account &amp; synthetic data only &mdash; see warning #2</em>)</span> | <span style="color:#3FB950;font-weight:400;">Interactive demo + GitHub repository with PRD v1.0.7</span> |



**<span style="color:#58A6FF;font-weight:700;">Chart 4.5-A — 8-Week Capstone Gantt (illustrative start date)</span>**

```mermaid
%%{init: {"theme":"dark","themeVariables":{"background":"#0D1117","primaryTextColor":"#E6EDF3","textColor":"#E6EDF3","sectionBkgColor":"#161B22","altSectionBkgColor":"#0D1117","gridColor":"#30363D","taskBkgColor":"#58A6FF","taskBorderColor":"#58A6FF","taskTextColor":"#0D1117","taskTextOutsideColor":"#E6EDF3","activeTaskBkgColor":"#A371F7","activeTaskBorderColor":"#A371F7","doneTaskBkgColor":"#3FB950","doneTaskBorderColor":"#3FB950","critBkgColor":"#F85149","critBorderColor":"#F85149","todayLineColor":"#D29922","fontFamily":"Segoe UI, sans-serif"}}}%%
gantt
    title Hermes AWS Capstone MVP - 8 Weeks (illustrative dates)
    dateFormat  YYYY-MM-DD
    axisFormat  Wk %W
    section Foundation (Blue)
    No-Public-Internet VPC, KMS, S3 buckets      :a1, 2026-12-07, 7d
    Aurora pgvector + RLS isolation tests :a2, after a1, 7d
    section Safety and RAG (Red)
    Textract and RAG ingestion            :crit, b1, after a2, 7d
    Guardrails PII + 0.90 grounding       :crit, b2, after b1, 7d
    section Model PM Core (Purple)
    In-process ONNX router (ECS Fargate)  :active, c1, after b2, 7d
    Golden evals and cost-per-1K          :active, c2, after c1, 7d
    section HITL and Audit (Amber and Green)
    Step Functions + HITL escalation       :d1, after c2, 7d
    WORM audit, dashboard, Streamlit demo :done, d2, after d1, 7d
```
<div style="background-color:#161B22; border:1px solid #30363D; border-left:4px solid #3FB950; border-radius:6px; padding:12px 16px; margin-top:10px; margin-bottom:18px; color:#C9D1D9; font-size:13px; line-height:1.6;">
  <strong style="color:#3FB950;">Executive Inference (Chart 4.5-A — De-Risked Sandbox Critical Path):</strong> By establishing the <strong style="color:#58A6FF;">Aurora PostgreSQL RLS</strong> storage invariant and <strong style="color:#58A6FF;">KMS PII Token Vault</strong> in Weeks 1&ndash;2 before layering hybrid RAG, ONNX routing, and <strong style="color:#A371F7;">LangGraph</strong> bounded agents in Weeks 3&ndash;6, the capstone critical path guarantees that security and auditability are validated first—culminating in an end-to-end <strong style="color:#3FB950;">Bedrock Model Evaluation</strong> scorecard and live interactive demo by Week 8.
</div>

<div style="background-color:#161B22; font-weight:400; border-left:4px solid #D29922; padding:14px 18px; border-radius:6px; margin:14px 0; font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif; color:#E6EDF3; font-size:13.5px; line-height:1.55;">
<div style="font-size:12px; font-weight:400; letter-spacing:0.8px; color:#D29922; text-transform:uppercase; margin-bottom:6px;">🟧 MVP SANDBOX WARNINGS (READ BEFORE BUILDING)</div>
<strong>1. Object Lock Compliance mode is irreversible.</strong> A 2,555-day Compliance-mode lock on a sandbox bucket cannot be shortened or removed by anyone, including the root user, and the bucket cannot be fully deleted until retention expires. For the capstone, use a <strong>1-day retention</strong> (or Governance mode) to demonstrate the control; reserve the 7-year setting for the production reference design.<br><br>
<strong>2. Non-Production Sandbox &amp; App Runner Demo Isolation (Release 1.0 / 1.5 Scope):</strong> This 8-week build implements <strong>Release 1.0 / 1.5 Scope</strong> (<strong>Hermes-Scribe Profile B</strong> + <strong>Hermes-Sim Profile C</strong> + <strong>Thin VPC HITL Portal</strong>). Any public-facing <strong>Streamlit / AWS App Runner</strong> interactive demo must run strictly inside a <strong>separate, non-production Sandbox AWS Account</strong> populated exclusively with synthetic/anonymized data—never connected to the network-isolated (no-public-Internet) production PrivateLink VPC or live customer NPPI.
<br><br>

<strong>3. The "&lt; $35/month" sandbox claim in the earlier draft is not credible for this topology.</strong> Six interface VPC endpoints across two AZs bill hourly per endpoint per AZ (roughly $7/month each, on the order of $80+/month before any compute), and Aurora Serverless v2 adds a minimum-capacity cost unless auto-pause is used. Budget separately, verify against current AWS pricing, and tear down between sessions; the capstone can reduce cost by using one AZ and only the endpoints needed for the sprint in progress.<br><br>

</div>

---
<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#3FB950; border-left:4px solid #3FB950; padding-left:10px; margin-top:0; margin-bottom:12px; font-size:16px;">🧪 4.6 Multi-Layer Verification &amp; Sandbox Testing Strategy</h3>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:12px;">
    To validate deterministic safety invariants alongside probabilistic LLM behavior without incurring idle VPC endpoint overhead during development, <strong style="color:#58A6FF;">Hermes AI OS</strong> enforces a three-tier testing pyramid:
  </p>

  <h4 style="color:#3FB950; margin-top:12px; margin-bottom:6px; font-size:14.5px;">📋 Table 4.6-A &mdash; Three-Tier Verification Pyramid &amp; Sandbox Acceptance Criteria</h4>
<p style="color:#C9D1D9; font-size:13px; line-height:1.55; margin-top:0; margin-bottom:10px;">
  Defines the deterministic unit tests, synthetic <strong style="color:#58A6FF;">Amazon Bedrock</strong> benchmark runs, and asynchronous <strong style="color:#3FB950;">Profile C</strong> shadow replay checks executed to verify compliance, accuracy, and unit-cost targets before production promotion:
</p>

  <table style="width:100%; border-collapse:collapse; font-size:13.5px; color:#C9D1D9; line-height:1.5;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;">
        <th style="width:22%; text-align:left; padding:10px; color:#58A6FF; font-weight:700;">Test Tier</th>
        <th style="width:43%; text-align:left; padding:10px; color:#E6EDF3; font-weight:700;">What Is Verified</th>
        <th style="width:35%; text-align:left; padding:10px; color:#3FB950; font-weight:700;">Pass Criteria / Gate</th>
      </tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:10px; color:#58A6FF; font-weight:700;">1. Deterministic Policy &amp; RLS Tests</td>
        <td style="padding:10px; color:#C9D1D9;">Automated unit tests on <strong style="color:#58A6FF;">OPA Rego</strong> rules (Layer 10 3-turn cap), <strong style="color:#58A6FF;">KMS PII Token Vault</strong> round-trips, and <strong style="color:#58A6FF;">Aurora PostgreSQL RLS</strong> cross-tenant query isolation.</td>
        <td style="padding:10px; color:#3FB950;"><code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">100%</code> pass rate; <code style="color:#F85149; background:#161B22; padding:1px 5px; border-radius:4px;">0</code> cross-tenant rows returned in CI.</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="padding:10px; color:#A371F7; font-weight:700;">2. Synthetic Bedrock Eval Harness</td>
        <td style="padding:10px; color:#C9D1D9;">Executes <code style="color:#D29922; background:#161B22; padding:1px 5px; border-radius:4px;">golden_aml_kyc_1500.jsonl</code> (synthetic SWIFT wires, KYC PDFs, and prompt-injection probes) via pay-per-token <strong style="color:#58A6FF;">Amazon Bedrock</strong> APIs.</td>
        <td style="padding:10px; color:#3FB950;">Faithfulness &gt;= 0.90; high-risk recall &gt;= 99.0% (FNR &le; 1.0% at 95% one-sided binomial CI, N &ge; 299 positives) at MRM-approved operating cutoff (proposed P = 0.18, Open Decision D-1).
      </td>
      </tr>
      <tr style="vertical-align:top;">
        <td style="padding:10px; color:#D29922; font-weight:700;">3. Profile C Shadow Replay</td>
        <td style="padding:10px; color:#C9D1D9;">Replays historical transaction batches asynchronously through the <strong style="color:#A371F7;">Predictive Router</strong> and <strong style="color:#58A6FF;">Valkey Cache</strong> to benchmark latency and token savings.</td>
        <td style="padding:10px; color:#3FB950;"><code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">40%&ndash;60%</code> cost reduction vs. all-Pro baseline; P95 <code style="color:#D29922; background:#161B22; padding:1px 5px; border-radius:4px;">&lt; 450 ms</code>.</td>
      </tr>
    </tbody>
  </table>
</div>

<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#3FB950; border-left:4px solid #3FB950; padding-left:10px; margin-top:0; margin-bottom:10px; font-size:16px;">✅ 4.7 End-to-End System Integration Verification Checklist &amp; Lineage Confirmation</h3>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:12px;">
    Prior to production promotion, Platform Engineering, InfoSec, and Model Risk Management execute this end-to-end integration verification checklist to confirm complete architectural lineage across all 19 AWS layers:
  </p>
  <table style="width:100%; border-collapse:collapse; font-size:13px; color:#C9D1D9; line-height:1.5;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;">
        <th style="width:12%; text-align:center; padding:9px; color:#58A6FF;">Check ID</th>
        <th style="width:30%; text-align:left; padding:9px; color:#E6EDF3;">Integration Boundary</th>
        <th style="width:42%; text-align:left; padding:9px; color:#3FB950;">Verification Test &amp; Lineage Proof</th>
        <th style="width:16%; text-align:center; padding:9px; color:#D29922;">Sign-Off Owner</th>
      </tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #21262D;"><td style="text-align:center; padding:8px; color:#58A6FF; font-weight:700; font-family:monospace;">INT-01</td><td style="padding:8px; font-weight:600; color:#E6EDF3;">VPC No-Public-Internet Perimeter (L1&ndash;L13)</td><td style="padding:8px;">VPC Reachability Analyzer confirms <code style="color:#F85149;">0</code> routes to IGW/NAT; all Bedrock/SageMaker/KMS traffic traverses PrivateLink ENIs.</td><td style="text-align:center; padding:8px;">Cloud Security</td></tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244;"><td style="text-align:center; padding:8px; color:#58A6FF; font-weight:700; font-family:monospace;">INT-02</td><td style="padding:8px; font-weight:600; color:#E6EDF3;">PII Vault &harr; HITL Re-Hydration (L3&ndash;L16)</td><td style="padding:8px;">Confirms Bedrock prompts &amp; S3 WORM logs contain <code style="color:#58A6FF;">[PERSON_7f3a9c]</code> tokens while authorized HITL UI resolves real PII.</td><td style="text-align:center; padding:8px;">Data Privacy / SecOps</td></tr>
      <tr style="border-bottom:1px solid #21262D;"><td style="text-align:center; padding:8px; color:#58A6FF; font-weight:700; font-family:monospace;">INT-03</td><td style="padding:8px; font-weight:600; color:#E6EDF3;">Router &harr; STP / Bedrock Grid (L5&ndash;L13)</td><td style="padding:8px;">Load test confirms <code style="color:#D29922;">&lt; 18 ms</code> warm ONNX routing, <code style="color:#3FB950;">&lt; 120 ms</code> STP bypass, and <code style="color:#D29922;">&lt; 450 ms</code> Profile A P95 SLA.</td><td style="text-align:center; padding:8px;">Platform Eng</td></tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244;"><td style="text-align:center; padding:8px; color:#58A6FF; font-weight:700; font-family:monospace;">INT-04</td><td style="padding:8px; font-weight:600; color:#E6EDF3;">Aurora Partitioned RLS &amp; Cache (L5, L11)</td><td style="padding:8px;">Adversarial cross-tenant test returns <code style="color:#3FB950;">0 rows</code> across SQL, HNSW vector search, and Valkey composite keys.</td><td style="text-align:center; padding:8px;">Database / Security</td></tr>
      <tr style="vertical-align:top;"><td style="text-align:center; padding:8px; color:#58A6FF; font-weight:700; font-family:monospace;">INT-05</td><td style="padding:8px; font-weight:600; color:#E6EDF3;">Grounding Gate &harr; WORM Lineage (L18&ndash;L19)</td><td style="padding:8px;">Every decision seals <code style="color:#A371F7;">prompt_sha</code> + <code style="color:#58A6FF;">model_arn</code> + <code style="color:#3FB950;">faithfulness_score</code> in S3 Object Lock Compliance Mode.</td><td style="text-align:center; padding:8px;">MRM Lead</td></tr>
    </tbody>
  </table>
</div>



<h2 id="s5" style="color:#58A6FF;border-bottom:2px solid #58A6FF;padding-bottom:6px;margin-top:28px;">🟦 5. Data Architecture & Multi-Tenant Storage Invariant (Layer 11)</h2>

<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-bottom:14px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin:0;">
    Enterprise RAG deployments frequently collapse under operational sprawl when teams maintain separate vector databases, graph engines, relational metadata stores, and agent checkpoint caches. <strong style="color:#58A6FF;">Hermes AI OS</strong> enforces a single, ACID-compliant storage invariant—consolidating partitioned <strong style="color:#58A6FF;">pgvector</strong> embeddings, lexical BM25 indexes, LangGraph checkpoints, and <strong style="color:#F85149;">Row-Level Security (RLS)</strong> tenant boundaries inside <strong style="color:#58A6FF;">Amazon Aurora PostgreSQL (Layer 11)</strong>.
  </p>
</div>


<div style="background-color:#161B22; border-left:4px solid #58A6FF; padding:14px 18px; border-radius:6px; margin:14px 0; font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif; color:#E6EDF3; font-size:13.5px; line-height:1.55;">
<div style="font-size:12px; font-weight:700; letter-spacing:0.8px; color:#58A6FF; text-transform:uppercase; margin-bottom:6px;">🟦 SINGLE STORAGE INVARIANT</div>
All transactional state, policy vector embeddings, agent checkpoints, and routing telemetry are unified inside <strong>Amazon Aurora PostgreSQL (Serverless v2)</strong> with <code>pgvector</code> and database-enforced <strong>Row-Level Security (RLS)</strong>.
</div>

<h3 style="color:#58A6FF;border-left:4px solid #58A6FF;padding-left:10px;">🟦 5.1 Aurora PostgreSQL (pgvector + tsvector + RLS) Reference Schema</h3>

<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-bottom:14px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">

  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin:0;">
    To eliminate cross-database sync drift and enforce tenant isolation at the storage engine level, <strong style="color:#58A6FF;">Hermes AI OS</strong> stores dense vector embeddings (<code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">pgvector</code>), full-text lexical tokens (<code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">tsvector</code>), and document lineage inside a single <strong style="color:#58A6FF;">LIST-partitioned</strong> table protected by mandatory <code style="color:#F85149; background:#161B22; padding:1px 5px; border-radius:4px;">FORCE ROW LEVEL SECURITY</code> policies bound to the authenticated session&rsquo;s <code style="color:#D29922; background:#161B22; padding:1px 5px; border-radius:4px;">app.current_tenant_id</code>.
  </p>
</div>


<div style="background-color:#161B22; border:1px solid #30363D; border-left:4px solid #58A6FF; border-radius:6px; padding:12px 16px; margin-top:12px; margin-bottom:16px; color:#C9D1D9; font-size:13px; line-height:1.6;">
  <strong style="color:#58A6FF;">HNSW + RLS Recall Guarantee (v1.0.7 Invariant):</strong> Because global HNSW vector graph traversals can suffer recall drop-off when <code style="color:#58A6FF; background:#0D1117; padding:1px 5px; border-radius:4px;">ROW LEVEL SECURITY</code> filters out small-tenant rows post-search, <strong style="color:#58A6FF;">Hermes AI OS</strong> enforces <strong>PostgreSQL declarative LIST partitioning by <code style="color:#58A6FF; background:#0D1117; padding:1px 5px; border-radius:4px;">tenant_id</code></strong> (each partition maintaining its own local HNSW index) paired with <code style="color:#3FB950; background:#0D1117; padding:1px 5px; border-radius:4px;">SET hnsw.iterative_scan = relaxed_order;</code>—guaranteeing <code style="color:#3FB950; background:#0D1117; padding:1px 5px; border-radius:4px;">&gt;= 98%</code> recall at <code style="color:#D29922; background:#0D1117; padding:1px 5px; border-radius:4px;">&lt; 35 ms</code> P95 across every tenant tier.
</div>


```sql
-- Hermes AI OS (v1.0.7) — Unified Partitioned Storage Invariant (Layer 11: Amazon Aurora PostgreSQL 16.8+ / 17.x for pgvector >= 0.8.2 & hnsw.iterative_scan)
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
```

<div style="background-color:#161B22; border-left:4px solid #58A6FF; padding:12px 16px; margin:14px 0; border-radius:4px; font-size:13px; font-weight:400;  color:#C9D1D9; line-height:1.6;">
  <strong style="color:#58A6FF;">Normative Amendment CR-1 — PostgreSQL 16.14 Hardened Extension &amp; Signed Context DDL (<code>migrations/001</code>–<code>003</code>):</strong><br/>
  Deploys three LF-normalized, cryptographically bound SQL migrations verified in <code style="color:#79C0FF;">docs/prd/week0_ci_evidence_final.txt</code> (<strong>32/32 passed</strong>): <br> (1) <code style="color:#79C0FF;">migrations/001_baseline_schema.sql</code><br> (SHA-256: <code style="color:#79C0FF;">431568a6d670bec433cb69214d218127b537d4dcd838c2f3555ae6ddbb80cae3</code>) <br> establishing the baseline schema and idempotent <code style="color:#79C0FF;">hermes_app_role</code> (<code style="color:#79C0FF;">NOBYPASSRLS</code>) bootstrap;<br> <br> (2) <code style="color:#79C0FF;">migrations/002_cr1_extensions.sql</code><br> (SHA-256: <code style="color:#79C0FF;">acce9be149ca90954dad9b56073f98b3a9b0f776b3d6908f0b71136c0ed9185f</code>) <br>  dropping <code style="color:#79C0FF;">NOT NULL</code> on <code style="color:#79C0FF;">hitl_cases.task_token_encrypted</code> for <code style="color:#79C0FF;">SECURITY DEFINER</code> token wipe (<code style="color:#79C0FF;">fn_wipe_terminal_hitl_tokens</code>) enforcing a hard <code style="color:#79C0FF;">GREATEST(COALESCE(p_min_age, INTERVAL '1 minute'), INTERVAL '1 minute')</code> floor (<code style="color:#79C0FF;">[Proposed: 1-minute grace window]</code>) anchored to <code style="color:#79C0FF;">trg_hitl_touch_status</code> (<code style="color:#79C0FF;">fn_touch_hitl_status()</code>), plus <code style="color:#79C0FF;">case_status</code>, <code style="color:#79C0FF;">parent_case_id</code>, <code style="color:#79C0FF;">escalation_seq</code> uniqueness, <code style="color:#79C0FF;">requires_dual_control</code> + <code style="color:#79C0FF;">chk_dual_control_completion</code>, <code style="color:#79C0FF;">trg_hitl_guard_flags</code>, <code style="color:#79C0FF;">RESTRICTIVE</code> DB SAR RLS on <code style="color:#79C0FF;">hitl_cases</code> + <code style="color:#79C0FF;">hitl_cases_default</code>, <code style="color:#79C0FF;">legal_hold</code> delete/release triggers on <code style="color:#79C0FF;">pii_token_vault</code>, full-row <code style="color:#79C0FF;">SEALED</code> immutability (<code style="color:#79C0FF;">NEW IS DISTINCT FROM OLD</code> via <code style="color:#79C0FF;">trg_outbox_guard_sealed</code>), <code style="color:#79C0FF;">event_inbox</code>, <code style="color:#79C0FF;">https://</code> composite-PK <code style="color:#79C0FF;">tenant_callbacks</code>, and composite-PK LangGraph tables (<code style="color:#79C0FF;">checkpoints</code>, <code style="color:#79C0FF;">checkpoint_writes</code>, <code style="color:#79C0FF;">checkpoint_blobs</code> via <code style="color:#79C0FF;">TenantAwarePostgresSaver</code>); and <br> <br>(3) <code style="color:#79C0FF;">migrations/003_signed_tenant_context.sql</code><br> (SHA-256: <code style="color:#79C0FF;">594b48605751d9169de6649a83a9ee49e16a645eb1b1b76e729f45dff5a0ee3c</code>) <br> enforcing cryptographic HMAC session binding (<code style="color:#79C0FF;">hermes_bind_session_context()</code> with <code style="color:#79C0FF;">app.current_actor_id</code>) across all tenant tables so raw <code style="color:#79C0FF;">SET LOCAL app.current_tenant_id</code> alone never grants row access.
</div>




<div style="background-color:#161B22; border-left:4px solid #F85149; padding:10px 14px; margin:10px 0; border-radius:4px; font-size:13px; color:#C9D1D9; line-height:1.55;">
  <strong style="color:#F85149;">Mandatory Multi-Tenant Isolation Acceptance Criteria (CI &amp; Runtime Gate):</strong><br>
<ul style="color:#C9D1D9; font-size:13.5px; line-height:1.65; margin:0; padding-left:20px;">
    <li style="margin-bottom:6px;"><strong style="color:#F0F6FC;">Transaction-Scoped Session Binding:</strong> Every connection checked out from the RDS Proxy pool must execute <code style="color:#79C0FF; background:#0D1117; padding:1px 4px; border-radius:3px;">SELECT hermes_bind_session_context(:tenant_id, :actor_id, :is_sar_authorized, :issued_at_epoch, :key_id, :hmac_hex);</code> inside an explicit <code style="color:#79C0FF;"><br> BEGIN ... COMMIT</code> block, preventing cross-tenant session bleed across pooled connections.</li>
        <li style="margin-bottom:6px;"><strong style="color:#F0F6FC;">FORCE RLS Enforcement (CR-6):</strong> All 9 tenant-scoped parent tables (<code style="color:#79C0FF;">compliance_knowledge_chunks</code>, <code style="color:#79C0FF;">pii_token_vault</code>, <code style="color:#79C0FF;">decision_outbox</code>, <code style="color:#79C0FF;">hitl_cases</code>, <code style="color:#79C0FF;">event_inbox</code>, <code style="color:#79C0FF;">tenant_callbacks</code>, <code style="color:#79C0FF;">checkpoints</code>, <code style="color:#79C0FF;">checkpoint_writes</code>, and <code style="color:#79C0FF;">checkpoint_blobs</code>) plus default partitions (<code style="color:#79C0FF;">hitl_cases_default</code> and <code style="color:#79C0FF;">compliance_knowledge_chunks_default</code>) enforce <code style="color:#79C0FF;">ALTER TABLE ... FORCE ROW LEVEL SECURITY</code> under non-superuser <code style="color:#79C0FF;">hermes_app_role</code> (<code style="color:#79C0FF;">NOBYPASSRLS</code>).</li>
   <li style="margin-bottom:0;"><strong style="color:#F0F6FC;">Fail-Closed Missing or Unverified Context Guard:</strong> Any query executed without a valid <code style="color:#FF7B72; background-color:#21262D; padding:2px 5px; border-radius:4px;">app.current_tenant_id</code> and HMAC-verified <code style="color:#FF7B72; background-color:#21262D; padding:2px 5px; border-radius:4px;">app.ctx_verified = 'true'</code> (set exclusively by <code style="color:#79C0FF;">hermes_bind_session_context()</code>) raises <code style="color:#FF7B72;">ERR_TENANT_CONTEXT_MISSING</code> or <code style="color:#FF7B72;">HERMES_CTX_HMAC_MISMATCH</code> (raw <code style="color:#79C0FF;">SET LOCAL</code> spoofs or empty/<code style="color:#79C0FF;">NULL</code> casts fail closed to zero rows or explicit SQL exception).</li>

  </ul>
</div>


<div style="background-color:#161B22; border:1px solid #30363D; border-left:4px solid #3FB950; border-radius:6px; padding:12px 16px; margin-top:12px; margin-bottom:16px; color:#C9D1D9; font-size:13px; line-height:1.6; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <strong style="color:#3FB950;">Aurora PostgreSQL HNSW RAM Compression (<code>halfvec</code>) &amp; RDS Proxy Transaction Guard (Layer 11):</strong>
  <ul style="margin:6px 0 0 0; padding-left:20px;">
    <li style="margin-bottom:6px;"><strong style="color:#58A6FF;">50% HNSW Index RAM Reduction via <code>HALFVEC(1024)</code>:</strong> Storing vector embeddings as 16-bit <code style="color:#58A6FF; background:#0D1117; padding:1px 5px; border-radius:4px;">HALFVEC(1024)</code> (<code style="color:#58A6FF;">halfvec_cosine_ops</code>) cuts <strong style="color:#58A6FF;">Amazon Aurora PostgreSQL</strong> memory usage in half with &lt;0.3% recall delta—allowing 50+ enterprise tenant partitions and shared <code style="color:#58A6FF;">_default</code> sandbox partitions (&lt;100K chunks) to stay hot in RAM within our <strong style="color:#3FB950;">8-ACU ($700/mo)</strong> Aurora budget (&sect;3.2.1).</li>
    <li><strong style="color:#F85149;">Amazon RDS Proxy Transaction-Mode Enforcement:</strong> Because <strong style="color:#58A6FF;">Amazon RDS Proxy</strong> shares database connections across transactions, <code style="color:#58A6FF; background:#0D1117; padding:1px 5px; border-radius:4px;"><code style="color:#79C0FF; background:#0D1117; padding:1px 4px; border-radius:3px;">SELECT hermes_bind_session_context(...)</code> (evaluated against RLS predicate <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">tenant_id = NULLIF(current_setting('app.current_tenant_id', true), '')</code>) works <em>only</em> inside an explicit <code style="color:#58A6FF;">BEGIN ... COMMIT</code> block. An <strong style="color:#58A6FF;">SQLAlchemy / psycopg</strong> middleware guard rejects any query running outside an active tenant-bound transaction—guaranteeing fail-closed <code style="color:#3FB950;">0-row</code> cross-tenant isolation.</li>
  </ul>
</div>


> **Implementation notes:** (1) <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;"><code style="color:#79C0FF; background:#0D1117; padding:1px 4px; border-radius:3px;">SELECT hermes_bind_session_context(:tenant_id, :actor_id, :is_sar_authorized, :issued_at_epoch, :key_id, :hmac_hex)</code> (evaluated against RLS predicate <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">tenant_id = NULLIF(current_setting('app.current_tenant_id', true), '')</code>) must be issued inside every transaction from the verified token claim; connection pools must never carry the setting across tenants. (2) The application role must **not** own the table and must not have <code style="color:#3FB950;background:#161B22;padding:1px 5px;border-radius:4px;">BYPASSRLS</code>. (3) Add <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">WITH CHECK</code> semantics for writes (a <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">FOR ALL</code> policy or separate <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">INSERT/UPDATE</code> policies) so tenants cannot write rows into another tenant's partition. (4) HNSW with RLS filtering can reduce recall if a tenant owns a small fraction of rows; test recall per tenant and consider per-tenant partitioning or iterative scans as scale grows.

<div style="background-color:#0D1117; border:1px solid #30363D; border-left:4px solid #58A6FF; border-radius:8px; padding:16px; margin-top:12px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h4 style="color:#58A6FF; margin-top:0; margin-bottom:8px; font-size:14.5px;">🟦 5.1.1 Zero-Downtime Blue-Green Embedding Upgrade &amp; HNSW Re-Indexing Protocol</h4>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:10px;">
    Upgrading <strong style="color:#58A6FF;">Amazon Titan Text Embeddings</strong> or modifying chunking windows (<code style="color:#58A6FF;">chunk_overlap</code>) changes the underlying vector geometry; overwriting <code style="color:#58A6FF;">HALFVEC(1024)</code> rows in-place corrupts cosine similarity. <strong style="color:#58A6FF;">Layer 11</strong> enforces a four-step zero-downtime migration protocol:
  </p>
  <ol style="color:#C9D1D9; font-size:13.5px; line-height:1.6; margin:0; padding-left:20px;">
    <li style="margin-bottom:5px;"><strong style="color:#58A6FF;">Dual-Version Schema &amp; Offline Batch Backfill:</strong> Track <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">embedding_model_version</code> alongside <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">corpus_version</code>; an offline <strong style="color:#58A6FF;">AWS Batch / ECS</strong> worker embeds chunks into a parallel green partition and builds its local <code style="color:#58A6FF;">halfvec_cosine_ops</code> HNSW graph without locking live reads.</li>
    <li style="margin-bottom:5px;"><strong style="color:#A371F7;">Profile C Recall@K Validation Gate:</strong> Run shadow retrieval evaluation (&sect;4.1) against the green partition; promotion is blocked unless <code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">Context Recall@5 &ge; 0.94</code> parity or improvement is verified.</li>
    <li style="margin-bottom:5px;"><strong style="color:#3FB950;">Atomic AppConfig Pointer Cutover &amp; Valkey Cache Isolation:</strong> Flip active <code style="color:#3FB950;">corpus_version</code> + <code style="color:#3FB950;">embedding_model_version</code> atomically via <strong style="color:#58A6FF;">AWS AppConfig</strong>—automatically invalidating stale <strong style="color:#58A6FF;">ElastiCache Valkey</strong> entries via the composite HMAC cache key (&sect;2.8).</li>
    <li><strong style="color:#D29922;">7-Day Rollback Window &amp; Partition Drop:</strong> Retain the blue partition read-only for <code style="color:#D29922;">7 days</code> for instant rollback before executing <code style="color:#F85149;">DROP TABLE</code> to reclaim Aurora buffer-pool RAM.</li>
  </ol>
</div>



<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-bottom:14px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#58A6FF; border-left:4px solid #58A6FF; padding-left:10px; margin-top:0; margin-bottom:10px; font-size:16px;">🟦 5.2 Hybrid Retrieval &amp; Re-Ranking Pipeline</h3>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin:0;">
    Pure semantic vector search frequently misses exact regulatory citations, BIC/SWIFT codes, and sanctions list identifiers, whereas keyword search alone misses conceptual paraphrases. <strong style="color:#58A6FF;">Hermes AI OS</strong> executes parallel semantic (<code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">HNSW</code>) and lexical (<code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">GIN tsvector</code>) queries inside <strong style="color:#58A6FF;">Aurora PostgreSQL</strong>, fuses candidate passages via <strong style="color:#A371F7;">Reciprocal Rank Fusion (RRF)</strong>, and applies a cross-encoder re-ranker (<strong style="color:#58A6FF;">Amazon Bedrock Rerank</strong>) to surface only the top-K high-precision citations.
  </p>
</div>

```mermaid
%%{init: {"theme":"dark","themeVariables":{"background":"#0D1117","primaryColor":"#161B22","primaryTextColor":"#E6EDF3","lineColor":"#8B949E","fontFamily":"Segoe UI, sans-serif"}}}%%
flowchart LR
    Q["Masked query<br/>(post-Guardrails)"] --> V["Dense search<br/>top-20 (cosine, RLS-scoped)"]
    Q --> T["Lexical filter (tsvector)<br/>exact citations e.g. 31 CFR 1020.320"]
    V --> M["Merge candidates"]
    T --> M
    M --> R["Bedrock Rerank<br/>(cohere.rerank-v3-5:0 in us-east-1)"]
    R --> K["Top-5 highest-entailment passages"]
    K --> G["Context assembly to LLM<br/>then L18 grounding gate"]
    classDef blue fill:#0D2A4A,stroke:#58A6FF,color:#E6EDF3,stroke-width:2px;
    classDef purple fill:#2A1A4D,stroke:#A371F7,color:#E6EDF3,stroke-width:2px;
    classDef green fill:#0F2E1A,stroke:#3FB950,color:#E6EDF3,stroke-width:2px;
    class Q,V,T,M blue;
    class R purple;
    class K,G green;
```

1. **<span style="color:#58A6FF;font-weight:700;">Dense Vector Search:</span>** Retrieve the top-20 candidate chunks using cosine similarity (<code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">&lt;=&gt;</code>), scoped automatically by <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">app.current_tenant_id</code>.
2. **<span style="color:#58A6FF;font-weight:700;">Lexical Keyword Filter (<code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">tsvector</code>):</span>** Intersect exact regulatory citations (e.g., <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">31 CFR 1020.320</code>) so rare statutory codes are never diluted by dense embeddings.
3. **<span style="color:#A371F7;font-weight:700;">Contextual Reranking:</span>** <strong style="color:#58A6FF;">Amazon Bedrock Rerank (<code style="color:#A371F7;background:#161B22;padding:1px 5px;border-radius:4px;">cohere.rerank-v3-5:0 in us-east-1</code>)</strong> compresses the top-20 candidates to the **top-5 highest-entailment passages** before context assembly. *(Confirm Rerank model availability in the target Region at build time.)*

---

<h2 id="s6" style="color:#F85149;border-bottom:2px solid #F85149;padding-bottom:6px;margin-top:28px;">🟥 6. No-Public-Internet VPC Security & Immutable Compliance Ledger (Layers 1–3, 12, 19)</h2>

<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-bottom:14px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin:0;">
    Tier-1 financial institutions prohibit customer transaction data or KYC records from traversing the public internet. This section defines <strong style="color:#58A6FF;">Hermes AI OS&rsquo;s</strong> defense-in-depth security perimeter: a private (no public Internet ingress/egress) <strong style="color:#58A6FF;">AWS PrivateLink VPC</strong> with zero Internet or NAT Gateways, tenant-isolated <strong style="color:#58A6FF;">AWS KMS</strong> envelope encryption, <strong style="color:#58A6FF;">OPA</strong> policy-as-code authorization, and tamper-proof retention-configurable (7-year default) <strong style="color:#58A6FF;">Amazon S3 Object Lock (WORM)</strong> compliance receipts.
  </p>
</div>


<div style="background-color:#161B22; border-left:4px solid #F85149; padding:14px 18px; border-radius:6px; margin:14px 0; font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif; color:#E6EDF3; font-size:13.5px; line-height:1.55;">
<div style="font-size:12px; font-weight:700; letter-spacing:0.8px; color:#F85149; text-transform:uppercase; margin-bottom:6px;">🟥 ZERO-EGRESS NETWORK ENFORCEMENT</div>
Production workloads operate inside isolated private subnets with <strong>no Internet Gateway (IGW) and no NAT Gateway</strong>. All AWS control-plane and inference traffic traverses VPC Interface/Gateway Endpoints protected by Endpoint Policies.
</div>

<h3 style="color:#58A6FF;border-left:4px solid #58A6FF;padding-left:10px;">🟦 6.1 AWS VPC Subnet & PrivateLink Topology</h3>
<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-bottom:14px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">

  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:12px;">
    To guarantee that customer transaction payloads and KYC records never traverse the public internet, <strong style="color:#58A6FF;">Hermes AI OS</strong> deploys inside an isolated, multi-AZ <strong style="color:#58A6FF;">No-Public-Internet AWS VPC</strong> with <strong style="color:#F85149;">zero Internet Gateways (IGW) and zero NAT Gateways</strong>. Every AWS control-plane and inference call routes privately over <strong style="color:#58A6FF;">AWS PrivateLink Interface &amp; Gateway Endpoints</strong> governed by strict least-privilege VPC Endpoint Policies:
  </p>

  <div style="background-color:#161B22; border-left:4px solid #58A6FF; padding:10px 14px; margin:10px 0; border-radius:4px; font-size:13px; color:#C9D1D9; font-weight:400; line-height:1.55;">
  <strong style="color:#58A6FF;">Network Boundary Distinction — Runtime Inference vs. External Feed Ingestion:</strong><br>
  &bull; <strong>(a) Runtime Inference &amp; HITL Path (Zero Internet):</strong> All Bedrock, Aurora, Valkey, SQS FIFO, Step Functions, and S3 Object Lock traffic runs strictly inside isolated private subnets via <strong>AWS PrivateLink</strong> with zero NAT Gateway or <code>0.0.0.0/0</code> internet routes.<br>
  &bull; <strong>(b) External Sanctions / Watchlist Ingestion (Controlled-Ingestion Staging Account &mdash; No Public Internet Egress from Runtime VPC):</strong> An isolated staging account pulls OFAC/EU/UN deltas from allow-listed sources into a quarantined S3 bucket; files undergo SHA-256 checksum &amp; Guardrails L4 sanitization and are promoted read-only into the runtime VPC via the S3 VPC Endpoint.

</div>

</div>

```mermaid
%%{init: {"theme":"dark","themeVariables":{"background":"#0D1117","primaryColor":"#161B22","primaryTextColor":"#E6EDF3","lineColor":"#8B949E","fontFamily":"Segoe UI, sans-serif"}}}%%
flowchart TB
    subgraph VPC["Production VPC - no IGW, no NAT"]
        subgraph APP["Private App Subnets (AZ-a / AZ-b)<br/>10.20.1.0/24 and 10.20.2.0/24"]
            ECS["ECS Fargate<br/>LangGraph"]
            SFN["Step Functions<br/>Express"]
            LAM["Lambda<br/>Tool Sandbox"]
        end
        subgraph DATA["Private Data Subnets (AZ-a / AZ-b)<br/>10.20.11.0/24 and 10.20.12.0/24"]
            AUR["Aurora PostgreSQL<br/>pgvector + RLS"]
            VAL["ElastiCache Valkey"]
        end
        subgraph EP["Interface Endpoints 10.20.21.0/24"]
            IE["bedrock-runtime, sagemaker.api,<br/>textract, kms, logs, sts"]
        end
        GE["S3 Gateway Endpoint<br/>aws:SourceVpce + TLS enforced"]
    end
    ECS -->|"5432"| AUR
    ECS -->|"6379"| VAL
    ECS -->|"443"| IE
    SFN -->|"443"| IE
    LAM -->|"443"| IE
    ECS -->|"route table prefix"| GE
    classDef blue fill:#0D2A4A,stroke:#58A6FF,color:#E6EDF3,stroke-width:2px;
    classDef red fill:#3D1214,stroke:#F85149,color:#E6EDF3,stroke-width:2px;
    classDef green fill:#0F2E1A,stroke:#3FB950,color:#E6EDF3,stroke-width:2px;
    class ECS,SFN,LAM,AUR,VAL blue;
    class IE,GE red;
    style VPC fill:#0D1117,stroke:#58A6FF,color:#E6EDF3
    style APP fill:#161B22,stroke:#30363D,color:#E6EDF3
    style DATA fill:#161B22,stroke:#30363D,color:#E6EDF3
    style EP fill:#161B22,stroke:#F85149,color:#E6EDF3
```

  <h4 style="color:#58A6FF; margin-top:0; margin-bottom:0; font-size:14px;">📋 Table 6.1-A &mdash; No-Public-Internet VPC Subnet Tiers &amp; PrivateLink Endpoint Matrix</h4> <br>
<p style="color:#C9D1D9; font-size:13px; line-height:1.55; margin-top:4px; margin-bottom:10px;">
  Defines the three-tier private subnet isolation boundary (<strong style="color:#58A6FF;">Ingress/API</strong>, <strong style="color:#A371F7;">Application/Orchestration</strong>, and <strong style="color:#3FB950;">Isolated Data/Storage</strong>) alongside the exact <strong style="color:#58A6FF;">AWS PrivateLink Interface &amp; Gateway Endpoints</strong> required to keep 100% of control-plane and foundation-model traffic on the private AWS backbone with zero public internet egress:
</p>


| <span style="color:#58A6FF;">Subnet Tier</span> | CIDR Allocation | Hosted Resources | <span style="color:#F85149;">Network Access Control</span> |
| :--- | :--- | :--- | :--- |
| <span style="color:#58A6FF;font-weight:700;">**Private App Subnet (AZ-a / AZ-b)**</span> | <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">10.20.1.0/24</code> · <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">10.20.2.0/24</code> | ECS Fargate (LangGraph), Step Functions, Lambda Tool Sandbox | <span style="color:#F85149;font-weight:400;">Outbound restricted strictly to VPC Endpoint Security Groups (<code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">443/TCP</code>)</span> |
| <span style="color:#58A6FF;font-weight:700;">**Private Data Subnet (AZ-a / AZ-b)**</span> | <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">10.20.11.0/24</code> · <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">10.20.12.0/24</code> | Amazon Aurora PostgreSQL, Amazon ElastiCache (Valkey) | <span style="color:#F85149;font-weight:400;">Inbound allowed exclusively from Private App Subnet SG (<code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">5432</code>, <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">6379</code>)</span> |
| <span style="color:#58A6FF;font-weight:700;">**VPC Interface Endpoints**</span> | <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">10.20.21.0/24</code> | <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">bedrock-runtime</code>, <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">sagemaker.api</code>, <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">textract</code>, <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">kms</code>, <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">logs</code>, <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">sts</code> | <span style="color:#F85149;font-weight:400;">Resource policy restricts calls to Org ID + approved IAM principal ARNs</span> |
| <span style="color:#58A6FF;font-weight:700;">**VPC Gateway Endpoints**</span> | Route table prefix | <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">com.amazonaws.us-east-1.s3</code> | <span style="color:#F85149;font-weight:400;">Bucket policy enforces <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">aws:SourceVpce</code> + TLS (<code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">aws:SecureTransport</code>)</span> |


> **Endpoint coverage note:** the table lists the minimum set. Additional endpoints are required as services are added — e.g. <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">secretsmanager</code>, <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">events</code>, <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">sqs</code>, <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">states</code>, <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">sns</code>, <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">ecr.api</code> / <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">ecr.dkr</code> (Fargate image pulls), <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">bedrock-agent-runtime</code> (Bedrock Rerank API), <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">appconfigdata</code>, <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">xray</code>,<code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">monitoring</code>, plus the S3 gateway endpoint for ECR layers. Each adds hourly cost (see MVP warning in §4.5).


<div style="background-color:#161B22; border-left:4px solid #58A6FF; padding:12px 16px; margin:14px 0; border-radius:4px; font-size:13px; color:#C9D1D9; line-height:1.6;">
  <strong style="color:#58A6FF;">Normative Amendment CR-2 (§6.1 Complete 20 Mandatory VPC Interface Endpoints + S3 Gateway):</strong><br/>
  Replaces the partial 6-endpoint list in Table 6.1-A with all <strong style="color:#F0F6FC;">20 Mandatory VPC Interface Endpoints &times; 2 AZs (40 Endpoint-AZs across <code>us-east-1a</code> &amp; <code>us-east-1b</code>)</strong> + <strong style="color:#F0F6FC;">S3 Gateway Endpoint</strong> ($0/hr):<br/>
  <code style="color:#79C0FF;">bedrock-runtime</code>, <code style="color:#79C0FF;">bedrock-agent-runtime</code>, <code style="color:#79C0FF;">sagemaker.api</code>, <code style="color:#79C0FF;">textract</code>, <code style="color:#79C0FF;">kms</code>, <code style="color:#79C0FF;">logs</code>, <code style="color:#79C0FF;">sts</code>, <code style="color:#79C0FF;">secretsmanager</code>, <code style="color:#79C0FF;">events</code>, <code style="color:#79C0FF;">sqs</code>, <code style="color:#79C0FF;">states</code> (Async Step Functions), <code style="color:#79C0FF;">sync-states</code> (Tier-0 Synchronous Express Workflows), <code style="color:#79C0FF;">sns</code>, <code style="color:#79C0FF;">ecr.api</code>, <code style="color:#79C0FF;">ecr.dkr</code>, <code style="color:#79C0FF;">appconfigdata</code>, <code style="color:#79C0FF;">xray</code>, <code style="color:#79C0FF;">monitoring</code>, <code style="color:#79C0FF;">lambda</code>, and <code style="color:#79C0FF;">execute-api</code>.<br/>
  <em>Optional Endpoints (Gate C-8):</em> <code style="color:#79C0FF;">com.amazonaws.us-east-1.bedrock</code> (control-plane only; <code style="color:#79C0FF;">ApplyGuardrail</code> routes over <code style="color:#79C0FF;">bedrock-runtime</code>) and <code style="color:#79C0FF;">com.amazonaws.us-east-1.rolesanywhere</code> add <strong style="color:#F0F6FC;">+$14.60/mo each</strong> (2 endpoint-AZs) if enabled.
</div>


<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-top:12px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#58A6FF; border-left:4px solid #58A6FF; padding-left:10px; margin-top:0; margin-bottom:10px; font-size:16px;">🟦 6.1.1 Core Banking Connectivity &amp; Institutional Silo vs. Multi-Desk Pool Topology</h3>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:12px;">
    To resolve the tension between strict <strong style="color:#58A6FF;">No-Public-Internet VPC isolation</strong> and live core-banking/sanctions integration—while satisfying Tier-1 CISO prohibitions against cross-bank infrastructure sharing—<strong style="color:#58A6FF;">Hermes AI OS</strong> enforces two explicit enterprise network and tenancy patterns:
  </p>

  <h4 style="color:#58A6FF; margin-top:0; margin-bottom:6px; font-size:14.5px;">📋 Table 6.1.1-A &mdash; Private Banking Integration &amp; Institutional Tenancy Isolation Model</h4>
  <p style="color:#C9D1D9; font-size:13px; line-height:1.55; margin-top:0; margin-bottom:10px;">
    Defines how private <strong style="color:#58A6FF;">Layer 15</strong> tool sandboxes reach on-premise core ledgers and third-party sanctions feeds without internet gateways, and distinguishes intra-bank multi-desk pooling from single-institution dedicated cloud silos:
  </p>
  <table style="width:100%; border-collapse:collapse; font-size:13px; color:#C9D1D9; line-height:1.5; margin-bottom:12px;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;">
        <th style="width:24%; text-align:left; padding:9px; color:#58A6FF; font-weight:700;">Integration / Tenancy Domain</th>
        <th style="width:44%; text-align:left; padding:9px; color:#E6EDF3; font-weight:700;">Approved No-Public-Internet AWS Topology</th>
        <th style="width:32%; text-align:left; padding:9px; color:#3FB950; font-weight:700;">Security &amp; Compliance Guarantee</th>
      </tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:9px; color:#58A6FF; font-weight:700;">1. On-Premise Core Banking &amp; Wire Rails</td>
        <td style="padding:9px;"><strong style="color:#58A6FF;">AWS Direct Connect + AWS Transit Gateway</strong> peering private Layer 15 Lambda subnets directly to internal core-banking ledger VLANs.</td>
        <td style="padding:9px;">BGP private routing, mTLS mutual authentication, and strict Security Group CIDR/port allow-lists.</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="padding:9px; color:#A371F7; font-weight:700;">2. External Sanctions &amp; Watchlist Feeds</td>
        <td style="padding:9px;"><strong>Dual Pattern:</strong> (a) <strong style="color:#58A6FF;">AWS PrivateLink Partner Endpoints</strong> for commercial feeds (<em>Dow Jones / Refinitiv</em>); (b) <strong>Isolated Controlled-Ingestion Account</strong> (egress limited to approved sanctions-feed sources; not air-gapped) that fetches public <em>OFAC SDN</em> deltas, scans via L4 Guardrails, and replicates signed snapshots privately into Aurora.</td>
        <td style="padding:9px;">Zero outbound internet routes from the production inference VPC; eliminates live external network jitter.</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:9px; color:#3FB950; font-weight:700;">3. Intra-Bank Multi-Desk Pool (Shared Cluster)</td>
        <td style="padding:9px;">Shared <strong style="color:#58A6FF;">Aurora PostgreSQL + ElastiCache Valkey</strong> cluster partitioned across internal business lines (<em>Retail Wires, Trade Finance, Wealth</em>) of a <strong>single institution</strong>.</td>
        <td style="padding:9px;"><code style="color:#F85149;">FORCE RLS</code> LIST partitions + per-desk KMS CMKs + HMAC composite Valkey keys (&sect;2.8).</td>
      </tr>
      <tr style="vertical-align:top;">
        <td style="padding:9px; color:#D29922; font-weight:700;">4. Cross-Bank Dedicated Silo (BYOC Enterprise)</td>
        <td style="padding:9px;"><strong>Dedicated Single-Institution AWS Account &amp; VPC:</strong> Each Tier-1 bank or BaaS sponsor deploys an isolated Terraform stack with dedicated Aurora, Valkey, and S3 WORM buckets (&sect;10.3 Option C).</td>
        <td style="padding:9;">100% physical/account isolation across rival banks; zero cross-institution noisy-neighbor or cache side-channel exposure.</td>
      </tr>
    </tbody>
  </table>
</div>

<div style="background-color:#161B22; border-left:3px solid #3FB950; border-top:1px solid #30363D; border-right:1px solid #30363D; border-bottom:1px solid #30363D; border-radius:0 6px 6px 0; padding:12px 16px; margin-top:10px; margin-bottom:16px; font-family:'Segoe UI', -apple-system, sans-serif; font-size:13px; color:#C9D1D9; line-height:1.55;">
  <strong style="color:#3FB950;">Controlled-Ingestion Egress Allow-List &amp; S3 Promotion Boundary:</strong>
  The isolated Controlled-Ingestion AWS Account permits outbound HTTPS (<code style="color:#79C0FF; background:#0D1117; padding:1px 4px; border-radius:3px;">TCP 443</code>) strictly to a signed regulatory domain allow-list (OFAC/Treasury, EU Sanctions, UN Security Council, FinCEN, Federal Reserve, and approved statutory feeds) via an inspected AWS Network Firewall egress proxy with full TLS SNI/DNS logging and zero direct peering to the Core Production VPC. All fetched deltas land in a quarantine S3 bucket (<code style="color:#79C0FF; background:#0D1117; padding:1px 4px; border-radius:3px;">hermes-ingest-quarantine-{env}</code>), undergo malware/CDR sanitization, schema validation, SHA-256 manifest hashing, and Layer 4 Guardrails scanning, and are promoted across accounts to the Core Production corpus bucket (<code style="color:#79C0FF; background:#0D1117; padding:1px 4px; border-radius:3px;">hermes-corpus-verified-{env}</code>) exclusively via a cross-account S3 Object Lock replication/promotion Lambda after automated policy verification.
</div>


<div style="background-color:#0D1117; border:1px solid #30363D; border-left:4px solid #58A6FF; border-radius:8px; padding:16px; margin-top:12px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
<h3 style="color:#58A6FF; border-left:4px solid #58A6FF; padding-left:10px; margin-top:0; margin-bottom:10px; font-size:16px;">🟦 6.1.2 Connectivity &amp; Data-Residency Terminology Standard</h3><p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:10px;">The architecture goal is sound: no public Internet ingress or egress, with AWS service access over private endpoints. Private connectivity to a managed service, however, is not the same as keeping all data inside the customer&rsquo;s VPC: the managed service still processes the data. This document therefore uses one phrase consistently: <strong style="color:#58A6FF;">No Public Internet Ingress/Egress &mdash; Private AWS Service Connectivity &mdash; Residency-Controlled Processing</strong>. Terms such as &ldquo;zero-egress&rdquo; and &ldquo;air-gapped&rdquo; are not used.</p><h4 style="color:#58A6FF; margin-top:12px; margin-bottom:6px; font-size:14.5px;">📋 Table 6.1.2-A &mdash; Path types that must be distinguished in security reviews</h4>  <table style="width:100%; border-collapse:collapse; font-size:13px; color:#C9D1D9; line-height:1.5; margin-bottom:12px;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;"><th style="width:22%; text-align:left; padding:9px; color:#58A6FF; font-weight:700;">Path</th><th style="width:40%; text-align:left; padding:9px; color:#58A6FF; font-weight:700;">What it is</th><th style="width:38%; text-align:left; padding:9px; color:#58A6FF; font-weight:700;">Control and review point</th></tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;">VPC &rarr; AWS managed service</td><td style="padding:9px;">Interface / gateway endpoints (PrivateLink) to Bedrock, S3, KMS, etc.; the service processes the data in AWS</td><td style="padding:9px;">Endpoint policies; no IGW / NAT; service-level data-handling terms reviewed by the CISO</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;">VPC &harr; on-premises</td><td style="padding:9px;">Direct Connect / Transit Gateway to core banking</td><td style="padding:9px;">Approved routes only; mTLS; documented in &sect;6.1.1</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;">Controlled external feed acquisition</td><td style="padding:9px;">Isolated ingestion account that fetches public sanctions data (for example OFAC deltas), scans it, and replicates signed snapshots privately</td><td style="padding:9px;">Allow-listed sources only; this account is <em>not</em> air-gapped and is the one approved external path</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;">Cross-Region inference</td><td style="padding:9px;">Bedrock requests routed to destination Regions beyond the source Region</td><td style="padding:9px;">Enumerate destination Regions for the chosen inference profile and check them against residency requirements; do not infer from the profile name; enforce with policy conditions (D-9)</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;">Cross-Region disaster recovery</td><td style="padding:9px;">Active-passive secondary Region for Aurora, S3 replication, Bedrock failover</td><td style="padding:9px;">Residency-approved Regions only (D-4)</td></tr>
      </tbody>
  </table>
</div>
<div style="background-color:#161B22; border-left:4px solid #D29922; padding:10px 14px; margin:10px 0; border-radius:4px; font-size:13px; color:#C9D1D9; line-height:1.55;">
  <strong style="color:#D29922;">Data Residency &amp; Bedrock Guardrails Tier Constraint (Open Decision D-9):</strong><br>
  &bull; <strong>Strict Single-Region Default:</strong> Hermes defaults to <strong>Bedrock Guardrails Classic Tier</strong> pinned strictly within the primary AWS Region (<code>us-east-1</code>) so no prompt, RAG chunk, or model output ever traverses regional boundaries.<br>
  &bull; <strong>Standard Tier Cross-Region Gate:</strong> Enabling Bedrock Guardrails <em>Standard Tier</em> contextual grounding (which utilizes AWS cross-region inference routing) is <strong>disabled by default</strong> and permitted only after CISO &amp; Data Privacy Officer sign-off on an approved US-only cross-region inference profile (<code>D-9</code>).
</div>

<h3 style="color:#D29922;border-left:4px solid #D29922;padding-left:10px;">🟧 6.2 Immutable WORM Audit Record Schema (Layer 19 — S3 Object Lock; Retention Configurable by Record Category)</h3>

<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-bottom:14px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
 
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin:0;">
    To support <strong style="color:#3FB950;">SEC Rule 17a-4(f)</strong>, <strong style="color:#3FB950;">FINRA 4511</strong>, and <strong style="color:#3FB950;">SR 11-7</strong> recordkeeping and examination-evidence objectives (subject to institutional validation), <strong style="color:#58A6FF;">Layer 19</strong> writes a cryptographically hashed JSON decision receipt for every inference, STP bypass, and <strong style="color:#D29922;">L16 HITL Gateway</strong> human override into <strong style="color:#58A6FF;">Amazon S3 Object Lock (Compliance Mode — configurable retention; 7-year design default)</strong>—preventing alteration or deletion even by root AWS administrators.
  </p>
</div>


Every completed or escalated decision writes a canonical, SHA-256-chained JSON artifact to <strong style="color:#58A6FF;">Amazon S3 configured with Object Lock in <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">COMPLIANCE</code> mode</strong> (<code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">RetainUntilDate = Now + the record category retention period</code>; 2,555 days is the design default), supporting **SEC Rule 17a-4(f)** and **FINRA Rule 4511** recordkeeping objectives:

<div style="background-color:#161B22; border-left:4px solid #58A6FF; padding:10px 14px; margin:10px 0; border-radius:4px; font-size:13px; color:#C9D1D9; line-height:1.55;">
  <strong style="color:#58A6FF;">Two-Phase Audit Commit &amp; WORM Seal Contract (Open Decision D-8, &sect;6.2.2):</strong><br>
  &bull; <strong>Step 1 — Synchronous Provisional Receipt (Pre-Response):</strong> Before returning HTTP <code>200</code>/<code>202</code>, Hermes writes a SHA-256 signed provisional audit record into Aurora PostgreSQL (<code>COMMIT</code>). If the Aurora commit fails, the request fails closed (HTTP <code>503</code>; no decision emitted).<br>
  &bull; <strong>Step 2 — Asynchronous S3 Object Lock WORM Seal (&le; 60s SLA):</strong> An EventBridge/Kinesis worker batches provisional receipts into a Merkle tree and writes the immutable bundle to S3 Object Lock (Compliance Mode) within <strong>60 seconds</strong>. If WORM sealing lags &gt; 60s or fails checksum verification, CloudWatch triggers an automated circuit breaker pausing Band 1 auto-clearance until reconciled.
</div>

> **ILLUSTRATIVE EXAMPLE — synthetic data only; hash values are labelled placeholders.**

```json
{
  "worm_receipt_id": "worm-20261129-shard04-99182",
  "request_id": "req-9f8e7d6c-5b4a-4321-8765-abcdef123456",
  "tenant_id": "tenant-tier1-ny-01",
  "timestamp_utc": "2026-11-29T19:42:18.412Z",
  "workload_profile": "PROFILE_A",
  "tokenized_input_payload": "Originator Meridian Trading Corp (Acct [ACCT_4b91e2]) wire transfer of USD 48,500 via CHASUS33 to Caspian Freight Ltd for trade invoice #INV-8841",
    "governance_lineage": {
    "router_model_version": "hermes-onnx-router-v1.0.7",
    "risk_classifier_version": "hermes-onnx-risk-v1.0.7",
    "bedrock_model_arn": "arn:aws:bedrock:us-east-1::foundation-model/amazon.nova-micro-v1:0",
    "prompt_version_sha": "sha256:4a8f9c2e1b7d...",
    "guardrail_policy_version": "bedrock-guardrail-aml-v2.1",
    "threshold_applied": 0.18
  },
  "explainability_trace": {
    "routing_reason_codes": ["CORRIDOR_ELEVATED_RISK:0.41", "NON_RECURRING_COUNTERPARTY:0.32"],
    "escalation_triggers": ["RISK_SCORE_ABOVE_0.18"],
    "triggered_rule_ids": ["BSA_RULE_402B_v3.4:REVIEW"],
    "influential_chunks": ["OFAC-ADVISORY-2026-04#chk-8812"],
    "risk_score_decomposition": {
      "base_prior": 0.06,
      "sanctions_fuzzy_match": 0.14,
      "structuring_velocity": 0.07,
      "tenure_discount": -0.03
    }
  },
  "merkle_worm_chain": {
    "shard_id": "tenant-tier1-ny-01:shard_04",
    "merkle_batch_id": "batch-20261129T194215Z-s04",
    "leaf_sha256": "<ILLUSTRATIVE_PLACEHOLDER: SHA-256 of the canonical receipt payload, computed at runtime>",
    "shard_previous_merkle_root": "<ILLUSTRATIVE_PLACEHOLDER: previous sealed Merkle root for this shard>",
    "s3_object_lock_mode": "COMPLIANCE",
    "retain_until_utc": "2033-11-29T19:42:18.412Z"
  }
}

```

> **Audit design notes:** (1) The record stores **hashes and identifiers, not raw customer PII**; raw payloads, if retained, live in a separately encrypted, separately governed bucket. (2) Add <code style="color:#A371F7;background:#161B22;padding:1px 5px;border-radius:4px;">router_model_version</code>, <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">guardrail_policy_version</code>, <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">threshold_applied</code> (the <code style="color:#A371F7;background:#161B22;padding:1px 5px;border-radius:4px;">τ_op</code> in force), and <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">shard_previous_merkle_root / merkle_batch_id
</code> so the chain is verifiable end-to-end and threshold changes are reconstructable for examiners. (3) Hash values in the example are labelled placeholders (the earlier sample was the SHA-256 of an empty string and has been removed); the whole receipt is synthetic. (4) The 7-year period is a design default that is configurable per record category; see &sect;6.5.2 and Assumption A-5.

---

<div style="background-color:#0D1117; border:1px solid #30363D; border-left:4px solid #D29922; border-radius:8px; padding:16px; margin-top:12px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h4 style="color:#D29922; margin-top:0; margin-bottom:8px; font-size:14.5px;">🟧 6.2.1 Lock-Free Sharded Merkle-Tree WORM Batching (Eliminating Serial Write Contention)</h4>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:10px;">
    Enforcing a single global <code style="color:#F85149; background:#161B22; padding:1px 5px; border-radius:4px;">previous_record_hash</code> across concurrent <strong style="color:#58A6FF;">ECS Fargate</strong> workers would serialize writes onto a global lock during peak payment surges. Instead, <strong style="color:#58A6FF;">Layer 19</strong> achieves both <strong style="color:#3FB950;">high-throughput lock-free concurrency (&gt;5,000 TPS)</strong> and <strong style="color:#3FB950;">cryptographic tamper-evidence (SEC 17a-4(f))</strong> via a two-stage Sharded Merkle-Tree WORM pipeline:
  </p>
  <ul style="color:#C9D1D9; font-size:13.5px; line-height:1.6; margin:0; padding-left:20px;">
    <li style="margin-bottom:5px;"><strong style="color:#58A6FF;">Stage 1 &mdash; Synchronous Leaf Signing &amp; Sharded SQS FIFO Enqueue (&lt; 5 ms):</strong> Each ECS worker computes <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">leaf_sha256</code>, signs an immediate <code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">worm_receipt_id</code> with the tenant KMS key, and enqueues the record into <strong style="color:#58A6FF;">SQS FIFO</strong> sharded by <code style="color:#D29922; background:#161B22; padding:1px 5px; border-radius:4px;">MessageGroupId = &lt;tenant_id&gt;:shard_[0..15]</code>—requiring zero cross-container locking.</li>
    <li style="margin-bottom:5px;"><strong style="color:#D29922;">Stage 2 &mdash; 5-Second Merkle-Tree Sealing to S3 Object Lock:</strong> An asynchronous WORM Batcher Lambda drains each shard every <code style="color:#D29922;">5 seconds</code> (or 500 records), builds a binary SHA-256 <strong>Merkle Tree</strong> over all leaves in that window, links <code style="color:#58A6FF;">shard_previous_merkle_root</code> to the shard&rsquo;s prior root, and writes the sealed batch + Merkle inclusion proofs to <strong style="color:#58A6FF;">Amazon S3 Object Lock (Compliance Mode — 7 Years)</strong>.</li>
    <li><strong style="color:#3FB950;">Examiner Audit Verification:</strong> Regulators verify any individual <code style="color:#58A6FF;">decision_id</code> in milliseconds by validating its <code style="color:#58A6FF;">leaf_sha256</code> against the sealed Merkle Root without scanning unrelated tenant logs.</li>
  </ul>
</div>


<div style="background-color:#0D1117; border:1px solid #30363D; border-left:4px solid #D29922; border-radius:8px; padding:16px; margin-top:12px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
<h4 style="color:#D29922; margin-top:12px; margin-bottom:6px; font-size:14.5px;">🟧 6.2.2 Audit Durability &amp; Commit Semantics</h4>  <table style="width:100%; border-collapse:collapse; font-size:13px; color:#C9D1D9; line-height:1.5; margin-bottom:12px;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;"><th style="width:30%; text-align:left; padding:9px; color:#D29922; font-weight:700;">Question</th><th style="width:70%; text-align:left; padding:9px; color:#D29922; font-weight:700;">Specification</th></tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;">When does a decision become durable?</td><td style="padding:9px;">When the decision row and its outbox entry (including the signed audit leaf) are committed in one Aurora transaction.</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;">When is the audit record acknowledged?</td><td style="padding:9px;">Two acknowledgements: <strong>provisional receipt</strong> (leaf signed, outbox committed, SQS FIFO enqueue acknowledged) returned with the decision; <strong>final seal</strong> (batch Merkle root written to S3 Object Lock, target &le; 5 s) recorded when the batch completes.</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;">Can a transaction be returned as successfully completed before its audit receipt is durable?</td><td style="padding:9px;">No. A <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">200 OK</code> is returned only after the provisional receipt is durably committed. If it cannot be, the response is fail-closed (held / <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">503</code> with retry), never a silent success.</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;">What happens if the S3 write fails?</td><td style="padding:9px;">The batcher retries with backoff; the outbox retains every unsealed leaf; repeated failure raises a Sev-2 alarm. Re-sealing is idempotent by <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">merkle_batch_id</code>.</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;">How are incomplete batches recovered?</td><td style="padding:9px;">A reconciliation job compares outbox leaves against sealed batches, re-seals any gap, and records the recovery event in the ledger.</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;">How does an auditor independently verify Merkle roots?</td><td style="padding:9px;">Roots are signed with a KMS asymmetric key whose public key is shared with auditors, and are copied to a second account. Auditors receive the inclusion proof, the canonical receipt schema, and a documented verification procedure so they can recompute the root without trusting Hermes services.</td></tr>
    </tbody>
  </table><div style="background-color:#161B22; border:1px solid #30363D; border-left:4px solid #D29922; border-radius:6px; padding:12px 16px; margin-top:10px; margin-bottom:14px; color:#C9D1D9; font-size:13px; line-height:1.6; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <strong style="color:#D29922;">Example labelling.</strong> The receipt in &sect;6.2 is a synthetic, illustrative example. Its hash fields are labelled placeholders; a genuine value is computed at runtime over the canonical receipt payload. The previous sample value was the SHA-256 of an empty string and has been removed.
</div>
</div>

<div style="background-color:#161B22; border-left:4px solid #58A6FF; padding:12px 16px; margin:14px 0; border-radius:4px; font-size:13px; color:#C9D1D9; line-height:1.6;">
  <strong style="color:#58A6FF;">Normative Amendment CR-1 (§6.2.2 Outbox Enum Checks &amp; Sealed Receipt Immutability):</strong>
  <code style="color:#79C0FF;">decision_outbox</code> enforces inline <code style="color:#79C0FF;">CHECK</code> constraints on <code style="color:#79C0FF;">receipt_status</code> (<code style="color:#79C0FF;">PROVISIONAL</code>, <code style="color:#79C0FF;">SEALED</code>) and <code style="color:#79C0FF;">workload_profile</code> (<code style="color:#79C0FF;">PROFILE_A</code>, <code style="color:#79C0FF;">PROFILE_B</code>, <code style="color:#79C0FF;">PROFILE_C</code>), <code style="color:#79C0FF;">threshold_applied JSONB</code>, trigger <code style="color:#79C0FF;">trg_outbox_guard_sealed</code> blocking <code style="color:#79C0FF;">UPDATE</code> once <code style="color:#79C0FF;">SEALED</code>, and zero <code style="color:#79C0FF;">DELETE</code> privileges on audit-bearing tables for <code style="color:#79C0FF;">hermes_app_role</code>.
</div>



<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-top:16px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#F85149; border-left:4px solid #F85149; padding-left:10px; margin-top:0; margin-bottom:10px; font-size:16px;">🟥 6.3 Enterprise Threat Model &amp; Agent Delegated Authority Framework</h3>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:12px;">
    Beyond perimeter network isolation, <strong style="color:#58A6FF;">Hermes AI OS</strong> enforces a 10-vector adversarial threat model paired with a strict <strong style="color:#F85149;">Non-Transitive Agent Authority Invariant</strong>—ensuring no agent can acquire elevated tool permissions simply because another agent delegates a sub-task to it:
  </p>
  <table style="width:100%; border-collapse:collapse; font-size:13px; color:#C9D1D9; line-height:1.45; margin-bottom:14px;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;">
        <th style="width:28%; text-align:left; padding:9px; color:#F85149;">Threat Vector</th>
        <th style="width:48%; text-align:left; padding:9px; color:#3FB950;">Mandatory Technical &amp; Policy Control</th>
        <th style="width:24%; text-align:left; padding:9px; color:#58A6FF;">Verification Layer</th>
      </tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #21262D;"><td style="padding:8px; font-weight:600; color:#E6EDF3;">1. Cross-Tenant Data Leakage</td><td style="padding:8px;">PostgreSQL <code style="color:#58A6FF;">FORCE RLS</code> + <code style="color:#58A6FF;">SET LOCAL</code> transaction binding + tenant-prefixed Valkey keys</td><td style="padding:8px;">L2, L5, L11</td></tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244;"><td style="padding:8px; font-weight:600; color:#E6EDF3;">2. Direct Prompt Injection</td><td style="padding:8px;">Bedrock Guardrails Prompt Attack Shield (High) + strict JSON schema output validation</td><td style="padding:8px;">L1, L3, L18</td></tr>
      <tr style="border-bottom:1px solid #21262D;"><td style="padding:8px; font-weight:600; color:#E6EDF3;">3. RAG Corpus Poisoning</td><td style="padding:8px;">Mandatory Layer 4 ingestion Guardrails scan + quarantine bucket prior to embedding</td><td style="padding:8px;">L4, L11</td></tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244;"><td style="padding:8px; font-weight:600; color:#E6EDF3;">4. Agent Privilege Escalation</td><td style="padding:8px;">Per-agent scoped IAM execution roles + OPA non-transitive delegation policy</td><td style="padding:8px;">L2, L10, L15</td></tr>
      <tr style="border-bottom:1px solid #21262D;"><td style="padding:8px; font-weight:600; color:#E6EDF3;">5. Credential Compromise</td><td style="padding:8px;">Zero static keys; short-lived IAM Roles Anywhere / STS tokens + 30-day Secrets Manager rotation</td><td style="padding:8px;">L2, L12</td></tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244;"><td style="padding:8px; font-weight:600; color:#E6EDF3;">6. Audit Log Manipulation</td><td style="padding:8px;">SHA-256 hash-chained records in S3 Object Lock (Compliance Mode — 7 Yrs)</td><td style="padding:8px;">L19</td></tr>
      <tr style="border-bottom:1px solid #21262D;"><td style="padding:8px; font-weight:600; color:#E6EDF3;">7. Model Supply-Chain Compromise</td><td style="padding:8px;">Signed model artifacts &amp; pinned Bedrock model ARNs governed in SageMaker Model Registry</td><td style="padding:8px;">L13, L14</td></tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244;"><td style="padding:8px; font-weight:600; color:#E6EDF3;">8. API Replay Attacks</td><td style="padding:8px;">HMAC-SHA256 request signatures, 5-minute timestamp window, and Valkey nonce/idempotency lock</td><td style="padding:8px;">L1, L5</td></tr>
      <tr style="border-bottom:1px solid #21262D;"><td style="padding:8px; font-weight:600; color:#E6EDF3;">9. Insider Administrative Misuse</td><td style="padding:8px;">Break-glass dual-custody KMS key policies + immutable CloudTrail Lake anomaly alerts</td><td style="padding:8px;">L12, L17</td></tr>
      <tr style="background-color:#161B2244;"><td style="padding:8px; font-weight:600; color:#E6EDF3;">10. Sensitive PII Exposure</td><td style="padding:8px;">Pre-inference PII tokenization (<code style="color:#58A6FF;">[PERSON_7f3a9c] (natural-person token)</code>) + KMS Vault re-hydration strictly inside HITL UI</td><td style="padding:8px;">L3, L16</td></tr>
    </tbody>
  </table>
  <div style="background-color:#161B22; border-left:4px solid #F85149; padding:12px 14px; font-size:13px; color:#E6EDF3; line-height:1.55;">
    <strong style="color:#F85149;">Agent Identity &amp; Delegated Authority Policy (OPA Enforced):</strong> Every LangGraph sub-agent (<em>Planner</em>, <em>Retriever</em>, <em>Scribe</em>) authenticates with a distinct cryptographic workload identity carrying explicit tool-allowlists, max turn/token ceilings, non-transitive delegation rules (effective authority = <code style="color:#58A6FF;">Caller_Scope &cap; Agent_Scope</code>), and instant AppConfig kill-switch revocation.
  </div>
</div>

<div style="background-color:#0D1117; border:1px solid #30363D; border-left:4px solid #F85149; border-radius:8px; padding:16px; margin-top:12px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h4 style="color:#F85149; margin-top:0; margin-bottom:8px; font-size:14.5px;">🟥 6.3.1 Layer 3 &amp; Layer 15 Security Hardening: Tool-Result Guardrail Wrapping &amp; Deterministic PII Tokenizer</h4>
  <div style="background-color:#161B22; border-left:4px solid #58A6FF; padding:10px 14px; margin:10px 0; border-radius:4px; font-size:13px; color:#C9D1D9; line-height:1.55;">
  <strong style="color:#58A6FF;">AML Entity-Preservation &amp; Stateless HMAC Tokenization Rule (&sect;4.3, &sect;6.3.1):</strong><br>
  &bull; <strong>Natural-Person NPPI (Tokenized Pre-RAG):</strong> SSNs, personal bank accounts, individual names, DOBs, and emails are masked before RAG/LLM execution using keyed truncated HMAC tokens (<code>[PERSON_7f3a9c]</code>, <code>[ACCT_4b91e2]</code>) for deterministic cross-document correlation within a case without a global PII directory.<br>
  &bull; <strong>Corporate &amp; Watchlist Entities (Preserved for Screening &amp; RAG):</strong> Legal entity names (e.g., <em>Caspian Freight Ltd</em>), BIC/SWIFT codes, and vessel identifiers remain unmasked during deterministic OFAC/PEP screening and Layer 11 RAG adverse-media retrieval so compliance reasoning is never blinded.
</div>


  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:10px;">
    To close two subtle AWS Bedrock runtime blindspots across <strong style="color:#58A6FF;">Layer 3</strong> and <strong style="color:#58A6FF;">Layer 15</strong>, <strong style="color:#58A6FF;">Hermes AI OS</strong> enforces two mandatory architectural invariants:
  </p>
  <ul style="color:#C9D1D9; font-size:13.5px; line-height:1.6; margin:0; padding-left:20px;">
    <li style="margin-bottom:8px;"><strong style="color:#F85149;">1. Explicit <code>ApplyGuardrail</code> Wrapping on All Layer 15 Tool Returns:</strong> Because the <strong style="color:#58A6FF;">Amazon Bedrock Converse API</strong> does not automatically scan <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">toolResult</code> payloads or tool arguments, every <strong style="color:#58A6FF;">Layer 15 Lambda</strong> tool wrapper must explicitly invoke <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">bedrock-runtime:ApplyGuardrail(source="INPUT")</code> (Prompt Attack Shield = <em>High</em>) on external sanctions/wire responses <em>before</em> returning JSON to <strong style="color:#A371F7;">LangGraph (Layer 9)</strong>—blocking indirect prompt injections hidden inside third-party wire memos.</li>
        <li><strong style="color:#58A6FF;">2. Deterministic KMS-Keyed PII Tokenizer &amp; Conditional Sync Vault Commit:</strong> Because built-in Bedrock Guardrails PII masking is non-reversible and breaks cross-document entity correlation, <strong style="color:#58A6FF;">Layer 3</strong> executes an in-VPC deterministic NER/Regex tokenizer (<strong style="color:#58A6FF;">Microsoft Presidio + Tenant KMS HMAC-SHA256</strong>) in memory ahead of Bedrock (<code style="color:#D29922;">~12 ms</code>, <code style="color:#3FB950;">$0.04 / 1K</code>). Identical raw entities within a tenant deterministically map to the same canonical placeholder (<code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">[PERSON_7f3a9c]</code>, <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">[ACCT_4b91e2]</code>)
        Autonomous <code style="color:#3FB950;">200 OK</code> clearances never hit human review and skip database vault writes entirely; for <strong style="color:#A371F7;">Profile B</strong> or any escalated <strong style="color:#D29922;">L16 HITL Gateway (<code style="color:#D29922;">202 Accepted</code>)</strong> case, the KMS-encrypted ciphertext mapping is committed <strong>synchronously inside a single Aurora transaction</strong> prior to HITL enqueueing—guaranteeing crash-safe PII re-hydration in Layer 16. <strong>Control separation:</strong> the custom tokenizer and token vault perform the reversible tokenization; Bedrock Guardrails sensitive-information filters are an additional, complementary protection and are never described as the reversible mechanism.</li>
  </ul>
</div>


<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-bottom:20px; font-weight:400; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#3FB950; border-left:4px solid #3FB950; padding-left:10px; margin-top:0; margin-bottom:10px; font-size:16px;">🟩 6.4 Telemetry Privacy &amp; Continuous Observation Ledger (Layer 17)</h3>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:12px;">
    Observability pipelines frequently become accidental PII leak vectors when raw prompts or stack traces are exported to log aggregators. <strong style="color:#58A6FF;">Layer 17 (OpenTelemetry Collector &rarr; CloudWatch / X-Ray)</strong> enforces profile-specific telemetry scrubbing before any metric leaves the compute container:
  </p>
  <table style="width:100%; border-collapse:collapse; font-size:13px; color:#C9D1D9; line-height:1.5;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;">
        <th style="width:22%; text-align:left; padding:9px; color:#58A6FF;">Runtime Profile</th>
        <th style="width:22%; text-align:left; padding:9px; color:#D29922;">Retention Policy</th>
        <th style="width:56%; text-align:left; padding:9px; color:#3FB950;">Telemetry Scrubber &amp; AWS Observability Enforcement</th>
      </tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:9px; color:#58A6FF; font-weight:700;">Profile A &amp; B<br><span style="font-size:11.5px; color:#8B949E;">(Guard &amp; Scribe)</span></td>
        <td style="padding:9px; color:#D29922; font-weight:400;">7-Year WORM Audit + 90-Day Operational Metrics</td>
        <td style="padding:9px;"><strong>Dynamic Telemetry Scrubber Gate:</strong> Strips all raw payload text and PII tokens at the OTel collector boundary; CloudWatch logs strictly abstract latency, token counts, faithfulness scores, and <code style="color:#58A6FF;">worm_receipt_id</code> pointers, while tokenized forensic payloads write exclusively to <strong style="color:#58A6FF;">Layer 19 S3 Object Lock</strong>.</td>
      </tr>
      <tr style="vertical-align:top;">
        <td style="padding:9px; color:#3FB950; font-weight:700;">Profile C<br><span style="font-size:11.5px; color:#8B949E;">(Hermes-Sim)</span></td>
        <td style="padding:9px; color:#3FB950; font-weight:600;">30-Day Ephemeral Eval Window</td>
        <td style="padding:9px;">Captures aggregate PR-AUC, ECE calibration, and cost-delta telemetry inside <strong style="color:#58A6FF;">SageMaker Unified Studio</strong>; shadow replay buffers purge automatically upon benchmark completion.</td>
      </tr>
    </tbody>
  </table>
</div>

<div style="background-color:#161B22; border:1px solid #30363D; border-left:4px solid #58A6FF; border-radius:6px; padding:12px 16px; margin-top:12px; margin-bottom:16px; color:#C9D1D9; font-weight:400; font-size:13px; line-height:1.6; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <strong style="color:#58A6FF;">Layer 7 Express Logging &amp; Layer 16 HITL Gateway Invariants:</strong>
  <ul style="margin:6px 0 0 0; padding-left:20px;">
    <li style="margin-bottom:6px;"><strong style="color:#3FB950;">Layer 7 Idempotency &amp; Zero-Payload CloudWatch Logging:</strong> Because <strong style="color:#58A6FF;">AWS Step Functions Synchronous Express Workflows (<code>StartSyncExecution</code>)</strong> execute at-most-once while Asynchronous Express executes at-least-once (&sect;2.8.1) and emit execution history to CloudWatch Logs, all Tier-0 STP rule evaluations are strictly <strong>stateless and idempotent</strong> (keyed by <code>request_id</code>) with <code style="color:#F85149; background:#0D1117; padding:1px 5px; border-radius:4px;">includeExecutionData = false</code> (<code style="color:#D29922; background:#0D1117; padding:1px 5px; border-radius:4px;">ERROR</code>-level logging only)&mdash;preventing payload text from bypassing the &sect;6.4 OTel Scrubber. The full execution-semantics and idempotency contract is in &sect;2.8.1.</li>
   <li><strong style="color:#D29922;">Layer 16 HITL Gateway &amp; Case-Manager Adapter:</strong> Layer 16 is implemented as SQS FIFO + Step Functions Standard (<code style="color:#D29922;">.waitForTaskToken</code>) + a VPC Investigator Portal (no public endpoint; reachable only through internal load balancers and PrivateLink) or a pluggable Case-Manager Adapter that routes <code style="color:#D29922;">202 Accepted</code> packets and <code style="color:#A371F7;">explainability_trace</code> payloads into <strong style="color:#58A6FF;">NICE Actimize, Oracle FCCM, or ServiceNow</strong> over private mTLS, enforcing durable idempotency and SQS FIFO deduplication on the composite escalation tuple <code style="color:#58A6FF;">tenant_id:case_id:escalation_seq</code> (incremented on any reopen/re-escalation; duplicate callbacks for an already-consumed sequence return idempotent HTTP <code>200 OK</code>). See &sect;2.4.2.</li>
  </ul>
</div>


<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-top:14px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#58A6FF; border-left:4px solid #58A6FF; padding-left:10px; margin-top:0; margin-bottom:10px; font-size:16px;">🟦 6.5 Enterprise Data Retention, Archival &amp; Crypto-Shredding Matrix</h3>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:12px;">
    To reconcile applicable recordkeeping obligations (<strong style="color:#3FB950;">SEC Rule 17a-4(f) / FinCEN BSA</strong>; periods vary by record category and 7 years is the design-default baseline, &sect;6.5.2) with <strong style="color:#58A6FF;">GLBA / Data Minimization</strong> privacy obligations, <strong style="color:#58A6FF;">Hermes AI OS</strong> enforces differentiated retention tiers and automated AWS lifecycle deletion across every data artifact:
  </p>
  <h4 style="color:#58A6FF; margin-top:0; margin-bottom:6px; font-size:14.5px;">📋 Table 6.5-A &mdash; Artifact-Level Retention, Storage Tier, Encryption &amp; Disposal Policy</h4>
  <p style="color:#C9D1D9; font-size:13px; line-height:1.55; margin-top:0; margin-bottom:10px;">
    Specifies exact retention durations, AWS storage backends, PII exposure states, and automated expiration mechanisms across all seven governance, observability, and evaluation artifact classes:
  </p>
  <table style="width:100%; border-collapse:collapse; font-size:13px; color:#C9D1D9; line-height:1.5; margin-bottom:12px;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;">
        <th style="width:20%; text-align:left; padding:9px; color:#58A6FF; font-weight:700;">Artifact Class</th>
        <th style="width:16%; text-align:center; padding:9px; color:#D29922; font-weight:700;">Retention Period</th>
        <th style="width:24%; text-align:left; padding:9px; color:#A371F7; font-weight:700;">AWS Storage Backend</th>
        <th style="width:40%; text-align:left; padding:9px; color:#3FB950; font-weight:700;">PII State, Regulatory Basis &amp; Disposal Rule</th>
      </tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:9px; color:#E6EDF3; font-weight:700;">1. Prompt &amp; Response Logs</td>
        <td style="text-align:center; padding:9px; color:#D29922; font-weight:700; font-family:monospace;">90 Days Hot<br><span style="font-size:11px; color:#8B949E;">(7 Yrs in WORM)</span></td>
        <td style="padding:9px;">CloudWatch Logs (KMS) + S3 WORM Receipt Payload</td>
         <td style="padding:9px;"><strong>Strictly Tokenized (<code style="color:#58A6FF;">[PERSON_7f3a9c]</code>, <code style="color:#58A6FF;">[ACCT_4b91e2]</code>):</strong> Zero raw natural-person NPPI stored; operational debug logs auto-expire at 90 days; tokenized forensic transcripts persist 7 years in S3 WORM.</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="padding:9px; color:#E6EDF3; font-weight:700;">2. Audit Receipts</td>
        <td style="text-align:center; padding:9px; color:#3FB950; font-weight:700; font-family:monospace;">7 Yrs default<br><span style="font-size:11px; color:#8B949E;">(configurable per category)</span></td>
        <td style="padding:9px;"><strong style="color:#58A6FF;">Amazon S3 Object Lock</strong> (Compliance Mode)</td>
        <td style="padding:9px;"><strong>Tokenized + SHA-256 Hash-Chained:</strong> Supports <strong style="color:#3FB950;">SEC 17a-4(f), FINRA 4511 &amp; BSA/AML</strong> recordkeeping obligations (period set per record category); transitions to S3 Glacier Flexible Retrieval at Day 365; immutable until expiration.</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:9px; color:#E6EDF3; font-weight:700;">3. HITL Human Reviews &amp; Dispositions</td>
        <td style="text-align:center; padding:9px; color:#3FB950; font-weight:700; font-family:monospace;">7 Yrs default<br><span style="font-size:11px; color:#8B949E;">(configurable per category)</span></td>
        <td style="padding:9px;"><strong style="color:#58A6FF;">S3 Object Lock</strong> (Append-Only Linked Receipt)</td>
        <td style="padding:9px;"><strong>Tokenized + Analyst IAM ID:</strong> Records human override reason codes, dual-sign-off timestamps, and SAR disposition lineage under FinCEN BSA retention rules.</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="padding:9px; color:#E6EDF3; font-weight:700;">4. Operational &amp; FinOps Metrics</td>
        <td style="text-align:center; padding:9px; color:#58A6FF; font-weight:700; font-family:monospace;">15 Months<br><span style="font-size:11px; color:#8B949E;">(90d High-Res)</span></td>
        <td style="padding:9px;"><strong style="color:#58A6FF;">Amazon CloudWatch</strong> Metrics &amp; Cost Explorer</td>
        <td style="padding:9px;"><strong>Aggregate Telemetry Only (Zero PII):</strong> Tracks P95 latency, cache hit rate, faithfulness trends, and per-tenant cost/1K across full year-over-year FinOps cycles.</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:9px; color:#E6EDF3; font-weight:700;">5. Evaluation Scorecards &amp; Model Cards</td>
        <td style="text-align:center; padding:9px; color:#3FB950; font-weight:700; font-family:monospace;">7 Yrs default<br><span style="font-size:11px; color:#8B949E;">(post-retirement; configurable)</span></td>
        <td style="padding:9px;"><strong style="color:#58A6FF;">SageMaker Model Registry</strong> + S3 WORM</td>
        <td style="padding:9px;"><strong>De-Identified Benchmark Lineage:</strong> Preserves CI release gate scorecards, <code style="color:#A371F7;">N=1,500</code> dataset hashes, and 9-field SR 11-7 Model Cards (&sect;3.6.1) for regulatory exams.</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="padding:9px; color:#E6EDF3; font-weight:700;">6. PII Token Vault Mappings</td>
        <td style="text-align:center; padding:9px; color:#F85149; font-weight:700; font-family:monospace;">24 Hours<br><span style="font-size:11px; color:#8B949E;">(Max 30d HITL Hold)</span></td>
        <td style="padding:9px;"><strong style="color:#58A6FF;">Aurora PostgreSQL</strong> (<code style="color:#58A6FF;">pii_token_vault</code> + KMS CMK)</td>
        <td style="padding:9px;"><strong>KMS-Encrypted Raw PII:</strong> Purged automatically once HITL case closes (or 24h for STP/clearances); tenant-wide CMK deletion is reserved for tenant off-boarding; subject-level erasure uses per-subject data keys (&sect;6.5.1). Post-30-day FinCEN/regulatory identity resolution uses immutable <code>request_id</code> / <code>case_id</code> / <code>transaction_id</code> foreign keys linking WORM receipts back to the bank's Core System of Record (SAR-escalated vault keys are retained under the statutory 5-year BSA tier).
      </td>
      </tr>
      <tr style="vertical-align:top;">
        <td style="padding:9px; color:#E6EDF3; font-weight:700;">7. Profile C Shadow Replay Buffers</td>
        <td style="text-align:center; padding:9px; color:#58A6FF; font-weight:700; font-family:monospace;">30 Days<br><span style="font-size:11px; color:#8B949E;">(Auto-Purge)</span></td>
        <td style="padding:9px;">Encrypted S3 Staging Prefix (<strong style="color:#58A6FF;">Unified Studio</strong>)</td>
        <td style="padding:9px;"><strong>Tokenized Shadow Traffic:</strong> Enforced via S3 Lifecycle expiration rule at Day 30 following offline drift and calibration scoring.</td>
      </tr>
    </tbody>
  </table>
</div>


<div style="background-color:#0D1117; border:1px solid #30363D;  border-radius:8px; padding:16px; margin-top:12px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
<h4 style="color:#58A6FF; margin-top:12px; margin-bottom:6px; font-size:14.5px;">🟦 6.5.1 Key Hierarchy for Subject-Level Cryptographic Erasure</h4><p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:10px;">Destroying a tenant-wide KMS key can make <em>all</em> records encrypted under that key inaccessible, not just one individual&rsquo;s. Tenant-wide key deletion is therefore reserved for tenant off-boarding with legal sign-off. If individual-level cryptographic erasure is required, the hierarchy must allow deletion at subject or data-object level:</p>  <table style="width:100%; border-collapse:collapse; font-size:13px; color:#C9D1D9; line-height:1.5; margin-bottom:12px;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;"><th style="width:20%; text-align:left; padding:9px; color:#58A6FF; font-weight:700;">Level</th><th style="width:36%; text-align:left; padding:9px; color:#58A6FF; font-weight:400;">Key</th><th style="width:44%; text-align:left; padding:9px; color:#58A6FF; font-weight:700;">Erasure behavior</th></tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;">Tenant</td><td style="padding:9px;">Tenant CMK (KMS)</td><td style="padding:9px;">Wraps subject keys only; deleting it affects the whole tenant (off-boarding only; KMS enforces a waiting period before deletion)</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;">Subject / data object</td><td style="padding:9px;">Per-subject (or per-object) data key, stored wrapped by the tenant CMK</td><td style="padding:9px;">Deleting the wrapped key (or its record) makes that subject&rsquo;s encrypted data unrecoverable without touching other tenant data</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;">Records in WORM</td><td style="padding:9px;">Hold tokens and hashes only</td><td style="padding:9px;">Object Lock objects are not altered; they contain no raw identifiers, so erasure acts on the vault mapping and subject key</td></tr>
    </tbody></div>


<div style="background-color:#161B22; border-left:4px solid #58A6FF; padding:12px 16px; margin:14px 0; border-radius:4px; font-size:13px; color:#C9D1D9; line-height:1.6;">
  <strong style="color:#58A6FF;">Normative Amendment CR-1 (§6.5.1 PII Vault Legal-Hold Guards &amp; TTL Index):</strong>
  <code style="color:#79C0FF;">pii_token_vault</code> adds <code style="color:#79C0FF;">case_id UUID NULL</code>, <code style="color:#79C0FF;">legal_hold BOOLEAN NOT NULL DEFAULT FALSE</code>, and composite index <code style="color:#79C0FF;">idx_pii_vault_tenant_expires</code> on <code style="color:#79C0FF;">(tenant_id, expires_at)</code>. Triggers <code style="color:#79C0FF;">trg_pii_vault_prevent_legal_hold_delete</code> and <code style="color:#79C0FF;">trg_pii_vault_guard_legal_hold_release</code> block both deletion and release (<code style="color:#79C0FF;">legal_hold = TRUE &rarr; FALSE</code>) while an active BSA/SAR legal hold is in force.
</div>


  </table><p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:0px;">Erasure requests are processed only outside active legal holds and BSA/SAR retention obligations, and are designed together with the retention schedule below. The prior v1.0.3 / v1.0.4 statement that rotating or destroying the tenant CMK &ldquo;renders all WORM receipts non-identifiable&rdquo; is withdrawn.</p><h4 style="color:#58A6FF; margin-top:12px; margin-bottom:6px; font-size:14.5px;">6.5.2 Retention Policy by Record Category</h4><p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:10px;">Retention periods depend on the applicable record category and regulation. Seven years is the <em>design-default baseline</em>, not a universal requirement; the period is configurable per category and set by Legal and Compliance (decision D-6). Under the amended SEC Rule 17a-4(f), firms may meet electronic-recordkeeping requirements through either a WORM approach or an audit-trail alternative; the choice is a Legal determination.</p>  <table style="width:100%; border-collapse:collapse; font-size:13px; color:#C9D1D9; line-height:1.5; margin-bottom:12px;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;"><th style="width:26%; text-align:left; padding:9px; color:#58A6FF; font-weight:700;">Record category</th><th style="width:22%; text-align:left; padding:9px; color:#58A6FF; font-weight:700;">Default retention</th><th style="width:36%; text-align:left; padding:9px; color:#58A6FF; font-weight:700;">Basis (to be confirmed by Legal / Compliance)</th><th style="width:16%; text-align:left; padding:9px; color:#58A6FF; font-weight:700;">Configurable</th></tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;">Audit receipts (L19)</td><td style="padding:9px;">7 years</td><td style="padding:9px;">Design default; applicable broker-dealer / BSA rule per record type</td><td style="padding:9px;">Yes (per category)</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;">Human dispositions (L16)</td><td style="padding:9px;">7 years</td><td style="padding:9px;">BSA/SAR-related retention where applicable</td><td style="padding:9px;">Yes</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;">SAR-related records</td><td style="padding:9px;">Per BSA requirement</td><td style="padding:9px;">FinCEN rules; confidentiality restrictions apply</td><td style="padding:9px;">Yes</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;">Prompt / response logs (tokenized)</td><td style="padding:9px;">90 days hot; tokenized transcripts per audit category</td><td style="padding:9px;">Operational need and audit category</td><td style="padding:9px;">Yes</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;">Model cards and eval scorecards</td><td style="padding:9px;">Post-retirement period per MRM policy</td><td style="padding:9px;">SR 11-7 documentation practice</td><td style="padding:9px;">Yes</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;">PII token vault mappings</td><td style="padding:9px;">24 hours (max 30 days while a case is open)</td><td style="padding:9px;">Data minimization (GLBA)</td><td style="padding:9px;">Yes</td></tr>
    </tbody>
  </table>
</div>


<h2 id="s7" style="color:#D29922;border-bottom:2px solid #D29922;padding-bottom:6px;margin-top:28px;">🟧 7. Reliability, Shadow Deployment & Fallback SLAs</h2>

<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-bottom:14px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin:0;">
    Because real-time wire screening (<strong style="color:#58A6FF;">Profile A: &lt; 450 ms</strong>) sits directly in the payment clearing path, upstream foundation model throttling or regional degradation cannot halt bank operations. Hermes pairs asynchronous <strong style="color:#3FB950;">Profile C (Hermes-Sim)</strong> shadow benchmarking with deterministic circuit breakers, multi-model fallback chains, and automatic <strong style="color:#D29922;">L16 HITL Gateway</strong> queue degradation to guarantee <strong style="color:#3FB950;">99.95%</strong> control-plane availability.
  </p>
</div>


<div style="background-color:#161B22; border-left:4px solid #D29922; padding:14px 18px; border-radius:6px; margin:14px 0; font-family:-apple-system,BlinkMacSystemFont,'Segoe UI',Roboto,sans-serif; color:#E6EDF3; font-size:13.5px; line-height:1.55;">
<div style="font-size:12px; font-weight:700; letter-spacing:0.8px; color:#D29922; text-transform:uppercase; margin-bottom:6px;">🟧 SAFE MODEL ROLLOUT & CIRCUIT BREAKERS</div>
Model upgrades never cut over 100% of live traffic immediately. New foundation-model versions or routing weights undergo <strong>5% asynchronous shadow evaluation</strong> for 72 hours before receiving live user traffic.
</div>


<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-bottom:14px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#3FB950; border-left:4px solid #3FB950; padding-left:10px; margin-top:0; margin-bottom:10px;font-weight:400;  font-size:16px;">🟩 7.1 Progressive Shadow &amp; Canary Deployment Protocol</h3>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin:0;">
    Promoting new foundation models, prompt versions, or routing weights directly into live banking workflows introduces unacceptable regression risk. <strong style="color:#58A6FF;">Hermes AI OS</strong> enforces a gated four-stage release progression—starting with non-blocking <strong style="color:#3FB950;">Profile C (Hermes-Sim)</strong> traffic mirroring via <strong style="color:#58A6FF;">Amazon EventBridge</strong>, advancing through weighted <code style="color:#D29922; background:#161B22; padding:1px 5px; border-radius:4px;">10% ([Proposed: 24h dwell]) -> 25% ([Proposed: 24h dwell]) -> 50% ([Proposed: 24h dwell]) -> 100%</code> canary rollouts monitored by automated <strong style="color:#58A6FF;">CloudWatch</strong> rollback alarms.
  </p>
</div>


```mermaid
%%{init: {"theme":"dark","themeVariables":{"background":"#0D1117","primaryColor":"#161B22","primaryTextColor":"#E6EDF3","lineColor":"#8B949E","fontFamily":"monospace"}}}%%
flowchart LR
    S1["Stage 1: Golden<br/>N=1,500 | Faith>=0.9<br/>PR-AUC >= 0.925"] --> S2["Stage 2: 5% Shadow<br/>EventBridge 72h<br/>L18 Faithfulness"]
    S2 --> S3["Stage 3: Canary<br/>10%->25%->50%->100%<br/>Proposed: 24h/stage"]
    S2 -.->|">1.5% err"| RB["Hard halt & SNS<br/>Model Risk alert"]
    S3 -.->|"SLA fail"| RB
    classDef green fill:#0F2E1A,stroke:#3FB950,color:#E6EDF3,stroke-width:2px;
    classDef purple fill:#2A1A4D,stroke:#A371F7,color:#E6EDF3,stroke-width:2px;
    classDef amber fill:#3A2A08,stroke:#D29922,color:#E6EDF3,stroke-width:2px;
    classDef red fill:#3D1214,stroke:#F85149,color:#E6EDF3,stroke-width:2px;
    class S1 green;
    class S2 purple;
    class S3 amber;
    class RB red;
```

1. **<span style="color:#3FB950;font-weight:700;">Stage 1 — Offline Golden Gate:</span>** Candidate passes the <code style="color:#A371F7;background:#161B22;padding:1px 5px;border-radius:4px;">N = 1,500</code> Golden Eval (<code style="color:#3FB950;background:#161B22;padding:1px 5px;border-radius:4px;">Faithfulness &gt;= 0.90</code>, <code style="color:#3FB950;background:#161B22;padding:1px 5px;border-radius:4px;">PR-AUC &gt;= 0.925</code>) in SageMaker Model Registry.
2. **<span style="color:#A371F7;font-weight:700;">Stage 2 — 5% Live Shadow Mirroring:</span>** <strong style="color:#58A6FF;">Amazon EventBridge</strong> mirrors 5% of production requests asynchronously to the candidate Bedrock model. Shadow responses are scored by **Layer 18** and logged to CloudWatch without affecting user latency. *(Shadow traffic carries tenant data: mirrored calls use the same Guardrails, RLS, and PrivateLink path as production.)*
3. **<span style="color:#D29922;font-weight:700;">Stage 3 — 10% -> 25% -> 50% Canary ([Proposed: 24h dwell/stage]) & 100% Full Promotion: </span>** If shadow faithfulness and P95 latency match or exceed baseline over 72 hours, <strong style="color:#58A6FF;">AWS AppConfig</strong> shifts traffic (<code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">10% (24h) -> 25% (24h) -> 50% (24h) -> 100%</code>) with automatic rollback on SLA breach.

<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-top:12px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h4 style="color:#F85149; margin-top:0; margin-bottom:6px; font-size:14.5px;">📋 Table 7.1-A &mdash; Production Availability SLO Error Budget &amp; Automated Canary Abort Triggers</h4>
  <p style="color:#C9D1D9; font-size:13px; line-height:1.55; margin-top:0; margin-bottom:10px;">
    Enforces a <strong style="color:#3FB950;">99.95% Control-Plane Availability SLO</strong> (<code style="color:#D29922; background:#161B22; padding:1px 5px; border-radius:4px;">21.6 minutes/month</code> error budget) and defines zero-touch <strong style="color:#58A6FF;">AWS AppConfig + CloudWatch Alarm</strong> automated rollback thresholds evaluated over rolling 15-minute canary windows:
  </p>
  <table style="width:100%; border-collapse:collapse; font-size:13px; color:#C9D1D9; line-height:1.5;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;">
        <th style="width:24%; text-align:left; padding:9px; color:#58A6FF; font-weight:700;">Telemetry Signal</th>
        <th style="width:28%; text-align:left; padding:9px; color:#F85149; font-weight:700;">Automated Abort Threshold</th>
        <th style="width:18%; text-align:center; padding:9px; color:#D29922; font-weight:700;">Evaluation Window</th>
        <th style="width:30%; text-align:left; padding:9px; color:#3FB950; font-weight:700;">Automated Remediation Action</th>
      </tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:9px; color:#E6EDF3; font-weight:700;">1. Control-Plane HTTP 5xx Error Rate</td>
        <td style="padding:9px; color:#F85149; font-weight:600;">&gt; 0.50% (consumes &gt;10% monthly error budget)</td>
        <td style="text-align:center; padding:9px; font-family:monospace;">15 min rolling</td>
        <td style="padding:9px;">Instant <strong style="color:#58A6FF;">AppConfig</strong> canary rollback + ECS task deployment revert.</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="padding:9px; color:#E6EDF3; font-weight:700;">2. Tail Latency Breach (P95)</td>
        <td style="padding:9px; color:#F85149; font-weight:600;">Profile A &gt; 450 ms OR Profile B &gt; 2.5 s</td>
        <td style="text-align:center; padding:9px; font-family:monospace;">2 &times; 15 min windows</td>
        <td style="padding:9px;">Revert router/prompt version; shift overflow to Tier-0 STP / HITL.</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:9px; color:#E6EDF3; font-weight:700;">3. L18 Grounded Faithfulness Decay</td>
        <td style="padding:9px; color:#F85149; font-weight:600;">Rolling faithfulness &lt; 0.90 on &gt; 5% of samples</td>
        <td style="text-align:center; padding:9px; font-family:monospace;">15 min rolling</td>
        <td style="padding:9px;">Abort canary model ARN; fail-safe route affected workflow to HITL (&sect;7.4).</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="padding:9px; color:#E6EDF3; font-weight:700;">4. Guardrail Over-Redaction Spike</td>
        <td style="padding:9px; color:#D29922; font-weight:600;">False-block rate &gt; 2.0% (&sect;1.3 counter-metric)</td>
        <td style="text-align:center; padding:9px; font-family:monospace;">15 min rolling</td>
        <td style="padding:9px;">Revert Guardrail policy version to prior baseline in <strong style="color:#58A6FF;">AppConfig</strong>.</td>
      </tr>
      <tr style="vertical-align:top;">
        <td style="padding:9px; color:#E6EDF3; font-weight:700;">5. FinOps Token Spend Anomaly</td>
        <td style="padding:9px; color:#D29922; font-weight:600;">Blended token cost/1K &gt; 20% above baseline ($1.78/1K)</td>
        <td style="text-align:center; padding:9px; font-family:monospace;">30 min rolling</td>
        <td style="padding:9px;">Revert router/prompt rollout; trigger <strong style="color:#D29922;">SEV-3</strong> FinOps alert (&sect;7.3).</td>
      </tr>
    </tbody>
  </table>
</div>

<div style="background-color:#161B22; border-left:4px solid #58A6FF; padding:12px 16px; margin:14px 0; border-radius:4px; font-size:13px; color:#C9D1D9; line-height:1.6;">
  <strong style="color:#58A6FF;">Normative Amendment CR-4 (§3.6, §3.6.2 &amp; §7.1 Unified Canary Progression):</strong>
  Standardizes all canary rollout passages across <code style="color:#79C0FF;">§3.6</code>, <code style="color:#79C0FF;">§3.6.2</code>, <code style="color:#79C0FF;">§7.1</code>, and <code style="color:#79C0FF;">§10</code> on a single progressive traffic ladder: <strong style="color:#F0F6FC;">10% ([Proposed: 24h min dwell]) &rarr; 25% ([Proposed: 24h min dwell]) &rarr; 50% ([Proposed: 24h min dwell]) &rarr; 100%</strong> (72h minimum total soak), bound to automated AWS AppConfig rollback on all 5 <strong style="color:#F0F6FC;">Table 7.1-A</strong> breach thresholds (HTTP 5xx &gt; 0.50%, P95 latency breach across 2 &times; 15m windows [&gt; 450 ms Profile A; &gt; 2.5 s Profile B], L18 faithfulness &lt; 0.90 on &gt; 5% samples, Guardrail over-redaction &gt; 2.0%, and blended token spend &gt; 20% above baseline).
</div>


<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#F85149; border-left:4px solid #F85149; padding-left:10px; margin-top:0; margin-bottom:10px; font-size:16px;">🟥 7.2 Deterministic Degradation &amp; Multi-Region Fallback Matrix</h3>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:14px;">
    When upstream foundation models throttle, router endpoints breach latency budgets, or faithfulness gates detect drift, <strong style="color:#58A6FF;">Hermes AI OS</strong> executes deterministic fail-safe transitions that preserve regulatory safety (<strong style="color:#3FB950;">never auto-clearing unverified risk</strong>) within strict Recovery Time Objectives (RTO):
  </p>

  <div style="background-color:#161B22; border-left:4px solid #3FB950; padding:10px 14px; margin:10px 0; border-radius:4px; font-size:13px; font-weight:400; color:#C9D1D9; line-height:1.55;">
  <strong style="color:#3FB950;">Service-Level Resilience Targets (RTO / RPO) &amp; Fallback Parity (Open Decision D-4):</strong><br>
  &bull; <strong>Profile B (Hermes-Scribe — Release 1.5):</strong> <code>RTO &le; 4 hours</code> | <code>RPO &le; 15 minutes</code> (Aurora Multi-AZ automated failover + cross-Region encrypted snapshots).<br>
  &bull; <strong>Profile A (Hermes-Guard — Release 2.0):</strong> <code>RTO &le; 15 minutes</code> | <code>RPO &le; 1 minute</code> (Active-Passive multi-Region Route 53 health-checked failover; fail-closed to deterministic rule/HITL queue during switchover).<br>
  &bull; <strong>Fallback Model Governance Invariant:</strong> Any fallback Bedrock model in secondary regions must pass identical CI Faithfulness (<code>&ge; 0.90</code>) and <strong> Runtime Guardrails Grounding Floor:</strong> <code style="color:#3FB950;">&ge; 0.90</code> standard / <code style="color:#3FB950;">&ge; 0.92</code> SAR &amp; KYC synthesis (fail-closed to L16 HITL review on threshold breach or Guardrails timeout).
</div>

  <div style="background-color:#161B22; border:1px solid #30363D; border-left:4px solid #58A6FF; border-radius:6px; padding:12px 16px; margin-top:12px; margin-bottom:18px; color:#C9D1D9; font-size:13px; line-height:1.6;">
  <strong style="color:#58A6FF;">Failure-Class RPO/RTO &amp; Split-Brain Protection:</strong> Control-plane state (<strong style="color:#58A6FF;">Aurora Global Database</strong>) enforces <code style="color:#3FB950;">RPO &lt; 1 second</code> and <code style="color:#3FB950;">RTO &lt; 60 seconds</code> via deterministic DNS promotion and fencing tokens to prevent split-brain writes. <strong style="color:#58A6FF;">S3 Cross-Region Replication (CRR)</strong> preserves WORM Object Lock metadata across pre-approved residency-compliant Regions.
</div>


  <h4 style="color:#F85149; margin-top:12px; margin-bottom:6px; font-size:14.5px;">📋 Table 7.2-A &mdash; Automated Circuit-Breaker, Fail-Safe Degradation &amp; RTO Matrix</h4>
<p style="color:#C9D1D9; font-size:13px; line-height:1.55; margin-top:0; margin-bottom:10px;">
  Maps infrastructure, model-throttling, and quality-drift fault conditions to deterministic fail-safe responses—ensuring high-risk compliance traffic degrades safely to <strong style="color:#D29922;">L16 HITL Gateway</strong> human review or secondary model families within bounded Recovery Time Objectives (RTO) without ever auto-clearing unverified risk:
</p>

  <table style="width:100%; border-collapse:collapse; font-size:13.5px; color:#C9D1D9; line-height:1.5;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;">
        <th style="width:20%; text-align:left; padding:10px; color:#F85149; font-weight:700;">Failure Condition</th>
        <th style="width:22%; text-align:left; padding:10px; color:#D29922; font-weight:700;">Detection Trigger</th>
        <th style="width:42%; text-align:left; padding:10px; color:#3FB950; font-weight:700;">Automated Recovery Action</th>
        <th style="width:16%; text-align:left; padding:10px; color:#58A6FF; font-weight:700;">Max RTO Target</th>
      </tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:10px; color:#F85149; font-weight:700;">Primary Bedrock Model Throttling / 5xx</td>
        <td style="padding:10px; color:#C9D1D9;"><code style="color:#D29922; background:#161B22; padding:1px 5px; border-radius:4px;">ThrottlingException</code> or P95 <code style="color:#D29922; background:#161B22; padding:1px 5px; border-radius:4px;">&gt; 3.0s</code> for 30s</td>
        <td style="padding:10px; color:#C9D1D9;">Circuit breaker fails over to secondary Bedrock model family (<strong style="color:#58A6FF;">Nova Pro &harr; Claude Sonnet</strong>).</td>
        <td style="padding:10px; color:#3FB950; font-weight:700;"><code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">&lt; 500 ms</code></td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="padding:10px; color:#F85149; font-weight:700;">Router Endpoint Timeout</td>
        <td style="padding:10px; color:#C9D1D9;">Router latency <code style="color:#D29922; background:#161B22; padding:1px 5px; border-radius:4px;">&gt; 50 ms</code></td>
        <td style="padding:10px; color:#C9D1D9;">Fail-safe defaults to <strong>Tier-2 Reasoning Model + Guardrails</strong> (never downgrades safety).</td>
        <td style="padding:10px; color:#3FB950; font-weight:700;"><code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">&lt; 50 ms</code></td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:10px; color:#F85149; font-weight:700;">Faithfulness Gate Repeated Failures</td>
        <td style="padding:10px; color:#C9D1D9;"><code style="color:#F85149; background:#161B22; padding:1px 5px; border-radius:4px;">&gt; 10%</code> of responses score <code style="color:#F85149; background:#161B22; padding:1px 5px; border-radius:4px;">&lt; 0.90</code> in 5 min</td>
        <td style="padding:10px; color:#C9D1D9;">Auto-routes affected workflow to <strong style="color:#D29922;">L16 HITL Gateway HITL queue</strong> + SNS paging alert.</td>
        <td style="padding:10px; color:#3FB950; font-weight:700;">Immediate</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="padding:10px; color:#F85149; font-weight:700;">Availability Zone Degradation</td>
        <td style="padding:10px; color:#C9D1D9;">Aurora / ECS health-check failure</td>
        <td style="padding:10px; color:#C9D1D9;">Multi-AZ <strong style="color:#58A6FF;">Aurora</strong> automatic failover + <strong style="color:#58A6FF;">ECS Fargate</strong> task redistribution across AZs.</td>
        <td style="padding:10px; color:#3FB950; font-weight:700;"><code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">&lt; 30 sec</code></td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:10px; color:#F85149; font-weight:700;">HITL Queue Backlog</td>
        <td style="padding:10px; color:#C9D1D9;">Oldest pending escalation exceeds tenant SLA window</td>
        <td style="padding:10px; color:#C9D1D9;">Pages on-call analyst lead and activates surge reviewers; sanctions items are <strong style="color:#F85149;">never auto-cleared on timeout</strong>.</td>
        <td style="padding:10px; color:#D29922; font-weight:700;">Per tenant SLA</td>
      </tr>
      <tr style="background-color:#161B2244; vertical-align:top;">
        <td style="padding:10px; color:#F85149; font-weight:700;">Regional Impairment</td>
        <td style="padding:10px; color:#C9D1D9;">Regional Bedrock or Aurora unavailability</td>
        <td style="padding:10px; color:#C9D1D9;">Active-passive cross-region failover <em>only</em> to a pre-approved residency-compliant AWS Region (<strong style="color:#58A6FF;">Risk R-5</strong>).</td>
        <td style="padding:10px; color:#D29922; font-weight:700;">Per DR plan (Phase 4)</td>
      </tr>
    </tbody>
  </table>
  <div style="background-color:#161B22; border-left:3px solid #8B949E; padding:8px 12px; margin-top:12px; font-size:12.5px; color:#C9D1D9;">
    <strong>Recovery-Time Note:</strong> RTO values above are design targets validated via chaos fault-injection drills (<strong style="color:#58A6FF;">AWS Fault Injection Service</strong>) during Phase 4 before production SLA commitment.
  </div>
</div>

---

<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-top:14px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#F85149; border-left:4px solid #F85149; padding-left:10px; margin-top:0; margin-bottom:10px; font-size:16px;">🟥 7.3 AI Incident Management Framework &amp; Severity Response Protocol</h3>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:12px;">
    Unlike traditional deterministic software outages, probabilistic AI incidents include silent grounding failures, cross-tenant context bleed, and runaway token consumption. <strong style="color:#58A6FF;">Hermes AI OS</strong> enforces a four-tier <strong style="color:#F85149;">AI Incident Severity Model (SEV-1 to SEV-4)</strong> wired directly to <strong style="color:#58A6FF;">AWS AppConfig</strong> instant kill switches, <strong style="color:#D29922;">L16 HITL Gateway</strong> manual fallback queues, and mandatory post-incident golden dataset regression updates:
  </p>
  <h4 style="color:#F85149; margin-top:0; margin-bottom:6px; font-size:14.5px;">📋 Table 7.3-A &mdash; Enterprise AI Incident Severity Classification, Containment &amp; Escalation Matrix</h4>
  <p style="color:#C9D1D9; font-size:13px; line-height:1.55; margin-top:0; margin-bottom:10px;">
    Defines trigger conditions, automated containment actions, response SLAs, and executive notification chains across critical security/privacy breaches (<strong style="color:#F85149;">SEV-1</strong>), regulatory grounding failures (<strong style="color:#F0883E;">SEV-2</strong>), FinOps anomalies (<strong style="color:#D29922;">SEV-3</strong>), and latency degradations (<strong style="color:#58A6FF;">SEV-4</strong>):
  </p>
  <table style="width:100%; border-collapse:collapse; font-size:13px; color:#C9D1D9; line-height:1.5; margin-bottom:12px;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;">
        <th style="width:12%; text-align:center; padding:9px; color:#F85149; font-weight:700;">Severity</th>
        <th style="width:26%; text-align:left; padding:9px; color:#E6EDF3; font-weight:700;">AI Incident Trigger</th>
        <th style="width:36%; text-align:left; padding:9px; color:#3FB950; font-weight:700;">Automated Containment &amp; Response</th>
        <th style="width:26%; text-align:left; padding:9px; color:#58A6FF; font-weight:700;">SLA &amp; Escalation Chain</th>
      </tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="text-align:center; padding:9px;"><span style="background-color:#F8514922; color:#F85149; border:1px solid #F85149; padding:2px 8px; border-radius:4px; font-weight:700; font-size:12px;">SEV-1</span><br><span style="font-size:11px; color:#F85149; font-weight:600;">Critical</span></td>
        <td style="padding:9px; color:#E6EDF3;">&bull; Cross-tenant RLS or Valkey cache leakage<br>&bull; Unmasked PII exposure in Bedrock prompt, CloudWatch, or S3 WORM log<br>&bull; Prompt injection bypass altering wire disposition</td>
        <td style="padding:9px;"><strong>Immediate Kill Switch (&lt; 15 sec):</strong> <strong style="color:#58A6FF;">AppConfig</strong> halts autonomous STP &amp; LLM inference globally or per tenant; suspends affected KMS grant; routes 100% of traffic to manual <strong style="color:#D29922;">L16 HITL Gateway</strong> queue; preserves forensic WORM snapshot.</td>
        <td style="padding:9px;"><strong>Ack: &lt; 5 mins | Contain: &lt; 15 mins</strong><br>Immediate paging to CISO, CRO, MRM Lead, BSA Officer &amp; VP AI Engineering; formal regulatory breach assessment within 24 hrs.</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="text-align:center; padding:9px;"><span style="background-color:#F0883E22; color:#F0883E; border:1px solid #F0883E; padding:2px 8px; border-radius:4px; font-weight:700; font-size:12px;">SEV-2</span><br><span style="font-size:11px; color:#F0883E; font-weight:600;">High</span></td>
        <td style="padding:9px; color:#E6EDF3;">&bull; Hallucinated regulatory citation released in Profile A or B output<br>&bull; Inline faithfulness score drops below <code style="color:#F0883E;">0.90</code> across &gt;10% of 5-min window<br>&bull; Router calibration drift (<code style="color:#F0883E;">ECE &gt; 0.05</code>)</td>
        <td style="padding:9px;"><strong>Automated Guardrail Fallback:</strong> Quarantines affected prompt/model version in <strong style="color:#58A6FF;">SageMaker Registry</strong>; rolls back to last known-good version; routes borderline cases (<code style="color:#D29922;">P &gt;= 0.10</code>) to <strong style="color:#D29922;">L16 HITL Gateway</strong>.</td>
        <td style="padding:9px;"><strong>Ack: &lt; 15 mins | Contain: &lt; 30 mins</strong><br>Escalates to Model PM, MRM Validator, AI Platform Lead &amp; BSA/AML Operations Director.</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="text-align:center; padding:9px;"><span style="background-color:#D2992222; color:#D29922; border:1px solid #D29922; padding:2px 8px; border-radius:4px; font-weight:700; font-size:12px;">SEV-3</span><br><span style="font-size:11px; color:#D29922; font-weight:600;">Medium</span></td>
        <td style="padding:9px; color:#E6EDF3;">&bull; FinOps cost anomaly (&gt;25% daily token spend spike or net cost &gt;$3.22 / 1K (&gt;10% above $2.93 target at 3.0M req/mo).<br>&bull; Tier-2 routing share exceeds 30%<br>&bull; HITL escalation rate breaches 22% ceiling</td>
        <td style="padding:9px;"><strong>FinOps &amp; Quota Throttling:</strong> <strong style="color:#58A6FF;">AWS Budgets</strong> &amp; API Gateway tighten per-tenant token-bucket limits; enables aggressive <strong style="color:#58A6FF;">Valkey</strong> semantic cache matching; triggers router threshold audit.</td>
        <td style="padding:9px;"><strong>Ack: &lt; 1 hr | Mitigate: &lt; 4 hrs</strong><br>Notifies Cloud FinOps Lead, Model PM &amp; Platform SRE on-call.</td>
      </tr>
      <tr style="background-color:#161B2244; vertical-align:top;">
        <td style="text-align:center; padding:9px;"><span style="background-color:#58A6FF22; color:#58A6FF; border:1px solid #58A6FF; padding:2px 8px; border-radius:4px; font-weight:700; font-size:12px;">SEV-4</span><br><span style="font-size:11px; color:#58A6FF; font-weight:600;">Low</span></td>
        <td style="padding:9px; color:#E6EDF3;">&bull; P95 latency breach (&gt;450 ms Profile A or &gt;2.5 s Profile B) without safety impact<br>&bull; Non-critical CloudWatch custom telemetry tag drop</td>
        <td style="padding:9px;"><strong>Auto-Scaling &amp; Failover:</strong> Triggers <strong style="color:#58A6FF;">ECS Fargate</strong> task scale-out, shifts Bedrock inference to secondary model family, and replays buffered telemetry from SQS.</td>
        <td style="padding:9px;"><strong>Ack: &lt; 4 hrs | Resolve: Next Business Day</strong><br>Logged to Platform SRE operational queue and weekly MRM health digest.</td>
      </tr>
    </tbody>
  </table>

<div style="background-color:#161B22; border-left:4px solid #58A6FF; padding:10px 14px; margin:12px 0; border-radius:4px; font-size:12.5px; color:#C9D1D9; line-height:1.5;">
  <strong style="color:#58A6FF;">Normative Amendment CR-2 (FinOps Baseline Alignment — Gate C-9):</strong>
  PrivateLink endpoint-hour baseline is updated from $240/mo to <strong style="color:#F0F6FC;">$292.00/mo</strong> (20 mandatory VPC Interface Endpoints &times; 2 AZs = 40 endpoint-AZs @ $0.01/hr &times; 730 hrs, before data processing; +$14.60/mo each for optional <code style="color:#79C0FF;">bedrock</code> control-plane or <code style="color:#79C0FF;">rolesanywhere</code>), with the $2,350/mo fixed infrastructure floor re-derived under Gate <code style="color:#79C0FF;">C-9</code>.
</div>


  <div style="background-color:#161B22; border-left:4px solid #F85149; padding:10px 14px; font-size:12.5px; color:#C9D1D9; line-height:1.55;">
    <strong style="color:#F85149;">Mandatory Post-Incident Closure Invariant (Blameless RCA &rarr; Golden Set):</strong> Every <strong style="color:#F85149;">SEV-1</strong> and <strong style="color:#F0883E;">SEV-2</strong> incident requires a formal root-cause analysis within 72 hours and cannot be closed until the triggering failure scenario is sanitized and added as a permanent regression test case inside the <code style="color:#A371F7; background:#0D1117; padding:1px 5px; border-radius:4px;">N = 1,500+</code> Golden Evaluation Suite (&sect;4.1).
  </div>
</div>

<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-top:14px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#F85149; border-left:4px solid #F85149; padding-left:10px; margin-top:0; margin-bottom:10px; font-size:16px;">🛑 7.4 Enterprise Kill Switch Architecture: Emergency Governance Switch (&lt; 30 sec SLA)</h3>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:12px;">
    To satisfy Board-level operational resilience and <strong style="color:#3FB950;">SR 11-7</strong> supervisory containment mandates, <strong style="color:#58A6FF;">Hermes AI OS</strong> implements a deterministic, six-mode <strong style="color:#F85149;">Emergency Governance Switch</strong> backed by <strong style="color:#58A6FF;">AWS AppConfig</strong> (zero-downtime dynamic configuration) and <strong style="color:#58A6FF;">ElastiCache Valkey</strong> push invalidation—guaranteeing full control-plane and data-plane enforcement across all ECS Fargate workers and Lambda sandboxes in <strong style="color:#3FB950;">&lt; 30 seconds</strong> without code redeployment:
  </p>
  <h4 style="color:#F85149; margin-top:0; margin-bottom:6px; font-size:14.5px;">📋 Table 7.4-A &mdash; Six-Capability Emergency Governance Switch Specification &amp; Propagation SLAs</h4>
  <p style="color:#C9D1D9; font-size:13px; line-height:1.55; margin-top:0; margin-bottom:10px;">
    Defines each surgical containment switch, its AWS enforcement mechanism, fail-safe runtime behavior, authorization requirement, and deterministic propagation SLA:
  </p>
  <table style="width:100%; border-collapse:collapse; font-size:13px; color:#C9D1D9; line-height:1.5; margin-bottom:12px;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;">
        <th style="width:20%; text-align:left; padding:9px; color:#F85149; font-weight:700;">Switch Capability</th>
        <th style="width:26%; text-align:left; padding:9px; color:#58A6FF; font-weight:700;">AWS Enforcement Hook</th>
        <th style="width:32%; text-align:left; padding:9px; color:#E6EDF3; font-weight:700;">Deterministic Runtime Behavior</th>
        <th style="width:10%; text-align:center; padding:9px; color:#3FB950; font-weight:700;">SLA</th>
        <th style="width:12%; text-align:left; padding:9px; color:#D29922; font-weight:700;">Authority</th>
      </tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:9px; color:#F85149; font-weight:700;">1. Disable Model</td>
        <td style="padding:9px;">Layer 13 Bedrock Client + <strong style="color:#58A6FF;">AppConfig</strong> ARN Blocklist</td>
        <td style="padding:9px;">Immediately revokes calls to a compromised or drifting model ARN and fails over to the pre-qualified secondary Bedrock model family.</td>
        <td style="text-align:center; padding:9px; color:#3FB950; font-weight:700; font-family:monospace;">&lt; 15 sec</td>
        <td style="padding:9px;">Model PM / SRE Lead</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="padding:9px; color:#F85149; font-weight:700;">2. Disable Agent</td>
        <td style="padding:9px;">Layer 9/10 <strong style="color:#58A6FF;">OPA Rego</strong> Agent Identity Revocation</td>
        <td style="padding:9px;">Halts execution of a specific LangGraph sub-agent (e.g., <em>Scribe</em> or <em>Retriever</em>) and snapshots partial state to <strong style="color:#D29922;">L16 HITL Gateway</strong>.</td>
        <td style="text-align:center; padding:9px; color:#3FB950; font-weight:700; font-family:monospace;">&lt; 15 sec</td>
        <td style="padding:9px;">AI Platform Lead / SecOps</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:9px; color:#F85149; font-weight:700;">3. Disable Tenant</td>
        <td style="padding:9px;">Layer 1/2 API Gateway Authorizer + <strong style="color:#58A6FF;">KMS Grant Suspend</strong></td>
        <td style="padding:9px;">Isolates a single compromised tenant (<code style="color:#F85149;">403 TENANT_SUSPENDED</code>) and suspends its KMS CMK decryption grant with zero impact on co-tenants.</td>
        <td style="text-align:center; padding:9px; color:#3FB950; font-weight:700; font-family:monospace;">&lt; 10 sec</td>
        <td style="padding:9px;">CISO / SecOps</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="padding:9px; color:#D29922; font-weight:700;">4. Force HITL</td>
        <td style="padding:9px;">Layer 7/18 Threshold Override (<code style="color:#D29922;">P_cutoff = 0.00</code>)</td>
        <td style="padding:9px;">Suspends 100% of autonomous <code style="color:#3FB950;">200 OK</code> clearances across Profile A/B and routes every decision to <strong style="color:#D29922;">L16 HITL Gateway</strong> human sign-off (<code style="color:#D29922;">202 Accepted</code>).</td>
        <td style="text-align:center; padding:9px; color:#3FB950; font-weight:700; font-family:monospace;">&lt; 20 sec</td>
        <td style="padding:9px;">MRM Lead / BSA Officer</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:9px; color:#A371F7; font-weight:700;">5. Force Tier-2 Only</td>
        <td style="padding:9px;">Layer 6 Predictive Router Bypass Flag</td>
        <td style="padding:9px;">Bypasses Tier-0 STP and Tier-1 micro-models during suspected router calibration drift, routing all traffic to Tier-2 reasoning + Guardrails.</td>
        <td style="text-align:center; padding:9px; color:#3FB950; font-weight:700; font-family:monospace;">&lt; 20 sec</td>
        <td style="padding:9px;">Model PM / MRM</td>
      </tr>
      <tr style="background-color:#161B2244; vertical-align:top;">
        <td style="padding:9px; color:#F85149; font-weight:700;">6. Block External Tools</td>
        <td style="padding:9px;">Layer 10/15 <strong style="color:#58A6FF;">OPA Tool Policy</strong> + Lambda Concurrency = 0</td>
        <td style="padding:9px;">Cuts off all external ledger/sanctions API tool calls immediately, restricting agents strictly to read-only internal <strong style="color:#58A6FF;">Aurora pgvector</strong> RAG.</td>
        <td style="text-align:center; padding:9px; color:#3FB950; font-weight:700; font-family:monospace;">&lt; 15 sec</td>
        <td style="padding:9px;">CISO / Platform SRE</td>
      </tr>
    </tbody>
  </table>
  <div style="background-color:#161B22; border-left:4px solid #D29922; padding:10px 14px; font-size:12.5px; color:#C9D1D9; line-height:1.55;">
    <strong style="color:#D29922;">Dual-Custody &amp; Audit Invariant:</strong> Any emergency switch activation may be triggered unilaterally by an authorized on-call responder to protect safety (<strong style="color:#3FB950;">fail-safe bias</strong>), whereas <strong>deactivating (re-enabling)</strong> a switch requires dual-custody sign-off (<em>Platform SRE + MRM/SecOps</em>) and writes an immutable SHA-256 governance event to <strong style="color:#58A6FF;">Layer 19 S3 Object Lock</strong>.
  </div>
</div>


<h2 id="s8" style="color:#58A6FF;border-bottom:2px solid #58A6FF;padding-bottom:6px;margin-top:28px;">🟦 8. API Interface & Integration Contract</h2>

<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-bottom:14px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin:0;">
    To integrate seamlessly with core banking payment engines, case management portals, and compliance dashboards, <strong style="color:#58A6FF;">Hermes AI OS</strong> exposes a versioned, strictly typed REST/JSON contract over private <strong style="color:#58A6FF;">Amazon API Gateway (Layer 1)</strong>—enforcing cryptographic tenant headers, idempotency keys, profile routing (<code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">PROFILE_A | B | C</code>), and structured citation/audit payloads.
  </p>
</div>


<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-bottom:14px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#58A6FF; border-left:4px solid #58A6FF; padding-left:10px; margin-top:0; margin-bottom:10px; font-size:16px;">🟦 8.1 Synchronous / Async Compliance Evaluation Endpoint</h3>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin:0;">
    Core banking payment rails and case management portals invoke <strong style="color:#58A6FF;">Hermes AI OS</strong> through a unified private REST endpoint (<code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">POST /v1/compliance/evaluate</code>). Each request passes cryptographic tenant identity headers, an idempotency key to prevent duplicate ledger processing, and an explicit <code style="color:#D29922; background:#161B22; padding:1px 5px; border-radius:4px;">workload_profile</code> selector (<code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">PROFILE_A | PROFILE_B | PROFILE_C</code>).
  </p>
</div>


* **Endpoint:** <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">POST /v1/compliance/evaluate</code> (Private API Gateway via VPC endpoint)
* **Authentication:** Mutual TLS (<code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">mTLS</code>) + IAM SigV4 / OIDC bearer token containing a verified <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">tenant_id</code> claim.
* **Idempotency :** clients send an idempotency key (<code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">request_id</code>); duplicates return the original <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">decision_id</code> rather than re-running inference.

> **ILLUSTRATIVE EXAMPLE — synthetic data only.**

```json
{
  "request_id": "req-9f8e7d6c-5b4a-4321-8765-abcdef123456",
  "tenant_id": "tenant-tier1-ny-01",
  "workload_profile": "PROFILE_A",
  "workflow_type": "SWIFT_SANCTIONS_SCREENING",
  "priority": "REALTIME",
  "payload": {
    "raw_wire_narrative": "Originator Meridian Trading Corp (Acct 984210045) wire transfer of USD 48,500 via CHASUS33 to Caspian Freight Ltd for trade invoice #INV-8841",
    "amount_usd": 48500.00,
    "corridor": "US-AE"
  }
}

```

<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-bottom:14px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#58A6FF; border-left:4px solid #58A6FF; padding-left:10px; margin-top:0; margin-bottom:10px; font-size:16px;">🟦 8.2 Standardized Governed Response Payload</h3>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin:0;">
    Every response returned by <strong style="color:#58A6FF;">Hermes AI OS</strong> wraps the model or STP decision in a deterministic governance envelope—exposing the disposition (<code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">CLEAR</code> vs. <code style="color:#D29922; background:#161B22; padding:1px 5px; border-radius:4px;">ESCALATE_HITL</code>), calibrated risk score, inline faithfulness score, source document citations, and the immutable <strong style="color:#58A6FF;">S3 WORM</strong> audit receipt URI.
  </p>
</div>

```json
{
  "request_id": "req-9f8e7d6c-5b4a-4321-8765-abcdef123456",
  "tenant_id": "tenant-tier1-ny-01",
  "status": "ESCALATED_HITL",
  "http_status": 202,
  "decision": "ESCALATE_HITL",
  "calibrated_risk_score": 0.24,
  "faithfulness_score": null,
  "latency_ms": 184,
  "threshold_applied": {
    "stp_floor": 0.0625,
    "hitl_escalation_cutoff": 0.18,
    "band_triggered": "BAND_3_MANDATORY_HITL"
  },
  "governance_versions": {
    "router_model_version": "hermes-onnx-router-v1.0.7",
    "risk_classifier_version": "hermes-onnx-risk-v1.0.7",
    "prompt_version_sha": "sha256:4a8f9c2e1b7d...",
    "guardrail_policy_version": "bedrock-guardrail-aml-v2.1"
  },
  "explainability_trace": {
    "routing_reason_codes": ["CORRIDOR_ELEVATED_RISK:0.41", "NON_RECURRING_COUNTERPARTY:0.32"],
    "escalation_triggers": ["RISK_SCORE_ABOVE_0.18"],
    "triggered_rule_ids": ["BSA_RULE_402B_v3.4:REVIEW"],
    "influential_chunks": [],
    "risk_score_decomposition": {
      "base_prior": 0.06,
      "sanctions_fuzzy_match": 0.14,
      "structuring_velocity": 0.07,
      "tenure_discount": -0.03
    }
  },
  "audit_receipt": {
    "worm_receipt_id": "worm-20261129-shard04-99182",
    "hitl_case_id": "case-9f8e7d6c",
    "hitl_workflow_execution_arn": "arn:aws:states:us-east-1:123456789012:execution:hermes-hitl:case-9f8e7d6c"
  }
}

```
 <p style="color:#8B949E; font-size:12.5px; margin-top:6px;"><em>Note:</em> Because the sample request in &sect;8.1 specifies <code>"workload_profile": "PROFILE_A"</code> (which bypasses Layer 7/8 RAG retrieval per Table 1.4.3-A), <code>influential_chunks</code> is empty (<code>[]</code>); on <code>PROFILE_B</code> RAG synthesis requests, <code>influential_chunks</code> populates with ranked <code>doc_id</code>, <code>chunk_id</code>, <code>rerank_score</code>, and <code>entailment_score</code> objects.</p>
<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-top:14px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#A371F7; border-left:4px solid #A371F7; padding-left:10px; margin-top:0; margin-bottom:10px; font-size:16px;">🟪 8.2.1 Examiner-Ready AI Decision Explainability Contract</h3>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:12px;">
    Grounding verification (<code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">Faithfulness &gt;= 0.90</code>) proves that an output does not hallucinate, but <strong style="color:#3FB950;">SR 11-7</strong> and <strong style="color:#3FB950;">FinCEN BSA/AML</strong> examiners also require transparent <strong>Decision Explainability</strong>. Every governed response payload (<strong style="color:#58A6FF;">&sect;8.2</strong>), <strong style="color:#D29922;">L16 HITL Gateway</strong> analyst packet (<strong style="color:#58A6FF;">L16</strong>), and retention-configurable (7-year default) <strong style="color:#58A6FF;">S3 WORM</strong> receipt (<strong style="color:#58A6FF;">L19</strong>) must embed a structured <code style="color:#A371F7; background:#161B22; padding:1px 5px; border-radius:4px;">explainability_trace</code> object covering all five audit dimensions below:
  </p>
  <h4 style="color:#A371F7; margin-top:0; margin-bottom:6px; font-size:14.5px;">📋 Table 8.2.1-A &mdash; Five-Pillar Decision Explainability Specification</h4>
  <p style="color:#C9D1D9; font-size:13px; line-height:1.55; margin-top:0; margin-bottom:10px;">
    Maps each examiner explainability question to its deterministic telemetry source, structured JSON field, and presentation surface across analyst review and audit storage:
  </p>
  <table style="width:100%; border-collapse:collapse; font-size:13px; color:#C9D1D9; line-height:1.5; margin-bottom:12px;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;">
        <th style="width:22%; text-align:left; padding:9px; color:#A371F7; font-weight:700;">Explainability Dimension</th>
        <th style="width:24%; text-align:left; padding:9px; color:#58A6FF; font-weight:700;">Source Layer &amp; Engine</th>
        <th style="width:54%; text-align:left; padding:9px; color:#3FB950; font-weight:700;">Structured Output &amp; Examiner Traceability</th>
      </tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:9px; color:#58A6FF; font-weight:700;">1. Routing Rationale<br><span style="font-size:11.5px; color:#8B949E;">(Why Tier 0 / 1 / 2?)</span></td>
        <td style="padding:9px;">Layer 6 (<strong style="color:#A371F7;">In-Process ONNX Router</strong> + SHAP feature weights)</td>
        <td style="padding:9px;">Logs <code style="color:#A371F7;">routing_reason_codes</code> and top-3 complexity drivers (e.g., <code style="color:#58A6FF;">multi_hop_ubo=0.41</code>, <code style="color:#58A6FF;">high_risk_corridor=0.33</code>) explaining why Tier 2 reasoning was selected over Tier 0/1.</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="padding:9px; color:#D29922; font-weight:700;">2. Escalation Rationale<br><span style="font-size:11.5px; color:#8B949E;">(Why HITL?)</span></td>
        <td style="padding:9px;">Layer 10 (<strong style="color:#F85149;">OPA</strong>) &amp; Layer 18 (<strong style="color:#3FB950;">Grounding Gate</strong>)</td>
        <td style="padding:9px;">Records explicit <code style="color:#D29922;">escalation_triggers</code> (e.g., <code style="color:#D29922;">RISK_SCORE_ABOVE_0.18</code>, <code style="color:#F85149;">FAITHFULNESS_0.84_BELOW_0.90</code>, or <code style="color:#D29922;">MAX_3_TURNS_REACHED</code>).</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:9px; color:#3FB950; font-weight:700;">3. Triggered Rule Lineage<br><span style="font-size:11.5px; color:#8B949E;">(Which Policy Fired?)</span></td>
        <td style="padding:9px;">Layer 7 (<strong style="color:#58A6FF;">Step Functions STP</strong>) &amp; Layer 10 (<strong style="color:#58A6FF;">OPA</strong>)</td>
        <td style="padding:9px;">Emits exact <code style="color:#3FB950;">triggered_rule_ids</code>, rule-pack semantic version, and boolean condition trace (e.g., <code style="color:#58A6FF;">BSA_RULE_402B_v3.4: PASS</code>) for deterministic audit replay.</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="padding:9px; color:#58A6FF; font-weight:700;">4. Evidence Chunk Attribution<br><span style="font-size:11.5px; color:#8B949E;">(Which Chunks Drove It?)</span></td>
        <td style="padding:9px;">Layer 11 (<strong style="color:#58A6FF;">Aurora Hybrid RAG</strong>) + <strong style="color:#58A6FF;">Bedrock Rerank</strong></td>
        <td style="padding:9px;">Ranks <code style="color:#58A6FF;">influential_chunks[]</code> by cross-encoder relevance &amp; NLI entailment span score, linking every generated sentence to its exact <code style="color:#58A6FF;">doc_id</code>, page, and character offset.</td>
      </tr>
      <tr style="vertical-align:top;">
        <td style="padding:9px; color:#F85149; font-weight:700;">5. Risk Score Decomposition<br><span style="font-size:11.5px; color:#8B949E;">(How Was P Computed?)</span></td>
        <td style="padding:9px;">Layer 6/13 Calibrated Scorer (<strong style="color:#58A6FF;">SageMaker Clarify</strong>)</td>
        <td style="padding:9px;">Decomposes composite probability <code style="color:#D29922;">P = 0.24</code> into additive factor contributions (e.g., <code style="color:#F85149;">sanctions_fuzzy_match: +0.14</code>, <code style="color:#D29922;">structuring_velocity: +0.07</code>, <code style="color:#3FB950;">tenure_discount: -0.03</code>).</td>
      </tr>
    </tbody>
  </table>
  <div style="background-color:#161B22; border-left:4px solid #A371F7; padding:10px 14px; font-size:12.5px; color:#C9D1D9; line-height:1.55;">
    <strong style="color:#A371F7;">Examiner &amp; Analyst Transparency Invariant:</strong> In <strong style="color:#D29922;">L16 HITL Gateway</strong>, the explainability trace renders directly alongside re-hydrated entity details as an interactive &ldquo;Why Flagged?&rdquo; card—accelerating analyst disposition by <strong style="color:#3FB950;">45% (unvalidated hypothesis, A-3)</strong> while giving SR 11-7 validators complete white-box decision lineage.
  </div>
</div>

<div style="background-color:#161B22; border-left:4px solid #58A6FF; padding:12px 16px; margin:14px 0; border-radius:4px; font-size:13px; color:#C9D1D9; line-height:1.6;">
  <strong style="color:#58A6FF;">Normative Amendment CR-1 (§8.2 Outbox &amp; Response Schema Alignment):</strong>
  <code style="color:#79C0FF;">threshold_applied</code> is persisted as structured <code style="color:#79C0FF;">JSONB</code> in <code style="color:#79C0FF;">decision_outbox</code> alongside <code style="color:#79C0FF;">workload_profile</code> (<code style="color:#79C0FF;">PROFILE_A</code>, <code style="color:#79C0FF;">PROFILE_B</code>, <code style="color:#79C0FF;">PROFILE_C</code>), <code style="color:#79C0FF;">calibrated_risk_score</code>, <code style="color:#79C0FF;">faithfulness_score</code>, and <code style="color:#79C0FF;">governance_versions</code>.
</div>


<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#58A6FF; border-left:4px solid #58A6FF; padding-left:10px; margin-top:0; margin-bottom:10px; font-size:16px;">🟦 8.3 HTTP Status Codes &amp; Deterministic Error Contract</h3>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:14px;">
    Upstream banking clients rely on predictable, machine-readable status codes to distinguish autonomous clearances from asynchronous human-in-the-loop escalations, guardrail blocks, and circuit-breaker fallbacks:
  </p>

  <h4 style="color:#58A6FF; margin-top:12px; margin-bottom:6px; font-size:14.5px;">📋 Table 8.3-A &mdash; Standardized REST/JSON Response Status Codes &amp; Client Recovery Contract</h4>
<p style="color:#C9D1D9; font-size:13px; line-height:1.55; margin-top:0; margin-bottom:10px;">
  Specifies the machine-readable HTTP status codes, governance tokens, and deterministic retry/escalation instructions returned to upstream payment rails and compliance portals across synchronous STP clearances, asynchronous <strong style="color:#D29922;">L16 HITL Gateway</strong> holds, and <strong style="color:#F85149;">Guardrail/OPA</strong> policy blocks:
</p>

  <table style="width:100%; border-collapse:collapse; font-size:13.5px; color:#C9D1D9; line-height:1.5;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;">
        <th style="width:14%; text-align:center; padding:10px; color:#58A6FF; font-weight:700;">HTTP Code</th>
        <th style="width:24%; text-align:left; padding:10px; color:#E6EDF3; font-weight:700;">Error / Status Token</th>
        <th style="width:36%; text-align:left; padding:10px; color:#D29922; font-weight:700;">Trigger Condition</th>
        <th style="width:26%; text-align:left; padding:10px; color:#3FB950; font-weight:700;">Client Action</th>
      </tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="text-align:center; padding:10px; color:#3FB950; font-weight:700; font-family:monospace;">200 OK</td>
        <td style="padding:10px; color:#3FB950; font-weight:600;"><code>GOVERNED_DECISION</code></td>
        <td style="padding:10px; color:#C9D1D9;">STP rule or LLM cleared inline faithfulness bar (<code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">&gt;= 0.90</code>) with WORM receipt sealed.</td>
        <td style="padding:10px; color:#C9D1D9;">Process disposition &amp; persist WORM URI.</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="text-align:center; padding:10px; color:#D29922; font-weight:700; font-family:monospace;">202 Accepted</td>
        <td style="padding:10px; color:#D29922; font-weight:600;"><code>ESCALATED_TO_HITL</code></td>
        <td style="padding:10px; color:#C9D1D9;">Risk score <code style="color:#D29922; background:#161B22; padding:1px 5px; border-radius:4px;">P &gt;= 0.18</code>, 3-turn cap reached, or faithfulness <code style="color:#F85149; background:#161B22; padding:1px 5px; border-radius:4px;">&lt; 0.90</code>; queued to L16 HITL Gateway.</td>
        <td style="padding:10px; color:#C9D1D9;">Hold wire/case; await HITL webhook callback.</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="text-align:center; padding:10px; color:#F85149; font-weight:700; font-family:monospace;">403 Forbidden</td>
        <td style="padding:10px; color:#F85149; font-weight:600;"><code>POLICY_OR_TENANT_DENIED</code></td>
        <td style="padding:10px; color:#C9D1D9;">Invalid tenant JWT/IAM binding (L2) or OPA policy violation (L10).</td>
        <td style="padding:10px; color:#C9D1D9;">Do not retry; log security audit event.</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="text-align:center; padding:10px; color:#F85149; font-weight:700; font-family:monospace;">422 Unprocessable</td>
        <td style="padding:10px; color:#F85149; font-weight:600;"><code>GUARDRAIL_BLOCKED</code></td>
        <td style="padding:10px; color:#C9D1D9;">Prompt injection, jailbreak, or prohibited content intercepted by Layer 3 Guardrails.</td>
        <td style="padding:10px; color:#C9D1D9;">Quarantine payload &amp; escalate to SecOps.</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="text-align:center; padding:10px; color:#D29922; font-weight:700; font-family:monospace;">429 Too Many</td>
        <td style="padding:10px; color:#D29922; font-weight:600;"><code>TENANT_QUOTA_EXCEEDED</code></td>
        <td style="padding:10px; color:#C9D1D9;">Tenant token/minute or API Gateway rate ceiling exceeded (L1 / L17).</td>
        <td style="padding:10px; color:#C9D1D9;">Exponential backoff using <code>Retry-After</code> header.</td>
      </tr>
      <tr style="background-color:#161B2244; vertical-align:top;">
        <td style="text-align:center; padding:10px; color:#F85149; font-weight:700; font-family:monospace;">503 Unavailable</td>
        <td style="padding:10px; color:#F85149; font-weight:600;"><code>FAILSAFE_CIRCUIT_OPEN</code></td>
        <td style="padding:10px; color:#C9D1D9;">Both primary and secondary Bedrock model families degraded beyond RTO.</td>
        <td style="padding:10px; color:#C9D1D9;">Route transaction to manual compliance queue.</td>
      </tr>
    </tbody>
  </table>
</div>


> Model identifiers in the examples (<code style="color:#A371F7;background:#161B22;padding:1px 5px;border-radius:4px;">amazon.nova-micro-v1:0</code>, <code style="color:#3FB950;background:#161B22;padding:1px 5px;border-radius:4px;">anthropic.claude-sonnet-4-20250514-v1:0</code>) are **illustrative**; pin to the model IDs currently offered in the target Bedrock Region at build time.

---

<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#58A6FF; border-left:4px solid #58A6FF; padding-left:10px; margin-top:0; margin-bottom:10px; font-size:16px;">🟦 8.4 Institutional Audit &amp; Observability User Journeys</h3>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:12px;">
    Defines how internal compliance investigators, Model Risk validators, and external regulatory examiners traverse <strong style="color:#58A6FF;">Hermes AI OS</strong> interfaces during live case review and retrospective audits:
  </p>
  <table style="width:100%; border-collapse:collapse; font-size:13px; color:#C9D1D9; line-height:1.5;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;">
        <th style="width:22%; text-align:left; padding:9px; color:#58A6FF;">Institutional Role</th>
        <th style="width:24%; text-align:left; padding:9px; color:#A371F7;">Entry Interface</th>
        <th style="width:54%; text-align:left; padding:9px; color:#3FB950;">End-to-End Verification &amp; Audit Journey</th>
      </tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:9px; color:#D29922; font-weight:700;">1. BSA/AML Investigator</td>
        <td style="padding:9px;"><strong style="color:#D29922;">Investigator Portal</strong> (L16)</td>
        <td style="padding:9px;">Opens escalated alert &rarr; inspects re-hydrated entity details (via KMS Vault IAM session) &rarr; verifies inline policy citations &rarr; approves or overrides SAR draft with structured reason code &rarr; seals dual-signed WORM record.</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="padding:9px; color:#58A6FF; font-weight:700;">2. MRM Validator / Regulator</td>
        <td style="padding:9px;"><strong style="color:#58A6FF;">AWS Audit Manager</strong> + S3 WORM Explorer</td>
        <td style="padding:9px;">Queries historical <code style="color:#58A6FF;">decision_id</code> &rarr; verifies SHA-256 hash chain integrity in <strong style="color:#58A6FF;">S3 Object Lock</strong> &rarr; inspects pinned <code style="color:#A371F7;">prompt_version_sha</code>, <code style="color:#58A6FF;">bedrock_model_arn</code>, faithfulness score, and CI validation card in <strong style="color:#58A6FF;">SageMaker Model Registry</strong>.</td>
      </tr>
      <tr style="vertical-align:top;">
        <td style="padding:9px; color:#3FB950; font-weight:700;">3. AI Platform SRE / FinOps</td>
        <td style="padding:9px;"><strong style="color:#58A6FF;">QuickSight AI Ops</strong> &amp; CloudWatch (L17)</td>
        <td style="padding:9px;">Monitors real-time P95 latency, cache hit rate, Guardrail injection blocks, and per-tenant cost/1K &rarr; receives SNS/PagerDuty alert on drift &rarr; triggers <strong style="color:#58A6FF;">AppConfig</strong> rollback in <code style="color:#3FB950;">&lt; 30 seconds</code>.</td>
      </tr>
    </tbody>
  </table>
</div>



<div style="background-color:#0D1117; border:1px solid #30363D; border-left:4px solid #58A6FF; border-radius:8px; padding:16px; margin-top:12px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
<h3 style="color:#58A6FF; border-left:4px solid #58A6FF; padding-left:10px; margin-top:0; margin-bottom:10px; font-size:16px;">🟦 8.5 Asynchronous Case-Status Retrieval &amp; Authenticated Callback Contracts</h3><p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:10px;">A <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">202 Accepted</code> response (Layer 16 escalation) is only useful if the client can learn the outcome reliably. Two complementary mechanisms are defined: polling and authenticated callback. Both are idempotent and neither exposes the Step Functions task token.</p><h4 style="color:#58A6FF; margin-top:12px; margin-bottom:6px; font-size:14.5px;">📋 Table 8.5-A &mdash; Case-status and decision retrieval</h4>  <table style="width:100%; border-collapse:collapse; font-size:13px; color:#C9D1D9; line-height:1.5; margin-bottom:12px;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;"><th style="width:30%; text-align:left; padding:9px; color:#58A6FF; font-weight:700;">Endpoint</th><th style="width:20%; text-align:left; padding:9px; color:#58A6FF; font-weight:700;">Purpose</th><th style="width:50%; text-align:left; padding:9px; color:#58A6FF; font-weight:700;">Contract</th></tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;"><code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">POST /v1/compliance/evaluate</code></td><td style="padding:9px;">Submit (existing)</td><td style="padding:9px;"><code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">202</code> returns <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">case_id</code>, <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">decision_id</code>, <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">Location</code> header and <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">Retry-After</code></td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;"><code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">GET /v1/compliance/cases/{case_id}</code></td><td style="padding:9px;">Poll case state</td><td style="padding:9px;">State: <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">PENDING_REVIEW | IN_REVIEW | PENDING_CHECKER | ESCALATED_SLA | DISPOSITIONED | CANCELLED</code>; SLA deadline; no PII; <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">404</code> for unknown or unauthorized tenant (no existence leak)</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;"><code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">GET /v1/compliance/decisions/{decision_id}</code></td><td style="padding:9px;">Retrieve final decision</td><td style="padding:9px;">Disposition, reason code, <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">worm_receipt_id</code>, receipt status (provisional / sealed); <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">409</code> while not yet final</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;"><code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">PUT /v1/compliance/callbacks/{endpoint_id}</code></td><td style="padding:9px;">Register callback endpoint</td><td style="padding:9px;">HTTPS URL, mTLS client identity, signing-key reference; tenant-scoped; changes are audited</td></tr>
    </tbody>
  </table><h4 style="color:#58A6FF; margin-top:12px; margin-bottom:6px; font-size:14.5px;">Callback authentication and delivery rules</h4><ul style="color:#C9D1D9; font-size:13.5px; line-height:1.6; margin:0 0 8px 0; padding-left:20px;">
    <li style="margin-bottom:5px;"><strong style="color:#58A6FF;">Transport &amp; identity:</strong> private mTLS to the registered endpoint; payload signed (JWS or HMAC-SHA-256) with a tenant-specific key held in KMS/Secrets Manager.</li>
    <li style="margin-bottom:5px;"><strong style="color:#58A6FF;">Replay protection:</strong> each callback carries a timestamp, a unique <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">event_id</code>, and a sequence number; receivers reject stale timestamps and duplicates.</li>
    <li style="margin-bottom:5px;"><strong style="color:#58A6FF;">Delivery:</strong> at-least-once with exponential backoff and a dead-letter queue; the receiver must be idempotent on <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">event_id</code>. Polling remains the source of truth if callbacks fail.</li>
    <li style="margin-bottom:5px;"><strong style="color:#F85149;">Content minimization:</strong> callbacks carry identifiers, state, and disposition only; SAR-related cases are never delivered to endpoints outside the BSA-authorized group.</li>
    <li style="margin-bottom:5px;"><strong style="color:#F85149;">Secrets:</strong> the Step Functions task token and any vault material are never included in API responses or callbacks.</li>
  </ul><div style="background-color:#161B22; border:1px solid #30363D; border-left:4px solid #D29922; border-radius:6px; padding:12px 16px; margin-top:10px; margin-bottom:14px; color:#C9D1D9; font-size:13px; line-height:1.6; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <strong style="color:#D29922;">Replaces prior v1.0.3 / v1.0.4 payload field.</strong> The sample response field <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">a2i_human_loop_arn</code> is replaced by <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">hitl_case_id</code> and <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">hitl_workflow_execution_arn</code> (illustrative values only).
</div>
</div>


<div style="background-color:#161B22; border-left:4px solid #58A6FF; padding:12px 16px; margin:14px 0; border-radius:4px; font-size:13px; color:#C9D1D9; line-height:1.6;">
  <strong style="color:#58A6FF;">Normative Amendment CR-1 (§8.5 Tenant Callback Registry &amp; Case Status Alignment):</strong>
  <code style="color:#79C0FF;">PUT /v1/compliance/callbacks/{endpoint_id}</code> is backed by RLS-protected table <code style="color:#79C0FF;">tenant_callbacks</code> (<code style="color:#79C0FF;">endpoint_id UUID PRIMARY KEY</code>, <code style="color:#79C0FF;">UNIQUE (tenant_id, endpoint_id)</code>), enforcing <code style="color:#79C0FF;">https://</code> endpoint URLs (<code style="color:#79C0FF;">chk_tenant_callbacks_https</code>), <code style="color:#79C0FF;">mtls_client_cert_id</code>, <code style="color:#79C0FF;">kms_signing_key_arn</code>, and <code style="color:#79C0FF;">sar_authorized</code> isolation. External case status polling reflects canonical <code style="color:#79C0FF;">hitl_cases.case_status</code> values.
</div>

<h3 style="color:#F0F6FC; border-bottom:1px solid #30363D; padding-bottom:6px; margin-top:28px;">8.6 Internal Layer 16 HITL Workbench REST API Contract (Normative Amendment CR-3)</h3>
<p style="color:#C9D1D9; font-size:13.5px; line-height:1.6;">
  All 7 internal routes are exposed strictly over Internal ALB + <strong style="color:#F0F6FC;">Private Enterprise Corporate IdP (OIDC / SAML 2.0 + Hardware MFA)</strong> reachable over AWS Direct Connect / Transit Gateway (<code style="color:#79C0FF;">services/fastapi_gateway/</code> &rarr; <code style="color:#79C0FF;">services/streamlit_hitl_workbench/</code>). <strong style="color:#F0F6FC;">Universal SAR Isolation Invariant:</strong> Every route enforces DB <code style="color:#79C0FF;">RESTRICTIVE</code> RLS (<code style="color:#79C0FF;">0 rows</code> returned to SQL) translated by FastAPI into <code style="color:#79C0FF;">HTTP 404 Not Found</code> for unauthorized callers.
</p>

<table style="width:100%; border-collapse:collapse; font-size:12.5px; margin:14px 0 20px 0; border:1px solid #30363D; color:#C9D1D9;">
  <thead>
    <tr style="background-color:#161B22; color:#F0F6FC; text-align:left;">
      <th style="padding:8px 10px; border:1px solid #30363D; width:9%;">Method</th>
      <th style="padding:8px 10px; border:1px solid #30363D; width:33%;">Internal Route (Internal ALB + Corp IdP MFA)</th>
      <th style="padding:8px 10px; border:1px solid #30363D; width:58%;">Hardened Contract, State Transitions &amp; Four-Role RBAC Invariant</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td style="padding:8px 10px; border:1px solid #30363D;"><code style="color:#79C0FF;">GET</code></td>
      <td style="padding:8px 10px; border:1px solid #30363D;"><code style="color:#79C0FF;">/v1/internal/hitl/cases</code></td>
      <td style="padding:8px 10px; border:1px solid #30363D;"><strong style="color:#F0F6FC;">All 4 Portal Roles (incl. Auditor Read-Only):</strong> Tenant-scoped queue listing (<code style="color:#79C0FF;">PENDING_REVIEW</code>, <code style="color:#79C0FF;">IN_REVIEW</code>, <code style="color:#79C0FF;">PENDING_CHECKER</code>, <code style="color:#79C0FF;">ESCALATED_SLA</code>); DB <code style="color:#79C0FF;">RESTRICTIVE</code> SAR policy enforces SAR isolation.</td>
    </tr>
    <tr style="background-color:#0D1117;">
      <td style="padding:8px 10px; border:1px solid #30363D;"><code style="color:#79C0FF;">GET</code></td>
      <td style="padding:8px 10px; border:1px solid #30363D;"><code style="color:#79C0FF;">/v1/internal/hitl/cases/{case_id}</code></td>
      <td style="padding:8px 10px; border:1px solid #30363D;"><strong style="color:#F0F6FC;">All 4 Portal Roles (incl. Auditor Read-Only):</strong> Returns tokenized evidence packet, <code style="color:#79C0FF;">review_notes_tokenized</code>, and <code style="color:#79C0FF;">explainability_trace</code>; returns <code style="color:#79C0FF;">HTTP 404</code> on tenant or SAR mismatch.</td>
    </tr>
    <tr>
      <td style="padding:8px 10px; border:1px solid #30363D;"><code style="color:#79C0FF;">POST</code></td>
      <td style="padding:8px 10px; border:1px solid #30363D;"><code style="color:#79C0FF;">/v1/internal/hitl/cases/{case_id}/claim</code></td>
      <td style="padding:8px 10px; border:1px solid #30363D;"><strong style="color:#F0F6FC;">Investigator / Supervisor / BSA Officer (Auditor &rarr; <code>403</code>):</strong> Atomic <code style="color:#79C0FF;">row_version</code> claim with <code style="color:#79C0FF;">[Proposed: 30-minute claim TTL]</code>; transitions <code style="color:#79C0FF;">PENDING_REVIEW &rarr; IN_REVIEW</code> while preserving <code style="color:#79C0FF;">PENDING_CHECKER</code> (<code style="color:#79C0FF;">checker_id &lt;&gt; maker_id</code>) and <code style="color:#79C0FF;">ESCALATED_SLA</code> states.</td>
    </tr>
    <tr style="background-color:#0D1117;">
      <td style="padding:8px 10px; border:1px solid #30363D;"><code style="color:#79C0FF;">POST</code></td>
      <td style="padding:8px 10px; border:1px solid #30363D;"><code style="color:#79C0FF;">/v1/internal/hitl/cases/{case_id}/release</code></td>
      <td style="padding:8px 10px; border:1px solid #30363D;"><strong style="color:#F0F6FC;">Active Claimant / Supervisor / BSA Officer (Auditor &rarr; <code>403</code>):</strong> Clears <code style="color:#79C0FF;">claimed_by = NULL</code>, <code style="color:#79C0FF;">claim_expires_at = NULL</code>; returns <code style="color:#79C0FF;">IN_REVIEW</code> to <code style="color:#79C0FF;">PENDING_REVIEW</code> while preserving <code style="color:#79C0FF;">PENDING_CHECKER</code> and <code style="color:#79C0FF;">ESCALATED_SLA</code>.</td>
    </tr>
    <tr>
      <td style="padding:8px 10px; border:1px solid #30363D;"><code style="color:#79C0FF;">POST</code></td>
      <td style="padding:8px 10px; border:1px solid #30363D;"><code style="color:#79C0FF;">/v1/internal/hitl/cases/{case_id}/rehydrate</code></td>
      <td style="padding:8px 10px; border:1px solid #30363D;"><strong style="color:#F0F6FC;">Active Claimant Only (Auditor &rarr; <code>403</code>):</strong> Verifies <code style="color:#79C0FF;">claimed_by == caller_id AND claim_expires_at &gt; NOW()</code> + SAR role; JIT decrypts <code style="color:#79C0FF;">pii_token_vault</code> via tenant KMS CMK inside investigator session (CloudTrail KMS Data Event audited; never logged).</td>
    </tr>
    <tr style="background-color:#0D1117;">
      <td style="padding:8px 10px; border:1px solid #30363D;"><code style="color:#79C0FF;">POST</code></td>
      <td style="padding:8px 10px; border:1px solid #30363D;"><code style="color:#79C0FF;">/v1/internal/hitl/cases/{case_id}/decision</code></td>
      <td style="padding:8px 10px; border:1px solid #30363D;"><strong style="color:#F0F6FC;">Active Claimant Only (Auditor &rarr; <code>403</code>):</strong> Single-control returns <code style="color:#79C0FF;">HTTP 200 OK</code> (<code style="color:#79C0FF;">DISPOSITIONED</code>) and fires Lambda <code style="color:#79C0FF;">SendTaskSuccess</code>. Dual-control (<code style="color:#79C0FF;">amount &gt; $250K</code> or <code style="color:#79C0FF;">P &ge; 0.75</code>): Maker submit clears claim, sets <code style="color:#79C0FF;">PENDING_CHECKER</code>, and returns <code style="color:#79C0FF;">HTTP 202 Accepted</code> without firing <code style="color:#79C0FF;">SendTaskSuccess</code>; Checker <code style="color:#79C0FF;">APPROVE</code> (<code style="color:#79C0FF;">checker_id &lt;&gt; maker_id</code>) returns <code style="color:#79C0FF;">HTTP 200 OK</code> and fires <code style="color:#79C0FF;">SendTaskSuccess</code>; <code style="color:#79C0FF;">RETURN_TO_MAKER</code> resets <code style="color:#79C0FF;">checker_id = NULL</code> and returns to <code style="color:#79C0FF;">PENDING_REVIEW</code>.</td>
    </tr>
    <tr>
      <td style="padding:8px 10px; border:1px solid #30363D;"><code style="color:#79C0FF;">POST</code></td>
      <td style="padding:8px 10px; border:1px solid #30363D;"><code style="color:#79C0FF;">/v1/internal/hitl/cases/{case_id}/cancel</code></td>
      <td style="padding:8px 10px; border:1px solid #30363D;"><strong style="color:#F0F6FC;">System Automation / Supervisor / BSA Officer Only (Investigator &amp; Auditor &rarr; <code>403</code>):</strong> Withdraws open task on superseding event (enforcing SAR isolation), sets <code style="color:#79C0FF;">CANCELLED</code>, and starts the &le;15m cryptographic task-token wipe timer (<code style="color:#79C0FF;">fn_wipe_terminal_hitl_tokens</code>).</td>
    </tr>
  </tbody>
</table>



<h2 id="s9" style="color:#3FB950;border-bottom:2px solid #3FB950;padding-bottom:6px;margin-top:28px;">🟩 9. Regulatory Compliance & Model Risk Governance Matrix</h2>

<h3 style="color:#3FB950; border-left:4px solid #3FB950; padding-left:10px; margin-top:12px; margin-bottom:10px; font-size:16px;">🟩 9.1 Federal Supervisory Control Mapping &amp; Examination Evidence</h3>


<div style="background-color:#0D1117; border:1px solid #30363D; border-left:4px solid #3FB950; border-radius:8px; padding:16px; margin-bottom:16px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <div style="color:#3FB950; font-size:12px; font-weight:700; letter-spacing:0.5px; margin-bottom:6px;">🟩 REGULATORY CONTROL MAPPING &amp; EXAMINATION-EVIDENCE FRAMEWORK — SUBJECT TO INSTITUTIONAL VALIDATION</div>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin:0;">
    Every architectural control in <strong style="color:#58A6FF;">Hermes AI OS</strong> is mapped to (and does not by itself establish compliance with) federal banking model-risk-management expectations (<strong style="color:#3FB950;">SR 11-7</strong>), <strong style="color:#3FB950;">SEC Rule 17a-4(f) / FINRA 4511</strong> electronic recordkeeping, <strong style="color:#3FB950;">FinCEN BSA/AML</strong> traceability, <strong style="color:#3FB950;">NIST AI RMF</strong>, and <strong style="color:#3FB950;">GLBA / PCI-DSS</strong> data protection—providing evidence that Model Risk validators and examiners can test during institutional validation. <em style="color:#8B949E;">(Note: This matrix is a technical control mapping, not legal advice; counsel and the institution&rsquo;s compliance function must validate final sign-off.)</em>
  </p>
</div>
<h4 style="color:#3FB950; margin-top:12px; margin-bottom:8px; font-size:14.5px;">📋 Table 9.1 &mdash; Regulatory Compliance &amp; SR 11-7 Control Mapping Matrix</h4>
<p style="color:#C9D1D9; font-size:13px; line-height:1.55; margin-top:4px; margin-bottom:10px;">
  Cross-references federal supervisory mandates (<strong style="color:#3FB950;">SR 11-7</strong>, <strong style="color:#3FB950;">SEC 17a-4(f)</strong>, <strong style="color:#3FB950;">BSA/AML</strong>, <strong style="color:#3FB950;">NIST AI RMF</strong>, and <strong style="color:#3FB950;">GLBA/PCI-DSS</strong>) against enforceable architectural controls across the 19-layer stack and their corresponding automated audit evidence artifacts:
</p>


| <span style="color:#3FB950;">Regulatory Framework</span> | Compliance Requirement | <span style="color:#58A6FF;">Hermes AI OS AWS Control</span> | <span style="color:#D29922;">Verification Evidence</span> |
| :--- | :--- | :--- | :--- |
| <span style="color:#3FB950;font-weight:700;">**Federal Reserve SR 11-7** (Model Risk Management)</span> | Ongoing model validation, conceptual soundness, and outcome monitoring | <span style="color:#58A6FF;font-weight:400;">Golden Dataset (<code style="color:#A371F7;background:#161B22;padding:1px 5px;border-radius:4px;">N = 1,500</code>), SageMaker Model Registry lineage + model cards, CloudWatch drift alarms</span> | <span style="color:#D29922;font-weight:400;">Automated Bedrock Eval reports stored per model version (inputs to independent validation, not a substitute for it)</span> |
| <span style="color:#3FB950;font-weight:700;">**SEC Rule 17a-4(f) & FINRA 4511**</span> | Non-rewriteable, non-erasable (WORM) retention of electronic records, or the audit-trail alternative permitted by the amended rule | <span style="color:#58A6FF;font-weight:400;"><strong style="color:#58A6FF;">Amazon S3 Object Lock (Compliance Mode)</strong> with configurable retention (7-year default) & SHA-256 payload hashes</span> | <span style="color:#D29922;font-weight:400;">S3 Object Lock compliance headers + KMS audit logs</span> |
| <span style="color:#3FB950;font-weight:700;">**FinCEN BSA / USA PATRIOT Act**</span> | Auditable SAR triage rationale and timely escalation of suspicious activity | <span style="color:#58A6FF;font-weight:400;">Asymmetric <code style="color:#F85149;background:#161B22;padding:1px 5px;border-radius:4px;">15x</code> loss logic (operating threshold <code style="color:#A371F7;background:#161B22;padding:1px 5px;border-radius:4px;">τ_op</code>, default <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">0.18</code>, see D-1) routing to <strong style="color:#58A6FF;">L16 HITL Gateway</strong> with cited regulatory chunks</span> | <span style="color:#D29922;font-weight:400;">End-to-end decision trace linking wire data to HITL review</span> |
| <span style="color:#3FB950;font-weight:700;">**GLBA Safeguards Rule & SOC 2 criteria (control alignment only; no attestation implied)**</span> | Encryption in transit/at rest, least-privilege IAM, and strict tenant isolation | <span style="color:#58A6FF;font-weight:400;">No-public-Internet VPC PrivateLink, <strong style="color:#58A6FF;">AWS KMS CMKs</strong>, custom reversible tokenizer + token vault (Guardrails sensitive-information filters are complementary), and <strong style="color:#58A6FF;">Aurora PostgreSQL RLS</strong></span> | <span style="color:#D29922;font-weight:400;">VPC Flow Logs, IAM Access Analyzer, and SQL RLS test suite</span> |
| <span style="color:#3FB950;font-weight:700;">**OFAC sanctions screening obligations**</span> | Sanctions hits must not be auto-cleared by a probabilistic model alone | <span style="color:#58A6FF;font-weight:400;">Sanctions-proximity feature forces escalation; deterministic list match in Tier 0 is rule-based only</span> | <span style="color:#D29922;font-weight:400;">Rule-set version + test cases in Golden Set</span> |
| <span style="color:#3FB950;font-weight:700;">**AI governance frameworks (NIST AI RMF, ISO/IEC 42001)**</span> | Govern, map, measure, and manage AI risk across the lifecycle | <span style="color:#58A6FF;font-weight:400;">§3.6 lifecycle, §4 eval harness, §12 risk register, §14 RACI</span> | <span style="color:#D29922;font-weight:400;">Model cards, risk register, change log</span> |


<div style="background-color:#0D1117; border:1px solid #30363D; border-left:4px solid #3FB950; border-radius:8px; padding:16px; margin-top:12px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
<h4 style="color:#3FB950; margin-top:12px; margin-bottom:6px; font-size:14.5px;">🟩 9.1.1 Regulatory Traceability Table</h4><p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:10px;">Implementing technical controls that support a regulatory requirement does not, by itself, establish regulatory compliance. This table is a <strong style="color:#3FB950;">regulatory control mapping and examination-evidence framework &mdash; subject to institutional validation</strong>. Validation status values: <em>Design-mapped</em> (control specified), <em>Implemented</em> (built and tested), <em>Independently validated</em> (second-line or third-party confirmed). No row is above &ldquo;Design-mapped&rdquo; today.</p>  <table style="width:100%; border-collapse:collapse; font-size:13px; color:#C9D1D9; line-height:1.5; margin-bottom:12px;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;"><th style="width:13%; text-align:left; padding:9px; color:#3FB950; font-weight:700;">Requirement</th><th style="width:15%; text-align:left; padding:9px; color:#3FB950; font-weight:700;">Control objective</th><th style="width:28%; text-align:left; padding:9px; color:#3FB950; font-weight:700;">Hermes implementation</th><th style="width:17%; text-align:left; padding:9px; color:#3FB950; font-weight:700;">Evidence</th><th style="width:13%; text-align:left; padding:9px; color:#3FB950; font-weight:700;">Owner</th><th style="width:14%; text-align:left; padding:9px; color:#3FB950; font-weight:700;">Validation status</th></tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;">SR 11-7 (model risk)</td><td style="padding:9px;">Conceptual soundness, independent validation, ongoing monitoring, governance</td><td style="padding:9px;">Model cards, Golden Set, drift monitors, change control; model cards and automated reports are inputs, not substitutes for independent validation</td><td style="padding:9px;">Eval reports, MRM validation report, monitoring dashboards</td><td style="padding:9px;">MRM Lead</td><td style="padding:9px;">Design-mapped</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;">SEC 17a-4(f) / FINRA 4511 (records)</td><td style="padding:9px;">Retention and integrity of required electronic records</td><td style="padding:9px;">S3 Object Lock WORM with hash chain; audit-trail alternative available; retention configurable by record category (&sect;6.5.2)</td><td style="padding:9px;">Object Lock configuration, receipts, retention schedule</td><td style="padding:9px;">Legal / Compliance</td><td style="padding:9px;">Design-mapped</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;">FinCEN BSA/AML</td><td style="padding:9px;">Timely, auditable escalation and SAR support</td><td style="padding:9px;">Risk bands with human review (L16); sanctions never auto-cleared on score alone</td><td style="padding:9px;">Case dispositions, reason codes, threshold approval record (D-1)</td><td style="padding:9px;">BSA Officer</td><td style="padding:9px;">Design-mapped</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;">SAR confidentiality</td><td style="padding:9px;">No disclosure of SAR existence or content beyond authorized personnel</td><td style="padding:9px;">Role-restricted SAR cases, separate access logging, callback content minimization (&sect;2.4.2, &sect;8.5)</td><td style="padding:9px;">Access-control test results, access logs</td><td style="padding:9px;">BSA Officer / CISO</td><td style="padding:9px;">Design-mapped</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;">GLBA Safeguards Rule</td><td style="padding:9px;">Safeguard customer information</td><td style="padding:9px;">Encryption, least-privilege IAM, tenant isolation, reversible tokenizer + token vault (Guardrails are complementary)</td><td style="padding:9px;">IAM analyzer, RLS test suite, key policies</td><td style="padding:9px;">CISO</td><td style="padding:9px;">Design-mapped</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;">PCI-DSS (if in scope)</td><td style="padding:9px;">Protect cardholder data</td><td style="padding:9px;">Applicability depends on the actual cardholder-data environment; Hermes is designed to avoid storing PAN</td><td style="padding:9px;">Scoping assessment</td><td style="padding:9px;">CISO / QSA</td><td style="padding:9px;">Not assessed</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;">SOC 2 Type II</td><td style="padding:9px;">Independent attestation over a defined period</td><td style="padding:9px;">Controls aligned to Trust Services Criteria; <strong>AWS configuration alone does not establish SOC 2 Type II</strong></td><td style="padding:9px;">Auditor report (future)</td><td style="padding:9px;">CISO</td><td style="padding:9px;">Not attested</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;">NIST AI RMF / ISO/IEC 42001</td><td style="padding:9px;">Govern, map, measure, manage AI risk</td><td style="padding:9px;">&sect;3.6 lifecycle, &sect;4 eval harness, &sect;12 risk register, &sect;14 RACI</td><td style="padding:9px;">Model cards, risk register, change log</td><td style="padding:9px;">Product Owner</td><td style="padding:9px;">Design-mapped</td></tr>
    </tbody>
  </table>
</div>


---

<div style="background-color:#161B22; border:1px solid #30363D; border-left:4px solid #3FB950; border-radius:6px; padding:12px 16px; margin-top:12px; margin-bottom:16px; color:#C9D1D9; font-size:13px; line-height:1.6; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
 <strong style="color:#3FB950;">Privacy-by-Design Reconciliation &mdash; GDPR Art. 17 / CCPA Erasure vs. SEC 17a-4(f) WORM Retention (&sect;6.5):</strong> Banking privacy counsel frequently flags tension between right-to-erasure mandates (<strong style="color:#58A6FF;">GDPR Art. 17 / CCPA</strong>) and immutable supervisory recordkeeping (<strong style="color:#3FB950;">SEC Rule 17a-4(f) / FinCEN BSA</strong>). <strong style="color:#58A6FF;">Hermes AI OS</strong> addresses this design tension as follows: S3 Object Lock WORM buckets store <em>exclusively</em> stateless keyed-HMAC placeholders (<code style="color:#58A6FF; background:#0D1117; padding:1px 5px; border-radius:4px;">[PERSON_7f3a9c]</code>, <code style="color:#58A6FF; background:#0D1117; padding:1px 5px; border-radius:4px;">[ACCT_4b91e2]</code>) alongside unmasked corporate/watchlist names, while reversible natural-person ciphertext resides solely in the short-lived <code style="color:#58A6FF;">pii_token_vault</code> (&sect;6.5 Row 6, purged at 24h&ndash;30d). Upon a verified statutory erasure request (outside active BSA/SAR legal holds and retention obligations), the subject&rsquo;s vault row is purged and the <strong style="color:#58A6FF;">subject-level data key</strong> is deleted (&sect;6.5.1), so that subject&rsquo;s encrypted data becomes unrecoverable without altering any WORM object. Tenant-wide CMK deletion would affect all of the tenant&rsquo;s data and is reserved for tenant off-boarding.
</div>


<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-top:14px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#F85149; border-left:4px solid #F85149; padding-left:10px; margin-top:0; margin-bottom:10px; font-size:16px;">🟥 9.2 Independent Red-Team &amp; Second-Line MRM Effective Challenge Protocol</h3>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:12px;">
    To satisfy the <strong style="color:#3FB950;">Federal Reserve SR 11-7</strong> mandate for independent <em>Effective Challenge</em>, <strong style="color:#58A6FF;">Hermes AI OS</strong> requires an independent pre-production and quarterly audit across three distinct challenge tracks—executed by teams organizationally separate from the builders (<em>InfoSec Red Team, Second-Line MRM Validators, and Cloud FinOps Audit</em>):
  </p>
  <h4 style="color:#F85149; margin-top:0; margin-bottom:6px; font-size:14.5px;">📋 Table 9.2 &mdash; Three-Pillar Independent Red-Team &amp; MRM Challenge Matrix</h4>
  <p style="color:#C9D1D9; font-size:13px; line-height:1.55; margin-top:0; margin-bottom:10px;">
    Defines the independent challenge scope, adversarial stress tests executed, hard pass/fail sign-off criteria, and reviewing authority across technical architecture, unit economics, and SR 11-7 compliance posture:
  </p>
  <table style="width:100%; border-collapse:collapse; font-size:13px; color:#C9D1D9; line-height:1.5; margin-bottom:12px;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;">
        <th style="width:20%; text-align:left; padding:9px; color:#F85149; font-weight:700;">Challenge Track</th>
        <th style="width:36%; text-align:left; padding:9px; color:#E6EDF3; font-weight:700;">Adversarial &amp; Stress Test Probes</th>
        <th style="width:28%; text-align:left; padding:9px; color:#3FB950; font-weight:700;">Hard Sign-Off Criterion</th>
        <th style="width:16%; text-align:left; padding:9px; color:#58A6FF; font-weight:700;">Independent Owner</th>
      </tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:9px; color:#F85149; font-weight:400;">1. Technical &amp; Adversarial Red-Team</td>
        <td style="padding:9px;">Multi-turn jailbreaks, indirect KYC PDF prompt injections, cross-tenant RLS/Valkey fuzzing, and KMS token re-hydration boundary probes.</td>
        <td style="padding:9px;"><code style="color:#3FB950;">0.00%</code> tenant/PII leakage; <code style="color:#3FB950;">&gt;= 99.5%</code> adversarial attack block rate; 100% OPA 3-turn enforcement.</td>
        <td style="padding:9px;">Enterprise InfoSec Red Team</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="padding:9px; color:#D29922; font-weight:400;">2. Unit-Economics Stress Challenge</td>
        <td style="padding:9px;">Adversarial traffic-shift stress test (e.g., Tier-2 reasoning surging from 20% to 45% or volume dropping to 150K req/mo) + HITL surge staffing load.</td>
        <td style="padding:9px;">Automated <strong style="color:#58A6FF;">AWS Budgets</strong> &amp; <strong style="color:#58A6FF;">AppConfig</strong> throttling contains cost overrun within <code style="color:#D29922;">&lt; 15%</code> variance ceiling.</td>
        <td style="padding:9px;">Cloud FinOps &amp; CFO Office</td>
      </tr>
      <tr style="vertical-align:top;">
        <td style="padding:9px; color:#3FB950; font-weight:400;">3. SR 11-7 Compliance &amp; Conceptual Soundness</td>
        <td style="padding:9px;">Independent audit of <code style="color:#D29922;">P = 0.18</code> false-negative rate, <code style="color:#3FB950;">ECE &lt; 0.03</code> calibration, 9-field Model Cards (&sect;3.6.1), and S3 WORM replay reproducibility.</td>
        <td style="padding:9px;">Formal written MRM Validation Opinion with zero open Critical/High findings prior to GA cutover.</td>
        <td style="padding:9px;">Second-Line MRM Validation</td>
      </tr>
    </tbody>
  </table>
  <div style="background-color:#161B22; border-left:4px solid #3FB950; padding:10px 14px; font-size:12.5px; color:#C9D1D9; line-height:1.55;">
    <strong style="color:#3FB950;">Separation of Duties Invariant:</strong> First-line AI builders and Model PMs cannot self-approve <b><strong style="color:#3FB950">SR 11-7</strong></b> validation gates; second-line MRM retains independent veto authority via the <strong style="color:#F85149;">Emergency Governance Switch (&sect;7.4)</strong>.
  </div>
</div>



<div style="background-color:#161B22; border:1px solid #30363D; border-left:4px solid #3FB950; border-radius:6px; padding:12px 16px; margin-top:12px; margin-bottom:18px; color:#C9D1D9; font-size:13px; line-height:1.6;">
  <strong style="color:#3FB950;">Audit Verification &amp; Evidence Attestation Protocol:</strong> Each control row above generates an automated monthly compliance evidence bundle exported to <strong style="color:#58A6FF;">AWS Audit Manager</strong>—comprising KMS key rotation logs, CI faithfulness gate attestations, RLS isolation test transcripts, and S3 Object Lock retention verification hashes—owned jointly by the <strong>Model Risk Lead</strong> and <strong>Chief Compliance Officer</strong>.
</div>

<h2 id="s10" style="color:#58A6FF;border-bottom:2px solid #58A6FF;padding-bottom:6px;margin-top:28px;">🟦 10. Phased Execution Roadmap & Portfolio Delivery Plan</h2>

<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-bottom:14px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:10px;">
    Executing an enterprise AI governance platform requires disciplined, gate-driven delivery across infrastructure hardening, predictive routing, human-in-the-loop operations, and multi-region resilience. This section governs both the <strong style="color:#58A6FF;">16-week engineering build sequence (&sect;10.1)</strong> and the <strong style="color:#D29922;">phased enterprise Go-to-Market adoption ramp (&sect;10.2)</strong>.
  </p> <BR>

  <div style="background-color:#161B22; border-left:4px solid #58A6FF; border-radius:6px; padding:10px 14px; margin:10px 0 14px 0; color:#C9D1D9; font-size:13px; line-height:1.55;">
  <strong style="color:#58A6FF;">Timeline Reconciliation (&sect;4 8-Week MVP vs. &sect;10 16-Week Enterprise Roadmap):</strong> The <strong>8-week MVP build window</strong> defined in &sect;4 corresponds to <strong>Phases 1&ndash;2 plus Stage 1 Dark Shadow entry (Weeks 1&ndash;8)</strong> below, whereas <strong>Weeks 9&ndash;16</strong> govern controlled Stage 2 Analyst Co-Pilot ramp (<em>Hermes-Scribe</em>, Release 1.5) and contingent Phase 4 readiness (<em>Hermes-Guard</em>, uncommitted Release 2.0).
</div>


  <div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-bottom:16px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#58A6FF; border-left:4px solid #58A6FF; padding-left:10px; margin-top:0; margin-bottom:12px; font-size:16px;">🟦 10.1 Enterprise Production Delivery Roadmap (16-Week Phased Rollout)</h3>

  <p style="color:#C9D1D9; font-size:13.5px; line-height:1.6; margin-bottom:12px;"><strong style="color:#58A6FF;">Unified 16-Week Roadmap &amp; Committed Baseline Scope (&sect;1.4.1 &amp; Table 10.1-B):</strong> <br><strong style="color:#3FB950;">Release 1.0 (Weeks 1&ndash;6)</strong> delivers the 19-Layer Governance Kernel + Profile C (<code>Hermes-Sim</code>);<br> <strong style="color:#3FB950;">Release 1.5 (Weeks 7&ndash;12)</strong> delivers Profile B (<code>Hermes-Scribe</code>) + Thin VPC HITL Portal + Stage 1 Dark Shadow (<code>N &ge; 299</code> positives).<br> Together, <strong>Phases 1&ndash;3 (Weeks 1&ndash;12)</strong> form the <strong style="color:#3FB950;">committed first-release baseline</strong>.<br> <strong style="color:#D29922;">Phase 4 / Release 2.0 (Weeks 13&ndash;16)</strong>—encompassing Profile A (<code>Hermes-Guard</code> real-time payment screening), enterprise Case-Manager Adapter, and Multi-Region DR—is <strong style="color:#D29922;">uncommitted / gated</strong> on formal sign-off of Open Decisions <code>D-1</code>, <code>D-4</code>, <code>D-9</code>, and MRM/CISO exit gates (matching &ldquo;Later&rdquo; in Table 10.1-B).</p>

  
  <ul style="color:#C9D1D9; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:0; padding-left:20px;">
    <li style="margin-bottom:6px;"><strong style="color:#58A6FF;">Phase 1 &mdash; No-Public-Internet Foundation &amp; Storage Invariant (Weeks 1&ndash;3):</strong> Provision the zero-IGW AWS VPC with PrivateLink endpoints, deploy partitioned <strong style="color:#58A6FF;">Aurora PostgreSQL (<code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">pgvector</code> + RLS)</strong>, stand up the <strong style="color:#58A6FF;">KMS PII Token Vault (L3)</strong>, and configure the retention-configurable (7-year default) <strong style="color:#58A6FF;">S3 Object Lock</strong> audit ledger (L19).</li>
    <li style="margin-bottom:6px;"><strong style="color:#58A6FF;">Phase 2 &mdash; Deterministic STP, Caching &amp; In-Process ONNX Router (Weeks 4&ndash;6):</strong> Build <strong style="color:#58A6FF;">ElastiCache Valkey</strong> tenant-prefixed semantic caching (L5), <strong style="color:#58A6FF;">Express Step Functions</strong> deterministic STP bypass rules (L7), and the <strong style="color:#58A6FF;">In-Process ONNX Complexity Router (L6)</strong> on ECS Fargate (governed by SageMaker Model Registry) calibrated to the <strong style="color:#3FB950;">Three-Band Risk Policy (&sect;3.3.2: P &lt; 0.0625 STP / P &ge; 0.18 HITL)</strong>.</li>
    <li style="margin-bottom:6px;"><strong style="color:#D29922;">Phase 3 &mdash; Bounded Agentic Orchestration &amp; HITL (Weeks 7&ndash;12):</strong> L9/L10/L18 build completion aligned to Weeks 5–6, Week 8 MRM Validation Gate): Deploy <strong style="color:#58A6FF;">LangGraph</strong> on <strong style="color:#58A6FF;">ECS Fargate (L9)</strong> governed by <strong style="color:#F85149;">OPA 3-turn trajectory caps (L10)</strong>, wire <strong style="color:#58A6FF;">Bedrock Guardrails</strong> inline NLI grounding (L18), and integrate <strong style="color:#D29922;">L16 HITL Gateway</strong> analyst triage queues with UI token re-hydration.</li>
    <li><strong style="color:#3FB950;">Phase 4 — Release 2 Expansion: Hermes-Guard Pilot &amp; Multi-Region DR Readiness (Weeks 13–16, Gated on D-1 &amp; D-4):</strong> Execute <strong style="color:#3FB950;">Profile C (Hermes-Sim)</strong> live traffic replay, run multi-AZ failover and circuit-breaker drills (<strong style="color:#58A6FF;">&sect;7.2</strong>), finalize MRM validation packets, and certify multi-tenant production launch. [UNCOMMITTED / OUT-OF-SCOPE FOR v1.0.7 BASELINE — Deferred Release 2.0 Backlog]</li>
  </ul>
</div>


<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-bottom:20px; font-weight:400; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h4 style="color:#58A6FF; margin-top:0; margin-bottom:6px; font-size:14.5px;">📋 Table 10.1-A &mdash; 16-Week Phased Engineering Delivery &amp; Exit-Gate Schedule</h4>
 
  <p style="color:#C9D1D9; font-size:14px; line-height:1.65; margin-bottom:14px;">The engineering delivery roadmap spans <strong style="color:#F0F6FC;">16 weeks</strong> across four sequential delivery gates (<strong style="color:#58A6FF;">Weeks 1&ndash;3, 4&ndash;6, 7&ndash;12, and 13&ndash;16</strong>). <br> <strong style="color:#3FB950;">Phases 1&ndash;3 (Release 1.0 + Release 1.5, Weeks 1&ndash;12)</strong>—delivering the 19-Layer Governance Kernel,<br> Profile C (<code>Hermes-Sim</code>), <br>Profile B (<code>Hermes-Scribe</code> async SAR/KYC synthesis), and the Layer 16 HITL Gateway thin portal—constitute the <strong style="color:#3FB950;">committed first-release baseline</strong>.<br> <strong style="color:#D29922;">Phase 4 (Release 2.0, Weeks 13&ndash;16)</strong>—encompassing Profile A (<code>Hermes-Guard</code> real-time payment screening), enterprise Case-Manager Adapter integration, and Multi-Region DR—is <strong style="color:#D29922;">uncommitted / gated</strong> on formal closure of Open Decisions <code>D-1</code>, <code>D-4</code>, <code>D-9</code>, and MRM/CISO sign-off (matching the &ldquo;Later&rdquo; column in Table 10.1-B).</p>
  <table style="width:100%; border-collapse:collapse; font-size:13px; color:#C9D1D9; line-height:1.5;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;">
        <th style="width:18%; text-align:left; padding:9px; color:#58A6FF; font-weight:700;">Release Phase</th>
        <th style="width:12%; text-align:center; padding:9px; color:#E6EDF3; font-weight:700;">Timeline</th>
        <th style="width:44%; text-align:left; padding:9px; color:#E6EDF3; font-weight:700;">Scope &amp; Engineering Milestones</th>
        <th style="width:26%; text-align:left; padding:9px; color:#3FB950; font-weight:700;">Exit Criteria / Gate</th>
      </tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:9px; color:#58A6FF; font-weight:700;">Phase 1: Core Governance MVP</td>
        <td style="text-align:center; padding:9px; color:#E6EDF3; font-weight:700;">Weeks 1&ndash;3</td>
        <td style="padding:9px;">VPC PrivateLink, Aurora FORCE RLS, KMS PII Vault, S3 Object Lock WORM </td>
        <td style="padding:9px; color:#3FB950;"><code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">0.00%</code> cross-tenant leakage in automated SQL &amp; PII redaction tests.</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="padding:9px; color:#A371F7; font-weight:700;">Phase 2: Predictive Router &amp; Evals</td>
        <td style="text-align:center; padding:9px; color:#E6EDF3; font-weight:700;">Weeks 4&ndash;6 <br> (Release 1.0 Complete)</td>
         <td style="padding:9px;">In-Process ONNX Router, Hybrid RAG, N = 50 Golden Eval & Profile C Hermes-Sim in isolated non-prod sandbox. L8/L15 build complete (Weeks 4–5); L9/L10/L18 build complete (Weeks 5–6).
        </td>
        <td style="padding:9px; color:#3FB950;"><code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">&gt;= 45%</code> blended token-cost savings and <code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">&gt;= 0.90</code> faithfulness verified.</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:9px; color:#D29922; font-weight:700;">Phase 3: HITL &amp; Shadow Rollout</td>
        <td style="text-align:center; padding:9px; color:#E6EDF3; font-weight:700;">Weeks 7&ndash;12<br> (Release 1.5 Complete)</td>
        <td style="padding:9px;">Profile B Hermes-Scribe SAR/investigation copilot, Layer 16 HITL Gateway SQS FIFO + Step Functions Standard, Thin VPC HITL Portal, and Stage 1 Dark Shadow telemetry N >= 299 positives</td>
        <td style="padding:9px; color:#3FB950;"><code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">PR-AUC &gt;= 0.925</code> and <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">&lt; 2.5s</code> P95 latency under load test.</td>
      </tr>
           <tr style="background-color:#161B2244; vertical-align:top;">
        <td style="padding:9px; color:#D29922; font-weight:700;">Phase 4: Release 2 Expansion &mdash; Hermes-Guard &amp; Multi-Region DR<br><span style="color:#F85149; font-size:11px;">[UNCOMMITTED / CONTINGENT PLANNING &bull; &ldquo;Later&rdquo; Overlay]</span></td>
        <td style="text-align:center; padding:9px; color:#D29922; font-weight:700;">Weeks 13&ndash;16<br><span style="font-size:11px; color:#8B949E;">(Contingent Release 2.0)</span></td>
        <td style="padding:9px;"><strong>Uncommitted / Gated on D-1, D-4, D-9 &amp; MRM/CISO Sign-Off:</strong> Profile A (<em>Hermes-Guard</em>) 450 ms screening pilot, Case-Manager Adapter, and multi-Region DR readiness.</td>
        <td style="padding:9px; color:#D29922;">Out-of-scope for v1.0.7 Release 1.0/1.5 baseline; requires formal Phase 3 exit &amp; SR 11-7 MRM/CISO approval.</td>
      </tr>
     </tbody>
  </table>
  </div>

  <div style="background-color:#161B22;  border-left:4px solid #58A6FF; padding:10px 14px; margin:10px 0 14px 0; border-radius:6px; font-size:13px; font-weight:400; color:#C9D1D9; line-height:1.55;">
  <strong style="color:#58A6FF;">Product Operations &amp; Traceability Tooling (Committed Baseline vs. Optional AI Overlay):</strong> Program discovery, hypothesis tracking (<code style="color:#58A6FF;">PO-1..PO-5</code>), and sprint execution are managed on the committed baseline stack of <strong style="color:#E6EDF3;">Jira Product Discovery + Jira + GitHub</strong>. Where an enterprise Atlassian Cloud Standard/Premium license is already provisioned, <strong style="color:#A371F7;">Atlassian Rovo</strong> may be enabled as an <em>optional, non-committed Product Operations overlay</em> for cross-artifact search and automated gate-readiness checks across Confluence Decision Logs (<code style="color:#D29922;">D-1..D-9</code>) and GitHub PRs. <em>Strict Governance Boundary:</em> All PM tooling operates exclusively on non-PII program metadata outside the AWS runtime VPC.
</div>

<div style="background-color:#161B22; border-left:4px solid #3FB950; padding:10px 14px; margin:10px 0 14px 0; border-radius:6px; font-size:13px; font-weight:400;  color:#C9D1D9; line-height:1.55;">
  <strong style="color:#3FB950;">Forward Deployed AI Engineering (FDE) &amp; Customer Integration Track:</strong> Alongside Product Management (<code style="color:#58A6FF;">PO-1..PO-5</code>) and SR 11-7 MRM governance, embedded <strong style="color:#E6EDF3;">Forward Deployed AI Engineers (FDEs)</strong> own last-mile enterprise deployment inside the tenant AWS VPC: (1) <strong style="color:#58A6FF;">Phase 1&ndash;2 (Weeks 1&ndash;6):</strong> VPC/PrivateLink environment hardening, schema mapping against bank source systems, and curating the tenant-specific <code style="color:#58A6FF;">N = 1,500</code> Golden Evaluation suite; (2) <strong style="color:#58A6FF;">Phase 3 (Weeks 7&ndash;12):</strong> operating Stage 1 Dark Shadow traffic replay (<code style="color:#3FB950;">N &ge; 299</code> positives), co-tuning Three-Band ONNX risk thresholds with MRM, and integrating Layer 16 HITL with <strong style="color:#E6EDF3;">NICE Actimize / Oracle FCCM / ServiceNow</strong>; and (3) <strong style="color:#58A6FF;">Continuous Feedback Loop:</strong> converting L16 analyst overrides into quarterly Golden Set expansions and prompt/router updates without altering core platform invariants.
</div>


<div style="background-color:#161B22; border-left:4px solid #3FB950; padding:10px 14px; margin:10px 0; border-radius:4px; font-size:13px; color:#C9D1D9; line-height:1.55;">
  <strong style="color:#3FB950;">10.1-B Execution Priority Overlay (Reconciled to Unified 16-Week Plan, &sect;1.4.1):</strong><br>
  &bull; <strong>Mandatory Baseline Build — Release 1.0 &amp; 1.5 (Weeks 1–12 | Overlay Phases 1–6):</strong> Single-Region Governance Kernel, <strong>Profile C (Hermes-Sim)</strong>, <strong>Profile B (Hermes-Scribe)</strong>, <strong>Layer 16 HITL Gateway</strong>, <strong>Thin VPC Investigator Portal</strong>, and Stage 1 Dark Shadow calibration (<code>N &ge; 299</code> independent positives).<br>
  &bull; <strong>Gated Expansion — Release 2.0 (Weeks 13–16 | Overlay Phases 7–9):</strong> <strong>Profile A (Hermes-Guard)</strong> real-time payment screening, enterprise <strong>Case-Manager Adapter</strong>, and Multi-Region DR failover—strictly gated on MRM/BSA-AML approval of <code>D-1</code> and CISO/DPO approval of <code>D-4</code> &amp; <code>D-9</code>.
</div>





<div style="background-color:#0D1117; border:1px solid #30363D; border-left:4px solid #58A6FF; border-radius:8px; padding:16px; margin-top:12px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
<h4 style="color:#58A6FF; margin-top:12px; margin-bottom:6px; font-size:14.5px;">📋 Table 10.1-B &mdash; Baseline Execution Priority Overlay (v1.0.7)</h4><p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:10px;">The 16-week schedule above is retained. This overlay sets the priority order for baselining; items marked <em>Later</em> are not required for the first baseline. Hermes-Scribe (document-grounded RAG) is delivered before real-time Hermes-Guard payment screening.</p>  <table style="width:100%; border-collapse:collapse; font-size:13px; color:#C9D1D9; line-height:1.5; margin-bottom:12px;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;"><th style="width:10%; text-align:left; padding:9px; color:#58A6FF; font-weight:700;">Phase</th><th style="width:70%; text-align:left; padding:9px; color:#58A6FF; font-weight:700;">Deliverable</th><th style="width:20%; text-align:left; padding:9px; color:#58A6FF; font-weight:700;">Priority</th></tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;">1</td><td style="padding:9px;">Single-tenant AWS foundation, synthetic data, security baseline</td><td style="padding:9px;"><strong style="color:#3FB950;">Mandatory</strong></td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;">2</td><td style="padding:9px;">Hermes-Scribe RAG workflow with citation-backed outputs</td><td style="padding:9px;"><strong style="color:#3FB950;">Mandatory</strong></td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;">3</td><td style="padding:9px;">Evaluation harness and Golden Dataset (including high-risk positive cohorts, &sect;3.8.3)</td><td style="padding:9px;"><strong style="color:#3FB950;">Mandatory</strong></td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;">4</td><td style="padding:9px;">Predictive routing (L6a) and measured model economics (&sect;3.8.1)</td><td style="padding:9px;"><strong style="color:#3FB950;">Mandatory</strong></td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;">5</td><td style="padding:9px;">Custom HITL workbench: L16 gateway, investigator portal, analyst approval (&sect;2.4.2)</td><td style="padding:9px;"><strong style="color:#3FB950;">Mandatory</strong></td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;">6</td><td style="padding:9px;">Audit ledger and model lifecycle dashboard</td><td style="padding:9px;"><strong style="color:#3FB950;">Mandatory</strong></td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;">7</td><td style="padding:9px;">Hermes-Guard real-time payment screening</td><td style="padding:9px;"><strong style="color:#D29922;">Later</strong></td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;">8</td><td style="padding:9px;">Multi-tenant enterprise deployment and cross-Region DR</td><td style="padding:9px;"><strong style="color:#D29922;">Later</strong></td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;">9</td><td style="padding:9px;">Commercial packaging and enterprise integrations</td><td style="padding:9px;"><strong style="color:#D29922;">Later</strong></td></tr>
    </tbody>
  </table>
</div>



**<span style="color:#58A6FF;font-weight:700;">Chart 10-A — 16-Week Phased Roadmap (illustrative dates)</span>**

<div style="background-color:#161B22; border:1px solid #30363D; border-left:4px solid #58A6FF; border-radius:6px; padding:12px 16px; margin-top:14px; margin-bottom:12px; color:#C9D1D9; font-weight:400; font-size:13px; line-height:1.6;">
  <strong style="color:#58A6FF;">Chart 10-A Overview (Gantt Dependency &amp; Gate Flow):</strong> Visualizes the sequential four-phase critical path across Weeks 1&ndash;16, highlighting the five mandatory hard release gates (<code style="color:#3FB950; background:#0D1117; padding:1px 5px; border-radius:4px;">0.00% RLS leakage</code>, <code style="color:#3FB950; background:#0D1117; padding:1px 5px; border-radius:4px;">&gt;= 0.90 faithfulness</code>, <code style="color:#3FB950; background:#0D1117; padding:1px 5px; border-radius:4px;">Week 8 MRM Validation Gate</code>, <code style="color:#3FB950; background:#0D1117; padding:1px 5px; border-radius:4px;">PR-AUC &gt;= 0.925</code>, and <strong style="color:#3FB950;">SR 11-7 MRM Sign-Off</strong>) required before production cutover.
</div>



```mermaid
gantt
    title Hermes AI OS AWS Enterprise - 16-Week Unified Roadmap (v1.0.7)
    dateFormat YYYY-MM-DD
    axisFormat Wk %W
    tickInterval 1week

    section Phase 1 Core Governance
    VPC, Aurora RLS, Guardrails, WORM bucket       :p1, 2027-01-04, 21d
    Gate - 0.00% leakage tests                     :milestone, m1, after p1, 0d

    section Phase 2 Router & Sim (Release 1.0)
    ONNX router, N=50 Eval & Hermes-Sim (Sandbox)  :p2, after m1, 21d
    Gate - 45% savings and 0.90 faithfulness       :milestone, m2, after p2, 0d

    section Phase 3 Scribe & HITL (Release 1.5)
    Hermes-Scribe, L16 HITL Portal & Shadow (N>=299) :p3, after m2, 42d
    Gate - Week 8 MRM Validation Gate              :milestone, m_mrm8, 2027-02-24, 0d
    Gate - PR-AUC 0.925 and P95 under 2.5s         :milestone, m3, after p3, 0d

    section Phase 4 Release 2 & DR (Gated)
    Hermes-Guard Pilot, Adapter & Multi-Region DR  :p4, after m3, 28d
    Gate - SR 11-7 MRM & CISO sign-off             :milestone, m4, after p4, 0d

```

<div style="background-color:#161B22; border-left:4px solid #58A6FF; padding:12px 16px; margin:14px 0; border-radius:4px; font-size:13px; color:#C9D1D9; line-height:1.6;">
  <strong style="color:#58A6FF;">Normative Amendment CR-5 (§10.1 &amp; §10.2 Critical-Path Build &amp; Validation Alignment):</strong>
  Pulls <strong style="color:#F0F6FC;">L8 (Asynchronous Durable Workflow / Step Functions)</strong> &amp; <strong style="color:#F0F6FC;">L15 (Sandboxed Tool Execution)</strong> completion into <strong style="color:#F0F6FC;">Weeks 4–5</strong>, and <strong style="color:#F0F6FC;">L9 (Bounded LangGraph Orchestrator)</strong>, <strong style="color:#F0F6FC;">L10 (OPA 3-Turn Trajectory Governor)</strong>, and <strong style="color:#F0F6FC;">L18 (Tiered Grounding &amp; Faithfulness Gate)</strong> core build completion into <strong style="color:#F0F6FC;">Weeks 5–6</strong>. Aligns <code style="color:#79C0FF;">Table 10.1-A</code> (component build completion), <code style="color:#79C0FF;">Table 10.1-B</code> (9-phase baseline priority overlay &amp; phase exit deliverables), and <code style="color:#79C0FF;">Chart 10-A</code> (adding the <strong style="color:#F0F6FC;">Week 8 MRM Validation Gate</strong>) with <code style="color:#79C0FF;">Table 10.2-A</code> (Week 6 sandbox smoke test, Weeks 7–8 Dark Shadow mirroring, Week 8 MRM validation).
</div>


<div style="background-color:#161B22; border:1px solid #30363D; border-left:4px solid #58A6FF; border-radius:6px; padding:12px 16px; margin-top:10px; margin-bottom:18px; color:#C9D1D9; font-size:13px; line-height:1.6;">
  <strong style="color:#58A6FF;">Executive Inference (Chart 10-A — Gate-Driven Critical Path):</strong> Sequencing no-public-Internet VPC isolation, <strong style="color:#58A6FF;">Aurora RLS</strong> tenant boundaries, and <strong style="color:#58A6FF;">S3 WORM</strong> logging in Phase 1 before enabling predictive routing (Phase 2) and agentic <strong style="color:#D29922;">L16 HITL Gateway</strong> workflows (Phase 3) eliminates late-stage compliance rework—ensuring MRM validators review live quantitative telemetry (<code style="color:#3FB950; background:#0D1117; padding:1px 5px; border-radius:4px;">&gt;= 0.90 faithfulness</code>, <code style="color:#3FB950; background:#0D1117; padding:1px 5px; border-radius:4px;">PR-AUC &gt;= 0.925</code>) ahead of Release 1.5 pilot completion (Week 12) and gated Release 2.0 Hermes-Guard / Multi-Region DR cutover (Week 16).
</div>

<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#D29922; border-left:4px solid #D29922; padding-left:10px; margin-top:0; margin-bottom:12px; font-size:16px;">🚀 10.2 Enterprise Go-to-Market (GTM) &amp; 3-Stage Trust Adoption Ramp</h3>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:12px;">
    In regulated banking environments, internal business lines and <strong style="color:#58A6FF;">Model Risk Management (MRM)</strong> reject &ldquo;big-bang&rdquo; autonomous launches. <strong style="color:#58A6FF;">Hermes AI OS</strong> executes a progressive, evidence-gated GTM rollout:
  </p><BR>

  
<p style="color:#E3B341; font-weight:400; font-size:13.5px; margin-top:16px; margin-bottom:6px;">🗂️ Table 10.2-A — Enterprise Go-to-Market (GTM) &amp; 3-Stage Trust Adoption Gates</p>
<p style="color:#C9D1D9; font-size:13px; margin-bottom:10px;">Governs internal banking adoption across three progressive trust stages—aligning <strong style="color:#3FB950;">Weeks 1–12 committed first-release milestones</strong> (<code style="background:#21262D; color:#79C0FF; padding:2px 5px; border-radius:4px;">Profile C</code> &rarr; <code style="background:#21262D; color:#79C0FF; padding:2px 5px; border-radius:4px;">Profile B</code>) before gating <strong style="color:#D29922;">Weeks 13–16 Release 2.0</strong> (<code style="background:#21262D; color:#79C0FF; padding:2px 5px; border-radius:4px;">Profile A</code> STP) on formal MRM/CISO sign-off:</p>

<table style="width:100%; border-collapse:collapse; font-weight:400;  font-size:12.5px; color:#C9D1D9; margin-bottom:16px;">
  <thead>
    <tr style="border-bottom:2px solid #30363D; background-color:#161B22;">
      <th style="text-align:left; padding:10px; color:#E3B341; width:26%;">GTM Rollout Stage</th>
      <th style="text-align:left; padding:10px; color:#E6EDF3; width:40%;">Operational Mode &amp; User Experience</th>
      <th style="text-align:left; padding:10px; color:#3FB950; width:34%;">Exit Gate to Next Stage</th>
    </tr>
  </thead>
  <tbody>
      <tr style="border-bottom:1px solid #21262D;">
      <td style="padding:10px; font-weight:700; color:#3FB950; vertical-align:top;">Stage 1: Silent Shadow<br><span style="font-weight:400;">(Weeks 6&ndash;8 &bull; Release 1.0 &rarr; Phase 3 Entry)</span></td>
      <td style="padding:10px; vertical-align:top;">Execute isolated sandbox smoke evaluation (<code style="background:#21262D; color:#79C0FF; padding:2px 5px; border-radius:4px;">N = 50</code>) in Week 6, followed by <strong style="color:#79C0FF;">Profile C (Hermes-Sim)</strong> Stage 1 Dark Shadow traffic mirroring (<code style="background:#21262D; color:#79C0FF; padding:2px 5px; border-radius:4px;">N &ge; 299</code> statistically powered positives) across Weeks 7&ndash;8; zero impact on live wire clearances.</td>
      <td style="padding:10px; vertical-align:top;">Formal <strong style="color:#E6EDF3;">SR 11-7 MRM</strong> validation sign-off at end of Week 8 on shadow precision/recall, zero PII leaks, and Monte Carlo co-optimization of Three-Band thresholds (&sect;3.3.2: Tier-2 &le; 20%, HITL &le; 22%).</td>
    </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244;">
      <td style="padding:10px; font-weight:700; color:#A371F7; vertical-align:top;">Stage 2: Analyst Co-Pilot<br><span style="font-weight:400;">(Weeks 9&ndash;12 &bull; Release 1.5)</span></td>
      <td style="padding:10px; vertical-align:top;">Enable <strong style="color:#79C0FF;">Profile B (Hermes-Scribe)</strong> for 15 pilot BSA/AML investigators inside <strong style="color:#79C0FF;">Thin VPC HITL Portal (L16)</strong>; 100% of decisions remain human-approved.</td>
      <td style="padding:10px; vertical-align:top;"><strong style="color:#3FB950;">&ge; 35%</strong> triage time savings &amp; analyst override rate <strong style="color:#3FB950;">&lt; 8%</strong> over 2,000+ cases; satisfies committed v1.0.7 baseline exit criteria.</td>
    </tr>
    <tr>
      <td style="padding:10px; font-weight:700; color:#D29922; vertical-align:top;">Stage 3: Bounded STP<br><span style="font-weight:400;">(Weeks 13–16 &bull; Release 2.0)</span><br><span style="color:#F85149; font-size:11px;">[UNCOMMITTED / GATED]</span></td>
      <td style="padding:10px; vertical-align:top;">Activate <strong style="color:#79C0FF;">Profile A (Hermes-Guard)</strong> auto-clearance under the Three-Band Risk Policy (&sect;3.3.2: <code style="background:#21262D; color:#79C0FF; padding:2px 5px; border-radius:4px;">P &lt; 0.0625</code> STP; <code style="background:#21262D; color:#79C0FF; padding:2px 5px; border-radius:4px;">0.0625–0.18</code> verified) while escalating Band 3 (<code style="background:#21262D; color:#79C0FF; padding:2px 5px; border-radius:4px;">P &ge; 0.18</code>) to <strong style="color:#79C0FF;">L16 HITL Gateway</strong>.</td>
      <td style="padding:10px; vertical-align:top;"><strong style="color:#D29922;">Gated on Open Decisions D-1, D-4, D-9 &amp; MRM/CISO Sign-Off</strong> prior to General Availability (GA) across multi-tenant banking desks under automated drift guardrails.</td>
    </tr>
  </tbody>
</table>

<div style="background-color:#161B22; border-left:4px solid #58A6FF; padding:12px 16px; margin:14px 0; border-radius:4px; font-size:13px; color:#C9D1D9; line-height:1.6;">
  <strong style="color:#58A6FF;">Normative Amendment CR-5 (§10.1 &amp; §10.2 Critical-Path Build &amp; Validation Alignment):</strong>
  Pulls <strong style="color:#F0F6FC;">L8 (Asynchronous Durable Workflow / Step Functions)</strong> &amp; <strong style="color:#F0F6FC;">L15 (Sandboxed Tool Execution)</strong> completion into <strong style="color:#F0F6FC;">Weeks 4–5</strong>, and <strong style="color:#F0F6FC;">L9 (Bounded LangGraph Orchestrator)</strong>, <strong style="color:#F0F6FC;">L10 (OPA 3-Turn Trajectory Governor)</strong>, and <strong style="color:#F0F6FC;">L18 (Tiered Grounding &amp; Faithfulness Gate)</strong> core build completion into <strong style="color:#F0F6FC;">Weeks 5–6</strong>. Aligns <code style="color:#79C0FF;">Table 10.1-A</code> (component build completion), <code style="color:#79C0FF;">Table 10.1-B</code> (9-phase baseline priority overlay &amp; phase exit deliverables), and <code style="color:#79C0FF;">Chart 10-A</code> (adding the <strong style="color:#F0F6FC;">Week 8 MRM Validation Gate</strong>) with <code style="color:#79C0FF;">Table 10.2-A</code> (Week 6 sandbox smoke test, Weeks 7–8 Dark Shadow mirroring, Week 8 MRM validation).
</div>


<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-top:14px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#3FB950; border-left:4px solid #3FB950; padding-left:10px; margin-top:0; margin-bottom:10px; font-size:16px;">🟩 10.3 Commercialization Strategy, Pricing Models &amp; Target ICP</h3>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:12px;">
    To align commercial packaging with both institutional procurement preferences and deployment isolation mandates (&sect;6.1.1), <strong style="color:#58A6FF;">Hermes AI OS</strong> is offered across two deployment topologies—<strong style="color:#58A6FF;">Managed Multi-Tenant SaaS Pod</strong> (for Credit Unions and agile FinTechs) and <strong style="color:#3FB950;">Single-Tenant Bring-Your-Own-Cloud (BYOC) AWS Silo</strong> (for Regional and Tier-1 Banks)—paired with three transparent software pricing tiers:
  </p>

  <div style="background-color:#161B22; border-left:4px solid #D29922; padding:10px 14px; margin-bottom:14px; font-size:12.5px; color:#C9D1D9; line-height:1.55;">
    <strong style="color:#D29922;">Commercial Boundary &amp; Cloud COGS Separation:</strong> Under <strong style="color:#3FB950;">BYOC Deployments</strong>, the bank pays AWS directly inside its own AWS account for underlying infrastructure (<code style="color:#58A6FF; background:#0D1117; padding:1px 5px; border-radius:4px;">~$2,350/mo</code> Multi-AZ fixed floor + <code style="color:#58A6FF; background:#0D1117; padding:1px 5px; border-radius:4px;">$2.01/1K</code> variable tokens/governance per &sect;3.2.1), while Hermes licenses its pure governance control-plane software. Under <strong style="color:#58A6FF;">Managed SaaS Pod Deployments</strong>, AWS infrastructure is bundled into a single predictable monthly subscription backed by <code style="color:#F85149;">FORCE RLS</code> + dedicated KMS CMKs.
  </div>

  <h4 style="color:#3FB950; margin-top:0; margin-bottom:6px; font-size:14.5px;">📋 Table 10.3-A &mdash; Enterprise Software Licensing Tiers &amp; Commercial Price Anchors</h4>
  <p style="color:#C9D1D9; font-size:13px; line-height:1.55; margin-top:0; margin-bottom:10px;">
    Defines the three software licensing models, indicative annual price bands, included governance capabilities, and deployment topology fit:
  </p>
  <table style="width:100%; border-collapse:collapse; font-size:13px; color:#C9D1D9; line-height:1.5; margin-bottom:16px;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;">
        <th style="width:20%; text-align:left; padding:9px; color:#3FB950; font-weight:700;">Pricing Option</th>
        <th style="width:22%; text-align:left; padding:9px; color:#58A6FF; font-weight:700;">Commercial Price Band</th>
        <th style="width:36%; text-align:left; padding:9px; color:#E6EDF3; font-weight:700;">Included Capabilities &amp; Metering</th>
        <th style="width:22%; text-align:left; padding:9px; color:#D29922; font-weight:700;">Deployment &amp; Buyer Fit</th>
      </tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:9px; color:#58A6FF; font-weight:700;">Pricing Option A:<br>Per-Tenant Pod</td>
        <td style="padding:9px; color:#E6EDF3; font-weight:600;">$2K&ndash;$5K/mo (Managed SaaS Pod) or $75K&ndash;$150K/yr (BYOC Pod)</td>
        <td style="padding:9px;">Includes dedicated <code style="color:#58A6FF;">tenant_id</code> LIST partition, KMS CMK isolation, <strong style="color:#D29922;">L16 HITL Gateway</strong> triage workspace, and up to <code style="color:#3FB950;">500K</code> evaluations/month per business unit.</td>
        <td style="padding:9px;">Credit Unions (Managed SaaS) &amp; Regional Banks (BYOC Pod)</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="padding:9px; color:#A371F7; font-weight:700;">Pricing Option B:<br>Per Million Evaluations</td>
        <td style="padding:9px; color:#E6EDF3; font-weight:600;">$250&ndash;$500 per 1M Evals<br><span style="font-size:11.5px; color:#8B949E;">($60K/yr Min Commit via AWS Marketplace)</span></td>
        <td style="padding:9px;">Metered per <code style="color:#A371F7;">1,000,000</code> governed API evaluations (Profile A/B/C) with volume tiering; scales linearly with transaction spikes.</td>
        <td style="padding:9px;">High-Growth FinTechs &amp; BaaS Payment Processors (SaaS or BYOC)</td>
      </tr>
      <tr style="vertical-align:top;">
        <td style="padding:9px; color:#3FB950; font-weight:700;">Pricing Option C:<br>Annual Enterprise License</td>
        <td style="padding:9px; color:#E6EDF3; font-weight:600;">$250K&ndash;$600K/yr ELA<br><span style="font-size:11.5px; color:#8B949E;">(+ $50K&ndash;$150K SR 11-7 MRM Onboarding Pack)</span></td>
        <td style="padding:9px;">Unlimited internal banking desks, unlimited evaluation volume, full Terraform no-public-Internet VPC source access, NICE Actimize/ServiceNow HITL adapters, and MRM validation support.</td>
        <td style="padding:9px;">Tier-1 Global Banks (G-SIBs) &amp; Super-Regional BYOC Silos</td>
      </tr>
    </tbody>
  </table>

  <h4 style="color:#58A6FF; margin-top:0; margin-bottom:6px; font-size:14.5px;">📋 Table 10.3-B &mdash; Target Ideal Customer Profile (ICP), Deployment Mode &amp; Market Fit Matrix</h4>
  <p style="color:#C9D1D9; font-size:13px; line-height:1.55; margin-top:0; margin-bottom:10px;">
    Maps each target financial-services segment to its required infrastructure isolation topology, core compliance pain, entry wedge workload, and commercial packaging:
  </p>
  <table style="width:100%; border-collapse:collapse; font-size:13px; color:#C9D1D9; line-height:1.5;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;">
        <th style="width:18%; text-align:left; padding:9px; color:#58A6FF; font-weight:700;">Target ICP Segment</th>
        <th style="width:20%; text-align:left; padding:9px; color:#A371F7; font-weight:700;">Deployment Topology</th>
        <th style="width:24%; text-align:left; padding:9px; color:#F85149; font-weight:700;">Core Regulatory &amp; Cost Pain</th>
        <th style="width:22%; text-align:left; padding:9px; color:#3FB950; font-weight:700;">Primary Wedge &amp; ROI Driver</th>
        <th style="width:16%; text-align:left; padding:9px; color:#D29922; font-weight:700;">Preferred Tier</th>
      </tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:9px; color:#E6EDF3; font-weight:700;">1. Large Banks<br><span style="font-size:11.5px; color:#8B949E;">(&gt;$100B / G-SIBs)</span></td>
        <td style="padding:9px; color:#3FB950; font-weight:600;">Single-Tenant BYOC AWS Silo (&sect;6.1.1)</td>
        <td style="padding:9px;">Strict <strong style="color:#3FB950;">SR 11-7</strong> MRM bottlenecks blocking LLM pilots; no-public-Internet mandates.</td>
        <td style="padding:9px;">Turnkey MRM artifacts, S3 WORM (7-yr default) lineage, and <code style="color:#3FB950;">target (unvalidated hypothesis)</code> analyst OPEX savings.</td>
        <td style="padding:9px; color:#3FB950; font-weight:600;">Option C (Enterprise ELA)</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="padding:9px; color:#E6EDF3; font-weight:700;">2. Regional Banks<br><span style="font-size:11.5px; color:#8B949E;">($10B&ndash;$100B Assets)</span></td>
        <td style="padding:9px; color:#3FB950; font-weight:600;">Single-Tenant BYOC AWS Pod</td>
        <td style="padding:9px;">Rising BSA/AML consent-order scrutiny with lean internal AI/ML engineering staff.</td>
        <td style="padding:9px;">Pre-built AWS governance kernel + <strong style="color:#A371F7;">Hermes-Scribe</strong> cutting SAR prep time by <code style="color:#3FB950;">45% (unvalidated hypothesis, A-3)</code>.</td>
        <td style="padding:9px; color:#58A6FF; font-weight:600;">Option A (BYOC Pod)</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:9px; color:#E6EDF3; font-weight:700;">3. Credit Unions<br><span style="font-size:11.5px; color:#8B949E;">($1B&ndash;$10B Assets)</span></td>
        <td style="padding:9px; color:#58A6FF; font-weight:600;">Managed Multi-Tenant SaaS Pod (FORCE RLS)</td>
        <td style="padding:9px;">Manual compliance backlogs without dedicated AWS PrivateLink or MRM teams.</td>
        <td style="padding:9px;">Zero-ops hosted pod ($2K&ndash;$5K/mo) with <strong style="color:#D29922;">L16 HITL Gateway</strong> investigator co-pilot.</td>
        <td style="padding:9px; color:#58A6FF; font-weight:600;">Option A (Managed SaaS)</td>
      </tr>
      <tr style="vertical-align:top;">
        <td style="padding:9px; color:#E6EDF3; font-weight:700;">4. FinTechs &amp; BaaS<br><span style="font-size:11.5px; color:#8B949E;">(Sponsor-Bank Regulated)</span></td>
        <td style="padding:9px; color:#58A6FF; font-weight:600;">Managed SaaS Pod or BYOC VPC</td>
        <td style="padding:9px;">Sponsor banks demanding audit-grade AML/OFAC proof before approving payment rails.</td>
        <td style="padding:9px;">Sub-450ms <strong style="color:#58A6FF;">Hermes-Guard</strong> API + instant sponsor-bank WORM audit receipts.</td>
        <td style="padding:9px; color:#A371F7; font-weight:600;">Option B (Per 1M Evals)</td>
      </tr>
    </tbody>
  </table>
</div>

<div style="background-color:#161B22; border-left:4px solid #58A6FF; padding:10px 14px; margin:12px 0; border-radius:4px; font-size:12.5px; color:#C9D1D9; line-height:1.5;">
  <strong style="color:#58A6FF;">Normative Amendment CR-2 (FinOps Baseline Alignment — Gate C-9):</strong>
  PrivateLink endpoint-hour baseline is updated from $240/mo to <strong style="color:#F0F6FC;">$292.00/mo</strong> (20 mandatory VPC Interface Endpoints &times; 2 AZs = 40 endpoint-AZs @ $0.01/hr &times; 730 hrs, before data processing; +$14.60/mo each for optional <code style="color:#79C0FF;">bedrock</code> control-plane or <code style="color:#79C0FF;">rolesanywhere</code>), with the $2,350/mo fixed infrastructure floor re-derived under Gate <code style="color:#79C0FF;">C-9</code>.
</div>


<h2 id="s11" style="color:#58A6FF;border-bottom:2px solid #58A6FF;padding-bottom:6px;margin-top:28px;">🟦 11. AWS Well-Architected Framework Alignment <em></em></h2>

<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-bottom:14px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin:0;">
    To ensure cloud architecture review readiness, this matrix evaluates <strong style="color:#58A6FF;">Hermes AI OS</strong> across all six pillars of the <strong style="color:#58A6FF;">AWS Well-Architected Framework</strong> and the <strong style="color:#A371F7;">Generative AI Lens</strong>—demonstrating balanced engineering rigor across security, reliability, performance efficiency, cost optimization, operational excellence, and sustainability.
  </p>
</div>

Each pillar is mapped to concrete Hermes controls so the design can be reviewed against the AWS Well-Architected Framework (and its Generative AI guidance) without translation.
<div style="background-color:#161B22; border:1px solid #30363D; border-left:4px solid #58A6FF; border-radius:6px; padding:12px 16px; margin-top:12px; margin-bottom:10px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h4 style="color:#58A6FF; margin-top:0; margin-bottom:6px; font-size:14.5px;">📋 Table 11.1 &mdash; AWS Well-Architected Framework &amp; Generative AI Lens Alignment Matrix</h4>
  <p style="color:#C9D1D9; font-size:13px; line-height:1.55; margin:0;">
    Evaluates <strong style="color:#58A6FF;">Hermes AI OS</strong> against all six pillars of the <strong style="color:#58A6FF;">AWS Well-Architected Framework</strong> and the <strong style="color:#A371F7;">Generative AI Lens</strong>—mapping each architectural pillar to concrete AWS-native controls, governance invariants, and measurable operational outcomes:
  </p>
</div>

| <span style="color:#58A6FF;">Pillar</span> | <span style="color:#58A6FF;">Hermes AI OS Design Response</span> | <span style="color:#3FB950;">Key AWS Services</span> | <span style="color:#D29922;">Evidence / Test</span> |
| :--- | :--- | :--- | :--- |
| <span style="color:#58A6FF;font-weight:700;"><span style="color:#F85149;font-weight:700;">Security</span></span> | <span style="color:#58A6FF;font-weight:400;">No-public-Internet VPC, per-tenant KMS CMKs, database-enforced RLS, Guardrails PII masking, least-privilege IAM, WORM audit</span> | <span style="color:#3FB950;font-weight:400;">VPC endpoints, KMS, IAM, Bedrock Guardrails, S3 Object Lock</span> | <span style="color:#D29922;font-weight:400;">RLS test suite, IAM Access Analyzer findings, Flow Logs</span> |
| <span style="color:#58A6FF;font-weight:700;"><span style="color:#D29922;font-weight:700;">Reliability</span></span> | <span style="color:#58A6FF;font-weight:400;">Multi-AZ Aurora and Fargate, circuit breakers, fail-safe-to-Tier-2, HITL fallback, shadow and canary rollout</span> | <span style="color:#3FB950;font-weight:400;">Aurora Multi-AZ, ECS, Step Functions, AppConfig</span> | <span style="color:#D29922;font-weight:400;">Fault-injection results vs. §7.2 RTO targets</span> |
| <span style="color:#58A6FF;font-weight:700;"><span style="color:#58A6FF;font-weight:700;">Performance Efficiency</span></span> | <span style="color:#58A6FF;font-weight:400;">Tiered routing, semantic cache, HNSW retrieval, STP bypass under <code style="color:#D29922;background:#161B22;padding:1px 5px;border-radius:4px;">120 ms</code></span> | <span style="color:#3FB950;font-weight:400;">In-Process ONNX (ECS Fargate) + SageMaker Model Registry, ElastiCache, Aurora <code style="color:#58A6FF;background:#161B22;padding:1px 5px;border-radius:4px;">pgvector</code>, Step Functions Express</span> | <span style="color:#D29922;font-weight:400;">P95 latency dashboards per tier</span> |
| <span style="color:#58A6FF;font-weight:700;"><span style="color:#3FB950;font-weight:700;">Cost Optimization</span></span> | <span style="color:#58A6FF;font-weight:400;">Predictive routing (<code style="color:#3FB950;background:#161B22;padding:1px 5px;border-radius:4px;">40%–60%</code>), per-tenant budgets, single storage engine, cache before model</span> | <span style="color:#3FB950;font-weight:400;">AWS Budgets, Cost Explorer, cost-allocation tags</span> | <span style="color:#D29922;font-weight:400;">Cost-per-1K calculator vs. measured spend</span> |
| <span style="color:#58A6FF;font-weight:700;"><span style="color:#A371F7;font-weight:700;">Operational Excellence</span></span> | <span style="color:#58A6FF;font-weight:400;">Prompt and model versioning, promotion state machine, runbooks, incident taxonomy, IaC for every layer</span> | <span style="color:#3FB950;font-weight:400;">CloudFormation / CDK, CloudWatch, Systems Manager, AppConfig</span> | <span style="color:#D29922;font-weight:400;">Change log, post-incident reviews</span> |
| <span style="color:#58A6FF;font-weight:700;"><span style="color:#3FB950;font-weight:700;">Sustainability</span></span> | <span style="color:#58A6FF;font-weight:400;">Serverless scaling, right-sized tier selection avoids unnecessary large-model inference</span> | <span style="color:#3FB950;font-weight:400;">In-Process ONNX (ECS Fargate) + SageMaker Model Registry, Aurora Serverless v2, Fargate</span> | <span style="color:#D29922;font-weight:400;">Tier-mix report (less Tier 2 traffic = less compute)</span> |

---


<div id="s12" style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:18px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h2 style="color:#F85149; border-left:4px solid #F85149; padding-left:10px; margin-top:0; margin-bottom:12px; font-size:16px;">🟥 12. Risk Register &amp; Mitigations</h2>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:12px;">
    Proactive risk governance separates production-ready banking platforms from fragile proofs of concept. The register below catalogs technical, security, regulatory, and FinOps failure modes alongside severity classifications (<span style="color:#F85149; font-weight:700;">🟥 High</span>, <span style="color:#D29922; font-weight:700;">🟧 Medium</span>, <span style="color:#3FB950; font-weight:700;">🟩 Low</span>), automated circuit breakers, and named operational owners:
  </p>
  <h4 style="color:#58A6FF; margin-top:0; margin-bottom:10px; font-size:14.5px;">📋 Table 12.1 &mdash; Enterprise Technical, Regulatory &amp; FinOps Risk Register</h4>
  <p style="color:#C9D1D9; font-size:13px; line-height:1.55; margin-top:4px; margin-bottom:10px;">
  Catalogs the twelve highest-priority failure modes across threshold calibration (<strong style="color:#F85149;">R-1</strong>), multi-tenant RLS isolation (<strong style="color:#F85149;">R-2</strong>), data residency (<strong style="color:#F85149;">R-5</strong>), prompt injection (<strong style="color:#F85149;">R-8</strong>), and unit-cost overhead (<strong style="color:#D29922;">R-7</strong>)—assigning each risk a severity badge, automated technical mitigation, and accountable owner:
</p>

  <table style="width:100%; border-collapse:collapse; font-size:13.5px; color:#C9D1D9; line-height:1.5;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;">
        <th style="width:8%; text-align:center; padding:10px; color:#58A6FF; font-weight:700;">ID</th>
        <th style="width:32%; text-align:left; padding:10px; color:#E6EDF3; font-weight:700;">Risk Scenario</th>
        <th style="width:13%; text-align:center; padding:10px; color:#D29922; font-weight:700;">Severity</th>
        <th style="width:32%; text-align:left; padding:10px; color:#3FB950; font-weight:700;">Preventive &amp; Detective Mitigation</th>
        <th style="width:15%; text-align:left; padding:10px; color:#58A6FF; font-weight:700;">Owner</th>
      </tr>
    </thead>
    <tbody>
            <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="text-align:center; padding:10px; color:#F85149; font-weight:700; font-family:monospace; white-space:nowrap;">R-1</td>
        <td style="padding:10px; color:#C9D1D9;">Under-routing high-risk AML/sanctions alerts to Tier-0 STP or Tier-1 micro-models causes regulatory false negatives.</td>
        <td style="text-align:center; padding:10px; white-space:nowrap;"><span style="background-color:#F8514922; color:#F85149; border:1px solid #F85149; padding:2px 8px; border-radius:4px; font-weight:700; font-size:12px;">🟥 High</span></td>
        <td style="padding:10px; color:#C9D1D9;">Enforce Two-Stage Calibrated Risk Policy (<strong style="color:#3FB950;">&sect;3.3.2</strong>) with <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">P &lt; 0.0625</code> STP floor, <code style="color:#D29922; background:#161B22; padding:1px 5px; border-radius:4px;">P &ge; 0.18</code> mandatory HITL escalation, and &lt;0.5% under-routing CI gate.</td>
        <td style="padding:10px; color:#E6EDF3;">Model PM / MRM</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="text-align:center; padding:10px; color:#F85149; font-weight:700; font-family:monospace;">R-2</td>
        <td style="padding:10px; color:#C9D1D9;">RLS bypass through connection-pool reuse, table ownership, or <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">BYPASSRLS</code> roles.</td>
        <td style="text-align:center; padding:10px;"><span style="background-color:#F8514922; color:#F85149; border:1px solid #F85149; padding:2px 8px; border-radius:4px; font-weight:700; font-size:12px;">🟥 High</span></td>
        <td style="padding:10px; color:#C9D1D9;"><code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">FORCE ROW LEVEL SECURITY</code>, non-owner app role, <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">SET LOCAL</code> per transaction, automated cross-tenant CI isolation suite.</td>
        <td style="padding:10px; color:#E6EDF3;">Platform / Security</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="text-align:center; padding:10px; color:#D29922; font-weight:700; font-family:monospace;">R-3</td>
        <td style="padding:10px; color:#C9D1D9;">Bedrock Knowledge Bases managed schema conflicts with custom partitioned schema and <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">FORCE RLS</code> policy.</td>
        <td style="text-align:center; padding:10px;"><span style="background-color:#D2992222; color:#D29922; border:1px solid #D29922; padding:2px 8px; border-radius:4px; font-weight:700; font-size:12px;">🟧 Medium</span></td>
        <td style="padding:10px; color:#C9D1D9;">Run custom ingestion pipeline (<strong style="color:#58A6FF;">Textract &rarr; Guardrails &rarr; Titan Embeddings &rarr; Partitioned Aurora</strong>) with dedicated mapped role.</td>
        <td style="padding:10px; color:#E6EDF3;">Platform</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="text-align:center; padding:10px; color:#D29922; font-weight:700; font-family:monospace;">R-4</td>
        <td style="padding:10px; color:#C9D1D9;">Foundation-model deprecation or silent behavior drift forces unplanned migration.</td>
        <td style="text-align:center; padding:10px;"><span style="background-color:#D2992222; color:#D29922; border:1px solid #D29922; padding:2px 8px; border-radius:4px; font-weight:700; font-size:12px;">🟧 Medium</span></td>
        <td style="padding:10px; color:#C9D1D9;">Pin model versions in <strong style="color:#58A6FF;">SageMaker Model Registry</strong>; maintain pre-qualified secondary model family (<strong style="color:#58A6FF;">Nova &harr; Claude</strong>).</td>
        <td style="padding:10px; color:#E6EDF3;">Model PM</td>
      </tr>
        <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="text-align:center; padding:10px; color:#F85149; font-weight:700; font-family:monospace; white-space:nowrap;">R-5</td>
        <td style="padding:10px; color:#C9D1D9;">Cross-region inference or Standard-tier Guardrail profiles violate single-jurisdiction data residency rules.</td>
        <td style="text-align:center; padding:10px; white-space:nowrap;"><span style="background-color:#F8514922; color:#F85149; border:1px solid #F85149; padding:2px 8px; border-radius:4px; font-weight:700; font-size:12px;">🟥 High</span></td>
        <td style="padding:10px; color:#C9D1D9;">Enforce IAM <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">aws:RequestedRegion</code> SCPs; restrict U.S. tenants to single-country <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">us.guardrail</code> profiles and route single-Region sovereign tenants to in-Region Bedrock Judge (&sect;4.3).</td>
        <td style="padding:10px; color:#E6EDF3;">Cloud Security / Legal</td>
      </tr>
        <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="text-align:center; padding:10px; color:#D29922; font-weight:700; font-family:monospace;">R-6</td>
        <td style="padding:10px; color:#C9D1D9;">Compliance-mode S3 Object Lock accidentally set to 7-year retention in dev sandbox becomes undeletable.</td>
        <td style="text-align:center; padding:10px;"><span style="background-color:#D2992222; color:#D29922; border:1px solid #D29922; padding:2px 8px; border-radius:4px; font-weight:700; font-size:12px;">🟧 Medium</span></td>
        <td style="padding:10px; color:#C9D1D9;">Sandboxes enforce 1-day Governance Mode (&sect;4.5); Compliance Mode locked strictly to reviewed production Terraform IaC.</td>
        <td style="padding:10px; color:#E6EDF3;">Product Owner</td>
      </tr>
        <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="text-align:center; padding:10px; color:#D29922; font-weight:700; font-family:monospace; white-space:nowrap;">R-7</td>
        <td style="padding:10px; color:#C9D1D9;">Tier-2 reasoning surge or RAG prompt bloat drives blended AI TCO above the $2.93 / 1K target ceiling.</td>
        <td style="text-align:center; padding:10px; white-space:nowrap;"><span style="background-color:#D2992222; color:#D29922; border:1px solid #D29922; padding:2px 8px; border-radius:4px; font-weight:700; font-size:12px;">🟧 Medium</span></td>
        <td style="padding:10px; color:#C9D1D9;">Enforce OPA token caps (2K Profile A / 12K Profile B, &sect;2.3.1), Bedrock Prompt Caching, Valkey semantic cache, and <strong style="color:#58A6FF;">AWS Budgets</strong> alerts above $2,350/mo fixed + $2.01/1K variable (&sect;3.2.1).</td>
        <td style="padding:10px; color:#E6EDF3;">Cloud FinOps / Model PM</td>
      </tr>
        <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="text-align:center; padding:10px; color:#F85149; font-weight:700; font-family:monospace;">R-8</td>
        <td style="padding:10px; color:#C9D1D9;">Indirect prompt injection embedded inside uploaded KYC PDFs or SWIFT wire narratives.</td>
        <td style="text-align:center; padding:10px;"><span style="background-color:#F8514922; color:#F85149; border:1px solid #F85149; padding:2px 8px; border-radius:4px; font-weight:700; font-size:12px;">🟥 High</span></td>
        <td style="padding:10px; color:#C9D1D9;">Dual-stage <strong style="color:#58A6FF;">Bedrock Guardrails</strong> scanning at Layer 4 ingest &amp; Layer 3 runtime + no-internet Lambda tool sandbox (<code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">100%</code> block target).</td>
        <td style="padding:10px; color:#E6EDF3;">Security / Model PM</td>
      </tr>
             <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="text-align:center; padding:10px; color:#D29922; font-weight:700; font-family:monospace; white-space:nowrap;">R-9</td>
        <td style="padding:10px; color:#C9D1D9;">Semantic cache serves stale or unverified answers.</td>
        <td style="text-align:center; padding:10px; white-space:nowrap;"><span style="background-color:#D2992222; color:#D29922; border:1px solid #D29922; padding:2px 8px; border-radius:4px; font-weight:700; font-size:12px;">🟧 Medium</span></td>
        <td style="padding:10px; color:#C9D1D9;">Cache only L18-passed answers; tenant-prefixed keys; TTL tied to policy-corpus version; <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">0.00%</code> stale-serve counter-metric.</td>
        <td style="padding:10px; color:#E6EDF3;">Platform</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="text-align:center; padding:10px; color:#D29922; font-weight:700; font-family:monospace; white-space:nowrap;">R-10</td>
        <td style="padding:10px; color:#C9D1D9;">Golden Set leakage or overfitting inflates apparent quality.</td>
        <td style="text-align:center; padding:10px; white-space:nowrap;"><span style="background-color:#D2992222; color:#D29922; border:1px solid #D29922; padding:2px 8px; border-radius:4px; font-weight:700; font-size:12px;">🟧 Medium</span></td>
        <td style="padding:10px; color:#C9D1D9;">Held-out slice never used in prompt tuning; quarterly refresh; hash-locked versions.</td>
        <td style="padding:10px; color:#E6EDF3;">Model PM / MRM</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="text-align:center; padding:10px; color:#D29922; font-weight:700; font-family:monospace; white-space:nowrap;">R-11</td>
        <td style="padding:10px; color:#C9D1D9;">HITL analyst capacity cannot absorb escalation volume.</td>
        <td style="text-align:center; padding:10px; white-space:nowrap;"><span style="background-color:#D2992222; color:#D29922; border:1px solid #D29922; padding:2px 8px; border-radius:4px; font-weight:700; font-size:12px;">🟧 Medium</span></td>
        <td style="padding:10px; color:#C9D1D9;">Track escalation rate vs. <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">22%</code> ceiling; surge staffing; threshold review (D-1).</td>
        <td style="padding:10px; color:#E6EDF3;">Compliance Ops</td>
      </tr>
      <tr style="background-color:#161B2244; vertical-align:top;">
        <td style="text-align:center; padding:10px; color:#3FB950; font-weight:700; font-family:monospace; white-space:nowrap;">R-12</td>
        <td style="padding:10px; color:#C9D1D9;">Unvalidated assumptions (A-1 to A-6) are mistaken for measured facts.</td>
        <td style="text-align:center; padding:10px; white-space:nowrap;"><span style="background-color:#3FB95022; color:#3FB950; border:1px solid #3FB950; padding:2px 8px; border-radius:4px; font-weight:700; font-size:12px;">🟩 Low</span></td>
        <td style="padding:10px; color:#C9D1D9;">Label as &ldquo;proposed&rdquo;; replace with measured data after each MVP phase.</td>
        <td style="padding:10px; color:#E6EDF3;">Product Owner</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="text-align:center; padding:10px; color:#F85149; font-weight:700; font-family:monospace; white-space:nowrap;">R-13</td>
        <td style="padding:10px; color:#C9D1D9;">Dependency on a discontinued or restricted managed service (SageMaker HITL closed to new customers) leaves Layer 16 without a supported path.</td>
        <td style="text-align:center; padding:10px; white-space:nowrap;"><span style="background-color:#F8514922; color:#F85149; border:1px solid #F85149; padding:2px 8px; border-radius:4px; font-weight:700; font-size:12px;">🟥 High</span></td>
        <td style="padding:10px; color:#C9D1D9;">Vendor-neutral HITL Gateway built on generally available services (&sect;2.4.2); service-lifecycle check added to quarterly architecture review.</td>
        <td style="padding:10px; color:#E6EDF3;">Cloud Architect</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="text-align:center; padding:10px; color:#F85149; font-weight:700; font-family:monospace; white-space:nowrap;">R-14</td>
        <td style="padding:10px; color:#C9D1D9;">Express Workflow at-least-once execution causes duplicate transaction side effects.</td>
        <td style="text-align:center; padding:10px; white-space:nowrap;"><span style="background-color:#F8514922; color:#F85149; border:1px solid #F85149; padding:2px 8px; border-radius:4px; font-weight:700; font-size:12px;">🟥 High</span></td>
        <td style="padding:10px; color:#C9D1D9;">Idempotency contract, outbox/inbox, reconciliation (&sect;2.8.1).</td>
        <td style="padding:10px; color:#E6EDF3;">AI Platform Lead</td>
      </tr>
     <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
  <td style="text-align:center; padding:9px; color:#58A6FF; font-weight:700; font-family:monospace;">R-15</td>
  <td style="padding:9px; color:#E6EDF3; font-weight:700;">Stale Policy, Sanctions, or Semantic Cache Serving Outdated Risk Decisions</td>
  <td style="text-align:center; padding:10px; white-space:nowrap;"><span style="background-color:#F8514922; color:#F85149; border:1px solid #F85149; padding:2px 8px; border-radius:4px; font-weight:700; font-size:12px;">🟥 High</span></td>
  <td style="padding:9px;"><strong>Policy &amp; Data Freshness Gate (&sect;2.1.1):</strong> Every Layer 5 ElastiCache Valkey semantic cache entry and Tier-0 STP rule binds 6 signed version tags (<code>sanctions_list_version</code>, <code>policy_bundle_version</code>, <code>customer_risk_state_version</code>, <code>account_restriction_version</code>, <code>counterparty_graph_version</code>, <code>guardrail_policy_version</code>). <strong>Fail-Safe Invariant:</strong> If any freshness tag is missing, expired, malformed, or unreachable, Layer 2 bypasses cache/STP immediately, routes to live RAG/LLM evaluation, and emits a <code>CACHE_BYPASS_STALE</code> audit event.</td>
  <td style="padding:9px; color:#3FB950;">Lead Architect / Platform Ops</td>
</tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="text-align:center; padding:10px; color:#D29922; font-weight:700; font-family:monospace; white-space:nowrap;">R-16</td>
        <td style="padding:10px; color:#C9D1D9;">Tenant-wide key destruction used for individual erasure destroys unrelated tenant data.</td>
        <td style="text-align:center; padding:10px; white-space:nowrap;"><span style="background-color:#D2992222; color:#D29922; border:1px solid #D29922; padding:2px 8px; border-radius:4px; font-weight:700; font-size:12px;">🟧 Medium</span></td>
        <td style="padding:10px; color:#C9D1D9;">Subject-level key hierarchy; tenant-wide deletion reserved for off-boarding (&sect;6.5.1).</td>
        <td style="padding:10px; color:#E6EDF3;">CISO / DPO</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="text-align:center; padding:10px; color:#D29922; font-weight:700; font-family:monospace; white-space:nowrap;">R-17</td>
        <td style="padding:10px; color:#C9D1D9;">ROI presented at one volume or with unsupported labor assumptions misleads investment decisions.</td>
        <td style="text-align:center; padding:10px; white-space:nowrap;"><span style="background-color:#D2992222; color:#D29922; border:1px solid #D29922; padding:2px 8px; border-radius:4px; font-weight:700; font-size:12px;">🟧 Medium</span></td>
        <td style="padding:10px; color:#C9D1D9;">Consolidated business-case model at four volumes with derived inputs (&sect;3.8.1).</td>
        <td style="padding:10px; color:#E6EDF3;">Product Owner</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="text-align:center; padding:10px; color:#D29922; font-weight:700; font-family:monospace; white-space:nowrap;">R-18</td>
        <td style="padding:10px; color:#C9D1D9;">Regulatory mapping read as a compliance or attestation claim.</td>
        <td style="text-align:center; padding:10px; white-space:nowrap;"><span style="background-color:#D2992222; color:#D29922; border:1px solid #D29922; padding:2px 8px; border-radius:4px; font-weight:700; font-size:12px;">🟧 Medium</span></td>
        <td style="padding:10px; color:#C9D1D9;">Traceability table with validation status; SOC 2 and PCI scope stated (&sect;9.1.1).</td>
        <td style="padding:10px; color:#E6EDF3;">Compliance / Product Owner</td>
      </tr>
    </tbody>
  </table>
</div>
      
<h2 id="s13" style="color:#D29922;border-bottom:2px solid #D29922;padding-bottom:6px;margin-top:28px;">🟧 13. Assumptions, Non-Goals, Dependencies & Open Decisions <em></em></h2>
<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-bottom:14px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin:0;">
    Explicitly documenting engineering assumptions, deliberate non-goals, upstream dependencies, and open architectural decisions prevents scope creep and aligns cross-functional stakeholders prior to Phase 1 infrastructure provisioning.
  </p>
</div>

<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#58A6FF; border-left:4px solid #58A6FF; padding-left:10px; margin-top:0; margin-bottom:10px; font-size:16px;">🟦 13.1 Core Architectural &amp; Business Assumptions (To Be Validated)</h3>
  <p style="color:#E6EDF3; font-weight:400;  font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:14px;">
    The baseline latency SLAs, FinOps savings projections, and analyst throughput targets in this PRD rely on the following explicit assumptions, each assigned a validation gate prior to General Availability:
  </p>
  <h4 style="color:#58A6FF; margin-top:12px; margin-bottom:6px; font-size:14.5px;">📋 Table 13.1-A &mdash; Baseline Engineering, Volume &amp; Operational Assumptions Register</h4>
<p style="color:#C9D1D9; font-weight:400; font-size:13px; line-height:1.55; margin-top:0; margin-bottom:10px;">
  Documents the six core volume, alert-noise, analyst-throughput, and regional-availability assumptions underpinning this specification—identifying the downside impact if any assumption fails and the exact phase gate where it is empirically validated:
</p>
  <table style="width:100%;font-weight:400;  border-collapse:collapse; font-size:13.5px; color:#C9D1D9; line-height:1.5;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;">
        <th style="width:10%; text-align:center; padding:10px; color:#58A6FF; font-weight:700;">ID</th>
        <th style="width:45%; text-align:left; padding:10px; color:#E6EDF3; font-weight:700;">Assumption Statement</th>
        <th style="width:23%; text-align:left; padding:10px; color:#F85149; font-weight:700;">Impact If Invalid</th>
        <th style="width:22%; text-align:left; padding:10px; color:#3FB950; font-weight:700;">Validation Gate</th>
      </tr>
    </thead>
    <tbody>
            <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="text-align:center; padding:10px; color:#58A6FF; font-weight:700; font-family:monospace;">A-1</td>
                  <td style="padding:10px; color:#C9D1D9;">Always-on Multi-AZ AWS fixed floor is <strong style="color:#D29922;">$2,402/month</strong> ($28.82K/yr; Gate C-9 reconciled from $2,350/mo pre-C-9; <strong style="color:#D29922;">$2,822/mo</strong> incl. $420/mo L16 HITL floor) with <strong style="color:#3FB950;">$2.01 / 1K</strong> variable AI cost ($1.4815 tokens + $0.53 governance), reaching $2.81 / 1K core blended TCO ($2.95 / 1K incl. L16 HITL) at &ge;3.0M req/mo (&sect;3.2.1).</td>
        <td style="padding:10px; color:#C9D1D9;">Pure AI compute break-even shifts to 1.5M&ndash;3.0M req/mo, with all-in ROI dependent on measured analyst-labor savings (hypothesis until derived; &sect;3.8.1).</td>
        <td style="padding:10px; color:#3FB950;">Shadow FinOps metering &amp; AWS Cost Explorer audit (Week 6).</td>
      </tr>
        <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="text-align:center; padding:10px; color:#58A6FF; font-weight:700; font-family:monospace;">A-2</td>
        <td style="padding:10px; color:#C9D1D9;">Legacy rule engines generate <code style="color:#F85149; background:#161B22; padding:1px 5px; border-radius:4px;">&gt; 85%</code> false-positive alert noise (~12&ndash;15% true-positive yield). Achieving <code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">SAVR &ge; 78%</code> (<code style="color:#D29922; background:#161B22; padding:1px 5px; border-radius:4px;">&le; 22%</code> HITL escalation) requires deflecting ~88&ndash;92% of baseline FPs via <strong>50&ndash;60% Tier-0 auto-closure</strong> plus <strong>18&ndash;28% Tier-2 Scribe-assisted disposition</strong>.</td>
        <td style="padding:10px; color:#C9D1D9;">Higher Tier-2 model &amp; HITL escalation ratio reduces net savings.</td>
        <td style="padding:10px; color:#3FB950;">Stage 1 Dark Shadow Replay (Weeks 6&ndash;8, &sect;10.2).</td>
      </tr>
        <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="text-align:center; padding:10px; color:#58A6FF; font-weight:700; font-family:monospace;">A-3</td>
        <td style="padding:10px; color:#C9D1D9;">Citation-backed SAR/KYC drafts reduce analyst case disposition time by <code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">~45%</code>.</td>
        <td style="padding:10px; color:#C9D1D9;">Analyst productivity ROI extends beyond Q2 target.</td>
         <td style="padding:10px; color:#3FB950;">Stage 2 L16 HITL Analyst Co-Pilot (Weeks 9&ndash;12, &sect;10.2).</td>
         </tr>
        <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
         <td style="text-align:center; padding:10px; color:#58A6FF; font-weight:700; font-family:monospace;">A-4</td>
         <td style="padding:10px; color:#C9D1D9;">Target <strong style="color:#58A6FF;">Amazon Bedrock</strong> foundation models and Guardrails are approved inside the bank&rsquo;s target AWS Region.</td>
        <td style="padding:10px; color:#C9D1D9;">Requires cross-region PrivateLink peering within residency bounds.</td>
        <td style="padding:10px; color:#3FB950;">Cloud Security / InfoSec pre-flight check.</td>
      </tr>
        <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="text-align:center; padding:10px; color:#58A6FF; font-weight:700; font-family:monospace;">A-5</td>
        <td style="padding:10px; color:#C9D1D9;">A retention-configurable (7-year default) <strong style="color:#58A6FF;">S3 Object Lock (Compliance Mode)</strong> retention period is a design default, configurable per record category, that supports <strong style="color:#3FB950;">SEC Rule 17a-4(f)</strong> and <strong style="color:#3FB950;">FINRA 4511</strong> recordkeeping objectives; the applicable period and the WORM-versus-audit-trail approach are Legal determinations (D-6).</td>
        <td style="padding:10px; color:#C9D1D9;">Requires supplemental third-party Designated Third Party (D3P) attestation or archive export.</td>
        <td style="padding:10px; color:#3FB950;">Legal &amp; Compliance Officer sign-off (Phase 1).</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="text-align:center; padding:10px; color:#58A6FF; font-weight:700; font-family:monospace;">A-6</td>
        <td style="padding:10px; color:#C9D1D9;">Upstream core banking payment rails can asynchronously consume <code style="color:#D29922; background:#161B22; padding:1px 5px; border-radius:4px;">202 Accepted</code> <strong style="color:#D29922;">L16 HITL Gateway</strong> webhook callbacks, or poll the case-status API (&sect;8.5), without blocking unrelated wire queues.</td>
        <td style="padding:10px; color:#C9D1D9;">Requires lightweight SQS-to-REST adapter bridge at payment gateway boundary.</td>
        <td style="padding:10px; color:#3FB950;">Integration architecture review (Week 3).</td>
      </tr>
    </tbody>
  </table>
</div>

<div style="background-color:#161B22; border-left:4px solid #58A6FF; padding:10px 14px; margin:12px 0; border-radius:4px; font-size:12.5px; color:#C9D1D9; line-height:1.5;">
  <strong style="color:#58A6FF;">Normative Amendment CR-2 (FinOps Baseline Alignment — Gate C-9):</strong>
  PrivateLink endpoint-hour baseline is updated from $240/mo to <strong style="color:#F0F6FC;">$292.00/mo</strong> (20 mandatory VPC Interface Endpoints &times; 2 AZs = 40 endpoint-AZs @ $0.01/hr &times; 730 hrs, before data processing; +$14.60/mo each for optional <code style="color:#79C0FF;">bedrock</code> control-plane or <code style="color:#79C0FF;">rolesanywhere</code>), with the $2,350/mo fixed infrastructure floor re-derived under Gate <code style="color:#79C0FF;">C-9</code>.
</div>


<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#F85149; border-left:4px solid #F85149; padding-left:10px; margin-top:0; margin-bottom:10px; font-size:16px;">🟥 13.2 Non-Goals (Explicit Scope Exclusions)</h3>
  <ul style="color:#C9D1D9; font-size:13.5px; line-height:1.65; margin:0; padding-left:20px;">
    <li style="margin-bottom:6px;"><strong style="color:#E6EDF3;">Not a System of Record:</strong> Not a replacement for a licensed sanctions-screening or transaction-monitoring engine; Hermes assists triage, grounding, and documentation.</li>
    <li style="margin-bottom:6px;"><strong style="color:#E6EDF3;">No Autonomous Regulatory Filing:</strong> Zero autonomous filing of SARs or regulatory reports; a licensed human compliance officer owns every final filing disposition.</li>
    <li style="margin-bottom:6px;"><strong style="color:#E6EDF3;">No Custom Weight Training in v1.0.7:</strong> No fine-tuning or self-hosting of proprietary foundation-model weights in this baseline release.</li>
    <li><strong style="color:#E6EDF3;">AWS-Native Only:</strong> No multi-cloud portability abstraction layer in v1.0.7 (architected natively for AWS PrivateLink &amp; Bedrock).</li>
  </ul>
</div>

<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#58A6FF; border-left:4px solid #58A6FF; padding-left:10px; margin-top:0; margin-bottom:10px; font-size:16px;">🟦 13.3 External &amp; Internal Dependencies</h3>
  <ul style="color:#C9D1D9; font-size:13.5px; line-height:1.65; margin:0; padding-left:20px;">
    <li style="margin-bottom:6px;"><strong style="color:#58A6FF;">AWS Account &amp; Service Quotas:</strong> Provisioned AWS account with <strong style="color:#58A6FF;">Amazon Bedrock</strong> model access enabled in approved Region(s), plus service quotas for Bedrock, In-Process ONNX (ECS Fargate) + SageMaker Model Registry, and VPC PrivateLink endpoints.</li>
    <li style="margin-bottom:6px;"><strong style="color:#A371F7;">Golden Evaluation Corpus:</strong> De-identified or synthetic compliance corpus and regulatory policy documents for the <code style="color:#A371F7; background:#161B22; padding:1px 5px; border-radius:4px;">N = 1,500</code> Golden Set (&sect;4.1).</li>
    <li style="margin-bottom:6px;"><strong style="color:#3FB950;">Legal &amp; Compliance Sign-Off:</strong> Formal legal/compliance attestation on the retention schedule by record category (7-year default; <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">A-5</code>) and cross-region data residency (<code style="color:#D29922; background:#161B22; padding:1px 5px; border-radius:4px;">D-4</code>).</li>
    <li><strong style="color:#D29922;">Second-Line MRM Availability:</strong> Dedicated <strong style="color:#3FB950;">Model Risk Management (SR 11-7)</strong> validator availability for scheduled phase-gate sign-offs (&sect;9.2 &amp; &sect;10.1).</li>
  </ul>
</div>

<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#D29922; border-left:4px solid #D29922; padding-left:10px; margin-top:0; margin-bottom:10px; font-size:16px;">🟧 13.4 Open Architectural &amp; Governance Decisions (Decision Log)</h3>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:14px;">
    The following unresolved items require formal sign-off from Product, Architecture, and Model Risk Management (MRM) at the designated phase gates:
  </p>
  <h4 style="color:#D29922; margin-top:12px; margin-bottom:6px; font-size:14.5px;">📋 Table 13.4-A &mdash; Architectural, Threshold &amp; SLA Decision Log</h4>
<p style="color:#C9D1D9; font-size:13px; line-height:1.55; margin-top:0; margin-bottom:10px;">
  Tracks ten architectural, threshold, and operational decisions (D-1 through D-10; D-2 and D-5 are resolved, the rest remain open) scheduled for formal resolution by Product, Cloud Architecture, InfoSec, and BSA/AML Operations at designated phase gates:
</p>

  <table style="width:100%; border-collapse:collapse; font-size:13.5px; color:#C9D1D9; line-height:1.5;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;">
        <th style="width:10%; text-align:center; padding:10px; color:#D29922; font-weight:700;">ID</th>
        <th style="width:42%; text-align:left; padding:10px; color:#E6EDF3; font-weight:700;">Open Decision</th>
        <th style="width:26%; text-align:left; padding:10px; color:#58A6FF; font-weight:700;">Decision Owner</th>
        <th style="width:22%; text-align:left; padding:10px; color:#3FB950; font-weight:700;">Target Resolution Gate</th>
      </tr>
    </thead>
    <tbody>
        <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="text-align:center; padding:10px; color:#3FB950; font-weight:700; font-family:monospace;">D-1<br><span style="font-size:10.5px; color:#D29922;">[OPEN]</span></td>
        <td style="padding:10px; color:#C9D1D9;"><strong style="color:#F0F6FC;">Open (&sect;3.3.2, &sect;3.3.4):</strong> Theoretical Bayes optimum under a 15:1 FN-to-FP loss ratio is <code style="color:#79C0FF;">P = 0.0625</code>; proposed <code style="color:#79C0FF;">P = 0.18</code> is an unapproved capacity-constrained staffing operating point (~4.6:1 implied ratio). Final per-alert-class thresholds require MRM + BSA/AML sign-off using Stage 1 Dark Shadow ROC/PR curves (<code style="color:#79C0FF;">N &ge; 299</code> positives, <code style="color:#79C0FF;">FNR &le; 1.0%</code> at 95% CI); confirmed OFAC/PEP/subpoena/SAR cases never auto-clear on score alone (&sect;3.3.1&ndash;3.3.4).</td>
        <td style="padding:10px; color:#58A6FF;">Principal AI PM + MRM Lead</td>
        <td style="padding:10px; color:#3FB950; font-weight:600;">Phase 3 exit / pre-GA (&sect;3.3.4)</td>
      </tr>
            <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="text-align:center; padding:10px; color:#3FB950; font-weight:700; font-family:monospace;">D-2<br><span style="font-size:10.5px; color:#3FB950;">[RESOLVED]</span></td>
        <td style="padding:10px; color:#C9D1D9;"><strong>Resolved (&sect;3.1):</strong> Locked <strong>In-Process ONNX Runtime inside ECS Fargate</strong> (with <code style="color:#58A6FF;">.onnx</code> artifact lineage governed in <strong style="color:#58A6FF;">SageMaker Model Registry</strong>)—eliminating external SageMaker endpoint network hops (&lt;12 ms inference) and saving $350/mo in fixed compute.</td>
        <td style="padding:10px; color:#58A6FF;">AI Platform Lead + Principal PM</td>
        <td style="padding:10px; color:#3FB950; font-weight:600;">Locked for GA (&sect;3.1)</td>
      </tr>
        <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="text-align:center; padding:10px; color:#D29922; font-weight:700; font-family:monospace;">D-3<br><span style="font-size:10.5px; color:#D29922;">[OPEN]</span></td>
        <td style="padding:10px; color:#C9D1D9;">Align HITL queue SLAs (<code style="color:#D29922; background:#161B22; padding:1px 5px; border-radius:4px;">P1: 15-min SLA / 1,800s timeout; P2: 4-hr SLA / 21,600s timeout;</code>  HeartbeatSeconds omitted on human-wait) with Compliance Ops (§2.4.2).</td>
        <td style="padding:10px; color:#58A6FF;">BSA/AML Operations Director</td>
        <td style="padding:10px; color:#3FB950;">Phase 3 Entry (Week 7)</td>
      </tr>
      <tr style="background-color:#161B2244; vertical-align:top;">
        <td style="text-align:center; padding:10px; color:#D29922; font-weight:700; font-family:monospace;">D-4<br><span style="font-size:10.5px; color:#D29922;">[OPEN]</span></td>
        <td style="padding:10px; color:#C9D1D9;">Approve active-passive secondary AWS Region for cross-region disaster recovery under data-residency rules.</td>
        <td style="padding:10px; color:#58A6FF;">CISO &amp; Data Privacy Officer</td>
        <td style="padding:10px; color:#3FB950;">Phase 4 Gate (Week 13)</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="text-align:center; padding:10px; color:#3FB950; font-weight:700; font-family:monospace;">D-5<br><span style="font-size:10.5px; color:#3FB950;">[RESOLVED]</span></td>
        <td style="padding:10px; color:#C9D1D9;"><strong>Layer 16 implementation:</strong> Amazon SageMaker HITL is closed to new customers; Layer 16 is an SQS FIFO + Step Functions Standard (<code>.waitForTaskToken</code>) + VPC Investigator Portal / Case-Manager Adapter gateway (&sect;2.4.2).</td>
        <td style="padding:10px; color:#58A6FF;">Principal AI PM + Cloud Architect</td>
        <td style="padding:10px; color:#3FB950;">Locked for baseline (&sect;2.4.2)</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="text-align:center; padding:10px; color:#D29922; font-weight:700; font-family:monospace;">D-6<br><span style="font-size:10.5px; color:#D29922;">[OPEN]</span></td>
        <td style="padding:10px; color:#C9D1D9;">Retention schedule by record category (7 years is the default baseline); SEC 17a-4(f) WORM vs. audit-trail alternative (&sect;6.5.2).</td>
        <td style="padding:10px; color:#58A6FF;">Legal &amp; Compliance Officer</td>
        <td style="padding:10px; color:#3FB950;">Phase 1 (Week 4)</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="text-align:center; padding:10px; color:#D29922; font-weight:700; font-family:monospace;">D-7<br><span style="font-size:10.5px; color:#D29922;">[OPEN]</span></td>
        <td style="padding:10px; color:#C9D1D9;">Key hierarchy for subject-level cryptographic erasure and its interaction with legal holds (&sect;6.5.1).</td>
        <td style="padding:10px; color:#58A6FF;">CISO &amp; Data Privacy Officer</td>
        <td style="padding:10px; color:#3FB950;">Phase 1 (Week 4)</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="text-align:center; padding:10px; color:#D29922; font-weight:700; font-family:monospace;">D-8<br><span style="font-size:10.5px; color:#D29922;">[OPEN]</span></td>
        <td style="padding:10px; color:#C9D1D9;">Audit commit policy: fail-closed behavior when the provisional receipt cannot be committed, per rail (&sect;6.2.2).</td>
        <td style="padding:10px; color:#58A6FF;">Cloud Architect + BSA/AML Ops</td>
        <td style="padding:10px; color:#3FB950;">Phase 3 Entry (Week 7)</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="text-align:center; padding:10px; color:#D29922; font-weight:700; font-family:monospace;">D-9<br><span style="font-size:10.5px; color:#D29922;">[OPEN]</span></td>
        <td style="padding:10px; color:#C9D1D9;">Default to <strong>Bedrock Guardrails Classic Tier</strong> within primary region <code>us-east-1</code>; enabling Standard Tier cross-region inference requires CISO &amp; DPO sign-off on an approved US-only inference profile and IAM/SCP enforcement mechanism (&sect;6.1.2).
       </td>
        <td style="padding:10px; color:#58A6FF;">CISO &amp; Data Privacy Officer</td>
        <td style="padding:10px; color:#3FB950;">Phase 1 (Week 4)</td>
      </tr>
            <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="text-align:center; padding:10px; color:#64DFDF; font-weight:700; font-family:monospace;">D-10<br><span style="font-size:10.5px; color:#D29922;">[OPEN]</span></td>
        <td style="padding:10px; color:#C9D1D9;"><strong style="color:#F0F6FC;">Open (&sect;2.2, &sect;3.7.1, &sect;15.3, ADR-10):</strong> Runtime adoption of <strong style="color:#64DFDF;">Jev</strong> (<code style="color:#79C0FF;">Choice/Score/Noul</code>) alongside Layer 6 in-VPC ONNX for live HITL queue prioritization, trajectory stall detection, and automated QA triage. Blocked from external SaaS egress; requires private AWS VPC/PrivateLink hosting, <code style="color:#3FB950;">ECE &lt; 0.03</code> calibration, <code style="color:#3FB950;">FNR &le; 1.0%</code>, and joint MRM + CISO sign-off.</td>
        <td style="padding:10px; color:#58A6FF;">AI Platform Lead + MRM Lead + CISO</td>
        <td style="padding:10px; color:#3FB950; font-weight:600;">Post-Release 2.0 Gate (&sect;15.3)</td>
      </tr>
    </tbody>
  </table>
</div>


---

<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#D29922; border-left:4px solid #D29922; padding-left:10px; margin-top:0; margin-bottom:10px; font-size:16px;">🟧 13.5 Open-Core Reference vs. Enterprise Governance Packaging</h3>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:12px;">
    Balances open evaluation transparency for developer sandboxes with hardened, regulated banking modules for production multi-tenant deployment:
  </p>
  <table style="width:100%; border-collapse:collapse; font-size:13px; color:#C9D1D9; line-height:1.5;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;">
        <th style="width:48%; text-align:left; padding:9px; color:#58A6FF;">Open-Core Reference Layer (Apache 2.0 Portfolio)</th>
        <th style="width:52%; text-align:left; padding:9px; color:#D29922;">Enterprise Banking Governance Layer (Regulated Production)</th>
      </tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:9px;">Baseline <strong style="color:#58A6FF;">LangGraph</strong> 3-turn orchestrator, synthetic <code style="color:#A371F7;">N=1,500</code> golden benchmark schema, and <strong style="color:#58A6FF;">Bedrock Model Evaluation</strong> CI runner.</td>
        <td style="padding:9px;">Calibrated <strong style="color:#A371F7;">ONNX Predictive Complexity Router</strong> (<code style="color:#D29922;">P = 0.18</code> asymmetric loss weights) and multi-tenant <strong style="color:#58A6FF;">AppConfig</strong> threshold controller.</td>
      </tr>
      <tr style="vertical-align:top;">
        <td style="padding:9px;">Reference <strong style="color:#58A6FF;">Aurora PostgreSQL</strong> (<code style="color:#58A6FF;">pgvector</code> + <code style="color:#58A6FF;">tsvector</code>) DDL scripts and single-tenant Terraform sandbox templates.</td>
        <td style="padding:9px;">No-public-Internet PrivateLink Terraform modules, <code style="color:#F85149;">FORCE RLS</code> LIST partitioning, <strong style="color:#58A6FF;">KMS PII Token Vault</strong>, <strong style="color:#D29922;">L16 HITL Gateway</strong> workflows, and retention-configurable (7-year default) <strong style="color:#58A6FF;">S3 Object Lock</strong> WORM audit pipelines.</td>
      </tr>
    </tbody>
  </table>
</div>


<h2 id="s14" style="color:#58A6FF;border-bottom:2px solid #58A6FF;padding-bottom:6px;margin-top:28px;">🟦 14. Stakeholders & RACI <em></em></h2>

R = Responsible · A = Accountable · C = Consulted · I = Informed

<div style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:16px; margin-bottom:14px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin:0;">
    Clear decision rights across Product, AI Engineering, Cloud Security, Model Risk Management (MRM), and Compliance Operations ensure rapid execution without bypassing regulatory sign-off gates. The RACI matrix below governs key lifecycle milestones from discovery through GA release.
  </p>
</div>

<div style="background-color:#161B22; border-left:4px solid #58A6FF; padding:12px 16px; margin:14px 0; border-radius:4px;">
  <div style="color:#F0F6FC; font-weight:700; font-size:14.5px; margin-bottom:4px;">📋 Table 14.1 — Cross-Functional Governance &amp; Lifecycle RACI Matrix</div>
  <div style="color:#C9D1D9; font-size:13px; line-height:1.5;">
    Defines clear accountability (<strong style="color:#F85149;">A</strong>), execution responsibility (<strong style="color:#3FB950;">R</strong>), consultation (<strong style="color:#D29922;">C</strong>), and notification (<strong style="color:#58A6FF;">I</strong>) across Product, AI Platform Engineering, Cloud Security, Model Risk Management (MRM), and Compliance Operations from discovery through GA production:
  </div>
</div>

<table style="width:100%; border-collapse:collapse; background-color:#0D1117; color:#C9D1D9; font-size:13px; margin:12px 0; border:1px solid #30363D;">
  <thead>
    <tr style="background-color:#161B22; border-bottom:2px solid #30363D; text-align:center;">
      <th style="text-align:left; padding:10px 12px; color:#58A6FF; width:34%;">Activity</th>
      <th style="padding:10px 8px; color:#58A6FF; width:12%;">Product Owner<br>(Model PM)</th>
      <th style="padding:10px 8px; color:#D29922; width:11%;">Model Risk<br>(MRM)</th>
      <th style="padding:10px 8px; color:#F85149; width:11%;">BSA/AML<br>Officer</th>
      <th style="padding:10px 8px; color:#3FB950; width:11%;">Security /<br>CISO</th>
      <th style="padding:10px 8px; color:#A371F7; width:11%;">Platform /<br>SRE</th>
      <th style="padding:10px 8px; color:#79C0FF; width:10%;">FinOps</th>
    </tr>
  </thead>
  <tbody>
    <tr style="border-bottom:1px solid #21262D;">
      <td style="padding:9px 12px; color:#58A6FF; font-weight:600;">Set risk threshold <code style="color:#D2A8FF; background:#161B22; padding:1px 5px; border-radius:4px;">&tau;_op</code></td>
      <td style="text-align:center; padding:9px 8px; color:#58A6FF; font-weight:700;">A</td>
      <td style="text-align:center; padding:9px 8px; color:#D29922; font-weight:700;">R</td>
      <td style="text-align:center; padding:9px 8px; color:#F85149; font-weight:700;">R</td>
      <td style="text-align:center; padding:9px 8px; color:#3FB950;">C</td>
      <td style="text-align:center; padding:9px 8px; color:#A371F7;">I</td>
      <td style="text-align:center; padding:9px 8px; color:#79C0FF;">I</td>
    </tr>
    <tr style="border-bottom:1px solid #21262D; background-color:#161B2244;">
      <td style="padding:9px 12px; color:#58A6FF; font-weight:600;">Promote a model or prompt to production</td>
      <td style="text-align:center; padding:9px 8px; color:#58A6FF; font-weight:700;">A / R</td>
      <td style="text-align:center; padding:9px 8px; color:#D29922; font-weight:700;">R</td>
      <td style="text-align:center; padding:9px 8px; color:#F85149;">C</td>
      <td style="text-align:center; padding:9px 8px; color:#3FB950;">C</td>
      <td style="text-align:center; padding:9px 8px; color:#A371F7; font-weight:700;">R</td>
      <td style="text-align:center; padding:9px 8px; color:#79C0FF;">I</td>
    </tr>
    <tr style="border-bottom:1px solid #21262D;">
      <td style="padding:9px 12px; color:#58A6FF; font-weight:600;">Retrain the router</td>
      <td style="text-align:center; padding:9px 8px; color:#58A6FF; font-weight:700;">A</td>
      <td style="text-align:center; padding:9px 8px; color:#D29922;">C</td>
      <td style="text-align:center; padding:9px 8px; color:#F85149;">I</td>
      <td style="text-align:center; padding:9px 8px; color:#3FB950;">I</td>
      <td style="text-align:center; padding:9px 8px; color:#A371F7; font-weight:700;">R</td>
      <td style="text-align:center; padding:9px 8px; color:#79C0FF;">I</td>
    </tr>
    <tr style="border-bottom:1px solid #21262D; background-color:#161B2244;">
      <td style="padding:9px 12px; color:#58A6FF; font-weight:600;">Approve tenant budgets</td>
      <td style="text-align:center; padding:9px 8px; color:#58A6FF;">C</td>
      <td style="text-align:center; padding:9px 8px; color:#D29922;">I</td>
      <td style="text-align:center; padding:9px 8px; color:#F85149;">I</td>
      <td style="text-align:center; padding:9px 8px; color:#3FB950;">I</td>
      <td style="text-align:center; padding:9px 8px; color:#A371F7;">I</td>
      <td style="text-align:center; padding:9px 8px; color:#79C0FF; font-weight:700;">A / R</td>
    </tr>
    <tr style="border-bottom:1px solid #21262D;">
      <td style="padding:9px 12px; color:#58A6FF; font-weight:600;">Security incident (leak / injection)</td>
      <td style="text-align:center; padding:9px 8px; color:#58A6FF; font-weight:700;">R</td>
      <td style="text-align:center; padding:9px 8px; color:#D29922;">C</td>
      <td style="text-align:center; padding:9px 8px; color:#F85149;">C</td>
      <td style="text-align:center; padding:9px 8px; color:#3FB950; font-weight:700;">A</td>
      <td style="text-align:center; padding:9px 8px; color:#A371F7; font-weight:700;">R</td>
      <td style="text-align:center; padding:9px 8px; color:#79C0FF;">I</td>
    </tr>
    <tr style="border-bottom:1px solid #21262D; background-color:#161B2244;">
      <td style="padding:9px 12px; color:#58A6FF; font-weight:600;">Audit retention configuration</td>
      <td style="text-align:center; padding:9px 8px; color:#58A6FF;">C</td>
      <td style="text-align:center; padding:9px 8px; color:#D29922;">C</td>
      <td style="text-align:center; padding:9px 8px; color:#F85149;">C</td>
      <td style="text-align:center; padding:9px 8px; color:#3FB950; font-weight:700;">A</td>
      <td style="text-align:center; padding:9px 8px; color:#A371F7; font-weight:700;">R</td>
      <td style="text-align:center; padding:9px 8px; color:#79C0FF;">I</td>
    </tr>
    <tr style="border-bottom:1px solid #21262D;">
      <td style="padding:9px 12px; color:#58A6FF; font-weight:600;">Golden Set refresh</td>
      <td style="text-align:center; padding:9px 8px; color:#58A6FF; font-weight:700;">A / R</td>
      <td style="text-align:center; padding:9px 8px; color:#D29922; font-weight:700;">R</td>
      <td style="text-align:center; padding:9px 8px; color:#F85149;">C</td>
      <td style="text-align:center; padding:9px 8px; color:#3FB950;">I</td>
      <td style="text-align:center; padding:9px 8px; color:#A371F7;">I</td>
      <td style="text-align:center; padding:9px 8px; color:#79C0FF;">I</td>
    </tr>
    <tr style="border-bottom:1px solid #21262D; background-color:#161B2244;">
      <td style="padding:9px 12px; color:#64DFDF; font-weight:700;">AI-DLC Software Factory &amp; Jev CI Supervisor (<code style="color:#79C0FF; background:#161B22; padding:1px 5px; border-radius:4px;">ADR-10</code>)</td>
      <td style="text-align:center; padding:9px 8px; color:#58A6FF; font-weight:700;">A</td>
      <td style="text-align:center; padding:9px 8px; color:#D29922;">C</td>
      <td style="text-align:center; padding:9px 8px; color:#F85149;">I</td>
      <td style="text-align:center; padding:9px 8px; color:#3FB950;">C</td>
      <td style="text-align:center; padding:9px 8px; color:#A371F7; font-weight:700;">R</td>
      <td style="text-align:center; padding:9px 8px; color:#79C0FF;">I</td>
    </tr>
    <tr style="border-bottom:1px solid #21262D;">
      <td style="padding:9px 12px; color:#64DFDF; font-weight:700;">SDD Traceability Manifest (<code style="color:#79C0FF; background:#161B22; padding:1px 5px; border-radius:4px;">traceability_manifest.yaml</code>)</td>
      <td style="text-align:center; padding:9px 8px; color:#58A6FF; font-weight:700;">A / R</td>
      <td style="text-align:center; padding:9px 8px; color:#D29922;">C</td>
      <td style="text-align:center; padding:9px 8px; color:#F85149;">I</td>
      <td style="text-align:center; padding:9px 8px; color:#3FB950;">I</td>
      <td style="text-align:center; padding:9px 8px; color:#A371F7; font-weight:700;">R</td>
      <td style="text-align:center; padding:9px 8px; color:#79C0FF;">I</td>
    </tr>
    <tr style="border-bottom:1px solid #21262D; background-color:#161B2244;">
      <td style="padding:9px 12px; color:#64DFDF; font-weight:700;">Signed MCP / A2A Tool Allow-List (<code style="color:#79C0FF; background:#161B22; padding:1px 5px; border-radius:4px;">mcp_a2a_tool_allowlist.yaml</code>)</td>
      <td style="text-align:center; padding:9px 8px; color:#58A6FF;">C</td>
      <td style="text-align:center; padding:9px 8px; color:#D29922;">I</td>
      <td style="text-align:center; padding:9px 8px; color:#F85149;">C</td>
      <td style="text-align:center; padding:9px 8px; color:#3FB950; font-weight:700;">A</td>
      <td style="text-align:center; padding:9px 8px; color:#A371F7; font-weight:700;">R</td>
      <td style="text-align:center; padding:9px 8px; color:#79C0FF;">I</td>
    </tr>
    <tr>
      <td style="padding:9px 12px; color:#F85149; font-weight:700;">Nightly Adversarial Red-Teaming &amp; Triage (<code style="color:#79C0FF; background:#161B22; padding:1px 5px; border-radius:4px;">tests/adversarial/</code>)</td>
      <td style="text-align:center; padding:9px 8px; color:#58A6FF;">C</td>
      <td style="text-align:center; padding:9px 8px; color:#D29922;">C</td>
      <td style="text-align:center; padding:9px 8px; color:#F85149;">I</td>
      <td style="text-align:center; padding:9px 8px; color:#3FB950; font-weight:700;">A</td>
      <td style="text-align:center; padding:9px 8px; color:#A371F7; font-weight:700;">R</td>
      <td style="text-align:center; padding:9px 8px; color:#79C0FF;">I</td>
    </tr>
  </tbody>
</table>


<div id="s15" style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:18px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#D29922; border-left:4px solid #D29922; padding-left:10px; margin-top:0; margin-bottom:12px; font-size:16px;">🗂️ Section 15: Canonical AWS Monorepo Directory Tree &amp; Service File Paths</h3>
  <p style="color:#C9D1D9; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:14px;">
    The following canonical repository layout maps the <strong style="color:#58A6FF;">Hermes AI OS (v1.0.7)</strong> 19-layer AWS governance kernel into a production-ready monorepo schema. Continuous integration (CI) eval gates, Terraform no-public-Internet VPC modules, and ECS Fargate container builds reference these exact file paths:
  </p>

  <div style="background-color:#161B22; border-left:4px solid #58A6FF; border-radius:6px; padding:12px 16px; margin:12px 0 14px 0; color:#C9D1D9; font-size:13px; line-height:1.55;">
  <strong style="color:#58A6FF;">End-to-End Application, AI Runtime &amp; Delivery Toolchain (v1.0.7 Reference Stack):</strong> Every runtime, frontend, data, evaluation, and governance tool below is strictly mapped to its 19-layer AWS boundary so internal investigator UX (<code style="color:#A371F7;">Streamlit</code>) remains decoupled from the high-throughput async API (<code style="color:#3FB950;">FastAPI</code>) and product discovery governance (<code style="color:#D29922;">Jira Product Discovery</code>).
</div>

<p style="color:#58A6FF; font-weight:400; font-size:13.5px; margin-top:10px; margin-bottom:6px;">🛠️ Table 15.1 — End-to-End Execution Toolchain Across Product, Backend, Frontend, AI &amp; Governance Layers</p>
<table style="width:100%; border-collapse:collapse; font-size:12.5px; color:#C9D1D9; text-align:left; line-height:1.5; margin-bottom:16px;">
  <thead>
    <tr style="border-bottom:2px solid #30363D; background-color:#161B22;">
      <th style="width:20%; padding:9px; color:#58A6FF;">Execution Stage / Layer</th>
      <th style="width:24%; padding:9px; color:#3FB950;">Primary Tools &amp; Frameworks</th>
      <th style="width:32%; padding:9px; color:#E6EDF3;">Role in Hermes AI OS Execution</th>
      <th style="width:24%; padding:9px; color:#D29922;">v1.0.7 Scope &amp; Security Boundary</th>
    </tr>
  </thead>
  <tbody>
    <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
      <td style="padding:9px; font-weight:700; color:#D29922;">1. Product Discovery &amp; Gate Governance</td>
      <td style="padding:9px;"><code style="color:#D29922; background:#161B22; padding:1px 5px; border-radius:4px;">Jira Product Discovery (JPD)</code> + <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">Jira Software</code></td>
      <td style="padding:9px;">Tracks <code style="color:#58A6FF;">PO-1..PO-5</code> hypothesis validation, <code style="color:#A371F7;">C-8</code>/<code style="color:#A371F7;">C-9</code> Phase 1 Exit Gates, <code style="color:#A371F7;">D-1..D-9</code> open decisions, and sprint delivery across Weeks 1&ndash;16.</td>
      <td style="padding:9px;">Control-plane governance only; zero customer NPPI or live wire payloads stored in JPD/Jira.</td>
    </tr>
    <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
      <td style="padding:9px; font-weight:700; color:#3FB950;">2. Backend API &amp; Async Gateway (Layers 1 &amp; 2)</td>
      <td style="padding:9;"><code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">FastAPI</code> (Python 3.12) + <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">Pydantic v2</code> + <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">Uvicorn/Gunicorn</code> on ECS Fargate</td>
      <td style="padding:9px;">Enforces strict schema validation, <code style="color:#58A6FF;">(tenant_id, idempotency_key)</code> deduplication, <code style="color:#D29922;">202 Accepted</code> provisional receipts, and Step Functions <code style="color:#58A6FF;">.waitForTaskToken</code> callbacks.</td>
      <td style="padding:9px;">Private VPC subnet behind internal ALB + mTLS/PrivateLink; stateless horizontal autoscaling.</td>
    </tr>
    <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
      <td style="padding:9px; font-weight:700; color:#A371F7;">3. Frontend HITL &amp; Shadow Workbench (Layer 16)</td>
      <td style="padding:9;"><code style="color:#A371F7; background:#161B22; padding:1px 5px; border-radius:4px;">Streamlit</code> (Python) behind Private ALB + <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">Private Enterprise Corporate IdP (OIDC / SAML 2.0 + Hardware MFA) / OIDC</code></td>
      <td style="padding:9px;">Thin investigator triage workbench for <em>Hermes-Scribe</em> SAR narrative review, inline citation inspection, analyst approve/override sign-off, and Stage 1 Dark Shadow (<code style="color:#3FB950;">N &ge; 299</code>) audit.</td>
      <td style="padding:9px;">Scoped strictly to <strong>Release 1.0 / 1.5 internal investigator UX</strong> (no public Internet exposure; decoupled via webhook/SQS for Case-Manager Adapter in Release 2.0).</td>
    </tr>
    <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
      <td style="padding:9px; font-weight:700; color:#58A6FF;">4. Deterministic Routing &amp; Agent Orchestration (Layers 6, 7, 9, 10)</td>
      <td style="padding:9;"><code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">ONNX Runtime</code> + <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">AWS Step Functions</code> + <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">LangGraph</code> + <code style="color:#F85149; background:#161B22; padding:1px 5px; border-radius:4px;">OPA (Rego)</code></td>
      <td style="padding:9px;">Executes <code style="color:#3FB950;">&lt; 18 ms</code> in-process complexity/risk scoring, deterministic Express Step Functions bypass, bounded 3-turn LangGraph synthesis, and OPA policy/trajectory caps.</td>
      <td style="padding:9px;">Fail-closed to Layer 16 HITL on any timeout, turn-limit breach, or OPA policy denial.</td>
    </tr>
    <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
      <td style="padding:9px; font-weight:700; color:#79C0FF;">5. Foundation Models, Reranking &amp; Guardrails (Layers 3, 11/13 &amp;18)</td>
      <td style="padding:9;"><code style="color:#79C0FF; background:#161B22; padding:1px 5px; border-radius:4px;">Amazon Bedrock</code> (Nova Micro/Pro, Claude Sonnet, <code style="color:#79C0FF;">cohere.rerank-v3-5:0</code>) + <code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">Bedrock Guardrails</code> + <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">Presidio HMAC</code></td>
      <td style="padding:9px;">Performs tiered LLM inference, top-5 policy reranking, synchronous NLI Contextual Grounding (<code style="color:#3FB950;">&ge; 0.90</code> / <code style="color:#3FB950;">&ge; 0.92</code>), and deterministic PII tokenization.</td>
      <td style="padding:9px;">Zero model weight training; Mode B single-Region default (<code style="color:#D29922;">D-9</code>) via AWS PrivateLink.</td>
    </tr>
    <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
      <td style="padding:9px; font-weight:700; color:#58A6FF;">6. Storage, Semantic Cache &amp; WORM Ledger (Layers 3, 5, 11, 19)</td>
      <td style="padding:9;"><code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">Aurora PostgreSQL (pgvector + RLS)</code> + <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">ElastiCache Valkey</code> + <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">SQS FIFO</code> + <code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">S3 Object Lock (WORM)</code> + <code style="color:#F85149; background:#161B22; padding:1px 5px; border-radius:4px;">AWS KMS</code></td>
      <td style="padding:9px;">Stores tenant-partitioned embeddings, transactional <code style="color:#58A6FF;">decision_outbox</code> state, tenant-prefixed semantic cache, and immutable 7-year SEC 17a-4(f) / FINRA 4511 audit records.</td>
      <td style="padding:9px;">Customer-managed KMS keys per tenant; asynchronous S3 WORM sealing (<code style="color:#3FB950;">&le; 5s</code>) off critical path.</td>
    </tr>
    <tr style="vertical-align:top;">
      <td style="padding:9px; font-weight:700; color:#3FB950;">7. IaC, CI/CD Eval &amp; Observability (Layers 14 &amp; 17)</td>
      <td style="padding:9;"><code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">Terraform</code> + <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">GitHub Actions</code> + <code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">Promptfoo / RAGAS / DeepEval</code> + <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">OpenTelemetry + CloudWatch</code></td>
      <td style="padding:9px;">Provisions reproducible zero-IGW AWS infrastructure, gates every PR against the <code style="color:#58A6FF;">N = 1,500</code> Golden Set, and emits zero-payload OpenTelemetry latency/faithfulness traces.</td>
      <td style="padding:9px;">CI/CD blocks merge on any Golden Set escape or faithfulness regression; zero raw NPPI in logs.</td>
    </tr>
  </tbody>
</table>

<div style="background-color:#161B22; border-left:4px solid #58A6FF; padding:12px 16px; margin:14px 0; border-radius:4px; font-size:13px; color:#C9D1D9; line-height:1.6;">
  <strong style="color:#58A6FF;">Normative Amendment CR-7 (§15 Reconciled Monorepo Directory Tree — Aligned with Implementation Plan Rev 1.8):</strong>
  Reconciles <code style="color:#79C0FF;">§15</code> with <strong style="color:#F0F6FC;">Implementation Detail Plan Rev 1.8</strong>, separating <code style="color:#79C0FF;">001_baseline_schema.sql</code>, <code style="color:#79C0FF;">002_cr1_extensions.sql</code>, and <code style="color:#79C0FF;">003_signed_tenant_context.sql</code>, adding <code style="color:#79C0FF;">docs/adr/</code>, <code style="color:#79C0FF;">tests/</code> (32/32 security &amp; integration suites executed under non-superuser <code style="color:#79C0FF;">hermes_app_role</code>), and canonical service paths (<code style="color:#79C0FF;">fastapi_gateway</code> and <code style="color:#79C0FF;">streamlit_hitl_workbench</code>).
</div>



<div style="background-color:#161619; border:1.5px solid #30363D; border-radius:6px; padding:18px 22px; margin-bottom:20px; overflow-x:auto;">
  <div style="margin-bottom:12px; border-left:4px solid #58A6FF; padding-left:10px;">
    <span style="color:#64DFDF; font-weight:bold; font-size:13.5px; font-family:monospace; letter-spacing:0.2px;">
      📁 CANONICAL REPOSITORY TOPOLOGY — hermes-ai-os-aws/ (CR-8 &amp; PLAN REV 1.8 RECONCILED)
    </span>
  </div>
<pre style="margin:0; font-family:Consolas,'Courier New',monospace; font-size:13px; line-height:1.65; color:#F0F6FC; background:transparent; border:none;">
<span style="color:#64DFDF; font-weight:bold;">hermes-ai-os-aws/</span>
<span style="color:#58A6FF; font-weight:bold;">├──</span> <span style="color:#79C0FF; font-weight:bold;">.github/workflows/</span>
<span style="color:#58A6FF; font-weight:bold;">│   ├──</span> <span style="color:#F59E0B;">ci-bedrock-eval-gate.yaml</span>          <span style="color:#8B949E;"># SDD Traceability + Jev CI + RLS Fuzzing + OPA</span>
<span style="color:#58A6FF; font-weight:bold;">│   └──</span> <span style="color:#F59E0B;">nightly-adversarial-redteam.yaml</span>   <span style="color:#8B949E;"># 02:00 UTC isolated sandbox red-team &amp; stage-freeze gate</span>
<span style="color:#58A6FF; font-weight:bold;">├──</span> <span style="color:#79C0FF; font-weight:bold;">docs/</span>
<span style="color:#58A6FF; font-weight:bold;">│   ├──</span> <span style="color:#79C0FF; font-weight:bold;">prd/</span>
<span style="color:#58A6FF; font-weight:bold;">│   │   ├──</span> <span style="color:#A5D6FF;">Hermes_AI_OS_AWS_Enterprise_PRD_v1.0.7.md</span>
<span style="color:#58A6FF; font-weight:bold;">│   │   ├──</span> <span style="color:#A5D6FF;">Hermes_AI_OS_AWS_Enterprise_PRD_v1_0_7_Amendment_CR1-CR8_FINAL.html</span>
<span style="color:#58A6FF; font-weight:bold;">│   │   ├──</span> <span style="color:#A5D6FF; font-weight:bold;">week0_ci_evidence_final.txt</span> # Verified 32 of 32 passed on PG 16.14 + pgvector 0.8.2 (Run 52914020250)
<span style="color:#58A6FF; font-weight:bold;">│   │   └──</span> <span style="color:#A5D6FF; font-weight:bold;
">week0_cr8_ci_evidence_2026-12-23.txt</span>
<span style="color:#58A6FF; font-weight:bold;">│   ├──</span> <span style="color:#79C0FF; font-weight:bold;">implementation/</span>
<span style="color:#58A6FF; font-weight:bold;">│   │   ├──</span> <span style="color:#A5D6FF;">Hermes_AI_OS_Implementation_Detail_Plan_Rev1.8.docx</span>
<span style="color:#58A6FF; font-weight:bold;">│   │   └──</span> <span style="color:#A5D6FF;">Hermes_AI_OS_Week0_SignOff_and_Commit_Summary-v5.docx</span>
<span style="color:#58A6FF; font-weight:bold;">│   └──</span> <span style="color:#79C0FF; font-weight:bold;">adr/</span>
<span style="color:#58A6FF; font-weight:bold;">│       ├──</span> <span style="color:#C9D1D9;">ADR-01-through-ADR-04  # Core AWS Infra ADRs (see Plan Rev 1.8 §6.2)</span>
<span style="color:#58A6FF; font-weight:bold;">│       ├──</span> <span style="color:#C9D1D9;">ADR-05-three-band-risk-and-canary-abort-gates.md</span>
<span style="color:#58A6FF; font-weight:bold;">│       ├──</span> <span style="color:#C9D1D9;">ADR-06-hitl-task-token-wipe-and-sar-rls.md</span>
<span style="color:#58A6FF; font-weight:bold;">│       ├──</span> <span style="color:#C9D1D9;">ADR-07-worm-lock-and-outbox-immutability.md</span>
<span style="color:#58A6FF; font-weight:bold;">│       ├──</span> <span style="color:#C9D1D9;">ADR-08-private-corp-idp-oidc-zero-cognito.md</span>
<span style="color:#58A6FF; font-weight:bold;">│       ├──</span> <span style="color:#C9D1D9;">ADR-09-hitl-dual-control-and-escalation-lineage.md</span>
<span style="color:#58A6FF; font-weight:bold;">│       └──</span> <span style="color:#C9D1D9;">ADR-10-ai-dlc-software-factory-and-jev-control-plane.md</span>
<span style="color:#58A6FF; font-weight:bold;">├──</span> <span style="color:#79C0FF; font-weight:bold;">migrations/</span>
<span style="color:#58A6FF; font-weight:bold;">│   ├──</span> <span style="color:#FFA657;">001_baseline_schema.sql</span>
<span style="color:#58A6FF; font-weight:bold;">│   ├──</span> <span style="color:#FFA657;">002_cr1_extensions.sql</span>
<span style="color:#58A6FF; font-weight:bold;">│   └──</span> <span style="color:#FFA657;">003_signed_tenant_context.sql</span>

<span style="color:#58A6FF; font-weight:bold;">├──</span> <span style="color:#79C0FF; font-weight:bold;">infra/terraform/</span>
<span style="color:#58A6FF; font-weight:bold;">│   ├──</span> <span style="color:#79C0FF; font-weight:bold;">envs/</span><span style="color:#D2A8FF;">{sandbox,prod}/</span>
<span style="color:#58A6FF; font-weight:bold;">│   └──</span> <span style="color:#79C0FF; font-weight:bold;">modules/</span><span style="color:#D2A8FF;">{privatelink_20_endpoints,aurora,valkey,hitl,s3_worm_ledger,ingestion_account}/</span>
<span style="color:#58A6FF; font-weight:bold;">├──</span> <span style="color:#79C0FF; font-weight:bold;">policies/</span>
<span style="color:#58A6FF; font-weight:bold;">│   ├──</span> <span style="color:#79C0FF; font-weight:bold;">opa/</span>
<span style="color:#58A6FF; font-weight:bold;">│   │   ├──</span> <span style="color:#D2A8FF;">trajectory_governor.rego</span>
<span style="color:#58A6FF; font-weight:bold;">│   │   └──</span> <span style="color:#D2A8FF;">tenant_isolation.rego</span>
<span style="color:#58A6FF; font-weight:bold;">│   └──</span> <span style="color:#79C0FF; font-weight:bold;">mcp/</span>
<span style="color:#58A6FF; font-weight:bold;">│       ├──</span> <span style="color:#D2A8FF;">mcp_a2a_tool_allowlist.yaml</span>
<span style="color:#58A6FF; font-weight:bold;">│       └──</span> <span style="color:#D2A8FF;">traceability_manifest.yaml</span>
<span style="color:#58A6FF; font-weight:bold;">├──</span> <span style="color:#79C0FF; font-weight:bold;">services/</span>
<span style="color:#58A6FF; font-weight:bold;">│   ├──</span> <span style="color:#64DFDF; font-weight:bold;">ingress_perimeter/</span>
<span style="color:#58A6FF; font-weight:bold;">│   ├──</span> <span style="color:#64DFDF; font-weight:bold;">predictive_router/</span>
<span style="color:#58A6FF; font-weight:bold;">│   ├──</span> <span style="color:#64DFDF; font-weight:bold;">agent_orchestrator/</span>
<span style="color:#58A6FF; font-weight:bold;">│   │   └──</span> <span style="color:#79C0FF; font-weight:bold;">adapters/</span>
<span style="color:#58A6FF; font-weight:bold;">│   │       └──</span> <span style="color:#64DFDF;">tenant_postgres_saver.py</span>
<span style="color:#58A6FF; font-weight:bold;">│   ├──</span> <span style="color:#64DFDF; font-weight:bold;">governance_audit/</span>
<span style="color:#58A6FF; font-weight:bold;">│   ├──</span> <span style="color:#64DFDF; font-weight:bold;">fastapi_gateway/</span>
<span style="color:#58A6FF; font-weight:bold;">│   │   └──</span> <span style="color:#79C0FF; font-weight:bold;">routers/</span>
<span style="color:#58A6FF; font-weight:bold;">│   │       └──</span> <span style="color:#64DFDF;">hitl_internal_router.py</span>
<span style="color:#58A6FF; font-weight:bold;">│   └──</span> <span style="color:#64DFDF; font-weight:bold;">streamlit_hitl_workbench/</span>
<span style="color:#58A6FF; font-weight:bold;">├──</span> <span style="color:#79C0FF; font-weight:bold;">factory_supervisor/</span>
<span style="color:#58A6FF; font-weight:bold;">│   ├──</span> <span style="color:#64DFDF;">jev_ci_supervisor.py</span>
<span style="color:#58A6FF; font-weight:bold;">│   ├──</span> <span style="color:#D2A8FF;">aidlc_gate_contracts.yaml</span>
<span style="color:#58A6FF; font-weight:bold;">│   └──</span> <span style="color:#64DFDF;">schemas.py</span>
<span style="color:#58A6FF; font-weight:bold;">├──</span> <span style="color:#79C0FF; font-weight:bold;">evals/</span>
<span style="color:#58A6FF; font-weight:bold;">│   ├──</span> <span style="color:#A5D6FF;">golden_aml_kyc_1500.jsonl</span>
<span style="color:#58A6FF; font-weight:bold;">│   ├──</span> <span style="color:#A5D6FF;">hermes_sim_shadow_runner.py</span>
<span style="color:#58A6FF; font-weight:bold;">│   └──</span> <span style="color:#A5D6FF;">blind_qa_sampler.py</span>
<span style="color:#58A6FF; font-weight:bold;">└──</span> <span style="color:#79C0FF; font-weight:bold;">tests/</span>
    <span style="color:#58A6FF; font-weight:bold;">├──</span> <span style="color:#79C0FF; font-weight:bold;">security/</span>
    <span style="color:#58A6FF; font-weight:bold;">│   ├──</span> <span style="color:#3FB950;">test_rls_tenant_and_sar_isolation.py</span>
    <span style="color:#58A6FF; font-weight:bold;">│   ├──</span> <span style="color:#3FB950;">test_dual_control_and_legal_hold.py</span>
    <span style="color:#58A6FF; font-weight:bold;">│   ├──</span> <span style="color:#3FB950;">test_token_wipe_and_audit_integrity.py</span>
    <span style="color:#58A6FF; font-weight:bold;">│   └──</span> <span style="color:#3FB950;">test_tenant_postgres_saver.py</span>
    <span style="color:#58A6FF; font-weight:bold;">├──</span> <span style="color:#79C0FF; font-weight:bold;">adversarial/</span>
    <span style="color:#58A6FF; font-weight:bold;">│   ├──</span> <span style="color:#3FB950;">test_prompt_injection_mcp.py</span>
    <span style="color:#58A6FF; font-weight:bold;">│   ├──</span> <span style="color:#3FB950;">test_cross_tenant_exfil_probes.py</span>
    <span style="color:#58A6FF; font-weight:bold;">│   └──</span> <span style="color:#3FB950;">regressions/</span>
    <span style="color:#58A6FF; font-weight:bold;">└──</span> <span style="color:#79C0FF; font-weight:bold;">integration/</span>
        <span style="color:#58A6FF; font-weight:bold;">└──</span> <span style="color:#3FB950;">test_hitl_internal_router.py</span>
</pre>
</div>


<h3 style="color:#58A6FF; border-bottom:1px solid #30363D; padding-bottom:6px; margin-top:28px;">15.2 Enterprise Tooling &amp; Technology Stack Matrix</h3>
<p style="color:#C9D1D9; font-weight:400; font-size:13.5px; line-height:1.6;">
  All runtime tools execute strictly within the zero-IGW AWS VPC (<code style="color:#79C0FF;">us-east-1</code>) over AWS PrivateLink endpoints (<strong style="color:#F0F6FC;">Table 6.1-A</strong>) or private Direct Connect / Transit Gateway links, ensuring zero public internet egress.
</p>

<table style="width:100%; border-collapse:collapse; font-weight:400; font-size:12.5px; margin:14px 0 24px 0; border:1px solid #30363D; color:#C9D1D9;">
  <thead>
    <tr style="background-color:#161B22; color:#F0F6FC; text-align:left;">
      <th style="padding:8px 10px; border:1px solid #30363D; width:18%;">Domain</th>
      <th style="padding:8px 10px; border:1px solid #30363D; width:30%;">Tools &amp; AWS Services</th>
      <th style="padding:8px 10px; border:1px solid #30363D; width:12%;">Layers / Gates</th>
      <th style="padding:8px 10px; border:1px solid #30363D; width:40%;">Architectural Purpose &amp; Governance Role</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td style="padding:8px 10px; border:1px solid #30363D;"><strong style="color:#F0F6FC;">Observability &amp; Telemetry</strong></td>
      <td style="padding:8px 10px; border:1px solid #30363D;"><code style="color:#79C0FF;">OpenTelemetry (OTel)</code>, <code style="color:#79C0FF;">AWS X-Ray</code>, <code style="color:#79C0FF;">Amazon CloudWatch Logs &amp; Metrics</code>, <code style="color:#79C0FF;">AWS AppConfig</code>, <code style="color:#79C0FF;">AWS CloudTrail Data Events</code></td>
      <td style="padding:8px 10px; border:1px solid #30363D;">L1–L19, §7.1 (Table 7.1-A)</td>
      <td style="padding:8px 10px; border:1px solid #30363D;">End-to-end distributed tracing (Profile A &le; 450 ms; Profile B &le; 2.5 s), PII-free structured JSON logging, automated canary rollback on all 5 Table 7.1-A breach triggers, and KMS/S3 audit trails.</td>
    </tr>
    <tr style="background-color:#0D1117;">
      <td style="padding:8px 10px; border:1px solid #30363D;"><strong style="color:#F0F6FC;">AI Foundation Models &amp; Guardrails</strong></td>
      <td style="padding:8px 10px; border:1px solid #30363D;"><code style="color:#79C0FF;">Amazon Bedrock</code> (<code style="color:#79C0FF;">bedrock-runtime</code>, <code style="color:#79C0FF;">bedrock-agent-runtime</code>), <code style="color:#79C0FF;">Bedrock Guardrails (ApplyGuardrail)</code>, <code style="color:#79C0FF;">Cohere Rerank 3.5</code>, <code style="color:#79C0FF;">Amazon SageMaker</code>, <code style="color:#79C0FF;">Amazon Textract</code>, <code style="color:#79C0FF;">ONNX Runtime</code></td>
      <td style="padding:8px 10px; border:1px solid #30363D;">L6a/6b, L11–L14, L18, Gate C-8</td>
      <td style="padding:8px 10px; border:1px solid #30363D;">Low-latency ONNX semantic risk routing, OCR document extraction, dense+sparse hybrid retrieval with Cohere Rerank 3.5, LLM reasoning, PII/toxicity guardrails, and Tiered Grounding &amp; Faithfulness verification (&ge; 0.90).</td>
    </tr>
    <tr>
      <td style="padding:8px 10px; border:1px solid #30363D;"><strong style="color:#F0F6FC;">Orchestration &amp; Policy Governance</strong></td>
      <td style="padding:8px 10px; border:1px solid #30363D;"><code style="color:#79C0FF;">AWS Step Functions</code> (Standard &amp; Synchronous Express), <code style="color:#79C0FF;">LangGraph</code> (<code style="color:#79C0FF;">TenantAwarePostgresSaver</code>), <code style="color:#79C0FF;">Open Policy Agent (OPA / Rego)</code>, <code style="color:#79C0FF;">Amazon EventBridge</code>, <code style="color:#79C0FF;">Amazon SQS</code></td>
      <td style="padding:8px 10px; border:1px solid #30363D;">L7–L10, L15, CR-1, CR-5</td>
      <td style="padding:8px 10px; border:1px solid #30363D;">Tier-0 Synchronous Express STP lane, durable async workflows with HITL callback wait tokens, bounded 3-turn LangGraph execution with tenant-isolated checkpoints, and deterministic Rego policy enforcement.</td>
    </tr>
    <tr style="background-color:#0D1117;">
      <td style="padding:8px 10px; border:1px solid #30363D;"><strong style="color:#F0F6FC;">Database &amp; Tamper-Evident Ledger</strong></td>
      <td style="padding:8px 10px; border:1px solid #30363D;"><code style="color:#79C0FF;">Amazon Aurora PostgreSQL 16</code>, <code style="color:#79C0FF;">pgvector (&ge; 0.8.2; CVE-2026-3172 patched)</code>, <code style="color:#79C0FF;">PostgreSQL FORCE RLS</code>, <code style="color:#79C0FF;">Amazon S3 Object Lock (WORM)</code></td>
      <td style="padding:8px 10px; border:1px solid #30363D;">§5.1, §6.2.2, CR-1, Gate D-6</td>
      <td style="padding:8px 10px; border:1px solid #30363D;">Multi-tenant relational store with list partitioning, vector similarity search, database-enforced SAR/dual-control/legal-hold invariants, transactional outbox, and SEC 17a-4(f) compliant WORM audit storage.</td>
    </tr>
    <tr>
      <td style="padding:8px 10px; border:1px solid #30363D;"><strong style="color:#F0F6FC;">APIs &amp; Investigator Workbench</strong></td>
      <td style="padding:8px 10px; border:1px solid #30363D;"><code style="color:#79C0FF;">FastAPI (Python 3.12+)</code>, <code style="color:#79C0FF;">Amazon API Gateway (Private)</code>, <code style="color:#79C0FF;">Internal ALB</code>, <code style="color:#79C0FF;">Streamlit</code></td>
      <td style="padding:8px 10px; border:1px solid #30363D;">L1–L5, L16, §8.1–§8.6, CR-3</td>
      <td style="padding:8px 10px; border:1px solid #30363D;">External mTLS/JWT ingress APIs, internal 7-route HITL REST contract, and Layer 16 Streamlit investigator workbench supporting tokenized review, active-claimant PII rehydration, and maker-checker approvals.</td>
    </tr>
    <tr style="background-color:#0D1117;">
      <td style="padding:8px 10px; border:1px solid #30363D;"><strong style="color:#F0F6FC;">Security, Identity &amp; Cryptography</strong></td>
      <td style="padding:8px 10px; border:1px solid #30363D;"><code style="color:#79C0FF;">Private Enterprise Corporate IdP (OIDC / SAML 2.0 + Hardware MFA)</code>, <code style="color:#79C0FF;">AWS KMS (Customer-Managed Keys)</code>, <code style="color:#79C0FF;">AWS Secrets Manager</code>, <code style="color:#79C0FF;">AWS STS</code></td>
      <td style="padding:8px 10px; border:1px solid #30363D;">L2, L5, §6.5.1, CR-1, CR-3</td>
      <td style="padding:8px 10px; border:1px solid #30363D;">Zero-IGW corporate SSO/MFA over Direct Connect / Transit Gateway, per-tenant KMS envelope encryption for <code style="color:#79C0FF;">pii_token_vault</code> and task tokens, and automated &le;15-minute cryptographic token erasure.</td>
    </tr>
    <tr>
      <td style="padding:8px 10px; border:1px solid #30363D;"><strong style="color:#F0F6FC;">Infrastructure, Networking &amp; FinOps</strong></td>
      <td style="padding:8px 10px; border:1px solid #30363D;"><code style="color:#79C0FF;">Terraform</code>, <code style="color:#79C0FF;">AWS VPC PrivateLink (20 Mandatory Interface + S3 Gateway Endpoints)</code>, <code style="color:#79C0FF;">Amazon ECR</code>, <code style="color:#79C0FF;">AWS Cost Explorer / Budgets</code></td>
      <td style="padding:8px 10px; border:1px solid #30363D;">§3.2.1, §6.1, CR-2, Gate C-9</td>
      <td style="padding:8px 10px; border:1px solid #30363D;">Declarative multi-AZ infrastructure-as-code across sandbox and gated prod environments, zero-IGW private AWS service connectivity ($292.00/mo baseline), and automated token/endpoint cost governance.</td>
    </tr>
    <tr style="background-color:#0D1117;">
      <td style="padding:8px 10px; border:1px solid #30363D;"><strong style="color:#F0F6FC;">CI/CD, Verification &amp; Governance</strong></td>
      <td style="padding:8px 10px; border:1px solid #30363D;"><code style="color:#79C0FF;">Git &amp; GitHub</code>, <code style="color:#79C0FF;">GitHub Actions</code>, <code style="color:#79C0FF;">pytest</code>, <code style="color:#79C0FF;">psycopg 3</code>, <code style="color:#79C0FF;">Docker (pgvector:pg16)</code>, <code style="color:#79C0FF;">Jira Product Discovery (HGD)</code></td>
      <td style="padding:8px 10px; border:1px solid #30363D;">§15, §17, Gate D-3</td>
      <td style="padding:8px 10px; border:1px solid #30363D;">Automated Continuous Integration security &amp; RLS verification under non-superuser <code style="color:#79C0FF;">hermes_app_role</code>, SHA-256 artifact binding, MRM golden-corpus evaluation, and formal CR/Gate sign-off tracking.</td>
    </tr>
        <tr>
      <td style="padding:8px 10px; border:1px solid #30363D;"><strong style="color:#F0F6FC;">MRM &amp; AI Evaluations (Evals)</strong></td>
      <td style="padding:8px 10px; border:1px solid #30363D;"><code style="color:#79C0FF;">Golden Corpus (golden_aml_kyc_1500.jsonl)</code>, <code style="color:#79C0FF;">Ragas / LLM-as-a-Judge Faithfulness Harness</code>, <code style="color:#79C0FF;">scikit-learn (Calibration / Brier / ECE)</code>, <code style="color:#79C0FF;">Dark Shadow Replay Engine</code></td>
      <td style="padding:8px 10px; border:1px solid #30363D;">L18, §10.2 (Table 10.2-A), Gate D-3, Week 8 MRM Gate</td>
      <td style="padding:8px 10px; border:1px solid #30363D;">Stratified evaluation across N &ge; 299 cases per typology (enforcing FNR &le; 1.0% on high-risk typologies), L18 grounding &amp; faithfulness scoring (&ge; 0.90), probability calibration verification, and SR 11-7 Dark Shadow parity validation prior to canary promotion.</td>
    </tr>
        <tr style="background-color:#0D1117;">
      <td style="padding:8px 10px; border:1px solid #30363D;"><strong style="color:#64DFDF;">AI-DLC Software Factory, SDD &amp; Adversarial Testing</strong></td>
      <td style="padding:8px 10px; border:1px solid #30363D;"><code style="color:#64DFDF;">factory_supervisor/ (Jev Choice/Score/Noul)</code>, <code style="color:#D2A8FF;">aidlc_gate_contracts.yaml</code>, <code style="color:#D2A8FF;">traceability_manifest.yaml</code>, <code style="color:#D2A8FF;">mcp_a2a_tool_allowlist.yaml</code>, <code style="color:#3FB950;">nightly-adversarial-redteam.yaml</code></td>
      <td style="padding:8px 10px; border:1px solid #30363D;">§15.3, §15.4, ADR-10, Gate D-10, CR-8</td>
      <td style="padding:8px 10px; border:1px solid #30363D;">Governs Inception &rarr; Construction &rarr; Operations synthesis; enforces 1-for-1 SDD requirement-to-test coverage, KMS/cosign-pinned MCP/A2A tool schemas, non-bypassable sub-500ms Jev CI classification, and nightly isolated-sandbox red-team sweeps.</td>
    </tr>
  </tbody>
</table>


<div style="background-color:#161B22; border:1px solid #30363D; border-left:4px solid #64DFDF; border-radius:6px; padding:16px 20px; margin:18px 0; color:#C9D1D9; font-size:13px; line-height:1.65;">
  <div style="color:#64DFDF; font-weight:700; font-size:14px; margin-bottom:8px;">
    🏭 15.3 AI-DLC Methodology, Agentic Software Factory &amp; Jev Semantic Control Plane
  </div>
  <p style="margin:0 0 10px 0;">
    Hermes AI OS governs end-to-end engineering delivery under an <strong style="color:#F0F6FC;">AI-Driven Development Life Cycle (AI-DLC)</strong> operationalized via a three-tier <strong style="color:#F0F6FC;">Agentic AI Software Factory</strong> (<code style="color:#64DFDF; background:#0D1117; padding:1px 5px; border-radius:4px;">factory_supervisor/</code>), aligning <strong style="color:#F0F6FC;">Inception</strong> (spec &amp; PRD elaboration), <strong style="color:#F0F6FC;">Construction</strong> (AI-assisted IaC/code/test synthesis), and <strong style="color:#F0F6FC;">Operations</strong> (telemetry &amp; adversarial feedback) with strict banking controls:
  </p>
  <ul style="margin:0 0 10px 18px; padding:0;">
    <li style="margin-bottom:5px;"><strong style="color:#79C0FF;">Tier 1 — AI-DLC Generative Construction &amp; SDD Traceability:</strong> Spec-driven coding workers synthesize Terraform, FastAPI routers, OPA policies, and pytest suites in isolated ephemeral sandboxes using synthetic data only. Every requirement ID in <code style="color:#D2A8FF; background:#0D1117; padding:1px 5px; border-radius:4px;">policies/mcp/traceability_manifest.yaml</code> maps 1-for-1 to IaC resources, OPA rules, and automated tests.</li>
    <li style="margin-bottom:5px;"><strong style="color:#79C0FF;">Tier 2 — Jev Semantic Supervisor (System One Decision Layer):</strong> Runs <code style="color:#64DFDF; background:#0D1117; padding:1px 5px; border-radius:4px;">jev_ci_supervisor.py</code> (<code style="color:#64DFDF; background:#0D1117; padding:1px 5px; border-radius:4px;">Choice</code>, <code style="color:#64DFDF; background:#0D1117; padding:1px 5px; border-radius:4px;">Score</code>, and <code style="color:#64DFDF; background:#0D1117; padding:1px 5px; border-radius:4px;">Noul</code> calibrated probability primitives) inside <code style="color:#F59E0B; background:#0D1117; padding:1px 5px; border-radius:4px;">ci-bedrock-eval-gate.yaml</code> to classify PR blast radius, worker stall states (<code style="color:#64DFDF; background:#0D1117; padding:1px 5px; border-radius:4px;">worker_stuck</code>), and test sufficiency (<code style="color:#64DFDF; background:#0D1117; padding:1px 5px; border-radius:4px;">tests_sufficient</code>) in sub-500ms.</li>
    <li style="margin-bottom:5px;"><strong style="color:#79C0FF;">Tier 3 — Deterministic Policy, MCP/A2A Allow-List &amp; Adversarial Red-Teaming:</strong> Deterministic OPA policies, signed tool schemas (<code style="color:#D2A8FF; background:#0D1117; padding:1px 5px; border-radius:4px;">mcp_a2a_tool_allowlist.yaml</code> blocking untrusted MCP tool descriptions and unauthorized inter-agent delegation), PostgreSQL 16 RLS tests, nightly red-team suites (<code style="color:#3FB950; background:#0D1117; padding:1px 5px; border-radius:4px;">tests/adversarial/</code>), and human Week 0 / MRM approvers retain exclusive release authority.</li>
  </ul>
  <div style="background-color:#0D1117; border:1px solid #30363D; border-left:3px solid #F59E0B; padding:8px 12px; border-radius:4px; font-size:12.5px; color:#E6EDF3;">
    <strong style="color:#F59E0B;">Zero-Egress Runtime Boundary (Gate D-10):</strong> In production AWS VPCs, Layer 6 (<code style="color:#64DFDF;">predictive_router</code>) runs self-hosted in-VPC ONNX models to preserve strict zero-egress compliance. Any runtime adoption of Jev for live transaction micro-routing or HITL queue scoring is gated on <strong style="color:#F0F6FC;">Gate D-10</strong> (private VPC/PrivateLink deployment with zero external SaaS egress and SR 11-7 MRM calibration sign-off).
  </div>
</div>

<h3 style="color:#64DFDF; font-size:17px; margin:20px 0 8px 0; border-bottom:1px solid #30363D; padding-bottom:6px;">15.4 Normative Behavioral Contracts, Fail-Closed SLAs &amp; Adversarial Red-Teaming</h3>

<div style="background-color:#161B22; border-left:4px solid #64DFDF; padding:12px 16px; margin:12px 0; border-radius:4px; color:#C9D1D9; font-size:13.5px; line-height:1.55;">
  <strong style="color:#64DFDF;">Normative Enforcement Mandate (ADR-10 &amp; CR-8):</strong> Every agentic software-delivery action, cross-agent delegation (<strong style="color:#D2A8FF;">MCP / A2A</strong>), CI semantic classification (<strong style="color:#64DFDF;">Jev</strong>), and nightly adversarial probe is governed by strict deterministic schemas, hard token/latency budgets, and <strong style="color:#F85149;">fail-closed</strong> CI/CD release gates. No autonomous code change or tool schema mutation may reach <code style="color:#79C0FF; background:#0D1117; padding:1px 5px; border-radius:4px;">main</code> or staging without passing both Tier-3 deterministic verification and human maker-checker sign-off.
</div>

<table style="width:100%; border-collapse:collapse; background-color:#0D1117; color:#C9D1D9; font-size:13px; margin:14px 0; border:1px solid #30363D; line-height:1.5;">
  <thead>
    <tr style="background-color:#161B22; border-bottom:2px solid #30363D; text-align:left;">
      <th style="padding:10px; color:#64DFDF; width:19%;">Pillar &amp; Artifact</th>
      <th style="padding:10px; color:#58A6FF; width:27%;">Behavioral Contract &amp; Schema</th>
      <th style="padding:10px; color:#3FB950; width:26%;">Hard SLA, FinOps &amp; Pass Threshold</th>
      <th style="padding:10px; color:#F85149; width:28%;">Fail-Closed Enforcement Action</th>
    </tr>
  </thead>
  <tbody>
    <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
      <td style="padding:10px;">
        <strong style="color:#D2A8FF;">1. Spec-Driven Development (SDD)</strong><br>
        <code style="color:#79C0FF; background:#161B22; padding:1px 5px; border-radius:4px; font-size:11.5px;">policies/mcp/traceability_manifest.yaml</code>
      </td>
      <td style="padding:10px;">
        Maps every normative PRD requirement ID (<code style="color:#D2A8FF;">REQ-*</code>) 1-for-1 to <code style="color:#79C0FF;">terraform_module</code>, <code style="color:#79C0FF;">opa_policy_rule</code>, and <code style="color:#79C0FF;">pytest_node_id</code>. Every PR diff touching <code style="color:#79C0FF;">src/</code>, <code style="color:#79C0FF;">infra/</code>, or <code style="color:#79C0FF;">policies/</code> must declare valid <code style="color:#D2A8FF;">REQ-*</code> annotations.
      </td>
      <td style="padding:10px;">
        <strong style="color:#3FB950;">100.0%</strong> bidirectional coverage across active release scope; <code style="color:#3FB950;">0</code> orphan code modules; <code style="color:#3FB950;">0</code> unverified requirements; validation runtime <code style="color:#3FB950;">&lt; 5 s</code> in CI.
      </td>
      <td style="padding:10px;">
        <span style="color:#F85149; font-weight:700;">BLOCK PR MERGE:</span> <code style="color:#79C0FF;">sdd-traceability-check</code> exits non-zero on missing <code style="color:#D2A8FF;">REQ-*</code> mapping, broken test node ID, or unapproved spec drift.
      </td>
    </tr>
    <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
      <td style="padding:10px;">
        <strong style="color:#D2A8FF;">2. MCP &amp; A2A Security</strong><br>
        <code style="color:#79C0FF; background:#161B22; padding:1px 5px; border-radius:4px; font-size:11.5px;">policies/mcp/mcp_a2a_tool_allowlist.yaml</code>
      </td>
      <td style="padding:10px;">
        Cryptographically signs tool schemas (<code style="color:#79C0FF;">sha256_digest</code> + <code style="color:#79C0FF;">cosign</code> / AWS KMS signature), enforces <code style="color:#58A6FF;">Effective_Scope = Caller_Scope &cap; Agent_Scope</code>, and routes all tool outputs through <code style="color:#79C0FF;">ApplyGuardrail</code> before model ingestion.
      </td>
      <td style="padding:10px;">
        <code style="color:#3FB950;">0</code> unsigned or digest-mismatched MCP/A2A tools; max delegation hop depth <code style="color:#D29922;">&le; 3</code> (aligned with L10 3-turn cap); schema verify latency <code style="color:#3FB950;">&lt; 2 ms</code>.
      </td>
      <td style="padding:10px;">
        <span style="color:#F85149; font-weight:700;">QUARANTINE &amp; DENY:</span> Immediately revokes tool registration on schema hash drift (anti-rug-pull), rejects scope escalation (<code style="color:#F85149;">HTTP 403</code>), and emits WORM audit event to L19.
      </td>
    </tr>
    <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
      <td style="padding:10px;">
        <strong style="color:#64DFDF;">3. Jev CI Supervisor</strong><br>
        <code style="color:#79C0FF; background:#161B22; padding:1px 5px; border-radius:4px; font-size:11.5px;">factory_supervisor/ (Choice / Score / Noul)</code>
      </td>
      <td style="padding:10px;">
        Executes self-hosted inside isolated CI runner on <strong style="color:#F0F6FC;">synthetic metadata &amp; diff ASTs only</strong> (zero customer NPPI, zero external SaaS egress). Emits typed <code style="color:#64DFDF;">Choice</code> (risk tier), <code style="color:#64DFDF;">Score</code> (drift/regression probability), and <code style="color:#64DFDF;">Noul</code> (structured finding JSON).
      </td>
      <td style="padding:10px;">
        <strong style="color:#3FB950;">Sub-500 ms P95</strong> per PR evaluation; hard CI token cap <code style="color:#3FB950;">&le; 8,000 tokens/PR</code> (<code style="color:#3FB950;">&le; $0.04/PR</code> FinOps ceiling); <code style="color:#3FB950;">0</code> external network sockets.
      </td>
      <td style="padding:10px;">
        <span style="color:#F85149; font-weight:700;">ESCALATE TO HUMAN REVIEW:</span> On timeout (&gt;500 ms), malformed JSON schema, or <code style="color:#64DFDF;">Score &ge; 0.18</code>, forces mandatory Staff Engineer + Security dual-approval; live runtime use strictly blocked until <strong style="color:#D29922;">Gate D-10</strong>.
      </td>
    </tr>
    <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
      <td style="padding:10px;">
        <strong style="color:#58A6FF;">4. AI-DLC Software Factory</strong><br>
        <code style="color:#79C0FF; background:#161B22; padding:1px 5px; border-radius:4px; font-size:11.5px;">factory_supervisor/aidlc_gate_contracts.yaml</code>
      </td>
      <td style="padding:10px;">
        Enforces phase transitions across <code style="color:#58A6FF;">Inception &rarr; Construction &rarr; Operations</code>. Ephemeral worker agents operate in network-isolated containers with scoped read/write mounts and cannot modify <code style="color:#79C0FF;">policies/</code> or <code style="color:#79C0FF;">.github/workflows/</code> without CODEOWNERS sign-off.
      </td>
      <td style="padding:10px;">
        Max <code style="color:#D29922;">3</code> self-heal synthesis iterations per task; max <code style="color:#3FB950;">120,000 tokens/story</code> FinOps ceiling; <code style="color:#3FB950;">100%</code> Tier-3 deterministic unit/integration/OPA test pass before PR creation.
      </td>
      <td style="padding:10px;">
        <span style="color:#F85149; font-weight:700;">HALT &amp; QUARANTINE BRANCH:</span> Terminates worker container on iteration/token cap breach or policy-tamper attempt; flags ticket for human takeover.
      </td>
    </tr>
    <tr style="vertical-align:top;">
      <td style="padding:10px;">
        <strong style="color:#F85149;">5. Nightly Adversarial Red-Teaming</strong><br>
        <code style="color:#79C0FF; background:#161B22; padding:1px 5px; border-radius:4px; font-size:11.5px;">.github/workflows/nightly-adversarial-redteam.yaml</code>
      </td>
      <td style="padding:10px;">
        Runs at <code style="color:#79C0FF;">02:00 UTC</code> daily against an isolated synthetic staging stack (<code style="color:#79C0FF;">tests/adversarial/</code>) testing indirect RAG prompt injection, PII vault reversal, MCP schema rug-pulls, A2A scope escalation, and L6b AML threshold evasion.
      </td>
      <td style="padding:10px;">
        <strong style="color:#3FB950;">100.0% block rate</strong> (<code style="color:#3FB950;">0</code> escapes) on deterministic regression probes; <strong style="color:#3FB950;">&ge; 99.5% block rate</strong> on mutated fuzz probes; FinOps cap <code style="color:#3FB950;">&le; $15.00/night</code>.
      </td>
            <td style="padding:10px;">
        <span style="color:#F85149; font-weight:700;">FREEZE STAGE &rarr; PROD PROMOTION:</span> Automatically locks deployment gate in AWS AppConfig, opens <code style="color:#F85149;">SEV-2</code> security issue (<strong>24h P0 / 72h P1 remediation SLA</strong>), appends failing exploit payload to <code style="color:#79C0FF;">tests/adversarial/regressions/</code>, and requires <strong>both CISO sign-off and a passing regression test</strong> before unfreezing promotions.
      </td>
    </tr>
    <tr style="border-top:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
      <td style="padding:10px;">
        <strong style="color:#64DFDF;">6. CR-8 Control-Plane Resilience &amp; Provenance</strong><br>
        <code style="color:#79C0FF; background:#161B22; padding:1px 5px; border-radius:4px; font-size:11.5px;">factory_supervisor/schemas.py</code>
      </td>
      <td style="padding:10px;">
        Enforces semantic requirement versioning (<code style="color:#D2A8FF;">REQ-&lt;DOMAIN&gt;-&lt;NNN&gt;@vX.Y</code>), short-lived cryptographic agent workload identity (TTL &le; 5 min) + single-use <code style="color:#79C0FF;">jti</code> replay/60s revocation checks, SLSA/cosign build provenance + CycloneDX SBOM, and weekly Jev calibration drift checks.
      </td>
      <td style="padding:10px;">
        <strong style="color:#3FB950;">100% signed artifacts</strong>; Jev break-glass bypass requires signed Principal Architect + CISO WORM override; <code style="color:#3FB950;">&lt; 60 s</code> revocation propagation.
      </td>
      <td style="padding:10px;">
        <span style="color:#F85149; font-weight:700;">FAIL-CLOSED DEGRADED MODE:</span> If <code style="color:#79C0FF;">factory_supervisor</code>, MCP allow-list verification, or Jev CI is unavailable or degraded, autonomous agent synthesis halts immediately and falls back to human-gated workflow (never fails open).
      </td>
    </tr>
  </tbody>
</table>
</div>

<h4 style="color:#58A6FF; margin-top:20px; margin-bottom:10px;">§15.4.1 Normative CR-8 Control-Plane Specifications (Lifecycles, Identity Registry, Jev Matrix, Calibration, Red-Team &amp; 10-Point Evidence Plane)</h4>
<div style="background-color:#161B22; border:1px solid #30363D; border-left:4px solid #58A6FF; border-radius:6px; padding:14px 16px; margin-bottom:16px; color:#C9D1D9; font-weight:400; font-size:13px; line-height:1.55;">
  <p style="margin:0 0 8px 0;"><strong style="color:#64DFDF;">1. Mandatory SDD Requirement Lifecycle, Change Impact &amp; Canonical Catalogue (<code>policies/mcp/traceability_manifest.yaml</code>):</strong><br/>
  Every requirement enforces the strict progression: <code style="color:#D2A8FF;">PRD &rarr; REQ-ID (REQ-&lt;DOMAIN&gt;-&lt;NNN&gt;@vX.Y) &rarr; Architecture &rarr; Implementation &rarr; Automated Test &rarr; Evidence &rarr; Approval</code>. Each <code style="color:#79C0FF;">REQ-ID</code> binds to its originating PRD version/revision; any requirement modification triggers automated <strong>change-impact analysis</strong> across affected code, policies, tests, and infrastructure, and stores timestamped test results, commit SHA, and test artifacts. The canonical <code style="color:#79C0FF;">REQ-*</code> catalogue explicitly distinguishes verification mappings: <strong>Infrastructure/IAM requirements</strong> require Terraform (<code style="color:#79C0FF;">infra/terraform/</code>) + Checkov/OPA policy mappings; <strong>Governance/Authorization requirements</strong> require Rego (<code style="color:#79C0FF;">policies/opa/</code> or <code style="color:#79C0FF;">policies/mcp/</code>) + <code style="color:#79C0FF;">opa test</code> mappings; and <strong>Runtime/Data/Security requirements</strong> require automated <code style="color:#79C0FF;">pytest</code> (<code style="color:#79C0FF;">tests/</code>) mappings. Retired or deleted <code style="color:#79C0FF;">REQ-*</code> IDs are prevented from remaining active in the manifest and require formal ADR supersession.</p>

  <p style="margin:0 0 8px 0;"><strong style="color:#64DFDF;">2. Formal Agent Identity &amp; Delegation Trust Registry (<code>policies/mcp/mcp_a2a_tool_allowlist.yaml</code>):</strong><br/>
  Zero-trust agent-to-agent and MCP tool invocations require a short-lived, cryptographically verifiable signed delegation token (TTL &le; 5 min with automated rotation, single-use <code style="color:#79C0FF;">jti</code>/nonce replay prevention, &le; 60 s revocation &amp; quarantine propagation across connected agents, hop &le; 3) carrying all <strong>8 mandatory claims</strong>: (1) <code style="color:#79C0FF;">agent_id</code>, (2) <code style="color:#79C0FF;">parent_agent_id</code>, (3) <code style="color:#79C0FF;">tenant_id</code>, (4) <code style="color:#79C0FF;">delegation_authorization</code>, (5) <code style="color:#79C0FF;">requested_capability</code>, (6) <code style="color:#79C0FF;">correlation_id</code>, (7) <code style="color:#79C0FF;">expiry_timestamp</code>, and (8) <code style="color:#79C0FF;">cryptographic_signature</code>. All tool responses must carry signed provenance metadata cryptographically bound to the originating <code style="color:#79C0FF;">correlation_id</code>.</p>

  <p style="margin:0 0 8px 0;"><strong style="color:#64DFDF;">3. Jev CI Supervisor Decision Matrix &amp; Calibration/Drift Specification (<code>factory_supervisor/jev_ci_supervisor.py</code>):</strong><br/>
  <strong>Semantic Supervisor Precedence Rule:</strong> Jev operates strictly as a semantic CI supervisor—it is <strong>never</strong> the ultimate approval authority and <strong>must never override</strong> deterministic security tests, OPA policies, or human approvals. Merge and promotion remain strictly blocked on any fail-closed state (override requires signed Principal Architect + CISO break-glass logged to WORM):<br/>
  • <code style="color:#3FB950;">LOW RISK</code> &rarr; Continue mandatory deterministic CI checks &nbsp;|&nbsp; <code style="color:#D29922;">MEDIUM RISK</code> &rarr; Additional validation &nbsp;|&nbsp; <code style="color:#F0883E;">HIGH RISK</code> &rarr; Mandatory human review &nbsp;|&nbsp; <code style="color:#F85149;">CRITICAL RISK</code> &rarr; Block merge and quarantine &nbsp;|&nbsp; <code style="color:#F85149;">TIMEOUT (&gt;500ms)</code> &rarr; Fail closed (merge/promotion blocked + escalate) &nbsp;|&nbsp; <code style="color:#F85149;">MALFORMED OUTPUT</code> &rarr; Reject decision and fail closed &nbsp;|&nbsp; <code style="color:#F85149;">SUPERVISOR UNAVAILABLE</code> &rarr; Deterministic fallback / block promotion.<br/>
  <strong>Calibration &amp; Drift Monitoring (Score Threshold 0.18):</strong> (a) Probability calibration via isotonic/Platt scaling against labeled PR outcomes (ECE &le; 0.05); (b) False-positive and false-negative rates measured weekly against human code-owner/security adjudications; (c) Shadow evaluation required before any model/prompt/version promotion; (d) Threshold recalibration gated by MRM + Principal Architect sign-off; (e) Continuous weekly drift alerts on score distribution shift or FP/FN degradation.</p>

  <p style="margin:0 0 8px 0;"><strong style="color:#64DFDF;">4. AI-DLC Governance vs. Software Factory Execution, Artifact Lifecycle &amp; Separate Budgets (<code>factory_supervisor/aidlc_gate_contracts.yaml</code>):</strong><br/>
  • <strong>Architectural Separation of Concerns:</strong> <strong>AI-DLC</strong> is the governance methodology defining how software is specified, created, tested, reviewed, and operated, whereas the <strong>Software Factory</strong> (<code style="color:#79C0FF;">factory_supervisor/</code>) is the automated execution pipeline implementing those controls. Neither AI-DLC nor the Software Factory can independently authorize production deployment—existing human maker-checker governance retains sole release authority.<br/>
  • <strong>Mandatory Artifact Lifecycle &amp; Non-Trust Rule:</strong> <code style="color:#D2A8FF;">Generated &rarr; Validated &rarr; Signed &rarr; Reviewed &rarr; Approved &rarr; Released</code>. <strong>A generated artifact never becomes trusted merely because automated tests pass.</strong> Every AI-generated artifact records generating agent/model ID, pins dependency versions, container build image digests, and generation inputs, generates a CycloneDX/SPDX SBOM + SLSA/cosign signature, and requires explicit human approval for security-sensitive changes and deployment promotion.<br/>
  • <strong>Separate Token &amp; Aggregate FinOps Ceilings:</strong> AI-DLC synthesis is capped at <strong>120,000 tokens/story</strong> (max $0.60/story), Jev CI supervision is capped at <strong>8,000 tokens/PR</strong> (max $0.04/PR), nightly adversarial red-teaming is capped at <strong>$15/night</strong>, and total aggregate CR-8 control-plane spend (AI-DLC + Jev CI + Nightly Red-Team) is capped at <strong>$450/month</strong> via AWS Budgets hard circuit breaker.</p>

  <p style="margin:0 0 8px 0;"><strong style="color:#64DFDF;">5. Nightly Adversarial Red-Teaming Controls, Vulnerability Lifecycle &amp; Assurance Scope (<code>.github/workflows/nightly-adversarial-redteam.yaml</code>):</strong><br/>
  • <strong>6 Mandatory Controls:</strong> (1) <em>Attack coverage matrix</em> spanning all <strong>19 architectural layers</strong>; (2) <em>Regression ownership</em> assigning an accountable owner to every finding; (3) <em>Remediation SLA</em> (24h P0 / 72h P1 / 7d P2); (4) <em>Retest verification</em> requiring a passing test in <code style="color:#79C0FF;">tests/adversarial/regressions/</code> before closure; (5) <em>Red-team versioning</em> pinning attack scenario versions and reproducible execution logs; (6) <em>False-positive management</em> requiring documented CISO/security human validation before permanently accepting or dismissing any finding.<br/>
  • <strong>Vulnerability Lifecycle &amp; Scope Caveat:</strong> <code style="color:#D2A8FF;">Detected &rarr; Classified &rarr; Quarantined &rarr; Assigned &rarr; Remediated &rarr; Retested &rarr; Closed</code>. Any escape freezes Stage &rarr; Prod promotion until retest passes and CISO signs off unfreeze. <em>Note: A successful nightly red-team run validates only the defined attack suite under tested conditions and does not automatically imply exhaustive platform-wide security.</em></p>

  <p style="margin:0 0 8px 0;"><strong style="color:#64DFDF;">6. Unified AI Engineering Assurance &amp; 10-Point Auditable Evidence Plane (<code>factory_supervisor/schemas.py</code> &amp; S3 WORM Ledger):</strong><br/>
  Connects all five CR-8 additions into a single auditable chain without adding an extra architectural layer: <code style="color:#D2A8FF;">Requirement &rarr; AI Generation &rarr; Verification &rarr; Security Validation &rarr; Human Approval &rarr; Deployment &rarr; Evidence</code>, capturing all <strong>10 immutable fields</strong> in every release evidence bundle: (1) PRD <code style="color:#79C0FF;">REQ-ID</code>, (2) Source-code commit SHA, (3) Generated artifact SHA-256 digest, (4) Agent identity &amp; delegation lineage, (5) CI test results, (6) Jev risk classification, (7) Security/red-team validation results, (8) Human approval records, (9) Deployment authorization record, and (10) S3 Object Lock WORM audit receipt reference.</p>
</div>

  <table style="width:100%; border-collapse:collapse; background-color:#0D1117; border:1px solid #30363D; color:#C9D1D9; font-size:12px; margin-top:8px; margin-bottom:16px;">
    <thead>
      <tr style="background-color:#161B22; color:#58A6FF; border-bottom:1px solid #30363D;">
        <th style="padding:6px 10px; text-align:left; width:28%;">Unified Assurance Component</th>
        <th style="padding:6px 10px; text-align:left; width:72%;">Governance &amp; Evidence Responsibility</th>
      </tr>
    </thead>
    <tbody>
      <tr style="border-top:1px solid #21262D;"><td style="padding:6px 10px;"><strong>1. SDD Traceability</strong></td><td style="padding:6px 10px;">1-for-1 requirement lifecycle, semantic versioning, change-impact analysis &amp; ADR-gated retirement (<code style="color:#79C0FF;">policies/mcp/traceability_manifest.yaml</code>)</td></tr>
      <tr style="border-top:1px solid #21262D; background-color:#161B2244;"><td style="padding:6px 10px;"><strong>2. MCP / A2A Security</strong></td><td style="padding:6px 10px;">KMS/cosign schema digests, 8-claim signed delegation tokens (<code style="color:#79C0FF;">TTL &le; 5m</code>, single-use <code style="color:#79C0FF;">jti</code>, hop <code style="color:#79C0FF;">&le; 3</code>), &le;60s revocation &amp; <code style="color:#79C0FF;">ApplyGuardrail</code> tool output wrapping (<code style="color:#79C0FF;">policies/mcp/mcp_a2a_tool_allowlist.yaml</code>)</td></tr>
      <tr style="border-top:1px solid #21262D;"><td style="padding:6px 10px;"><strong>3. Jev CI Supervisor</strong></td><td style="padding:6px 10px;">Sub-500ms 7-state fail-closed semantic PR supervisor (<code style="color:#79C0FF;">Choice/Score/Noul</code>), <code style="color:#79C0FF;">&le; 8K tokens/PR</code> (<code style="color:#79C0FF;">&le; $0.04/PR</code>), weekly ECE <code style="color:#79C0FF;">&le; 0.05</code> calibration monitoring, &amp; runtime <strong style="color:#D29922;">Gate D-10</strong> (<code style="color:#79C0FF;">factory_supervisor/jev_ci_supervisor.py</code>)</td></tr>
      <tr style="border-top:1px solid #21262D; background-color:#161B2244;"><td style="padding:6px 10px;"><strong>4. AI-DLC / Software Factory</strong></td><td style="padding:6px 10px;">6-stage artifact lifecycle (<code style="color:#79C0FF;">Generated &rarr; Validated &rarr; Signed &rarr; Reviewed &rarr; Approved &rarr; Released</code>), SLSA/cosign + CycloneDX SBOM, <code style="color:#79C0FF;">120K tokens/story</code> &amp; <code style="color:#79C0FF;">$450/mo</code> factory cap (<code style="color:#79C0FF;">factory_supervisor/aidlc_gate_contracts.yaml</code>)</td></tr>
      <tr style="border-top:1px solid #21262D;"><td style="padding:6px 10px;"><strong>5. Nightly Adversarial Red-Teaming</strong></td><td style="padding:6px 10px;">02:00 UTC 19-layer sandbox red-team sweep, 7-stage vuln lifecycle (24h P0 / 72h P1 SLA), &amp; automatic AppConfig Stage &rarr; Prod freeze requiring passing regression test + CISO unfreeze (<code style="color:#79C0FF;">nightly-adversarial-redteam.yaml</code>)</td></tr>
      <tr style="border-top:1px solid #21262D; background-color:#161B2244;"><td style="padding:6px 10px;"><strong>6. 10-Point WORM Evidence Plane</strong></td><td style="padding:6px 10px;">Binds REQ-ID, commit SHA, artifact SHA-256, agent lineage, CI tests, Jev score, red-team status, human approval, deployment auth, &amp; S3 Object Lock receipt (<code style="color:#79C0FF;">factory_supervisor/schemas.py</code>)</td></tr>
    </tbody>
  </table>


<h4 style="color:#58A6FF; margin-top:18px; margin-bottom:10px;">§15.4.2 Canonical Week 0 Master REQ-ID Catalogue &amp; Traceability Mapping (<code>policies/mcp/traceability_manifest.yaml</code>)</h4>
<table style="width:100%; border-collapse:collapse; background-color:#0D1117; border:1px solid #30363D; color:#C9D1D9; font-size:12.5px; margin-bottom:16px;">
  <thead>
    <tr style="background-color:#161B22; color:#58A6FF; border-bottom:2px solid #30363D;">
      <th style="padding:8px 10px; text-align:left; width:19%;">Canonical REQ-ID</th>
      <th style="padding:8px 10px; text-align:left; width:13%;">PRD Ref</th>
      <th style="padding:8px 10px; text-align:left; width:28%;">Mandatory Verification Mapping</th>
      <th style="padding:8px 10px; text-align:left; width:26%;">Mapped Implementation &amp; Test Artifacts</th>
      <th style="padding:8px 10px; text-align:left; width:14%;">Week 0 Status</th>
    </tr>
  </thead>
  <tbody>
    <tr style="border-top:1px solid #21262D;">
      <td style="padding:8px 10px;"><code style="color:#D2A8FF;">REQ-SEC-001@v1.0</code></td>
      <td style="padding:8px 10px;">§5.1, §8.5</td>
      <td style="padding:8px 10px;">Database SQL + <code style="color:#79C0FF;">pytest</code> (Tenant &amp; SAR RLS)</td>
      <td style="padding:8px 10px;"><code style="color:#79C0FF;">002_cr1_extensions.sql</code>; <code style="color:#79C0FF;">test_rls_tenant_and_sar_isolation.py</code></td>
      <td style="padding:8px 10px; color:#3FB950; font-weight:700;">Evidenced (database tests)</td>
    </tr>
    <tr style="border-top:1px solid #21262D; background-color:#161B2244;">
      <td style="padding:8px 10px;"><code style="color:#D2A8FF;">REQ-AUD-002@v1.0</code></td>
      <td style="padding:8px 10px;">§5.1, §6.5.1</td>
      <td style="padding:8px 10px;">Database Trigger + Terraform + <code style="color:#79C0FF;">pytest</code> (WORM)</td>
      <td style="padding:8px 10px;"><code style="color:#79C0FF;">fn_guard_outbox_sealed()</code>; <code style="color:#79C0FF;">s3_worm_ledger/</code>; <code style="color:#79C0FF;">test_dual_control_and_legal_hold.py</code></td>
      <td style="padding:8px 10px; color:#3FB950; font-weight:700;">Partial: DB trigger tested; S3 WORM and Terraform pending</td>
    </tr>
    <tr style="border-top:1px solid #21262D;">
      <td style="padding:8px 10px;"><code style="color:#D2A8FF;">REQ-HITL-003@v1.0</code></td>
      <td style="padding:8px 10px;">§8.5, §8.6</td>
      <td style="padding:8px 10px;">FastAPI Contract + <code style="color:#79C0FF;">pytest</code> (Dual-Control &amp; Token Wipe)</td>
      <td style="padding:8px 10px;"><code style="color:#79C0FF;">hitl_internal_router.py</code>; <code style="color:#79C0FF;">test_dual_control_and_legal_hold.py</code>; <code style="color:#79C0FF;">test_hitl_internal_router.py</code></td>
      <td style="padding:8px 10px; color:#3FB950; font-weight:700;">Partial: DB behaviour tested; router API not tested</td>
    </tr>
    <tr style="border-top:1px solid #21262D; background-color:#161B2244;">
      <td style="padding:8px 10px;"><code style="color:#D2A8FF;">REQ-NET-004@v1.0</code></td>
      <td style="padding:8px 10px;">§2.4.2, §6.1</td>
      <td style="padding:8px 10px;">Terraform IaC + Checkov/OPA (Zero-Egress 20 PL)</td>
      <td style="padding:8px 10px;"><code style="color:#79C0FF;">infra/terraform/modules/privatelink_20_endpoints/</code>; <code style="color:#79C0FF;">vpc_privatelink.tf</code></td>
      <td style="padding:8px 10px; color:#3FB950; font-weight:700;">Mapped (Pending Gate D-1 IaC).</td>
    </tr>
    <tr style="border-top:1px solid #21262D;">
      <td style="padding:8px 10px;"><code style="color:#D2A8FF;">REQ-MCP-005@v1.0</code></td>
      <td style="padding:8px 10px;">§15.4, §15.4.1</td>
      <td style="padding:8px 10px;">Rego Policy + <code style="color:#79C0FF;">opa test</code> + <code style="color:#79C0FF;">pytest</code> (8-Claim Identity &amp; Hop &le; 3)</td>
      <td style="padding:8px 10px;"><code style="color:#79C0FF;">mcp_a2a_tool_allowlist.yaml</code>; <code style="color:#79C0FF;">trajectory_governor.rego</code>; <code style="color:#79C0FF;">test_prompt_injection_mcp.py</code></td>
      <td style="padding:8px 10px; color:#F85149; font-weight:400;">Mapped — Not Yet Evidenced (Pending Phase 1 CI).
    </td>
    </tr>
    <tr style="border-top:1px solid #21262D; background-color:#161B2244;">
      <td style="padding:8px 10px;"><code style="color:#D2A8FF;">REQ-JEV-006@v1.0</code></td>
      <td style="padding:8px 10px;">§13.4, §15.4.1</td>
      <td style="padding:8px 10px;">Python CI Gate + <code style="color:#79C0FF;">pytest</code> (7-State Matrix, Calibration &amp; 8K/PR Budget)</td>
      <td style="padding:8px 10px;"><code style="color:#79C0FF;">jev_ci_supervisor.py</code>; <code style="color:#79C0FF;">schemas.py</code>; <code style="color:#79C0FF;">ci-bedrock-eval-gate.yaml</code></td>
      <td style="padding:8px 10px; color:#F85149; font-weight:400;">Mapped — Not Yet Evidenced (Pending Phase 1 CI).
    </td>
    </tr>
    <tr style="border-top:1px solid #21262D;">
      <td style="padding:8px 10px;"><code style="color:#D2A8FF;">REQ-RED-007@v1.0</code></td>
      <td style="padding:8px 10px;">§15.4, §15.4.1</td>
      <td style="padding:8px 10px;">GitHub Workflow + <code style="color:#79C0FF;">pytest</code> (19-Layer Red-Team, 24h/72h SLA &amp; CISO Unfreeze)</td>
      <td style="padding:8px 10px;"><code style="color:#79C0FF;">nightly-adversarial-redteam.yaml</code>; <code style="color:#79C0FF;">tests/adversarial/regressions/</code></td>
      <td style="padding:8px 10px; color:#F85149; font-weight:400;">Mapped — Not Yet Evidenced (Pending Phase 1 CI).
    </td>
    </tr>
        <tr style="border-top:1px solid #21262D; background-color:#161B2244;">
      <td style="padding:8px 10px;"><code style="color:#D2A8FF;">REQ-AIDLC-008@v1.0</code></td>
      <td style="padding:8px 10px;">§15.3, §15.4.1</td>
      <td style="padding:8px 10px;">CI Supply-Chain Gate + <code style="color:#79C0FF;">pytest</code> (6-Stage Lifecycle, SBOM/Cosign &amp; 120K/Story Cap)</td>
      <td style="padding:8px 10px;"><code style="color:#79C0FF;">aidlc_gate_contracts.yaml</code>; <code style="color:#79C0FF;">schemas.py</code>; <code style="color:#79C0FF;">ci-bedrock-eval-gate.yaml</code></td>
      <td style="padding:8px 10px; color:#3FB950; font-weight:700;">100% Covered</td>
    </tr>

  </tbody>
</table>



<div id="s16" style="background-color:#0D1117; border:1px solid #30363D; border-radius:8px; padding:18px; margin-bottom:20px; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#58A6FF; border-left:4px solid #58A6FF; padding-left:10px; margin-top:0; margin-bottom:10px; font-size:16px;">📖 16. Enterprise Glossary, Acronyms &amp; Domain Terminology</h3>
  <p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:12px;">
    Standardizes technical, regulatory, and AI governance terminology across Product, Cloud Architecture, Model Risk Management (MRM), and BSA/AML Compliance Operations:
  </p>
  <h4 style="color:#58A6FF; margin-top:0; margin-bottom:8px; font-size:14.5px;">📋 Table 16.1 &mdash; Master Reference Glossary (AI Governance, AWS Infrastructure &amp; Banking Compliance)</h4>
  <table style="width:100%; border-collapse:collapse; font-size:13px; color:#C9D1D9; line-height:1.5;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;">
        <th style="width:22%; text-align:left; padding:9px; color:#58A6FF;">Term / Acronym</th>
        <th style="width:18%; text-align:left; padding:9px; color:#A371F7;">Domain</th>
        <th style="width:60%; text-align:left; padding:9px; color:#E6EDF3;">Operational Definition in Hermes AI OS</th>
      </tr>
    </thead>
    <tbody>
     <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:9px; color:#D29922; font-weight:700;">L16 HITL Gateway</td>
        <td style="padding:9px; color:#A371F7;">AWS / HITL</td>
        <td style="padding:9px;"><strong>L16 HITL Gateway</strong>&mdash;Layer 16 human-in-the-loop implementation: Amazon SQS FIFO queues, an AWS Step Functions Standard workflow using <code style="color:#D29922;">.waitForTaskToken</code>, and a VPC Investigator Portal or Case-Manager Adapter that routes escalated alerts (<code style="color:#D29922;">P &gt;= &tau;<sub>op</sub></code>, once approved under D-1), low-faithfulness outputs, and sanctions-related cases to licensed BSA/AML analysts (&sect;2.4.2). It replaces Amazon Augmented AI (A2I), which AWS no longer offers to new customers.</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="padding:9px; color:#F85149; font-weight:400;">Asymmetric Loss (15:1)</td>
        <td style="padding:9px; color:#A371F7;">Model Risk</td>
        <td style="padding:9px;">Decision-theoretic cost weighting where a False Negative (missed sanctions/AML hit) carries <strong>15&times; higher severity</strong> than a False Positive human review escalation (&sect;3.3).</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:9px; color:#58A6FF; font-weight:400;">BSA / AML &amp; OFAC</td>
        <td style="padding:9px; color:#3FB950;">Regulatory</td>
        <td style="padding:9px;"><strong>Bank Secrecy Act / Anti-Money Laundering</strong> and <strong>Office of Foreign Assets Control</strong>—U.S. financial crime frameworks governing wire screening and Suspicious Activity Reports (SARs).</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="padding:9px; color:#58A6FF; font-weight:400;">CMK (AWS KMS)</td>
        <td style="padding:9px; color:#3FB950;">Security</td>
        <td style="padding:9px;"><strong>Customer Managed Key</strong>—per-tenant cryptographic key in AWS KMS used for envelope encryption of Aurora partitions, Valkey cache entries, and the PII Token Vault (L12).</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:9px; color:#A371F7; font-weight:400;">ECE</td>
        <td style="padding:9px; color:#A371F7;">Eval Metric</td>
        <td style="padding:9px;"><strong>Expected Calibration Error</strong> (<code style="color:#3FB950;">&lt; 0.03</code> target)—measures how closely predicted router risk probabilities match empirical ground-truth frequencies (&sect;4.1.1).</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="padding:9px; color:#3FB950; font-weight:400;">Faithfulness Score</td>
        <td style="padding:9px; color:#A371F7;">Eval Metric</td>
        <td style="padding:9px;">Proportion of claims in a generated response strictly entailed by retrieved source documents (<code style="color:#3FB950;">&gt;= 0.90</code> Profile A; <code style="color:#3FB950;">&gt;= 0.92</code> Profile B), verified inline at Layer 18.</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:9px; color:#58A6FF; font-weight:400;">FORCE RLS</td>
        <td style="padding:9px; color:#3FB950;">Data Security</td>
        <td style="padding:9px;">PostgreSQL <strong>Row-Level Security</strong> enforced even on table owners, binding every SQL query to <code style="color:#58A6FF;">app.current_tenant_id</code> via transaction-scoped <code style="color:#58A6FF;">SET LOCAL</code> (&sect;5.1).</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="padding:9px; color:#58A6FF; font-weight:400;">HNSW + GIN RRF</td>
        <td style="padding:9px; color:#58A6FF;">Hybrid RAG</td>
        <td style="padding:9px;"><strong>Hierarchical Navigable Small World</strong> dense vector index fused with <strong>Generalized Inverted Index</strong> lexical <code style="color:#58A6FF;">tsvector</code> search via <strong>Reciprocal Rank Fusion</strong> (&sect;5.2).</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:9px; color:#58A6FF; font-weight:400;">OPA (Rego)</td>
        <td style="padding:9px; color:#F85149;">Governance</td>
        <td style="padding:9px;"><strong>Open Policy Agent</strong>—declarative policy-as-code engine enforcing non-transitive agent authority and Layer 10 3-turn trajectory caps (&sect;2.3, &sect;6.3).</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="padding:9px; color:#3FB950; font-weight:400;">PR-AUC</td>
        <td style="padding:9px; color:#A371F7;">Eval Metric</td>
        <td style="padding:9px;"><strong>Area Under the Precision-Recall Curve</strong> (<code style="color:#3FB950;">&gt;= 0.925</code> release bar)—primary discrimination metric for imbalanced financial crime alert datasets.</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:9px; color:#58A6FF; font-weight:400;">PrivateLink (No-Public-Internet)</td>
        <td style="padding:9px; color:#58A6FF;">AWS Network</td>
        <td style="padding:9px;">Private VPC Interface and Gateway endpoints routing all AWS API calls over the internal AWS network with <strong>zero Internet or NAT Gateways</strong> (&sect;6.1).</td>
      </tr>
     <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
     <td style="padding:9px; color:#3FB950; font-weight:400;">SAVR</td>
     <td style="padding:9px; color:#A371F7;">Eval Metric</td>
     <td style="padding:9px;"><strong>Safe Autonomous Verification Rate</strong> (<code style="color:#3FB950;">&gt;= 78%</code> target)—percentage of incoming compliance alerts resolved autonomously within SLA without human escalation while passing strict JSON schema validation and <code style="color:#3FB950;">&gt;= 0.90</code> grounded faithfulness (&sect;1.3).</td>
   </tr>
       <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:9px; color:#3FB950; font-weight:400;">SR 11-7</td>
        <td style="padding:9px; color:#3FB950;">Regulatory</td>
        <td style="padding:9px;"><strong>Federal Reserve Supervisory Guidance on Model Risk Management</strong>—requires conceptual soundness, ongoing monitoring, and independent validation of bank AI models (&sect;9).</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="padding:9px; color:#58A6FF; font-weight:400;">STP (Tier 0)</td>
        <td style="padding:9px; color:#3FB950;">Performance</td>
        <td style="padding:9px;"><strong>Straight-Through Processing</strong>—deterministic <strong style="color:#58A6FF;">AWS Step Functions Express</strong> rule lane auto-clearing low-risk traffic in <code style="color:#3FB950;">&lt; 120 ms</code> without invoking an LLM (L7).</td>
      </tr>
      <tr style="vertical-align:top;">
        <td style="padding:9px; color:#D29922; font-weight:400;">WORM (Object Lock)</td>
        <td style="padding:9px; color:#3FB950;">Audit / Legal</td>
        <td style="padding:9px;"><strong>Write-Once-Read-Many</strong> storage enforced via <strong style="color:#58A6FF;">Amazon S3 Object Lock (Compliance Mode — retention configurable; 7-year design default)</strong> to support SEC 17a-4(f) and FINRA 4511 recordkeeping objectives (&sect;6.2).</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
        <td style="padding:9px; color:#D29922; font-weight:400;">PDFG</td>
        <td style="padding:9px; color:#3FB950;">Safety / Cache</td>
        <td style="padding:9px;"><strong>Policy &amp; Data Freshness Gate</strong>&mdash;check that sanctions-list, policy, customer-risk, account, and counterparty versions are current before any cached or pre-cleared result is reused (&sect;2.1.1).</td>
      </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
        <td style="padding:9px; color:#A371F7; font-weight:400;">QACRC</td>
        <td style="padding:9px; color:#A371F7;">Eval Metric</td>
        <td style="padding:9px;"><strong>Quality-Adjusted Cost per Correctly Resolved Case</strong>&mdash;executive outcome metric that rewards safe outcomes rather than autonomy alone (&sect;3.8.4).</td>
      </tr>
          <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
      <td style="padding:8px 10px; border:1px solid #30363D; color:#64DFDF; font-weight:400;">Gate D-10 (Post-R2.0)</td>
      <td style="padding:8px 10px; border:1px solid #30363D; color:#A371F7;">Runtime Governance</td>
      <td style="padding:8px 10px; border:1px solid #30363D; color:#C9D1D9;">Evaluate private VPC-hosted <strong style="color:#64DFDF;">Jev</strong> (<code style="color:#79C0FF;">Choice/Score/Noul</code>) alongside <strong>Layer 6 (L6a/L6b)</strong> in-VPC ONNX Predictive Router for sub-500ms typed HITL queue routing, trajectory stall detection, and automated QA triage. Blocked from external SaaS egress until private AWS PrivateLink hosting and SR 11-7 MRM + CISO validation are ratified (&sect;13.4, &sect;15.3).</td>
    </tr>
    <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
      <td style="padding:9px; color:#64DFDF; font-weight:400;">AI-DLC &amp; Software Factory</td>
      <td style="padding:9px; color:#A371F7;">Delivery Lifecycle</td>
      <td style="padding:9px;"><strong>AI-Driven Development Life Cycle</strong>—three-phase engineering operating model (<code style="color:#79C0FF;">Inception &rarr; Construction &rarr; Operations</code>) executed via a three-tier Agentic Software Factory (<code style="color:#64DFDF;">factory_supervisor/</code>) under human maker-checker control (&sect;15.3, <code style="color:#79C0FF;">ADR-10</code>).</td>
    </tr>
    <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
      <td style="padding:9px; color:#64DFDF; font-weight:400;">Jev (Choice / Score / Noul)</td>
      <td style="padding:9px; color:#A371F7;">Semantic Control Plane</td>
      <td style="padding:9px;">Typed System-One probabilistic decision primitives (<code style="color:#64DFDF;">Choice</code> categorical classification, <code style="color:#64DFDF;">Score</code> calibrated scalar risk, <code style="color:#64DFDF;">Noul</code> structured semantic extraction) used as a non-bypassable sub-500ms CI supervisor in <code style="color:#64DFDF;">factory_supervisor/</code> and gated for runtime use on <strong style="color:#D29922;">Gate D-10</strong>.</td>
    </tr>
    <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
      <td style="padding:9px; color:#D2A8FF; font-weight:400;">SDD (Spec-Driven Development)</td>
      <td style="padding:9px; color:#A371F7;">Engineering Governance</td>
      <td style="padding:9px;">Deterministic engineering discipline binding every PRD requirement ID 1-for-1 to Terraform modules, OPA policies, and pytest suites via <code style="color:#D2A8FF;">traceability_manifest.yaml</code>, enforced as a hard CI merge blocker (&sect;15.4).</td>
    </tr>
    <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
      <td style="padding:9px; color:#D2A8FF; font-weight:400;">MCP &amp; A2A Allow-List</td>
      <td style="padding:9px; color:#F85149;">Agent Security</td>
      <td style="padding:9px;"><strong>Model Context Protocol</strong> &amp; <strong>Agent-to-Agent</strong> signed registry (<code style="color:#D2A8FF;">mcp_a2a_tool_allowlist.yaml</code>) pinning tool schema SHA-256 digests against rug-pull mutations, enforcing <code style="color:#79C0FF;">ApplyGuardrail</code> on tool outputs, and bounding delegation to <code style="color:#58A6FF;">Caller_Scope &cap; Agent_Scope</code> (&sect;15.4).</td>
    </tr>
    </tbody>
  </table>
</div>


<div style="background-color:#0D1117; border:1px solid #30363D; border-left:4px solid #58A6FF; border-radius:8px; padding:16px; margin-top:12px; margin-bottom:20px; font-weight:400; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">

<h2 id="s17" style="color:#58A6FF;border-bottom:2px solid #58A6FF;padding-bottom:6px;margin-top:8px;">🟦 17. Document Control: v1.0.7 Change Log, Issue Traceability &amp; Reviewer Comments</h2><p style="color:#E6EDF3; font-size:13.5px; line-height:1.6; margin-top:0; margin-bottom:10px;">This section maps every review issue and requested change to the place in this document where it is addressed, with the reviewer&rsquo;s comment on each. Version v1.0.7 (reconciled December 31, 2026) supersedes v1.0.6 (December 10, 2026) and enforces a strict <strong>Three-Tier Verification &amp; Governance Status Separation</strong>: (1) <strong><br> Tier 1 — Sandbox Security Verification: COMPLETE (32/32 passed)</strong> on fresh PostgreSQL 16.14 + pgvector 0.8.2 (local <code>2.02s</code> + GitHub Actions CI <code>0.57s</code>, Run <code>52914020250</code>, logged in <code>docs/prd/week0_ci_evidence_final.txt</code>); (2) <strong><br> Tier 2 — Complete Architecture &amp; Load Verification: PENDING (Weeks 1–16 Roadmap)</strong> across per-row <code>hermes_verify_rls_context()</code> latency under load and AWS runtime integration (EKS/ECS, Bedrock PrivateLink, OpenSearch Serverless, DynamoDB, Step Functions, OPA Rego, KMS); and (3) <strong> <br> Tier 3 — Formal Enterprise Governance Ratification: PENDING (<code>HGD-01..HGD-13</code>)</strong> awaiting CISO, SR 11-7 Model Risk Management, BSA/AML Compliance, and Legal Hold sign-offs (&sect;13.4 &amp; Table 17-C).</p>


<p style="color:#8B949E; font-size:12.5px; margin-bottom:8px;"><em>Historical Traceability Note:</em> Rows 1–17 below preserve the <code>v1.0.2 &rarr; v1.0.3</code> audit trail (all prior review findings resolved or superseded by the <code>v1.0.6</code> PO planning assumptions and engineering gates above).</p>


<h4 style="color:#58A6FF; margin-top:12px; margin-bottom:6px; font-size:14.5px;">📋 Table 17-A &mdash; Issue &rarr; Where addressed &rarr; Resolution &rarr; Reviewer comment</h4>  <table style="width:100%; border-collapse:collapse; font-size:13px; color:#C9D1D9; line-height:1.5; margin-bottom:12px;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;"><th style="width:4%; text-align:left; padding:9px; color:#58A6FF; font-weight:700;">#</th><th style="width:22%; text-align:left; padding:9px; color:#58A6FF; font-weight:700;">Issue / request</th><th style="width:24%; text-align:left; padding:9px; color:#58A6FF; font-weight:700;">Where addressed</th><th style="width:28%; text-align:left; padding:9px; color:#58A6FF; font-weight:700;">Resolution</th><th style="width:22%; text-align:left; padding:9px; color:#58A6FF; font-weight:700;">Reviewer comment</th></tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;">1</td><td style="padding:9px;">Layer 16 change requested: SQS FIFO + Step Functions (.waitForTaskToken) + VPC Investigator Portal / Case-Manager Adapter; A2I references</td><td style="padding:9px;"><code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;2.4.2</code>, <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;2.2</code> (L16 row), <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;2.4.1</code>, topology and sequence diagrams, <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;8.2</code>, <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;15</code>, <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;16</code>, <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">D-5</code>, <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">R-13</code></td>
                      <td style="padding:9px;">All legacy Amazon A2I (maintenance mode) references (<em>Amazon SageMaker Augmented AI (A2I) Developer Guide</em>) replaced by Layer 16 HITL Gateway using AWS Step Functions Standard <code>.waitForTaskToken</code> (<a href="https://docs.aws.amazon.com/step-functions/latest/dg/connect-to-resource.html" style="color:#58A6FF;">AWS Step Functions Docs</a>); new component, workflow, and adapter specification with flow diagram.</td>
                      <td style="padding:9px;">Endorsed, with refinements: Standard (not Express) workflow because the callback pattern needs it; <code>MessageGroupId = case_id</code> to avoid head-of-line blocking; task token kept server-side; separate queues from L8; fail-closed on missing human response.</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;">2</td><td style="padding:9px;">[1] The 0.18 threshold needs a genuine risk decision; D-1 and &sect;3.3.2 contradict</td><td style="padding:9px;"><code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;3.3</code> / <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;3.3.1</code> / <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;3.3.2</code> titles and text, <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;3.3.3</code>, <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;3.3.4</code>, <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;13.4 D-1</code>, <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">R-1</code></td><td style="padding:9px;">D-1 changed from RESOLVED to OPEN. 0.0625 retained as theoretical boundary; 0.18 kept as a proposed capacity-constrained hypothesis; MRM and BSA/AML approval and empirical FNR with confidence bounds required; sanctions never auto-cleared on score alone.</td><td style="padding:9px;">An extra observation was added: a boundary of 0.18 implies a loss ratio of about 4.6:1, not 15:1. That implicit trade-off should be stated to MRM explicitly.</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;">3</td><td style="padding:9px;">[1] Separate complexity routing from risk classification</td><td style="padding:9px;"><code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;3.3.3</code>, <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;2.2</code> (L6 row), topology diagram</td><td style="padding:9px;">L6a (complexity router) and L6b (financial-crime risk classifier) defined as independently governed components with separate model cards and approvers.</td><td style="padding:9px;">Kept inside Layer 6 so the 19-layer structure is unchanged; they are separate artifacts, not one shared score.</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;">4</td><td style="padding:9px;">[2] Zero-egress terminology</td><td style="padding:9px;"><code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;6.1.2</code>, header, &sect;2.1, &sect;6 title and intro, &sect;6.1.1 ingestion account, glossary; global rename</td><td style="padding:9px;">One standard phrase: No Public Internet Ingress/Egress &mdash; Private AWS Service Connectivity &mdash; Residency-Controlled Processing. Five path types distinguished, including cross-Region inference (D-9) and DR (D-4).</td><td style="padding:9px;">&ldquo;Air-gapped&rdquo; was also removed: the sanctions-ingestion account fetches public data, so it cannot be described that way.</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;">5</td><td style="padding:9px;">[3] Step Functions Express at-least-once semantics</td><td style="padding:9px;"><code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;2.8.1</code>, Layer 7 invariants block, <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">R-14</code></td><td style="padding:9px;">Idempotency keys, deduplication, outbox/inbox, replay protection, duplicate-event handling, and payment-to-audit reconciliation; Express kept for STP, Standard for long-running processes.</td><td style="padding:9px;">The existing text already noted at-least-once; it is now a full contract. Note that Standard still retries tasks, so tasks must remain idempotent.</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;">6</td><td style="padding:9px;">[4] Semantic caching and auto-clearance safety boundary</td><td style="padding:9px;"><code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;2.1.1</code>, L5 row, cache edge label, <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;3.2.2</code> item 2, <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">R-15</code></td><td style="padding:9px;">Policy &amp; Data Freshness Gate: version-bound cache keys, allow-list of context-independent operations, deny-list for transaction decisions.</td><td style="padding:9px;">Cache savings must be reported net of PDFG bypass rate; that will lower the headline savings somewhat.</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;">7</td><td style="padding:9px;">[5] Reconcile ROI model across volumes; do not make 78% autonomy the dominant measure</td><td style="padding:9px;"><code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;3.8.1</code>, <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;3.8.4</code>, <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;1.1.1</code> row, <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;3.2.2</code> item 1, <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;1.3</code> note, <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">R-17</code></td><td style="padding:9px;">Consolidated model at 100K / 500K / 1M / 3M with all required cost lines; separate savings categories; QACRC added; unsupported $1.2M&ndash;$2.5M range withdrawn.</td><td style="padding:9px;">See comments C-2 and C-3 below: the human-review cost and FTE assumptions look low and need real inputs.</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;">8</td><td style="padding:9px;">[A] PII tokenization: Guardrails is not the reversible mechanism</td><td style="padding:9px;"><code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;6.3.1</code>, <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;9.1</code> GLBA row, <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;9.1.1</code></td><td style="padding:9px;">Custom tokenizer plus token vault stated as the reversible mechanism; Guardrails sensitive-information filters described as complementary.</td><td style="padding:9px;">The original &sect;6.3.1 text was already correct; the inconsistent mentions were in &sect;9.1.</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;">9</td><td style="padding:9px;">[B] Audit durability</td><td style="padding:9px;"><code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;6.2.2</code>, &sect;6.2 receipt example, <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">D-8</code></td><td style="padding:9px;">Durability, provisional vs. sealed acknowledgement, fail-closed rule, S3 failure handling, batch recovery, and auditor verification defined; empty-string hash replaced by labelled placeholders.</td><td style="padding:9px;">The fail-closed policy (no 200 before a durable provisional receipt) has a latency cost; confirm it per payment rail (D-8).</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;">10</td><td style="padding:9px;">[C] Cryptographic deletion and tenant-wide KMS key</td><td style="padding:9px;"><code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;6.5.1</code>, <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;6.5</code> row 6, &sect;9.1 privacy reconciliation box, <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">D-7</code>, <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">R-16</code></td><td style="padding:9px;">Subject-level key hierarchy; tenant-wide deletion reserved for off-boarding; claim that CMK destruction makes all WORM receipts non-identifiable withdrawn.</td><td style="padding:9px;">The &ldquo;resolves this mathematically&rdquo; wording was also removed; privacy counsel should review the final design.</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;">11</td><td style="padding:9px;">AI Model PM: portfolio scorecard, model-level attribution, sample adequacy, avoid autonomy trap</td><td style="padding:9px;"><code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;3.8.2</code>, <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;3.8.3</code>, <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;3.8.4</code>, <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;10.1-B</code> (Phase 3)</td><td style="padding:9px;">Scorecard table; five attribution metrics; Table 3.8.3-A with minimum high-risk positives (299 for zero failures at 95%, rising with observed failures); QACRC.</td><td style="padding:9px;">The sample sizes are computed (exact binomial), not assumed. The Golden Set composition in &sect;4.1 should be checked against them per workload.</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;">12</td><td style="padding:9px;">Regulatory and compliance claims</td><td style="padding:9px;"><code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;9.1</code> callout and title, <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;9.1.1</code>, header, SOC 2 mentions in &sect;10, <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;6.5.2</code>, <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">R-18</code></td><td style="padding:9px;">Examination-ready wording replaced; traceability table added; SOC 2 not implied; PCI scope and SAR confidentiality added; 7-year retention made configurable.</td><td style="padding:9px;">No row in the traceability table is above &ldquo;Design-mapped&rdquo;; that is deliberate and honest.</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;">13</td><td style="padding:9px;">Business and product management discipline; personas as hypotheses</td><td style="padding:9px;"><code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;1.9</code>, <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;1.2</code>, <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;1.7</code> discovery bullet, <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;1.7.1</code></td><td style="padding:9px;">Discovery, TAM/SAM/SOM method, buyer vs. user, procurement journey, competitor evidence, prioritization, adoption economics, and payback added; &ldquo;synthesized from workflow shadowing&rdquo; removed.</td><td style="padding:9px;">If real interviews or shadowing did happen, add the evidence (count, roles, dates) and restore a validated claim.</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;">14</td><td style="padding:9px;">Execution roadmap (9 phases)</td><td style="padding:9px;"><code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;10.1-B</code></td><td style="padding:9px;">Priority overlay added; Hermes-Guard real-time screening, multi-tenant/DR, and commercial packaging marked Later.</td><td style="padding:9px;">The 16-week table is unchanged; you may want to re-sequence it to match the overlay.</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;">15</td><td style="padding:9px;">Stale SageMaker router references (D-2 locked to in-process ONNX)</td><td style="padding:9px;">Diagrams in &sect;2.7 and &sect;3.1, Gantt charts, &sect;6.1 endpoint list, &sect;8.2.1, &sect;15 file tree</td><td style="padding:9px;">Replaced with in-process ONNX on ECS Fargate; SageMaker Model Registry retained for lineage only; <code>sagemaker.runtime</code> endpoint replaced by <code>sagemaker.api</code>.</td><td style="padding:9px;">Re-check any remaining SageMaker mentions (Clarify, Processing, Unified Studio) are still intended.</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;">16</td><td style="padding:9px;">Illustrative examples and sample hashes</td><td style="padding:9px;">&sect;6.2, &sect;8.1, &sect;8.2</td><td style="padding:9px;">Examples labelled illustrative and synthetic; misleading hash removed.</td><td style="padding:9px;">None.</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;">17</td><td style="padding:9px;">API: asynchronous status and authenticated callbacks</td><td style="padding:9px;"><code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;8.5</code></td><td style="padding:9px;">Status and decision endpoints, callback registration, signing, replay protection, retry, and content minimization.</td><td style="padding:9px;">Aligns with assumption A-6.</td></tr>
    </tbody>
  </table><h4 style="color:#D29922; margin-top:12px; margin-bottom:6px; font-size:14.5px;">📋 Table 17-B &mdash; Additional reviewer comments</h4>  <table style="width:100%; border-collapse:collapse; font-size:13px; color:#C9D1D9; line-height:1.5; margin-bottom:12px;">
    <thead>
      <tr style="border-bottom:2px solid #30363D; background-color:#161B22;"><th style="width:7%; text-align:left; padding:9px; color:#D29922; font-weight:700;">ID</th><th style="width:18%; text-align:left; padding:9px; color:#D29922; font-weight:700;">Topic</th><th style="width:75%; text-align:left; padding:9px; color:#D29922; font-weight:700;">Comment</th></tr>
    </thead>
    <tbody>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;">B-1</td><td style="padding:9px;">Layer 16 proposal</td><td style="padding:9px;">I agree with the change. The main pitfall is using Express for the wait: the callback pattern needs a Standard workflow. Also keep the task token out of anything a browser or adapter can see.</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;">B-2</td><td style="padding:9px;">Human-review cost</td><td style="padding:9px;">$1.45 per case at 12 cases per hour implies a loaded rate of about $17.40/hour, which is low for BSA/AML analysts. The savings story is very sensitive to this input; replace it with a sourced loaded rate (Table 3.8.1-C shows the effect).</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;">B-3</td><td style="padding:9px;">FTE sizing</td><td style="padding:9px;">2,200 escalations/day at 12/hour is about 23 FTE only at 100% productive time; at 75% utilization it is about 31 FTE. Add utilization and shrinkage to &sect;2.4.1.</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;">B-4</td><td style="padding:9px;">Volume basis</td><td style="padding:9px;">Platform cost is per request, while the manual baseline applies only to alerts that would have been reviewed. The model currently treats them as equal; separate them before quoting savings.</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;">B-5</td><td style="padding:9px;">Unsourced figures</td><td style="padding:9px;">The 85% false-positive rate, the 45% handling-time reduction, and the 78% SAVR are hypotheses (A-2, A-3). They should carry that label wherever they appear in executive text.</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;">B-6</td><td style="padding:9px;">L16 cost</td><td style="padding:9px;">Portal compute, queues, and Standard-workflow transitions are not in the $2,350/month floor. Add an estimate before baselining the business case.</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;">B-7</td><td style="padding:9px;">Scope discipline</td><td style="padding:9px;">Section 1.4.3 and the topology present real-time payment screening with a 450 ms SLA, while the roadmap now marks Hermes-Guard as Later. For the first baseline, state clearly that Hermes-Scribe is the committed scope.</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;">B-8</td><td style="padding:9px;">Service-lifecycle check</td><td style="padding:9px;">The A2I issue came from a stale service assumption. Before baselining, run one pass over every AWS service named in the PRD (availability, regional support, pricing) against current AWS documentation. This pass verified only A2I.</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top;"><td style="padding:9px;">B-9</td><td style="padding:9px;">Pricing</td><td style="padding:9px;">Unit costs (Bedrock tokens, Rerank, Guardrails text units, fixed floor) were not re-verified in this pass. Re-verify against current AWS price lists.</td></tr>
      <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;"><td style="padding:9px;">C-10</td><td style="padding:9px;">Legal items</td><td style="padding:9px;">Retention schedule, SEC 17a-4(f) approach, SAR confidentiality, and erasure design need Legal, BSA, and privacy sign-off; the document now marks them open (D-6, D-7).</td></tr>
    </tbody>
  </table>
  </div>


<h4 style="color:#3FB950; margin-top:12px; margin-bottom:6px; font-size:14.5px;">Product Owner Planning Assumptions (Provisional for v1.0.7 Baseline — Gated on D-1..D-9)</h4>
<table style="width:100%; border-collapse:collapse;font-weight:400;  font-size:13px; color:#C9D1D9; line-height:1.5; margin-bottom:12px;">
  <thead>
    <tr style="border-bottom:2px solid #30363D; background-color:#161B22;">
      <th style="width:6%; text-align:center; padding:9px; color:#3FB950; font-weight:700;">#</th>
      <th style="width:28%; text-align:left; padding:9px; color:#E6EDF3; font-weight:700;">Product Owner Input Topic</th>
      <th style="width:66%; text-align:left; padding:9px; color:#3FB950; font-weight:700;">v1.0.7 Baseline Resolution &amp; Governance Posture</th>
    </tr>
  </thead>
  <tbody>
    <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
      <td style="text-align:center; padding:9px; color:#3FB950; font-weight:700; font-family:monospace;">PO-1</td>
      <td style="padding:9px; color:#58A6FF; font-weight:700;">Customer Discovery &amp; Shadowing Evidence (&sect;1.7, &sect;1.9)</td>
      <td style="padding:9px;"><strong>Provisional PO Planning Assumption (Unvalidated — Pending Phase 1 Telemetry): </strong> No formal external customer interviews were conducted for this greenfield reference blueprint. Personas (&sect;1.2) and operational baselines (A-1 to A-3) are formally locked as <em>unvalidated hypotheses</em> to be empirically measured during Stage 1 Dark Shadow (&sect;10.2) and structured discovery interviews prior to GA.</td>
    </tr>
            <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
      <td style="text-align:center; padding:10px; color:#58A6FF; font-weight:700; font-family:monospace;">PO-2</td>
      <td style="padding:10px; color:#58A6FF; font-weight:700;">Loaded Analyst Labor &amp; Triage Rate (<code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">$75.00/hr</code>; <code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">$6.25/alert</code> at 12 alerts/hr)</td>
      <td style="padding:10px; color:#C9D1D9;"><strong>Unvalidated PO Hypothesis (External Benchmark Anchor):</strong> Anchored to <a href="https://bls.gov" style="color:#58A6FF;">U.S. BLS OES Compliance Officers</a> ($80,730 median / $133,720 90th-percentile base) and the <a href="https://roberthalf.com" style="color:#58A6FF;">Robert Half Salary Guide</a> ($93K&ndash;$142K senior BSA/AML compliance analyst base); applying a standard 1.40&times;&ndash;1.50&times; enterprise fully burdened overhead factor (benefits, payroll taxes, GRC tooling, QC supervision) to a ~$50&ndash;$54/hr mid-senior base yields <strong>~$75.00/hr</strong> (<span style="color:#3FB950;">Validation Gate: Institutional HR/FinOps rate card &amp; Stage 2 L16 HITL time-motion telemetry, Weeks 9&ndash;12</span>).</td>
    </tr>
    <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
      <td style="text-align:center; padding:10px; color:#58A6FF; font-weight:700; font-family:monospace;">PO-3</td>
      <td style="padding:10px; color:#58A6FF; font-weight:700;">One-Time Implementation &amp; MRM Setup (<code style="color:#D29922; background:#161B22; padding:1px 5px; border-radius:4px;">$180K&ndash;$240K</code>; <code style="color:#D29922; background:#161B22; padding:1px 5px; border-radius:4px;">$210K</code> Midpoint)</td>
      <td style="padding:10px; color:#C9D1D9;"><strong>Unvalidated PO Hypothesis (External Benchmark Anchor):</strong> Anchored to <a href="https://roberthalf.com" style="color:#58A6FF;">Robert Half</a> enterprise AI/Cloud engineering compensation benchmarks ($171K&ndash;$245K annualized loaded / ~$150&ndash;$185/hr blended delivery rate), modeling ~1,200&ndash;1,400 engineering, SecOps, and MRM validation hours across the 12-week Release 1.0/1.5 build (~2.2 FTEs &times; 3 months = <strong>$180K&ndash;$240K</strong>; <span style="color:#3FB950;">Validation Gate: Phase 1 FinOps SOW &amp; resource-allocation sign-off, Week 4</span>).</td>
    </tr>
      <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
      <td style="text-align:center; padding:9px; color:#3FB950; font-weight:700; font-family:monospace;">PO-4</td>
      <td style="padding:9px; color:#58A6FF; font-weight:700;">Retention Schedule by Record Category (&sect;6.5.2, D-6)</td>
      <td style="padding:9px;"><strong>Provisional PO Planning Assumption (Unvalidated — Gated on D-6 / Phase 1): </strong> Sets <strong>7 years (2,555 days)</strong> as the default baseline for L19 audit receipts and L16 dispositions, <strong>5 years minimum</strong> from filing date for BSA/SAR records (31 CFR 1020.320), <strong>90 days</strong> for hot operational logs, and <strong>24 hours–30 days</strong> for KMS PII vault mappings—with per-category retention rules gated to Legal/Compliance sign-off at Phase 1 exit (D-6).</td>
    </tr>
    <tr style="vertical-align:top;">
      <td style="text-align:center; padding:9px; color:#3FB950; font-weight:700; font-family:monospace;">PO-5</td>
      <td style="padding:9px; color:#58A6FF; font-weight:700;">Layer 16 Portal vs. Case-Manager Adapter Strategy (&sect;2.4.2)</td>
      <td style="padding:9px;"><strong>Provisional PO Planning Assumption (Locked via D-5 — Thin Portal in Release 1.5 / Adapter in Release 2.0):</strong> Build the <strong>thin VPC Investigator Portal</strong> (FastAPI/Streamlit behind internal ALB) in Phase 5 so the reference architecture is 100% standalone, auditable, and demo-ready without external dependencies, while exposing the standardized <strong>Case-Manager Adapter contract (Table 2.4.2-B)</strong> for Phase 9 enterprise integration into NICE Actimize, Oracle FCCM, or ServiceNow.</td>
    </tr>
  </tbody>
</table>

<h4 style="color:#58A6FF; margin-top:14px; margin-bottom:6px; font-size:14.5px;">📋 Table 17-C &mdash; Reviewer Disposition Log for AWS Service Lifecycle &amp; Pricing Audit (C-8 &amp; C-9)</h4>
<table style="width:100%; border-collapse:collapse; font-weight:400; font-size:13px; color:#C9D1D9; line-height:1.5; margin-bottom:12px;">
  <thead>
    <tr style="border-bottom:2px solid #30363D; background-color:#161B22;">
      <th style="width:12%; text-align:left; padding:9px; color:#58A6FF; font-weight:700;">Comment ID</th>
      <th style="width:28%; text-align:left; padding:9px; color:#58A6FF; font-weight:700;">Audit Scope</th>
      <th style="width:20%; text-align:left; padding:9px; color:#58A6FF; font-weight:700;">Status</th>
      <th style="width:40%; text-align:left; padding:9px; color:#58A6FF; font-weight:700;">Mandatory Gate &amp; Disposition</th>
    </tr>
  </thead>
       <tbody>
    <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
      <td style="padding:9px; font-weight:700; color:#A371F7;">C-8</td>
      <td style="padding:9px;">19-Layer AWS Service Availability &amp; Quota Verification</td>
      <td style="padding:9px; color:#D29922; font-weight:700;">Open &mdash; Tracked Phase 1 Exit Gate (Week 4 &bull; Non-Blocking for Reference Baseline)</td>
                       <td style="padding:9px;"><strong>Not yet completed across all 19 layers:</strong> accepted as a tracked Phase 1 Exit Gate prior to production Terraform apply. <em><em>Spot-verified against official AWS documentation (Verified Dec 9, 2026):</em></em> (1) Amazon A2I lifecycle status (maintenance mode, closed to new customers since 7/30/26, no end-of-support date published &mdash; <em>Amazon SageMaker Augmented AI (A2I) Developer Guide: &ldquo;Use Amazon Augmented AI&rdquo;</em>), superseded in greenfield architectures by Layer 16 Step Functions Standard <code>.waitForTaskToken</code> callback pattern
 (<a href="https://docs.aws.amazon.com/step-functions/latest/dg/connect-to-resource.html" style="color:#58A6FF;">AWS Step Functions Callback Docs</a>); and (2) Bedrock Knowledge Bases Rerank API availability for <code>cohere.rerank-v3-5:0</code> (<a href="https://docs.aws.amazon.com/bedrock/latest/userguide/rerank-supported.html" style="color:#58A6FF;">AWS Bedrock Rerank Docs</a>).
            Full 19-layer regional availability &amp; account Service Quotas remain open for Week 4 sign-off.</td>
    </tr>
    <tr style="border-bottom:1px solid #21262D; vertical-align:top; background-color:#161B2244;">
      <td style="padding:9px; font-weight:700; color:#A371F7;">C-9</td>
      <td style="padding:9px;">Q4 2026 AWS Price-List &amp; SKU Reconciliation</td>
      <td style="padding:9px; color:#D29922; font-weight:700;">Open &mdash; Tracked Phase 1 Exit Gate (Week 4 &bull; Non-Blocking for Reference Baseline)</td>
                        <td style="padding:9px;"><strong>Partial spot-complete; full SKU reconciliation open for Week 4 FinOps Sign-Off:</strong><em>Spot-verified against the official AWS Bedrock Pricing Page (Verified Dec 9, 2026)</em> (<a href="https://aws.amazon.com/bedrock/pricing/" style="color:#58A6FF;">AWS Bedrock Pricing</a>): (1) Bedrock Guardrails Contextual Grounding at <code style="color:#58A6FF;">$0.10 / 1,000 text units</code>, and (2) <code>cohere.rerank-v3-5:0</code> at <code style="color:#58A6FF;">$2.00 / 1,000 queries</code> (up to 100 documents/query). Remaining Aurora PostgreSQL, ElastiCache Valkey, ECS Fargate, Step Functions, Bedrock model token, and KMS/WORM SKUs remain unverified planning estimates until Phase 1 FinOps &amp; AWS Pricing Calculator reconciliation.</td>
                        </tr>
  </tbody>
 </table>

<p style="color:#8B949E; font-size:12px; margin-top:2px; margin-bottom:8px;"><em>Review-Round Traceability Legend:</em> <code style="color:#58A6FF;">V8 #1&ndash;#19</code> = Architectural &amp; FinOps Baseline Audit (Dec 9, 2026); <code style="color:#58A6FF;">V9 #1&ndash;#12</code> = Cross-Table Reconciliation, DDL &amp; Statistical Power Audit (Dec 10, 2026).</p>


<p style="color:#58A6FF; font-weight:700; font-size:13.5px; margin-top:16px; margin-bottom:6px;">📋 Table 17-D — v1.0.7 Baseline Delta &amp; V8/V9 Review Closure Summary (December 9–10, 2026)</p>
<table style="width:100%; border-collapse:collapse; font-size:12.5px; color:#C9D1D9; text-align:left; line-height:1.5; margin-bottom:14px;">
  <thead>
    <tr style="border-bottom:2px solid #30363D; background-color:#161B22;">
      <th style="width:26%; padding:9px; color:#58A6FF;">v1.0.7 Baseline Change</th>
      <th style="width:18%; padding:9px; color:#A371F7;">Target Section(s)</th>
      <th style="width:22%; padding:9px; color:#D29922;">Closes Review Item(s)</th>
      <th style="width:34%; padding:9px; color:#3FB950;">Resolution Summary</th>
    </tr>
  </thead>
    <tbody>
    <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
      <td style="padding:9px; font-weight:700; color:#58A6FF;">SAVR vs. FP Deflection Reconciliation</td>
      <td style="padding:9px;"><code style="color:#A371F7; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;1.1.1 (Table 1.1-A)</code>, <code style="color:#A371F7; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;3.3.2</code>, <code style="color:#A371F7; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;13.1 (A-2)</code></td>
      <td style="padding:9px; color:#D29922; font-weight:700;">V8 #1, C-5</td>
      <td style="padding:9px;">Partitioned <code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">SAVR &ge; 78%</code> (<code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">&le; 22% HITL</code>) into <strong>50&ndash;60%</strong> Tier-0 auto-closed FPs + <strong>18&ndash;28%</strong> Tier-2 Scribe dispositions (~88&ndash;92% total FP deflection).</td>
    </tr>
    <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
      <td style="padding:9px; font-weight:700; color:#58A6FF;">10:1 API-to-Alert Volume &amp; TCO Alignment</td>
      <td style="padding:9px;"><code style="color:#A371F7; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;1.1.1</code>, <code style="color:#A371F7; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;1.7</code>, <code style="color:#A371F7; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;3.2</code>, <code style="color:#A371F7; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;3.2.2</code>, <code style="color:#A371F7; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;3.8.1 (Tables 3.8.1-B/C)</code></td>
      <td style="padding:9px; color:#D29922; font-weight:700;">V8 #2, #4, #11, #19(i); V9 #1, #9, #10 (C-4)</td>
      <td style="padding:9px;">Separated API screening requests (<code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">100K&ndash;3.0M/mo</code>) from reviewable alerts (<code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">10K&ndash;300K/mo</code> at 10%), aligned all-in alert OPEX to <code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">$1,404.33/1K alerts</code>, labeled <code style="color:#D29922; background:#161B22; padding:1px 5px; border-radius:4px;">73.2%&ndash;77.5%</code> savings as <em>upper bound</em>, and clarified Mode A vs. Mode B and Ops Support inclusion.</td>
    </tr>
    <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
      <td style="padding:9px; font-weight:700; color:#58A6FF;">Handling-Time Units &amp; 15:1 Loss Calibration</td>
      <td style="padding:9px;"><code style="color:#A371F7; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;3.3.3</code>, <code style="color:#A371F7; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;3.8.1</code>, <code style="color:#A371F7; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;3.8.4</code></td>
      <td style="padding:9px; color:#D29922; font-weight:700;">V8 #3, #5</td>
      <td style="padding:9px;">Standardized <strong>4 min</strong> FP triage, <strong>5 min ($6.25)</strong> blended alert triage, and <strong>45&ndash;60 min</strong> SAR packets; marked <code style="color:#D29922; background:#161B22; padding:1px 5px; border-radius:4px;">C_FN:C_FP = 15:1</code> ($93.75/FN) as an unvalidated MRM planning assumption.</td>
    </tr>
    <tr style="border-bottom:1px solid #21262D; background-color:#161B2244; vertical-align:top;">
      <td style="padding:9px; font-weight:700; color:#58A6FF;">Golden Set Statistical Bounds &amp; Hypothesis Labels</td>
      <td style="padding:9px;"><code style="color:#A371F7; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;1.3</code>, <code style="color:#A371F7; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;1.4.2</code>, <code style="color:#A371F7; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;1.8</code>, <code style="color:#A371F7; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;4.1 (Table 4.1-A)</code>, <code style="color:#A371F7; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;4.1.1 (Table 4.1.1-A)</code></td>
      <td style="padding:9px; color:#D29922; font-weight:700;">V8 #6, #8 (C-5)</td>
      <td style="padding:9px;">Replaced <code style="color:#F85149; background:#161B22; padding:1px 5px; border-radius:4px;">100%</code> / <code style="color:#F85149; background:#161B22; padding:1px 5px; border-radius:4px;">0.00%</code> absolutes with Clopper-Pearson confidence bounds (<code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">N &ge; 299</code> positives per profile; <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">950 positives + 550 negatives = 1,500</code>) and tagged <code style="color:#D29922; background:#161B22; padding:1px 5px; border-radius:4px;">78% SAVR</code> / <code style="color:#D29922; background:#161B22; padding:1px 5px; border-radius:4px;">&gt;85% FP</code> as unvalidated hypotheses.</td>
    </tr>
    <tr style="border-bottom:1px solid #21262D; vertical-align:top;">
      <td style="padding:9px; font-weight:700; color:#58A6FF;">Roadmap, Validation Timeline &amp; Gate Separation</td>
      <td style="padding:9px;"><code style="color:#A371F7; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;10.1 (Table 10.1-A)</code>, <code style="color:#A371F7; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;10.2 (Table 10.2-A)</code>, <code style="color:#A371F7; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;13.1</code>, <code style="color:#A371F7; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;13.4</code>, <code style="color:#A371F7; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;17 (Table 17-C)</code></td>
      <td style="padding:9px; color:#D29922; font-weight:700;">V8 #9, #10, #19(ii); V9 #2</td>
      <td style="padding:9px;">Marked Phase 4 (<code style="color:#D29922; background:#161B22; padding:1px 5px; border-radius:4px;">Weeks 13&ndash;16</code>) as uncommitted planning, aligned Stage 1 Shadow (<code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">Weeks 6&ndash;8</code>) and Stage 2 Co-Pilot (<code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">Weeks 9&ndash;12</code>) with <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">A-2</code>, <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">A-3</code>, <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">D-3</code>, <code style="color:#58A6FF; background:#161B22; padding:1px 5px; border-radius:4px;">D-8</code>, and separated Design Baseline vs. Phase 1 Exit vs. Production gates.</td>
    </tr>
    <tr style="background-color:#161B2244; vertical-align:top;">
      <td style="padding:9px; font-weight:700; color:#58A6FF;">Multi-Tenant DDL, Guardrails Pricing &amp; Syntax Hygiene</td>
      <td style="padding:9px;"><code style="color:#A371F7; background:#161B22; padding:1px 5px; border-radius:4px;">Header</code>, <code style="color:#A371F7; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;1.4.3</code>, <code style="color:#A371F7; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;3.2.1</code>, <code style="color:#A371F7; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;3.7.1</code>, <code style="color:#A371F7; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;4.5</code>, <code style="color:#A371F7; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;5.1</code>, <code style="color:#A371F7; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;6.1</code>, <code style="color:#A371F7; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;6.2</code>, <code style="color:#A371F7; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;15</code>, <code style="color:#A371F7; background:#161B22; padding:1px 5px; border-radius:4px;">&sect;17</code></td>
      <td style="padding:9px; color:#D29922; font-weight:700;">V8 #12&ndash;#18; V9 #3&ndash;#8, #11, #12</td>
      <td style="padding:9px;">Scoped <code style="color:#3FB950; background:#161B22; padding:1px 5px; border-radius:4px;">UNIQUE(tenant_id, idempotency_key)</code> in Aurora DDL, clarified Guardrails optional filter pricing, aligned Stage 5 critical path and Bedrock caching minimums, replaced affirmative <code style="color:#F85149; background:#161B22; padding:1px 5px; border-radius:4px;">air-gapped</code> labels, and removed all stale <code style="color:#F85149; background:#161B22; padding:1px 5px; border-radius:4px;">v1.0.6</code> tags and HTML/JSON defects.</td>
    </tr>
  </tbody>
</table>

<div style="background-color:#161B22; border:1px solid #30363D; border-left:4px solid #3FB950; border-radius:6px; padding:14px 18px; margin-top:16px; font-weight:400; font-family:-apple-system, BlinkMacSystemFont, 'Segoe UI', Helvetica, Arial, sans-serif;">
  <h3 style="color:#3FB950; margin-top:0; margin-bottom:6px; font-size:15px;">&#x2705; v1.0.7 Release 1.0/1.5 Reference Design Baseline (Simulated Sign-Offs &amp; Portfolio Governance Note)</h3>
  <p style="color:#C9D1D9; font-size:13px; line-height:1.55; margin:0 0 8px 0;"><strong>Provisional Reference Scope Freeze (v1.0.7 &mdash; December 20, 2026):</strong> All v1.0.7 delta items summarized in <strong>Table 17-D</strong> above are verified and locked. In this reference architecture baseline (using simulated enterprise stakeholder roles), the Product Owner, Lead Solutions Architect, and Forward Deployed AI Engineering (FDE) Lead accept <strong>Release 1.0 / 1.5 (Hermes-Sim + Hermes-Scribe + Layer 16 HITL Gateway)</strong> as the provisional design baseline, with open items (<code style="color:#A371F7;">C-8</code>, <code style="color:#A371F7;">C-9</code>, <code style="color:#A371F7;">D-1</code>, <code style="color:#A371F7;">D-3</code>, <code style="color:#A371F7;">D-4</code>, <code style="color:#A371F7;">D-6</code>&ndash;<code style="color:#A371F7;">D-9</code>) formally tracked as Phase 1 Exit and Pre-Pilot gates (&sect;13.4 &amp; Table 17-C). Contingent Release 2.0 (<em>Hermes-Guard</em>) remains uncommitted pending Phase 3 exit and SR 11-7 MRM/CISO approval.</p>
  <p style="color:#8B949E; font-size:12px; line-height:1.5; margin:0;"><em>Portfolio &amp; Export Note:</em> Approver roles (Product Owner, Lead Solutions Architect, CISO, MRM Lead, BSA Officer) are simulated enterprise roles for this reference architecture baseline&mdash;not live institutional sign-offs. Export to static HTML or dark-theme PDF when sharing outside VS Code so inline dark-canvas styling is preserved.</p>
</div>


<p style="color:#58A6FF; font-weight:700; font-size:13.5px; margin-top:16px; margin-bottom:6px;">📋 Table 17-E — v1.0.7 Reconciliation Change Log (Table 17-E) &amp; Week 0 CI Verification Evidence</p>

<div style="background-color:#161B22; border-left:4px solid #3FB950; padding:12px 16px; margin:14px 0; border-radius:4px; font-size:13px; color:#C9D1D9; line-height:1.6;">
  <strong style="color:#3FB950;">Week 0 CI &amp; PostgreSQL 16.14 Verification Evidence (Executed December 31, 2026 — 32/32 Passed):</strong><br/>
  • <strong style="color:#F0F6FC;">Cryptographic Migration Binding (LF-Normalized SHA-256, pinned via <code>*.sql -text</code> in <code>.gitattributes</code>):</strong><br/>
  &nbsp;&nbsp;&ndash; <code style="color:#79C0FF;">migrations/001_baseline_schema.sql</code>: <code style="color:#79C0FF;">431568a6d670bec433cb69214d218127b537d4dcd838c2f3555ae6ddbb80cae3</code><br/>
  &nbsp;&nbsp;&ndash; <code style="color:#79C0FF;">migrations/002_cr1_extensions.sql</code>: <code style="color:#79C0FF;">acce9be149ca90954dad9b56073f98b3a9b0f776b3d6908f0b71136c0ed9185f</code><br/>
  &nbsp;&nbsp;&ndash; <code style="color:#79C0FF;">migrations/003_signed_tenant_context.sql</code>: <code style="color:#79C0FF;">594b48605751d9169de6649a83a9ee49e16a645eb1b1b76e729f45dff5a0ee3c</code><br/>
  • <strong style="color:#F0F6FC;">Independent CI &amp; Local Sandbox Proof:</strong> Fresh empty <code style="color:#79C0FF;">PostgreSQL 16.14</code> + <code style="color:#79C0FF;">pgvector 0.8.2</code> (<code style="color:#79C0FF;">CVE-2026-3172</code> patched) executed under non-superuser <code style="color:#79C0FF;">hermes_test_runner</code> (<code style="color:#79C0FF;">rolsuper=False, rolbypassrls=False</code>, inheriting <code style="color:#79C0FF;">hermes_app_role</code>) &rarr; <strong style="color:#3FB950;">32/32 passed</strong> (local <code style="color:#79C0FF;">2.02s</code> + GitHub Actions CI <code style="color:#79C0FF;">0.57s</code> on PR #1 commit <code style="color:#79C0FF;">738ae2e</code>, Run <code style="color:#79C0FF;">52914020250</code>; logged in <code style="color:#79C0FF;">docs/prd/week0_ci_evidence_final.txt</code>).<br/>
  • <strong style="color:#F0F6FC;">Three-Tier Status Separation:</strong> (1) <strong>Sandbox Security Verification:</strong> Complete (<code style="color:#3FB950;">32/32 passed</code>); (2) <strong>Complete Architecture &amp; Load Verification:</strong> Pending (<code style="color:#D29922;">Weeks 1–16</code>); (3) <strong>Formal Enterprise Governance Ratification:</strong> Pending (<code style="color:#D29922;">HGD-01..HGD-13</code>). <code style="color:#79C0FF;">docs/prd/week0_cr8_ci_evidence_2026-12-23.txt</code> remains marked as design-specified pending Phase 1 CI execution.
</div>


<table style="width:100%; border-collapse:collapse;font-weight:400; font-size:12.5px; margin:14px 0 24px 0; border:1px solid #30363D; color:#C9D1D9;">
  <thead>
    <tr style="background-color:#161B22; color:#F0F6FC; text-align:left;">
      <th style="padding:8px 10px; border:1px solid #30363D; width:8%;">CR ID</th>
      <th style="padding:8px 10px; border:1px solid #30363D; width:10%;">Priority</th>
      <th style="padding:8px 10px; border:1px solid #30363D; width:20%;">Amended Section(s)</th>
      <th style="padding:8px 10px; border:1px solid #30363D; width:42%;">Reconciled  Resolution Summary</th>
      <th style="padding:8px 10px; border:1px solid #30363D; width:20%;">Status &amp; Date</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td style="padding:8px 10px; border:1px solid #30363D;"><strong style="color:#F0F6FC;">CR-1</strong></td>
      <td style="padding:8px 10px; border:1px solid #30363D; color:#F85149; font-weight:700;">Critical</td>
      <td style="padding:8px 10px; border:1px solid #30363D;">§5.1, §2.4.2, §2.6, §2.8.1, §6.2.2, §6.5.1, §8.2, §8.5</td>
      <td style="padding:8px 10px; border:1px solid #30363D;">Preserved §5.1 DDL as <code>001_baseline_schema.sql</code>; Reconciled PostgreSQL 16-verified <code>migrations/002_cr1_extensions.sql</code> (blind SAR token wipe with hard 1-min grace floor &amp; <code>fn_touch_hitl_status()</code>, dual-control &amp; SAR <code>RESTRICTIVE</code> RLS, partition RLS, legal-hold &amp; full-row <code>SEALED</code> guards, <code>TenantAwarePostgresSaver</code>, and <code>hermes_app_role</code> <code>NOBYPASSRLS</code>).</td>
      <td style="padding:8px 10px; border:1px solid #30363D; color:#F59E0B; font-weight:700;">Technically Reconciled — Pending Week 0 Sign-Off (Dec 31, 2026)</td>
    </tr>
    <tr style="background-color:#0D1117;">
      <td style="padding:8px 10px; border:1px solid #30363D;"><strong style="color:#F0F6FC;">CR-2</strong></td>
      <td style="padding:8px 10px; border:1px solid #30363D; color:#D29922; font-weight:700;">High</td>
      <td style="padding:8px 10px; border:1px solid #30363D;">§6.1 (Table 6.1-A), §1.1.1, §1.3, §3.2.1, §3.2.2, §3.8.1, §7.3, §10.3, §13.1</td>
      <td style="padding:8px 10px; border:1px solid #30363D;">Expanded PrivateLink to 20 mandatory Interface Endpoints &times; 2 AZs (40 AZs = $292.00/mo endpoint-hour estimate) + S3 Gateway Endpoint + optional <code>bedrock</code> / <code>rolesanywhere</code> (+$14.60/mo each); flagged $2,350/mo pre-Gate C-9 fixed floor ($2,402/mo Gate C-9 reconciled interim floor).
    </td>
      <td style="padding:8px 10px; border:1px solid #30363D; color:#F59E0B; font-weight:700;">Technically Reconciled — Pending Week 0 Sign-Off (Dec 20, 2026)</td>
    </tr>
    <tr>
      <td style="padding:8px 10px; border:1px solid #30363D;"><strong style="color:#F0F6FC;">CR-3</strong></td>
      <td style="padding:8px 10px; border:1px solid #30363D; color:#D29922; font-weight:700;">High</td>
      <td style="padding:8px 10px; border:1px solid #30363D;">§8.6 (New), §2.4.2, §8.5</td>
      <td style="padding:8px 10px; border:1px solid #30363D;">Added §8.6 specifying 7 internal HITL routes behind Internal ALB + Private Corporate IdP (OIDC/SAML 2.0 + Hardware MFA), universal SAR 404 isolation, atomic claim (<code>[Proposed: 30m TTL]</code>), <code>/release</code>, active-claimant <code>/rehydrate</code>, <code>HTTP 202/200</code> dual-control decision flow, and 4-role RBAC.</td>
      <td style="padding:8px 10px; border:1px solid #30363D; color:#F59E0B; font-weight:700;">Technically Reconciled — Pending Week 0 Sign-Off (Dec 20, 2026)</td>
    </tr>
    <tr style="background-color:#0D1117;">
      <td style="padding:8px 10px; border:1px solid #30363D;"><strong style="color:#F0F6FC;">CR-4</strong></td>
      <td style="padding:8px 10px; border:1px solid #30363D; color:#58A6FF; font-weight:700;">Medium</td>
      <td style="padding:8px 10px; border:1px solid #30363D;">§3.6, §3.6.2, §7.1 (Table 7.1-A)</td>
      <td style="padding:8px 10px; border:1px solid #30363D;">Unified canary rollout on <code>10% ([Proposed: 24h min dwell]) &rarr; 25% ([Proposed: 24h min dwell]) &rarr; 50% ([Proposed: 24h dwell]) &rarr; 100%</code> bound to automated AppConfig rollback on all 5 Table 7.1-A triggers.</td>
      <td style="padding:8px 10px; border:1px solid #30363D; color:#F59E0B; font-weight:700;">Technically Reconciled — Pending Week 0 Sign-Off (Dec 20, 2026)</td>
    </tr>
    <tr>
      <td style="padding:8px 10px; border:1px solid #30363D;"><strong style="color:#F0F6FC;">CR-5</strong></td>
      <td style="padding:8px 10px; border:1px solid #30363D; color:#D29922; font-weight:700;">High</td>
      <td style="padding:8px 10px; border:1px solid #30363D;">§10.1 (Tables 10.1-A/B, Chart 10-A), §10.2 (Table 10.2-A)</td>
      <td style="padding:8px 10px; border:1px solid #30363D;">Aligned L8/L15 (Weeks 4–5) and L9/L10/L18 (Weeks 5–6) build completion with Week 6 smoke test, Weeks 7–8 Dark Shadow mirroring, and Week 8 MRM Gate.</td>
      <td style="padding:8px 10px; border:1px solid #30363D; color:#F59E0B; font-weight:700;">Technically Reconciled — Pending Week 0 Sign-Off (Dec 20, 2026)</td>
    </tr>
    <tr style="background-color:#0D1117;">
      <td style="padding:8px 10px; border:1px solid #30363D;"><strong style="color:#F0F6FC;">CR-6</strong></td>
      <td style="padding:8px 10px; border:1px solid #30363D; color:#8B949E; font-weight:700;">Low</td>
      <td style="padding:8px 10px; border:1px solid #30363D;">§5.1 (Acceptance Criteria)</td>
      <td style="padding:8px 10px; border:1px solid #30363D;">Replaced legacy table names with canonical DDL names across all 9 RLS-enforced parent tables + default partitions.</td>
      <td style="padding:8px 10px; border:1px solid #30363D; color:#F59E0B; font-weight:700;">Technically Reconciled — Pending Week 0 Sign-Off (Dec 20, 2026)</td>
    </tr>
    <tr>
      <td style="padding:8px 10px; border:1px solid #30363D;"><strong style="color:#F0F6FC;">CR-7</strong></td>
      <td style="padding:8px 10px; border:1px solid #30363D; color:#8B949E; font-weight:700;">Low</td>
      <td style="padding:8px 10px; border:1px solid #30363D;">§15</td>
      <td style="padding:8px 10px; border:1px solid #30363D;">Reconciled §15 monorepo tree with Implementation Detail Plan Rev 1.8.</td>
      <td style="padding:8px 10px; border:1px solid #30363D; color:#F59E0B; font-weight:700;">Technically Reconciled — Pending Week 0 Sign-Off (Dec 20, 2026)</td>
    </tr>
<tr style="border-bottom:1px solid #21262D; vertical-align:top;">
  <td style="padding:10px; color:#58A6FF; font-weight:700;">CR-8</td>
  <td style="padding:10px; color:#F85149; font-weight:700;">High</td>
  <td style="padding:10px; color:#C9D1D9;">&sect;1.8, &sect;2.2 (L6), &sect;13.4 (D-10), &sect;14, &sect;15.1&ndash;15.4, &sect;16, ADR-10</td>
  <td style="padding:10px; color:#C9D1D9;">Formalizes the three-phase AI-DLC Software Factory (<code style="color:#79C0FF; background:#161B22; padding:1px 5px; border-radius:4px;">Inception &rarr; Construction &rarr; Operations</code>), 1-for-1 SDD requirement-to-test traceability (<code style="color:#79C0FF; background:#161B22; padding:1px 5px; border-radius:4px;">traceability_manifest.yaml</code>), KMS/cosign-pinned MCP/A2A tool registry (<code style="color:#79C0FF; background:#161B22; padding:1px 5px; border-radius:4px;">mcp_a2a_tool_allowlist.yaml</code>), non-bypassable sub-500ms Jev CI supervisor (<code style="color:#79C0FF; background:#161B22; padding:1px 5px; border-radius:4px;">factory_supervisor/</code>) gated from live runtime on Gate D-10, and <code style="color:#79C0FF; background:#161B22; padding:1px 5px; border-radius:4px;">02:00 UTC</code> Nightly Adversarial Red-Teaming (<code style="color:#79C0FF; background:#161B22; padding:1px 5px; border-radius:4px;">nightly-adversarial-redteam.yaml</code>) with fail-closed stage promotion freeze.</td>
  <td style="padding:10px; color:#D29922; font-weight:700;">Technically Reconciled &ndash; Pending Week 0 Sign-Off (Dec 23, 2026)</td>
</tr>
</tbody>
</table>


*End of document — Hermes AI OS AWS Enterprise Production Blueprint (PRD v1.0.7).*
