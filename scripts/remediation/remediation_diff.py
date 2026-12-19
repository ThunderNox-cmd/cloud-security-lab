#!/usr/bin/env python3
"""Compare baseline vs. hardened cloud configuration JSON snapshots."""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "auditing"))
from cloud_config_audit import audit_cloud_config, load_json  # noqa: E402


def compare_configs(before: dict[str, Any], after: dict[str, Any]) -> dict[str, Any]:
    b_map = {f["id"]: f for f in audit_cloud_config(before)}
    a_map = {f["id"]: f for f in audit_cloud_config(after)}
    return {
        "before_count": len(b_map),
        "after_count": len(a_map),
        "resolved": [b_map[k] for k in sorted(b_map.keys() - a_map.keys())],
        "remaining": [a_map[k] for k in sorted(b_map.keys() & a_map.keys())],
        "regressions": [a_map[k] for k in sorted(a_map.keys() - b_map.keys())],
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Diff baseline vs. hardened cloud snapshots.")
    parser.add_argument("baseline_path", type=Path)
    parser.add_argument("hardened_path", type=Path)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        diff = compare_configs(load_json(args.baseline_path), load_json(args.hardened_path))
    except (FileNotFoundError, json.JSONDecodeError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    if args.json:
        print(json.dumps(diff, indent=2))
        return 0

    print(f"Remediation Diff: {diff['before_count']} -> {diff['after_count']} finding(s)")
    print(f"Resolved ({len(diff['resolved'])}):")
    for r in diff["resolved"]:
        print(f"  + {r['id']} ({r['area']}): {r['detail']}")
    if diff["remaining"]:
        print(f"Remaining ({len(diff['remaining'])}):")
        for r in diff["remaining"]:
            print(f"  = {r['id']}")
    if diff["regressions"]:
        print(f"Regressions ({len(diff['regressions'])}):")
        for r in diff["regressions"]:
            print(f"  ! {r['id']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
