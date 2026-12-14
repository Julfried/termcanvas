# Real-time games

In a turn-based game, nothing happens until the player presses a key. In a
real-time game, such as Snake, the game keeps moving. The player only changes
the direction.

For real-time games, use `read_keys(blocking=False)`. It returns immediately
with a **list of all keys** pressed since the last call. The list is empty when
no key was pressed.

## The real-time loop

Each pass through the loop is one step of the game:

1. **Draw** the current state.
2. **Wait** a short time with `time.sleep()`. This sets the speed of the game.
3. **Read** all keys pressed during the wait.
4. **Update** the state, even if no key was pressed.

## Example: steer a dot

The dot `@` moves by itself. The arrow keys change its direction. At an edge,
it comes back on the other side.

```python
import time

import termcanvas
from termcanvas.keys import Key

WIDTH = 20
HEIGHT = 8
DIRECTIONS = {
    Key.UP: (0, -1),
    Key.DOWN: (0, 1),
    Key.LEFT: (-1, 0),
    Key.RIGHT: (1, 0),
}


def make_rows(x, y):
    rows = []
    for row in range(HEIGHT):
        line = ""
        for column in range(WIDTH):
            if column == x and row == y:
                line += "@"
            else:
                line += "."
        rows.append(line)
    return rows


def main():
    x, y = 0, 0
    dx, dy = 1, 0

    while True:
        termcanvas.draw(make_rows(x, y) + ["", "Arrows: Steer   Q: Quit"])
        time.sleep(0.15)

        keys = termcanvas.read_keys(blocking=False)
        if keys is None or "q" in keys:
            return
        for key in keys:
            if key in DIRECTIONS:
                dx, dy = DIRECTIONS[key]

        x = (x + dx) % WIDTH
        y = (y + dy) % HEIGHT


if __name__ == "__main__":
    termcanvas.run(main)
```

The `%` operator makes the dot wrap around at the edges. Change `0.15` to make
the game faster or slower.

!!! tip "Many keys in one step"

    The player can press several keys during one wait. The loop goes through
    all of them, so the last direction wins.

## Plain-text mode

Plain-text mode reads whole lines, so it cannot check for keys without
waiting. There, `read_keys(blocking=False)` returns `None`, and the example
above ends at once. Run real-time games in a terminal.

## Waiting for keys

Without `blocking=False`, `read_keys()` waits until at least one key is
pressed. It then returns all keys that are ready. `read_key()` and
`read_keys()` take keys from the same queue, so you can use both in one game,
for example `read_key()` on a start screen.
