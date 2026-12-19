# Compliance & Framework Mapping

Verified benchmark versions as of 2026:
- **CIS AWS Foundations Benchmark:** up to **v7.1.0** (note: AWS Security Hub CSPM supports up to **v5.0**)
- **CIS Microsoft Azure Foundations Benchmark:** up to **v7.0.0**

| Control Area | CIS AWS / Azure | NIST CSF 2.0 | MITRE ATT&CK Cloud | CSA CCM / Well-Architected / MCSB | ISO/IEC 27001:2022 Awareness | OWASP Cloud-Native |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| IAM, MFA & Least Privilege | IAM / Identity Services | Protect (`PR.AA`) | Privilege Escalation | IAM / Identity Security | A.5.15, A.5.17, A.8.2 | CN10 / IAM best practices |
| Storage Public Access & TLS | Storage Services | Protect (`PR.DS`) | Collection / Exfiltration | Data Security / Encryption | A.8.12, A.8.24 | Misconfiguration |
| Network Segmentation (SG/NSG) | Networking Services | Protect (`PR.IR`) | Initial Access / Lateral Movement | Network Security | A.8.20, A.8.22 | Insecure network |
| CloudTrail / Activity Logs | Logging & Monitoring | Detect (`DE.CM`, `DE.AE`) | Defense Evasion (Detection) | Logging & Monitoring | A.8.15, A.8.16 | Insufficient logging |
| KMS / Key Vault / Secrets | Security / Storage | Protect (`PR.DS`) | Credential Access | Key Management / Secrets | A.8.24, A.5.17 | Secret exposure |
| Backups & Resource Locks | Storage / Governance | Recover (`RC.RP`) | Impact | Business Continuity | A.8.13 | Resilience |
| IaC Scanning & OPA | Governance / Policy | Govern / Identify (`GV`, `ID`) | Pre-deployment prevention | DevSecOps / Posture | A.8.8, A.8.9 | Supply chain / IaC |

*Note: Mapping lab controls to frameworks does not constitute formal audit compliance or certification.*
