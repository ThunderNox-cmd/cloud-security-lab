# Interview & Resume Integration Guide

## 1. Two-Minute Project Explanation
> "I built `cloud-security-lab` to practice cloud security engineering across AWS and Azure without risking live misconfigurations or unexpected cloud bills. It pairs secure-by-default Terraform templates (private KMS-encrypted S3, restricted VPC/SG, CloudTrail, budget alerts, plus an Azure equivalent with VNet/NSG, private Storage, Key Vault purge protection, Managed Identity, and resource locks) with OPA/Rego policies and six offline Python and Bash utilities. Those scripts audit exported cloud config JSON, flag wildcard IAM policies, detect suspicious synthetic CloudTrail events, diff baseline versus hardened snapshots, and generate Markdown/JSON reports—all verified by `pytest` and wired into GitHub Actions CI."

## 2. Three ATS-Friendly Resume Bullet Points
- Built `cloud-security-lab`, an offline-first AWS and Azure security repository featuring modular Terraform infrastructure templates (private KMS-encrypted storage, least-privilege IAM, restricted SG/NSG, CloudTrail, Key Vault locks, budget alerts) and OPA/Rego policy-as-code checks.
- Developed standard-library Python and Bash automation to audit exported cloud configurations, analyze IAM policies for wildcard privileges, detect synthetic CloudTrail/Activity Log anomalies, compute before/after remediation diffs, and generate Markdown/JSON assessment reports.
- Verified auditing and detection logic with `pytest` unit/regression tests and Bash fixture validation, paired with a GitHub Actions CI workflow (`terraform fmt/validate`, `opa check`, Trivy IaC scanning) and compliance mappings to CIS AWS v7.1.0, CIS Azure v7.0.0, NIST CSF 2.0, MITRE ATT&CK Cloud, and CSA CCM.

## 3. GitHub & LinkedIn Metadata
- **GitHub description:** Offline-first AWS & Azure cloud security lab with Terraform IaC, OPA/Rego policies, Python/Bash config & IAM auditors, synthetic event detection, pytest suite, CI, and CIS/NIST compliance mapping.
- **LinkedIn summary:** Built a practical cloud security portfolio project covering AWS and Azure hardening, Terraform Infrastructure as Code, OPA/Rego policy-as-code, Python auditing & event-detection scripts, before/after remediation diffing, 19-section Markdown/PDF-ready assessment templates, and CIS/NIST/MITRE Cloud compliance mapping—testable 100% offline with zero cloud cost.
- **Topic tags:** `cloud-security` `aws-security` `azure-security` `terraform` `devsecops` `opa` `policy-as-code` `iam-security` `cspm` `cybersecurity-portfolio`

## 4. Technical Skills Demonstrated
AWS Security · Azure Security · Terraform (IaC) · OPA / Rego · IAM Policy Analysis · Python 3 · Bash · Synthetic Cloud Event Detection · `pytest` · GitHub Actions CI · CIS Benchmarks · NIST CSF 2.0 · MITRE ATT&CK Cloud · Security Reporting

## 5. 30 Technical Interview Questions
1. Explain the AWS/Azure Shared Responsibility Model with two concrete examples.
2. What is the difference between an IAM Role and an IAM User with long-lived access keys?
3. Why does S3 Block Public Access exist even when bucket policies already look private?
4. Why attach a `Deny` policy on `aws:SecureTransport == false` to an S3 bucket?
5. What does `enable_log_file_validation = true` protect against in CloudTrail?
6. Why avoid `Action: "*"` on `Resource: "*"` in IAM policies?
7. What is the Azure equivalent of an AWS IAM Instance Role?
8. What do Azure Key Vault soft delete and purge protection prevent?
9. Why attach a `CanNotDelete` resource lock on a Key Vault?
10. What is the difference between a Security Group (AWS) and a Network Security Group (Azure)?
11. Why did you keep `terraform.tfstate` and `*.tfvars` in `.gitignore`?
12. What is the difference between `terraform validate`, `terraform plan`, and OPA policy checks?
13. How does `scripts/auditing/iam_policy_analyzer.py` distinguish full admin wildcards from scoped read-only statements?
14. What synthetic events trigger alerts in `scripts/auditing/event_detector.py`?
15. What legitimate activity could cause a false positive on `PutUserPolicy` or `AuthorizeSecurityGroupIngress`?
16. Why prioritize testing offline with synthetic exports instead of spinning up intentionally public S3 buckets?
17. What AWS/Azure resources in your Terraform templates incur cost, and how do you control spend?
18. How do you remove resources safely in Azure when a management lock is enabled?
19. Why is `StopLogging` treated as Critical severity in cloud event detection?
20. How does `remediation_diff.py` verify that hardening didn't introduce regressions?
21. Explain the difference between authentication and authorization in cloud APIs.
22. Why require `aws:MultiFactorAuthPresent` in the `security_auditor` role trust policy?
23. What is the purpose of encrypting S3 logs with a rotating customer-managed KMS key?
24. How do Trivy and Checkov differ from runtime CSPM tools like Prowler?
25. Why use GitHub Actions OIDC instead of long-lived static AWS keys in CI/CD?
26. How do CIS AWS Foundations Benchmark v7.1.0 and AWS Security Hub's v5.0 differ?
27. What role does MITRE ATT&CK Cloud Matrix play alongside CIS Benchmarks?
28. Explain how `scripts/validation/validate_fixtures.sh` prevents committing forbidden `.tfstate` files.
29. What limitations exist in your offline fixture suite compared to a real enterprise account?
30. If given a read-only sandbox account tomorrow, what would be your first 5 CLI or Boto3 checks?
