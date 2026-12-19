# Checklists, Risk Matrix & Incident Response Playbook

## AWS & Azure Assessment Checklists
- [ ] **IAM / Entra ID:** MFA enforced, root/global admin locked down, no `*:*` wildcard policies, unused keys/identities removed, read-only audit roles separated
- [ ] **Storage (S3 / Blob):** Block Public Access enabled, TLS/HTTPS-only enforced, encryption at rest enabled, versioning & backups configured
- [ ] **Network (VPC / VNet):** Private subnets used for internal workloads, no internet-open SSH (`22`) or RDP (`3389`), Flow Logs enabled
- [ ] **Logging & Monitoring:** Multi-region CloudTrail (with log file validation) / Azure Activity Log export enabled, alerts for IAM/storage/SG/logging changes
- [ ] **Encryption & Secrets:** Rotating KMS keys / Key Vault purge protection + soft delete, zero plaintext secrets in env/code/tfvars
- [ ] **Hardening & Cost:** Budgets configured, tagging enforced, resource locks on critical vaults, unused sandbox resources destroyed

## Risk Assessment Matrix

| Likelihood \ Impact | Low | Medium | High |
| :--- | :---: | :---: | :---: |
| **High** | Medium | High | Critical |
| **Medium** | Low | Medium | High |
| **Low** | Informational | Low | Medium |

## Cloud Incident Response Playbook (Summary)
1. **Detect:** Alert on `StopLogging`, `PutUserPolicy`, `PutBucketAcl`, `AuthorizeSecurityGroupIngress`, or failed login spikes.
2. **Triage:** Confirm actor identity, source IP, and whether an approved Terraform CI run explains the change.
3. **Contain:** Disable compromised credentials/keys, detach overly broad policies, re-enable logging, revert public storage ACLs.
4. **Investigate:** Preserve CloudTrail/Activity Log exports (integrity-validated) and check resource creation/billing anomalies.
5. **Remediate & Retest:** Fix root cause in Terraform + OPA policy, re-run `cloud_config_audit.py`, and record post-incident lessons.
