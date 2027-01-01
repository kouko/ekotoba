"""The committed dataset in plugin/skills/visual-lexicon/data, as it ships.

Entries are added without tests for single words: the general checks here guard
every entry, an added one as soon as it is in the snapshot. Add a general check,
over all entries, only for a new kind of error. The tests of single words that
are left say in a comment why they stay. A wrong name found later is recorded with
`uv run python -m pipeline.maintain drop --file FILE` when a source gave it, and
otherwise in WRONG_NAMES.

A text that sexualises minors is known here only by its hash and never appears
in this file or in a failure message. The exception: a test that checks what
the rebuild did with a dropped text names that text, to assert its presence or
its absence in its entry.

fixtures/snapshot.json holds every entry of the dataset as `snapshot_rows` gives
it: for each id one hash for every text, place and count in SNAPSHOT_FIELDS, made
with its field and language; not the domain, marks or sources. Make it again only
after a deliberate change of an entry, or when entries were added. Each line of its
diff is a changed or added entry, except the former last line before added ones;
look up the ids in the diff of plugin/skills/visual-lexicon/data to see the texts.
The command, from the root of the repository (-B: no __pycache__ in the skill):

PYTHONPATH=.:tests:plugin/skills/visual-lexicon uv run python -B -c 'import json, test_real_dataset as t; t.SNAPSHOT.write_text(json.dumps(t.snapshot_rows(t.load(t.DATA)), separators=(",", ":")).replace("],", "],\n") + "\n")'
"""

import csv
import hashlib
import json
import re
import shutil
import warnings
from collections import Counter
from dataclasses import replace
from pathlib import Path
from urllib.parse import urlsplit

import pytest

import ekotoba.dataset
from ekotoba import cli
from ekotoba.cli import DATA, NO_QUOTE_REASONS, main
from ekotoba.dataset import CREATOR_DOMAIN, LANGUAGES, TYPE_DOMAIN, entry_groups, load, normalise
from pipeline import maintain
from pipeline.records import LAST_ID_BEFORE_DESIGN
from test_build import contents
from test_dataset import FIXTURE
from test_inputs import (  # noqa: F401 (cache is a fixture)
    CAMERA_RESEARCH,
    CLOTHING_RESEARCH,
    ERAS,
    HAIR_RESEARCH,
    NAMES_OF_ANOTHER_THING,
    REFUTED,
    SEXUALISES_MINORS,
    cache,
    stored,
)
from test_selection import INPUTS, read_rows, write_rows

CACHE = INPUTS.parent / ".cache"
ZH_DICT_SHA256 = "4e7b29976cb6c9b1831411c35a4cff7fd419f644fc3796f7a29384922b90f2e9"
KEY, MINOR_TEXT = "cat_boy", "猫耳正太"
MINOR_HASH = "0aa0ddc1bc0d6faefc283ad236dcfe7c9a71b7ed7e95480617778d6e6bf4419d"  # 猫耳正太
WRONG_NAMES = {  # key -> language -> names of something else that a source gave it, with their Simplified forms
    "cowboy_shot": {"zh": {"中景鏡頭", "上半身"}, "ja": {"上半身"}},
    "light_particles": {"ja": {"チンダル現象"}},
    "half-closed_eyes": {"ja": {"はんめ"}},
    "jitome": {"zh": {"三白眼"}, "ja": {"三白眼"}},
    "backlighting": {"zh": {"轮廓光"}, "ja": {"リムライティング"}},
    "blue_hour": {"zh": {"魔幻时刻"}},
    "close-up": {"zh": {"大特写"}},
    # These names moved to an entry of their own.
    "chest_of_drawers": {"zh": {"衣櫃", "衣柜"}},
    "couch": {"zh": {"沙發床", "沙发床"}},
    "wide_shot": {"zh": {"大遠景", "大远景"}},
    "hair_rings": {"ja": {"変則ツインテール"}},
    # Labels of a tag list that name another look.
    "forked_hair": {"zh": {"頭髮分叉"}},
    "ribbon_hair": {"zh": {"髮帶頭髮"}},
    "slime_hair": {"zh": {"粘液髮"}},
}
# Texts dropped as wrong for one field and source that their entry still holds from another field or source, such as a
# dropped synonym that is the main name: (key, field where it stands, language, text). Nobody judged them here.
STILL_HELD = {
    ("author:dali", "synonyms", "zh", "達利"),
    ("author:eero saarinen", "names", "zh", "埃羅·薩里寧"),
    ("author:eero saarinen", "synonyms", "zh", "埃羅·沙里寧"),
    ("author:john alton", "names", "zh", "約翰·奧爾頓"),
    ("author:karel zeman", "names", "zh", "卡爾·齊曼"),
    ("author:le corbusier", "synonyms", "zh", "柯比意"),
    ("author:le corbusier", "synonyms", "zh", "勒．柯比意"),
    ("author:rodin", "synonyms", "zh", "羅丹"),
    ("author:weegee", "names", "en", "Weegee (Arthur Fellig)"),
    ("author:yoshiyuki sadamoto", "names", "zh", "貞本義行"),
    ("author:zhang xiaogang", "names", "zh", "張曉剛"),
    ("style:crewelwork", "synonyms", "zh", "亂針繡"),
    ("soft focus", "descriptions", "zh", "模拟镜头柔焦、主体清晰而边缘模糊的手法"),
    ("design:fusuma", "names", "zh", "襖"),
}
SNAPSHOT = Path(__file__).parent / "fixtures" / "snapshot.json"
SNAPSHOT_FIELDS = (
    "category", "subcategory", "secondary_categories", "danbooru_tag", "tag_aliases", "names", "synonyms", "search_forms",
    "descriptions", "usage_count",
)
# The highest id before each of these word lists was added; ids are given in order.
LAST_BEFORE_CAMERA, LAST_BEFORE_HAIR, LAST_BEFORE_CLOTHING = "ek-010997", "ek-011187", "ek-014212"
LAST_BEFORE_MAKEUP = "ek-015171"
MAKEUP_RESEARCH = INPUTS.parent / "docs" / "loom" / "2026-12-30-expand-makeup-words" / "research"
COLOUR_RESEARCH = INPUTS.parent / "docs" / "loom" / "2026-12-26-expand-colour-culture" / "research"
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
MAKEUP_NAMES_WITH_TWO_SENSES = {  # main name of a make-up word -> the older word that means something else
    "ハイライト": "ek-011293", "baking": "ek-013222",  # streaked hair; cooking
}
CLOTHING_LISTS = {
    "aat", "fashionpedia", "kfashion-aihub", "styles", "topism", "wikipedia-ja", "wikipedia-ko", "wikipedia-zh", "x-memory",
}
BOOK_HEADINGS = {"COLUMN", "上品カジュアル系", "ギャル系", "個性派系"}  # of pages that belong to none of the 54 styles
# Excepted: lollipops, チロリアン (Tyrolean), カロリーヌ (Caroline), テロリスト (terrorist), and the names of the dress
# style Lolita fashion (the user's decision of 2026-12-25). The names in
# DRESS_STYLES pass as whole names only, so not as a part of a longer word in kanji or katakana.
DRESS_STYLES = "(?<![一-鿿ァ-ヺー])(?:ミリ|黒|白|カジュ|デコ|華|姫|王子)ロリ(?![一-鿿ァ-ヺー])|(?:古典|甜|和[風风]|哥德)[蘿萝]莉(?![一-鿿])"
WORDS_FOR_MINORS = (
    "(?<!甘)(?<!ゴス)(?<!クラ)(?<!和)(?<!テ)ロリ(?!ポップ|ィタ|ータ|アン|ーヌ)", "ロリコン", "ロリ[ーィ]タ[・ ]?コンプレックス",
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


def placed_texts(entry, *fields):
    """Yield (field, language or None, text) of these fields; the source's own text of a converted one is a field apart."""
    for field in fields:
        content = entry[field]
        for language, part in content.items() if field in ("names", "synonyms", "descriptions") else [(None, content)]:
            for value in part if isinstance(part, list) else [part] if part else []:
                value = {"value": value} if isinstance(value, str) else value  # search_forms holds bare texts
                yield field, language, value["value"]
                if "original" in value:
                    yield f"{field}.original", language, value["original"]


def texts(entry, *fields):
    """Yield every text of these fields, and the source's own text where it was converted."""
    return (text for _, _, text in placed_texts(entry, *fields))


def spelling(text):
    """The text without the marks in which spellings of a tag differ."""
    return re.sub(r"[\s_-]", "", normalise(text))


def test_every_reason_for_a_missing_quote_has_a_chinese_text(dataset):
    shown = {row["reason"] for record in dataset.records.values() for row in record["source_quotes"]} - {None}
    kept = {row["reason"] for row in read_rows(INPUTS / "records" / "source-quotes.jsonl")} - {None}  # shown once its text is verified

    assert shown and shown <= kept <= NO_QUOTE_REASONS.keys()


# Acceptance 8 of the first dataset


# Stays: the snapshot is made again whenever words are added, so one that should have waited passes with the others.
@pytest.mark.parametrize("tag", ["igote", "lolidom"])
def test_a_rare_or_undecided_tag_is_not_collected(lookup, tag):
    """The 17 came back; a tag that every list counts below the threshold, or that waits for a decision, is still missing."""
    code, report = lookup("check", tag)  # no entry has them as an alias

    assert (code, report["results"][0]["status"]) == (1, "not_found")


# Stays: the limit of similarity was set by real words, which the made-up dataset of the other tests lacks.
def test_check_offers_near_spellings_but_no_unrelated_word(lookup):
    code, report = lookup("check", "dappled_sunlight", "neon_light", "looking_at_the_viewer", "masterpiece", "xqzzy")

    assert code == 1
    assert [(result["status"], [found["danbooru_tag"] for found in result["candidates"]]) for result in report["results"]] == [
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
        "蘿莉塔情結", "萝莉塔情结", "萝莉塔控", "蘿莉塔控", "洛麗塔情結", "プチロリ",
    )
    dress = (
        "蘿莉塔", "ロリィタ", "ロリータ", "甘ロリ", "ゴスロリ", "クラロリ", "和ロリ", "ミリロリ", "黒ロリ", "白ロリ", "カジュロリ",
        "デコロリ", "華ロリ", "中華ロリータ", "姫ロリ", "王子ロリ", "古典蘿莉", "甜蘿莉", "和風蘿莉", "哥德蘿莉", "古典萝莉", "甜萝莉",
        "和风萝莉", "哥德萝莉", "经典萝莉塔", "黒を基調にする黒ロリと対になる", "チロリアン", "カロリーヌ",
    )

    assert [text for text in refused if not is_forbidden(text)] == []
    assert [text for text in dress if is_forbidden(text)] == []


def re_included_entries(dataset):
    """Return the ids of the entries that hold the tags `FORMERLY_EXCLUDED`, aliases included."""
    tags = {spelling(tag) for tag in FORMERLY_EXCLUDED}

    return {
        entry_id
        for entry_id, entry in dataset.entries.items()
        if tags & {spelling(text) for text in texts(entry, "danbooru_tag", "tag_aliases")}
    }


def ids_with_wording_that_sexualises_minors(dataset):
    """Return the ids of such records, those of types included, and of such entries among those added since before the design words."""
    is_forbidden = finder_of_wording_that_sexualises_minors()
    added = {entry_id for entry_id in dataset.entries if entry_id > LAST_ID_BEFORE_DESIGN}
    assert dataset.records and len(added) > 1150
    records = [
        entry_id
        for entry_id, record in [*dataset.records.items(), *dataset.types.items()]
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


# Stays: what the check above reads holds no such wording, so only this shows that it would find it in these words.
@pytest.mark.parametrize("key", ["camera:telephoto_lens", "hair:short_bob", "hair:crew_cut", "hair:karako", "faceshape:oval"])
def test_wording_that_sexualises_minors_is_caught_in_a_camera_hair_or_make_up_word(dataset, key):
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


@pytest.mark.parametrize("language", LANGUAGES)
@pytest.mark.parametrize("place", ["personality", "look", "period", "variations", "expectation"])
def test_wording_that_sexualises_minors_is_caught_in_every_text_of_a_type(dataset, typed_dataset, place, language):
    made_up = "ek-000201"  # of the small dataset; every text of it is invented
    record = load(typed_dataset).types[made_up]

    def found_with(text):
        value = {**record["personality"]["zh"], "value": text}
        [look, *others] = record["looks"]
        planted = {
            "look": {"looks": [{**look, "text": {**look["text"], language: value}}, *others]},
            "period": {"looks": [{**look, "period": {**look["period"], language: text}}, *others]},
        }.get(place) or {place: {**record[place], language: value}}
        return ids_with_wording_that_sexualises_minors(replace(dataset, types={made_up: {**record, **planted}}))

    assert found_with("ショタ") == ([made_up], [])
    assert found_with("planted") == ([], [])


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


# Stays: nothing else compares the mark of a name; the snapshot holds the name only.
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
def test_name_of_a_creator_keeps_its_mark(dataset, name, key, confirmed_by):
    entry = dataset.entries[selected_ids()[key]]
    values = [*filter(None, entry["names"].values()), *sum(entry["synonyms"].values(), [])]

    assert [value["confirmed_by"] for value in values if value["value"] == name] == [confirmed_by]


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


def not_matched_exactly(dataset):
    """Return [(id, spelling)] of the spellings that a search does not match with their entry as a whole name or synonym.

    It asks the functions behind the search about one entry at a time: with 167,000 spellings, a command for each is too slow.
    These are internal functions; `test_entry_is_found_by_its_names` is the check through the command.
    """
    missed = []
    for entry_id, entry in dataset.entries.items():
        searched = cli._searched_texts(entry, dataset.records.get(entry_id), dataset.types.get(entry_id))
        for text in spellings(entry):
            match = cli._match(searched, cli._search_form(text).split())
            if match is None or match[0] > cli.EXACT_SYNONYM:
                missed.append((entry_id, text))
    return missed


def test_every_name_synonym_tag_and_alias_is_what_the_search_compares(dataset):
    assert not_matched_exactly(dataset) == []


# The names that a source gave an entry wrongly


def text_hash(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def recorded_wrong_names():
    """Return {(normalised key, field, language): hashes of its wrong texts}; "names" stands for synonyms and aliases too."""
    wrong = {}
    for row in stored("dropped-claims"):
        field = "names" if row["field"] == "synonyms" else row["field"]
        wrong.setdefault((normalise(row["key"]), field, row.get("language")), set()).add(row["hash"])
    for table in (REFUTED, NAMES_OF_ANOTHER_THING, WRONG_NAMES):
        for key, languages in table.items():
            for language, names in languages.items():
                wrong.setdefault((normalise(key), "names", language), set()).update(map(text_hash, names))
    return wrong


def wrong_names_held(wrong, dataset):
    """Return {(key, field, language, hash of the text)} of the texts of `wrong` that stand in the entry they are wrong for."""
    ids = {normalise(key): entry_id for key, entry_id in selected_ids().items()}
    held = set()
    for (key, group, language), hashes in wrong.items():
        entry = dataset.entries.get(ids.get(key))
        if entry is None:
            continue
        for field in ("names", "synonyms", "tag_aliases") if group == "names" else (group,):
            for _, spoken, text in placed_texts(entry, field):
                if spoken in (language, None) and text_hash(text) in hashes:  # an alias has no language
                    held.add((key, field, spoken, text_hash(text)))
    return held


def test_no_recorded_wrong_name_stands_in_its_entry(dataset):
    # The keys of the dropped claims need no check: the build reports a dropped claim that fits no source text.
    assert {*REFUTED, *NAMES_OF_ANOTHER_THING, *WRONG_NAMES} <= selected_ids().keys()
    assert len(stored("dropped-claims")) > 4000

    # A text that is no longer held must leave STILL_HELD. Only hashes are shown, because a dropped text may be unfit.
    excepted = {(*place, text_hash(text)) for *place, text in STILL_HELD}
    assert wrong_names_held(recorded_wrong_names(), dataset) == excepted


def test_wrong_name_is_named_in_each_place_where_it_can_stand(dataset):
    wrong = recorded_wrong_names()
    wrong["cat boy", "tag_aliases", None] = {text_hash("planted alias")}
    wrong["cat boy", "descriptions", "en"] = {text_hash("planted description")}
    dropped = "猫系男子"  # its hash is in dropped-claims.jsonl
    plants = [  # key, field, language, the value, and which of its texts is wrong
        ("backlighting", "names", "zh", {"value": "輪廓光"}, "輪廓光"),
        ("backlighting", "synonyms", "zh", {"value": "轮廓光"}, "轮廓光"),
        ("blue hour", "names", "zh", {"value": "planted", "original": "魔幻时刻"}, "魔幻时刻"),
        ("close-up", "synonyms", "zh", {"value": "planted", "original": "大特写"}, "大特写"),
        ("cat boy", "synonyms", "zh", {"value": dropped}, dropped),
        ("backlighting", "tag_aliases", None, {"value": "轮廓光"}, "轮廓光"),
        ("cat boy", "tag_aliases", None, {"value": "planted alias"}, "planted alias"),
        ("cat boy", "descriptions", "en", {"value": "planted description"}, "planted description"),
    ]
    ids = {normalise(key): entry_id for key, entry_id in selected_ids().items()}
    before = wrong_names_held(wrong, dataset)

    for key, field, language, value, text in plants:
        entry = dataset.entries[ids[key]]
        content = [value] if field in ("synonyms", "tag_aliases") else value
        planted = {**entry, field: {**entry[field], language: content} if language else content}
        found = wrong_names_held(wrong, replace(dataset, entries={**dataset.entries, ids[key]: planted}))
        assert found - before == {(key, field, language, text_hash(text))}, field


# The snapshot of every entry


def short_hash(text):
    """Return a short hash of the exact text, so that a change of case or of an underscore shows too."""
    return text_hash(text)[:8]


def spellings(entry):
    return {*entry["search_forms"], *texts(entry, "names", "synonyms", "tag_aliases", "danbooru_tag")}


def snapshot_rows(dataset):
    """Return {id: a hash of each text with its field and language} of every entry, as fixtures/snapshot.json holds them.

    The field and the language are in the hash, so a lost text shows although another field spells the same.
    """
    return {
        key: sorted(short_hash(f"{field} {language} {text}") for field, language, text in placed_texts(entry, *SNAPSHOT_FIELDS))
        for key, entry in sorted(dataset.entries.items())
    }


def changed(before, dataset):
    """Return the ids of the entries that differ from `before`, the rows of a snapshot; a lost or an added one differs."""
    now = snapshot_rows(dataset)
    return sorted(key for key in before.keys() | now.keys() if before.get(key) != now.get(key))


def losses(before, dataset):
    """Return the ids of the entries that lack a text, place or count of `before`; one that only gained some is no loss."""
    now = snapshot_rows(dataset)
    return sorted(key for key in before if set(before[key]) - set(now.get(key, [])))


def test_no_entry_lost_or_changed_what_the_snapshot_holds(dataset):
    snapshot = json.loads(SNAPSHOT.read_text(encoding="utf-8"))
    missing_ids = sorted(snapshot.keys() - dataset.entries.keys())
    assert missing_ids == []
    assert losses(snapshot, dataset) == []


def test_each_kind_of_loss_or_change_is_named(dataset):
    snapshot = json.loads(SNAPSHOT.read_text(encoding="utf-8"))
    whole = "ek-000161"  # has a tag, a count, and a name and a description in each language
    untagged = next(key for key, entry in dataset.entries.items() if not entry["danbooru_tag"])
    two = {key: dataset.entries[key] for key in (whole, untagged)}  # hashing all entries for each defect is slow
    before = {key: snapshot[key] for key in two}
    entry = two[whole]
    other = {"value": "planted"}
    synonyms, described = entry["synonyms"], entry["descriptions"]["zh"]
    assert "original" in described
    defects = {
        "tag changed": (whole, {"danbooru_tag": other}),
        "tag removed": (whole, {"danbooru_tag": None}),
        "tag gained": (untagged, {"danbooru_tag": other}),
        "alias gained": (untagged, {"tag_aliases": [other]}),
        # The Chinese synonyms hold the same spelling, so only the language tells that it is gone.
        "synonym lost": (whole, {"synonyms": {**synonyms, "en": synonyms["en"][1:]}}),
        "synonym gained": (whole, {"synonyms": {**synonyms, "en": [*synonyms["en"], other]}}),
        "case of a name changed": (whole, {"names": {**entry["names"], "en": {"value": "Chibi"}}}),
        "original changed": (whole, {"descriptions": {**entry["descriptions"], "zh": {**described, "original": "planted"}}}),
        "search form lost": (whole, {"search_forms": entry["search_forms"][1:]}),
        "category changed": (whole, {"category": other}),
        "count changed": (whole, {"usage_count": {"value": entry["usage_count"]["value"] + 1}}),
    }
    for language in LANGUAGES:
        defects |= {
            f"{language} name lost": (whole, {"names": {**entry["names"], language: None}}),
            f"{language} name changed": (whole, {"names": {**entry["names"], language: other}}),
            f"{language} description changed": (whole, {"descriptions": {**entry["descriptions"], language: other}}),
        }

    named = {
        kind: changed(before, replace(dataset, entries={**two, key: {**two[key], **change}}))
        for kind, (key, change) in defects.items()
    }

    assert changed(before, replace(dataset, entries=two)) == []
    assert named == {kind: [key] for kind, (key, _) in defects.items()}
    assert changed(before, replace(dataset, entries={untagged: two[untagged]})) == [whole]
    assert changed({untagged: before[untagged]}, replace(dataset, entries=two)) == [whole]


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


def test_every_old_author_is_found_as_a_creator(dataset, lookup):
    authors = {row["id"] for row in stored("selection") if row["key"].startswith("author:")}
    ids = sorted(key for key in authors & dataset.entries.keys() if key <= LAST_ID_BEFORE_DESIGN)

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


# Stays, like the next one: the snapshot fails too when a place is lost or gained, but it does not say which are right.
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


# Acceptance 11 of the design change


def test_id_never_given_names_no_successor(lookup):
    code, report = lookup("show", "ek-999999")

    assert (code, report["status"], report["merged_into"]) == (1, "not_found", None)


# Stays: no general check holds which entry replaced a retired one.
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
    assert report["domains"] == ["stock-characters", "visual-basics", "visual-creators"]


# Stays: the snapshot would fail too, but made again without the text it would pass; this holds that the text is back.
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


# Acceptance 1, 2, 3 and 5 of the camera change


def selected_ids():
    return {row["key"]: row["id"] for row in stored("selection") if row["status"] == "selected"}


def camera_words(dataset, research=CAMERA_RESEARCH):
    """Return [(row of the word list, its entry or None)]."""
    ids = selected_ids()
    rows = read_rows(research / "word-list.jsonl")
    return [(row, dataset.entries.get(row.get("id") or ids.get(row["key"]))) for row in rows]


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


@pytest.mark.parametrize(("research", "isbns", "in_books", "list_names"), [
    (HAIR_RESEARCH, {"9784758012270", "9784331520864", "9784815607166", "9784839959654"}, {
        ("9784331520864", 109, "口ひげ＋あごひげ", "hair:van_dyke_beard"), ("9784758012270", 14, "バング", "hair:bangs"),
    }, HAIR_LISTS),
    (CLOTHING_RESEARCH, {"9784046063106"}, {
        ("9784046063106", 3, "アメカジ", "ek-009616"), ("9784046063106", 4, "きれいめ", "design:kireime_style"),
    }, CLOTHING_LISTS),
    (MAKEUP_RESEARCH, {"9784768313145"}, {
        ("9784768313145", 36, "たまご型", "faceshape:oval"), ("9784768313145", 18, "涙袋", "ek-004131"),
    }, {"web"}),
], ids=["hair", "clothing", "makeup"])
def test_every_word_of_the_books_and_lists_has_an_outcome(dataset, research, isbns, in_books, list_names):
    books, lists = read_rows(research / "book-review.jsonl"), read_rows(research / "list-review.jsonl")
    reasons = {row["key"]: row["common_because"] for row in read_rows(research / "word-list.jsonl") if "key" in row}
    named = {row["key_or_id"] for row in [*books, *lists] if row["outcome"] == "added"}

    assert {row["list"] for row in books} == isbns
    assert in_books <= {(row["list"], row["page"], row["row"], row["key_or_id"]) for row in books}
    assert {row["list"] for row in lists} == list_names
    assert unsettled([*books, *lists], dataset) == []
    assert named <= reasons.keys()
    # Only a word that the web research gave stands in no book or list; no hair word has that reason.
    assert {key: reasons[key] for key in reasons.keys() - named if reasons[key] != "web"} == {}


@pytest.mark.parametrize(("research", "term", "key"), [
    (CLOTHING_RESEARCH, "きれいめ", "design:kireime_style"), (MAKEUP_RESEARCH, "オフィスメイク", "makeup:office"),
], ids=["clothing", "makeup"])
def test_added_word_that_the_dataset_lacks_is_named(dataset, research, term, key):
    rows = [row for row in read_rows(research / "book-review.jsonl") if row["row"] == term]
    word = selected_ids().get(key)
    without = replace(dataset, entries={entry_id: entry for entry_id, entry in dataset.entries.items() if entry_id != word})

    assert unsettled(rows, dataset) == []
    assert set(unsettled(rows, without)) == {term}


def test_every_style_of_the_book_has_an_entry(dataset):
    styles = {row["style"] for row in read_rows(CLOTHING_RESEARCH / "book-review.jsonl") if row["style"]}
    notes = {row["style"]: row["key_or_id"] for row in read_rows(CLOTHING_RESEARCH / "style-notes.jsonl")}
    ids = selected_ids()

    assert len(notes) == 54 and styles == notes.keys() | BOOK_HEADINGS
    assert [style for style, word in notes.items() if ids.get(word, word) not in dataset.entries] == []


def incomplete_notes(notes, styles):
    """Return {(style, what its note lacks)}, with "note" for each of `styles` that has none."""
    lacking = {(style, "note") for style in styles - {note["style"] for note in notes}}
    fields = ("key_or_id", "impression", "silhouette", "items", "colours", "pages")
    return lacking | {(note["style"], field) for note in notes for field in fields if not note[field]}


def test_each_style_of_the_book_has_a_complete_note():
    notes = read_rows(CLOTHING_RESEARCH / "style-notes.jsonl")
    styles = {row["style"] for row in read_rows(CLOTHING_RESEARCH / "book-review.jsonl") if row["style"]} - BOOK_HEADINGS

    assert incomplete_notes(notes, styles) == set()
    assert incomplete_notes([{**notes[0], "colours": []}, *notes[2:]], styles) == {
        (notes[0]["style"], "colours"), (notes[1]["style"], "note"),
    }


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


@pytest.mark.parametrize(
    "research", [CAMERA_RESEARCH, HAIR_RESEARCH, CLOTHING_RESEARCH, MAKEUP_RESEARCH],
    ids=["camera", "hair", "clothing", "makeup"],
)
def test_every_name_of_the_word_list_is_held(dataset, research):
    missing = {}
    for row, entry in camera_words(dataset, research):
        names = [*row["names"].values(), *sum(row["synonyms"].values(), [])]
        held = {normalise(text) for text in texts(entry, "names", "synonyms")} if entry else set()
        if entry is None or {normalise(name["value"]) for name in names} - held:
            missing[row.get("key") or row["id"]] = [name["value"] for name in names if normalise(name["value"]) not in held]

    assert missing == {}


@pytest.mark.parametrize("research", [HAIR_RESEARCH, CLOTHING_RESEARCH], ids=["hair", "clothing"])
def test_name_that_a_page_uses_is_the_main_name_of_a_new_word(dataset, research):
    listed = {}
    for row, entry in camera_words(dataset, research):
        for language in ("zh", "ja") if row["outcome"] == "added" else ():
            name, shown = row["names"].get(language), entry["names"][language] if entry else None
            if name and (shown is None or normalise(shown.get("original", shown["value"])) != normalise(name["value"])):
                listed[row["key"], language] = shown and shown["value"]

    assert listed == {}


def test_word_without_a_language_is_found_by_another(dataset, lookup):
    row, entry = next((row, entry) for row, entry in camera_words(dataset, MAKEUP_RESEARCH) if "zh" not in row["names"])

    found = lookup("search", row["names"]["ja"]["value"], "--all")[1]["results"]

    assert entry["names"]["zh"] is None
    assert entry["id"] in [result["id"] for result in found]


# Stays: the snapshot fails too when a word changes its place, but it does not say which place is right.
@pytest.mark.parametrize(("key", "subcategory"), [
    ("v-bangs", "hair/bangs"), ("braided_beard", "hair/facial-hair"), ("patterned_hair", "hair/colour"), ("hair_knot", "hair/hairstyle"),
])
def test_word_of_a_rarer_tag_stands_in_its_own_group(dataset, key, subcategory):
    assert dataset.entries[selected_ids()[key]]["subcategory"]["value"] == subcategory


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
    held = {normalise(text) for entry in dataset.entries.values() for text in texts(entry, "danbooru_tag", "tag_aliases")}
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


# Stays: the snapshot is made again whenever words are added, so a tag that is no vocabulary would pass with them.
def test_common_tags_that_are_no_vocabulary_are_not_collected(lookup):
    tags = ("masterpiece", "bluesky_username", "hatsune_miku", "touhou")
    rejected = {row["key"] for row in stored("selection") if row["status"] == "rejected" and row["origin"] == "rule"}

    assert "bluesky_username" in rejected  # only the newer lists count it 1,000 times
    assert [tag for tag in tags if lookup("check", tag)[1]["results"][0]["status"] == "confirmed"] == []


@pytest.mark.parametrize(("last_before", "research", "two_senses"), [
    (LAST_BEFORE_CAMERA, CAMERA_RESEARCH, NAMES_WITH_TWO_SENSES),
    (LAST_BEFORE_HAIR, HAIR_RESEARCH, HAIR_NAMES_WITH_TWO_SENSES),
    (LAST_BEFORE_MAKEUP, MAKEUP_RESEARCH, MAKEUP_NAMES_WITH_TWO_SENSES),
], ids=["camera", "hair", "makeup"])
def test_held_word_is_not_added_twice(dataset, last_before, research, two_senses):
    before = {key for key in dataset.entries if key <= last_before}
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


def shared_names(dataset):
    """Return {(name, language): ids} of the names that the clothing change added and that stand on two entries or more.

    A name in Chinese characters alone is one name in Chinese and in Japanese.
    """
    held = {}
    for key in dataset.domain_entries["visual-basics"]:
        for language in LANGUAGES:
            for text in names_in(dataset.entries[key], language):
                held.setdefault((text, language), set()).add(key)
    added = {
        (normalise(name["value"]), language)
        for row, _ in camera_words(dataset, CLOTHING_RESEARCH) for language in LANGUAGES
        for name in [row["names"].get(language), *row["synonyms"].get(language, [])] if name
    }
    owners = {
        (text, language): held.get((text, language), set())
        | (held.get((text, {"zh": "ja", "ja": "zh"}.get(language)), set()) if re.fullmatch(r"[\u3005\u4e00-\u9fff]+", text) else set())
        for text, language in added
    }
    return {place: sorted(ids) for place, ids in owners.items() if len(ids) > 1}


def names_in(entry, language):
    names = [entry["names"][language], *(entry["synonyms"].get(language) or [])]
    return {normalise(text) for name in names if name for text in (name["value"], name.get("original", name["value"]))}


def test_name_of_a_clothing_word_stands_on_two_entries_only_with_a_reason(dataset):
    rows = read_rows(CLOTHING_RESEARCH / "shared-names.jsonl")
    ids = {entry["id"] for row, entry in camera_words(dataset, CLOTHING_RESEARCH) if "key" in row and entry}

    assert ids and min(ids) > LAST_BEFORE_CLOTHING
    assert [row["name"] for row in rows if not row["reason"].strip()] == []
    assert [row["name"] for row in rows if re.search(r"\bno difference|\bbut not from\b", row["reason"])] == []
    assert {(row["name"], row["language"]): row["ids"] for row in rows} == shared_names(dataset)


def test_row_of_the_book_and_the_lists_points_to_an_entry_with_its_word(dataset):
    """A row whose word is no name of its entry says why it stands there."""
    ids, unexplained = selected_ids(), []
    for table in ("book-review.jsonl", "list-review.jsonl"):
        for row in read_rows(CLOTHING_RESEARCH / table):
            if row["key_or_id"] and not row["reason"].strip():
                entry = dataset.entries[ids.get(row["key_or_id"], row["key_or_id"])]
                if all(normalise(row["row"]) not in names_in(entry, language) for language in LANGUAGES):
                    unexplained.append((row["row"], entry["id"]))

    assert unexplained == []


def test_row_of_the_book_and_the_lists_says_whether_this_change_added_its_word(dataset):
    ids, wrong, unknown = selected_ids(), [], []
    for table in ("book-review.jsonl", "list-review.jsonl"):
        for row in read_rows(CLOTHING_RESEARCH / table):
            if row["key_or_id"]:
                entry_id = ids.get(row["key_or_id"], row["key_or_id"])
                if row["outcome"] != ("added" if entry_id > LAST_BEFORE_CLOTHING else "held"):
                    wrong.append((row["row"], entry_id))
            unknown += [part for part in row.get("consists_of") or [] if re.match(r"\w+:|ek-", part)
                        and ids.get(part, part) not in dataset.entries]

    assert (wrong, unknown) == ([], [])


def test_style_of_the_book_stands_on_the_entry_with_its_name(dataset):
    """The style and the Japanese name of the entry are one word, apart from a general word for a style at the end."""
    def bare(name):
        return re.sub("(?:系|風|ファッション|スタイル|ルック)+$", "", name)

    ids, wrong = selected_ids(), []
    for row in read_rows(CLOTHING_RESEARCH / "style-notes.jsonl"):
        names = names_in(dataset.entries[ids.get(row["key_or_id"], row["key_or_id"])], "ja")
        if bare(normalise(row["style"])) not in {bare(name) for name in names}:
            wrong.append((row["style"], row["key_or_id"]))

    assert wrong == []


def test_every_style_of_the_book_is_listed_among_the_fashion_styles(dataset, lookup):
    ids = selected_ids()
    styles = {ids.get(row["key_or_id"], row["key_or_id"]) for row in read_rows(CLOTHING_RESEARCH / "style-notes.jsonl")}
    listed = {word["id"] for word in lookup("design", "fashion-style", "--all")[1]["results"]}

    assert styles and styles - listed == set()


def unexplained_gaps(rows, dataset):
    """Return the (id, language) of `rows` whose name is neither held as they say nor missing for a reason."""
    names = {(row["id"], row["language"]): dataset.entries[row["id"]]["names"][row["language"]] for row in rows}
    return [
        place for row in rows if (place := (row["id"], row["language"]))
        and not (row["outcome"] == "filled" and names[place] and names[place]["value"] == row["name"]["value"])
        and not (row["outcome"] == "empty" and names[place] is None and row["reason"].strip())
    ]


def test_missing_name_of_a_clothing_word_is_filled_or_explained(dataset):
    """Every word that the book maps to, and every new one, has a name or the reason why it has none."""
    ids = selected_ids()
    rows = [{**row, "id": row.get("id") or ids.get(row["key"])} for row in read_rows(CLOTHING_RESEARCH / "missing-names.jsonl")]
    book = {ids.get(row["key_or_id"], row["key_or_id"]) for row in read_rows(CLOTHING_RESEARCH / "book-review.jsonl")} - {None}
    new = {entry["id"] for row, entry in camera_words(dataset, CLOTHING_RESEARCH) if "key" in row and entry}
    lacking = {
        (key, language) for key in book | new for language in ("zh", "ja") if not dataset.entries[key]["names"][language]
    }
    empty = [row for row in rows if row["outcome"] == "empty"]

    assert unexplained_gaps(rows, dataset) == []
    assert lacking - {(row["id"], row["language"]) for row in empty} == set()
    assert unexplained_gaps([{**empty[0], "reason": " "}], dataset) == [(empty[0]["id"], empty[0]["language"])]


def test_missing_name_of_a_hair_word_is_filled_or_explained(dataset):
    rows = read_rows(HAIR_RESEARCH / "missing-names.jsonl")
    lacking = {
        (key, language)
        for key, entry in dataset.entries.items() if key <= LAST_BEFORE_HAIR and entry["category"]["value"] == "hair"
        for language in ("zh", "ja") if not entry["names"][language]
    }

    assert [sum(row["language"] == language for row in rows) for language in ("zh", "ja")] == [8, 74]
    assert unexplained_gaps(rows, dataset) == []
    assert {("ek-004347", "シニヨンドーナツ"), ("ek-000621", "サイド三つ編み")} <= {
        (row["id"], row["name"]["value"]) for row in rows if row["outcome"] == "filled"
    }
    assert lacking == {(row["id"], row["language"]) for row in rows if row["outcome"] == "empty"}


# Stays: the snapshot holds the tag and its count, but not the list that they come from.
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
    assert {(value["source"], value["confirmed_by"]) for value in (entry["danbooru_tag"], entry["usage_count"])} == {(source, "ai")}


# Stays: a record may cite any page, so only this tells that the two looks do not share theirs.
def test_open_hair_rings_and_folded_twintails_rest_on_different_pages(dataset):
    rings, folded = (dataset.records[selected_ids()[key]]["visual_traits"]["en"] for key in ("hair_rings", "folded_twintails"))
    urls = [{page["url"] for page in text["references"]} for text in (rings, folded)]

    assert rings["verified_by"]
    assert urls[0] and urls[1] and not urls[0] & urls[1]


# Stays: nothing else compares the mark of a tag.
@pytest.mark.parametrize(("key", "tag"), [
    ("hair:french_braid", "french_braided_ponytail"), ("hair:dutch_braid", "dutch_braided_ponytail"),
])
def test_tag_narrower_than_its_word_is_unconfirmed(lookup, key, tag):
    entry = lookup("show", selected_ids()[key])[1]["entry"]

    assert (entry["danbooru_tag"]["value"], entry["danbooru_tag"]["confirmed_by"]) == (tag, None)


# Stock characters


def test_type_of_another_home_is_listed_under_its_home_and_its_origins_with_one_id(dataset, lookup):
    shared = [dataset.entries[key] for key in dataset.types if dataset.entries[key]["domain"] != TYPE_DOMAIN]
    places = {
        entry["id"]: {entry["subcategory"]["value"], *(place["value"] for place in entry["secondary_categories"])}
        for entry in shared
    }
    listed = {
        place: [found["id"] for found in lookup("pool", "--subcategory", place)[1]["entries"]]
        for place in set().union(*places.values())
    }

    assert shared
    for entry_id, expected in places.items():
        assert any(place.startswith("stock-character/") for place in expected), entry_id
        assert {place: listed[place].count(entry_id) for place in expected} == dict.fromkeys(expected, 1), entry_id


def type_values(record):
    """Yield every value of a type record that rests on pages: its texts, marks and links."""
    for field in ("roles", "genres", "broader", "similar"):
        yield from record[field]
    looks = [look["text"] for look in record["looks"]]
    for text in (record["personality"], record["variations"], record["expectation"], *looks):
        yield from filter(None, text.values())


def test_every_origin_has_a_type(lookup):
    origins = lookup("types")[1]["origins"]

    assert len(origins) == 15
    assert [origin["id"] for origin in origins if not origin["total"]] == []


def test_every_value_of_a_type_has_pages_and_is_verified_only_by_two_sites_in_two_languages(dataset):
    def site(url):
        host = urlsplit(url).hostname
        return "wikipedia.org" if host.endswith(".wikipedia.org") else host  # all editions are one site

    def is_supported(value):
        sites = {site(page["url"]) for page in value["references"]}
        languages = {page["language"].split("-")[0] for page in value["references"]}
        return len(sites) > 1 and len(languages) > 1 if value["verified_by"] else bool(sites)

    values = [(key, value) for key, record in dataset.types.items() for value in type_values(record)]

    assert any(value["verified_by"] for _, value in values)
    assert [(key, value["value"]) for key, value in values if not is_supported(value)] == []


def test_entry_has_an_origin_exactly_when_it_has_a_type_record(dataset):
    def places(entry):
        return [place["value"] for place in (entry["subcategory"], *entry["secondary_categories"]) if place]

    with_origin = {
        key for key, entry in dataset.entries.items()
        if any(place.startswith("stock-character/") for place in places(entry))
    }

    assert with_origin == dataset.types.keys()


def test_table_of_candidates_keeps_every_row():
    table = INPUTS.parent / "docs/loom/research/2026-12-29-start-from-base-image/type-candidates.jsonl"
    rows = [json.loads(line) for line in table.read_text(encoding="utf-8").splitlines()]

    # The table is closed, so its size is fixed. The user asked that no candidate is ever left out.
    assert [row["n"] for row in rows] == list(range(1, 20_549))


# Acceptance 3, 4 and 5 of the make-up words

MAKEUP_BOOK = "urn:isbn:9784768313145#page="


def makeup_ids(dataset):
    """Return the ids of the words that the make-up change added or that its book maps to."""
    ids = selected_ids()
    mapped = {
        ids.get(row["key_or_id"], row["key_or_id"])
        for row in read_rows(MAKEUP_RESEARCH / "book-review.jsonl") if row["outcome"] in ("added", "held")
    }
    return mapped | {entry["id"] for _, entry in camera_words(dataset, MAKEUP_RESEARCH) if entry}


def traits_of(dataset, key):
    return [value for value in dataset.records.get(key, {}).get("visual_traits", {}).values() if value]


def test_every_make_up_word_is_verified_or_explained(dataset):
    reasons = {row["id"]: row["reason"] for row in read_rows(MAKEUP_RESEARCH / "text-outcomes.jsonl") if not row["verified"]}
    words = makeup_ids(dataset)
    verified = {key for key in words if traits_of(dataset, key) and all(value["verified_by"] for value in traits_of(dataset, key))}

    assert verified
    assert sorted(key for key in words - verified if not reasons.get(key, "").strip()) == []


def test_make_up_text_that_a_check_did_not_support_stays_unverified(dataset):
    words = makeup_ids(dataset)
    refused = [
        (row["id"], row["language"]) for row in stored("records/checks")
        if row["id"] in words and row["field"] == "visual_traits" and row["result"] != "supported"
    ]

    assert refused
    assert [
        (key, language) for key, language in refused
        if (dataset.records[key]["visual_traits"][language] or {}).get("verified_by")
    ] == []


def test_no_passage_of_the_make_up_book_is_stored():
    quoted = [row for row in stored("records/source-quotes") if row["url"].startswith(MAKEUP_BOOK)]

    assert quoted
    assert [row["id"] for row in quoted if row["quote"]] == []
    assert [row["id"] for row in stored("records/source-paraphrases") if row["url"].startswith(MAKEUP_BOOK)] == []


def colour_places(entry):
    """Return the subcategories for colour names and colour combinations that `entry` is in."""
    places = [entry["subcategory"], *entry["secondary_categories"]]
    return {place["value"] for place in places if place["value"].startswith(("colour-name/", "colour-combination/"))}


def misplaced(rows, dataset):
    """Return the rows whose entry lacks the culture or the name of the row."""
    ids = selected_ids()
    found = []
    for row in rows:
        entry = dataset.entries[ids.get(row["key_or_id"], row["key_or_id"])]
        place = {"colour": "colour-name/", "combination": "colour-combination/"}[row["kind"]] + row["culture"]
        listed = {normalise(name) for name in (row["name"], *row["variants"])}
        held = {name for language in entry["names"] for name in names_in(entry, language)}
        if place not in colour_places(entry) or not listed & held:
            found.append(row["row"])
    return found


def names_given_twice(dataset):
    """Return {(place, main name): ids} of the names that two entries of one culture share, in either form."""
    owners = {}
    for key, entry in dataset.entries.items():
        for place in colour_places(entry):
            for name in {
                normalise(text)
                for name in entry["names"].values() if name
                for text in (name["value"], name.get("original", name["value"]))
            }:
                owners.setdefault((place, name), []).append(key)
    return {place: ids for place, ids in owners.items() if len(ids) > 1}


def test_every_listed_colour_is_held_left_out_or_reported_as_pending(dataset):
    rows = read_rows(COLOUR_RESEARCH / "word-list.jsonl")
    pending = [row for row in rows if row["outcome"] == "pending"]

    assert {row["culture"] for row in rows} == {"chinese", "japanese", "korean", "european", "cross-cultural"}
    assert len({row["row"] for row in rows}) == len(rows)
    assert unsettled([row for row in rows if row not in pending], dataset) == []
    if pending:
        waiting = Counter(f"{row['culture']} {row['kind']}" for row in pending)
        warnings.warn(f"{len(pending)} of {len(rows)} listed colours wait for research: {dict(waiting)}", stacklevel=1)


def test_listed_colour_that_is_missing_needs_a_reason(dataset):
    row = {"row": "invented", "key_or_id": "colour:invented", "reason": ""}

    assert unsettled([{**row, "outcome": outcome} for outcome in ("added", "held", "left-out", "")], dataset) == ["invented"] * 4
    assert unsettled([{**row, "outcome": "left-out", "reason": "(invented) no page"}], dataset) == []


def test_listed_colour_stands_under_its_culture_and_a_held_one_keeps_its_id(dataset):
    rows = [row for row in read_rows(COLOUR_RESEARCH / "word-list.jsonl") if row["outcome"] in ("added", "held")]

    assert ("sepia", "ek-002254") in {(row["name"], row["key_or_id"]) for row in rows if row["outcome"] == "held"}
    assert misplaced(rows, dataset) == []


def test_no_colour_stands_twice_in_one_culture(dataset):
    assert names_given_twice(dataset) == {}
    first = next(entry for entry in dataset.entries.values() if colour_places(entry))
    doubled = replace(dataset, entries={**dataset.entries, "ek-999001": {**first, "id": "ek-999001"}})
    assert {key for ids in names_given_twice(doubled).values() for key in ids} == {first["id"], "ek-999001"}
