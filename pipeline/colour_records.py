"""The fields of a record that describe a colour name or a colour combination.

`colour_fields` gives those of one record, from the values that `pipeline.records`
joined; `read_tables` reads the regions and periods that they may name.
`ekotoba.dataset` describes the fields and checks them, and `pipeline.records` the
rows they come from.

inputs/colour-tables.json   optional: {"regions": [region], "periods": [period]}, as
                  catalogue.json holds them. An id never changes, since rows name it
"""

import json

from ekotoba.dataset import COLOUR_LISTS, COLOUR_TEXTS, LANGUAGES, READING_LANGUAGES

# The (field, language) of each value. Readings have a slot for each language of a name.
READINGS = [("readings", language) for language in READING_LANGUAGES]
LIST_SLOTS = (*((field, None) for field in COLOUR_LISTS if field != "readings"), *READINGS)
TEXT_SLOTS = tuple(tuple((field, language) for language in LANGUAGES) for field in COLOUR_TEXTS)
REFERENCE_COLOUR = ("reference_colour", None)
COLOUR_SLOTS = (*(slot for group in TEXT_SLOTS for slot in group), REFERENCE_COLOUR, *LIST_SLOTS)
# One page that states such a value is enough; a second one is rarely found.
ONE_PAGE_FIELDS = (*COLOUR_LISTS, "reference_colour")


def read_tables(inputs):
    """Return {"regions": [region], "periods": [period]}, both empty without the file."""
    path = inputs / "colour-tables.json"
    if not path.exists():
        return {"regions": [], "periods": []}
    tables = json.loads(path.read_text(encoding="utf-8"))
    return {name: tables[name] for name in ("regions", "periods")}


def colour_fields(slots, held):
    """Return the colour fields of a record with the values `slots`; `held` holds the ids of all entries.

    A member colour whose entry is gone keeps its wording and loses its id. A text
    that lacks a language, which only a removed source causes, is left out.
    """
    texts = {}
    for group in TEXT_SLOTS:
        is_whole = all(slot in slots for slot in group)
        texts[group[0][0]] = {language: slots[field, language] if is_whole else None for field, language in group}

    def members(account):
        colours = [{**member, "colour": member["colour"] if member["colour"] in held else None} for member in account["value"]]
        return {**account, "value": colours}

    return {
        "regions": sorted(slots.get(("regions", None), []), key=lambda region: region["value"]),
        "periods": sorted(slots.get(("periods", None), []), key=_by_time),
        **texts,
        "reference_colour": slots.get(REFERENCE_COLOUR),
        "readings": [
            {**reading, "language": slot[1]}
            for slot in READINGS for reading in sorted(slots.get(slot, []), key=lambda reading: reading["value"])
        ],
        "colour_sets": sorted(map(members, slots.get(("colour_sets", None), [])), key=_text),
    }


def _by_time(period):
    first, last = period["value"]["from"], period["value"]["to"]
    return last if first is None else first, _text(period)


def _text(value):
    return json.dumps(value["value"], sort_keys=True, ensure_ascii=False)
