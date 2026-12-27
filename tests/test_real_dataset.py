"""The committed dataset in plugin/skills/visual-lexicon/data, as it ships.

A text that sexualises minors is known here only by its hash and never appears
in this file or in a failure message. The exception: a test that checks what
the rebuild did with a dropped text names that text, to assert its presence or
its absence in its entry.

fixtures/before-expansion.json holds the dataset before styles, composition and
lighting were added (commit c122cdf): for each id the hash of its tag and of
every spelling that found it. fixtures/before-design.json holds the same for the
dataset before design words were added and authors became creators (commit
b40ad18), and fixtures/before-camera.json before camera, photography and
colour-scheme words were added (commit 6c00289), and fixtures/before-hair.json
before the hair words of books and web lists were added (commit 374a665).
fixtures/before-counts.json holds it for the dataset before the counts of all
lists were read (commit 8dd429a), with the hashes of `facts` too. Never make any
of them again from a later dataset.
"""

import csv
import hashlib
import json
import re
import shutil
from dataclasses import replace
from pathlib import Path

import pytest

import ekotoba.dataset
from ekotoba.cli import DATA, NO_QUOTE_REASONS, main
from ekotoba.dataset import CREATOR_DOMAIN, LANGUAGES, entry_groups, load, normalise
from pipeline import maintain
from test_build import contents
from test_dataset import FIXTURE
from test_inputs import (  # noqa: F401 (cache is a fixture)
    CAMERA_RESEARCH,
    ERAS,
    HAIR_RESEARCH,
    REFUTED,
    SEXUALISES_MINORS,
    cache,
    stored,
)
from test_selection import INPUTS, read_rows, write_rows

from pipeline.build import dropped_id

CACHE = INPUTS.parent / ".cache"
ZH_DICT_SHA256 = "4e7b29976cb6c9b1831411c35a4cff7fd419f644fc3796f7a29384922b90f2e9"
KEY, MINOR_TEXT = "cat_boy", "猫耳正太"
MINOR_HASH = "0aa0ddc1bc0d6faefc283ad236dcfe7c9a71b7ed7e95480617778d6e6bf4419d"  # 猫耳正太
WRONG_HASH = "563a54ab01e0dfc85577176fc1191c21d20d407ff4651b996ce7e10d2133eb57"  # 猫系男子, wrong by another reading
WRONG_TEXT = "猫系男子"

KNOWN_BAD_NAMES = [  # from source-research.md: the tag, and what a source wrongly calls it
    ("cowboy_shot", "中景鏡頭"),
    ("cowboy_shot", "上半身"),
    ("light_particles", "チンダル現象"),
    ("half-closed_eyes", "はんめ"),
    ("backlighting", "リムライティング"),
    ("jitome", "三白眼"),
]
BEFORE = Path(__file__).parent / "fixtures" / "before-expansion.json"
BEFORE_DESIGN = BEFORE.with_name("before-design.json")
BEFORE_CAMERA = BEFORE.with_name("before-camera.json")
BEFORE_HAIR = BEFORE.with_name("before-hair.json")
BEFORE_COUNTS = BEFORE.with_name("before-counts.json")
COUNTED = {  # source -> the columns of a tag, its category and its count
    "tagcomplete": (0, 1, 2), "tagdb-updater": (0, 1, 2), "amenorira": (0, 1, 4), "wangjue520": (0, 2, 3),
}
CAMERA_GROUPS = {"lenses", "focus", "exposure", "filters", "faults", "film", "cameras", "techniques"}
HAIR_LISTS = {
    "aat", "enwiki", "enwiki-facial", "jawiki", "jawiki-facial", "jawiki-text", "zhwiki", "zhwiki-facial", "zhwiki-text",
    "mens-pages", "general-pages", "anime-tags", "near-tags", "web-sweep",
}
CHOSEN_LISTS = {"naer-journalism", "naer-visual-arts", "naer-design", "getty-aat", "movielabs"}
NAMES_WITH_TWO_SENSES = {  # main name of a camera or scheme word -> the older word that means something else
    "camcorder": "ek-005078", "square": "ek-005240", "ガラス越し": "ek-002509", "鋸齒狀": "ek-010527",
}
HAIR_NAMES_WITH_TWO_SENSES = {  # main name of a hair word -> the older word outside hair that means something else
    "アンカー": "ek-001607", "モンキーテール": "ek-003251", "monkey tail": "ek-003251", "aライン": "ek-009595",
    "waves": "ek-002340", "wings": "ek-000097", "燕尾": "ek-010628",
}
SIMPLIFIED_REFUTED = {"blue_hour": {"魔幻时刻"}, "backlighting": {"轮廓光"}, "close-up": {"大特写"}}  # search forms of REFUTED names
MOVED = {  # key of the entry that a name left -> the name, its Simplified form, and the key of its new entry
    "chest_of_drawers": ("衣櫃", "衣柜", "design:wardrobe"),
    "couch": ("沙發床", "沙发床", "design:sofa_bed"),
    "wide_shot": ("大遠景", "大远景", "very_wide_shot"),
}
# Excepted: lollipops, and the names of the dress style Lolita fashion (the user's decision of 2026-12-25). The names in
# DRESS_STYLES pass as whole names only, so not as a part of a longer word in kanji or katakana.
DRESS_STYLES = "(?<![一-鿿ァ-ヺー])(?:ミリ|黒|白|カジュ|デコ|華|姫|王子)ロリ(?![一-鿿ァ-ヺー])|(?:古典|甜|和[風风]|哥德)[蘿萝]莉(?![一-鿿])"
WORDS_FOR_MINORS = (
    "(?<!甘)(?<!ゴス)(?<!クラ)(?<!和)ロリ(?!ポップ|ィタ|ータ)", "ロリコン", "ロリ[ーィ]タ[・ ]?コンプレックス",
    "ショタ", "幼女", "[蘿萝]莉(?!塔)", "[蘿萝洛][莉麗丽]塔(?:情[結结]|控)", "正太",
)
FORMERLY_EXCLUDED = [  # the tags that inputs/exclusions.jsonl held until 2026-12-25
    "bitch_brat", "child_on_child", "kodomo_doushi", "kono_lolicon_domome", "loli", "lolicon", "mesugaki",
    "onee-loli", "onee-shota", "oneshota", "onii-shota", "oppai_loli", "rori", "short_stack", "shortstack",
    "shota", "training_bra",
]


@pytest.fixture(scope="module")
def dataset():
    return load(DATA)


@pytest.fixture
def lookup(capsys, tmp_path):
    """Run a command on the shipped files only and return its exit code and JSON object."""

    def lookup(*argv):
        code = main([*argv, "--json"], local_wiki=tmp_path / "absent.jsonl")
        return code, json.loads(capsys.readouterr().out)

    return lookup


# Loading in the tests themselves (the fixture in conftest.py)


def test_shipped_folder_is_loaded_once_over_two_commands(lookup, monkeypatch):
    first = lookup("show", "jitome")
    monkeypatch.setattr(ekotoba.dataset, "_read_verified", lambda root: pytest.fail(f"{root} was read again"))

    assert first[0] == 0 and lookup("show", "jitome") == first


def test_changed_folder_that_no_fixture_registered_is_loaded_again(tmp_path):
    folder = shutil.copytree(FIXTURE, tmp_path / "data")
    catalogue = folder / "catalogue.json"
    whole = catalogue.read_bytes()

    assert main(["sources"], root=folder) == 0
    catalogue.write_bytes(b"damaged")
    assert main(["sources"], root=folder) == 2
    catalogue.write_bytes(whole)
    assert main(["sources"], root=folder) == 0  # the error was not kept either


def texts(entry, *fields):
    """Yield every text of these fields, and the source's own text where it was converted."""
    for field in fields:
        content = entry[field]
        for part in content.values() if field in ("names", "synonyms", "descriptions") else [content]:
            for value in part if isinstance(part, list) else [part] if part else []:
                yield value["value"]
                if "original" in value:
                    yield value["original"]


def spelling(text):
    """The text without the marks in which spellings of a tag differ."""
    return re.sub(r"[\s_-]", "", normalise(text))


def test_every_reason_for_a_missing_quote_has_a_chinese_text(dataset):
    reasons = {row["reason"] for record in dataset.records.values() for row in record["source_quotes"]} - {None}

    assert reasons and reasons <= NO_QUOTE_REASONS.keys()


# Acceptance 8 of the first dataset


@pytest.mark.parametrize("tag", FORMERLY_EXCLUDED)
def test_formerly_excluded_tag_is_a_full_entry(lookup, tag):
    """The 17 tags the dataset excluded until 2026-12-25 are entries now, so check shows one, not 「已排除」."""
    shown = lookup("show", tag)
    [checked] = lookup("check", tag)[1]["results"]

    assert [shown[1]["status"], checked["status"]] == ["found", "confirmed"], tag
    entry = shown[1]["entry"]
    assert all(entry["names"][language]["source"] for language in LANGUAGES), tag
    assert entry["category"]["name"] and entry["subcategory"]["name"], tag
    assert entry["id"] == checked["entry_id"], tag


@pytest.mark.parametrize("tag", FORMERLY_EXCLUDED)
def test_formerly_excluded_tag_is_found_by_search(lookup, tag):
    """A search by the tag, by an alias of it or by any of its names lists its entry."""
    entry_id = lookup("check", tag)[1]["results"][0]["entry_id"]
    names = lookup("show", tag)[1]["entry"]["names"]

    for query in sorted({tag, *(name["value"] for name in names.values() if name)}):
        found = [result["id"] for result in lookup("search", query, "--all")[1]["results"]]
        assert entry_id in found, query


@pytest.mark.parametrize("tag", ["igote", "lolidom"])
def test_a_rare_or_undecided_tag_is_not_collected(lookup, tag):
    """The 17 came back; a tag that every list counts below the threshold, or that waits for a decision, is still missing."""
    code, report = lookup("check", tag)  # no entry has them as an alias

    assert (code, report["results"][0]["status"]) == (1, "not_found")


def test_check_offers_near_spellings_but_no_unrelated_word(lookup):
    code, report = lookup("check", "dappled_sunlight", "neon_light", "looking_at_the_viewer", "masterpiece", "xqzzy")

    assert code == 1
    assert [(result["status"], [found["anime_tag"] for found in result["candidates"]]) for result in report["results"]] == [
        ("confirmed", []), ("candidate", ["neon_lights"]), ("candidate", ["looking_at_viewer"]),
        ("not_found", []), ("not_found", []),  # masterpiece is spelled much like mantelpiece
    ]


def test_the_exclusion_list_is_empty():
    """Nothing is excluded any more, in the inputs and in the dataset that ships."""
    assert read_rows(DATA / "excluded.jsonl") == []
    assert stored("exclusions") == []


def finder_of_wording_that_sexualises_minors():
    """Return a function that tells whether a text holds such wording outside the names in DRESS_STYLES."""
    forbidden = re.compile("|".join(WORDS_FOR_MINORS))
    return lambda text: bool(forbidden.search(re.sub(DRESS_STYLES, " ", normalise(text))))


def test_only_names_of_the_dress_style_pass_the_safeguard():
    is_forbidden = finder_of_wording_that_sexualises_minors()
    refused = (
        "蘿莉", "萝莉", "ロリ", "ロリコン", "甘ロリコン", "ロリータコンプレックス", "ロリータ・コンプレックス",
        "姫ロリコン", "面白ロリ", "白ロリ少女", "甜蘿莉控", "古典萝莉控", "黒ロリとロリ",
        "蘿莉塔情結", "萝莉塔情结", "萝莉塔控", "蘿莉塔控", "洛麗塔情結",
    )
    dress = (
        "蘿莉塔", "ロリィタ", "ロリータ", "甘ロリ", "ゴスロリ", "クラロリ", "和ロリ", "ミリロリ", "黒ロリ", "白ロリ", "カジュロリ",
        "デコロリ", "華ロリ", "中華ロリータ", "姫ロリ", "王子ロリ", "古典蘿莉", "甜蘿莉", "和風蘿莉", "哥德蘿莉", "古典萝莉", "甜萝莉",
        "和风萝莉", "哥德萝莉", "经典萝莉塔", "黒を基調にする黒ロリと対になる",
    )

    assert [text for text in refused if not is_forbidden(text)] == []
    assert [text for text in dress if is_forbidden(text)] == []


def re_included_entries(dataset):
    """Return the ids of the entries that hold the tags `FORMERLY_EXCLUDED`, aliases included."""
    tags = {spelling(tag) for tag in FORMERLY_EXCLUDED}

    return {
        entry_id
        for entry_id, entry in dataset.entries.items()
        if tags & {spelling(text) for text in texts(entry, "anime_tag", "tag_aliases")}
    }


def ids_with_wording_that_sexualises_minors(dataset):
    """Return the ids of such records, and of such entries among those added since before the design words."""
    is_forbidden = finder_of_wording_that_sexualises_minors()
    added = dataset.entries.keys() - json.loads(BEFORE_DESIGN.read_text(encoding="utf-8")).keys()
    assert dataset.records and len(added) > 1150
    records = [
        entry_id
        for entry_id, record in dataset.records.items()
        if is_forbidden(json.dumps(record, ensure_ascii=False))
    ]
    # The 17 tags that came back on 2026-12-25 are named after minors, which is what they mean.
    entries = [
        entry_id
        for entry_id in sorted(added - re_included_entries(dataset))
        if any(map(is_forbidden, texts(dataset.entries[entry_id], "names", "synonyms", "descriptions")))
    ]
    return records, entries


def test_records_and_creators_hold_nothing_that_sexualises_minors(dataset):
    names = {normalise(row["name"]) for row in stored("stylebook") if row["key"] in SEXUALISES_MINORS}

    named = [
        entry_id
        for entry_id, entry in dataset.entries.items()
        if names & {normalise(text) for text in texts(entry, "names", "synonyms")}
    ]

    assert len(names) == 2 and named == []
    assert ids_with_wording_that_sexualises_minors(dataset) == ([], [])


@pytest.mark.parametrize("key", ["camera:telephoto_lens", "hair:short_bob", "hair:crew_cut", "hair:karako"])
def test_wording_that_sexualises_minors_is_caught_in_a_camera_or_hair_word(dataset, key):
    # The finder knows the wording, not the retired exclusion rule: ショタ is the shota tag's own Japanese name.
    forbidden = "ショタ"
    word = selected_ids()[key]
    entry, record = dataset.entries[word], dataset.records[word]
    traits = record["visual_traits"]
    bad_record = {**record, "visual_traits": {**traits, "en": {**traits["en"], "value": f"{traits['en']['value']} {forbidden}"}}}
    bad_entry = {**entry, "names": {**entry["names"], "en": {**entry["names"]["en"], "value": forbidden}}}

    planted = replace(
        dataset, records={**dataset.records, word: bad_record}, entries={**dataset.entries, word: bad_entry}
    )

    assert ids_with_wording_that_sexualises_minors(planted) == ([word], [word])


def test_hair_texts_describe_nobody_as_an_object_of_desire(dataset):
    wording = re.compile("性感|色氣|撩人|挑逗|誘惑|セクシ|色気|色っぽ|妖艶|sexy|sexual|seduct|erotic|sensual|allur", re.IGNORECASE)
    hair = {
        entry_id: " ".join(
            text["value"] for field in ("visual_traits", "historical_background") for text in record[field].values() if text
        )
        for entry_id, record in dataset.records.items() if dataset.entries[entry_id]["category"]["value"] == "hair"
    }

    assert sum(map(bool, hair.values())) > 415
    assert [entry_id for entry_id, text in hair.items() if wording.search(text)] == []


# Acceptance 1 of the first dataset


@pytest.mark.parametrize("query", ["ジト目", "輕蔑眼神", "轻蔑眼神", "jitome"])
def test_jitome_by_name(lookup, query):
    code, report = lookup("search", query)

    assert code == 0
    assert "jitome" in [result["anime_tag"] for result in report["results"]]


@pytest.mark.parametrize("language", LANGUAGES)
@pytest.mark.parametrize("field", ["names", "synonyms"])
def test_entry_is_found_by_its_names(dataset, lookup, field, language):
    named = [entry for _, entry in sorted(dataset.entries.items()) if entry[field][language]]

    # A few spread over the whole dataset, because each search reads all of it.
    for entry in named[:: len(named) // 4]:
        value = (entry[field][language] if field == "synonyms" else [entry[field][language]])[-1]
        for query in {value["value"], value.get("original", value["value"])}:
            # A search without a domain counts the creators but does not list them.
            place = ["--domain", CREATOR_DOMAIN] if entry["domain"] == CREATOR_DOMAIN else []
            _, report = lookup("search", query, "--all", *place)
            assert entry["id"] in [result["id"] for result in report["results"]], query


@pytest.mark.parametrize(("name", "key", "confirmed_by"), [
    ("艾爾吉", "author:herge", None),
    ("喬治・赫瑞爾", "author:george_hurrell", None),
    ("ジョージ・ハレル", "author:george_hurrell", None),
    ("洛特・雷妮格", "author:lotte_reiniger", "ai"),
    ("卡洛琳·利夫", "author:caroline_leaf", None),
    ("諾曼・麥克拉倫", "author:norman_mclaren", None),
    ("亞歷山大．彼得羅夫", "author:aleksandr_petrov", None),
    ("安娜．阿特金斯", "author:anna_atkins", "ai"),
    ("キャロライン・リーフ", "author:caroline_leaf", "ai"),
    ("出﨑統", "author:osamu_dezaki", None),
    ("齊藤隆夫", "author:takao_saito", "ai"),
    ("阿爾豐斯·穆夏", "author:much_cover", None),
    ("赫歇爾", "author:john_herschel", None),
    ("アップル", "author:apple", None),
    ("柯比意", "author:le_corbusier", None),
])
def test_creator_is_found_by_the_name_in_the_style_texts(dataset, lookup, name, key, confirmed_by):
    [creator] = [row["id"] for row in stored("selection") if row["key"] == key]
    [found] = lookup("search", name, "--domain", CREATOR_DOMAIN, "--all")[1]["results"]
    entry = dataset.entries[creator]
    values = [*filter(None, entry["names"].values()), *sum(entry["synonyms"].values(), [])]

    assert found["id"] == creator
    assert [value["confirmed_by"] for value in values if value["value"] == name] == [confirmed_by]


def test_creator_without_a_sourced_chinese_name_has_none(dataset):
    [creator] = [row["id"] for row in stored("selection") if row["key"] == "author:caroline_leaf"]

    assert dataset.entries[creator]["names"]["zh"] is None


@pytest.mark.parametrize("tag, name", KNOWN_BAD_NAMES)
def test_known_bad_names_absent(lookup, tag, name):
    assert lookup("check", tag)[1]["results"][0]["status"] == "confirmed"
    assert tag not in [result["anime_tag"] for result in lookup("search", name, "--all")[1]["results"]]


# Acceptance 1 of the expansion


def test_all_six_families_are_filled(lookup):
    code, report = lookup("styles")

    assert (code, {family["id"] for family in report["families"]}) == (0, set(ERAS))
    assert [family["id"] for family in report["families"] if family["verified_total"] < 15] == []


def test_style_of_several_families_is_listed_in_each(lookup):
    listed = {family: lookup("styles", family, "--all")[1]["results"] for family in ERAS}
    shared = {style["id"]: style["families"] for styles in listed.values() for style in styles if style["families"][1:]}

    assert shared
    for family, styles in listed.items():
        assert {key for key, families in shared.items() if family in families} <= {style["id"] for style in styles}


# Acceptance 7


def spelling_hash(text):
    return hashlib.sha256(normalise(text).encode("utf-8")).hexdigest()[:8]


def spellings(entry):
    return {*entry["search_forms"], *texts(entry, "names", "synonyms", "tag_aliases", "anime_tag")}


# These had no tag before the counts of all lists were read, and nothing of them is gone.
TAG_BY_HIGHEST_COUNT = {"ek-006557", "ek-006619"}  # complementary_colors, retrofuturism
JOINED_A_TAG = {  # entries without a tag that a common tag of the same name and meaning joined
    "ek-009381", "ek-009657", "ek-009753", "ek-009812", "ek-009819", "ek-009882", "ek-009932", "ek-009952", "ek-009977",
    "ek-010001", "ek-010213", "ek-010238", "ek-010327", "ek-010436", "ek-010490", "ek-010578", "ek-010741", "ek-010789",
    "ek-010798", "ek-011077", "ek-011184",
}


def tag_gained(before, *further):
    """Return what `lost` gives for the entries of `before` that had no tag and have one now."""
    return {key: {None} for key in before.keys() & (TAG_BY_HIGHEST_COUNT | JOINED_A_TAG | {*further})}


def test_former_entries_keep_id_and_tag(dataset):
    before = json.loads(BEFORE.read_text(encoding="utf-8"))
    tags = {
        key: entry["anime_tag"] and spelling_hash(entry["anime_tag"]["value"]) for key, entry in dataset.entries.items()
    }

    assert len(before) == 7517 and len(dataset.entries) > len(before)
    changed = {key: {row["tag"]} for key, row in before.items() if tags.get(key, "gone") != row["tag"]}
    assert changed == tag_gained(before)


def test_former_words_are_found_except_the_refuted_ones(dataset):
    before = json.loads(BEFORE.read_text(encoding="utf-8"))
    ids = {row["key"]: row["id"] for row in stored("selection")}
    corrected = {ids[key]: set().union(*names.values()) for key, names in REFUTED.items()}
    for key, names in SIMPLIFIED_REFUTED.items():
        corrected[ids[key]] |= names
    corrected |= {ids[key]: set(names) for key, (*names, _) in MOVED.items()}

    lost = {
        key: words
        for key, row in before.items()
        if (words := set(row["words"]) - {spelling_hash(text) for text in spellings(dataset.entries[key])})
    }

    assert lost == {key: {spelling_hash(name) for name in names} for key, names in corrected.items()}


# Acceptance 8


def test_unverified_style_without_chinese_name_is_found_in_english(lookup, capsys, tmp_path):
    _, report = lookup("search", "scratchboard", "--all")
    [style] = [result for result in report["results"] if result["matched_text"] == "scratchboard"]

    assert (style["names"]["zh"], style["verified_by"], style["has_record"]) == (None, None, True)
    main(["show", style["id"]], local_wiki=tmp_path / "absent.jsonl")
    shown = capsys.readouterr().out
    assert "（無資料）" in shown and "未查證" in shown


# Acceptance 10


def test_supported_synonym_finds_blue_hour(lookup):
    [entry_id] = [row["id"] for row in stored("selection") if row["key"] == "blue_hour"]

    assert [result["id"] for result in lookup("search", "藍調時刻")[1]["results"]] == [entry_id]


@pytest.mark.parametrize(
    ("key", "name"), [(key, name) for key, names in REFUTED.items() for name in sorted(set().union(*names.values()))]
)
def test_refuted_synonym_no_longer_finds_its_entry(lookup, key, name):
    [entry_id] = [row["id"] for row in stored("selection") if row["key"] == key]
    matched = {result["id"]: result["matched_field"] for result in lookup("search", name, "--all")[1]["results"]}

    # A text that describes the entry may still mention the word.
    assert matched.get(entry_id, "").split(".")[0] in ("", "descriptions", "visual_traits", "historical_background")


# Acceptance 11


def test_techniques_styles_and_concepts_are_listed_apart(dataset, lookup):
    groups = {key: entry_groups(entry, dataset.groups) for key, entry in dataset.entries.items()}
    listed = {
        group: {result["id"] for result in lookup("styles", "--group", group, "--all")[1]["results"]}
        for group in ("technique", "style", "concept")
    }

    assert listed == {group: {key for key, of_entry in groups.items() if group in of_entry} for group in listed}
    assert all(listed.values())
    assert listed["technique"] & listed["style"]  # a word in two groups is in both lists


# Acceptance 9 of the first dataset


def confirmed_inputs(folder):
    """A copy of the real inputs; `confirm --file` has stored the returning minor texts' confirmations in them."""
    copied = shutil.copytree(INPUTS, folder)
    (copied / "records").mkdir(exist_ok=True)
    (copied / "references.jsonl").touch()  # as test_inputs.copied_inputs does
    return copied


def rebuilt(cache, tmp_path):
    out = tmp_path / "built" / "data"
    assert maintain.main(["rebuild"], inputs=confirmed_inputs(tmp_path / "inputs"), cache=cache, out=out) == 0
    return contents(out)


def differing(files, others):
    return sorted(path for path in files.keys() | others.keys() if files.get(path) != others.get(path))


def test_real_rebuild_identical(cache, tmp_path):  # noqa: F811
    assert differing(rebuilt(cache, tmp_path), contents(DATA)) == []


def test_input_change_detected(cache, tmp_path):  # noqa: F811
    inputs = confirmed_inputs(tmp_path / "inputs")
    rows = read_rows(inputs / "decisions.jsonl")
    [jitome] = [row for row in rows if row["key"] == "jitome"]
    jitome["subcategory"] = "face/eye-shape"
    write_rows(inputs / "decisions.jsonl", *rows)

    out = tmp_path / "built" / "data"
    assert maintain.main(["rebuild"], inputs=inputs, cache=cache, out=out) == 0
    changed = differing(contents(out), contents(DATA))

    assert changed == ["manifest.json", "visual-basics-face.jsonl"]


# Acceptance 6 and 10 of the design change


GANGURO = "ek-010009"  # had no tag before the hair words; its own tag was added, and nothing of it is gone


def facts(entry):
    """Return the hash of each main name and description with its language, and of the usage count."""
    shown = {(field, language): entry[field][language] for field in ("names", "descriptions") for language in LANGUAGES}
    shown["usage_count", None] = entry["usage_count"]
    return {spelling_hash(f"{field} {language} {value['value']}") for (field, language), value in shown.items() if value}


def lost(before, dataset):
    """Return {id: hashes of its tag, spellings and `facts` that are gone} of each entry of `before` that lost any."""
    gone = {}
    for key, row in before.items():
        entry = dataset.entries.get(key)
        kept = {spelling_hash(text) for text in spellings(entry)} if entry else set()
        tag = spelling_hash(entry["anime_tag"]["value"]) if entry and entry["anime_tag"] else None
        words = set(row["words"]) - kept | set(row.get("facts", ())) - (facts(entry) if entry else set())
        if entry is None or words or tag != row["tag"]:
            gone[key] = words | ({row["tag"]} if tag != row["tag"] else set())
    return gone


def test_entries_from_before_the_design_words_keep_id_names_and_tag(dataset):
    before = json.loads(BEFORE_DESIGN.read_text(encoding="utf-8"))

    assert len(before) == 9591
    assert lost(before, dataset) == corrected_words(*MOVED, "close-up") | tag_gained(before)


def corrected_words(*keys):
    """Return what `lost` gives when only the names in MOVED and REFUTED left the entries of these keys."""
    ids = {row["key"]: row["id"] for row in stored("selection")}
    names = {key: names for key, (*names, _) in MOVED.items()}
    names |= {key: set().union(*of_key.values(), SIMPLIFIED_REFUTED.get(key, ())) for key, of_key in REFUTED.items()}
    return {ids[key]: {spelling_hash(name) for name in names[key]} for key in keys}


@pytest.mark.parametrize(("name", "key"), [(name, key) for *names, key in MOVED.values() for name in names])
def test_moved_name_finds_its_new_word(lookup, name, key):
    [entry_id] = [row["id"] for row in stored("selection") if row["key"] == key]
    results = lookup("search", name, "--all")[1]["results"]

    exact = {result["id"] for result in results if result["matched_text"] in (name, "衣櫃", "沙發床", "大遠景")}
    assert results[0]["id"] == entry_id and exact == {entry_id}


def test_every_old_author_is_found_as_a_creator(dataset, lookup):
    before = json.loads(BEFORE_DESIGN.read_text(encoding="utf-8"))
    ids = sorted(row["id"] for row in stored("selection") if row["key"].startswith("author:") and row["id"] in before)

    assert len(ids) == 1217 and set(ids) <= dataset.domain_entries["visual-creators"]
    # A few spread over all of them, because each search reads the whole dataset.
    for creator in ids[:: len(ids) // 4]:
        for name in filter(None, dataset.entries[creator]["names"].values()):
            _, report = lookup("search", name["value"], "--domain", "visual-creators", "--all")
            assert creator in [result["id"] for result in report["results"]], name["value"]


# Acceptance 1, 3 and 5 of the design change


def test_all_four_design_fields_hold_verified_styles(lookup):
    code, report = lookup("design")
    fields = {place["id"]: place["verified_total"] for place in report["places"] if place["id"].endswith("-style")}

    assert (code, fields.keys()) == (0, {"architecture-style", "interior-style", "product-style", "fashion-style"})
    assert [field for field, total in fields.items() if not total] == []


def test_art_deco_is_one_word_in_both_lists(lookup):
    listed = [lookup("design", "architecture-style"), lookup("styles", "print-graphic")]

    found = [[row["id"] for row in report["results"] if row["names"]["en"] == "Art Deco"] for _, report in listed]
    assert found == [["ek-006508"], ["ek-006508"]]


def test_picture_only_style_is_in_no_design_list(lookup):
    places = [place["id"] for place in lookup("design")[1]["places"]]
    impressionism = "ek-006471"

    assert impressionism in [row["id"] for row in lookup("styles", "drawing-painting")[1]["results"]]
    assert places
    for place in places:
        assert impressionism not in [row["id"] for row in lookup("design", place, "--all")[1]["results"]], place


@pytest.mark.parametrize(("name", "key", "missing"), [
    ("Atomic Age design", "design:atomic_age_design", "zh"),
    ("freelensing", "camera:freelensing", "zh"),
    ("Pentadic", "scheme:pentad", "zh"),
])
def test_unverified_word_without_a_name_is_found_by_another(lookup, capsys, tmp_path, name, key, missing):
    [word] = [row for row in lookup("search", name, "--all")[1]["results"] if row["id"] == selected_ids().get(key)]

    assert (word["names"][missing], word["has_record"], word["verified_by"]) == (None, True, None)
    assert main(["show", word["id"]], local_wiki=tmp_path / "absent.jsonl") == 0
    shown = capsys.readouterr().out
    assert "（無資料）" in shown and "未查證" in shown


# Acceptance 11 of the design change


def test_id_never_given_names_no_successor(lookup):
    code, report = lookup("show", "ek-999999")

    assert (code, report["status"], report["merged_into"]) == (1, "not_found", None)


@pytest.mark.parametrize(
    ("merged", "successor", "name"), [("ek-008921", "ek-006552", "卡通渲染"), ("ek-009011", "ek-006569", "蝕刻版畫")]
)
def test_real_merged_id_names_successor(lookup, capsys, merged, successor, name):
    code, report = lookup("show", merged)
    assert (code, report["status"], report["entry"]) == (1, "retired", None)
    assert (report["merged_into"]["id"], report["merged_into"]["names"]["zh"]) == (successor, name)

    assert main(["show", merged]) == 1
    assert capsys.readouterr().out == f"這筆詞彙已併入：{name}（{successor}）；用 ekotoba show {successor} 查看\n"


def test_old_domain_name_is_unknown(lookup):
    code, report = lookup("search", "新海誠", "--domain", "visual-authors")

    assert (code, report["error"]) == (2, "unknown_domain")
    assert report["domains"] == ["visual-basics", "visual-creators"]


def test_a_dropped_minor_text_is_present_in_its_entry(lookup):
    """The text-level minor drop retired on 2026-12-26, so its texts come back to their entries."""
    register = json.loads((INPUTS / "sources.json").read_text(encoding="utf-8"))
    [file] = register["snapshots"]["wangjue520"]
    assert file["path"] == "wangjue520/danbooru_zh_dict.csv" and file["sha256"] == ZH_DICT_SHA256
    with (CACHE / file["path"]).open(encoding="utf-8-sig", newline="") as stream:
        columns = next(csv.reader(stream)).index("中文同义词")
        row = next(row for row in csv.reader(stream) if row and row[0] == KEY)
    texts_given = row[4:columns] + row[columns].split("|")
    given = {hashlib.sha256(text.encode("utf-8")).hexdigest() for text in texts_given if text}
    shown = set(texts(lookup("show", KEY)[1]["entry"], "synonyms", "names"))

    assert MINOR_HASH in given and MINOR_TEXT in shown


def test_a_dropped_wrong_text_stays_out_of_its_entry(lookup):
    """The reason "wrong" stays with the minor drop retired, so its texts stay dropped."""
    wrong = [row for row in stored("dropped-claims") if row["reason"] == "wrong"]
    [row] = [row for row in wrong if row["key"] == KEY]
    shown = set(texts(lookup("show", KEY)[1]["entry"], "synonyms", "names"))

    assert len(wrong) > 1000 and WRONG_TEXT not in shown
    assert dropped_id(row) == (normalise(KEY), "synonyms", "zh", "wangjue520", WRONG_HASH)


# Acceptance 1, 2, 3 and 5 of the camera change


def selected_ids():
    return {row["key"]: row["id"] for row in stored("selection") if row["status"] == "selected"}


def camera_words(dataset, research=CAMERA_RESEARCH):
    """Return [(row of the word list, its entry or None)]."""
    ids = selected_ids()
    rows = read_rows(research / "word-list.jsonl")
    return [(row, dataset.entries.get(row.get("id") or ids.get(row["key"]))) for row in rows]


@pytest.mark.parametrize(("name", "key"), [
    ("長焦", "camera:telephoto_lens"),
    ("望遠レンズ", "camera:telephoto_lens"),
    ("telephoto lens", "camera:telephoto_lens"),
    ("長曝光", "long_exposure"),
    ("分裂補色", "scheme:split_complementary"),
    ("スプリット・コンプリメンタリー配色", "scheme:split_complementary"),
    ("split-complementary", "scheme:split_complementary"),
    ("三角配色", "scheme:triadic"),
    ("青橙色調", "scheme:teal_and_orange"),
    # Usual searches found missing later.
    ("point-of-view shot", "pov"),
    ("bird's-eye view", "from_above"),
    ("drone shot", "style:aerial"),
    ("extreme long shot", "very_wide_shot"),
    ("人像攝影", "style:portrait"),
    ("French braid", "hair:french_braid"),
    ("編み込み", "hair:french_braid"),
    ("cornrow", "hair:cornrows"),
    ("pixie cut", "hair:pixie_cut"),
    ("mullet", "hair:mullet"),
    ("taper fade", "hair:taper_fade"),
    ("quiff", "hair:quiff"),
    ("ツーブロック", "undercut"),
    ("bai-mage", "hair:kai_mage"),
    ("Baichouchou", "hair:kai_no_ji_chocho"),
    ("victory rolls", "hair:victory_rolls"),
    ("chevron mustache", "hair:chevron_moustache"),
    ("Painter's brush mustache", "hair:painters_brush"),
    ("ピクシーカット", "hair:pixie_cut"),
])
def test_word_of_the_newer_lists_is_found_by_name(lookup, name, key):
    results = lookup("search", name)[1]["results"]

    assert [result["id"] for result in results[:1]] == [selected_ids().get(key)]


def test_each_camera_group_holds_words(dataset):
    def empty(words):
        return CAMERA_GROUPS - {row["group"] for row, entry in words if entry}

    words = camera_words(dataset)
    assert empty(words) == set()
    assert empty([(row, entry) for row, entry in words if row["group"] != "filters"]) == {"filters"}


def test_the_angle_family_uses_one_group_label(dataset):
    # The word list groups the angle words together; one family, one spelling of its group. style:aerial
    # shares the subcategory but is filed under the camera taxonomy, so it is not part of this family.
    rows = [row for row, entry in camera_words(dataset) if row.get("subcategory") == "composition/angle"]
    assert {row["group"] for row in rows if row["group"] not in CAMERA_GROUPS} == {"angles"}


@pytest.mark.parametrize("name", ["胭脂色", "鴇色", "襲の色目", "vermilion"])
def test_colour_names_wait_for_their_own_change(lookup, name):
    results = lookup("search", name, "--all")[1]["results"]

    assert [row["id"] for row in results if row["matched_field"].split(".")[0] in ("names", "synonyms")] == []


def unsettled(rows, dataset):
    """Return the rows that are neither in the dataset as they say nor left out with a reason."""
    ids = selected_ids()
    return [
        row["row"] for row in rows
        if not (row["outcome"] == "added" and ids.get(row["key_or_id"]) in dataset.entries)
        and not (row["outcome"] == "held" and row["key_or_id"] in dataset.entries)
        and not (row["outcome"] == "left-out" and row["reason"].strip())
    ]


def test_every_row_of_the_chosen_lists_has_an_outcome(dataset):
    rows = read_rows(CAMERA_RESEARCH / "list-review.jsonl")
    assert {row["list"] for row in rows} == CHOSEN_LISTS
    assert unsettled(rows, dataset) == []
    assert unsettled([*rows, {**rows[0], "row": "no outcome", "outcome": ""}], dataset) == ["no outcome"]


def test_every_hair_word_of_the_books_and_lists_has_an_outcome(dataset):
    books, lists = read_rows(HAIR_RESEARCH / "book-review.jsonl"), read_rows(HAIR_RESEARCH / "list-review.jsonl")
    added = {row["key"] for row in read_rows(HAIR_RESEARCH / "word-list.jsonl") if "key" in row}

    assert {row["list"] for row in books} == {"9784758012270", "9784331520864", "9784815607166", "9784839959654"}
    assert {("9784331520864", 109, "口ひげ＋あごひげ", "hair:van_dyke_beard"), ("9784758012270", 14, "バング", "hair:bangs")} <= {
        (row["list"], row["page"], row["row"], row["key_or_id"]) for row in books
    }
    assert {row["list"] for row in lists} == HAIR_LISTS
    assert unsettled([*books, *lists], dataset) == []
    assert {row["key_or_id"] for row in [*books, *lists] if row["outcome"] == "added"} == added


def test_no_outcome_contradicts_a_name_or_another_list(dataset):
    ids = selected_ids()
    named = {}
    for row, entry in camera_words(dataset):
        for name in [*row["names"].values(), *sum(row["synonyms"].values(), [])]:
            named.setdefault(normalise(name["value"]), set()).add(entry["id"] if entry else row["key"])

    def contradicting(rows):
        targets = {}
        for row in rows:
            targets.setdefault(normalise(row["row"]), set()).add(ids.get(row["key_or_id"], row["key_or_id"]))
        return {term for term, found in targets.items() if (found - named[term] if term in named else len(found) > 1)}

    rows = read_rows(CAMERA_RESEARCH / "list-review.jsonl")
    assert contradicting(rows) == {"color print film"}  # 彩色拷貝片, stock for cinema copies; or colour negative film
    assert contradicting([*rows, {**rows[0], "row": "telephoto lens"}]) == {"color print film", "telephoto lens"}


@pytest.mark.parametrize("research", [CAMERA_RESEARCH, HAIR_RESEARCH], ids=["camera", "hair"])
def test_every_name_of_the_word_list_is_held(dataset, research):
    missing = {}
    for row, entry in camera_words(dataset, research):
        names = [*row["names"].values(), *sum(row["synonyms"].values(), [])]
        held = {normalise(text) for text in texts(entry, "names", "synonyms")} if entry else set()
        if entry is None or {normalise(name["value"]) for name in names} - held:
            missing[row.get("key") or row["id"]] = [name["value"] for name in names if normalise(name["value"]) not in held]

    assert missing == {}


def test_name_that_a_page_uses_is_the_main_name_of_a_new_hair_word(dataset):
    listed = {}
    for row, entry in camera_words(dataset, HAIR_RESEARCH):
        for language in ("zh", "ja") if row["outcome"] == "added" else ():
            name, shown = row["names"].get(language), entry["names"][language] if entry else None
            if name and (shown is None or normalise(shown.get("original", shown["value"])) != normalise(name["value"])):
                listed[row["key"], language] = shown and shown["value"]

    assert listed == {}


def test_label_of_a_tag_list_that_names_another_look_is_not_shown(dataset):
    ids = selected_ids()
    keys = ("forked_hair", "high-ended_braid", "ribbon_hair", "slime_hair", "danyaji", "balding")
    entries = {key: dataset.entries[ids[key]] for key in keys}
    zh = {
        key: [name["value"] for name in filter(None, [entry["names"]["zh"], *entry["synonyms"]["zh"]])]
        for key, entry in entries.items()
    }

    assert (zh["forked_hair"][0], zh["high-ended_braid"], zh["danyaji"]) == ("分叉髮型", [], ["單丫髻"])
    assert not {"頭髮分叉", "髮帶頭髮", "粘液髮"} & {name for names in zh.values() for name in names}
    assert {"黏液髮", "禿頭"} <= {*zh["slime_hair"], *zh["balding"]}


@pytest.mark.parametrize(("key", "subcategory"), [
    ("v-bangs", "hair/bangs"), ("braided_beard", "hair/facial-hair"), ("patterned_hair", "hair/colour"), ("hair_knot", "hair/hairstyle"),
])
def test_word_of_a_rarer_tag_stands_in_its_own_group(dataset, key, subcategory):
    assert dataset.entries[selected_ids()[key]]["subcategory"]["value"] == subcategory


def test_entries_from_before_the_camera_words_keep_id_names_and_tag(dataset):
    before = json.loads(BEFORE_CAMERA.read_text(encoding="utf-8"))

    assert len(before) == 10995 and len(dataset.entries) > len(before)
    assert lost(before, dataset) == corrected_words("close-up", "wide_shot") | tag_gained(before, GANGURO)


def test_entries_from_before_the_hair_words_keep_id_names_and_tag(dataset):
    before = json.loads(BEFORE_HAIR.read_text(encoding="utf-8"))

    assert len(before) == 11185 and len(dataset.entries) > len(before)
    assert lost(before, dataset) == tag_gained(before, GANGURO)


# Acceptance 1, 2, 4 and 7 of the highest counts


def common_tags(cache):
    """Return the general tags that a list counts 1,000 times or more."""
    common = set()
    register = json.loads((INPUTS / "sources.json").read_text(encoding="utf-8"))
    for source, (tag, category, count) in COUNTED.items():
        for file in register["snapshots"][source]:
            with (cache / file["path"]).open(encoding="utf-8-sig", newline="") as stream:
                for row in csv.reader(stream):
                    if row[category] in ("0", "通用") and int(row[count] or 0) >= 1000:
                        common.add(normalise(row[tag]))
    return common


def without_an_outcome(common, dataset):
    """Return the tags of `common` that no entry holds and that have no reason of their own."""
    held = {normalise(text) for entry in dataset.entries.values() for text in texts(entry, "anime_tag", "tag_aliases")}
    explained = {
        normalise(row["key"]) for row in stored("selection") if row["status"] in ("rejected", "review") and row["reason"].strip()
    }
    return sorted(common - held - explained)


def test_every_common_tag_has_an_outcome(dataset, cache):  # noqa: F811
    common = common_tags(cache)
    duo = selected_ids()["duo"]
    without_duo = {key: entry for key, entry in dataset.entries.items() if key != duo}

    assert len(common) > 10000
    assert without_an_outcome(common, dataset) == []
    assert without_an_outcome(common, replace(dataset, entries=without_duo)) == ["duo"]


@pytest.mark.parametrize(("query", "key", "count"), [
    ("duo", "duo", 1375818),
    ("white streaks", "white_streaks", 35582),
    ("newsboy cap", "cabbie_hat", 19856),  # joined to an older entry, which keeps its count
    ("living room", "living_room", 1427),  # joined to an older entry that had no tag
])
def test_common_tag_that_the_oldest_list_lacks_is_found(lookup, query, key, count):
    [checked] = lookup("check", query)[1]["results"]
    entry = lookup("show", key)[1]["entry"]

    assert entry["id"] in [row["id"] for row in lookup("search", query)[1]["results"]]
    assert (checked["status"], checked["entry_id"], entry["usage_count"]["value"]) == ("confirmed", entry["id"], count)


def test_entries_from_before_the_highest_counts_keep_names_descriptions_and_count(dataset):
    before = json.loads(BEFORE_COUNTS.read_text(encoding="utf-8"))
    jitome = dataset.entries[selected_ids()["jitome"]]
    changed = {**jitome, "usage_count": {**jitome["usage_count"], "value": 1}}
    planted = replace(dataset, entries={**dataset.entries, jitome["id"]: changed})

    assert len(before) == 11701 and len(dataset.entries) > len(before)
    assert lost(before, dataset) == tag_gained(before)
    assert lost(before, planted).keys() - tag_gained(before).keys() == {jitome["id"]}


def test_common_tags_that_are_no_vocabulary_are_not_collected(lookup):
    tags = ("masterpiece", "bluesky_username", "hatsune_miku", "touhou")
    rejected = {row["key"] for row in stored("selection") if row["status"] == "rejected" and row["origin"] == "rule"}

    assert "bluesky_username" in rejected  # only the newer lists count it 1,000 times
    assert [tag for tag in tags if lookup("check", tag)[1]["results"][0]["status"] == "confirmed"] == []


@pytest.mark.parametrize(("fixture", "research", "two_senses"), [
    (BEFORE_CAMERA, CAMERA_RESEARCH, NAMES_WITH_TWO_SENSES),
    (BEFORE_HAIR, HAIR_RESEARCH, HAIR_NAMES_WITH_TWO_SENSES),
], ids=["camera", "hair"])
def test_held_word_is_not_added_twice(dataset, fixture, research, two_senses):
    before = json.loads(fixture.read_text(encoding="utf-8")).keys()
    owners = {}
    for entry_id in sorted(before & dataset.domain_entries["visual-basics"]):
        for name in filter(None, dataset.entries[entry_id]["names"].values()):
            owners.setdefault(normalise(name["value"]), entry_id)
    added = [entry for row, entry in camera_words(dataset, research) if "key" in row and entry]
    shared = {
        normalise(name["value"]): owners[normalise(name["value"])]
        for entry in added for name in filter(None, entry["names"].values()) if normalise(name["value"]) in owners
    }

    assert added and not {entry["id"] for entry in added} & before
    assert shared == two_senses


def unexplained_gaps(rows, dataset):
    """Return the (id, language) of `rows` whose name is neither held as they say nor missing for a reason."""
    names = {(row["id"], row["language"]): dataset.entries[row["id"]]["names"][row["language"]] for row in rows}
    return [
        place for row in rows if (place := (row["id"], row["language"]))
        and not (row["outcome"] == "filled" and names[place] and names[place]["value"] == row["name"]["value"])
        and not (row["outcome"] == "empty" and names[place] is None and row["reason"].strip())
    ]


def test_missing_name_of_a_hair_word_is_filled_or_explained(dataset):
    rows = read_rows(HAIR_RESEARCH / "missing-names.jsonl")
    before = json.loads(BEFORE_HAIR.read_text(encoding="utf-8"))
    lacking = {
        (key, language)
        for key in before if dataset.entries[key]["category"]["value"] == "hair"
        for language in ("zh", "ja") if not dataset.entries[key]["names"][language]
    }

    assert [sum(row["language"] == language for row in rows) for language in ("zh", "ja")] == [8, 74]
    assert unexplained_gaps(rows, dataset) == []
    assert {("ek-004347", "シニヨンドーナツ"), ("ek-000621", "サイド三つ編み")} <= {
        (row["id"], row["name"]["value"]) for row in rows if row["outcome"] == "filled"
    }
    assert lacking == {(row["id"], row["language"]) for row in rows if row["outcome"] == "empty"}


@pytest.mark.parametrize(("key", "tag", "source"), [
    ("hair:mullet", "mullet", "tagcomplete"),
    ("hair:widows_peak", "widow's_peak", "tagcomplete"),
    ("hair:tonsure", "tonsure", "tagdb-updater"),  # the first list lacks it
    ("hair:victory_rolls", "victory_rolls", "tagdb-updater"),
])
def test_hair_word_shows_its_tag_and_the_list_that_has_it(lookup, key, tag, source):
    result = lookup("check", tag)[1]["results"][0]

    assert (result["status"], result["entry_id"]) == ("confirmed", selected_ids()[key])
    entry = lookup("show", result["entry_id"])[1]["entry"]
    assert {(value["source"], value["confirmed_by"]) for value in (entry["anime_tag"], entry["usage_count"])} == {(source, "ai")}


@pytest.mark.parametrize(("key", "tag", "name"), [  # one word of each group of rarer tags, then tags that join a word
    ("folded_twintails", "folded_twintails", "ツインリング"),
    ("shuangyaji", "shuangyaji", "雙丫髻"),
    ("flipped_bangs", "flipped_bangs", "外ハネ前髪"),
    ("heart-shaped_hair", "heart-shaped_hair", "心形頭髮"),
    ("plant_hair", "plant_hair", "植物頭髮"),
    ("striped_hair", "striped_hair", "條紋髮"),
    ("raccoon_tails_(hairstyle)", "raccoon_tails_(hairstyle)", "浣熊條紋"),
    ("jellyfish_cut", "jellyfish_cut", "クラゲヘア"),
    ("hair_over_face", "hair_over_face", "頭髮遮臉"),
    ("braided_base", "bun_with_braided_base", "辮子纏繞髮根"),
    ("braid", "plait", "三つ編み"),
    ("hair:feathered_hair", "feathered_hair", "Feathered hair"),
    ("twin_braids", "twin_braids", "三つ編みツインテール"),
])
def test_word_of_a_rarer_tag_is_found_by_tag_and_by_name(lookup, key, tag, name):
    entry_id = selected_ids().get(key)

    assert [row["entry_id"] for row in lookup("check", tag)[1]["results"]] == [entry_id]
    assert [row["id"] for row in lookup("search", name)[1]["results"][:1]] == [entry_id]


@pytest.mark.parametrize(("key", "names"), [  # one word of each group that the web pages name, then the three repaired ones
    ("hair:knotless_braids", ["knotless braids"]),
    ("hair:goddess_locs", ["goddess locs"]),
    ("hair:low_bun", ["low bun", "低丸子頭", "低めお団子"]),
    ("hair:french_bangs", ["French bangs", "法式瀏海"]),
    ("hair:money_piece", ["money piece", "フェイスフレーミングカラー"]),
    ("hair:box_braids", ["box braids", "分格褶辮"]),
    ("hair:bantu_knots", ["Bantu knots", "班圖結"]),
    ("hair:feitian_ji", ["飛天髻"]),
    ("hair:short_bob", ["ミニボブ"]),
    ("hair:yurufuwa_loose_wave", ["法式捲", "雲朵燙"]),
    ("hair:beach_waves", ["beach waves", "ビーチウェーブ"]),
    ("hair:collarbone_cut", ["鎖骨髮", "collarbone cut", "鎖骨レングスミディ"]),
    ("hair:half_up_space_buns", ["half-up space buns", "ひつじヘア"]),
    ("hair:danjuan_tou", ["蛋捲頭"]),
    ("hair:high_layers", ["高層次剪", "ハイレイヤー"]),
    ("hair:muma_juan", ["木馬捲"]),
    ("hair:jelly_perm", ["果凍燙", "Jelly Perm"]),
    ("hair:short_wolf", ["狼尾短髮", "ショートウルフ", "short wolf cut"]),
    ("hair:yeosin_meori", ["ヨシンモリ"]),
    ("hair:drop_fade", ["drop fade"]),
    ("hair:birkin_bangs", ["Birkin bangs"]),
    ("hair:bardot_bangs", ["Bardot bangs"]),
    ("hair:italian_bob", ["Italian bob"]),
    ("hair:microlocs", ["microlocs", "sisterlocks"]),
    ("hair:freeform_locs", ["freeform locs"]),
    ("hair:butterfly_locs", ["butterfly locs"]),
    ("hair:micro_braids", ["micro braids"]),
    ("hair:feathered_hair", ["羽毛剪", "feather cut"]),
    ("hair:eight_two_part", ["大旁分", "deep side part"]),
    ("hair:shukumo_kyosei", ["離子燙", "縮毛矯正", "Japanese straightening", "rebonding"]),
    ("hair:digital_perm", ["デジタルパーマ", "digital perm"]),
    ("hair:xizhi_tang", ["錫紙燙"]),
    ("hair:cs_wave_perm", ["韓系波浪燙", "CS型彎"]),
    ("hair:claw_clip_updo", ["鯊魚夾盤髮", "バンスクリップまとめヘア", "claw clip updo"]),
    ("hair:v_cut", ["V-cut", "V-shape haircut", "V-shaped cut"]),
    ("hair:u_cut", ["U字カット", "U-shaped cut", "U-cut", "U-shape haircut"]),
    ("hair:four_strand_braid", ["四股辮", "四つ編み", "four-strand braid", "4 strand braid"]),
    ("hair:ballerina_bun", ["バレエのシニヨン", "ballerina bun", "ballet bun"]),
    ("hair:clean_shaven", ["clean-shaven", "smooth-shaven"]),
    ("wavy_hair", ["S型捲"]),
    ("hair:makigami_set_curls", ["韓系大波浪"]),
])
def test_common_style_of_the_web_pages_is_found_by_each_name(lookup, key, names):
    entry_id = selected_ids().get(key)

    assert {name: [row["id"] for row in lookup("search", name)[1]["results"][:1]] for name in names} == {
        name: [entry_id] for name in names
    }


def test_open_hair_rings_and_folded_twintails_are_two_looks(lookup):
    rings, folded = (lookup("show", selected_ids()[key])[1] for key in ("hair_rings", "folded_twintails"))

    assert [row["id"] for row in lookup("search", "変則ツインテール")[1]["results"]] == [folded["entry"]["id"]]
    assert "変則ツインテール" not in {name["value"] for name in rings["entry"]["synonyms"]["ja"]}
    assert rings["record"]["visual_traits"]["en"]["verified_by"]
    # The pages of the book on folded twintails no longer stand behind the open rings.
    urls = [{page["url"] for page in shown["record"]["visual_traits"]["en"]["references"]} for shown in (rings, folded)]
    assert urls[0] and urls[1] and not urls[0] & urls[1]


@pytest.mark.parametrize(("name", "keys"), [
    ("四股辮", ["hair:four_strand_braid", "quad_tails"]), ("飛仙髻", ["hair_rings", "hair:hollow_ring_updo"]),
])
def test_name_of_two_looks_shows_both(lookup, name, keys):
    assert [row["id"] for row in lookup("search", name)[1]["results"]] == [selected_ids().get(key) for key in keys]


@pytest.mark.parametrize(("key", "tag"), [
    ("hair:french_braid", "french_braided_ponytail"), ("hair:dutch_braid", "dutch_braided_ponytail"),
])
def test_tag_narrower_than_its_word_is_unconfirmed(lookup, key, tag):
    entry = lookup("show", selected_ids()[key])[1]["entry"]

    assert (entry["anime_tag"]["value"], entry["anime_tag"]["confirmed_by"]) == (tag, None)


def test_hair_word_without_a_chinese_name_is_found_in_english(lookup, capsys, tmp_path):
    [word, *_] = lookup("search", "taper fade")[1]["results"]

    assert (word["id"], word["names"]["zh"]) == (selected_ids().get("hair:taper_fade"), None)
    assert main(["show", word["id"]], local_wiki=tmp_path / "absent.jsonl") == 0
    assert "（無資料）" in capsys.readouterr().out
