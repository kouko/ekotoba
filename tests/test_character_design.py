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
MARKS = {"user-decided", "AI-added", "undecided"}
RESULTS = {"confirmed", "partial match", "not found", "unconfirmed"}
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
    ("Basic Data", ["Name", "Age", "Gender", "Era and World", "Identity", "Personality"]),
    ("Character Core", ["Wants", "Principles", "Response to Conflict"]),
    ("Background", ["Current Life", "A Past Event", "What Stays in Appearance", "Flaws"]),
    ("Impression", ["Impression"]),
    ("Recognition Features", ["Feature 1", "Leading Line"]),
    ("Body", ["Build", "Head-to-Body Ratio", "Silhouette"]),
    ("Face and Hair", ["Face Shape", "Eye Shape", "Usual Brow Shape", "Hairstyle", "Hair Colour", "Eye Colour", "Skin Colour"]),
    ("Body Marks", ["Body Marks"]),
    ("Fixed Accessories", ["Fixed Accessories"]),
    ("Usual Habits", ["Stance", "Gaze", "Expression", "Hand Habit"]),
    ("Expression", ["Mixed Expression"]),
    ("Colour", ["Common Colours", "Colour Origin", "Character Colour"]),
    ("Outfit", ["Whole Outline", "Design Focus", "Upper Body", "Lower Body", "One-Piece", "Shoes"]),
    ("Can Change and Cannot Change", ["Can Change", "Cannot Change"]),
])
def test_template_has_the_fields(template, section, fields):
    [body] = [body for heading, body in sections(template).items() if heading.removesuffix(" (optional)") == section]
    labels = [row["Item"].removesuffix(" (optional)") for row in tables(body)]

    assert [field for field in fields if field not in labels] == []


def test_what_the_character_wants_stands_only_in_the_core(template):
    labels = [row["Item"] for text in (template, DEFINITIONS.read_text(encoding="utf-8")) for row in tables(text) if "Item" in row]

    assert [label for label in labels if "Wants" in label] == ["Wants", "Wants"]


def test_template_asks_for_the_details_of_a_mark_or_fixed_accessory(template):
    held = sections(template)
    for section in ("Body Marks", "Fixed Accessories"):
        for row in tables(held[section]):
            assert {"Location", "Left/Right", "Quantity", "Current State"} <= row.keys(), row


def test_no_prepopulated_scar_or_mole_rows(template):
    held = sections(template)
    assert "Mole, Scar and Fixed Accessory" not in held
    for section in ("Body Marks", "Fixed Accessories"):
        rows = tables(held[section])
        assert [row["Item"] for row in rows] == [section]
        assert rows[0]["Visible Feature"] == "none"
        for col in ("Location", "Left/Right", "Quantity", "Current State"):
            assert rows[0][col] == "—"


def test_horns_under_face_and_hair():
    defs = sections(DEFINITIONS.read_text(encoding="utf-8"))
    face_rows = {row["Item"]: row for row in tables(defs["Face and Hair"])}
    assert "Horns" in face_rows
    assert "Fixed Accessories" in face_rows["Horns"]["Does not hold"]
    face_guide = (APPEARANCE / "references" / "face-and-hair.md").read_text(encoding="utf-8")
    assert "Face and Hair" in face_guide
    assert "Fixed Accessories" in face_guide


def test_body_marks_origin_and_trace_rules():
    defs = sections(DEFINITIONS.read_text(encoding="utf-8"))
    body_marks_text = defs["Body Marks"]
    assert "colour" in body_marks_text and "edge" in body_marks_text and "surface" in body_marks_text
    assert "Current Life" in body_marks_text and "A Past Event" in body_marks_text and "Identity" in body_marks_text
    assert "do not guess" in body_marks_text.lower() or "unspecified" in body_marks_text.lower()


def _norm(text):
    """Collapse whitespace and lowercase for phrase assertions."""
    return re.sub(r"\s+", " ", text).lower()


def test_user_specified_mark_exempt_from_backstory():
    defs = sections(DEFINITIONS.read_text(encoding="utf-8"))
    body_marks_text = _norm(defs["Body Marks"])
    assert "only ai-added acquired marks must trace to `current life`, `a past event` or `identity`" in body_marks_text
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
    garments = [row["Item"] for row in tables(held["Outfit"]) if {"Fit", "Material"} <= row.keys()]
    colours = [row["Item"].split("(")[0].strip() for row in tables(held["Outfit"]) if {"Colour and Placement", "Proportion"} <= row.keys()]

    assert {"Upper Body", "Lower Body", "One-Piece", "Shoes"} <= set(garments)
    assert colours == ["Colour Combination", "Main Colour", "Sub Colour", "Accent Colour"]
    assert [row for row in tables(held["Colour"]) if "Proportion" in row] == []


# Acceptance 26


def test_every_field_of_the_template_has_a_complete_definition(template):
    """A row label, a column or a list item is defined, purpose included, in its own section; a column can also be defined in the first one, for all tables."""
    held = {heading: tables(body) for heading, body in sections(DEFINITIONS.read_text(encoding="utf-8")).items()}
    shared = next(iter(held))
    defined = {(heading, kind, row[kind]) for heading, rows in held.items() for row in rows for kind in ("Item", "Column") if kind in row and row.get("What it is for") and all(row.values())}
    undefined = []
    for heading, body in sections(template).items():
        rows = tables(body)
        items = [row["Item"] for row in rows] + re.findall(r"^- (.+):$", body, re.MULTILINE)
        columns = {column for row in rows for column in row} - {"Item"}
        undefined += [(heading, item) for item in items if (heading, "Item", item) not in defined]
        undefined += [(heading, column) for column in sorted(columns) if not {(heading, "Column", column), (shared, "Column", column)} & defined]

    assert undefined == []
    assert list(held)[1:] == list(sections(template))


# Acceptance 2, 9


def test_every_item_shows_who_decided_it_and_its_lookup_result(template):
    rows = tables(template)

    assert rows
    for row in rows:
        assert row["Who Decided"] in MARKS, row
        result = row["Lexicon Word: Tag (Result)"]
        assert result == "—" or (row["Who Decided"] != "undecided" and "unconfirmed" in result), row
    assert [word for word in MARKS | RESULTS if word not in template] == []


# Acceptance 7, 19


def test_template_has_no_field_for_one_picture_or_a_drawing_style(template):
    names = [*sections(template), *(row["Item"] for row in tables(template))]

    assert [name for name in names if re.search(r"\b(?:style|mood|atmosphere|camera|lens|lighting)\b", name, re.IGNORECASE)] == []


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

