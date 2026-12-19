# Remediation Tracking Register

| Finding ID | Area | Severity | Target Fix | Verification Command | Offline Fixture Status | Live Sandbox Status |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `CLD-IAM-01` | IAM | High | Enforce MFA on human/admin identities | `cloud_config_audit.py` | Verified Fixed (fixture diff) | Pending Sandbox |
| `CLD-IAM-02` | IAM | High | Remove `*:*` wildcard admin policies | `iam_policy_analyzer.py` | Verified Fixed (fixture diff) | Pending Sandbox |
| `CLD-STG-01` | Storage | Critical | Enable Block Public Access | `cloud_config_audit.py` | Verified Fixed (fixture diff) | Pending Sandbox |
| `CLD-STG-02` | Storage | High | Enable KMS / default encryption | `cloud_config_audit.py` | Verified Fixed (fixture diff) | Pending Sandbox |
| `CLD-NET-01` | Network | High | Remove `0.0.0.0/0` SSH ingress | `cloud_config_audit.py` | Verified Fixed (fixture diff) | Pending Sandbox |
| `CLD-LOG-01` | Logging | High | Enable CloudTrail / Activity Logs | `cloud_config_audit.py` | Verified Fixed (fixture diff) | Pending Sandbox |
| `CLD-SEC-01` | Secrets | High | Move secrets to Secrets Manager / Key Vault | `cloud_config_audit.py` | Verified Fixed (fixture diff) | Pending Sandbox |
| `CLD-BKP-01` | Backup | Medium | Enable automated backup policy | `cloud_config_audit.py` | Verified Fixed (fixture diff) | Pending Sandbox |
