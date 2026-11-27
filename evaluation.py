
ROWS = 6
COLS = 7

EMPTY = 0
YELLOW = 1
RED = 2


def evaluate_window(window):
    yellow = window.count(YELLOW)
    red = window.count(RED)
    empty = window.count(EMPTY)

    score = 0

    if yellow == 4:
        score += 1000000
    elif yellow == 3 and empty == 1:
        score += 100
    elif yellow == 2 and empty == 2:
        score += 10

    if red == 4:
        score -= 1000000
    elif red == 3 and empty == 1:
        score -= 100
    elif red == 2 and empty == 2:
        score -= 10

    return score


def evaluate_board(board):
    score = 0

    # Center column
    center = [board[row][COLS // 2] for row in range(ROWS)]

    score += center.count(YELLOW) * 3
    score -= center.count(RED) * 3

    # Horizontal windows
    for row in range(ROWS):
        for col in range(COLS - 3):
            window = [board[row][col + i] for i in range(4)]
            score += evaluate_window(window)

    # Vertical windows
    for col in range(COLS):
        for row in range(ROWS - 3):
            window = [board[row + i][col] for i in range(4)]
            score += evaluate_window(window)

    # Down-right diagonal windows
    for row in range(ROWS - 3):
        for col in range(COLS - 3):
            window = [board[row + i][col + i] for i in range(4)]
            score += evaluate_window(window)

    # Up-right diagonal windows
    for row in range(3, ROWS):
        for col in range(COLS - 3):
            window = [board[row - i][col + i] for i in range(4)]
            score += evaluate_window(window)

    return score
