package cloud.azure

import rego.v1

deny contains "Azure storage must be an object." if {
    not is_object(object.get(input, "storage", {}))
}

deny contains "Azure Storage Account must enforce HTTPS-only traffic." if {
    storage := object.get(input, "storage", {})
    is_object(storage)
    object.get(storage, "https_only", false) != true
}

deny contains "Azure Blob public access must be disabled." if {
    storage := object.get(input, "storage", {})
    is_object(storage)
    object.get(storage, "block_public_access", false) != true
}

deny contains "NSG must not allow SSH from the internet." if {
    network := object.get(input, "network", {})
    is_object(network)
    object.get(network, "open_ssh_to_internet", true) != false
}

deny contains "Azure network must be an object." if {
    not is_object(object.get(input, "network", {}))
}

deny contains "Azure Key Vault purge protection must be enabled." if {
    secrets := object.get(input, "secrets", {})
    is_object(secrets)
    object.get(secrets, "purge_protection_enabled", false) != true
}

deny contains "Azure secrets must be an object." if {
    not is_object(object.get(input, "secrets", {}))
}
