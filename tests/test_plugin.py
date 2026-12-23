"""The plugin as it is installed: manifests, notices, and what the skill tells an agent to use.

Whether an agent finds the right word for a description is a question of meaning,
so fresh agents check that. Here the examples and paths in the skill are real.
"""

import json
import re
import shlex
from pathlib import Path

import pytest

from ekotoba.cli import PLUGIN, main

ROOT = PLUGIN.parent
SKILL = PLUGIN / "skills" / "visual-vocabulary" / "SKILL.md"
SOURCES = json.loads((PLUGIN / "data" / "sources.json").read_text(encoding="utf-8"))


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def rows(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]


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

    assert {arguments[1] for arguments in commands} == {"search", "show", "check", "sources"}
    for program, *arguments in commands:
        assert Path(program.replace("${CLAUDE_PLUGIN_ROOT}", str(PLUGIN))) == PLUGIN / "bin" / "ekotoba"
        assert main(arguments, local_wiki=tmp_path / "absent.jsonl") == 0, arguments


# Acceptance 10


def read_as_the_skill_says(text):
    """Return the ids of the entries whose lines, or whose separate descriptions, hold `text`."""
    data = PLUGIN / "data"
    catalogue = read_json(data / "catalogue.json")
    files = [category["file"] for domain in catalogue["domains"] for category in domain["categories"]]
    return {row["id"] for file in files + catalogue["description_files"] for row in rows(data / file)
            if text in json.dumps(row, ensure_ascii=False)}


@pytest.mark.parametrize("text", ["ジト目", "鄙夷", "上眼瞼畫成平直一線"], ids=["name", "synonym", "description-file"])
def test_fallback_reads_files_without_scripts(capsys, tmp_path, text):
    main(["search", text, "--json"], local_wiki=tmp_path / "absent.jsonl")
    [found] = json.loads(capsys.readouterr().out)["results"]

    assert found["anime_tag"] == "jitome"
    assert found["id"] in read_as_the_skill_says(text)


def test_files_named_by_the_skill_exist():
    named = set(re.findall(r"`(data/[\w./-]+)`", SKILL.read_text(encoding="utf-8")))

    assert {"data/catalogue.json", "data/excluded.jsonl", "data/held.jsonl"} <= named
    assert [path for path in sorted(named) if not (PLUGIN / path).exists()] == []


# Acceptance 12


def missing_notices(notices):
    """Return the ids of the sources whose section does not state what the register holds."""
    sections = {part.split("\n", 1)[0].strip(): part for part in re.split(r"^## ", notices, flags=re.MULTILINE)[1:]}
    missing = []
    for source_id, source in SOURCES.items():
        needed = [source[field] for field in ("name", "url", "licence", "version") if source[field]]
        if source["licence"] == "MIT":
            needed += ["Copyright (c) ", "Permission is hereby granted", 'THE SOFTWARE IS PROVIDED "AS IS"']
        if any(text not in sections.get(source_id, "") for text in needed):
            missing.append(source_id)
    return missing


def test_every_source_has_a_notice():
    notices = (PLUGIN / "NOTICES.md").read_text(encoding="utf-8")

    assert missing_notices(notices) == []
    derived = notices.split("\n## wangjue520\n")[1].split("\n## ")[0]
    assert "Copyright (c) 2026 wangjue520" in derived and "Copyright (c) 2026 amenorira" in derived
    amenorira = notices.split("\n## amenorira\n")[1].split("\n## ")[0]
    assert "MITNC-1.0" in amenorira and "\n2. NO CLAUDE EXCLUSION" in amenorira
    assert "https://creativecommons.org/licenses/by-sa/4.0/" in notices


def test_missing_notice_fails():
    notices = (PLUGIN / "NOTICES.md").read_text(encoding="utf-8")

    assert missing_notices(notices.replace("\n## boorutan\n", "\n## another\n")) == ["boorutan"]
