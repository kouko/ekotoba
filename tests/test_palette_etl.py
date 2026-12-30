"""Tests for pipeline/palettes.py ETL and plugin/skills/color-design/bin/palette CLI."""

import json
import subprocess
from pathlib import Path

from pipeline import palettes

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "plugin" / "skills" / "color-design" / "data"
BIN = ROOT / "plugin" / "skills" / "color-design" / "bin" / "palette"


def test_palette_corpus_and_sources_manifest():
    sources = json.loads((DATA_DIR / "sources.json").read_text(encoding="utf-8"))
    by_id = {s["id"]: s for s in sources["sources"]}
    assert set(by_id) == {
        "sanzo-wada",
        "chromotome",
        "nice-color-palettes",
        "primitives",
        "nippon-colors",
        "traditional-chinese-colors",
    }
    for s in by_id.values():
        assert s["license"] and s["license"] != "NONE"
        assert s["url"].startswith("https://")
        assert s["count"] > 0

    pal_lines = (DATA_DIR / "palettes.jsonl").read_text(encoding="utf-8").splitlines()
    col_lines = (DATA_DIR / "colors.jsonl").read_text(encoding="utf-8").splitlines()
    assert len(pal_lines) == 1609
    assert len(col_lines) == 372

    sample = json.loads(pal_lines[0])
    assert {"computed_metrics", "estimated_feel", "source_tags"} <= set(sample)
    assert sample["estimated_feel"]["basis"] == "ou-luo-cielab-approx + spread-heuristic"


def test_math_tagging_metrics_and_safety_flags():
    # Pure black/white fails PBR dielectric safe range
    m_bw, f_bw = palettes.compute_palette_metrics(["#000000", "#FFFFFF"])
    assert m_bw["pbr_safe"] is False
    assert m_bw["chromatic_count"] == 0
    assert m_bw["value_span"] == "high"
    assert f_bw["basis"] == "ou-luo-cielab-approx + spread-heuristic"

    # Safe mid-tone warm + cool contrast
    m_wc, f_wc = palettes.compute_palette_metrics(["#233B32", "#C9B896", "#B84A2E"])
    assert m_wc["pbr_safe"] is True
    assert m_wc["swatch_count"] == 3
    assert m_wc["value_span"] == "high"
    assert f_wc["tension"] in {"medium", "high"}

    # Deterministic re-computation
    m2, f2 = palettes.compute_palette_metrics(["#233B32", "#C9B896", "#B84A2E"])
    assert (m_wc, f_wc) == (m2, f2)


def test_offline_cli_search_show_color_sources():
    r = subprocess.run([str(BIN), "search", "--count", "3", "--pbr-safe", "--sample", "3", "--seed", "7", "--json"], capture_output=True, text=True)
    assert r.returncode == 0
    data = json.loads(r.stdout)
    assert len(data["results"]) == 3
    pid = data["results"][0]["id"]

    # Seed determinism
    r2 = subprocess.run([str(BIN), "search", "--count", "3", "--pbr-safe", "--sample", "3", "--seed", "7", "--json"], capture_output=True, text=True)
    assert [x["id"] for x in json.loads(r2.stdout)["results"]] == [x["id"] for x in data["results"]]

    # Show
    r_show = subprocess.run([str(BIN), "show", pid, "--json"], capture_output=True, text=True)
    assert r_show.returncode == 0
    assert json.loads(r_show.stdout)["id"] == pid

    # Empty search returns exit 1
    r_empty = subprocess.run([str(BIN), "search", "--count", "99"], capture_output=True, text=True)
    assert r_empty.returncode == 1

    # Colour name & nearest HEX lookup
    r_col = subprocess.run([str(BIN), "color", "朱", "--culture", "jp", "--json"], capture_output=True, text=True)
    assert r_col.returncode == 0
    assert json.loads(r_col.stdout)["total"] >= 1

    r_hex = subprocess.run([str(BIN), "color", "#AB3B3A", "--culture", "jp", "--limit", "3", "--json"], capture_output=True, text=True)
    assert r_hex.returncode == 0
    assert json.loads(r_hex.stdout)["results"][0]["delta_e"] == 0.0

    # Sources
    r_src = subprocess.run([str(BIN), "sources", "--json"], capture_output=True, text=True)
    assert r_src.returncode == 0
    assert len(json.loads(r_src.stdout)["sources"]) == 6
