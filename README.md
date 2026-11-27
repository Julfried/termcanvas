# termcanvas

**A minimal terminal canvas for learning Python through turn-based games.**

Build a game with strings, lists, dictionaries, and functions. `termcanvas` draws the screen in place, adds optional color, and reads single key presses. You write the game loop and decide what happens on each turn.

It works for grids and maps, as well as hands of cards, word puzzles, and menus. No runtime dependencies or student-written classes are required.

## Quick start

Open a terminal in the `termcanvas` folder and run:

```sh
uv run examples/tic_tac_toe.py
```

`uv` sets up the Python environment for you. The project requires Python 3.10 or newer. If you are using this outside the course and do not have `uv`, see the [uv installation guide](https://docs.astral.sh/uv/getting-started/installation/).

## Your first game

This counter shows the same loop you can use for a game: draw the current state, read an action, then update the state. Open [`examples/your_first_game.py`](examples/your_first_game.py) to edit it, and run it with:

```sh
uv run examples/your_first_game.py
```

```python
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
```

Press **A** to add a point or **Q** to quit. In a supported terminal, you do not need to press Enter.

## Three functions

Import these functions from `termcanvas`. Its submodules are internal implementation details.

| Function | What it does |
| --- | --- |
| `run(main)` | Runs your game function and restores the terminal when it exits. Pass the function name without parentheses. |
| `draw(board, message="", palette=None, *, title="", tiles=None)` | Displays a list of strings, one per row, with an optional status message. Set `title` to request a frame. Use `palette` for colors and `tiles` for display symbols. |
| `read_command(commands=None)` | Waits for a key and returns the action you assigned to it. Use single ASCII keys for custom controls. The defaults are W/A/S/D for movement and Q to quit. |

Colors and display symbols are optional. For example, `palette={"#": "slate on navy"}` colors a wall and `tiles={"#": "▒▒▒"}` changes how it looks. The map and game rules still use `#`.

`termcanvas` waits for input between turns. It is designed for turn-based games, so it does not update on a timer. With redirected input or output, it uses plain text and line input.

## Next example: Tic-Tac-Toe

[Tic-Tac-Toe](examples/tic_tac_toe.py) uses the same three functions to draw a board, alternate between players, and check for three in a row. Use keys **1–9** to choose a square and **Q** to quit.

## Contributing

Bug reports, documentation fixes, and small examples are welcome. For terminal display or input bugs, include your operating system, terminal app, Python version, and a short example that shows the problem.

## Inspiration and license

The drawing approach was inspired by Jelle Pelgrims’ [Turning the terminal into a canvas](https://jellepelgrims.com/posts/devlog/1-terminal-as-canvas).

Released under the [MIT License](LICENSE).
