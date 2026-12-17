← [Appendix B — Reusable Artifact Schemas](appendix-b-reusable-artifact-schemas.md) · [Contents](../../README.md) · [Appendix D — Architecture Assurance Checklist](appendix-d-architecture-assurance-checklist.md) →

<a id="sec_app_c"></a>

# Appendix C — Enterprise, Product and Engineering Artifacts

This appendix holds the artifacts that surround a solution and that other roles own. <a href="#sec_c_1">C.1</a> covers the enterprise context: the vision, principles, capability map, roadmap, contract and application portfolio that enterprise architecture maintains, and from which the solution architect takes direction. <a href="#sec_c_2">C.2</a> covers the product and engineering artifacts: the business case, the product requirements, the detailed design, and the test and operational evidence. They belong to roles outside the solution architecture practice — an enterprise architect, a sponsor, a product manager, an engineering lead, a service owner — and the solution architect consumes them and must agree with them. <a href="../chapters/ch07-solutions-architecture-artifacts.md#sec_ch_7">Chapter 7</a> covers the artifacts the solution architect owns and keeps current; <a href="../chapters/ch07-solutions-architecture-artifacts.md#sec_7_1_3">7.1.3</a> shows how each artifact here relates to them.

<a id="sec_c_1"></a>

## C.1 Enterprise Context Artifacts

These artifacts belong to enterprise architecture; the solution architect takes constraints and direction from them and returns evidence and change requests. Each fiche states what the solution architect takes from the artifact and what the architect returns to its owner.

<a id="sec_c_1_1"></a>

### C.1.1 Architecture Vision

**Definition.** An Architecture Vision defines the target architecture, its business value, the agreed scope boundaries, and the guiding constraints for an initiative before detailed design begins. It aligns executive sponsors, business stakeholders, and delivery leadership on what the target state looks like and the strategic outcomes it must achieve.

<a id="tbl-c-1"></a>



Table C.1: Enterprise context fiche: Architecture Vision

| Field | Content |
|:---|:---|
| Purpose | Define agreed scope, strategic intent, and measurable business goals for an initiative |
| Owner | Enterprise Architect or Lead Architect; validated by executive business sponsors |
| What the solution architect takes | Business goals, target principles, scope boundaries, budget and time horizons, and strategic constraints — for example, cutting payment checkout latency and transaction cost |
| What the solution architect returns | Technical feasibility feedback, scope risks, early cost estimates, and change requests when constraints conflict with engineering reality |
| Reference | The Open Group, The TOGAF Standard (ADM Phase A: Architecture Vision) |
| Related chapter | <a href="../chapters/ch01-architecture-requirements.md#sec_ch_1">Chapter 1</a> (Architecture Requirements) and <a href="../chapters/ch03-architecture-decisions.md#sec_ch_3">Chapter 3</a> (Architecture Decisions) |



<a id="sec_c_1_2"></a>

### C.1.2 Architecture Principles

**Definition.** Architecture principles are general rules and guidelines that endure over time, inform decisions across systems, and reflect consensus across enterprise stakeholders. They follow the TOGAF template — name, statement, rationale, and implications — to provide testable guardrails that prevent arbitrary technology selection and architectural drift.

<a id="tbl-c-2"></a>



Table C.2: Enterprise context fiche: Architecture Principles

| Field | Content |
|:---|:---|
| Purpose | Establish enduring rules and constraints that guide and govern design and procurement decisions |
| Owner | Enterprise Architecture Review Board (ARB) or Chief Architect |
| What the solution architect takes | Enterprise constraints, decision criteria, and standard templates — for example, “Buy before Build” or “Loose Coupling across Payment Domains” |
| What the solution architect returns | Evidence of principle conformance in the Solution Architecture Description (SAD), exception requests, and evolution proposals |
| Reference | The Open Group, The TOGAF Standard (Architecture Principles template); <a href="../chapters/ch02-architecture-principles.md#sec_ch_2">Chapter 2</a> of this handbook |
| Related chapter | <a href="../chapters/ch02-architecture-principles.md#sec_ch_2">Chapter 2</a> (Architecture Principles) and <a href="../chapters/ch04-architecture-governance.md#sec_ch_4">Chapter 4</a> (Architecture Governance) |



<a id="sec_c_1_3"></a>

### C.1.3 Business Capability Map

**Definition.** A Business Capability Map provides a stable, structured hierarchy of what an organization does to execute its business model, defined independently of organization charts, software applications, or technical implementations. It organizes capabilities across tiered levels (L1 to L3) and frequently incorporates heat maps indicating strategic importance, investment focus, or process maturity — for example, using a 1-to-5 scale patterned after CMMI maturity levels.

<a id="tbl-c-3"></a>



Table C.3: Enterprise context fiche: Business Capability Map

| Field | Content |
|:---|:---|
| Purpose | Establish a common business taxonomy that connects business outcomes to supporting technology solutions |
| Owner | Enterprise Business Architect or Enterprise Architecture Practice |
| What the solution architect takes | Capability boundary definitions, domain hierarchies, and maturity or heat indicators — for example, treating “Payment Processing” as a core capability needing high reliability |
| What the solution architect returns | Solution-to-capability mappings, identification of duplicate or missing technical services, and boundary clash reports |
| Reference | Business Architecture Guild, BIZBOK Guide; The Open Group, The TOGAF Standard (Business Architecture); CMMI maturity scales (as a labeled example) |
| Related chapter | <a href="../chapters/ch01-architecture-requirements.md#sec_ch_1">Chapter 1</a> (<a href="../chapters/ch01-architecture-requirements.md#sec_1_1_1">1.1.1</a> Business Capabilities) and <a href="../chapters/ch18-architecture-evolution-and-economics.md#sec_ch_18">Chapter 18</a> (<a href="../chapters/ch18-architecture-evolution-and-economics.md#sec_18_3_2">18.3.2</a> Architecture Roadmaps) |



<a id="sec_c_1_4"></a>

### C.1.4 Architecture Roadmap

**Definition.** An Architecture Roadmap defines the sequenced path of transition architectures, intermediate plateaus, and work packages required to move an enterprise or domain from a baseline architecture to an agreed target state. It makes dependencies, legacy retirement dates, technical debt repayment windows, and risk retirement explicit over defined planning quarters or milestones.

<a id="tbl-c-4"></a>



Table C.4: Enterprise context fiche: Architecture Roadmap

| Field | Content |
|:---|:---|
| Purpose | Sequence transformation initiatives into executable transition plateaus, balancing delivery against risk retirement and legacy decommissioning |
| Owner | Enterprise Architect, collaborating with Portfolio Management and Engineering Leadership |
| What the solution architect takes | Target plateau timelines, horizon constraints, cross-initiative dependencies, and decommissioning deadlines — for example, the retirement quarter for a legacy core payment monolith |
| What the solution architect returns | Solution delivery milestones, work package sequencing, transition state definitions, and legacy endpoint retirement evidence |
| Reference | The Open Group, The TOGAF Standard (ADM Phase E: Opportunities and Solutions, and Phase F: Migration Planning) |
| Related chapter | <a href="../chapters/ch18-architecture-evolution-and-economics.md#sec_ch_18">Chapter 18</a> (Architecture Evolution and Economics, <a href="../chapters/ch18-architecture-evolution-and-economics.md#sec_18_3_2">18.3.2</a>) |



<a id="sec_c_1_5"></a>

### C.1.5 Architecture Contract and Statement of Architecture Work

**Definition.** The Statement of Architecture Work defines the scope, deliverables, budget, and acceptance criteria for an architecture engagement, while the Architecture Contract serves as the formal agreement between governing bodies and delivery teams that specifies architecture conformance criteria, quality metrics, constraints, and waiver policies during implementation. Together, they establish bilateral accountability between governance and delivery.

<a id="tbl-c-5"></a>



Table C.5: Enterprise context fiche: Architecture Contract and Statement of Architecture Work

| Field | Content |
|:---|:---|
| Purpose | Establish formal governance agreements between architecture leadership and delivery teams on scope, deliverables, and conformance criteria |
| Owner | Enterprise Architecture Review Board (ARB) or Sponsoring Organization, together with the Solution Delivery Lead |
| What the solution architect takes | Authorized scope, mandatory governance gates, compliance thresholds, review schedules, and non-negotiable service-level criteria — for example, 99.99% availability for payment authorization |
| What the solution architect returns | Solution Architecture Description (SAD), gate review submissions, compliance assessments, variance reports, and formal waiver applications |
| Reference | The Open Group, The TOGAF Standard (ADM Phase A for Statement of Architecture Work, Phase G for Architecture Contracts) |
| Related chapter | <a href="../chapters/ch04-architecture-governance.md#sec_ch_4">Chapter 4</a> (Architecture Governance, <a href="../chapters/ch04-architecture-governance.md#sec_4_4">4.4</a> Architecture Review and Assurance) |



<a id="sec_c_1_6"></a>

### C.1.6 Application Portfolio

**Definition.** An Application Portfolio is the governed inventory of software systems and applications deployed across an organization, tracking their business capabilities, technical health, ownership, operating costs, and lifecycle disposition. Portfolio management frameworks — for example, Gartner’s TIME model: Tolerate, Invest, Migrate, Eliminate — categorize systems by business value and technical fitness to drive modernization and retirement decisions.

<a id="tbl-c-6"></a>



Table C.6: Enterprise context fiche: Application Portfolio

| Field | Content |
|:---|:---|
| Purpose | Maintain the inventory of enterprise systems, evaluating technical health, business fitness, operating costs, and lifecycle disposition |
| Owner | Enterprise Architect or Application Portfolio Manager |
| What the solution architect takes | Baseline system catalogs, application lifecycle statuses, technical debt assessments, and portfolio dispositions — for example, whether a payment reconciliation batch is slated to be eliminated or migrated |
| What the solution architect returns | Application catalog updates, runtime asset metadata, integration endpoints, and technical fitness assessments |
| Reference | The Open Group, The TOGAF Standard (Application Portfolio Catalog); Gartner’s TIME model (labeled example: Tolerate, Invest, Migrate, Eliminate) |
| Related chapter | <a href="../chapters/ch18-architecture-evolution-and-economics.md#sec_ch_18">Chapter 18</a> (<a href="../chapters/ch18-architecture-evolution-and-economics.md#sec_18_1">18.1</a> Modernization and Migration) and <a href="../chapters/ch07-solutions-architecture-artifacts.md#sec_ch_7">Chapter 7</a> (<a href="../chapters/ch07-solutions-architecture-artifacts.md#sec_7_5_1">7.5.1</a> Migration and Transition Plan) |



<a id="sec_c_2"></a>

## C.2 Product and Engineering Artifacts

Product and engineering artifacts record what the solution must achieve, how each component is built, and how it is verified and operated. Their audience includes the business as well as the delivery teams, which makes clarity and testability their dominant quality criteria. <a href="#fig-c-1">Figure C.1</a> shows how the requirements artifacts feed the gate into design.



<a id="fig-c-1"></a>

![Requirements artifacts and the gate into design](../../assets/diagrams/rendered/ch14-requirements.png)

*Figure C.1: Requirements artifacts and the gate into design*



<a id="sec_c_2_1"></a>

### C.2.1 BRD and Business Case

**Definition.** A Business Requirements Document (BRD) captures business outcomes, scope, stakeholders, benefits and constraints, while the business case compares expected value, cost, alternatives and risk over a stated time horizon.

**Purpose.** Together they justify the investment and define what “success” means in business terms. They inform the funding decision, the scope boundary and the benefit that later architecture trade-offs are measured against, and they give the architect the change drivers that a modernization or sourcing decision must serve.

**What it includes.** Quantified benefits separated from assumptions, a named decision owner, the alternatives considered and the consequence of not proceeding (<a href="#tbl-c-7">Table C.7</a>). A BRD that dictates implementation prematurely restricts viable designs; the document should state the outcome and the constraints, not choose the technology. The fiche gives the minimum content and the quality test for both the requirement document and the business case; attach the case as an annex when the funding decision and the requirement document are separate.

<a id="tbl-c-7"></a>



Table C.7: Artifact fiche: BRD and business case

| Field | Content |
|:---|:---|
| Purpose | Justify the investment and fix the business outcome, scope and benefit |
| Audience | Sponsor, finance, steering group, architecture and delivery leads |
| Owner | Business sponsor; the architect advises and reviews feasibility |
| Mandatory when | New investment, significant scope change or a regulated commitment |
| Minimum content | Outcomes, scope, stakeholders, quantified benefits, costs, alternatives, risks, constraints, decision owner |
| Quality criteria | Benefits quantified and dated; assumptions separated from facts; cost horizon stated; alternatives compared; scope exclusions explicit |
| Related artifacts | PRD (<a href="#sec_c_2_2">C.2.2</a>), quality scenarios (<a href="../chapters/ch07-solutions-architecture-artifacts.md#sec_7_2">7.2</a>), ADRs funding architectural constraints, review record (<a href="../chapters/ch07-solutions-architecture-artifacts.md#sec_7_5_4">7.5.4</a>) |
| Example | Checkout replacement: 18-month horizon, cost per order reduced by a stated amount, provider fees and migration cost included, do-nothing option priced |



**Why it is needed.** A business case that counts only build cost, or a BRD whose benefits are adjectives, cannot support a later trade-off: every option appears equally justified and the cheapest-looking one wins. The evidence is a funded decision whose benefit, cost and risk assumptions can be re-read when the architecture changes, and a scope statement that names what is excluded.

<a id="sec_c_2_2"></a>

### C.2.2 PRD

**Definition.** The Product Requirements Document (PRD) specifies the product problem, target users, journeys, functional requirements with acceptance criteria, success metrics, priorities, accessibility needs, assumptions and exclusions.

**Purpose.** The PRD connects business intent to something a design and a test can act on. It informs journey design, prioritization and acceptance, and it is the artifact product, engineering and design use to agree what is in scope before architecture commits to a shape.

**What it includes.** User journeys with acceptance criteria, prioritized functional requirements, success metrics, accessibility and localization needs, dependencies, assumptions and explicit exclusions (<a href="#tbl-c-8">Table C.8</a>). It links to, rather than restates, the quality scenarios that make non-functional requirements measurable.

<a id="tbl-c-8"></a>



Table C.8: Artifact fiche: PRD

| Field | Content |
|:---|:---|
| Purpose | Define the product problem, users, journeys and acceptance criteria |
| Audience | Product, engineering, design, QA, business owners |
| Owner | Product manager; engineering and design contribute |
| Mandatory when | A new product capability or a material change to an existing journey |
| Minimum content | Problem, users and jobs, journeys, functional requirements with acceptance criteria, success metrics, priorities, accessibility, assumptions, exclusions |
| Quality criteria | Every requirement has an acceptance criterion; scope boundaries explicit; priorities justified; metrics measurable and owned |
| Related artifacts | BRD (<a href="#sec_c_2_1">C.2.1</a>), quality scenarios (<a href="../chapters/ch07-solutions-architecture-artifacts.md#sec_7_2">7.2</a>), HLD (<a href="../chapters/ch07-solutions-architecture-artifacts.md#sec_7_3_1">7.3.1</a>), test strategy (<a href="#sec_c_2_4">C.2.4</a>) |
| Example | Payment confirmation: journeys for pay-now and pay-later, acceptance criteria for pending state, metric for confirmation conversion |



**Why it is needed.** Unbounded scope and ambiguous acceptance criteria cause architecture churn: design starts, the requirement moves, and the work is re-planned instead of reviewed. A PRD without exclusions invites every stakeholder to assume their need is included. The evidence is a requirement set where each item can be accepted or rejected by a test, and a scope boundary the sponsor has seen.

<a id="sec_c_2_3"></a>

### C.2.3 LLD / TDD — Low-Level or Technical Design Document

**Definition.** The Low-Level Design (LLD), also called Technical Design Document (TDD), details modules, interfaces, schemas, algorithms, state transitions, error handling, concurrency, idempotency, observability, configuration and rollout.

**Purpose.** The LLD turns an approved high-level design into something an engineer can implement and a reviewer can check for failure behavior. It informs implementation sequencing, test design and operational readiness, and it records the decisions that are too local for an ADR but too consequential to leave in a code review comment.

**What it includes.** Component responsibilities and sequence flows, data schemas and state transitions, failure modes with timeouts, retries and idempotency, deployment configuration and secret handling, test strategy and observability instrumentation, and migration, rollout and rollback (<a href="#tbl-c-9">Table C.9</a>). The acronym TDD also means Test-Driven Development, so expand it on first use.

<a id="tbl-c-9"></a>



Table C.9: Artifact fiche: LLD / TDD

| Field | Content |
|:---|:---|
| Purpose | Make the implementation plan reviewable, especially its failure behavior |
| Audience | Implementing engineers, reviewers, QA, operations |
| Owner | Lead engineer for the component |
| Mandatory when | The component is complex, stateful, concurrent or carries material failure risk |
| Minimum content | Responsibilities, sequence flows, schemas and states, error and timeout behavior, retries and idempotency, configuration and secrets, tests, observability, rollout and rollback |
| Quality criteria | Every external call has a timeout and an unknown-outcome path; state transitions enumerated; duplicates and ordering handled; rollback stated |
| Related artifacts | HLD (<a href="../chapters/ch07-solutions-architecture-artifacts.md#sec_7_3_1">7.3.1</a>), ADR (<a href="../chapters/ch07-solutions-architecture-artifacts.md#sec_7_3_2">7.3.2</a>), ICD and schemas (<a href="../chapters/ch07-solutions-architecture-artifacts.md#sec_7_4_1">7.4.1</a>), threat model (<a href="../chapters/ch07-solutions-architecture-artifacts.md#sec_7_4_3">7.4.3</a>), tests (<a href="#sec_c_2_4">C.2.4</a>) |
| Example | Payment-attempt state machine with idempotency key, provider timeout path and reconciliation job |



**Why it is needed.** Over-detailed design too early constrains discovery, and undocumented complexity slows review: a reviewer cannot see the failure paths in a diagram that only shows the happy path. The evidence is a document in which each external dependency has a defined timeout, each state has an exit, and the rollback is described in operational terms.

<a id="sec_c_2_4"></a>

### C.2.4 Test and Verification Artifacts

**Definition.** Test and verification artifacts are the test strategy, plans, acceptance criteria, performance baselines, resilience reports and fitness functions that provide evidence that the design meets its requirements.

**Purpose.** They inform release decisions and architecture reviews by showing which claims have been demonstrated and under what conditions. They also inform design: a requirement that cannot be tested cheaply is a signal that the architecture is hard to verify.

**What it includes.** A strategy that maps priority quality scenarios to test types and gates, test data and environments, performance and resilience baselines with workload and limits, and fitness functions that run continuously (<a href="#tbl-c-10">Table C.10</a>). Each test records the version, environment, workload and result so that a green result can be reproduced.

<a id="tbl-c-10"></a>



Table C.10: Artifact fiche: test strategy and verification reports

| Field | Content |
|:---|:---|
| Purpose | Demonstrate that functional and quality requirements are met, and at what cost |
| Audience | Engineering, QA, architecture review, release approval, operations |
| Owner | QA lead with engineering; the architect owns the scenario-to-test mapping |
| Mandatory when | Every release with quality obligations, and every architecture review claiming a quality attribute |
| Minimum content | Scope, levels and portfolio shape, scenario-to-test map, environments and data, tooling and automation, gates and exit criteria, non-functional and security testing, responsibilities, reporting |
| Quality criteria | Every priority scenario has a test; pass criteria numeric; workload and failure conditions realistic; results reproducible; limitations stated |
| Related artifacts | Quality scenarios (<a href="../chapters/ch07-solutions-architecture-artifacts.md#sec_7_2">7.2</a>), ADRs (<a href="../chapters/ch07-solutions-architecture-artifacts.md#sec_7_3_2">7.3.2</a>), ICD (<a href="../chapters/ch07-solutions-architecture-artifacts.md#sec_7_4_1">7.4.1</a>), SLOs (<a href="#sec_c_2_5">C.2.5</a>) |
| Example | Checkout: load at 500 submissions/s, duplicate-event injection, provider-timeout test and a fitness function for contract compatibility |



**Why it is needed.** Green unit tests do not establish end-to-end reliability, and a benchmark under ideal conditions does not establish resilience. Test evidence without workload, environment and limits is not evidence, because nobody can tell what was actually demonstrated. The evidence is a strategy with a scenario-to-test map, and reports that name the version, conditions, results and unverified claims.

<a id="sec_c_2_5"></a>

### C.2.5 Operational Artifacts

**Definition.** Operational artifacts are the runbooks, playbooks, SLOs, dashboards, alert catalogs, deployment and rollback plans, DR plans and support handover material that define how the service is operated; Chapters <a href="../chapters/ch14-observability-reliability-and-sre.md#sec_ch_14">14</a> and <a href="../chapters/ch15-deployment-and-operations.md#sec_ch_15">15</a> own the practices they encode.

**Purpose.** They inform the operating team’s ability to detect, diagnose, recover and change the service without the architects present. They also inform design: a service that cannot be described in a runbook is usually a service whose failure behavior is not understood.

**What it includes.** Runbooks for routine and failure procedures, SLOs with error budgets, dashboards and alerts with owners, deployment and rollback steps, DR assumptions and tested recovery times, and the support handover record (<a href="#tbl-c-11">Table C.11</a>). The operations team accepts the artifacts before first production use, not after.

<a id="tbl-c-11"></a>



Table C.11: Artifact fiche: runbook, SLOs and DR plan

| Field | Content |
|:---|:---|
| Purpose | Make the service operable, recoverable and supportable by a named team |
| Audience | On-call engineers, SRE, support, incident management |
| Owner | Service owner, with SRE for SLOs and recovery |
| Mandatory when | Before first production use, and whenever a failure mode or dependency changes |
| Minimum content | Runbook procedures, escalation, SLOs and error budget, dashboards and alerts, deploy and rollback, backup and restore, RTO/RPO, DR exercise record, known failure modes |
| Quality criteria | Every alert names an action; recovery steps tested; SLO measures a user outcome; RTO/RPO demonstrated rather than asserted; on-call can execute without the author |
| Related artifacts | HLD (<a href="../chapters/ch07-solutions-architecture-artifacts.md#sec_7_3_1">7.3.1</a>), design failure modes (<a href="#sec_c_2_3">C.2.3</a>), test reports (<a href="#sec_c_2_4">C.2.4</a>), review record (<a href="../chapters/ch07-solutions-architecture-artifacts.md#sec_7_5_4">7.5.4</a>) |
| Example | Payment service runbook: provider-degradation procedure, pending-payment reconciliation query, restore drill result and error-budget policy |



**Why it is needed.** A technically complete application is not ready for production without them: incident response becomes improvisation, and recovery objectives remain claims. Runbooks written by the author and never exercised fail at the moment they are needed. The evidence is a runbook exercised by someone other than its author, an SLO measured from a user-visible signal, and a restore or failover result with a measured time.

---

← [Appendix B — Reusable Artifact Schemas](appendix-b-reusable-artifact-schemas.md) · [Contents](../../README.md) · [Appendix D — Architecture Assurance Checklist](appendix-d-architecture-assurance-checklist.md) →
