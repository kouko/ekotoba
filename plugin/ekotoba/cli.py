"""The lookup command.

    ekotoba search <words...> [--domain DOMAIN] [--all] [--json]
    ekotoba show <id | anime tag | tag alias> [--json]
    ekotoba sources [--json]
    ekotoba check <tag> [--json]

Exit codes: 0 found, 1 nothing found, 2 the command could not be carried out.
For `check`, 0 means in the dataset.

With --json, stdout holds one object. All fields are always present unless
stated otherwise.

search:

    {"schema_version": 1,
     "total": number of matches, also when fewer are listed,
     "results": [{"id",
                  "names": {"zh", "ja", "en"},  text or null
                  "anime_tag", "usage_count",   null when there is none
                  "confirmed",                  true when every filled field is
                  "matched_field", "matched_text",
                  "local_only": true}]}         only when "matched_text" is not
                                                part of the dataset

`results` holds the first 10 matches, or all with --all. `matched_field` is
"names.<language>", "synonyms.<language>", "anime_tag", "tag_aliases" or
"descriptions.<language>", and `matched_text` is the text stored there, also
when the query matched its Simplified form. It is "search_forms", with the form
itself, when the stored text behind a form cannot be determined. A text that is
"local_only" comes from the local wiki file, as in an entry of `show`; it is
unconfirmed and does not count for "confirmed".

show:

    {"schema_version": 1,
     "status": "found" | "not_found" | "retired" | "excluded",
     "reason": why the tag is excluded, else null,
     "entry": null unless found}

`entry` is the entry record described in `ekotoba.dataset`, without
"search_forms" and with "confirmed" as in a search result, "domain_name", and
a "name" in every category value; both names are Chinese. A value with
"original" was converted from Simplified. One with "local_only": true comes from
the local wiki file and does not count for "confirmed".

sources:

    {"schema_version": 1,
     "sources": [{"id", "name", "url", "licence", "version", "retrieved"}]}

"url" and "licence" are null for the project's own content; one of "version" and
"retrieved" may be null.

check:

    {"schema_version": 1,
     "status": "in_dataset" | "excluded" | "not_in_dataset",
     "canonical_tag": the stored tag, also for an alias; null unless in_dataset,
     "reason": why the tag is excluded, else null,
     "entry_id": the entry of the tag or, with "no_anime_tag", of the name,
     "note": "no_anime_tag" | "awaiting_exclusion_review" | null}

`show` and `check` compare a query that matches nothing with the excluded and
held tags again, with hyphens as spaces, so that the reason is shown.

When the command could not be carried out (exit code 2):

    {"schema_version": 1, "error", "message": text for display}

    error "usage"
    error "unknown_domain"      adds "domains": [available domain ids]
    error "dataset_unusable"    adds "file" and
                                "recovery": "rebuild" | "reinstall_or_update",
                                or "fetch" for the local wiki file
"""

import argparse
import json
from pathlib import Path

from ekotoba.dataset import LANGUAGES, DatasetError, load, normalise

PLUGIN = Path(__file__).resolve().parent.parent
DATA = PLUGIN / "data"
LOCAL_WIKI = PLUGIN.parent / ".local" / "danbooru-wiki.jsonl"

SCHEMA_VERSION = 1
SHOWN = 10
USAGE = """\
用法：ekotoba search <詞彙...> [--domain <領域>] [--all] [--json]
      ekotoba show <編號、動漫標籤或別名> [--json]
      ekotoba sources [--json]
      ekotoba check <標籤> [--json]"""
NO_DATA = "（無資料）"
LOCAL_ONLY = "僅存本機，不屬於資料集"

# How well an entry matches, best first.
EXACT_NAME, EXACT_SYNONYM, PARTIAL, DESCRIPTION = range(4)

LANGUAGE_NAMES = {"zh": "中文", "ja": "日文", "en": "英文"}
ORIGIN_MARKS = {"source": None, "ai": "AI 產生", "manual": "人工修正"}
CONFIRMATIONS = {None: "未確認", "ai": "已確認（AI）", "user": "已確認（使用者）"}


class CommandError(Exception):
    """The command could not be carried out; `details` join the JSON object."""

    def __init__(self, error, message, **details):
        super().__init__(message)
        self.report = {"error": error, "message": message, **details}


def main(argv, root=DATA, local_wiki=LOCAL_WIKI):
    """Run one command, print its result and return the exit code."""
    try:
        arguments = _parse(argv)
        code, report, text = arguments.run(arguments, _load(Path(root), local_wiki))
    except CommandError as error:
        code, report, text = 2, error.report, str(error)
    if "--json" in argv:
        text = json.dumps({"schema_version": SCHEMA_VERSION, **report}, ensure_ascii=False)
    print(text)
    return code


class _Parser(argparse.ArgumentParser):
    def error(self, message):
        raise CommandError("usage", USAGE)


def _parse(argv):
    parser = _Parser(add_help=False, allow_abbrev=False)
    commands = parser.add_subparsers(dest="command", required=True)

    def add_command(name, run):
        command = commands.add_parser(name, add_help=False, allow_abbrev=False)
        command.set_defaults(run=run)
        command.add_argument("--json", action="store_true")
        return command

    search = add_command("search", _search)
    search.add_argument("words", nargs="+")
    search.add_argument("--domain")
    search.add_argument("--all", action="store_true")
    add_command("show", _show).add_argument("query", type=_query)
    add_command("sources", _sources)
    add_command("check", _check).add_argument("query", type=_query)
    # Every option starts with two hyphens. A leading space, which normalise()
    # removes, keeps argparse from taking a tag such as -_- for an option.
    arguments = parser.parse_args(
        [f" {word}" if word.startswith("-") and not word.startswith("--") else word for word in argv]
    )
    if arguments.command == "search":
        # Split after normalising, so film_grain and "film grain" are the same query.
        arguments.words = normalise(" ".join(arguments.words)).split()
        if not arguments.words:
            parser.error("empty query")
    return arguments


def _query(text):
    query = normalise(text)
    if not query:
        raise ValueError("empty query")
    return query


def _load(root, local_wiki):
    try:
        return load(root, local_wiki)
    except DatasetError as error:
        plugin = root.resolve().parent
        if error.file == str(local_wiki):
            recovery, advice = "fetch", "請執行 uv run python -m pipeline.maintain fetch"
        elif (plugin.parent / "pipeline").is_dir():
            recovery, advice = "rebuild", "請執行 uv run python -m pipeline.maintain rebuild"
        else:
            recovery, advice = "reinstall_or_update", "請重新安裝或更新 plugin"
        message = f"資料集檔案遺失或損壞：{error.file}\n{advice}"
        raise CommandError("dataset_unusable", message, file=error.file, recovery=recovery) from error


def _search(arguments, dataset):
    visible = dataset.entries
    if arguments.domain is not None:
        domains = list(dataset.domain_entries)
        if arguments.domain not in domains:
            message = f"沒有這個領域\n可用的領域：{'、'.join(domains)}"
            raise CommandError("unknown_domain", message, domains=domains)
        visible = dataset.domain_entries[arguments.domain]

    ranked = []
    for entry_id in visible:
        entry = dataset.entries[entry_id]
        match = _match(entry, arguments.words)
        if match:
            level, field, text = match
            count = _content(entry["usage_count"])
            order = (level, count is None, -(count or 0), entry_id)
            ranked.append((order, _result(entry, field, text)))
    ranked.sort(key=lambda item: item[0])

    total = len(ranked)
    results = [result for _, result in (ranked if arguments.all else ranked[:SHOWN])]
    report = {"total": total, "results": results}
    if not results:
        return 1, report, "找不到相符的詞\n可以換一個詞，或改用描述詢問 agent"
    lines = [_line(result) for result in results]
    if total > len(results):
        lines.append(f"共 {total} 筆，顯示前 {SHOWN} 筆；加上 --all 可看全部")
    return 0, report, "\n".join(lines)


def _match(entry, words):
    """Return (level, field, stored text) of the best match, or None."""
    query = " ".join(words)
    missing = set(words)
    found = []
    for level, field, text, spellings in _searched_texts(entry):
        contained = {word for word in words if any(word in spelling for spelling in spellings)}
        if contained:
            missing -= contained
            if query not in spellings:
                level = max(level, PARTIAL)
            found.append((level, -len(contained), field, text))
    if missing:
        return None
    level, _, field, text = min(found, key=lambda match: match[:2])
    return level, field, text


def _searched_texts(entry):
    """Return (level of an exact match, field, stored text, its spellings) for each text."""
    texts = []
    for level, field, value in _searched_values(entry):
        spellings = {normalise(value["value"]), normalise(value.get("original") or value["value"])}
        texts.append((level, field, value["value"], spellings))

    chinese = [text for text in texts if text[1] in ("names.zh", "synonyms.zh")]
    for form in entry["search_forms"]:
        spelling = normalise(form)
        sources = _possible_sources(spelling, chinese)
        if len(sources) == 1:
            sources[0][3].add(spelling)
        else:
            level = min((source[0] for source in sources), default=EXACT_SYNONYM)
            texts.append((level, "search_forms", form, {spelling}))
    return texts


def _possible_sources(form, texts):
    """Return the texts that `form` may be a script conversion of.

    The dataset does not record this. Conversion replaces single characters, so
    the source has the same length and shares the characters left unchanged.
    """
    for text in texts:
        if form in text[3]:
            return [text]
    shared = []
    for text in texts:
        stored = normalise(text[2])
        if len(stored) == len(form):
            shared.append((sum(a == b for a, b in zip(form, stored)), text))
    best = max((count for count, _ in shared), default=0)
    return [text for count, text in shared if count == best]


def _searched_values(entry):
    for language in LANGUAGES:
        if entry["names"][language]:
            yield EXACT_NAME, f"names.{language}", entry["names"][language]
    if entry["anime_tag"]:
        yield EXACT_NAME, "anime_tag", entry["anime_tag"]
    for language in LANGUAGES:
        for value in entry["synonyms"][language]:
            yield EXACT_SYNONYM, f"synonyms.{language}", value
    for value in entry["tag_aliases"]:
        yield EXACT_SYNONYM, "tag_aliases", value
    for language in LANGUAGES:
        if entry["descriptions"][language]:
            yield DESCRIPTION, f"descriptions.{language}", entry["descriptions"][language]


def _is_confirmed(entry):
    values = [value for _, _, value in _searched_values(entry)]
    values += [entry["category"], entry["subcategory"], *entry["secondary_categories"]]
    if entry["usage_count"]:
        values.append(entry["usage_count"])
    return all(value["confirmed_by"] for value in values if not value.get("local_only"))


def _content(value):
    return None if value is None else value["value"]


def _result(entry, field, text):
    name, _, language = field.partition(".")
    is_local = name == "descriptions" and entry[name][language].get("local_only")
    return {
        "id": entry["id"],
        "names": {language: _content(entry["names"][language]) for language in LANGUAGES},
        "anime_tag": _content(entry["anime_tag"]),
        "usage_count": _content(entry["usage_count"]),
        "confirmed": _is_confirmed(entry),
        "matched_field": field,
        "matched_text": text,
        **({"local_only": True} if is_local else {}),
    }


def _line(result):
    local_mark = [f"符合的文字{LOCAL_ONLY}"] if result.get("local_only") else []
    count = result["usage_count"]
    names = result["names"]
    first_name = names["zh"] or (NO_DATA if names["ja"] else names["en"])
    return "\t".join(
        [
            result["id"],
            first_name,
            names["ja"] or NO_DATA,
            result["anime_tag"] or "無動漫標籤",
            "無使用次數" if count is None else f"使用 {count} 次",
            "已確認" if result["confirmed"] else "未確認",
            *local_mark,
        ]
    )


def _show(arguments, dataset):
    query = _known_spelling(dataset, arguments.query)
    entry = None
    reason = dataset.excluded.get(query)
    if reason is not None:
        status, text = "excluded", f"已排除：{reason}"
    elif query in dataset.retired:
        status, text = "retired", "這筆詞彙已移除"
    else:
        entry = dataset.entries.get(query)
        if entry is None and query not in dataset.held:
            entry = _entry_with_tag(dataset, query)
        status, text = "found" if entry else "not_found", "找不到這筆詞彙"
    if entry:
        entry = _details(entry, dataset.catalogue)
        text = _details_text(entry, dataset.sources)
    return 0 if entry else 1, {"status": status, "reason": reason, "entry": entry}, text


def _known_spelling(dataset, query):
    """Return `query` or, if nothing has that name, the excluded or held tag that differs in hyphens only."""
    exact = (dataset.excluded, dataset.held, dataset.retired, dataset.entries)
    if (
        any(query in names for names in exact)
        or _entry_with_tag(dataset, query)
        or _untagged_entry_named(dataset, query)
    ):
        return query
    blocked = {normalise(tag.replace("-", " ")): tag for tag in [*sorted(dataset.held), *dataset.excluded]}
    return blocked.get(normalise(query.replace("-", " ")), query)


def _entry_with_tag(dataset, query):
    """Return the entry whose anime tag or, failing that, tag alias is `query`, or None."""
    tagged = [entry for entry in dataset.entries.values() if entry["anime_tag"]]
    for entry in tagged:
        if normalise(entry["anime_tag"]["value"]) == query:
            return entry
    for entry in tagged:
        if any(normalise(alias["value"]) == query for alias in entry["tag_aliases"]):
            return entry
    return None


def _details(entry, catalogue):
    """Return the `entry` object of the show report."""
    domain = next(domain for domain in catalogue["domains"] if domain["id"] == entry["domain"])
    names = {}
    for category in domain["categories"]:
        for item in (category, *category["subcategories"]):
            names[item["id"]] = item["name"]["zh"]

    def named(value):
        return {**value, "name": names[value["value"]]}

    details = {
        **entry,
        "confirmed": _is_confirmed(entry),
        "domain_name": domain["name"]["zh"],
        "category": named(entry["category"]),
        "subcategory": named(entry["subcategory"]),
        "secondary_categories": [named(value) for value in entry["secondary_categories"]],
    }
    del details["search_forms"]
    return details


def _details_text(entry, sources):
    fields = [
        ("分類", [entry["category"]]),
        ("子分類", [entry["subcategory"]]),
        ("次要分類", entry["secondary_categories"]),
        *((f"{LANGUAGE_NAMES[language]}名稱", [entry["names"][language]]) for language in LANGUAGES),
        *((f"{LANGUAGE_NAMES[language]}同義詞", entry["synonyms"][language]) for language in LANGUAGES),
        *((f"{LANGUAGE_NAMES[language]}說明", [entry["descriptions"][language]]) for language in LANGUAGES),
        ("動漫標籤", [entry["anime_tag"]]),
        ("標籤別名", entry["tag_aliases"]),
        ("使用次數", [entry["usage_count"]]),
    ]
    tag_state = "有動漫標籤" if entry["anime_tag"] else "無動漫標籤"
    lines = [
        f"{entry['id']}\t{tag_state}\t{'已確認' if entry['confirmed'] else '未確認'}",
        f"領域：{entry['domain_name']}",
    ]
    for label, values in fields:
        for value in values or [None]:
            lines.append(f"{label}：{_value_text(value, sources) if value else NO_DATA}")
    return "\n".join(lines)


def _value_text(value, sources):
    notes = [
        f"來源：{sources[value['source']]['name']}",
        ORIGIN_MARKS[value["origin"]],
        CONFIRMATIONS[value["confirmed_by"]],
        f"由簡體轉換，原文：{value['original']}" if value.get("original") else None,
        f"條目：{value['article_url']}" if value.get("article_url") else None,
        f"版本：{value['revision']}" if value.get("revision") else None,
        LOCAL_ONLY if value.get("local_only") else None,
    ]
    return f"{value.get('name', value['value'])}［{'；'.join(note for note in notes if note)}］"


def _sources(arguments, dataset):
    sources = [
        {"id": source_id, **{field: source.get(field) for field in ("name", "url", "licence", "version", "retrieved")}}
        for source_id, source in dataset.sources.items()
    ]
    lines = []
    for source in sources:
        pinned = [
            f"{label} {source[field]}"
            for label, field in (("版本", "version"), ("取得日期", "retrieved"))
            if source[field]
        ]
        lines.append("\t".join([source["name"], source["url"] or NO_DATA, source["licence"] or NO_DATA, "、".join(pinned)]))
    return 0, {"sources": sources}, "\n".join(lines)


def _check(arguments, dataset):
    query = _known_spelling(dataset, arguments.query)
    report = {"status": "not_in_dataset", "canonical_tag": None, "reason": None, "entry_id": None, "note": None}
    text = "不在資料集中；Danbooru 上仍可能有這個標籤"
    if query in dataset.excluded:
        report.update(status="excluded", reason=dataset.excluded[query])
        return 1, report, f"已排除：{report['reason']}"
    if query in dataset.held:
        report.update(note="awaiting_exclusion_review")
        return 1, report, f"{text}。等待排除審查"
    entry = _entry_with_tag(dataset, query)
    if entry:
        tag = entry["anime_tag"]["value"]
        report.update(status="in_dataset", canonical_tag=tag, entry_id=entry["id"])
        return 0, report, "在資料集中" if normalise(tag) == query else f"在資料集中\n對應的標籤：{tag}"
    entry_id = _untagged_entry_named(dataset, query)
    if entry_id:
        report.update(note="no_anime_tag", entry_id=entry_id)
        return 1, report, f"{text}。這個名稱有收錄，但沒有對應的動漫標籤：{entry_id}"
    return 1, report, text


def _untagged_entry_named(dataset, query):
    """Return the lowest id of an entry without a tag that has this English name or synonym."""
    matches = [
        entry["id"]
        for entry in dataset.entries.values()
        if not entry["anime_tag"]
        and any(
            normalise(value["value"]) == query
            for value in [entry["names"]["en"], *entry["synonyms"]["en"]]
            if value
        )
    ]
    return min(matches, default=None)
