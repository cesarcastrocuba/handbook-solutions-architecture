← [5. Architecture Documentation](ch05-architecture-documentation.md) · [Contents](../../README.md) · [7. Solutions Architecture Artifacts](ch07-solutions-architecture-artifacts.md) →

<a id="sec_ch_6"></a>

# 6. Architecture Evaluation

Architecture evaluation judges whether a design, or a set of alternatives, can meet its prioritized quality scenarios, and exposes risks and trade-offs while they are still cheap to change. It follows documentation (<a href="ch05-architecture-documentation.md#sec_ch_5">Chapter 5</a>), which states the intent, and precedes the artifacts chapter (<a href="ch07-solutions-architecture-artifacts.md#sec_ch_7">Chapter 7</a>) that catalogs the records a design leaves behind; testing (<a href="ch16-testing-and-quality-verification.md#sec_ch_16">Chapter 16</a>) demonstrates the built system. This chapter covers the outputs, inputs and weight of an evaluation, scenario-based methods with ATAM in detail, and the evidence and re-evaluation that keep a judgment valid after the review. <a href="ch08-architecture-frameworks-methods-and-standards.md#sec_8_3_5">Section 8.3.5</a> positions the methods among the other frameworks and methods.

> [!NOTE]
>
> ### When to Use This Chapter
>
> - Deciding whether a design is ready for commitment, and how much evaluation it deserves.
> - Preparing, running or reporting an ATAM or a lighter scenario-based review.
> - Turning an untested assumption into evidence with a prototype, a benchmark or a fitness function.
> - Assessing an existing system before modernization, acquisition or a major change.

> [!TIP]
>
> ### Key Takeaway
>
> An evaluation is worth its findings, not its ceremony. Rank the scenarios that matter, choose the weight from the cost of being wrong, record risks, sensitivity points and trade-offs with owners, and re-evaluate when a trigger or a broken assumption shows that the judgment is out of date.

<a id="sec_6_1"></a>

## 6.1 Evaluation Foundations

Validation produces evidence that a design meets its requirements, which is a different activity from reviewing it. The units below define what an evaluation produces, what it needs as input and how much of it a change justifies.

<a id="sec_6_1_1"></a>

### 6.1.1 Architecture Evaluation

**Definition.** An architecture evaluation compares a design, or its alternatives, against prioritized quality scenarios, risks and constraints to expose where the design is sensitive and where quality attributes trade off.

**Purpose.** Evaluation informs a commitment: whether to proceed, which alternatives to compare, and which risks to fund before the design becomes expensive to change. Scenario-based methods such as ATAM (<a href="#sec_6_2_1">6.2.1</a>) surface sensitivity and trade-off points that a feature comparison never reaches. Rank the risks, and use a prototype or proof of concept where a ranked risk rests on an untested assumption (<a href="#sec_6_3_2">6.3.2</a>); vendor feature matrices often miss integration and operational cost.

**What it includes.** Evaluation covers the drivers and prioritized scenarios, the candidate designs, the findings and the evidence behind each judgment. The findings take the four forms in <a href="#tbl-6-1">Table 6.1</a>, which most scenario-based methods share, so that results from a short review and a full workshop can be compared. Publish what was assessed: the scenarios, the alternatives compared, the findings, the unresolved risks with owners, and a date or event that triggers re-evaluation. <a href="ch19-ai-and-machine-learning-architecture.md#sec_ch_19">Chapter 19</a> (<a href="ch19-ai-and-machine-learning-architecture.md#sec_19_6_1">19.6.1</a>) extends the same discipline to AI behavior with offline golden-set evaluation and regression gates.

<a id="tbl-6-1"></a>



Table 6.1: Evaluation findings and what follows from each

| Finding | Meaning | Checkout example | What follows |
|:---|:---|:---|:---|
| Risk | A decision that may prevent a scenario from being met | Synchronous authorization turns a provider outage into a checkout outage | Owner and mitigation, or a recorded acceptance |
| Non-risk | A decision judged sound for a scenario, with the assumption it relies on | Passing the attempt identifier as the provider’s idempotency key prevents double charges, if the provider honors it | Assumption confirmed in the interface contract |
| Sensitivity point | A property that depends strongly on one decision | Acknowledgment latency depends on the provider’s p99 | Monitored, and tested at the stated load |
| Trade-off point | A decision that moves several attributes in opposite directions | A shorter payment timeout protects latency but raises the rate of UNKNOWN outcomes | Chosen balance recorded in an ADR |



**Why it is needed.** A recommendation without the assumptions that could invalidate it is incomplete, and the assumptions are the first thing lost when the slide deck is separated from the discussion. Evaluation is also not certification: ATAM does not certify production SLOs, and a design that passes review can still miss its latency or recovery target. The evidence is a review record containing the fields above, an owner and a due date for every open risk, and a measurement or exercise behind the highest-ranked one.

<a id="sec_6_1_2"></a>

### 6.1.2 Evaluation Inputs: Drivers and the Utility Tree

**Definition.** The inputs of an evaluation are the business drivers, the architecture as described and a ranked set of quality scenarios; a utility tree organizes those scenarios under the quality attributes they refine, each rated by business importance and by difficulty.

**Purpose.** An evaluation is only as good as its scenarios. The utility tree makes the decision makers state which qualities matter most, and it shows the evaluators where to spend their limited time: on scenarios that are both important and hard.

**What it includes.** Start from the business drivers and the quality scenarios already elicited (<a href="ch01-architecture-requirements.md#sec_1_3">1.3</a>), and run a Quality Attribute Workshop (<a href="ch01-architecture-requirements.md#sec_1_3_1">1.3.1</a>) where they do not exist yet. Under the root, utility, list the quality attributes, refine each into concerns, and attach concrete scenarios with a stimulus, an environment and a measurable response. Rate each scenario twice, high, medium or low: its importance to the business and the difficulty of achieving it with this architecture. Analyze the scenarios rated high on both first, then those high on one. <a href="#fig-6-1">Figure 6.1</a> shows a reduced tree for the reference checkout, with importance first and difficulty second. Ask for the architecture in a form the evaluators can analyze — the views from <a href="ch05-architecture-documentation.md#sec_ch_5">Chapter 5</a>, the main ADRs and the known constraints — and circulate it before the session.



<a id="fig-6-1"></a>

![A reduced utility tree for the reference checkout](../../assets/diagrams/rendered/ch13-utility-tree.png)

*Figure 6.1: A reduced utility tree for the reference checkout*



Each leaf in <a href="#fig-6-1">Figure 6.1</a> is a scenario that can be walked through the design and judged; a leaf such as “the system shall be fast” cannot.

**Why it is needed.** Without ranking, evaluations spend their time on the scenarios that are easiest to discuss, and the most important, hardest ones get a sentence in the last hour. Unmeasurable scenarios cannot be judged at all. The evidence is a utility tree with ratings agreed by the decision makers, a measurable response for every analyzed scenario and the architecture material circulated before the session.

<a id="sec_6_1_3"></a>

### 6.1.3 Choosing the Evaluation Weight

**Definition.** Evaluation weight is the effort and stakeholder time a change receives, from a peer review to a full ATAM with CBAM.

**Purpose.** The weight should follow the cost of being wrong, not the size of the project. A reversible change inside one team’s boundary rarely justifies a workshop; a hard-to-reverse decision that binds several organizations justifies days of stakeholder time, because the alternative is discovering the trade-off after the contract is signed.

**What it includes.** The methods have different jobs. A Quality Attribute Workshop (QAW) elicits and prioritizes quality scenarios (<a href="ch01-architecture-requirements.md#sec_1_3_1">1.3.1</a>), and Attribute-Driven Design (ADD) uses them to make design decisions (<a href="ch03-architecture-decisions.md#sec_3_3_4">3.3.4</a>). ATAM evaluates a design against them (<a href="#sec_6_2_1">6.2.1</a>), and the Cost Benefit Analysis Method (CBAM) compares the economics of alternatives (<a href="ch18-architecture-evolution-and-economics.md#sec_18_2_5">18.2.5</a>). <a href="ch08-architecture-frameworks-methods-and-standards.md#sec_8_3_5">Section 8.3.5</a> owns the method-to-purpose mapping; this unit decides how much evaluation a change justifies, and <a href="#fig-6-2">Figure 6.2</a> shows the selection path.



<a id="fig-6-2"></a>

![Selecting evaluation weight from reversibility and uncertainty](../../assets/diagrams/rendered/ch12-evaluation-method-selection.png)

*Figure 6.2: Selecting evaluation weight from reversibility and uncertainty*



**Why it is needed.** Over-evaluation consumes stakeholder time, delays reversible changes and teaches teams to avoid the process; under-evaluation lets an unbounded risk pass as a reviewed diagram. Both errors are invisible afterwards unless the weight and its rationale were recorded. The evidence is the chosen weight, the assessed scenarios and the re-evaluation trigger in the review record (<a href="ch04-architecture-governance.md#sec_4_4">4.4</a>), plus the escalation trail whenever a review uncovered something larger than its own scope.

**Example.** Adding a read-only order-history endpoint inside one team was handled as a lightweight review: a checklist, a peer architect and a rollback plan took half a day. Moving payment authorization out of the request path was a different weight entirely: a material change to a cross-team contract with two uncertain quality attributes. It therefore received a scenario workshop, a load test at 120% of peak and a ten-minute fault injection before the decision was recorded.

<a id="sec_6_1_4"></a>

### 6.1.4 Risks, Non-Risks, Sensitivity Points and Trade-off Points

**Definition.** These are the four kinds of finding an evaluation produces. A **risk** is an architectural decision that may lead to an unacceptable response for a quality attribute. A **non-risk** is a decision judged sound, together with the assumptions it relies on. A **sensitivity point** is a property of the design on which one quality attribute response depends. A **trade-off point** is a sensitivity point for more than one attribute, where improving one response worsens another.

**Purpose.** The vocabulary makes findings precise enough to act on. It separates what is wrong from what is merely fragile, and what is fragile from what is a deliberate exchange. Each kind of finding then gets the right response: mitigation, monitoring or an explicit decision.

**What it includes.** For each risk, the scenario it threatens, the decision that causes it and the business driver at stake. For each non-risk, the assumption that would turn it into a risk if it failed. For each sensitivity point, the threshold that matters and how it will be measured. For each trade-off point, the attributes in tension and the decision owner who accepted the balance. Risks are then grouped into risk themes that link to business drivers (<a href="#sec_6_2_1">6.2.1</a>).

**Why it is needed.** An evaluation that reports only risks loses the assumptions behind its approvals and the properties that need watching. An evaluation that does not name trade-off points leaves teams to rediscover the same tension later. The evidence is a findings list in which every item is classified, linked to a scenario and owned, as 6.3.4 requires.

**Example.** In the payment design, the provider’s p99 latency is a sensitivity point for acknowledgment time. The retry count is a trade-off point: more retries improve completion but lengthen the worst-case response. Asynchronous confirmation is recorded as a non-risk, on the assumption that the provider honors idempotency keys.

> [!WARNING]
>
> ### Common Pitfall
>
> Treating a reviewed diagram or an approval meeting as validation. A design can pass review while its latency, availability or recovery claims remain untested, and the gap surfaces as a production incident. Link each priority quality scenario to a test, measurement or exercise (<a href="ch16-testing-and-quality-verification.md#sec_16_1_4">16.1.4</a>), and record which claims are still unverified.

> [!IMPORTANT]
>
> ### Decision & Trade-off
>
> The weight of an evaluation should follow the cost of being wrong, not the size of the project.
>
> | Option | Choose when | Consequences |
> |:---|:---|:---|
> | Lightweight review: checklist and a peer architect | Reversible, low-risk change inside one team’s boundary | Fast and cheap; relies on reviewer experience and misses interactions outside the change |
> | Scenario-based workshop on the top scenarios | Material change with a few uncertain quality attributes | Focused evidence in a day or two; covers only the scenarios chosen, so the ranking must be right |
> | Full ATAM, with CBAM where options differ in cost | Hard-to-reverse, cross-organization or high-impact architecture | Systematic risks, sensitivity and trade-off points with stakeholder buy-in; takes days of stakeholder time and needs trained facilitation |
>
> Escalate when a review uncovers an unbounded risk or a disputed trade-off; record the chosen weight in the review record (<a href="ch04-architecture-governance.md#sec_4_4">4.4</a>).

<a id="sec_6_2"></a>

## 6.2 Scenario-Based Evaluation Methods

Scenario-based methods judge a design by walking concrete scenarios through it. They differ in depth, in who must attend and in what they leave behind.

Scenario-based evaluation finds risks at solution level; within each system, the same scenarios are met by specific design tactics. The *Software Architecture Handbook* shows how quality scenarios are turned into tactics in the code in [Section 3.1](https://github.com/cesarcastrocuba/handbook-software-architecture/blob/read/manuscript/chapters/ch03-quality-attribute-tactics.md#sec-scenarios-to-tactics).

<a id="sec_6_2_1"></a>

### 6.2.1 ATAM Step by Step

**Definition.** The Architecture Tradeoff Analysis Method (ATAM), developed at the Software Engineering Institute, is a structured evaluation. An evaluation team, the decision makers and the wider stakeholders analyze the architectural approaches of a design against a utility tree and a prioritized set of scenarios.

**Purpose.** ATAM is meant for consequential, hard-to-reverse designs with many stakeholders. It gives them a disciplined way to challenge the design, makes trade-offs explicit before production reveals them, and ends with risk themes tied to the business drivers they threaten, which governance can act on.

**What it includes.** The method runs in phases (<a href="#fig-6-3">Figure 6.3</a>). In Phase 0 the evaluation team and the sponsor agree the scope, participants, logistics and material. Phase 1, with the decision makers, presents the method, the business drivers and the architecture, identifies the architectural approaches in use, builds the utility tree (<a href="#sec_6_1_2">6.1.2</a>) and analyzes the approaches against the highest-ranked scenarios. Phase 2 brings in the wider stakeholders, who brainstorm and vote on scenarios; highly ranked new scenarios join the tree and are analyzed in the same way, and the team presents its results. Phase 3 delivers the written report and agrees the follow-up. Phases 1 and 2 usually take one or two days each, a few weeks apart. Each analysis records the findings of <a href="#tbl-6-1">Table 6.1</a>, and the team groups related risks into risk themes, each stated against the business driver it endangers.



<a id="fig-6-3"></a>

![ATAM phases from preparation to follow-up](../../assets/diagrams/rendered/ch13-atam-phases.png)

*Figure 6.3: ATAM phases from preparation to follow-up*



The dashed line in <a href="#fig-6-3">Figure 6.3</a> shows that a scenario raised by stakeholders and ranked highly is analyzed with the same steps as the decision makers’ scenarios.

**Why it is needed.** Without the stakeholder phase, the evaluation confirms the scenarios the architects had already considered; without risk themes, the report lists dozens of risks that nobody prioritizes. ATAM reveals architectural uncertainty, but it does not certify production behavior (<a href="ch08-architecture-frameworks-methods-and-standards.md#sec_8_3_1">8.3.1</a>). The evidence is the utility tree, the analyzed scenarios with their findings, risk themes linked to drivers, and a follow-up record showing which risks were mitigated, accepted or turned into ADRs.

<a id="sec_6_2_2"></a>

### 6.2.2 Choosing Among Evaluation Methods

**Definition.** Lighter scenario-based methods apply the idea behind ATAM — judging a design by walking scenarios through it — with less time, fewer participants or a narrower question.

**Purpose.** Most changes do not justify a full ATAM, but most still benefit from walking their top scenarios through the design. These methods keep the scenario discipline at a cost the change can bear.

**What it includes.** <a href="#tbl-6-2">Table 6.2</a> compares the methods by the doubt each one removes and the time it costs. SAAM focuses on scenario coverage and the impact of change, and ARID reviews an intermediate design with its future users, who try to use it for real tasks. A lightweight ATAM keeps the utility tree and the analysis but runs in a few hours with the team and one or two outside evaluators. A tabletop walkthrough takes one critical scenario, such as a regional outage, through the views with the people who would respond. CBAM adds cost and benefit where options differ economically, and fitness functions take over the properties that can be checked automatically. Whatever the method, use the same finding types (<a href="#tbl-6-1">Table 6.1</a>), so results from small reviews can be compared and escalated.

<a id="tbl-6-2"></a>



Table 6.2: Architecture evaluation methods compared

| Method | What it optimizes | When to use | Main cost |
|:---|:---|:---|:---|
| SAAM (Software Architecture Analysis Method; Kazman et al.) | Scenario coverage and change impact | Early or lightweight evaluation; a first cut at scenarios | Workshop time; less attention to trade-offs |
| ATAM | Risks, sensitivity and trade-off points | Consequential, hard-to-reverse design with many stakeholders | Days of stakeholder time and trained facilitation |
| Lightweight ATAM | The top risks and trade-offs on a few scenarios | Material change with a few uncertain quality attributes | Hours of the team plus outside evaluators; a narrower stakeholder view |
| ARID (Active Reviews for Intermediate Designs; Clements) | Review of an incomplete design against scenarios | Mid-design, before all artifacts exist | Requires a concrete partial artifact and focused reviewers |
| Tabletop scenario walkthrough | Response to one critical scenario across views and teams | Before a launch or after a major topology change | Half a day of the responding teams; covers one scenario |
| CBAM (<a href="ch18-architecture-evolution-and-economics.md#sec_18_2_5">18.2.5</a>) | Economics and benefit per cost | Options differ materially in cost or quality | Utility and cost estimation |
| Lightweight review or checklist | Fast consistency check against known criteria | Reversible, familiar, low-risk change | Misses cross-attribute interactions and novel risk |
| Fitness functions (<a href="ch04-architecture-governance.md#sec_4_7">4.7</a>, <a href="#sec_6_3_1">6.3.1</a>) | Continuous structural or quality properties | The property can be automated and must hold on every change | Build and maintenance cost; cannot judge a novel design |



**Why it is needed.** Teams that know only the full method either skip evaluation or apply it to everything, and both errors are expensive. The evidence is a recorded method choice with its reason (<a href="#sec_6_1_3">6.1.3</a>), findings in the shared vocabulary, and an escalation whenever a light method finds a risk it cannot bound.

<a id="sec_6_2_3"></a>

### 6.2.3 Running an Evaluation

**Definition.** Running an evaluation covers its roles, preparation, conduct and report, which together decide whether its findings are trusted and acted on.

**Purpose.** A sound method run badly produces a meeting, not an evaluation. Independence, preparation and a clear report make the findings credible to the people who must fund the mitigations.

**What it includes.** Separate the roles. A facilitator runs the session and keeps time, a scribe records scenarios and findings as stated, and evaluators who did not design the architecture ask the questions. The architect presents and answers, decision makers rank the scenarios and own the outcome, and stakeholders contribute scenarios. Send the architecture material and the draft utility tree in advance, and check that the presenter can explain each approach against a scenario instead of describing components. In the session, time-box each scenario, record findings instead of redesigning the system in the room, and park disputes as trade-off points for the decision makers. The report states the scope, the scenarios and their ranking, the approaches analyzed, the findings and risk themes, the evidence used and the open questions, and it is filed as the architecture review record (<a href="ch07-solutions-architecture-artifacts.md#sec_7_5_4">7.5.4</a>). The follow-up turns each accepted finding into a backlog item, an ADR or a recorded risk acceptance with an owner and a date (<a href="#sec_6_3_4">6.3.4</a>).

**Why it is needed.** Evaluations run by the design’s own authors confirm their assumptions, sessions without a scribe leave contradicting memories, and reports without owners are never acted on. The evidence is a participant list that shows independent evaluators, the report filed as a review record, and follow-up items closed or explicitly accepted by their due dates.

**Example.** The payment redesign received a lightweight ATAM: four hours, the checkout and payments leads, an architect from another domain as lead evaluator and the product owner ranking the scenarios. Stakeholder voting added a scenario from customer support — a customer who sees PAYMENT_PENDING for an hour — which became a risk theme on customer trust and led to the delayed-payment notification in <a href="#sec_6_4">6.4</a>.

> [!WARNING]
>
> ### Common Pitfall
>
> Turning the evaluation into design by committee. The session drifts into redesigning the system in the room, the loudest participant’s preference becomes the recommendation, and no findings are recorded against scenarios. Keep the facilitator’s role separate from the architect’s, time-box each scenario, record findings rather than solutions, and leave the redesign to the team after the evaluation.

> [!IMPORTANT]
>
> ### Decision & Trade-off
>
> Who evaluates trades independence against context and cost.
>
> | Option | Choose when | Consequences |
> |:---|:---|:---|
> | Self-assessment by the design team | Reversible change or a well-known pattern | Cheap and fast; blind to the team’s own assumptions |
> | Peer evaluators from another team | Material change inside the organization | A fresh view at moderate cost; evaluators need time to learn the context |
> | External evaluation team | Hard-to-reverse investment, acquisition, or regulatory or contractual scrutiny | The most independent and credible; expensive, and the findings must be translated into the organization’s backlog |

<a id="sec_6_3"></a>

## 6.3 Evidence and Continuous Evaluation

A review is a judgment at one point in time. Evidence turns its assumptions into measurements, and continuous evaluation keeps the judgment valid while the system and its context change.

Evaluation evidence also informs portfolio decisions. Repeated findings about a system, such as poor resilience, high change cost or unsupported technology, are inputs to its business and technical fit assessment. The *Enterprise Architecture Handbook* explains how the enterprise assesses that fit across the application portfolio in [Section 11.2](https://github.com/cesarcastrocuba/handbook-enterprise-architecture/blob/read/manuscript/chapters/ch11-application-portfolio-management.md#sec-business-technical-fit).

<a id="sec_6_3_1"></a>

### 6.3.1 Architecture Fitness Functions

**Definition.** A fitness function in evaluation is the check <a href="ch04-architecture-governance.md#sec_4_7">4.7</a> defines — a repeatable test of an architectural characteristic — used to keep an evaluation finding true after the review.

**Purpose.** This unit does not redefine the term. It decides which findings become automated checks, at which level each check runs, and how its evidence is reviewed next to the rest of the test results.

**What it includes.** The properties selected from accepted decisions and evaluation findings, choosing from the mechanisms in <a href="ch04-architecture-governance.md#sec_4_7">4.7</a>. The level at which each runs: commit, build, release or scheduled exercise. The record that proves it ran, with an owner and a defined response. Sensitivity points are good candidates: if acknowledgment latency depends on the provider’s p99, a scheduled check against that budget keeps the finding alive after the session. A property that can only be observed under load or failure belongs in the scheduled exercises of <a href="ch16-testing-and-quality-verification.md#sec_16_3_1">16.3.1</a>, not in the pipeline.

**Why it is needed.** A fitness function that runs outside the test portfolio is invisible at release: nobody reads its red result next to the failed integration tests, and it is dropped at the first inconvenient failure. The evidence is one report in which architecture checks, contract tests and performance tests are read together, with an owner for every failure.

<a id="sec_6_3_2"></a>

### 6.3.2 Prototypes, Spikes and Proofs of Concept

**Definition.** A prototype, spike or proof of concept is a time-boxed experiment that answers one architectural question with evidence instead of opinion.

**Purpose.** Evaluations often find that a ranked risk rests on an assumption nobody has tested: that a provider honors idempotency keys, that a database sustains the write rate, or that a product integrates as its documentation claims. A small experiment settles the question before the design depends on it.

**What it includes.** Before starting, state the question, the success and failure criteria, the time box and what will be done with each outcome. <a href="#tbl-6-3">Table 6.3</a> distinguishes the common forms. Test the riskiest assumption under realistic conditions — data volume, failure and security configuration — rather than the happy path a vendor demonstration shows. Record the result as evidence in the ADR or the evaluation record, and discard the code unless the prototype was deliberately built to production standards. For product selection, the proof of concept is part of vendor evaluation (<a href="ch18-architecture-evolution-and-economics.md#sec_18_2_6">18.2.6</a>).

<a id="tbl-6-3"></a>



Table 6.3: Experiments that turn assumptions into evidence (time boxes are illustrative)

| Form | Question it answers | Typical time box | Output |
|:---|:---|:---|:---|
| Spike | Can this technique or library do what we need? | Hours to a few days | Yes or no with notes; code discarded |
| Architecture prototype | Does this structure meet a quality scenario? | One to three weeks | A measurement against the scenario |
| Proof of concept with a product | Does the product meet our criteria in our environment? | Two to six weeks | Scored evidence for the vendor evaluation |
| Benchmark | What load or latency can a component sustain? | Days | A repeatable test and its results |
| Walking skeleton | Does the end-to-end path work through every layer? | One or two iterations | A thin deployable slice kept as the base |



**Why it is needed.** Without an experiment, a risk is accepted on the strength of a slide, and the assumption fails after integration, when changing course is expensive. Experiments without stated criteria fail differently: they always succeed, because success was never defined, and throwaway code drifts into production. The evidence is a written question with criteria before the experiment, a recorded result linked to the decision, and a decision to discard or harden the code.

<a id="sec_6_3_3"></a>

### 6.3.3 Evaluating an Existing System

**Definition.** Evaluating an existing system assesses the architecture as built and operated, rather than as designed, against current and expected scenarios.

**Purpose.** Modernization, acquisition, due diligence and recurring incidents all start from the system that exists. Its real structure often differs from its diagrams, and its operating history provides evidence that a new design lacks.

**What it includes.** Recover the architecture from the system: dependency analysis of the code, runtime traces and service maps, deployment and infrastructure definitions, and data stores with their consumers. Compare the recovered structure with the intended one and record the differences. Add evidence that a design review cannot have: incident and problem history (<a href="ch15-deployment-and-operations.md#sec_15_3_2">15.3.2</a>), SLO attainment (<a href="ch14-observability-reliability-and-sre.md#sec_14_2_1">14.2.1</a>), cost per transaction (<a href="ch18-architecture-evolution-and-economics.md#sec_18_2_2">18.2.2</a>), change hotspots where code changes often and defects cluster, and the technical-debt register (<a href="ch18-architecture-evolution-and-economics.md#sec_18_2_1">18.2.1</a>). Then run the same scenario analysis as for a new design, including the scenarios the business expects next. The results feed the modernization options (<a href="ch18-architecture-evolution-and-economics.md#sec_18_1_1">18.1.1</a>) and the roadmap (<a href="ch18-architecture-evolution-and-economics.md#sec_18_3_2">18.3.2</a>).

**Why it is needed.** Assessing a legacy system from its old documentation repeats the documentation’s errors and misses the coupling that makes change slow; assessing it from interviews alone records opinions. The evidence is a recovered dependency map with its date and source, a list of differences from the intended architecture, operational measures for the period assessed, and scenario findings in the shared vocabulary.

<a id="sec_6_3_4"></a>

### 6.3.4 Tracking Findings and Re-evaluation

**Definition.** Findings tracking keeps evaluation results as owned, dated items; re-evaluation repeats the judgment when a trigger shows that it may no longer hold.

**Purpose.** Most of an evaluation’s value is realized after the session, when risks are mitigated or explicitly accepted. Re-evaluation catches the moment when a sound decision becomes unsound because the load, the provider, the regulation or the team changed.

**What it includes.** Record each finding with an identifier, the scenario and driver it affects, an owner, a response — mitigate, accept, transfer or investigate — and a due date, in the risk register that governance already reviews (<a href="ch04-architecture-governance.md#sec_4_4">4.4</a>). Link risks to the ADRs they affect, so a superseded decision carries its risks with it. Define re-evaluation triggers in the record: a measured sensitivity point crossing its threshold, a broken assumption, a new high-priority scenario, a major incident, or a set date for long-lived decisions. <a href="#fig-6-4">Figure 6.4</a> shows the loop. Measure the practice itself: the share of findings closed by their due date, incidents traced to risks that were found but not treated, and incidents traced to scenarios that nobody evaluated.



<a id="fig-6-4"></a>

![Evaluation as a loop of evidence, signals and re-evaluation](../../assets/diagrams/rendered/ch13-continuous-evaluation.png)

*Figure 6.4: Evaluation as a loop of evidence, signals and re-evaluation*



**Why it is needed.** A risk list without owners is a record of what was known before the incident, and decisions without triggers are revisited only after they fail. The evidence is a findings register with owners and dates, triggers recorded in the ADRs, monitoring for the sensitivity points, and re-evaluation records for every trigger that fired.

**Example.** The evaluation of the payment design left three follow-up items: confirm that the provider honors idempotency keys, alert on payment-queue age, and re-evaluate if queue age exceeds five minutes at p99 for a month. A one-week spike against the provider’s sandbox confirmed the first; the second became a fitness function that fails the release if the alert rule is missing; the third is a trigger in the ADR, checked by the monthly SRE review.

<a id="sec_6_3_5"></a>

### 6.3.5 Reporting Evaluation Results

**Definition.** An evaluation report is the short record of what was evaluated, against which scenarios, with what findings and with what decisions taken as a result.

**Purpose.** The report carries the evaluation to people who were not in the session. Decision makers need the risk themes and the choices they must make; delivery teams need the findings they own; governance needs evidence that the evaluation took place at the right weight.

**What it includes.** The scope, the design version and the evaluation weight chosen (<a href="#sec_6_1_3">6.1.3</a>). The business drivers and the priority scenarios. The findings, classified as risks, non-risks, sensitivity points and trade-off points (<a href="#sec_6_1_4">6.1.4</a>), and grouped into risk themes. The decisions requested and their owners. The follow-up items with dates, entered in the findings register (<a href="#sec_6_3_4">6.3.4</a>). A one-page summary leads the report, and the detail follows for those who need it.

**Why it is needed.** Findings that stay in workshop notes are lost when the participants move on. A long report without a summary is filed and not read. The evidence is a report linked from the ADRs it affects, with each requested decision answered and each follow-up item traceable in the register.

**Example.** The payment design report fits on two pages. Its summary names one risk theme, dependence on a single provider’s latency, and asks the product owner to approve a second provider. The detail lists eleven findings, each with an owner and a date.

> [!WARNING]
>
> ### Common Pitfall
>
> Treating the evaluation report as the end of the work. The findings are presented, everyone agrees and nothing changes: the mitigations have no owners, the triggers are not monitored, and the next review finds the same risks plus an incident. Put every finding into the register that governance reviews, turn measurable findings into fitness functions or alerts, and record triggers in the decisions they protect.

> [!IMPORTANT]
>
> ### Decision & Trade-off
>
> How evaluation continues after a review trades effort against how quickly a broken assumption is noticed.
>
> | Option | Choose when | Consequences |
> |:---|:---|:---|
> | Point-in-time evaluation, repeated at major milestones | Stable context and slowly changing load | Cheapest; a broken assumption may go unnoticed until the next milestone |
> | Evaluation plus monitored triggers and fitness functions | Consequential decisions running in production | Assumptions are watched continuously; alerts and checks need owners |
> | Scheduled periodic re-evaluation, for example yearly | Long-lived platforms, regulated systems and high-impact decisions | Catches slow drift in context; uses stakeholder time even when nothing changed |

<a id="sec_6_4"></a>

## 6.4 Worked Example: Evaluating the Payment Design

*In practice:* This example applies a lightweight ATAM to one decision in the reference checkout: whether payment authorization happens inside the checkout request or after the order is accepted. Figures are illustrative.

**1. Architectural drivers.** Acknowledge an order within 2 seconds at the 99th percentile at 500 submissions per second; never charge a customer twice for one payment attempt; keep checkout available at 99.9% even though the payment provider has variable latency and occasional outages.

**2. Utility tree and quality attribute scenarios.** The decision makers rated the scenarios as in <a href="#fig-6-1">Figure 6.1</a>; the three rated high in importance are analyzed below.

<a id="tbl-6-4"></a>



Table 6.4: Quality attribute scenarios for the payment decision

| ID | Scenario | Measure |
|:---|:---|:---|
| QAS-PERF-01 | At peak load a customer submits an order | Durable `order_id` returned within 2 s at p99 |
| QAS-AVL-02 | The payment provider is unavailable for 10 minutes | Orders are still accepted; none is lost; payments complete within 30 minutes of recovery |
| QAS-INT-03 | The provider charges but the response times out | The retry produces no second charge; the attempt resolves to AUTHORIZED or DECLINED |



**3. Candidate designs.** *A* — synchronous authorization inside the checkout request. *B* — accept the order, publish an event through the transactional outbox and authorize asynchronously with a stable `payment_attempt_id` (<a href="ch10-integration-architecture.md#sec_10_7_1">10.7.1</a>).

**4. Risks, non-risks and sensitivity points.** In *A*, acknowledgment latency is sensitive to the provider’s p99, and a provider outage becomes a checkout outage — a risk against QAS-AVL-02. In *B*, payment completion time is sensitive to consumer concurrency and provider rate limits; the customer sees PAYMENT_PENDING; and UNKNOWN outcomes need reconciliation. Passing the payment attempt identifier as the provider’s idempotency key is a non-risk for QAS-INT-03, provided the provider honors it — an assumption to confirm in the ICD.

**5. Trade-offs.** The payment timeout is a trade-off point: a shorter timeout protects latency in *A* but raises the rate of UNKNOWN outcomes in both designs. Design *B* trades immediate payment confirmation, a user-experience quality, for availability and latency.

**6. Evaluation evidence.** A load test at 120% of peak gives a p99 acknowledgment of 0.4 s for *B* against 2.6 s for *A*. Fault injection that blocks the provider for 10 minutes loses no orders in *B*, and the backlog drains in 7 minutes. Forcing timeouts on 10,000 authorizations produces no duplicate charges.

**7. Decision outcome.** Design *B* is selected and recorded in an ADR, with conditions: reconciliation of UNKNOWN attempts, an alert on payment-queue age and a customer notification when payment is delayed. Re-evaluate if the business requires synchronous payment confirmation or if queue age exceeds 5 minutes at p99 for a month.

**8. Follow-up.** The three conditions and the provider assumption entered the findings register with owners (<a href="#sec_6_3_4">6.3.4</a>). The risk theme from Phase 2, customer trust while payment is pending, was accepted by the product owner with the notification as its mitigation.

> [!NOTE]
>
> ### Architecture Review Checklist — Evaluation
>
> □ Is the evaluation weight proportionate to risk, with sensitivity points, trade-offs and re-evaluation triggers recorded?
>
> □ Are the evaluated scenarios ranked by business importance and difficulty, each with a measurable response?
>
> □ Were the evaluators independent of the design, and is the report filed as an architecture review record?
>
> □ Does every ranked risk that rests on an untested assumption have a prototype, benchmark or other evidence?
>
> □ Does every finding have an owner, a response and a due date, and is each decision’s re-evaluation trigger monitored?

<a id="sec_6_5"></a>

## 6.5 Chapter Review

<a id="sec_6_5_1"></a>

### 6.5.1 Key Takeaways

- An evaluation produces evidence that a design meets its requirements; it is worth its findings, not its ceremony.
- Drivers and a utility tree rank the scenarios that matter, and the weight of the evaluation follows the cost of being wrong, not the size of the project.
- Scenario-based methods such as ATAM walk concrete scenarios through the design and record risks, non-risks, sensitivity points and trade-offs.
- Who evaluates trades independence against context and cost: the design team, peers from another team or an external team.
- Fitness functions, prototypes and spikes turn assumptions into measurements, and findings with owners and re-evaluation triggers keep the judgment valid as the system changes.

<a id="sec_6_5_2"></a>

### 6.5.2 Review Questions

1.  How do the drivers and the utility tree decide which scenarios an evaluation analyzes, and what sets the weight of the evaluation (<a href="#sec_6_1">Section 6.1</a>)?
2.  What are the steps of ATAM, and how do risks, sensitivity points and trade-off points differ (<a href="#sec_6_2">Section 6.2</a>)?
3.  When is a self-assessment enough, and when are peer or external evaluators worth their cost (<a href="#sec_6_2">Section 6.2</a>)?
4.  How do fitness functions, spikes and a findings register keep an evaluation valid after the review (<a href="#sec_6_3">Section 6.3</a>)?
5.  In the payment design example, why was the payment timeout a trade-off point, and which conditions came with the choice of asynchronous authorization (<a href="#sec_6_4">Section 6.4</a>)?

<a id="sec_6_6"></a>

## 6.6 Further Reading

<!-- library:further-reading ch06 -->

- Kazman, R., Klein, M. and Clements, P. *ATAM: Method for Architecture Evaluation*. Technical Report CMU/SEI-2000-TR-004, Software Engineering Institute, Carnegie Mellon University, 2000.
- Clements, P., Kazman, R. and Klein, M. *Evaluating Software Architectures: Methods and Case Studies*. Addison-Wesley, 2002.
- Barbacci, M. et al. *Quality Attribute Workshops (QAWs), Third Edition*. Technical Report CMU/SEI-2003-TR-016, Software Engineering Institute, Carnegie Mellon University, 2003. With Cervantes and Kazman (2016), *Designing Software Architectures: A Practical Approach*: ADD 3.0.
- Kazman, R., Bass, L., Abowd, G. and Webb, M. “SAAM: A Method for Analyzing the Properties of Software Architectures.” *Proceedings of the 16th International Conference on Software Engineering (ICSE)*, 1994, pp. 81–90.
- Clements, P. *Active Reviews for Intermediate Designs*. Technical Note CMU/SEI-2000-TN-009, Software Engineering Institute, Carnegie Mellon University, 2000.
- Knodel, J. and Naab, M. *Pragmatic Evaluation of Software Architectures*. Springer, 2016.
- Ford, N., Parsons, R., Kua, P. and Sadalage, P. *Building Evolutionary Architectures*. O’Reilly Media, 2nd edition, 2022. Fitness functions.
- Bass, L., Clements, P. and Kazman, R. *Software Architecture in Practice*, 4th ed. Addison-Wesley,
  2021. 
- Ciceri, C., Farley, D., Ford, N., Harmel-Law, A., Keeling, M., Lilienthal, C., Rosa, J., von Zitzewitz, A., Weiss, R. and Woods, E. *Software Architecture Metrics*. O’Reilly, 2022. Measures and fitness functions that keep an evaluation current.

<!-- /library -->

---

← [5. Architecture Documentation](ch05-architecture-documentation.md) · [Contents](../../README.md) · [7. Solutions Architecture Artifacts](ch07-solutions-architecture-artifacts.md) →
