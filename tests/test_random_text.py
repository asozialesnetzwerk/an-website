# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU Affero General Public License as
# published by the Free Software Foundation, either version 3 of the
# License, or (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU Affero General Public License for more details.
#
# You should have received a copy of the GNU Affero General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.

"""The tests for the random text API."""

import pytest

from an_website.random_text.chained_sequences import ChainedSequences

from . import (  # noqa: F401  # pylint: disable=unused-import
    FetchCallable,
    app,
    assert_valid_html_response,
    assert_valid_response,
    fetch,
)

PATH = "/api/zufaelliger-text"


async def test_random_text_api(fetch: FetchCallable) -> None:  # noqa: F811
    """Test the random text API."""
    assert_valid_response(await fetch(PATH), "text/plain", {200})

    assert_valid_html_response(
        await fetch(PATH + "?words=10", headers={"Accept": "text/html"}),
        codes={200},
        assert_canonical=False,
    )


async def test_random_text_seed(fetch: FetchCallable) -> None:  # noqa: F811
    """Test the random text API."""
    seeded_path = f"{PATH}?seed=xyz"

    assert (await fetch(seeded_path)).body == (await fetch(seeded_path)).body

    assert (await fetch(seeded_path, headers={"Accept": "text/html"})).body == (
        await fetch(seeded_path, headers={"Accept": "text/html"})
    ).body


def test_chained_sequences() -> None:
    """Test the ChainedSequences type."""
    chars = ["a", "b", "c", "d", "e", "f"]
    seq = ChainedSequences(["abc", "de", "f"])

    assert len(seq) == len(chars)

    for i, ch in enumerate(chars):
        assert seq[i] == ch

    for i in range(-5, 5):
        assert seq[i] == chars[i]

    assert list(iter(seq)) == chars

    with pytest.raises(IndexError):
        # pylint: disable-next=pointless-statement
        seq[100]

    with pytest.raises(IndexError):
        # pylint: disable-next=pointless-statement
        seq[-100]

    with pytest.raises(IndexError):
        # pylint: disable-next=expression-not-assigned
        seq[len(seq)]

    with pytest.raises(IndexError):
        # pylint: disable-next=expression-not-assigned
        seq[-len(seq) - 1]
