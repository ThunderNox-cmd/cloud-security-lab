# Lab 5: Encryption, Key Management & Secrets

- **Objective:** Eliminate plaintext env secrets and verify rotating KMS keys + Key Vault soft-delete/purge protection.
- **Remediation:** Move secrets to AWS Secrets Manager or Azure Key Vault, enable `enable_key_rotation = true` (AWS KMS), and enable RBAC + purge protection (Azure Key Vault).
