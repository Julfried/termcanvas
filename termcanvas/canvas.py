"""Internal frame buffer and terminal rendering."""

import os
import sys
from collections.abc import Sequence

from .layout import _PanelRow, _ScreenRow, cell_width
from .terminal import ESC, KeyReader

ASCII_BOX = str.maketrans("╭┬╮├┼┤╰┴╯┌┐└┘╔╗╠╣╚╝─═│║", "+" * 19 + "--||")


def write(text: str) -> None:
    try:
        sys.stdout.write(text)
    except UnicodeEncodeError:
        # Some Windows output streams cannot encode box-drawing characters.
        fallback = text.translate(ASCII_BOX)
        if fallback == text:
            raise
        sys.stdout.write(fallback)
    sys.stdout.flush()


def _clip_row(line: str, columns: int) -> str:
    """Clip to terminal cells, keeping combining marks with their base."""
    for index, character in enumerate(line):
        columns -= cell_width(character)
        if columns < 0:
            return line[:index]
    return line


def _render_row(
    line: _ScreenRow, columns: int, styles: dict[str, str], use_color: bool
) -> str:
    text = line.text if isinstance(line, _PanelRow) else line
    visible = _clip_row(text, columns)
    if not visible or not use_color:
        return visible
    if not isinstance(line, _PanelRow):
        return "".join(styles.get(character, character) for character in visible) if styles else visible

    style = line.border_style
    if line.full_border:
        return f"{style}{visible}{ESC}[0m"

    parts = [f"{style}{visible[0]}{ESC}[0m"]
    parts.extend(styles.get(character, character) for character in visible[1:-1])
    if len(visible) > 1:
        last = visible[-1]
        if len(visible) == len(text):
            parts.append(f"{style}{last}{ESC}[0m")
        else:
            parts.append(styles.get(last, last))
    return "".join(parts)


class Canvas:
    """Draw screen rows and remember which rows are already visible."""

    def __init__(self, read_key: KeyReader) -> None:
        self.read_key = read_key
        self.previous: list[str] = []
        self.size = (0, 0)

    def draw(self, lines: Sequence[_ScreenRow], styles: dict[str, str]) -> None:
        size = os.get_terminal_size(sys.stdout.fileno())
        columns = size.columns or 80
        rows = size.lines or 24

        use_color = not os.environ.get("NO_COLOR")
        styled = {character: f"{style}{character}{ESC}[0m" for character, style in styles.items()}
        frame = [_render_row(line, columns, styled, use_color) for line in lines[:rows]]

        previous = self.previous
        updates: list[str] = []
        if size != self.size:
            updates.append(f"{ESC}[2J")
            previous = []

        for index in range(max(len(previous), len(frame))):
            old = previous[index] if index < len(previous) else ""
            new = frame[index] if index < len(frame) else ""
            if old != new:
                updates.append(f"{ESC}[{index + 1};1H{ESC}[2K{new}")

        if updates:
            write("".join(updates))
        self.previous = frame
        self.size = size
