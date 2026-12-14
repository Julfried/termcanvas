# Panels

`panel()` puts your rows inside a frame with an optional title and footer.
It returns a new list of rows. Pass that list to `draw()`.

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

The result looks like this:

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

The title and the board are centered. Footer rows start at the left edge.

## Options

| Option | What it does |
| --- | --- |
| `title` | Text in the top section. |
| `footer` | A list of rows below the board, for messages and controls. |
| `min_width` | The minimum width of the content. The panel can still grow. |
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

A panel is as wide as its widest row. When a message gets longer, the panel
grows. Set `min_width` to stop the frame from changing size during normal
play:

```python
screen = termcanvas.panel(board, footer=[message], min_width=40)
```

## Combine panels with other rows

A panel is a normal list of rows, so you can add rows before or after it:

```python
screen = [f"Score: {score}", ""] + termcanvas.panel(board, title="My game")
termcanvas.draw(screen)
```

Body and footer rows can contain [painted pieces](colors.md), for example a
colored legend.
