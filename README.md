# cloud-security-lab
> [Portfolio guide](PORTFOLIO_GUIDE.md): a short path to the implementation, evidence and limitations.


A practical, offline-first cloud security engineering repository covering **AWS** (primary Terraform implementation), **Azure** (equivalent IaC & assessment fixtures), **policy-as-code (OPA/Rego)**, **Python & Bash auditing utilities**, **synthetic cloud event detection**, **compliance mapping**, and **19-section security reporting templates**.

> **Status:** Python, Bash, Terraform syntax/provider validation, and OPA policy tests run locally without cloud credentials. The assessment fixtures and reports are fictional. No Terraform plan, apply, destroy, live cloud scan, or deployment has been performed. Optional cloud deployment can incur charges.

---

## Project Overview & Objectives

- Practice cloud misconfiguration review safely using offline baseline vs. hardened JSON exports instead of exposing live cloud resources.
- Express secure-by-default AWS and Azure infrastructure using modular Terraform (`terraform/aws/`, `terraform/azure/`) and OPA/Rego policies (`policies/opa/`).
- Automate auditing, IAM wildcard detection, synthetic CloudTrail/Activity Log anomaly detection, remediation tracking, and Markdown/JSON report generation using standard-library Python.
- Map findings to official standards (CIS AWS/Azure Benchmarks, NIST CSF 2.0, MITRE ATT&CK Cloud, CSA CCM, AWS Well-Architected Security Pillar, MCSB, ISO/IEC 27001:2022 awareness, OWASP Cloud-Native).

---

## Technology Stack

| Layer | Technologies |
| :--- | :--- |
| Infrastructure as Code | Terraform (AWS primary, Azure equivalent) |
| Policy as Code | Open Policy Agent (Rego) |
| Offline Auditing & Automation | Python 3 (stdlib only), Bash, `jq` |
| Testing & CI | `pytest`, GitHub Actions (Terraform fmt/validate, OPA tests, Trivy configuration and secret scans) |
| Cloud Platforms Covered | AWS (IAM, S3, VPC, EC2, KMS, CloudTrail, Secrets Manager, GuardDuty, Config, Security Hub, Budgets) · Azure (Entra ID, RBAC, Storage, VNet/NSG, Key Vault, Defender, Policy, Locks) |

---

## Architecture Snapshot

```mermaid
flowchart LR
    IAC["Terraform Modules<br/>(AWS & Azure)"] --> POL["OPA / Rego Policies<br/>& CI Security Scans"]
    EXP["Offline Export Fixtures<br/>(Baseline & Hardened JSON)"] --> AUD["Python Audit Utilities<br/>(IAM / Storage / Config)"]
    LOG["Synthetic CloudTrail /<br/>Activity Log Events"] --> DET["Event Detector<br/>(scripts/auditing/event_detector.py)"]
    AUD --> DIFF["Before/After Diff &<br/>Report Generator"]
    DET --> REP["Markdown / JSON Reports<br/>& Remediation Register"]
    DIFF --> REP
```

All **9 architecture diagrams** (AWS, Azure, IAM, network segmentation, secure storage, logging pipeline, IR workflow, assessment lifecycle, before/after remediation) are in [`architecture/README.md`](architecture/README.md).

---

## Quick Start (Offline, No Cloud Resources)

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# 1. Run unit & regression tests
pytest -v

# 2. Run fixture validation script
bash scripts/validation/validate_fixtures.sh

# 3. Audit AWS & Azure baseline snapshots
python3 scripts/auditing/cloud_config_audit.py assessments/configuration-review/aws-baseline-config.json
python3 scripts/auditing/cloud_config_audit.py assessments/configuration-review/azure-baseline-config.json

# 4. Analyze synthetic IAM policy JSON for excessive privileges
python3 scripts/auditing/iam_policy_analyzer.py assessments/configuration-review/sample-iam-policy.json

# 5. Detect suspicious synthetic cloud events
python3 scripts/auditing/event_detector.py assessments/configuration-review/synthetic-cloud-events.json

# 6. Compare baseline vs. hardened AWS configs and export report
python3 scripts/remediation/remediation_diff.py \
  assessments/configuration-review/aws-baseline-config.json \
  assessments/configuration-review/aws-hardened-config.json
python3 scripts/remediation/report_generator.py \
  assessments/configuration-review/aws-baseline-config.json \
  --format markdown --output /tmp/aws-assessment.md
```

---

## Cloud Security Coverage & Findings Summary (Synthetic Fixtures)

Offline audit checks evaluate **12 core review areas**: excessive IAM permissions, missing MFA, unnecessary admin privileges, public storage access, overly permissive network rules, missing encryption, disabled audit logging, inadequate monitoring, insecure secret storage, missing backup policies, unused identities, and noncompliant configurations.

Measured locally on the synthetic AWS/Azure baseline vs. hardened fixtures — exact results are updated after verification in the section below.

---

## Automated Testing Results

Verified locally on Kali Linux (`Python 3.14.10`):
- **`pytest -v`:** **`12 passed`** (AWS/Azure baseline vs. hardened audits, IAM policy analyzer, synthetic event detector, remediation diff, Markdown report generator).
- **`validate_fixtures.sh`:** `6/6` JSON fixtures valid, `6/6` Terraform `.tf` files brace-balanced (basic check only), `0` forbidden `.tfstate`/`.tfvars` files.
- **CLI Smoke Measurements (synthetic fixtures):** AWS baseline `15 -> 0` findings resolved, Azure baseline `12 -> 0` findings resolved, IAM policy sample flagged `3` issues (`Critical`, `High`, `Medium`), Cloud event detector raised `5` alerts across `8` synthetic events.

---

OPA 1.9.0 syntax and 7 policy tests pass locally. Terraform 1.9.8 `fmt -check`, `init -backend=false`, and `validate` pass for both providers. These checks do not verify deployability, cost, or live cloud posture. [Generated fixture reports](reports/generated/README.md) record the measured offline outputs.

---

## Repository Navigation

| Directory | Contents |
| :--- | :--- |
| [`infrastructure/`](infrastructure/aws/README.md) | AWS & Azure isolated lab blueprints and service decisions |
| [`terraform/`](terraform/README.md) | Modular Terraform configs for AWS (primary) and Azure (equivalent) |
| [`policies/`](policies/README.md) | OPA/Rego policy-as-code checks for AWS and Azure |
| [`labs/`](labs/README.md) | 6 guided cloud security lab modules |
| [`assessments/`](assessments/configuration-review/README.md) | IAM review, storage review, synthetic baseline/hardened configs & events |
| [`scripts/`](scripts/auditing/cloud_config_audit.py) | Auditing, IAM analyzer, event detector, Bash validator, diff & report generators |
| [`architecture/`](architecture/README.md) | 9 Mermaid diagrams |
| [`threat-models/`](threat-models/README.md) | Cloud STRIDE threat model |
| [`reports/`](reports/README.md) | 19-section Markdown & PDF-ready HTML report templates + remediation register |
| [`checklists/`](checklists/README.md) | AWS, Azure, IAM, Storage, Network, Hardening checklists, IR playbook & risk matrix |
| [`compliance/`](compliance/README.md) | CIS AWS/Azure, NIST CSF 2.0, MITRE ATT&CK Cloud, CSA CCM, Well-Architected, MCSB, ISO 27001, OWASP Cloud-Native |
| [`tests/`](tests/) | `pytest` unit and regression tests |
| [`documentation/`](documentation/fundamentals.md) | Fundamentals (16 topics), tools (13 tools), cost management, glossary/troubleshooting/roadmap, interview & resume guide |
| [`resources/`](resources/README.md) | Verified official references |
| [`evidence/`](evidence/README.md) · [`screenshots/`](screenshots/README.md) | Evidence rules (zero fabricated screenshots) |

---

## Cost Considerations

- **Default mode:** Offline fixture and local tool execution; no cloud resources were created.
- **Optional live deployment:** cost and cleanup considerations live in [`documentation/cost-management.md`](documentation/cost-management.md).

---

## Limitations and Roadmap

- Terraform provider validation and OPA fixture checks are offline. No live AWS or Azure deployment has been verified.
- [Trivy configuration findings](documentation/iac-scan-notes.md) are informational in CI; Python, Terraform, OPA, and secret checks are failing gates. Checkov is not configured.
- Next steps: verify optional deployment and cleanup in a dedicated approved sandbox, then add sanitized live evidence and read-only collectors. Budget notifications do not stop charges.

---

## Ethical Usage Disclaimer

All templates, scripts, and assessments are strictly for **authorized**, isolated educational and defensive use. Never run cloud audits or deploy changes against accounts you do not own or have written authorization to assess. See [DISCLAIMER.md](DISCLAIMER.md) and [SECURITY.md](SECURITY.md).

---

## Author

Abhishek Thakur · BCA, Kurukshetra University · Diploma in Cybersecurity and Ethical Hacking · OSCP in preparation
GitHub: https://github.com/ThunderNox-cmd
