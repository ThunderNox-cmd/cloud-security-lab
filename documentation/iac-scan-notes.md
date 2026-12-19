# Informational IaC Scan Notes

Trivy configuration scanning is informational in CI (`exit-code: 0`). It does not create cloud resources or prove a deployment is secure. The [2026-12-19 scan](https://github.com/ThunderNox-cmd/cloud-security-lab/actions/runs/50523495784) reported six remaining findings after the critical network exposure warnings were resolved.

| ID | Severity | Interpretation |
| :--- | :--- | :--- |
| AWS-0089 | Low | The CloudTrail bucket does not have separate S3 server access logging. A future logging design would need a distinct destination to avoid loops. |
| AWS-0162 | Low | CloudTrail delivers to S3 but does not also send to CloudWatch Logs. This limits near-real-time monitoring. |
| AWS-0178 | Medium | VPC Flow Logs are absent. The template does not claim network-flow monitoring. |
| AZU-0010 | High | Trivy recommends Azure service bypass on storage network rules. This template deliberately uses `bypass = ["None"]` to avoid a broad bypass; review service-specific needs before any deployment. |
| AZU-0057 | Medium | Azure Storage diagnostic logging is not configured. Add a reviewed logging destination before production use. |
| AZU-0058 | Low | Local redundancy (`LRS`) is an intentional small-lab cost choice; it does not provide geo-redundant recovery. |

These are known template limitations, not live findings. Secret scanning, Python tests, Terraform validation, OPA tests, and relative-link checks are separate failing CI gates. The Azure Storage and Key Vault endpoints are deliberately unreachable from the public network; private endpoints are not yet implemented.
