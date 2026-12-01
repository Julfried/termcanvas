"""Build reusable layouts from ordinary screen rows."""

from typing import Literal
from unicodedata import category, east_asian_width

from .colors import character_style

_BORDERS = {
    # Top corners, divider ends, bottom corners, then horizontal and vertical.
    "rounded": "╭╮├┤╰╯─│",
    "square": "┌┐├┤└┘─│",
    "double": "╔╗╠╣╚╝═║",
}


class _PanelRow(str):
    """Keep border styling separate from the printable row text."""

    def __new__(cls, text: str, style: str, full_border: bool = False) -> "_PanelRow":
        row = super().__new__(cls, text)
        row.border_style = style
        row.full_border = full_border
        return row


def cell_width(character: str) -> int:
    if category(character).startswith("M"):
        return 0
    return 2 if east_asian_width(character) in ("F", "W") else 1


def _width(line: str) -> int:
    return sum(map(cell_width, line))


def panel(
    lines: list[str],
    *,
    title: str = "",
    footer: list[str] | None = None,
    min_width: int = 0,
    border: Literal["rounded", "square", "double"] = "rounded",
    border_color: str | None = None,
) -> list[str]:
    """Put screen rows inside a frame. Pass the result to ``draw()``.

    ``lines`` and ``title`` are centered. Use ``footer`` for left-aligned
    messages or controls below the play area.

    ``min_width`` sets the minimum width of the content in terminal columns.
    It excludes the border and the two spaces of padding on each side.
    The panel grows when a title, body row, or footer row is wider.

    ``border`` selects the shape of the frame. Use ``border_color`` to color
    just the frame and its dividers, for example ``"cyan"`` or ``"gold"``.
    This color takes priority over ``draw()``'s palette on the frame.
    Plain-text output does not use color.
    """
    if min_width < 0:
        raise ValueError("Panel min_width cannot be negative.")
    if border not in _BORDERS:
        raise ValueError("Choose a rounded, square, or double panel border.")

    top_left, top_right, mid_left, mid_right, bottom_left, bottom_right, horizontal, vertical = (
        _BORDERS[border]
    )
    style = character_style("panel border", border_color) if border_color is not None else ""
    footer = footer or []
    body_width = max(map(_width, lines), default=0)
    width = max(min_width, body_width, _width(title), max(map(_width, footer), default=0))
    edge = horizontal * (width + 4)

    def rule(left: str, right: str) -> str:
        return _PanelRow(f"{left}{edge}{right}", style, full_border=True)

    def row(text: str, indent: int = 0) -> str:
        padding = " " * (width - indent - _width(text))
        return _PanelRow(f"{vertical}  {' ' * indent}{text}{padding}  {vertical}", style)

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
