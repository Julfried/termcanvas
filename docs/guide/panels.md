# Panels

`panel()` puts your rows in a frame, with a title above and a footer below.
It gives back a new list of rows, ready for `draw()`.
{ .tc-lead }

```python
board = [
    " 1 | 2 | 3 ",
    "---+---+---",
    " 4 | 5 | 6 ",
    "---+---+---",
    " 7 | 8 | 9 ",
]

screen = termcanvas.panel(
    board,
    title="Tic-Tac-Toe",
    footer=["X's turn.", "1-9: Choose a square   Q: Quit"],
)
termcanvas.draw(screen)
```

<pre class="tc-screen" role="img" aria-label="The Tic-Tac-Toe panel">╭──────────────────────────────────╮
│           Tic-Tac-Toe            │
├──────────────────────────────────┤
│                                  │
│            1 | 2 | 3             │
│           ---+---+---            │
│            4 | 5 | 6             │
│           ---+---+---            │
│            7 | 8 | 9             │
│                                  │
├──────────────────────────────────┤
│  X's turn.                       │
│  1-9: Choose a square   Q: Quit  │
╰──────────────────────────────────╯</pre>

The title and the board are centered. Footer rows start at the left edge, so
messages and controls are easy to read.

## Options

| Option | What it does |
| --- | --- |
| `title` | Text in the top section. |
| `footer` | A list of rows below the board, for messages and controls. |
| `min_width` | The smallest width of the content. The panel can still grow. |
| `border` | The frame shape: `"rounded"` (default), `"square"`, or `"double"`. |
| `border_color` | A [color name](colors.md#color-names) for the frame only. |

=== "rounded"

    ```text
    ╭───────────╮
    │           │
    │  Rounded  │
    │           │
    ╰───────────╯
    ```

=== "square"

    ```text
    ┌──────────┐
    │          │
    │  Square  │
    │          │
    └──────────┘
    ```

=== "double"

    ```text
    ╔══════════╗
    ║          ║
    ║  Double  ║
    ║          ║
    ╚══════════╝
    ```

## Keep the panel steady

A panel is as wide as its widest row. When a message gets longer, the frame
grows, and the board jumps sideways. Set `min_width` to keep the frame the same
size during normal play:

```python
screen = termcanvas.panel(board, footer=[message], min_width=40)
```

## Combine panels with other rows

A panel is a normal list of rows. You can add rows before or after it, like
with any other list:

```python
screen = [f"Score: {score}", ""] + termcanvas.panel(
    [make_row(position, goal)],
    title="My game",
    footer=["A/D: Move   Q: Quit"],
    border_color="cyan",
)
termcanvas.draw(screen)
```

<pre class="tc-screen" role="img" aria-label="A score above a cyan panel with the row of cells and the controls">Score: 3

<span style="color:#56c2c9">╭───────────────────────╮</span>
<span style="color:#56c2c9">│</span>        My game        <span style="color:#56c2c9">│</span>
<span style="color:#56c2c9">├───────────────────────┤</span>
<span style="color:#56c2c9">│</span>                       <span style="color:#56c2c9">│</span>
<span style="color:#56c2c9">│</span>         ..@.X         <span style="color:#56c2c9">│</span>
<span style="color:#56c2c9">│</span>                       <span style="color:#56c2c9">│</span>
<span style="color:#56c2c9">├───────────────────────┤</span>
<span style="color:#56c2c9">│</span>  A/D: Move   Q: Quit  <span style="color:#56c2c9">│</span>
<span style="color:#56c2c9">╰───────────────────────╯</span></pre>

Body and footer rows can also contain [painted pieces](colors.md), for
example a colored legend.

## Try it

- Draw the Tic-Tac-Toe panel with `border="double"`.
- Put the current player's name in the title, for example `title="X's turn"`.
