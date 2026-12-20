# Get started

This page shows how to install `termcanvas`, run a first game, and understand
the loop that every game uses.

## Install

You need Python 3.12 or newer. Install `termcanvas` into the environment of
your project:

=== "uv"

    ```sh
    uv add termcanvas
    ```

=== "uv pip"

    ```sh
    uv pip install termcanvas
    ```

=== "pip"

    ```sh
    python -m pip install termcanvas
    ```

## Your first game

Create a file named `game.py` with this code:

```python title="game.py"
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

Open a terminal in the same folder and run it:

=== "uv"

    ```sh
    uv run game.py
    ```

=== "python"

    ```sh
    python game.py
    ```

Press ++a++ to add a point. Press ++q++ to quit. You do not need to press
++enter++.

!!! warning "Run games in a terminal"

    Use a terminal, such as the integrated terminal in VS Code. A Jupyter
    notebook or an output panel cannot read single keys. In that case,
    `termcanvas` uses [plain-text mode](#plain-text-mode).

## The game loop

Every game repeats the same three steps:

1. **Draw** the current state. `draw()` takes a list of strings, one per
   screen row.
2. **Read** a key. `read_key()` waits until the player presses a key and
   returns it, for example `"a"`.
3. **Update** the state. Change your variables, or `return` to end the game.

`read_key()` returns `None` when no more input is available. Treat it like
++q++, so your game always ends cleanly.

### Why `run(main)`?

In plain Python scripts, you call `main()` yourself. Here, you pass `main`
**without parentheses** to `termcanvas.run()`. `run()` prepares the terminal,
calls your function, and restores the terminal when your function ends, even
if an error occurs.

## Find mistakes

**Use `print()`.** When the game ends, all printed lines appear in the
terminal.

```python
key = termcanvas.read_key()
print("key:", key, "score:", score)
```

To see the printed lines while you play, add `debug=True`. The last printed
lines then appear below the game:

```python
termcanvas.run(main, debug=True)
```

When your game is finished, remove `debug=True`. You can keep your `print()`
calls. To practice, find the bug in the
[debugging example](examples.md#debugging-your-games).

**Read the error message.** When an error stops your game, `termcanvas` shows
the last screen above the error message. The error message shows the file and
the line number. In VS Code, ++ctrl++-click the file name (++cmd++-click on
macOS) to open that line.

**Pause the game with a breakpoint.** In VS Code, click to the left of a line
number to set a breakpoint, then press ++f5++. The game stops at that line,
and VS Code shows the values of your variables. Press ++f10++ to run the next
line, or ++f5++ to continue.

Do not use `input()` or `breakpoint()` inside a game. They need the terminal
that the game uses.

## Plain-text mode

When the terminal cannot read single keys, `termcanvas` changes to plain-text
mode:

- `draw()` prints each screen below the previous one, without color.
- `read_key()` shows a `Key:` prompt. Type the key and press ++enter++.
  For a special key, type its name, such as `left` or `space`.

Your game code does not change. Plain-text mode is also useful to test a game
with input from a file.

## Next steps

Try these changes to the counter:

- **Start small:** Add a key that subtracts a point. Do not let the score go
  below zero.
- **Build a game:** Move a player along a row of five cells to reach a goal.
  The [Reach the goal example](examples.md#reach-the-goal) shows how.
- **Add a second player:** Look at the
  [Tic-Tac-Toe example](examples.md#tic-tac-toe).

Then continue with the guide, starting with
[Drawing the screen](guide/drawing.md).
