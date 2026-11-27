import termcanvas


def main() -> None:
    score = 0
    controls = {"a": "add", "q": "quit"}

    while True:
        termcanvas.draw(
            [f"Score: {score}"],
            "A: Add a point   Q: Quit",
            title="Counter",
        )
        action = termcanvas.read_command(controls)
        if action == "quit":
            return
        score += 1


if __name__ == "__main__":
    termcanvas.run(main)
