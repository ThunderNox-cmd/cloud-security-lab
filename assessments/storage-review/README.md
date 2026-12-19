# Storage Review

Focused checks for Amazon S3 and Azure Blob Storage:
- Public access blocks (`block_public_acls`, `block_public_policy`, `allow_nested_items_to_be_public`)
- Default encryption at rest (KMS / CMK or platform-managed)
- Encryption in transit (`aws:SecureTransport`, `https_traffic_only_enabled`, `TLS1_2` minimum)
- Versioning and backup / retention policies
