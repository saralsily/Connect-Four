

from board import ROWS, COLUMNS, EMPTY, YELLOW, RED


def evaluate_window(window):

    score = 0

    yellow_count = window.count(YELLOW)
    red_count = window.count(RED)
    empty_count = window.count(EMPTY)

    # Yellow player (MAX)
    if yellow_count == 4:
        score += 1000000

    elif yellow_count == 3 and empty_count == 1:
        score += 100

    elif yellow_count == 2 and empty_count == 2:
        score += 10

    # Red player (MIN)
    if red_count == 4:
        score -= 1000000

    elif red_count == 3 and empty_count == 1:
        score -= 100

    elif red_count == 2 and empty_count == 2:
        score -= 10

    return score


def evaluate_board(board):

    score = 0

    # Center column evaluation
    center_column = [
        board[row][COLUMNS // 2]
        for row in range(ROWS)
    ]

    score += center_column.count(YELLOW) * 3
    score -= center_column.count(RED) * 3

    # Horizontal windows
    for row in range(ROWS):
        for col in range(COLUMNS - 3):

            window = [
                board[row][col + i]
                for i in range(4)
            ]

            score += evaluate_window(window)

    # Vertical windows
    for row in range(ROWS - 3):
        for col in range(COLUMNS):

            window = [
                board[row + i][col]
                for i in range(4)
            ]

            score += evaluate_window(window)

    # Down-right diagonal windows
    for row in range(ROWS - 3):
        for col in range(COLUMNS - 3):

            window = [
                board[row + i][col + i]
                for i in range(4)
            ]

            score += evaluate_window(window)

    # Down-left diagonal windows
    for row in range(ROWS - 3):
        for col in range(3, COLUMNS):

            window = [
                board[row + i][col - i]
                for i in range(4)
            ]

            score += evaluate_window(window)

    return score
