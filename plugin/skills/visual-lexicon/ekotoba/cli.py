"""The lookup command.

    ekotoba search <words...> [--domain DOMAIN] [--all] [--json]
    ekotoba find <idea...> [--json]
    ekotoba show <id | Danbooru tag | tag alias> [--json]
    ekotoba styles [family] [--group GROUP] [--all] [--json]
    ekotoba design [place] [--all] [--json]
    ekotoba types [--origin ORIGIN] [--role ROLE] [--genre GENRE] [--unmarked]
                  [--sample N] [--json]
    ekotoba colours --region REGION [--year YEAR | --period PERIOD]
                    [--combinations] [--json]
    ekotoba sources [--json]
    ekotoba check <tag...> [--json]

Exit codes: 0 found, 1 nothing found, 2 the command could not be carried out.
For `check`, 0 means that every given tag is in the dataset, and for `find` that every
idea has a matching word.

With --json, stdout holds one object. All fields are always present unless
stated otherwise.

search:

    {"schema_version": 3,
     "total": number of matches, also when fewer are listed,
     "creator_total": number of matching creators left out of "total" and
                      "results"; 0 when the search is limited to a domain,
     "results": [{"id",
                  "names": {"zh", "ja", "en"},  text or null; a further language of names,
                                                such as "ko", is a key only when it has one
                  "danbooru_tag", "usage_count",   null when there is none
                  "confirmed",                  true when every filled field is
                  "has_record",                 false when nothing was researched
                                                or judged about the entry
                  "verified_by",                of the word, see below
                  "stock_character":            null when the word is no type, else
                      {"origins": [origin id],  such as "west-modern", the main one first
                       "verified_by"},          of the type record, see below
                  "regions": [{"id", "name",    a key only for a colour name or combination;
                               "verified_by"}], the name is Chinese
                  "matched_field", "matched_text",
                  "local_only": true}]}         only when "matched_text" is not
                                                part of the dataset

`results` holds the first 10 matches, or all with --all. `matched_field` is
"names.<language>", "synonyms.<language>", "danbooru_tag", "tag_aliases",
"descriptions.<language>" or, for a text of the record, "original_name",
"visual_traits.<language>", "historical_background.<language>" or "readings.<language>",
the romanised reading of a name in "zh", "ja" or "ko", or, for a text of the
type record, "personality.<language>", "looks.<language>", "variations.<language>" or
"expectation.<language>"; <language> is "zh", "ja" or "en", and for "names" and
"synonyms" also a further language of names, such as "ko". "looks" stands for the period
of a look too. It is "role", with the id of the role, when the search is limited to the
domain of the creators and the query is the id or Chinese label of a role: then the
matches are exactly the creators with that role, those with a "verified_by" first.
An original name or a reading counts like a synonym, the other texts of the
record and those of the type record like descriptions. `matched_text` is the text stored there, also when the
query matched its Simplified form, writes the dot inside a name differently, or is a
whole name or synonym apart from its dots and spaces. It
is "search_forms", with the form itself, when the stored text behind a form cannot
be determined. A text that is "local_only" comes from the local wiki file, as in an
entry of `show`; it is unconfirmed and does not count for "confirmed".

Without --domain, creators are counted but not listed. The exit code is 0 when
"total" or "creator_total" is above 0.

"verified_by" is "ai" (checked against sources by AI), "user" (corrected by the
user) or null (unverified, or no record). It is null when the trait text of one
language is unverified; otherwise it is that of the first text there is, in the
order Chinese, Japanese, English. That of a creator without trait texts is null when
a role, a link to what it created or its background is unverified, or when it makes
pictures or objects and none of its creations is recorded; otherwise it is
that of the first of these. That of a colour name or combination, by its main or a
secondary subcategory, is null also when its background is empty or unverified in a
language. It is independent of "confirmed", which covers the fields of the entry only.

The "verified_by" of a type record is that of its first text, or null when any text,
look, role, genre, broader or similar type of it is unverified. A similar type counts
for both types. An entry whose home is the domain "stock-characters" takes its
"has_record" and "verified_by" from the type record. For an entry of another home they
do not depend on it, and its "confirmed" leaves its origins out.

find, with one argument for each idea, whose phrasings are separated by "|" or
the full-width "｜":

    {"schema_version": 3,
     "results": [{"query",                      the given idea, each run of spaces as one
                  "total": number of words that match any phrasing, also when
                           fewer are listed,
                  "creator_total": number of matching creators, which are left out of
                                   "total" and "candidates",
                  "candidates": [{...,          all fields of a search result
                                  "category", "subcategory": {"id", "name"},
                                                the main ones; the name is Chinese
                                  "matched_query"}]}]}   the phrasing that found it

`results` has one object for each idea, in the order given, repeats included. Each
phrasing matches as the query of a search without --domain. "candidates" holds the
first 5 words in the order of a search, each once, under the phrasing that matches it
best or, among equals, the first of them. An idea that only creators match has no word.

show:

    {"schema_version": 3,
     "status": "found" | "not_found" | "retired" | "excluded",
     "reason": why the tag is excluded, else null,
     "entry": null unless found,
     "record": null unless the entry has one,
     "type": null unless the entry is a stock character,
     "used_by": [{"id", "names",                the styles and concepts whose record
                  "verified_by"}],              names this technique, and the mark of
                                                that link;
                                                null unless the entry is a technique
     "originators": [{"id", "names",            the creators who originated or designed
                      "verified_by"}],          it, and the mark of that link; with a
                                                "credit_note" when the link has one
     "regional_forms": [{"id", "names",         the versions of single regions of this
                         "verified_by"}],       generic word, and the mark of each word
     "regional_form_of": [{"id", "names",       the generic words that this is a regional
                           "verified_by"}],     form of, and the mark of each word
     "used_in": [{"id", "names",                a key only for a colour name: the combinations
                  "verified_by"}],              with this member colour, and the mark of an
                                                account that says so, a verified one if any
     "merged_into": {"id", "names"}}            the entry that replaced a retired one;
                                                null when there is none

`entry` is the entry record described in `ekotoba.dataset`, without
"search_forms" and with "confirmed" as in a search result, "domain_name", and
a "name" in every category value; both names are Chinese. A value with
"original" was converted from Simplified. One with "local_only": true comes from
the local wiki file and does not count for "confirmed".

`record` is the record described in `ekotoba.dataset`, as stored, except that
each item of "creators" and "techniques" also has the "names" of that entry, as in
a search result. It also has the "verified_by" of the word, as in a search result. In
the record of a creator, each item of "role" also has its Chinese "label", and each of
"created" the "names" of that entry and its "visual_traits", null in every language when
it has none. In that of a colour name or combination, each item of "regions" also has its
Chinese "name", and each member in "colour_sets" the "names" of its entry, null without
one. "used_by", "used_in", "originators" and "regional_forms" are computed from all records;
a technique that names another is left out of "used_by". A link between a regional form
and its generic word is always verified, so both lists give the "verified_by" of the
listed word, as in a search result; the link itself, with its references, is in the
"regional_form_of" of the record of the form.

`type` is the type record described in `ekotoba.dataset`, except that "similar" holds the
similar types whichever of the two stores the link, and that "narrower" is added: the
types that name this one as broader. Each item of "broader", "narrower" and "similar" also
has the "names" of that entry; its "verified_by" and "references" are those of the link.

styles, without a family or a group:

    {"schema_version": 3,
     "families": [{"id", "name",                in Chinese
                   "verified_total", "unverified_total"}]}

styles, with a family or a group, each given by its Chinese name or its id:

    {"schema_version": 3,
     "group": its id,                           only with --group
     "family": its id, or null for the words of all families,
     "verified_total", "unverified_total",      also when fewer are listed
     "without_family":                          only with both a family and --group:
                                                number of words of the group that
                                                are in no family, so not counted here
     "results": [{"id", "names",                as in a search result
                  "families",                   ids of all its families
                  "has_record", "verified_by"}]}   as in a search result

`results` holds the verified styles or, with --all, also the unverified ones
after them. A style counts as verified when its "verified_by" is not null. A word
in several groups is listed in each. One without a record is unverified and in no
family, so it is listed only for its group without a family. The exit code is 1 when there is nothing to list even with
--all, and without a family or a group when the dataset has no families, as in
version 1 of its format.

design, without a place:

    {"schema_version": 3,
     "places": [{"id", "name",                  in Chinese
                 "verified_total", "unverified_total"}]}

design, with a place, given by its Chinese name or its id:

    {"schema_version": 3,
     "place": its id,
     "verified_total", "unverified_total",      also when fewer are listed
     "results": [{"id", "names",
                  "has_record", "verified_by"}]}   as in a search result

`results` is as for styles. A place is a subcategory of the category "design",
and its id is that of the subcategory without "design/". It holds the words with
this main or secondary subcategory, so a picture style can be in it too. The exit
code is 1 when there is nothing to list even with --all.

types, without an option:

    {"schema_version": 3,
     "origins", "roles", "genres": [{"id", "name",   in Chinese
                                     "total"}],      number of its types
     "total": number of all types,
     "unmarked_total": number of types with neither role nor genre}

A type with several origins, roles or genres counts under each of them.

types, with conditions, each given by its Chinese name or its id:

    {"schema_version": 3,
     "total": number of types that meet all of them, also when fewer are listed,
     "results": [{"id", "names",                as in a search result
                  "origins", "roles", "genres", ids, the main origin first
                  "verified_by"}]}              of the type record

`results` is sorted by id or, with --sample, holds that many random picks at most.
--unmarked asks for the types with neither role nor genre. The exit code is 1 when no
type meets all conditions. Each option is given once at most; --unmarked excludes
--role and --genre, and --sample needs a condition.

colours, the colour names or, with --combinations, the combinations of a region:

    {"schema_version": 3,
     "region": its id,
     "time": {"period": id or null,             null without --year and --period;
              "from", "to"},                    the first and last year asked about
     "total": number of words,
     "results": [{"id", "names",                as in a search result
                  "regions",                    as in a search result
                  "periods": [{...,             the fields of a period of the record that
                               "verified_by"}], counts for this region
                  "group": "fashionable" | "existing" | "possible" | "unknown" | "later",
                                                null without a time
                  "has_record", "verified_by"}],   as in a search result
     "elsewhere": [{"id", "name", "total"}]}    the wide region around this one and
                                                "international", each with its number of
                                                words that are not listed here

A region or period is given by its id or its Chinese name, a year as a whole number,
negative before the common era. A wide region, such as Europe, lists the words of its
countries too. The periods that count are those of the region, of the wide region around
it and of the countries inside it. The same regions are searched for a period, and one of
the region itself comes before others of the same name.

`results` is sorted by group in the order above, then the verified words, then by id.
"fashionable" was in vogue then, "existing" was in use by then, "possible" may have been,
"later" is only recorded from a later time, and "unknown" says that the periods do not
tell, never that the word does not suit. The exit code is 1 when nothing is listed.

sources:

    {"schema_version": 3,
     "sources": [{"id", "name", "url", "licence", "version", "retrieved"}]}

"url" and "licence" are null for the project's own content; one of "version" and
"retrieved" may be null.

check:

    {"schema_version": 4,
     "results": [{"query",                      the given tag, each run of spaces as one
                  "status": "confirmed" | "candidate" | "not_found",
                  "canonical_tag",              the stored tag, also for an alias, and its
                  "entry_id",                   entry; both null unless confirmed
                  "reason": why the tag is excluded, else null,
                  "note": "awaiting_exclusion_review" | null,
                  "candidates": [{"id", "names", "danbooru_tag"}]}]}   as in a search result

`results` has one object for each given tag, in the order given, repeats included.
"confirmed" says that the tag is in the dataset, not that the fields of its entry are
confirmed. "candidates" is empty unless the status is "candidate". It holds at most 5
entries, nearest first, that are only similar in form or name: those with this very name
or synonym, then those with a name, synonym, tag or alias spelled much like it, then those
with one that contains all words of a query of two or more. "not_found" means absent from
this dataset; the tag may exist elsewhere. An excluded tag is "not_found" with its reason,
and one awaiting exclusion review with that note.

`show` and `check` compare a query with an entry's Danbooru tag and its aliases,
and with the excluded and held tags, with hyphens and underscores as spaces,
so that an excluded or held tag's reason is shown, and a tag or alias
resolves to its entry.

When the command could not be carried out (exit code 2):

    {"schema_version": 3, "error", "message": text for display}

    error "usage"
    error "unknown_domain"      adds "domains": [available domain ids]
    error "unknown_family"      adds "families": [{"id", "name"}], empty when the
                                dataset has none
    error "unknown_group"       adds "groups": [{"id", "name"}]
    error "unknown_place"       adds "places": [{"id", "name"}]
    error "unknown_origin"      adds "origins": [{"id", "name"}]
    error "unknown_role"        adds "roles": [{"id", "name"}]
    error "unknown_genre"       adds "genres": [{"id", "name"}]
    error "unknown_region"      adds "regions": [{"id", "name"}], also without a region
    error "unknown_period"      adds "periods": [{"id", "name"}], those that count for
                                the region
    error "ambiguous_period"    adds "periods": [{"id", "name"}], those with this name
    error "dataset_unusable"    adds "file" and
                                "recovery": "rebuild" | "reinstall_or_update",
                                or "fetch" for the local wiki file
"""

import argparse
import difflib
import json
import random
import re
from pathlib import Path

from ekotoba.colours import GROUPS, bears_on, grouped
from ekotoba.dataset import (
    BOOK_ADDRESS,
    COLOUR_CATEGORY,
    COMBINATION_CATEGORY,
    CREATOR_DOMAIN,
    LANGUAGES,
    REUSE_BANNED,
    ROLES,
    TYPE_DOMAIN,
    TYPE_GENRES,
    TYPE_ROLES,
    DatasetError,
    entry_groups,
    is_within,
    load,
    may_lack_traits,
    name_languages,
    normalise,
)

SKILL = Path(__file__).resolve().parent.parent
DATA = SKILL / "data"
LOCAL_WIKI = SKILL.parent.parent.parent / ".local" / "danbooru-wiki.jsonl"

SCHEMA_VERSION = 3
CHECK_SCHEMA_VERSION = 4
SHOWN = 10
CANDIDATES_SHOWN = 5
# The least difflib ratio of a similar spelling. At 0.80, masterpiece resembles mantelpiece.
SIMILAR = 0.85
USAGE = """\
用法：ekotoba search <詞彙...> [--domain <領域>] [--subcategory <子分類編號>] [--sort balanced|record|tag] [--sample <筆數>] [--seed <整數>] [--all] [--json]
      ekotoba find <想法...> [--subcategory <子分類編號>] [--sort balanced|record|tag] [--limit <筆數>] [--sample <筆數>] [--seed <整數>] [--json]
      ekotoba pool --subcategory <子分類編號> [--with-tag] [--limit <筆數>] [--sample <筆數>] [--seed <整數>] [--json]
      ekotoba show <編號、Danbooru 標籤或別名> [--json]
      ekotoba styles [<畫風大類>] [--group <技法、風格或概念>] [--all] [--json]
      ekotoba design [<設計分類>] [--all] [--json]
      ekotoba types [--origin <文化來源>] [--role <故事作用>] [--genre <常見題材>] [--unmarked] [--sample <筆數>] [--json]
      ekotoba colours --region <地區> [--year <年份> | --period <朝代或時代>] [--combinations] [--json]
      ekotoba sources [--json]
      ekotoba check <標籤...> [--json]
每個想法都用單引號括住，同一個想法的幾種說法用 | 隔開，例如 ekotoba find '留聲機' '空椅子|椅子|chair'
每個標籤都用單引號括住，例如 'cat ears' '>:)'；標籤中的每個單引號寫成 '\\''，例如 'valentine'\\''s_day'
以 -- 開頭的標籤放在單獨的 -- 之後，--json 放在它前面
types 的每個選項最多用一次；--unmarked 不能和 --role 或 --genre 一起用；--sample 至少為 1，並要搭配其他條件"""
NO_DATA = "（無資料）"
LOCAL_ONLY = "僅存本機，不屬於資料集"

# How well an entry matches, best first.
EXACT_NAME, EXACT_SYNONYM, JOINED_NAME, PARTIAL, SUBSTRING, DESCRIPTION = range(6)
SORT_MODES = ("balanced", "record", "tag")
TEXT_FIELDS = {  # those that match at the level DESCRIPTION
    "descriptions", "visual_traits", "historical_background", "personality", "looks", "variations", "expectation",
}

# The dot between the parts of a name, in the ways it is written. It touches a letter,
# so tags such as •_• stay as they are. A full stop counts only between two letters
# outside ASCII, so initials do too.
MIDDLE_DOT = re.compile(
    r"[·･‧•˙∙⋅ꞏ.．](?:(?<=[^\W_][^.．])|(?<=[^.．])(?=[^\W_])|(?<=[^\W\x00-\x7f].)(?=[^\W\x00-\x7f]))"
)
INITIAL_DOT = re.compile(r"(?<=[^\W\d_])\.")

LANGUAGE_NAMES = {  # another language is shown by its code
    "zh": "中文", "ja": "日文", "en": "英文", "ko": "韓文", "fr": "法文", "de": "德文", "it": "義大利文",
    "es": "西班牙文", "ru": "俄文", "nl": "荷蘭文", "cs": "捷克文", "fa": "波斯文",
}
ORIGIN_MARKS = {"source": None, "ai": "AI 產生", "manual": "人工修正"}
CONFIRMATIONS = {None: "未確認", "ai": "已確認（AI）", "user": "已確認（使用者）"}
VERIFICATIONS = {None: "未查證", "ai": "已查證（AI 依來源核對）", "user": "人工修正"}
NO_QUOTE_REASONS = {  # another reason is shown as it is stored
    REUSE_BANNED: "網頁禁止轉載",
    "page refuses automated reading": "網頁拒絕自動讀取",
    "page holds no supporting sentence": "網頁中沒有支持這段敘述的句子",
    "text not in the page source": "網頁原始碼中沒有這段文字",
    "terms of use could not be read": "讀不到網站的使用條款",
    "terms of use were not read": "還沒有查看網站的使用條款",
    "no exact passage could be taken from the page": "無法從網頁取出一字不差的句子",
    "quote removed: the words alone read more widely than the page": "單看那句話，意思會超出網頁的原意",
    "no passage was recorded": "當時沒有記下原句",
    "AI summary": "來源是 AI 產生的摘要",
}
GROUP_NAMES = {"technique": "技法", "style": "風格", "concept": "概念"}
DESIGN_PLACES = {  # the subcategories of "design", in the order shown
    "architecture-style": "建築風格", "interior-style": "室內風格", "product-style": "產品風格",
    "fashion-style": "時尚風格", "form": "造型與輪廓", "material": "材質", "finish": "表面處理",
}
# Subcategories whose words can be inventions, such as Boulle marquetry and stainless steel.
INVENTED_PLACES = {"design/finish", "design/material"}
NO_STYLES = "這份資料集還沒有畫風資料"
ORIGIN_PREFIX = "stock-character/"  # of the subcategories that are the origins of a type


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
    options = argv[:argv.index("--")] if "--" in argv else argv  # behind a lone --, --json is a tag
    if "--json" in options:
        text = json.dumps({"schema_version": SCHEMA_VERSION, **report}, ensure_ascii=False)
    print(text)
    return code


class _Parser(argparse.ArgumentParser):
    def error(self, message):
        raise CommandError("usage", USAGE)


class _Once(argparse.Action):
    """Store the value, or True for an option without one, and refuse the option when it is given again."""

    def __call__(self, parser, namespace, values, option_string=None):
        if getattr(namespace, self.dest) is not None:
            parser.error(f"{option_string} is given twice")
        setattr(namespace, self.dest, True if self.nargs == 0 else values)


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
    search.add_argument("--subcategory")
    search.add_argument("--sort", default="balanced")
    search.add_argument("--sample", type=int)
    search.add_argument("--seed", type=int)
    search.add_argument("--all", action="store_true")
    find = add_command("find", _find)
    find.add_argument("ideas", nargs="+", type=_idea)
    find.add_argument("--subcategory")
    find.add_argument("--sort", default="balanced")
    find.add_argument("--limit", type=int, default=CANDIDATES_SHOWN)
    find.add_argument("--sample", type=int)
    find.add_argument("--seed", type=int)
    pool = add_command("pool", _pool)
    pool.add_argument("--subcategory", required=True)
    pool.add_argument("--with-tag", action="store_true")
    pool.add_argument("--limit", type=int)
    pool.add_argument("--sample", type=int)
    pool.add_argument("--seed", type=int)
    add_command("show", _show).add_argument("query", type=_query)
    styles = add_command("styles", _styles)
    styles.add_argument("family", nargs="*")
    styles.add_argument("--group", type=_query)
    styles.add_argument("--all", action="store_true")
    design = add_command("design", _design)
    design.add_argument("place", nargs="*")
    design.add_argument("--all", action="store_true")
    types = add_command("types", _types)
    for option in ("--origin", "--role", "--genre"):
        types.add_argument(option, type=_tag, action=_Once)
    types.add_argument("--unmarked", nargs=0, action=_Once)
    types.add_argument("--sample", type=int, action=_Once)
    colours = add_command("colours", _colours)
    for option in ("--region", "--year", "--period"):
        colours.add_argument(option, action=_Once)
    colours.add_argument("--combinations", action="store_true")
    add_command("sources", _sources)
    add_command("check", _check).add_argument("tags", nargs="+", type=_tag)
    if argv[:1] in (["styles"], ["design"]):
        argv = _options_last(argv)
    # Every option starts with two hyphens. A leading space, which normalise()
    # removes, keeps argparse from taking a tag such as -_- for an option.
    arguments = parser.parse_args(
        [f" {word}" if word.startswith("-") and not word.startswith("--") else word for word in argv]
    )
    if arguments.command == "search":
        # Split after normalising, so film_grain and "film grain" are the same query.
        arguments.words = _search_form(" ".join(arguments.words)).split()
        if not arguments.words:
            parser.error("empty query")
    for name in ("family", "place"):
        words = getattr(arguments, name, None)
        if words is not None:
            text = normalise(" ".join(words))
            if words and not text:
                parser.error(f"empty {name}")
            setattr(arguments, name, text or None)
    return arguments


def _options_last(argv):
    """Move the options of `styles` or `design`, each with its value, behind the family or place.

    argparse takes an optional argument for absent when an option precedes it.
    """
    words, options = [], []
    for previous, word in zip(["", *argv], argv):
        (options if word.startswith("--") or previous == "--group" else words).append(word)
    return words + options


def _query(text):
    query = normalise(text)
    if not query:
        raise ValueError("empty query")
    return query


def _tag(text):
    _query(text)
    return " ".join(text.split())  # a line break would look like another result


def _idea(text):
    """Return the idea and its phrasings, {phrasing: its words}."""
    phrasings = re.split("[|｜]", text)  # a Chinese or Japanese input method types the full-width bar
    words = {_tag(phrasing): _search_form(phrasing).split() for phrasing in phrasings if normalise(phrasing)}
    if not words:
        raise ValueError("empty idea")
    return " ".join(text.split()), words


def _load(root, local_wiki):
    try:
        return load(root, local_wiki)
    except DatasetError as error:
        plugin = root.resolve().parent.parent.parent
        if error.file == str(local_wiki):
            recovery, advice = "fetch", "請執行 uv run python -m pipeline.maintain fetch"
        elif plugin.name == "plugin" and (plugin.parent / "pipeline").is_dir():  # not a copy in another project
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

    _check_sort(arguments.sort)
    if arguments.subcategory is not None:
        _check_subcategory(arguments.subcategory, dataset)
    role = _id_named(" ".join(arguments.words), ROLES) if arguments.domain == CREATOR_DOMAIN else None
    types = _linked_types(dataset)
    ranked = []
    creator_total = 0
    for entry_id in visible:
        entry = dataset.entries[entry_id]
        if arguments.subcategory is not None and not _in_subcategory(entry, arguments.subcategory):
            continue
        record, type_record = dataset.records.get(entry_id), types.get(entry_id)
        if role:
            match = _role_match(entry, record, role)
        else:
            match = _match(_searched_texts(entry, record, type_record), arguments.words)
        if match and arguments.domain is None and entry["domain"] == CREATOR_DOMAIN:
            creator_total += 1
        elif match:
            level, field, text = match
            judged = _judged(entry, dataset, types)
            ranked.append((level, entry, judged, _result(entry, judged, type_record, field, text, dataset.regions)))
    ranked = _rank_items(ranked, arguments.sort)

    total = len(ranked)
    if arguments.sample is not None:
        if arguments.sample < 1:
            raise CommandError("usage", USAGE)
        selected = random.Random(arguments.seed).sample(ranked, min(arguments.sample, total))
    else:
        selected = ranked if arguments.all else ranked[:SHOWN]
    results = [item[3] for item in selected]
    report = {"total": total, "creator_total": creator_total, "results": results}
    if not results and not creator_total:
        return 1, report, "找不到相符的詞\n可以換一個詞，或改用描述詢問 agent"
    lines = [_line(result) for result in results]
    if total > len(results):
        lines.append(f"共 {total} 筆，顯示前 {SHOWN} 筆；加上 --all 可看全部")
    if creator_total:
        lines.append(f"另有 {creator_total} 位創作者相符；加上 --domain {CREATOR_DOMAIN} 可查看")
    return 0, report, "\n".join(lines)


def _check_sort(mode):
    if mode not in SORT_MODES:
        message = f"沒有這個排序模式：{mode}\n可用的模式：{'、'.join(SORT_MODES)}"
        raise CommandError("invalid_sort", message, sort=mode, modes=list(SORT_MODES))


def _check_subcategory(subcategory, dataset):
    valid = {
        sub["id"]
        for domain in dataset.catalogue["domains"]
        for category in domain["categories"]
        for sub in category["subcategories"]
    }
    if subcategory not in valid:
        message = f"沒有這個子分類：{subcategory}"
        raise CommandError("unknown_subcategory", message, subcategory=subcategory)


def _in_subcategory(entry, subcategory):
    return entry["subcategory"]["value"] == subcategory or any(
        place["value"] == subcategory for place in entry["secondary_categories"]
    )


def _order(level, entry):
    """Return the sort key of an entry that matches at this level: the better match, then the more used."""
    count = _content(entry["usage_count"])
    return level, count is None, -(count or 0), entry["id"]


def _rank_items(items, mode="balanced"):
    """Sort `(level, entry, record, *rest)` according to `mode`."""
    if mode == "tag":
        return sorted(items, key=lambda item: _order(item[0], item[1]))
    if mode == "record":
        return sorted(
            items,
            key=lambda item: (
                item[0],
                _verifier(item[1], item[2]) is None,
                item[2] is None,
                (count := _content(item[1]["usage_count"])) is None,
                -(count or 0),
                item[1]["id"],
            ),
        )
    by_level = {}
    for item in items:
        by_level.setdefault(item[0], []).append(item)
    out = []
    for level in sorted(by_level):
        bucket = by_level[level]
        with_rec = sorted(
            [item for item in bucket if item[2] is not None],
            key=lambda item: (
                _verifier(item[1], item[2]) is None,
                (count := _content(item[1]["usage_count"])) is None,
                -(count or 0),
                item[1]["id"],
            ),
        )
        without_rec = sorted(
            [item for item in bucket if item[2] is None],
            key=lambda item: (
                (count := _content(item[1]["usage_count"])) is None,
                -(count or 0),
                item[1]["id"],
            ),
        )
        for i in range(max(len(with_rec), len(without_rec))):
            if i < len(with_rec):
                out.append(with_rec[i])
            if i < len(without_rec):
                out.append(without_rec[i])
    return out


def _find(arguments, dataset):
    _check_sort(arguments.sort)
    if arguments.subcategory is not None:
        _check_subcategory(arguments.subcategory, dataset)
    names = {domain["id"]: _category_names(domain) for domain in dataset.catalogue["domains"]}
    types = _linked_types(dataset)
    searched = []  # prepared once, because normalising the texts takes most of the time of a search
    for entry_id, entry in dataset.entries.items():
        if arguments.subcategory is not None and not _in_subcategory(entry, arguments.subcategory):
            continue
        texts = _searched_texts(entry, dataset.records.get(entry_id), types.get(entry_id))
        searched.append((entry, _judged(entry, dataset, types), texts))
    if arguments.limit is not None and arguments.limit < 1:
        raise CommandError("usage", USAGE)
    if arguments.sample is not None and arguments.sample < 1:
        raise CommandError("usage", USAGE)
    limit = arguments.limit if arguments.limit is not None else CANDIDATES_SHOWN
    results = [
        _found(
            query, phrasings, searched, types, names, dataset.regions, limit, arguments.sort, arguments.sample,
            arguments.seed,
        )
        for query, phrasings in arguments.ideas
    ]
    code = 0 if all(result["total"] for result in results) else 1
    return code, {"results": results}, "\n".join(_found_text(result) for result in results)


def _found(
    query, phrasings, searched, types, names, regions, limit=CANDIDATES_SHOWN, sort_mode="balanced", sample=None,
    seed=None,
):
    """Return the result of the find report for one idea."""
    ranked = []
    creator_total = 0
    for entry, record, texts in searched:
        matches = [(match, phrasing) for phrasing, words in phrasings.items() if (match := _match(texts, words))]
        if matches and entry["domain"] == CREATOR_DOMAIN:
            creator_total += 1
        elif matches:
            (level, field, text), phrasing = min(matches, key=lambda match: match[0][0])
            ranked.append((level, entry, record, field, text, phrasing))
    ranked = _rank_items(ranked, sort_mode)
    if sample is not None:
        selected = random.Random(seed).sample(ranked, min(sample, len(ranked)))
    else:
        selected = ranked[:limit]
    candidates = []
    for _, entry, record, field, text, phrasing in selected:
        places = {
            part: {"id": entry[part]["value"], "name": names[entry["domain"]][entry[part]["value"]]}
            for part in ("category", "subcategory")
        }
        result = _result(entry, record, types.get(entry["id"]), field, text, regions)
        candidates.append({**result, **places, "matched_query": phrasing})
    return {"query": query, "total": len(ranked), "creator_total": creator_total, "candidates": candidates}


def _found_text(result):
    total, candidates = result["total"], result["candidates"]
    if total:
        shown = f"，顯示前 {len(candidates)} 筆" if total > len(candidates) else ""
        lines = [f"{result['query']}\t{total} 筆相符{shown}"]
    else:
        lines = [f"{result['query']}\t找不到對應的詞"]
    for found in candidates:
        places = [f"{found['category']['name']}／{found['subcategory']['name']}"]
        if found["stock_character"] and not found["subcategory"]["id"].startswith(ORIGIN_PREFIX):
            places.append(f"也是角色典型（{_verification_mark(found['stock_character'])}）")
        text_mark = ["只在說明文字中提到"] if found["matched_field"].partition(".")[0] in TEXT_FIELDS else []
        lines.append("\t".join([f"  {_line(found)}", *places, f"由「{found['matched_query']}」找到", *text_mark]))
    if result["creator_total"]:
        lines.append(
            f"  另有 {result['creator_total']} 位創作者相符；用 ekotoba search 加上 --domain {CREATOR_DOMAIN} 可查看"
        )
    return "\n".join(lines)


def _pool(arguments, dataset):
    subcategory = arguments.subcategory
    names = {domain["id"]: _category_names(domain) for domain in dataset.catalogue["domains"]}
    types = _linked_types(dataset)
    found = []
    for entry_id, entry in dataset.entries.items():
        if entry["subcategory"]["value"] == subcategory:
            membership = "primary"
        elif any(place["value"] == subcategory for place in entry["secondary_categories"]):
            membership = "secondary"
        else:
            continue
        if arguments.with_tag and not _content(entry["danbooru_tag"]):
            continue
        found.append((entry, _judged(entry, dataset, types), membership))
    found.sort(
        key=lambda item: (
            0 if item[2] == "primary" else 1,
            (count := _content(item[0]["usage_count"])) is None,
            -(count or 0),
            item[0]["id"],
        )
    )
    total = len(found)
    if arguments.limit is not None and arguments.limit < 1:
        raise CommandError("usage", USAGE)
    if arguments.sample is not None:
        if arguments.sample < 1:
            raise CommandError("usage", USAGE)
        rng = random.Random(arguments.seed)
        selected = rng.sample(found, min(arguments.sample, total))
    else:
        limit = arguments.limit if arguments.limit is not None else total
        selected = found[:limit]
    items = []
    for entry, record, membership in selected:
        places = {
            part: {"id": entry[part]["value"], "name": names[entry["domain"]][entry[part]["value"]]}
            for part in ("category", "subcategory")
        }
        result = _result(entry, record, types.get(entry["id"]), "subcategory", subcategory, dataset.regions)
        items.append({**result, **places, "membership": membership})
    primary_total = sum(1 for _, _, m in found if m == "primary")
    secondary_total = total - primary_total
    payload = {
        "subcategory": subcategory,
        "total": total,
        "primary_total": primary_total,
        "secondary_total": secondary_total,
        "entries": items,
    }
    if not total:
        return 1, payload, "找不到相符的子分類詞彙"
    shown = f"，顯示前 {len(items)} 筆" if total > len(items) else ""
    lines = [f"{subcategory}\t共 {total} 筆（主分類 {primary_total}、次要分類 {secondary_total}）{shown}"]
    for item in items:
        mark = "主分類" if item["membership"] == "primary" else f"次要分類（主：{item['subcategory']['name']}）"
        lines.append(f"  {_line(item)}\t{mark}")
    return 0, payload, "\n".join(lines)


def _search_form(text):
    """Return `text` normalised for the search, with one sign for every dot inside a name.

    The dots come first, because normalising would split U+02D9.
    """
    return normalise(MIDDLE_DOT.sub("・", text))


def _joined(form):
    """Return a search form without the dots and spaces of a name, the full stops of ASCII initials included."""
    return INITIAL_DOT.sub("", MIDDLE_DOT.sub("", form.replace(" ", "")).replace("・", ""))


def _role_match(entry, record, role):
    """Return what `_match` does for a creator with this role, or None. A verified creator has the better level."""
    if any(value["value"] == role for value in (record or {}).get("role", [])):
        return 0 if _verifier(entry, record) else 1, "role", role
    return None


def _match(texts, words):
    """Return (level, field, stored text) of the best match in the `_searched_texts` of an entry, or None."""
    query = " ".join(words)
    joined_query = _joined(query)
    missing = set(words)
    found = []
    for level, field, text, spellings, joined_names in texts:
        contained = {word for word in words if any(word in spelling for spelling in spellings)}
        is_joined_name = joined_query and joined_query in joined_names
        if is_joined_name:
            contained = set(words)
        if contained:
            missing -= contained
            if query not in spellings:
                if is_joined_name:
                    level = max(level, JOINED_NAME)
                elif any(
                    word.isascii() and not any(
                        re.search(rf"(?<![a-z0-9]){re.escape(word)}(?![a-z0-9])", spelling)
                        for spelling in spellings
                    )
                    for word in contained
                ):
                    level = max(level, SUBSTRING)
                else:
                    level = max(level, PARTIAL)
            found.append((level, -len(contained), field, text))
    if missing:
        return None
    level, _, field, text = min(found, key=lambda match: match[:2])
    return level, field, text


def _searched_texts(entry, record, type_record):
    """Return (level of an exact match, field, stored text, its spellings, those of a name joined) for each text."""
    texts = []
    values = [*_searched_values(entry), *_searched_record_values(record), *_searched_type_values(type_record)]
    for level, field, value in values:
        spellings = {_search_form(value["value"]), _search_form(value.get("original") or value["value"])}
        texts.append((level, field, value["value"], spellings))

    chinese = [text for text in texts if text[1] in ("names.zh", "synonyms.zh")]
    for form in entry["search_forms"]:
        spelling = _search_form(form)
        sources = _possible_sources(spelling, chinese)
        if len(sources) == 1:
            sources[0][3].add(spelling)
        else:
            level = min((source[0] for source in sources), default=EXACT_SYNONYM)
            texts.append((level, "search_forms", form, {spelling}))
    return [(*text, {_joined(spelling) for spelling in text[3]} if text[0] < PARTIAL else ()) for text in texts]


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
        stored = _search_form(text[2])
        if len(stored) == len(form):
            shared.append((sum(a == b for a, b in zip(form, stored)), text))
    best = max((count for count, _ in shared), default=0)
    return [text for count, text in shared if count == best]


def _searched_values(entry):
    for language in name_languages(entry["names"]):
        if entry["names"][language]:
            yield EXACT_NAME, f"names.{language}", entry["names"][language]
    if entry["danbooru_tag"]:
        yield EXACT_NAME, "danbooru_tag", entry["danbooru_tag"]
    for language in name_languages(entry["synonyms"]):
        for value in entry["synonyms"][language]:
            yield EXACT_SYNONYM, f"synonyms.{language}", value
    for value in entry["tag_aliases"]:
        yield EXACT_SYNONYM, "tag_aliases", value
    for language in LANGUAGES:
        if entry["descriptions"][language]:
            yield DESCRIPTION, f"descriptions.{language}", entry["descriptions"][language]


def _searched_record_values(record):
    if record:
        if record["original_name"]:
            yield EXACT_SYNONYM, "original_name", record["original_name"]
        for reading in record.get("readings", []):
            yield EXACT_SYNONYM, f"readings.{reading['language']}", reading
        yield from _trait_values(record)
        for language in LANGUAGES:
            if record["historical_background"][language]:
                yield DESCRIPTION, f"historical_background.{language}", record["historical_background"][language]


def _searched_type_values(type_record):
    if type_record:
        for field, value in _type_texts(type_record):
            yield DESCRIPTION, field, value
        for look in type_record["looks"]:
            for language in LANGUAGES:
                if look["period"][language]:
                    yield DESCRIPTION, f"looks.{language}", {"value": look["period"][language]}


def _type_texts(type_record):
    """Return (field, record value) of each text of a type, in the order of display."""
    texts = [
        ("personality", type_record["personality"]),
        *(("looks", look["text"]) for look in type_record["looks"]),
        ("variations", type_record["variations"]),
        ("expectation", type_record["expectation"]),
    ]
    return [(f"{field}.{language}", text[language]) for field, text in texts for language in LANGUAGES if text[language]]


def _trait_values(record):
    if record:
        for language in LANGUAGES:
            if record["visual_traits"][language]:
                yield DESCRIPTION, f"visual_traits.{language}", record["visual_traits"][language]


def _is_colour_word(entry):
    """Return whether `entry` is a colour name or a colour combination."""
    return is_within(entry, COLOUR_CATEGORY) or is_within(entry, COMBINATION_CATEGORY)


def _verifier(entry, record):
    """Return the "verified_by" of the word: one for the trait texts; one unverified text makes it null.

    For a creator without them the roles, creations and background count instead,
    unless it is one that `may_lack_traits` says needs them. A colour name or combination
    needs both traits and background. `record` may be a type record.
    """
    if record is not None and "looks" in record:
        return _type_verifier(record)
    values = [value for _, _, value in _trait_values(record)]
    is_creator = record is not None and "role" in record
    if not values and is_creator and may_lack_traits([role["value"] for role in record["role"]], record["created"]):
        background = filter(None, record["historical_background"].values())
        values = [*record["role"], *record["created"], *background]
    if values and _is_colour_word(entry):
        background = [value for value in record["historical_background"].values() if value]
        values = [*values, *background] if background else []
    verifiers = [value["verified_by"] for value in values]
    return verifiers[0] if verifiers and all(verifiers) else None


def _type_verifier(type_record):
    """Return the "verified_by" of a type of `_linked_types`; one unverified part makes it null. Its origin is no part."""
    texts = [value for _, value in _type_texts(type_record)]
    marks = [value for field in ("roles", "genres", "broader", "similar") for value in type_record[field]]
    return texts[0]["verified_by"] if texts and all(value["verified_by"] for value in [*texts, *marks]) else None


def _judged(entry, dataset, types):
    """Return the record that the mark of the word comes from: for a word of the domain of types its type record."""
    return (types if entry["domain"] == TYPE_DOMAIN else dataset.records).get(entry["id"])


def _is_confirmed(entry):
    values = [value for _, _, value in _searched_values(entry)]
    values += [entry["category"], entry["subcategory"]]
    values += [
        place for place in entry["secondary_categories"]
        if entry["domain"] == TYPE_DOMAIN or not place["value"].startswith(ORIGIN_PREFIX)
    ]
    if entry["usage_count"]:
        values.append(entry["usage_count"])
    return all(value["confirmed_by"] for value in values if not value.get("local_only"))


def _content(value):
    return None if value is None else value["value"]


def _names(entry):
    return {language: _content(entry["names"][language]) for language in name_languages(entry["names"])}


def _origins(entry):
    """Return the ids of the origins of a type, without the prefix, the main one first."""
    places = [entry["subcategory"]["value"], *(place["value"] for place in entry["secondary_categories"])]
    return [*dict.fromkeys(place.removeprefix(ORIGIN_PREFIX) for place in places if place.startswith(ORIGIN_PREFIX))]


def _linked_types(dataset):
    """Return {id: type record} with the links of each type from both sides and the names of the linked types."""
    def link_to(entry_id, link):
        return {**link, "value": entry_id, "names": _names(dataset.entries[entry_id])}

    types = {entry_id: {**record, "broader": [], "narrower": [], "similar": []} for entry_id, record in dataset.types.items()}
    for entry_id, record in dataset.types.items():
        for field, reverse in (("broader", "narrower"), ("similar", "similar")):
            for link in record[field]:
                types[entry_id][field].append(link_to(link["value"], link))
                types[link["value"]][reverse].append(link_to(entry_id, link))
    return types


def _result(entry, record, type_record, field, text, regions):
    """Return a search result; `record` is that of `_judged`, `type_record` that of `_linked_types` or None.

    `regions` is that of the Dataset.
    """
    name, _, language = field.partition(".")
    is_local = name == "descriptions" and entry[name][language].get("local_only")
    return {
        "id": entry["id"],
        "names": _names(entry),
        "danbooru_tag": _content(entry["danbooru_tag"]),
        "usage_count": _content(entry["usage_count"]),
        "confirmed": _is_confirmed(entry),
        "has_record": record is not None,
        "verified_by": _verifier(entry, record),
        "stock_character": type_record and {"origins": _origins(entry), "verified_by": _type_verifier(type_record)},
        **({"regions": _named_regions(record, regions)} if _is_colour_word(entry) else {}),
        "matched_field": field,
        "matched_text": text,
        **({"local_only": True} if is_local else {}),
    }


def _named_regions(record, regions):
    """Return the regions of a colour word, each with its Chinese name and its mark."""
    return [
        {"id": region["value"], "name": regions[region["value"]]["name"]["zh"], "verified_by": region["verified_by"]}
        for region in (record or {}).get("regions", [])
    ]


def _regions_suffix(regions):
    """Return `_named_regions` as shown behind a name, the unverified ones last, or an empty text without any."""
    verified = "、".join(region["name"] for region in regions if region["verified_by"])
    unverified = "、".join(region["name"] for region in regions if not region["verified_by"])
    parts = [verified, unverified and f"{unverified}，{VERIFICATIONS[None]}"]
    return f"（{'；'.join(filter(None, parts))}）" if regions else ""


def _line(result):
    local_mark = [f"符合的文字{LOCAL_ONLY}"] if result.get("local_only") else []
    count = result["usage_count"]
    names = result["names"]
    if result["has_record"]:
        mark = _verification_mark(result)
    else:
        mark = "已確認" if result["confirmed"] else "未確認"
    suffix = _regions_suffix(result.get("regions", []))
    first_name = names["zh"] or (None if names["ja"] else names["en"] or next(filter(None, names.values())))
    japanese = names["ja"] or NO_DATA
    return "\t".join(
        [
            result["id"],
            f"{first_name}{suffix}" if first_name else NO_DATA,
            japanese if first_name else f"{japanese}{suffix}",
            result["danbooru_tag"] or "無 Danbooru 標籤",
            "無使用次數" if count is None else f"使用 {count} 次",
            mark,
            *local_mark,
        ]
    )


def _verification_mark(result):
    return "已查證" if result["verified_by"] else "未查證"


def _styles(arguments, dataset):
    names = {family_id: name["zh"] for family_id, name in dataset.families.items()}
    if arguments.family is None and arguments.group is None:
        families, lines = _overview(names, lambda key: _styles_of(key, None, dataset), "種")
        return 0 if families else 1, {"families": families}, "\n".join(lines) or NO_STYLES

    family_id = group = None
    if arguments.family is not None:
        family_id = _id_named(arguments.family, names)
        if family_id is None:
            known = f"可用的畫風大類：{'、'.join(names.values())}" if names else NO_STYLES
            raise CommandError("unknown_family", f"沒有這個畫風大類\n{known}", families=_named_ids(names))
    if arguments.group is not None:
        group = _id_named(arguments.group, GROUP_NAMES)
        if group is None:
            message = f"沒有這個分組\n可用的分組：{'、'.join(GROUP_NAMES.values())}"
            raise CommandError("unknown_group", message, groups=_named_ids(GROUP_NAMES))

    verified, unverified = _styles_of(family_id, group, dataset)
    empty = f"{'這個畫風大類' if family_id else ''}還沒有{'這個分組的詞' if group else '畫風'}"
    code, listing, lines = _listing(verified, unverified, arguments.all, "種", empty)
    report = {**({"group": group} if group else {}), "family": family_id, **listing}
    if family_id and group:
        count = sum(not style["families"] for styles in _styles_of(None, group, dataset) for style in styles)
        report["without_family"] = count
        if count:
            lines.append(f"另有 {count} 個詞沒有畫風大類；用 --group {GROUP_NAMES[group]} --all 可看全部")
    return code, report, "\n".join(lines)


def _design(arguments, dataset):
    if arguments.place is None:
        places, lines = _overview(DESIGN_PLACES, lambda key: _words_in(key, dataset), "個")
        return 0, {"places": places}, "\n".join(lines)
    place = _id_named(arguments.place, DESIGN_PLACES)
    if place is None:
        message = f"沒有這個設計分類\n可用的設計分類：{'、'.join(DESIGN_PLACES.values())}"
        raise CommandError("unknown_place", message, places=_named_ids(DESIGN_PLACES))
    code, listing, lines = _listing(*_words_in(place, dataset), arguments.all, "個", "這個設計分類還沒有詞")
    return code, {"place": place, **listing}, "\n".join(lines)


def _types(arguments, dataset):
    marks = {  # field of a listed type -> (option, its Chinese name, {id: Chinese name})
        "origins": ("origin", "文化來源", _origin_names(dataset.catalogue)),
        "roles": ("role", "故事作用", TYPE_ROLES),
        "genres": ("genre", "常見題材", TYPE_GENRES),
    }
    wanted = {}  # field -> the id that a listed type must have
    for field, (option, label, names) in marks.items():
        query = getattr(arguments, option)
        if query is not None:
            wanted[field] = _id_named(normalise(query), names)
            if wanted[field] is None:
                message = f"沒有這個{label}：{query}\n可用的{label}：{'、'.join(names.values())}"
                raise CommandError(f"unknown_{option}", message, **{field: _named_ids(names)})
    is_filtered = wanted or arguments.unmarked
    if arguments.unmarked and not wanted.keys() <= {"origins"}:
        raise CommandError("usage", USAGE)
    if arguments.sample is not None and (arguments.sample < 1 or not is_filtered):
        raise CommandError("usage", USAGE)

    listed = [
        {
            "id": entry_id, "names": _names(dataset.entries[entry_id]), "origins": _origins(dataset.entries[entry_id]),
            **{field: [mark["value"] for mark in record[field]] for field in ("roles", "genres")},
            "verified_by": _type_verifier(record),
        }
        for entry_id, record in sorted(_linked_types(dataset).items())
    ]
    unmarked = [item for item in listed if not item["roles"] and not item["genres"]]
    if not is_filtered:
        return _types_overview(listed, len(unmarked), marks)

    matches = [
        item for item in (unmarked if arguments.unmarked else listed)
        if all(mark in item[field] for field, mark in wanted.items())
    ]
    total = len(matches)
    if not total:
        return 1, {"total": 0, "results": []}, "沒有符合全部條件的典型，請減少一個條件"
    results = matches if arguments.sample is None else random.sample(matches, min(arguments.sample, total))
    lines = [f"{total} 筆相符" + (f"，隨機顯示 {len(results)} 筆" if len(results) < total else "")]
    for item in results:
        names = _name_columns(item["names"])
        labels = ["、".join(known[mark] for mark in item[field]) or NO_DATA for field, (_, _, known) in marks.items()]
        lines.append("\t".join([item["id"], *names, *labels, _verification_mark(item)]))
    return 0, {"total": total, "results": results}, "\n".join(lines)


def _types_overview(listed, unmarked_total, marks):
    """Return the exit code, report and text of `types` without an option; `marks` is that of `_types`."""
    report, lines = {}, []
    for field, (_, label, names) in marks.items():
        report[field] = [
            {**named, "total": sum(named["id"] in item[field] for item in listed)} for named in _named_ids(names)
        ]
        lines += [label, *(f"  {item['name']}\t{item['id']}\t{item['total']} 個" for item in report[field])]
    lines.append(f"沒有故事作用也沒有常見題材\t{unmarked_total} 個")
    return 0, {**report, "total": len(listed), "unmarked_total": unmarked_total}, "\n".join(lines)


def _origin_names(catalogue):
    """Return {id without the prefix: Chinese name} of the origins, in catalogue order."""
    return {
        place.removeprefix(ORIGIN_PREFIX): name
        for domain in catalogue["domains"] if domain["id"] == TYPE_DOMAIN
        for place, name in _category_names(domain).items() if place.startswith(ORIGIN_PREFIX)
    }


def _colours(arguments, dataset):
    asked = _asked_region(arguments.region, dataset.regions)
    time = _asked_time(arguments, asked, dataset)
    category, noun = (COMBINATION_CATEGORY, "配色組合") if arguments.combinations else (COLOUR_CATEGORY, "色名")

    wide = dataset.regions[asked]["within"]
    listed = []
    elsewhere_totals = {region: 0 for region in (wide, "international") if region in dataset.regions and region != asked}
    for entry_id, entry in dataset.entries.items():
        if not is_within(entry, category):
            continue
        word = _colour_word(entry, dataset.records.get(entry_id), asked, dataset.regions)
        places = {region["id"] for region in word["regions"]}
        if any(place == asked or dataset.regions[place]["within"] == asked for place in places):
            listed.append(word)
        else:
            for region in places & elsewhere_totals.keys():
                elsewhere_totals[region] += 1
    verified, unverified = _by_mark(listed)
    words = {word["id"]: word for word in [*verified, *unverified]}
    if time:
        periods = {entry_id: word["periods"] for entry_id, word in words.items()}
        groups = grouped(periods, asked, dataset.regions, time["from"], time["to"])
        words = {entry_id: {**words[entry_id], "group": group} for group, ids in groups.items() for entry_id in ids}

    results = list(words.values())
    others = [
        {"id": region, "name": dataset.regions[region]["name"]["zh"], "total": total}
        for region, total in elsewhere_totals.items() if total
    ]
    report = {"region": asked, "time": time, "total": len(results), "results": results, "elsewhere": others}
    lines = [
        f"另有 {other['total']} 個{noun}屬於{'整個' if other['id'] == wide else ''}{other['name']}，沒有列在這裡；"
        f"用 --region {other['id']} 可查看" for other in others
    ]
    if not results:
        return 1, report, "\n".join(["找不到相符的詞\n可以換一個地區，或改查色名或配色組合（--combinations）", *lines])
    title = dataset.regions[asked]["name"]["zh"] + (f"，{_time_text(time, dataset.periods)}" if time else "")
    return 0, report, "\n".join([f"{title}：共 {len(results)} 個{noun}", *_colour_word_lines(results, time, dataset), *lines])


def _asked_region(query, regions):
    names = {region_id: region["name"]["zh"] for region_id, region in regions.items()}
    asked = None if query is None else _id_named(normalise(query), names)
    if asked is None:
        problem = "請用 --region 指定地區" if query is None else f"沒有這個地區：{query}"
        known = "、".join(f"{name}（{region_id}）" for region_id, name in names.items()) or NO_DATA
        raise CommandError("unknown_region", f"{problem}\n可用的地區：{known}", regions=_named_ids(names))
    return asked


def _asked_time(arguments, asked, dataset):
    """Return the "time" of the report of `colours`; raise CommandError when the year or period cannot be used."""
    if arguments.year is not None:
        try:
            year = int(arguments.year)
        except ValueError:
            year = 0
        if year == 0 or arguments.period is not None:
            raise CommandError(
                "usage", "年份寫成不是 0 的整數，西元前寫成負數，例如 --year 1780 或 --year -200\n--year 和 --period 只能用其中一個"
            )
        return {"period": None, "from": year, "to": year}
    if arguments.period is None:
        return None
    query = normalise(arguments.period)
    known = [period for period in dataset.periods.values() if bears_on(period["region"], asked, dataset.regions)]
    matches = [period for period in known if query in (normalise(period["id"]), normalise(period["name"]["zh"]))]
    matches = [period for period in matches if period["region"] == asked] or matches
    if len(matches) == 1:
        return {"period": matches[0]["id"], "from": matches[0]["from"], "to": matches[0]["to"]}
    error, listed = ("ambiguous_period", matches) if matches else ("unknown_period", known)
    if matches:
        rows = [f"  {period['id']}\t{dataset.regions[period['region']]['name']['zh']}" for period in matches]
        message = "\n".join([f"不只一個時代叫做「{arguments.period}」，請把編號寫在 --period 後面：", *rows])
    else:
        names = "、".join(dict.fromkeys(period["name"]["zh"] for period in known)) or f"{NO_DATA}，請改用 --year"
        message = f"{dataset.regions[asked]['name']['zh']}沒有這個朝代或時代：{arguments.period}\n可用的朝代或時代：{names}"
    raise CommandError(error, message, periods=_named_ids({period["id"]: period["name"]["zh"] for period in listed}))


def _colour_word(entry, record, asked, regions):
    """Return a result of `colours` without its group."""
    periods = [
        {**period["value"], "verified_by": period["verified_by"]} for period in (record or {}).get("periods", [])
        if bears_on(period["value"]["region"], asked, regions)
    ]
    return {**_listed_word(entry, record), "regions": _named_regions(record, regions), "periods": periods, "group": None}


def _colour_word_lines(words, time, dataset):
    """Return a line for each of the listed `words`, with a time below the lines of all groups."""
    def line(word):
        periods = [
            _period_text(period, dataset.regions) + ("" if period["verified_by"] else f"，{VERIFICATIONS[None]}")
            for period in word["periods"]
        ]
        columns = [word["id"], *_name_columns(word["names"]), _regions_suffix(word["regions"]), _verification_mark(word)]
        return "\t".join([*columns, f"年代：{'；'.join(periods) or NO_DATA}"])

    if not time:
        return [line(word) for word in words]
    lines = []
    for group, name in GROUPS.items():
        members = [line(word) for word in words if word["group"] == group]
        note = "（只表示年代資料不足以判斷，不表示不適合）" if group == "unknown" else ""
        lines += [f"{name}：{len(members)} 個{note}", *members]
    return lines


def _time_text(time, periods):
    if time["period"] is None:
        return _year_text(time["from"])
    return f"{periods[time['period']]['name']['zh']}（{_year_text(time['from'])}～{_year_text(time['to'])}）"


def _listing(verified, unverified, with_unverified, counter, empty):
    """Return the exit code, the totals and results of the report, and the lines; `empty` is the line without words."""
    listed = [*verified, *unverified] if with_unverified else verified
    lines = [_word_line(word) for word in listed]
    if not verified and not unverified:
        lines.append(empty)
    elif unverified and not with_unverified:
        lines.append(f"另有 {len(unverified)} {counter}未查證；加上 --all 可看全部")
    totals = {"verified_total": len(verified), "unverified_total": len(unverified)}
    return 0 if verified or unverified else 1, {**totals, "results": listed}, lines


def _id_named(query, names):
    """Return the id in `names`, {id: name}, that has `query` as its id or name, or None."""
    return next((key for key, name in names.items() if query in (normalise(key), normalise(name))), None)


def _named_ids(names):
    return [{"id": key, "name": name} for key, name in names.items()]


def _overview(names, words_of, counter):
    """Return the totals and the line of each id in `names`; `words_of` gives its verified and unverified words."""
    totals, lines = [], []
    for key, name in names.items():
        verified, unverified = map(len, words_of(key))
        totals.append({"id": key, "name": name, "verified_total": verified, "unverified_total": unverified})
        lines.append(f"{name}\t已查證 {verified} {counter}\t未查證 {unverified} {counter}")
    return totals, lines


def _styles_of(family_id, group, dataset):
    """Return the verified and the unverified styles, each sorted by id.

    A family or group that is None does not limit them. An entry without a record
    is unverified and in no family.
    """
    styles = []
    for entry_id, entry in dataset.entries.items():
        record = dataset.records.get(entry_id)
        families = record["families"]["value"] if record and "families" in record else []
        in_family = family_id is None or family_id in families
        if in_family and (group is None or group in entry_groups(entry, dataset.groups)):
            styles.append({**_listed_word(entry, record), "families": families})
    return _by_mark(styles)


def _words_in(place, dataset):
    """Return the verified and the unverified words of this place, each sorted by id."""
    return _by_mark(
        _listed_word(entry, dataset.records.get(entry_id))
        for entry_id, entry in dataset.entries.items() if f"design/{place}" in _subcategories(entry)
    )


def _listed_word(entry, record):
    return {
        "id": entry["id"], "names": _names(entry), "has_record": record is not None, "verified_by": _verifier(entry, record),
    }


def _by_mark(words):
    """Return the verified and the unverified ones of the listed `words`, each sorted by id."""
    verified, unverified = [], []
    for word in sorted(words, key=lambda word: word["id"]):
        (verified if word["verified_by"] else unverified).append(word)
    return verified, unverified


def _name_columns(names):
    """Return the Chinese, Japanese and English columns; the first holds another name when all three are empty."""
    columns = [names[language] for language in LANGUAGES]
    if not any(columns):
        columns[0] = next(filter(None, names.values()))
    return [column or NO_DATA for column in columns]


def _word_line(word):
    names = _name_columns(word["names"])
    return "\t".join([word["id"], *names, _verification_mark(word)])


def _show(arguments, dataset):
    query = _known_spelling(dataset, arguments.query)
    entry = merged_into = None
    reason = dataset.excluded.get(query)
    if reason is not None:
        status, text = "excluded", f"已排除：{reason}"
    elif query in dataset.retired:
        status, text = "retired", "這筆詞彙已移除"
        successor = dataset.successors.get(query)
        if successor:
            merged_into = {"id": successor, "names": _names(dataset.entries[successor])}
            text = f"這筆詞彙已併入：{_linked_name(merged_into, successor)}；用 ekotoba show {successor} 查看"
    else:
        entry = dataset.entries.get(query)
        if entry is None and query not in dataset.held:
            entry = _entry_with_tag(dataset, query)
        status, text = "found" if entry else "not_found", "找不到這筆詞彙"
    record = used_by = type_record = None
    originators, regional_forms, regional_form_of = [], [], []
    colour_report = {}
    if entry:
        groups = entry_groups(entry, dataset.groups)
        types = _linked_types(dataset)
        type_record = types.get(entry["id"])
        record = _record_details(dataset.records.get(entry["id"]), _verifier(entry, _judged(entry, dataset, types)), dataset)
        originators = _linking_to(entry["id"], "created", dataset)
        forms = _linking_to(entry["id"], "regional_form_of", dataset)
        regional_forms = _linked_words((form["id"] for form in forms), types, dataset)
        generics = record.get("regional_form_of", []) if record else []
        regional_form_of = _linked_words((link["value"] for link in generics), types, dataset)
        link_lines = [
            *_originator_lines(originators, entry, dataset),
            *(_marked_line("地區版本", word) for word in regional_forms),
            *(_marked_line("通用詞", word) for word in regional_form_of),
        ]
        if is_within(entry, COLOUR_CATEGORY):
            used_in = _combinations_with(entry["id"], dataset)
            colour_report = {"used_in": used_in}
            link_lines[:0] = [_marked_line("用於配色", word) for word in used_in] or [f"用於配色：{NO_DATA}"]
        if "technique" in groups:
            used_by = _users_of(entry["id"], dataset)
        entry = _details(entry, dataset.catalogue)
        text = _details_text(entry, dataset.sources)
        if record:
            text += "\n" + _record_text(record, groups, link_lines, dataset)
        else:
            text = "\n".join([text, *link_lines])
        if used_by is not None:
            text += "\n" + _users_text(used_by)
        if type_record:
            text += "\n" + _type_text(type_record, dataset.sources)
    report = {
        "status": status, "reason": reason, "entry": entry, "record": record, "type": type_record,
        "used_by": used_by,
        "originators": originators, "regional_forms": regional_forms, "regional_form_of": regional_form_of,
        **colour_report, "merged_into": merged_into,
    }
    return 0 if entry else 1, report, text


def _users_of(technique_id, dataset):
    """Return the `used_by` list of the show report."""
    return [
        user
        for user in _linking_to(technique_id, "techniques", dataset)
        if entry_groups(dataset.entries[user["id"]], dataset.groups) & {"style", "concept"}
    ]


def _linking_to(linked_id, field, dataset):
    """Return the entries whose record names `linked_id` in `field`, each with the mark of that link, sorted by id."""
    return [
        {
            "id": entry_id, "names": _names(dataset.entries[entry_id]), "verified_by": link["verified_by"],
            **{field: link[field] for field in ("credit_note",) if field in link},
        }
        for entry_id, record in sorted(dataset.records.items())
        for link in record.get(field, [])
        if link["value"] == linked_id
    ]


def _combinations_with(colour_id, dataset):
    """Return the combinations with this member colour, each once with the best mark of its accounts, sorted by id."""
    found = []
    for entry_id, record in sorted(dataset.records.items()):
        marks = [
            account["verified_by"] for account in record.get("colour_sets", [])
            if any(member["colour"] == colour_id for member in account["value"])
        ]
        if marks:
            verified_by = next(filter(None, marks), None)
            found.append({"id": entry_id, "names": _names(dataset.entries[entry_id]), "verified_by": verified_by})
    return found


def _linked_words(entry_ids, types, dataset):
    """Return these entries, each with the mark of the word itself, in the given order."""
    return [
        {"id": entry["id"], "names": _names(entry), "verified_by": _verifier(entry, _judged(entry, dataset, types))}
        for entry in map(dataset.entries.get, entry_ids)
    ]


def _marked_line(label, item):
    notes = [VERIFICATIONS[item["verified_by"]], *_credit_notes(item)]
    return f"{label}：{_linked_name(item, item['id'])}［{'；'.join(notes)}］"


def _credit_notes(link):
    """Return the note on who shares or disputes the credit for a creation, as a list of at most one text."""
    return [f"歸屬說明：{link['credit_note']}"] if "credit_note" in link else []


def _is_invention(creator, entry, dataset):
    """Return whether `entry`, which the creator with this record created, is a technique, style or material by an inventor."""
    can_be_invented = (
        entry["category"]["value"] == "style"
        or _subcategories(entry) & INVENTED_PLACES
        or "technique" in entry_groups(entry, dataset.groups)
    )
    return bool(can_be_invented) and any(role["value"] == "inventor" for role in creator["role"])


def _subcategories(entry):
    """Return the ids of the main subcategory and the secondary categories."""
    return {place["value"] for place in (entry["subcategory"], *entry["secondary_categories"])}


def _originator_lines(originators, entry, dataset):
    lines = []
    for creator in originators:
        label = "發明者" if _is_invention(dataset.records[creator["id"]], entry, dataset) else "設計者"
        lines.append(_marked_line(label, creator))
    return lines


def _users_text(used_by):
    label = "慣用此技法的風格"
    return "\n".join(_marked_line(label, user) for user in used_by) or f"{label}：{NO_DATA}"


def _linked_name(item, entry_id):
    return f"{next(filter(None, item['names'].values()))}（{entry_id}）"


def _tag_form(text):
    """Return `text` normalised for a tag comparison, with hyphens and underscores as spaces."""
    return normalise(text.replace("-", " "))


def _known_spelling(dataset, query):
    """Return `query` or, if nothing has that name, the excluded or held tag that differs in delimiters only.

    A name covers an entry's Danbooru tag or alias under either delimiter spelling.
    """
    exact = (dataset.excluded, dataset.held, dataset.retired, dataset.entries)
    if (
        any(query in names for names in exact)
        or _entry_with_tag(dataset, query)
        or _untagged_entry_named(dataset, query)
    ):
        return query
    blocked = {_tag_form(tag): tag for tag in [*sorted(dataset.held), *dataset.excluded]}
    return blocked.get(_tag_form(query), query)


def _entry_with_tag(dataset, query):
    """Return the entry whose Danbooru tag or, failing that, tag alias is `query` or differs from it only in delimiters, or None."""
    tagged = [entry for entry in dataset.entries.values() if entry["danbooru_tag"]]
    for entry in tagged:
        if _tag_form(entry["danbooru_tag"]["value"]) == _tag_form(query):
            return entry
    for entry in tagged:
        if any(_tag_form(alias["value"]) == _tag_form(query) for alias in entry["tag_aliases"]):
            return entry
    return None


def _category_names(domain):
    """Return {id: Chinese name} of the categories and subcategories."""
    return {
        item["id"]: item["name"]["zh"]
        for category in domain["categories"] for item in (category, *category["subcategories"])
    }


def _details(entry, catalogue):
    """Return the `entry` object of the show report."""
    domain = next(domain for domain in catalogue["domains"] if domain["id"] == entry["domain"])
    names = {}
    for named_domain in (*catalogue["domains"], domain):  # an origin belongs to another domain; its own names come last
        names.update(_category_names(named_domain))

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


def _record_details(record, verified_by, dataset):
    """Return the `record` object of the show report; `verified_by` is the mark of the word."""
    if record is None:
        return None
    details = {**record, "verified_by": verified_by}
    for field in ("techniques", "creators", "created"):
        if field in record:
            details[field] = [{**link, "names": _names(dataset.entries[link["value"]])} for link in record[field]]
    if "regions" in record and _is_colour_word(dataset.entries[record["id"]]):
        details["regions"] = [
            {**region, "name": dataset.regions[region["value"]]["name"]["zh"]} for region in record["regions"]
        ]
        details["colour_sets"] = [
            {**account, "value": [
                {**member, "names": _names(dataset.entries[member["colour"]]) if member["colour"] else None}
                for member in account["value"]
            ]}
            for account in record["colour_sets"]
        ]
    if "role" in record:
        details["role"] = [{**role, "label": ROLES[role["value"]]} for role in record["role"]]
        for link in details["created"]:
            linked = dataset.records.get(link["value"])
            link["visual_traits"] = linked["visual_traits"] if linked else dict.fromkeys(LANGUAGES)
    return details


def _details_text(entry, sources):
    fields = [
        ("分類", [entry["category"]]),
        ("子分類", [entry["subcategory"]]),
        ("次要分類", entry["secondary_categories"]),
        *(
            (f"{LANGUAGE_NAMES.get(language, language)}名稱", [entry["names"][language]])
            for language in name_languages(entry["names"])
        ),
        *(
            (f"{LANGUAGE_NAMES.get(language, language)}同義詞", entry["synonyms"][language])
            for language in name_languages(entry["synonyms"])
        ),
        *((f"{LANGUAGE_NAMES[language]}來源說明", [entry["descriptions"][language]]) for language in LANGUAGES),
        ("Danbooru 標籤", [entry["danbooru_tag"]]),
        ("標籤別名", entry["tag_aliases"]),
        ("使用次數", [entry["usage_count"]]),
    ]
    tag_state = "有 Danbooru 標籤" if entry["danbooru_tag"] else "無 Danbooru 標籤"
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
        _article_text(value["article_url"]) if value.get("article_url") else None,
        f"版本：{value['revision']}" if value.get("revision") else None,
        LOCAL_ONLY if value.get("local_only") else None,
    ]
    return f"{value.get('name', value['value'])}［{'；'.join(note for note in notes if note)}］"


def _article_text(url):
    book = _book_page(url)
    return f"書籍：{'，'.join(book)}" if book else f"條目：{url}"


def _book_page(url):
    """Return the page and ISBN of a book address as shown to the user, or None for a web address."""
    book = BOOK_ADDRESS.fullmatch(url)
    return (f"第 {book[2]} 頁", f"ISBN {book[1]}") if book else None


def _record_text(record, groups, link_lines, dataset):
    """Return the lines of a record; `groups` are those of its entry. `link_lines` come before the sources."""
    references = {}

    def line(label, text, value):
        return _judged_line(label, text, value, references, dataset.sources)

    def text_lines(field, title):
        for language in LANGUAGES:
            label, value = f"{LANGUAGE_NAMES[language]}{title}", record[field][language]
            yield line(label, value["value"], value) if value else f"{label}：{NO_DATA}"

    entry = dataset.entries[record["id"]]
    is_style, is_creator = "families" in record, "role" in record
    is_colour = "regions" in record and _is_colour_word(entry)
    has_text = any([*record["historical_background"].values(), *record["visual_traits"].values()])
    lines = [] if has_text or record["verified_by"] or is_colour else [VERIFICATIONS[None]]
    if is_creator:
        lines += [line("角色", role["label"], role) for role in record["role"]] or [f"角色：{NO_DATA}"]
    original_name = record["original_name"]
    if original_name:
        language = LANGUAGE_NAMES.get(original_name["language"], original_name["language"])
        lines.append(line("原文名稱", f"{original_name['value']}（{language}）", original_name))
    else:
        lines.append(f"原文名稱：{NO_DATA}")
    if is_style:
        families = "、".join(dataset.families[family_id]["zh"] for family_id in record["families"]["value"])
        lines.append(line("畫風大類", families, record["families"]))
    if is_colour:
        lines += _colour_lines(record, entry, line, text_lines, dataset.regions)
    else:
        lines += [*text_lines("historical_background", "歷史背景"), *text_lines("visual_traits", "視覺特徵")]
    if is_style:
        conditions = record["conditions"]
        if conditions is None:
            lines.append("必要條件：未整理")
        else:
            for language in LANGUAGES:
                value = conditions[language]
                lines.append(line(f"{LANGUAGE_NAMES[language]}必要條件", "、".join(value["value"]) or "無", value))
        for field, label in (("techniques", "慣用技法"), ("creators", "相關創作者")):
            for link in record[field]:
                lines.append(line(label, _linked_name(link, link["value"]), link))
            # A technique or concept is not expected to have techniques, so none is no gap there.
            if not record[field] and (field == "creators" or "style" in groups):
                lines.append(f"{label}：{NO_DATA}")
    for link in record["created"] if is_creator else ():
        is_invention = _is_invention(record, dataset.entries[link["value"]], dataset)
        label, title = ("創造的技術", "視覺效果") if is_invention else ("設計的作品", "視覺特徵")
        lines.append(line(label, _linked_name(link, link["value"]), link))
        lines.extend(_effect_lines(title, link["visual_traits"]))
    lines.extend(link_lines)
    passages = {}  # url -> its lines, each once, also when it supports several fields
    for item in record["source_paraphrase"]:
        passages.setdefault(item["url"], {})[f"來源改寫（非原文）：{item['text']}"] = None
    paraphrased = set(passages)
    quotes = [(item["url"], item["quote"]) for item in record["source_quotes"] if item["quote"]]
    for item in record["source_quotes"]:
        if item["quote"] is None and item["url"] in paraphrased:
            continue  # the paraphrase stands in for the quote
        if item["quote"] and any(
            url == item["url"] and item["quote"] != quote and item["quote"] in quote for url, quote in quotes
        ):
            continue  # a longer quote of the same page holds these words
        if item["quote"] is None:
            is_banned_book = item["reason"] == REUSE_BANNED and _book_page(item["url"])
            reason = "不收錄書籍原文" if is_banned_book else NO_QUOTE_REASONS.get(item["reason"], item["reason"])
            text = f"（無原句：{reason}）"
        else:
            text = f"來源原句：{item['quote']}"
        passages.setdefault(item["url"], {})[text] = None
    for number, page in enumerate(references.values(), 1):
        lines.append(_page_line(number, page))
        lines.extend(passages.pop(page["url"], ()))
    if is_colour:
        lines.append(f"整筆詞彙：{_verification_mark(record)}")
    return "\n".join(lines)


def _colour_lines(record, entry, line, text_lines, regions):
    """Return the lines of the texts and colour fields of a colour name or combination, in the order of display.

    `line` and `text_lines` are those of `_record_text`; `record` has the names that `_record_details` adds.
    """
    def value_lines(label, values, text_of):
        return [line(label, text_of(value), value) for value in values] or [f"{label}：{NO_DATA}"]

    is_combination = is_within(entry, COMBINATION_CATEGORY)
    lines = [*text_lines("name_origin", "命名由來")]
    if record["readings"] or not is_combination:
        lines += value_lines(
            "讀音", record["readings"], lambda reading: f"{reading['value']}（{LANGUAGE_NAMES[reading['language']]}）"
        )
    lines += value_lines("地區", record["regions"], lambda region: region["name"])
    lines += value_lines("年代", record["periods"], lambda period: _period_text(period["value"], regions))
    lines += text_lines("historical_background", "歷史背景")
    lines += text_lines("cultural_meaning", "文化意義")
    lines += text_lines("visual_traits", "視覺特徵")
    if is_combination:
        return lines + value_lines(
            "組成顏色", record["colour_sets"], lambda account: "、".join(map(_member_text, account["value"]))
        )
    colour = record["reference_colour"]
    return lines + value_lines("參考色碼", [colour] if colour else [], lambda colour: f"{colour['value']}（參考值）")


def _period_text(period, regions):
    """Return the region, era, years and kind of a period of a colour word, and whether the years are only bounds."""
    first, last = period["from"], period["to"]
    if first is None:
        years = f"最晚 {_year_text(last)}"
    elif last is None:
        years = f"{_year_text(first)}起"
    else:
        years = _year_text(first) if first == last else f"{_year_text(first)}～{_year_text(last)}"
    kind = "流行" if period["kind"] == "fashion" else "已在使用" if first is None else "開始使用"
    parts = [regions[period["region"]]["name"]["zh"], f"{period['name']}（{years}）" if period["name"] else years, kind]
    if period["years_from"] == "period-table":
        parts.append("年份為朝代或世紀的起訖")
    return "，".join(parts)


def _year_text(year):
    return f"西元前 {-year} 年" if year < 0 else f"{year} 年"


def _member_text(member):
    """Return a member colour of a combination: its role, and its name with its id, or else the words of the source."""
    name = _linked_name(member, member["colour"]) if member["colour"] else member["wording"]
    return f"{member['role']}：{name}" if member["role"] else name


def _judged_line(label, text, value, references, sources):
    """Return the line of a record value, and add its pages to `references`.

    `references` is {url: its page as first cited}; the order gives the numbers.
    """
    notes = [f"來源：{sources[value['source']]['name']}"]
    if value["verified_by"] != "user":  # a correction by the user replaces what the AI wrote
        notes.append(ORIGIN_MARKS[value["origin"]])
    notes.append(VERIFICATIONS[value["verified_by"]])
    for page in value["references"]:
        references.setdefault(page["url"], page)
    if value["references"]:
        urls = list(references)
        numbers = dict.fromkeys(urls.index(page["url"]) + 1 for page in value["references"])
        notes.append(f"依據 {'、'.join(map(str, numbers))}")
    if value["origin_language_note"]:
        notes.append(f"沒有可用的原生語言來源：{value['origin_language_note']}")
    notes += _credit_notes(value)
    return f"{label}：{text}［{'；'.join(note for note in notes if note)}］"


def _page_line(number, page):
    language = LANGUAGE_NAMES.get(page["language"], page["language"])
    address = "\t".join(_book_page(page["url"]) or [page["url"]])
    return f"依據 {number}：{page['title']}\t{address}\t{language}\t取得日期 {page['retrieved']}"


def _type_text(type_record, sources):
    """Return the lines of a type of `_linked_types`; its pages are numbered apart from those of the record."""
    references = {}
    lines = ["角色典型"]

    def add(label, items):
        """Add the line of each (text, record value), or one that says there is none."""
        lines.extend([_judged_line(label, *item, references, sources) for item in items] or [f"{label}：{NO_DATA}"])

    def add_text(label, text, period=None):
        """Add the Chinese line, and below it those of the other languages there are."""
        for language in LANGUAGES:
            value = text[language]
            if value or language == "zh":
                content = value and (f"{period[language]}：{value['value']}" if period else value["value"])
                add(label if language == "zh" else f"  {LANGUAGE_NAMES[language]}", [(content, value)] if value else [])

    for field, label, names in (("roles", "故事作用", TYPE_ROLES), ("genres", "常見題材", TYPE_GENRES)):
        add(label, [(names[mark["value"]], mark) for mark in type_record[field]])
    add_text("個性與行為", type_record["personality"])
    for look in type_record["looks"]:
        add_text("常見樣子", look["text"], look["period"])
    if not type_record["looks"]:
        add("常見樣子", [])
    add_text("可以改的部分", type_record["variations"])
    add_text("故事作用與觀眾預期", type_record["expectation"])
    for field, label in (("broader", "上層典型"), ("narrower", "下層典型"), ("similar", "相近典型")):
        add(label, [(_linked_name(link, link["value"]), link) for link in type_record[field]])
    lines += [_page_line(number, page) for number, page in enumerate(references.values(), 1)]
    return "\n".join(lines)


def _effect_lines(title, traits):
    """Return the lines with the trait texts of an entry that a creator created."""
    lines = [
        f"  {LANGUAGE_NAMES[language]}{title}：{value['value']}［{VERIFICATIONS[value['verified_by']]}］"
        for language, value in traits.items() if value
    ]
    return lines or [f"  {title}：{NO_DATA}"]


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
    spellings = _spellings(dataset)
    results = [_checked(tag, spellings, dataset) for tag in arguments.tags]
    code = 0 if all(result["status"] == "confirmed" for result in results) else 1
    report = {"schema_version": CHECK_SCHEMA_VERSION, "results": results}
    return code, report, "\n".join(_checked_text(result) for result in results)


def _checked(tag, spellings, dataset):
    """Return the result of the check report for one tag."""
    result = {
        "query": tag, "status": "not_found", "canonical_tag": None, "entry_id": None,
        "reason": None, "note": None, "candidates": [],
    }
    query = _known_spelling(dataset, normalise(tag))
    if query in dataset.excluded:
        return {**result, "reason": dataset.excluded[query]}
    if query in dataset.held:
        return {**result, "note": "awaiting_exclusion_review"}
    entry = _entry_with_tag(dataset, query)
    if entry:
        return {**result, "status": "confirmed", "canonical_tag": entry["danbooru_tag"]["value"], "entry_id": entry["id"]}
    candidates = [
        {"id": entry["id"], "names": _names(entry), "danbooru_tag": _content(entry["danbooru_tag"])}
        for entry in _similar_entries(_tag_form(query), spellings)
    ]
    return {**result, "status": "candidate", "candidates": candidates} if candidates else result


def _spellings(dataset):
    """Return {spelling: [entry]} of all names, synonyms, tags and aliases, the most used entries first."""
    spellings = {}
    for entry in sorted(dataset.entries.values(), key=lambda entry: -(_content(entry["usage_count"]) or 0)):
        values = [entry["danbooru_tag"], *entry["tag_aliases"], *entry["names"].values(), *sum(entry["synonyms"].values(), [])]
        for form in {_tag_form(value["value"]): None for value in values if value}:
            spellings.setdefault(form, []).append(entry)
    return spellings


def _similar_entries(form, spellings):
    """Return the entries that `check` offers for a tag form that is no tag, nearest first."""
    words = set(form.split())
    close = difflib.get_close_matches(form, spellings, n=len(spellings), cutoff=SIMILAR)
    containing = [spelling for spelling in spellings if len(words) > 1 and words <= set(spelling.split())]
    nearest = [form, *close, *sorted(containing, key=len)]
    entries = {entry["id"]: entry for spelling in nearest for entry in spellings.get(spelling, [])}
    return list(entries.values())[:CANDIDATES_SHOWN]


def _checked_text(result):
    tag = result["query"]
    if result["status"] == "confirmed":
        return f"確認\t{tag}\t{result['canonical_tag']}"
    if result["status"] == "candidate":
        lines = [
            f"  {found['danbooru_tag'] or '沒有對應的 Danbooru 標籤'}\t{_linked_name(found, found['id'])}"
            for found in result["candidates"]
        ]
        return "\n".join([f"候選\t{tag}\t未獲確認，只是寫法或名稱相近", *lines])
    if result["reason"] is not None:
        return f"找不到\t{tag}\t已排除：{result['reason']}"
    review = "。等待排除審查" if result["note"] else ""
    return f"找不到\t{tag}\t這只代表資料集中沒有，不代表標籤不存在{review}"


def _untagged_entry_named(dataset, query):
    """Return the lowest id of an entry without a tag that has this English name or synonym."""
    matches = [
        entry["id"]
        for entry in dataset.entries.values()
        if not entry["danbooru_tag"]
        and any(
            normalise(value["value"]) == query
            for value in [entry["names"]["en"], *entry["synonyms"]["en"]]
            if value
        )
    ]
    return min(matches, default=None)
