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

"""Chain sequences together."""

from collections.abc import Iterable, Sequence


class ChainedSequences[T]:
    """A chain of sequences."""

    _sequences: Sequence[Sequence[T]]
    _total_length: int

    __slots__ = ("_sequences", "_total_length")

    def __getitem__(self, index: int, /) -> T:
        """Get the nth item."""
        i = index
        if i < 0:
            i += self._total_length
            if i < 0:
                raise IndexError(index)

        for s in self._sequences:
            if i < len(s):
                return s[i]

            i -= len(s)

        raise IndexError(index)

    def __init__(self, sequences: Iterable[Sequence[T]], /) -> None:
        """Create a chain of sequences."""
        self._sequences = tuple(s for s in sequences if len(s) > 0)
        self._total_length = sum(len(s) for s in self._sequences)

    def __len__(self, /) -> int:
        """Return the total length."""
        return self._total_length
