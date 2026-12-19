#!/usr/bin/env python3
"""Check expected OPA deny counts against fictional baseline/hardened fixtures."""

from pathlib import Path
import argparse
import subprocess

ROOT = Path(__file__).resolve().parents[2]
EXPECTED = {("aws", "baseline"): 5, ("aws", "hardened"): 0,
            ("azure", "baseline"): 4, ("azure", "hardened"): 0}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--opa", default="opa")
    args = parser.parse_args()
    for (provider, state), expected in EXPECTED.items():
        fixture = ROOT / "assessments" / "configuration-review" / f"{provider}-{state}-config.json"
        command = [args.opa, "eval", "-f", "raw", "-i", str(fixture), "-d", str(ROOT / "policies" / "opa"), f"count(data.cloud.{provider}.deny)"]
        actual = int(subprocess.run(command, check=True, capture_output=True, text=True).stdout.strip())
        print(f"{provider} {state}: {actual} denials (expected {expected})")
        if actual != expected:
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
