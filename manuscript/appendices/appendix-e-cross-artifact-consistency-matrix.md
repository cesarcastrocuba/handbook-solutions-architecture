← [Appendix D — Architecture Assurance Checklist](appendix-d-architecture-assurance-checklist.md) · [Contents](../../README.md) · [Appendix F — Security Requirements Baseline](appendix-f-security-requirements-baseline.md) →

<a id="sec_app_e"></a>

# Appendix E — Cross-Artifact Consistency Matrix

<a id="tbl-e-1"></a>



Table E.1: Cross-artifact consistency matrix

| Concern | Authoritative artifact | Dependent evidence | Consistency check |
|:---|:---|:---|:---|
| Business outcome | PRD | HLD, acceptance tests | Same capability and measurable outcome |
| Quality attribute | Requirements register / quality scenarios | ADR, test plan, SLO | Same threshold, scope and measurement |
| External interface | ICD | OpenAPI/AsyncAPI, contract tests | Same schema, authentication, errors, timeouts and ownership |
| Architecture choice | ADR | HLD, deployment view, tests | Same selected option and consequences |
| Data ownership | Data model / data contract | ICD, migration plan, lineage | Same owner, retention and versioning |
| Operations | Runbook / DR plan | SLO, drills, incident records | Same recovery assumptions as observed evidence |
| Current solution architecture | SAD | Change HLDs, deployment inventory, interface and data views | System version, names, responsibilities and implemented boundaries agree; proposed and retiring states are identified; accepted changes update the SAD |
| Lifecycle cost baseline | TCO | Business case, technology recommendation, budget and cost reports | Same horizon, workload, service scope, <span data-source="iso-4217">ISO 4217</span> currency codes and price basis; NPV and ROI use explicit assumptions; parallel running and exit are included |
| Safe transition | Migration and Transition Plan | Cutover rehearsal, data reconciliation, rollback or recovery-forward results, decommissioning record | Transition states and authoritative writers agree; cutover thresholds and reversal limits are tested; accepted writes are preserved; retirement criteria are met |
| Production readiness decision | Production Readiness Review | Criterion-level tests, condition-closure evidence, service and risk sign-offs, release approval | Evidence matches the assessed version and scope; mandatory conditions are closed; authorized acceptors own residual risk; readiness is distinct from change authorization |
| Capability continuity and recovery | Continuity and Recovery Plan | Restore and failover exercises, runbooks, dependency inventory and reconciliation results | RTO/RPO and minimum service follow approved business impact; dependencies and procedures match the strategy; observed restoration, data loss and integrity meet the objectives or have an explicit disposition |



**Rules.**

<div class="rc2-list-group">

1.  *Requirement → decision → test.* Every measurable quality scenario identifies the decision that supports it and the test that validates it under the specified workload and failure conditions.
2.  *Contract → implementation.* The ICD is authoritative for ownership, semantics, timeouts, retry eligibility, versioning and escalation; the machine-readable specification must agree. Conflicts are defects.
3.  *Event → consumer effect.* An outbox guarantees publication of committed events but may publish more than once; consumer deduplication is verified separately, including replay after a crash.
4.  *Resilience → operations.* SLOs, failover topology, backup schedule, RTO and RPO agree with runbooks and demonstrated recovery tests.
5.  *Decision → lifecycle.* An ADR cites the chosen option, rejected alternatives, acceptance evidence, owner and review trigger; the HLD, LLD and deployment views must not contradict it.

</div>

---

← [Appendix D — Architecture Assurance Checklist](appendix-d-architecture-assurance-checklist.md) · [Contents](../../README.md) · [Appendix F — Security Requirements Baseline](appendix-f-security-requirements-baseline.md) →
