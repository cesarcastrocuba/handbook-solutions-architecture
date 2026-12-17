← [Appendix G — Security Reference](appendix-g-security-reference.md) · [Contents](../../README.md) · [Appendix I — Anti-Pattern Catalog](appendix-i-anti-pattern-catalog.md) →

<a id="sec_app_h"></a>

# Appendix H — Pattern Catalog

This catalog locates the patterns discussed in the handbook. It is an index and not a recommendation: the section named for each pattern explains when it applies and what it costs.

<a id="sec_h_1"></a>

## H.1 Integration and Messaging

<a id="tbl-h-1"></a>



Table H.1: Patterns for integration and messaging

| Pattern | Problem it addresses | Section |
|:---|:---|:---|
| Request/response | The caller needs the outcome within a bounded time | <a href="../chapters/ch10-integration-architecture.md#sec_10_1_2">10.1.2</a> |
| Request-reply over messaging | A sender needs an answer without a synchronous call | <a href="../chapters/ch10-integration-architecture.md#sec_10_1_5">10.1.5</a> |
| Point-to-point channel | One owner must act on a message | <a href="../chapters/ch10-integration-architecture.md#sec_10_1_5">10.1.5</a> |
| Publish-subscribe | Any number of consumers need the same event | <a href="../chapters/ch10-integration-architecture.md#sec_10_1_5">10.1.5</a> |
| Competing consumers | Work must be shared across workers | <a href="../chapters/ch10-integration-architecture.md#sec_10_1_4">10.1.4</a> |
| Event notification | Consumers need to know that something happened | <a href="../chapters/ch10-integration-architecture.md#sec_10_1_5">10.1.5</a> |
| Event-carried state transfer | Consumers need data without calling the owner | <a href="../chapters/ch10-integration-architecture.md#sec_10_1_5">10.1.5</a> |
| Event streaming with replay | Consumers need an ordered and replayable history | <a href="../chapters/ch10-integration-architecture.md#sec_10_1_6">10.1.6</a> |
| Batch and file transfer | Volume or partner constraints rule out online calls | <a href="../chapters/ch10-integration-architecture.md#sec_10_1_7">10.1.7</a> |
| Webhook | A provider must notify a consumer of a change | <a href="../chapters/ch10-integration-architecture.md#sec_10_1_8">10.1.8</a> |
| Transactional outbox | A state change and its event must not diverge | <a href="../chapters/ch10-integration-architecture.md#sec_10_3_1">10.3.1</a> |
| Idempotent consumer | Delivery can repeat a message | <a href="../chapters/ch10-integration-architecture.md#sec_10_3_2">10.3.2</a> |
| Retry with backoff | Transient failures should not reach the caller | <a href="../chapters/ch10-integration-architecture.md#sec_10_4_1">10.4.1</a> |
| Circuit breaker | Persistent failure of a dependency should stop further calls | <a href="../chapters/ch10-integration-architecture.md#sec_10_4_1">10.4.1</a> |
| Backpressure | Producers can overwhelm consumers | <a href="../chapters/ch10-integration-architecture.md#sec_10_4_1">10.4.1</a> |
| Saga with compensation | A business transaction spans several owners | <a href="../chapters/ch10-integration-architecture.md#sec_10_4_3">10.4.3</a> |
| Dead-letter queue | Unprocessable messages must not block the flow | <a href="../chapters/ch10-integration-architecture.md#sec_10_4_4">10.4.4</a> |
| Reconciliation | Two systems may disagree after failures | <a href="../chapters/ch10-integration-architecture.md#sec_10_4_4">10.4.4</a> |
| Enterprise service bus | Many systems need shared mediation | <a href="../chapters/ch10-integration-architecture.md#sec_10_6_2">10.6.2</a> |
| Anti-corruption layer | A legacy model must not leak into a new design | <a href="../chapters/ch18-architecture-evolution-and-economics.md#sec_18_1_2">18.1.2</a> |



<a id="sec_h_2"></a>

## H.2 Application Structure and State

<a id="tbl-h-2"></a>



Table H.2: Patterns for application structure and state

| Pattern | Problem it addresses | Section |
|:---|:---|:---|
| Modular monolith | Modules need boundaries without distribution | <a href="../chapters/ch11-application-architecture.md#sec_11_1_2">11.1.2</a> |
| Microservices | Parts need independent release and scaling | <a href="../chapters/ch11-application-architecture.md#sec_11_1_2">11.1.2</a> |
| Layered architecture | Responsibilities need a simple separation | <a href="../chapters/ch11-application-architecture.md#sec_11_2_1">11.2.1</a> |
| Hexagonal architecture | The domain must not depend on infrastructure | <a href="../chapters/ch11-application-architecture.md#sec_11_2_1">11.2.1</a> |
| Clean architecture | Dependencies must point toward the domain | <a href="../chapters/ch11-application-architecture.md#sec_11_2_1">11.2.1</a> |
| CQRS | Reads and writes have different needs | <a href="../chapters/ch11-application-architecture.md#sec_11_3_1">11.3.1</a> |
| Durable workflow | A process waits or spans long periods | <a href="../chapters/ch11-application-architecture.md#sec_11_3_2">11.3.2</a> |
| Cache-aside | Frequent reads overload the store | <a href="../chapters/ch11-application-architecture.md#sec_11_3_3">11.3.3</a> |
| Read-through cache | Callers should not own loading logic | <a href="../chapters/ch11-application-architecture.md#sec_11_3_3">11.3.3</a> |
| Write-through cache | Reads must stay fresh after writes | <a href="../chapters/ch11-application-architecture.md#sec_11_3_3">11.3.3</a> |
| Write-behind cache | Writes must be acknowledged quickly | <a href="../chapters/ch11-application-architecture.md#sec_11_3_3">11.3.3</a> |
| Write-around cache | Rarely read writes should not occupy the cache | <a href="../chapters/ch11-application-architecture.md#sec_11_3_3">11.3.3</a> |
| Multi-level cache | Hot data needs a fast local tier and a shared tier | <a href="../chapters/ch11-application-architecture.md#sec_11_3_4">11.3.4</a> |
| Event sourcing | The full history of changes is a requirement | <a href="../chapters/ch11-application-architecture.md#sec_11_3_5">11.3.5</a> |
| Bulkhead | One failure must not exhaust shared resources | <a href="../chapters/ch11-application-architecture.md#sec_11_4_2">11.4.2</a> |
| Backend for frontend | Each client needs its own composition | <a href="../chapters/ch11-application-architecture.md#sec_11_6_2">11.6.2</a> |
| Micro-frontends | Teams must release parts of one interface independently | <a href="../chapters/ch11-application-architecture.md#sec_11_6_3">11.6.3</a> |



<a id="sec_h_3"></a>

## H.3 Tenancy and Fault Isolation

<a id="tbl-h-3"></a>



Table H.3: Patterns for tenancy and fault isolation

| Pattern | Problem it addresses | Section |
|:---|:---|:---|
| Silo tenancy | A tenant needs dedicated resources | <a href="../chapters/ch11-application-architecture.md#sec_11_7_1">11.7.1</a> |
| Pool tenancy | Tenants share resources to lower cost | <a href="../chapters/ch11-application-architecture.md#sec_11_7_1">11.7.1</a> |
| Bridge tenancy | Isolation needs differ by layer | <a href="../chapters/ch11-application-architecture.md#sec_11_7_1">11.7.1</a> |
| Deployment stamp | Groups of tenants need independent copies of the stack | <a href="../chapters/ch11-application-architecture.md#sec_11_7_1">11.7.1</a> |
| Cell-based architecture | Failures must be contained to a subset of customers | <a href="../chapters/ch12-infrastructure-and-cloud-architecture.md#sec_12_4_1">12.4.1</a> |



<a id="sec_h_4"></a>

## H.4 Infrastructure and Runtime

<a id="tbl-h-4"></a>



Table H.4: Patterns for infrastructure and runtime

| Pattern | Problem it addresses | Section |
|:---|:---|:---|
| Backup and restore | Recovery can tolerate hours of interruption | <a href="../chapters/ch12-infrastructure-and-cloud-architecture.md#sec_12_4_2">12.4.2</a> |
| Pilot light | Recovery needs a minimal running core | <a href="../chapters/ch12-infrastructure-and-cloud-architecture.md#sec_12_4_2">12.4.2</a> |
| Warm standby | Recovery needs a scaled-down running copy | <a href="../chapters/ch12-infrastructure-and-cloud-architecture.md#sec_12_4_2">12.4.2</a> |
| Active-active | Several regions must serve traffic together | <a href="../chapters/ch12-infrastructure-and-cloud-architecture.md#sec_12_4_2">12.4.2</a> |
| Infrastructure as code | Environments must be reproducible and reviewable | <a href="../chapters/ch12-infrastructure-and-cloud-architecture.md#sec_12_5_1">12.5.1</a> |
| Load balancer | Traffic must be spread among healthy instances | <a href="../chapters/ch12-infrastructure-and-cloud-architecture.md#sec_12_2_3">12.2.3</a> |
| Reverse proxy | Servers need a controlled entry point | <a href="../chapters/ch12-infrastructure-and-cloud-architecture.md#sec_12_2_3">12.2.3</a> |
| API gateway | APIs need policy per consumer | <a href="../chapters/ch12-infrastructure-and-cloud-architecture.md#sec_12_2_3">12.2.3</a> |
| Service mesh | Service-to-service controls must be uniform | <a href="../chapters/ch12-infrastructure-and-cloud-architecture.md#sec_12_3_3">12.3.3</a> |
| GitOps | Runtime state must follow a reviewed record | <a href="../chapters/ch12-infrastructure-and-cloud-architecture.md#sec_12_3_4">12.3.4</a> |
| Store and forward | Devices or sites lose connectivity | <a href="../chapters/ch12-infrastructure-and-cloud-architecture.md#sec_12_6_2">12.6.2</a> |



<a id="sec_h_5"></a>

## H.5 Security and Data

<a id="tbl-h-5"></a>



Table H.5: Patterns for security and data

| Pattern | Problem it addresses | Section |
|:---|:---|:---|
| Crypto-shredding | Data must be made unreadable where it cannot be deleted | <a href="../chapters/ch09-data-architecture.md#sec_9_2_5">9.2.5</a> |
| Data product | Several consumers need governed analytical data | <a href="../chapters/ch09-data-architecture.md#sec_9_2_6">9.2.6</a> |
| Least privilege | Access must be limited to what is needed | <a href="../chapters/ch13-security-architecture.md#sec_13_3_1">13.3.1</a> |
| Zero Trust | Network location must not imply trust | <a href="../chapters/ch13-security-architecture.md#sec_13_4_1">13.4.1</a> |



<a id="sec_h_6"></a>

## H.6 Delivery and Evolution

<a id="tbl-h-6"></a>



Table H.6: Patterns for delivery and evolution

| Pattern | Problem it addresses | Section |
|:---|:---|:---|
| Canary release | A change must reach a small audience first | <a href="../chapters/ch15-deployment-and-operations.md#sec_15_1_2">15.1.2</a> |
| Blue-green deployment | Cut-over must be immediate and reversible | <a href="../chapters/ch15-deployment-and-operations.md#sec_15_1_2">15.1.2</a> |
| Trunk-based development | Long-lived branches delay integration | <a href="../chapters/ch15-deployment-and-operations.md#sec_15_1_3">15.1.3</a> |
| Expand-migrate-contract | A schema must change without downtime | <a href="../chapters/ch15-deployment-and-operations.md#sec_15_2_2">15.2.2</a> |
| Feature flag | Deployment and release need to be separated | <a href="../chapters/ch15-deployment-and-operations.md#sec_15_2_3">15.2.3</a> |
| Strangler Fig | A legacy system must be replaced in slices | <a href="../chapters/ch18-architecture-evolution-and-economics.md#sec_18_1_2">18.1.2</a> |
| Consumer-driven contract testing | Providers must not break consumers without a shared environment | <a href="../chapters/ch16-testing-and-quality-verification.md#sec_16_1_2">16.1.2</a> |
| Architecture fitness function | An architectural property must keep holding on every change | <a href="../chapters/ch06-architecture-evaluation.md#sec_6_3_1">6.3.1</a> |
| Architecture test | The built structure must not drift from the intended dependencies and boundaries | <a href="../chapters/ch16-testing-and-quality-verification.md#sec_16_3_5">16.3.5</a> |
| Walking skeleton | The end-to-end path must be proven before the parts are built out | <a href="../chapters/ch06-architecture-evaluation.md#sec_6_3_2">6.3.2</a> |
| Docs as code | Documentation must change with the system it describes | <a href="../chapters/ch05-architecture-documentation.md#sec_5_3_3">5.3.3</a> |



<a id="sec_h_7"></a>

## H.7 Platform

<a id="tbl-h-7"></a>



Table H.7: Patterns for platform

| Pattern | Problem it addresses | Section |
|:---|:---|:---|
| Golden path | Teams repeat the same setup work and meet standards unevenly | <a href="../chapters/ch17-platform-architecture.md#sec_17_4_3">17.4.3</a> |
| Service catalog | Ownership and dependencies of components are unknown during incidents and audits | <a href="../chapters/ch17-platform-architecture.md#sec_17_4_2">17.4.2</a> |
| Capability contract | Consumers infer a platform capability’s guarantees from experience | <a href="../chapters/ch17-platform-architecture.md#sec_17_5_2">17.5.2</a> |
| Escape hatch | An abstraction cannot serve an unusual requirement | <a href="../chapters/ch17-platform-architecture.md#sec_17_5_1">17.5.1</a> |
| Policy as code | Rules in documents are applied unevenly and checked late | <a href="../chapters/ch17-platform-architecture.md#sec_17_7_1">17.7.1</a> |
| Ring-based platform rollout | A platform change can break every tenant at once | <a href="../chapters/ch17-platform-architecture.md#sec_17_8_2">17.8.2</a> |
| Static stability | A control-plane outage must not stop running workloads | <a href="../chapters/ch17-platform-architecture.md#sec_17_8_1">17.8.1</a> |



<a id="sec_h_8"></a>

## H.8 AI Systems

<a id="tbl-h-8"></a>



Table H.8: Patterns for AI systems

| Pattern | Problem it addresses | Section |
|:---|:---|:---|
| Retrieval-augmented generation | A model must answer from governed sources | <a href="../chapters/ch19-ai-and-machine-learning-architecture.md#sec_19_3">19.3</a> |
| Agent loop | The steps of a task cannot be known in advance | <a href="../chapters/ch19-ai-and-machine-learning-architecture.md#sec_19_8_1">19.8.1</a> |
| Tool gateway | Agent actions need enforcement outside the model | <a href="../chapters/ch19-ai-and-machine-learning-architecture.md#sec_19_8_2">19.8.2</a> |
| Supervisor agent | Several agents need one place for policy and tracing | <a href="../chapters/ch19-ai-and-machine-learning-architecture.md#sec_19_8_3">19.8.3</a> |
| Human approval gate | High-impact actions need accountable authorization | <a href="../chapters/ch19-ai-and-machine-learning-architecture.md#sec_19_8_4">19.8.4</a> |

---

← [Appendix G — Security Reference](appendix-g-security-reference.md) · [Contents](../../README.md) · [Appendix I — Anti-Pattern Catalog](appendix-i-anti-pattern-catalog.md) →
