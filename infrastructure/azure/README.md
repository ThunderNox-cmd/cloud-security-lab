# Azure Security Lab Blueprint (Equivalent Design)

Equivalent design prioritizing **AWS first** as the primary IaC implementation while keeping Azure parity clear across identity, storage, networking, secrets, logging, and governance.

| Azure Service | AWS Equivalent | Security Purpose |
| :--- | :--- | :--- |
| Microsoft Entra ID + Azure RBAC | IAM + Identity Center | Identity, MFA, least-privilege role assignment |
| Managed Identities | IAM Instance/Task Roles | Secretless workload authentication |
| Storage Account (Blob, private, TLS 1.2+) | Amazon S3 + Block Public Access | Private encrypted storage |
| Virtual Network (VNet) + NSG | VPC + Security Group | Segmented network access rules |
| Azure Virtual Machine | EC2 (IMDSv2, encrypted EBS) | Hardened compute host (optional) |
| Azure Key Vault (soft-delete + purge protection) | KMS + Secrets Manager | Keys & secrets management |
| Azure Monitor + Activity Logs | CloudWatch + CloudTrail | Audit logging & alerting |
| Microsoft Defender for Cloud | GuardDuty + Security Hub | Threat detection & CSPM |
| Azure Policy + Resource Locks | AWS Config + SCPs | Guardrails & accidental-delete protection |

See [`../../terraform/azure/main.tf`](../../terraform/azure/main.tf) for the equivalent Terraform configuration.
