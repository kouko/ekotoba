"""Adversarial boundary and abuse tests for `pipeline.maintain add-words`.

concern: invalid inputs, duplicate keys, null values, bad urn:isbn/secondary_categories, unknown language keys, and duplicate reference urls.
"""

import json

import pytest

from pipeline import maintain


def _make_inputs(tmp_path):
    inputs = tmp_path / "inputs"
    records = inputs / "records"
    records.mkdir(parents=True)
    (inputs / "categories.json").write_text(
        json.dumps(
            {
                "domains": [
                    {
                        "id": "visual-basics",
                        "categories": [
                            {
                                "id": "objects",
                                "subcategories": [{"id": "objects/furniture"}],
                            }
                        ],
                    }
                ]
            },
            ensure_ascii=False,
        ),
        encoding="utf-8",
    )
    (inputs / "style-terms.jsonl").write_text(
        json.dumps({"key": "existing_chair"}, ensure_ascii=False) + "\n",
        encoding="utf-8",
    )
    (inputs / "design-words.jsonl").write_text("", encoding="utf-8")
    (inputs / "selection.jsonl").write_text(
        json.dumps({"id": "ek-000010", "key": "existing_chair", "status": "selected", "reason": None, "core": False})
        + "\n",
        encoding="utf-8",
    )
    (inputs / "decisions.jsonl").write_text("", encoding="utf-8")
    (records / "research.jsonl").write_text("", encoding="utf-8")
    return inputs


def _valid_row(key="furniture:test_chair", **overrides):
    row = {
        "key": key,
        "subcategory": "objects/furniture",
        "names": {"zh": "測試椅"},
        "visual_traits": {"zh": "四腳木椅"},
        "references": [{"title": "Ref", "url": "https://example.com/chair", "language": "zh"}],
    }
    row.update(overrides)
    return row


def _write_jsonl(path, rows):
    path.write_text("\n".join(json.dumps(r, ensure_ascii=False) for r in rows) + "\n", encoding="utf-8")


def _read_jsonl(path):
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def _snapshot_inputs(inputs):
    files = [
        inputs / "style-terms.jsonl",
        inputs / "design-words.jsonl",
        inputs / "selection.jsonl",
        inputs / "decisions.jsonl",
        inputs / "records" / "research.jsonl",
    ]
    return {p: p.read_text(encoding="utf-8") for p in files}


def _run(batch, inputs, tmp_path):
    return maintain.main(["add-words", str(batch), "--no-rebuild"], inputs=inputs, cache=tmp_path, out=tmp_path / "out")


def test_nonexistent_file_refused(tmp_path, capsys):
    inputs = _make_inputs(tmp_path)
    before = _snapshot_inputs(inputs)
    code = _run(tmp_path / "does_not_exist.jsonl", inputs, tmp_path)
    assert code == 1
    assert _snapshot_inputs(inputs) == before
    assert "找不到檔案" in capsys.readouterr().out


@pytest.mark.parametrize("content", ["", "   \n\t\n"])
def test_empty_or_whitespace_file_refused(tmp_path, content):
    inputs = _make_inputs(tmp_path)
    before = _snapshot_inputs(inputs)
    batch = tmp_path / "empty.jsonl"
    batch.write_text(content, encoding="utf-8")
    code = _run(batch, inputs, tmp_path)
    assert code == 1
    assert _snapshot_inputs(inputs) == before


@pytest.mark.parametrize("bad_line", ["{not valid json", '["list", "not", "dict"]', '"a string"', "42", "null"])
def test_malformed_json_lines_refused_atomically(tmp_path, bad_line):
    inputs = _make_inputs(tmp_path)
    before = _snapshot_inputs(inputs)
    batch = tmp_path / "malformed.jsonl"
    batch.write_text(json.dumps(_valid_row()) + "\n" + bad_line + "\n", encoding="utf-8")
    code = _run(batch, inputs, tmp_path)
    assert code == 1
    assert _snapshot_inputs(inputs) == before


@pytest.mark.parametrize("bad_key", [None, "", "   ", 123, ["a"]])
def test_invalid_key_refused(tmp_path, bad_key):
    inputs = _make_inputs(tmp_path)
    before = _snapshot_inputs(inputs)
    batch = tmp_path / "bad_key.jsonl"
    _write_jsonl(batch, [_valid_row(key=bad_key)])
    code = _run(batch, inputs, tmp_path)
    assert code == 1
    assert _snapshot_inputs(inputs) == before


def test_duplicate_keys_in_same_batch_deduplicated_and_enriched(tmp_path, capsys):
    inputs = _make_inputs(tmp_path)
    batch = tmp_path / "dup.jsonl"
    _write_jsonl(
        batch,
        [
            _valid_row(key="furniture:dup", visual_traits={"zh": "木椅"}),
            _valid_row(key="  furniture:dup  ", visual_traits={"zh": "木椅"}),
            _valid_row(key="furniture:dup", visual_traits={"ja": "木製の椅子"}),
        ],
    )
    code = _run(batch, inputs, tmp_path)
    assert code == 0
    out = capsys.readouterr().out
    assert "新增 1 筆" in out
    assert "跳過 1 筆" in out
    assert "補外形 1 筆" in out
    sel = _read_jsonl(inputs / "selection.jsonl")
    assert [r["key"] for r in sel] == ["existing_chair", "furniture:dup"]
    research = _read_jsonl(inputs / "records" / "research.jsonl")
    assert {(r["id"], r["language"]) for r in research} == {("ek-000011", "zh"), ("ek-000011", "ja")}


def test_null_values_in_names_and_visual_traits_filtered_or_refused(tmp_path):
    inputs = _make_inputs(tmp_path)
    batch_all_null = tmp_path / "all_null.jsonl"
    _write_jsonl(batch_all_null, [_valid_row(names={"zh": None, "ja": ""}, visual_traits={"zh": None})])
    assert _run(batch_all_null, inputs, tmp_path) == 1

    batch_partial = tmp_path / "partial_null.jsonl"
    _write_jsonl(
        batch_partial,
        [_valid_row(key="furniture:partial", names={"zh": "椅", "ja": None}, visual_traits={"zh": "木椅", "en": None})],
    )
    assert _run(batch_partial, inputs, tmp_path) == 0
    dw = _read_jsonl(inputs / "design-words.jsonl")
    assert list(dw[0]["names"].keys()) == ["zh"]
    research = _read_jsonl(inputs / "records" / "research.jsonl")
    assert [(r["language"], r["value"]) for r in research] == [("zh", "木椅")]


@pytest.mark.parametrize(
    "bad_refs",
    [
        [],
        "https://example.com",
        [None],
        [{}],
        [{"url": "ftp://example.com/a"}],
        [{"url": "javascript:alert(1)"}],
        [{"url": None}],
    ],
)
def test_invalid_references_refused(tmp_path, bad_refs):
    inputs = _make_inputs(tmp_path)
    before = _snapshot_inputs(inputs)
    batch = tmp_path / "bad_refs.jsonl"
    _write_jsonl(batch, [_valid_row(references=bad_refs)])
    assert _run(batch, inputs, tmp_path) == 1
    assert _snapshot_inputs(inputs) == before


def test_duplicate_reference_urls_refused(tmp_path, capsys):
    """A reference url repeated within one row must be refused before any write."""
    inputs = _make_inputs(tmp_path)
    before = _snapshot_inputs(inputs)
    batch = tmp_path / "dup_url.jsonl"
    _write_jsonl(
        batch,
        [
            _valid_row(
                references=[
                    {"title": "Ref A", "url": "https://example.com/a", "language": "en"},
                    {"title": "Ref B", "url": "https://example.com/a", "language": "en"},
                ]
            )
        ],
    )
    code = _run(batch, inputs, tmp_path)
    assert code == 1
    assert _snapshot_inputs(inputs) == before
    assert "重複的 url" in capsys.readouterr().out


def test_bare_urn_isbn_rejected(tmp_path):
    """Bare 'urn:isbn:' with no ISBN identifier must be refused."""
    inputs = _make_inputs(tmp_path)
    batch = tmp_path / "bare_isbn.jsonl"
    _write_jsonl(batch, [_valid_row(references=[{"url": "urn:isbn:"}])])
    code = _run(batch, inputs, tmp_path)
    assert code != 0


def test_invalid_secondary_categories_rejected(tmp_path):
    """Invalid secondary_categories must be refused without writing."""
    inputs = _make_inputs(tmp_path)
    before = _snapshot_inputs(inputs)
    batch = tmp_path / "bad_sec.jsonl"
    _write_jsonl(batch, [_valid_row(secondary_categories=["objects/nonexistent", 123])])
    code = _run(batch, inputs, tmp_path)
    assert code != 0
    assert _snapshot_inputs(inputs) == before


@pytest.mark.parametrize(
    "bad_background",
    [
        None,
        "文字",
        ["文字"],
        {},
        {"zh": ""},
        {"zh": None},
        {"zh": 123},
        {"zh": "只有中文"},
        {"zh": "中文", "ja": "日本語"},
        {"zh": "中文", "ja": "日本語", "en": ""},
        {"zh": "中文", "ja": "日本語", "en": 123},
        {"zh": "中文", "ja": "日本語", "en": "English", "fr": "Français"},
    ],
)
def test_invalid_historical_background_refused(tmp_path, bad_background):
    """historical_background, when present, must give non-empty zh, ja and en strings, with no extra language."""
    inputs = _make_inputs(tmp_path)
    before = _snapshot_inputs(inputs)
    batch = tmp_path / "bad_background.jsonl"
    _write_jsonl(batch, [_valid_row(historical_background=bad_background)])
    assert _run(batch, inputs, tmp_path) == 1
    assert _snapshot_inputs(inputs) == before


@pytest.mark.parametrize("field, language", [("names", "fr"), ("visual_traits", "ko")])
def test_unknown_language_key_refused(tmp_path, field, language, capsys):
    """A names language off the list, or a long text outside zh/ja/en, must be refused before any write."""
    inputs = _make_inputs(tmp_path)
    before = _snapshot_inputs(inputs)
    batch = tmp_path / "unknown_lang.jsonl"
    _write_jsonl(batch, [_valid_row(key="furniture:unknown_lang", **{field: {"zh": "木椅", language: "의자"}})])
    code = _run(batch, inputs, tmp_path)
    assert code == 1
    assert _snapshot_inputs(inputs) == before
    assert "語言代碼不合法" in capsys.readouterr().out


def test_atomic_failure_leaves_all_five_files_untouched(tmp_path):
    inputs = _make_inputs(tmp_path)
    before = _snapshot_inputs(inputs)
    batch = tmp_path / "mixed.jsonl"
    _write_jsonl(
        batch,
        [
            _valid_row(key="furniture:good_first"),
            _valid_row(key="furniture:bad_second", references=[{"url": "not-a-url"}]),
        ],
    )
    assert _run(batch, inputs, tmp_path) == 1
    assert _snapshot_inputs(inputs) == before


def test_rerun_idempotency_after_enrichment(tmp_path, capsys):
    inputs = _make_inputs(tmp_path)
    batch = tmp_path / "enrich.jsonl"
    _write_jsonl(batch, [_valid_row(key="existing_chair", visual_traits={"zh": "木椅", "ja": "木の椅子"})])
    assert _run(batch, inputs, tmp_path) == 0
    assert "補外形 1 筆" in capsys.readouterr().out
    assert _run(batch, inputs, tmp_path) == 0
    assert "跳過 1 筆" in capsys.readouterr().out
