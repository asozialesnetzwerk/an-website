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

from dataclasses import dataclass
from random import Random
from typing import ClassVar, Final

from hangman_solver import Language, read_words_with_length

from an_website.random_text.chained_sequences import ChainedSequences

from ..utils.data_parsing import parse_args
from ..utils.request_handler import APIRequestHandler


@dataclass(slots=True)
class Arguments:
    """The arguments for the random text API."""

    seed: str = ""
    words: int = 500

    def validate(self) -> None:
        """Validate this."""
        self.words = max(0, min(self.words, 2000))


WORDS: Final = ChainedSequences(
    read_words_with_length(Language.DeUmlauts, k) for k in range(50)
)

HTML: Final[str] = (
    "<!DOCTYPE html>"
    '<html lang="de">'
    "<head>"
    "<title>{title}</title>"
    "</head>"
    "<body>"
    "<h1>{title}</h1>"
    "{text}"
    "</body>"
    "</html>"
)
HTML_BLOCKS: Final[tuple[str, ...]] = (
    "<p>{p}</p>",
    "<pre>{p}</pre>",
    "<blockquote>{p}</blockquote>",
    "<code>{p}</code>",
    "<p>{p}</p>",
)


def generate_random_word(random: Random, title: bool = False) -> str:
    """Generate a random word."""
    word = random.choice(WORDS)
    return word.title() if title else word


def generate_random_text(random: Random, length: int) -> str:
    """Generate a random text."""
    text: list[str] = []

    title_next = True

    for _ in range(length - 1):
        text.append(generate_random_word(random, title=title_next))
        add_punctuation = not title_next and not random.randrange(9)
        title_next = False
        if add_punctuation:
            text.append(random.choice(".?!.?!,;"))
            if text[-1] not in ",;":
                title_next = True
                if not random.randrange(4):
                    text.append("\n\n")
                    continue
        text.append(" ")

    text.append(generate_random_word(random, title=title_next))
    text.append(random.choice(".?!"))

    return "".join(text)


class RandomText(APIRequestHandler):
    """The request handler for the random text API."""

    POSSIBLE_CONTENT_TYPES: ClassVar[tuple[str, ...]] = (
        "text/plain",
        "text/html",
    )

    @parse_args(type_=Arguments, validation_method="validate")
    async def get(self, args: Arguments, *, head: bool = False) -> None:
        """Handle GET requests to the random text API."""
        # pylint: disable=unused-argument
        random = Random(args.seed or None)
        text = generate_random_text(random, args.words)
        if self.content_type == "text/plain":
            return await self.finish(text)

        title = " ".join(
            generate_random_word(random, title=True)
            for _ in range(random.randint(2, 4))
        )
        text = "".join(
            random.choice(HTML_BLOCKS).format(p=paragraph)
            for paragraph in text.split("\n\n")
        )
        return await self.finish(HTML.format(title=title, text=text))
