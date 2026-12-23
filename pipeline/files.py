"""Read the JSON Lines files of the inputs folder and of the maintenance commands."""

import json


def read_rows(path, optional=False):
    """Return the rows of the file `path`; an `optional` file that does not exist has none."""
    if optional and not path.exists():
        return []
    # Not splitlines(): it also splits at U+2028, which JSON strings may contain.
    return [json.loads(line) for line in path.read_text(encoding="utf-8").split("\n") if line.strip()]
