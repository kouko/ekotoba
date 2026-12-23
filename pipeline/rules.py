"""Find the terms of inputs/exclusion-rules.json in texts. `pipeline.selection` describes the file."""

import json
import re
from pathlib import Path

from ekotoba.dataset import normalise


def read_rules(inputs):
    return json.loads(Path(inputs, "exclusion-rules.json").read_text(encoding="utf-8"))


def finder(content, terms):
    """Return a function that tells whether a text names one of `terms`, outside the harmless phrases."""
    pattern, harmless = _pattern(terms), _pattern(content["harmless"])
    # A sign takes the place of a harmless phrase, so that its neighbours do not join.
    return lambda text: pattern.search(harmless.sub("|", normalise(text))) is not None


def _pattern(terms):
    """Return a pattern for any of the terms; without terms it matches nothing."""
    choices = []
    for term in map(normalise, terms):
        choice = re.escape(term)
        choices.append(rf"(?<![a-z0-9]){choice}(?![a-z0-9])" if term.isascii() else choice)
    return re.compile("|".join(choices) or r"(?!)")
