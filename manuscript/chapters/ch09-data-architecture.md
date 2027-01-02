← [8. Architecture Frameworks, Methods and Standards](ch08-architecture-frameworks-methods-and-standards.md) · [Contents](../../README.md) · [10. Integration Architecture](ch10-integration-architecture.md) →

<a id="sec_ch_9"></a>

# 9. Data Architecture

Data architecture begins with semantic ownership: which domain is authoritative for a fact, how the fact is identified, and what other domains may infer from it. Sharing a database schema between teams appears efficient but creates hidden coupling in deployment, authorization and evolution. Domain-owned APIs, events and data products make the coupling explicit, at the cost of synchronization and consistency choices.

Consistency requirements are expressed per business invariant. Preventing two captures for one payment may require an idempotency record and a uniqueness constraint; a dashboard may tolerate minutes of delay. A distributed transaction should not be assumed merely because several services take part in a workflow.

The data trilogy develops the subject of this chapter in three books. The *Data Governance Handbook* covers policy, privacy and the data lifecycle from [Section 1.1](https://github.com/cesarcastrocuba/handbook-data-governance/blob/read/manuscript/chapters/ch01-data-governance-foundations.md#sec-what-data-governance-is-for). The *Data Architecture Handbook* covers stores, platforms and resilience from [Section 1.1](https://github.com/cesarcastrocuba/handbook-data-architecture/blob/read/manuscript/chapters/ch01-data-architecture-foundations.md#sec-what-data-architecture-decides). The *Data Engineering Handbook* covers pipelines, data products and their operation from [Section 1.1](https://github.com/cesarcastrocuba/handbook-data-engineering/blob/read/manuscript/chapters/ch01-data-engineering-foundations.md#sec-de-lifecycle).

> [!NOTE]
>
> ### When to Use This Chapter
>
> - Defining data ownership, contracts and consistency for a solution or domain.
> - Choosing storage, replication, partitioning or an isolation level.
> - Designing retention, deletion, lineage, audit history or data quality controls.
> - Reviewing data risk with security, privacy (<a href="ch13-security-architecture.md#sec_13_9">13.9</a>) and operations before build or migration.

> [!TIP]
>
> ### Key Takeaway
>
> Data architecture is the architecture of authority: who owns each fact, what consistency it needs, and how every copy is governed across its lifecycle. A schema without an owner is a future inconsistency.

<a id="sec_9_1"></a>

## 9.1 Data Principles

**Definition.** Data principles are the small set of enforceable rules that decide who may create a fact, who may read it, how long it is kept and what evidence proves the rule is followed.

**Purpose.** Principles convert architecture intent into criteria that can be applied before a design exists and checked after it ships. They let a reviewer reject a design on a stated ground, such as two writers for one fact, an unclassified field or a copy with no retention rule, instead of arguing taste. They also give delivery teams a predictable answer under delivery pressure.

**What it includes.** A principle is useful only when it names the data it governs, the owner accountable for it and the control that demonstrates compliance. Four areas matter. Authority: one accountable writer per fact, and replicas disclose provenance and freshness. Contract: shared data carries meaning, allowed values, sensitivity, permitted uses and compatibility policy. Access: classification drives least privilege. Lifecycle: retention and deletion cover primary stores, replicas, caches, archives and backups. <a href="#tbl-9-1">Table 9.1</a> shows how a principle becomes testable.

<a id="tbl-9-1"></a>



Table 9.1: From data principle to enforceable control

| Principle | Enforceable rule | Control and evidence |
|:---|:---|:---|
| One accountable authority | Only the owning system writes the fact; others read through a published interface | Write-path review; single writer per table; reconciliation report |
| Shared data has a contract | Published data carries semantics, classification and compatibility policy | Versioned contract in the repository; contract tests in CI |
| Access follows classification | Access is granted to a classification and a purpose, not to a schema | Access review record; least-privilege policy tests |
| Lifecycle covers every copy | Retention and deletion rules apply per data category, not per system | Lifecycle configuration; deletion-propagation and restore tests |
| Principles are enforced, not declared | Every principle has an owner, a control and an exception process | Exception register with approver, compensating control and expiry |



A **single source of truth** is an authority for a particular fact, not a mandate to keep every fact in one database. For each principle, identify the owner, a measurable control and an exception process. <a href="#fig-9-1">Figure 9.1</a> shows the path from principle to evidence, including the branch that turns an exception into the new rule.



<a id="fig-9-1"></a>

![How a data principle becomes a control with evidence](../../assets/diagrams/rendered/ch05-principles-controls.png)

*Figure 9.1: How a data principle becomes a control with evidence*



**Why it is needed.** Without enforceable principles, data decisions are made case by case by whoever ships first, and the estate accumulates the failures this chapter is written against: dual writes, unclassified copies, exports that never expire and schemas nobody owns. The consequence appears late — in a failed audit, an erasure request that cannot be honored, or two reports that disagree about revenue — when correction is expensive. The evidence is not the document: it is the exception register with expiry dates, the automated checks that block a merge, and the review record showing a principle applied to a named data set.

**Example.** The reference checkout states one authority per fact: Order owns the order lifecycle and `order_id`, Payments owns authorization attempts and charge state, CRM owns customer identity attributes. Each principle is paired with a check, such as a uniqueness constraint on the idempotency key, a contract test that rejects a breaking field change or a quarterly access review of the customer table. A reviewer can then ask for the evidence instead of the promise.

Data ownership in a solution follows the data domains that the enterprise has defined. When a solution creates or changes data that another domain owns, the solutions architect involves that domain’s owner. The *Enterprise Architecture Handbook* describes enterprise data domains and their ownership in [Section 10.2](https://github.com/cesarcastrocuba/handbook-enterprise-architecture/blob/read/manuscript/chapters/ch10-enterprise-information-and-data-architecture.md#sec-data-domains-ownership).

> [!WARNING]
>
> ### Common Pitfall
>
> Publishing principles as aspirations — “data is an asset”, “we are data-driven” — with no owner, control or exception process. Nobody can be non-compliant with an aspiration, so the document survives while every design decision ignores it. Write each principle as a testable rule over a named data set, attach a control that produces evidence, and route exceptions through an approver with an expiry date.

> [!IMPORTANT]
>
> ### Decision & Trade-off
>
> Decide how a principle will be enforced before publishing it.
>
> | Option | Choose when | Consequences |
> |:---|:---|:---|
> | Automated gate (contract test, policy-as-code, constraint) | The rule is expressible as a check and the cost of a violation is high | Blocks drift early; requires tooling and a fast pipeline; false positives must have an override path |
> | Manual review with named approver | The rule needs judgment, such as classification or permitted use | Flexible; depends on reviewer availability and consistency; leave an audit record |
> | Exception register with expiry | A known legacy gap cannot be closed before a deadline | Keeps delivery moving and makes debt visible; an exception without an expiry becomes the new rule |

<a id="sec_9_2"></a>

## 9.2 Data Modeling, Storage and Flows

Modeling, storage and flow decisions are made together: a model that assumes a joinable single database fails when the data is partitioned, and a flow designed for nightly files cannot serve a screen that needs seconds.

The solution decides which system owns which data and how it flows between them. Each system then chooses its data models, storage engines and persistence patterns. The *Software Architecture Handbook* covers those choices in [Section 10.1](https://github.com/cesarcastrocuba/handbook-software-architecture/blob/read/manuscript/chapters/ch10-data-design.md#sec-data-models).

<a id="sec_9_2_1"></a>

### 9.2.1 Data Domains

**Definition.** A data domain groups facts that share business meaning, rules and accountability — for example Customer, Order, Payment, Shipment and Billing.

**Purpose.** Domain boundaries decide where a fact may change and where it may only be copied. They give each model a single owner, keep invariants enforceable inside one boundary, and tell an architect where translation between models is legitimate rather than a defect.

**What it includes.** Validate boundaries against business invariants and team ownership. Payment owns authorization and capture outcomes; Order owns order lifecycle. Copying payment status into an order read model does not transfer authority. Describe each domain with its entities, identifiers, invariants, owner, lifecycle, access rules and published interfaces. A domain map exposes where shared concepts need translation rather than a forced universal model.

**Why it is needed.** Domains drawn by department, by application or by database table produce models that no team can change safely and invariants that span owners. The test of a boundary is practical: a workflow that must stay consistent should complete inside one domain, and a change to the model should require review from one accountable owner. When a workflow crosses domains, the crossing is an explicit contract with its own failure semantics (<a href="#sec_9_3_3">9.3.3</a>), not a shared table.

<a id="sec_9_2_2"></a>

### 9.2.2 Data Stores

**Definition.** A data store is the persistence technology chosen for a defined set of access patterns, consistency requirements and lifecycle rules.

**Purpose.** Store selection sets hard limits on what the architecture can guarantee later: which transactions are possible, how a query performs at volume, what isolation the application may assume and what deletion can reach. Choosing from the workload rather than from familiarity keeps those limits visible.

**What it includes.** Choose persistence technology from access patterns and consistency requirements:

<a id="tbl-9-2"></a>



Table 9.2: Store types and their fit

| Store type | Typical fit | Caution |
|:---|:---|:---|
| Relational database | Transactions, constraints, relational queries | Scaling writes may require partitioning |
| Document / key-value store | Variable structure, access by key | Limited multi-entity transactions in many products |
| Object storage | Large immutable payloads, archives | Not a query engine |
| Search index | Text and faceted retrieval | Usually a derived projection, not a system of record |
| Warehouse / lake | Analytical processing | Latency; governance of copied data |



Evaluate candidates against read/write rates, query shapes, volume, indexing, isolation, failure recovery, retention, security, skills and cost. A cache or search index is not authoritative unless the architecture explicitly provides that guarantee.

**Why it is needed.** A store that cannot enforce an invariant moves that work into application code, where concurrency and partial failure make it unreliable; a search index treated as a system of record makes freshness and deletion somebody’s unowned problem. Record the decision with its rejected alternatives and the measured basis, then confirm it under realistic contention, because benchmark results at low load mislead about write contention, hot keys and recovery time.

<a id="sec_9_2_3"></a>

### 9.2.3 Data Flows

**Definition.** A data-flow view traces each fact from the producer that creates it, through validation, transformation and storage, to every consumer and every copy.

**Purpose.** This subsection is the owning treatment of data-flow views in this handbook. Its purpose is to make one question answerable for every edge of the estate: where does this fact come from, who owns it at this point, how current is it and what happens when the edge fails? Other chapters reference this view rather than restating it — transport mechanics and delivery guarantees belong to <a href="ch10-integration-architecture.md#sec_ch_10">Chapter 10</a> (<a href="ch10-integration-architecture.md#sec_10_1_2">10.1.2</a>, <a href="ch10-integration-architecture.md#sec_10_3">10.3</a>), lineage records belong to <a href="#sec_9_3_5">9.3.5</a>, and trust boundaries are assessed with <a href="ch13-security-architecture.md#sec_ch_13">Chapter 13</a>.

**What it includes.** For every edge document protocol, schema, authentication, sensitivity, volume, frequency, latency, error handling and owner, and mark trust boundaries and places where data is copied (<a href="#tbl-9-3">Table 9.3</a>). Show how duplicates, out-of-order records, schema changes and rejected payloads are handled. Distinguish the authoritative path from derived copies, and state the freshness each consumer may rely on. <a href="#fig-9-2">Figure 9.2</a> shows the shape of the view: one producer, one validation gate, one authoritative store, and every copy declared on the way out.

<a id="tbl-9-3"></a>



Table 9.3: Attributes of a data-flow edge

| Attribute | What to record | Failure it prevents |
|:---|:---|:---|
| Contract and schema | Contract version, field semantics, units, time basis | Consumers decoding values that are structurally valid and semantically wrong |
| Trust boundary | Where the edge crosses a domain, network zone or organization | Unauthenticated or over-privileged access assumed to be internal |
| Sensitivity | Classification, permitted use, redaction applied in transit | Sensitive data reaching logs, analytical copies or a lower-classified store |
| Volume, frequency and latency | Expected rates, peak multiples, freshness target | Capacity and freshness assumptions that break on the first peak |
| Duplicate and order behavior | Delivery semantics, deduplication key, late-arrival rule | Double counting and state regressions after redelivery or replay |
| Rejection and quarantine | Validation rules, quarantine location, owner notified | Silent data loss when payloads fail validation |
| Copies | Each derived store, its purpose and its staleness | Copies that escape retention, deletion and quality controls |
| Owner and escalation | Producer owner, consumer owner, incident path | Outages that become ownership disputes |



<a href="#fig-9-2">Figure 9.2</a> shows where validation rejects a record and where accepted data is copied, so the edge attributes in the table can be checked against an actual flow.



<a id="fig-9-2"></a>

![Data-flow view from producer to copies, with validation and rejection](../../assets/diagrams/rendered/ch05-data-flow.png)

*Figure 9.2: Data-flow view from producer to copies, with validation and rejection*



**Why it is needed.** Integration monitoring proves that messages moved, not that the data is right: a flow can be green while a unit changed, a timestamp lost its time zone or a field was silently dropped by a mapping. Without an owned flow view, incident investigation starts by reading code, privacy requests cannot enumerate the copies of a subject’s data, and impact analysis for a schema change is guesswork. The evidence is a maintained flow diagram with owners, the attribute record above, and tests that inject a duplicate, a late record and a rejected payload.

<a id="sec_9_2_4"></a>

### 9.2.4 Data Lifecycle and Retention

**Definition.** The data lifecycle runs from collection through use, sharing and archival to deletion.

**Purpose.** Lifecycle decisions determine how long each category of data exists, in which copies and under which legal basis. They bound legal and cost exposure and make expiry a designed property of the estate rather than an occasional clean-up.

**What it includes.** Retention depends on purpose, regulatory obligation, contractual commitments, business value and legal holds. Distinguish expiry (data reaches the end of its retention period), deletion requests (for example a data subject exercising the right to erasure) and legal holds (deletion suspended because of litigation or investigation). Where a legal obligation to retain conflicts with a deletion request, the legal basis decides, and the decision is documented.

Record retention per category of data, not per system, so that every copy follows the same rule (template in <a href="../appendices/appendix-b-reusable-artifact-schemas.md#sec_b_11">Appendix B.11</a>). A schedule commonly distinguishes:

<a id="tbl-9-4"></a>



Table 9.4: Retention categories and drivers (illustrative periods)

| Category | Retention driver | Typical approach (illustrative) |
|:---|:---|:---|
| Business records (orders, invoices, contracts) | Tax, commercial and sector regulation | Retained for the statutory period, then archived or deleted |
| Personal data | Purpose limitation and privacy law | Retained only while needed for the stated purpose; deletion propagated to every copy |
| Documents and files (uploads, generated reports, attachments) | Same as the business record they support | Retention class assigned at upload; lifecycle rules applied to the storage |
| Integration and transfer files | Reprocessing and reconciliation needs | Kept in landing and staging areas only until processed and reconciled, then deleted |
| Exports and extracts | Purpose of the export | Short expiry by default; tracked like any other copy |
| Logs and telemetry | Operations and security investigation | Days to months by signal type; sensitive fields redacted at source |
| Audit records | Regulation, contracts, accountability | Where regulation or contract sets a minimum, commonly at least one year; confirm the legal basis and protect against modification (<a href="ch13-security-architecture.md#sec_13_7_2">13.7.2</a>) |
| Backups and snapshots | Recovery objectives | Rotated according to the backup policy; restore procedures re-apply deletions |
| Temporary and cache data | Performance | Expires automatically; never the only copy of anything |



AI solutions add derived copies that retention schedules often miss: embeddings and search indexes built from documents, prompts and responses kept in logs and traces, cached answers and evaluation sets drawn from production. Each is a store with a source, a purpose and a retention class, and a deletion or a change of permission in the source must reach it; <a href="ch19-ai-and-machine-learning-architecture.md#sec_ch_19">Chapter 19</a> (<a href="ch19-ai-and-machine-learning-architecture.md#sec_19_3_7">19.3.7</a> and <a href="ch19-ai-and-machine-learning-architecture.md#sec_19_5_4">19.5.4</a>) treats their lifecycle and privacy.

**Why it is needed.** Retention defined per system leaves files, exports, logs and backups outside every rule, so an obligation is met on paper and violated in storage; an unmanaged archive also becomes a cost and discovery problem. The evidence is an approved retention schedule mapped to stores and file locations, lifecycle configuration, and a report showing expired data actually gone.

Privacy obligations that shape retention — data-subject rights, international transfers, DPIA triggers and pseudonymization — are covered in <a href="ch13-security-architecture.md#sec_13_9">13.9</a>. <a href="ch19-ai-and-machine-learning-architecture.md#sec_ch_19">Chapter 19</a> (<a href="ch19-ai-and-machine-learning-architecture.md#sec_19_3_7">19.3.7</a>) extends retention to embeddings, indexes, prompts, caches, traces and evaluation data.

<a id="sec_9_2_5"></a>

### 9.2.5 Files, Deletion and Crypto-Shredding

**Definition.** Deletion is a property of every copy of a fact — files, object versions, archives, indexes and backups — not of the primary row alone.

**Purpose.** This unit covers the copies that outlive the primary record and the mechanics that make erasure provable. It decides how a file is classified at creation, how its versions expire, and how data in immutable storage becomes unreadable when a deletion obligation arrives.

**What it includes.** Files are often the copies that escape retention rules. Assign a classification and retention class as metadata when a file is created, and use storage **lifecycle rules** to move files to colder tiers and expire them. Remember that **object versioning** keeps deleted or overwritten content as older versions, which must also expire. Use **object lock** (write-once storage) where regulation requires immutability, knowing that locked objects cannot be deleted before their retention date. Apply legal holds through the storage platform rather than by copying files, and clean up landing zones, staging areas and temporary files on compute nodes after processing. Verify integrity of retained files with checksums.

Deleting the primary row is not deletion: replicas, derived views, search indexes, files, exports, event archives and backups must be covered. Where data cannot be removed from immutable backups, document the delay and ensure that restored data is deleted again before use. **Crypto-shredding** — encrypting each subject’s data with its own key and destroying the key — can make data in immutable stores unreadable.

**Why it is needed.** A deletion request that reaches the database but not the export, the search index or the nightly backup fails in audit and, after a restore, reappears in production. The evidence is lifecycle and object-lock configuration, deletion-propagation tests across copies, and a restore test that confirms deleted records do not reappear.

<a id="sec_9_2_6"></a>

### 9.2.6 Data Platforms and Pipelines

**Definition.** A data platform is the governed set of stores, catalogues and pipelines that serves analytical work, reporting and model training alongside the operational systems that serve transactions.

**Purpose.** Platform decisions separate what the business runs on from what the business learns from, and they determine whether analytical data is a governed product or an ungoverned copy of the estate. They also set the freshness that reporting and models can honestly claim.

**What it includes.** Operational stores serve transactions and current state; analytical platforms serve reporting, exploration and model training. A warehouse suits governed structured analytics, a lake holds raw or semi-structured data, and a lakehouse combines both; choose from workload, latency, cost, governance and the skills available. A lake without a catalogue, ownership and lifecycle rules becomes an ungoverned copy of the estate, not a platform. Organize a lake in zones with increasing trust, such as raw, validated and published, and use a table format that provides transactional updates and schema evolution when many writers and readers share the data. Separating storage from compute allows each workload to scale independently, at the cost of data-transfer and metadata management.

Pipelines move and transform data through ingestion, validation, transformation, orchestration and publication. Specify batch or streaming behavior, idempotency, replay and backfill, schema evolution, late or duplicate records, and the freshness each consumer needs. Publish data products with an owner and contract rather than letting every consumer copy raw tables. Reuse the data-flow, quality and lineage practices in <a href="#sec_9_2_3">9.2.3</a> and <a href="#sec_9_3">9.3</a>; the transport mechanics belong to <a href="ch10-integration-architecture.md#sec_ch_10">Chapter 10</a>, and platform cost is part of the economics in <a href="ch18-architecture-evolution-and-economics.md#sec_ch_18">Chapter 18</a>.

<a id="tbl-9-5"></a>



Table 9.5: Market examples of processing engines and table formats (December 2026)

| Kind | Examples | Fits |
|:---|:---|:---|
| Distributed batch processing | <span data-product="apache-hadoop">Apache Hadoop</span> (HDFS and MapReduce), <span data-product="apache-spark">Apache Spark</span> | Large transformations over files; Hadoop mostly in existing estates |
| Stream processing | <span data-product="apache-flink">Apache Flink</span>, <span data-product="apache-kafka-streams">Apache Kafka Streams</span>, <span data-product="apache-spark">Spark Structured Streaming</span> | Continuous results with state and event time |
| Portable pipeline model | <span data-product="apache-beam">Apache Beam</span> | One pipeline definition run on several engines |
| Open table formats | <span data-product="apache-hudi">Apache Hudi</span>, <span data-product="apache-iceberg">Apache Iceberg</span>, <span data-product="delta-lake">Delta Lake</span> | Warehouse behaviour (transactions, schema evolution, time travel) on files in object storage |
| Managed services | <span data-product="amazon-emr">Amazon EMR</span>, <span data-product="aws-glue">AWS Glue</span>, <span data-product="azure-databricks">Azure Databricks</span>, <span data-product="databricks">Databricks</span>, <span data-product="google-cloud-dataproc">Google Cloud Dataproc</span> and <span data-product="google-cloud-dataflow">Dataflow</span>, <span data-product="microsoft-fabric">Microsoft Fabric</span>, <span data-product="snowflake">Snowflake</span> | The same engines or formats without running clusters |



Examples, not recommendations; names and offers change, so check the provider’s current documentation.

Hadoop introduced distributed storage and batch processing on commodity machines; most new platforms keep its ideas and replace its components with object storage and Spark. Spark processes large data sets in memory and serves batch, SQL and machine learning in one engine. Flink is built for streams first: it keeps state per key, handles late events by event time and suits continuous results such as stock positions. Beam separates the pipeline from the engine, which helps when the engine may change. Open table formats are what turned a data lake into a lakehouse: they add transactions and schema evolution to files, so several engines can read and write the same tables. Choose the engine from the freshness the consumers need (batch or stream) and the format from who else must read the data; an open format keeps the engine replaceable.

**Why it is needed.** A platform without owners, contracts and lifecycle rules produces the classic failure: several teams build their own extracts of the same source, disagree on definitions, and nobody can say which number is authoritative. Pipelines without idempotency and replay turn a failed night into a manual repair. The evidence is a catalogued platform with an owner per data product, replay and backfill tests, and a stated freshness target measured against the consumers’ needs.

**Example.** In the reference checkout, the order flow is authoritative in the operational store, while the analytics team publishes a governed `order_facts` product rebuilt nightly. When a duplicate OrderAccepted event is injected, the projection still shows one order because the pipeline is keyed by `order_id` and version; when the customer exercises erasure, the extract and the analytical copy expire on their own lifecycle rules.

> [!WARNING]
>
> ### Common Pitfall
>
> Treating the analytical copy as the convenient source of truth: a dashboard queries the warehouse because it is faster, then a business decision depends on data that is hours old, lacks a correction path and never receives deletions. Consumers must know which store is authoritative and what freshness they are reading; analytical copies stay derived, contract-bound and lifecycle-managed.

> [!IMPORTANT]
>
> ### Decision & Trade-off
>
> Choose how consumers reach a domain’s data before choosing a platform product.
>
> | Option | Choose when | Consequences |
> |:---|:---|:---|
> | Published API or event from the owner | Freshness matters and the owner can serve the load | Clear authority and contract; coupling to the owner’s availability and latency |
> | Governed data product in the platform | Several consumers need the same analytical shape | Reusable and catalogued; freshness and correction must be published |
> | Direct read of the owner’s tables | A short-lived migration or a single colocated team | Fastest to build; couples schemas and bypasses authorization and lifecycle |

<a id="sec_9_3"></a>

## 9.3 Trusted Data

Trusted data combines accountable authority, unambiguous semantics, explicit contracts, measurable quality and traceable transformation. Consumers must know who owns a fact, what it means, when it was observed, how current it is and how corrections propagate. A schema-valid record is not necessarily semantically correct.

Trusted data in one solution depends on enterprise decisions about master and reference data: which system is the source of truth for customers, products or locations, and how copies are kept in step. The *Enterprise Architecture Handbook* treats master and reference data strategy in [Section 10.4](https://github.com/cesarcastrocuba/handbook-enterprise-architecture/blob/read/manuscript/chapters/ch10-enterprise-information-and-data-architecture.md#sec-master-reference-data).

<a id="sec_9_3_1"></a>

### 9.3.1 Ownership, Systems of Record and Boundaries

**Definition.** A system of record is the system authorized to change a defined set of facts, and its owner is the person accountable for their meaning, quality and lifecycle.

**Purpose.** Ownership turns data quality from everyone’s concern into someone’s obligation. It settles conflicts deterministically, gives consumers a place to ask questions and a target for corrections, and defines who must approve a change to meaning rather than only to schema.

**What it includes.** Assign a named owner to each authoritative fact and to the system that may change it. Ownership includes validation rules, correction workflow, retention and publication. A system of record is authoritative for defined facts, not necessarily every attribute of an entity: CRM may own legal name while Billing owns invoice status. Document attribute-level ownership where needed.

Copies may exist for performance, resilience or analytics (<a href="#fig-9-3">Figure 9.3</a>), but they carry provenance and staleness expectations; conflicts are resolved against documented authority, not the largest timestamp. Cross-domain reads use a published API, event or governed data product. Direct shared-table access may be justified during a constrained legacy migration, but only as a temporary exception with an exit plan.



<a id="fig-9-3"></a>

![Authority, contract, delivery and copies](../../assets/diagrams/rendered/ch05-authority-and-copies.png)

*Figure 9.3: Authority, contract, delivery and copies*



Three ownership models cover most cases, and the choice is worth recording once rather than re-arguing per project. The table states when each applies and what it costs.

<a id="tbl-9-6"></a>



Table 9.6: Ownership and access models

| Option | Choose when | Consequences |
|:---|:---|:---|
| One writer with API or events | The domain owns the fact and consumers can accept sync or eventual consistency | Clear authority; integration and contract work |
| Shared schema or database | A small colocated team has strong transactional needs and a short horizon | Fast start; coupling, authorization and evolution risk |
| Event-fed replica or read model | Consumers need local latency or autonomy | Staleness, replay and deletion-propagation obligations |



**Why it is needed.** Sharing a schema or dual-writing to two stores without one authoritative writer creates divergent facts that no report can reconcile, and the divergence is discovered by a customer or an auditor rather than by monitoring. Attribute-level ownership matters because entity-level claims hide the real conflict: two systems both “own the customer” while each owns different fields. The evidence is an ownership map naming the writer per fact or attribute, the freshness each replica publishes, and a reconciliation result that shows divergence being detected and closed.

<a id="sec_9_3_2"></a>

### 9.3.2 Semantics and Canonical Models

**Definition.** Semantics define what a field means: its units, identifier, time basis, nullability, allowed values and lifecycle.

**Purpose.** Semantics are what allow two systems to exchange data without exchanging assumptions. They make a value interpretable after it has crossed a boundary, which is precisely where local knowledge is lost.

**What it includes.** Specify, for example, whether a timestamp is event time or processing time, whether an amount includes tax, and which identifier remains stable across merges. A canonical model can simplify exchange among many systems, but an enterprise-wide universal schema often creates coordination bottlenecks and hides local meaning. Prefer stable domain contracts with anti-corruption mappings at boundaries.

**Why it is needed.** Structural compatibility is not semantic compatibility: renaming nothing and changing only the unit, the currency, the rounding rule or the time zone breaks consumers while every validator passes. Undefined nullability turns “unknown” into zero in a report. The evidence is a written definition per published field, a mapping table at each boundary that names the source and target semantics, and tests that assert meaning — not only type — on representative historical data.

<a id="sec_9_3_3"></a>

### 9.3.3 Data Contracts

**Definition.** A data contract is the versioned agreement between a data owner and its consumers covering schema, meaning, quality, freshness, permitted use and compatibility.

**Purpose.** The contract makes the producer’s obligations explicit and gives consumers a basis for building without reading the producer’s code. It converts a schema change from a surprise into a reviewed, scheduled event with a migration window.

**What it includes.** A data contract combines schema with semantic definitions, owner, classification, quality expectations, freshness, permitted use and compatibility rules. Consumers need to know how fields evolve, which changes are breaking and how long old versions remain supported.

Additive optional fields are usually compatible; renaming an identifier or changing the meaning or unit of an existing field is breaking even when the wire type is unchanged. Automate schema and consumer-contract checks in CI and review semantic changes that validators cannot detect. Event contract mechanics are covered in <a href="ch10-integration-architecture.md#sec_10_2">10.2</a>.

**Why it is needed.** Without a contract, consumers infer meaning from samples, producers cannot tell who depends on a field, and the first breaking change is discovered in production. Contracts also carry obligations that outlive a request — classification, retention and permitted use — which no schema expresses. The evidence is a versioned contract per published data set, automated compatibility checks in the pipeline, a named consumer list, and a deprecation record showing how the previous version was retired.

<a id="sec_9_3_4"></a>

### 9.3.4 Data Quality

**Definition.** Data quality is the degree to which data is fit for the decisions and processes that consume it, measured against stated dimensions rather than asserted.

**Purpose.** Quality measures make trust concrete. They tell a consumer what to expect, give an owner a signal before a customer notices, and separate a data defect from an application bug during an incident.

**What it includes.** Measure quality against consumer needs: completeness, validity, uniqueness, accuracy, consistency and timeliness. An analytics feed can be syntactically valid yet unusable if 20% of orders lack a region code. Specify thresholds, detection queries, alert owners, quarantine rules and correction workflows, and monitor quality by source and contract version to catch regressions after deployments.

<a id="tbl-9-7"></a>



Table 9.7: Quality dimensions and their tests

| Dimension | Question it answers | Example check |
|:---|:---|:---|
| Completeness | Are required values present? | Share of orders with a region code above the agreed threshold |
| Validity | Do values obey the contract? | Schema and enumeration checks at ingestion |
| Uniqueness | Is each fact counted once? | Duplicate `order_id` count after deduplication |
| Accuracy | Does the value match reality? | Sample reconciliation against the provider or source document |
| Consistency | Do related facts agree? | Order total equals the sum of its lines |
| Timeliness | Is the data fresh enough? | Age of the newest record against the published freshness target |



**Why it is needed.** Undetected quality defects propagate into reports, invoices and models, and the cost of correction grows with every copy. A threshold with an owner also prevents the opposite failure: a dashboard of thousands of alerts that everyone ignores. The evidence is a defined threshold per dimension and consumer, a detection query in the pipeline, a named owner for each alert and a record of quarantined records being resolved.

<a id="sec_9_3_5"></a>

### 9.3.5 Lineage and Traceability

**Definition.** Lineage records how data moves and transforms from source to consumer, including jobs, versions and owners.

**Purpose.** Lineage answers three operational questions quickly: what is affected if this source changes, where did this number come from, and which copies hold this subject’s data. It is the map used during incidents, impact analysis and privacy requests.

**What it includes.** Capture source identifiers, transformation definitions, processing timestamps and correlation or batch identifiers, including corrections, reprocessing and manual imports. Lineage supports incident investigation, impact analysis, privacy requests and confidence in analytics. Distinguish technical lineage (jobs and tables) from business lineage (which report or decision a fact reaches), because reviewers and regulators ask the second.

**Why it is needed.** Without lineage, impact analysis is done by asking around, and a privacy request cannot be answered with confidence. Lineage also exposes the pipelines nobody owns: a transformation with no owner and no tests is where definitions silently diverge. The evidence is a lineage graph that resolves from a published data product back to its sources, including manual imports and corrections, and a recent impact analysis that used it.

<a id="sec_9_3_6"></a>

### 9.3.6 Consistency, Synchronization and Reconciliation

**Definition.** Consistency is the guarantee a consumer can rely on about how current and how ordered the data it reads is; reconciliation is the process that detects and closes divergence between the authority and its copies.

**Purpose.** Consistency choices decide what the application must handle and what the business is promised. Reconciliation covers the residual cases that no guarantee eliminates — asynchronous workflows, external providers and manual intervention — and assigns them an owner.

**What it includes.** Choose consistency guarantees per invariant. A ledger entry may require an atomic transaction and uniqueness constraint; a search projection may tolerate documented propagation delay. Eventual consistency is a commitment to convergence with observable lag, not permission to ignore divergence. Define conflict resolution, idempotent application, replay and repair, and test delayed, duplicated and out-of-order updates.

Reconciliation compares authoritative records with derived or external state to find missing, duplicated or contradictory facts. It is essential when asynchronous workflows or external providers leave outcomes temporarily unknown. Use stable business identifiers, watermarks and discrepancy categories, with an owner, correction permissions, audit log and target time to close differences.

**Why it is needed.** A stated guarantee that nobody measures is a guess, and an unmeasured divergence becomes an unexplained report. Reconciliation also protects revenue: a provider that charged but never answered leaves an unknown outcome that only comparison can resolve. The evidence is a consistency statement per invariant, lag and divergence dashboards with thresholds, and a reconciliation report that shows discrepancies, owners and time to close.

<a id="sec_9_3_7"></a>

### 9.3.7 Master Data Management

**Definition.** Master data management (MDM) governs shared reference entities and identity resolution across systems: matching, survivorship rules, stewardship and publication of mastered identifiers.

**Purpose.** MDM gives the organization one defensible answer for entities that many systems describe — customer, product, supplier, location — without centralizing the transactional data those systems own.

**What it includes.** MDM is not a central database owning all transactional data. Define how duplicates are detected, conflicts resolved and merges or splits communicated, and choose between centralized, federated and coexistence models according to organizational accountability.

<a id="tbl-9-8"></a>



Table 9.8: MDM operating models

| Model | How it works | Fits |
|:---|:---|:---|
| Centralized | One hub masters the entity and publishes identifiers to all systems | Strong central stewardship and a small number of source systems |
| Federated | Ownership stays with source systems; a virtual layer matches and publishes identity | Distributed accountability and mature system owners |
| Coexistence | A hub masters selected attributes while source systems keep local ones | Incremental adoption alongside legacy systems that cannot be changed |



**Why it is needed.** Without identity resolution, the same customer exists under several identifiers, analytics undercounts, and consent or erasure requests are applied to one record while copies survive. Merge and split events are the subtle part: a downstream system that never learned about a merge keeps transacting against a retired identifier. The evidence is a documented match and survivorship rule, a published identifier, and a tested merge and split notification path.

<a id="sec_9_3_8"></a>

### 9.3.8 Data Governance

**Definition.** Data governance allocates decision rights and policies for quality, classification, access, contracts and lifecycle.

**Purpose.** Governance is how data decisions get made when several teams are affected: who may approve a new classification, who accepts a retention exception, who arbitrates a definition conflict. Without it, those decisions are made implicitly by whoever changes the schema.

**What it includes.** Owners are accountable for meaning; stewards manage definitions and quality processes; custodians operate technical safeguards; consumers honor access and use constraints. Connect governance to operational controls — contract review, lineage capture, quality dashboards, access recertification, retention evidence and exception tracking.

**Why it is needed.** A governance body that meets without operational controls produces decisions nobody applies; controls without decision rights produce escalations nobody can close. The practical test is whether a contested definition or a retention exception reaches a named decision-maker within an agreed time. The evidence is a decision-rights table, a register of open exceptions with owners, and control results reviewed on a schedule.

<a id="sec_9_3_9"></a>

### 9.3.9 Data Auditing and Change History

**Definition.** Change history records what a datum contained at a given time and who changed it; access auditing records who read sensitive data.

**Purpose.** Both answer questions that ordinary application logs cannot: reconstruct the state used for a decision, prove that history was not altered, and show who had access to regulated data. They are the evidence base for disputes, audits and investigations.

**What it includes.** Two related needs arise for regulated or critical data, and both complement the application audit trail (<a href="ch13-security-architecture.md#sec_13_7_2">13.7.2</a>).

<a id="tbl-9-9"></a>



Table 9.9: Mechanisms for history and access evidence

| Mechanism | What it provides | Considerations |
|:---|:---|:---|
| Application audit trail | Business actions with actor and context | Must be designed in; covers only actions through the application |
| History or temporal tables | Every previous version of a row with validity timestamps (system-versioned tables, standardized in SQL:2011) | Native in some databases, triggers or extensions in others; storage grows with change rate |
| Event sourcing | State derived from an immutable sequence of domain events; history is inherent | Significant design complexity; suits domains where history is the core requirement |
| Change data capture to a history store | Change stream copied to an analytical or archive store | Captures data changes without application context unless enriched |
| Ledger tables and verifiable logs | Cryptographic evidence that history has not been altered | For records where tamper evidence is required |
| Database and data-platform audit logs | Access and administrative actions, including privileged database access and queries on sensitive tables | Volume; must be protected and retained like other audit records |



**Bitemporal** models record both when a fact was true in the business (valid time) and when the system recorded it (transaction time). They answer questions such as “what did we believe on 31 March about the customer’s address on 1 March?”, which are common in finance, insurance and regulatory reporting.

**Why it is needed.** History keeps personal data, so retention and deletion rules (<a href="#sec_9_2_4">9.2.4</a>, <a href="#sec_9_2_5">9.2.5</a>) apply to history tables, event stores and change streams as well, and crypto-shredding can reconcile immutability with erasure. Lineage (<a href="#sec_9_3_5">9.3.5</a>) complements history by showing how values were derived. The evidence is history and access-audit coverage for regulated datasets, a reconstruction test that retrieves a record’s state at a past date, and retention applied to history stores.

**Example.** A regulator asks why an invoice was credited in March. Billing answers from its temporal table — the invoice state on each date, the actor and the reason — while the access-audit log shows which support users opened the customer record. Neither answer exists in the application log alone, and the reconstructed state is reproducible a year later because the history store follows the same retention schedule as the invoice.

> [!WARNING]
>
> ### Common Pitfall
>
> Confusing schema validity with trust: a contract test passes, so the data is assumed correct, while units, nullability or survivorship silently changed. Validators check structure; they cannot see meaning. Pair automated checks with a written definition per published field, a representative-data test and a named owner who approves semantic change.

> [!IMPORTANT]
>
> ### Decision & Trade-off
>
> Choose how a consumer will obtain another domain’s data.
>
> | Option | Choose when | Consequences |
> |:---|:---|:---|
> | Synchronous call to the owner | The consumer needs the current value to proceed | Strong freshness; adds a runtime dependency and a failure path |
> | Event-fed local replica | The consumer needs autonomy or local latency | Fast and resilient; staleness, replay and deletion propagation |
> | Governed data product | Several consumers share the same analytical need | Reusable and catalogued; not suitable for transactional decisions |

<a id="sec_9_4"></a>

## 9.4 Distributed Data Fundamentals

Once data and processing are spread across machines, networks and regions, failure, latency and concurrency become normal conditions rather than exceptions. The concepts below explain why the consistency, integration and resilience choices in this handbook are necessary.

They sit in the data chapter because consistency, replication, partitioning and transaction boundaries are decided primarily as data concerns: they determine which copy may answer a read, what a write must coordinate and how much a failure costs. Communication between services — transport, contracts and their failure semantics — is covered in <a href="ch10-integration-architecture.md#sec_ch_10">Chapter 10</a>; how an application is decomposed and where its state lives is covered in <a href="ch11-application-architecture.md#sec_ch_11">Chapter 11</a>.

Distributed data trade-offs at solution level become transaction boundaries and isolation levels inside each system. The *Software Architecture Handbook* covers transactions, isolation and consistency in a single system in [Section 10.3](https://github.com/cesarcastrocuba/handbook-software-architecture/blob/read/manuscript/chapters/ch10-data-design.md#sec-transactions).

<a id="sec_9_4_1"></a>

### 9.4.1 Fallacies of Distributed Computing

**Definition.** The fallacies of distributed computing are assumptions that hold inside one process but not across a network. They are that the network is reliable, latency is zero, bandwidth is infinite, the network is secure, topology never changes, there is one administrator, transport cost is zero and the network is homogeneous.

**Purpose.** Naming the fallacies gives each one a design obligation, so that a review can ask for the timeout, the latency budget, the payload limit or the encryption decision instead of hoping the team remembered it. They are the cheapest checklist available before a design leaves the whiteboard.

**What it includes.** Each fallacy corresponds to a design obligation, summarized in <a href="#tbl-9-10">Table 9.10</a>: timeouts and retries, latency budgets, payload limits, encryption and authentication, service discovery, operational ownership, cost models and interoperable formats. Apply them per hop, not per system: a chain of five services inherits every fallacy five times.

<a id="tbl-9-10"></a>



Table 9.10: Fallacies and the obligations they create

| Fallacy | Design obligation | Evidence |
|:---|:---|:---|
| The network is reliable | Timeouts, retries with backoff, idempotency, failure tests | Fault-injection results and retry budgets |
| Latency is zero | End-to-end deadline and per-hop budget | Measured p95/p99 against the budget |
| Bandwidth is infinite | Payload limits, pagination, streaming for large sets | Load test at realistic payload sizes |
| The network is secure | Encryption in transit, mutual authentication, authorization per request | Configuration review and negative tests |
| Topology does not change | Service discovery, health checks, connection draining | Failover and scale-event tests |
| There is one administrator | Explicit ownership and escalation per component | Runbook with named owners |
| Transport cost is zero | Cost model for egress, cross-zone and cross-region traffic | Cost per transaction at normalized demand |
| The network is homogeneous | Interoperable formats and versioned protocols | Contract tests across heterogeneous clients |



**Why it is needed.** Each fallacy that reaches production becomes a specific incident class: a missing timeout becomes thread exhaustion, an unbounded payload becomes an outage during the month-end export, an unowned component becomes an escalation with no responder. The evidence is not the list but its application — a design review that names, for each hop, the timeout, the retry policy and the failure mode.

<a id="sec_9_4_2"></a>

### 9.4.2 CAP and PACELC

**Definition.** The **CAP theorem** states that when a network partition occurs, a distributed data store must choose between two properties. **Consistency** means every read sees the latest write, in the strict sense of linearizability; **availability** means every request to a non-failed node receives a response.

**Purpose.** CAP and PACELC give an architect the vocabulary to state what a system does when the network fails and what it pays when it does not. They turn “we need it fast and correct” into a decision with a named branch.

**What it includes.** CAP is often misquoted as “pick two of three”; partitions cannot be ruled out in practice, so the real choice is what the system does during one. **PACELC** extends the reasoning to normal operation: if there is a Partition, choose between Availability and Consistency; Else, choose between Latency and Consistency. Synchronous coordination across replicas or regions adds latency even when nothing has failed. Systems built on consensus typically favor consistency in both cases, while leaderless, Dynamo-style stores typically favor availability and low latency. <a href="#fig-9-4">Figure 9.4</a> applies the reasoning to a single invariant.



<a id="fig-9-4"></a>

![From a business invariant to a consistency decision](../../assets/diagrams/rendered/ch05-consistency-decision.png)

*Figure 9.4: From a business invariant to a consistency decision*



**Why it is needed.** Apply the reasoning per business invariant (<a href="#sec_9_3_6">9.3.6</a>): a payment ledger needs consistency and accepts reduced availability during a partition; a product catalog can serve slightly stale data and stay available. Choosing once for the whole estate forces one of those two to be wrong. The evidence is a recorded decision per invariant, naming the branch taken, the resulting behavior during a partition and the latency accepted in normal operation.

<a id="sec_9_4_3"></a>

### 9.4.3 Consistency Models

**Definition.** A consistency model is the contract between a data store and its clients describing which values a read may return.

**Purpose.** The model tells application code what it must handle — stale reads, reordering, missing writes — and therefore which user-visible behavior is possible. Choosing it explicitly prevents both unnecessary coordination and silent correctness bugs.

**What it includes.** The common models and their typical uses are summarized in <a href="#tbl-9-11">Table 9.11</a>. Weaker models give better availability and latency but push complexity to the application, which must tolerate stale or reordered data. State the model each consumer can rely on, together with the expected staleness.

<a id="tbl-9-11"></a>



Table 9.11: Consistency models

| Model | Guarantee | Typical use |
|:---|:---|:---|
| Linearizable (strong) | Every operation appears to take effect at a single instant between its start and end; all clients see the same order | Uniqueness constraints, leader election, account balances |
| Causal | Operations that are causally related are seen in the same order by everyone | Comments and replies, collaborative editing |
| Read-your-writes | A client always sees its own previous writes | User profile updates, shopping carts |
| Monotonic reads | A client never sees older data after having seen newer data | Dashboards and timelines served by several replicas |
| Eventual | Replicas converge if updates stop; reads may be stale meanwhile | Search indexes, analytics, caches, read models |



**Why it is needed.** A consumer built for linearizable reads breaks visibly when it is moved to a replica, and a consumer that only needed eventual consistency pays coordination cost for nothing. The failure is usually a user-visible regression after a routing change, not a design discussion. The evidence is the model stated per consumer, the staleness bound published with the data, and a test that exercises the read path against a lagging replica.

<a id="sec_9_4_4"></a>

### 9.4.4 Transaction Isolation

**Definition.** Isolation levels define which anomalies concurrent transactions can observe within a single database.

**Purpose.** Isolation is where correctness is decided for the invariants that live in one store. Choosing it explicitly — and testing it under concurrency — is what separates a constraint from a hope.

**What it includes.** The levels and the anomalies they permit are summarized in <a href="#tbl-9-12">Table 9.12</a>. Defaults differ by product — PostgreSQL, Oracle and SQL Server default to read committed; MySQL InnoDB defaults to repeatable read — and the same name can mean different guarantees, so verify the behavior of the actual database.

<a id="tbl-9-12"></a>



Table 9.12: Isolation levels and permitted anomalies

| Isolation level | Prevents | Still allows |
|:---|:---|:---|
| Read uncommitted | — | Dirty reads |
| Read committed | Dirty reads | Non-repeatable reads, lost updates, write skew |
| Repeatable read | Non-repeatable reads | Phantoms (per the <span data-source="iso-iec-9075">SQL standard</span>); behavior varies by product |
| Snapshot isolation | Reads from a consistent snapshot; lost updates in many implementations | Write skew |
| Serializable | All of the above | — (at the cost of more contention or aborted transactions) |



**Write skew** is the anomaly most often missed: two transactions each read a condition, then write different rows that together break an invariant, such as two operators each removing themselves from an on-call rota that must keep one person.

**Why it is needed.** For the reference checkout, decrementing stock with a read followed by a separate write can oversell under concurrency. Use an atomic conditional update (`UPDATE … SET available = available - 1 WHERE available > 0`), an explicit row lock or serializable isolation for that invariant. The evidence is the isolation level recorded per critical invariant and a concurrency test that reproduces the oversell or write-skew scenario and fails without the chosen control.

<a id="sec_9_4_5"></a>

### 9.4.5 Replication and Partitioning

**Definition.** Replication keeps copies of data on several nodes for availability, locality and read scale; partitioning splits data across nodes to spread volume and load.

**Purpose.** These two mechanisms decide what a failure costs and how the system grows. Replication sets the achievable recovery point; partitioning sets the ceiling on single-node transactions and the shape of every future query.

**What it includes.** Replication modes and their consequences are summarized in <a href="#tbl-9-13">Table 9.13</a>. Synchronous replication avoids data loss on failover at the cost of write latency; asynchronous replication is faster but loses the unreplicated tail, which defines the achievable RPO (<a href="ch01-architecture-requirements.md#sec_1_2_10">1.2.10</a>).

<a id="tbl-9-13"></a>



Table 9.13: Replication modes

| Mode | How writes are handled | Main consequence |
|:---|:---|:---|
| Single-leader | All writes go to one leader; followers serve reads | Simple; followers may lag and failover must be handled |
| Multi-leader | Several nodes accept writes, typically one per region | Requires conflict detection and resolution |
| Leaderless (quorum) | Clients write to and read from several replicas; with N replicas, W write acknowledgments and R read responses, W + R \> N ensures reads overlap the latest acknowledged write | Tunable consistency and availability; operational complexity in repair |



**Partitioning** (sharding) splits data across nodes by key, either by hash (even distribution, no range queries) or by range (efficient range queries, risk of hot spots). Choose keys that spread load, keep data that changes together in one partition, and plan for rebalancing. Operations that span partitions lose single-node transactions.

**Why it is needed.** A replication choice made for read scale silently sets the data-loss window, and a partition key chosen for convenience becomes a hot spot under a real traffic pattern. Both are expensive to change later. The evidence is the replication mode and its measured lag, a failover test that records data loss, and a partition-key review against the largest tenants and the dominant query shapes.

<a id="sec_9_4_6"></a>

### 9.4.6 Time, Ordering and Consensus

**Definition.** Distributed systems have no global clock and no natural total order; ordering must be constructed from sequence numbers, versions or agreement protocols.

**Purpose.** Ordering decides which update wins and which state transition is legal. Getting it wrong produces the quiet failures — a lost update, a regressed state machine, a duplicate posting — that survive every health check.

**What it includes.** Machine clocks drift, so timestamps from different nodes cannot reliably order events, and “last write wins” by timestamp can silently discard updates. Use sequence numbers or versions per entity (<a href="ch10-integration-architecture.md#sec_10_4_2">10.4.2</a>), logical clocks or version vectors when causal order matters.

**Consensus** protocols such as Raft and Paxos let a group of nodes agree on a value or an ordered log despite failures; they underpin leader election, configuration stores and strongly consistent databases. A majority quorum of 2f + 1 nodes tolerates f failed nodes — three nodes tolerate one failure, five tolerate two. Use proven implementations provided by databases and coordination services; do not implement consensus in application code.

**Why it is needed.** Timestamp ordering looks correct until two updates land in the same millisecond on hosts whose clocks disagree, and the loss is invisible afterwards. Consensus written by hand is a liability: it is correct only under assumptions that are hard to test and easy to break. The evidence is per-entity versioning in the data model, consumer logic that rejects stale updates, and failover tests that show the chosen quorum behavior.

**Example.** During a zone failure in the reference checkout, the payment ledger refuses writes it cannot confirm to a quorum rather than accepting a second capture, and the order workflow keeps the order in PAYMENT_PENDING until reconciliation resolves the provider’s outcome. The catalog, by contrast, serves cached prices with a declared staleness of one minute, because a stale price is recoverable and a blocked catalog is not.

> [!WARNING]
>
> ### Common Pitfall
>
> Applying one consistency level to the whole estate — usually the strongest available — because “correctness matters”. The result is coordination on paths that never needed it, latency budgets that cannot be met, and availability lost for reads that could have been stale. Decide per invariant, record the branch taken, and publish the staleness each consumer may rely on.

> [!IMPORTANT]
>
> ### Decision & Trade-off
>
> Choose the failure behavior of a critical write path before choosing the datastore.
>
> | Option | Choose when | Consequences |
> |:---|:---|:---|
> | Refuse or queue the write (favor consistency) | A wrong or duplicated fact costs more than a delayed one | Predictable correctness; visible unavailability and a retry or queue design |
> | Accept the write locally (favor availability) | The fact is recoverable and merge rules are defined | Continuous service; conflict resolution and user-visible reconciliation |
> | Degrade to read-only | Reads must continue while writes wait | Preserves most journeys; needs a queue, backlog limit and drain plan |

<a id="sec_9_5"></a>

## 9.5 Worked Example: Customer Data with Explicit Ownership

*In practice:* This example shows how ownership, data contracts and consistency choices are made explicit for customer data across domains.

A customer profile is edited in CRM, projected into a search index and consumed by Billing. CRM owns identity attributes; Billing owns invoices and payment status. The team publishes a versioned customer contract with field semantics, sensitivity, nullability, change notification and expected propagation delay. Consumers are prohibited from treating the search index as authoritative.

A new optional `preferred_language` field is added compatibly; renaming `customer_id` would require a new contract version and migration window. Deletion requests propagate to every derived store, and reconciliation compares counts and freshness against CRM. For orders, the fulfillment view may lag an address change, so the order retains an immutable address snapshot where legally justified.

<a id="tbl-9-14"></a>



Table 9.14: Ownership and control for the customer example

| Fact or copy | Authority | Freshness promise | Control that proves it |
|:---|:---|:---|:---|
| Legal name, contact attributes | CRM | Authoritative | Ownership map; write-path review |
| Invoice and payment status | Billing | Authoritative for its domain | Contract test; ledger reconciliation |
| Search projection | Derived from CRM | Minutes, published to consumers | Projection lag alert; replay test |
| Analytical customer extract | Derived from CRM and Billing | Daily | Lineage record; lifecycle expiry |
| Order address snapshot | Order (immutable copy) | Fixed at order time | Legal basis recorded; retention rule |



**Evidence.** schema compatibility tests, replay of historical events, projection freshness and divergence dashboard, deletion and restore drill.

> [!NOTE]
>
> ### Architecture Review Checklist — Data
>
> □ Is there one accountable authority per fact, with replicas’ freshness documented?
>
> □ Are consistency guarantees chosen per invariant, with reconciliation where state can diverge?
>
> □ Do data contracts define semantics and compatibility, not only schema?
>
> □ Does a retention schedule cover every data category, including files, exports, logs and backups?
>
> □ Does deletion cover replicas, indexes, files, archives and backup restores?
>
> □ Is change history and access auditing in place for regulated data?
>
> □ Are the consistency model and isolation level explicit for each critical invariant, and tested under concurrency?

<a id="sec_9_6"></a>

## 9.6 Chapter Review

<a id="sec_9_6_1"></a>

### 9.6.1 Key Takeaways

- Data architecture is the architecture of authority: who owns each fact, what consistency it needs and how every copy is governed across its lifecycle.
- A data principle is published only with its enforcement: an automated gate, a named approver or an exception register with expiry.
- Modeling, storage and flow decisions are made together, and consumers reach another domain’s data through the owner’s API or events, a governed data product or, at a cost, a direct read.
- Trusted data needs accountable authority, unambiguous semantics, explicit contracts, measurable quality and traceable transformation.
- In a distributed system, failure, latency and concurrency are normal; decide the failure behavior of a critical write path (refuse, accept locally or degrade) before choosing the datastore.

<a id="sec_9_6_2"></a>

### 9.6.2 Review Questions

1.  How must a data principle be enforced before it is published, and what are the options (<a href="#sec_9_1">Section 9.1</a>)?
2.  What are the ways a consumer can obtain another domain’s data, and what does each cost in coupling and freshness (<a href="#sec_9_3">Section 9.3</a>)?
3.  What do CAP and PACELC say about a critical write path during a partition and during normal operation (<a href="#sec_9_4">Section 9.4</a>)?
4.  Why should the failure behavior of a write path be chosen before the datastore (<a href="#sec_9_4">Section 9.4</a>)?
5.  In the customer data example, why could `preferred_language` be added compatibly while renaming `customer_id` needed a new contract version, and how did deletion requests reach every derived store (<a href="#sec_9_5">Section 9.5</a>)?

<a id="sec_9_7"></a>

## 9.7 Further Reading

<!-- library:further-reading ch09 -->

- Kleppmann, M. and Riccomini, C. *Designing Data-Intensive Applications*, 2nd ed. O’Reilly Media,
  2026. Replication, partitioning, consistency and stream processing.
- DAMA International. *DAMA-DMBOK: Data Management Body of Knowledge*. Technics Publications, 2nd edition, 2017. Data governance, quality, metadata and master data.
- Helland, P. “Life beyond Distributed Transactions: an Apostate’s Opinion.” Conference on Innovative Data Systems Research (CIDR), 2007. Entities, idempotence and consistency without distributed transactions.
- Dehghani, Z. *Data Mesh: Delivering Data-Driven Value at Scale*. O’Reilly Media, 2022. Domain-owned data products.
- Abadi, D. “Consistency Tradeoffs in Modern Distributed Database System Design.” *IEEE Computer* 45(2), 2012. PACELC; with Berenson et al. (1995), “A Critique of ANSI SQL Isolation Levels”.
- Ongaro, D. and Ousterhout, J. “In Search of an Understandable Consensus Algorithm.” USENIX Annual Technical Conference, 2014. Raft.
- Petrov, A. *Database Internals*. O’Reilly, 2019. Storage engines, replication and consensus inside distributed databases.
- Akidau, T., Chernyak, S. and Lax, R. *Streaming Systems*. O’Reilly, 2018. Event time, windows and correctness in stream processing.

<!-- /library -->

- Section 9.1 in the data trilogy: *Data Architecture Handbook*, [Section 1.3, Quality Attributes of Data Systems](https://github.com/cesarcastrocuba/handbook-data-architecture/blob/read/manuscript/chapters/ch01-data-architecture-foundations.md#sec-quality-attributes-data-systems).
- Section 9.2 in the data trilogy: *Data Architecture Handbook*, [Section 2.1, Conceptual, Logical and Physical Models](https://github.com/cesarcastrocuba/handbook-data-architecture/blob/read/manuscript/chapters/ch02-data-modeling.md#sec-conceptual-logical-physical) and [Section 3.5, A Decision Method](https://github.com/cesarcastrocuba/handbook-data-architecture/blob/read/manuscript/chapters/ch03-choosing-data-stores.md#sec-decision-method-stores) and [Section 4.1, Block, File and Object Storage](https://github.com/cesarcastrocuba/handbook-data-architecture/blob/read/manuscript/chapters/ch04-storage-architecture.md#sec-block-file-object-storage).
- Section 9.3 in the data trilogy: *Data Governance Handbook*, [Section 7.1, Quality Dimensions](https://github.com/cesarcastrocuba/handbook-data-governance/blob/read/manuscript/chapters/ch07-data-quality-management.md#sec-quality-dimensions) and [Section 9.1, Business and Technical Lineage](https://github.com/cesarcastrocuba/handbook-data-governance/blob/read/manuscript/chapters/ch09-lineage-provenance-and-traceability.md#sec-business-technical-lineage).
- Section 9.4 in the data trilogy: *Data Architecture Handbook*, [Section 10.1, Replication](https://github.com/cesarcastrocuba/handbook-data-architecture/blob/read/manuscript/chapters/ch10-distributed-data-systems.md#sec-replication) and [Section 10.3, Consistency Models and Consensus](https://github.com/cesarcastrocuba/handbook-data-architecture/blob/read/manuscript/chapters/ch10-distributed-data-systems.md#sec-consistency-models-consensus).

---

← [8. Architecture Frameworks, Methods and Standards](ch08-architecture-frameworks-methods-and-standards.md) · [Contents](../../README.md) · [10. Integration Architecture](ch10-integration-architecture.md) →
