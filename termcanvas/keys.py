"""Names shared by the terminal input backends."""

from enum import Enum


class Key(str, Enum):
    """Names for the special keys that `read_key()` and `read_keys()` return.

    Compare a key with a member, for example `key == Key.LEFT`. Each member is
    also a string, so `Key.LEFT == "left"` is `True`, and members work as
    dictionary keys.

    | Group | Members |
    | --- | --- |
    | Arrows | `UP`, `DOWN`, `LEFT`, `RIGHT` |
    | Editing | `ENTER`, `ESCAPE`, `SPACE`, `TAB`, `BACKSPACE`, `INSERT`, `DELETE` |
    | Navigation | `HOME`, `END`, `PAGE_UP`, `PAGE_DOWN` |
    | Function keys | `F1` to `F12` |
    | Other | `UNKNOWN`, for special keys that `termcanvas` does not recognize |

    Example:
        ```python
        from termcanvas.keys import Key

        key = termcanvas.read_key()
        if key == Key.UP:
            y -= 1
        ```
    """

    UP = "up"
    DOWN = "down"
    LEFT = "left"
    RIGHT = "right"
    ENTER = "enter"
    ESCAPE = "escape"
    SPACE = "space"
    TAB = "tab"
    BACKSPACE = "backspace"
    INSERT = "insert"
    DELETE = "delete"
    HOME = "home"
    END = "end"
    PAGE_UP = "page_up"
    PAGE_DOWN = "page_down"
    F1 = "f1"
    F2 = "f2"
    F3 = "f3"
    F4 = "f4"
    F5 = "f5"
    F6 = "f6"
    F7 = "f7"
    F8 = "f8"
    F9 = "f9"
    F10 = "f10"
    F11 = "f11"
    F12 = "f12"
    UNKNOWN = "unknown"

    def __str__(self) -> str:
        return self.value


CHARACTER_KEYS = {
    "\n": Key.ENTER,
    "\r": Key.ENTER,
    "\x1b": Key.ESCAPE,
    " ": Key.SPACE,
    "\t": Key.TAB,
    "\b": Key.BACKSPACE,
    "\x7f": Key.BACKSPACE,
}
FUNCTION_KEYS = tuple(Key[f"F{number}"] for number in range(1, 13))


def character_key(character: str) -> str:
    return CHARACTER_KEYS.get(character, character.lower())
