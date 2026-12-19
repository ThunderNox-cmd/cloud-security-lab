output "resource_group_name" {
  value = azurerm_resource_group.lab.name
}

output "storage_account_id" {
  value = azurerm_storage_account.lab.id
}

output "key_vault_uri" {
  value = azurerm_key_vault.lab.vault_uri
}

output "managed_identity_id" {
  value = azurerm_user_assigned_identity.app.id
}
