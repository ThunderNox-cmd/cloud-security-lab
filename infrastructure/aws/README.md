# AWS Security Lab Blueprint (Primary Implementation)

Covers a small, isolated AWS sandbox design following least privilege, encryption at rest/in transit, logging, and budget protection.

| Service | Security Purpose in Lab | Free-Tier / Cost Note |
| :--- | :--- | :--- |
| IAM (Users, Groups, Roles, Policies, MFA) | Least-privilege RBAC & Access Analyzer review | Free |
| Amazon S3 + Block Public Access + Versioning | Private encrypted artifact & log bucket | Low-cost / Free-tier eligible |
| VPC + Private Subnet + Security Group | Restricted ingress/egress (no `0.0.0.0/0` SSH) | Free |
| EC2 (optional, off by default) | Hardened Linux instance (`IMDSv2` required, EBS encrypted) | `t3.micro`/`t2.micro` free-tier eligible; keep stopped when unused |
| AWS KMS | Customer-managed key with automatic rotation | ~$1/month per active CMK |
| AWS CloudTrail | Multi-region audit trail with log file validation | First management-event trail free |
| CloudWatch / AWS Config / Security Hub / GuardDuty | Monitoring, compliance rules, posture & threat detection | Trial/free allowances apply; disable after lab to avoid recurring fees |
| AWS Secrets Manager | Secret lifecycle instead of hardcoded env vars | ~$0.40/secret/month (trial available) |
| AWS Budgets | Alert if spend approaches `$5` threshold | Free (first 2 budgets) |

See [`../../terraform/aws/main.tf`](../../terraform/aws/main.tf) for the IaC definition and [`../../documentation/cost-management.md`](../../documentation/cost-management.md) before deploying anything live.
