---
title: termcanvas
hide:
  - toc
---

<div class="tc-hero" markdown>
<div markdown>

<h1 class="tc-title">termcanvas<span class="tc-cursor" aria-hidden="true"></span></h1>

<p class="tc-lead"><strong>Build terminal games with beginner Python.</strong>
termcanvas draws the screen and reads key presses. You write the rules with
strings, lists, loops, and functions.</p>

```sh
uv add termcanvas
```

</div>
<figure>
<pre class="tc-screen" role="img" aria-label="A Tic-Tac-Toe game drawn with termcanvas"><span style="color:#56c2c9">╭────────────────────────────────────╮</span>
<span style="color:#56c2c9">│</span>            Tic-Tac-Toe             <span style="color:#56c2c9">│</span>
<span style="color:#56c2c9">├────────────────────────────────────┤</span>
<span style="color:#56c2c9">│</span>                                    <span style="color:#56c2c9">│</span>
<span style="color:#56c2c9">│</span>           <span style="color:#9cf5f5;background:#125c63">X</span>  |  <span style="color:#ffdf88;background:#5b3f19">O</span>  |  3            <span style="color:#56c2c9">│</span>
<span style="color:#56c2c9">│</span>         -----+-----+-----          <span style="color:#56c2c9">│</span>
<span style="color:#56c2c9">│</span>           4  |  <span style="color:#9cf5f5;background:#125c63">X</span>  |  6            <span style="color:#56c2c9">│</span>
<span style="color:#56c2c9">│</span>         -----+-----+-----          <span style="color:#56c2c9">│</span>
<span style="color:#56c2c9">│</span>           <span style="color:#ffdf88;background:#5b3f19">O</span>  |  8  |  9            <span style="color:#56c2c9">│</span>
<span style="color:#56c2c9">│</span>                                    <span style="color:#56c2c9">│</span>
<span style="color:#56c2c9">├────────────────────────────────────┤</span>
<span style="color:#56c2c9">│</span>  X's turn.                         <span style="color:#56c2c9">│</span>
<span style="color:#56c2c9">│</span>  1-9: Choose a square   Q: Quit    <span style="color:#56c2c9">│</span>
<span style="color:#56c2c9">╰────────────────────────────────────╯</span></pre>
<figcaption>examples/tic_tac_toe.py</figcaption>
</figure>
</div>

## A complete game

Each turn follows the same pattern: draw the screen, read a key, and update the
game state.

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

## Where to go next

<div class="tc-menu" markdown>

- [Get started](getting-started.md) Install termcanvas, run a first game, and learn the game loop.
- [Guide](guide/drawing.md) Draw screens, frame them in panels, add color, read keys, and build real-time games.
- [Examples](examples.md) Complete games to read, run, and change.
- [API reference](reference.md) Every function and option, with examples.

</div>

termcanvas needs Python 3.12 or newer and has no dependencies.
