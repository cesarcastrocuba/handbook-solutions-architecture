← [7. Solutions Architecture Artifacts](ch07-solutions-architecture-artifacts.md) · [Contents](../../README.md) · [9. Data Architecture](ch09-data-architecture.md) →

<a id="sec_ch_8"></a>

# 8. Architecture Frameworks, Methods and Standards

Frameworks, methods, templates, notations and standards operate at different levels and are complementary, not interchangeable. Their value lies in improving decisions, shared understanding and assurance with proportionate effort. Applying every element of every framework mechanically produces redundant artifacts.

> [!NOTE]
>
> ### When to Use This Chapter
>
> - Choosing which frameworks, methods and notations a program or solution will use, and for which concern.
> - Selecting an evaluation, design or economic method for a decision.
> - Checking which laws, regulations, standards and assurance schemes may apply to a solution.
> - Aligning a solution with an industry reference model or an enterprise architecture practice.

> [!TIP]
>
> ### Key Takeaway
>
> Frameworks are tools for specific concerns, not a production checklist. Choose each one for a concern no other artifact covers, keep one authoritative source per concern, and treat regulatory instruments as applicability questions to be confirmed — never assume that every regulation applies to every solution.

<a id="sec_8_1"></a>

## 8.1 Positioning the Main Frameworks

**Definition.** Frameworks, methods, notations and standards are tools that answer different questions at different levels of an organization, and positioning them means deciding which question each one answers for this program or solution.

**Purpose.** Positioning prevents the two common failures: adopting an enterprise framework to solve a documentation problem, and using a diagramming notation to make a governance decision. It informs the framework selection record, the tailoring rationale and the artifact set — because a framework that produces an artifact nobody consumes is cost without assurance.

**What it includes.** Four layers constrain each other (<a href="#fig-8-1">Figure 8.1</a>). Enterprise direction sets scope, capability and guardrails, and solution description addresses stakeholder concerns for one system. Decision and evidence practice records what was chosen and demonstrates that it works, and standards and assurance impose obligations and define acceptable proof. The selection test is simple: for each framework activity, identify its consumer, the decision it supports, the artifact it produces and who maintains that artifact. Remove the activity if it adds no unique evidence.



<a id="fig-8-1"></a>

![Framework layers and the obligations between them](../../assets/diagrams/rendered/ch15-positioning.png)

*Figure 8.1: Framework layers and the obligations between them*



<a href="#tbl-8-1">Table 8.1</a> places each framework at one of these layers and states its primary scope, so that overlapping names can be assigned to a single layer before adoption is discussed.

<a id="tbl-8-1"></a>



Table 8.1: Positioning the main frameworks by layer, scope and use

| Framework or practice | Type and layer | Primary scope | Use it for |
|:---|:---|:---|:---|
| TOGAF Standard (ADM) | Enterprise architecture method and governance framework | Enterprise transformation | Capability planning, target and transition architectures, governance |
| <span data-source="archimate-3-2">ArchiMate</span> | Modeling language | Enterprise landscape | Relating business, application and technology elements |
| <span data-source="iso-iec-ieee-42010">ISO/IEC/IEEE 42010</span> | International standard | Architecture descriptions | Organizing descriptions by stakeholders, concerns, viewpoints and views |
| arc42 | Documentation template | One software system | Structuring a system architecture description |
| C4 model | Diagramming approach | Software structure | Context, container and component views |
| ADRs | Architecture decision record practice | Individual decisions | Recording rationale and consequences |
| DDD and Event Storming | Design approach and workshop technique | Domain boundaries | Bounded contexts, language and domain events |
| ATAM | Evaluation method | Consequential designs | Scenario-based trade-off and risk analysis |
| Well-architected frameworks | Provider review guidance | Cloud workloads | Structured review across reliability, security, cost and related pillars (<a href="ch12-infrastructure-and-cloud-architecture.md#sec_12_7">12.7</a>) |
| Zachman Framework | Enterprise ontology | Classification of descriptions | Checking completeness of enterprise descriptions |
| SAFe | Scaled agile delivery framework | Large programs | Architectural runway and enablers in program planning |
| Industry reference models | Domain vocabularies and interface standards | One industry | Starting point for capability maps and partner interfaces |



**Why it is needed.** Frameworks overlap in vocabulary and artifact names, and an organization that adopts several without positioning them gets two capability maps, three decision logs and no agreement about which one governs. The evidence is a selection record naming, for each adopted framework, the concern it covers, its consumer and the artifact it produces — plus the activities deliberately not adopted and why.

**Example.** A single solution adopts quality scenarios, C4 views, ADRs and automated tests as its core set, and uses ISO/IEC/IEEE 42010 only as a checklist for stakeholder concerns. It does not adopt an enterprise framework, because the enterprise practice already owns capability and transition planning.

> [!WARNING]
>
> ### Common Pitfall
>
> Positioning frameworks by reputation rather than by concern. A team adopts an enterprise framework because it is the organizational standard, spends months on capability models that no delivery decision consumes, and then documents the actual solution in slides. Start from the decisions that need support, choose the smallest set that supports them, and record why each larger framework was not adopted.

> [!IMPORTANT]
>
> ### Decision & Trade-off
>
> How much framework should a program adopt?
>
> | Option | Choose when | Consequences |
> |:---|:---|:---|
> | Lightweight set: quality scenarios, C4, ADRs, tests | A single solution or a small group of teams | Low overhead and fast feedback; little support for portfolio-level planning |
> | Solution set plus arc42 and a review method | Several teams, external interfaces or regulated evidence | Consistent descriptions and auditable decisions; needs templates and review discipline |
> | Enterprise framework (TOGAF ADM, ArchiMate) on top | Portfolio transformation, many dependent programs | Shared capability and transition planning; significant modeling effort and tooling, which pays back only at enterprise scale |

<a id="sec_8_2"></a>

## 8.2 Enterprise and Description Frameworks

Enterprise frameworks set direction and guardrails; description frameworks make one system understandable to its stakeholders. This section positions the main ones and shows how they hand work to each other.



<a id="fig-8-2"></a>

![From enterprise direction to solution evidence](../../assets/diagrams/rendered/ch15-frameworks.png)

*Figure 8.2: From enterprise direction to solution evidence*



This chapter positions enterprise frameworks from the solutions architect’s point of view: what to take from them and when. The *Enterprise Architecture Handbook* applies the TOGAF Standard and the ADM at enterprise scale in [Section 3.1](https://github.com/cesarcastrocuba/handbook-enterprise-architecture/blob/read/manuscript/chapters/ch03-enterprise-architecture-frameworks.md#sec-togaf-adm) and explains how to select and combine frameworks for a practice in [Section 3.7](https://github.com/cesarcastrocuba/handbook-enterprise-architecture/blob/read/manuscript/chapters/ch03-enterprise-architecture-frameworks.md#sec-selecting-frameworks).

<a id="sec_8_2_1"></a>

### 8.2.1 TOGAF Standard and the ADM

**Definition.** The TOGAF Standard, published by The Open Group, provides enterprise architecture concepts, governance guidance and the Architecture Development Method (ADM). The ADM is an iterative cycle that runs from an architecture vision through business, information systems and technology architectures to migration planning and implementation governance, with requirements management at its center.

**Purpose.** The ADM informs enterprise-level capability planning, target states, transition architectures and the governance checkpoints between them. It gives a large organization a shared sequence for deciding what to change, in what order, and who approves the transition, and it provides the vocabulary in which solution work is scoped.

**What it includes.** The cycle (Preliminary; Architecture Vision; Business, Information Systems and Technology Architectures; Opportunities and Solutions; Migration Planning; Implementation Governance; Architecture Change Management) and the artifacts each phase produces, tailored to the organization’s scale. It does not prescribe service decomposition and does not replace system-specific engineering detail such as interface contracts or failure sequences (<a href="#fig-8-2">Figure 8.2</a>).

**Why it is needed.** Without a shared enterprise cycle, programs optimize locally and produce transition plans that conflict over funding, dependencies and sequencing. The consequence is duplicated investment and migrations that block each other. The evidence is a tailored ADM with named phase outputs, gate criteria and a requirements-management log — not a certificate or a full set of templates.

<a id="sec_8_2_2"></a>

### 8.2.2 ISO/IEC/IEEE 42010

**Definition.** <span data-source="iso-iec-ieee-42010">ISO/IEC/IEEE 42010</span> defines what an architecture description should contain: identified stakeholders and their concerns, viewpoints that frame those concerns, views that apply the viewpoints, and correspondences that keep views consistent.

**Purpose.** The standard informs how a description is organized so that each stakeholder can find the view that answers their concern, and how consistency between views is maintained. It is the reference an architect uses when reviewing whether a document set is a description or a pile of diagrams.

**What it includes.** Stakeholders and concerns, viewpoints with their model kinds, views, correspondences and the rationale for architectural decisions. It does not prescribe a method or a notation, so it composes with arc42 and C4 rather than competing with them.

**Why it is needed.** Descriptions grow by accretion: a context diagram here, a deployment diagram there, each with different names for the same service. The practical lesson is to choose views by concern — operations needs deployment, security needs trust boundaries, product needs capability context — and to record correspondences. The evidence is a description whose views name their audience and concern and whose element names agree across views.

<a id="sec_8_2_3"></a>

### 8.2.3 arc42

**Definition.** arc42 is a pragmatic, freely available template for documenting a software architecture, structured in twelve sections from introduction and goals through building blocks, runtime and deployment views to risks, technical debt and glossary.

**Purpose.** arc42 informs the structure of a solution architecture description. It gives a team a shared table of contents so that a reader knows where to find goals, constraints, building blocks, decisions and quality requirements, and it makes gaps visible: an empty section is a question, not a blank page.

**What it includes.** Introduction and goals, constraints, context and scope, solution strategy, building-block view, runtime view, deployment view, cross-cutting concepts, architecture decisions, quality requirements, risks and technical debt, and glossary. Fill sections selectively according to risk. <a href="ch05-architecture-documentation.md#sec_5_3_2">Section 5.3.2</a> shows what each section holds and what it references instead of restating.

**Why it is needed.** Completing every section without purpose produces a large but unhelpful document, and skipping the ones that matter leaves reviewers without the context to judge the design. The evidence is a description that uses the template as a checklist of concerns, states which sections are intentionally light, and links decisions and quality requirements to their own artifacts rather than restating them.

<a id="sec_8_2_4"></a>

### 8.2.4 C4 Model

**Definition.** The C4 model is a four-level diagramming approach for software structure, defined in <a href="ch05-architecture-documentation.md#sec_5_1_2">5.1.2</a>.

**Purpose.** Among the frameworks in this chapter, C4 answers one narrow question: which structural views to draw, at which level of detail and for whom. It is positioned here so it is not mistaken for a method that covers decisions or evaluation.

**What it includes.** Only diagram levels and their vocabulary. It pairs naturally with arc42 (<a href="#sec_8_2_3">8.2.3</a>), which supplies the document structure C4 lacks, and with an ADR log and an evaluation method from <a href="#sec_8_3">8.3</a> for what diagrams cannot record.

**Why it is needed.** Adopting C4 as if it were the whole documentation approach leaves decisions, quality scenarios and evidence unrecorded even though the diagrams look complete. The evidence is a documentation set in which C4 views sit alongside decision records and quality scenarios. <a href="ch05-architecture-documentation.md#sec_5_1_2">Section 5.1.2</a> gives the levels and their review evidence.

<a id="sec_8_2_5"></a>

### 8.2.5 Zachman Framework and SAFe

**Definition.** The Zachman Framework is an ontology for classifying enterprise architecture descriptions, and the Scaled Agile Framework (SAFe) defines roles and practices for agile delivery across many teams.

**Purpose.** Zachman informs completeness checking: it asks whether the description answers what, how, where, who, when and why from each perspective, from executive to implementer. SAFe informs how architecture work enters program planning, through the architectural runway and enabler work. Each answers a different question, and neither replaces a solution method.

**What it includes.** Zachman’s matrix of questions against perspectives, which prescribes no method, and SAFe’s roles, events and artifacts, revised regularly by Scaled Agile, Inc. Its architectural concepts include the architectural runway — existing technical foundations that let near-term features be delivered without excessive redesign — and enabler work to extend it.

**Why it is needed.** Zachman used as a production template generates cells nobody reads; used as a completeness check it exposes missing perspectives cheaply. SAFe adopted without an architecture practice produces enablers that are not tied to decisions. The evidence is a completeness review that names the cells deliberately left empty, and a program plan in which enablers trace to recorded architecture decisions.

<a id="sec_8_2_6"></a>

### 8.2.6 Industry Reference Models

**Definition.** Industry reference models are published vocabularies, capability maps and interface standards that a sector shares, such as BIAN for banking or <span data-source="hl7-fhir">HL7 FHIR</span> for healthcare.

**Purpose.** Reference models inform design reuse and partner integration. Adopting a common vocabulary reduces mapping effort, shortens integration projects and makes a capability map comparable with peers and products. They are a starting point, not a mandate.

**What it includes.** A reference model with a versioned release: BIAN’s service landscape for banking; TM Forum Open Digital Architecture and Open APIs for telecommunications; HL7 FHIR for health data; ACORD for insurance; <span data-source="iec-62264">ISA-95</span> for manufacturing integration (<a href="#tbl-8-2">Table 8.2</a>).

<a id="tbl-8-2"></a>



Table 8.2: Industry reference models and what they provide

| Industry | Reference model | Provides |
|:---|:---|:---|
| Banking | BIAN (Banking Industry Architecture Network) | Service landscape and service-domain definitions for banking capabilities |
| Telecommunications | TM Forum Open Digital Architecture and Open APIs | Component architecture and standardized APIs |
| Healthcare | HL7 FHIR | Resource model and APIs for exchanging health data |
| Insurance | ACORD standards | Data and messaging standards |
| Manufacturing | ISA-95 (IEC 62264) | Integration model between enterprise and control systems |



**Why it is needed.** Reference models are versioned — HL7 FHIR, for example, has Release 4 (2019) and Release 5 (2023), with materially different resources — so a design that does not record its release can silently mix incompatible vocabularies. Following a model rigidly where it does not fit the business recreates the problems of a universal canonical model (<a href="ch09-data-architecture.md#sec_9_3_2">9.3.2</a>). The evidence is the release adopted, the deviations chosen and their reason.

**Example.** A bank maps its payment and account capabilities to BIAN service domains, records the release, and documents two deviations where the product organization is structured differently. Partner interfaces use the industry API definitions rather than a bespoke schema.

> [!WARNING]
>
> ### Common Pitfall
>
> Using an enterprise framework to document a single solution. The team produces capability maps, governance registers and metamodel entities for one system, while the interfaces that actually need agreement remain undescribed. Match the framework to the level of the question: enterprise frameworks set direction, and solution frameworks describe the system.

> [!IMPORTANT]
>
> ### Decision & Trade-off
>
> Which description framework should a solution use?
>
> | Option | Choose when | Consequences |
> |:---|:---|:---|
> | C4 views plus ADRs | Small team, reversible change, internal stakeholders | Fast to produce and easy to keep current; weaker support for formal stakeholder-concern traceability |
> | arc42 with C4 views and ADRs | Multiple teams, external interfaces or regulated evidence | Complete concern structure and reviewable decisions; more sections to maintain and a risk of template filling |
> | <span data-source="iso-iec-ieee-42010">ISO/IEC/IEEE 42010</span> viewpoints on top of arc42 | Formal review, safety or regulated contexts | Explicit stakeholders, concerns and correspondences; additional modeling effort that pays back only where assurance is required |

<a id="sec_8_3"></a>

## 8.3 Modeling, Design and Evaluation Methods

Methods answer different questions: elicitation, design, decision, evaluation, economic comparison and assurance. Naming the purpose first is what prevents using an evaluation method to design or a documentation template to decide. <a href="#fig-8-3">Figure 8.3</a> shows the methods in sequence, with evaluation feeding design.



<a id="fig-8-3"></a>

![Methods in sequence, with evaluation feeding design](../../assets/diagrams/rendered/ch15-methods.png)

*Figure 8.3: Methods in sequence, with evaluation feeding design*



Collaborative modelling methods, such as domain storytelling and event storming, connect solution-level design to the language of the business. The *Software Architecture Handbook* explains how teams use them to find bounded contexts in [Section 8.5](https://github.com/cesarcastrocuba/handbook-software-architecture/blob/read/manuscript/chapters/ch08-strategic-ddd.md#sec-collaborative-modeling).

<a id="sec_8_3_1"></a>

### 8.3.1 ATAM

**Definition.** The Architecture Tradeoff Analysis Method (ATAM), developed at the Software Engineering Institute, evaluates an architecture against prioritized quality attribute scenarios.

**Purpose.** ATAM informs a consequential design decision by exposing where the architecture is sensitive and where attributes trade against each other. It gives stakeholders a structured way to challenge the design against their own scenarios, and it produces a risk list that governance can act on rather than a pass-or-fail verdict.

**What it includes.** Its outputs distinguish risks, non-risks, sensitivity points (where a property depends strongly on one decision) and trade-off points (where one decision affects several attributes in opposite directions). <a href="ch06-architecture-evaluation.md#sec_ch_6">Chapter 6</a> applies the method step by step (<a href="ch06-architecture-evaluation.md#sec_6_2_1">6.2.1</a>) and decides when its weight is justified (<a href="ch06-architecture-evaluation.md#sec_6_1_3">6.1.3</a>).

**Why it is needed.** ATAM reveals architectural uncertainty; it does not certify that a system meets its production SLOs. A design reviewed only by its authors tends to confirm its own assumptions, and the trade-off points surface later as incidents. The evidence is a documented scenario set, a ranked risk list with owners, and the sensitivity and trade-off points recorded in the review.

**Example.** Comparing synchronous with asynchronous payment authorization exposes sensitivity points such as provider latency, duplicate-charge risk, recovery complexity and business tolerance for pending orders.

<a id="sec_8_3_2"></a>

### 8.3.2 ArchiMate

**Definition.** <span data-source="archimate-3-2">ArchiMate</span>, also from The Open Group, is a modeling language for relationships among business, application and technology elements.

**Purpose.** ArchiMate informs enterprise landscapes, capability-to-application traceability and transformation roadmaps. It gives a precise vocabulary for relationships — serving, realizing, accessing — so that an impact question (“what applications support this capability?”) can be answered from a model rather than from interviews.

**What it includes.** A metamodel with business, application, technology and implementation layers; viewpoints that select the elements relevant to a concern; and a notation for relations. It is a language, not a method, and it depends on a modeling discipline that keeps the repository current.

**Why it is needed.** Using enterprise notation for every small design can overwhelm engineering teams, and an unmaintained model becomes confidently wrong. A practical test is whether a concrete question, such as “which applications serve this capability, and which are being retired?”, can be answered from the model without interviews. If it cannot, the model is either incomplete or drawn at the wrong level. The evidence is a model scoped to the questions it must answer, with an owner, a review cadence and a stated level of abstraction.

<a id="sec_8_3_3"></a>

### 8.3.3 Domain-Driven Design and Event Storming

**Definition.** Domain-Driven Design (DDD) provides strategic patterns such as bounded contexts, ubiquitous language and context maps, and Event Storming is a collaborative workshop for discovering domain events, commands, policies and boundaries.

**Purpose.** DDD and Event Storming inform ownership and language before services are decomposed. They reveal where the business uses one word for different things, where a process crosses an organizational boundary, and where a transaction must be consistent. That is exactly the information a service boundary decision needs.

**What it includes.** Bounded contexts with explicit relationships (shared kernel, customer-supplier, anti-corruption layer), a ubiquitous language per context, and a domain model; Event Storming’s timeline of events, commands, policies and hotspots, run with domain experts. <a href="ch11-application-architecture.md#sec_11_1">Section 11.1</a> covers decomposition.

**Why it is needed.** Decomposing by technical layer or by team structure produces services that share a database and a vocabulary, and every change then requires coordination. Not every discovered domain event should become a published integration event, however: the evidence is a context map with owners and a small set of published events justified by a consumer need (<a href="ch10-integration-architecture.md#sec_10_1">10.1</a>).

<a id="sec_8_3_4"></a>

### 8.3.4 Well-Architected Frameworks

**Definition.** Cloud providers publish well-architected frameworks that structure workload reviews around pillars such as security, reliability, performance, cost, operations and sustainability.

**Purpose.** The frameworks inform a structured review of a workload against provider best practice. They are useful as a checklist for concerns a team may have under-weighted — cost allocation, quota limits, recovery — and as a shared vocabulary for a review with platform and security teams.

**What it includes.** Pillars, design principles, questions and recommended practices per service, plus review tooling in some providers. Their pillars, extensions and use in reviews are described in <a href="ch12-infrastructure-and-cloud-architecture.md#sec_12_7">12.7</a>.

**Why it is needed.** They complement, rather than replace, the evaluation methods above: a framework review checks a workload against provider best practice, while ATAM-style evaluation tests a design against the solution’s own quality scenarios. A review that only applies the provider checklist can pass while the business scenario is unmet. The evidence is the review output mapped to the scenarios it did and did not cover.

<a id="sec_8_3_5"></a>

### 8.3.5 Choosing Methods by Purpose

**Definition.** Choosing methods by purpose is the practice of naming the question first — elicit, design, decide, evaluate, compare economics, assure or describe — and then selecting the method whose output answers it.

**Purpose.** It informs the method selection for each stage of the work and prevents method theater: a workshop that produces no decision, an evaluation that recommends a design, a template that is asked to justify a trade-off. It also makes the cost of each method visible, because every method consumes stakeholder time.

**What it includes.** A mapping from purpose to method to output (<a href="#tbl-8-3">Table 8.3</a>), with the section that owns each method. Naming the purpose first avoids using an evaluation method to design, or a documentation template to decide.

<a id="tbl-8-3"></a>



Table 8.3: Methods by purpose and their outputs

| Purpose | Methods | Output | See |
|:---|:---|:---|:---|
| Elicit and prioritize quality requirements | Quality Attribute Workshop (QAW) | Prioritized quality attribute scenarios | <a href="ch01-architecture-requirements.md#sec_1_3">1.3</a> |
| Design | Attribute-Driven Design (ADD), Domain-Driven Design | Design decisions tied to drivers | <a href="ch03-architecture-decisions.md#sec_ch_3">Chapter 3</a>, <a href="#sec_8_3_3">8.3.3</a> |
| Record decisions | Architecture Decision Records | ADRs with context, options and consequences | <a href="ch03-architecture-decisions.md#sec_3_4">3.4</a> |
| Evaluate | ATAM, scenario-based workshop, lightweight review | Risks, sensitivity and trade-off points | <a href="ch06-architecture-evaluation.md#sec_6_2">6.2</a>, <a href="#sec_8_3_1">8.3.1</a> |
| Compare economics | CBAM, multi-year TCO | Benefit-per-cost ranking of options | <a href="ch18-architecture-evolution-and-economics.md#sec_18_2">18.2</a> |
| Assure continuously | Review checklists, fitness functions, audits | Evidence that decisions hold | <a href="ch04-architecture-governance.md#sec_4_4">4.4</a>, <a href="ch06-architecture-evaluation.md#sec_6_3_1">6.3.1</a> |
| Describe | <span data-source="iso-iec-ieee-42010">ISO/IEC/IEEE 42010</span>, arc42, C4, <span data-source="archimate-3-2">ArchiMate</span> | Views addressing stakeholder concerns | <a href="ch05-architecture-documentation.md#sec_5_1">5.1</a>, <a href="ch05-architecture-documentation.md#sec_5_3">5.3</a>, <a href="#sec_8_2">8.2</a> |



**Why it is needed.** Methods borrowed without a purpose create activity without evidence: a design workshop substitutes for a decision, or an ATAM is run after the architecture is irreversible and becomes a ratification. The evidence is a method-to-purpose record for the work, naming the output each method produced and who consumed it.

**Example.** For a contested integration design, the team runs a QAW to rank scenarios, uses ADD to propose two designs, records the choice as an ADR, and runs a lightweight ATAM on the top three scenarios. It does not run CBAM, because the options do not differ materially in cost.

> [!WARNING]
>
> ### Common Pitfall
>
> Running an evaluation method as a ratification ritual. The design is already built, the scenarios are chosen to match it, and ATAM produces a risk list nobody acts on. Choose the method before the design is committed, let stakeholders bring their own scenarios, and record what would have to change for the evaluation to fail.

> [!IMPORTANT]
>
> ### Decision & Trade-off
>
> How much evaluation does a design need?
>
> | Option | Choose when | Consequences |
> |:---|:---|:---|
> | Peer review against a checklist | Reversible change with familiar technology | Cheap and fast; misses cross-attribute trade-offs and stakeholder disagreement |
> | Scenario workshop on the top scenarios | Material change with a few uncertain quality attributes | Focused evidence in a day or two; covers only the chosen scenarios, so their ranking must be right |
> | Full ATAM, with CBAM where options differ in cost | Hard-to-reverse, cross-organizational or high-impact architecture | Systematic risks, sensitivity and trade-off points with stakeholder buy-in; days of stakeholder time and trained facilitation |

<a id="sec_8_4"></a>

## 8.4 Regulatory and Compliance Landscape

Laws, regulations, contractual standards and assurance schemes differ in legal force and scope, and none applies to every solution: legal, privacy and compliance owners decide applicability, while the architect translates applicable obligations into requirements, decisions, controls and evidence (<a href="ch04-architecture-governance.md#sec_4_1_1">4.1.1</a>).



<a id="fig-8-4"></a>

![Determining whether an instrument applies and what it requires](../../assets/diagrams/rendered/ch15-regulatory.png)

*Figure 8.4: Determining whether an instrument applies and what it requires*



A solution maps its obligations to controls for its own scope. Enterprises map the same regulations to control frameworks once and reuse that mapping across solutions, so the solution should start from it. The *Enterprise Architecture Handbook* covers control frameworks and compliance mapping in [Section 15.5](https://github.com/cesarcastrocuba/handbook-enterprise-architecture/blob/read/manuscript/chapters/ch15-enterprise-security-architecture-and-risk.md#sec-control-frameworks).

<a id="sec_8_4_1"></a>

### 8.4.1 Laws and Regulations

**Definition.** Laws and regulations are instruments with legal force that create obligations on organizations meeting their scope conditions, enforced by a regulator or court.

**Purpose.** They inform which obligations become requirements, which evidence an auditor or regulator will expect, and which architectural choices are constrained — data location, retention, logging, accessibility, incident notification. They also inform the record of what does not apply, which is as important as the list of what does.

**What it includes.** The instruments in <a href="#tbl-8-4">Table 8.4</a>, each with its nature and scope, architectural implications, and the evidence and handbook section that elaborates it. The matrix is a starting point for the applicability conversation, not legal advice; confirm the current version of each instrument before relying on it.

<a id="tbl-8-4"></a>



Table 8.4: Laws and regulations with typical architectural implications

| Instrument | Nature and scope | Architectural implications | Evidence and see |
|:---|:---|:---|:---|
| GDPR (<span data-source="eu-regulation-2016-679">Regulation (EU) 2016/679</span>) | EU law; processing of personal data of people in the EU | Privacy by design, minimization, data-subject rights, transfers, breach notification | Record of processing, DPIA; <a href="ch13-security-architecture.md#sec_13_9">13.9</a>, <a href="ch09-data-architecture.md#sec_9_2_4">9.2.4</a> |
| <span data-source="eu-directive-2002-58">ePrivacy Directive</span> (2002/58/EC) | EU law, transposed nationally; electronic communications, cookies and device storage | Consent before non-essential tracking; confidentiality of communications | Consent records; <a href="ch13-security-architecture.md#sec_13_9">13.9</a> |
| NIS2 (<span data-source="eu-directive-2022-2555">Directive (EU) 2022/2555</span>) | EU law; essential and important entities in listed sectors | Cyber risk management, supply-chain security, incident reporting within tight deadlines | Risk assessments, incident reports; <a href="ch13-security-architecture.md#sec_13_7_1">13.7.1</a>, <a href="ch13-security-architecture.md#sec_13_8">13.8</a> |
| DORA (<span data-source="eu-regulation-2022-2554">Regulation (EU) 2022/2554</span>) | EU law, applicable from January 2025; financial entities and critical ICT providers | ICT risk management, resilience testing, incident reporting, third-party risk and exit strategies | Test results, register of ICT contracts; <a href="ch12-infrastructure-and-cloud-architecture.md#sec_12_4">12.4</a>, <a href="ch18-architecture-evolution-and-economics.md#sec_18_2_4">18.2.4</a> |
| EU AI Act (<span data-source="eu-regulation-2024-1689">Regulation (EU) 2024/1689</span>) | EU law, phased application, amended by Regulation (EU) 2026/1744, which moved the main high-risk obligations to December 2027 (Annex III areas) and August 2028 (regulated products); obligations scale with an AI system’s risk class | Risk management, data governance, logging, transparency and human oversight for high-risk systems | Technical documentation, logs; <a href="ch19-ai-and-machine-learning-architecture.md#sec_ch_19">Chapter 19</a> |
| <span data-source="eu-directive-2019-882">European Accessibility Act</span> (Directive (EU) 2019/882) | EU law, applicable from June 2025; listed products and services such as e-commerce and banking | Accessible user interfaces and documents, usually demonstrated against <span data-source="etsi-2026-en-301-549">EN 301 549</span> | Accessibility conformance reports; <a href="ch01-architecture-requirements.md#sec_1_2_11">1.2.11</a> |
| HIPAA | US federal law; covered entities and business associates handling protected health information | Administrative, physical and technical safeguards; business associate agreements | Risk analysis, audit logs; <a href="ch13-security-architecture.md#sec_13_7_2">13.7.2</a> |
| CCPA as amended by CPRA | California law; businesses meeting statutory thresholds | Consumer rights to know, delete, correct and opt out of sale or sharing | Request handling records; <a href="ch13-security-architecture.md#sec_13_9_3">13.9.3</a> |
| LGPD (Law 13,709/2018) | Brazilian law; processing of personal data in Brazil | Legal bases, data-subject rights, transfers, incident reporting | Processing records; <a href="ch13-security-architecture.md#sec_13_9">13.9</a> |



**Why it is needed.** Assuming that every regulation applies, or that none does, misdirects effort in both directions: unnecessary controls consume budget, while an unaddressed obligation becomes a finding, a fine or a blocked release. Applicability depends on role, sector, jurisdiction and data, and it changes when any of them changes. The evidence is an applicability assessment with a legal or compliance owner, an exclusion record with reasons, and obligations traced to requirements, controls and evidence (<a href="#fig-8-4">Figure 8.4</a>).

<a id="sec_8_4_2"></a>

### 8.4.2 Standards, Frameworks and Assurance Schemes

**Definition.** Standards, frameworks and assurance schemes are instruments without direct legal force that define controls, good practice or a way to demonstrate conformity; they become binding through contract, regulation or organizational policy.

**Purpose.** They inform control selection, supplier assessment and the evidence a customer or auditor will accept. They also inform the difference between a certification of a management system and an attestation that controls operated over a period — a distinction customers frequently blur and contracts sometimes require precisely.

**What it includes.** The instruments in <a href="#tbl-8-5">Table 8.5</a>, each with its nature, architectural implications and evidence. <a href="ch19-ai-and-machine-learning-architecture.md#sec_ch_19">Chapter 19</a> (<a href="ch19-ai-and-machine-learning-architecture.md#sec_19_5_6">19.5.6</a>) applies the AI governance frameworks in this matrix to model lifecycle, human oversight and evidence.

<a id="tbl-8-5"></a>



Table 8.5: Standards, frameworks and assurance schemes

| Instrument | Nature and scope | Architectural implications | Evidence and see |
|:---|:---|:---|:---|
| <span data-source="pci-dss-4-0-1">PCI DSS</span> v4.0.1 | Contractual industry standard; entities storing, processing or transmitting card data | Minimize scope through segmentation and tokenization; strong access control and logging | Report on Compliance or SAQ, AoC; <a href="ch13-security-architecture.md#sec_13_8">13.8</a> |
| <span data-source="iso-iec-27001">ISO/IEC 27001:2022</span> and 27002:2022 | Certifiable information security management system; control guidance | Risk-based control selection and Statement of Applicability | Certificate scope, SoA; <a href="ch04-architecture-governance.md#sec_4_9">4.9</a>, <a href="ch13-security-architecture.md#sec_13_8">13.8</a> |
| ISO/IEC 27017:2026 and 27018:2025 | Cloud security controls; protection of personal data in public-cloud processing | Shared-responsibility mapping; processor controls for personal data | Certification or attestation scope; <a href="ch13-security-architecture.md#sec_13_8">13.8</a> |
| <span data-source="iso-22301">ISO 22301:2019</span> | Certifiable business continuity management system | Business impact analysis, recovery objectives and exercises | BIA, exercise reports; <a href="ch12-infrastructure-and-cloud-architecture.md#sec_12_4">12.4</a> |
| <span data-source="iso-iec-42001">ISO/IEC 42001:2023</span> | Certifiable AI management system | Governance, risk and lifecycle controls for AI systems | AI policy, impact assessments; <a href="ch19-ai-and-machine-learning-architecture.md#sec_ch_19">Chapter 19</a> |
| <span data-source="iso-iec-42005">ISO/IEC 42005:2025</span> | Guidance for AI system impact assessment | Who is affected by an AI system and how, assessed before deployment and on change | Impact assessment records; <a href="ch19-ai-and-machine-learning-architecture.md#sec_19_5_6">19.5.6</a> |
| <span data-source="etsi-en-304-223">ETSI EN 304 223</span> V2.1.1 (2025) | European standard; baseline cyber security requirements for AI models and systems | Security requirements across design, development, deployment, maintenance and end of life | Requirement-to-control mapping; <a href="ch19-ai-and-machine-learning-architecture.md#sec_19_5_1">19.5.1</a> |
| <span data-source="nist-csf-2">NIST CSF 2.0</span> (2024) and SP 800 series | Voluntary framework (Govern, Identify, Protect, Detect, Respond, Recover); <span data-source="nist-sp-800-53r5">SP 800-53</span> controls, SP 800-207 Zero Trust, SP 800-218 secure development and its <span data-source="nist-2024-secure-software-development">SP 800-218A</span> profile for generative AI | Common vocabulary for security outcomes; detailed control and engineering guidance | Profiles and gap analyses; <a href="ch13-security-architecture.md#sec_13_1_2">13.1.2</a>, <a href="ch13-security-architecture.md#sec_13_4_1">13.4.1</a>, <a href="ch13-security-architecture.md#sec_13_5_1">13.5.1</a> |
| SOC 1 and SOC 2 (AICPA) | Independent attestation reports; financial-reporting controls and Trust Services Criteria | Type II reports evidence controls operating over a period | Reports with bridge letters; <a href="ch13-security-architecture.md#sec_13_8">13.8</a> |
| CSA Cloud Controls Matrix | Cloud control framework with the CAIQ questionnaire | Cloud control mapping for providers and customers | CAIQ responses; <a href="ch13-security-architecture.md#sec_13_8">13.8</a> |
| <span data-source="cis-benchmarks">CIS Benchmarks</span> | Consensus hardening configurations | Baseline configurations enforced as code | Compliance scans; <a href="ch12-infrastructure-and-cloud-architecture.md#sec_12_5">12.5</a>, <a href="ch15-deployment-and-operations.md#sec_15_3">15.3</a> |
| OWASP <span data-source="owasp-2025-application-security-verification">ASVS</span> 5.0.0 (2025) | Application security verification standard | Selected level becomes verifiable requirements and tests | Requirement-to-test mapping; <a href="ch13-security-architecture.md#sec_13_5_2">13.5.2</a> |
| <span data-source="w3c-2023-web-content-accessibility">WCAG 2.2</span> and <span data-source="etsi-2026-en-301-549">EN 301 549</span> | W3C accessibility guidelines; European harmonized accessibility standard | Accessible interaction design, verified by automated and manual testing | Conformance reports; <a href="ch01-architecture-requirements.md#sec_1_2_11">1.2.11</a> |



**Why it is needed.** A certificate is not a control, and an attestation period is not a guarantee for today: treating them as equivalent leads to accepting assurance that does not cover the service or the period in question. Conversely, refusing to map to any framework makes every customer questionnaire a fresh project. The evidence is a control-to-instrument mapping whose scope, edition and period match the claim being made.

**Example.** A payment platform combines PCI DSS scope reduction through tokenization, an ISO/IEC 27001 certificate whose scope names the service, and SOC 2 Type II reports for the period a customer asks about. The architecture review checks that the certificate scope and the deployed service are the same.

<a id="sec_8_4_3"></a>

### 8.4.3 From Obligations to Controls and Evidence

**Definition.** Obligation mapping traces each applicable requirement, whether from law, standard or contract, to the architecture controls that meet it and the evidence that shows they operate.

**Purpose.** Several instruments often ask for the same control in different words. A single mapping lets one control and one piece of evidence satisfy many obligations, and shows at once which obligations are not yet met.

**What it includes.** A list of the obligations that apply to the solution, each with its source and clause. The controls that address each obligation, described in the solution’s own terms and owned by a named role. The evidence each control produces, such as a pipeline record, a test result, a configuration export or a report. A note of where an obligation is only partly met, with the gap and its plan. The mapping is kept with the architecture description and updated when a control or an obligation changes.

**Why it is needed.** Without a mapping, each audit starts from nothing and asks teams for evidence they already produced for another audit. Gaps stay hidden until an assessor finds them. The evidence is a mapping in which every applicable clause points to a control and to evidence that can be retrieved within the audit period.

**Example.** One control, card data replaced by a token at the payment page, meets a <span data-source="pci-dss-4-0-1">PCI DSS</span> scope requirement, a <span data-source="eu-regulation-2016-679">GDPR</span> data minimization duty and a contract clause with the acquirer. The mapping points all three to the same tokenization test and the same quarterly scope review.

<a id="sec_8_4_4"></a>

### 8.4.4 Tracking Regulatory Change

**Definition.** Regulatory change tracking is the regular review of new and amended laws, standards and guidance, and of their dates, so that architecture work starts before an obligation applies.

**Purpose.** Obligations often apply years after a law is adopted, and dates move. Tracking turns a future obligation into a roadmap item with enough lead time to design, build and evidence the controls it needs.

**What it includes.** A short register of instruments that may affect the solution, each with its status, its key dates and the version assessed. An owner, usually in legal or compliance, who reviews the register on a fixed cycle and after major announcements. An architecture assessment for each instrument that applies: the controls it needs, the gap and the work required. Links from each assessment to the roadmap (<a href="ch18-architecture-evolution-and-economics.md#sec_18_3_2">18.3.2</a>) and the obligation mapping (<a href="#sec_8_4_3">8.4.3</a>). The register records the date of each assessment, because an assessment against an earlier text may no longer hold.

**Why it is needed.** Obligations found late are met with rushed workarounds that become permanent. Assessments without dates are trusted after the text has changed. The evidence is a register with current versions and dates, and roadmap items that trace to it.

**Example.** The register shows the Cyber Resilience Act’s reporting duties from September 2026 and its main obligations from December 2027, and records that the <span data-source="eu-regulation-2024-1689">AI Act</span>’s high-risk dates were moved in 2026 (<a href="ch19-ai-and-machine-learning-architecture.md#sec_19_5_6">19.5.6</a>). Each entry names the assessment date and the roadmap wave that holds the resulting work.

> [!WARNING]
>
> ### Common Pitfall
>
> Citing a regulation by name in a design document without confirming applicability or the current edition. A paragraph on the EU AI Act appears in a solution that has no AI system, the real obligation in a sector regulation is missed, and readers learn to skip the compliance section. Record applicability, edition and owner, and date the assessment so it can be re-checked.

> [!IMPORTANT]
>
> ### Decision & Trade-off
>
> How should regulatory obligations be tracked?
>
> | Option | Choose when | Consequences |
> |:---|:---|:---|
> | Obligations in the requirements register | Small set of applicable instruments, one owner | Obligations are delivered like requirements; weak visibility of evidence and audit history |
> | A control and evidence matrix per solution | Several instruments, regulated scope or customer assurance | Traceable from obligation to control to evidence; needs maintenance and a named owner |
> | Enterprise compliance platform with solution mappings | Many solutions, shared controls and an audit function | Reuse and consistent reporting; integration cost and a risk that solution specifics are flattened |

<a id="sec_8_5"></a>

## 8.5 Worked Example: Combining Frameworks in Practice

*In practice:* This example shows an enterprise modernization program that uses the TOGAF ADM for direction, then documents each solution with arc42, C4 views and ADRs.

For a typical solution, a proportionate combination is: PRD and quality scenarios for intent; an arc42-structured HLD with C4 views for description; ADRs for decisions; ICDs and API/event specifications for interfaces; tests and fitness functions for evidence; runbooks for operations. Enterprise programs add TOGAF-based capability and transition planning, and <span data-source="archimate-3-2">ArchiMate</span> where enterprise modeling governance warrants it.

Designate one authoritative source per concern so that overlapping artifacts do not drift (<a href="#tbl-8-6">Table 8.6</a>).

<a id="tbl-8-6"></a>



Table 8.6: Concern-to-source map for a combined framework set

| Concern | Authoritative source | Frameworks and templates that feed it |
|:---|:---|:---|
| Enterprise capability and transition | Capability and transition roadmap | TOGAF ADM, ArchiMate |
| Solution intent and scope | PRD and quality scenarios | Product practice, QAW |
| System structure and behavior | arc42 description with C4 views | <span data-source="iso-iec-ieee-42010">ISO/IEC/IEEE 42010</span> viewpoints, C4 |
| Significant decisions | ADR log | ADR practice, ATAM outputs |
| Interfaces | ICD with machine-readable specification | arc42 cross-cutting concepts, API standards |
| Evidence of quality | Test reports, fitness functions, SLOs | ATAM risks, well-architected reviews |
| Applicable obligations | Control and evidence matrix | Regulatory applicability assessment, ISO and NIST mappings |



**Worked example.** An enterprise modernization program uses ADM activities to frame business drivers, target capabilities, transition architectures and governance checkpoints. Each solution team documents its system with arc42 and C4, records decisions as ADRs linked to enterprise constraints, and retains authority within approved guardrails. ISO/IEC/IEEE 42010 informs how stakeholder concerns map to views. The frameworks are adapted to the organization rather than followed as a document-production checklist.

> [!NOTE]
>
> ### Architecture Review Checklist — Frameworks, methods and standards
>
> □ Is each framework used for a concern no other artifact covers?
>
> □ Is there one authoritative source per concern?
>
> □ Are framework activities tailored to the scale and risk of the work?
>
> □ Has a relevant industry reference model been considered for vocabulary and interfaces, with its release recorded?
>
> □ Is each method chosen for its purpose — elicitation, design, decision, evaluation, economics, assurance or description?
>
> □ Have legal and compliance owners confirmed which regulatory instruments apply, and are their obligations traced to requirements and evidence?

<a id="sec_8_6"></a>

## 8.6 Chapter Review

<a id="sec_8_6_1"></a>

### 8.6.1 Key Takeaways

- Frameworks, methods, notations and standards are tools for specific concerns, not a production checklist; choose each one for a concern that no other artifact covers.
- Enterprise frameworks such as the TOGAF ADM set direction and guardrails, while description frameworks such as <span data-source="iso-iec-ieee-42010">ISO/IEC/IEEE 42010</span>, arc42 and C4 make one system understandable.
- Name the purpose of a method first (elicitation, design, decision, evaluation, economics or assurance) so that an evaluation method is not used to design and a template is not used to decide.
- Keep one authoritative source per concern so that overlapping artifacts do not drift.
- Regulations are applicability questions confirmed by legal, privacy and compliance owners; the architect turns the obligations that apply into requirements, decisions, controls and evidence.

<a id="sec_8_6_2"></a>

### 8.6.2 Review Questions

1.  How much framework should a program adopt, and what does an enterprise framework add on top of a lightweight solution set (<a href="#sec_8_1">Section 8.1</a>)?
2.  How do the TOGAF ADM, <span data-source="iso-iec-ieee-42010">ISO/IEC/IEEE 42010</span>, arc42 and C4 hand work to each other (<a href="#sec_8_2">Section 8.2</a>)?
3.  Why should a method be chosen by its purpose, and which methods fit design, evaluation and economic comparison (<a href="#sec_8_3">Section 8.3</a>)?
4.  Who decides whether a regulation applies to a solution, and what does the architect do with the obligations that apply (<a href="#sec_8_4">Section 8.4</a>)?
5.  In the modernization example, how do the enterprise program and the solution teams divide the work, and what does the concern-to-source map prevent (<a href="#sec_8_5">Section 8.5</a>)?

<a id="sec_8_7"></a>

## 8.7 Further Reading

<!-- library:further-reading ch08 -->

- The Open Group. *The TOGAF Standard, 10th Edition*. 2022. With *ArchiMate 3.2 Specification*.
- ISO/IEC/IEEE 42010:2022. *Software, Systems and Enterprise — Architecture Description*. Architecture description.
- Kazman, R., Klein, M. and Clements, P. *ATAM: Method for Architecture Evaluation*. Technical Report CMU/SEI-2000-TR-004, Software Engineering Institute, Carnegie Mellon University, 2000. Scenario-based architecture evaluation.
- Brandolini, A. *Introducing EventStorming*. Leanpub. With Evans (2003), *Domain-Driven Design*.
- Zachman, J. A. *The Zachman Framework for Enterprise Architecture*. Zachman International. With Scaled Agile, Inc., *SAFe* (scaledagileframework.com).
- Barbacci, M. et al. *Quality Attribute Workshops (QAWs), Third Edition*. Technical Report CMU/SEI-2003-TR-016, Software Engineering Institute, Carnegie Mellon University, 2003. With Cervantes and Kazman (2016), *Designing Software Architectures*: ADD 3.0.

<!-- /library -->

---

← [7. Solutions Architecture Artifacts](ch07-solutions-architecture-artifacts.md) · [Contents](../../README.md) · [9. Data Architecture](ch09-data-architecture.md) →
