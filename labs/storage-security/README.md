# Lab 2: Storage Security (S3 / Blob)

- **Objective:** Catch disabled public-access blocks, missing default encryption, missing HTTPS enforcement, and disabled versioning.
- **Expected Secure Config:** Block Public Access ON, KMS/CMK encryption ON, TLS/HTTPS-only enforced, versioning ON (see `terraform/aws/main.tf` and `terraform/azure/main.tf`).
- **Verify Offline:** `python3 scripts/auditing/cloud_config_audit.py assessments/configuration-review/aws-baseline-config.json` vs. `aws-hardened-config.json`.
