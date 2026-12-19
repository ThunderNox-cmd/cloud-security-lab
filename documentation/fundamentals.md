# Cloud Security Fundamentals

1. **Cloud Computing Fundamentals:** On-demand, metered compute, storage, and networking managed via APIs.
2. **IaaS, PaaS, and SaaS:** Shifting levels of provider-managed infrastructure vs. customer-managed applications and data.
3. **Shared Responsibility Model:** Cloud providers secure the infrastructure *of* the cloud; customers secure identities, data, network rules, and configurations *in* the cloud.
4. **IAM:** Centralized authentication, federation, and policy evaluation governing every cloud API call.
5. **RBAC:** Assigning least-privilege roles to groups/identities rather than attaching broad permissions to individual users.
6. **Virtual Networking:** Isolated VPC/VNet address spaces, private/public subnets, route tables, and stateful/stateless firewalls (SG/NSG).
7. **Storage Security:** Blocking public access, encrypting at rest/in transit, versioning, and access logging.
8. **Cloud Encryption:** Protecting data at rest (KMS/CMK) and in transit (TLS 1.2/1.3).
9. **Key Management:** Lifecycle rotation, key policies, soft delete, and purge protection.
10. **Secrets Management:** Keeping credentials/API keys in Secrets Manager or Key Vault—never in Git, `.tfvars`, or plaintext env files.
11. **Cloud Logging & Monitoring:** Capturing control-plane API activity (CloudTrail / Activity Logs) and alerting on risky changes.
12. **CSPM:** Continuous automated detection of cloud configuration drift against benchmarks.
13. **Zero Trust Architecture:** Never trust network location alone—verify identity, device, context, and least privilege on every request.
14. **Infrastructure as Code (IaC):** Declarative, peer-reviewed Terraform configs scanned before deployment.
15. **Cloud Incident Response:** API-driven triage, credential revocation, log preservation, and IaC-backed recovery.
16. **Cloud Threat Modeling:** Mapping assets, control-plane trust boundaries, and STRIDE/MITRE Cloud risks before deploying.
