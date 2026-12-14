"""Screen rows and their optional color."""

from collections.abc import Sequence
from dataclasses import dataclass

from .colors import character_style


@dataclass(frozen=True)
class PaintedText:
    """Text with a color, created by `paint()`."""

    text: str
    style: str | dict[str, str]


Piece = str | PaintedText
# One screen row: a piece of text, or pieces joined from left to right.
Row = Piece | Sequence[Piece]


def paint(text: str, color: str | dict[str, str]) -> PaintedText:
    """Color a piece of text.

    Use the result as a row, or put it in a list with plain strings to color
    only part of a row. In plain-text mode, the text shows without color.

    Args:
        text: The text to color.
        color: A color name, such as `"gold"`, colors all of `text`. A
            palette, such as `{"#": "slate on navy", "@": "aqua"}`, colors
            only the matching characters in `text`. A color can also be a
            pair in the form `"text on background"`.

    Returns:
        Painted text for `draw()` and `panel()`.

    Raises:
        ValueError: A color name is unknown.

    Example:
        Color the icons in a legend and keep the labels plain:

        ```python
        legend = [
            termcanvas.paint("k", "gold"), " Key   ",
            termcanvas.paint("!", "coral"), " Trap",
        ]
        termcanvas.draw([legend, "Press any key to exit."])
        ```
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
