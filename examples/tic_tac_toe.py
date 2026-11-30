"""Place three marks in a row in this two-player game."""

import termcanvas

WINNING_LINES = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6),
]
PALETTE = {"X": "aqua on teal", "O": "gold on brown"}
for character in "╭╮╰╯─│|-+":
    PALETTE[character] = "slate"


def has_won(board: list[str], player: str) -> bool:
    for first, second, third in WINNING_LINES:
        if board[first] == board[second] == board[third] == player:
            return True
    return False


def format_board(board: list[str]) -> list[str]:
    """Turn the nine squares into a simple grid."""
    divider = "---+---+---"
    return [
        " " + " | ".join(board[0:3]) + " ",
        divider,
        " " + " | ".join(board[3:6]) + " ",
        divider,
        " " + " | ".join(board[6:9]) + " ",
    ]


def draw_board(board: list[str], message: str) -> None:
    width = 44
    edge = "─" * (width + 2)
    content = ["Tic-Tac-Toe".center(width), ""]
    for row in format_board(board):
        content.append(row.center(width))
    content += [""] + message.splitlines()

    rows = [f"╭{edge}╮"]
    for row in content:
        rows.append(f"│ {row.ljust(width)} │")
    rows.append(f"╰{edge}╯")
    termcanvas.draw(rows, palette=PALETTE)


def main() -> None:
    board = list("123456789")
    player = "X"
    moves = 0
    message = "X's turn."

    while True:
        draw_board(board, f"{message}\n1-9: Choose a square   Q: Quit")
        key = termcanvas.read_key()
        if key is None or key == "q":
            return
        if key not in "123456789":
            continue

        square = int(key) - 1
        if board[square] in ("X", "O"):
            message = f"That square is taken. {player}, choose another."
            continue

        board[square] = player
        moves += 1
        if has_won(board, player):
            message = f"{player} wins!"
            break
        if moves == 9:
            message = "It's a draw!"
            break

        if player == "X":
            player = "O"
        else:
            player = "X"
        message = f"{player}'s turn."

    draw_board(board, f"{message}\nPress any key to exit.")
    termcanvas.read_key()


if __name__ == "__main__":
    termcanvas.run(main)
