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

"""The tests for Jason."""

from an_website import fake_orjson as json

from . import WRONG_QUOTE_DATA


def test_loads_and_dumps() -> None:
    """Test dumping and loading."""
    jason: bytes = json.dumps(WRONG_QUOTE_DATA)

    assert isinstance(jason, bytes)
    # pylint: disable-next=unidiomatic-typecheck
    assert type(jason) is bytes

    data = json.loads(jason)
    assert data == WRONG_QUOTE_DATA
    assert data == json.loads(jason.decode("utf-8"))


def test_collision_free_json() -> None:
    """Test if Jason's keys collide."""
    assert json.loads(b'{"admin": 0}') == {"admin": 0}
    assert json.loads(b'{"admin": 1}') == {"admin": 1}
    assert json.loads(b'{"group:tkim2bobgfja6gmln7n": 1}') == {
        "group:tkim2bobgfja6gmln7n": 1
    }
    assert len(json.loads(b'{"group:tkim2bobgfja6gmln7n":1,"admin":0}')) == 2


def test_hashing_works() -> None:
    """Test if JSON loading breaks hashes."""
    [key] = json.loads(b'{"spam": "eggs"}')

    assert key == "spam"
    assert hash(key) == hash("spam")

    assert "spam" in json.loads(b'{"spam": "eggs"}')
    assert "bacon" in json.loads(b'{"bacon": "eggs"}')
