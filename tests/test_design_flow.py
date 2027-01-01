from pathlib import Path

SKILL = Path("plugin/skills/design-flow/SKILL.md").read_text(encoding="utf-8")
BRIEF = Path("plugin/skills/design-flow/templates/brief.md").read_text(encoding="utf-8")
RECORD = Path("plugin/skills/design-flow/templates/decision-record.md").read_text(encoding="utf-8")


def test_gates_and_verdicts_present():
    for token in ["G0", "G1", "G2", "G3", "G4", "PASS", "CONCERNS", "FAIL"]:
        assert token in SKILL


def test_execution_rules_distributed_not_appendix():
    assert "## Execution rules" not in SKILL
    for token in ["Light vs skip", "Gate judge", "CONCERNS vs FAIL",
                  "Waive", "Small changes after lock", "measurement method"]:
        assert token in SKILL


def test_caller_contract_before_brief():
    assert SKILL.index("## Caller contract") < SKILL.index("## The brief")


def test_brief_criteria_have_measurement_method():
    assert "Measurement method" in BRIEF
    assert "never must" in BRIEF


def test_templates_cover_ownership_and_all_gates():
    assert "Decision ownership" in BRIEF
    for gate in ["G1", "G2", "G3", "G4"]:
        assert gate in RECORD
