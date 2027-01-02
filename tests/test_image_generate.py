import json, pathlib
ROOT = pathlib.Path(__file__).parent.parent
SKILL = ROOT / "plugin/skills/image-generate"

def test_skill_english_only():
    for p in SKILL.rglob("*"):
        if p.is_file():
            assert all(ord(c) < 128 for c in p.read_text()), p

def test_no_sources_in_runtime():
    for p in SKILL.rglob("*"):
        if p.is_file():
            t = p.read_text()
            assert "docs/research" not in t and "docs/loom" not in t, p

def test_capabilities_declared():
    t = (SKILL / "SKILL.md").read_text()
    for cap in ["supports_seed", "supports_lora", "supports_reference",
                "supports_negative", "supports_estimate"]:
        assert cap in t

def test_sidecar_fields():
    sidecar = json.loads((SKILL / "templates/sidecar.json").read_text())
    for field in ["request_id", "prompt_sent", "backend", "model", "seed",
                  "degradations", "estimate", "actual_cost", "timestamp",
                  "output_file"]:
        assert field in sidecar

def test_manifest_shape():
    manifest = json.loads((SKILL / "templates/manifest.json").read_text())
    assert "capabilities" in manifest and "parameter_map" in manifest
    for model in manifest["models"]:
        for field in ["filename", "source", "hash", "license"]:
            assert field in model
