"""Build reusable layouts from ordinary screen rows."""

from collections.abc import Sequence
from typing import Literal
from unicodedata import category, east_asian_width

from .text import _Painted, _ScreenRow, paint, row_parts, row_text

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


def _width(line: _ScreenRow) -> int:
    return sum(map(cell_width, row_text(line)))


def panel(
    lines: Sequence[_ScreenRow],
    *,
    title: str = "",
    footer: Sequence[_ScreenRow] | None = None,
    min_width: int = 0,
    border: Literal["rounded", "square", "double"] = "rounded",
    border_color: str | None = None,
) -> list[_ScreenRow]:
    """Put screen rows inside a frame. Pass the result to ``draw()``.

    ``lines`` and ``title`` are centered. Use ``footer`` for left-aligned
    messages or controls below the play area.

    ``min_width`` sets the minimum width of the content in terminal columns.
    It excludes the border and the two spaces of padding on each side.
    The panel grows when a title, body row, or footer row is wider.

    ``border`` selects the shape of the frame. Use ``border_color`` to color
    just the frame and its dividers, for example ``"cyan"`` or ``"gold"``.
    This color takes priority over ``draw()``'s palette on the frame.
    Body and footer rows can mix plain strings and pieces from ``paint()``.
    Plain-text output does not use color.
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

    def frame(text: str) -> str | _Painted:
        return paint(text, border_color) if border_color is not None else text

    def rule(left: str, right: str) -> _ScreenRow:
        return frame(f"{left}{edge}{right}")

    def row(content: _ScreenRow, indent: int = 0) -> _ScreenRow:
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
