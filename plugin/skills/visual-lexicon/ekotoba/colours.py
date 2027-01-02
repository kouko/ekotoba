"""What the periods of a colour name or combination say about one time in one region.

`grouped` puts words into GROUPS; `bears_on` tells which regions count for a region.
Periods and regions have the form described in `ekotoba.dataset`.
"""

GROUPS = {  # in the order shown
    "fashionable": "當時流行", "existing": "當時已有", "possible": "可能已有", "unknown": "年代未知", "later": "較晚才有紀錄",
}


def grouped(words, asked, regions, first, last):
    """Return {group: [word]} with all GROUPS, for the years `first` to `last` in the region with the id `asked`.

    `words` is {word: its periods}, those of any region included; `regions` is that of
    the Dataset. The words of a group keep their order.
    """
    groups = {group: [] for group in GROUPS}
    for word, periods in words.items():
        usable = [period for period in periods if bears_on(period["region"], asked, regions)]
        groups[_group(usable, first, last)].append(word)
    return groups


def bears_on(region, asked, regions):
    """Return whether what holds in `region` counts for `asked`: the same one, the wide one around it or one inside it."""
    return region == asked or region == regions[asked]["within"] or regions[region]["within"] == asked

def _group(periods, first, last):
    if any(_is_in_vogue(period, first, last) for period in periods):
        return "fashionable"
    if any((bound := _certain_from(period)) is not None and last >= bound for period in periods):
        return "existing"
    if any(_may_cover(period, first, last) for period in periods):
        return "possible"
    if periods and all(period["from"] is not None and last < period["from"] for period in periods):
        return "later"
    return "unknown"


def _is_in_vogue(period, first, last):
    is_dated = period["kind"] == "fashion" and period["years_from"] == "source" and period["to"] is not None
    return is_dated and _overlaps(period, first, last)


def _certain_from(period):
    """Return the year from which the word certainly existed, or None when the period gives none."""
    return period["from"] if period["kind"] == "fashion" and period["years_from"] == "source" else period["to"]


def _may_cover(period, first, last):
    """Return whether the word may have come up by then; a period without a start says nothing about earlier years."""
    is_bounded = period["kind"] == "in-use" or period["years_from"] == "period-table"
    return is_bounded and period["from"] is not None and _overlaps(period, first, last)


def _overlaps(period, first, last):
    return period["from"] <= last and (period["to"] is None or first <= period["to"])
