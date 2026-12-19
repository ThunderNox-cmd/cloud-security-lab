# Cloud Security Assessment Report: [Account / Sandbox Name]

> **Status:** `[Offline Synthetic Demo / Completed Sandbox Assessment]` · **Author:** `[Your Full Name]` · **Date:** `[YYYY-MM-DD]`

## 1. Executive Summary
Plain-language summary of cloud security posture, key exposure counts, and highest-priority fix.

## 2. Assessment Scope
In-scope accounts, regions, subscriptions, services, and exclusions.

## 3. Authorization
Written owner approval and read-only role reference (`SecurityAudit` / `Reader`).

## 4. Cloud Environment Overview
Primary cloud provider, environments (sandbox/dev), IAM model, and IaC tooling.

## 5. Architecture Diagram
Link or embed the relevant diagram from [`architecture/README.md`](../architecture/README.md).

## 6. Assessment Methodology
Read-only configuration export, automated audit (`cloud_config_audit.py`), IAM policy analysis (`iam_policy_analyzer.py`), OPA policy checks, and event-log review.

## 7. Tools Used
List only tools genuinely run (e.g., Python scripts, Bash validator; note CI-only scanners like `checkov`/`trivy`/`opa`).

## 8. Findings Summary
| ID | Area | Severity | Provider | Status |
| :--- | :--- | :--- | :--- | :--- |
| `CLD-STG-01` | Storage | Critical | `[AWS/Azure]` | `[Open / Remediated]` |

## 9. Risk Classification
Likelihood × impact rating from [`checklists/README.md`](../checklists/README.md) plus business exposure.

## 10. Technical Findings
Repeat per finding: objective, expected vs. observed configuration, root cause, remediation.

## 11. Sanitized Evidence
Short redacted CLI/JSON excerpts only (no keys, ARNs, account IDs, or state files).

## 12. Business Impact
Data exposure, account takeover, regulatory impact, or runaway billing risk.

## 13. Remediation Recommendations
Prioritized IaC/Terraform and IAM policy fixes.

## 14. Configuration Improvements
Before-and-after comparison summary (`scripts/remediation/remediation_diff.py`).

## 15. Retesting Results
Re-run audit/OPA checks after remediation and record date + pass/fail status.

## 16. Compliance Mapping
Map findings using [`compliance/README.md`](../compliance/README.md).

## 17. Limitations
Offline fixture caveats, unverified live services, and scope boundaries.

## 18. Conclusion
Brief closing summary and next operational step.

## 19. References
Official CIS AWS/Azure Benchmarks, NIST CSF 2.0, MITRE ATT&CK Cloud, CSA CCM, AWS Well-Architected, MCSB.
