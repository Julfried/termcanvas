# termcanvas

Build a turn-based game with beginner Python. `termcanvas` draws the screen and reads key presses. You write the rules.

## Quick start

With [uv](https://docs.astral.sh/uv/getting-started/installation/) installed, run this from the `termcanvas` folder in a terminal:

```sh
uv run examples/your_first_game.py
```

Press **A** to add a point or **Q** to quit. In plain-text mode, press Enter after the key.

## Intro example: a counter

Each turn follows the same pattern: **draw the screen, read a key, update the game state**.

```python
import termcanvas


def main():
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

Pass `main` without parentheses so `termcanvas` can set up the terminal before it calls your function. Give `draw` one string per screen row. Add titles, borders, and controls as part of those rows.

## Make it your game

Copy the [counter](examples/your_first_game.py) to `game.py` in the project folder and run `uv run game.py`.

- **Start small:** Add a key that subtracts a point without going below zero.
- **Build a game:** Move a player along a five-cell line to reach a goal. Add walls and turn it into a maze when you are ready.
- **Try two players:** Run the [Tic-Tac-Toe example](examples/tic_tac_toe.py) with `uv run examples/tic_tac_toe.py`.

For a framed screen like Tic-Tac-Toe, pass your rows to `termcanvas.panel()` before drawing them.
See [Painting the Canvas](examples/painting_the_canvas.py) for how to color map symbols and legend icons without coloring the instructions.

Requires Python 3.10 or newer. No runtime dependencies.

## Inspiration and license

Inspired by Jelle Pelgrims’ [Turning the terminal into a canvas](https://jellepelgrims.com/posts/devlog/1-terminal-as-canvas). Released under the [MIT License](LICENSE).
