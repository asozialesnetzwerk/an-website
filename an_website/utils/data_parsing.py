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

"""Parse data into classes."""

import contextlib
import functools
from collections.abc import Callable, Iterable, Mapping
from typing import TYPE_CHECKING, Any, Never

import msgspec
from tornado.web import HTTPError, RequestHandler

from .utils import str_to_bool

if TYPE_CHECKING:
    # we lie to mypy here
    # The real runtime class which is required for msgspec is never instantiated
    # Instead the __instancecheck__ implementation checks whether values are bools
    type Boolean = bool
else:

    class _BooleanMeta(type):
        """Meta-class for strict isinstance checks."""

        def __instancecheck__(cls, instance: object) -> bool:
            """Only bool should be an instance of the protocol."""
            # pylint: disable-next=unidiomatic-typecheck
            return type(instance) is bool

    # pylint: disable-next=too-few-public-methods
    class Boolean(metaclass=_BooleanMeta):
        """Custom boolean type for decoding."""

        def __new__(cls) -> Never:
            """Prevent creating instances."""
            raise NotImplementedError("Instantiating Boolean is not allowed.")


def _dec_hook[T](type_: type[T], obj: object, /) -> bool:
    """Decoding hook to parse bools."""
    if type_ is Boolean and isinstance(  # type: ignore[comparison-overlap]
        obj, str
    ):  # type: ignore[unreachable]
        with contextlib.suppress(ValueError):  # type: ignore[unreachable]
            return str_to_bool(obj)

    raise NotImplementedError()


def parse[T](  # noqa: D103
    type_: type[T],
    data: Iterable[Mapping[str, Any]] | Mapping[str, Any] | Any,
    *,
    strict: bool = False,
) -> T | None:
    """Parse a data."""
    return msgspec.convert(
        data,
        type=type_,
        strict=strict,
        dec_hook=_dec_hook,
        builtin_types=(bool,),
    )


def parse_args[T](  # noqa: D103
    *, type_: Any, name: str = "args", validation_method: str | None = None
) -> Callable[[Callable[..., T]], Callable[..., T]]:
    """Insert kwarg with name and type into function."""

    def _inner(func: Callable[..., T]) -> Callable[..., T]:
        @functools.wraps(func)
        def new_func(self: RequestHandler, *args: Any, **kwargs: Any) -> T:
            arguments: dict[str, str] = {}
            for key, values in self.request.arguments.items():
                if len(values) == 1:
                    arguments[key] = values[0].decode("UTF-8", "replace")
                else:
                    raise HTTPError(  # we don't want to guess
                        400, reason=f"Given multiple values for {key!r}"
                    )
            try:
                _data = parse(type_, arguments, strict=False)
            except msgspec.ValidationError as err:
                raise HTTPError(400, reason=str(err)) from err
            except msgspec.DecodeError as err:
                raise HTTPError(400, reason=str(err)) from err
            if validation_method:
                getattr(_data, validation_method)()
            return func(self, *args, **kwargs, **{name: _data})

        return new_func

    return _inner
