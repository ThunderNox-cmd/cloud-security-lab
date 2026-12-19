# Lab 1: Identity Security (IAM / Entra ID)

- **Objective:** Identify excessive permissions, wildcard policies, missing MFA, and unused identities.
- **Run Offline:** `python3 scripts/auditing/iam_policy_analyzer.py assessments/configuration-review/sample-iam-policy.json`
- **Root Cause & Impact:** Wildcard (`*:*`) statements grant broad administrative control, turning any leaked token into full account compromise.
- **Remediation:** Scope actions/resources explicitly, attach read-only `SecurityAudit`/`Reader` roles for auditors, require MFA (`aws:MultiFactorAuthPresent`), and use Managed Identities/IAM Roles instead of static keys.
