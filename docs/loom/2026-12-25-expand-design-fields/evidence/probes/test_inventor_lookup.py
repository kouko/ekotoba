"""Two questions about inventors, asked of the dataset in plugin/data as it ships (Acceptance 7 and 8)."""
# concern: a creator shown in the wrong capacity, or missing under a name that the dataset itself uses

import pytest

from ekotoba.cli import main


@pytest.mark.parametrize(
    ("argv", "start", "creator"),
    [
        (["show", "ek-009689"], "發明者：", "ek-010903"),
        (["search", "塞納菲爾德", "--domain", "visual-creators"], "ek-010819\t", "ek-010819"),
    ],
    ids=["bentwood", "name-in-the-text-on-lithography"],
)
def test_inventor_asked_for_shown(capsys, argv, start, creator):
    """The technique names its inventor as such, and the inventor is found by the name the spec asks for."""
    main(argv)

    assert [line for line in capsys.readouterr().out.splitlines() if line.startswith(start) and creator in line]
