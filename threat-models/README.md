# Cloud Threat Model (STRIDE)

| STRIDE | Threat | Affected Service | Mitigation |
| :--- | :--- | :--- | :--- |
| Spoofing | Stolen static credentials or missing MFA | IAM / Entra ID | Enforce MFA, short-lived roles, Managed Identities |
| Tampering | CloudTrail disabled or bucket altered | CloudTrail / S3 | Log file validation, bucket versioning, deny `StopLogging` |
| Repudiation | Untracked infra edits | AWS / Azure Control Plane | Centralized multi-region audit trails + IaC via Git PRs |
| Information Disclosure | Public S3/Blob or plaintext secrets | Storage / Secrets | Block Public Access, KMS, Secrets Manager / Key Vault |
| Denial of Service | Runaway compute/storage spend or exposure | Billing / Network | Budgets alerts, restrictive SG/NSG, resource locks |
| Elevation of Privilege | Wildcard `*:*` IAM policies | IAM / RBAC | Least-privilege policies, `iam_policy_analyzer.py`, OPA checks |
