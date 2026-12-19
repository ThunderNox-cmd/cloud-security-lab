# Security Policy

- **Never commit** Terraform state files (`*.tfstate*`), `.tfvars` containing real account IDs or secrets, AWS/Azure credentials, private keys, or unredacted cloud exports.
- Prefer read-only IAM roles (`SecurityAudit` / `Reader`) for automated checks.
- Require explicit human approval before deploying billable resources or applying remediation changes to live cloud environments.
