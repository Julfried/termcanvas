"""Place three marks in a row in this two-player game."""

import termcanvas as game_engine


WINNING_LINES = [
    (0, 1, 2), (3, 4, 5), (6, 7, 8),
    (0, 3, 6), (1, 4, 7), (2, 5, 8),
    (0, 4, 8), (2, 4, 6),
]
COMMANDS = {
    "1": "1", "2": "2", "3": "3",
    "4": "4", "5": "5", "6": "6",
    "7": "7", "8": "8", "9": "9",
    "q": "quit",
}
PALETTE = {"X": "aqua on teal", "O": "gold on brown", "|": "slate", "-": "slate"}


def has_won(board: list[str], player: str) -> bool:
    for first, second, third in WINNING_LINES:
        if board[first] == board[second] == board[third] == player:
            return True
    return False


def draw_board(board: list[str], message: str) -> None:
    rows = [
        " " + " | ".join(board[0:3]) + " ",
        "---+---+---",
        " " + " | ".join(board[3:6]) + " ",
        "---+---+---",
        " " + " | ".join(board[6:9]) + " ",
    ]
    game_engine.draw(rows, message, palette=PALETTE, title="Tic-Tac-Toe")


def main() -> None:
    board = list("123456789")
    player = "X"
    moves = 0
    message = "X's turn. Choose a square."

    while True:
        draw_board(board, message)
        command = game_engine.read_command(COMMANDS)
        if command == "quit":
            return

        square = int(command) - 1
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
        message = f"{player}'s turn. Choose a square."

    draw_board(board, message)
    game_engine.read_command({"q": "quit"})


if __name__ == "__main__":
    game_engine.run(main)
