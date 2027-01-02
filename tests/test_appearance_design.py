"""File contracts only; conversational quality requires independent acceptance."""

import json
import re
from pathlib import Path

import pytest

from test_character_design import sections, tables, unsourced

SKILL = Path(__file__).resolve().parent.parent / "plugin/skills/appearance-design"
CHARACTER = SKILL.parent / "character-design"


def test_compatible_file():
    appearance = sections((SKILL / "templates/appearance-file.md").read_text())
    character = sections((CHARACTER / "templates/character-file.md").read_text())
    assert "Background (optional)" not in appearance
    assert {"Character Core (optional)", "Outfit", "Usual Habits"} <= appearance.keys()
    for heading, body in appearance.items():
        assert heading in character
        expected = tables(character[heading])
        for row in tables(body):
            assert row.keys() == next(item.keys() for item in expected if item["Item"] == row["Item"])
    for owner, template in ((SKILL, appearance), (CHARACTER, character)):
        definitions = sections((owner / "references/fields.md").read_text())
        for heading, required in {
            "Usual Habits": {"Representative Pose (optional)"},
            "Expression (optional)": {"Single Expression (optional)", "Mixed Expression (optional)"},
        }.items():
            rows = {row["Item"]: row for row in tables(template[heading])}
            defined = {row["Item"]: row for row in tables(definitions[heading]) if "Item" in row}
            assert required <= rows.keys()
            for name in required:
                assert rows[name]["Who Decided"] == "undecided"
                assert rows[name]["Lexicon Word: Tag (Result)"] == "—"
                assert all(defined[name].values())


@pytest.mark.parametrize("name", ["face-and-hair.md", "body.md", "expression-and-pose.md"])
def test_single_home_with_sources(name):
    assert not (CHARACTER / "references" / name).exists()
    assert unsourced((SKILL / "references" / name).read_text()) == []


def test_local_paths_exist():
    text = (SKILL / "SKILL.md").read_text()
    named = set(re.findall(r"`((?:references|templates)/[\w./-]+)`", text))
    held = {str(path.relative_to(SKILL)) for path in SKILL.rglob("*.md") if path.name != "SKILL.md"}
    assert named == held
    assert all((SKILL / path).is_file() for path in named)


def test_head_coordination_methods_have_conditions_and_sources():
    guide = SKILL / "references/face-and-hair.md"
    methods = tables(sections(guide.read_text())["Coordinating the whole head"])
    assert methods
    for method in methods:
        assert {"Method", "Operation", "Applies when", "Limits", "Source"} == method.keys()
        assert all(method.values())
        assert re.search(r"https?://", method["Source"]), method


def test_appearance_trigger():
    text = (SKILL / "SKILL.md").read_text().split("---")[1]
    assert "name: appearance-design" in text
    for request in ("design the appearance first", "make a base character", "no story yet", "design an avatar"):
        assert request in text


def test_registered_skill():
    root = SKILL.parents[2]
    manifest = json.loads((root / "plugin/.claude-plugin/plugin.json").read_text())
    assert "appearance-design" in manifest["keywords"]
    readme = (root / "README.md").read_text()
    links = re.findall(r"\[`appearance-design`\]\(([^)]+)\)", readme)
    assert links == ["plugin/skills/appearance-design/SKILL.md"]
    assert (root / links[0]).is_file()


def test_catalogue_records_distinguish_impressions_from_construction_seeds():
    guide = SKILL / "references/impression-combinations.md"
    content = sections(guide.read_text())
    impressions = tables(content["Supported impression routes"])
    assert impressions
    for target in {row["Target"] for row in impressions}:
        routes = [row for row in impressions if row["Target"] == target]
        assert len({row["Source family"] for row in routes}) >= 2, target
    construction = tables(content["Construction seeds"])
    assert {"locs", "age and face diversity", "hair texture"} <= {
        row["Topic"] for row in construction
    }
    for row in impressions + construction:
        assert {"Source family", "Source", "Supported seed", "Authored coordination", "Applies when", "Counterexample / limit"} <= row.keys()
        assert all(row.values())
        assert re.search(r"https?://", row["Source"]), row


def test_all_appearance_local_links_resolve():
    for path in SKILL.rglob("*.md"):
        for target in re.findall(r"\]\(([^)]+\.md)(?:#[^)]*)?\)", path.read_text()):
            if re.match(r"[A-Za-z][A-Za-z0-9+.-]*:", target) or target.startswith("//"):
                continue
            assert (path.parent / target).is_file(), (path, target)


def test_body_three_axes_rows():
    for owner, template_name in ((SKILL, "appearance-file.md"), (CHARACTER, "character-file.md")):
        template = sections((owner / "templates" / template_name).read_text())
        rows = {row["Item"]: row for row in tables(template["Body"])}
        definitions = sections((owner / "references/fields.md").read_text())
        defined = {row["Item"]: row for row in tables(definitions["Body"]) if "Item" in row}
        for name in ("Apparent Age", "Proportion", "Body Shape"):
            assert rows[name]["Who Decided"] == "undecided"
            assert all(defined[name].values())
        assert "child, teen, young-adult, adult, middle-aged, elder" in defined["Apparent Age"]["Holds"]
        for v in ("chibi","compact","stylized","realistic-adult","elongated"):
            assert v in defined["Proportion"]["Holds"]
        assert "trapezoid, inverted-triangle, rectangle, triangle, oval, hourglass" in defined["Body Shape"]["Holds"]
        axes = (SKILL / "references/body-axes.md").read_text()
        for token in ("apparent_age", "proportion", "body_shape", "baseline", "deliberate", "Facial-style", "7.5-8", "guardrail"):
            assert token in axes


def test_baseline_bands_and_facial_adjustment():
    text = (SKILL / "references" / "body-axes.md").read_text()
    for band in ("4-5 heads", "6-6.5 heads", "7-7.5 heads", "7.5-8 heads", "6.5-7 heads"):
        assert band in text
    assert "mature features" in text and "upper end" in text
    assert "youthful features" in text and "lower end" in text
    assert "never across the" in text
    assert "not a measurement formula" in text
    assert "not a calculation" in text


def test_face_hair_structure_rows():
    for owner, template_name in ((SKILL, "appearance-file.md"), (CHARACTER, "character-file.md")):
        template = sections((owner / "templates" / template_name).read_text())
        rows = {row["Item"]: row for row in tables(template["Face and Hair"])}
        definitions = sections((owner / "references/fields.md").read_text())
        defined = {row["Item"]: row for row in tables(definitions["Face and Hair"]) if "Item" in row}
        for name in ("Face Shape", "Eye Shape", "Usual Brow Shape", "Nose Shape", "Lips", "Hairstyle", "Hair Colour"):
            assert rows[name]["Who Decided"] == "undecided"
            assert all(defined[name].values())
        assert "oval, round, square, oblong, heart, diamond, triangle" in defined["Face Shape"]["Holds"]
        assert "almond, round, narrow" in defined["Eye Shape"]["Holds"]
        assert "straight, arched, angled" in defined["Usual Brow Shape"]["Holds"]
        assert "thin, thick" in defined["Usual Brow Shape"]["Holds"]
        assert "small, straight, aquiline, button" in defined["Nose Shape"]["Holds"]
        assert "thin, full, small, wide" in defined["Lips"]["Holds"]
        for token in ("length_delta", "shorter/as-is/longer", "bangs (a bangs term, or keep/none)",
                      "tie (a tie term, or loose)", "marks (mark terms"):
            assert token in defined["Hairstyle"]["Holds"]
        assert "streak/inner/gradient/split/tips" in defined["Hair Colour"]["Holds"]
    structure = (SKILL / "references/face-hair-structure.md").read_text()
    for token in ("face_shape", "eye_shape", "brow", "nose", "lips",
                  "length_delta", "color", "streak", "inner", "gradient",
                  "split", "tips", "variant wins", "Changing the styling group never"):
        assert token in structure


def _vocabulary(name):
    return sections((SKILL / "references" / name).read_text())


def test_face_vocabulary_covers_every_enum_value():
    face = _vocabulary("vocabulary-face.md")
    expected = {
        "face_shape": ["oval", "round", "square", "oblong", "heart",
                       "diamond", "triangle"],
        "eye_shape": ["almond", "round", "narrow"],
        "brow": ["straight", "arched", "angled", "thin", "thick"],
        "nose": ["small", "straight", "aquiline", "button"],
        "lips": ["thin", "full", "small", "wide"],
    }
    for section, values in expected.items():
        mappings = [row["Maps to"] for row in tables(face[section])]
        for value in values:
            assert any(m.endswith(f": {value}") or f": {value} " in m
                       or f", {value} " in m for m in mappings), (section, value)
    # Added terms carry no invented id or tag, and are exactly the
    # enum values with no mother-lexicon term in any language.
    added = {row["Term (en)"] for section in face.values()
             for row in tables(section) if row["Lexicon id"] == "added here"}
    assert added == {"narrow eyes", "angled eyebrows", "small nose"}
    for section in face.values():
        for row in tables(section):
            if row["Lexicon id"] == "added here":
                assert row["danbooru_tag"] == "—"


def test_hairstyle_vocabulary_roles_and_defaults():
    hair = _vocabulary("vocabulary-hair.md")
    rows = tables(hair["hairstyle"])
    assert len(rows) == 185
    roles = {row["Role"] for row in rows}
    assert roles == {"family", "tie", "mark", "compound", "other"}
    for row in rows:
        assert row["danbooru_tag"] != "—"
        if row["Role"] in ("family", "compound"):
            assert row["Usual length"] in {
                "ear", "chin", "shoulder", "chest", "waist", "hip"}
            assert row["Usual bangs"] in {
                "straight", "side", "parted", "none", "any"}
            assert row["Usual tie"] in {
                "loose", "ponytail", "twintails", "braid", "bun",
                "side-ponytail"}
        else:
            assert row["Usual length"] == "—"
            assert row["Usual bangs"] == "—"
            assert row["Usual tie"] == "—"
    by_tag = {row["danbooru_tag"]: row for row in rows}
    assert by_tag["bob_cut"]["Role"] == "family"
    assert by_tag["bob_cut"]["Usual length"] == "chin"
    assert by_tag["ponytail"]["Role"] == "tie"
    assert by_tag["ahoge"]["Role"] == "mark"
    assert by_tag["hime_cut"]["Usual bangs"] == "straight"


def test_colour_vocabulary_groups():
    hair = _vocabulary("vocabulary-hair.md")
    rows = tables(hair["color_pattern"])
    mappings = [row["Maps to"] for row in rows]
    for pattern in ("streak", "inner", "gradient", "split", "tips"):
        assert f"pattern: {pattern}" in mappings
    assert any(m == "base colour" for m in mappings)
    assert any(m.startswith("placement:") for m in mappings)
    # Placement terms cover the common placements as term selections,
    # skill-local where the mother lexicon has no term, no invented tag.
    placement = {row["Term (en)"] for row in rows
                 if row["Maps to"].startswith("placement:")}
    assert {"fringe", "nape", "ear-side inner layer",
            "face-framing streaks", "one side", "scattered"} <= placement
    # No duplicate added-here row for a term the mother lexicon has.
    added = {row["Term (en)"] for row in rows
             if row["Lexicon id"] == "added here"}
    assert added == {"fringe", "nape", "ear-side inner layer",
                     "face-framing streaks", "one side", "scattered"}
    for row in rows:
        if row["Lexicon id"] == "added here":
            assert row["danbooru_tag"] == "—"
    assert any(m.startswith("umbrella") for m in mappings)


def test_vocabulary_ids_exist_in_mother_lexicon():
    data = SKILL.parent / "visual-lexicon" / "data"
    mother = {}
    for name in ("visual-basics-face.jsonl", "visual-basics-hair.jsonl"):
        for line in (data / name).open():
            record = json.loads(line)
            mother[record["id"]] = record
    seen = []
    for name in ("vocabulary-face.md", "vocabulary-hair.md"):
        for section in _vocabulary(name).values():
            for row in tables(section):
                if row["Lexicon id"] == "added here":
                    continue
                seen.append(row["Lexicon id"])
                record = mother[row["Lexicon id"]]
                # Names and tag are copied byte-identical, never invented.
                for lang, column in (("en", "Term (en)"), ("zh", "zh"),
                                     ("ja", "ja")):
                    value = record["names"].get(lang)
                    expected = value["value"] if value else "—"
                    assert row[column] == expected, (row, lang)
                tag = record.get("danbooru_tag")
                expected = tag["value"] if tag and tag.get("value") else "—"
                assert row["danbooru_tag"] == expected, row
    assert len(seen) == len(set(seen)), "duplicate lexicon id in copy"
    # Hairstyle rows are exactly the mother lexicon's tagged set.
    tagged = {record["id"] for record in mother.values()
              if record["subcategory"]["value"] == "hair/hairstyle"
              and record.get("danbooru_tag")
              and record["danbooru_tag"].get("value")}
    hair = _vocabulary("vocabulary-hair.md")
    assert {row["Lexicon id"] for row in tables(hair["hairstyle"])} == tagged


def test_vocabulary_sync_rule_stated():
    text = (SKILL / "SKILL.md").read_text()
    assert "authoritative for appearance" in text
    assert "do not flow in automatically" in text
    assert "compares by lexicon id" in text
    assert "tag verification" in text
    assert "cross-category" in text
    assert "skill copy wins" in text
    assert "recorded when re-copied" in text
    assert "added here" in text


def test_hair_term_fields_and_legacy_compile_rule():
    structure = (SKILL / "references/face-hair-structure.md").read_text()
    for token in ("bangs: {bangs term}", "tie: {tie term}",
                  "marks: {mark term}", "at {placement term}",
                  "Selectable terms are those with",
                  "Omitting the segment leaves tie open",
                  "marks: one or more terms", "or none (settled:",
                  "at one side"):
        assert token in structure, token
    compile_skill = (SKILL.parent / "prompt-compile" / "SKILL.md").read_text()
    for token in ("bangs: {term} / none", "tie: {term} / loose",
                  "marks: {term}, …", "Placement phrases:",
                  "legacy bangs straight", "never promoted",
                  "bangs none or tie loose"):
        assert token in compile_skill, token
    # The two fields mirrors carry identical Hairstyle/Hair Colour rows.
    def rows(path):
        out = {}
        for line in path.read_text().splitlines():
            if line.startswith(("| Hairstyle |", "| Hair Colour |")):
                out[line.split("|")[1].strip()] = line
        return out
    appearance = rows(SKILL / "references/fields.md")
    character = rows(SKILL.parent / "character-design" /
                     "references/fields.md")
    assert appearance == character and len(appearance) == 2
