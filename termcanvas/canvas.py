"""Internal frame buffer and terminal rendering."""

import os
import sys
from collections.abc import Sequence
from threading import RLock
from typing import TextIO

from .layout import cell_width
from .printed import PrintedLines
from .terminal import ESC
from .text import PaintedText, Row, row_parts, row_text

ASCII_BOX = str.maketrans("╭┬╮├┼┤╰┴╯┌┐└┘╔╗╠╣╚╝─═│║", "+" * 19 + "--||")
# The number of printed lines below the game.
PRINTED_ROWS = 5


def write(text: str, stream: TextIO | None = None) -> None:
    stream = stream or sys.stdout
    try:
        stream.write(text)
    except UnicodeEncodeError:
        # Some Windows output streams cannot encode box-drawing characters.
        fallback = text.translate(ASCII_BOX)
        if fallback == text:
            raise
        stream.write(fallback)
    stream.flush()


def _clip_row(line: str, columns: int) -> str:
    """Clip to terminal cells, keeping combining marks with their base."""
    for index, character in enumerate(line):
        columns -= cell_width(character)
        if columns < 0:
            return line[:index]
    return line


def _render_row(
    line: Row, columns: int, styles: dict[str, str], use_color: bool
) -> str:
    text = row_text(line)
    visible = _clip_row(text, columns)
    if not visible or not use_color:
        return visible
    if isinstance(line, str):
        return "".join(styles.get(character, character) for character in visible) if styles else visible

    parts = []
    offset = 0
    for piece in row_parts(line):
        length = len(piece.text) if isinstance(piece, PaintedText) else len(piece)
        segment = visible[offset:offset + length]
        offset += length
        if not segment:
            continue
        if isinstance(piece, str):
            parts.extend(styles.get(character, character) for character in segment)
        elif isinstance(piece.style, str):
            parts.append(f"{piece.style}{segment}{ESC}[0m")
        else:
            for character in segment:
                style = piece.style.get(character)
                parts.append(
                    f"{style}{character}{ESC}[0m" if style else styles.get(character, character)
                )
    return "".join(parts)


def _printable(line: str) -> str:
    return "".join(
        character if character.isprintable() else " " for character in line.expandtabs(4)
    )


class Canvas:
    """Draw screen rows and remember which rows are already visible.

    With `show_printed`, the last lines that the game printed appear below
    the game rows.
    """

    def __init__(self, stream: TextIO, show_printed: bool = False) -> None:
        self.stream = stream
        self.show_printed = show_printed
        self.printed = PrintedLines(self.refresh if show_printed else None)
        self.lines: Sequence[Row] = []
        self.styles: dict[str, str] = {}
        self.previous: list[str] = []
        self.size = (0, 0)
        # print() can come from another thread while the game draws. A warning
        # printed while the screen is drawn comes from the same thread.
        self.lock = RLock()

    def draw(self, lines: Sequence[Row], styles: dict[str, str]) -> None:
        with self.lock:
            # A copy, so that a redraw after print() shows what was drawn.
            self.lines = list(lines)
            self.styles = styles
            self._show()

    def refresh(self) -> None:
        with self.lock:
            self._show()

    def last_screen(self) -> str:
        return "".join(row_text(line) + "\n" for line in self.lines)

    def _printed_rows(self, columns: int, free_rows: int, use_color: bool) -> list[str]:
        if not self.show_printed:
            return []
        # A blank row and a title row come before the printed lines. The game
        # rows have priority, so the printed lines only use free rows.
        lines = self.printed.last(min(PRINTED_ROWS, free_rows - 2))
        if not lines:
            return []
        title = "── print() " + "─" * columns
        rows = [_clip_row(text, columns) for text in [title, *map(_printable, lines)]]
        if use_color:
            rows = [f"{ESC}[2m{row}{ESC}[0m" for row in rows]
        return ["", *rows]

    def _show(self) -> None:
        size = os.get_terminal_size(self.stream.fileno())
        columns = size.columns or 80
        rows = size.lines or 24

        use_color = not os.environ.get("NO_COLOR")
        styled = {
            character: f"{style}{character}{ESC}[0m" for character, style in self.styles.items()
        }
        frame = [_render_row(line, columns, styled, use_color) for line in self.lines[:rows]]
        frame += self._printed_rows(columns, rows - len(frame), use_color)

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
            write("".join(updates), self.stream)
        self.previous = frame
        self.size = size
