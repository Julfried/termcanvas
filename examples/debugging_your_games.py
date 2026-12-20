"""Find the bug in this game with print() and debug=True."""

import termcanvas

WIDTH = 5


def make_row(position: int) -> str:
    row = ""
    for index in range(WIDTH):
        if index == position:
            row += "@"
        else:
            row += "."
    return row


def main() -> None:
    position = 0

    while True:
        termcanvas.draw([make_row(position), "", "A/D: Move   Q: Quit"])

        key = termcanvas.read_key()
        if key is None or key == "q":
            break
        if key == "a" and position > 0:
            position -= 1
        if key == "d" and position < WIDTH:
            position += 1

        print("key:", key, "position:", position)


if __name__ == "__main__":
    termcanvas.run(main, debug=True)
