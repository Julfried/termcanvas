# termcanvas

Build terminal games with beginner Python. `termcanvas` draws the screen and reads key presses. You write the rules.

```sh
uv add termcanvas
```

## A first game

Save this as `game.py` and run it with `uv run game.py` in a terminal:

```python
import termcanvas


def main() -> None:
    score = 0

    while True:
        termcanvas.draw([f"Score: {score}", "", "A: Add a point   Q: Quit"])
        key = termcanvas.read_key()
        if key is None or key == "q":
            return
        if key == "a":
            score += 1


if __name__ == "__main__":
    termcanvas.run(main)
```

Press **A** to add a point and **Q** to quit.

## Learn more

- **[Documentation](https://julfried.github.io/termcanvas/)**: a tutorial, guides for panels, colors, and real-time games, and the API reference.
- **[Examples](https://github.com/Julfried/termcanvas/tree/main/examples)**: complete games such as Tic-Tac-Toe.

Requires Python 3.12 or newer. No runtime dependencies.

## License

Released under the [MIT License](https://github.com/Julfried/termcanvas/blob/main/LICENSE). Inspired by Jelle Pelgrims' [Turning the terminal into a canvas](https://jellepelgrims.com/posts/devlog/1-terminal-as-canvas).
