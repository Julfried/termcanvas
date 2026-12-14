"""Screen rows and their optional color."""

from collections.abc import Sequence
from dataclasses import dataclass

from .colors import character_style


@dataclass(frozen=True)
class PaintedText:
    text: str
    style: str | dict[str, str]


Piece = str | PaintedText
Row = Piece | Sequence[Piece]


def paint(text: str, color: str | dict[str, str]) -> PaintedText:
    """Color a piece of text. Use it as a row or mix it with plain strings.

    Pass a color name such as ``"gold"`` to color the whole piece, or a
    palette such as ``{"#": "slate on navy"}`` to color matching characters
    in this piece only. ``draw()`` displays the text without color in
    plain-text mode.
    """
    if isinstance(color, str):
        return PaintedText(text, character_style(text, color))
    styles = {character: character_style(character, value) for character, value in color.items()}
    return PaintedText(text, styles)


def row_parts(row: Row) -> Sequence[Piece]:
    if isinstance(row, (str, PaintedText)):
        return [row]
    if not isinstance(row, Sequence) or any(not isinstance(part, (str, PaintedText)) for part in row):
        raise TypeError("A screen row must be text or a sequence of text pieces.")
    return row


def row_text(row: Row) -> str:
    return "".join(part.text if isinstance(part, PaintedText) else part for part in row_parts(row))
