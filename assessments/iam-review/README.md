# IAM Review

Focused checks for AWS IAM and Microsoft Entra ID / Azure RBAC:
- Excessively permissive policies (`*` actions/resources) analyzed via `scripts/auditing/iam_policy_analyzer.py`
- Missing MFA on human and privileged accounts
- Unused identities or stale access keys older than 90 days
- Role separation (read-only audit roles vs. admin roles)
