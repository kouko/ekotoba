"""The plugin as it is installed: manifests, notices, and what the skill tells an agent to use.

Whether an agent finds the right word for a description is a question of meaning,
so fresh agents check that. Here the examples and paths in the skill are real.
"""

import json
import re
import shlex
from pathlib import Path

import pytest

from ekotoba.cli import PLUGIN, _verifier, main
from ekotoba.dataset import load
from test_sources import rows_in

ROOT = PLUGIN.parent
SKILL = PLUGIN / "skills" / "visual-vocabulary" / "SKILL.md"
RECORDS_GUIDE = SKILL.parent / "references" / "styles-and-authors.md"
SOURCES = json.loads((PLUGIN / "data" / "sources.json").read_text(encoding="utf-8"))


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def test_marketplace_offers_the_plugin_with_its_skill():
    [offered] = read_json(ROOT / ".claude-plugin" / "marketplace.json")["plugins"]
    plugin = Path(ROOT, offered["source"])
    header = SKILL.read_text(encoding="utf-8").split("---")[1]

    assert plugin.resolve() == PLUGIN
    assert read_json(plugin / ".claude-plugin" / "plugin.json")["name"] == offered["name"] == "ekotoba"
    assert "\nname: visual-vocabulary\n" in header and "\ndescription: " in header


# Acceptance 2


def test_every_example_command_in_the_skill_finds_something(tmp_path):
    [block] = re.findall(r"```sh\n(.*?)```", SKILL.read_text(encoding="utf-8"), re.DOTALL)
    commands = [shlex.split(line, comments=True) for line in block.splitlines()]

    assert {arguments[1] for arguments in commands} == {"search", "show", "styles", "check", "sources"}
    for program, *arguments in commands:
        assert Path(program.replace("${CLAUDE_PLUGIN_ROOT}", str(PLUGIN))) == PLUGIN / "bin" / "ekotoba"
        assert main(arguments, local_wiki=tmp_path / "absent.jsonl") == 0, arguments


# Acceptance 10


def read_as_the_skill_says(text):
    """Return the ids of the entries whose lines, or whose separate descriptions, hold `text`."""
    data = PLUGIN / "data"
    catalogue = read_json(data / "catalogue.json")
    files = [category["file"] for domain in catalogue["domains"] for category in domain["categories"]]
    return {row["id"] for file in files + catalogue["description_files"] for row in rows_in(data / file)
            if text in json.dumps(row, ensure_ascii=False)}


@pytest.mark.parametrize("text", ["ジト目", "鄙夷", "上眼瞼畫成平直一線"], ids=["name", "synonym", "description-file"])
def test_fallback_reads_files_without_scripts(capsys, tmp_path, text):
    main(["search", text, "--json"], local_wiki=tmp_path / "absent.jsonl")
    [found] = json.loads(capsys.readouterr().out)["results"]

    assert found["anime_tag"] == "jitome"
    assert found["id"] in read_as_the_skill_says(text)


def test_pattern_for_a_middle_dot_finds_the_name_without_scripts():
    pattern = re.search(r"like `(\S+\.\S+)`", SKILL.read_text(encoding="utf-8")).group(1)
    creators = (PLUGIN / "data" / "visual-creators" / "creator.jsonl").read_text(encoding="utf-8").splitlines()

    assert ["Lotte Reiniger"] == [json.loads(line)["names"]["en"]["value"] for line in creators if re.search(pattern, line)]


def test_files_named_by_the_skill_exist():
    texts = [path.read_text(encoding="utf-8") for path in (SKILL, RECORDS_GUIDE)]
    named = set(re.findall(r"`(data/[\w./-]+)`", "\n".join(texts)))

    assert f"({RECORDS_GUIDE.relative_to(SKILL.parent)})" in texts[0]
    assert {"data/catalogue.json", "data/excluded.jsonl", "data/held.jsonl"} <= named
    assert {f"data/records/{name}.jsonl" for name in ("styles", "terms", "creators")} <= named
    assert [path for path in sorted(named) if not (PLUGIN / path).exists()] == []


# Acceptance 1 and 9 of the expansion


@pytest.mark.parametrize("family", ["photography", "3d-games"])
def test_pattern_for_a_family_finds_its_verified_styles_without_scripts(capsys, tmp_path, family):
    main(["styles", family, "--json"], local_wiki=tmp_path / "absent.jsonl")
    listed = {style["id"] for style in json.loads(capsys.readouterr().out)["results"]}
    [pattern] = re.findall(r"```regex\n(.*)\n```", RECORDS_GUIDE.read_text(encoding="utf-8"))
    lines = (PLUGIN / "data" / "records" / "styles.jsonl").read_text(encoding="utf-8").splitlines()

    assert listed
    assert {json.loads(line)["id"] for line in lines if re.search(pattern.replace("FAMILY", family), line)} == listed


def test_creator_is_found_only_in_the_domain_that_the_skill_names(capsys, tmp_path):
    [domain] = set(re.findall(r"Search with `--domain ([\w-]+)`", SKILL.read_text(encoding="utf-8")))

    def search(*options):
        assert main(["search", "新海誠", *options, "--json"], local_wiki=tmp_path / "absent.jsonl") == 0
        return json.loads(capsys.readouterr().out)

    [creator] = search("--domain", domain)["results"]
    assert (creator["names"]["ja"], creator["verified_by"]) == ("新海誠", "ai")
    assert (search()["results"], search()["creator_total"]) == ([], 1)
    assert creator["id"] in read_as_the_skill_says("新海誠")


def test_readme_counts_are_those_of_the_dataset():
    dataset = load(PLUGIN / "data")
    records = {kind: rows_in(PLUGIN / "data" / "records" / f"{kind}.jsonl") for kind in ("styles", "terms", "creators")}
    words, creators = (len(dataset.domain_entries[domain]) for domain in ("visual-basics", "visual-creators"))
    common = sum(record["common"] for record in records["styles"])
    verified = {
        kind: sum(record["visual_traits"]["zh"] is not None and all(
            text and text["verified_by"] for text in record["visual_traits"].values()
        ) for record in rows)
        for kind, rows in records.items()
    }
    verified["creators"] = sum(_verifier(record) is not None for record in records["creators"])  # some have no traits
    readme = (ROOT / "README.md").read_text(encoding="utf-8")

    assert verified["styles"] == common
    for text in (
        f"共 {words:,} 筆詞彙", f"共 {creators:,} 位創作者", f"{len(records['styles'])} 筆畫風紀錄",
        f"其中 {common} 種常用畫風", f"{verified['terms']} 個構圖、打光", f"{verified['creators']} 位創作者已查證",
    ):
        assert text in readme, text


# Acceptance 12


def test_every_source_has_a_notice():
    notices = (PLUGIN / "NOTICES.md").read_text(encoding="utf-8")

    sections = {part.split("\n", 1)[0].strip(): part for part in re.split(r"^## ", notices, flags=re.MULTILINE)[1:]}
    for source_id, source in SOURCES.items():
        needed = [source[field] for field in ("name", "url", "licence", "version", "retrieved") if source.get(field)]
        if source["licence"] == "MIT":
            needed += ["Copyright (c) ", "Permission is hereby granted", 'THE SOFTWARE IS PROVIDED "AS IS"']
        assert [text for text in needed if text not in sections.get(source_id, "")] == [], source_id
    derived = notices.split("\n## wangjue520\n")[1].split("\n## ")[0]
    assert "Copyright (c) 2026 wangjue520" in derived and "Copyright (c) 2026 amenorira" in derived
    amenorira = notices.split("\n## amenorira\n")[1].split("\n## ")[0]
    assert "MITNC-1.0" in amenorira and "\n2. NO CLAUDE EXCLUSION" in amenorira
    assert "https://creativecommons.org/licenses/by-sa/4.0/" in notices
