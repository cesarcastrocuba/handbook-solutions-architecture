← [Appendix I — Anti-Pattern Catalog](appendix-i-anti-pattern-catalog.md) · [Contents](../../README.md) · [Appendix K — Glossary of Terms and Acronyms](appendix-k-glossary-of-terms-and-acronyms.md) →

<a id="sec_app_j"></a>

# Appendix J — Decision Catalog

This catalog lists the recurring decisions from the Decision & Trade-off callouts of each chapter, with the options compared. The section each entry links to gives the conditions for choosing an option and the consequences.

<a id="sec_j_1"></a>

## J.1 Chapter 1: Architecture Requirements

<a id="tbl-j-1"></a>



Table J.1: Decisions from Chapter 1

| Decision | Options compared | Section |
|:---|:---|:---|
| How much structure a functional requirement needs before design starts. | Capability and outcome statement only; Use case with explicit exception paths; Executable acceptance specification | <a href="../chapters/ch01-architecture-requirements.md#sec_1_1">1.1</a> |
| How to resolve competing quality attributes before design commits to one. | Optimize each attribute against its own target; Rank scenarios and allocate a shared budget; Adopt platform defaults and revisit after launch | <a href="../chapters/ch01-architecture-requirements.md#sec_1_2">1.2</a> |
| A quality goal is often stated as an adjective. Decide how to treat it before it drives a design. | Measurable scenario with target; Assumption with owner and expiry; Constraint with source | <a href="../chapters/ch01-architecture-requirements.md#sec_1_3">1.3</a> |
| What to do when a constraint blocks the better design. | Design within the constraint; Time-boxed exception with a named risk owner; Escalate to change the constraint | <a href="../chapters/ch01-architecture-requirements.md#sec_1_4">1.4</a> |
| How to keep requirement links alive for the life of the solution. | Identifier links in a requirements tool; Links between records in version control; Narrative references only | <a href="../chapters/ch01-architecture-requirements.md#sec_1_5">1.5</a> |



<a id="sec_j_2"></a>

## J.2 Chapter 2: Architecture Principles

<a id="tbl-j-2"></a>



Table J.2: Decisions from Chapter 2

| Decision | Options compared | Section |
|:---|:---|:---|
| A principle costs effort to write and maintain, so decide how much structure each one earns. | Full anatomy for every principle; Full anatomy for binding principles, one-line guidance elsewhere; No published principles, rely on review | <a href="../chapters/ch02-architecture-principles.md#sec_2_1">2.1</a> |
| Not every justified change has a revenue indicator; decide what evidence a business case must carry. | Outcome with baseline and target; Named risk reduction with a risk owner; Bounded experiment with a stop rule | <a href="../chapters/ch02-architecture-principles.md#sec_2_2">2.2</a> |
| Decide how much structural complexity the next two years of change justify. | Modular monolith with enforced boundaries; Coarse services per capability; Extract a service later, behind an existing module boundary | <a href="../chapters/ch02-architecture-principles.md#sec_2_3">2.3</a> |
| Boundaries decay unless something enforces them; choose the enforcement that matches the team’s size. | Convention and review; Automated dependency checks in CI; Separate deployables per module | <a href="../chapters/ch02-architecture-principles.md#sec_2_4">2.4</a> |
| Ownership can be enforced at different strengths; choose one deliberately. | One owning service per fact, writes only through its API; Shared schema with per-table ownership and grants; Domain-owned data product with a published contract | <a href="../chapters/ch02-architecture-principles.md#sec_2_5">2.5</a> |
| The interaction style drives most of the operational cost; decide it explicitly. | Synchronous request and response; Asynchronous message or event; Batch file exchange | <a href="../chapters/ch02-architecture-principles.md#sec_2_6">2.6</a> |
| Where authorization lives determines how much duplication the team carries. | Authorize in each owning service; Central policy engine called by services; Authorize at the gateway only | <a href="../chapters/ch02-architecture-principles.md#sec_2_7">2.7</a> |
| Privacy controls restrict what the system can do; choose the strength deliberately. | Collect only the fields the journey needs; Pseudonymize and separate identifiers; Retain full data under strict access control | <a href="../chapters/ch02-architecture-principles.md#sec_2_8">2.8</a> |
| How a system fails is a design decision with a customer-visible consequence. | Fail fast and reject; Degrade with a fallback; Queue the work and replay | <a href="../chapters/ch02-architecture-principles.md#sec_2_9">2.9</a> |
| Scaling options differ in cost and reversibility; decide with measurement, not preference. | Scale up; Scale out; Reduce work: cache or defer | <a href="../chapters/ch02-architecture-principles.md#sec_2_10">2.10</a> |
| Instrumentation scope is a cost and privacy decision as well as a technical one. | Journey-based instrumentation; Platform default for every service; Vendor agent with automatic tracing | <a href="../chapters/ch02-architecture-principles.md#sec_2_11">2.11</a> |
| Isolation costs code now and saves migration later; pick the level the risk justifies. | Domain port with an adapter; Shared client library owned by the platform; Call the SDK directly from domain code | <a href="../chapters/ch02-architecture-principles.md#sec_2_12">2.12</a> |
| Standardization trades local fit for consistency; choose the balance deliberately. | Central platform, mandated; Paved road with a documented exception route; Team autonomy with published guidance | <a href="../chapters/ch02-architecture-principles.md#sec_2_13">2.13</a> |
| Evidence costs effort to produce and keep; decide what must be retained. | Record every decision with full evidence; Record significant decisions, sample the rest; Rely on tickets and chat history | <a href="../chapters/ch02-architecture-principles.md#sec_2_14">2.14</a> |
| When principles conflict, decide how the conflict will be resolved and recorded. | Revise the principle; Time-bound exception; Bounded design compromise | <a href="../chapters/ch02-architecture-principles.md#sec_2_15">2.15</a> |



<a id="sec_j_3"></a>

## J.3 Chapter 3: Architecture Decisions

<a id="tbl-j-3"></a>



Table J.3: Decisions from Chapter 3

| Decision | Options compared | Section |
|:---|:---|:---|
| Not every choice needs the same record. Decide the record format before writing it. | ADR; RFC then ADR; Lightweight decision log; Team standard or code review note | <a href="../chapters/ch03-architecture-decisions.md#sec_3_1">3.1</a> |
| How to treat a platform mandate set by contract or regulation. | Record the mandate as a constraint; choose the mechanism in an ADR; Record the mandate itself as the decision; Escalate the mandate for renegotiation before deciding | <a href="../chapters/ch03-architecture-decisions.md#sec_3_2">3.2</a> |
| Match the depth of the evaluation to the cost of being wrong. | Whiteboard comparison against named criteria; Qualitative matrix with a sensitivity check; Time-boxed spike or benchmark; Formal scenario-based evaluation (ATAM, <a href="../chapters/ch08-architecture-frameworks-methods-and-standards.md#sec_8_3_1">8.3.1</a>) | <a href="../chapters/ch03-architecture-decisions.md#sec_3_3">3.3</a> |
| When an accepted decision stops holding, choose how to change the record. | Supersede with a new ADR; Add an addendum to the accepted ADR; Amend while the record is still Proposed; Deprecate without a replacement | <a href="../chapters/ch03-architecture-decisions.md#sec_3_4">3.4</a> |
| Decide how much traceability to maintain before the first review asks for it. | ADR references only: requirement and interface; Full chain per significant decision; Automated links from code, tests and contracts | <a href="../chapters/ch03-architecture-decisions.md#sec_3_5">3.5</a> |



<a id="sec_j_4"></a>

## J.4 Chapter 4: Architecture Governance

<a id="tbl-j-4"></a>



Table J.4: Decisions from Chapter 4

| Decision | Options compared | Section |
|:---|:---|:---|
| Choose how authority is distributed before deciding who sits on the council. | Central architecture board; Federated domain authority; Tiered model with published classes | <a href="../chapters/ch04-architecture-governance.md#sec_4_1">4.1</a> |
| Choose how accountability attaches to each decision class. | Single accountable owner; Consensus among stakeholders; Delegated authority with escalation triggers | <a href="../chapters/ch04-architecture-governance.md#sec_4_2">4.2</a> |
| Choose how hard a guardrail should push back. | Blocking gate; Advisory warning; Scheduled drift audit | <a href="../chapters/ch04-architecture-governance.md#sec_4_3">4.3</a> |
| Choose the lightest review mechanism that controls the risk of the change. | Automated guardrail; Peer or architecture review; Architecture council or exception | <a href="../chapters/ch04-architecture-governance.md#sec_4_4">4.4</a> |
| Choose the response when a control cannot be met. | Deny and require redesign; Time-boxed exception with compensating controls; Change the policy | <a href="../chapters/ch04-architecture-governance.md#sec_4_5">4.5</a> |
| Choose how much repository tooling the organization can sustain. | Documents beside the code; Central registry with stable IDs; Graph or CMDB tooling | <a href="../chapters/ch04-architecture-governance.md#sec_4_6">4.6</a> |
| Choose how a fitness function acts on its result. | Blocking gate; Advisory report; Scheduled experiment | <a href="../chapters/ch04-architecture-governance.md#sec_4_7">4.7</a> |
| Choose what the governance report measures. | Meeting volume and attendance; Cycle time and exception age; Escaped risk and verified conditions | <a href="../chapters/ch04-architecture-governance.md#sec_4_8">4.8</a> |
| Choose how much evidence collection to automate. | Manual collection before each audit; Automate evidence for key controls; Continuous compliance for all mapped controls | <a href="../chapters/ch04-architecture-governance.md#sec_4_9">4.9</a> |
| How should a capability needed by several teams be provided? | Each team builds its own; Shared code with inner-source contribution; Platform team offering X-as-a-service; Temporary enabling team | <a href="../chapters/ch04-architecture-governance.md#sec_4_10">4.10</a> |



<a id="sec_j_5"></a>

## J.5 Chapter 5: Architecture Documentation

<a id="tbl-j-5"></a>



Table J.5: Decisions from Chapter 5

| Decision | Options compared | Section |
|:---|:---|:---|
| The size of the view set is a decision with a cost on both sides: too few views leave concerns unaddressed, and too many make staleness likely. | Minimum set: context, container and one dynamic view per critical flow; Risk-driven set: minimum plus deployment, data ownership and trust-boundary views where those risks exist; Full catalog of every element and view | <a href="../chapters/ch05-architecture-documentation.md#sec_5_1">5.1</a> |
| How much dynamic behavior to model is a scope decision: each branch is cheap to draw and expensive to keep current. | One sequence per critical flow, success path only; Sequence with failure branches plus a data-flow view; Executable interaction model or formal state machine | <a href="../chapters/ch05-architecture-documentation.md#sec_5_2">5.2</a> |
| Where the description lives decides who can keep it current and how. | Wiki or shared documents; Docs as code beside the services; Modeling tool with a shared repository | <a href="../chapters/ch05-architecture-documentation.md#sec_5_3">5.3</a> |



<a id="sec_j_6"></a>

## J.6 Chapter 6: Architecture Evaluation

<a id="tbl-j-6"></a>



Table J.6: Decisions from Chapter 6

| Decision | Options compared | Section |
|:---|:---|:---|
| The weight of an evaluation should follow the cost of being wrong, not the size of the project. Escalate when a review uncovers an unbounded risk or a disputed trade-off; record the chosen weight in the review record (<a href="../chapters/ch04-architecture-governance.md#sec_4_4">4.4</a>). | Lightweight review: checklist and a peer architect; Scenario-based workshop on the top scenarios; Full ATAM, with CBAM where options differ in cost | <a href="../chapters/ch06-architecture-evaluation.md#sec_6_1">6.1</a> |
| Who evaluates trades independence against context and cost. | Self-assessment by the design team; Peer evaluators from another team; External evaluation team | <a href="../chapters/ch06-architecture-evaluation.md#sec_6_2">6.2</a> |
| How evaluation continues after a review trades effort against how quickly a broken assumption is noticed. | Point-in-time evaluation, repeated at major milestones; Evaluation plus monitored triggers and fitness functions; Scheduled periodic re-evaluation, for example yearly | <a href="../chapters/ch06-architecture-evaluation.md#sec_6_3">6.3</a> |



<a id="sec_j_7"></a>

## J.7 Chapter 7: Solutions Architecture Artifacts

<a id="tbl-j-7"></a>



Table J.7: Decisions from Chapter 7

| Decision | Options compared | Section |
|:---|:---|:---|
| How much design documentation should precede implementation? | Tests and a short design note; ADRs plus updated views and contracts; Full chain: PRD, HLD, ADRs, ICD, LLD, test strategy, runbook | <a href="../chapters/ch07-solutions-architecture-artifacts.md#sec_7_1">7.1</a> |
| How should requirements artifacts be maintained? | One combined requirements document; Separate PRD and SRS with linked identifiers; Requirements in the backlog with scenarios in the architecture repository | <a href="../chapters/ch07-solutions-architecture-artifacts.md#sec_7_2">7.2</a> |
| Which design and decision artifacts should a change produce? | ADR plus updated views in the existing description; HLD, ADR and LLD for the affected area; RFC, HLD, ADRs and LLD | <a href="../chapters/ch07-solutions-architecture-artifacts.md#sec_7_3">7.3</a> |
| Where should the interface contract live? | ICD owned by the producer; ICD co-owned with a consumer-driven contract; ICD owned by an integration or platform team | <a href="../chapters/ch07-solutions-architecture-artifacts.md#sec_7_4">7.4</a> |
| What evidence justifies moving to the next transition state? | Incremental cohort or capability cutover; Rehearsed cutover in an agreed window; Defer the transition and close a blocking gap | <a href="../chapters/ch07-solutions-architecture-artifacts.md#sec_7_5">7.5</a> |
| How should artifact status and location be managed? | Artifacts in the code repository, reviewed with the change; A document management system with a catalog; A wiki with a maintained index and owners | <a href="../chapters/ch07-solutions-architecture-artifacts.md#sec_7_6">7.6</a> |



<a id="sec_j_8"></a>

## J.8 Chapter 8: Architecture Frameworks, Methods and Standards

<a id="tbl-j-8"></a>



Table J.8: Decisions from Chapter 8

| Decision | Options compared | Section |
|:---|:---|:---|
| How much framework should a program adopt? | Lightweight set: quality scenarios, C4, ADRs, tests; Solution set plus arc42 and a review method; Enterprise framework (TOGAF ADM, ArchiMate) on top | <a href="../chapters/ch08-architecture-frameworks-methods-and-standards.md#sec_8_1">8.1</a> |
| Which description framework should a solution use? | C4 views plus ADRs; arc42 with C4 views and ADRs; <span data-source="iso-iec-ieee-42010">ISO/IEC/IEEE 42010</span> viewpoints on top of arc42 | <a href="../chapters/ch08-architecture-frameworks-methods-and-standards.md#sec_8_2">8.2</a> |
| How much evaluation does a design need? | Peer review against a checklist; Scenario workshop on the top scenarios; Full ATAM, with CBAM where options differ in cost | <a href="../chapters/ch08-architecture-frameworks-methods-and-standards.md#sec_8_3">8.3</a> |
| How should regulatory obligations be tracked? | Obligations in the requirements register; A control and evidence matrix per solution; Enterprise compliance platform with solution mappings | <a href="../chapters/ch08-architecture-frameworks-methods-and-standards.md#sec_8_4">8.4</a> |



<a id="sec_j_9"></a>

## J.9 Chapter 9: Data Architecture

<a id="tbl-j-9"></a>



Table J.9: Decisions from Chapter 9

| Decision | Options compared | Section |
|:---|:---|:---|
| Decide how a principle will be enforced before publishing it. | Automated gate (contract test, policy-as-code, constraint); Manual review with named approver; Exception register with expiry | <a href="../chapters/ch09-data-architecture.md#sec_9_1">9.1</a> |
| Choose how consumers reach a domain’s data before choosing a platform product. | Published API or event from the owner; Governed data product in the platform; Direct read of the owner’s tables | <a href="../chapters/ch09-data-architecture.md#sec_9_2">9.2</a> |
| Choose how a consumer will obtain another domain’s data. | Synchronous call to the owner; Event-fed local replica; Governed data product | <a href="../chapters/ch09-data-architecture.md#sec_9_3">9.3</a> |
| Choose the failure behavior of a critical write path before choosing the datastore. | Refuse or queue the write (favor consistency); Accept the write locally (favor availability); Degrade to read-only | <a href="../chapters/ch09-data-architecture.md#sec_9_4">9.4</a> |



<a id="sec_j_10"></a>

## J.10 Chapter 10: Integration Architecture

<a id="tbl-j-10"></a>



Table J.10: Decisions from Chapter 10

| Decision | Options compared | Section |
|:---|:---|:---|
| Choose how the caller learns the outcome of a request. | Synchronous response within a deadline; Accepted with a status resource; Notification plus reconciliation | <a href="../chapters/ch10-integration-architecture.md#sec_10_1">10.1</a> |
| Choose how a breaking change will be delivered. | Compatible evolution (expand and contract); New major version running in parallel; New event type or resource | <a href="../chapters/ch10-integration-architecture.md#sec_10_2">10.2</a> |
| Choose where duplicate protection lives. | Consumer inbox with a unique constraint; Provider or remote idempotency key; Status query before retry | <a href="../chapters/ch10-integration-architecture.md#sec_10_3">10.3</a> |
| When the outcome of a remote call is unknown, decide how the workflow recovers. | Blind retry; Status query then reconcile; Fail and compensate | <a href="../chapters/ch10-integration-architecture.md#sec_10_4">10.4</a> |
| Choose where authorization is enforced on an integration. | At the gateway only; In the owning service; Gateway plus service | <a href="../chapters/ch10-integration-architecture.md#sec_10_5">10.5</a> |
| Choose what carries an interface. | Direct contract between owning services; Enterprise bus or iPaaS; Workflow orchestrator; Dedicated adapter service | <a href="../chapters/ch10-integration-architecture.md#sec_10_6">10.6</a> |



<a id="sec_j_11"></a>

## J.11 Chapter 11: Application Architecture

<a id="tbl-j-11"></a>



Table J.11: Decisions from Chapter 11

| Decision | Options compared | Section |
|:---|:---|:---|
| Decide when a module becomes a service. | Keep the module in the monolith; Extract one service behind its port; Extract several services at once | <a href="../chapters/ch11-application-architecture.md#sec_11_1">11.1</a> |
| Choose where transaction coordination and validation live. | Application layer handler; Domain aggregate method; Adapter or controller | <a href="../chapters/ch11-application-architecture.md#sec_11_2">11.2</a> |
| Choose how the application will serve reads before adding a projection or cache. | Direct query of the source; CQRS projection; Shared cache | <a href="../chapters/ch11-application-architecture.md#sec_11_3">11.3</a> |
| Choose how a dependency failure is isolated. | Bulkhead per dependency; Queue with bounded limits; Asynchronous step with pending state | <a href="../chapters/ch11-application-architecture.md#sec_11_4">11.4</a> |
| Choose how code is shared between services. | Versioned package in a registry; Module inside a monorepo; Deliberate duplication | <a href="../chapters/ch11-application-architecture.md#sec_11_5">11.5</a> |
| Choose how clients obtain data shaped for their experience. | One general-purpose API; One BFF per experience; Schema-based aggregation layer | <a href="../chapters/ch11-application-architecture.md#sec_11_6">11.6</a> |
| Choose how tenant data is separated in the store. | Shared tables with a tenant key and row-level policies; Separate schema or database per tenant on shared servers; Dedicated data stack per tenant or stamp | <a href="../chapters/ch11-application-architecture.md#sec_11_7">11.7</a> |



<a id="sec_j_12"></a>

## J.12 Chapter 12: Infrastructure and Cloud Architecture

<a id="tbl-j-12"></a>



Table J.12: Decisions from Chapter 12

| Decision | Options compared | Section |
|:---|:---|:---|
| Choose the foundation before choosing products. | New account or subscription in the landing zone; Shared subscription with policy and tagging; Separate landing zone or tenant | <a href="../chapters/ch12-infrastructure-and-cloud-architecture.md#sec_12_1">12.1</a> |
| Choose the connectivity and exposure model before selecting network products. | Public ingress with WAF and CDN; Private endpoint, private link or peering; Hybrid VPN or dedicated interconnect; Internal segmentation with service identity | <a href="../chapters/ch12-infrastructure-and-cloud-architecture.md#sec_12_2">12.2</a> |
| Where should service-to-service traffic policy be enforced? | Application libraries; Network policies and a gateway; Service mesh | <a href="../chapters/ch12-infrastructure-and-cloud-architecture.md#sec_12_3">12.3</a> |
| Choose how recovery will be proven. | Restore drill from backup; Failover exercise to a second region; Tabletop with the business and suppliers | <a href="../chapters/ch12-infrastructure-and-cloud-architecture.md#sec_12_4">12.4</a> |
| Choose how capacity is bought before comparing unit prices. | On-demand, autoscaled; Reserved or committed use against a measured baseline; Provision for the peak and shed or queue the excess | <a href="../chapters/ch12-infrastructure-and-cloud-architecture.md#sec_12_5">12.5</a> |
| How much intelligence should run at the site? | Thin devices, central processing; Local rules and buffering at a gateway; Full local application and inference | <a href="../chapters/ch12-infrastructure-and-cloud-architecture.md#sec_12_6">12.6</a> |
| Choose how many frameworks to apply. | One primary framework per workload; One framework plus provider lenses; Several frameworks in parallel | <a href="../chapters/ch12-infrastructure-and-cloud-architecture.md#sec_12_7">12.7</a> |



<a id="sec_j_13"></a>

## J.13 Chapter 13: Security Architecture

<a id="tbl-j-13"></a>



Table J.13: Decisions from Chapter 13

| Decision | Options compared | Section |
|:---|:---|:---|
| How much threat-modeling depth does this change justify? | Lightweight abuse-path review; STRIDE workshop on the changed flow; Full attack-tree or abuse-case study | <a href="../chapters/ch13-security-architecture.md#sec_13_1">13.1</a> |
| Which identity model fits this population? | Corporate workforce IdP; CIAM platform; Workload identity federation | <a href="../chapters/ch13-security-architecture.md#sec_13_2">13.2</a> |
| Where should resource-level authorization live? | Coarse checks at the gateway only; Central policy decision point, enforced in each service; Authorization logic in the owning service | <a href="../chapters/ch13-security-architecture.md#sec_13_3">13.3</a> |
| Where should keys live? | Provider KMS; Managed HSM; Self-managed key server | <a href="../chapters/ch13-security-architecture.md#sec_13_4">13.4</a> |
| Which ASVS level should this application target? | L1; L2; L3 | <a href="../chapters/ch13-security-architecture.md#sec_13_5">13.5</a> |
| How should this vulnerability be handled? | Patch or upgrade; Mitigate with a compensating control; Accept with an exception | <a href="../chapters/ch13-security-architecture.md#sec_13_6">13.6</a> |
| How should audit evidence be stored? | Standard log platform with retention; Append-only or WORM store; Cryptographic chaining or signing | <a href="../chapters/ch13-security-architecture.md#sec_13_7">13.7</a> |
| Which assurance route fits this supplier? | SOC 2 Type II; ISO/IEC 27001:2022 certificate; PCI DSS AoC | <a href="../chapters/ch13-security-architecture.md#sec_13_8">13.8</a> |
| How should residency be satisfied? | Regional deployment; Transfer mechanism; In-region keys and access | <a href="../chapters/ch13-security-architecture.md#sec_13_9">13.9</a> |



<a id="sec_j_14"></a>

## J.14 Chapter 14: Observability, Reliability and SRE

<a id="tbl-j-14"></a>



Table J.14: Decisions from Chapter 14

| Decision | Options compared | Section |
|:---|:---|:---|
| Sampling decides which telemetry is thrown away, and the default discards what an incident needs most. | Head-based sampling in the SDK; Tail-based sampling at the collector; Keep everything on critical journeys, sample elsewhere | <a href="../chapters/ch14-observability-reliability-and-sre.md#sec_14_1">14.1</a> |
| What should page a person? Page on symptoms that threaten the SLO; route cause-level signals to dashboards and tickets. | Multi-window burn-rate alerts on SLOs; Component threshold alerts (CPU, queue depth, error count); Synthetic probes of critical journeys | <a href="../chapters/ch14-observability-reliability-and-sre.md#sec_14_2">14.2</a> |
| How much response structure to invoke on a given day decides both speed and overhead. The role split usually starts at SEV2; what matters is that the trigger is written down. | Single responder, escalation on request; Named incident commander and role split at declaration; A standing operations team owns every incident | <a href="../chapters/ch14-observability-reliability-and-sre.md#sec_14_3">14.3</a> |
| How to meet a known peak, such as a seasonal sale or a migration cut-over. | Provision headroom for the peak; Autoscale on leading indicators; Shed and degrade deliberately | <a href="../chapters/ch14-observability-reliability-and-sre.md#sec_14_4">14.4</a> |
| How far to take business instrumentation, given that each step adds both detection and cost. | Operational metrics only; Milestone counters and ages; Milestones reconciled against authoritative records | <a href="../chapters/ch14-observability-reliability-and-sre.md#sec_14_5">14.5</a> |



<a id="sec_j_15"></a>

## J.15 Chapter 15: Deployment and Operations

<a id="tbl-j-15"></a>



Table J.15: Decisions from Chapter 15

| Decision | Options compared | Section |
|:---|:---|:---|
| How much environment separation the delivery path needs depends on the risk of the change and on how faithfully a lower environment can represent production. | Ephemeral previews plus one production-like environment; Development, test, staging and production; Production plus a shared pre-production; Blue-green production pair | <a href="../chapters/ch15-deployment-and-operations.md#sec_15_1">15.1</a> |
| How a change should be exposed depends on whether it needs reversibility, selective reach, or both. | Release flag; Canary cohort by traffic; Deploy-time configuration; No switch; deploy off-peak | <a href="../chapters/ch15-deployment-and-operations.md#sec_15_2">15.2</a> |
| The strength of the readiness gate should match the cost of being wrong in the first week of operation. | Review with a rehearsed critical failure; Evidence review without rehearsal; Progressive exposure with automatic rollback; No formal gate; rely on rollback | <a href="../chapters/ch15-deployment-and-operations.md#sec_15_3">15.3</a> |
| The right approval model is the lightest one whose evidence an auditor or an incident review would accept. | Automated, policy-based approval; Peer review with required checks; Delegated, risk-based authority; Change advisory board | <a href="../chapters/ch15-deployment-and-operations.md#sec_15_4">15.4</a> |
| The production access model trades speed during an incident against the standing exposure it creates. | Just-in-time elevation with approval and expiry; Standing named accounts with session recording; Two-person break-glass | <a href="../chapters/ch15-deployment-and-operations.md#sec_15_5">15.5</a> |



<a id="sec_j_16"></a>

## J.16 Chapter 16: Testing and Quality Verification

<a id="tbl-j-16"></a>



Table J.16: Decisions from Chapter 16

| Decision | Options compared | Section |
|:---|:---|:---|
| The portfolio shape should follow where the architecture’s risk sits, not a fixed picture. | Pyramid: most tests at unit level; Trophy or honeycomb: emphasis on integration and contract tests; Heavy end-to-end suite, as a transitional state | <a href="../chapters/ch16-testing-and-quality-verification.md#sec_16_1">16.1</a> |
| Environment strategy trades feedback speed against fidelity, and the right answer differs by test type. | Long-lived shared test environment; Ephemeral environment per change from infrastructure as code; Ephemeral environments plus a production-like environment for performance and recovery | <a href="../chapters/ch16-testing-and-quality-verification.md#sec_16_2">16.2</a> |
| Where a quality attribute is tested trades realism against risk to users and data. | Pre-production only, in a production-like environment; Production with controls: canary, feature flags and bounded fault injection; Pre-production for gates and production for confirmation | <a href="../chapters/ch16-testing-and-quality-verification.md#sec_16_3">16.3</a> |
| How much test evidence to keep trades audit readiness against storage and effort. | Pipeline logs only, kept for a short period; Structured results per release, linked to scenarios and requirements; Immutable, signed evidence retained as regulation requires | <a href="../chapters/ch16-testing-and-quality-verification.md#sec_16_4">16.4</a> |



<a id="sec_j_17"></a>

## J.17 Chapter 17: Platform Architecture

<a id="tbl-j-17"></a>



Table J.17: Decisions from Chapter 17

| Decision | Options compared | Section |
|:---|:---|:---|
| What scope should the first platform have? | Thinnest viable platform: conventions, templates and provider services; Curated provider services with guardrails and self-service; Full internal developer platform | <a href="../chapters/ch17-platform-architecture.md#sec_17_1">17.1</a> |
| Should the use of a platform capability be mandatory? | Voluntary, with measured adoption; Mandatory outcome, any compliant implementation; Mandatory capability | <a href="../chapters/ch17-platform-architecture.md#sec_17_2">17.2</a> |
| Who operates a workload that runs on the platform? | The workload team builds and runs it on platform capabilities; Platform operates the runtime; the workload team operates the application; A central operations team operates both | <a href="../chapters/ch17-platform-architecture.md#sec_17_3">17.3</a> |
| How should a golden path deliver its standards to the components it creates? | One-time scaffolding template; Versioned shared modules referenced by components; Platform-managed abstraction | <a href="../chapters/ch17-platform-architecture.md#sec_17_4">17.4</a> |
| What abstraction level should a platform capability expose? | Provider resources with guardrails; Composed building blocks; Application-level abstraction | <a href="../chapters/ch17-platform-architecture.md#sec_17_5">17.5</a> |
| How should workloads share the platform? | Namespaces in a shared runtime; Dedicated runtime per team or domain; Dedicated account or subscription per regulated scope | <a href="../chapters/ch17-platform-architecture.md#sec_17_6">17.6</a> |
| Where should a platform control be enforced? | In the template, as a default; In the pipeline, as a gate; At admission or at runtime | <a href="../chapters/ch17-platform-architecture.md#sec_17_7">17.7</a> |
| How should platform upgrades reach tenants? | Platform-wide upgrade in a maintenance window; Progressive rollout by tenant ring; Tenant-scheduled upgrade within a support window | <a href="../chapters/ch17-platform-architecture.md#sec_17_8">17.8</a> |
| Which evidence should decide the platform’s continued funding? | Adoption and experience measures; Delivery and outcome measures against baselines; Cost avoided versus the duplicated alternative | <a href="../chapters/ch17-platform-architecture.md#sec_17_9">17.9</a> |
| How should platform costs reach the consuming teams? | Central funding; Showback; Chargeback | <a href="../chapters/ch17-platform-architecture.md#sec_17_10">17.10</a> |
| How should a platform capability be sourced? | Build in-house; Buy a product or managed platform; Compose provider and open-source parts | <a href="../chapters/ch17-platform-architecture.md#sec_17_11">17.11</a> |
| Who should review the platform’s design and operation? | The platform team itself; The architecture review with consuming teams; An external or independent review | <a href="../chapters/ch17-platform-architecture.md#sec_17_12">17.12</a> |



<a id="sec_j_18"></a>

## J.18 Chapter 18: Architecture Evolution and Economics

<a id="tbl-j-18"></a>



Table J.18: Decisions from Chapter 18

| Decision | Options compared | Section |
|:---|:---|:---|
| How should a legacy capability be modernized? | Rehost or replatform the whole capability; Strangler Fig, slice by slice; Rebuild and replace in one release | <a href="../chapters/ch18-architecture-evolution-and-economics.md#sec_18_1">18.1</a> |
| How should a capability be sourced? | Build; Buy a product (licensed or SaaS); Managed platform service | <a href="../chapters/ch18-architecture-evolution-and-economics.md#sec_18_2">18.2</a> |
| How should the roadmap be sequenced? | Capability-by-capability, highest value first; Dependency-first, shared platform early; Risk-first, fragile assets early | <a href="../chapters/ch18-architecture-evolution-and-economics.md#sec_18_3">18.3</a> |



<a id="sec_j_19"></a>

## J.19 Chapter 19: AI and Machine Learning Architecture

<a id="tbl-j-19"></a>



Table J.19: Decisions from Chapter 19

| Decision | Options compared | Section |
|:---|:---|:---|
| How should an AI capability be scoped at the start? | One critical journey with a defined acceptance set; A platform with shared retrieval, evaluation and guardrails; A vendor-supplied capability with configuration only | <a href="../chapters/ch19-ai-and-machine-learning-architecture.md#sec_19_1">19.1</a> |
| Where should the model run? | Managed model API; Self-hosted model; Hybrid routing | <a href="../chapters/ch19-ai-and-machine-learning-architecture.md#sec_19_2">19.2</a> |
| How should the knowledge index be scoped? | One shared index with query-time filters; Per-tenant or per-classification indexes; Per-source or per-team indexes with federation | <a href="../chapters/ch19-ai-and-machine-learning-architecture.md#sec_19_3">19.3</a> |
| Which selection criterion should dominate? | Quality first; Residency and control first; Cost and latency first | <a href="../chapters/ch19-ai-and-machine-learning-architecture.md#sec_19_4">19.4</a> |
| Where should authorization be enforced? | At ingestion, with a filtered index per audience; At query time, using source permissions; At both, with defense in depth | <a href="../chapters/ch19-ai-and-machine-learning-architecture.md#sec_19_5">19.5</a> |
| How strict should the release gate be? | Offline gate plus sampled online review; Offline gate, canary and quality SLOs; Additional human sign-off per release | <a href="../chapters/ch19-ai-and-machine-learning-architecture.md#sec_19_6">19.6</a> |
| Which cost lever should be pulled first? | Retrieval and prompt efficiency; Model routing and sizing; Caching and batching | <a href="../chapters/ch19-ai-and-machine-learning-architecture.md#sec_19_7">19.7</a> |
| How much dynamic planning should the solution allow? | Deterministic workflow with model steps; Single agent with narrow tools; Multi-agent system | <a href="../chapters/ch19-ai-and-machine-learning-architecture.md#sec_19_8">19.8</a> |

---

← [Appendix I — Anti-Pattern Catalog](appendix-i-anti-pattern-catalog.md) · [Contents](../../README.md) · [Appendix K — Glossary of Terms and Acronyms](appendix-k-glossary-of-terms-and-acronyms.md) →
