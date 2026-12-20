# Colors

Use `paint()` to color a piece of text. You choose exactly which text gets a
color, so instructions and messages stay plain.

## Paint a piece of text

Give `paint()` the text and a color name. Use the result as a row:

```python
termcanvas.draw([
    termcanvas.paint("You win!", "gold"),
    "Press any key to exit.",
])
```

Only the first row is gold.

## Mix colors in one row

A row can be a string, or a **list of pieces**. Each piece is a plain string
or a painted piece. `termcanvas` puts the pieces together from left to right:

```python
legend = [
    termcanvas.paint("k", "gold"), " Key   ",
    termcanvas.paint("!", "coral"), " Trap",
]
termcanvas.draw([legend, "Press any key to exit."])
```

The `k` in the legend is gold. The `k` in "key" stays plain.

## Paint a map with a palette

A palette is a dictionary from characters to colors. Pass it to `paint()` to
color every matching character **in that piece only**. This is the
[Painting the canvas](../examples.md#painting-the-canvas) example:

```python
palette = {"#": "slate on navy", "k": "gold", "!": "coral"}
map_rows = ["###########", "# @  k  ! #", "###########"]

# Apply the palette to every symbol in the map.
board = []
for row in map_rows:
    board.append(termcanvas.paint(row, palette))

# This row mixes painted symbols and plain labels.
legend = [
    termcanvas.paint("k", palette), " Key   ",
    termcanvas.paint("!", palette), " Trap",
]
screen = termcanvas.panel(
    board,
    title="Map legend",
    footer=[legend, "Press any key to exit."],
)
termcanvas.draw(screen)
```

<pre class="tc-screen" role="img" aria-label="The map drawn by the code above">╭──────────────────────────╮
│        Map legend        │
├──────────────────────────┤
│                          │
│       <span style="color:#6f86a2;background:#263449">###########</span>        │
│       <span style="color:#6f86a2;background:#263449">#</span> @  <span style="color:#ffdf88">k</span>  <span style="color:#ffafa3">!</span> <span style="color:#6f86a2;background:#263449">#</span>        │
│       <span style="color:#6f86a2;background:#263449">###########</span>        │
│                          │
├──────────────────────────┤
│  <span style="color:#ffdf88">k</span> Key   <span style="color:#ffafa3">!</span> Trap          │
│  Press any key to exit.  │
╰──────────────────────────╯</pre>

The walls, the key, and the trap are colored. The letters in "Key" and "key"
stay plain, because they are not in a painted piece.

## Color symbols on the whole screen

When a symbol should have the same color everywhere, pass the palette to
`draw()` instead. It colors every matching character on the screen, also in
messages:

```python
termcanvas.draw(["--@--|--", "", "Press Space when @ is on |."], palette={"|": "mint", "@": "gold"})
```

Use this for symbols that only appear in your game. A letter such as `k` would
also change color in every word that contains it. The
[Stop the bar](../examples.md#stop-the-bar) example uses a palette this way.

## Color names

A color is a name, or a pair of names in the form `"text on background"`, for
example `"gold on brown"`.

| Basic colors | Extra colors |
| --- | --- |
| `gray`, `red`, `green`, `yellow`, `blue`, `magenta`, `cyan`, `white` | `slate`, `navy`, `charcoal`, `aqua`, `teal`, `gold`, `brown`, `lilac`, `plum`, `mint`, `forest`, `coral`, `burgundy` |

The basic colors work in every terminal, but each terminal theme shows them a
little differently. The extra colors look the same everywhere. They need a
terminal with full (24-bit) color support, such as Windows Terminal or the
VS Code terminal.

An unknown color name raises a `ValueError`.

## When colors do not show

`termcanvas` shows text without color when:

- it runs in [plain-text mode](../getting-started.md#plain-text-mode), or
- the `NO_COLOR` environment variable is set.

Your game works the same way in both cases.
