# Configuration Review Fixtures

> **Synthetic Data Notice:** All JSON files below are offline synthetic exports modeling insecure baseline vs. hardened AWS and Azure states. No live cloud accounts were intentionally exposed.

| Fixture | Purpose |
| :--- | :--- |
| [aws-baseline-config.json](aws-baseline-config.json) | Models 12 common AWS misconfigurations |
| [aws-hardened-config.json](aws-hardened-config.json) | Target remediated AWS state |
| [azure-baseline-config.json](azure-baseline-config.json) | Models equivalent Azure misconfigurations |
| [azure-hardened-config.json](azure-hardened-config.json) | Target remediated Azure state |
| [sample-iam-policy.json](sample-iam-policy.json) | Synthetic IAM policy JSON containing overly permissive statements |
| [synthetic-cloud-events.json](synthetic-cloud-events.json) | Synthetic CloudTrail / Activity Log events for defensive detection tests |
