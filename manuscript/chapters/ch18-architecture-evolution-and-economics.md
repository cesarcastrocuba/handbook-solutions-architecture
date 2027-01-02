← [17. Platform Architecture](ch17-platform-architecture.md) · [Contents](../../README.md) · [19. AI and Machine Learning Architecture](ch19-ai-and-machine-learning-architecture.md) →

<a id="sec_ch_18"></a>

# 18. Architecture Evolution and Economics

Evolutionary architecture makes the cost of change visible and manageable. A modernization plan identifies which capability changes, which interfaces remain stable and which risks can be reduced incrementally. Economic reasoning — lifecycle cost, risk exposure, organizational capacity and the value of reversibility — is part of every significant architecture decision, not a separate finance exercise.

> [!NOTE]
>
> ### When to Use This Chapter
>
> - Planning the modernization or migration of a legacy capability or data store.
> - Comparing build, buy and managed-service options, or architecture alternatives that differ in cost.
> - Deciding how much technical debt to accept, and when to repay it.
> - Preparing an exit plan or roadmap for a critical dependency.
> - Evaluating vendors and products through an RFP or a proof of concept.
> - Assessing a portfolio before a cloud migration.

> [!TIP]
>
> ### Key Takeaway
>
> Change is cheapest when it is incremental, reversible and measured. Modernize in slices that each have one authoritative writer, reconciliation and a rollback path, and compare options on multi-year cost and benefit — including operations, risk and exit — rather than on license or build price.

<a id="sec_18_1"></a>

## 18.1 Modernization and Migration

Modernization is a portfolio of small, reversible moves rather than a single replacement program. The section covers the options available per capability, the pattern that lets old and new implementations coexist safely, and the data work that usually decides whether a migration succeeds.

A solution modernizes one capability. The enterprise sequences many such modernizations across the portfolio and decides which systems are retained, replaced or retired. The *Enterprise Architecture Handbook* treats portfolio-level modernization in [Section 19.2](https://github.com/cesarcastrocuba/handbook-enterprise-architecture/blob/read/manuscript/chapters/ch19-enterprise-transformation-and-modernization.md#sec-portfolio-modernization).

Inside each system, the migration is carried out step by step, with patterns such as the strangler fig and branch by abstraction. The *Software Architecture Handbook* covers incremental migration patterns in [Section 11.5](https://github.com/cesarcastrocuba/handbook-software-architecture/blob/read/manuscript/chapters/ch11-decomposition.md#sec-migration-patterns).

<a id="sec_18_1_1"></a>

### 18.1.1 Modernization Options

**Definition.** Modernization options are the standard ways of changing how a capability is delivered and operated, usually summarized as the “Rs” of migration. Naming varies between sources; the set below follows a widely used seven-option version that originated in cloud migration guidance.

**Purpose.** The options give a shared vocabulary for the first architectural decision of any modernization: what kind of change is this capability worth? They inform the investment case, the sequencing of a roadmap and the boundary between architectural work and pure infrastructure work. They also prevent a single preferred answer, usually “rebuild” or “lift and shift”, from being applied to an entire estate.

**What it includes.** Each option describes a different depth of change and a different expected benefit (<a href="#tbl-18-1">Table 18.1</a>). Applying them requires a capability-level assessment of business value, technical condition, change drivers, dependencies and risk, plus an explicit statement of the benefit the chosen option is expected to deliver.

<a id="tbl-18-1"></a>



Table 18.1: Modernization options and when each fits

| Option | What it means | Fits when |
|:---|:---|:---|
| Retire | Decommission the capability | It no longer delivers enough value |
| Retain | Keep as is for now | Change would cost more than it returns, or another dependency must move first |
| Rehost | Move to new infrastructure with minimal change (“lift and shift”) | Speed matters, for example a data-center exit; benefits are limited |
| Relocate | Move to another platform of the same type, for example between virtualization platforms | Infrastructure change without application change |
| Repurchase | Replace with a commercial or SaaS product | The capability is not differentiating |
| Replatform | Adopt managed services with limited code change | Operational burden is the main problem |
| Refactor | Restructure or rebuild to change architectural characteristics | Scalability, agility or cost needs cannot be met otherwise |



**Why it is needed.** A migration that reproduces the old system in the new environment without changing its constraints may raise cost without delivering the intended benefit, and big-bang replacement concentrates integration and cut-over risk in one window. The evidence that the choice was sound is a capability-level options analysis naming the value, the change drivers, the selected option and the rejected alternatives with the reason each was rejected.

<a id="sec_18_1_2"></a>

### 18.1.2 Strangler Fig Migration

**Definition.** The Strangler Fig pattern places a routing façade in front of the legacy system and moves capabilities to a new implementation one slice at a time while both coexist. An anti-corruption layer translates between the legacy model and the new domain model.

**Purpose.** The pattern converts a high-risk replacement into a sequence of bounded, reversible releases. It lets the organization learn from production behavior, retire legacy functions only when evidence supports it, and keep serving customers throughout. That is why it is the default choice for capabilities whose business rules are poorly documented or whose replacement cannot be paused.

**What it includes.** A routing façade that decides which implementation serves each request, and an anti-corruption layer that isolates the legacy model. One authoritative writer for each data domain during coexistence, and a defined cut-over point, rollback boundary and migration gate per slice (<a href="#fig-18-1">Figure 18.1</a>). Each gate routes a bounded cohort to the replacement, compares outputs with the legacy path through a shadow or parallel run, confirms rollback ownership and stop conditions, and retires the legacy path only when correctness and operational readiness are demonstrated.



<a id="fig-18-1"></a>

![Strangler Fig migration with anti-corruption layer](../../assets/diagrams/rendered/strangler.png)

*Figure 18.1: Strangler Fig migration with anti-corruption layer*



**Why it is needed.** Dual writes without reconciliation create divergent records that nobody can safely merge, and a façade without a single authoritative writer simply moves the ambiguity. Without slice gates, coexistence becomes permanent and the organization pays for two systems indefinitely. The evidence is a per-slice record of authoritative writer, reconciliation frequency and thresholds, cohort size, rollback window and legacy endpoints retired.

<a id="sec_18_1_3"></a>

### 18.1.3 Data Migration Strategies

**Definition.** A data migration strategy is the planned movement and transformation of persistent data from a source system to a target system while both must remain correct. Data is usually the hardest part of a migration, because it must stay correct while the systems around it change.

**Purpose.** The strategy determines downtime, risk exposure and the evidence available before cut-over. Choosing it early lets the architect size the coexistence period, the reconciliation effort and the rollback plan, and it exposes data-quality problems while there is still time to fix them.

**What it includes.** The main approaches differ in how much downtime and coexistence they require (<a href="#tbl-18-2">Table 18.2</a>). Whatever the approach, the plan covers early profiling and cleansing of source data, transformation rules agreed with business owners, and validation by record counts, checksums, business totals and sampled field comparison. It also covers a rehearsal with production-like volumes and measured duration, and an explicit rollback point that states how data written after cut-over would be carried back.

<a id="tbl-18-2"></a>



Table 18.2: Data migration strategies and their trade-offs

| Strategy | How it works | Trade-offs |
|:---|:---|:---|
| Big bang | Migrate all data in one cut-over window | Simple to reason about; long downtime and high risk if the cut-over fails |
| Incremental (trickle) | Move data in batches by entity, tenant or time range | Lower risk per step; both systems must coexist and stay consistent |
| Continuous synchronization | Replicate changes from old to new, often with change data capture, until cut-over | Minimal downtime; requires careful handling of conflicts and ordering |
| Parallel run | Run both systems on the same inputs and compare outputs before switching | Strong evidence of correctness; doubles operating effort for a period |



**Why it is needed.** Unvalidated transformation silently corrupts records, and the failure usually surfaces weeks later as a reconciliation break or a regulatory report that does not add up. A migration without a rehearsal cannot state how long cut-over takes or whether the rollback actually works. The evidence is a data migration plan with profiling results, business-owned transformation rules, validation criteria, a measured rehearsal and a tested rollback point.

**Example.** The reference checkout scenario keeps payment data in a regulated store while order data moves to a new platform. The team profiles the source, agrees transformation rules with finance, runs continuous synchronization, and validates business totals daily against the provider’s settlement reports before retiring the old store.

<a id="sec_18_1_4"></a>

### 18.1.4 Cloud Migration Assessment

**Definition.** A cloud migration assessment establishes what a portfolio contains, how its parts depend on each other and which modernization option suits each, before any workload moves.

**Purpose.** It replaces a single migration decision with an evidence-based plan per workload, and it reveals the dependencies that decide which systems must move together.

**What it includes.** Discover applications, data, infrastructure, licenses, owners and support dates, using automated discovery as well as interviews, because undocumented dependencies are the main source of surprises. Map dependencies to form migration groups, and pay special attention to latency-sensitive paths and to large data sets that are slow and costly to move. Classify each workload against the options in <a href="#sec_18_1_1">18.1.1</a> using its business value, technical condition, compliance limits and remaining life, and name those to retire or retain. Check licensing terms in the target environment. Confirm that the landing zone (<a href="ch12-infrastructure-and-cloud-architecture.md#sec_12_1_1">12.1.1</a>), identity, connectivity (<a href="ch12-infrastructure-and-cloud-architecture.md#sec_12_2_2">12.2.2</a>) and operating model are ready. Build the business case on multi-year cost (<a href="#sec_18_2_3">18.2.3</a>), including the period of running both estates. Sequence the work in waves, beginning with a low-risk workload that exercises the whole path, and define the rollback point and acceptance criteria for each wave.

**Why it is needed.** Migrations planned from an inventory spreadsheet tend to split systems that depend on each other, and they discover the licensing or latency constraint during cut-over. The evidence is a discovery record with named owners, a dependency map, a recorded option per workload, a readiness review of the landing zone and a completed pilot wave with measured results.

*Developed as a case:* [Cloud-to-cloud migration of a claims service](https://cesarcastrocuba.github.io/docforge-solutions-architecture/site/cloud-migration/index.html).

<a id="sec_18_1_5"></a>

### 18.1.5 Decommissioning and Retirement

**Definition.** Decommissioning is the controlled shutdown of a system or capability once its work has moved elsewhere or is no longer needed. It includes the data, interfaces, infrastructure, contracts and knowledge attached to it.

**Purpose.** Retirement is where modernization returns its savings. Until the old system is switched off, the organization pays for both, and the old system keeps its attack surface, its licences and its operating burden. A planned retirement also protects data that must be kept and obligations that outlive the system.

**What it includes.** Retirement criteria agreed in advance, such as no remaining consumers, parity confirmed and a final reconciliation passed. A consumer inventory built from traffic, not from documentation, with each consumer moved or confirmed gone. A data decision for each store: migrate, archive with retention and retrieval, or delete with evidence. Revocation of credentials, certificates and network routes. Termination of licences and support contracts. Updates to the architecture repository, the service catalog and the runbooks. A short observation period with the system stopped but recoverable, followed by final removal.

**Why it is needed.** A system that is switched off without a consumer inventory breaks something nobody listed. A system that is never switched off turns a migration into permanent coexistence. The evidence is a retirement record with the criteria met, the consumer inventory, the data decisions and the cost removed.

**Example.** The legacy order-status endpoint of the ERP is retired after traffic analysis shows one remaining consumer, a store reporting job. The job moves to the new API, the endpoint is disabled for two weeks with no calls observed, and its credentials and routes are then removed.

> [!WARNING]
>
> ### Common Pitfall
>
> Treating a migration plan as a schedule rather than a risk-reduction sequence. Teams announce a cut-over date, skip the parallel run to protect it, and discover the reconciliation gap in production. Plan the evidence first — profiling, business-owned rules, validation criteria and a rehearsal — and let the date follow from the evidence, not the other way around.

> [!IMPORTANT]
>
> ### Decision & Trade-off
>
> How should a legacy capability be modernized?
>
> | Option | Choose when | Consequences |
> |:---|:---|:---|
> | Rehost or replatform the whole capability | The main driver is infrastructure exit or operational burden and the business rules are stable | Fastest route out of the data center and least business change; architectural constraints travel with the code and cost may rise |
> | Strangler Fig, slice by slice | Business rules are poorly documented, the capability is business-critical, or delivery must continue throughout | Bounded risk and continuous learning; prolonged coexistence, reconciliation effort and disciplined retirement gates |
> | Rebuild and replace in one release | The capability is small, well understood, and a short outage is acceptable | Clean target design and no coexistence cost; concentrated risk and a long feedback gap before the first real evidence |

*Developed as a case:* [Cloud-to-cloud migration of a claims service](https://cesarcastrocuba.github.io/docforge-solutions-architecture/site/cloud-migration/index.html).

<a id="sec_18_2"></a>

## 18.2 Architecture Economics and Sourcing

Economic reasoning turns architecture options into comparable propositions: what the organization pays over the life of the solution, what risk it carries, what it can reverse, and what each unit of delivered value costs. Other chapters apply the same reasoning to their own cost drivers: infrastructure cost and capacity (<a href="ch12-infrastructure-and-cloud-architecture.md#sec_12_5_2">12.5.2</a>), platform economics and chargeback (<a href="ch17-platform-architecture.md#sec_17_10">17.10</a>) and the cost of AI capabilities (<a href="ch19-ai-and-machine-learning-architecture.md#sec_19_7">19.7</a>). <a href="#fig-18-2">Figure 18.2</a> summarizes the sourcing economics: options, total cost, exit and unit cost.



<a id="fig-18-2"></a>

![Sourcing economics: options, total cost, exit and unit cost](../../assets/diagrams/rendered/ch13-economics.png)

*Figure 18.2: Sourcing economics: options, total cost, exit and unit cost*



A solution’s costs and benefits are compared with other investments in the enterprise portfolio. The *Enterprise Architecture Handbook* treats total cost of ownership at enterprise scale in [Section 17.4](https://github.com/cesarcastrocuba/handbook-enterprise-architecture/blob/read/manuscript/chapters/ch17-investment-portfolio-and-value-management.md#sec-total-cost-ownership) and business cases for architecture in [Section 17.1](https://github.com/cesarcastrocuba/handbook-enterprise-architecture/blob/read/manuscript/chapters/ch17-investment-portfolio-and-value-management.md#sec-business-cases).

<a id="sec_18_2_1"></a>

### 18.2.1 Technical Debt

**Definition.** Technical debt is the future cost or constraint created by a design choice; it is not the same as old technology.

**Purpose.** The metaphor gives teams a way to discuss shortcuts as decisions with a price rather than as moral failings. It informs prioritization of remediation work, the capacity reserved for repayment in each delivery cycle, and the conversation with business owners about why a shortcut that saves a sprint may cost several later.

**What it includes.** Fowler’s technical debt quadrant distinguishes debt by whether it was deliberate or inadvertent and prudent or reckless. A deliberate, prudent shortcut with a known repayment trigger can be rational; reckless debt and unowned coupling that repeatedly delays releases are not. A debt register records, for each item, the concrete consequence — the “interest” in slower changes, incidents, cost or risk — the evidence for it, the remediation and its cost, the owner, and the trigger or date for repayment.

**Why it is needed.** Debt without a recorded consequence, owner or repayment trigger accumulates silently until it blocks delivery, and blanket rewrites often create more risk than they remove. Prioritizing by interest paid — using incident contribution, change lead time and the number of teams affected — keeps remediation proportional. The evidence is a register entry with interest, supporting evidence, remediation cost, owner and trigger, reviewed in the same cycle as feature work.

<a id="sec_18_2_2"></a>

### 18.2.2 FinOps and Unit Economics

**Definition.** FinOps links technology spending — cloud, SaaS, licences and AI — to accountable teams and business value through cost allocation, optimization and forecasting; unit economics expresses that cost per unit of business output rather than per invoice line.

**Purpose.** Unit economics makes architecture and product decisions comparable. It answers whether a design is affordable at real demand, which tenant or journey consumes the margin, and whether an optimization actually improved the service or merely moved cost. It informs sizing, caching and tenancy decisions, and it gives finance and engineering a shared measure.

**What it includes.** Allocation of shared cost to the teams that can influence it, a small set of unit measures — cost per transaction, tenant or capability — tracked at normalized demand, forecasts with stated assumptions, and a review cadence with anomaly alerts. Normalize billing data from several providers to the FinOps Open Cost and Usage Specification (<span data-source="focus-specification">FOCUS</span>), so that unit costs are comparable across providers. Cost is always read alongside performance and reliability so that a saving is not achieved by consuming recovery headroom.

**Why it is needed.** Cost reduction without service-level context can degrade customer outcomes, and aggressive right-sizing can remove the capacity that absorbs a failure. Without unit measures, a cheaper platform can look better while quietly increasing retries, support load or incident cost. The evidence is a unit-cost trend at normalized demand, with the drivers of change explained rather than merely plotted.

<a href="ch19-ai-and-machine-learning-architecture.md#sec_ch_19">Chapter 19</a> (<a href="ch19-ai-and-machine-learning-architecture.md#sec_19_7">19.7</a>) applies unit economics to token, retrieval, evaluation and human-review costs for AI workloads.

<a id="sec_18_2_3"></a>

### 18.2.3 Build, Buy and Managed Services

**Definition.** A build, buy or managed-service decision is the choice of who designs, operates and evolves a capability over its life; it weighs differentiation, control, integration cost, lifecycle support, security responsibilities and exit cost, not license price alone.

**Purpose.** The decision determines where the organization spends scarce engineering capacity and which risks it retains. It informs the sourcing strategy, the contract terms and the operating model, and it sets expectations about how quickly the capability can change when the business does.

**What it includes.** A multi-year total cost of ownership (TCO), commonly over three to five years, using the same categories for every option (<a href="#tbl-18-3">Table 18.3</a>). The comparison also states the differentiation argument, the integration and data-egress effort, the security responsibilities that stay with the organization, and the exit cost that would be incurred if the choice were reversed.

<a id="tbl-18-3"></a>



Table 18.3: Total cost of ownership categories for sourcing comparisons

| Cost category | Examples |
|:---|:---|
| One-time | Build or implementation, licenses, migration, integration, training |
| Recurring | Infrastructure or subscription, support contracts, operations staff, upgrades |
| Risk | Expected cost of outages, security incidents and compliance gaps |
| Exit | Data extraction, re-implementation, parallel running and retraining |



**Why it is needed.** Comparing license or build price alone systematically favors the option that hides operations, risk and exit costs, and those costs return later as budget overruns and lock-in. A managed service reduces operational toil but increases provider dependency, so the trade-off must be stated rather than assumed. The evidence is a three-to-five-year TCO with the same categories for every option and assumptions explicit enough to be challenged.

Buy what is not differentiating; build what creates competitive advantage or where no product fits the constraints.

*Developed as a case:* [Cloud-to-cloud migration of a claims service](https://cesarcastrocuba.github.io/docforge-solutions-architecture/site/cloud-migration/index.html).

<a id="sec_18_2_4"></a>

### 18.2.4 Portability and Vendor Lock-in

**Definition.** Portability is the degree to which a solution can move between providers or platforms without redesign; it has degrees across data, APIs, runtime and operations.

**Purpose.** Portability is an insurance decision. It informs which boundaries deserve abstraction, how much provider-specific value the organization is willing to forgo, and what an exit would cost in time and risk. It matters most where a dependency supports a critical function, where regulation requires an exit strategy, or where provider terms can change the economics of the solution.

**What it includes.** A deliberate choice of the boundaries to protect, typically data formats and core domain contracts, and an exit plan for each critical dependency. The exit plan names data export formats and a tested export, contractual terms for termination and data return, a candidate alternative, and the estimated migration effort. Some regulations require such plans: the EU <span data-source="eu-regulation-2022-2554">Digital Operational Resilience Act</span> (DORA, Regulation (EU) 2022/2554) requires financial entities to have exit strategies for ICT services that support critical or important functions (Article 28(8)), backed by contractual exit provisions (Article 30).

**Why it is needed.** Avoiding all provider-specific features can sacrifice significant value and produce a costly lowest-common-denominator platform, while assuming portability without testing the export produces a plan that fails at the moment it is needed. The evidence is an exercised export and a named alternative, not a design principle.

*Developed as a case:* [Cloud-to-cloud migration of a claims service](https://cesarcastrocuba.github.io/docforge-solutions-architecture/site/cloud-migration/index.html).

<a id="sec_18_2_5"></a>

### 18.2.5 Comparing Options by Cost and Benefit

**Definition.** Comparing options by cost and benefit is the practice of ranking alternatives on the utility they deliver per unit of cost, so that a difference in quality is weighed explicitly rather than treated as an unarguable preference.

**Purpose.** Many architecture decisions trade cost against quality: a more expensive design may meet a latency target, reduce incidents or shorten recovery. This comparison makes that exchange visible and gives decision owners a defensible basis for choosing, and it exposes options that cost more without improving any prioritized scenario.

**What it includes.** The Cost Benefit Analysis Method (CBAM), from the Software Engineering Institute, builds on ATAM results (<a href="ch06-architecture-evaluation.md#sec_6_1_1">6.1.1</a>, <a href="ch06-architecture-evaluation.md#sec_6_2_1">6.2.1</a>). Stakeholders assign utility to the response levels of the priority quality scenarios, estimate how much each architectural strategy improves those responses, and rank strategies by benefit divided by cost. A lightweight version is often enough — a table of options, scenarios improved, estimated utility gain, multi-year cost and the resulting ratio (<a href="#tbl-18-4">Table 18.4</a> illustrates the shape).

<a id="tbl-18-4"></a>



Table 18.4: Lightweight cost-benefit comparison (illustrative figures)

| Option | Priority scenarios improved | Estimated utility gain | Three-year cost | Benefit per cost |
|:---|:---|:---|:---|:---|
| A: extend current platform | Recovery time only | 20 | 1.0 (index) | 0.20 ratio |
| B: managed queue with replay | Recovery time, peak throughput | 55 | 1.6 | 0.34 ratio |
| C: redesign with regional failover | Recovery time, throughput, residency | 80 | 3.2 | 0.25 ratio |



**Why it is needed.** Comparing cost and quality without explicit utility assumptions turns a trade-off into an opinion, and the option with the loudest advocate usually wins. The value of the method is that assumptions become visible and can be challenged, not that the numbers are precise. The evidence is a comparison stating scenarios improved, utility gain, multi-year cost and ratio, with assumptions recorded and the chosen option captured in an ADR.

**Example.** A team comparing two integration designs finds that the cheaper option meets the throughput target but doubles the recovery time, which is the scenario the business cares about most. The comparison shows the utility gain of the second option outweighs its cost, and the ADR records both the ratio and the assumption that would reverse it.

<a id="sec_18_2_6"></a>

### 18.2.6 Vendor and Product Evaluation

**Definition.** Vendor and product evaluation is a structured comparison of candidate products or suppliers against weighted requirements, ending in a recorded recommendation backed by evidence.

**Purpose.** It separates a product’s fit from its marketing and from the preferences of those involved, and gives procurement and the decision makers a defensible basis for commitments that last for years.

**What it includes.** Begin with requirements and decision drivers (<a href="ch03-architecture-decisions.md#sec_3_2">3.2</a>) and not with a product list. Use a request for information to learn the market, and a request for proposal (RFP) when formal, comparable bids are needed or procurement rules require them. Apply mandatory criteria first as gates, such as security, data location and regulatory fit (<a href="ch13-security-architecture.md#sec_13_8_1">13.8.1</a>), and agree weighted criteria before any bid is opened. Score independently, then moderate the differences, and keep technical scoring separate from price so that price does not color the assessment. Normalize bids to multi-year total cost (<a href="#sec_18_2_3">18.2.3</a>), including integration, migration, operations and exit. Treat vendor demonstrations and answers as claims to verify. Run a time-boxed proof of concept on the riskiest claims with exit criteria agreed in advance, using production-shaped data and your own team at the controls; a proof of concept does not validate operability, which needs a pilot. Check references chosen for similarity to your case, and record conflicts of interest. <a href="../appendices/appendix-b-reusable-artifact-schemas.md#sec_b_8">Appendix B.8</a> provides a scoring template.

**Why it is needed.** Criteria written after a preferred product has emerged only justify a decision already made, and a proof of concept without exit criteria always succeeds. The evidence is criteria and weights dated before the bids were opened, individual and moderated scores, proof-of-concept results against exit criteria and an architecture decision record of the outcome (<a href="ch03-architecture-decisions.md#sec_3_4">3.4</a>).

**Example.** Two iPaaS bids pass the residency gate. A two-week proof of concept on the ERP connector fails one bid on partial-failure reporting, and the ADR records the result.

> [!WARNING]
>
> ### Common Pitfall
>
> Comparing options on the number that is easiest to obtain. License price, build estimate or monthly cloud bill are visible, while operations, risk and exit are estimated; the comparison then silently assumes the hard parts are free. Use one cost framework for every option, state the confidence of each estimate, and treat an option whose exit cost is unknown as unquantified rather than cheap.

> [!IMPORTANT]
>
> ### Decision & Trade-off
>
> How should a capability be sourced?
>
> | Option | Choose when | Consequences |
> |:---|:---|:---|
> | Build | The capability differentiates the business or no product fits its constraints | Full control and fit; the organization owns delivery, security fixes, operations and lifecycle cost |
> | Buy a product (licensed or SaaS) | The capability is common and a product covers most requirements | Faster delivery and vendor-maintained features; customization limits and exposure to the vendor roadmap and pricing |
> | Managed platform service | The capability is undifferentiated infrastructure, such as a database or queue, with demanding operations | Less operational toil and built-in resilience; provider dependency, quotas and an exit plan to maintain (<a href="#sec_18_2_4">18.2.4</a>) |

<a id="sec_18_3"></a>

## 18.3 Sustainable Evolution and Roadmaps

Evolution is sustainable when each change leaves the estate easier to change than before, and when the sequence of changes is planned rather than discovered.



<a id="fig-18-3"></a>

![Roadmap waves, retirement gates and debt repayment](../../assets/diagrams/rendered/ch13-roadmap.png)

*Figure 18.3: Roadmap waves, retirement gates and debt repayment*



A solution roadmap is one input to the enterprise roadmap, which sequences work across many solutions. The *Enterprise Architecture Handbook* covers roadmap formats and communication in [Section 16.5](https://github.com/cesarcastrocuba/handbook-enterprise-architecture/blob/read/manuscript/chapters/ch16-gap-analysis-roadmaps-and-transition-architectures.md#sec-roadmap-formats).

Sustainable evolution also depends on how each system manages its technical debt. The *Software Architecture Handbook* explains how to identify, classify and prioritize debt in [Section 23.2](https://github.com/cesarcastrocuba/handbook-software-architecture/blob/read/manuscript/chapters/ch23-evolving-architecture.md#sec-technical-debt).

<a id="sec_18_3_1"></a>

### 18.3.1 Efficiency and Sustainability

**Definition.** Efficient architecture aligns resource consumption with useful work; sustainability extends the same reasoning to energy, hardware and the environmental cost of running the solution.

**Purpose.** Efficiency reduces cost and environmental impact without reducing the service the system delivers. It informs capacity decisions, storage tiering, data-retention design and the choice between precomputed and on-demand work, and it gives a defensible answer when an estate is asked to reduce consumption.

**What it includes.** Less idle capacity, less unnecessary data movement and duplication, appropriate storage tiers, right-sized instances and schedules that match demand. These measures reduce both cost and environmental impact, but must not remove reliability or recovery headroom: a system without spare capacity cannot absorb a zone loss or a demand spike. Measure emissions per unit of work, for example with the Software Carbon Intensity specification (<span data-source="iso-iec-21031">ISO/IEC 21031:2024</span>). It combines energy, grid carbon intensity and embodied hardware emissions per functional unit. State the functional unit, the boundary and the data sources, and report the trend at normalized demand.

**Why it is needed.** Efficiency work that ignores reliability trades a visible saving for an invisible risk, and sustainability claims without measurement are marketing. The evidence is consumption at normalized demand, with the headroom retained for failure and peak stated explicitly, and with each saving linked to a scenario that still passes.

<a id="sec_18_3_2"></a>

### 18.3.2 Architecture Roadmaps

**Definition.** An architecture roadmap is a sequenced plan of target-state capabilities, transition states, dependencies, risk retirement and measurable milestones, including explicit retirement criteria for legacy assets.

**Purpose.** The roadmap turns a target-state diagram into an executable plan. It informs investment timing, staffing and dependency management, and it lets governance check progress against outcomes rather than activity. It is also the place where the organization decides what it will stop doing, which is usually the harder decision.

**What it includes.** Transition states with the capabilities delivered in each, migration dependencies between them, the risk retired at each step, measurable milestones, retirement criteria and dates for legacy assets, and capacity reserved for technical debt repayment (<a href="#fig-18-3">Figure 18.3</a>). Progress is reviewed against capability outcomes and decommissioned assets, not against documents produced or meetings held. The table below states the question each roadmap element answers and the evidence of progress.

<a id="tbl-18-5"></a>



Table 18.5: Roadmap elements and the questions they answer

| Roadmap element | Question it answers | Evidence of progress |
|:---|:---|:---|
| Transition state | What is true after this step, and what still depends on the legacy path? | Capabilities live and legacy paths still in use |
| Capability milestone | Which outcome can the business use? | Measured outcome, not delivered activity |
| Dependency | What must move first? | Dependency closed or explicitly deferred |
| Retirement criterion | When can the legacy asset be switched off? | Recorded criteria, date and owner |
| Risk retired | Which exposure is reduced? | Risk-register entry closed |
| Debt capacity | What improvement is funded alongside delivery? | Repayment items completed per wave |



**Why it is needed.** A target-state diagram without migration sequencing is not an executable plan, and a roadmap without retirement criteria produces permanent coexistence and rising operating cost. The evidence is a roadmap with transition states, dependencies, milestones and explicit retirement criteria, tracked by legacy endpoints retired.

**Example.** The ERP order capability from <a href="#sec_18_4">18.4</a> is planned in three waves. Each wave names the slices it moves, the dependency it clears, the legacy functions it retires and the milestone evidence; the debt lane reserves capacity in every wave so that the anti-corruption layer does not become permanent.

<a id="sec_18_3_3"></a>

### 18.3.3 Measuring Modernization Progress

**Definition.** Modernization progress is measured by the outcomes a migration delivers and the legacy it removes, not by the work performed.

**Purpose.** Programs that measure activity report steady progress while costs rise and the old system stays. Outcome measures show whether each wave delivered its benefit and whether coexistence is shrinking. They give governance a reason to continue, adjust or stop.

**What it includes.** Legacy endpoints, interfaces and data stores retired, against the roadmap. Share of traffic or transactions served by the new implementation. Cost of coexistence: the run cost of the old and new systems together, by month. Change measures for the modernized capability, such as lead time and change failure rate, before and after. Quality outcomes named in the business case, such as incident counts or recovery time. Reconciliation drift and parity defects during coexistence. Each measure has a baseline, a target and an owner, and is reported per wave.

**Why it is needed.** Without a cost of coexistence, a stalled migration looks like a successful one. Without before-and-after change measures, the claim that the new system is easier to change is untested. The evidence is a wave report with each measure against its baseline and target.

**Example.** After two waves of the ERP order migration, 60 percent of orders flow through the new capability and four legacy endpoints are retired. The cost of coexistence has started to fall, and lead time for order-rule changes has dropped from weeks to days (illustrative figures).

<a id="sec_18_3_4"></a>

### 18.3.4 Funding Evolution

**Definition.** Funding evolution is the way an organization pays for continuous architectural change, such as debt repayment, upgrades and modernization, alongside new features.

**Purpose.** Architecture decays if improvement depends on winning a new project each time. A funding model that reserves capacity for change keeps the estate easier to change, and lets teams repay debt before it blocks delivery.

**What it includes.** A share of each team’s capacity reserved for improvement, agreed with product owners and reviewed each quarter. Separate investment cases for large modernizations, with the benefit and the cost of coexistence stated (<a href="#sec_18_2_5">18.2.5</a>). Product-based funding for long-lived capabilities, rather than project budgets that end at go-live. Lifecycle budgets for platform and runtime upgrades, planned before support ends. Reporting of improvement work against the debt register (<a href="#sec_18_2_1">18.2.1</a>), so that spending can be linked to the interest it removes.

**Why it is needed.** When every change must win a project budget, upgrades wait until support ends and debt is repaid only after an incident. The evidence is reserved capacity in team plans, debt items closed against it, and upgrades completed before their end-of-support dates.

**Example.** Each team working on checkout reserves a fixed share of every sprint for improvement. The anti-corruption layer from the ERP migration is retired from that capacity once the last slice has moved, without a separate project.

> [!WARNING]
>
> ### Common Pitfall
>
> A migration that never retires old paths is accumulation, not modernization. Both systems keep running, reconciliation becomes permanent and operating cost rises instead of falling. Give every slice retirement criteria and a date, and track legacy endpoints retired as a primary progress measure.

> [!IMPORTANT]
>
> ### Decision & Trade-off
>
> How should the roadmap be sequenced?
>
> | Option | Choose when | Consequences |
> |:---|:---|:---|
> | Capability-by-capability, highest value first | Value is uneven and early wins fund the program | Early benefit and visible progress; shared dependencies may be deferred and become blockers |
> | Dependency-first, shared platform early | Many capabilities depend on a common platform, identity or data model | Removes the main blocker once; little visible business value for several months |
> | Risk-first, fragile assets early | Regulatory, security or resilience exposure is concentrated in a few assets | Reduces the largest exposure quickly; may spend capacity on low-value assets and delay differentiating work |

<a id="sec_18_4"></a>

## 18.4 Worked Example: Modernizing a Legacy ERP Order Capability

*In practice:* This example applies a strangler-fig migration that keeps one authoritative writer per slice and measures progress by legacy paths retired.

A 20-year-old ERP exposes batch files, a read-only order-status endpoint and undocumented business rules, and a single replacement release would carry unacceptable risk. A new order-validation capability is placed behind a routing façade; the ERP remains authoritative for fulfillment. An anti-corruption layer maps legacy status codes to the new domain model.

One slice moves at a time. Each slice has entry criteria, a data-ownership decision, a parallel-run comparison, a rollback window and an exit criterion for retiring the legacy function. The business case includes the cost of running both systems during coexistence and the risk of maintaining two models indefinitely.

The illustrative plan has three waves. Wave 1 moves order validation and retires two ERP validation screens. Wave 2 moves order-status queries and retires the status endpoint (<a href="#sec_18_1_5">18.1.5</a>). Wave 3 moves order capture, and the ERP stays authoritative for fulfillment. Each slice records its authoritative writer, a 14-day parallel run with zero unexplained differences, a rollback window and the legacy endpoint it retires.

**Deliverables:** options analysis (<a href="#sec_18_1_1">18.1.1</a>); ADR for the façade; wave plan; reconciliation report; coexistence-cost trend.

**Evidence.** Parity defects, reconciliation drift trend, share of traffic migrated, rollback exercise and legacy endpoints retired.

> [!NOTE]
>
> ### Architecture Review Checklist — Evolution and economics
>
> □ Is the modernization option justified by capability value and change drivers?
>
> □ Does each migration slice have a single authoritative writer, reconciliation and rollback?
>
> □ Are cost comparisons multi-year, including operations and exit costs?
>
> □ Is there a data migration strategy with validation, rehearsal and a rollback point?
>
> □ Is technical debt recorded with its interest, owner and repayment trigger?
>
> □ Does the roadmap include retirement criteria for legacy assets?
>
> □ Where options differ in cost and quality, are they compared on benefit per cost with utility and cost assumptions recorded?
>
> □ Does each critical dependency have a tested exit plan that meets applicable regulatory requirements?
>
> □ Are products selected using mandatory criteria and weights agreed before bids are opened, with the riskiest claims proven against exit criteria?

<a id="sec_18_5"></a>

## 18.5 Chapter Review

<a id="sec_18_5_1"></a>

### 18.5.1 Key Takeaways

- Change is cheapest when it is incremental, reversible and measured: modernization is a portfolio of small moves, not one replacement program.
- The strangler fig lets old and new implementations coexist, provided each slice has one authoritative writer, reconciliation and a rollback path.
- Compare options on multi-year cost and benefit, including operations, risk, reversibility and exit, rather than on license or build price.
- Sourcing (build, buy or a managed service) is decided per capability.
- Evolution is sustainable when each change leaves the estate easier to change, and the roadmap is sequenced by value, dependency or risk.

<a id="sec_18_5_2"></a>

### 18.5.2 Review Questions

1.  What are the options for modernizing a legacy capability, and why is a single replacement release usually the riskiest (<a href="#sec_18_1">Section 18.1</a>)?
2.  Which costs and risks must a multi-year comparison of architecture options include beyond license or build price (<a href="#sec_18_2">Section 18.2</a>)?
3.  How should a capability be sourced, and what does each option cost in control and exit (<a href="#sec_18_2">Section 18.2</a>)?
4.  When should a roadmap be sequenced by value, by dependency or by risk (<a href="#sec_18_3">Section 18.3</a>)?
5.  In the ERP example, what did each slice need before it moved, and how was the progress of the migration measured (<a href="#sec_18_4">Section 18.4</a>)?

<a id="sec_18_6"></a>

## 18.6 Further Reading

<!-- library:further-reading ch18 -->

- Fowler, M. “Strangler Fig Application”. martinfowler.com, 2004, revised 2024. With Newman (2019), *Monolith to Microservices*: incremental migration.
- Cunningham, W. “The WyCash Portfolio Management System”. *OOPSLA ’92 Experience Report*, 1992. Origin of the technical debt metaphor.
- Storment, J.R. and Fuller, M. *Cloud FinOps*. O’Reilly Media, 2nd edition, 2023. Unit economics and cost accountability.
- Fowler, M. “Technical Debt Quadrant.” martinfowler.com, 2009.
- Kazman, R., Asundi, J. and Klein, M. *Making Architecture Design Decisions: An Economic Approach*. Technical Report CMU/SEI-2002-TR-035, Software Engineering Institute, Carnegie Mellon University,
  2002. CBAM.
- Tune, N. and Perrin, J.-G. *Architecture Modernization: Socio-Technical Alignment of Software, Strategy, and Structure*. Manning, 2024. Aligning modernization with strategy, domains and teams.

<!-- /library -->

---

← [17. Platform Architecture](ch17-platform-architecture.md) · [Contents](../../README.md) · [19. AI and Machine Learning Architecture](ch19-ai-and-machine-learning-architecture.md) →
