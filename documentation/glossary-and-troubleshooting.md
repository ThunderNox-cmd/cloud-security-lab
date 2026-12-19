# Glossary, Troubleshooting & Learning Roadmap

## Glossary
- **IAM Policy:** JSON document defining allowed/denied actions, resources, and conditions.
- **Managed Identity:** Azure-managed credential allowing workloads to access services without hardcoded secrets.
- **OPA / Rego:** Policy-as-Code engine evaluating JSON/Terraform plans before deployment.
- **Purge Protection:** Key Vault safeguard preventing permanent deletion during soft-delete retention.
- **CloudTrail Log File Validation:** Cryptographic digest files proving audit logs were not tampered with.

## Troubleshooting
| Issue | Fix |
| :--- | :--- |
| `terraform: command not found` locally | Expected on Kali without Terraform installed; `.github/workflows/ci.yml` validates HCL on GitHub, or install Terraform from HashiCorp apt repo |
| `ModuleNotFoundError` in `pytest` | Run `pytest -v` from `cloud-security-lab/` root (uses `pyproject.toml`) |
| `terraform destroy` fails on Azure Key Vault | Remove the `CanNotDelete` management lock first |

## Learning Roadmap
1. Run all offline Python/Bash audits and `pytest` locally.
2. Install Terraform + OPA locally to run `terraform fmt`, `terraform validate`, and `opa eval`.
3. Optionally deploy an approved, cost-reviewed AWS sandbox for a short session, capture sanitized evidence, and run `terraform destroy`.
