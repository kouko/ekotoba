"""Extract the styles and authors of comfyui-stylebook into inputs/stylebook.jsonl.

    python -I pipeline/stylebook.py CHECKOUT inputs/stylebook.jsonl

CHECKOUT is a folder with the files of the version that sources.json pins, as
https://github.com/EnragedAntelope/comfyui-stylebook has them:

data/styles/*.py  one dict of styles per file, apart from __init__.py
data/artists.py   the dict ARTISTS. The rest of the file, which adds what a user
                  of that project wrote and looks things up, is ignored

The files are untrusted: they are parsed, never imported or run. This module
needs the standard library only, so that -I can keep other code out.

A row is {"key", "kind": "style" | "author", "name", "aliases": [text],
"category", "traits"}, sorted by key. "key" is the kind and the source's own id,
such as "author:ansel_adams", because a style and an author may share an id. It
is also the key of an entry made from the row. The texts are as published:
"traits" is the comma-separated list of what is visible, the "tags" of a style
or the "descriptor" of an author, and null if there is none. "aliases" may name
a movement or theme, so they are no synonyms. "category" is the source's own
grouping. Its negative prompts and other texts are left out.

inputs/stylebook.jsonl was edited by hand after the extraction: words about the
person rather than the work are gone from some author rows, and two authors whose
texts sexualise minors have neither traits nor aliases. Extracting again undoes
that, so repeat these edits.
"""

import ast
import json
import sys
from pathlib import Path


class StylebookError(Exception):
    """A file is missing, or holds something else than the plain data that is expected."""


def extract(root):
    """Return the rows of all styles and authors in the checkout `root`."""
    paths = [path for path in sorted(Path(root, "data", "styles").glob("*.py")) if path.name != "__init__.py"]
    if not paths:
        raise StylebookError(f"{Path(root, 'data', 'styles')} has no style files")
    rows = [row for path in paths for row in _rows(path, _style_table, "style", "tags")]
    rows += _rows(Path(root, "data", "artists.py"), _artist_table, "author", "descriptor")
    rows.sort(key=lambda row: row["key"])
    for row, following in zip(rows, rows[1:]):
        if row["key"] == following["key"]:
            raise StylebookError(f"{row['key']} is in two files")
    return rows


def _rows(path, find_table, kind, traits_field):
    try:
        table = _literal(find_table(ast.parse(path.read_text(encoding="utf-8")).body))
        return [_row(kind, name, record, traits_field) for name, record in table.items()]
    except (OSError, SyntaxError, ValueError, LookupError, TypeError, AttributeError, RecursionError) as error:
        raise StylebookError(f"{path}: {type(error).__name__}: {error}") from error


def _style_table(statements):
    """Return the only dict of a style file, which may also hold texts and other names for the dict."""
    tables = []
    for node in statements:
        if isinstance(node, (ast.Assign, ast.AnnAssign)):
            if not isinstance(node.value, ast.Name):
                tables.append(node.value)
        elif not (isinstance(node, ast.Expr) and isinstance(node.value, ast.Constant)):
            raise ValueError(f"line {node.lineno} is no plain data")
    [table] = tables
    return table


def _artist_table(statements):
    [table] = [
        node.value
        for node in statements
        if isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name) and node.target.id == "ARTISTS"
    ]
    return table


def _literal(node):
    """Return the dict that `node` spells out."""
    table = ast.literal_eval(node)
    if len(table) != len(node.keys):
        raise ValueError("an id occurs twice")
    return table


def _row(kind, name, record, traits_field):
    aliases, traits = record.get("aliases", []), record.get(traits_field) or ""
    texts = [name, record["label"], record["category"], traits, *aliases]
    if type(aliases) is not list or not all(type(text) is str for text in texts) or not record["label"].strip():
        raise ValueError(f"{name!r} has a wrong or blank text")
    return {
        "key": f"{kind}:{name}",
        "kind": kind,
        "name": record["label"],
        "aliases": aliases,
        "category": record["category"],
        "traits": traits if traits.strip() else None,
    }


def main(argv):
    """Write the rows, and print their number and the name of each one without a trait text."""
    root, out = argv
    rows = extract(root)
    Path(out).write_text("".join(json.dumps(row, ensure_ascii=False) + "\n" for row in rows), encoding="utf-8")
    kinds = [row["kind"] for row in rows]
    print(f"{kinds.count('style')} styles, {kinds.count('author')} authors")
    for row in rows:
        if row["traits"] is None:
            print(f"without a trait text: {row['name']} ({row['kind']})")


if __name__ == "__main__":
    main(sys.argv[1:])
