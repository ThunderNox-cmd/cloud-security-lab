import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts" / "auditing"))
sys.path.insert(0, str(ROOT / "scripts" / "remediation"))

from cloud_config_audit import load_json
from remediation_diff import compare_configs
from report_generator import build_report_data, render_markdown


def test_remediation_diff_aws_resolves_all():
    before = load_json(ROOT / "assessments" / "configuration-review" / "aws-baseline-config.json")
    after = load_json(ROOT / "assessments" / "configuration-review" / "aws-hardened-config.json")
    diff = compare_configs(before, after)
    assert diff["before_count"] > 0
    assert diff["after_count"] == 0
    assert len(diff["resolved"]) == diff["before_count"]


def test_report_generator_outputs_markdown():
    cfg = load_json(ROOT / "assessments" / "configuration-review" / "aws-baseline-config.json")
    data = build_report_data(cfg)
    md = render_markdown(data)
    assert "# Cloud Security Configuration Report (AWS)" in md
    assert "CLD-STG-01" in md
