import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "auditing"))

from cloud_config_audit import audit_cloud_config, load_json


def test_aws_baseline_and_hardened():
    base = load_json(ROOT / "assessments" / "configuration-review" / "aws-baseline-config.json")
    hard = load_json(ROOT / "assessments" / "configuration-review" / "aws-hardened-config.json")
    base_ids = {f["id"] for f in audit_cloud_config(base)}
    assert "CLD-STG-01" in base_ids
    assert "CLD-LOG-01" in base_ids
    assert "CLD-NET-01" in base_ids
    assert audit_cloud_config(hard) == []


def test_azure_baseline_and_hardened():
    base = load_json(ROOT / "assessments" / "configuration-review" / "azure-baseline-config.json")
    hard = load_json(ROOT / "assessments" / "configuration-review" / "azure-hardened-config.json")
    base_ids = {f["id"] for f in audit_cloud_config(base)}
    assert "CLD-SEC-03" in base_ids
    assert audit_cloud_config(hard) == []
