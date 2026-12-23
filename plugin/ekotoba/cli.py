"""The lookup command.

    ekotoba search <words...> [--domain DOMAIN] [--all] [--json]

Exit codes: 0 found, 1 nothing found, 2 the command could not be carried out.

With --json, stdout holds one object. Search:

    {"schema_version": 1,
     "total": number of matches, also when fewer are listed,
     "results": [{"id",
                  "names": {"zh", "ja"},        text or null
                  "anime_tag", "usage_count",   null when there is none
                  "confirmed",                  true when every filled field is
                  "matched_field", "matched_text"}]}

`results` holds the first 10 matches, or all with --all. `matched_field` is
"names.<language>", "synonyms.<language>", "anime_tag", "tag_aliases" or
"descriptions.<language>", and `matched_text` is the text stored there, also
when the query matched its Simplified form. It is "search_forms", with the form
itself, when the stored text behind a form cannot be determined.

When the command could not be carried out (exit code 2):

    {"schema_version": 1, "error", "message": text for display}

    error "usage"
    error "unknown_domain"      adds "domains": [available domain ids]
    error "dataset_unusable"    adds "file" and
                                "recovery": "rebuild" | "reinstall_or_update"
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
USAGE = "用法：ekotoba search <詞彙...> [--domain <領域>] [--all] [--json]"
NO_DATA = "（無資料）"

# How well an entry matches, best first.
EXACT_NAME, EXACT_SYNONYM, PARTIAL, DESCRIPTION = range(4)


class CommandError(Exception):
    """The command could not be carried out; `details` join the JSON object."""

    def __init__(self, error, message, **details):
        super().__init__(message)
        self.report = {"error": error, "message": message, **details}


def main(argv, root=DATA, local_wiki=LOCAL_WIKI):
    """Run one command, print its result and return the exit code."""
    try:
        arguments = _parse(argv)
        code, report, text = _search(arguments, _load(Path(root), local_wiki))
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
    search = commands.add_parser("search", add_help=False, allow_abbrev=False)
    search.add_argument("words", nargs="+")
    search.add_argument("--domain")
    search.add_argument("--all", action="store_true")
    search.add_argument("--json", action="store_true")
    arguments = parser.parse_args(argv)
    # Split after normalising, so film_grain and "film grain" are the same query.
    arguments.words = normalise(" ".join(arguments.words)).split()
    if not arguments.words:
        parser.error("empty query")
    return arguments


def _load(root, local_wiki):
    try:
        return load(root, local_wiki)
    except DatasetError as error:
        plugin = root.resolve().parent
        if (plugin.parent / "pipeline").is_dir():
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
    return all(value["confirmed_by"] for value in values)


def _content(value):
    return None if value is None else value["value"]


def _result(entry, field, text):
    return {
        "id": entry["id"],
        "names": {language: _content(entry["names"][language]) for language in ("zh", "ja")},
        "anime_tag": _content(entry["anime_tag"]),
        "usage_count": _content(entry["usage_count"]),
        "confirmed": _is_confirmed(entry),
        "matched_field": field,
        "matched_text": text,
    }


def _line(result):
    count = result["usage_count"]
    return "\t".join(
        [
            result["id"],
            result["names"]["zh"] or NO_DATA,
            result["names"]["ja"] or NO_DATA,
            result["anime_tag"] or "無動漫標籤",
            "無使用次數" if count is None else f"使用 {count} 次",
            "已確認" if result["confirmed"] else "未確認",
        ]
    )
