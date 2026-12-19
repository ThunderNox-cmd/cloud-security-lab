package cloud.aws

import rego.v1

deny contains "AWS storage must be an object." if {
    not is_object(object.get(input, "storage", {}))
}

deny contains "S3 Block Public Access must be enabled." if {
    storage := object.get(input, "storage", {})
    is_object(storage)
    object.get(storage, "block_public_access", false) != true
}

deny contains "S3 default encryption must be enabled." if {
    storage := object.get(input, "storage", {})
    is_object(storage)
    object.get(storage, "encryption_enabled", false) != true
}

deny contains "Multi-region CloudTrail logging must be enabled." if {
    logging := object.get(input, "logging", {})
    is_object(logging)
    object.get(logging, "cloudtrail_enabled", false) != true
}

deny contains "AWS logging must be an object." if {
    not is_object(object.get(input, "logging", {}))
}

deny contains "Security group must not allow SSH from the internet." if {
    network := object.get(input, "network", {})
    is_object(network)
    object.get(network, "open_ssh_to_internet", true) != false
}

deny contains "AWS network must be an object." if {
    not is_object(object.get(input, "network", {}))
}

deny contains "IAM policies must not grant wildcard administrator privileges." if {
    iam := object.get(input, "iam", {})
    is_object(iam)
    count := object.get(iam, "wildcard_admin_policies", -1)
    is_number(count)
    count != 0
}

deny contains "AWS IAM must be an object." if {
    not is_object(object.get(input, "iam", {}))
}

deny contains "IAM wildcard count must be a non-negative number." if {
    iam := object.get(input, "iam", {})
    is_object(iam)
    not is_number(object.get(iam, "wildcard_admin_policies", null))
}
