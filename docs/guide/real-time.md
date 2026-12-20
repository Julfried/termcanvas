# Real-time games

In a turn-based game, nothing happens until the player presses a key. In a
real-time game, the game keeps moving, even when nobody presses anything.
{ .tc-lead }

For real-time games, use `read_keys(blocking=False)` instead of `read_key()`.
It does not wait. It gives back a **list of all keys** pressed since the last
call, or an empty list when no key was pressed.

## The real-time loop

Each pass through the loop is one step of the game:

1. **Draw** the current state.
2. **Wait** a short time with `time.sleep()`. This sets the speed of the game.
3. **Read** all keys pressed during the wait.
4. **Update** the state, also when no key was pressed.

## Example: stop the bar

The marker `@` runs back and forth along a row by itself. Press ++space++
when it is on the target `|`. Each hit makes it faster.

<pre class="tc-screen" role="img" aria-label="A score, a bar with a gold marker and a mint target, a message, and the controls">Score: 2

------<span style="color:#ffdf88">@</span>---<span style="color:#aaf8bd">|</span>----------

Hit! The marker gets faster.
Space: Stop   Q: Quit</pre>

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
        screen = [
            f"Score: {score}",
            "",
            make_row(position),
            "",
            message,
            "Space: Stop   Q: Quit",
        ]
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

The whole game is also in the examples folder:
[stop_the_bar.py](../examples.md#stop-the-bar).

!!! warning "Each key arrives only once"

    `read_keys()` gives back a key in one step only. In the next step, the
    list is empty again. So do not build a message from the keys of this
    step. It would disappear in the next step.

    Instead, keep what the key changes in a variable, and create the variable
    **before** the loop. In the example, `message` changes only when
    ++space++ arrives, so it stays on the screen until the next ++space++.

!!! tip "Many keys in one step"

    The player can press several keys during one wait. `Key.SPACE in keys`
    checks all of them at once.

## Plain-text mode

Plain-text mode reads whole lines, so it cannot check for keys without
waiting. There, `read_keys(blocking=False)` returns `None`, and the example
above ends at once. Run real-time games in a terminal.

## Waiting for keys

Without `blocking=False`, `read_keys()` waits until at least one key is
pressed. It then gives back all keys that are ready. `read_key()` and
`read_keys()` take keys from the same queue, so you can use both in one game,
for example `read_key()` on a start screen.

## Try it

- Make the bar longer by changing `WIDTH`.
- End the game after five misses, and show the score on a final screen.
