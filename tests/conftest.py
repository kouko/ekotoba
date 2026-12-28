"""Settings for all tests, also in the workers that run them in parallel."""

import sys
from pathlib import Path

import pytest

sys.dont_write_bytecode = True  # a __pycache__ would be a second level of folders in the skill folder

from ekotoba import cli  # noqa: E402 (only after the setting above)


@pytest.fixture(scope="session", autouse=True)
def unchanging():
    """The folders that `cli.load` reads once per worker: the shipped one, and those that a fixture adds.

    A fixture adds a folder only when nothing changes it afterwards. The tests
    share the loaded Dataset, so they must not change it either. Every other
    folder, and any folder with a local wiki file, is loaded on every call.
    """
    folders, kept, load = {cli.DATA}, {}, cli.load

    def load_once(root, local_wiki=None):
        if root not in folders or (local_wiki and Path(local_wiki).exists()):
            return load(root, local_wiki)
        if root not in kept:
            kept[root] = load(root)
        return kept[root]

    with pytest.MonkeyPatch.context() as patch:
        patch.setattr(cli, "load", load_once)
        yield folders
