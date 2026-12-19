# Cloud Security Configuration Report (AZURE)

- **Account Alias:** `sandbox-demo-azure`
- **Dataset Type:** `synthetic_offline_fixture`
- **Total Findings:** 12

## Severity Summary

| Severity | Count |
| :--- | :---: |
| High | 4 |
| Medium | 5 |
| Critical | 1 |
| Low | 2 |

## Findings

| ID | Area | Severity | Reference | Detail |
| :--- | :--- | :--- | :--- | :--- |
| `CLD-IAM-01` | IAM | High | CIS IAM | MFA is not enforced for privileged/human identities. |
| `CLD-IAM-02` | IAM | High | CIS IAM | 1 wildcard administrator policy(ies) found. |
| `CLD-IAM-03` | IAM | Medium | CIS IAM | 2 unused identity(ies) remain active. |
| `CLD-STG-01` | Storage | Critical | CIS Storage | Public storage access block is disabled. |
| `CLD-STG-03` | Storage | Medium | CIS Storage | HTTPS-only / TLS transport enforcement is disabled. |
| `CLD-STG-04` | Storage | Low | CIS Storage | Object versioning is disabled. |
| `CLD-NET-01` | Network | High | CIS Networking | SSH (22/tcp) is exposed to the internet. |
| `CLD-NET-02` | Network | Low | CIS Networking | Network flow logging is disabled. |
| `CLD-LOG-01` | Logging | High | CIS Monitoring | Azure Activity Log export is disabled. |
| `CLD-LOG-03` | Monitoring | Medium | CIS Monitoring | Security alerting/monitoring rules are disabled. |
| `CLD-SEC-03` | Secrets | Medium | CIS Security | Azure Key Vault purge protection is disabled. |
| `CLD-BKP-01` | Backup | Medium | NIST CSF PR.DS | Automated backup policy is not enabled. |
