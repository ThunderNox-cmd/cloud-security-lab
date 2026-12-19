import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "auditing"))

from event_detector import detect_events


def test_detects_synthetic_cloud_alerts():
    data = json.loads((ROOT / "assessments" / "configuration-review" / "synthetic-cloud-events.json").read_text(encoding="utf-8"))
    alerts = detect_events(data["events"], failure_threshold=3)
    rules = {a["rule"] for a in alerts}
    assert "Audit Logging Disabled" in rules
    assert "IAM Policy Modification" in rules
    assert "Storage Permission Changed" in rules
    assert "Network Security Rule Modified" in rules
    assert "Repeated Failed Cloud Logins" in rules
