# Keyboard input

`read_key()` waits for one key press and returns it. Your game decides what
the key means.

```python
key = termcanvas.read_key()
```

| The player presses | `read_key()` returns |
| --- | --- |
| A letter | The lowercase letter, for example `"a"`. ++shift+a++ also returns `"a"`. |
| A digit or symbol | The character, for example `"7"` or `"?"`. |
| An arrow or another special key | A `Key` value, for example `Key.LEFT`. |
| Nothing more, because input ended | `None` |

## Special keys

Import `Key` to compare with arrows, ++enter++, ++space++, and other special
keys:

```python
import termcanvas
from termcanvas.keys import Key

key = termcanvas.read_key()
if key == Key.LEFT:
    print("Move left")
```

The [API reference](../reference.md#termcanvas.keys.Key) lists all special keys. Keys that
`termcanvas` does not recognize return `Key.UNKNOWN`.

## Example: reach the goal

This game moves a player `@` along five cells. The arrow keys and ++a++ /
++d++ both work. A move past either end shows a message instead.

```python
import termcanvas
from termcanvas.keys import Key


def make_row(position: int, goal: int) -> str:
    row = ""
    for index in range(5):
        if index == position:
            row += "@"
        elif index == goal:
            row += "X"
        else:
            row += "."
    return row


def main() -> None:
    position = 0
    goal = 4
    message = "Reach the X."

    while position != goal:
        row = make_row(position, goal)
        termcanvas.draw([row, "", message, "Arrows or A/D: Move   Q: Quit"])
        key = termcanvas.read_key()
        if key is None or key == "q":
            return

        if key == "a" or key == Key.LEFT:
            step = -1
        elif key == "d" or key == Key.RIGHT:
            step = 1
        else:
            continue

        if 0 <= position + step < 5:
            position += step
            message = "Reach the X."
        else:
            message = "You cannot go further."

    termcanvas.draw([make_row(position, goal), "", "You win!", "Press any key to exit."])
    termcanvas.read_key()


if __name__ == "__main__":
    termcanvas.run(main)
```

!!! info "Unknown keys do nothing"

    When the player presses a key that your game does not use, the loop
    starts again with `continue`. The screen stays the same.

## Map keys with a dictionary

When many keys do similar things, a dictionary keeps the code short. `Key`
values work as dictionary keys:

```python
MOVES = {
    "w": (0, -1), Key.UP: (0, -1),
    "s": (0, 1), Key.DOWN: (0, 1),
    "a": (-1, 0), Key.LEFT: (-1, 0),
    "d": (1, 0), Key.RIGHT: (1, 0),
}

key = termcanvas.read_key()
if key in MOVES:
    dx, dy = MOVES[key]
```

## Show a final screen

When `main()` returns, `run()` restores the terminal and the game screen
disappears. To keep the last message visible, draw it and wait for one more
key, like the example above does at the end.

## Limits

Terminals do not report every key. For example, ++shift++ or ++ctrl++ alone
do not send anything, and some key combinations look the same as a single
key.
