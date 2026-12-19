#!/usr/bin/env python3
"""Analyze AWS-style IAM policy JSON for wildcard or destructive permissions."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any


def _to_list(value: Any) -> list[str]:
    if isinstance(value, str):
        return [value]
    if isinstance(value, list):
        return [str(v) for v in value]
    return []


def analyze_iam_policy(policy: dict[str, Any]) -> list[dict[str, str]]:
    statements = policy.get("Statement", [])
    if isinstance(statements, dict):
        statements = [statements]
    if not isinstance(statements, list):
        raise ValueError("Policy 'Statement' must be a list or object.")

    issues: list[dict[str, str]] = []
    for idx, stmt in enumerate(statements):
        if not isinstance(stmt, dict):
            raise ValueError(f"Statement {idx} must be an object.")
        if str(stmt.get("Effect", "")).lower() != "allow":
            continue
        sid = str(stmt.get("Sid", f"Statement-{idx}"))
        actions = _to_list(stmt.get("Action"))
        resources = _to_list(stmt.get("Resource"))

        if "*" in actions and "*" in resources:
            issues.append({"sid": sid, "severity": "Critical", "issue": "Full wildcard admin access (Action='*', Resource='*')."})
            continue
        if any(a.endswith(":*") for a in actions) or "*" in actions:
            issues.append({"sid": sid, "severity": "High", "issue": f"Wildcard actions granted: {', '.join(actions)}."})
        if "*" in resources:
            issues.append({"sid": sid, "severity": "Medium", "issue": f"Broad resource scope (Resource='*') for actions: {', '.join(actions)}."})
        destructive = [a for a in actions if any(k in a.lower() for k in ("delete", "putpolicy", "attachrolepolicy"))]
        if destructive and "*" in resources:
            issues.append({"sid": sid, "severity": "High", "issue": f"Destructive/privileged action(s) on '*': {', '.join(destructive)}."})
    return issues


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Analyze IAM policy JSON for excessive privileges.")
    parser.add_argument("policy_path", type=Path, help="Path to IAM policy JSON file.")
    parser.add_argument("--json", action="store_true", help="Output JSON.")
    args = parser.parse_args(argv)

    try:
        if not args.policy_path.is_file():
            raise FileNotFoundError(f"Policy file not found: {args.policy_path}")
        policy = json.loads(args.policy_path.read_text(encoding="utf-8"))
        issues = analyze_iam_policy(policy)
    except (FileNotFoundError, json.JSONDecodeError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    if args.json:
        print(json.dumps({"issues": issues}, indent=2))
        return 0

    print(f"IAM Policy Analysis ({len(issues)} issue(s))")
    for item in issues:
        print(f"- [{item['severity']}] {item['sid']}: {item['issue']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
