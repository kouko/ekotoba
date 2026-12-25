"""The design command and the mark of words without texts. All words and traits here are invented."""

import json

import pytest

from ekotoba.dataset import DatasetError, load
from test_cli_creators import NOTHING, linked, show
from test_cli_entry import edit_entry, run, value  # noqa: F401 (run is a fixture)
from test_cli_styles import CAMERA, record_lines
from test_dataset import STYLE, TERMS, dataset, edit_record, update_checksum  # noqa: F401 (dataset is a fixture)

DESIGN = "visual-basics/design.jsonl"
PLACES = [
    ("architecture-style", "建築風格"), ("interior-style", "室內風格"), ("product-style", "產品風格"),
    ("fashion-style", "時尚風格"), ("form", "造型與輪廓"), ("material", "材質"), ("finish", "表面處理"),
]
VERIFIED = "ek-000202\t粗獷主義\t（無資料）\tbrutalism\t已查證"
WITHOUT_TEXTS = "ek-000201\t高技派\t（無資料）\thigh-tech\t未查證"
WITHOUT_RECORD = "ek-000203\t新藝術\t（無資料）\t（無資料）\t未查證"


def rows_in(root, file):
    return [json.loads(line) for line in (root / file).read_text(encoding="utf-8").splitlines()]


@pytest.fixture
def design(dataset):  # noqa: F811
    """The dataset with three words of architecture: one verified, one without texts, one without a record.

    The first, by id, is unverified, so that the order of the marks shows.
    """
    catalogue = json.loads((dataset / "catalogue.json").read_text(encoding="utf-8"))
    catalogue["domains"][0]["categories"].append({
        "id": "design", "name": {"zh": "設計", "en": "Design"}, "holds": "x", "serves": {}, "file": DESIGN,
        "subcategories": [{"id": f"design/{place}", "name": {"zh": name, "en": place}} for place, name in PLACES],
    })
    [entry], [record] = rows_in(dataset, "visual-basics/light-colour.jsonl"), rows_in(dataset, TERMS)
    texts = {**record, "original_name": None, "historical_background": NOTHING, "visual_traits": NOTHING,
             "source_quotes": [], "source_paraphrase": [], "regional_form_of": []}

    def word(number, zh, en=None):
        names = {"zh": value(zh, "wikidata"), "ja": None, "en": en and value(en, "wikidata")}
        return {**entry, "id": f"ek-{number:06}", "category": value("design", "ekotoba", "ai"), "names": names,
                "subcategory": value("design/architecture-style", "ekotoba", "ai"), "search_forms": [zh]}

    entries = [word(201, "高技派", "high-tech"), word(202, "粗獷主義", "brutalism"), word(203, "新藝術")]
    traits = {language: linked("裸露的混凝土") for language in NOTHING}
    records = [record, {**texts, "id": "ek-000201"}, {**texts, "id": "ek-000202", "visual_traits": traits}]
    files = {"catalogue.json": [catalogue], DESIGN: entries, TERMS: records}
    for file, rows in files.items():
        (dataset / file).write_text("".join(json.dumps(row) + "\n" for row in rows), encoding="utf-8")
        update_checksum(dataset, file)
    return dataset


# Acceptance 1


def test_field_lists_verified(run, design):  # noqa: F811
    overview = [f"{name}\t已查證 0 個\t未查證 0 個" for _, name in PLACES]
    overview[0] = "建築風格\t已查證 1 個\t未查證 2 個"
    assert run("design", root=design) == (0, "\n".join(overview) + "\n")
    places = json.loads(run("design", "--json", root=design)[1])["places"]
    assert [(place["id"], place["name"]) for place in places] == PLACES
    assert (places[0]["verified_total"], places[0]["unverified_total"]) == (1, 2)

    by_name = run("design", "建築風格", root=design)
    assert by_name == (0, f"{VERIFIED}\n另有 2 個未查證；加上 --all 可看全部\n")
    assert run("design", "architecture-style", root=design) == by_name
    assert json.loads(run("design", "建築風格", "--json", root=design)[1]) == {
        "schema_version": 3, "place": "architecture-style", "verified_total": 1, "unverified_total": 2,
        "results": [{"id": "ek-000202", "names": {"zh": "粗獷主義", "ja": None, "en": "brutalism"},
                     "has_record": True, "verified_by": "ai"}],
    }
    assert run("design", "材質", root=design) == (1, "這個設計分類還沒有詞\n")


def test_unknown_place_exit_2(run):  # noqa: F811
    names = "、".join(name for _, name in PLACES)
    assert run("design", "雕塑") == (2, f"沒有這個設計分類\n可用的設計分類：{names}\n")

    code, output = run("design", "雕塑", "--json")
    report = json.loads(output)
    assert (code, report["error"]) == (2, "unknown_place")
    assert report["places"] == [{"id": place, "name": name} for place, name in PLACES]


# Acceptance 3


def test_shared_word_in_both(run, design):  # noqa: F811
    edit_entry(design, STYLE, "ek-000101", secondary_categories=[value("design/interior-style", "ekotoba", "ai")])

    assert run("design", "室內風格", root=design) == run("styles", "攝影", root=design) == (0, CAMERA + "\n")


def test_design_only_word_not_in_styles(run, design):  # noqa: F811
    listed = [run("styles", "--group", group, "--all", root=design)[1] for group in ("技法", "風格", "概念")]
    listed += [run("styles", family["name"], "--all", root=design)[1]
               for family in json.loads(run("styles", "--json", root=design)[1])["families"]]

    assert "ek-000101" in "".join(listed) and "ek-0002" not in "".join(listed)


# Acceptance 4


def test_verified_first(run, design):  # noqa: F811
    expected = (0, f"{VERIFIED}\n{WITHOUT_TEXTS}\n{WITHOUT_RECORD}\n")

    assert run("design", "建築風格", "--all", root=design) == expected
    assert run("design", "--all", "建築風格", root=design) == expected


def test_record_without_text_unverified(run, design):  # noqa: F811
    assert run("search", "高技派", root=design)[1].endswith("\t未查證\n")
    assert run("search", "新藝術", root=design)[1].endswith("\t未確認\n")

    assert record_lines(run("show", "ek-000201", root=design)[1]).splitlines()[0] == "未查證"
    record = show(run, "ek-000201", design)["record"]
    assert (record["verified_by"], record["visual_traits"]) == (None, NOTHING)
    assert "\n未查證\n" not in run("show", "ek-000202", root=design)[1]


# Acceptance 13


@pytest.mark.parametrize(("generic", "form"), [("ek-000201", "ek-000202"), ("ek-000202", "ek-000201")])
def test_generic_and_form_name_each_other_with_their_own_marks(run, design, generic, form):  # noqa: F811
    """In each direction one word is unverified, though the link itself is verified."""
    link = linked(generic)
    edit_record(design, TERMS, form, ["regional_form_of"], [link])
    names = {"ek-000201": {"zh": "高技派", "ja": None, "en": "high-tech"},
             "ek-000202": {"zh": "粗獷主義", "ja": None, "en": "brutalism"}}
    lines = {"ek-000201": "高技派（ek-000201）［未查證］", "ek-000202": "粗獷主義（ek-000202）［已查證（AI 依來源核對）］"}
    marks = {"ek-000201": None, "ek-000202": "ai"}

    def item(entry_id):
        return {"id": entry_id, "names": names[entry_id], "verified_by": marks[entry_id]}

    report = show(run, generic, design)
    assert (report["regional_forms"], report["regional_form_of"]) == ([item(form)], [])
    assert report["record"]["regional_form_of"] == []
    report = show(run, form, design)
    assert (report["regional_forms"], report["regional_form_of"]) == ([], [item(generic)])
    assert report["record"]["regional_form_of"] == [link]

    of_generic, of_form = (run("show", entry_id, root=design)[1].splitlines() for entry_id in (generic, form))
    assert f"地區版本：{lines[form]}" in of_generic and "通用詞" not in "".join(of_generic)
    assert f"通用詞：{lines[generic]}" in of_form and "地區版本" not in "".join(of_form)


@pytest.mark.parametrize(
    ("generic", "verified_by", "named"),
    [
        pytest.param("ek-000202", "ai", "ek-000202 is itself a regional form", id="form-of-a-form"),
        pytest.param("ek-000104", None, "unverified", id="unchecked-link"),
        pytest.param("ek-000203", "ai", "ek-000203 has no record of the kind terms", id="generic-without-record"),
    ],
)
def test_unusable_regional_link_rejected(design, generic, verified_by, named):
    edit_record(design, TERMS, "ek-000202", ["regional_form_of"], [linked("ek-000104")])
    edit_record(design, TERMS, "ek-000201", ["regional_form_of"], [linked(generic, verified_by)])

    with pytest.raises(DatasetError, match=named) as caught:
        load(design)

    assert caught.value.file == TERMS
