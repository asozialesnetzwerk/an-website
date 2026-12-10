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

"""The tests for the themes."""

from an_website.utils.themes import (
    DEFAULT_THEME,
    EVIL_THEMES,
    RANDOM_THEMES,
    THEMES,
    get_themes,
)


def test_default_theme() -> None:
    """Test that there is no typo in the default theme."""
    assert DEFAULT_THEME in THEMES
    assert DEFAULT_THEME != "default"
    assert DEFAULT_THEME in get_themes()
    assert DEFAULT_THEME in RANDOM_THEMES
    assert DEFAULT_THEME not in EVIL_THEMES


def test_themes_list() -> None:
    """Test that the themes list makes sense."""
    assert len(THEMES) > 3
    assert len(RANDOM_THEMES) > 1

    assert set(EVIL_THEMES).issubset(THEMES)
    assert set(RANDOM_THEMES).issubset(THEMES)

    for theme in THEMES:
        assert theme.islower(), f"{theme!r} is lower!"
        assert " " not in theme, f"no space in {theme!r}!"
        assert "." not in theme, f"no . in {theme!r}!"
