# Cloud Security Tools Reference

| Tool | Purpose | Legitimate Use | Output Interpretation | Limitations |
| :--- | :--- | :--- | :--- | :--- |
| AWS CLI | Official AWS API CLI | Read-only config exports, IAM/S3 checks | Inspect JSON strictly; verify region/account | Requires scoped IAM creds; not installed locally here |
| Azure CLI | Official Azure API CLI | Read-only RBAC, Storage, NSG queries | Confirm active subscription before commands | Not installed locally here |
| Terraform | Declarative IaC | Provision reproducible hardened AWS/Azure sandboxes | Review `plan` diff carefully before `apply` | State files may contain sensitive metadata—never commit |
| Prowler | Multi-cloud CSPM scanner | Automated CIS/security checks on authorized accounts | Triage critical/high exposed resources first | Needs live cloud read-only creds |
| ScoutSuite | Multi-cloud security auditing | Offline HTML report of account posture | Useful visual snapshot for consultants | Static point-in-time snapshot |
| Checkov | Static IaC security scanner | Pre-commit / CI scanning of Terraform | Fix real misconfigs; document justified skips | May flag intentional sandbox exceptions |
| Trivy | Config/container/vuln scanner | CI scanning of `terraform/` and Docker images | Focus on fixable HIGH/CRITICAL items | Static checks miss runtime IAM behavior |
| Steampipe | SQL interface over cloud APIs | Ad-hoc compliance queries across services | Great for repeatable inventory checks | Requires plugins and read-only creds |
| Open Policy Agent (OPA) | Policy as Code (`Rego`) | Enforce guardrails on JSON/Terraform plans | `deny` rules fail CI cleanly | Policies must be maintained alongside provider schemas |
| Python Boto3 | AWS SDK | Build custom read-only auditors/collectors | Handle pagination & throttling errors | Rate limits and IAM permissions apply |
| Azure SDK for Python | Azure SDK | Build custom read-only inventory scripts | Use `DefaultAzureCredential` / Managed Identity | Requires RBAC Reader role |
| GitHub Actions | CI/CD automation | Run `pytest`, `terraform validate`, `opa check`, scans | Treat failed checks as merge gates | Avoid putting long-lived cloud keys in secrets (prefer OIDC) |
| Docker | Container runtime | Reproducible isolated tool/scanner execution | Pin base tags & run non-root | Containers share host kernel |
