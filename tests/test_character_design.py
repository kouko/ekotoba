"""The character-design skill's files: what a character file can hold, and where each method comes from.

Whether a conversation leads to a good character is a question of meaning, so
fresh agents check that. Here the fields and the sources are really there.
"""

import json
import re
from pathlib import Path

import pytest

SKILL = Path(__file__).resolve().parent.parent / "plugin" / "skills" / "character-design"
INSTRUCTIONS = SKILL / "SKILL.md"
APPEARANCE = SKILL.parent / "appearance-design"
TEMPLATE = SKILL / "templates" / "character-file.md"
DEFINITIONS = SKILL / "references" / "fields.md"
MARKS = {"你決定的", "AI 補的", "還沒決定"}
RESULTS = {"已確認", "只是相近", "找不到", "未確認"}
SOURCE = re.compile(r"(?:双木樹|カリマリカ|360°|ポーズの定理|めめんち|松岡|配色アイデア帳|鷹氏シミ|いずっち|香川・馬越|くるみつ|もくり|佐倉おりこ|紅木春|えびも|tia|miya|現代ファッション|メンズ萌え) p\.\d+|https?://[^\s)>]+|\[own suggestion\]")


def sections(text):
    """Return the text under each `## ` heading, by heading."""
    return dict(re.findall(r"^## (.+)\n((?:(?!## ).*(?:\n|\Z))*)", text, re.MULTILINE))


def tables(text):
    """Return every table row of `text` as a dict of its column names and cells."""
    rows, header = [], None
    for line in text.splitlines():
        if not line.startswith("|"):
            header = None
            continue
        cells = [cell.strip() for cell in line.strip("|").split("|")]
        if header is None:
            header = cells
        elif set(line) - set("|-: "):
            rows.append(dict(zip(header, cells, strict=True)))
    return rows


def unsourced(text):
    """Return the headings of the sections that give no source, or say that there is no section."""
    return [heading for heading, body in sections(text).items() if not SOURCE.search(body)] if sections(text) else ["(no section)"]


@pytest.fixture
def template():
    return TEMPLATE.read_text(encoding="utf-8")


# Acceptance 1, 5, 6, 16, 18, 22, 23


@pytest.mark.parametrize(("section", "fields"), [
    ("基本資料", ["名字", "年齡", "性別", "年代與世界", "身分", "個性"]),
    ("人物核心", ["想要什麼", "堅持什麼", "遇到衝突怎麼做"]),
    ("背景", ["現在的生活", "一件往事", "在外觀上留下什麼", "缺點"]),
    ("印象", ["印象"]),
    ("辨識特徵", ["特徵 1", "主要線條"]),
    ("身體", ["體型", "頭身比例", "剪影"]),
    ("臉與頭髮", ["臉型", "眼型", "平常的眉型", "髮型", "髮色", "瞳色", "膚色"]),
    ("身體印記", ["身體印記"]),
    ("固定配件", ["固定配件"]),
    ("平常的習慣", ["站姿", "視線", "表情", "手的習慣動作"]),
    ("表情", ["混合表情"]),
    ("配色", ["常用色", "顏色的由來", "角色標示色"]),
    ("服裝", ["整套輪廓", "設計重點", "上半身", "下半身", "連身", "鞋子"]),
    ("可以改和不能改的", ["可以改", "不能改"]),
])
def test_template_has_the_fields(template, section, fields):
    [body] = [body for heading, body in sections(template).items() if heading.removesuffix("（可省略）") == section]
    labels = [row["項目"].removesuffix("（可省略）") for row in tables(body)]

    assert [field for field in fields if field not in labels] == []


def test_what_the_character_wants_stands_only_in_the_core(template):
    labels = [row["項目"] for text in (template, DEFINITIONS.read_text(encoding="utf-8")) for row in tables(text) if "項目" in row]

    assert [label for label in labels if "想要" in label] == ["想要什麼", "想要什麼"]


def test_template_asks_for_the_details_of_a_mark_or_fixed_accessory(template):
    held = sections(template)
    for section in ("身體印記", "固定配件"):
        for row in tables(held[section]):
            assert {"位置", "左右", "數量", "目前狀態"} <= row.keys(), row


def test_no_prepopulated_scar_or_mole_rows(template):
    held = sections(template)
    assert "痣、傷疤與固定配件" not in held
    for section in ("身體印記", "固定配件"):
        rows = tables(held[section])
        assert [row["項目"] for row in rows] == [section]
        assert rows[0]["看得見的特徵"] == "沒有"
        for col in ("位置", "左右", "數量", "目前狀態"):
            assert rows[0][col] == "—"


def test_horns_under_face_and_hair():
    defs = sections(DEFINITIONS.read_text(encoding="utf-8"))
    face_rows = {row["項目"]: row for row in tables(defs["臉與頭髮"])}
    assert "角" in face_rows
    assert "固定配件" in face_rows["角"]["Does not hold"]
    face_guide = (APPEARANCE / "references" / "face-and-hair.md").read_text(encoding="utf-8")
    assert "臉與頭髮" in face_guide
    assert "固定配件" in face_guide


def test_body_marks_origin_and_trace_rules():
    defs = sections(DEFINITIONS.read_text(encoding="utf-8"))
    body_marks_text = defs["身體印記"]
    assert "colour" in body_marks_text and "edge" in body_marks_text and "surface" in body_marks_text
    assert "現在的生活" in body_marks_text and "一件往事" in body_marks_text and "身分" in body_marks_text
    assert "do not guess" in body_marks_text.lower() or "unspecified" in body_marks_text.lower()


def _norm(text):
    """Collapse whitespace and lowercase for phrase assertions."""
    return re.sub(r"\s+", " ", text).lower()


def test_user_specified_mark_exempt_from_backstory():
    defs = sections(DEFINITIONS.read_text(encoding="utf-8"))
    body_marks_text = _norm(defs["身體印記"])
    assert "only ai-added acquired marks must trace to `現在的生活`, `一件往事` or `身分`" in body_marks_text
    assert "user-specified and pre-existing marks are exempt" in body_marks_text
    assert not re.search(r"\bnot exempt\b|\ball marks must trace\b", body_marks_text)


def test_anti_scar_and_face_only_rules():
    skill_text = _norm(INSTRUCTIONS.read_text(encoding="utf-8"))
    concept_text = _norm((SKILL / "references" / "concept.md").read_text(encoding="utf-8"))
    face_guide = _norm((APPEARANCE / "references" / "face-and-hair.md").read_text(encoding="utf-8"))
    assert "do not add a scar solely to make a character recognisable; prefer a distinctive form of an existing facial feature" in skill_text
    assert "glasses or other removable fixed accessories do not independently satisfy this check" in concept_text
    assert "do not add a scar solely to pass recognition" in concept_text
    assert "do not add a scar solely for recognition" in face_guide
    for text in (skill_text, concept_text, face_guide):
        assert not re.search(r"\b(?:always|must) add a scar\b", text)
    assert not re.search(r"glasses[^.]*\bindependently satisfy\b(?!.*not)", concept_text)


def test_legacy_combined_section_preserved():
    skill_text = _norm(INSTRUCTIONS.read_text(encoding="utf-8"))
    assert "痣、傷疤與固定配件" in skill_text
    assert "preserve it when reading or editing without converting its format unless the user asks" in skill_text
    assert not re.search(r"\b(?:always convert|do not preserve)\b", skill_text)


def test_only_an_outfit_gives_colours_a_share(template):
    held = sections(template)
    garments = [row["項目"] for row in tables(held["服裝"]) if {"版型", "材質"} <= row.keys()]
    colours = [row["項目"].split("（")[0] for row in tables(held["服裝"]) if {"顏色和用在哪裡", "比例"} <= row.keys()]

    assert {"上半身", "下半身", "連身", "鞋子"} <= set(garments)
    assert colours == ["配色組合", "主色", "副色", "重點色"]
    assert [row for row in tables(held["配色"]) if "比例" in row] == []


# Acceptance 26


def test_every_field_of_the_template_has_a_complete_definition(template):
    """A row label, a column or a list item is defined, purpose included, in its own section; a column can also be defined in the first one, for all tables."""
    held = {heading: tables(body) for heading, body in sections(DEFINITIONS.read_text(encoding="utf-8")).items()}
    shared = next(iter(held))
    defined = {(heading, kind, row[kind]) for heading, rows in held.items() for row in rows for kind in ("項目", "欄") if kind in row and row.get("What it is for") and all(row.values())}
    undefined = []
    for heading, body in sections(template).items():
        rows = tables(body)
        items = [row["項目"] for row in rows] + re.findall(r"^- (.+)：$", body, re.MULTILINE)
        columns = {column for row in rows for column in row} - {"項目"}
        undefined += [(heading, item) for item in items if (heading, "項目", item) not in defined]
        undefined += [(heading, column) for column in sorted(columns) if not {(heading, "欄", column), (shared, "欄", column)} & defined]

    assert undefined == []
    assert list(held)[1:] == list(sections(template))


# Acceptance 2, 9


def test_every_item_shows_who_decided_it_and_its_lookup_result(template):
    rows = tables(template)

    assert rows
    for row in rows:
        assert row["誰決定的"] in MARKS, row
        result = row["詞彙庫的詞：標籤（結果）"]
        assert result == "—" or (row["誰決定的"] != "還沒決定" and "未確認" in result), row
    assert [word for word in MARKS | RESULTS if word not in template] == []


# Acceptance 7, 19


def test_template_has_no_field_for_one_picture_or_a_drawing_style(template):
    names = [*sections(template), *(row["項目"] for row in tables(template))]

    assert [name for name in names if re.search("畫風|風格|心情|氣氛|鏡頭|光線|打光", name)] == []


# Acceptance 12


@pytest.mark.parametrize("name", [
    "concept.md", "body.md", "face-and-hair.md", "colour.md", "expression-and-pose.md", "artist-sheet.md",
])
def test_every_section_of_a_method_file_has_a_source(name):
    owner = APPEARANCE if name in {"body.md", "face-and-hair.md", "expression-and-pose.md"} else SKILL
    path = owner / "references" / name

    assert path.is_file(), f"{name} does not exist"
    assert unsourced(path.read_text(encoding="utf-8")) == [], f"sections of {name} without a source"


# The skill's own instructions


def named_paths(text):
    """Return the files that `text` names in backticks or links, as written from the skill's folder."""
    return set(re.findall(r"[`(]((?:\.\./|references/|templates/)[\w./-]+)[`)]", text))


def test_header_gives_the_name_of_the_folder_and_a_description():
    header = INSTRUCTIONS.read_text(encoding="utf-8").split("---")[1]

    assert re.search(r"^name: (.+)$", header, re.MULTILINE).group(1) == SKILL.name
    assert re.search(r"^description: \S", header, re.MULTILINE)


def test_instructions_name_every_method_and_template_and_only_files_that_exist():
    named = named_paths(INSTRUCTIONS.read_text(encoding="utf-8"))
    held = {str(path.relative_to(SKILL)) for folder in ("references", "templates") for path in (SKILL / folder).glob("*.md")}

    assert held - named == set()
    assert [path for path in sorted(named) if not (SKILL / path).exists()] == []


def test_plugin_manifest_and_readme_mention_the_skill():
    plugin = SKILL.parents[1]
    manifest = json.loads((plugin / ".claude-plugin" / "plugin.json").read_text(encoding="utf-8"))

    assert "character" in manifest["description"] and SKILL.name in manifest["keywords"]
    assert f"`{SKILL.name}`" in (plugin.parent / "README.md").read_text(encoding="utf-8")


def test_open_visual_exploration_requires_motif_expansion():
    skill_text = _norm((APPEARANCE / "SKILL.md").read_text(encoding="utf-8"))
    stage2_text = _norm((SKILL / "references" / "stage-02-exploration.md").read_text(encoding="utf-8"))
    stage3_text = _norm((SKILL / "references" / "stage-03-development.md").read_text(encoding="utf-8"))
    assert "when an open or vague brief needs motif proposals" not in skill_text
    assert "for open visual exploration" in skill_text
    assert "motif-expansion" in skill_text and "scope: whole-character" in skill_text
    assert "stream a" in skill_text
    assert "../motif-expansion/" not in skill_text
    assert "use the main entry's motif caller when useful" not in stage2_text
    assert "motif-expansion" in stage2_text and "scope: whole-character" in stage2_text
    assert "motif-expansion" in stage3_text


def test_specific_brief_not_skipped():
    skill_text = _norm((APPEARANCE / "SKILL.md").read_text(encoding="utf-8"))
    stage2_text = _norm((SKILL / "references" / "stage-02-exploration.md").read_text(encoding="utf-8"))
    assert "even a specific era, role or premise" in skill_text
    assert "specific era/role" in stage2_text or "specific era, role" in stage2_text


def test_plain_fixed_and_local_edit_exempt():
    skill_text = _norm(INSTRUCTIONS.read_text(encoding="utf-8"))
    assert "plain characters" in skill_text
    assert "fully-fixed looks" in skill_text
    assert "local edits to saved characters" in skill_text
    assert "do not trigger whole-character motif expansion or sampling" in skill_text


def test_fixed_appearance_check_ownership():
    """Pin the missing-results boundary; conversational execution is tested separately."""
    def affirmative(text, literal):
        return any(
            re.search(r"\b(?:invoke|reuse|preserve|return|skip)\b", sentence[:sentence.find(literal)])
            and not re.search(r"\b(?:no|not|never|without|cannot|don't)\b", sentence)
            for sentence in re.split(r"[.!?]\s+|\n\s*\n", _norm(text))
            if literal in sentence
        )

    # Synthetic boundaries include negation after the required affirmative verb.
    for text, literal, expected in (
        ("Invoke `appearance-design` in `check-only` mode.", "`check-only`", True),
        ("Never invoke `appearance-design` in `check-only` mode.", "`check-only`", False),
        ("Invoke `check-only` mode without checking.", "`check-only`", False),
        ("`check-only` mode exists.", "`check-only`", False),
    ):
        assert bool(affirmative(text, literal)) is expected

    character = INSTRUCTIONS.read_text()
    appearance = (APPEARANCE / "SKILL.md").read_text()
    # One boundary table covers caller ownership and the public check-only return.
    for text, literal in (
        (character, "missing applicable results"),
        (character, "`check-only`"),
        (character, "existing applicable results"),
        (appearance, "supplied rows word for word"),
        (appearance, "check results only"),
    ):
        assert affirmative(text, literal), literal


def test_motif_unavailable_fallback():
    skill_text = _norm((APPEARANCE / "SKILL.md").read_text(encoding="utf-8"))
    assert "if a delegated skill is unavailable" in skill_text
    assert "concrete varied proposals" in skill_text
    assert "state which lookup or sampling did not run" in skill_text
    assert "without fabricating tags" in skill_text


def test_tags_deferred_until_refinement():
    skill_text = _norm(INSTRUCTIONS.read_text(encoding="utf-8"))
    assert "design proposals are not verified vocabulary" in skill_text
    assert "defer exhaustive row lookup until refinement is settled" in skill_text


def test_character_design_delegates_to_costume_design_with_guardrails():
    skill_text = _norm(INSTRUCTIONS.read_text(encoding="utf-8"))
    assert "costume-design" in skill_text
    for phrase in (
        "visual hierarchy",
        "density budget",
        "world",
        "realism",
        "neck/collar/shoulder",
        "bidirectional integration check",
    ):
        assert phrase in skill_text, f"missing guardrail phrase: {phrase}"


def test_character_design_no_cross_reading_costume():
    for path in (INSTRUCTIONS, *(SKILL / "references").glob("*.md")):
        assert "../costume-design/" not in path.read_text(encoding="utf-8"), path.name


def test_external_costume_link_and_embedded_compat():
    skill_text = _norm(INSTRUCTIONS.read_text(encoding="utf-8"))
    fields_text = _norm(DEFINITIONS.read_text(encoding="utf-8"))
    assert "characters/<name>.md" in skill_text
    assert "costumes/<name>.md" in skill_text
    assert "costumes/" in fields_text
    assert "overrides" in fields_text or "wear" in fields_text


def test_plain_and_local_edit_exempt_from_costume_delegation():
    skill_text = _norm(INSTRUCTIONS.read_text(encoding="utf-8"))
    assert "plain character" in skill_text
    assert "single garment" in skill_text or "one garment" in skill_text
    assert "costume-design" in skill_text
    assert "without" in skill_text and "delegat" in skill_text

