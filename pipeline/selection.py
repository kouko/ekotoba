"""List the candidate terms for the judges, and record their verdicts.

`list_candidates` shows what a judge needs. `record` checks the verdicts and
writes the stored decisions that `pipeline.build` reads: selection.jsonl,
decisions.jsonl, exclusions.jsonl and held.jsonl, all sorted. Both read the
inputs folder and the cache of `pipeline.sources`, and use no network. Keys and
tags are compared after `normalise`. Both need the count source, so they refuse once
it was removed.

Candidates are the general tags used at least THRESHOLD times in any list that
counts tags, as `read_claims` decides, the medium tags of the meta category, and
the terms of style-terms.jsonl. The most used comes first, terms without a count
last, and equal ones are in the order of their keys.
A candidate is a dict of
    key           the anime tag, or the authored key of a term
    tag, count    null for a term without an anime tag
    aliases       [tag alias]
    names, synonyms, descriptions   {"zh", "ja", "en"}: [{"value", "source"}]
    rule          null or {"result", "reason"}, see below
    kept_out      names and aliases of a reviewed tag that an "exclude" rule
                  matches. They get their own rows in exclusions.jsonl
Descriptions include the Danbooru wiki text, which must not be committed.

A verdict is a dict of "key", "verdict" and, depending on the verdict,
    "select"      "category", "subcategory", "derived_from": [source id], and
                  optionally "secondary_categories": [id], "exception_reason",
                  which more than two of them need, and "reason"
    "reject", "exclude", "review"   "reason", which must not quote the wiki
    "hold"        optionally "reason": the tag awaits exclusion review

The inputs folder holds, besides the files that `pipeline.build` describes:

exclusion-rules.json  {"rules": [rule], "harmless": [term], "reviewed": [review]}
    rule          {"result", "reason", "in": [part], "terms": [term]} and
                  optionally "keys": [key]. It matches a candidate with one of
                  the keys, or with a term in one of the parts: "key",
                  "aliases", "names", "synonyms", "descriptions". The first
                  rule that matches counts
    result        "exclude": kept out of the dataset. "reject": not
                  vocabulary. Both are final. "check": the rule flags the
                  candidate for the judge's decision
    term          matches whole words if it is ASCII, else any part of the text
    harmless      phrases that are taken out of the text before it is matched
    review        {"key", "reason"}: this tag was looked at, so an "exclude"
                  rule does not settle it and the judge decides
style-terms.jsonl     optional: {"key"} and, if the term has an anime tag,
                  "danbooru_tag", the same as the key (another tag belongs in
                  mappings.jsonl); optionally "names":
                  {language: text}, shown to the judge only. The build takes its
                  names from claims and corrections

categories.json may give a subcategory its own "holds", and a main category
"serves": {skill: use}. The id of a main category occurs in one domain only, so
the category of a verdict also says in which domain the entry is. Its secondary
categories are of that domain, or subcategories of "stock-characters": the origins
of a word that is also a type.

Rows of exclusions.jsonl, and rejected or review rows of selection.jsonl, also
have "origin": "rule" or "ai". What a rule decided is decided again on every run.

Ids are "ek-" and six digits. New ones continue after the highest id ever given,
in the order of the candidates. An id stays with its key: it is retired when the
key is no longer selected, and comes back with it. A rejected or review outcome
of such a key is in a second row, without id. The row of a retired id may have
"merged_into", the id of the entry that replaced it. It is written by hand and
stays until the key is selected again.
"""

import csv
import json
from collections import Counter
from pathlib import Path

from ekotoba.dataset import LANGUAGES, TYPE_DOMAIN, normalise
from pipeline.files import read_rows
from pipeline.rules import finder, read_rules
from pipeline.sources import COUNT_SOURCE, META, THRESHOLD, locked, read_claims, read_register, read_wiki

MEDIUM_ENDINGS = ("(medium)", " media")
CORE_SIZE = 300
OWN_SOURCE = "ekotoba"
TEXT_FIELDS = ("names", "synonyms", "descriptions")

# Verdict -> the fields it needs and those it may have, besides "key" and "verdict".
VERDICTS = {
    "select": ({"category", "subcategory", "derived_from"}, {"secondary_categories", "exception_reason", "reason"}),
    "reject": ({"reason"}, set()),
    "exclude": ({"reason"}, set()),
    "hold": (set(), {"reason"}),
    "review": ({"reason"}, set()),
}
STATUS_VERDICTS = {"selected": "select", "rejected": "reject", "review": "review"}
# What a judge may still say about a candidate that a rule settled.
FINAL = {"exclude": ("exclude",), "reject": ("reject", "exclude")}


class SelectionError(Exception):
    """The verdicts or the stored files are incomplete or contradict each other."""


def list_candidates(inputs, cache):
    """Return the candidates with the result of the rules."""
    inputs = Path(inputs)
    snapshots = read_register(inputs)["snapshots"]
    _check(COUNT_SOURCE in snapshots, f"verdicts need the tags and counts of {COUNT_SOURCE}, which was removed")
    facts = _facts(read_claims(inputs, cache))
    terms = _read_style_terms(inputs, facts)
    meta = _meta_tags(snapshots, cache)
    chosen = set(terms)
    for key, candidate in facts.items():
        if candidate["tag"] is None or normalise(candidate["tag"]) != key:  # a mapped tag makes no candidate
            continue
        if key.endswith(MEDIUM_ENDINGS) if key in meta else candidate["count"] >= THRESHOLD:
            chosen.add(key)
    for key, term in terms.items():
        candidate = facts.setdefault(key, _candidate(term["key"]))
        for language, name in term.get("names", {}).items():
            candidate["names"].setdefault(language, []).append({"value": name, "source": OWN_SOURCE})
    for row in read_wiki(inputs, cache):
        if normalise(row["tag"]) in chosen:
            facts[normalise(row["tag"])]["descriptions"]["en"].append({"value": row["value"], "source": row["source"]})

    judge = _rules(inputs)
    for key in chosen:
        facts[key]["rule"], facts[key]["kept_out"] = judge(facts[key])
    return [facts[key] for key in sorted(chosen, key=lambda key: (-(facts[key]["count"] or 0), key))]


def record(inputs, cache, verdicts, partial=False, choose_core=False):
    """Store the verdicts and return the counts.

    A candidate without a new verdict keeps its stored outcome, or gets the one
    that a rule settles. If it has neither, that is an error, unless the set is
    `partial`. A run that is not partial also retires the selected keys that are
    no longer candidates, and fixes the core: the CORE_SIZE most used selected
    tags. A fixed core stays until `choose_core` asks for a new one.

    Nothing is written if anything is wrong. In the result "rules" counts what
    the rules settled, and "verdicts" what the judges did.
    """
    with locked(inputs):
        return _record(Path(inputs), cache, verdicts, partial, choose_core)


def _record(inputs, cache, verdicts, partial, choose_core):
    candidates = {normalise(candidate["key"]): candidate for candidate in list_candidates(inputs, cache)}
    given = _check_verdicts(verdicts, candidates)
    stored = _read_stored(inputs)
    outcomes = _merge(candidates, given, stored["outcomes"], partial)
    undecided = [candidate["key"] for key, candidate in candidates.items() if key not in outcomes]
    _check(partial or not undecided, f"no verdict for {', '.join(undecided)}")
    selected = {key: outcome for key, outcome in outcomes.items() if outcome["verdict"] == "select"}
    places = _places(inputs)
    for outcome in selected.values():
        _check_place(outcome, places)

    ids, core = dict(stored["ids"]), stored["core"]
    last = max((int(entry_id.removeprefix("ek-")) for entry_id in ids.values()), default=0)
    new = [key for key in candidates if key in selected and key not in ids]
    ids.update((key, f"ek-{number:06}") for number, key in enumerate(new, last + 1))
    if choose_core or not (partial or core):
        core = set([key for key in candidates if key in selected and candidates[key]["count"] is not None][:CORE_SIZE])

    exclusions, held = _blocked_rows(candidates, outcomes, stored)
    _write_all(inputs, {
        "selection.jsonl": _selection_rows(outcomes, ids, core, stored),
        "decisions.jsonl": [_decision(selected[key], places) for key in sorted(selected)],
        "exclusions.jsonl": exclusions,
        "held.jsonl": held,
    })
    decided = [outcomes[key] for key in candidates if key in outcomes]
    return {
        "candidates": len(candidates),
        "undecided": undecided,
        "rules": _count(outcome["verdict"] for outcome in decided if outcome["origin"] == "rule"),
        "verdicts": _count(outcome["verdict"] for outcome in decided if outcome["origin"] != "rule"),
        "categories": _count(outcome["category"] for outcome in selected.values()),
        "subcategories": _count(outcome["subcategory"] for outcome in selected.values()),
        "new_ids": len(new),
        "retired_ids": len(ids.keys() - selected.keys()),
        "core": len(core & selected.keys()),
    }


def _check(condition, reason):
    if not condition:
        raise SelectionError(reason)


def _count(names):
    return dict(sorted(Counter(names).items()))


# Candidates


def _candidate(key):
    texts = {field: {language: [] for language in LANGUAGES} for field in TEXT_FIELDS}
    return {"key": key, "tag": None, "count": None, "aliases": [], **texts}


def _facts(claims):
    """Return {normalised key: candidate} for every key that has claims."""
    facts = {}
    for claim in claims:
        candidate = facts.setdefault(normalise(claim["key"]), _candidate(claim["key"]))
        field, content = claim["field"], claim["value"]
        if field == "danbooru_tag":
            candidate["key"], candidate["tag"] = claim["key"], content
        elif field == "usage_count":
            candidate["count"] = content
        elif field == "tag_aliases":
            candidate["aliases"].append(content)
        else:
            candidate[field].setdefault(claim["language"], []).append({"value": content, "source": claim["source"]})
    return facts


def _read_style_terms(inputs, facts):
    """Return {normalised key: row}."""
    terms = {}
    for row in read_rows(inputs / "style-terms.jsonl", optional=True):
        key, tag = normalise(row["key"]), row.get("danbooru_tag")
        _check(key not in terms, f"style term {row['key']} occurs twice")
        # The build joins claims by key; mappings.jsonl holds a tag under another key.
        _check(tag is None or normalise(tag) == key, f"style term {row['key']} must have its anime tag {tag} as key")
        is_tag = key in facts and normalise(facts[key]["tag"] or "") == key
        _check(tag is None or is_tag, f"style term {row['key']}: no list that counts tags has such a common tag")
        _check(tag is not None or not is_tag, f"style term {row['key']} is an anime tag; say so, or use another key")
        terms[key] = row
    return terms


def _meta_tags(snapshots, cache):
    """Return the meta tags of the count source, whose file `read_claims` has checked."""
    [file] = snapshots[COUNT_SOURCE]
    categories = {}
    with open(Path(cache, file["path"]), encoding="utf-8-sig", newline="") as rows:
        for tag, category, *_ in csv.reader(rows):
            categories.setdefault(normalise(tag), category)
    return {tag for tag, category in categories.items() if category == META}


# Rules


def _rules(inputs):
    """Return a function from a candidate to its rule result and the texts to keep out."""
    content = read_rules(inputs)
    rules = [
        (rule, {normalise(key) for key in rule.get("keys", [])}, finder(content, rule["terms"]))
        for rule in content["rules"]
    ]
    reviewed = {normalise(review["key"]): review["reason"] for review in content["reviewed"]}

    def judge(candidate):
        key, parts = normalise(candidate["key"]), _parts(candidate)
        if key in reviewed:
            kept_out = {
                text
                for rule, _, names_term in rules
                if rule["result"] == "exclude"
                for part in rule["in"]
                if part != "descriptions"
                for text in parts[part]
                if names_term(text) and normalise(text) != key
            }
            return {"result": "check", "reason": reviewed[key]}, sorted(kept_out)
        for rule, keys, names_term in rules:
            if key in keys or any(names_term(text) for part in rule["in"] for text in parts[part]):
                return {"result": rule["result"], "reason": rule["reason"]}, []
        return None, []

    return judge


def _parts(candidate):
    """Return the texts of a candidate by the names that rules use."""
    texts = {
        field: [fact["value"] for facts in candidate[field].values() for fact in facts] for field in TEXT_FIELDS
    }
    return {"key": [candidate["key"]], "aliases": candidate["aliases"], **texts}


# Verdicts


def _places(inputs):
    """Return {main category id: (its domain id, its subcategory ids)}."""
    content = json.loads((inputs / "categories.json").read_text(encoding="utf-8"))
    places = {}
    for domain in content["domains"]:
        for category in domain["categories"]:
            _check(category["id"] not in places, f"the category {category['id']!r} is in two domains")
            places[category["id"]] = domain["id"], {subcategory["id"] for subcategory in category["subcategories"]}
    return places


def _check_verdicts(verdicts, candidates):
    """Return the verdicts by normalised key, each with its origin."""
    given = {}
    for row in verdicts:
        name, verdict = row["key"], row.get("verdict")
        key = normalise(name)
        _check(key in candidates, f"{name} is not a candidate")
        _check(key not in given, f"{name} has two verdicts")
        _check(verdict in VERDICTS, f"{name} has the unknown verdict {verdict!r}")
        needed, optional = VERDICTS[verdict]
        # An empty "derived_from" is an answer; an empty reason or category is not.
        missing = {field for field in needed if row.get(field) in (None, "")}
        _check(not missing, f"{name} has no {', '.join(sorted(missing))}")
        unknown = row.keys() - needed - optional - {"key", "verdict"}
        _check(not unknown, f"{name} has the unknown field {', '.join(sorted(unknown))}")
        texts = [candidates[key][field] for field in TEXT_FIELDS]
        shown = {fact["source"] for by_language in texts for facts in by_language.values() for fact in facts}
        strange = set(row.get("derived_from", [])) - shown
        _check(not strange, f"{name} is derived from {', '.join(sorted(strange))}, which has no text about it")
        given[key] = {**row, "key": candidates[key]["key"], "origin": "ai"}
    return given


def _check_place(outcome, places):
    key, category, subcategory = outcome["key"], outcome["category"], outcome["subcategory"]
    _check(category in places, f"{key} has the unknown category {category!r}")
    domain, subcategories = places[category]
    _check(subcategory in subcategories, f"{key}: {category!r} has no subcategory {subcategory!r}")
    in_domain = {name: inside for name, (home, inside) in places.items() if home == domain}
    secondary = outcome.get("secondary_categories", [])
    origins = set().union(*(inside for home, inside in places.values() if home == TYPE_DOMAIN))
    unknown = set(secondary) - in_domain.keys() - set().union(*in_domain.values()) - origins
    _check(not unknown, f"{key} has the unknown secondary category {', '.join(sorted(unknown))}")
    _check(len({category, subcategory, *secondary}) == len(secondary) + 2, f"{key} names a category twice")
    _check(len(secondary) <= 2 or outcome.get("exception_reason"), f"{key} has over two secondary categories, no reason")


def _merge(candidates, given, stored, partial):
    """Return {key: outcome} of the candidates, and of the stored keys that keep theirs."""
    outcomes = {
        key: outcome
        for key, outcome in stored.items()
        if key not in candidates and (partial or outcome["verdict"] != "select")
    }
    for key, candidate in candidates.items():
        rule = candidate["rule"]
        final = FINAL.get(rule["result"]) if rule else None
        if key in given:
            verdict = given[key]["verdict"]
            _check(not final or verdict in final, f"{candidate['key']} has the verdict {verdict!r}, but a rule: {rule}")
            outcomes[key] = given[key]
        elif key in stored and (not final or stored[key]["verdict"] in final):
            outcomes[key] = stored[key]
        elif final:
            settled = {"verdict": rule["result"], "reason": rule["reason"], "origin": "rule"}
            outcomes[key] = {"key": candidate["key"], **settled}
    return outcomes


# Stored files


def _read_stored(inputs):
    """Return the stored rows, ids and core, and {key: outcome} without what a rule decided.

    An excluded or held alias looks like a key here. That has no effect, as an
    alias is neither a candidate nor has an id.
    """
    selection, exclusions, held, decided = (
        read_rows(inputs / f"{name}.jsonl", optional=True)
        for name in ("selection", "exclusions", "held", "decisions")
    )
    decisions = {normalise(row["key"]): row for row in decided}
    ids, retired, outcomes = {}, {}, {}
    for row in selection:
        key, status = normalise(row["key"]), row["status"]
        if row["id"]:
            _check(key not in ids, f"{row['key']} has two ids")
            ids[key] = row["id"]
        if status == "retired":
            retired[key] = row
        elif row.get("origin") != "rule":
            _check(status != "selected" or key in decisions, f"{row['key']} is selected, but has no decision")
            decision = decisions[key] if status == "selected" else {}
            facts = {"key": row["key"], "verdict": STATUS_VERDICTS[status], "reason": row["reason"]}
            outcomes[key] = {"origin": "ai", **decision, **facts}
    for row in held:
        outcomes[normalise(row["tag"])] = {"key": row["tag"], "verdict": "hold", "origin": "ai"}
    for row in exclusions:
        if row.get("origin") != "rule":
            facts = {"key": row["tag"], "verdict": "exclude", "reason": row["reason"], "origin": "ai"}
            outcomes[normalise(row["tag"])] = facts
    core = {normalise(row["key"]) for row in selection if row.get("core")}
    return {
        "ids": ids, "core": core, "retired": retired, "exclusions": exclusions, "held": held, "outcomes": outcomes,
    }


def _blocked_rows(candidates, outcomes, stored):
    """Return the rows of exclusions.jsonl and held.jsonl.

    A stored row that no candidate accounts for stays, such as that of a tag
    that fell below the threshold in every list.
    """
    excluded, held, renewed = {}, {}, set()
    blocked_before = {normalise(row["tag"]) for row in stored["exclusions"] + stored["held"]}
    texts = set()
    for key, candidate in candidates.items():
        tags = {normalise(tag): tag for tag in [candidate["key"], *candidate["aliases"]]}
        parts = _parts(candidate)
        texts.update(normalise(text) for part in ("key", "aliases", "names", "synonyms") for text in parts[part])
        if key in blocked_before:
            renewed.update(tags)
        outcome = outcomes.get(key)
        if outcome and outcome["verdict"] == "exclude":
            facts = {"reason": outcome["reason"], "origin": outcome["origin"]}
            excluded.update((form, {"tag": tag, **facts}) for form, tag in tags.items())
        elif outcome and outcome["verdict"] == "hold":
            held.update((form, {"tag": tag}) for form, tag in tags.items())
        for text in candidate["kept_out"]:
            facts = {"reason": f"性化未成年人的用語，不列為 {candidate['key']} 的名稱", "origin": "rule"}
            excluded.setdefault(normalise(text), {"tag": text, **facts})
    for row in stored["exclusions"]:
        form = normalise(row["tag"])
        if form not in renewed and not (row.get("origin") == "rule" and form in texts):
            excluded.setdefault(form, row)
    for row in stored["held"]:
        if normalise(row["tag"]) not in renewed:
            held.setdefault(normalise(row["tag"]), row)
    still_held = held.keys() - excluded.keys()
    return [excluded[tag] for tag in sorted(excluded)], [held[tag] for tag in sorted(still_held)]


def _selection_rows(outcomes, ids, core, stored):
    """Return the rows by key; that of a retired id comes before the outcome of its key."""
    statuses = {verdict: status for status, verdict in STATUS_VERDICTS.items()}
    rows = []
    for key in sorted(ids.keys() | outcomes.keys()):
        outcome, before = outcomes.get(key), stored["retired"].get(key)
        verdict = outcome and outcome["verdict"]
        if key in ids:
            if outcome:
                name, reason = outcome["key"], outcome.get("reason")
            elif before:
                name, reason = before["key"], before["reason"]
            else:
                name, reason = stored["outcomes"][key]["key"], "no longer a candidate"
            if verdict == "hold" and not reason:
                reason = "awaits exclusion review"
            status = "selected" if verdict == "select" else "retired"
            row = {"id": ids[key], "key": name, "status": status, "reason": reason, "core": key in core}
            if status == "retired" and before and before.get("merged_into"):
                row["merged_into"] = before["merged_into"]
            rows.append(row)
        if verdict in ("reject", "review"):
            facts = {"status": statuses[verdict], "reason": outcome["reason"], "core": False}
            rows.append({"id": None, "key": outcome["key"], **facts, "origin": outcome["origin"]})
    return rows


def _decision(outcome, places):
    domain, _ = places[outcome["category"]]
    row = {
        "key": outcome["key"],
        "domain": domain,
        "category": outcome["category"],
        "subcategory": outcome["subcategory"],
        "secondary_categories": sorted(outcome.get("secondary_categories", [])),
        "source": OWN_SOURCE,
        "origin": outcome["origin"],
        "derived_from": sorted(outcome.get("derived_from", [])),
    }
    if outcome.get("exception_reason"):
        row["exception_reason"] = outcome["exception_reason"]
    return row


def _write_all(inputs, files):
    """Write every file next to its place first, so that a failed write leaves the old ones."""
    parts = []
    for name, rows in files.items():
        part = inputs / f"{name}.part"
        part.write_text("".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows), encoding="utf-8")
        parts.append((part, inputs / name))
    for part, path in parts:
        part.replace(path)
