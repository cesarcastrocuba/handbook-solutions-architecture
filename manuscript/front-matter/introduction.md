← [Document Control](document-control.md) · [Contents](../../README.md) · [The Solutions Architect Role](solutions-architect-role.md) →

<a id="sec_introduction"></a>

# Introduction

<a id="B_sec_purpose_manuscript_fron_1248837e54"></a>

## Purpose

This handbook is a practitioner reference for designing, evaluating, documenting and governing solution architectures. It explains what each architectural concept means, why it matters, which options and trade-offs exist, and which evidence demonstrates that a design is sound. It is written to be consulted during design work, decision-making and architecture reviews rather than read once from cover to cover.

<a id="B_sec_objectives_manuscript_f_303ac823e6"></a>

## Objectives

The handbook aims to help a Solutions Architect:

<div class="rc2-list-group">

1.  Turn business needs into architecturally significant, measurable requirements.
2.  Compare design alternatives with explicit criteria and record decisions with their rationale.
3.  Apply sound practice across data, integration, application, infrastructure, security, reliability and operations.
4.  Produce right-sized artifacts — views, decision records, contracts, test evidence — whose content is consistent.
5.  Review a design and decide, on evidence, whether it is ready to build, release or operate.
6.  Plan the evolution of a solution, including its migration path and lifecycle cost.

</div>

<a id="B_sec_scope_manuscript_front__4f6f16a613"></a>

## Scope

**In scope.** The responsibilities of a Solutions Architect across the lifecycle of a solution: requirements and constraints, principles, decisions, governance, the main technical domains, documentation, validation, evolution and economics, and the frameworks that support this work. Technology-specific guidance appears only as labeled examples.

**Out of scope.** Product-specific configuration, programming-language guidance, detailed enterprise portfolio management, and legal or regulatory interpretation. Regulatory topics are treated as architectural obligations to be confirmed by the accountable compliance owner.

<a id="B_sec_enterprise_solutions_an_2d42717426"></a>

## Enterprise, Solutions and Software Architecture

Three architecture disciplines overlap but differ in scope, time horizon and audience. This handbook covers solution architecture and the interfaces with the other two.

<a id="tbl-0-3"></a>



Table 0.3: Architecture Discipline Comparison

|  | Enterprise architecture | Solutions architecture | Software architecture |
|:---|:---|:---|:---|
| Scope | The whole organization | One solution or program, often spanning several systems and teams | The internal structure of one system |
| Time horizon | Years | Months to a few years | Releases and iterations |
| Typical concerns | Capability maps, application portfolio, target state, transition roadmaps, investment governance | Cross-domain integration, quality attributes, trade-offs, decisions, risk and delivery feasibility | Module structure, design patterns, code quality, testability, refactoring |
| Typical artifacts | Capability models, roadmaps, standards, principles | Requirements, HLD, ADRs, ICDs, review records | Component designs, LLD, code-level conventions |
| Coverage here | Interfaces only: principles, standards, capability context, TOGAF and <span data-source="archimate-3-2">ArchiMate</span> (<a href="../chapters/ch08-architecture-frameworks-methods-and-standards.md#sec_ch_8">Chapter 8</a>; context in Chapters <a href="../chapters/ch02-architecture-principles.md#sec_ch_2">2</a> and <a href="../chapters/ch04-architecture-governance.md#sec_ch_4">4</a>) | Full coverage | Interfaces only: decomposition, internal structure and engineering practice where they affect architecture (Chapters <a href="../chapters/ch07-solutions-architecture-artifacts.md#sec_ch_7">7</a>, <a href="../chapters/ch11-application-architecture.md#sec_ch_11">11</a> and <a href="../chapters/ch15-deployment-and-operations.md#sec_ch_15">15</a>) |



This handbook is one of three companion handbooks that share the reference checkout scenario. The *Enterprise Architecture Handbook* covers the organization-wide view: strategy, capabilities, portfolios, roadmaps and enterprise governance; its [Section 1.4](https://github.com/cesarcastrocuba/handbook-enterprise-architecture/blob/read/manuscript/chapters/ch01-enterprise-architecture-foundations.md#sec-ea-sa-swa) compares the three disciplines from the enterprise side. The *Software Architecture Handbook* covers the internal structure of one system, from design to code; its [Section 1.1](https://github.com/cesarcastrocuba/handbook-software-architecture/blob/read/manuscript/chapters/ch01-software-architecture-foundations.md#sec-structures-and-views) starts from the structures and views of a single system. Each chapter here gives the solution architect’s view of a topic first and then points to the section of the companion handbook that treats the enterprise or the code-level view in depth.

<a id="B_sec_audience_and_prerequisi_3d2fd5ef43"></a>

## Audience and Prerequisites

Three groups of readers use the handbook, and each needs a different route through it. Architects — solutions architects first, as the handbook’s primary readers, and also enterprise, software, domain, cloud, platform, integration, data and security — use it to make and defend design decisions in their area and at its boundaries. The practitioners who build and run the solution — tech leads, principal, staff and senior engineers, and developers — use it for the contracts, quality attributes and evidence their work has to satisfy. Managers — Software Development Managers, Engineering Managers, Directors and Head of Engineering or VP of Engineering — use it as a reference for judging whether a design is sound and whether the evidence supports the claims made for it.

<a id="tbl-0-4"></a>



Table 0.4: The handbook as a reference for each role and reader

| Profile | What they use the handbook for | Start with |
|:---|:---|:---|
| Solutions architect | The whole lifecycle of a solution: turning needs into requirements, principles and decisions, governing the design across the technical domains, and proving it with evidence | The Solutions Architect Role; Chapters <a href="../chapters/ch01-architecture-requirements.md#sec_ch_1">1</a>–<a href="../chapters/ch06-architecture-evaluation.md#sec_ch_6">6</a>, then <a href="../chapters/ch16-testing-and-quality-verification.md#sec_ch_16">16</a>; <a href="../appendices/appendix-d-architecture-assurance-checklist.md#sec_app_d">Appendix D</a> |
| Enterprise architect | The principles, standards and governance a solution must respect, and the decisions that feed the portfolio | <a href="../chapters/ch02-architecture-principles.md#sec_ch_2">2</a>, <a href="../chapters/ch04-architecture-governance.md#sec_ch_4">4</a>, <a href="../chapters/ch08-architecture-frameworks-methods-and-standards.md#sec_ch_8">8</a> |
| Software architect | Component boundaries, internal structure and the engineering practice that keeps them intact | <a href="../chapters/ch07-solutions-architecture-artifacts.md#sec_ch_7">7</a>, <a href="../chapters/ch11-application-architecture.md#sec_ch_11">11</a>, <a href="../chapters/ch16-testing-and-quality-verification.md#sec_ch_16">16</a> |
| Data architect | Data ownership, flows, retention and quality across the solution | <a href="../chapters/ch09-data-architecture.md#sec_ch_9">9</a> |
| Integration architect | Interfaces, contracts and messaging between systems and teams | <a href="../chapters/ch10-integration-architecture.md#sec_ch_10">10</a> |
| Cloud or platform architect | Hosting, landing zones and the shared platform the solution runs on | <a href="../chapters/ch12-infrastructure-and-cloud-architecture.md#sec_ch_12">12</a>, <a href="../chapters/ch17-platform-architecture.md#sec_ch_17">17</a> |
| Security architect | Threats, identity, controls and the evidence that proves them | <a href="../chapters/ch13-security-architecture.md#sec_ch_13">13</a> |
| Tech lead | Turning a design into delivery: contracts, pipelines, environments and readiness | <a href="../chapters/ch10-integration-architecture.md#sec_ch_10">10</a>, <a href="../chapters/ch15-deployment-and-operations.md#sec_ch_15">15</a> |
| Principal or staff engineer | Reviewing and steering designs across teams, and settling trade-offs with evidence | <a href="../chapters/ch03-architecture-decisions.md#sec_ch_3">3</a>, <a href="../chapters/ch04-architecture-governance.md#sec_ch_4">4</a>, <a href="../chapters/ch06-architecture-evaluation.md#sec_ch_6">6</a> |
| Senior engineer moving into architecture | The full method in order, then the domain chapter they work in | <a href="../chapters/ch01-architecture-requirements.md#sec_ch_1">1</a>–<a href="../chapters/ch04-architecture-governance.md#sec_ch_4">4</a>, then the relevant domain chapter |
| Developer | The requirements, contracts and tests that touch their code | <a href="../chapters/ch01-architecture-requirements.md#sec_1_3">1.3</a>, <a href="../chapters/ch10-integration-architecture.md#sec_10_2">10.2</a>, <a href="../chapters/ch16-testing-and-quality-verification.md#sec_16_1">16.1</a> |
| Software Development Manager, Engineering Manager, Director, Head of Engineering or VP of Engineering | Judging whether a design and its evidence are sound, and asking the right review questions | <a href="../chapters/ch04-architecture-governance.md#sec_ch_4">4</a>, <a href="../chapters/ch06-architecture-evaluation.md#sec_ch_6">6</a>, <a href="../chapters/ch14-observability-reliability-and-sre.md#sec_ch_14">14</a>; <a href="../appendices/appendix-d-architecture-assurance-checklist.md#sec_app_d">Appendix D</a> |



The routes overlap rather than exclude: an enterprise architect reviewing a cross-organization integration reads <a href="../chapters/ch10-integration-architecture.md#sec_ch_10">Chapter 10</a> as well, and a developer who owns an interface reads the contract guidance before the code.

Hands-on readers are assumed to have practical software delivery experience and familiarity with networked applications, databases and cloud services. Managers without that background can start from the review checklists and <a href="../appendices/appendix-d-architecture-assurance-checklist.md#sec_app_d">Appendix D</a>, which state the questions a review asks rather than assuming the technology. Specialized concepts are explained where they first appear and listed in the glossary (<a href="../appendices/appendix-k-glossary-of-terms-and-acronyms.md#sec_app_k">Appendix K</a>).

<a id="B_sec_structure_of_the_handbo_09372fb5d4"></a>

## Structure of the Handbook

- **The Solutions Architect Role:** responsibilities, boundaries with other roles, engagement lifecycle and stakeholder communication.
- **How architecture is practised (Chapters <a href="../chapters/ch01-architecture-requirements.md#sec_ch_1">1</a>–<a href="../chapters/ch08-architecture-frameworks-methods-and-standards.md#sec_ch_8">8</a>):** requirements, principles, decisions and governance; architecture documentation and communication; architecture evaluation, including ATAM; the solutions architecture artifacts that carry the design; and the frameworks, methods and standards that frame the practice.
- **Technical domains (Chapters <a href="../chapters/ch09-data-architecture.md#sec_ch_9">9</a>–<a href="../chapters/ch13-security-architecture.md#sec_ch_13">13</a>):** data, integration, application, infrastructure and cloud, and security.
- **Operation and verification (Chapters <a href="../chapters/ch14-observability-reliability-and-sre.md#sec_ch_14">14</a>–<a href="../chapters/ch16-testing-and-quality-verification.md#sec_ch_16">16</a>):** observability and reliability, deployment and operations, and testing and quality verification.
- **Platform, evolution and AI (Chapters <a href="../chapters/ch17-platform-architecture.md#sec_ch_17">17</a>–<a href="../chapters/ch19-ai-and-machine-learning-architecture.md#sec_ch_19">19</a>):** the internal platform that consolidates those capabilities for many teams, evolution and economics, and AI and machine learning.
- **Conclusions** summarize the cross-cutting principles, show how the chapters fit together, map them to the stages of an engagement, suggest where to start and name the recurring failure modes. **Appendices** provide worked cases, artifact schemas, the enterprise, product and engineering artifacts that surround a solution, an assurance checklist, a consistency matrix, a security requirements baseline, a security reference (protocols, OWASP and <span data-source="owasp-2025-application-security-verification">ASVS</span>, testing techniques, vulnerability scoring and tools), a pattern catalog, catalogs of the anti-patterns and decisions discussed in the chapters, and the glossary. **References** list the sources cited and recommended for further reading.

Each concept is explained in one primary location and referenced elsewhere. Each chapter ends with an architecture review checklist, a chapter review and suggested further reading. The chapter review lists the key takeaways and asks three to five review questions; each question names the section that answers it, so a reader can check their understanding and return to the right place.

<a id="B_sec_how_to_use_this_handboo_f1e279ff61"></a>

## How to Use This Handbook

Rows are ordered by the handbook’s reading sequence: by the earliest chapter or section each route points to, not by urgency. A reader working front to back meets each route near the chapter where its reasoning is explained.

<a id="tbl-0-5"></a>



Table 0.5: Task-Based Reading Routes

| If you need to… | Start with |
|:---|:---|
| Clarify responsibilities with other roles | The Solutions Architect Role |
| Prepare a proposal or respond to a bid | The Solutions Architect Role; <a href="../chapters/ch18-architecture-evolution-and-economics.md#sec_18_2_6">18.2.6</a> |
| Plan high availability or disaster recovery | <a href="../chapters/ch01-architecture-requirements.md#sec_1_2_10">1.2.10</a>; <a href="../chapters/ch12-infrastructure-and-cloud-architecture.md#sec_12_4">12.4</a> |
| Design privacy and auditability into a solution | <a href="../chapters/ch01-architecture-requirements.md#sec_1_2_12">1.2.12</a>–<a href="../chapters/ch01-architecture-requirements.md#sec_1_2_13">1.2.13</a>; <a href="../chapters/ch02-architecture-principles.md#sec_2_8">2.8</a> and <a href="../chapters/ch02-architecture-principles.md#sec_2_14">2.14</a>; <a href="../chapters/ch13-security-architecture.md#sec_13_9">13.9</a> |
| Turn a stakeholder request into testable requirements | <a href="../chapters/ch01-architecture-requirements.md#sec_1_3">1.3</a> Quality Attribute Scenarios; <a href="../appendices/appendix-b-reusable-artifact-schemas.md#sec_b_1">Appendix B.1</a> |
| Choose, revise or reconcile architecture principles | <a href="../chapters/ch02-architecture-principles.md#sec_ch_2">Chapter 2</a>; <a href="../chapters/ch02-architecture-principles.md#sec_2_15">2.15</a> |
| Choose between design options and record the choice | <a href="../chapters/ch03-architecture-decisions.md#sec_ch_3">Chapter 3</a>; <a href="../appendices/appendix-b-reusable-artifact-schemas.md#sec_b_5">Appendix B.5</a> |
| Decide how much review a change needs | <a href="../chapters/ch04-architecture-governance.md#sec_ch_4">Chapter 4</a> |
| Prepare audit evidence | <a href="../chapters/ch04-architecture-governance.md#sec_4_9">4.9</a>; <a href="../chapters/ch13-security-architecture.md#sec_13_7_2">13.7.2</a> |
| Align teams with the architecture | <a href="../chapters/ch04-architecture-governance.md#sec_4_10">4.10</a> |
| Structure, publish and maintain an architecture description | <a href="../chapters/ch05-architecture-documentation.md#sec_5_3">5.3</a> |
| Run an architecture evaluation or an ATAM | <a href="../chapters/ch06-architecture-evaluation.md#sec_6_1_3">6.1.3</a>; <a href="../chapters/ch06-architecture-evaluation.md#sec_6_2_1">6.2.1</a> |
| Assess an existing system before a major change | <a href="../chapters/ch06-architecture-evaluation.md#sec_6_3_3">6.3.3</a> |
| Decide which documents to produce | <a href="../chapters/ch07-solutions-architecture-artifacts.md#sec_7_1_2">7.1.2</a> Artifact Catalog |
| Select a framework, method or notation | <a href="../chapters/ch08-architecture-frameworks-methods-and-standards.md#sec_ch_8">Chapter 8</a>; <a href="../chapters/ch08-architecture-frameworks-methods-and-standards.md#sec_8_1">8.1</a> |
| Choose a consistency model or isolation level | <a href="../chapters/ch09-data-architecture.md#sec_9_4">9.4</a> |
| Design an integration between teams or organizations | <a href="../chapters/ch10-integration-architecture.md#sec_ch_10">Chapter 10</a>; <a href="../appendices/appendix-a-worked-architecture-cases.md#sec_a_4">Appendix A.4</a> |
| Push real-time updates to clients | <a href="../chapters/ch10-integration-architecture.md#sec_10_1_9">10.1.9</a> |
| Design or review an API | <a href="../chapters/ch10-integration-architecture.md#sec_10_2_5">10.2.5</a>–<a href="../chapters/ch10-integration-architecture.md#sec_10_2_8">10.2.8</a> |
| Choose an integration platform or connect a legacy system | <a href="../chapters/ch10-integration-architecture.md#sec_10_6">10.6</a>; <a href="../chapters/ch18-architecture-evolution-and-economics.md#sec_18_1_2">18.1.2</a> |
| Choose a caching pattern or event sourcing | <a href="../chapters/ch11-application-architecture.md#sec_11_3_3">11.3.3</a>–<a href="../chapters/ch11-application-architecture.md#sec_11_3_5">11.3.5</a> |
| Choose a branching strategy or repository structure | <a href="../chapters/ch11-application-architecture.md#sec_11_5_3">11.5.3</a>; <a href="../chapters/ch15-deployment-and-operations.md#sec_15_1_3">15.1.3</a> |
| Design web or mobile clients | <a href="../chapters/ch11-application-architecture.md#sec_11_6">11.6</a> |
| Support several languages and regions | <a href="../chapters/ch11-application-architecture.md#sec_11_6_6">11.6.6</a> |
| Design a multi-tenant application | <a href="../chapters/ch11-application-architecture.md#sec_11_7">11.7</a>; <a href="../chapters/ch13-security-architecture.md#sec_13_4_3">13.4.3</a> |
| Choose a container or runtime platform | <a href="../chapters/ch12-infrastructure-and-cloud-architecture.md#sec_12_1_2">12.1.2</a>; <a href="../chapters/ch12-infrastructure-and-cloud-architecture.md#sec_12_3">12.3</a> |
| Select block, file, object or archive storage | <a href="../chapters/ch12-infrastructure-and-cloud-architecture.md#sec_12_1_5">12.1.5</a> |
| Choose between a load balancer, reverse proxy and API gateway | <a href="../chapters/ch12-infrastructure-and-cloud-architecture.md#sec_12_2_3">12.2.3</a> |
| Design edge or IoT solutions | <a href="../chapters/ch12-infrastructure-and-cloud-architecture.md#sec_12_6">12.6</a> |
| Run a cloud well-architected review | <a href="../chapters/ch12-infrastructure-and-cloud-architecture.md#sec_12_7">12.7</a> |
| Define a security test strategy | <a href="../chapters/ch13-security-architecture.md#sec_13_5">13.5</a>; <a href="../appendices/appendix-g-security-reference.md#sec_app_g">Appendix G</a> |
| Set application security requirements | <a href="../chapters/ch13-security-architecture.md#sec_13_5_2">13.5.2</a> (OWASP <span data-source="owasp-2025-application-security-verification">ASVS</span>) |
| Assess a supplier or answer a customer security questionnaire | <a href="../chapters/ch13-security-architecture.md#sec_13_8">13.8</a>; <a href="../appendices/appendix-f-security-requirements-baseline.md#sec_app_f">Appendix F</a> |
| Set reliability, observability and SLO objectives | <a href="../chapters/ch14-observability-reliability-and-sre.md#sec_14_2_1">14.2.1</a> |
| Set latency budgets or find a performance constraint | <a href="../chapters/ch14-observability-reliability-and-sre.md#sec_14_4_3">14.4.3</a>; <a href="../chapters/ch16-testing-and-quality-verification.md#sec_16_3_1">16.3.1</a> |
| Set up environments and promotion | <a href="../chapters/ch15-deployment-and-operations.md#sec_15_1_4">15.1.4</a> |
| Decide how production changes are approved | <a href="../chapters/ch15-deployment-and-operations.md#sec_15_4">15.4</a> |
| Define a test strategy | <a href="../chapters/ch16-testing-and-quality-verification.md#sec_16_1">16.1</a> |
| Deal with flaky tests or unreliable pipelines | <a href="../chapters/ch16-testing-and-quality-verification.md#sec_16_2_3">16.2.3</a> |
| Plan performance and failure testing | <a href="../chapters/ch16-testing-and-quality-verification.md#sec_16_3_1">16.3.1</a> |
| Decide whether an internal platform is justified and how to run it as a product | <a href="../chapters/ch17-platform-architecture.md#sec_17_1">17.1</a>; <a href="../chapters/ch17-platform-architecture.md#sec_17_2">17.2</a> |
| Define a platform capability and its contract | <a href="../chapters/ch17-platform-architecture.md#sec_17_5">17.5</a>; <a href="../appendices/appendix-b-reusable-artifact-schemas.md#sec_b_12">Appendix B.12</a> |
| Plan a legacy migration | <a href="../chapters/ch18-architecture-evolution-and-economics.md#sec_18_1">18.1</a>; <a href="../chapters/ch18-architecture-evolution-and-economics.md#sec_18_4">18.4</a> |
| Assess a portfolio before a cloud migration | <a href="../chapters/ch18-architecture-evolution-and-economics.md#sec_18_1_4">18.1.4</a> |
| Evaluate vendors or run a proof of concept | <a href="../chapters/ch18-architecture-evolution-and-economics.md#sec_18_2_6">18.2.6</a>; <a href="../appendices/appendix-b-reusable-artifact-schemas.md#sec_b_8">Appendix B.8</a> |
| Design an AI agent or tool integration | <a href="../chapters/ch19-ai-and-machine-learning-architecture.md#sec_19_8">19.8</a> |
| Review a design before approval | Chapter review checklists; <a href="../appendices/appendix-d-architecture-assurance-checklist.md#sec_app_d">Appendix D</a> |
| Look up anti-patterns or decisions across chapters | <a href="../appendices/appendix-i-anti-pattern-catalog.md#sec_app_i">Appendix I</a>; <a href="../appendices/appendix-j-decision-catalog.md#sec_app_j">Appendix J</a> |
| Find where a pattern is discussed | <a href="../appendices/appendix-h-pattern-catalog.md#sec_app_h">Appendix H</a> |
| Check common web vulnerabilities and defenses | <a href="../appendices/appendix-g-security-reference.md#sec_g_7">Appendix G.7</a> |



<a id="B_sec_conventions_manuscript__75c5338a5e"></a>

## Conventions

**Normative language.** *Must* marks a condition without which the stated claim or guarantee does not hold. *Should* marks a recommended default that may be overridden with a recorded reason. *May* marks an option.

**Numbers and products.** All numeric targets are illustrative and must be calibrated to each organization’s demand, constraints and capacity tests. Vendor products are named only as labeled examples.

**Terminology.** TDD means Technical Design Document unless Test-Driven Development is stated explicitly. Identifiers such as REQ-CHECKOUT-04 and ADR-021 illustrate traceable naming.

<a id="B_sec_reference_scenario_manu_7393a6c2e6"></a>

## Reference Scenario

Several chapters use the same online checkout to illustrate decisions. Its assumptions are fixed so that examples remain consistent:

- An Order service accepts orders; an Inventory service reserves stock; a Payments service calls an external payment provider; a Notification service informs customers.
- Peak load is 500 order submissions per second. Order acknowledgment must complete within 2 seconds at the 99th percentile, and an acknowledged order must be durable.
- The availability objective is 99.9% of valid checkout requests receiving a durable order identifier, measured over a rolling 28-day window. Availability and latency are separate objectives.
- No customer may be charged twice for one payment attempt, identified by a stable `payment_attempt_id`.
- Order states are ACCEPTED → PAYMENT_PENDING → CONFIRMED or REJECTED; payment attempt outcomes are AUTHORIZED, DECLINED or UNKNOWN.

The complete reference design is in <a href="../appendices/appendix-a-worked-architecture-cases.md#sec_a_1">Appendix A.1</a>.

---

← [Document Control](document-control.md) · [Contents](../../README.md) · [The Solutions Architect Role](solutions-architect-role.md) →
