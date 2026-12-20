"""Move the player along a row with the arrow keys until it reaches the goal."""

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
