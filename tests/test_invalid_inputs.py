import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "auditing"))
from cloud_config_audit import audit_cloud_config
from event_detector import detect_events
from iam_policy_analyzer import analyze_iam_policy


@pytest.mark.parametrize("config", [
    {"provider": "unknown"},
    {"provider": "aws", "iam": "wrong"},
    {"provider": "azure", "iam": {"wildcard_admin_policies": "two"}},
])
def test_cloud_audit_rejects_malformed_sections(config):
    with pytest.raises(ValueError):
        audit_cloud_config(config)


def test_iam_analysis_rejects_malformed_statement():
    with pytest.raises(ValueError, match="Statement 0"):
        analyze_iam_policy({"Statement": ["not-an-object"]})


@pytest.mark.parametrize("events,threshold", [(["wrong"], 3), ([], 0)])
def test_event_detector_rejects_invalid_inputs(events, threshold):
    with pytest.raises(ValueError):
        detect_events(events, failure_threshold=threshold)
