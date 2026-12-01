"""A text canvas and single-key input for terminal games.

Put your game loop in a function, then call run(your_function) to play.
"""

from collections.abc import Callable

from .canvas import Canvas, write
from .colors import character_style
from .keys import Key, character_key
from .layout import _PanelRow, _ScreenRow, panel
from .terminal import ESC, terminal_keys

__all__ = ["Key", "draw", "panel", "read_key", "run"]

_canvas: Canvas | None = None


def run(game: Callable[[], None]) -> None:
    """Run a game on an in-place canvas and restore the terminal on exit.

    With redirected streams or a terminal without canvas support, use plain
    text and line input instead.
    """
    global _canvas
    if _canvas is not None:
        raise RuntimeError("A game is already using the terminal canvas.")

    with terminal_keys() as read_key:
        if read_key is None:
            game()
            return

        _canvas = Canvas(read_key)
        try:
            write(f"{ESC}[?1049h{ESC}[?25l")
            game()
        except KeyboardInterrupt:
            pass
        finally:
            _canvas = None
            write(f"{ESC}[0m{ESC}[?1049l{ESC}[?25h")


def draw(
    lines: list[str] | list[_ScreenRow],
    *,
    palette: dict[str, str] | None = None,
) -> None:
    """Replace the screen with plain strings or rows returned by ``panel()``.

    Include headings, borders, and messages in the rows where you want them.
    A terminal clips rows at its right and bottom edges. Use palette to map
    characters to colors like "yellow" or "gold on brown". In plain-text mode,
    print the rows without clipping or color. If the output cannot encode
    common box-drawing characters, use ASCII equivalents.
    """
    if not isinstance(lines, list) or any(not isinstance(line, (str, _PanelRow)) for line in lines):
        raise TypeError("Pass a list of strings or rows returned by panel().")
    text = [line.text if isinstance(line, _PanelRow) else line for line in lines]
    if any(line and not line.isprintable() for line in text):
        raise ValueError("Use printable characters and pass each screen row as a separate string.")

    styles = {
        character: character_style(character, colors)
        for character, colors in (palette or {}).items()
    }

    if _canvas is None:
        write("\n".join(text) + "\n")
        return

    _canvas.draw(lines, styles)


def read_key() -> str | None:
    """Wait for a key, or return None when input ends.

    Letters are lowercase. Special keys such as arrows return Key members.
    Unrecognized special keys return Key.UNKNOWN. Terminals do not report
    every key or distinguish every modifier combination.

    Outside run(), or when run() uses plain-text mode, type one character or
    a Key value (such as "left"), then press Enter. A blank line represents Enter.
    """
    if _canvas is not None:
        return _canvas.read_key()

    try:
        text = input("Key: ")
    except EOFError:
        return None
    if not text:
        return Key.ENTER
    if len(text) == 1:
        return character_key(text)
    try:
        return Key(text.strip().lower())
    except ValueError:
        return Key.UNKNOWN
