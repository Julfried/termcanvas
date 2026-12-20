<div align="center">

# termcanvas

**Build terminal games with beginner Python.**

termcanvas draws the screen and reads key presses. You write the rules with strings, lists, loops, and functions.

[![PyPI](https://img.shields.io/pypi/v/termcanvas)](https://pypi.org/project/termcanvas/)
[![Python](https://img.shields.io/pypi/pyversions/termcanvas)](https://pypi.org/project/termcanvas/)
[![License](https://img.shields.io/pypi/l/termcanvas)](https://github.com/Julfried/termcanvas/blob/main/LICENSE)

**[Documentation](https://julfried.github.io/termcanvas/)** ·
[Get started](https://julfried.github.io/termcanvas/getting-started/) ·
[Guide](https://julfried.github.io/termcanvas/guide/drawing/) ·
[Examples](https://julfried.github.io/termcanvas/examples/) ·
[API reference](https://julfried.github.io/termcanvas/reference/)

<img src="https://raw.githubusercontent.com/Julfried/termcanvas/main/docs/assets/tic-tac-toe.svg" width="582" alt="A Tic-Tac-Toe game drawn with termcanvas in the VS Code terminal">

</div>

## Install

```sh
uv add termcanvas
```

termcanvas needs Python 3.12 or newer and has no dependencies. It runs on Windows, macOS, and Linux.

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

## Where to go next

- **[Get started](https://julfried.github.io/termcanvas/getting-started/)**: install termcanvas, run a first game, and learn the game loop.
- **[Guide](https://julfried.github.io/termcanvas/guide/drawing/)**: draw screens, frame them in panels, add color, read keys, and build real-time games.
- **[Examples](https://julfried.github.io/termcanvas/examples/)**: complete games to read, run, and change.
- **[API reference](https://julfried.github.io/termcanvas/reference/)**: every function and option, with examples.

## License

Released under the [MIT License](https://github.com/Julfried/termcanvas/blob/main/LICENSE). Inspired by Jelle Pelgrims' [Turning the terminal into a canvas](https://jellepelgrims.com/posts/devlog/1-terminal-as-canvas).
