import termcanvas


def main() -> None:
    message = "Press any key."

    while True:
        # 1. Draw the whole screen.
        termcanvas.draw(["Hello World!", "", message, "", "Q: Quit"])

        # 2. Wait until the player presses a key.
        key = termcanvas.read_key()
        if key is None or key == "q":
            break

        # 3. Change the message. The next draw() shows it.
        message = f"You pressed {key}."


if __name__ == "__main__":
    termcanvas.run(main)
