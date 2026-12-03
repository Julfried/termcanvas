"""Paint selected parts of the canvas, such as a map and its legend."""

import termcanvas


def main() -> None:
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
    termcanvas.read_key()


if __name__ == "__main__":
    termcanvas.run(main)
