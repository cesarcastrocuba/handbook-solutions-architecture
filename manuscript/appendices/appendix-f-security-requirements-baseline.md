← [Appendix E — Cross-Artifact Consistency Matrix](appendix-e-cross-artifact-consistency-matrix.md) · [Contents](../../README.md) · [Appendix G — Security Reference](appendix-g-security-reference.md) →

<a id="sec_app_f"></a>

# Appendix F — Security Requirements Baseline

This baseline consolidates security requirements that enterprise customers commonly place on suppliers and that organizations apply to their own solutions. Use it in two directions: to assess a supplier or SaaS product, and to check that a solution offered to customers can meet typical contractual expectations. Requirements are generalized; actual contracts may be stricter. Each row names the architecture evidence that demonstrates the requirement and the main reference. Frequencies such as “annually” are common contractual defaults, not universal requirements: apply the interval the contract, regulation or risk assessment sets. The coverage map in <a href="#sec_f_1">F.1</a> links each baseline table to the handbook sections, and the editions cited are listed at the end (<a href="#sec_f_10">F.10</a>). Each section holds one table with the same number: the access-control section (<a href="#sec_f_4">F.4</a>), for example, contains <a href="#tbl-f-4">Table F.4</a>.

<a id="sec_f_1"></a>

## F.1 Coverage Map

This map links each baseline table to the handbook sections that explain it. Individual rows inherit the pointers for their table; the Reference column takes precedence when it names a more specific section or standard. The pointers are navigation aids, not evidence that a requirement is satisfied.

<a id="tbl-f-1"></a>



Table F.1: Coverage map: baseline tables and handbook sections

| Table | Scope | Where covered |
|:---|:---|:---|
| <a href="#tbl-f-2">F.2</a> | Governance, assurance and audit | <a href="../chapters/ch04-architecture-governance.md#sec_4_1_2">4.1.2</a>, <a href="../chapters/ch04-architecture-governance.md#sec_4_9">4.9</a>, <a href="../chapters/ch13-security-architecture.md#sec_13_1_2">13.1.2</a>, <a href="../chapters/ch13-security-architecture.md#sec_13_7_2">13.7.2</a>, <a href="../chapters/ch13-security-architecture.md#sec_13_8_2">13.8.2</a> |
| <a href="#tbl-f-3">F.3</a> | Third parties and personnel | <a href="../chapters/ch13-security-architecture.md#sec_13_2_6">13.2.6</a>, <a href="../chapters/ch13-security-architecture.md#sec_13_8">13.8</a> |
| <a href="#tbl-f-4">F.4</a> | Access control and identity | <a href="../chapters/ch13-security-architecture.md#sec_13_2_1">13.2.1</a>–<a href="../chapters/ch13-security-architecture.md#sec_13_2_6">13.2.6</a>, <a href="../chapters/ch13-security-architecture.md#sec_13_3">13.3</a>, <a href="../chapters/ch13-security-architecture.md#sec_13_4_4">13.4.4</a> |
| <a href="#tbl-f-5">F.5</a> | System security | <a href="../chapters/ch13-security-architecture.md#sec_13_4_4">13.4.4</a>, <a href="../chapters/ch13-security-architecture.md#sec_13_5_3">13.5.3</a>, <a href="../chapters/ch13-security-architecture.md#sec_13_5_7">13.5.7</a>, <a href="../chapters/ch13-security-architecture.md#sec_13_6">13.6</a>, <a href="../chapters/ch13-security-architecture.md#sec_13_6_4">13.6.4</a> |
| <a href="#tbl-f-6">F.6</a> | Data protection | <a href="../chapters/ch09-data-architecture.md#sec_9_2_4">9.2.4</a>, <a href="../chapters/ch13-security-architecture.md#sec_13_4_2">13.4.2</a>, <a href="../chapters/ch13-security-architecture.md#sec_13_4_3">13.4.3</a>, <a href="../chapters/ch13-security-architecture.md#sec_13_4_5">13.4.5</a>, <a href="../chapters/ch13-security-architecture.md#sec_13_9">13.9</a> |
| <a href="#tbl-f-7">F.7</a> | Application security | <a href="../chapters/ch13-security-architecture.md#sec_13_1_1">13.1.1</a>, <a href="../chapters/ch13-security-architecture.md#sec_13_5_1">13.5.1</a>–<a href="../chapters/ch13-security-architecture.md#sec_13_5_6">13.5.6</a> |
| <a href="#tbl-f-8">F.8</a> | Cloud services | <a href="../chapters/ch12-infrastructure-and-cloud-architecture.md#sec_12_1_1">12.1.1</a>, <a href="../chapters/ch12-infrastructure-and-cloud-architecture.md#sec_12_1_4">12.1.4</a>, <a href="../chapters/ch12-infrastructure-and-cloud-architecture.md#sec_12_7">12.7</a>, <a href="../chapters/ch13-security-architecture.md#sec_13_2_1">13.2.1</a>, <a href="../chapters/ch13-security-architecture.md#sec_13_2_3">13.2.3</a>, <a href="../chapters/ch13-security-architecture.md#sec_13_4_6">13.4.6</a>, <a href="../chapters/ch13-security-architecture.md#sec_13_7_2">13.7.2</a>, <a href="../chapters/ch13-security-architecture.md#sec_13_8">13.8</a> |
| <a href="#tbl-f-9">F.9</a> | Business continuity and incident management | <a href="../chapters/ch12-infrastructure-and-cloud-architecture.md#sec_12_4_2">12.4.2</a>, <a href="../chapters/ch12-infrastructure-and-cloud-architecture.md#sec_12_4_3">12.4.3</a>, <a href="../chapters/ch13-security-architecture.md#sec_13_4_6">13.4.6</a>, <a href="../chapters/ch13-security-architecture.md#sec_13_7_1">13.7.1</a>, <a href="../chapters/ch13-security-architecture.md#sec_13_7_3">13.7.3</a>, <a href="../chapters/ch14-observability-reliability-and-sre.md#sec_14_3">14.3</a> |



<a id="sec_f_2"></a>

## F.2 Governance, Assurance and Audit

<a id="tbl-f-2"></a>



Table F.2: Governance, assurance and audit requirements

| Requirement | Architecture evidence | Reference |
|:---|:---|:---|
| Maintain a security program aligned with recognized standards, owned by an accountable security leader and reviewed annually | Program documentation; named accountable owner | <span data-source="iso-iec-27001">ISO/IEC 27001:2022</span>; <span data-source="nist-csf-2">NIST CSF 2.0</span> |
| Assess risks to customer data and systems at least annually | Risk assessment with treatment plan | ISO/IEC 27001:2022 |
| Provide independent assurance for restricted data | SOC 1 Type II report (financial-reporting controls) or SOC 2 Type II report (an attestation that controls operated over a period), or ISO/IEC 27001:2022 certification (of the management system) whose scope includes the service; these are not equivalent, and a customer may require one specifically | AICPA Trust Services Criteria; ISO/IEC 27001:2022 |
| Provide <span data-source="pci-dss-4-0-1">PCI DSS</span> evidence when handling cardholder data | Attestation of Compliance and responsibility matrix | PCI DSS v4.0.1 |
| Permit audits and share relevant audit findings | Audit clause; evidence repository; control matrix | Contract; <a href="../chapters/ch04-architecture-governance.md#sec_4_9">4.9</a> |
| Keep a tamper-evident audit trail of privileged actions and access to customer data | Audit-event catalog; protected audit store | <a href="../chapters/ch13-security-architecture.md#sec_13_7_2">13.7.2</a> |



<a id="sec_f_3"></a>

## F.3 Third Parties and Personnel

<a id="tbl-f-3"></a>



Table F.3: Third-party and personnel requirements

| Requirement | Architecture evidence | Reference |
|:---|:---|:---|
| Assess and monitor material subcontractors annually; disclose subprocessors | Supplier register with risk tier and review dates | <span data-source="iso-iec-27001">ISO/IEC 27001:2022</span>; <a href="../chapters/ch13-security-architecture.md#sec_13_8">13.8</a> |
| Train personnel with data or system access in security annually | Training records | ISO/IEC 27001:2022 |
| Screen personnel before granting access | Background-check records, subject to local law | ISO/IEC 27001:2022 |



<a id="sec_f_4"></a>

## F.4 Access Control and Identity

<a id="tbl-f-4"></a>



Table F.4: Access control and identity requirements

| Requirement | Architecture evidence | Reference |
|:---|:---|:---|
| Use strong authentication, with MFA for all remote and privileged access | IdP policy; MFA coverage report | <span data-source="nist-sp-800-63-4">NIST SP 800-63-4</span> (2025); <a href="../chapters/ch13-security-architecture.md#sec_13_2_2">13.2.2</a> |
| Grant access on business need; review periodically; revoke promptly | Access-review records; automated deprovisioning | <a href="../chapters/ch13-security-architecture.md#sec_13_2_1">13.2.1</a>; <a href="../chapters/ch13-security-architecture.md#sec_13_3">13.3</a> |
| Protect remote connections with encryption and network access control | VPN or zero-trust access design | <span data-source="nist-sp-800-207">NIST SP 800-207</span>; <a href="../chapters/ch13-security-architecture.md#sec_13_4_1">13.4.1</a> |
| Control mobile access to data with mobile device and application management | Mobile device and application management policy | Organizational policy |
| Support customer SSO (<span data-source="saml-2-0">SAML 2.0</span> or <span data-source="openid-connect-core">OIDC</span>) for cloud services | SSO configuration per tenant; <span data-source="scim-2-0">SCIM</span> provisioning | <a href="../chapters/ch13-security-architecture.md#sec_13_2_3">13.2.3</a> |
| Secure programmatic access with tokens or certificates that are rotated regularly | Workload identity design; rotation evidence | <a href="../chapters/ch13-security-architecture.md#sec_13_2_5">13.2.5</a> |



<a id="sec_f_5"></a>

## F.5 System Security

<a id="tbl-f-5"></a>



Table F.5: System security requirements

| Requirement | Architecture evidence | Reference |
|:---|:---|:---|
| Apply a formal change control process | Change records and approval model | <a href="../chapters/ch15-deployment-and-operations.md#sec_15_4">15.4</a> |
| Use anti-malware or endpoint detection and response, firewalls and intrusion detection or prevention | Control inventory per environment | <span data-source="nist-sp-800-53r5">NIST SP 800-53</span> Rev. 5 (2020) |
| Harden and securely configure systems | Configuration baselines; configuration scanning | <span data-source="cis-benchmarks">CIS Benchmarks</span>; <a href="../chapters/ch13-security-architecture.md#sec_13_5_3">13.5.3</a> |
| Scan for vulnerabilities periodically and remediate by criticality | Vulnerability register; remediation metrics | <a href="../chapters/ch13-security-architecture.md#sec_13_6">13.6</a> |
| Patch firmware, operating systems, middleware and applications | Patch policy with risk-based timelines | <a href="../chapters/ch13-security-architecture.md#sec_13_6_3">13.6.3</a> |
| Penetration-test externally accessible systems at least annually | Test report and retest | <a href="../chapters/ch13-security-architecture.md#sec_13_5_5">13.5.5</a> |
| Log, monitor and respond to security events continuously | Monitoring design; on-call coverage | <a href="../chapters/ch13-security-architecture.md#sec_13_7_1">13.7.1</a> |



<a id="sec_f_6"></a>

## F.6 Data Protection

<a id="tbl-f-6"></a>



Table F.6: Data protection requirements

| Requirement | Architecture evidence | Reference |
|:---|:---|:---|
| Segregate customer data from other customers and environments | Tenancy and environment design | <a href="../chapters/ch13-security-architecture.md#sec_13_4_3">13.4.3</a> |
| Encrypt data in transit (TLS 1.2 minimum, 1.3 preferred) and restricted data at rest, including backups | Encryption design; configuration evidence | <a href="../chapters/ch13-security-architecture.md#sec_13_4_2">13.4.2</a> |
| Protect encryption keys against unauthorized access and loss | Key-management design; key-access audit | <a href="../chapters/ch13-security-architecture.md#sec_13_4_2">13.4.2</a> |
| Separate production from test and development; use masked or synthetic test data | Environment design; data-masking procedure | <a href="../chapters/ch13-security-architecture.md#sec_13_4_3">13.4.3</a> |
| Log access to customer data and retain logs (commonly at least one year) | Logging design and retention configuration | <a href="../chapters/ch09-data-architecture.md#sec_9_2_4">9.2.4</a>, <a href="../chapters/ch13-security-architecture.md#sec_13_7_2">13.7.2</a> |
| Prohibit restricted data on removable media and unapproved cloud services | Data-loss prevention and policy controls | Organizational policy |
| Back up data to meet agreed RTO and RPO | Backup design; restore test results | <a href="../chapters/ch01-architecture-requirements.md#sec_1_2_10">1.2.10</a>; <a href="../chapters/ch12-infrastructure-and-cloud-architecture.md#sec_12_4">12.4</a> |
| Return or securely destroy data at contract end, with a certificate of destruction | Data export capability; sanitization procedure | <span data-source="nist-sp-800-88r2">NIST SP 800-88</span> Rev. 2 (2025) |
| Assess privacy risk before high-risk processing goes live | DPIA with mitigations and a residual-risk owner | <span data-source="eu-regulation-2016-679">GDPR</span> Article 35; <a href="../chapters/ch13-security-architecture.md#sec_13_9_2">13.9.2</a> |
| Fulfill data-subject requests within statutory deadlines | Subject-data locator, export and erasure procedures; request log | GDPR Articles 15–22; <a href="../chapters/ch13-security-architecture.md#sec_13_9_3">13.9.3</a> |
| Disclose data locations and subprocessors; use a lawful mechanism for cross-border transfers | Data-flow map; transfer register | GDPR Chapter V; <a href="../chapters/ch13-security-architecture.md#sec_13_9_5">13.9.5</a> |



<a id="sec_f_7"></a>

## F.7 Application Security

<a id="tbl-f-7"></a>



Table F.7: Application security requirements

| Requirement | Architecture evidence | Reference |
|:---|:---|:---|
| Train developers in secure development; follow secure coding standards | Training records; coding standards | OWASP; SEI CERT |
| Meet an agreed OWASP <span data-source="owasp-2025-application-security-verification">ASVS</span> level for applications handling customer data | ASVS level in requirements; verification coverage report | OWASP ASVS 5.0.0 (2025); <a href="../chapters/ch13-security-architecture.md#sec_13_5_2">13.5.2</a> |
| Threat-model applications and systems | Threat models per release | <a href="../chapters/ch13-security-architecture.md#sec_13_1_1">13.1.1</a> |
| Perform static source code analysis | SAST results in the pipeline | <a href="../chapters/ch13-security-architecture.md#sec_13_5_3">13.5.3</a> |
| Perform software composition analysis | SCA results; SBOM | <a href="../chapters/ch13-security-architecture.md#sec_13_5_3">13.5.3</a>; <a href="../chapters/ch13-security-architecture.md#sec_13_5_6">13.5.6</a> |
| Perform authenticated dynamic web application security scans | Authenticated DAST reports | <a href="../chapters/ch13-security-architecture.md#sec_13_5_4">13.5.4</a> |
| Perform penetration tests | Penetration-test report with retest | <a href="../chapters/ch13-security-architecture.md#sec_13_5_5">13.5.5</a> |
| Notify customers of vulnerabilities with their <span data-source="cvss-4-0">CVSS</span> rating | Disclosure procedure; advisories with vector strings | <a href="../chapters/ch13-security-architecture.md#sec_13_6">13.6</a> |



<a id="sec_f_8"></a>

## F.8 Cloud Services

<a id="tbl-f-8"></a>



Table F.8: Cloud service requirements

| Requirement | Architecture evidence | Reference |
|:---|:---|:---|
| Document the shared responsibility model and recommended secure configuration | Customer-facing security documentation | <a href="../chapters/ch12-infrastructure-and-cloud-architecture.md#sec_ch_12">Chapter 12</a> |
| Integrate with the customer’s SSO | <span data-source="saml-2-0">SAML 2.0</span> or <span data-source="openid-connect-core">OIDC</span> support | <a href="../chapters/ch13-security-architecture.md#sec_13_2_3">13.2.3</a> |
| Maintain an inventory of cloud identities and account or tenant mappings | Cloud identity inventory; account and tenant map | <a href="../chapters/ch13-security-architecture.md#sec_13_2_1">13.2.1</a>; <a href="../chapters/ch12-infrastructure-and-cloud-architecture.md#sec_12_1_1">12.1.1</a> |
| Provide access logs to the customer in real time or near real time | Log export or streaming interface | <a href="../chapters/ch13-security-architecture.md#sec_13_7_2">13.7.2</a> |
| Delete personal data when no longer required; export all customer data at contract end | Deletion and export capabilities | <a href="../chapters/ch09-data-architecture.md#sec_9_2_4">9.2.4</a>; <a href="../chapters/ch13-security-architecture.md#sec_13_9">13.9</a> |



<a id="sec_f_9"></a>

## F.9 Business Continuity and Incident Management

<a id="tbl-f-9"></a>



Table F.9: Business continuity and incident management requirements

| Requirement | Architecture evidence | Reference |
|:---|:---|:---|
| Maintain BCP and DRP, updated and tested at least annually | Plans and exercise reports | <span data-source="iso-22301">ISO 22301:2019</span>; <a href="../chapters/ch12-infrastructure-and-cloud-architecture.md#sec_12_4_3">12.4.3</a> |
| Document RTO and RPO in the service agreement | Service agreement; recovery design | <a href="../chapters/ch01-architecture-requirements.md#sec_1_2_10">1.2.10</a> |
| Report security incidents affecting the customer within the agreed deadline (commonly 24–48 hours) | Incident procedure with notification step | <a href="../chapters/ch13-security-architecture.md#sec_13_7_3">13.7.3</a> |
| Provide a security contact and deliver a corrective plan after an incident | Contact register; post-incident action plan | <a href="../chapters/ch13-security-architecture.md#sec_13_7_3">13.7.3</a>, <a href="../chapters/ch14-observability-reliability-and-sre.md#sec_14_5_2">14.5.2</a> |
| Restrict physical access to systems and media | Facility controls, or provider attestation for cloud | <span data-source="iso-iec-27001">ISO/IEC 27001:2022</span> |



<a id="sec_f_10"></a>

## F.10 Standards Editions

Editions cited in this handbook, checked at the review date. Confirm the edition required by the contract, regulation or certification scheme before relying on a clause; a newer edition is not automatically the contractual one.

<a id="tbl-f-10"></a>



Table F.10: Standards editions cited

| Standard | Edition cited | Where used |
|:---|:---|:---|
| <span data-source="iso-iec-27001">ISO/IEC 27001</span> | 2022, including Amendment 1:2024 | <a href="../chapters/ch13-security-architecture.md#sec_13_1_2">13.1.2</a>, <a href="../chapters/ch13-security-architecture.md#sec_13_8_2">13.8.2</a>, <a href="#sec_f_2">F.2</a>, <a href="../chapters/ch08-architecture-frameworks-methods-and-standards.md#sec_8_4_2">8.4.2</a> |
| ISO/IEC 27002 | 2022 | <a href="../chapters/ch13-security-architecture.md#sec_13_1_2">13.1.2</a>, <a href="../chapters/ch08-architecture-frameworks-methods-and-standards.md#sec_8_4_2">8.4.2</a> |
| ISO/IEC 27017 | 2026 | <a href="../chapters/ch08-architecture-frameworks-methods-and-standards.md#sec_8_4_2">8.4.2</a> |
| ISO/IEC 27018 | 2025 | <a href="../chapters/ch08-architecture-frameworks-methods-and-standards.md#sec_8_4_2">8.4.2</a> |
| <span data-source="iso-22301">ISO 22301</span> | 2019 | <a href="../chapters/ch12-infrastructure-and-cloud-architecture.md#sec_12_4_3">12.4.3</a>, <a href="#sec_f_9">F.9</a>, <a href="../chapters/ch08-architecture-frameworks-methods-and-standards.md#sec_8_4_2">8.4.2</a> |
| <span data-source="nist-csf-2">NIST Cybersecurity Framework</span> | 2.0 (2024) | <a href="../chapters/ch13-security-architecture.md#sec_13_1_2">13.1.2</a>, <a href="#sec_f_2">F.2</a>, <a href="../chapters/ch08-architecture-frameworks-methods-and-standards.md#sec_8_4_2">8.4.2</a> |
| <span data-source="nist-sp-800-53r5">NIST SP 800-53</span> | Rev. 5 (2020) | <a href="../chapters/ch13-security-architecture.md#sec_13_1_2">13.1.2</a>, <a href="#sec_f_5">F.5</a>, <a href="../chapters/ch08-architecture-frameworks-methods-and-standards.md#sec_8_4_2">8.4.2</a> |
| <span data-source="nist-sp-800-63-4">NIST SP 800-63-4</span> | 2025 | <a href="../chapters/ch13-security-architecture.md#sec_13_2_2">13.2.2</a>, <a href="#sec_f_4">F.4</a> |
| <span data-source="nist-sp-800-88r2">NIST SP 800-88</span> | Rev. 2 (2025) | <a href="../chapters/ch13-security-architecture.md#sec_13_4_6">13.4.6</a>, <a href="#sec_f_6">F.6</a> |
| <span data-source="nist-sp-800-207">NIST SP 800-207</span> | 2020 | <a href="../chapters/ch13-security-architecture.md#sec_13_4_1">13.4.1</a>, <a href="#sec_f_4">F.4</a> |
| <span data-source="nist-2022-secure-software-development">NIST SP 800-218</span> | 2022 | <a href="../chapters/ch13-security-architecture.md#sec_13_5_1">13.5.1</a>, <a href="../chapters/ch08-architecture-frameworks-methods-and-standards.md#sec_8_4_2">8.4.2</a> |
| OWASP <span data-source="owasp-2025-application-security-verification">ASVS</span> | 5.0.0 (2025) | <a href="../chapters/ch13-security-architecture.md#sec_13_5_2">13.5.2</a>, <a href="#sec_f_7">F.7</a>, <a href="appendix-g-security-reference.md#sec_g_3">G.3</a> |
| <span data-source="owasp-top-10-2025">OWASP Top 10</span> | 2025 | <a href="../chapters/ch13-security-architecture.md#sec_13_5_1">13.5.1</a>, <a href="appendix-g-security-reference.md#sec_g_3">G.3</a> |
| <span data-source="owasp-api-security-top-10-2023">OWASP API Security Top 10</span> | 2023 | <a href="../chapters/ch13-security-architecture.md#sec_13_5_1">13.5.1</a>, <a href="appendix-g-security-reference.md#sec_g_3">G.3</a> |
| <span data-source="pci-dss-4-0-1">PCI DSS</span> | v4.0.1 | <a href="../chapters/ch13-security-architecture.md#sec_13_8_2">13.8.2</a>, <a href="#sec_f_2">F.2</a>, <a href="../chapters/ch08-architecture-frameworks-methods-and-standards.md#sec_8_4_2">8.4.2</a> |
| <span data-source="cvss-4-0">CVSS</span> | v4.0 (2023) | <a href="../chapters/ch13-security-architecture.md#sec_13_6_1">13.6.1</a>, <a href="appendix-g-security-reference.md#sec_g_5">G.5</a> |
| AICPA Trust Services Criteria | 2017, with revised points of focus 2022 | <a href="../chapters/ch13-security-architecture.md#sec_13_8_2">13.8.2</a>, <a href="#sec_f_2">F.2</a> |
| <span data-source="cis-benchmarks">CIS Benchmarks</span> | Living document; record the benchmark name and version used | <a href="../chapters/ch13-security-architecture.md#sec_13_5_3">13.5.3</a>, <a href="../chapters/ch13-security-architecture.md#sec_13_5_7">13.5.7</a>, <a href="#sec_f_5">F.5</a> |
| GDPR | <span data-source="eu-regulation-2016-679">Regulation (EU) 2016/679</span> | <a href="../chapters/ch13-security-architecture.md#sec_13_7_1">13.7.1</a>, <a href="../chapters/ch13-security-architecture.md#sec_13_7_3">13.7.3</a>, <a href="../chapters/ch13-security-architecture.md#sec_13_9">13.9</a>, <a href="../chapters/ch08-architecture-frameworks-methods-and-standards.md#sec_8_4_1">8.4.1</a> |
| NIS2 | <span data-source="eu-directive-2022-2555">Directive (EU) 2022/2555</span> | <a href="../chapters/ch13-security-architecture.md#sec_13_7_1">13.7.1</a>, <a href="../chapters/ch13-security-architecture.md#sec_13_7_3">13.7.3</a>, <a href="../chapters/ch08-architecture-frameworks-methods-and-standards.md#sec_8_4_1">8.4.1</a> |
| DORA | <span data-source="eu-regulation-2022-2554">Regulation (EU) 2022/2554</span> | <a href="../chapters/ch13-security-architecture.md#sec_13_7_3">13.7.3</a>, <a href="../chapters/ch18-architecture-evolution-and-economics.md#sec_18_2_4">18.2.4</a>, <a href="../chapters/ch08-architecture-frameworks-methods-and-standards.md#sec_8_4_1">8.4.1</a> |

---

← [Appendix E — Cross-Artifact Consistency Matrix](appendix-e-cross-artifact-consistency-matrix.md) · [Contents](../../README.md) · [Appendix G — Security Reference](appendix-g-security-reference.md) →
