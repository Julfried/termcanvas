# Drawing the screen

A screen is a **list of strings**, one string for each row. You build the list,
and `draw()` shows it.
{ .tc-lead }

```python
termcanvas.draw([
    "Score: 0",
    "",
    "#######",
    "#@   X#",
    "#######",
])
```

<pre class="tc-screen" role="img" aria-label="A score, an empty row, and a small map with a player and a goal">Score: 0

#######
#@   X#
#######</pre>

Each call to `draw()` replaces the whole screen with the new list. `termcanvas`
only rewrites the rows that changed, so the screen does not flicker. Call
`draw()` once per turn, after you have built all the rows.

## Build rows from your game state

Keep the game state in normal variables, such as `position` and `goal`. Just
before you draw, turn the state into rows. A function keeps this tidy:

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

<pre class="tc-screen" role="img" aria-label="A row of five cells with the player in the second cell and the goal in the last">.@..X

A/D: Move   Q: Quit</pre>

When `position` changes, the next `make_row()` call puts the `@` in its new
place.

### Grids

For a board with several rows, store a **list of lists**: one inner list for
each row, one string for each cell. Join each inner list into one string to
draw it:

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

<pre class="tc-screen" role="img" aria-label="A small map with walls, the player, and a goal">#####
#@ X#
#####</pre>

To move the player, change two cells in `grid` and draw again.

## Text, controls, and messages

Messages and controls are rows too. Add them to the list where you want them
on the screen:

```python
rows = [make_row(position, goal)]
rows.append("")
rows.append(message)
rows.append("A/D: Move   Q: Quit")
termcanvas.draw(rows)
```

<pre class="tc-screen" role="img" aria-label="The row of cells, a message, and the controls">@...X

You cannot go further.
A/D: Move   Q: Quit</pre>

For a frame with a title and a footer, use [`panel()`](panels.md).

## Rules for rows

| Rule | Why |
| --- | --- |
| **One string per row.** | A row cannot contain `"\n"`. Put each line in its own string. |
| **Printable characters only.** | Tabs and other control characters raise a `ValueError`. |
| **Keep it small.** | Rows wider or taller than the terminal are cut off at the right and bottom edges. A screen of 80 × 24 characters fits almost every terminal. |

!!! tip "Box-drawing characters"

    You can use characters such as `─`, `│`, and `╭`. If a terminal cannot show
    them, `termcanvas` replaces them with `-`, `|`, and `+`.

## Colors

`draw()` shows plain text. To add color, use `paint()` or a palette. The
[colors guide](colors.md) shows both.

## Try it

- Change `make_row()` so that it draws 10 cells instead of 5.
- Add a second goal `Y` to the grid, and draw the grid again.
