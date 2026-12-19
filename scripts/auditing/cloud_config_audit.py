#!/usr/bin/env python3
"""Offline cloud configuration auditor for exported AWS and Azure JSON snapshots."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any


def load_json(path: Path) -> dict[str, Any]:
    if not path.is_file():
        raise FileNotFoundError(f"File not found: {path}")
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("Root JSON value must be an object.")
    return data


def audit_cloud_config(cfg: dict[str, Any]) -> list[dict[str, str]]:
    if not isinstance(cfg, dict):
        raise ValueError("Cloud configuration must be a JSON object.")
    provider = str(cfg.get("provider", "unknown")).lower()
    if provider not in {"aws", "azure"}:
        raise ValueError("provider must be aws or azure")
    for section in ("iam", "storage", "network", "logging", "secrets", "backup"):
        if not isinstance(cfg.get(section, {}), dict):
            raise ValueError(f"{section} must be an object")
    for section, field in (("iam", "wildcard_admin_policies"), ("iam", "unused_identities")):
        count = cfg.get(section, {}).get(field, 0)
        if type(count) is not int or count < 0:
            raise ValueError(f"{section}.{field} must be a non-negative integer")
    findings: list[dict[str, str]] = []

    iam = cfg.get("iam", {})
    if not iam.get("mfa_enforced", False):
        findings.append({"id": "CLD-IAM-01", "severity": "High", "area": "IAM", "detail": "MFA is not enforced for privileged/human identities.", "cis": "CIS IAM"})
    if iam.get("wildcard_admin_policies", 0) > 0:
        findings.append({"id": "CLD-IAM-02", "severity": "High", "area": "IAM", "detail": f"{iam['wildcard_admin_policies']} wildcard administrator policy(ies) found.", "cis": "CIS IAM"})
    if iam.get("unused_identities", 0) > 0:
        findings.append({"id": "CLD-IAM-03", "severity": "Medium", "area": "IAM", "detail": f"{iam['unused_identities']} unused identity(ies) remain active.", "cis": "CIS IAM"})

    storage = cfg.get("storage", {})
    if not storage.get("block_public_access", False):
        findings.append({"id": "CLD-STG-01", "severity": "Critical", "area": "Storage", "detail": "Public storage access block is disabled.", "cis": "CIS Storage"})
    if not storage.get("encryption_enabled", False):
        findings.append({"id": "CLD-STG-02", "severity": "High", "area": "Storage", "detail": "Storage encryption at rest is disabled.", "cis": "CIS Storage"})
    if not storage.get("https_only", False):
        findings.append({"id": "CLD-STG-03", "severity": "Medium", "area": "Storage", "detail": "HTTPS-only / TLS transport enforcement is disabled.", "cis": "CIS Storage"})
    if not storage.get("versioning_enabled", False):
        findings.append({"id": "CLD-STG-04", "severity": "Low", "area": "Storage", "detail": "Object versioning is disabled.", "cis": "CIS Storage"})

    net = cfg.get("network", {})
    if net.get("open_ssh_to_internet", False):
        findings.append({"id": "CLD-NET-01", "severity": "High", "area": "Network", "detail": "SSH (22/tcp) is exposed to the internet.", "cis": "CIS Networking"})
    if not net.get("flow_logs_enabled", False):
        findings.append({"id": "CLD-NET-02", "severity": "Low", "area": "Network", "detail": "Network flow logging is disabled.", "cis": "CIS Networking"})

    logging_cfg = cfg.get("logging", {})
    if provider == "aws":
        if not logging_cfg.get("cloudtrail_enabled", False):
            findings.append({"id": "CLD-LOG-01", "severity": "High", "area": "Logging", "detail": "Multi-region AWS CloudTrail is disabled.", "cis": "CIS Logging"})
        if not logging_cfg.get("log_file_validation", False):
            findings.append({"id": "CLD-LOG-02", "severity": "Medium", "area": "Logging", "detail": "CloudTrail log file validation is disabled.", "cis": "CIS Logging"})
    elif provider == "azure":
        if not logging_cfg.get("activity_log_enabled", False):
            findings.append({"id": "CLD-LOG-01", "severity": "High", "area": "Logging", "detail": "Azure Activity Log export is disabled.", "cis": "CIS Monitoring"})
    if not logging_cfg.get("monitoring_alerts_enabled", False):
        findings.append({"id": "CLD-LOG-03", "severity": "Medium", "area": "Monitoring", "detail": "Security alerting/monitoring rules are disabled.", "cis": "CIS Monitoring"})

    secrets = cfg.get("secrets", {})
    if secrets.get("plaintext_env_secrets_found", False):
        findings.append({"id": "CLD-SEC-01", "severity": "High", "area": "Secrets", "detail": "Plaintext secrets detected in configuration/env.", "cis": "CIS Security"})
    if not secrets.get("managed_secrets_service", False):
        findings.append({"id": "CLD-SEC-02", "severity": "Medium", "area": "Secrets", "detail": "Managed secrets service (Secrets Manager / Key Vault) is not enabled.", "cis": "CIS Security"})
    if provider == "azure" and not secrets.get("purge_protection_enabled", False):
        findings.append({"id": "CLD-SEC-03", "severity": "Medium", "area": "Secrets", "detail": "Azure Key Vault purge protection is disabled.", "cis": "CIS Security"})

    backup = cfg.get("backup", {})
    if not backup.get("backup_policy_enabled", False):
        findings.append({"id": "CLD-BKP-01", "severity": "Medium", "area": "Backup", "detail": "Automated backup policy is not enabled.", "cis": "NIST CSF PR.DS"})

    return findings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Audit exported AWS/Azure JSON configuration snapshots.")
    parser.add_argument("config_path", type=Path, help="Path to exported cloud config JSON.")
    parser.add_argument("--json", action="store_true", help="Print findings as JSON.")
    args = parser.parse_args(argv)

    try:
        cfg = load_json(args.config_path)
    except (FileNotFoundError, json.JSONDecodeError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    try:
        findings = audit_cloud_config(cfg)
    except ValueError as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    if args.json:
        print(json.dumps({"provider": cfg.get("provider", "unknown"), "count": len(findings), "findings": findings}, indent=2))
        return 0

    print(f"Cloud Config Audit [{cfg.get('provider', 'unknown').upper()} — {cfg.get('account_alias', 'unknown')}] ({len(findings)} finding(s))")
    for f in findings:
        print(f"- [{f['severity']}] {f['id']} ({f['area']}): {f['detail']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
