"""Internal frame buffer and terminal rendering."""

import os
import sys
from unicodedata import category, east_asian_width

from .terminal import KeyReader

ESC = "\033"
ASCII_BOX = str.maketrans("╭┬╮├┼┤╰┴╯┌┐└┘─│", "+" * 13 + "-|")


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
        if category(character).startswith("M"):
            continue
        columns -= 2 if east_asian_width(character) in ("F", "W") else 1
        if columns < 0:
            return line[:index]
    return line


class Canvas:
    """Draw screen rows and remember which rows are already visible."""

    def __init__(self, read_key: KeyReader) -> None:
        self.read_key = read_key
        self.previous: list[str] = []
        self.size = (0, 0)

    def draw(self, lines: list[str], styles: dict[str, str]) -> None:
        size = os.get_terminal_size(sys.stdout.fileno())
        columns = size.columns or 80
        rows = size.lines or 24

        # Clip the visible text before adding ANSI color codes.
        frame = [_clip_row(line, columns) for line in lines[:rows]]
        if styles and not os.environ.get("NO_COLOR"):
            styled = {
                character: f"{style}{character}{ESC}[0m"
                for character, style in styles.items()
            }
            frame = [
                "".join(styled.get(character, character) for character in line)
                for line in frame
            ]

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
