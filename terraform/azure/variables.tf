variable "azure_location" {
  type        = string
  description = "Azure region"
  default     = "centralindia"
}

variable "project_name" {
  type        = string
  description = "Resource prefix"
  default     = "cloud-sec-lab"
  validation {
    condition     = can(regex("^[a-z][a-z0-9-]{2,29}$", var.project_name))
    error_message = "project_name must be 3-30 lowercase characters and start with a letter."
  }
}

variable "environment" {
  type        = string
  description = "Environment tag"
  default     = "sandbox"
}

variable "storage_account_name" {
  type        = string
  description = "Globally unique lowercase alphanumeric storage account name"
  default     = "cloudseclab0000example"
  validation {
    condition     = can(regex("^[a-z0-9]{3,24}$", var.storage_account_name))
    error_message = "storage_account_name must be 3-24 lowercase letters or digits."
  }
}

variable "key_vault_name" {
  type        = string
  description = "Globally unique Key Vault name"
  default     = "cloud-sec-lab-kv-000"
  validation {
    condition     = can(regex("^[A-Za-z][A-Za-z0-9-]{1,22}[A-Za-z0-9]$", var.key_vault_name))
    error_message = "key_vault_name must be 3-24 letters, digits or hyphens, start with a letter, and end alphanumeric."
  }
}
