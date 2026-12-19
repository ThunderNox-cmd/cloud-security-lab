#!/usr/bin/env python3
"""Detect suspicious patterns in synthetic CloudTrail / Azure Activity JSON events."""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path
from typing import Any

HIGH_RISK_EVENTS = {
    "StopLogging": ("Critical", "Audit Logging Disabled"),
    "DeleteTrail": ("Critical", "Audit Trail Deleted"),
    "PutUserPolicy": ("High", "IAM Policy Modification"),
    "AttachRolePolicy": ("High", "IAM Role Policy Attached"),
    "PutBucketAcl": ("High", "Storage Permission Changed"),
    "PutBucketPolicy": ("High", "Storage Policy Changed"),
    "AuthorizeSecurityGroupIngress": ("Medium", "Network Security Rule Modified"),
}


def detect_events(events: list[dict[str, Any]], failure_threshold: int = 3) -> list[dict[str, str]]:
    if not isinstance(events, list) or any(not isinstance(event, dict) for event in events):
        raise ValueError("events must be a list of objects")
    if failure_threshold <= 0:
        raise ValueError("failure_threshold must be positive")
    alerts: list[dict[str, str]] = []
    failed_auth: Counter[tuple[str, str]] = Counter()

    for evt in events:
        name = str(evt.get("event_name", ""))
        result = str(evt.get("result", "")).lower()
        actor = str(evt.get("actor", "unknown"))
        src = str(evt.get("source_ip", "unknown"))
        ts = str(evt.get("timestamp", ""))

        if name == "ConsoleLogin" and result == "failure":
            failed_auth[(actor, src)] += 1
        elif name in HIGH_RISK_EVENTS:
            sev, rule = HIGH_RISK_EVENTS[name]
            alerts.append({
                "severity": sev,
                "rule": rule,
                "event_name": name,
                "timestamp": ts,
                "detail": f"Actor '{actor}' executed '{name}' on '{evt.get('resource', 'unknown')}'.",
            })

    for (actor, src), count in failed_auth.items():
        if count >= failure_threshold:
            alerts.append({
                "severity": "Medium",
                "rule": "Repeated Failed Cloud Logins",
                "event_name": "ConsoleLogin",
                "timestamp": "aggregated",
                "detail": f"{count} failed logins for '{actor}' from '{src}' (threshold {failure_threshold}).",
            })

    return alerts


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Analyze synthetic cloud audit events.")
    parser.add_argument("events_path", type=Path, help="Path to JSON events file.")
    parser.add_argument("--failure-threshold", type=int, default=3)
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    try:
        if not args.events_path.is_file():
            raise FileNotFoundError(f"Events file not found: {args.events_path}")
        raw = json.loads(args.events_path.read_text(encoding="utf-8"))
        events = raw.get("events", []) if isinstance(raw, dict) else raw
        alerts = detect_events(events, failure_threshold=args.failure_threshold)
    except (FileNotFoundError, json.JSONDecodeError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    if args.json:
        print(json.dumps({"events_scanned": len(events), "alerts": alerts}, indent=2))
        return 0

    print(f"Cloud Event Detection — scanned {len(events)} event(s), raised {len(alerts)} alert(s)")
    for a in alerts:
        print(f"- [{a['severity']}] {a['rule']} ({a['event_name']}): {a['detail']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
