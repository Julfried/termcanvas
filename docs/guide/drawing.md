# Drawing the screen

A `termcanvas` screen is a **list of strings**. Each string is one row.
`draw()` replaces the whole screen with the rows you give it.

```python
termcanvas.draw([
    "Score: 0",
    "",
    "#######",
    "#@   X#",
    "#######",
])
```

`termcanvas` remembers the previous screen and only redraws the rows that
changed. The screen does not flicker, so you can call `draw()` once per turn.

## Build rows from your game state

Store the game state in normal variables, then turn it into rows just before
you draw. This example shows a player `@` and a goal `X` on a row of five
cells:

```python
def make_row(position: int, goal: int) -> str:
    row = ""
    for index in range(5):
        if index == position:
            row += "@"
        elif index == goal:
            row += "X"
        else:
            row += "."
    return row


termcanvas.draw([make_row(1, 4), "", "A/D: Move   Q: Quit"])
```

This draws `.@..X`, an empty row, and the controls.

### Grids

For a board or any other grid, store it as a list of lists. Join each inner
list into one string:

```python
grid = [
    ["#", "#", "#", "#", "#"],
    ["#", "@", " ", "X", "#"],
    ["#", "#", "#", "#", "#"],
]

rows = []
for line in grid:
    rows.append("".join(line))

termcanvas.draw(rows)
```

To move the player, change two cells in `grid` and draw again.

## Text, controls, and messages

Messages and controls are rows too. Put them where you want them:

```python
rows = make_board(board)
rows.append("")
rows.append(message)
rows.append("Arrows: Move   Q: Quit")
termcanvas.draw(rows)
```

For a framed layout with a title and a footer, use
[`panel()`](panels.md).

## Rules for rows

- **One string per row.** A row cannot contain `"\n"`. Put each line in its
  own string.
- **Printable characters only.** Tabs and other control characters raise a
  `ValueError`.
- **Keep it small.** Rows that are wider or taller than the terminal are cut
  off at the right and bottom edges. A screen of 80 × 24 characters fits
  almost every terminal.

!!! tip "Box-drawing characters"

    You can use characters such as `─`, `│`, and `╭`. If the terminal cannot
    show them, `termcanvas` replaces them with `-`, `|`, and `+`.

## Colors

To add color, see [Colors](colors.md). `draw()` also accepts a `palette` that
colors a character everywhere on the screen:

```python
termcanvas.draw(rows, palette={"#": "slate on navy", "@": "aqua"})
```

!!! warning

    A screen-wide palette also colors matching letters in your messages. To
    color only the map, use [`paint()`](colors.md) instead.
