# Cloud Security Configuration Report (AWS)

- **Account Alias:** `sandbox-demo-aws`
- **Dataset Type:** `synthetic_offline_fixture`
- **Total Findings:** 15

## Severity Summary

| Severity | Count |
| :--- | :---: |
| High | 6 |
| Medium | 6 |
| Critical | 1 |
| Low | 2 |

## Findings

| ID | Area | Severity | Reference | Detail |
| :--- | :--- | :--- | :--- | :--- |
| `CLD-IAM-01` | IAM | High | CIS IAM | MFA is not enforced for privileged/human identities. |
| `CLD-IAM-02` | IAM | High | CIS IAM | 2 wildcard administrator policy(ies) found. |
| `CLD-IAM-03` | IAM | Medium | CIS IAM | 3 unused identity(ies) remain active. |
| `CLD-STG-01` | Storage | Critical | CIS Storage | Public storage access block is disabled. |
| `CLD-STG-02` | Storage | High | CIS Storage | Storage encryption at rest is disabled. |
| `CLD-STG-03` | Storage | Medium | CIS Storage | HTTPS-only / TLS transport enforcement is disabled. |
| `CLD-STG-04` | Storage | Low | CIS Storage | Object versioning is disabled. |
| `CLD-NET-01` | Network | High | CIS Networking | SSH (22/tcp) is exposed to the internet. |
| `CLD-NET-02` | Network | Low | CIS Networking | Network flow logging is disabled. |
| `CLD-LOG-01` | Logging | High | CIS Logging | Multi-region AWS CloudTrail is disabled. |
| `CLD-LOG-02` | Logging | Medium | CIS Logging | CloudTrail log file validation is disabled. |
| `CLD-LOG-03` | Monitoring | Medium | CIS Monitoring | Security alerting/monitoring rules are disabled. |
| `CLD-SEC-01` | Secrets | High | CIS Security | Plaintext secrets detected in configuration/env. |
| `CLD-SEC-02` | Secrets | Medium | CIS Security | Managed secrets service (Secrets Manager / Key Vault) is not enabled. |
| `CLD-BKP-01` | Backup | Medium | NIST CSF PR.DS | Automated backup policy is not enabled. |
