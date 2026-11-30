import termcanvas


def main() -> None:
    score = 0

    while True:
        termcanvas.draw(
            [f"Score: {score}"],
            "A: Add a point   Q: Quit",
            title="Counter",
        )
        key = termcanvas.read_key()
        if key is None or key == "q":
            return
        if key == "a":
            score += 1


if __name__ == "__main__":
    termcanvas.run(main)
