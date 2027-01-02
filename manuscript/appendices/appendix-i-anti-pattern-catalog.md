← [Appendix H — Pattern Catalog](appendix-h-pattern-catalog.md) · [Contents](../../README.md) · [Appendix J — Decision Catalog](appendix-j-decision-catalog.md) →

<a id="sec_app_i"></a>

# Appendix I — Anti-Pattern Catalog

This catalog lists the anti-patterns described in the Common Pitfall callouts of each chapter, so that a review can scan them in one place. Each entry names the problem; the section it links to explains the consequences and what to do instead.

<a id="sec_i_1"></a>

## I.1 Chapter 1: Architecture Requirements

<a id="tbl-i-1"></a>



Table I.1: Anti-patterns from Chapter 1

| Anti-pattern | Section |
|:---|:---|
| Writing functional requirements as interface descriptions — “the system shall display an order summary page”. | <a href="../chapters/ch01-architecture-requirements.md#sec_1_1">1.1</a> |
| Optimizing one attribute locally and declaring victory. | <a href="../chapters/ch01-architecture-requirements.md#sec_1_2">1.2</a> |
| Accepting “highly available” as a requirement. | <a href="../chapters/ch01-architecture-requirements.md#sec_1_3">1.3</a> |
| Recording a team preference as a constraint. | <a href="../chapters/ch01-architecture-requirements.md#sec_1_4">1.4</a> |
| Building the traceability matrix once, at design time, and then treating it as complete. | <a href="../chapters/ch01-architecture-requirements.md#sec_1_5">1.5</a> |



<a id="sec_i_2"></a>

## I.2 Chapter 2: Architecture Principles

<a id="tbl-i-2"></a>



Table I.2: Anti-patterns from Chapter 2

| Anti-pattern | Section |
|:---|:---|
| Publishing principles as adjectives — “secure”, “scalable”, “cloud-first” — with no rationale or guardrail. | <a href="../chapters/ch02-architecture-principles.md#sec_2_1">2.1</a> |
| Building a capability map once, for a funding deck, and never updating it. | <a href="../chapters/ch02-architecture-principles.md#sec_2_2">2.2</a> |
| Choosing a service per team because the organization chart changed. | <a href="../chapters/ch02-architecture-principles.md#sec_2_3">2.3</a> |
| A “common” library that every module edits becomes a shared release dependency, and the boundaries disappear while the deployment diagram still shows separate boxes. | <a href="../chapters/ch02-architecture-principles.md#sec_2_4">2.4</a> |
| Declaring “the data warehouse is read-only” while analysts correct records there and the corrections are loaded back into production. | <a href="../chapters/ch02-architecture-principles.md#sec_2_5">2.5</a> |
| Calling a protocol choice a contract: “we use REST, so it is decoupled”. | <a href="../chapters/ch02-architecture-principles.md#sec_2_6">2.6</a> |
| Authorizing only in the user interface or the gateway. | <a href="../chapters/ch02-architecture-principles.md#sec_2_7">2.7</a> |
| Logging full request payloads for debugging convenience. | <a href="../chapters/ch02-architecture-principles.md#sec_2_8">2.8</a> |
| Adding retries to fix a flaky dependency without a deadline or an idempotency key. | <a href="../chapters/ch02-architecture-principles.md#sec_2_9">2.9</a> |
| Extrapolating capacity from instance count or from average latency. | <a href="../chapters/ch02-architecture-principles.md#sec_2_10">2.10</a> |
| Instrumenting infrastructure and calling it observability: CPU dashboards for every host, no business transaction that can be followed end to end. | <a href="../chapters/ch02-architecture-principles.md#sec_2_11">2.11</a> |
| Letting a vendor SDK shape the domain model because it was quickest at the start. | <a href="../chapters/ch02-architecture-principles.md#sec_2_12">2.12</a> |
| Reuse enforced through a shared release train: every team adopts the shared component, and every team now releases together. | <a href="../chapters/ch02-architecture-principles.md#sec_2_13">2.13</a> |
| Recording only the outcome of a decision, not the alternatives or the assumption that made it correct. | <a href="../chapters/ch02-architecture-principles.md#sec_2_14">2.14</a> |
| Publishing “prefer asynchronous integration” without an exception route. | <a href="../chapters/ch02-architecture-principles.md#sec_2_15">2.15</a> |



<a id="sec_i_3"></a>

## I.3 Chapter 3: Architecture Decisions

<a id="tbl-i-3"></a>



Table I.3: Anti-patterns from Chapter 3

| Anti-pattern | Section |
|:---|:---|
| Deciding significance by novelty — recording the unfamiliar technology and skipping the boring decision. | <a href="../chapters/ch03-architecture-decisions.md#sec_3_1">3.1</a> |
| Recording a constraint as a decision. | <a href="../chapters/ch03-architecture-decisions.md#sec_3_2">3.2</a> |
| Treating microservices, or any pattern, as a maturity level. | <a href="../chapters/ch03-architecture-decisions.md#sec_3_3">3.3</a> |
| An ADR that reads like meeting minutes: attendees, discussion and a conclusion, with no alternatives, no consequences and no trigger. | <a href="../chapters/ch03-architecture-decisions.md#sec_3_4">3.4</a> |
| Keeping traceability in a spreadsheet that a project manager updates by hand. | <a href="../chapters/ch03-architecture-decisions.md#sec_3_5">3.5</a> |



<a id="sec_i_4"></a>

## I.4 Chapter 4: Architecture Governance

<a id="tbl-i-4"></a>



Table I.4: Anti-patterns from Chapter 4

| Anti-pattern | Section |
|:---|:---|
| Publishing a governance model that names forums but not decisions. | <a href="../chapters/ch04-architecture-governance.md#sec_4_1">4.1</a> |
| Deciding by consensus because no owner was named. | <a href="../chapters/ch04-architecture-governance.md#sec_4_2">4.2</a> |
| Shipping a guardrail without a violation fixture. | <a href="../chapters/ch04-architecture-governance.md#sec_4_3">4.3</a> |
| Reviewing every change or approving none. | <a href="../chapters/ch04-architecture-governance.md#sec_4_4">4.4</a> |
| Renewing the same waiver each quarter without remediating it. | <a href="../chapters/ch04-architecture-governance.md#sec_4_5">4.5</a> |
| Storing documents in team folders with no identifiers. | <a href="../chapters/ch04-architecture-governance.md#sec_4_6">4.6</a> |
| Making a noisy check blocking. | <a href="../chapters/ch04-architecture-governance.md#sec_4_7">4.7</a> |
| Counting meetings, documents and approvals as evidence of governance. | <a href="../chapters/ch04-architecture-governance.md#sec_4_8">4.8</a> |
| Collecting screenshots in the two weeks before an audit. | <a href="../chapters/ch04-architecture-governance.md#sec_4_9">4.9</a> |
| Reorganizing teams around a new architecture diagram without moving ownership of the running system. | <a href="../chapters/ch04-architecture-governance.md#sec_4_10">4.10</a> |



<a id="sec_i_5"></a>

## I.5 Chapter 5: Architecture Documentation

<a id="tbl-i-5"></a>



Table I.5: Anti-patterns from Chapter 5

| Anti-pattern | Section |
|:---|:---|
| Documenting every view the notation allows. | <a href="../chapters/ch05-architecture-documentation.md#sec_5_1">5.1</a> |
| Drawing the success path and calling the dynamic view done. | <a href="../chapters/ch05-architecture-documentation.md#sec_5_2">5.2</a> |
| Treating documentation as a phase deliverable. | <a href="../chapters/ch05-architecture-documentation.md#sec_5_3">5.3</a> |



<a id="sec_i_6"></a>

## I.6 Chapter 6: Architecture Evaluation

<a id="tbl-i-6"></a>



Table I.6: Anti-patterns from Chapter 6

| Anti-pattern | Section |
|:---|:---|
| Treating a reviewed diagram or an approval meeting as validation. | <a href="../chapters/ch06-architecture-evaluation.md#sec_6_1">6.1</a> |
| Turning the evaluation into design by committee. | <a href="../chapters/ch06-architecture-evaluation.md#sec_6_2">6.2</a> |
| Treating the evaluation report as the end of the work. | <a href="../chapters/ch06-architecture-evaluation.md#sec_6_3">6.3</a> |



<a id="sec_i_7"></a>

## I.7 Chapter 7: Solutions Architecture Artifacts

<a id="tbl-i-7"></a>



Table I.7: Anti-patterns from Chapter 7

| Anti-pattern | Section |
|:---|:---|
| Producing every artifact for every change. | <a href="../chapters/ch07-solutions-architecture-artifacts.md#sec_7_1">7.1</a> |
| Treating the PRD as the requirements baseline and leaving quality attributes to the architect. | <a href="../chapters/ch07-solutions-architecture-artifacts.md#sec_7_2">7.2</a> |
| Writing the ADR after the work is done, as a summary that justifies what was built. | <a href="../chapters/ch07-solutions-architecture-artifacts.md#sec_7_3">7.3</a> |
| Maintaining the ICD as prose while the <span data-source="openapi-initiative-openapi-specification">OpenAPI</span> file evolves independently. | <a href="../chapters/ch07-solutions-architecture-artifacts.md#sec_7_4">7.4</a> |
| Treating design approval as permission to cut over, accept operation and declare recovery proven. | <a href="../chapters/ch07-solutions-architecture-artifacts.md#sec_7_5">7.5</a> |
| Treating approval as the end of an artifact’s life. | <a href="../chapters/ch07-solutions-architecture-artifacts.md#sec_7_6">7.6</a> |



<a id="sec_i_8"></a>

## I.8 Chapter 8: Architecture Frameworks, Methods and Standards

<a id="tbl-i-8"></a>



Table I.8: Anti-patterns from Chapter 8

| Anti-pattern | Section |
|:---|:---|
| Positioning frameworks by reputation rather than by concern. | <a href="../chapters/ch08-architecture-frameworks-methods-and-standards.md#sec_8_1">8.1</a> |
| Using an enterprise framework to document a single solution. | <a href="../chapters/ch08-architecture-frameworks-methods-and-standards.md#sec_8_2">8.2</a> |
| Running an evaluation method as a ratification ritual. | <a href="../chapters/ch08-architecture-frameworks-methods-and-standards.md#sec_8_3">8.3</a> |
| Citing a regulation by name in a design document without confirming applicability or the current edition. | <a href="../chapters/ch08-architecture-frameworks-methods-and-standards.md#sec_8_4">8.4</a> |



<a id="sec_i_9"></a>

## I.9 Chapter 9: Data Architecture

<a id="tbl-i-9"></a>



Table I.9: Anti-patterns from Chapter 9

| Anti-pattern | Section |
|:---|:---|
| Publishing principles as aspirations — “data is an asset”, “we are data-driven” — with no owner, control or exception process. | <a href="../chapters/ch09-data-architecture.md#sec_9_1">9.1</a> |
| Treating the analytical copy as the convenient source of truth: a dashboard queries the warehouse because it is faster, then a business decision depends on data that is hours old, lacks a correction path and never receives deletions. | <a href="../chapters/ch09-data-architecture.md#sec_9_2">9.2</a> |
| Confusing schema validity with trust: a contract test passes, so the data is assumed correct, while units, nullability or survivorship silently changed. | <a href="../chapters/ch09-data-architecture.md#sec_9_3">9.3</a> |
| Applying one consistency level to the whole estate — usually the strongest available — because “correctness matters”. | <a href="../chapters/ch09-data-architecture.md#sec_9_4">9.4</a> |



<a id="sec_i_10"></a>

## I.10 Chapter 10: Integration Architecture

<a id="tbl-i-10"></a>



Table I.10: Anti-patterns from Chapter 10

| Anti-pattern | Section |
|:---|:---|
| Choosing asynchronous messaging to “decouple” without designing the pending state the user will see. | <a href="../chapters/ch10-integration-architecture.md#sec_10_1">10.1</a> |
| Treating the OpenAPI document as the whole contract. | <a href="../chapters/ch10-integration-architecture.md#sec_10_2">10.2</a> |
| Treating a broker’s at-least-once delivery as end-to-end exactly-once. | <a href="../chapters/ch10-integration-architecture.md#sec_10_3">10.3</a> |
| Converting every timeout into a failure. | <a href="../chapters/ch10-integration-architecture.md#sec_10_4">10.4</a> |
| Monitoring the broker and calling it integration reliability. | <a href="../chapters/ch10-integration-architecture.md#sec_10_5">10.5</a> |
| Letting the integration layer become the application. | <a href="../chapters/ch10-integration-architecture.md#sec_10_6">10.6</a> |



<a id="sec_i_11"></a>

## I.11 Chapter 11: Application Architecture

<a id="tbl-i-11"></a>



Table I.11: Anti-patterns from Chapter 11

| Anti-pattern | Section |
|:---|:---|
| Choosing microservices before the boundaries and ownership are understood. | <a href="../chapters/ch11-application-architecture.md#sec_11_1">11.1</a> |
| Letting adapters decide business outcomes: a provider client that maps a timeout to “declined”, or a controller that sets an order to REJECTED when validation fails. | <a href="../chapters/ch11-application-architecture.md#sec_11_2">11.2</a> |
| Adding a projection or a cache to solve a performance problem that is actually a query or index problem. | <a href="../chapters/ch11-application-architecture.md#sec_11_3">11.3</a> |
| Adding retries and instances to a system whose bottleneck is a shared resource. | <a href="../chapters/ch11-application-architecture.md#sec_11_4">11.4</a> |
| Publishing a shared library that contains domain logic — an `order-utils` package with pricing rules and state transitions — because it avoids duplicating a few functions. | <a href="../chapters/ch11-application-architecture.md#sec_11_5">11.5</a> |
| Letting a BFF become a second domain layer. | <a href="../chapters/ch11-application-architecture.md#sec_11_6">11.6</a> |
| Relying on an application-level tenant filter as the only isolation control. | <a href="../chapters/ch11-application-architecture.md#sec_11_7">11.7</a> |



<a id="sec_i_12"></a>

## I.12 Chapter 12: Infrastructure and Cloud Architecture

<a id="tbl-i-12"></a>



Table I.12: Anti-patterns from Chapter 12

| Anti-pattern | Section |
|:---|:---|
| Treating “managed” as “secured”. | <a href="../chapters/ch12-infrastructure-and-cloud-architecture.md#sec_12_1">12.1</a> |
| Testing connectivity from an administrator workstation or a jump host and concluding the workload can reach the dependency. | <a href="../chapters/ch12-infrastructure-and-cloud-architecture.md#sec_12_2">12.2</a> |
| Adopting a container orchestrator as a default for a small number of services. | <a href="../chapters/ch12-infrastructure-and-cloud-architecture.md#sec_12_3">12.3</a> |
| A second region is provisioned, but DNS, identity, secrets and operational access are not replicated, so the first failover test fails at the first step and the region turns out to be a diagram rather than a recovery capability. | <a href="../chapters/ch12-infrastructure-and-cloud-architecture.md#sec_12_4">12.4</a> |
| Optimizing the invoice line that looks largest instead of the unit economics. | <a href="../chapters/ch12-infrastructure-and-cloud-architecture.md#sec_12_5">12.5</a> |
| Designing the fleet as if devices were always connected and always current. | <a href="../chapters/ch12-infrastructure-and-cloud-architecture.md#sec_12_6">12.6</a> |
| Closing framework findings by editing the questionnaire answer. | <a href="../chapters/ch12-infrastructure-and-cloud-architecture.md#sec_12_7">12.7</a> |



<a id="sec_i_13"></a>

## I.13 Chapter 13: Security Architecture

<a id="tbl-i-13"></a>



Table I.13: Anti-patterns from Chapter 13

| Anti-pattern | Section |
|:---|:---|
| Running threat modeling once at design time and filing the result. | <a href="../chapters/ch13-security-architecture.md#sec_13_1">13.1</a> |
| Treating a valid OAuth access token as proof of user identity. | <a href="../chapters/ch13-security-architecture.md#sec_13_2">13.2</a> |
| Relying on a role check at the API gateway. | <a href="../chapters/ch13-security-architecture.md#sec_13_3">13.3</a> |
| Encrypting data and treating key custody as an implementation detail. | <a href="../chapters/ch13-security-architecture.md#sec_13_4">13.4</a> |
| Relying on an unauthenticated DAST scan as the security test. | <a href="../chapters/ch13-security-architecture.md#sec_13_5">13.5</a> |
| Prioritizing only by <span data-source="cvss-4-0">CVSS</span> base score. | <a href="../chapters/ch13-security-architecture.md#sec_13_6">13.6</a> |
| Treating operational logs as an audit trail. | <a href="../chapters/ch13-security-architecture.md#sec_13_7">13.7</a> |
| Accepting a certification logo without reading its scope and period. | <a href="../chapters/ch13-security-architecture.md#sec_13_8">13.8</a> |
| Treating pseudonymized data as anonymous. | <a href="../chapters/ch13-security-architecture.md#sec_13_9">13.9</a> |
| Assuming TLS and an API gateway are sufficient. | <a href="../chapters/ch13-security-architecture.md#sec_13_10">13.10</a> |



<a id="sec_i_14"></a>

## I.14 Chapter 14: Observability, Reliability and SRE

<a id="tbl-i-14"></a>



Table I.14: Anti-patterns from Chapter 14

| Anti-pattern | Section |
|:---|:---|
| Collecting everything and controlling nothing. | <a href="../chapters/ch14-observability-reliability-and-sre.md#sec_14_1">14.1</a> |
| Setting the SLO equal to the SLA, or at 100%. | <a href="../chapters/ch14-observability-reliability-and-sre.md#sec_14_2">14.2</a> |
| Setting severity from the technical cause instead of customer impact. | <a href="../chapters/ch14-observability-reliability-and-sre.md#sec_14_3">14.3</a> |
| Sizing for the average and trusting autoscaling to cover the peak. | <a href="../chapters/ch14-observability-reliability-and-sre.md#sec_14_4">14.4</a> |
| Treating the postmortem as the end of the incident: the document is filed, the actions have no owner or date, and the team moves to the next release. | <a href="../chapters/ch14-observability-reliability-and-sre.md#sec_14_5">14.5</a> |



<a id="sec_i_15"></a>

## I.15 Chapter 15: Deployment and Operations

<a id="tbl-i-15"></a>



Table I.15: Anti-patterns from Chapter 15

| Anti-pattern | Section |
|:---|:---|
| Building a different artifact for each environment. | <a href="../chapters/ch15-deployment-and-operations.md#sec_15_1">15.1</a> |
| Keeping every flag forever. | <a href="../chapters/ch15-deployment-and-operations.md#sec_15_2">15.2</a> |
| Treating go-live as a deployment milestone. | <a href="../chapters/ch15-deployment-and-operations.md#sec_15_3">15.3</a> |
| Using the emergency route to hit a deadline. | <a href="../chapters/ch15-deployment-and-operations.md#sec_15_4">15.4</a> |
| Standing break-glass access. | <a href="../chapters/ch15-deployment-and-operations.md#sec_15_5">15.5</a> |
| Assuming every release can be rolled back. | <a href="../chapters/ch15-deployment-and-operations.md#sec_15_6">15.6</a> |



<a id="sec_i_16"></a>

## I.16 Chapter 16: Testing and Quality Verification

<a id="tbl-i-16"></a>



Table I.16: Anti-patterns from Chapter 16

| Anti-pattern | Section |
|:---|:---|
| Optimizing for a coverage number instead of for evidence. | <a href="../chapters/ch16-testing-and-quality-verification.md#sec_16_1">16.1</a> |
| Re-running the pipeline until it turns green. | <a href="../chapters/ch16-testing-and-quality-verification.md#sec_16_2">16.2</a> |
| Testing quality attributes once, before the first launch. | <a href="../chapters/ch16-testing-and-quality-verification.md#sec_16_3">16.3</a> |
| Turning test metrics into targets for teams. | <a href="../chapters/ch16-testing-and-quality-verification.md#sec_16_4">16.4</a> |



<a id="sec_i_17"></a>

## I.17 Chapter 17: Platform Architecture

<a id="tbl-i-17"></a>



Table I.17: Anti-patterns from Chapter 17

| Anti-pattern | Section |
|:---|:---|
| Calling every shared asset a platform. | <a href="../chapters/ch17-platform-architecture.md#sec_17_1">17.1</a> |
| Mandating a platform before it is better than the alternative. | <a href="../chapters/ch17-platform-architecture.md#sec_17_2">17.2</a> |
| Leaving the responsibility boundary implicit. | <a href="../chapters/ch17-platform-architecture.md#sec_17_3">17.3</a> |
| Building the portal first. | <a href="../chapters/ch17-platform-architecture.md#sec_17_4">17.4</a> |
| Offering an abstraction without an escape hatch. | <a href="../chapters/ch17-platform-architecture.md#sec_17_5">17.5</a> |
| Sharing one control plane across risk classes and environments. | <a href="../chapters/ch17-platform-architecture.md#sec_17_6">17.6</a> |
| Enforcing policy only at the last gate. | <a href="../chapters/ch17-platform-architecture.md#sec_17_7">17.7</a> |
| Coupling running workloads to the platform’s control plane. | <a href="../chapters/ch17-platform-architecture.md#sec_17_8">17.8</a> |
| Measuring the platform team’s activity instead of its consumers’ outcomes. | <a href="../chapters/ch17-platform-architecture.md#sec_17_9">17.9</a> |
| Charging back before the platform is cheaper than the alternative. | <a href="../chapters/ch17-platform-architecture.md#sec_17_10">17.10</a> |
| Building a commodity capability because it seems simple. | <a href="../chapters/ch17-platform-architecture.md#sec_17_11">17.11</a> |
| Treating the platform review as a one-off launch gate. | <a href="../chapters/ch17-platform-architecture.md#sec_17_12">17.12</a> |



<a id="sec_i_18"></a>

## I.18 Chapter 18: Architecture Evolution and Economics

<a id="tbl-i-18"></a>



Table I.18: Anti-patterns from Chapter 18

| Anti-pattern | Section |
|:---|:---|
| Treating a migration plan as a schedule rather than a risk-reduction sequence. | <a href="../chapters/ch18-architecture-evolution-and-economics.md#sec_18_1">18.1</a> |
| Comparing options on the number that is easiest to obtain. | <a href="../chapters/ch18-architecture-evolution-and-economics.md#sec_18_2">18.2</a> |
| A migration that never retires old paths is accumulation, not modernization. | <a href="../chapters/ch18-architecture-evolution-and-economics.md#sec_18_3">18.3</a> |



<a id="sec_i_19"></a>

## I.19 Chapter 19: AI and Machine Learning Architecture

<a id="tbl-i-19"></a>



Table I.19: Anti-patterns from Chapter 19

| Anti-pattern | Section |
|:---|:---|
| Reviewing an AI design as if the model were the system. | <a href="../chapters/ch19-ai-and-machine-learning-architecture.md#sec_19_1">19.1</a> |
| Starting with the most capable pattern. | <a href="../chapters/ch19-ai-and-machine-learning-architecture.md#sec_19_2">19.2</a> |
| Indexing everything and filtering at answer time. | <a href="../chapters/ch19-ai-and-machine-learning-architecture.md#sec_19_3">19.3</a> |
| Selecting a model from a public leaderboard or a single impressive demo. | <a href="../chapters/ch19-ai-and-machine-learning-architecture.md#sec_19_4">19.4</a> |
| Treating the system prompt as the security boundary. | <a href="../chapters/ch19-ai-and-machine-learning-architecture.md#sec_19_5">19.5</a> |
| Shipping prompt and index changes as configuration rather than as releases. | <a href="../chapters/ch19-ai-and-machine-learning-architecture.md#sec_19_6">19.6</a> |
| Optimizing the invoice line that is easiest to see. | <a href="../chapters/ch19-ai-and-machine-learning-architecture.md#sec_19_7">19.7</a> |
| Giving an agent a service account with the combined permissions of everyone it serves. | <a href="../chapters/ch19-ai-and-machine-learning-architecture.md#sec_19_8">19.8</a> |

---

← [Appendix H — Pattern Catalog](appendix-h-pattern-catalog.md) · [Contents](../../README.md) · [Appendix J — Decision Catalog](appendix-j-decision-catalog.md) →
