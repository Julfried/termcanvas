"""Collect print() output while a game uses the screen."""

import io
from collections import deque
from collections.abc import Callable
from threading import Lock

# Keep memory bounded when a fast game loop prints on every step.
LINE_LIMIT = 1000


class PrintedLines(io.TextIOBase):
    """Take the place of sys.stdout and sys.stderr while a game runs."""

    encoding = "utf-8"

    def __init__(self, on_change: Callable[[], None] | None = None) -> None:
        self.on_change = on_change
        self.lines: deque[str] = deque(maxlen=LINE_LIMIT)
        self.dropped = 0
        self.partial = ""
        self.lock = Lock()

    def writable(self) -> bool:
        return True

    def write(self, text: str) -> int:
        if not isinstance(text, str):
            raise TypeError(f"write() argument must be str, not {type(text).__name__}")
        with self.lock:
            *complete, self.partial = (self.partial + text).split("\n")
            self.dropped += max(0, len(self.lines) + len(complete) - LINE_LIMIT)
            self.lines.extend(complete)
        # print() writes each argument separately, so redraw once per line.
        # An unfinished line appears with the next draw().
        if complete and self.on_change is not None:
            self.on_change()
        return len(text)

    def last(self, count: int) -> list[str]:
        """Return the last `count` lines, including an unfinished line."""
        with self.lock:
            lines = list(self.lines)
            if self.partial:
                lines.append(self.partial)
        return lines[-count:] if count > 0 else []

    def text(self) -> str:
        """Return everything that was printed, for the normal screen."""
        with self.lock:
            lines = list(self.lines)
            if self.partial:
                lines.append(self.partial)
            dropped = self.dropped
        if not lines:
            return ""
        header = f"({dropped} earlier printed lines are not shown)\n" if dropped else ""
        return header + "\n".join(lines) + "\n"
