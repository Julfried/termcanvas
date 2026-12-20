# Real-time games

In a turn-based game, nothing happens until the player presses a key. In a
real-time game, the game keeps moving, also when the player presses nothing.

For real-time games, use `read_keys(blocking=False)`. It returns immediately
with a **list of all keys** pressed since the last call. The list is empty when
no key was pressed.

## The real-time loop

Each pass through the loop is one step of the game:

1. **Draw** the current state.
2. **Wait** a short time with `time.sleep()`. This sets the speed of the game.
3. **Read** all keys pressed during the wait.
4. **Update** the state, even if no key was pressed.

## Example: stop the bar

The marker `@` runs back and forth along a row by itself. Press ++space++
when it is on the target `|`. Each hit makes it faster.

```python
import time

import termcanvas
from termcanvas.keys import Key

WIDTH = 21
TARGET = WIDTH // 2
PALETTE = {"|": "mint", "@": "gold"}


def make_row(position: int) -> str:
    row = ""
    for index in range(WIDTH):
        if index == position:
            row += "@"
        elif index == TARGET:
            row += "|"
        else:
            row += "-"
    return row


def main() -> None:
    position = 0
    step = 1
    delay = 0.1
    score = 0
    message = "Press Space when @ is on |."

    while True:
        screen = [f"Score: {score}", "", make_row(position), "", message, "Space: Stop   Q: Quit"]
        termcanvas.draw(screen, palette=PALETTE)
        time.sleep(delay)

        keys = termcanvas.read_keys(blocking=False)
        if keys is None or "q" in keys:
            return
        if Key.SPACE in keys:
            if position == TARGET:
                score += 1
                delay = max(0.02, delay * 0.8)
                message = "Hit! The marker gets faster."
            else:
                message = "Missed. Try again."

        # The marker keeps moving and turns around at both ends.
        position += step
        if position == 0 or position == WIDTH - 1:
            step = -step


if __name__ == "__main__":
    termcanvas.run(main)
```

Change `0.1` to make the game faster or slower. `palette` colors every `|`
and `@` on the screen, also the ones in the message. The
[colors guide](colors.md#color-symbols-on-the-whole-screen) explains this.

!!! tip "Many keys in one step"

    The player can press several keys during one wait. `Key.SPACE in keys`
    checks all of them at once.

## Plain-text mode

Plain-text mode reads whole lines, so it cannot check for keys without
waiting. There, `read_keys(blocking=False)` returns `None`, and the example
above ends at once. Run real-time games in a terminal.

## Waiting for keys

Without `blocking=False`, `read_keys()` waits until at least one key is
pressed. It then returns all keys that are ready. `read_key()` and
`read_keys()` take keys from the same queue, so you can use both in one game,
for example `read_key()` on a start screen.
