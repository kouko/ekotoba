"""The picture-design skill's files: what a picture setting can hold, and where each method comes from.

Whether a conversation leads to a good picture is a question of meaning, so
fresh agents check that. Here the fields and the sources are really there.
"""

import json
import re

import pytest
from test_character_design import named_paths, sections, tables
from test_character_design import SKILL as CHARACTER_DESIGN

SKILL = CHARACTER_DESIGN.parent / "picture-design"
INSTRUCTIONS = SKILL / "SKILL.md"
TEMPLATE = SKILL / "templates" / "picture-setting.md"
DEFINITIONS = SKILL / "references" / "fields.md"
METHODS = ["association.md", "story-and-feeling.md", "composition.md", "light-and-colour.md"]
SOURCE = re.compile(r"\b(?:fukurou|sideranch|date1|date2|hikari|gurney|rikuno) p\.\d+|https?://[^\s)>]+|\[own suggestion\]")
RESULT = "詞彙庫的詞：標籤（結果）"
MARKS = {"你決定的", "AI 補的", "還沒決定"}
RESULTS = {"已確認", "只是相近", "找不到", "未確認"}


def read(path):
    assert path.is_file(), f"{path.relative_to(SKILL)} does not exist"
    return path.read_text(encoding="utf-8")


def bare(name):
    """Return a heading or row label without its number and the word for optional."""
    return re.sub(r" \d+$", "", name.removesuffix("（可省略）"))


# Acceptance 2, 11


@pytest.mark.parametrize(("section", "fields"), [
    ("這張圖", ["標題", "用途", "想要的感受", "避免誤讀"]),
    ("故事", ["這一刻", "之前", "之後", "只屬於這個故事的東西"]),
    ("和現實不同的地方", ["不同的地方"]),
    ("人物", ["外觀", "表情", "動作"]),
    ("看得見的感受", ["感受"]),
    ("地點、時間與天氣", ["地點與年代", "時間", "天氣"]),
    ("主要物件", ["主要物件"]),
    ("其他物件", ["其他物件"]),
    ("構圖", ["先看到什麼", "再看到什麼", "從哪裡看"]),
    ("光線", ["光源", "照亮哪裡", "留暗哪裡"]),
    ("顏色", ["整體配色", "重點色"]),
    ("刻意不合理的地方", ["不合理的地方"]),
])
def test_template_has_the_fields(section, fields):
    [body] = [body for heading, body in sections(read(TEMPLATE)).items() if bare(heading) == section]
    labels = [bare(row["項目"]) for row in tables(body)]

    assert [field for field in fields if field not in labels] == []


def test_every_item_shows_its_reason_who_decided_it_and_its_lookup_result():
    text = read(TEMPLATE)
    rows = tables(text)

    assert rows
    for row in rows:
        assert "為什麼" in row, row
        assert row["誰決定的"] in MARKS, row
        assert row[RESULT] == "—", row
    assert [word for word in MARKS | RESULTS if word not in text] == []


def test_a_main_object_has_a_kind_a_form_and_a_relation():
    for row in tables(sections(read(TEMPLATE))["主要物件"]):
        assert {"種類", "看得見的樣子", "和人或物的關係"} <= row.keys(), row


def test_template_has_no_field_for_a_style_a_prompt_or_other_stories():
    text = read(TEMPLATE)
    names = [*sections(text), *(row["項目"] for row in tables(text))]

    assert [name for name in names if re.search("畫風|風格|提示詞|其他故事", name)] == []


# Acceptance 17


def test_every_field_of_the_template_has_a_complete_definition():
    """A row label or a column is defined, purpose and reverse included, in its own section; a column can also be defined in the first one, for all tables."""
    held = {heading: tables(body) for heading, body in sections(read(DEFINITIONS)).items()}
    shared = next(iter(held))
    needed = ("What it is for", "Holds", "Does not hold", "How to write")
    defined = {(heading, kind, row[kind]) for heading, rows in held.items() for row in rows for kind in ("項目", "欄") if kind in row and all(row.get(column) for column in needed)}
    undefined = []
    for heading, body in sections(read(TEMPLATE)).items():
        rows = tables(body)
        columns = {column for row in rows for column in row} - {"項目"}
        undefined += [(heading, row["項目"]) for row in rows if (heading, "項目", row["項目"]) not in defined]
        undefined += [(heading, column) for column in sorted(columns) if not {(heading, "欄", column), (shared, "欄", column)} & defined]

    assert undefined == []
    assert list(held)[1:] == list(sections(read(TEMPLATE)))


def test_every_rule_for_objects_has_a_source():
    rules = re.findall(r"^- .+", sections(read(DEFINITIONS))["主要物件"], re.MULTILINE)

    assert rules
    assert [rule for rule in rules if not SOURCE.search(rule)] == []


@pytest.mark.parametrize("name", METHODS)
def test_every_section_of_a_method_file_has_a_source(name):
    held = sections(read(SKILL / "references" / name))

    assert held, f"{name} has no section"
    assert [heading for heading, body in held.items() if not SOURCE.search(body)] == [], f"sections of {name} without a source"


def test_the_association_method_names_no_field_and_no_other_file_of_the_skill():
    """Another skill can then use it. A label inside a longer Chinese word, such as 時間 in 營業時間, is no field."""
    text = read(SKILL / "references" / "association.md")
    labels = {bare(row["項目"]) for row in tables(read(TEMPLATE))}
    files = {INSTRUCTIONS.name, TEMPLATE.name, DEFINITIONS.name, *METHODS} - {"association.md"}

    assert sorted(label for label in labels if re.search(rf"(?<![一-鿿]){label}(?![一-鿿])", text)) == []
    assert sorted(name for name in files if name in text) == []


# The skill's own instructions


def test_header_gives_the_name_of_the_folder_and_a_description():
    header = read(INSTRUCTIONS).split("---")[1]

    assert re.search(r"^name: (.+)$", header, re.MULTILINE).group(1) == SKILL.name
    assert re.search(r"^description: \S", header, re.MULTILINE)


def test_instructions_name_every_method_and_template_and_only_files_that_exist():
    named = named_paths(read(INSTRUCTIONS))
    held = {str(path.relative_to(SKILL)) for folder in ("references", "templates") for path in (SKILL / folder).glob("*.md")}

    assert held - named == set()
    assert [path for path in sorted(named) if not (SKILL / path).exists()] == []


def test_plugin_manifest_and_readme_mention_the_skill():
    plugin = SKILL.parents[1]
    manifest = json.loads((plugin / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))

    assert "picture" in manifest["description"] and SKILL.name in manifest["keywords"]
    assert f"`{SKILL.name}`" in (plugin.parent / "README.md").read_text(encoding="utf-8")
