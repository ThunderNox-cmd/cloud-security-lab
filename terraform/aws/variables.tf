variable "aws_region" {
  type        = string
  description = "AWS region for the sandbox lab"
  default     = "us-east-1"
}

variable "project_name" {
  type        = string
  description = "Prefix for tagged lab resources"
  default     = "cloud-sec-lab"
  validation {
    condition     = can(regex("^[a-z][a-z0-9-]{2,39}$", var.project_name))
    error_message = "project_name must be 3-40 lowercase letters, digits, or hyphens and start with a letter."
  }
}

variable "environment" {
  type        = string
  description = "Environment tag"
  default     = "sandbox"
}

variable "owner_tag" {
  type        = string
  description = "Owner tag for cost/accountability"
  default     = "security-student"
}

variable "vpc_cidr" {
  type        = string
  description = "Isolated VPC CIDR"
  default     = "10.20.0.0/16"
  validation {
    condition     = can(cidrnetmask(var.vpc_cidr))
    error_message = "vpc_cidr must be a valid IPv4 CIDR."
  }
}

variable "private_subnet_cidr" {
  type        = string
  description = "Private subnet CIDR"
  default     = "10.20.1.0/24"
  validation {
    condition     = can(cidrnetmask(var.private_subnet_cidr))
    error_message = "private_subnet_cidr must be a valid IPv4 CIDR."
  }
}

variable "allowed_admin_cidr" {
  type        = string
  description = "Restricted CIDR allowed HTTPS access inside lab (replace with /32 if needed)"
  default     = "10.20.0.0/16"
  validation {
    condition     = can(cidrnetmask(var.allowed_admin_cidr)) && var.allowed_admin_cidr != "0.0.0.0/0"
    error_message = "allowed_admin_cidr must be a restricted IPv4 CIDR."
  }
}

variable "monthly_budget_usd" {
  type        = number
  description = "Monthly cost alert threshold in USD"
  default     = 5
  validation {
    condition     = var.monthly_budget_usd > 0
    error_message = "monthly_budget_usd must be positive."
  }
}

variable "alert_email" {
  type        = string
  description = "Email address for budget alerts"
  validation {
    condition     = can(regex("^[^@\\s]+@[^@\\s]+\\.[^@\\s]+$", var.alert_email))
    error_message = "alert_email must be a valid email address."
  }
}

variable "auditor_principal_arn" {
  type        = string
  description = "Trusted IAM role or user ARN authorized to assume the read-only audit role; set in ignored tfvars."
  validation {
    condition     = can(regex("^arn:aws(-[a-z]+)?:iam::[0-9]{12}:(role|user)/[A-Za-z0-9+=,.@_/-]+$", var.auditor_principal_arn))
    error_message = "auditor_principal_arn must be a specific IAM role or user ARN."
  }
}
