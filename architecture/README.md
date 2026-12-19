# Cloud Security Architecture Diagrams (9 Diagrams)

## 1. AWS Infrastructure Architecture
```mermaid
flowchart TB
    subgraph AWS["AWS Sandbox Account (us-east-1)"]
        IAM["IAM Read-Only Role (MFA)"]
        CT["Multi-Region CloudTrail"] --> S3["Private S3 Log Bucket<br/>(BPA + KMS + Versioning)"]
        KMS["KMS Key (Rotation ON)"] --> S3
        KMS --> SM["Secrets Manager"]
        VPC["VPC 10.20.0.0/16"] --> SUB["Private Subnet 10.20.1.0/24"]
        SUB --> SG["Restricted SG (No 0.0.0.0/0 SSH)"]
        BUD["AWS Budgets ($5 Alert)"]
    end
```

## 2. Azure Infrastructure Architecture
```mermaid
flowchart TB
    subgraph AZ["Azure Sandbox Resource Group"]
        ENTRA["Entra ID + Azure RBAC"]
        MI["Managed Identity"]
        VNET["VNet 10.30.0.0/16"] --> NSG["NSG (Deny Internet SSH)"]
        ST["Storage Account<br/>(Private + TLS 1.2 + HTTPS)"]
        KV["Key Vault<br/>(RBAC + Soft-Delete + Purge Protect + Lock)"]
    end
```

## 3. IAM Permission Relationships
```mermaid
flowchart LR
    U["Human User + MFA"] -->|"STS AssumeRole"| R["Read-Only Auditor Role"]
    R --> P["SecurityAudit Policy"]
    P -->|"Read-only"| RES["Cloud Config Metadata"]
```

## 4. Network Segmentation
```mermaid
flowchart LR
    NET["Internet"] -.->|"BLOCKED (22/tcp)"| SG["SG / NSG"]
    ADM["Admin CIDR (443/tcp)"] -->|"ALLOWED"| SG
    SG --> PRIV["Private Subnet Workloads"]
```

## 5. Secure Storage Architecture
```mermaid
flowchart LR
    C["Authorized Client (TLS)"] --> BPA["Block Public Access"]
    BPA --> POL["Deny Non-TLS Policy"]
    POL --> ENC["KMS / Platform Encryption"]
    ENC --> VER["Versioned Bucket / Blob"]
```

## 6. Cloud Logging Pipeline
```mermaid
flowchart LR
    API["Cloud API Calls"] --> CT["CloudTrail / Activity Log"]
    CT --> STG["Encrypted Log Storage"]
    CT --> DET["Event Detector / Alerts"]
    DET --> IR["Analyst Triage"]
```

## 7. Incident Response Workflow
```mermaid
flowchart LR
    D["Detect Alert"] --> T["Triage vs Change Ticket"]
    T --> C["Contain (Revoke / Isolate)"]
    C --> I["Investigate Logs"]
    I --> R["Remediate & Retest"]
```

## 8. Cloud Security Assessment Lifecycle
```mermaid
flowchart LR
    S["Scope & Auth"] --> E["Export Configs (Read-Only)"]
    E --> A["Audit & Policy Checks"]
    A --> V["Validate & Risk Score"]
    V --> P["Report & Remediate"]
```

## 9. Before-and-After Remediation Architecture
```mermaid
flowchart LR
    subgraph Before["Baseline Fixture (Insecure)"]
        B1["Open SSH / Public Storage / No MFA / No Trail"]
    end
    subgraph After["Hardened State"]
        A1["Private Storage / KMS / MFA / CloudTrail / Budget"]
    end
    Before -->|"Terraform + OPA + Diff"| After
```
