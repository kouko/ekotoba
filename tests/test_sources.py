"""Fetching and reading sources. Fixtures copy each source's format; their content is invented."""

import hashlib
import json
import shutil
import sqlite3
from email.message import Message
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import parse_qs, urlsplit

import pytest

from ekotoba.dataset import load
from pipeline.build import BuildError, build
from pipeline.sources import SourceError, fetch, fetch_wikidata, fetch_wikipedia, read_claims, write_local_wiki

REGISTER = json.loads((Path(__file__).parents[1] / "inputs" / "sources.json").read_text(encoding="utf-8"))
FIXTURES = Path(__file__).parent / "fixtures" / "snapshots"
SNAPSHOTS = {
    "tagcomplete": ["tagcomplete.csv"],
    "wangjue520": ["wangjue520.csv"],
    "amenorira": ["amenorira-general.csv", "amenorira-meta.csv"],
    "boorutan": ["boorutan.csv"],
    "tagdb-updater": ["tagdb-general-ja.csv", "tagdb-meta-ja.csv"],
    "danbooru-wiki": ["danbooru.db"],
}
WIKI_BODY = """An invented wiki text about [[Cat|cats]] and [[fake_ears]], a.k.a. [i]nekomimi[/i].\r
\r
See "this page":[https://example.org/a_(b)] or "that one":https://example.org/c.\r
* [[tail]]\r
* !post #1\r
* [[Paw]]: only when visible. Common on a [[training_bra|training bras]] (e.g. a cat). Lolita stays.\r
See also: [[wolf ears]], [[dog ears]].\r
\r
h4. See also\r
\r
* [[rabbit ears]]\r
"""


@pytest.fixture
def cache(tmp_path):
    folder = Path(shutil.copytree(FIXTURES, tmp_path / "cache"))
    with sqlite3.connect(folder / "danbooru.db") as database:
        database.execute("PRAGMA journal_mode = WAL")  # as in the real file
        database.execute("CREATE TABLE tags (name TEXT, body_raw TEXT)")
        database.executemany(
            "INSERT INTO tags VALUES (?, ?)", [("cat_ears", WIKI_BODY), ("bow", "Seen on [[Loli|lolis]].\n\nh4. See also\n\n* [[ribbon]]")]
        )
    database.close()
    return folder


@pytest.fixture
def inputs(tmp_path, cache):
    """The real register, pointing at the fixture snapshots, and build inputs for two entries."""
    folder = tmp_path / "inputs"
    folder.mkdir()
    for name in ("mappings.jsonl", "wikidata.jsonl", "wikipedia.jsonl"):
        shutil.copy(FIXTURES / name, folder)
    write(
        folder / "stylebook.jsonl",
        {"key": "style:cat_ears", "kind": "style", "name": "Cat Ears", "aliases": ["not a synonym"], "traits": "Ears."},
        {"key": "author:ren_sample", "kind": "author", "name": "Ren Sample", "aliases": [], "traits": None},
    )
    write(
        folder / "design-words.jsonl",
        {
            "key": "design:round_table",
            "names": {
                "zh": {"value": "圆桌", "source": "getty-aat", "url": "https://vocab.getty.edu/aat/1"},
                "en": {"value": "round table", "source": "ekotoba"},
            },
            "synonyms": {"ja": [{"value": "円卓", "source": "web-page", "url": "https://example.org/table"}]},
            "descriptions": {
                "zh": {"value": "圓形的家具。", "source": "getty-aat", "url": "https://vocab.getty.edu/aat/1"},
                "en": {"value": "Tables that are round.", "source": "getty-aat", "url": "https://vocab.getty.edu/aat/1"},
            },
        },
        {"key": "design:invented_table", "left_out": "no source uses it"},
    )
    shutil.copy(Path(__file__).parents[1] / "inputs" / "exclusion-rules.json", folder)
    snapshots = {
        source: [
            {
                "path": path,
                "url": f"https://example.org/{path}",
                "sha256": hashlib.sha256((cache / path).read_bytes()).hexdigest(),
            }
            for path in paths
        ]
        for source, paths in SNAPSHOTS.items()
    }
    write(folder / "sources.json", {**REGISTER, "snapshots": snapshots})
    category = {"id": "any", "name": {}, "holds": "", "subcategories": [{"id": "any/thing", "name": {}}]}
    write(folder / "categories.json", {"domains": [{"id": "visual-basics", "name": {}, "categories": [category]}]})
    keys = {"ek-000001": "cat_ears", "ek-000002": "watercolor_(medium)"}
    write(
        folder / "selection.jsonl",
        *({"id": id, "key": key, "status": "selected", "reason": None, "core": False} for id, key in keys.items()),
    )
    place = {"domain": "visual-basics", "category": "any", "subcategory": "any/thing"}
    write(
        folder / "decisions.jsonl",
        *({"key": key, **place, "source": "ekotoba", "origin": "ai"} for key in keys.values()),
    )
    for name in ("exclusions", "held", "corrections", "confirmations", "references"):
        write(folder / f"{name}.jsonl")
    return folder


def write(path, *rows):
    path.write_text("".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows), encoding="utf-8")


def edit_rows(path, name, value, **changes):
    rows = rows_in(path)
    assert [row[name] for row in rows].count(value) == 1
    write(path, *({**row, **changes} if row[name] == value else row for row in rows))


def claims_of(source, inputs, cache):
    """Return the claims of one source as (key, field, language, value, further facts)."""
    names = ("key", "field", "language", "value", "source")
    return [
        (*(claim[name] for name in names[:4]), {name: claim[name] for name in claim if name not in names})
        for claim in read_claims(inputs, cache)
        if claim["source"] == source
    ]


READ = {
    "tagcomplete": [
        ("cat_ears", "danbooru_tag", None, "cat_ears", {}),
        ("cat_ears", "names", "en", "cat_ears", {}),
        ("cat_ears", "usage_count", None, 1200, {}),
        ("cat_ears", "tag_aliases", None, "nekomimi", {}),
        ("cat_ears", "tag_aliases", None, "/ce", {}),
        ("animal_ears", "danbooru_tag", None, "animal_ears", {}),
        ("animal_ears", "names", "en", "animal_ears", {}),
        ("animal_ears", "usage_count", None, 900, {}),
        ("animal_ears", "tag_aliases", None, "beast_ears", {}),
        ("watercolor_(medium)", "danbooru_tag", None, "watercolor_(medium)", {}),
        ("watercolor_(medium)", "names", "en", "watercolor_(medium)", {}),
        ("watercolor_(medium)", "usage_count", None, 700, {}),
        ("watercolor_(medium)", "tag_aliases", None, "watercolor", {}),
        ("watercolor_(medium)", "tag_aliases", None, "watercolour", {}),
        ("^_^", "danbooru_tag", None, "^_^", {}),
        ("^_^", "names", "en", "^_^", {}),
        ("^_^", "usage_count", None, 600, {}),
    ],
    "wangjue520": [
        ("cat_ears", "names", "zh", "猫耳", {}),
        ("cat_ears", "synonyms", "zh", "猫耳朵", {}),
        ("cat_ears", "synonyms", "zh", "兽耳", {}),
        ("cat_ears", "descriptions", "zh", "头上长着猫的耳朵", {}),
        ("watercolor_(medium)", "names", "zh", "水彩", {}),
        ("watercolor_(medium)", "descriptions", "zh", "用透明颜料作画，颜色轻。", {}),
    ],
    "amenorira": [
        ("cat_ears", "names", "zh", "猫耳朵", {}),
        ("cat_ears", "descriptions", "zh", "角色有猫的耳朵", {}),
        ("^_^", "names", "zh", "眯眼笑", {}),
        ("watercolor_(medium)", "names", "zh", "水彩画", {}),
        ("watercolor_(medium)", "descriptions", "zh", "用水彩颜料画的作品", {}),
    ],
    "boorutan": [("cat_ears", "names", "ja", "猫耳", {})],
    "tagdb-updater": [
        ("cat ears", "names", "ja", "ネコミミ", {}),
        ("box braids", "names", "ja", "ボックスブレイズ", {}),
        ("^_^", "names", "ja", "にっこり、笑顔", {}),
        ("watercolor (medium)", "names", "ja", "すいさい", {}),
    ],
    "wikidata": [
        ("watercolor_(medium)", "names", "ja", "水彩画", {"revision": 501}),
        ("watercolor_(medium)", "names", "en", "watercolor painting", {"revision": 501}),
        ("watercolor_(medium)", "synonyms", "en", "aquarelle", {"revision": 501}),
    ],
    "wikipedia": [
        (
            "watercolor_(medium)", "descriptions", "ja", "水で溶いた絵具で描く技法。",
            {"article_url": "https://ja.wikipedia.org/wiki/%E6%B0%B4%E5%BD%A9", "revision": 602},
        ),
        (
            "watercolor_(medium)", "descriptions", "zh", "用水調和顏料作畫。",
            {"article_url": "https://zh.wikipedia.org/wiki/%E6%B0%B4%E5%BD%A9%E7%94%BB", "revision": 604},
        ),
        (
            "cat_ears", "descriptions", "en", "An invented article.",
            {"article_url": "https://en.wikipedia.org/wiki/Invented_ears", "revision": 601},
        ),
    ],
    "comfyui-stylebook": [
        ("style:cat_ears", "names", "en", "Cat Ears", {}),
        ("author:ren_sample", "names", "en", "Ren Sample", {}),
    ],
    "getty-aat": [
        ("design:round_table", "names", "zh", "圆桌", {"article_url": "https://vocab.getty.edu/aat/1"}),
        (
            "design:round_table", "descriptions", "zh", "圓形的家具。",
            {"article_url": "https://vocab.getty.edu/aat/1", "traditional": True},
        ),
        (
            "design:round_table", "descriptions", "en", "Tables that are round.",
            {"article_url": "https://vocab.getty.edu/aat/1"},
        ),
    ],
    "web-page": [("design:round_table", "synonyms", "ja", "円卓", {"article_url": "https://example.org/table"})],
    "ekotoba": [("design:round_table", "names", "en", "round table", {"origin": "ai"})],
}


@pytest.mark.parametrize("source", READ)
def test_reader_gives_the_claims_of_its_source(source, inputs, cache):
    assert claims_of(source, inputs, cache) == READ[source]


def test_mapping_to_an_article_not_in_the_extract_is_rejected(inputs, cache):
    write(inputs / "mappings.jsonl", {"key": "cat_ears", "wikipedia": {"en": "Absent article"}})

    with pytest.raises(SourceError, match="Absent article"):
        read_claims(inputs, cache)


@pytest.mark.parametrize("row", [
    {"names": {"zh": {"value": "圆桌", "source": "web-page"}}},  # a page without its address
    {"names": {}},  # neither a name nor a reason for leaving it out
])
def test_design_word_without_a_source_or_a_reason_is_rejected(row, inputs, cache):
    write(inputs / "design-words.jsonl", {"key": "design:round_table", **row})

    with pytest.raises(SourceError, match="design:round_table"):
        read_claims(inputs, cache)


def map_tags(inputs, *rows):
    """Select two words with keys of their own, and map `rows` of key and tag."""
    for name, further in {
        "selection": {"status": "selected", "reason": None, "core": False},
        "decisions": {
            "domain": "visual-basics", "category": "any", "subcategory": "any/thing", "source": "ekotoba", "origin": "ai",
        },
    }.items():
        path = inputs / f"{name}.jsonl"
        words = {"ek-000003": "design:round_table", "ek-000004": "style:cat_ears"}
        new = [{"key": key, **({"id": id} if name == "selection" else {}), **further} for id, key in words.items()]
        write(path, *rows_in(path), *new)
    path = inputs / "mappings.jsonl"
    write(path, *rows_in(path), *({"key": key, "danbooru_tag": tag} for key, tag in rows))


@pytest.mark.parametrize(("tag", "source", "shown", "aliases", "count"), [
    ("animal ears", "tagcomplete", "animal_ears", ["beast_ears"], 900),  # the second list counts 950
    # Only in the second list, which writes spaces. Its other aliases belong to a tag of the first list.
    ("box_braids", "tagdb-updater", "box_braids", ["braided_boxes"], 92),
    ("bantu_knots", "tagdb-updater", "bantu_knots", [], None),
])
def test_word_with_its_own_key_gets_the_mapped_tag_only(tag, source, shown, aliases, count, inputs, cache, tmp_path):
    map_tags(inputs, ("design:round_table", tag))

    build(inputs, read_claims(inputs, cache), tmp_path / "data")

    entry = load(tmp_path / "data").entries["ek-000003"]
    tags = [entry["danbooru_tag"], *entry["tag_aliases"], *filter(None, [entry["usage_count"]])]
    assert [value["value"] for value in tags] == [shown, *aliases, *([] if count is None else [count])]
    assert {(value["source"], value["origin"]) for value in tags} == {(source, "source")}
    names = {language: value and value["value"] for language, value in entry["names"].items()}
    assert names == {"zh": "圓桌", "ja": None, "en": "round table"}
    assert [value["value"] for value in entry["synonyms"]["ja"]] == ["円卓"]


@pytest.mark.parametrize(("rows", "message"), [
    ([("design:round_table", "no_such_tag")], "design:round_table.*'no_such_tag'.*no tag list"),
    ([("design:round_table", "cat_ears")], "'cat_ears' belongs to both ek-000001 and ek-000003"),
    ([("design:round_table", "box_braids"), ("style:cat_ears", "box_braids")], "'box_braids' belongs to both"),
    ([("design:round_table", "box_braids"), ("design:round_table", "animal_ears")], "more than one anime tag"),
    ([("design:absent", "box_braids")], "design:absent.*'box_braids'.*no such word"),
])
def test_mapping_to_an_impossible_tag_is_refused(rows, message, inputs, cache, tmp_path):
    map_tags(inputs, *rows)

    with pytest.raises((SourceError, BuildError), match=message):
        build(inputs, read_claims(inputs, cache), tmp_path / "data")
    assert not (tmp_path / "data").exists()


def test_mapped_tag_does_not_stop_the_build_after_a_removal(inputs, cache, tmp_path):
    """Without a tag list the word has no tag; the mapping of a retired word waits for its return."""
    map_tags(inputs, ("design:round_table", "animal_ears"), ("style:cat_ears", "box_braids"))
    edit_rows(inputs / "selection.jsonl", "key", "style:cat_ears", status="retired")
    register = json.loads((inputs / "sources.json").read_text(encoding="utf-8"))
    gone = {"tagcomplete", "tagdb-updater"}
    write(inputs / "sources.json", {
        **register,
        "sources": {name: facts for name, facts in register["sources"].items() if name not in gone},
        "priority": {slot: [name for name in of if name not in gone] for slot, of in register["priority"].items()},
        "removed": sorted(gone),
    })

    build(inputs, read_claims(inputs, cache), tmp_path / "data")

    entries = load(tmp_path / "data").entries
    assert entries.keys() == {"ek-000001", "ek-000002", "ek-000003"}
    assert entries["ek-000003"]["danbooru_tag"] is None


def join_tags(inputs, key, *tags):
    """Select the words of `map_tags`, retire watercolor_(medium), and join `tags` to `key`."""
    map_tags(inputs)
    edit_rows(inputs / "selection.jsonl", "id", "ek-000002", status="retired")
    write(inputs / "mappings.jsonl", {"key": key, "same_tags": list(tags)})


def shown(value):
    return value and (value["value"], value["source"])


def test_renamed_tag_becomes_an_alias_and_its_names_synonyms(inputs, cache, tmp_path):
    join_tags(inputs, "cat_ears")
    build(inputs, read_claims(inputs, cache), tmp_path / "before")
    write(inputs / "mappings.jsonl", {"key": "cat_ears", "same_tags": ["box_braids"]})
    build(inputs, read_claims(inputs, cache), tmp_path / "data")

    before, after = (load(tmp_path / name).entries["ek-000001"] for name in ("before", "data"))
    *aliases, added = after.pop("tag_aliases")
    assert (aliases, shown(added)) == (before.pop("tag_aliases"), ("box_braids", "tagdb-updater"))
    synonyms = before.pop("synonyms"), after.pop("synonyms")
    new = {language: [shown(value) for value in synonyms[1][language] if value not in synonyms[0][language]]
           for language in synonyms[1]}
    assert new == {
        "zh": [], "ja": [("ボックスブレイズ", "tagdb-updater")], "en": [("box braids", "tagdb-updater")],
    }
    assert after == before  # names, descriptions, anime tag and count


@pytest.mark.parametrize(("key", "names", "synonyms", "description"), [
    (
        "design:round_table",  # its Chinese comes from a source that ranks after those of the tag
        {"zh": ("圓桌", "getty-aat"), "ja": ("すいさい", "tagdb-updater"), "en": ("round table", "ekotoba")},
        {"zh": ["水彩", "水彩畫"], "ja": ["円卓"], "en": ["watercolor"]},
        ("圓形的家具。", "getty-aat"),
    ),
    (
        "style:cat_ears",
        {"zh": ("水彩", "wangjue520"), "ja": ("すいさい", "tagdb-updater"), "en": ("Cat Ears", "comfyui-stylebook")},
        {"zh": ["水彩畫"], "ja": [], "en": ["watercolor"]},
        ("用水彩顏料畫的作品", "amenorira"),
    ),
])
def test_renamed_tag_fills_only_an_empty_language(key, names, synonyms, description, inputs, cache, tmp_path):
    join_tags(inputs, key, "watercolor (medium)")

    build(inputs, read_claims(inputs, cache), tmp_path / "data")

    entry = load(tmp_path / "data").entries["ek-000003" if key == "design:round_table" else "ek-000004"]
    assert {language: shown(value) for language, value in entry["names"].items()} == names
    assert {language: [value["value"] for value in of] for language, of in entry["synonyms"].items()} == synonyms
    assert shown(entry["descriptions"]["zh"]) == description
    assert (entry["danbooru_tag"], entry["usage_count"]) == (None, None)


def test_tag_added_to_a_word_without_one_brings_its_names_and_highest_count(inputs, cache, tmp_path):
    map_tags(inputs)
    write(inputs / "mappings.jsonl", {
        "key": "design:round_table", "danbooru_tag": "animal_ears", "same_tags": ["animal_ears", "box_braids"],
    })

    build(inputs, read_claims(inputs, cache), tmp_path / "data")

    entry = load(tmp_path / "data").entries["ek-000003"]
    assert (shown(entry["danbooru_tag"]), shown(entry["usage_count"])) == (
        ("animal_ears", "tagdb-updater"), (950, "tagdb-updater"),  # the first list counts 900
    )
    assert [value["value"] for value in entry["tag_aliases"]] == ["beast_ears", "box_braids"]
    assert {language: shown(value) for language, value in entry["names"].items()} == {
        "zh": ("圓桌", "getty-aat"), "ja": ("ボックスブレイズ", "tagdb-updater"), "en": ("round table", "ekotoba"),
    }
    assert [value["value"] for value in entry["synonyms"]["en"]] == ["animal ears", "box braids"]


@pytest.mark.parametrize(("source", "file", "row"), [
    ("tagcomplete", "tagcomplete.csv", "odd_tag,0,many,"),
    ("amenorira", "amenorira-general.csv", "odd_tag,0,,名,1.5k,"),
])
def test_count_that_is_no_number_is_refused(source, file, row, inputs, cache):
    content = f"{(cache / file).read_text(encoding='utf-8')}{row}\n"
    (cache / file).write_text(content, encoding="utf-8")
    register = json.loads((inputs / "sources.json").read_text(encoding="utf-8"))
    [snapshot] = [snapshot for snapshot in register["snapshots"][source] if snapshot["path"] == file]
    snapshot["sha256"] = hashlib.sha256(content.encode("utf-8")).hexdigest()
    write(inputs / "sources.json", register)

    with pytest.raises(SourceError, match=f"{source}.*'odd_tag'"):
        read_claims(inputs, cache)


@pytest.mark.parametrize(("key", "tags", "message"), [
    ("cat_ears", ["no_such_tag"], "cat_ears.*'no_such_tag'.*no tag list"),
    ("design:absent", ["box_braids"], "design:absent.*'box_braids'.*no such word"),
    ("design:round_table", ["cat_ears"], "design:round_table.*'cat_ears'.*entry of its own"),
    ("cat_ears", ["box_braids", "box braids"], "'box braids' is given twice"),
])
def test_impossible_same_tag_is_refused(key, tags, message, inputs, cache, tmp_path):
    join_tags(inputs, key, *tags)

    with pytest.raises((SourceError, BuildError), match=message):
        build(inputs, read_claims(inputs, cache), tmp_path / "data")


def test_values_carry_pinned_source(inputs, cache, tmp_path):
    build(inputs, read_claims(inputs, cache), tmp_path / "data")

    dataset = load(tmp_path / "data")
    names = dataset.entries["ek-000001"]["names"]
    assert {language: (value["value"], value["source"]) for language, value in names.items()} == {
        "zh": ("貓耳", "wangjue520"),
        "ja": ("猫耳", "boorutan"),
        "en": ("cat ears", "tagcomplete"),
    }
    assert dataset.entries["ek-000001"]["usage_count"]["value"] == 1200
    assert dataset.entries["ek-000002"]["descriptions"]["ja"]["revision"] == 602
    assert dataset.sources["amenorira"]["version"] == "1dbec95e6610eab4ea2afa84a422abca15d0995b"


def test_register_pins_every_downloaded_file_to_its_source_version():
    pinned = {source: [file["url"] for file in files] for source, files in REGISTER["snapshots"].items()}

    assert {"tagcomplete", "wangjue520", "amenorira", "boorutan", "tagdb-updater", "danbooru-wiki"} == set(pinned)
    assert REGISTER["sources"]["comfyui-stylebook"]["version"] == "d7dad2ca4a8cd00d642bac9fb9238f9eddce37a8"
    for source, urls in pinned.items():
        version = REGISTER["sources"][source]["version"]
        assert len(version) == 40
        assert all(f"/{version}/" in url for url in urls)


@pytest.mark.parametrize("change", ["altered", "missing"])
@pytest.mark.parametrize("use, file", [("claims", "amenorira-meta.csv"), ("wiki", "danbooru.db")])
def test_checksum_mismatch_rejected(change, use, file, inputs, cache, tmp_path):
    if change == "altered":
        (cache / file).write_bytes((cache / file).read_bytes() + b"\n")
    else:
        (cache / file).unlink()

    with pytest.raises(SourceError, match=file):
        if use == "claims":
            read_claims(inputs, cache)
        else:
            write_local_wiki(inputs, cache, tmp_path / "wiki.jsonl")


def test_local_wiki_text_absent_from_built_files(inputs, cache, tmp_path):
    wiki = tmp_path / ".local" / "danbooru-wiki.jsonl"

    write_local_wiki(inputs, cache, wiki)
    build(inputs, read_claims(inputs, cache), tmp_path / "data")

    # No rule excludes a tag any more, so no sentence is kept out: every page is written, its text cleaned.
    assert [json.loads(line) for line in wiki.read_text(encoding="utf-8").splitlines()] == [
        {
            "tag": "bow",
            "value": "Seen on lolis.",
            "source": "danbooru-wiki",
            "origin": "source",
            "confirmed_by": None,
        },
        {
            "tag": "cat_ears",
            "value": "An invented wiki text about cats and fake ears, a.k.a. nekomimi.\n\n"
            "See this page or that one.\n* Paw: only when visible. Common on a training bras (e.g. a cat). "
            "Lolita stays.",
            "source": "danbooru-wiki",
            "origin": "source",
            "confirmed_by": None,
        },
    ]
    built = [path.read_text(encoding="utf-8") for path in (tmp_path / "data").rglob("*") if path.is_file()]
    assert built and not any("invented wiki text" in text for text in built)
    assert load(tmp_path / "data", wiki).entries["ek-000002"]["descriptions"]["en"] is None


def test_fetch_downloads_only_what_is_not_valid(inputs, cache, tmp_path):
    new = tmp_path / "new"
    requested = []

    def download(url):
        requested.append(url.rsplit("/", 1)[1])
        return (cache / requested[-1]).read_bytes()

    fetch(inputs, new, download)
    everything = sorted(path for paths in SNAPSHOTS.values() for path in paths)
    assert sorted(requested) == everything
    assert sorted(path.name for path in new.iterdir()) == everything

    requested.clear()
    (new / "boorutan.csv").write_text("damaged", encoding="utf-8")
    fetch(inputs, new, download)
    assert requested == ["boorutan.csv"]
    assert read_claims(inputs, new) == read_claims(inputs, cache)


@pytest.mark.parametrize("answer", [URLError("unreachable"), b"another file"])
def test_failed_fetch_names_the_source_and_keeps_files(answer, inputs, cache):
    (cache / "boorutan.csv").write_text("an older version", encoding="utf-8")
    before = {path.name: path.read_bytes() for path in cache.iterdir()}

    def download(url):
        if isinstance(answer, bytes):
            return answer
        raise answer

    with pytest.raises(SourceError, match="boorutan"):
        fetch(inputs, cache, download)
    assert {path.name: path.read_bytes() for path in cache.iterdir()} == before


class Api:
    """Answers API requests from `answer(host, parameters)` and records them with the pauses."""

    def __init__(self, answer, refusals=0):
        self.answer, self.refusals, self.log = answer, refusals, []

    def download(self, url):
        parts = urlsplit(url)
        parameters = {name: values[0] for name, values in parse_qs(parts.query).items()}
        wanted = parameters.get("ids") or parameters.get("titles")
        self.log.append((parts.netloc, wanted.count("|") + 1))
        if self.refusals:
            self.refusals -= 1
            headers = Message()
            headers["Retry-After"] = "90"
            raise HTTPError(url, 429, "Too Many Requests", headers, None)
        return json.dumps(self.answer(parts.netloc, parameters)).encode()

    def pause(self, seconds):
        self.log.append(seconds)


def rows_in(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]


def test_wikidata_extract_is_fetched_slowly_and_sorted(tmp_path):
    def answer(host, parameters):
        def label(code, text):
            return {"language": code, "value": text}

        entities = {name: {"id": name, "missing": ""} for name in parameters["ids"].split("|")}
        if "Q11" in entities:
            entities["Q11"] = {
                "id": "Q11",
                "lastrevid": 77,
                "labels": {
                    "zh": label("zh", "水彩画作品"),
                    "zh-hant": label("zh-hant", "水彩畫"),
                    "mul": label("mul", "Aquarelle"),
                },
                "aliases": {"zh": [label("zh", "水彩畫")], "en": [label("en", "watercolour")]},
            }
        if "Q2" in entities:
            entities["Q2"] = {"id": "Q2", "lastrevid": 78, "labels": {"ja": label("ja", "油彩")}, "aliases": {}}
        return {"entities": entities}

    api = Api(answer, refusals=1)
    items = ["Q2", *(f"Q{number}" for number in range(11, 21)), "Q2"]

    missing = fetch_wikidata(items, tmp_path / "wikidata.jsonl", api.download, api.pause)

    assert rows_in(tmp_path / "wikidata.jsonl") == [
        {
            "item": "Q11",
            "revision": 77,
            "names": {"zh": "水彩畫", "en": "Aquarelle"},
            "synonyms": {"zh": ["水彩画作品"], "en": ["watercolour"]},
        },
        {"item": "Q2", "revision": 78, "names": {"ja": "油彩"}, "synonyms": {}},
    ]
    assert missing == [f"Q{number}" for number in range(12, 21)]
    # 11 different items in batches of 10; the refused request is repeated after the wait it asked for.
    host = "www.wikidata.org"
    assert api.log == [(host, 10), 90, (host, 10), 5, (host, 1), 5]


def test_wikipedia_extract_records_article_and_revision(tmp_path):
    def answer(host, parameters):
        assert host == "ja.wikipedia.org"
        page = {
            "title": "水彩画",
            "extract": "水で溶いた絵具で描く。\n",
            "canonicalurl": "https://ja.wikipedia.org/wiki/%E6%B0%B4%E5%BD%A9%E7%94%BB",
            "revisions": [{"revid": 41, "parentid": 40}],
        }
        return {
            "query": {
                "redirects": [{"from": "水彩", "to": "水彩画"}],
                "pages": [{"title": "無い記事", "missing": True}, page],
            }
        }

    api = Api(answer)
    titles = [("ja", "水彩"), ("ja", "無い記事")]

    missing = fetch_wikipedia(titles, tmp_path / "wikipedia.jsonl", api.download, api.pause)

    assert rows_in(tmp_path / "wikipedia.jsonl") == [
        {
            "language": "ja",
            "title": "水彩画",
            "article_url": "https://ja.wikipedia.org/wiki/%E6%B0%B4%E5%BD%A9%E7%94%BB",
            "revision": 41,
            "text": "水で溶いた絵具で描く。",
        }
    ]
    assert missing == [("ja", "無い記事")]


def test_extract_refused_for_good_keeps_the_old_file(tmp_path):
    path = tmp_path / "wikidata.jsonl"
    path.write_text("old\n", encoding="utf-8")
    api = Api(None, refusals=100)

    with pytest.raises(SourceError, match="www.wikidata.org"):
        fetch_wikidata(["Q1"], path, api.download, api.pause)
    assert path.read_text(encoding="utf-8") == "old\n"
    assert len(api.log) < 20
