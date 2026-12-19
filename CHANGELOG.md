# Changelog

## [0.1.0] — 2026-12-19

### Added
- Offline-first `cloud-security-lab` repository with AWS (primary) and Azure (equivalent) Terraform templates and OPA/Rego policies.
- Standard-library Python utilities for cloud config auditing, IAM wildcard policy analysis, synthetic CloudTrail/Activity Log anomaly detection, baseline-vs-hardened diffing, and Markdown/JSON report generation.
- Bash validation script (`scripts/validation/validate_fixtures.sh`) and `pytest` unit/regression tests.
- 9 Mermaid architecture diagrams, STRIDE threat model, 19-section Markdown & PDF-ready HTML report templates, remediation register, 6 checklists + IR playbook, compliance mapping (CIS AWS v7.1.0 / Security Hub v5.0, CIS Azure v7.0.0, NIST CSF 2.0, MITRE ATT&CK Cloud, CSA CCM, AWS Well-Architected, MCSB, ISO/IEC 27001, OWASP Cloud-Native).
- GitHub Actions CI (`ci.yml`) with `pytest`, fixture validation, `terraform fmt/validate`, OPA check, Trivy/Checkov hooks, and secret scan.
- Documentation covering 16 fundamentals, 13 cloud security tools, cost management, troubleshooting, glossary, roadmap, and interview/resume guide (30 Q&As + 3 ATS bullets).
