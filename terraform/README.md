# Terraform templates

Validated offline with Terraform 1.9.8 using AWS provider 5.100.0 and AzureRM 4.81.0. Both provider lockfiles are committed. `fmt -check`, `init -backend=false`, and `validate` passed; no authenticated plan or deployment was run.

| Folder | Coverage |
| :--- | :--- |
| [AWS](aws/main.tf) | S3 audit bucket, KMS key and CloudTrail permissions, restricted network, read-only audit role, budget alert |
| [Azure](azure/main.tf) | VNet and NSG, private storage, RBAC Key Vault, managed identity, deletion lock |

Required AWS inputs include a dedicated trusted `auditor_principal_arn` and an `alert_email`. Replace all example values in an ignored local `terraform.tfvars` before any approved sandbox use. Storage and Key Vault names must be globally unique. The AWS budget is a notification, not a spending cap.

**Optional deployment planning:** Use a dedicated account/subscription and review [cost and cleanup guidance](../documentation/cost-management.md) first. `terraform init -backend=false` and `terraform validate` only validate local configuration. A future `terraform plan` or `apply` needs separate authorization and cost review. Azure's `CanNotDelete` lock must be removed before destroy; Key Vault purge protection cannot be turned off and retains the deleted vault for its configured period.

Storage and Key Vault public network access is disabled. The template does not create private endpoints, so those services are deliberately unreachable to workloads until a reviewed private-access design is added. VPC egress is confined to the lab CIDR.
