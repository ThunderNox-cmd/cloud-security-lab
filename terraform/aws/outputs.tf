output "vpc_id" {
  description = "ID of the isolated lab VPC"
  value       = aws_vpc.lab.id
}

output "audit_bucket_name" {
  description = "Encrypted, private S3 bucket for CloudTrail logs"
  value       = aws_s3_bucket.audit_logs.bucket
}

output "kms_key_arn" {
  description = "ARN of the rotating customer-managed KMS key"
  value       = aws_kms_key.lab.arn
}

output "auditor_role_arn" {
  description = "Least-privilege read-only IAM auditor role ARN"
  value       = aws_iam_role.security_auditor.arn
}
