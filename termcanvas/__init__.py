"""A text canvas and configurable keyboard controls for terminal games.

Put your game loop in a function, then call run(your_function) to play.
"""

from collections.abc import Callable
from unicodedata import category, east_asian_width

from .canvas import ESC, Canvas, write
from .colors import tile_style
from .terminal import terminal_keys


__all__ = ["draw", "read_command", "run"]

DEFAULT_COMMANDS = {
    "w": "up",
    "a": "left",
    "s": "down",
    "d": "right",
    "q": "quit",
}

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
    board: list[str],
    message: str = "",
    palette: dict[str, str] | None = None,
    *,
    title: str = "",
    tiles: dict[str, str] | None = None,
) -> None:
    """Draw a board of single-column characters and an optional message.

    Set a title to frame the board. Map board characters to display strings
    with tiles. The longest display string sets the width of every tile.
    Palette colors use the original board characters and accept a name
    like "yellow" or a pair like "gold on brown". Plain-text output keeps
    the original symbols.
    """
    status = message.splitlines()
    if any(line and not line.isprintable() for line in [title, *board, *status]):
        raise ValueError("Use printable characters in the title, board rows, and status lines.")

    if tiles is not None:
        for tile, text in tiles.items():
            if (
                not text
                or not text.isprintable()
                or any(
                    category(symbol).startswith("M") or east_asian_width(symbol) in ("F", "W")
                    for symbol in text
                )
            ):
                raise ValueError(f"Use printable single-column characters for tile {tile!r}.")

    styles = {tile: tile_style(tile, colors) for tile, colors in (palette or {}).items()}

    if _canvas is None:
        heading = [title] if title else []
        print("\n".join([*heading, *board, *status]))
        return

    _canvas.board = board[:]
    _canvas.status = status
    _canvas.styles = styles
    _canvas.title = title
    _canvas.tiles = tiles.copy() if tiles is not None else {}
    _canvas.refresh()


def read_command(commands: dict[str, str] | None = None) -> str:
    """Return a mapped action, or 'quit' when input ends.

    Pass a dictionary from keys to action names to replace the default
    W/A/S/D movement and Q to quit. Canvas keys are single ASCII characters.
    Input is case-insensitive.
    """
    if commands is None:
        commands = DEFAULT_COMMANDS

    actions = {}
    for key, action in commands.items():
        key = key.strip().lower()
        if not key or not key.isprintable() or key in actions:
            raise ValueError("Command keys must be printable and distinct.")
        if _canvas is not None and (len(key) != 1 or not key.isascii()):
            raise ValueError("Canvas commands must use single ASCII keys.")
        actions[key] = action
    if not actions:
        raise ValueError("Provide at least one command.")

    choices = ", ".join(key.upper() for key in actions)
    prompt = f"Choose an action ({choices})"
    if _canvas is not None:
        _canvas.prompt = prompt
        _canvas.refresh()
        while True:
            key = _canvas.read_key().lower()
            if key in ("", "\x04", "\x1a"):
                return "quit"
            if key in actions:
                return actions[key]

    while True:
        try:
            key = input(f"{prompt}: ").strip().lower()
        except EOFError:
            return "quit"

        if key in actions:
            return actions[key]
        print(f"Enter one of: {choices}.")
