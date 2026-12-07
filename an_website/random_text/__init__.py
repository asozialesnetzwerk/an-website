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

"""The random text API of the website."""

from typing import Final

from .. import DIR as ROOT_DIR
from ..utils.utils import ModuleInfo
from .random_text import RandomText

DIR: Final = ROOT_DIR / "random_text"


def get_module_info() -> ModuleInfo:
    """Create and return the ModuleInfo for this module."""
    return ModuleInfo(
        handlers=((r"/api/zufaelliger-text", RandomText),),
        name="Zufälliger Text",
        description="Generiere zu jedem Request einen zufälligen Text.",
        path="/api/zufaelliger-text",
        hidden=True,
    )
