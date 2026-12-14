"""Build reusable layouts from ordinary screen rows."""

from collections.abc import Sequence
from typing import Literal
from unicodedata import category, east_asian_width

from .text import PaintedText, Row, paint, row_parts, row_text

_BORDERS = {
    # Top corners, divider ends, bottom corners, then horizontal and vertical.
    "rounded": "╭╮├┤╰╯─│",
    "square": "┌┐├┤└┘─│",
    "double": "╔╗╠╣╚╝═║",
}


def cell_width(character: str) -> int:
    if category(character).startswith("M"):
        return 0
    return 2 if east_asian_width(character) in ("F", "W") else 1


def _width(line: Row) -> int:
    return sum(map(cell_width, row_text(line)))


def panel(
    lines: Sequence[Row],
    *,
    title: str = "",
    footer: Sequence[Row] | None = None,
    min_width: int = 0,
    border: Literal["rounded", "square", "double"] = "rounded",
    border_color: str | None = None,
) -> list[Row]:
    """Put rows inside a frame with an optional title and footer.

    `panel` returns a new list of rows. Pass it to `draw()`, or add more rows
    before or after it. The title and the body rows are centered. Footer rows
    start at the left edge.

    The panel is as wide as its widest row. Use `min_width` to keep the frame
    the same size when a message gets longer or shorter.

    Args:
        lines: The rows in the middle of the panel, for example the game
            board. Rows can contain painted text from `paint()`.
        title: Text for the top section. With an empty title, the panel has
            no top section.
        footer: Rows for the bottom section, for example a message and the
            controls.
        min_width: The smallest width of the content, in characters, without
            the frame and the padding.
        border: The shape of the frame.
        border_color: A color name for the frame and its dividers, for example
            `"cyan"`. The rows inside keep their own colors.

    Returns:
        The framed rows, ready for `draw()`.

    Raises:
        ValueError: `min_width` is negative, `border` is unknown, or
            `border_color` is not a known color name.

    Example:
        ```python
        screen = termcanvas.panel(
            board,
            title="Tic-Tac-Toe",
            footer=["X's turn.", "1-9: Choose a square   Q: Quit"],
            border_color="cyan",
        )
        termcanvas.draw(screen)
        ```
    """
    if min_width < 0:
        raise ValueError("Panel min_width cannot be negative.")
    if border not in _BORDERS:
        raise ValueError("Choose a rounded, square, or double panel border.")

    top_left, top_right, mid_left, mid_right, bottom_left, bottom_right, horizontal, vertical = (
        _BORDERS[border]
    )
    footer = footer or []
    body_width = max(map(_width, lines), default=0)
    width = max(min_width, body_width, _width(title), max(map(_width, footer), default=0))
    edge = horizontal * (width + 4)

    def frame(text: str) -> str | PaintedText:
        return paint(text, border_color) if border_color is not None else text

    def rule(left: str, right: str) -> Row:
        return frame(f"{left}{edge}{right}")

    def row(content: Row, indent: int = 0) -> Row:
        left = " " * (2 + indent)
        right = " " * (width - indent - _width(content) + 2)
        if border_color is None and isinstance(content, str):
            return f"{vertical}{left}{content}{right}{vertical}"
        return [frame(vertical), left, *row_parts(content), right, frame(vertical)]

    result = [rule(top_left, top_right)]
    if title:
        result.extend([row(title, (width - _width(title)) // 2), rule(mid_left, mid_right)])

    body_indent = (width - body_width) // 2
    result.append(row(""))
    result.extend(row(line, body_indent) for line in lines)
    result.append(row(""))

    if footer:
        result.append(rule(mid_left, mid_right))
        result.extend(row(line) for line in footer)
    result.append(rule(bottom_left, bottom_right))
    return result
