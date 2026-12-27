"""Listing candidates and recording verdicts, with the real rules, categories and priorities.

The snapshots are invented. EXCLUDED_KEY is excluded by a stored verdict, because
no rule excludes a tag any more.
"""

import csv
import hashlib
import json
import shutil
import sqlite3
from pathlib import Path

import pytest

from ekotoba.dataset import load, normalise
from pipeline import selection
from pipeline.build import build
from pipeline.selection import SelectionError, list_candidates, record
from pipeline.sources import read_claims
from test_sources import rows_in as read_rows, write as write_rows

INPUTS = Path(__file__).parents[1] / "inputs"
REGISTER = json.loads((INPUTS / "sources.json").read_text(encoding="utf-8"))
EXCLUDED_KEY = "kodomo_doushi"

TAGS = [  # tag, Danbooru category, count, aliases, Chinese name, Chinese synonyms, Chinese description
    ("grape", 0, 5000, "grapes", "葡萄", "", "一串葡萄。"),
    ("sailor_senshi_uniform", 0, 4000, "", "水手戰士制服", "", "作品中的制服。"),
    ("jitome", 0, 3000, "scornful_eyes", "鄙視眼", "三白眼", "不屑的眼神。"),
    (EXCLUDED_KEY, 0, 2000, "plain_alias,other_alias", "普通名稱", "", ""),
    ("masterpiece", 0, 1500, "", "傑作", "", ""),
    ("twitter_username", 0, 1200, "", "帳號", "", ""),
    ("impasto", 0, 541, "thick_paint", "厚塗", "", "厚厚的顏料。"),
    ("rare_thing", 0, 999, "", "稀有物", "", ""),
    ("watercolor_(medium)", 5, 700, "watercolor", "水彩", "", ""),
    ("highres", 5, 9000, "", "高解析度", "", ""),
    ("invented_person", 4, 8000, "", "某人", "", ""),
]
LISTED = [
    "grape", "sailor_senshi_uniform", "jitome", EXCLUDED_KEY, "masterpiece", "twitter_username", "watercolor_(medium)",
]
JUDGED = ["grape", "sailor_senshi_uniform", "jitome", "watercolor_(medium)"]


def write_sources(root, tags):
    """Write the snapshots of `tags` and the register that pins them."""
    cache = root / "cache"
    cache.mkdir(exist_ok=True)
    with open(cache / "tags.csv", "w", encoding="utf-8", newline="") as file:
        csv.writer(file).writerows(row[:4] for row in tags)
    with open(cache / "zh.csv", "w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(["标签", "分类", "中文名", "中文同义词", "说明"])
        kinds = {0: "通用", 5: "元标签", 4: "角色"}
        writer.writerows((tag, kinds[kind], *texts) for tag, kind, _, _, *texts in tags)
    (cache / "wiki.db").unlink(missing_ok=True)
    database = sqlite3.connect(cache / "wiki.db")
    with database:
        database.execute("CREATE TABLE tags (name TEXT, body_raw TEXT)")
        database.execute("INSERT INTO tags VALUES ('jitome', 'A [[look]] of scorn, not [[lolidom]].')")
    database.close()
    files = {"tagcomplete": "tags.csv", "wangjue520": "zh.csv", "danbooru-wiki": "wiki.db"}
    snapshots = {
        source: [{"path": path, "url": path, "sha256": hashlib.sha256((cache / path).read_bytes()).hexdigest()}]
        for source, path in files.items()
    }
    (root / "inputs" / "sources.json").write_text(json.dumps({**REGISTER, "snapshots": snapshots}), encoding="utf-8")


@pytest.fixture
def root(tmp_path):
    inputs = tmp_path / "inputs"
    inputs.mkdir()
    for name in ("exclusion-rules.json", "categories.json"):
        shutil.copy(INPUTS / name, inputs)
    for name in ("mappings", "wikidata", "wikipedia", "corrections", "confirmations", "references"):
        write_rows(inputs / f"{name}.jsonl")
    # No rule excludes a tag any more, so the exclusion these tests need is a stored one.
    write_rows(inputs / "exclusions.jsonl", {"tag": EXCLUDED_KEY, "reason": "把未成年人性化的標籤", "origin": "ai"})
    write_sources(tmp_path, TAGS)
    return tmp_path


def listed(root):
    return {candidate["key"]: candidate for candidate in list_candidates(root / "inputs", root / "cache")}


def save(root, *verdicts, **options):
    return record(root / "inputs", root / "cache", verdicts, **options)


def select(key, subcategory="objects/food-tableware", **further):
    place = {"category": subcategory.split("/")[0], "subcategory": subcategory, "derived_from": ["wangjue520"]}
    return {"key": key, "verdict": "select", **place, **further}


def ids(root):
    return {row["key"]: (row["id"], row["status"]) for row in read_rows(root / "inputs" / "selection.jsonl") if row["id"]}


def test_candidate_holds_what_a_judge_needs(root):
    candidates = listed(root)

    assert list(candidates) == LISTED
    assert candidates["jitome"] == {
        "key": "jitome",
        "tag": "jitome",
        "count": 3000,
        "aliases": ["scornful_eyes"],
        "names": {
            "zh": [{"value": "鄙視眼", "source": "wangjue520"}],
            "ja": [],
            "en": [{"value": "jitome", "source": "tagcomplete"}],
        },
        "synonyms": {"zh": [{"value": "三白眼", "source": "wangjue520"}], "ja": [], "en": []},
        "descriptions": {
            "zh": [{"value": "不屑的眼神。", "source": "wangjue520"}],
            "ja": [],
            "en": [{"value": "A look of scorn, not lolidom.", "source": "danbooru-wiki"}],
        },
        "rule": None,
        "kept_out": [],
    }


def test_removed_source_is_neither_listed_nor_accepted(root):
    inputs = root / "inputs"
    article = {"title": "Grape", "article_url": "https://example.org/grape", "revision": 1, "text": "A fruit."}
    write_rows(inputs / "wikipedia.jsonl", {"language": "en", **article})
    write_rows(inputs / "mappings.jsonl", {"key": "grape", "wikipedia": {"en": "Grape"}})
    assert all(listed(root)[key]["descriptions"]["en"] for key in ("grape", "jitome"))
    register = json.loads((inputs / "sources.json").read_text(encoding="utf-8"))
    write_rows(inputs / "sources.json", {**register, "removed": ["danbooru-wiki", "wikipedia"]})
    assert [listed(root)[key]["descriptions"]["en"] for key in ("grape", "jitome")] == [[], []]
    with pytest.raises(SelectionError, match="wikipedia"):
        save(root, select("grape", derived_from=["wikipedia"]), partial=True)
    write_rows(inputs / "sources.json", {**register, "removed": ["tagcomplete"]})
    with pytest.raises(SelectionError, match="tagcomplete"):
        save(root, select("grape"), partial=True)


def test_excluded_tag_takes_its_aliases_along(root):
    assert listed(root)[EXCLUDED_KEY]["rule"] is None  # a stored verdict, not a rule

    save(root, *map(select, JUDGED))

    excluded = read_rows(root / "inputs" / "exclusions.jsonl")
    assert sorted(row["tag"] for row in excluded) == sorted(["other_alias", "plain_alias", EXCLUDED_KEY])
    assert all(row["reason"] for row in excluded)

    # A select verdict releases the tag together with its aliases.
    save(root, select(EXCLUDED_KEY, "subject/relationship"))

    assert read_rows(root / "inputs" / "exclusions.jsonl") == []
    assert ids(root) == {key: (f"ek-00000{number}", "selected") for number, key in enumerate(JUDGED, 1)} | {
        EXCLUDED_KEY: ("ek-000005", "selected"),
    }


def test_work_specific_clothing_kept(root):
    assert listed(root)["sailor_senshi_uniform"]["rule"] is None

    save(root, select("sailor_senshi_uniform", "clothing/uniforms"), partial=True)

    assert ids(root) == {"sailor_senshi_uniform": ("ek-000001", "selected")}


def test_low_count_style_term_selected(root):
    write_rows(
        root / "inputs" / "style-terms.jsonl",
        {"key": "impasto", "anime_tag": "impasto"},
        {"key": "wet-on-wet", "names": {"en": "wet-on-wet", "zh": "濕畫法"}},
    )

    candidates = listed(root)
    assert list(candidates) == LISTED[:-1] + ["watercolor_(medium)", "impasto", "wet-on-wet"]
    assert candidates["impasto"]["count"] == 541
    assert (candidates["wet-on-wet"]["tag"], candidates["wet-on-wet"]["count"]) == (None, None)
    assert candidates["wet-on-wet"]["names"]["zh"] == [{"value": "濕畫法", "source": "ekotoba"}]

    terms = [select("impasto", "style/brushwork"), select("wet-on-wet", "style/brushwork", derived_from=["ekotoba"])]
    save(root, *terms, partial=True)

    assert ids(root) == {"impasto": ("ek-000001", "selected"), "wet-on-wet": ("ek-000002", "selected")}


def test_style_term_with_a_mapped_tag_keeps_its_own_key(root):
    write_rows(root / "inputs" / "style-terms.jsonl", {"key": "hair:rare", "names": {"en": "rare hair"}})
    write_rows(root / "inputs" / "mappings.jsonl", {"key": "hair:rare", "anime_tag": "rare_thing"})

    candidates = listed(root)

    assert sorted(candidates) == sorted([*LISTED, "hair:rare"])
    assert (candidates["hair:rare"]["tag"], candidates["hair:rare"]["count"]) == ("rare_thing", 999)
    save(root, select("hair:rare", derived_from=["ekotoba"]), partial=True)
    assert ids(root) == {"hair:rare": ("ek-000001", "selected")}


@pytest.mark.parametrize(
    "term", [{"key": "impasto"}, {"key": "typo", "anime_tag": "typo"}, {"key": "x", "anime_tag": "impasto"}]
)
def test_style_term_must_say_whether_it_is_a_tag(root, term):
    write_rows(root / "inputs" / "style-terms.jsonl", term)
    with pytest.raises(SelectionError, match=term["key"]):
        listed(root)


@pytest.mark.parametrize("key", ["masterpiece", "twitter_username"])
def test_quality_word_rejected(root, key):
    assert listed(root)[key]["rule"]["result"] == "reject"
    with pytest.raises(SelectionError, match=key):
        save(root, select(key), partial=True)

    save(root, *map(select, JUDGED))

    [row] = [row for row in read_rows(root / "inputs" / "selection.jsonl") if row["key"] == key]
    assert (row["id"], row["status"]) == (None, "rejected")


def test_reviewed_tag_goes_to_the_judge_without_its_excluded_alias(root):
    path = root / "inputs" / "exclusion-rules.json"
    rules = json.loads(path.read_text(encoding="utf-8"))
    rules["rules"].insert(0, {"result": "exclude", "reason": "invented", "in": ["aliases"], "terms": ["scornful"]})
    path.write_text(json.dumps(rules), encoding="utf-8")
    assert listed(root)["jitome"]["rule"] == {"result": "exclude", "reason": "invented"}

    rules["reviewed"].append({"key": "jitome", "reason": "a harmless look"})
    path.write_text(json.dumps(rules), encoding="utf-8")
    assert listed(root)["jitome"]["rule"] == {"result": "check", "reason": "a harmless look"}
    assert listed(root)["jitome"]["kept_out"] == ["scornful_eyes"]

    save(root, *map(select, JUDGED))

    assert "scornful_eyes" in [row["tag"] for row in read_rows(root / "inputs" / "exclusions.jsonl")]


REST = [select(key) for key in JUDGED[1:]]


@pytest.mark.parametrize(
    ("verdicts", "named"),
    [
        (REST, "grape"),
        ([select("grape"), select("Grape"), *REST], "grape"),
        ([select("grape"), select("rare_thing"), *REST], "rare_thing"),
        ([select("grape", "objects/unknown"), *REST], "grape"),
        ([select("grape", category="scene"), *REST], "grape"),
        ([select("grape", secondary_categories=["scene/unknown"]), *REST], "grape"),
        ([select("grape", secondary_categories=["scene/city", "scene/time", "scene/nature"]), *REST], "grape"),
        ([select("grape", derived_from=["boorutan"]), *REST], "grape"),
        ([{"key": "grape", "verdict": "reject"}, *REST], "grape"),
        ([{"key": "grape", "verdict": "maybe", "reason": "?"}, *REST], "grape"),
    ],
    ids=["missing", "duplicate", "unknown-key", "unknown-subcategory", "wrong-main-category", "unknown-secondary",
         "too-many-secondary", "source-without-facts", "no-reason", "unknown-verdict"],
)
def test_wrong_verdicts_change_nothing(root, verdicts, named):
    with pytest.raises(SelectionError, match=f"(?i){named}"):
        save(root, *verdicts)
    assert not (root / "inputs" / "selection.jsonl").exists()


def test_partial_set_reports_counts_and_keeps_the_rest(root):
    save(root, select("jitome", "face/look"), partial=True)
    report = save(
        root,
        select("grape", secondary_categories=["nature/trees-leaves"]),
        {"key": "watercolor_(medium)", "verdict": "review", "reason": "fits two subcategories"},
        partial=True,
    )

    assert report == {
        "candidates": 7,
        "undecided": ["sailor_senshi_uniform"],
        "rules": {"reject": 2},
        "verdicts": {"exclude": 1, "review": 1, "select": 2},
        "categories": {"face": 1, "objects": 1},
        "subcategories": {"face/look": 1, "objects/food-tableware": 1},
        "new_ids": 1,
        "retired_ids": 0,
        "core": 0,
    }
    assert ids(root) == {"jitome": ("ek-000001", "selected"), "grape": ("ek-000002", "selected")}
    assert save(root, select("sailor_senshi_uniform"))["undecided"] == []


def test_ids_stay_with_their_keys(root):
    save(root, *map(select, reversed(JUDGED)))
    first = ids(root)
    assert first == {key: (f"ek-00000{number}", "selected") for number, key in enumerate(JUDGED, 1)}
    stored = {path.name: path.read_bytes() for path in (root / "inputs").iterdir()}
    save(root, *map(select, JUDGED))
    assert {path.name: path.read_bytes() for path in (root / "inputs").iterdir()} == stored

    # "grape" is deselected, "jitome" is no longer a candidate, and "new_thing" is the most used.
    tags = [row for row in TAGS if row[0] != "jitome"]
    write_sources(root, [("new_thing", 0, 9000, "", "新物", "", ""), *tags])
    save(root, select("new_thing"), {"key": "grape", "verdict": "review", "reason": "unclear"})
    assert ids(root) == {
        **first,
        "grape": ("ek-000001", "retired"),
        "jitome": ("ek-000003", "retired"),
        "new_thing": ("ek-000005", "selected"),
    }
    assert {"grape", "jitome"}.isdisjoint(row["key"] for row in read_rows(root / "inputs" / "decisions.jsonl"))

    write_sources(root, TAGS)
    save(root, select("grape"), select("jitome"))
    assert ids(root) == {**first, "new_thing": ("ek-000005", "retired")}


def test_held_tag_and_its_aliases_wait_until_decided(root):
    save(root, *map(select, JUDGED))
    save(root, {"key": "jitome", "verdict": "hold"})

    assert [row["tag"] for row in read_rows(root / "inputs" / "held.jsonl")] == ["jitome", "scornful_eyes"]
    assert ids(root)["jitome"] == ("ek-000003", "retired")

    save(root, {"key": "jitome", "verdict": "exclude", "reason": "invented"})
    assert read_rows(root / "inputs" / "held.jsonl") == []
    assert {"jitome", "scornful_eyes"} <= {row["tag"] for row in read_rows(root / "inputs" / "exclusions.jsonl")}

    save(root, select("jitome"))
    assert {"jitome", "scornful_eyes"}.isdisjoint(row["tag"] for row in read_rows(root / "inputs" / "exclusions.jsonl"))
    assert ids(root)["jitome"] == ("ek-000003", "selected")


def test_hold_doc_says_the_tag_awaits_exclusion_review():
    hold = next(line for line in selection.__doc__.splitlines() if line.strip().startswith('"hold"'))
    assert "the tag awaits exclusion review" in hold


def test_rule_result_docs_stop_stating_the_retired_minor_question():
    doc = selection.__doc__
    assert '"exclude": kept out of the dataset' in doc
    assert "sexualises minors" not in doc


def test_merged_id_keeps_its_successor_until_its_word_returns(root):
    def successors():
        rows = read_rows(root / "inputs" / "selection.jsonl")
        return {row["id"]: row["merged_into"] for row in rows if "merged_into" in row}

    path = root / "inputs" / "selection.jsonl"
    save(root, *map(select, JUDGED))
    save(root, {"key": "jitome", "verdict": "reject", "reason": "the same as grape"})
    write_rows(path, *({**row, "merged_into": "ek-000001"} if row["id"] == "ek-000003" else row for row in read_rows(path)))

    save(root)
    assert successors() == {"ek-000003": "ek-000001"}
    save(root, {"key": "jitome", "verdict": "review", "reason": "undecided"})
    assert successors() == {"ek-000003": "ek-000001"}
    save(root, select("jitome"))
    assert successors() == {}


def test_core_is_fixed_once(root):
    def core():
        return {row["key"] for row in read_rows(root / "inputs" / "selection.jsonl") if row["core"]}

    tags = [(f"thing_{number}", 0, 9000 - number, "", "物", "", "") for number in range(301)]
    write_sources(root, tags)
    save(root, *(select(tag) for tag, *_ in tags))
    first = {f"thing_{number}" for number in range(300)}
    assert core() == first

    write_sources(root, [("newcomer", 0, 9999, "", "新", "", ""), *tags])
    save(root, select("newcomer"))
    assert core() == first
    assert save(root, choose_core=True)["core"] == 300
    assert core() == first - {"thing_299"} | {"newcomer"}


def test_recorded_output_builds_and_loads(root):
    save(
        root,
        select("grape", secondary_categories=["nature/trees-leaves"]),
        {"key": "sailor_senshi_uniform", "verdict": "hold"},
        select("jitome", "face/look", secondary_categories=["face/expression"]),
        {"key": "watercolor_(medium)", "verdict": "reject", "reason": "invented"},
    )

    # Core entries need confirmations, which come later.
    path = root / "inputs" / "selection.jsonl"
    write_rows(path, *({**row, "core": False} for row in read_rows(path)))
    build(root / "inputs", read_claims(root / "inputs", root / "cache"), root / "data")

    dataset = load(root / "data")
    assert {key: entry["subcategory"]["value"] for key, entry in dataset.entries.items()} == {
        "ek-000001": "objects/food-tableware", "ek-000002": "face/look",
    }
    assert set(dataset.excluded) == {normalise(EXCLUDED_KEY), "plain alias", "other alias"}
    assert dataset.held == {"sailor senshi uniform"}
    assert [
        (len(domain["categories"]), sum(len(category["subcategories"]) for category in domain["categories"]))
        for domain in dataset.catalogue["domains"]
    ] == [(14, 108), (1, 11)]  # visual-basics, visual-creators


def test_creator_is_selected_into_the_domain_of_its_category(root):
    """The stylebook gives the name; only a row of style-terms.jsonl makes a candidate of it."""
    inputs = root / "inputs"
    categories = json.loads((inputs / "categories.json").read_text(encoding="utf-8"))
    film = {"id": "creator/film", "name": {"zh": "電影", "en": "Film"}}
    creator = {"id": "creator", "name": {}, "holds": "", "serves": {}, "subcategories": [film]}
    other_domains = [domain for domain in categories["domains"] if domain["id"] != "visual-creators"]
    domains = [*other_domains, {"id": "visual-creators", "name": {}, "categories": [creator]}]
    write_rows(inputs / "categories.json", {"domains": domains})
    names = {"author:ren_sample": "Ren Sample", "author:aki_sample": "Aki Sample"}
    write_rows(
        inputs / "stylebook.jsonl",
        *({"key": key, "kind": "author", "name": name, "traits": None} for key, name in names.items()),
    )
    write_rows(inputs / "style-terms.jsonl", {"key": "author:ren_sample"})
    assert list(listed(root)) == [*LISTED, "author:ren_sample"]

    ren = select("author:ren_sample", "creator/film", derived_from=["comfyui-stylebook"])
    with pytest.raises(SelectionError, match="face/look"):
        save(root, {**ren, "secondary_categories": ["face/look"]}, partial=True)  # of the other domain
    save(root, ren, select("grape"), partial=True)
    build(inputs, read_claims(inputs, root / "cache"), root / "data")

    entries = load(root / "data").entries.values()
    assert {entry["names"]["en"]["value"]: entry["domain"] for entry in entries} == {
        "grape": "visual-basics", "Ren Sample": "visual-creators",
    }
