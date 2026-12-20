# Examples

The [examples folder](https://github.com/Julfried/termcanvas/tree/main/examples)
on GitHub contains complete games. Read the code, run it, and change it.

To run an example, download the file into your project folder and run it like
your own game, for example `uv run tic_tac_toe.py`.

## Getting started

Shows which key you pressed. This is the smallest complete program: draw the
screen, wait for a key, change the message.

Source: [getting_started.py](https://github.com/Julfried/termcanvas/blob/main/examples/getting_started.py)

**Shows:** `run()`, `draw()`, `read_key()`, key names such as `left` and
`space`

## Your first game

A counter that shows the basic game loop: draw, read a key, update.

Source: [your_first_game.py](https://github.com/Julfried/termcanvas/blob/main/examples/your_first_game.py)

**Shows:** `run()`, `draw()`, `read_key()`

## Debugging your games

A short game with a bug on purpose. Press ++d++ until the player `@` reaches
the right end of the row, then press ++d++ once more. The player disappears.
The game prints the key and the position after each move, and `debug=True`
shows these lines below the game. Use them to find and fix the bug.

Source: [debugging_your_games.py](https://github.com/Julfried/termcanvas/blob/main/examples/debugging_your_games.py)

**Shows:** `print()` to find mistakes, `run()` with `debug=True`

## Tic-Tac-Toe

Two players take turns on a 3 × 3 board. The game rejects moves to taken
squares and detects a win or a draw.

Source: [tic_tac_toe.py](https://github.com/Julfried/termcanvas/blob/main/examples/tic_tac_toe.py)

**Shows:** game state in a list, `panel()` with a colored frame, painted
marks, a final screen

## Painting the canvas

A small map with a legend. The map symbols and legend icons have colors, the
instructions stay plain.

Source: [painting_the_canvas.py](https://github.com/Julfried/termcanvas/blob/main/examples/painting_the_canvas.py)

**Shows:** `paint()` with a palette, rows made of several pieces
