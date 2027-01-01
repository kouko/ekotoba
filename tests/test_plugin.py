"""The plugin as it is installed: manifests, notices, and what the skill tells an agent to use.

Whether an agent finds the right word for a description is a question of meaning,
so fresh agents check that. Here the examples and paths in the skill are real.
"""

import json
import re
import shlex
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

from ekotoba.cli import DATA, main
from ekotoba.dataset import load
from pipeline import maintain
from test_cli_creators import linked, show
from test_cli_design import design  # noqa: F401 (a fixture)
from test_cli_entry import run  # noqa: F401 (a fixture)
from test_dataset import TERMS, dataset, edit_record  # noqa: F401 (dataset is a fixture)
from test_real_dataset import type_values
from test_sources import rows_in

ROOT = Path(__file__).resolve().parent.parent
PLUGIN = ROOT / "plugin"
SKILL = PLUGIN / "skills" / "visual-lexicon" / "SKILL.md"
RECORDS_GUIDE = SKILL.parent / "references" / "styles-and-authors.md"
SOURCES = json.loads((DATA / "sources.json").read_text(encoding="utf-8"))


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def test_marketplace_offers_the_plugin_with_its_skill():
    [offered] = read_json(ROOT / ".claude-plugin" / "marketplace.json")["plugins"]
    plugin = Path(ROOT, offered["source"])
    header = SKILL.read_text(encoding="utf-8").split("---")[1]

    assert plugin.resolve() == PLUGIN
    manifest = read_json(plugin / ".claude-plugin" / "plugin.json")
    assert manifest["name"] == offered["name"] == "ekotoba"
    assert manifest["description"] == offered["description"]
    assert "\nname: visual-lexicon\n" in header and "\ndescription: " in header
    assert [field for field in ("lenses", "photography", "colour schemes") if field not in header] == []


# Acceptance 2


def test_every_example_command_in_the_skill_finds_something(tmp_path):
    [block] = re.findall(r"```sh\n(.*?)```", SKILL.read_text(encoding="utf-8"), re.DOTALL)
    commands = [shlex.split(line, comments=True) for line in block.splitlines()]

    assert {arguments[1] for arguments in commands} == {
        "search", "find", "pool", "show", "styles", "design", "types", "colours", "check", "sources",
    }
    has_colours = any(record.get("regions") for record in load(DATA).records.values())
    for program, *arguments in commands:
        assert Path(program.replace("${CLAUDE_SKILL_DIR}", str(SKILL.parent))) == SKILL.parent / "bin" / "ekotoba"
        expected = 1 if arguments[0] == "colours" and not has_colours else 0
        assert main(arguments, local_wiki=tmp_path / "absent.jsonl") == expected, arguments


def test_skill_names_every_culture_of_colour_names_and_combinations():
    text = SKILL.read_text(encoding="utf-8")
    colours = [
        category for domain in read_json(DATA / "catalogue.json")["domains"] for category in domain["categories"]
        if category["id"] in ("colour-name", "colour-combination")
    ]

    assert len(colours) == 2
    assert [category["id"] for category in colours if f"`{category['id']}/" not in text] == []
    cultures = {place["id"].partition("/")[2] for category in colours for place in category["subcategories"]}
    assert [culture for culture in sorted(cultures) if f"`{culture}`" not in text] == []


def test_pool_and_find_limit(capsys, tmp_path):
    wiki = tmp_path / "absent.jsonl"
    assert main(["pool", "--subcategory", "clothing/school-uniform", "--limit", "5", "--json"], local_wiki=wiki) == 0
    pool_data = json.loads(capsys.readouterr().out)
    assert pool_data["primary_total"] == 96
    assert pool_data["secondary_total"] == 54
    assert pool_data["total"] == 150
    assert len(pool_data["entries"]) == 5

    assert main(["pool", "--subcategory", "clothing/school-uniform", "--with-tag", "--limit", "3", "--json"], local_wiki=wiki) == 0
    tagged = json.loads(capsys.readouterr().out)
    assert len(tagged["entries"]) == 3
    assert all(entry["danbooru_tag"] for entry in tagged["entries"])

    assert main(["find", "水手服", "--limit", "8", "--json"], local_wiki=wiki) == 0
    found = json.loads(capsys.readouterr().out)
    assert len(found["results"][0]["candidates"]) == 8

    assert main(["pool", "--subcategory", "clothing/school-uniform", "--limit", "0"], local_wiki=wiki) == 2
    assert main(["find", "水手服", "--limit", "0"], local_wiki=wiki) == 2
    assert main(["pool", "--subcategory", "clothing/does-not-exist"], local_wiki=wiki) == 1


# The skill folder on its own


def run_offline(skill, *arguments):
    """Run the command of the skill folder `skill` in a Python that cannot open a connection."""
    program = "import runpy, sys; sys.modules['socket'] = None; sys.argv = sys.argv[1:]; runpy.run_path(sys.argv[0], run_name='__main__')"
    return subprocess.run(
        [sys.executable, "-I", "-c", program, skill / "bin" / "ekotoba", *arguments], cwd="/", capture_output=True, encoding="utf-8",
    )


def test_copied_folder_runs_every_command(tmp_path):
    copy = shutil.copytree(SKILL.parent, tmp_path / "visual-lexicon")

    for arguments, expected in (
        (["search", "ジト目"], "jitome"), (["show", "jitome"], "Danbooru 標籤：jitome"), (["styles", "攝影"], "ek-"),
        (["design", "建築風格"], "ek-"), (["check", "jitome", "film grain"], "確認\tfilm grain\tfilm_grain"), (["sources"], "tagcomplete"),
        (["find", "空椅子|椅子|chair", "留聲機"], "物品／家具\t由「椅子」找到"),
    ):
        done = run_offline(copy, *arguments)
        assert (done.returncode, done.stderr, expected in done.stdout) == (0, "", True), arguments


def test_copied_folder_with_damaged_data_says_reinstall(tmp_path):
    (tmp_path / "pipeline").mkdir()  # of another project, which cannot rebuild this dataset
    copy = shutil.copytree(SKILL.parent, tmp_path / ".claude" / "skills" / "visual-lexicon")
    (copy / "data" / "catalogue.json").write_text("damaged", encoding="utf-8")

    done = run_offline(copy, "check", "jitome")
    assert (done.returncode, done.stderr) == (2, "")
    assert "catalogue.json" in done.stdout and "重新安裝或更新" in done.stdout and "rebuild" not in done.stdout


def test_skill_folder_has_one_level_of_folders():
    assert [path for path in SKILL.parent.glob("*/*") if path.is_dir()] == []


def test_rebuild_writes_the_data_that_the_command_reads():
    assert maintain.OUT == DATA == SKILL.parent / "data"


# Acceptance 10


def read_as_the_skill_says(text):
    """Return the ids of the entries whose lines, or whose separate descriptions, hold `text`."""
    catalogue = read_json(DATA / "catalogue.json")
    files = [category["file"] for domain in catalogue["domains"] for category in domain["categories"]]
    return {row["id"] for file in files + catalogue["description_files"] for row in rows_in(DATA / file)
            if text in json.dumps(row, ensure_ascii=False)}


@pytest.mark.parametrize("text", ["ジト目", "鄙夷", "上眼瞼畫成平直一線"], ids=["name", "synonym", "description-file"])
def test_fallback_reads_files_without_scripts(capsys, tmp_path, text):
    main(["search", text, "--json"], local_wiki=tmp_path / "absent.jsonl")
    [found] = json.loads(capsys.readouterr().out)["results"]

    assert found["danbooru_tag"] == "jitome"
    assert found["id"] in read_as_the_skill_says(text)


def test_tags_checked_without_scripts_get_the_same_results(capsys, tmp_path):
    main(["check", "dappled_sunlight", "neon_light", "xqzzy", "--json"], local_wiki=tmp_path / "absent.jsonl")
    confirmed, candidate, unknown = json.loads(capsys.readouterr().out)["results"]

    assert [confirmed["status"], candidate["status"], unknown["status"]] == ["confirmed", "candidate", "not_found"]
    assert confirmed["entry_id"] in read_as_the_skill_says('"dappled_sunlight"')
    assert read_as_the_skill_says('"neon_light"') == read_as_the_skill_says("xqzzy") == set()
    assert candidate["candidates"][0]["id"] in read_as_the_skill_says("neon_light")


def test_pattern_for_a_middle_dot_finds_the_name_without_scripts():
    pattern = re.search(r"like `(\S+\.\S+)`", SKILL.read_text(encoding="utf-8")).group(1)
    creators = (DATA / "visual-creators-creator.jsonl").read_text(encoding="utf-8").splitlines()

    assert ["Lotte Reiniger"] == [json.loads(line)["names"]["en"]["value"] for line in creators if re.search(pattern, line)]


def test_files_named_by_the_skill_exist():
    texts = [path.read_text(encoding="utf-8") for path in (SKILL, RECORDS_GUIDE)]
    named = set(re.findall(r"`(data/[\w./-]+)`", "\n".join(texts)))

    assert f"({RECORDS_GUIDE.relative_to(SKILL.parent)})" in texts[0]
    assert {"data/catalogue.json", "data/excluded.jsonl", "data/held.jsonl"} <= named
    assert {f"data/records-{name}.jsonl" for name in ("styles", "terms", "creators")} <= named
    assert [path for path in sorted(named) if not (SKILL.parent / path).exists()] == []


# Acceptance 1 and 9 of the expansion


def found_with_pattern(placeholder, text, *files, root=DATA):
    """Return {id: match} of the lines that the pattern of the guide with this placeholder finds in `files`."""
    patterns = re.findall(r"```regex\n(.*)\n```", RECORDS_GUIDE.read_text(encoding="utf-8"))
    [pattern] = [pattern for pattern in patterns if placeholder in pattern]
    lines = [line for file in files for line in (root / file).read_text(encoding="utf-8").splitlines()]
    return {json.loads(line)["id"]: match for line in lines if (match := re.search(pattern.replace(placeholder, text), line))}


@pytest.mark.parametrize("family", ["photography", "3d-games"])
def test_pattern_for_a_family_finds_its_verified_styles_without_scripts(capsys, tmp_path, family):
    main(["styles", family, "--json"], local_wiki=tmp_path / "absent.jsonl")
    listed = {style["id"] for style in json.loads(capsys.readouterr().out)["results"]}

    assert listed
    assert set(found_with_pattern("FAMILY", family, "records-styles.jsonl")) == listed


def test_creator_is_found_only_in_the_domain_that_the_skill_names(capsys, tmp_path):
    [domain] = set(re.findall(r"Search with `--domain ([\w-]+)`", SKILL.read_text(encoding="utf-8")))

    def search(*options):
        assert main(["search", "新海誠", *options, "--json"], local_wiki=tmp_path / "absent.jsonl") == 0
        return json.loads(capsys.readouterr().out)

    [creator] = search("--domain", domain)["results"]
    assert (creator["names"]["ja"], creator["verified_by"]) == ("新海誠", "ai")
    assert (search()["results"], search()["creator_total"]) == ([], 1)
    assert creator["id"] in read_as_the_skill_says("新海誠")


# Acceptance 1, 9 and 13 of the design words


CATEGORY_FILES = [
    category["file"] for domain in read_json(DATA / "catalogue.json")["domains"] for category in domain["categories"]
]
RECORDS_OF_WORDS = ("records-styles.jsonl", "records-terms.jsonl")


def report_of(capsys, tmp_path, *arguments):
    code = main([*arguments, "--json"], local_wiki=tmp_path / "absent.jsonl")
    return code, json.loads(capsys.readouterr().out)


@pytest.mark.parametrize("place", ["architecture-style", "interior-style", "product-style", "fashion-style"])
def test_patterns_for_a_design_field_find_its_words_and_marks_without_scripts(capsys, tmp_path, place):
    _, report = report_of(capsys, tmp_path, "design", place, "--all")
    words = found_with_pattern("PLACE", place, *CATEGORY_FILES)
    verified = found_with_pattern("IDS", "|".join(words), *RECORDS_OF_WORDS)

    assert words.keys() == {word["id"] for word in report["results"]}
    assert verified.keys() == {word["id"] for word in report["results"] if word["verified_by"]} != set()


def test_design_style_that_is_not_held_is_not_found_without_scripts(capsys, tmp_path):
    code, report = report_of(capsys, tmp_path, "search", "霧面未來主義")
    listed = found_with_pattern("PLACE", "architecture-style", *CATEGORY_FILES)

    assert (code, report["results"], report["creator_total"]) == (1, [], 0)
    assert listed and read_as_the_skill_says("霧面未來主義") == set()


def test_pattern_for_a_role_finds_its_holders_and_the_pattern_for_links_the_designer(capsys, tmp_path):
    creators = "records-creators.jsonl"
    _, report = report_of(capsys, tmp_path, "search", "建築師", "--domain", "visual-creators", "--all")
    _, piece = report_of(capsys, tmp_path, "show", "ek-010202")

    assert found_with_pattern("ROLE", "architect", creators).keys() == {found["id"] for found in report["results"]} != set()
    assert list(found_with_pattern("LINKED", "ek-010202", creators)) == [maker["id"] for maker in piece["originators"]] != []


def test_pattern_for_a_role_tells_verified_from_unverified(capsys, tmp_path):
    marks = {}
    for creator_id, match in found_with_pattern("ROLE", "product-designer", "records-creators.jsonl").items():
        _, report = report_of(capsys, tmp_path, "show", creator_id)
        [role] = [role for role in report["record"]["role"] if role["value"] == "product-designer"]
        marks[creator_id] = json.loads(match.group(1))
        assert marks[creator_id] == role["verified_by"], creator_id

    assert {None, "ai"} <= set(marks.values())


def test_generic_word_tells_regional_differences_and_forms_without_scripts(run, design):  # noqa: F811
    generic, form = "ek-000202", "ek-000201"
    difference = "各地都有裸露的混凝土；日本的表面較平滑。"
    edit_record(design, TERMS, generic, ["visual_traits", "zh"], linked(difference))
    edit_record(design, TERMS, form, ["regional_form_of"], [linked(generic)])
    report = show(run, generic, design)

    [verified] = found_with_pattern("IDS", generic, TERMS, root=design).values()
    assert report["record"]["visual_traits"]["zh"]["value"] == difference
    assert json.loads(verified.string)["visual_traits"]["zh"]["value"] == difference
    assert list(found_with_pattern("LINKED", generic, TERMS, root=design)) == [word["id"] for word in report["regional_forms"]] == [form]


def test_word_without_regional_forms_has_none_without_scripts(run, design):  # noqa: F811
    edit_record(design, TERMS, "ek-000201", ["regional_form_of"], [linked("ek-000202")])

    assert show(run, "ek-000201", design)["regional_forms"] == []
    assert found_with_pattern("LINKED", "ek-000201", TERMS, root=design) == {}


def test_readme_counts_are_those_of_the_dataset(run):  # noqa: F811
    dataset = load(DATA)
    records = {kind: rows_in(DATA / f"records-{kind}.jsonl") for kind in ("styles", "terms", "creators")}
    words, creators = (len(dataset.domain_entries[domain]) for domain in ("visual-basics", "visual-creators"))
    [categories] = [domain["categories"] for domain in read_json(DATA / "catalogue.json")["domains"] if domain["id"] == "visual-basics"]
    common = sum(record["common"] for record in records["styles"])
    verified = {
        kind: sum(record["visual_traits"]["zh"] is not None and all(
            text and text["verified_by"] for text in record["visual_traits"].values()
        ) for record in rows)
        for kind, rows in records.items()
    }
    found = {  # the search tells whether a creator is verified, since some have no traits
        result["id"]: result["verified_by"]
        for role in {role["value"] for record in records["creators"] for role in record["role"]}
        for result in json.loads(run("search", role, "--domain", "visual-creators", "--all", "--json", root=DATA)[1])["results"]
    }
    assert len(found) == creators
    verified["creators"] = sum(verifier is not None for verifier in found.values())
    checked = [value["verified_by"] is not None for record in dataset.types.values() for value in type_values(record)]
    readme = (ROOT / "README.md").read_text(encoding="utf-8")

    assert common == sum(all(
        text and text["verified_by"]
        for field in ("historical_background", "visual_traits", "conditions")
        for text in (record[field] or {"not researched": None}).values()
    ) for record in records["styles"])
    for text in (
        f"{words:,} vocabulary entries in {len(categories)} categories", f"{creators:,} creators", f"{len(records['styles'])} style records",
        f"{common} common styles", f"a further {verified['styles'] - common} styles have only their traits verified",
        f"{verified['terms']} verified composition, lighting", f"{verified['creators']} verified creators",
        f"{len(dataset.types):,} character types", f"{sum(checked)} of all {len(checked)} items of stock characters are verified",
    ):
        assert text in readme, text


# Acceptance 6 of the stock characters


NEGATION = re.compile(r"\b(not?|never|none|nothing|cannot|without|nor)\b|n't\b", re.IGNORECASE)


def affirms(text, verb, literal):
    """Whether a sentence of `text` has `verb` before `literal` and no negation."""
    sentences = re.split(r"(?<=[.;])\s+", " ".join(text.split()))
    return any(re.search(rf"\b{verb}\b.*{re.escape(literal)}", sentence) and not NEGATION.search(sentence) for sentence in sentences)


def test_affirms_accepts_a_plain_sentence_and_rejects_a_negated_one():
    assert affirms("Read this. The group admits\nred words.", "admits", "red words")
    assert not affirms("The group never admits red words.", "admits", "red words")


@pytest.mark.parametrize(("verb", "literal"), [
    ("is", "a stock character when the word itself carries a fixed audience expectation"),
    ("is", "optional: a type with several usual looks"),
    ("are", "an exception to this item"),
], ids=["expectation", "look-optional", "exception-to-step-2"])
def test_judging_guide_states_the_admission_rule(verb, literal):
    assert affirms((ROOT / "inputs" / "judging-guide.md").read_text(encoding="utf-8"), verb, literal)


def test_judging_guide_excludes_plain_occupations_and_kinship():
    guide = (ROOT / "inputs" / "judging-guide.md").read_text(encoding="utf-8")

    assert affirms(guide, "leaves out", "plain occupations and kinship terms")


# Acceptance 12


def test_every_source_has_a_notice():
    notices = (SKILL.parent / "NOTICES.md").read_text(encoding="utf-8")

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
