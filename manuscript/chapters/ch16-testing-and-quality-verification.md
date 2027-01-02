← [15. Deployment and Operations](ch15-deployment-and-operations.md) · [Contents](../../README.md) · [17. Platform Architecture](ch17-platform-architecture.md) →

<a id="sec_ch_16"></a>

# 16. Testing and Quality Verification

A test strategy states how the solution will be shown to meet its functional and quality requirements, at what cost and with which feedback speed. Defining it is an architectural responsibility: the shape of the architecture determines what can be tested cheaply, and the test strategy determines whether the architecture’s claims can be trusted. This chapter covers the strategy and its levels, the environments, data and gates that run it, the testing of quality attributes, and the effectiveness and evidence of the suite. <a href="ch06-architecture-evaluation.md#sec_ch_6">Chapter 6</a> decides which claims matter most; Section C.2.4 describes the test artifacts.

> [!NOTE]
>
> ### When to Use This Chapter
>
> - Writing or reviewing a test strategy for a new solution or a major change.
> - Choosing test levels, environments, test data and quality gates.
> - Planning performance, failure, security, data-migration and accessibility testing.
> - Judging whether the suite is effective and whether its evidence can support a release or an audit.

> [!TIP]
>
> ### Key Takeaway
>
> Tests are the evidence behind every architectural claim. Derive them from the priority quality scenarios, run each at the cheapest level that can see the defect, keep the suite reliable enough that a red result is believed, and record results so that a release decision or an audit can rely on them.

<a id="sec_16_1"></a>

## 16.1 Test Strategy

The strategy is the plan for verification. The units below cover what it contains, the levels it uses, their proportions and how quality scenarios become tests.

The solution test strategy decides what must be proven across systems. Each team then designs its own portfolio of tests. The *Software Architecture Handbook* sets out the complete test portfolio for one system in [Section 16.8](https://github.com/cesarcastrocuba/handbook-software-architecture/blob/read/manuscript/chapters/ch16-testable-architecture.md#sec-test-portfolio).

<a id="sec_16_1_1"></a>

### 16.1.1 Contents of a Test Strategy

**Definition.** A test strategy is a short living document that fixes what is verified, at which level, with which environments and data, and against which gate — proportionate to risk, and far shorter than a catalog of test cases.

**Purpose.** The strategy exists so that verification is designed rather than improvised. It sets how much risk each quality attribute carries and therefore how much testing it earns, and it names who decides when evidence is sufficient. Proportionality is the whole point: a payment path and a marketing page do not deserve the same gate.

**What it includes.** At a minimum: scope and quality objectives, test levels and the proportion between them, and how quality scenarios map to tests. Test environments and test data, tooling and automation in the pipeline, quality gates and exit criteria, non-functional and security testing, responsibilities, and how results are reported and kept. Each element is short — a paragraph or a table — and each names an owner, so the document stays usable after the author moves on.

**Why it is needed.** Without a strategy, coverage of quality attributes is accidental, the suite grows wherever testing is easy, and release decisions rest on opinion and the confidence of the loudest person in the room. A strategy that has grown into a catalog of test cases has failed differently: nobody reads it, so it describes a system that no longer exists. The evidence is a current strategy, gate results in the pipeline, and a scenario-to-test mapping that a reviewer can check.

<a id="sec_16_1_2"></a>

### 16.1.2 Test Levels

**Definition.** A test level is a scope at which verification runs; each level trades fidelity for speed and cost, and no single level proves a system.

**Purpose.** Levels exist so that each defect is caught at the cheapest scope that can see it. A logic error should fail in milliseconds on a developer’s machine, not in a staging environment a day later, and a cross-service compatibility break should fail in the provider’s pipeline rather than in production.

**What it includes.** The strategy defines the levels in <a href="#tbl-16-1">Table 16.1</a>, each with a typical owner and a runtime budget. **Contract testing** deserves particular attention in distributed architectures: in consumer-driven contract testing, each consumer publishes the interactions it relies on and the provider’s pipeline verifies them, so incompatible changes are caught before deployment without a shared integration environment. <a href="ch10-integration-architecture.md#sec_10_2_4">Section 10.2.4</a> defines the compatibility rules these tests enforce.

<a id="tbl-16-1"></a>



Table 16.1: Test levels, what they prove and what they cost

| Level | What it proves | Speed and cost | Typical owner |
|:---|:---|:---|:---|
| Unit | A function or class behaves correctly in isolation | Milliseconds; cheapest | Developers |
| Component | A service or module works with its own dependencies replaced or contained | Seconds | Development team |
| Architecture | The code obeys the agreed dependency and layer rules and the pipeline fails when it does not | Seconds; runs in every pipeline | Architecture owner and development team |
| Integration | Components work with real infrastructure such as a database or broker | Seconds to minutes | Development team |
| Contract | A provider still satisfies what its consumers expect, without deploying both | Seconds; runs in each pipeline | Provider and consumer teams |
| End-to-end | A critical user journey works across the deployed system | Minutes; brittle and expensive | Shared or quality team |
| Exploratory | Unexpected behavior that scripted tests miss | Manual, time-boxed | Testers and product |



**Why it is needed.** Without declared levels the same behavior is tested three times at the most expensive scope, or a critical path is tested nowhere because everyone assumed another team owned it. Architecture tests are the level most often missing: dependency and layering rules are documented, reviewed and then enforced by nobody, so the diagram and the code diverge quietly. The evidence is an owner and a runtime budget per level, and a suite where a failure at one level is not duplicated at the next.

<a id="sec_16_1_3"></a>

### 16.1.3 Shape of the Test Portfolio

**Definition.** Portfolio shape is the distribution of tests across levels and the feedback each level gives.

**Purpose.** Shape is the lever on feedback speed and trust. A portfolio weighted toward fast, deterministic levels tells a developer within minutes whether a change is sound; one weighted toward slow, shared tests tells them the next morning, and usually about someone else’s change. <a href="#fig-16-1">Figure 16.1</a> shows the test portfolio shape from unit tests to end-to-end journeys.



<a id="fig-16-1"></a>

![Test portfolio shape from unit tests to end-to-end journeys](../../assets/diagrams/rendered/ch12-test-portfolio.png)

*Figure 16.1: Test portfolio shape from unit tests to end-to-end journeys*



**What it includes.** The **test pyramid** recommends many fast unit tests, fewer integration tests and very few end-to-end tests. Variants adapt the balance to the architecture: the testing trophy emphasizes integration tests, and the honeycomb emphasizes service-level integration and contract tests for microservices. All of them reject the inverted pyramid — or “ice-cream cone” — of many slow, manual end-to-end tests. The proportions are illustrative rather than prescribed; what matters is that the cheap levels carry the volume and the expensive levels carry only the journeys whose failure would be severe.

**Why it is needed.** The inverted pyramid gives late, unreliable feedback, and an unreliable suite is worse than a small one because it teaches the team to ignore red builds. End-to-end tests also fail for reasons unrelated to the change — shared data, environment drift, a peer team’s deployment — so their failures stop carrying information. The evidence is the distribution of suite runtime, a measured flake rate per level (<a href="#sec_16_2_3">16.2.3</a>), and escaped defects attributed to the level that should have caught them (<a href="#sec_16_4_2">16.4.2</a>).

<a id="sec_16_1_4"></a>

### 16.1.4 Deriving Tests from Quality Scenarios

**Definition.** Deriving tests from scenarios maps each priority quality scenario (<a href="ch01-architecture-requirements.md#sec_1_3">1.3</a>) to at least one verification method with a measurable pass criterion.

**Purpose.** This is where evaluation and execution meet: the scenarios ranked during evaluation (<a href="ch06-architecture-evaluation.md#sec_6_1_2">6.1.2</a>) become the acceptance criteria for testing, so effort follows risk instead of whatever is easiest to automate. It also makes coverage of quality attributes visible, which functional coverage metrics never do.

**What it includes.** The mapping has one row per priority scenario: the verification method and the section that defines how to run it. <a href="#tbl-16-2">Table 16.2</a> is a starting point rather than a rule — a scenario may need more than one method, and a method may serve several scenarios.

<a id="tbl-16-2"></a>



Table 16.2: Quality attributes and the verification method that produces evidence

| Quality attribute | Verification method | Section |
|:---|:---|:---|
| Performance and scalability | Load, stress and soak tests at the stated workload | <a href="#sec_16_3_1">16.3.1</a> |
| Availability and resilience | Fault injection and zone-failure exercises | <a href="ch14-observability-reliability-and-sre.md#sec_14_4_1">14.4.1</a>; <a href="#sec_16_3_1">16.3.1</a> |
| Recoverability | Timed restore and failover exercises | <a href="ch12-infrastructure-and-cloud-architecture.md#sec_12_4">12.4</a> |
| Security | ASVS-mapped tests, SAST, SCA, authenticated DAST, penetration tests | <a href="ch13-security-architecture.md#sec_13_5">13.5</a>; <a href="#sec_16_3_2">16.3.2</a> |
| Data correctness and compatibility | Migration rehearsals, reconciliation and contract tests | <a href="#sec_16_3_3">16.3.3</a> |
| Maintainability and modularity | Architecture tests and other fitness functions | <a href="#sec_16_3_5">16.3.5</a>, <a href="ch06-architecture-evaluation.md#sec_6_3_1">6.3.1</a> |
| Usability and accessibility | Assistive-technology and user testing | <a href="ch01-architecture-requirements.md#sec_1_2_11">1.2.11</a>; <a href="#sec_16_3_4">16.3.4</a> |
| Interface compatibility | Contract tests | <a href="#sec_16_1_2">16.1.2</a> |



Scenarios for AI components need a test that measures a rate rather than a single outcome, because the same input can produce different outputs. Map each to an evaluation over a golden set with acceptance thresholds, adversarial cases for injection and leakage, and repeated runs to measure variance. Use it as a release gate like any other level; <a href="ch19-ai-and-machine-learning-architecture.md#sec_ch_19">Chapter 19</a> (<a href="ch19-ai-and-machine-learning-architecture.md#sec_19_6_1">19.6.1</a>) describes offline evaluation and 19.8.5 the evaluation of agent trajectories.

**Why it is needed.** A scenario with no test is a claim, and a test with no scenario is effort of unknown value. When the mapping is missing, the untested attributes are exactly the ones that are hard to test — availability, recovery, security — which are also the ones whose failure is most expensive. The evidence is a scenario-to-test matrix with a recorded result per priority scenario, which is the artifact the review checklist asks for.

**Example.** When the checkout team added the order-history endpoint, the strategy changed by two rows rather than two pages: a consumer-driven contract test for the mobile client and a performance scenario at the expected query rate. The endpoint’s unit and component tests followed the existing proportions, and no new end-to-end journey was added, because the journey was already covered and the risk sat in the contract.

> [!WARNING]
>
> ### Common Pitfall
>
> Optimizing for a coverage number instead of for evidence. A team raises line coverage while the untested attributes — recovery, security, failure behavior — stay untested, and the dashboard reports success until the first outage. Tie gates to priority scenarios and critical paths, not to a global percentage, and review which scenarios still have no result.

> [!IMPORTANT]
>
> ### Decision & Trade-off
>
> The portfolio shape should follow where the architecture’s risk sits, not a fixed picture.
>
> | Option | Choose when | Consequences |
> |:---|:---|:---|
> | Pyramid: most tests at unit level | Logic-heavy components with few integrations | Fast, cheap feedback; misses wiring and configuration faults |
> | Trophy or honeycomb: emphasis on integration and contract tests | Services whose risk lies in interactions with stores, brokers and other services | Catches integration faults early; slower tests need contained dependencies |
> | Heavy end-to-end suite, as a transitional state | Legacy system without seams for lower-level tests | Some protection where nothing else is possible; slow, flaky and expensive, so plan to add seams |

<a id="sec_16_2"></a>

## 16.2 Environments, Data and Pipelines

Tests are only as meaningful as the conditions they run in and only as useful as the trust their results earn. The units below cover environments and data, the gates that act on results, and the reliability that makes those gates credible.

<a id="sec_16_2_1"></a>

### 16.2.1 Test Environments and Data

**Definition.** A test environment is the deployed configuration in which a test runs; test data is the state it starts from.

**Purpose.** Results are meaningful only when the environment and data resemble the conditions the claim is about. A latency target measured on an idle environment, or a recovery drill against an empty database, produces a number that cannot support a decision. <a href="#fig-16-2">Figure 16.2</a> shows the environment and test-data flow from infrastructure as code to a gate decision.



<a id="fig-16-2"></a>

![Environment and test-data flow from infrastructure as code to a gate decision](../../assets/diagrams/rendered/ch12-test-environment-flow.png)

*Figure 16.2: Environment and test-data flow from infrastructure as code to a gate decision*



**What it includes.** Prefer short-lived environments created on demand from infrastructure as code over long-lived shared test environments, which drift and become bottlenecks (<a href="ch15-deployment-and-operations.md#sec_15_1_4">15.1.4</a>); <a href="ch15-deployment-and-operations.md#sec_15_1_5">Section 15.1.5</a> sets out which tests and operational practices belong to each environment. Use service virtualization or contained dependencies for components outside the team’s control, and contract tests instead of large shared integration environments. Test data is synthetic or masked; production personal data is not copied into test environments (<a href="ch13-security-architecture.md#sec_13_4_3">13.4.3</a>). Keep the environments that validate performance and recovery close enough to production to make their results meaningful, and document the differences that remain.

**Why it is needed.** Shared environments accumulate undocumented changes until nobody can explain a failure, and they serialize teams behind a single booking calendar. Copying production data is worse than slow: it turns a test convenience into a privacy incident with a regulatory consequence. The evidence is environment definitions held as code, a recorded provenance for test data, and a written difference between the performance environment and production.

<a id="sec_16_2_2"></a>

### 16.2.2 Quality Gates, Shift-Left and Shift-Right

**Definition.** A quality gate is an automated decision point that blocks promotion when defined evidence is missing or failing.

**Purpose.** Gates enforce the strategy without a meeting. They make the agreed threshold the path of least resistance, so quality does not depend on who is reviewing at 6 p.m. before a release.

**What it includes.** Gates run fast tests on every change and broader suites before promotion, with explicit thresholds for coverage of critical paths, security findings and performance regressions. **Shift-left** moves verification earlier — design reviews, threat modeling, test-driven development (TDD) and behavior-driven development (BDD) with executable specifications. **Shift-right** continues verification in production through canary analysis, synthetic monitoring, feature flags and controlled chaos experiments (<a href="ch14-observability-reliability-and-sre.md#sec_14_4_1">14.4.1</a>, <a href="ch15-deployment-and-operations.md#sec_15_1_2">15.1.2</a>). Neither replaces the other: shift-left cannot reproduce production traffic, and shift-right cannot tell you before merge that the change is wrong.

**Why it is needed.** A gate that only warns is a gate that is ignored, and a gate that blocks on flaky tests is bypassed within weeks — after which every gate is suspect, including the ones that work. Gates also concentrate risk when they are the only defense: a threshold on coverage of critical paths says nothing about whether those paths are the right ones. The evidence is gate results per change, bypass records with an owner and an expiry, and trends in escaped defects and test reliability.

<a id="sec_16_2_3"></a>

### 16.2.3 Test Reliability and Flaky Tests

**Definition.** A flaky test passes and fails on the same code and configuration; test reliability is the share of runs whose result reflects the change under test.

**Purpose.** A suite is useful only while its red results are believed. Reliability decides whether gates (<a href="#sec_16_2_2">16.2.2</a>) can block promotion and whether developers investigate a failure or simply run the suite again.

**What it includes.** <a href="#tbl-16-3">Table 16.3</a> lists the common causes. Measure the flake rate per test and per level by re-running failures on unchanged code. Quarantine a flaky test out of the blocking gate with an owner and an expiry date, and fix or delete it before that date. Automatic retries may keep the pipeline moving, but report them, because a retry that passes can hide a real intermittent defect as easily as a flaky test. Remove the causes by design: data created per test, controlled clocks, waits on conditions instead of fixed sleeps, contained dependencies and ephemeral environments (<a href="#sec_16_2_1">16.2.1</a>). Watch suite runtime as well, because a slow suite runs less often and its failures arrive too late to help.

<a id="tbl-16-3"></a>



Table 16.3: Common causes of flaky tests and their remedies

| Cause | Symptom | Remedy |
|:---|:---|:---|
| Timing and asynchronous waits | Fails under load or on slow runners | Wait for a condition with a timeout; control the clock |
| Shared or leftover test data | Result depends on other tests or earlier runs | Create data per test; isolate and clean up |
| Order dependence | Passes alone, fails in the suite | Randomize the order in the pipeline; remove shared state |
| External dependencies | Fails when a third-party sandbox is slow or down | Service virtualization or contract tests; run real-dependency checks on a schedule |
| Environment drift | Fails in only one shared environment | Ephemeral environments from code; record environment versions |
| Concurrency and resource leaks | Intermittent failures late in long runs | Isolate resources, detect leaks and run soak tests separately |



**Why it is needed.** A flaky suite trains the team to ignore red builds, and a real failure is then merged along with the noise. Quarantine without an expiry turns into a permanent hole in the suite. The evidence is a measured flake rate per level, a quarantine list with owners and dates, retry counts in the pipeline report, and suite runtime within its budget.

**Example.** After the payment provider moved its sandbox to another region, the checkout contract suite failed about one run in thirty. Re-runs on unchanged code showed that the failures were sandbox timeouts, not contract breaks. The team replaced the sandbox call in the pipeline with a virtualized provider driven by the published contract, and kept one scheduled nightly run against the real sandbox, so a genuine provider change is still detected within a day.

> [!WARNING]
>
> ### Common Pitfall
>
> Re-running the pipeline until it turns green. Each re-run seems harmless, but the habit hides intermittent defects, wastes runner time and makes every red build ambiguous. Measure the flake rate, quarantine flaky tests with an owner and an expiry, report retries, and treat a test that cannot be made reliable as a defect in the suite.

> [!IMPORTANT]
>
> ### Decision & Trade-off
>
> Environment strategy trades feedback speed against fidelity, and the right answer differs by test type.
>
> | Option | Choose when | Consequences |
> |:---|:---|:---|
> | Long-lived shared test environment | A small number of teams, stable dependencies, and no acceptable way to script the environment | Familiar and always available; drifts, serializes teams and produces failures nobody can explain |
> | Ephemeral environment per change from infrastructure as code | Most application testing with scriptable infrastructure | Fast, isolated and reproducible; needs investment in infrastructure code and test-data seeding |
> | Ephemeral environments plus a production-like environment for performance and recovery | Claims about load, failover or restore time are part of the release decision | Evidence that can support the claim; the production-like environment is expensive and must be kept honest with a documented difference |

<a id="sec_16_3"></a>

## 16.3 Quality Attribute Testing

Functional tests show that features work; the tests in this section show that the system meets its quality scenarios under load, failure, attack, change and diverse use, and that its structure still matches the intended architecture. <a href="#fig-16-3">Figure 16.3</a> maps scenarios to methods and to the environments where each runs.



<a id="fig-16-3"></a>

![From a quality scenario to verification methods, environments and a gate](../../assets/diagrams/rendered/ch14-quality-verification-map.png)

*Figure 16.3: From a quality scenario to verification methods, environments and a gate*



Quality attribute tests at solution level exercise the whole call chain. Component-level performance tests catch regressions earlier and closer to the code. The *Software Architecture Handbook* covers performance testing for one system in [Section 16.7](https://github.com/cesarcastrocuba/handbook-software-architecture/blob/read/manuscript/chapters/ch16-testable-architecture.md#sec-performance-testing).

<a id="sec_16_3_1"></a>

### 16.3.1 Performance and Failure Testing

**Definition.** Performance and failure testing measures how a system behaves at and beyond its expected load, and when a dependency or component fails.

**Purpose.** These tests validate the quality scenarios that only appear under load or failure, and they are the ones most often replaced by an opinion. They answer two different questions: whether the system meets its targets at the expected peak, and how it degrades when a target is exceeded or a dependency disappears.

**What it includes.** Testing covers the types in <a href="#tbl-16-4">Table 16.4</a>, run against a realistic workload and representative data with explicit pass and fail criteria. Record the tested version, environment, limitations and follow-up actions, because a performance result without those four facts cannot be reproduced or trusted later. Performance engineering (<a href="ch14-observability-reliability-and-sre.md#sec_14_4_3">14.4.3</a>) explains how to find the constraint once a test shows one.

<a id="tbl-16-4"></a>



Table 16.4: Test types for performance, resilience and compatibility

| Test type | Answers | Example |
|:---|:---|:---|
| Load | Does it meet targets at expected peak? | 500 submissions/s, p99 ≤ 2 s |
| Stress | Where and how does it fail beyond peak? | Ramp until saturation; observe degradation |
| Soak | Does it degrade over time? | 24 h at typical load; watch memory and backlog |
| Fault injection (chaos) | Does it tolerate dependency or component failure? | Provider timeout; zone loss |
| Disaster recovery | Can it be restored within RTO/RPO? | Regional failover; restore from backup |
| Contract | Do producers and consumers remain compatible? | Consumer-driven tests in CI |



**Why it is needed.** A short benchmark under ideal conditions cannot validate resilience, and a soak test at a tenth of the expected load proves only that the environment is stable. Worse, a single green performance run is often treated as a permanent property, so the next release ships a regression nobody measures. The evidence is a report stating p99 at the stated load, the observed saturation point and degradation mode, recovery times against RTO and RPO, and the follow-up actions with owners.

<a id="sec_16_3_2"></a>

### 16.3.2 Security Testing in the Strategy

**Definition.** Security testing verifies that security requirements and controls hold against the threats in the threat model, using automated analysis in the pipeline and targeted manual testing.

**Purpose.** The strategy decides which techniques run where and which findings block a release, so security verification is part of every change rather than a late event before launch. <a href="ch13-security-architecture.md#sec_ch_13">Chapter 13</a> owns the controls and the techniques (<a href="ch13-security-architecture.md#sec_13_5_3">13.5.3</a>); this unit places them in the test portfolio.

**What it includes.** Derive tests from the threat model (<a href="ch13-security-architecture.md#sec_13_1_1">13.1.1</a>) and the security requirements, using <span data-source="owasp-2025-application-security-verification">ASVS</span> (<a href="ch13-security-architecture.md#sec_13_5_2">13.5.2</a>) as the requirement catalog where it fits. Run static analysis, dependency and container scanning and secret detection on every change. Run authenticated dynamic testing (<a href="ch13-security-architecture.md#sec_13_5_4">13.5.4</a>) and API fuzzing against a deployed environment before promotion, and schedule penetration tests (<a href="ch13-security-architecture.md#sec_13_5_5">13.5.5</a>) for major releases, new external surfaces and high-risk changes. Write security regressions as ordinary tests, such as an authorization test showing that one customer cannot read another customer’s order. Set gates by severity and exploitability, with fix deadlines and exceptions that carry an owner and an expiry (<a href="ch13-security-architecture.md#sec_13_6_2">13.6.2</a>, <a href="ch13-security-architecture.md#sec_13_6_3">13.6.3</a>). Keep test credentials and data synthetic, and test the pipeline’s own security as part of the supply chain (<a href="ch13-security-architecture.md#sec_13_5_6">13.5.6</a>).

**Why it is needed.** A defect found only by the annual penetration test arrives months after it was introduced, when fixing it is expensive, and gates that fail on every low-severity finding get switched off. The evidence is security tests mapped to threats and requirements, scan results and gate decisions per change, penetration-test findings tracked to closure, and exceptions with expiry dates.

<a id="sec_16_3_3"></a>

### 16.3.3 Data, Migration and Compatibility Testing

**Definition.** Data, migration and compatibility testing verifies that schema changes, data migrations and interface changes preserve correctness for existing data and existing consumers.

**Purpose.** Some of the most damaging releases change no visible feature: a migration that truncates a column, an event schema that breaks a consumer, or a backfill that doubles totals. These tests catch changes whose consequences are invisible to functional tests.

**What it includes.** Test schema migrations forward and, where a rollback is promised, backward, on masked data of production size, and time them, because a migration that locks a table for an hour is an outage. Use the expand-and-contract sequence so that old and new versions run side by side, and test both versions against the expanded schema (<a href="ch15-deployment-and-operations.md#sec_15_2_2">15.2.2</a>). For data migrations, reconcile counts, sums and samples between source and target, and rehearse the cut-over and the rollback (<a href="ch18-architecture-evolution-and-economics.md#sec_18_1_3">18.1.3</a>). For interfaces and events, run consumer-driven contract tests and schema-compatibility checks in the producer’s pipeline (<a href="#sec_16_1_2">16.1.2</a>, <a href="ch10-integration-architecture.md#sec_10_2_4">10.2.4</a>). In data pipelines, check completeness, validity, uniqueness and freshness, with thresholds that stop publication (<a href="ch09-data-architecture.md#sec_9_3_4">9.3.4</a>).

**Why it is needed.** A migration tested on an empty database proves only that the script runs, and a reconciliation skipped to meet a cut-over date becomes months of customer disputes. The evidence is migration timings on representative volumes, reconciliation reports accepted by the data owner, a rehearsed rollback, and compatibility checks that ran in the producer’s pipeline.

<a id="sec_16_3_4"></a>

### 16.3.4 Accessibility and Usability Testing

**Definition.** Accessibility testing verifies that people with disabilities can use the solution, against a standard such as <span data-source="w3c-2023-web-content-accessibility">WCAG 2.2</span>; usability testing observes representative users completing real tasks.

**Purpose.** Both are quality attributes with legal, commercial and ethical weight (<a href="ch01-architecture-requirements.md#sec_1_2_11">1.2.11</a>), and both fail late and expensively when they are left to a final review. The strategy decides which checks are automated and where people must test.

**What it includes.** Run automated accessibility checks on every change to catch detectable issues such as missing text alternatives, insufficient contrast and unlabeled controls. Automated tools find only part of the problems, so add keyboard-only and screen-reader testing of the critical journeys before release, and an expert or user review for major changes. Build accessibility into the shared component library so that most screens inherit it (<a href="ch11-application-architecture.md#sec_11_6_5">11.6.5</a>). Run usability sessions on the critical journeys with a few representative users per iteration, measuring task completion, time and errors, and track the findings like defects with owners. Where regulation requires a conformance statement (<a href="ch08-architecture-frameworks-methods-and-standards.md#sec_8_4_1">8.4.1</a>), keep the test evidence behind it.

**Why it is needed.** An inaccessible checkout excludes customers and can breach regulation, and a conformance claim without test evidence fails its first audit. The evidence is automated check results per change, manual test records for the critical journeys, usability findings with owners and a dated conformance statement.

<a id="sec_16_3_5"></a>

### 16.3.5 Architecture Tests

**Definition.** An architecture test is an automated check that the built system conforms to its intended architecture: dependency direction, module and service boundaries, interface compatibility, runtime topology and deployment rules.

**Purpose.** Functional tests prove behavior and quality tests prove load or failure handling, but neither notices that the domain layer now imports a database driver or that one service reads another’s tables. Architecture tests turn the dependency rules of <a href="ch11-application-architecture.md#sec_11_2_1">11.2.1</a> and the decisions in ADRs into failing builds, so erosion is caught in the change that causes it rather than in the next evaluation. They are the most common kind of fitness function (<a href="ch04-architecture-governance.md#sec_4_7">4.7</a>); <a href="ch06-architecture-evaluation.md#sec_6_3_1">Section 6.3.1</a> decides which evaluation findings become one, and this unit decides how they run in the test portfolio.

**What it includes.** <a href="#tbl-16-5">Table 16.5</a> lists the rule types, how each is checked and when it runs. Structural rules run on every build with a rule library in the build language or a dependency-graph tool: layer direction, forbidden imports, cycles between modules and access to another module’s data. Interface rules compare a changed API or event schema with the published version and fail on a breaking change, alongside the consumer-driven contract tests of <a href="#sec_16_1_2">16.1.2</a>. Runtime rules compare the service graph observed in distributed traces with the intended container view, for example to detect a new synchronous call chain or a direct call to an external provider that should go through an adapter. Deployment rules are policy as code on the infrastructure definitions (<a href="ch12-infrastructure-and-cloud-architecture.md#sec_12_5_1">12.5.1</a>). Each rule names the ADR or principle it protects, has an owner, and fails with a message that says what to do; an accepted exception is recorded with an expiry, not by deleting the rule.

<a id="tbl-16-5"></a>



Table 16.5: Architecture test types, how each is checked and when it runs

| Rule type | Example rule | How it is checked | When it runs |
|:---|:---|:---|:---|
| Layering and dependency direction | The domain does not import infrastructure | Import analysis with a rule library in the build language | Every build |
| Module and service boundaries | No cycles between modules; Order never reads Payments tables | Dependency graph and data-access checks | Every build |
| Interface compatibility | Public API and events stay backward compatible | Schema diff against the published version, plus contract tests | Every change to a contract |
| Runtime topology | No synchronous chain longer than three services; providers reached only through adapters | Service graph from traces compared with the container view | Scheduled, in staging and production |
| Deployment and infrastructure | Data stores are not publicly reachable; every service spans two zones | Policy as code on infrastructure definitions | Every infrastructure change |
| Conventions | Every service declares an owner and propagates correlation IDs | Catalog and configuration checks | Every build |



**Why it is needed.** Architecture erodes one reasonable change at a time; reviews see a sample of changes and evaluations happen months apart, so a boundary can be gone before anyone looks. A rule that only exists in a document is advice. The evidence is a set of architecture tests linked to the ADRs they protect, failures that blocked or changed a merge, and an exception list with owners and expiry dates.

**Example.** Before the second payment provider went live, the checkout team ran the methods of <a href="#fig-16-3">Figure 16.3</a> against its scenarios. It ran a load test at 120% of peak, a fault-injection run blocking each provider in turn and an authorization test showing that one customer cannot read another’s payment attempts. It also rehearsed the migration that adds a provider column to the payment records, timed on a masked copy of production size. A keyboard-only test of the new provider choice found a control that could not be reached without a mouse, which was fixed before release. A new architecture test rejected a change that called the second provider’s client library directly from the Order service instead of through the payment adapter.

> [!WARNING]
>
> ### Common Pitfall
>
> Testing quality attributes once, before the first launch. The load test, penetration test and accessibility review are run for go-live and never repeated, so later releases regress silently. Schedule each quality test by trigger — every release, every new external surface, every schema change — and keep its result as release evidence.

> [!IMPORTANT]
>
> ### Decision & Trade-off
>
> Where a quality attribute is tested trades realism against risk to users and data.
>
> | Option | Choose when | Consequences |
> |:---|:---|:---|
> | Pre-production only, in a production-like environment | Regulated or safety-critical systems; tests that could harm data or users | Safe and repeatable; differences from production limit what the results prove |
> | Production with controls: canary, feature flags and bounded fault injection | Mature observability, fast rollback and tolerant users | The most realistic evidence; needs blast-radius limits, abort conditions and approval |
> | Pre-production for gates and production for confirmation | The most consequential services | The strongest evidence; the highest cost in tooling and coordination |

<a id="sec_16_4"></a>

## 16.4 Test Effectiveness and Evidence

A suite earns trust when it finds the defects that matter and when its results can be shown later. The units below measure the first and preserve the second.

Test evidence often doubles as control evidence. When an enterprise control framework requires a test, the solution’s test record should name the control it satisfies. The *Enterprise Architecture Handbook* covers control frameworks and compliance mapping in [Section 15.5](https://github.com/cesarcastrocuba/handbook-enterprise-architecture/blob/read/manuscript/chapters/ch15-enterprise-security-architecture-and-risk.md#sec-control-frameworks).

<a id="sec_16_4_1"></a>

### 16.4.1 Test Effectiveness and Mutation Testing

**Definition.** Test effectiveness is the degree to which a suite detects the defects that matter; mutation testing, surveyed by Jia and Harman, measures it by injecting small faults into the code or configuration and checking whether the suite fails.

**Purpose.** Coverage counts what the suite executes, not what it would catch. Mutation testing answers the harder question — whether an assertion would notice a wrong result — and it gives the team a way to invest in the tests that protect critical behavior instead of raising a percentage.

**What it includes.** Line and branch coverage show which code ran; mutation testing seeds small changes (mutants), runs the suite and counts a mutant as killed when a test fails. The mutation score is killed mutants divided by all non-equivalent mutants; equivalent mutants are syntactically different but behave identically, so no test can kill them, and they are triaged out of the score. The cost is real: each mutant runs the suite, so use it selectively on critical modules, changed code or a nightly job rather than on every commit. Set thresholds by risk, review surviving mutants with the owner and keep the runtime inside the pipeline budget. AI-assisted tools can propose mutants, prioritize the ones likely to survive and help classify equivalent mutants; treat their output as a draft for human review, not as a verdict.

<a id="tbl-16-6"></a>



Table 16.6: Coverage and mutation testing compared

| Measure | Question it answers | Cost | When to use |
|:---|:---|:---|:---|
| Line and branch coverage | Which statements or branches ran? | Low; every build | Find unexecuted code; it is not proof of detection |
| Mutation testing | Would a test fail if the behavior changed? | High; the suite runs once per mutant | Critical modules, changed code or a nightly job |



**Why it is needed.** A suite can execute every line and assert almost nothing, so a coverage target can rise while the defects it was meant to catch pass through. Mutation testing exposes those weak assertions and gives a defensible answer to “are these tests good enough for this module?”. The evidence is a mutation score on the critical modules, a triaged list of surviving mutants with owners, and a recorded runtime that fits the gate.

<a id="sec_16_4_2"></a>

### 16.4.2 Test Metrics and Escaped Defects

**Definition.** Test metrics describe whether the suite finds defects early, runs fast enough and stays reliable; an escaped defect is one found after the stage that should have caught it.

**Purpose.** Metrics show where to invest in testing and where tests cost more than they return. Escaped defects are the most honest signal, because they count what the suite missed rather than what it executed.

**What it includes.** Track a small set of measures, each with an owner and a question it answers (<a href="#tbl-16-7">Table 16.7</a>). Analyze each serious escaped defect: identify the cheapest level that could have caught it, and add or move a test there. Read change failure rate and time to restore, the delivery measures of <a href="ch15-deployment-and-operations.md#sec_ch_15">Chapter 15</a>, beside the test measures, because a suite that passes while releases fail is testing the wrong things. Report trends rather than single values, and do not rank teams by these numbers: a metric used for comparison is soon optimized for appearance.

<a id="tbl-16-7"></a>



Table 16.7: Test metrics, the question each answers and how it is gamed

| Metric | Question it answers | How it is gamed |
|:---|:---|:---|
| Escaped defects by level | Where does the suite miss defects? | Counting only severe incidents hides frequent small escapes |
| Change failure rate | How often does a release need remediation? | Lowered by releasing less often, which raises the risk of each release |
| Flake rate per level | Can failures be trusted? | Hidden by automatic retries |
| Suite runtime per level | Is feedback fast enough to be used? | Cut by deleting slow but valuable tests |
| Mutation score on critical modules | Would the tests notice a wrong result? | Raised by testing trivial code |
| Scenario coverage | Does every priority scenario have a current result? | Old results reported as current |



**Why it is needed.** Without metrics, test investment follows habit; with the wrong ones, coverage climbs while incidents continue. The evidence is a trend report reviewed by the teams that own the tests, escaped-defect analyses that led to new or moved tests, and metric definitions with owners.

<a id="sec_16_4_3"></a>

### 16.4.3 Test Evidence for Release and Audit

**Definition.** Test evidence is the recorded result of a test run — what was tested, which version, in which environment and with what outcome — kept so that a release decision, a review or an audit can rely on it.

**Purpose.** A green pipeline is evidence only while someone can show what it ran. Release approvals, regulated changes and audits need results tied to requirements and versions, not a statement that testing happened.

**What it includes.** For each run, record the version or artifact digest, the environment and its differences from production, and the provenance of the test data. Record the results with their scenario or requirement identifiers, waivers with owners and expiries, and the gate decision (<a href="#fig-16-4">Figure 16.4</a>). Attach the evidence to the release record (<a href="ch15-deployment-and-operations.md#sec_15_1_1">15.1.1</a>) and to the architecture review record where a decision depended on a test (<a href="ch07-solutions-architecture-artifacts.md#sec_7_5_4">7.5.4</a>). Keep evidence for the period that regulation or contract requires, and protect it from editing (<a href="ch13-security-architecture.md#sec_13_7_2">13.7.2</a>). Close the loop: each escaped defect updates the strategy, which changes the next run.



<a id="fig-16-4"></a>

![Test evidence from the run to the release record and back to the strategy](../../assets/diagrams/rendered/ch14-test-evidence-flow.png)

*Figure 16.4: Test evidence from the run to the release record and back to the strategy*



**Why it is needed.** Evidence that cannot be found or reproduced is a claim, a waiver without expiry becomes a permanent exception, and in a regulated audit missing records count as missing tests. The evidence of the practice is release records that link to test results by version, sampled audits that find complete records, and an escaped-defect loop that changes tests.

**Example.** An internal audit of payment changes sampled ten checkout releases. Each release record linked the artifact digest to its pipeline results, the load-test report with its environment differences, and any waivers. One waiver had expired without a fix, which became a finding and a new rule: an expired waiver blocks the next release until it is renewed by its owner or closed.

> [!WARNING]
>
> ### Common Pitfall
>
> Turning test metrics into targets for teams. When escaped defects or coverage become performance targets, teams reclassify defects, test trivial code and stop reporting flaky tests, so the numbers improve while quality does not. Use metrics to decide where to invest in tests, review them with the teams that own them, and pair each with the question it answers.

> [!IMPORTANT]
>
> ### Decision & Trade-off
>
> How much test evidence to keep trades audit readiness against storage and effort.
>
> | Option | Choose when | Consequences |
> |:---|:---|:---|
> | Pipeline logs only, kept for a short period | Low-risk internal systems | Cheap; cannot answer questions about older releases |
> | Structured results per release, linked to scenarios and requirements | Most production systems | Supports review and incident analysis; needs result formats and a store |
> | Immutable, signed evidence retained as regulation requires | Regulated or contractual obligations | Ready for audit; costs storage, tooling and access control |

<a id="sec_16_5"></a>

## 16.5 Worked Example: The Checkout Test Strategy

*In practice:* This example shows the test strategy of the reference checkout and how it handled one release. Numbers are illustrative.

The reference checkout’s strategy is small and explicit: roughly 2,000 unit and static checks, 300 component and architecture checks, 40 consumer-driven contract tests and nine end-to-end journeys covering search, checkout and refund; the pull-request pipeline finishes in about twelve minutes. A nightly soak runs at typical load, a load test runs at 120% of peak before each release, and a quarterly drill restores the order store and fails over a zone. <a href="#tbl-16-8">Table 16.8</a> links the priority scenarios to their tests and gates.

<a id="tbl-16-8"></a>



Table 16.8: Checkout scenarios, tests and gates

| Scenario | Test | Where and when | Gate |
|:---|:---|:---|:---|
| QAS-PERF-01: acknowledgment within 2 s at p99 | Load test at 120% of peak | Production-like environment, before each release | Blocks the release if p99 exceeds 2 s |
| QAS-AVL-02: 10-minute provider outage | Fault injection blocking the provider | Production-like environment, monthly and after payment changes | Blocks the release if any order is lost |
| QAS-INT-03: no second charge after a timeout | Forced-timeout contract run on 10,000 attempts | Pipeline, every payment change | Blocks the merge on any duplicate |
| Customer isolation | Authorization tests across customers | Pipeline, every change | Blocks the merge |
| Accessible checkout | Automated checks and a keyboard-only journey | Pipeline; manual before each release | Blocks the release on a critical issue |



**1. The regression.** The load test before one release showed p99 acknowledgment 40 ms slower than the previous run, still within the target. Because every run records the version and the environment differences, the team traced the regression to a connection-pool change rather than to the provider, and fixed it before it consumed the margin.

**2. The flaky contract.** The contract suite’s flake rate rose after the provider moved its sandbox (<a href="#sec_16_2_3">16.2.3</a>). The flaky test was quarantined with an owner and a one-week expiry, and replaced by a virtualized provider plus a nightly real-sandbox run.

**3. The evidence.** The release record linked the artifact digest, the gate results, the load-test report and one waiver for a low-severity scanner finding with a two-week expiry.

**Evidence.** strategy document, scenario-to-test matrix, gate results per change, flake and runtime trends, release records.

> [!NOTE]
>
> ### Architecture Review Checklist — Testing
>
> □ Is every priority quality scenario linked to test evidence?
>
> □ Does the test strategy define levels, contract testing, environments, test data and quality gates proportionate to risk?
>
> □ Are flaky tests measured, quarantined with an owner and an expiry, and kept out of blocking gates?
>
> □ Are security, data-migration and accessibility tests scheduled by trigger rather than run only before the first launch?
>
> □ Can each release show its test results by version, with environment differences and waivers recorded?
>
> □ Do architecture tests enforce dependency, boundary, interface and deployment rules in the pipeline, each linked to the decision it protects?

<a id="sec_16_6"></a>

## 16.6 Chapter Review

<a id="sec_16_6_1"></a>

### 16.6.1 Key Takeaways

- Tests are the evidence behind every architectural claim; derive them from the priority quality scenarios.
- The shape of the test portfolio follows where the architecture’s risk sits, not a fixed picture such as the pyramid.
- Run each test at the cheapest level that can see the defect, and match the environment’s fidelity to the test type.
- Quality attribute tests show that the system meets its scenarios under load, failure, attack and change, and that its structure still matches the intended architecture.
- A suite earns trust when a red result is believed: flaky tests are quarantined with an owner and an expiry, and results are kept as evidence a release decision or an audit can rely on.

<a id="sec_16_6_2"></a>

### 16.6.2 Review Questions

1.  Why should the shape of a test portfolio follow the architecture’s risk, and when does a trophy or honeycomb fit better than a pyramid (<a href="#sec_16_1">Section 16.1</a>)?
2.  What does an ephemeral environment per change gain over a long-lived shared environment, and what does it lose (<a href="#sec_16_2">Section 16.2</a>)?
3.  When is a quality attribute tested in production with controls rather than only in a production-like environment (<a href="#sec_16_3">Section 16.3</a>)?
4.  How much test evidence should be kept, and what does an audit need from it (<a href="#sec_16_4">Section 16.4</a>)?
5.  In the checkout test strategy, how did the team trace the 40 ms regression to its cause, and how was the flaky contract test handled (<a href="#sec_16_5">Section 16.5</a>)?

<a id="sec_16_7"></a>

## 16.7 Further Reading

<!-- library:further-reading ch16 -->

- Crispin, L. and Gregory, J. *Agile Testing*. Addison-Wesley, 2008.
- Vocke, H. “The Practical Test Pyramid.” martinfowler.com, 2018.
- Humble, J. and Farley, D. *Continuous Delivery*. Addison-Wesley, 2010.
- Meszaros, G. *xUnit Test Patterns: Refactoring Test Code*. Addison-Wesley, 2007.
- Jia, Y. and Harman, M. “An Analysis and Survey of the Development of Mutation Testing”. *IEEE Transactions on Software Engineering*, 2011.
- Luo, Q. et al. “An Empirical Analysis of Flaky Tests”. *FSE*, 2014.
- ISO/IEC/IEEE 29119-1:2022. *Software and systems engineering — Software testing — Part 1: General concepts*.
- Rosenthal, C. and Jones, N. *Chaos Engineering: System Resiliency in Practice*. O’Reilly Media,
  2020. 
- OWASP Foundation. *OWASP Web Security Testing Guide*, version 4.2. OWASP, 2020. With W3C, *Web Content Accessibility Guidelines (WCAG) 2.2*.
- Pact Foundation. *Pact documentation*. docs.pact.io. Consumer-driven contract testing.

<!-- /library -->

- Section 16.3 in the security trilogy: *Secure Software Delivery Handbook*, [Chapter 9, Penetration Testing, Bug Bounty and Disclosure Programmes](https://github.com/cesarcastrocuba/handbook-secure-software-delivery/blob/read/manuscript/chapters/ch09-penetration-testing-bug-bounty-and-disclosure.md#sec-pentest-bounty-disclosure).
- Section 16.2 in the data trilogy: *Data Engineering Handbook*, [Section 16.5, Test Data without Personal Data](https://github.com/cesarcastrocuba/handbook-data-engineering/blob/read/manuscript/chapters/ch16-privacy-engineering-in-pipelines.md#sec-test-data).

---

← [15. Deployment and Operations](ch15-deployment-and-operations.md) · [Contents](../../README.md) · [17. Platform Architecture](ch17-platform-architecture.md) →
