"""A text canvas and single-key input for terminal games.

Put your game loop in a function, then call run(your_function) to play.
"""

import sys
from collections.abc import Callable, Sequence

from .canvas import Canvas, write
from .colors import character_style
from .key_buffer import KeyBuffer
from .keys import Key, character_key
from .layout import panel
from .terminal import ESC, terminal_keys
from .text import Row, paint, row_text

__all__ = ["Key", "draw", "paint", "panel", "read_key", "read_keys", "run"]

_canvas: Canvas | None = None
_keys: KeyBuffer | None = None


def run(game: Callable[[], None], *, debug: bool = False) -> None:
    """Run a game and restore the terminal when it ends.

    `run` prepares the terminal, calls `game()`, and restores the terminal
    when `game` returns, raises an error, or the player presses Ctrl+C.
    Pass your game function without parentheses.

    You can use `print()` to find mistakes. When the game ends, all printed
    lines appear in the terminal. To see them while you play, use
    `debug=True`. After an error, `run` also shows the last screen above the
    error message.

    When the terminal cannot read single keys, for example because input or
    output is redirected, the game runs in plain-text mode instead.

    Args:
        game: The function with your game loop. It takes no arguments.
        debug: With `True`, the last printed lines appear below the game
            while it runs. Remove it when your game is finished. You can keep
            your `print()` calls.

    Raises:
        RuntimeError: Another game is already running.

    Example:
        ```python
        if __name__ == "__main__":
            termcanvas.run(main)
        ```

        While you look for a mistake:

        ```python
        termcanvas.run(main, debug=True)
        ```
    """
    global _canvas, _keys
    if _canvas is not None:
        raise RuntimeError("A game is already using the terminal canvas.")

    with terminal_keys() as read_key:
        if read_key is None:
            game()
            return

        stdout, stderr = sys.stdout, sys.stderr
        canvas = Canvas(stdout, show_printed=debug)
        _canvas = canvas
        keys = KeyBuffer(read_key)
        _keys = keys
        crashed = False
        try:
            write(f"{ESC}[?1049h{ESC}[?25l")
            # Printed text would break the screen, so the canvas collects it.
            sys.stdout = sys.stderr = canvas.printed
            game()
        except KeyboardInterrupt:
            pass
        except Exception:
            crashed = True
            raise
        finally:
            sys.stdout, sys.stderr = stdout, stderr
            _canvas = None
            _keys = None
            try:
                keys.close()
            finally:
                write(f"{ESC}[0m{ESC}[?1049l{ESC}[?25h")
                # The game screen is gone now. Keep the printed lines, and
                # after an error, the last screen, above the traceback.
                write(canvas.printed.text())
                if crashed and canvas.lines:
                    write("Last screen before the error:\n" + canvas.last_screen())


def draw(
    lines: Sequence[Row],
    *,
    palette: dict[str, str] | None = None,
) -> None:
    """Replace the screen with new rows.

    Each row is one line on the screen. A row can be a string, painted text
    from `paint()`, or a list of both, joined from left to right. Put titles,
    messages, and controls in the rows where you want them, or use `panel()`
    for a framed layout.

    `draw` only redraws the rows that changed. Rows that do not fit in the
    terminal are cut off at the right and bottom edges. If the terminal cannot
    show box-drawing characters such as `─`, they change to `-`, `|`, and `+`.
    In plain-text mode, `draw` prints the rows below the previous screen,
    without color.

    Args:
        lines: The rows to show, from top to bottom.
        palette: Colors for single characters on the whole screen, for
            example `{"#": "slate on navy"}`. To color only part of the
            screen, use `paint()` instead.

    Raises:
        TypeError: `lines` is a single string, or a row has the wrong type.
        ValueError: A row contains a line break or another character that
            cannot be printed, or `palette` contains an unknown color name.

    Example:
        ```python
        termcanvas.draw([f"Score: {score}", "", "A: Add a point   Q: Quit"])
        ```
    """
    if isinstance(lines, str) or not isinstance(lines, Sequence):
        raise TypeError("Pass a sequence of screen rows.")
    text = [row_text(line) for line in lines]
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
    """Wait for one key press and return it.

    Letters are lowercase, so A and Shift+A both return `"a"`. Digits and
    symbols return the character, for example `"7"`. Special keys, such as
    the arrow keys, return a `Key` member, for example `Key.LEFT`. Special
    keys that `termcanvas` does not recognize return `Key.UNKNOWN`. Terminals
    do not report every key, such as Shift alone.

    In plain-text mode, type one character or the name of a special key,
    such as `left`, and press Enter. An empty line counts as Enter.

    Returns:
        The key, or `None` when no more input is available.

    Example:
        ```python
        key = termcanvas.read_key()
        if key == "a" or key == Key.LEFT:
            position -= 1
        ```
    """
    if _keys is not None:
        return _keys.read_key()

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


def read_keys(*, blocking: bool = True) -> list[str] | None:
    """Return all keys pressed since the last call.

    Use this function for real-time games, where the game keeps moving
    between key presses. The keys are in the order they were pressed.
    `read_key()` and `read_keys()` take keys from the same queue.

    Args:
        blocking: With `True`, wait until at least one key is pressed. With
            `False`, return at once, with an empty list if no key was
            pressed.

    Returns:
        The keys, or `None` when no more input is available. Plain-text mode
            reads whole lines, so there a call with `blocking=True` returns
            one key in a list, and a call with `blocking=False` returns `None`.

    Example:
        One step of a real-time game:

        ```python
        time.sleep(0.15)
        keys = termcanvas.read_keys(blocking=False)
        if keys is None or "q" in keys:
            return
        ```
    """
    if _keys is not None:
        return _keys.read_keys(blocking)
    if not blocking:
        return None
    key = read_key()
    return [key] if key is not None else None
