"""The maintenance command, run by the agent for the user.

    uv run python -m pipeline.maintain <command>

    fetch      Get the pinned source files that are missing or damaged, and
               rewrite the local wiki file.
    rebuild    Build the dataset and compare it with the previous one.
    review [--kind KIND] [--json]
               List what needs a decision. It needs no dataset.
    correct <id | Danbooru tag> <field> [--language zh | ja | en] <change> --by ai | user
               Names and synonyms also take any other language of NAME_LANGUAGES, such as ko.
               Store a correction. A change is --set TEXT, --empty, --add ITEM,
               --remove ITEM, or --undo, which withdraws the stored corrections
               of that field, also for an entry that no longer exists.
               Chinese is given in Traditional. Setting "subcategory" also sets
               the main category in front of its slash.
               The fields of a record are "visual_traits", "historical_background" and
               "conditions", with a language, "original_name", with the code of
               its own language, such as ko, and "families", "techniques",
               "creators", "role", "created" and "regional_form_of", without one.
    correct --file FILE --by ai | user
               Store the corrections of FILE.
    drop --file FILE [--undo]
               Ignore the source texts that FILE names, or use them again.
    confirm <id | Danbooru tag> [<field> [--language ...]] --by ai | user
    confirm --usage-counts --by ai | user
    confirm --file FILE --by ai | user
               Confirm one value, all of an entry, every usage count that
               changed after it was confirmed, or the rows of FILE.
    remove-source <source id> [--apply]
               Without --apply, only show what would disappear.
               The rows of inputs/records/ stay and the build ignores what rests
               on the source; inputs/stylebook.jsonl goes with its own source.
    add-words FILE [--no-rebuild]
               Validate every row of FILE, drop the words the dataset already
               holds, and append the rest to inputs/. For an entry already held,
               a row fills only the missing trait and background languages; only
               a row with "type" also adds missing names. Use `correct` for other
               names and for the synonyms of a word without "type". One bad row
               refuses the whole FILE. Rebuilds the dataset unless --no-rebuild,
               and stores nothing if the build refuses the new rows. Then prints
               how many words were added, filled and skipped. A row can also
               make a word a stock character, see below.

--by of `correct` says who decided the change. What the AI corrected still needs
a confirmation. The AI cannot replace or withdraw a correction of the user, nor
change a value that the user confirmed.

A correction of a record is always the user's, goes to records/corrections.jsonl
and makes the value verified, also when it repeats the present text. What the AI
finds belongs in records/research.jsonl and checks.jsonl instead, and `confirm`
is for the fields of an entry only. "families", "conditions", "techniques",
"creators", "role", "created" and "regional_form_of" take --add, --remove and --empty,
the others --set; a technique, creator, role, creation or generic word is given by id. An entry
has one original name, so a correction replaces it also in another language. A new
style needs its families and a trait text at once, historical background must
be there in every language at once, and conditions must be there, or be none, in
every language at once, so such changes come from a FILE.

The FILE of `correct` holds one {"id", "field", "language"} with "value", "add"
or "remove" per line, as in corrections.jsonl of `pipeline.build`: "value": null
empties the field, and a new main category needs its own line beside that of the
subcategory. A line for a record field has "value" only, as in
records/corrections.jsonl. The FILE of `drop` holds one row of
dropped-claims.jsonl per line: {"key", "field", "language", "source", "hash",
"reason"}. Other fields are ignored and never stored. One line that cannot be applied refuses the whole
FILE; a correction or drop that is stored already is no error. The build must
accept the inputs with the new rows, not without them, so `correct --file` can
give a name to entries that have none.

Except with --file, `confirm` stores nothing unless --hash, or for one value
--value, gives what was reviewed; without it the command shows that hash. If
anything differs from what was reviewed, nothing is stored. The FILE of `confirm`
holds one {"id", "field", "language", "hash"} per line; other fields are ignored,
so an item of kind "core" from `review --json` can be used as it is. Stored
confirmations of the AI for entries that left the core would fail every build:
`confirm`, `correct`, `drop` and `remove-source` remove them and say so. An empty
FILE of `confirm` does only that.

A row of `add-words` with "origins" and "type" makes a word a stock character. It has
only the fields below. A word that also has traits or a background gets them from a
later row with the same key and without these two, whose category then has no effect.

    "key"         the key of a new word, by custom "type:...". Beside "id" it only names
                  the word for the other rows of FILE, and is not stored
    "id"          only for a word that has an id, instead of its stored key
    "origins"     [origin id], such as "ja-stage", the main one first. The first becomes
                  the subcategory of a new word, every other one a secondary category
    "names", "synonyms"   optional: {language: text} and {language: [text]}. A new word
                  needs a name. Only what is missing is added; a name for a language
                  that has another name is reported, not stored
    "references"  the pages that use the names, as in research.jsonl; needed with a name
                  or synonym. Each gets the address of the first page in its language,
                  or else of the first page
    "source"      optional: the source id of the names, "web-page" when absent. sources.json
                  has it, also in the priority for names of each language given
    "name_evidence"   optional: [row of synonym-evidence.jsonl without "id"], about names
                  and synonyms of this row, each "supported" or "unsettled"
    "type"        a row of types.jsonl without "id", with every other field present, as
                  `pipeline.type_records` describes it

Each "check" here is null or {"result", "independent", "reason"}. It must be about
exactly the value that it stands in, and the command adds its hash. The value of a link
is an id, the stored key of a word, or the key of another row of FILE. Give a pair in one
row only. A word that has a type record keeps it, and a different one in FILE is
reported. An origin counts to the limit of two secondary categories: when the origins of
a row bring a word above it and the word has no "exception_reason", it gets
ORIGIN_REASON.

`review --json` prints one object:

    {"schema_version": 1, "total", "counts": {kind: number}, "items": [item]}

"counts" covers every kind, also with --kind; the other two only the listed
items. Each item has "kind" and
    core          an unconfirmed value of a core entry: "id", "name", "field",
                  "language", "value" (a value of the dataset format), "hash",
                  and "candidates": what other sources say, as [{"value" in the
                  source's own script, "source"}] with "article_url" and
                  "revision" where they apply. They are empty for a field that
                  is a list, because its items do not compete
    record        a value that a common style, a checked term or a creator named by
                  a common style needs, but that is missing or unverified: "id",
                  "name", "field", "language", "value" and "source", null when it
                  is missing, and "reason", why it is unverified
    category      an entry that lost its category: "id", "name", "names",
                  "descriptions" and "candidates": the withdrawn decision, as
                  [{"value", "source", "derived_from"}]
    correction    a correction whose entry does not exist: "id", "key" and
                  "correction", the stored row
    dropped       a dropped claim that matches no source text any more: the
                  fields of the stored row. The source changed the text, and the
                  new one is in use; review it and withdraw the row with
                  `drop --undo`, whose FILE can hold this item
    quote         a quote that is not on its record, because no verified value of
                  its field cites the page: "id", "name" and "quote", the stored
                  row. Check the value, or change or delete the row in
                  records/source-quotes.jsonl
    paraphrase    a paraphrase that is not on its record: "id", "name", "reason" and
                  "paraphrase", the stored row. Have it checked, or change or delete
                  the row in records/source-paraphrases.jsonl
    held          a tag awaiting exclusion review: "tag"
    candidate     a term the judge could not place: "key", "id", "reason"
The last two are decided by a new verdict, see `pipeline.selection`.
With --json a failure prints {"schema_version": 1, "error": "failed", "message"}.

Exit codes: 0 done, also when a preview was shown or nothing was found; 1 failed
or refused; 2 the command is incomplete or unknown.

One command runs at a time; another one waits and says so on stderr. Every
command works on a copy of the inputs folder and stores its result only after
the build accepted it. The files of corrections, confirmations, references and
dropped claims may be absent, which means that there are none yet.
"""

import argparse
import hashlib
import json
import re
import shutil
import sys
import tempfile
from collections import Counter
from contextlib import contextmanager
from dataclasses import dataclass
from functools import cache as cached
from pathlib import Path
from typing import Callable

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "plugin" / "skills" / "visual-lexicon"
sys.path.insert(0, str(SKILL))  # `python -m` finds only the packages in the repository root

import ekotoba.dataset as lexicon
from ekotoba.dataset import (
    COLOUR_LISTS, LANGUAGES, TYPE_DOMAIN, TYPE_TEXTS, DatasetError, _check_type_links, load, name_languages, normalise,
)
from pipeline.build import (
    CATEGORY_FIELDS, CHANGES, DROP_FIELDS, LIST_FIELDS, TAG_FIELDS, TEXT_FIELDS, BuildError, build, claim_id,
    dropped_id, text_languages, value_hash,
)
from pipeline.files import read_rows
from pipeline.records import (
    LISTS, RESEARCH_SOURCE, STYLEBOOK_SOURCE, check_basis, check_fields, check_text, research_hash,
)
from pipeline.records import SLOTS as RECORD_SLOTS
from pipeline.records import slot_of as record_slot_of
from pipeline.sources import (
    COUNT_SOURCE, PAGE_SOURCE, WIKI_SOURCE, SourceError, download, fetch, locked, read_claims, write_local_wiki,
)
from pipeline.type_records import FILE as TYPES
from pipeline.type_records import LINKS, MARKS, check_type_row, type_hash

INPUTS = ROOT / "inputs"
CACHE = ROOT / ".cache"
OUT = SKILL / "data"
LOCAL_WIKI = ROOT / ".local" / "danbooru-wiki.jsonl"

COMMAND = "uv run python -m pipeline.maintain"
USAGE = f"""\
用法：{COMMAND} fetch
      {COMMAND} rebuild
      {COMMAND} review [--kind core|record|category|correction|dropped|quote|paraphrase|held|candidate]
          [--json]
      {COMMAND} correct <編號或 Danbooru 標籤> <欄位> [--language zh|ja|en，名稱與同義詞另可用 ko 等，original_name 用原文的語言代碼]
          (--set <內容> | --empty | --add <項目> | --remove <項目> | --undo) --by ai|user
      {COMMAND} correct --file <檔案> --by ai|user
      {COMMAND} drop --file <檔案> [--undo]
      {COMMAND} confirm <編號或 Danbooru 標籤> [<欄位> [--language zh|ja|en]] --by ai|user
          [--hash <雜湊> | --value <內容>]
      {COMMAND} confirm --usage-counts --by ai|user [--hash <雜湊>]
      {COMMAND} confirm --file <檔案> --by ai|user
      {COMMAND} remove-source <來源編號> [--apply]
      {COMMAND} add-words <檔案> [--no-rebuild]"""

SCHEMA_VERSION = 1
OWN_SOURCE = "ekotoba"
OPTIONAL_FILES = ("corrections.jsonl", "confirmations.jsonl", "references.jsonl", "dropped-claims.jsonl")
RECORD_CORRECTIONS = "records/corrections.jsonl"
RECORD_FIELDS = list(dict.fromkeys(field for field, _ in RECORD_SLOTS))
RECORD_LISTS = ("families", "conditions", "techniques", "creators", "role", "created", "regional_form_of", *COLOUR_LISTS)
# Their items have several parts, which one text on the command line cannot give.
STRUCTURED_LISTS = ("periods", "colour_sets")
EVIDENCE = "records/synonym-evidence.jsonl"
ORIGIN_REASON = "角色典型的文化來源另外加上，不佔用原有的兩個次要分類"
KINDS = {
    "core": "未確認的重點內容",
    "record": "未查證的必要紀錄內容",
    "category": "沒有分類的詞彙",
    "correction": "詞彙已不存在的修正",
    "dropped": "來源已改變、不再有作用的捨棄項目",
    "quote": "沒有放進紀錄的原句，因為欄位中已查證的內容沒有引用它的頁面",
    "paraphrase": "沒有放進紀錄的來源改寫",
    "held": "等待排除審查的標籤",
    "candidate": "無法判定的候選詞",
}
LEFT_OFF = {  # why a paraphrase is not on its record
    "uncited": "欄位中已查證的內容沒有引用這個頁面",
    "unchecked": "還沒有檢查",
    "changed": "檢查之後改過，需要重新檢查",
    "unsupported": "檢查沒有通過",
}
NO_DATA = "（無資料）"
CONFIRMERS = {"ai": "AI", "user": "使用者"}


class Refused(Exception):
    """The request cannot be carried out; the message is for display."""


class _UsageError(Exception):
    pass


FAILURES = (Refused, BuildError, DatasetError, SourceError, OSError, ValueError, LookupError)


@dataclass(frozen=True)
class _Places:
    inputs: Path
    cache: Path
    out: Path
    local_wiki: Path
    download: Callable


def main(argv, inputs=INPUTS, cache=CACHE, out=OUT, local_wiki=LOCAL_WIKI, download=download):
    """Run one command, print its result and return the exit code."""
    try:
        arguments = _parse(argv)
    except _UsageError:
        print(USAGE)
        return 2
    places = _Places(Path(inputs), Path(cache), Path(out), Path(local_wiki), download)
    try:
        with locked(places.inputs):
            return arguments.run(arguments, places)
    except FAILURES as error:
        # The text of a KeyError is only the missing name.
        reason = f"缺少 {error}" if isinstance(error, KeyError) else str(error)
        if getattr(arguments, "json", False):
            print(_json({"schema_version": SCHEMA_VERSION, "error": "failed", "message": reason}))
        else:
            print(arguments.failure.format(reason=reason))
        return 1


class _Parser(argparse.ArgumentParser):
    def error(self, message):
        raise _UsageError(message)


def _parse(argv):
    parser = _Parser(add_help=False, allow_abbrev=False)
    commands = parser.add_subparsers(dest="command", required=True)

    def add_command(name, run, failure):
        command = commands.add_parser(name, add_help=False, allow_abbrev=False)
        command.set_defaults(run=run, failure=failure)
        return command

    unchanged = "{reason}\n沒有儲存任何變更"
    add_command(
        "fetch", _fetch,
        f"來源更新失敗：{{reason}}\n目前的資料集沒有變更，仍可使用。重試：{COMMAND} fetch",
    )
    add_command("rebuild", _rebuild, "檢查未通過：{reason}\n資料集沒有變更")

    review = add_command("review", _review, "無法列出：{reason}")
    review.add_argument("--kind", choices=KINDS)
    review.add_argument("--json", action="store_true")

    correct = add_command("correct", _correct, f"未接受這項修正：{unchanged}")
    correct.add_argument("name", nargs="?")
    correct.add_argument("field", nargs="?")
    correct.add_argument("--language")
    correct.add_argument("--by", choices=CONFIRMERS, required=True)
    change = correct.add_mutually_exclusive_group(required=True)
    for option in ("--set", "--add", "--remove", "--file"):
        change.add_argument(option)
    change.add_argument("--empty", action="store_true")
    change.add_argument("--undo", action="store_true")

    drop = add_command("drop", _drop, f"未接受這些捨棄項目：{unchanged}")
    drop.add_argument("--file", required=True)
    drop.add_argument("--undo", action="store_true")

    confirm = add_command("confirm", _confirm, f"未接受這項確認：{unchanged}")
    confirm.add_argument("name", nargs="?")
    confirm.add_argument("field", nargs="?")
    confirm.add_argument("--language", choices=lexicon.NAME_LANGUAGES)
    confirm.add_argument("--by", choices=CONFIRMERS, required=True)
    confirm.add_argument("--usage-counts", action="store_true")
    confirm.add_argument("--file")
    reviewed = confirm.add_mutually_exclusive_group()
    reviewed.add_argument("--hash")
    reviewed.add_argument("--value")

    remove = add_command("remove-source", _remove_source, f"無法移除來源：{unchanged}，資料集也沒有變更")
    remove.add_argument("source")
    remove.add_argument("--apply", action="store_true")

    add_words = add_command("add-words", _add_words, f"未接受這些新詞：{unchanged}")
    add_words.add_argument("file")
    add_words.add_argument("--no-rebuild", action="store_true")

    # Every option starts with two hyphens. A leading space, removed again below,
    # keeps argparse from taking a tag such as -_- for an option.
    arguments = parser.parse_args(
        [f" {word}" if word.startswith("-") and not word.startswith("--") else word for word in argv]
    )
    for name, content in vars(arguments).items():
        if isinstance(content, str) and name != "failure":
            setattr(arguments, name, content.strip())
    if arguments.command == "correct":
        one_value = arguments.field is not None
        if (arguments.file is None) != one_value or (not one_value and (arguments.name or arguments.language)):
            parser.error("which value to correct is unclear")
        if arguments.language not in (None, *text_languages(arguments.field)) and arguments.field != "original_name":
            parser.error("unknown language")
    if arguments.command == "confirm":
        subjects = [arguments.name is not None, arguments.usage_counts, arguments.file is not None]
        one_value = arguments.field is not None
        given = arguments.hash is not None or arguments.value is not None
        if (
            subjects.count(True) != 1
            or (arguments.language and not one_value)
            or (arguments.value is not None and not one_value)
            or (arguments.file is not None and given)
        ):
            parser.error("which values to confirm is unclear")
    return arguments


# Commands


def _fetch(arguments, places):
    _step("取得來源檔案")
    fetch(places.inputs, places.cache, places.download)
    if WIKI_SOURCE in _read_json(places.inputs / "sources.json")["snapshots"]:
        _step("寫入本機的 Danbooru wiki 檔案")
        write_local_wiki(places.inputs, places.cache, places.local_wiki)
    print(f"來源檔案都是指定的版本。套用到資料集：{COMMAND} rebuild")
    return 0


def _add_words(arguments, places):
    """Validate, deduplicate, and append web or scanned-book word entries into inputs/."""
    import datetime

    batch_path = Path(arguments.file)
    if not batch_path.is_file():
        raise Refused(f"找不到檔案：{batch_path}")
    inputs = Path(places.inputs)
    categories_data = json.loads((inputs / "categories.json").read_text(encoding="utf-8"))
    subcat_meta, origins = {}, {}
    for domain in categories_data["domains"]:
        for category in domain["categories"]:
            for sub in category["subcategories"]:
                subcat_meta[sub["id"]] = (domain["id"], category["id"])
                if domain["id"] == TYPE_DOMAIN:
                    origins[sub["id"].partition("/")[2]] = sub["id"]

    raw_lines = [line for line in batch_path.read_text(encoding="utf-8").splitlines() if line.strip()]
    if not raw_lines:
        raise Refused("輸入檔案是空的")

    rows = []
    for idx, line in enumerate(raw_lines, 1):
        try:
            row = json.loads(line)
        except json.JSONDecodeError as error:
            raise Refused(f"第 {idx} 行 JSON 格式錯誤：{error}") from error
        if not isinstance(row, dict):
            raise Refused(f"第 {idx} 行必須是 JSON 物件")
        key = row.get("key")
        subcat = row.get("subcategory")
        names = row.get("names")
        traits = row.get("visual_traits")
        background = row.get("historical_background")
        refs = row.get("references")
        if not isinstance(key, str) or not key.strip():
            raise Refused(f"第 {idx} 行缺少合法的 key")
        if "origins" in row or "type" in row:
            with _naming_row(idx, key):
                _check_type_word(row, origins, _read_json(inputs / "sources.json"))
            rows.append(row)
            continue
        if subcat not in subcat_meta:
            raise Refused(f"第 {idx} 行子分類不存在：{subcat}")
        secondary = row.get("secondary_categories")
        if secondary is not None:
            if not isinstance(secondary, list) or not all(isinstance(s, str) and s in subcat_meta for s in secondary):
                raise Refused(f"第 {idx} 行 secondary_categories 包含不存在的子分類：{secondary}")
        if not isinstance(names, dict) or not any(isinstance(v, str) and v.strip() for v in names.values()):
            raise Refused(f"第 {idx} 行缺少 names（至少需一種語言）")
        if not isinstance(traits, dict) or not any(isinstance(v, str) and v.strip() for v in traits.values()):
            raise Refused(f"第 {idx} 行缺少 visual_traits（至少需一種語言）")
        for field, values, allowed in (("names", names, lexicon.NAME_LANGUAGES), ("visual_traits", traits, LANGUAGES)):
            unknown = sorted(set(values) - set(allowed))
            if unknown:
                raise Refused(f"第 {idx} 行 {field} 語言代碼不合法：{'、'.join(unknown)}")
        if "historical_background" in row:
            if (
                not isinstance(background, dict)
                or set(background) != set(LANGUAGES)
                or not all(isinstance(background[lang], str) and background[lang].strip() for lang in LANGUAGES)
            ):
                raise Refused(f"第 {idx} 行 historical_background 需 zh、ja、en 三種語言皆為非空字串")
        if not isinstance(refs, list) or not refs:
            raise Refused(f"第 {idx} 行缺少 references")
        for ref in refs:
            url = ref.get("url") if isinstance(ref, dict) else None
            if not isinstance(url, str) or not (
                url.startswith(("http://", "https://"))
                or (url.startswith("urn:isbn:") and re.fullmatch(r"urn:isbn:[0-9Xx-]+(?:#page=\d+)?", url))
            ):
                raise Refused(f"第 {idx} 行 reference url 格式不合法：{url}")
        urls = [ref["url"] for ref in refs]
        duplicated = sorted({url for url in urls if urls.count(url) > 1})
        if duplicated:
            raise Refused(f"第 {idx} 行 references 有重複的 url：{'、'.join(duplicated)}")
        rows.append(row)

    tables = {
        name: read_rows(inputs / name, optional=True)
        for name in (
            "style-terms.jsonl", "design-words.jsonl", "selection.jsonl", "decisions.jsonl",
            "records/research.jsonl", EVIDENCE, TYPES,
        )
    }
    selection_rows, research_rows = tables["selection.jsonl"], tables["records/research.jsonl"]
    existing_ids = {r["key"]: r["id"] for r in selection_rows if "key" in r and "id" in r}
    max_num = max(
        (int(m.group(1)) for r in selection_rows if (m := re.fullmatch(r"ek-(\d+)", r.get("id") or ""))),
        default=0,
    )
    existing_values = {
        (r["id"], r["field"], r["language"])
        for r in research_rows
        if r.get("field") in ("visual_traits", "historical_background") and r.get("value")
    }

    # The build compares keys in this form, and refuses a word whose key is an excluded or held tag.
    taken = {normalise(r["key"]) for r in selection_rows if r["status"] != "retired"}
    taken |= {normalise(r["key"]) for r in tables["decisions.jsonl"]}
    for name in ("exclusions.jsonl", "held.jsonl"):
        taken |= {normalise(r["tag"]) for r in read_rows(inputs / name, optional=True)}

    today = datetime.date.today().isoformat()
    added = enriched = skipped = 0
    typed = []  # (number of the row, row, id of its word, whether the word is new)

    def create(key, names, subcat, secondary, source):
        """Add the rows of a new word and return its id."""
        nonlocal max_num
        if normalise(key) in taken:
            raise Refused(f"key「{key}」和已有的 key 或排除的標籤只差在寫法，請換一個")
        taken.add(normalise(key))
        max_num += 1
        entry_id = existing_ids[key] = f"ek-{max_num:06d}"
        domain_id, cat_id = subcat_meta[subcat]
        tables["style-terms.jsonl"].append({"key": key})
        tables["design-words.jsonl"].append({"key": key, "names": names})
        selection_rows.append({
            "id": entry_id,
            "key": key,
            "status": "selected",
            "reason": None,
            "core": False,
        })
        tables["decisions.jsonl"].append({
            "key": key,
            "domain": domain_id,
            "category": cat_id,
            "subcategory": subcat,
            "secondary_categories": secondary,
            "source": "ekotoba",
            "origin": "ai",
            "derived_from": [source] if source != "web-page" else [],
        })
        return entry_id

    for idx, row in enumerate(rows, 1):
        key = row["key"].strip()
        if "type" in row:
            is_new = "id" not in row and key not in existing_ids
            entry_id = row.get("id", existing_ids.get(key))
            with _naming_row(idx, key):
                _require(is_new or entry_id, "這個 key 先前判定為不收錄，請換一個")
                _require(existing_ids.get(key, entry_id) == entry_id, f"這個 key 屬於另一個詞：{existing_ids.get(key)}")
                is_held = any(other["id"] == entry_id and other["status"] == "selected" for other in selection_rows)
                _require(is_new or is_held, f"詞庫沒有收錄 {entry_id}")
                _require(row.get("names") or not is_new, "新詞缺少 names（至少需一種語言）")
            if is_new:
                # `_add_types` adds the names and the other origins, as it does for a word already held.
                entry_id = create(key, {}, origins[row["origins"][0]], [], row.get("source", PAGE_SOURCE))
            existing_ids[key] = entry_id
            typed.append((idx, row, entry_id, is_new))
            continue
        subcat = row["subcategory"]
        source = row.get("source") or "web-page"
        refs = [
            {
                "title": r.get("title") or r["url"],
                "url": r["url"],
                "language": r.get("language") or "en",
                "retrieved": r.get("retrieved") or today,
            }
            for r in row["references"]
        ]
        first_url = refs[0]["url"]

        row_texts = [
            (field, lang, val.strip())
            for field in ("visual_traits", "historical_background")
            for lang, val in (row.get(field) or {}).items()
            if isinstance(val, str) and val.strip()
        ]

        if key in existing_ids:
            entry_id = existing_ids[key]
            pending = [
                (field, lang, val)
                for field, lang, val in row_texts
                if (entry_id, field, lang) not in existing_values
            ]
            if not pending:
                skipped += 1
                continue
            enriched += 1
        else:
            secondary = row.get("secondary_categories") or []
            if {subcat, *secondary} & set(origins.values()):
                raise Refused(f"第 {idx} 行（{key}）的分類是角色典型的文化來源，要改用 origins 和 type")
            names = {
                lang: {"value": val.strip(), "source": source, "url": first_url}
                for lang, val in row["names"].items()
                if isinstance(val, str) and val.strip()
            }
            entry_id = create(key, names, subcat, secondary, source)
            pending = row_texts
            added += 1

        for field, lang, val in pending:
            research_rows.append({
                "id": entry_id,
                "field": field,
                "language": lang,
                "value": val,
                "derived_from": [source] if source != "web-page" else [],
                "origin_language": lang,
                "references": refs,
                "origin_language_note": None,
            })
            existing_values.add((entry_id, field, lang))

    completed, notes = 0, []
    if typed:
        changes, notes = _add_types(typed, tables, existing_ids, origins, places)
        for (*_, is_new), is_changed in zip(typed, changes):
            added += is_new
            completed += is_changed and not is_new
            skipped += not (is_changed or is_new)

    def rebuild():
        if not arguments.no_rebuild and _rebuild(arguments, places) != 0:
            raise Refused("要先處理上面列出的項目")

    if added or enriched or completed:
        contents = {inputs / name: "".join(_json(row) + "\n" for row in content) for name, content in tables.items()}
        _replace_files({path: text.encode("utf-8") for path, text in contents.items() if text}, then=rebuild)
    for note in notes:
        print(note)
    print(f"add-words 完成：新增 {added} 筆、補外形 {enriched} 筆、補角色典型 {completed} 筆、跳過 {skipped} 筆")
    return 0


@contextmanager
def _naming_row(number, key):
    """Refuse the file and name the row when anything in it is wrong."""
    try:
        yield
    except (LookupError, TypeError, AttributeError, ValueError) as error:
        reason = error if type(error) is ValueError else f"{type(error).__name__}: {error}"
        raise Refused(f"第 {number} 行（{key.strip()}）：{reason}") from error


def _require(condition, reason):
    if not condition:
        raise ValueError(reason)


def _words(row):
    """Return (field, language, word) for each name and synonym of a row with a type."""
    names = [("names", language, word) for language, word in row.get("names", {}).items()]
    return names + [("synonyms", language, word) for language, words in row.get("synonyms", {}).items() for word in words]


def _check_type_word(row, origins, register):
    """Check a row with a type, except what needs the ids of the words: its links and its row of types.jsonl.

    `register` is the content of sources.json.
    """
    optional = ("id", "names", "synonyms", "references", "source", "name_evidence")
    check_fields(row, "key", "origins", "type", optional=optional)
    given = row["origins"]
    _require(type(given) is list and given and len(set(given)) == len(given), "origins 必須是清單，至少一項且不重複")
    unknown = [origin for origin in given if origin not in origins]
    _require(not unknown, f"origins 有不存在的文化來源：{unknown}")
    _require(type(row["type"]) is dict, "type 必須是 JSON 物件")

    def check_pages(references):
        basis = {"origin_language": "en", "references": references, "origin_language_note": None}
        check_basis(basis, register.get("books", {}))

    for language, listed in row.get("synonyms", {}).items():
        _require(type(listed) is list, f"synonyms 的 {language} 必須是清單")
    words = _words(row)
    for field, language, word in words:
        _require(language in lexicon.NAME_LANGUAGES, f"{field} 語言代碼不合法：{language}")
        check_text(word)
    source = row.get("source", PAGE_SOURCE)
    _require(type(source) is str and source in register["sources"], f"source 沒有登記在 sources.json：{source}")
    for language in {language for _, language, _ in words}:
        priority = register["priority"].get(f"names.{language}")
        is_ranked = source in (priority or []) or (priority is None and language not in LANGUAGES)
        _require(is_ranked, f"source {source} 在 sources.json 沒有 {language} 名稱的優先順序")
    check_pages(row.get("references", []))
    _require(row.get("references") or not words, "有 names 或 synonyms，但缺少 references")
    given_words = {(language, word) for _, language, word in words}
    for evidence in row.get("name_evidence", []):
        check_fields(evidence, "language", "value", "verdict", "references")
        name, verdict = evidence["value"], evidence["verdict"]
        _require((evidence["language"], name) in given_words, f"name_evidence 的 {name} 不是這一行的名稱")
        _require(verdict in ("supported", "unsettled"), f"name_evidence 的 verdict 不合法：{verdict}")
        check_pages(evidence["references"])
        _require(evidence["references"] or verdict == "unsettled", "name_evidence 缺少 references")
    judged = [(evidence["language"], normalise(evidence["value"])) for evidence in row.get("name_evidence", [])]
    _require(len(set(judged)) == len(judged), "name_evidence 對同一個名稱有兩項")


def _add_types(typed, tables, ids, origins, places):
    """Add what the rows `typed` say to `tables`, {file: its rows}.

    `ids` is {key: id} of every word and row; a new word has its rows already, but no
    names. Return whether each row changed anything, and what to tell the user.
    """
    books = _read_json(places.inputs / "sources.json").get("books", {})
    selection = {row["id"]: row for row in tables["selection.jsonl"] if row["id"]}
    decisions = {row["key"]: row for row in tables["decisions.jsonl"]}
    types = {row["id"]: row for row in tables[TYPES]}
    with_type = {entry_id for entry_id in types if selection.get(entry_id, {}).get("status") == "selected"}
    with_type |= {entry_id for _, _, entry_id, _ in typed}
    present = cached(lambda: _previous_dataset(places.out)[0])

    def successor(entry_id):
        return selection.get(entry_id, {}).get("merged_into") or entry_id

    def resolve(name):
        entry_id = successor(name if name in selection else ids.get(name))
        _require(entry_id in selection, f"連結的 {name} 不是編號、詞的 key 或這個檔案的 key")
        _require(entry_id in with_type, f"連結的 {name} 沒有角色典型紀錄")
        return entry_id

    def links(entry_id, field):
        ids = [successor(link["value"]) for link in types.get(entry_id, {}).get(field, [])]
        return [{"value": linked} for linked in ids if linked in with_type]

    linked_types = {entry_id: {field: links(entry_id, field) for field in LINKS} for entry_id in with_type}
    changes, notes = [], []
    for number, row, entry_id, is_new in typed:
        with _naming_row(number, row["key"]):
            key = selection[entry_id]["key"]
            _require(key in decisions, f"{entry_id} 沒有分類")
            content = _type_row(entry_id, row["type"], resolve)
            check_type_row(content, selection.keys(), books)
            is_changed = entry_id not in types
            if is_changed:
                linked_types[entry_id] = content
                _check_links(linked_types, selection)
                types[entry_id] = content
                tables[TYPES].append(content)
            elif types[entry_id] != content:
                notes.append(f"{entry_id} 已有角色典型紀錄，檔案中不同的內容沒有儲存")

            is_changed |= _add_origins(decisions[key], [origins[origin] for origin in row["origins"]])
            has_words, refused = _add_names(row, entry_id, key, tables["design-words.jsonl"], None if is_new else present)
            notes += [f"{entry_id} 已有 {language} 名稱，沒有儲存：{word}" for language, word in refused]
            is_changed |= has_words
            is_changed |= _add_evidence(row, entry_id, refused, tables[EVIDENCE])
        changes.append(is_changed)
    return changes, notes


def _check_links(linked_types, selection):
    """Check the links as the loaded dataset does, and name the words by their keys."""
    try:
        _check_type_links(linked_types)
    except ValueError as error:
        reason = re.sub(r"ek-\d+", lambda match: f"{selection[match[0]]['key']}（{match[0]}）", str(error))
        raise ValueError(f"連結不合法：{reason}") from error


def _type_row(entry_id, content, resolve):
    """Return the row of types.jsonl, with the ids of the linked types and the hashes of the checks."""

    def part(field, given, language=None):
        return {**given, "check": _hashed(given["check"], lambda: type_hash(entry_id, field, language, given))}

    def text(field, parts):
        return {language: given and part(field, given, language) for language, given in parts.items()}

    check_fields(content, *MARKS, *TYPE_TEXTS, "looks", *LINKS)
    for field in (*MARKS, "looks", *LINKS):
        _require(type(content[field]) is list, f"{field} 必須是清單")
    return {
        "id": entry_id,
        **{field: [part(field, given) for given in content[field]] for field in MARKS},
        **{field: text(field, content[field]) for field in TYPE_TEXTS},
        "looks": [text("looks", look) for look in content["looks"]],
        **{
            field: [part(field, {**given, "value": resolve(given["value"])}) for given in content[field]]
            for field in LINKS
        },
    }


def _hashed(check, digest):
    """Return the check of a value with the hash that `digest` returns, or None when there is no check."""
    if check is None:
        return None
    check_fields(check, "result", "independent", "reason")
    return {"hash": digest(), **check}


def _add_origins(decision, places):
    """Add the missing `places` to the secondary categories and return whether there were any."""
    present = decision.get("secondary_categories", [])
    missing = [place for place in places if place not in (decision["subcategory"], *present)]
    if missing:
        decision["secondary_categories"] = sorted([*present, *missing])
        if len(decision["secondary_categories"]) > 2 and not decision.get("exception_reason"):
            decision["exception_reason"] = ORIGIN_REASON
    return bool(missing)


def _add_names(row, entry_id, key, stored, present):
    """Add the names and synonyms that the word lacks to its row of design-words.jsonl, whose rows are `stored`.

    `present` returns the present dataset, which has the names from every source; it is
    None for a new word. Return whether any was added, and the (language, name) of each
    name in whose place the word has another one.
    """
    held = next((other for other in stored if other["key"] == key), None)
    word = held or {"key": key}
    _require("left_out" not in word, f"design-words.jsonl 說明了為何不用 {key} 的名稱：{word.get('left_out')}")
    is_changed, refused = False, []
    for field, language, text in _words(row):
        names, synonyms = word.setdefault("names", {}), word.setdefault("synonyms", {})
        name = names.get(language)
        known = [name, *synonyms.get(language, [])]
        if present and not _is_among(text, known):
            dataset = present()
            _require(dataset, f"沒有能讀取的資料集，不知道 {entry_id} 已有哪些名稱；請先執行 {COMMAND} rebuild")
            if entry_id in dataset.entries:  # a word imported with --no-rebuild is not there yet
                entry = dataset.entries[entry_id]
                name = entry["names"].get(language) or name
                known += [name, *entry["synonyms"].get(language, [])]
        if _is_among(text, known):
            continue
        if field == "names" and name:
            refused.append((language, text))
            continue
        pages = row["references"]
        page = next((page for page in pages if page["language"].partition("-")[0] == language), pages[0])
        value = {"value": text.strip(), "source": row.get("source", PAGE_SOURCE), "url": page["url"]}
        if field == "names":
            names[language] = value
        else:
            synonyms.setdefault(language, []).append(value)
        is_changed = True
    for field in ("names", "synonyms"):
        if not word.get(field):
            word.pop(field, None)
    if is_changed and not held:
        stored.append(word)
    return is_changed, refused


def _is_among(text, values):
    return normalise(text) in {normalise(value["value"]) for value in values if value}


def _add_evidence(row, entry_id, refused, stored):
    """Add the evidence for the names that the word has now and return whether any is new."""
    known = {(other["id"], other["language"], normalise(other["value"])) for other in stored}
    new = [
        {"id": entry_id, **evidence} for evidence in row.get("name_evidence", [])
        if (entry_id, evidence["language"], normalise(evidence["value"])) not in known
        and (evidence["language"], evidence["value"]) not in refused
    ]
    stored += new
    return bool(new)


def _rebuild(arguments, places):
    with _staged(places.inputs) as stage:
        _step("讀取來源")
        claims = read_claims(places.inputs, places.cache)
        _step("讀取先前的資料集")
        previous, problem = _previous_dataset(places.out)
        _step("合併、檢查並寫入資料集")
        result = build(stage, claims, places.out)
        if _is_incomplete(result):
            print("檢查未通過，資料集沒有變更")
            _print_incomplete(result)
            return 1
        waiting = len(_review_items(stage, result, claims))
    present = load(places.out)
    if problem:
        print(problem)
    entry_changes = _changes_text(previous.entries if previous else {}, present.entries)
    record_changes = _changes_text(previous.records if previous else {}, present.records)
    type_changes = _changes_text(previous.types if previous else {}, present.types)
    print(f"資料集已重建，共 {len(present.entries)} 筆：{entry_changes}；紀錄{record_changes}；角色典型{type_changes}")
    print(f"需要你決定：{waiting} 項" + (f"，查看：{COMMAND} review" if waiting else ""))
    return 0


def _changes_text(before, after):
    changed = sum(after[name] != before[name] for name in after.keys() & before.keys())
    added, removed = len(after.keys() - before.keys()), len(before.keys() - after.keys())
    return f"新增 {added} 筆、變更 {changed} 筆、移除 {removed} 筆"


def _review(arguments, places):
    with _staged(places.inputs) as stage:
        claims = read_claims(places.inputs, places.cache)
        result, _ = _merge(stage, claims)
        items = _review_items(stage, result, claims)
    counts = Counter(item["kind"] for item in items)
    items = [item for item in items if arguments.kind in (None, item["kind"])]
    if arguments.json:
        counts = {kind: counts[kind] for kind in KINDS}
        print(_json({"schema_version": SCHEMA_VERSION, "total": len(items), "counts": counts, "items": items}))
    elif not items:
        print("沒有需要你決定的項目")
    else:
        for kind, title in KINDS.items():
            lines = [_item_text(item) for item in items if item["kind"] == kind]
            if lines:
                print(f"{title}：{len(lines)} 項", *lines, sep="\n")
    return 0


def _correct(arguments, places):
    if arguments.file is not None:
        return _correct_from_file(arguments, places)
    if arguments.field in RECORD_FIELDS:
        return _correct_record(arguments, places)
    field, language = arguments.field, arguments.language
    _check_slot(field, language)
    with _staged(places.inputs) as stage:
        claims = read_claims(places.inputs, places.cache)
        before, dropped = _merge(stage, claims)
        path = stage / "corrections.jsonl"
        stored = read_rows(path)
        entry = _find(before.entries, arguments.name, required=not arguments.undo)
        # An orphaned correction is withdrawn by the id it holds.
        entry_id = entry["id"] if entry else arguments.name
        rows, slots = _corrected_rows(arguments, stored, entry_id, entry)
        _write_rows(path, sorted(rows, key=_json))
        after, dropped_later = _merge(stage, claims)
        dropped += dropped_later
        _check_confirmed_stay(before, after, arguments.by)
        changed = next((item for item in after.entries if item["id"] == entry_id), None)
        if entry and entry == changed and not arguments.undo:
            already_stored = sorted(map(_json, rows)) == sorted(map(_json, stored))
            if already_stored:
                print("這項修正先前已經儲存")
                return 0
            raise Refused("修正後的內容和現在相同")
        _replace_files(_stored_files(stage, places.inputs, "corrections.jsonl", dropped))
    for slot in slots:
        print(" ".join([entry_id, *filter(None, slot)]))
        print(f"  舊：{_values_text(entry, *slot)}\n  新：{_values_text(changed, *slot)}")
    _print_dropped(dropped)
    print(f"{'已撤回修正' if arguments.undo else '已儲存修正'}，重建後生效：{COMMAND} rebuild")
    return 0


def _correct_record(arguments, places):
    slot = field, language = arguments.field, arguments.language
    _check_record_slot(field, language, arguments.by)
    with _staged(places.inputs) as stage:
        claims = read_claims(places.inputs, places.cache)
        before, dropped = _merge(stage, claims)
        path = stage / RECORD_CORRECTIONS
        stored = read_rows(path, optional=True)
        entry = _find(before.entries, arguments.name, required=not arguments.undo)
        entry_id = entry["id"] if entry else arguments.name
        old = _record_values(_records(before).get(entry_id), *slot)
        place = entry_id, record_slot_of(*slot)
        rows = [row for row in stored if (row["id"], record_slot_of(*_slot(row))) != place]
        if not arguments.undo:
            content = _corrected_record_value(arguments, old)
            rows.append({"id": entry_id, "field": field, "language": language, "value": content})
        elif len(rows) == len(stored):
            raise Refused(f"沒有儲存 {entry_id} 這個欄位的修正")
        if sorted(map(_json, rows)) == sorted(map(_json, stored)):
            print("這項修正先前已經儲存")
            return 0
        _write_rows(path, sorted(rows, key=_json))
        after, dropped_later = _merge(stage, claims)
        dropped += dropped_later
        new = _record_values(_records(after).get(entry_id), *slot)
        if new == old and not arguments.undo:
            raise Refused("修正後的內容和現在相同")
        _replace_files(_stored_files(stage, places.inputs, RECORD_CORRECTIONS, dropped))
    print(" ".join([entry_id, *filter(None, slot)]))
    print(f"  舊：{_record_text(old)}\n  新：{_record_text(new)}")
    _print_dropped(dropped)
    print(f"{'已撤回修正' if arguments.undo else '已儲存修正'}，重建後生效：{COMMAND} rebuild")
    return 0


def _corrected_record_value(arguments, values):
    """Return the whole new value of a record field that now has these `values`."""
    field = arguments.field
    if field not in RECORD_LISTS:
        if arguments.set is None:
            raise Refused(f"{field} 只能用 --set 修正")
        return arguments.set
    if arguments.empty:
        return []
    if field in STRUCTURED_LISTS:
        raise Refused(f"{field} 的項目有好幾個部分，指令只能用 --empty；其他修正要寫入 {RECORD_CORRECTIONS}")
    if arguments.set is not None:
        raise Refused(f"{field} 是清單，要用 --add、--remove 或 --empty 修正")
    present = [item for value in values for item in _items(value)]
    changed = arguments.remove if arguments.add is None else arguments.add
    kept = [item for item in present if normalise(item) != normalise(changed)]
    if arguments.add is not None:
        return [*kept, changed]
    if kept == present:
        raise Refused(f"清單中沒有這個項目：{changed}")
    return kept


def _corrected_rows(arguments, stored, entry_id, entry):
    """Return all corrections after the change, and the (field, language) it concerns."""
    field, language = arguments.field, arguments.language
    slots = [(field, language)]
    if arguments.undo:
        if field == "subcategory":
            slots.insert(0, ("category", None))
        rows = [row for row in stored if row["id"] != entry_id or _slot(row) not in slots]
        if len(rows) == len(stored):
            raise Refused(f"沒有儲存 {entry_id} 這個欄位的修正")
        _check_may_replace(_slots_of_user(row for row in stored if row not in rows), arguments.by)
        return rows, slots

    [change] = [name for name in ("set", "add", "remove", "empty") if getattr(arguments, name) not in (None, False)]
    content = None if change == "empty" else getattr(arguments, change)
    if content == "":
        raise Refused("內容是空白；要清空欄位請用 --empty")
    if field == "usage_count" and content is not None:
        if not (content.isascii() and content.isdigit()):
            raise Refused(f"使用次數必須是整數：{content}")
        content = int(content)
    if change == "remove" and field in LIST_FIELDS:
        _check_present(entry, field, language, content)

    stored_as = change if change in ("add", "remove") else "value"
    facts = {"id": entry_id, "field": field, "language": language, "by": arguments.by}
    new = [{**facts, stored_as: content}]
    if field == "subcategory" and content is not None:
        main_category = content.partition("/")[0]
        if [value["value"] for value in _values(entry, "category", None)] != [main_category]:
            slots.insert(0, ("category", None))
            new.append({**facts, "field": "category", "value": main_category})
    return _without_replaced(stored, new, arguments.by) + new, slots


def _without_replaced(stored, new, by):
    """Return the stored corrections that stay beside the `new` ones.

    A new value, or null for a list, replaces every correction of its field; an
    item replaces only that of the same item.
    """

    def item(row):
        return row["id"], *_slot(row), normalise(str(row.get("add", row.get("remove"))))

    fields = {(row["id"], *_slot(row)) for row in new if "value" in row}
    items = {item(row) for row in new if "value" not in row}
    kept, replaced = [], []
    for row in stored:
        is_replaced = (row["id"], *_slot(row)) in fields or ("value" not in row and item(row) in items)
        (replaced if is_replaced else kept).append(row)
    _check_may_replace(_slots_of_user(replaced), by)
    return kept


def _slots_of_user(rows):
    return {(row["id"], *_slot(row)) for row in rows if row.get("by") == "user"}


def _check_confirmed_stay(before, after, by):
    """Refuse a change by the AI after which a value that the user confirmed is gone or different."""

    def confirmed(result):
        return {
            (entry["id"], field, language, _json(value))
            for entry in result.entries
            for field, language in _slots()
            for value in _values(entry, field, language)
            if value["confirmed_by"] == "user"
        }

    _check_may_replace({row[:3] for row in confirmed(before) - confirmed(after)}, by)


def _check_may_replace(slots_of_user, by):
    if by == "ai" and slots_of_user:
        names = sorted(" ".join(filter(None, slot)) for slot in slots_of_user)
        raise Refused(f"下列內容有使用者的修正或確認，AI 不能取代或撤回：{'、'.join(names)}")


def _check_present(entry, field, language, item):
    if normalise(str(item)) not in {normalise(str(value["value"])) for value in _values(entry, field, language)}:
        raise Refused(f"{entry['id']} 的清單中沒有這個項目：{item}")


def _correct_from_file(arguments, places):
    by = arguments.by
    with _staged(places.inputs) as stage:
        claims = read_claims(places.inputs, places.cache)
        path = stage / "corrections.jsonl"
        stored = read_rows(path)
        known = {json.dumps(row, sort_keys=True) for row in stored}
        rows, record_rows = [], []
        for row in read_rows(Path(arguments.file)):
            if row.get("by", by) != by:
                raise Refused(f"{row['id']} 的修正在檔案中寫明不是由{CONFIRMERS[by]}決定")
            if row["field"] in RECORD_FIELDS:
                _check_record_slot(*_slot(row), by)
                field, language = _slot(row)
                record_rows.append({"id": row["id"], "field": field, "language": language, "value": row["value"]})
                continue
            facts = {"id": row["id"], "field": row["field"], "language": row.get("language"), "by": by}
            facts.update((name, row[name]) for name in CHANGES if name in row)
            rows.append(facts)
        # Every row decides what is replaced, or a stored item would go with the list that the file empties.
        kept = _without_replaced(stored, rows, by)
        new = [row for row in rows if json.dumps(row, sort_keys=True) not in known]
        new_records = _add_record_corrections(stage / RECORD_CORRECTIONS, record_rows)

        dropped = []
        if by == "ai":
            # The entries that the user confirmed as they are; another one may not have a name without the file.
            ids = {row["id"] for row in read_rows(stage / "confirmations.jsonl") if row["confirmed_by"] == "user"}
            present = [row for row in stored if row["id"] in ids]
            _write_rows(path, present + [row for row in kept + rows if row["id"] not in ids])
            before, dropped = _merge(stage, claims)

        # First without the new removals: one that names nothing in the list would have no effect unnoticed.
        removals = [row for row in new if "remove" in row]
        _write_rows(path, sorted(kept + [row for row in rows if row not in removals], key=_json))
        result, dropped_later = _merge(stage, claims)
        dropped += dropped_later
        entries = {entry["id"]: entry for entry in result.entries}
        unknown = sorted({row["id"] for row in new + new_records} - entries.keys())
        if unknown:
            raise Refused(f"找不到這些詞彙：{'、'.join(unknown)}（檔案中只接受編號）")
        for row in removals:
            _check_slot(*_slot(row))
            _check_present(entries[row["id"]], *_slot(row), row["remove"])
        if removals:
            _write_rows(path, sorted(kept + rows, key=_json))
            result, dropped_later = _merge(stage, claims)
            dropped += dropped_later
        if by == "ai":
            _check_confirmed_stay(before, result, by)
        files = _stored_files(stage, places.inputs, "corrections.jsonl", dropped)
        if new_records:
            files.update(_stored_files(stage, places.inputs, RECORD_CORRECTIONS, []))
        _replace_files(files)
    _print_dropped(dropped)
    print(f"已儲存 {len(new) + len(new_records)} 項修正（{CONFIRMERS[by]}），重建後生效：{COMMAND} rebuild")
    _print_incomplete(result)
    return 0


def _add_record_corrections(path, rows):
    """Put `rows` in place of the stored corrections of the same values, and return those that are new."""
    stored = read_rows(path, optional=True)
    replaced = {(row["id"], record_slot_of(*_slot(row))) for row in rows}
    kept = [row for row in stored if (row["id"], record_slot_of(*_slot(row))) not in replaced]
    new = [row for row in rows if row not in stored]
    if new:
        _write_rows(path, sorted(kept + rows, key=_json))
    return new


def _drop(arguments, places):
    with _staged(places.inputs) as stage:
        claims = read_claims(places.inputs, places.cache)
        path = stage / "dropped-claims.jsonl"
        stored = {dropped_id(row): row for row in read_rows(path)}
        # Only the known fields are copied, so that a text beside them is not stored.
        given = [
            {name: row[name] for name in DROP_FIELDS if name in row} for row in read_rows(Path(arguments.file))
        ]
        given = {dropped_id(row): row for row in given}
        if arguments.undo:
            _refuse_drops("先前沒有儲存", [row for name, row in given.items() if name not in stored])
            rows = {name: row for name, row in stored.items() if name not in given}
        else:
            rows = {**stored, **given}
        _write_rows(path, sorted(rows.values(), key=_json))
        result, dropped = _merge(stage, claims)
        if not arguments.undo:
            _refuse_drops("來源沒有這些內容", [row for row in result.unmatched_drops if dropped_id(row) in given])
        _replace_files(_stored_files(stage, places.inputs, "dropped-claims.jsonl", dropped))
    _print_dropped(dropped)
    print(f"已{'撤回' if arguments.undo else '儲存'} {len(given)} 項捨棄項目，重建後生效：{COMMAND} rebuild")
    _print_incomplete(result)
    return 0


def _refuse_drops(reason, rows):
    if rows:
        raise Refused("\n".join([f"{reason}：", *map(_drop_text, rows)]))


def _confirm(arguments, places):
    by = arguments.by
    with _staged(places.inputs) as stage:
        claims = read_claims(places.inputs, places.cache)
        before, dropped = _merge(stage, claims)
        path = stage / "confirmations.jsonl"
        stored = read_rows(path)
        if arguments.file is not None:
            targets = _targets_of_file(arguments.file, before.entries)
        elif arguments.field is not None:
            targets = _target_value(arguments, _find(before.entries, arguments.name))
        elif arguments.usage_counts:
            targets = _target_counts(arguments, before, stored, places.out)
        else:
            targets = _target_entry(arguments, _find(before.entries, arguments.name))
        if targets is None:
            return 0

        rows = {(row["id"], *_slot(row), row["hash"], row["confirmed_by"]): row for row in stored}
        new = []
        for entry_id, field, language, digest in dict.fromkeys(targets):
            # What the user confirmed stays confirmed by the user.
            if not any((entry_id, field, language, digest, name) in rows for name in {by, "user"}):
                facts = {"id": entry_id, "field": field, "language": language, "hash": digest, "confirmed_by": by}
                new.append(facts)
        if new or dropped:
            _write_rows(path, sorted([*rows.values(), *new], key=_json))
            build_result = _build_aside(stage, claims)
            _replace_files(_stored_files(stage, places.inputs, "confirmations.jsonl", []))
            _print_dropped(dropped)
            print(f"已儲存 {len(new)} 項確認（{CONFIRMERS[by]}），重建後生效：{COMMAND} rebuild")
            _print_incomplete(build_result)
        else:
            print("這些內容先前已經確認")
    return 0


def _remove_source(arguments, places):
    source = arguments.source
    with _staged(places.inputs) as stage:
        claims = read_claims(places.inputs, places.cache)
        register = _read_json(stage / "sources.json")
        if source in register.get("removed", []):
            raise Refused(f"{source} 先前已經移除")
        if source == OWN_SOURCE:
            raise Refused(f"{source} 是本專案自己的內容，包括你的修正，不能移除")
        if source not in register["sources"]:
            raise Refused(f"沒有這個來源：{source}。現有的來源：{'、'.join(register['sources'])}")
        before, dropped = _merge(stage, claims)
        name = register["sources"][source]["name"]
        _write_register_without(source, register, stage)
        if source == STYLEBOOK_SOURCE:
            (stage / "stylebook.jsonl").unlink(missing_ok=True)
        # Another list may now have the highest count of a tag, so the claims are read again. Those of
        # the removed source only tell which entries it named.
        remaining_claims = read_claims(stage, places.cache)
        after, dropped_later = _merge(stage, remaining_claims + [claim for claim in claims if claim["source"] == source])
        dropped += dropped_later
        _retire(stage, set(after.newly_retired), f"no name left after {source} was removed")

        remaining = [name for name, facts in register["sources"].items() if source in facts["derived_from"]]
        lost = _contents(before.entries) - _contents(after.entries)
        gone = {entry["id"] for entry in before.entries} - {entry["id"] for entry in after.entries}
        lost_values = _record_contents(before) - _record_contents(after)
        gone_records = _records(before).keys() - _records(after).keys()
        uncategorised = set(after.uncategorised) - set(before.uncategorised)
        print(f"移除來源 {source}（{name}）{'' if arguments.apply else '的預覽'}")
        print(f"消失的內容：{len(lost)} 項")
        print(f"消失的詞彙：{len(gone)} 筆")
        print(f"失去分類的詞彙：{len(uncategorised)} 筆")
        if lost_values:
            print(f"消失的紀錄內容：{len(lost_values)} 項")
            print(f"消失的紀錄：{len(gone_records)} 筆")
        print(f"由它衍生、仍會保留的來源：{'、'.join(remaining) or '（沒有）'}")
        if source == WIKI_SOURCE:
            print("本機的 Danbooru wiki 檔案也會刪除")
        if source == COUNT_SOURCE:
            print("移除後不能再收錄新詞彙或記錄判斷，因為候選詞取自這個來源；沒有分類的詞彙要用 correct 指定分類")
        if not arguments.apply:
            if _is_incomplete(after):
                print("移除後要先處理下列項目，資料集才會更新：")
                _print_incomplete(after)
            print("目前沒有變更任何資料。要移除嗎？需要你回答「是」才會執行；先前的版本仍可從 Git 取回")
            print(f"使用者同意後執行：{COMMAND} remove-source {source} --apply")
            return 0

        files = _stored_files(stage, places.inputs, "sources.json", dropped)
        files.update(_stored_files(stage, places.inputs, "selection.jsonl", []))
        if source == WIKI_SOURCE:
            files[places.local_wiki] = None
        if source == STYLEBOOK_SOURCE:
            files[places.inputs / "stylebook.jsonl"] = None
        # The retired ids are stored, so the claims of the removed source are no longer needed.
        result = _replace_files(files, then=lambda: build(stage, remaining_claims, places.out))
    _print_dropped(dropped)
    if _is_incomplete(result):
        print(f"已從輸入資料移除來源，但資料集尚未更新，仍含有 {source} 的內容。完成下列項目後再重建：{COMMAND} rebuild")
        _print_incomplete(result)
    else:
        print("已移除來源，並更新資料集")
    return 0


# Merging


@contextmanager
def _staged(inputs):
    """Yield a copy of the inputs folder, with an empty file for decisions nobody has made yet."""
    with tempfile.TemporaryDirectory() as folder:
        stage = Path(shutil.copytree(inputs, Path(folder, "inputs")))
        (stage / "records").mkdir(exist_ok=True)
        for name in OPTIONAL_FILES:
            (stage / name).touch()
        try:
            yield stage
        except FileNotFoundError as error:
            missing = Path(error.filename)
            if missing.parent != stage:
                raise
            raise Refused(f"缺少檔案：{inputs / missing.name}") from error


def _build_aside(stage, claims):
    """Return the Build without touching the dataset."""
    with tempfile.TemporaryDirectory() as folder:
        return build(stage, claims, Path(folder, "data"))


def _merge(stage, claims):
    """Return the Build and the confirmations dropped from `stage` because the build refuses them.

    The build refuses what the AI confirmed outside the core. Without any
    confirmations it succeeds and tells which entries those are.
    """
    try:
        return _build_aside(stage, claims), []
    except BuildError:
        path = stage / "confirmations.jsonl"
        rows = read_rows(path)
        _write_rows(path, [])
        bare = _build_aside(stage, claims)
        outside = {entry["id"] for entry in bare.entries} - bare.core
        dropped = [row for row in rows if row.get("confirmed_by") == "ai" and row["id"] in outside]
        _write_rows(path, [row for row in rows if row not in dropped])
        return _build_aside(stage, claims), dropped


def _previous_dataset(out):
    """Return the present dataset, or None and why there is none to compare with."""
    if not out.exists():
        return None, "沒有先前的資料集，全部算作新增"
    try:
        return load(out), None
    except DatasetError as error:
        return None, f"先前的資料集無法讀取（{error}），全部算作新增"


def _is_incomplete(result):
    return bool(result.unconfirmed_core or result.unverified_required or result.uncategorised)


def _slot(row):
    return row["field"], row.get("language")


def _slots():
    """Return every (field, language) of an entry that can be corrected."""
    plain = [(field, None) for field in CATEGORY_FIELDS + TAG_FIELDS]
    return plain + [(field, language) for field in TEXT_FIELDS for language in text_languages(field)]


def _check_slot(field, language):
    if (field, language) in _slots():
        return
    fields = list(dict.fromkeys(name for name, _ in _slots()))
    if field not in fields:
        raise Refused(
            f"沒有這個欄位：{field}。可用的欄位：{'、'.join(fields)}；"
            f"紀錄的欄位，只能用 correct 修正：{'、'.join(RECORD_FIELDS)}"
        )
    raise Refused(f"{field} {'需要' if field in TEXT_FIELDS else '不能有'} --language")


def _check_record_slot(field, language, by):
    if record_slot_of(field, language) is None:
        if field == "original_name":
            raise Refused(f"{field} 需要 --language，而且是中文、日文、英文以外的語言代碼，例如 ko")
        if language is not None and field == "readings":
            languages = "、".join(slot[1] for slot in RECORD_SLOTS if slot[0] == field)
            raise Refused(f"{field} 的語言代碼只能是：{languages}")
        raise Refused(f"{field} {'不能有' if (field, None) in RECORD_SLOTS else '需要'} --language")
    if by != "user":
        raise Refused(
            f"{field} 是紀錄的內容，只有使用者能修正或撤回；AI 查到的內容要寫入 records/research.jsonl，再另外檢查"
        )


def _records(result):
    """Return every record of the Build by id."""
    return {record["id"]: record for records in result.records.values() for record in records}


def _record_values(record, field, language):
    """Return the record values of a field as a list: one for each item of LISTS, else one or none.

    An entry has one original name, which is returned whatever the `language`.
    """
    content = (record or {}).get(field)
    if field == "readings":
        return [reading for reading in content or [] if reading["language"] == language]
    if language and field != "original_name":
        content = (content or {}).get(language)
    if (field, language) in LISTS:
        return content or []
    return [content] if content else []


def _items(value):
    content = value["value"]
    return [item if type(item) is str else _json(item) for item in (content if type(content) is list else [content])]


def _values(entry, field, language):
    """Return the values of a field as a list, whether it holds one or several."""
    content = entry[field].get(language) if language else entry[field]
    return (content or []) if field in LIST_FIELDS else [content] if content else []


def _find(entries, name, required=True):
    """Return the entry with this id or exact Danbooru tag."""
    for entry in entries:
        tag = entry["danbooru_tag"]
        if entry["id"] == name or (tag and normalise(tag["value"]) == normalise(name)):
            return entry
    if required:
        raise Refused(f"找不到這筆詞彙：{name}（只接受編號或 Danbooru 標籤）")
    return None


# What to review


def _review_items(stage, result, claims):
    selection = read_rows(stage / "selection.jsonl")
    keys = {row["id"]: row["key"] for row in selection if row["id"]}
    entries = {entry["id"]: entry for entry in result.entries}
    decisions = {normalise(row["key"]): row for row in read_rows(stage / "decisions.jsonl")}
    excluded = {normalise(row["tag"]) for row in read_rows(stage / "exclusions.jsonl")}
    held = {normalise(row["tag"]): row["tag"] for row in read_rows(stage / "held.jsonl")}
    held = {form: tag for form, tag in held.items() if form not in excluded}
    unusable = excluded | held.keys()
    dropped = {dropped_id(row) for row in read_rows(stage / "dropped-claims.jsonl")}
    claimed = {}
    for claim in claims:
        if normalise(str(claim["value"])) not in unusable:
            claimed.setdefault((normalise(claim["key"]), *_slot(claim)), []).append(claim)

    def candidates(entry_id, field, language, chosen):
        if field in LIST_FIELDS:
            return []
        shown = ("value", "source", "article_url", "revision")
        return [
            {name: claim[name] for name in shown if claim.get(name) is not None}
            for claim in claimed.get((normalise(keys[entry_id]), field, language), [])
            if claim["source"] != chosen["source"] and claim_id(claim) not in dropped
        ]

    items = []
    for row in result.unconfirmed_core:
        entry, (field, language) = entries[row["id"]], _slot(row)
        items += [
            {
                "kind": "core", "id": entry["id"], "name": _name(entry), "field": field, "language": language,
                "value": value, "hash": value_hash(value),
                "candidates": candidates(entry["id"], field, language, value),
            }
            for value in _values(entry, field, language)
            if value["confirmed_by"] is None
        ]
    items += _unverified_items(stage, result, entries)
    for entry_id in result.uncategorised:
        entry, decision = entries[entry_id], decisions[normalise(keys[entry_id])]
        withdrawn = {
            "value": decision["subcategory"], "source": decision["source"],
            "derived_from": decision.get("derived_from", []),
        }
        facts = {name: entry[name] for name in ("names", "descriptions")}
        items.append({"kind": "category", "id": entry_id, "name": _name(entry), **facts, "candidates": [withdrawn]})
    for row in result.orphaned_corrections:
        items.append({"kind": "correction", "id": row["id"], "key": keys.get(row["id"]), "correction": row})
    items += [{"kind": "dropped", **row} for row in result.unmatched_drops]
    items += [
        {"kind": "quote", "id": row["id"], "name": _name(entries[row["id"]]), "quote": row}
        for row in result.left_off_quotes
    ]
    for left_off in result.left_off_paraphrases:
        row, reason = left_off["paraphrase"], LEFT_OFF[left_off["reason"]]
        if left_off["reason"] == "unsupported":
            reason = f"{reason}：{row['check']['reason']}"
        name = _name(entries[row["id"]])
        items.append({"kind": "paraphrase", "id": row["id"], "name": name, "reason": reason, "paraphrase": row})
    items += [{"kind": "held", "tag": held[form]} for form in sorted(held)]
    items += [
        {"kind": "candidate", "key": row["key"], "id": row["id"], "reason": row["reason"]}
        for row in sorted(selection, key=lambda row: normalise(row["key"]))
        if row["status"] == "review" and normalise(row["key"]) not in unusable
    ]
    return items


def _unverified_items(stage, result, entries):
    records = _records(result)
    research = {}
    for row in read_rows(stage / "records/research.jsonl", optional=True):
        research.setdefault((row["id"], *_slot(row)), []).append(row)
    checks = {}
    for row in read_rows(stage / "records/checks.jsonl", optional=True):
        checks.setdefault((row["id"], *_slot(row)), {})[row["hash"]] = row

    def reason(slot, value):
        if value is None:
            return "目前的紀錄沒有這項內容"
        if value["source"] != RESEARCH_SOURCE:
            origin = "由 AI 判斷" if value["origin"] == "ai" else f"取自 {value['source']}"
            return f"{origin}，還沒有查證"
        rows = research[slot]
        if slot[1:] in LISTS:
            rows = [row for row in rows if row["value"] == value["value"]]
        checked = checks.get(slot, {})
        check = checked.get(research_hash(rows[0]))
        if check is None:
            # The checks of several items stand side by side, so another one's tells nothing.
            is_stale = checked and slot[1:] not in LISTS
            return "內容或來源在檢查後已改變，要重新檢查" if is_stale else "還沒有對照來源檢查"
        if check["result"] != "supported":
            return f"檢查結果是 {check['result']}：{check['reason']}"
        if slot[1] == "original_name":
            return "可用的來源中，沒有以該語言寫成的頁面"
        return "獨立來源不足：至少要兩個網站、兩種語言，並包含來源地的語言，或註明沒有的原因"

    items = []
    for row in result.unverified_required:
        slot = row["id"], *_slot(row)
        values = [value for value in _record_values(records.get(row["id"]), *slot[1:]) if not value["verified_by"]]
        items += [
            {
                "kind": "record", "id": row["id"], "name": _name(entries[row["id"]]), "field": row["field"],
                "language": row["language"], "value": value and value["value"], "source": value and value["source"],
                "reason": reason(slot, value),
            }
            for value in values or [None]
        ]
    return items


# What to confirm: (id, field, language, hash) of each value, or None if nothing is to be stored


def _targets_of_file(file, entries):
    present = {
        (entry["id"], field, language, value_hash(value))
        for entry in entries
        for field, language in _slots()
        for value in _values(entry, field, language)
    }
    targets = [(row["id"], *_slot(row), row["hash"]) for row in read_rows(Path(file))]
    stale = [" ".join(filter(None, target[:3])) for target in targets if target not in present]
    if stale:
        raise Refused("下列內容在檢查後已改變，或不存在：\n" + "\n".join(stale))
    return targets


def _target_value(arguments, entry):
    field, language = arguments.field, arguments.language
    if field in RECORD_FIELDS:
        raise Refused(f"{field} 是紀錄的內容，不能用 confirm 確認；使用者可以用 correct 修正，也可以重述現在的內容")
    _check_slot(field, language)
    values = _values(entry, field, language)
    if arguments.hash is None and arguments.value is None:
        print(f"{_title(entry)} {field} {language or ''}".rstrip() + ("" if values else f"：{NO_DATA}"))
        for value in values:
            print(f"  {_value_text(value)}{_confirmed_text(value)}\n    --hash {value_hash(value)}")
        print("沒有儲存任何變更。檢查後加上 --hash 或 --value 再執行一次")
        return None
    for value in values:
        if arguments.hash == value_hash(value) or arguments.value == str(value["value"]):
            return [(entry["id"], field, language, value_hash(value))]
    now = "、".join(map(_value_text, values)) or NO_DATA
    raise Refused(f"內容在檢查後已改變，或不存在。現在是：{now}")


def _target_entry(arguments, entry):
    pending = [
        (entry["id"], field, language, value)
        for field, language in _slots()
        for value in _values(entry, field, language)
        if value["confirmed_by"] is None or (value["confirmed_by"], arguments.by) == ("ai", "user")
    ]
    lines = [
        f"  {field} {language or ''}".rstrip() + f"：{_value_text(value)}{_confirmed_text(value)}"
        for _, field, language, value in pending
    ]
    return _reviewed_set(arguments, _title(entry), pending, lines)


def _target_counts(arguments, result, stored, out):
    """The counts that were confirmed once and have changed since; for the AI, those of the core."""
    once = {row["id"] for row in stored if row["field"] == "usage_count"}
    changed = [
        entry for entry in result.entries
        if entry["id"] in once and entry["usage_count"] and entry["usage_count"]["confirmed_by"] is None
    ]
    if arguments.by == "ai":
        outside = [entry["id"] for entry in changed if entry["id"] not in result.core]
        changed = [entry for entry in changed if entry["id"] in result.core]
        if outside:
            print(f"不在重點範圍，只能由使用者確認：{'、'.join(outside)}")
    previous, _ = _previous_dataset(out)
    old_entries = previous.entries if previous else {}
    lines = []
    for entry in changed:
        old = old_entries.get(entry["id"], {}).get("usage_count")
        lines.append(f"  {_title(entry)}：{old['value'] if old else '（舊值不明）'} → {entry['usage_count']['value']}")
    pending = [(entry["id"], "usage_count", None, entry["usage_count"]) for entry in changed]
    return _reviewed_set(arguments, "改變過的使用次數", pending, lines)


def _reviewed_set(arguments, title, pending, lines):
    """Return the values as targets if --hash is that of exactly this set; else show or refuse it."""
    targets = [(*slot, value_hash(value)) for *slot, value in pending]
    digest = hashlib.sha256(_json(targets).encode("utf-8")).hexdigest()
    if arguments.hash == digest:
        return targets
    if arguments.hash is not None:
        raise Refused(f"{title}：內容在檢查後已改變，請重新檢查")
    print(f"{title}：{len(targets)} 項待確認", *lines, sep="\n")
    if targets:
        print(f"沒有儲存任何變更。檢查後再執行一次，並加上：\n  --hash {digest}")
    return None


# Removing a source


def _write_register_without(source, register, stage):
    """Move `source` to the removed ones. Its files need no more fetching once its claims were read."""
    changed = {
        **register,
        "sources": {name: facts for name, facts in register["sources"].items() if name != source},
        "priority": {
            slot: [name for name in ranked if name != source] for slot, ranked in register["priority"].items()
        },
        "removed": sorted([*register.get("removed", []), source]),
        "snapshots": {name: files for name, files in register["snapshots"].items() if name != source},
    }
    text = json.dumps(changed, ensure_ascii=False, indent=2) + "\n"
    (stage / "sources.json").write_text(text, encoding="utf-8")


def _retire(stage, ids, reason):
    path = stage / "selection.jsonl"
    rows = [
        {**row, "status": "retired", "reason": reason} if row["id"] in ids else row for row in read_rows(path)
    ]
    # In the order of `pipeline.selection`: by key, the row that holds the id first.
    _write_rows(path, sorted(rows, key=lambda row: (normalise(row["key"]), row["id"] is None, row["id"] or "")))


def _contents(entries):
    """Return what the entries say. A name that becomes a synonym, or the reverse, is the same content."""
    return {
        (entry["id"], "names" if field == "synonyms" else field, language, normalise(str(value["value"])))
        for entry in entries
        for field, language in _slots()
        for value in _values(entry, field, language)
    }


def _record_contents(result):
    """Return what the records say, as `_contents` does for the entries."""
    return {
        (entry_id, field, language, _json(value["value"]))
        for entry_id, record in _records(result).items()
        for field, language in RECORD_SLOTS
        for value in _record_values(record, field, language)
    }


# Files


def _json(content):
    return json.dumps(content, ensure_ascii=False)


def _read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def _write_rows(path, rows):
    path.write_text("".join(_json(row) + "\n" for row in rows), encoding="utf-8")


def _stored_files(stage, inputs, name, dropped):
    """Return {path: content} of the file `name`, and of the confirmations if some were dropped."""
    names = [name, "confirmations.jsonl"] if dropped else [name]
    return {inputs / name: (stage / name).read_bytes() for name in names}


def _replace_files(files, then=lambda: None):
    """Put each content at its path, None removing the file, and return the result of `then`.

    If anything fails, every file is as it was. A process that is killed between
    two files leaves the first one changed; Git shows and restores it.
    """
    before = {path: path.read_bytes() if path.exists() else None for path in files}
    replaced = []
    try:
        for path, content in files.items():
            if content is not None:
                path.parent.mkdir(exist_ok=True)  # inputs/records/ is optional
                _part(path).write_bytes(content)
        for path, content in files.items():
            replaced.append(path)
            _put(path, content)
        return then()
    except BaseException:
        for path in replaced:
            if before[path] is not None:
                _part(path).write_bytes(before[path])
            _put(path, before[path])
        raise
    finally:
        for path in files:
            _part(path).unlink(missing_ok=True)


def _part(path):
    return path.with_name(path.name + ".part")


def _put(path, content):
    if content is None:
        path.unlink(missing_ok=True)
    else:
        _part(path).replace(path)


# Display


def _step(name):
    print(f"步驟：{name}", flush=True)


def _name(entry):
    return next(entry["names"][language]["value"] for language in name_languages(entry["names"]) if entry["names"][language])


def _title(entry):
    return f"{entry['id']} {_name(entry)}"


def _value_text(value):
    origin = {"source": value["source"], "ai": "AI 產生", "manual": "人工修正"}[value["origin"]]
    original = f"，原文：{value['original']}" if "original" in value else ""
    return f"{value['value']}（{origin}{original}）"


def _confirmed_text(value):
    return f"，已由{CONFIRMERS[value['confirmed_by']]}確認" if value["confirmed_by"] else ""


def _values_text(entry, field, language):
    return "、".join(map(_value_text, _values(entry, field, language))) or NO_DATA if entry else NO_DATA


def _record_text(values):
    """Return the text of the `_record_values` of one field."""
    if not values:
        return NO_DATA
    mark = {"ai": "已查證，AI 依來源核對", "user": "人工修正", None: "未查證"}
    return "、".join(f"{'、'.join(_items(value)) or '無'}（{mark[value['verified_by']]}）" for value in values)


def _item_text(item):
    kind = item["kind"]
    if kind == "held":
        return f"  {item['tag']}"
    if kind == "candidate":
        return f"  {item['key']}：{item['reason']}"
    if kind == "correction":
        return f"  {item['id']} {item['key'] or ''}：{_json(item['correction'])}"
    if kind == "dropped":
        return _drop_text(item)
    if kind == "quote":
        row = item["quote"]
        text = f"（無原句：{row['reason']}）" if row["quote"] is None else row["quote"]
        return f"  {item['id']} {item['name']} {row['field']} {row['url']}：{text}"
    if kind == "paraphrase":
        row = item["paraphrase"]
        return f"  {item['id']} {item['name']} {row['field']} {row['url']}：{row['text']}\n    原因：{item['reason']}"
    if kind == "record":
        slot = " ".join(filter(None, [item["field"], item["language"]]))
        content = "、".join(_items(item)) or "無" if item["value"] is not None else ""
        shown = f"{content}（未查證）" if content else NO_DATA
        return f"  {item['id']} {item['name']} {slot}：{shown}\n    原因：{item['reason']}"
    others = "、".join(f"{other['value']}（{other['source']}）" for other in item["candidates"])
    if kind == "category":
        return f"  {item['id']} {item['name']}\n    已撤回的分類：{others}"
    slot = " ".join(filter(None, [item["field"], item["language"]]))
    text = f"  {item['id']} {item['name']} {slot}：{_value_text(item['value'])}"
    return f"{text}\n    其他來源：{others}" if others else text


def _drop_text(row):
    slot = " ".join(filter(None, [row["key"], row["field"], row.get("language")]))
    return f"  {slot}（{row['source']}）：{row['hash']}"


def _print_incomplete(result):
    if result.unconfirmed_core:
        print(f"未確認的重點內容：{len(result.unconfirmed_core)} 個欄位，查看：{COMMAND} review --kind core")
    if result.unverified_required:
        count = len(result.unverified_required)
        print(f"未查證的必要紀錄內容：{count} 個欄位，查看：{COMMAND} review --kind record")
    if result.uncategorised:
        print(f"沒有分類的詞彙：{len(result.uncategorised)} 筆，查看：{COMMAND} review --kind category")


def _print_dropped(rows):
    if rows:
        ids = "、".join(sorted({row["id"] for row in rows}))
        print(f"另外移除 {len(rows)} 項不再適用的 AI 確認，因為詞彙已不在重點範圍：{ids}")


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")  # another encoding may lack characters of the dataset
    sys.exit(main(sys.argv[1:]))
