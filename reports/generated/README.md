# Measured offline outputs

These files were generated from the repository's fictional JSON fixtures on 2026-12-19. They are not evidence of a live AWS or Azure deployment.

| Output | Command |
| :--- | :--- |
| [AWS synthetic assessment](aws-synthetic-assessment.md) | `python3 scripts/remediation/report_generator.py assessments/configuration-review/aws-baseline-config.json --format markdown --output reports/generated/aws-synthetic-assessment.md` |
| [Azure synthetic assessment](azure-synthetic-assessment.md) | Same command with `azure-baseline-config.json` and the corresponding output path |
| [AWS remediation diff](aws-remediation-diff.json), [Azure remediation diff](azure-remediation-diff.json) | `python3 scripts/remediation/remediation_diff.py <baseline.json> <hardened.json> --json` |
| [IAM policy analysis](iam-policy-analysis.json) | `python3 scripts/auditing/iam_policy_analyzer.py assessments/configuration-review/sample-iam-policy.json --json` |
| [Synthetic event alerts](cloud-event-alerts.json) | `python3 scripts/auditing/event_detector.py assessments/configuration-review/synthetic-cloud-events.json --json` |

AWS baseline produced 15 findings and hardened produced 0. Azure baseline produced 12 and hardened produced 0. The IAM fixture produced 3 issues; 8 synthetic events produced 5 alerts. These are deterministic fixture results, not measured cloud posture.
