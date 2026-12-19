import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "auditing"))

from iam_policy_analyzer import analyze_iam_policy


def test_detects_wildcard_and_broad_permissions():
    policy = json.loads((ROOT / "assessments" / "configuration-review" / "sample-iam-policy.json").read_text(encoding="utf-8"))
    issues = analyze_iam_policy(policy)
    severities = {i["severity"] for i in issues}
    assert "Critical" in severities
    assert "High" in severities
    assert not any(i["sid"] == "ScopedReadOnlyLogs" for i in issues)
