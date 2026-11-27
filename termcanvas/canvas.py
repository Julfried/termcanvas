"""Internal frame buffer and terminal rendering."""

import os
import sys
from collections.abc import Callable
from textwrap import wrap

ESC = "\033"


def write(text: str) -> None:
    sys.stdout.write(text)
    sys.stdout.flush()


def _supported(text: str) -> bool:
    try:
        text.encode(sys.stdout.encoding or "utf-8")
    except UnicodeEncodeError:
        return False
    return True


class Canvas:
    """Lay out the game screen and remember which rows are already visible."""

    def __init__(self, read_key: Callable[[], str]) -> None:
        self.read_key = read_key
        self.board: list[str] = []
        self.status: list[str] = []
        self.styles: dict[str, str] = {}
        self.title = ""
        self.tiles: dict[str, str] = {}
        self.prompt = ""
        self.previous: list[str] = []
        self.size = (0, 0)

    def _board_rows(
        self, columns: int, rows: int, tile_width: int, use_color: bool
    ) -> list[tuple[str, int]]:
        symbols = {
            tile: text for tile, text in self.tiles.items()
            if len(text) <= tile_width and _supported(text)
        }
        frame: list[tuple[str, int]] = []
        for row in self.board[:rows]:
            row = row[:columns // tile_width]
            cells: list[str] = []
            for tile in row:
                text = symbols.get(tile, tile).center(tile_width)
                style = self.styles.get(tile) if use_color else None
                cells.append(f"{style}{text}{ESC}[0m" if style else text)
            frame.append(("".join(cells), len(row) * tile_width))
        return frame

    def _compact_frame(
        self, columns: int, rows: int, tile_width: int, use_color: bool
    ) -> list[str]:
        available_rows = rows - 1 if self.prompt else rows
        board_rows = self._board_rows(columns, available_rows, tile_width, use_color)
        frame = [row for row, _ in board_rows]
        frame.extend(line[:columns] for line in self.status[:available_rows - len(frame)])
        if self.prompt:
            frame.append(self.prompt[:columns])
        return frame

    def _framed_screen(
        self, columns: int, rows: int, board_width: int, tile_width: int, use_color: bool
    ) -> list[str]:
        width = min(columns - 4, max(52, board_width, len(self.title)))
        if width < max(24, board_width):
            return []

        status: list[str] = []
        for message in self.status:
            status.extend(wrap(message, width) or [""])
        if len(self.board) + len(status) + 9 > rows:
            return []

        horizontal, vertical = "─", "│"
        top, middle, bottom = ("╭", "╮"), ("├", "┤"), ("╰", "╯")
        if not _supported(horizontal + vertical + "".join(top + middle + bottom)):
            horizontal, vertical = "-", "|"
            top = middle = bottom = ("+", "+")

        indent = " " * ((columns - width - 4) // 2)
        edge = vertical
        if use_color:
            edge = f"{ESC}[36m{vertical}{ESC}[0m"

        def rule(ends: tuple[str, str]) -> str:
            line = ends[0] + horizontal * (width + 2) + ends[1]
            return f"{indent}{ESC}[36m{line}{ESC}[0m" if use_color else indent + line

        def line(text: str, length: int, left: int = 0) -> str:
            right = width - length - left
            return f"{indent}{edge} {' ' * left}{text}{' ' * right} {edge}"

        title = self.title[:width]
        heading = f"{ESC}[1m{title}{ESC}[0m" if use_color else title
        frame = [
            rule(top),
            line(heading, len(title), (width - len(title)) // 2),
            rule(middle),
            line("", 0),
        ]
        board_offset = (width - board_width) // 2
        for text, length in self._board_rows(width, rows, tile_width, use_color):
            frame.append(line(text, length, board_offset))
        frame.extend([line("", 0), rule(middle)])
        frame.extend(line(text, len(text)) for text in status)
        frame.append(line("", 0))
        prompt = self.prompt[:width]
        frame.append(line(prompt, len(prompt)))
        frame.append(rule(bottom))
        return frame

    def refresh(self) -> None:
        size = os.get_terminal_size(sys.stdout.fileno())
        columns = size.columns or 80
        rows = size.lines or 24
        use_color = not os.environ.get("NO_COLOR")

        tile_width = max(map(len, self.tiles.values()), default=1)
        board_columns = max(map(len, self.board), default=0)
        if board_columns * tile_width > columns:
            tile_width = 1

        # Lay out and clip the text before adding ANSI color codes.
        frame = []
        if self.title:
            frame = self._framed_screen(
                columns, rows, board_columns * tile_width, tile_width, use_color
            )
        if not frame:
            frame = self._compact_frame(columns, rows, tile_width, use_color)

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
