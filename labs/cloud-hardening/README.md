# Lab 6: Cloud Hardening (Before-vs-After)

- **Objective:** Verify all baseline weaknesses close cleanly without introducing regressions.
- **Run Offline:**
  ```bash
  python3 scripts/remediation/remediation_diff.py assessments/configuration-review/aws-baseline-config.json assessments/configuration-review/aws-hardened-config.json
  python3 scripts/remediation/remediation_diff.py assessments/configuration-review/azure-baseline-config.json assessments/configuration-review/azure-hardened-config.json
  ```
