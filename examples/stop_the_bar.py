"""Stop the moving marker on the target in this real-time game."""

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
