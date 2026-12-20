# Examples

The [examples folder](https://github.com/Julfried/termcanvas/tree/main/examples)
on GitHub contains complete games. Read the code, run it, and change it.

To run an example, download the file into your project folder and run it like
your own game, for example `uv run tic_tac_toe.py`.

The examples go from simple to more advanced. Each one adds something new.
After the last one, you have used every part of `termcanvas`.

## Getting started

Shows which key you pressed. This is the smallest complete program: draw the
screen, wait for a key, change the message.

Source: [getting_started.py](https://github.com/Julfried/termcanvas/blob/main/examples/getting_started.py)

**Shows:** `run()`, `draw()`, `read_key()`, key names such as `left` and
`space`

## Reach the goal

Move the player `@` along a row of five cells until it reaches the goal `X`.
The [keyboard guide](guide/keyboard.md#example-reach-the-goal) explains the
code.

Source: [reach_the_goal.py](https://github.com/Julfried/termcanvas/blob/main/examples/reach_the_goal.py)

**New:** game state in variables, a row built with a loop, arrow keys with
`Key`, a final screen

## Debugging your games

A short game with a bug on purpose. Press ++d++ until the player `@` reaches
the right end of the row, then press ++d++ once more. The player disappears.
The game prints the key and the position after each move, and `debug=True`
shows these lines below the game. Use them to find and fix the bug.

Source: [debugging_your_games.py](https://github.com/Julfried/termcanvas/blob/main/examples/debugging_your_games.py)

**New:** `print()` to find mistakes, `run()` with `debug=True`

## Painting the canvas

A small map with a legend. The map symbols and legend icons have colors, the
instructions stay plain.

Source: [painting_the_canvas.py](https://github.com/Julfried/termcanvas/blob/main/examples/painting_the_canvas.py)

**New:** `paint()` with a palette, rows made of several pieces, `panel()`
with a title and a footer

## Tic-Tac-Toe

Two players take turns on a 3 × 3 board. The game rejects moves to taken
squares and detects a win or a draw.

Source: [tic_tac_toe.py](https://github.com/Julfried/termcanvas/blob/main/examples/tic_tac_toe.py)

**New:** a complete game: the board in a list, functions for the rules, a
colored frame, painted marks

## Stop the bar

A marker runs back and forth along a row by itself. Press ++space++ when it is
on the target. Each hit makes it faster. The
[real-time guide](guide/real-time.md#example-stop-the-bar) explains the
code.

Source: [stop_the_bar.py](https://github.com/Julfried/termcanvas/blob/main/examples/stop_the_bar.py)

**New:** a real-time game with `read_keys(blocking=False)` and
`time.sleep()`, colors for the whole screen with `draw(palette=...)`
