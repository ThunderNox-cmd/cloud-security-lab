# Cloud Cost and Cleanup

## Offline work

Running the Python scripts, tests, OPA checks and Terraform `fmt`/`validate` against this repository does not create AWS or Azure resources. No authenticated cloud plan, apply or destroy has been run for this portfolio.

## Optional sandbox deployment

Any live deployment may incur charges. Free-tier eligibility depends on account age, region, service usage and current terms. KMS keys, Secrets Manager, CloudTrail delivery, storage, data transfer and other services can create costs. Review the current [AWS pricing pages](https://aws.amazon.com/pricing/) and [Azure pricing calculator](https://azure.microsoft.com/en-us/pricing/calculator/) for your specific account before approval.

The AWS Terraform budget sends an alert to `alert_email`; **it does not automatically stop resources or prevent charges**. Azure budget alerts also notify unless separate action-group automation is configured. Do not rely on an alert as a spending cap. See [AWS Budgets guidance](https://docs.aws.amazon.com/cost-management/latest/userguide/budgets-best-practices.html) and [Azure cost management](https://learn.microsoft.com/en-us/startups/build/cost-optimization/startup-cost-baseline).

## Review and cleanup sequence for a future approved sandbox

1. Use a dedicated account/subscription, unique resource names, a restricted IAM principal and a reachable alert email. Confirm current costs and quotas before deployment.
2. Review a plan and service pricing. Keep Terraform state and variable files private; never commit them.
3. For cleanup, first confirm whether audit logs and encrypted objects need retention. The AWS S3 bucket sets `force_destroy = false`, so nonempty logs require deliberate handling. Deleting a KMS key makes its encrypted data unrecoverable after the [mandatory waiting period](https://docs.aws.amazon.com/kms/latest/developerguide/deleting-keys.html).
4. In Azure, remove the `CanNotDelete` management lock before destroying the vault or resource group. [Purge protection cannot be disabled](https://learn.microsoft.com/en-us/azure/key-vault/general/key-vault-recovery); a deleted vault name can remain unavailable until retention ends.
5. Verify the provider consoles and billing pages for remaining resources and charges after any cleanup. Never assume Terraform state alone proves all resources are gone.
