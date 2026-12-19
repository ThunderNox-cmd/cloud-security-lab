#!/usr/bin/env python3
"""Generate Markdown or JSON security assessment reports from cloud config snapshots."""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "auditing"))
from cloud_config_audit import audit_cloud_config, load_json  # noqa: E402


def build_report_data(cfg: dict[str, Any]) -> dict[str, Any]:
    findings = audit_cloud_config(cfg)
    counts = dict(Counter(f["severity"] for f in findings))
    return {
        "provider": str(cfg.get("provider", "unknown")).upper(),
        "account_alias": cfg.get("account_alias", "unknown"),
        "dataset_type": cfg.get("dataset_type", "unknown"),
        "total_findings": len(findings),
        "by_severity": counts,
        "findings": findings,
    }


def render_markdown(data: dict[str, Any]) -> str:
    lines = [
        f"# Cloud Security Configuration Report ({data['provider']})",
        "",
        f"- **Account Alias:** `{data['account_alias']}`",
        f"- **Dataset Type:** `{data['dataset_type']}`",
        f"- **Total Findings:** {data['total_findings']}",
        "",
        "## Severity Summary",
        "",
        "| Severity | Count |",
        "| :--- | :---: |",
    ]
    for sev, cnt in data["by_severity"].items():
        lines.append(f"| {sev} | {cnt} |")
    lines.extend([
        "",
        "## Findings",
        "",
        "| ID | Area | Severity | Reference | Detail |",
        "| :--- | :--- | :--- | :--- | :--- |",
    ])
    for f in data["findings"]:
        lines.append(f"| `{f['id']}` | {f['area']} | {f['severity']} | {f['cis']} | {f['detail']} |")
    return "\n".join(lines) + "\n"


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Generate Markdown or JSON cloud audit report.")
    parser.add_argument("config_path", type=Path)
    parser.add_argument("--format", choices=("markdown", "json"), default="markdown")
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args(argv)

    try:
        data = build_report_data(load_json(args.config_path))
    except (FileNotFoundError, json.JSONDecodeError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    rendered = json.dumps(data, indent=2) if args.format == "json" else render_markdown(data)
    if args.output is not None:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(rendered, encoding="utf-8")
        print(f"Report written to {args.output}")
    else:
        print(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
