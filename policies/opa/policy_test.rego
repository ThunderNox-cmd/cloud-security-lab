package cloud.test

import rego.v1

test_aws_flags_missing_fields if {
    denials := data.cloud.aws.deny with input as {}
    count(denials) >= 5
}

test_aws_rejects_malformed_iam if {
    denials := data.cloud.aws.deny with input as {"iam": "invalid"}
    "AWS IAM must be an object." in denials
}

test_aws_rejects_malformed_count if {
    denials := data.cloud.aws.deny with input as {"iam": {"wildcard_admin_policies": "many"}}
    "IAM wildcard count must be a non-negative number." in denials
}

test_azure_flags_missing_fields if {
    denials := data.cloud.azure.deny with input as {}
    count(denials) >= 4
}

test_azure_rejects_malformed_storage if {
    denials := data.cloud.azure.deny with input as {"storage": "invalid"}
    "Azure storage must be an object." in denials
}

test_aws_clean_hardened_shape if {
    denials := data.cloud.aws.deny with input as {"storage":{"block_public_access":true,"encryption_enabled":true},"logging":{"cloudtrail_enabled":true},"network":{"open_ssh_to_internet":false},"iam":{"wildcard_admin_policies":0}}
    count(denials) == 0
}

test_azure_clean_hardened_shape if {
    denials := data.cloud.azure.deny with input as {"storage":{"https_only":true,"block_public_access":true},"network":{"open_ssh_to_internet":false},"secrets":{"purge_protection_enabled":true}}
    count(denials) == 0
}
