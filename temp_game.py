
ROWS = 6
COLS = 7

EMPTY = 0
YELLOW = 1
RED = 2


def create_board():
    return [[EMPTY for _ in range(COLS)] for _ in range(ROWS)]


def get_valid_moves(board):
    return [col for col in range(COLS) if board[0][col] == EMPTY]


def drop_piece(board, col, player):
    if col not in get_valid_moves(board):
        raise ValueError("Invalid column")

    new_board = [row[:] for row in board]

    for row in range(ROWS - 1, -1, -1):
        if new_board[row][col] == EMPTY:
            new_board[row][col] = player
            break

    return new_board


def check_win(board, player):
    directions = [(0, 1), (1, 0), (1, 1), (1, -1)]

    for row in range(ROWS):
        for col in range(COLS):
            for dr, dc in directions:
                if all(
                    0 <= row + i * dr < ROWS
                    and 0 <= col + i * dc < COLS
                    and board[row + i * dr][col + i * dc] == player
                    for i in range(4)
                ):
                    return True

    return False


def is_terminal(board):
    return (
        check_win(board, YELLOW)
        or check_win(board, RED)
        or not get_valid_moves(board)
    )



def print_board(board):
    colors = {
        0: "\033[90m●\033[0m",
        1: "\033[93m●\033[0m",
        2: "\033[91m●\033[0m"
    }

    print("  1  2  3  4  5  6  7")
    print("+" + "---" * COLS + "+")

    for row in board:
        print("|" + "".join(f" {colors[cell]} " for cell in row) + "|")

    print("+" + "---" * COLS + "+")

