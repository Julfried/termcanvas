# Colors

There are two ways to add color. `paint()` colors one piece of text that you
choose. A palette colors a symbol wherever it appears.
{ .tc-lead }

## Paint a piece of text

Give `paint()` the text and a color name. Use the result as a row, like a
normal string:

```python
termcanvas.draw([
    termcanvas.paint("You win!", "gold"),
    "Press any key to exit.",
])
```

<pre class="tc-screen" role="img" aria-label="&quot;You win!&quot; in gold above a plain line"><span style="color:#ffdf88">You win!</span>
Press any key to exit.</pre>

Only the first row is gold. Everything you do not paint stays plain.

## Mix colors in one row

A row can also be a **list of pieces**. Each piece is a plain string or a
painted piece. `termcanvas` joins them from left to right:

```python
legend = [
    termcanvas.paint("k", "gold"), " Key   ",
    termcanvas.paint("!", "coral"), " Trap",
]
termcanvas.draw([legend, "Press any key to exit."])
```

<pre class="tc-screen" role="img" aria-label="A legend with a gold k and a coral exclamation mark, then a plain line"><span style="color:#ffdf88">k</span> Key   <span style="color:#ffafa3">!</span> Trap
Press any key to exit.</pre>

The `k` in the legend is gold. The `k` in "key" stays plain, because it is
not in a painted piece.

## Paint a map with a palette

A palette is a dictionary from characters to colors. Give it to `paint()`
instead of a color name, and every matching character **in that piece** gets
its color. This is the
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

When a symbol should have the same color everywhere, give the palette to
`draw()` instead. It colors every matching character on the screen, also in
messages:

```python
termcanvas.draw(
    ["--@--|--", "", "Press Space when @ is on |."],
    palette={"|": "mint", "@": "gold"},
)
```

<pre class="tc-screen" role="img" aria-label="A bar with a gold marker and a mint target; the same symbols in the message are colored too">--<span style="color:#ffdf88">@</span>--<span style="color:#aaf8bd">|</span>--

Press Space when <span style="color:#ffdf88">@</span> is on <span style="color:#aaf8bd">|</span>.</pre>

Use this for symbols that only appear in your game. A letter such as `k`
would also change color in every word that contains it. The
[Stop the bar](../examples.md#stop-the-bar) example uses a palette this way.

| Use | When |
| --- | --- |
| `paint()` | Only some text gets a color, for example a map but not the messages. |
| `draw(..., palette=...)` | A symbol has the same color everywhere on the screen. |

## Color names

A color is a name, or two names in the form `"text on background"`, for
example `"gold on brown"`.

**Basic colors:** `gray`, `red`, `green`, `yellow`, `blue`, `magenta`, `cyan`,
`white`. They work in every terminal, but each terminal theme shows them a
little differently.

**Extra colors** look the same everywhere. They need a terminal with full
(24-bit) color, such as Windows Terminal or the VS Code terminal:

<pre class="tc-screen" role="img" aria-label="The 13 extra colors, each shown as a colored block next to its name"><span style="color:#6f86a2">██</span> slate     <span style="color:#263449">██</span> navy      <span style="color:#141b26">██</span> charcoal  <span style="color:#9cf5f5">██</span> aqua      <span style="color:#125c63">██</span> teal
<span style="color:#ffdf88">██</span> gold      <span style="color:#5b3f19">██</span> brown     <span style="color:#e2bffd">██</span> lilac     <span style="color:#523062">██</span> plum      <span style="color:#aaf8bd">██</span> mint
<span style="color:#1c5234">██</span> forest    <span style="color:#ffafa3">██</span> coral     <span style="color:#672933">██</span> burgundy</pre>

An unknown color name raises a `ValueError`.

## When colors do not show

`termcanvas` shows text without color when:

- it runs in [plain-text mode](../getting-started.md#plain-text-mode), or
- the `NO_COLOR` environment variable is set.

Your game works the same way in both cases.

## Try it

- Add a treasure `$` to the map and the legend, and give it a color in the
  palette.
- Give the walls in the map example a different background, for example
  `"slate on charcoal"`.
