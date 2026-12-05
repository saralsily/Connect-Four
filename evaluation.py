



from board import ROWS, COLUMNS, EMPTY, YELLOW, RED


# Additional weight for immediately playable winning threats
PLAYABLE_THREAT_WEIGHT = 500


# Check whether an empty cell is playable according to gravity
def is_playable(board, row, col):
    return (
        board[row][col] == EMPTY
        and (
            row == ROWS - 1
            or board[row + 1][col] != EMPTY
        )
    )


# Evaluate a window of four cells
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


# Evaluate the board using pattern evaluation,
# center control, and gravity awareness
def evaluate_board(board):

    score = 0

    # Store distinct playable winning threats
    # Sets prevent counting the same winning cell twice
    yellow_threats = set()
    red_threats = set()

    # Center column evaluation
    center_column = [
        board[row][COLUMNS // 2]
        for row in range(ROWS)
    ]

    # Reward center control
    score += center_column.count(YELLOW) * 3
    score -= center_column.count(RED) * 3

    # Evaluate a pattern and detect playable threats
    # dr and dc represent the row and column directions
    def evaluate_pattern(row, col, dr, dc):

        # Extract four consecutive cells
        window = [
            board[row + i * dr][col + i * dc]
            for i in range(4)
        ]

        # Calculate the original pattern score
        window_score = evaluate_window(window)

        # Gravity Awareness:
        # Check patterns containing three pieces and one empty cell
        if window_score == 100 or window_score == -100:

            # Find the empty cell within the window
            empty_index = window.index(EMPTY)

            # Convert the window index to board coordinates
            empty_row = row + empty_index * dr
            empty_col = col + empty_index * dc

            # Check if the winning cell is immediately playable
            if is_playable(board, empty_row, empty_col):

                # Store Yellow's playable winning threat
                if window_score == 100:
                    yellow_threats.add((empty_row, empty_col))

                # Store Red's playable winning threat
                else:
                    red_threats.add((empty_row, empty_col))

        return window_score

    # Horizontal windows
    for row in range(ROWS):
        for col in range(COLUMNS - 3):
            score += evaluate_pattern(row, col, 0, 1)

    # Vertical windows
    for row in range(ROWS - 3):
        for col in range(COLUMNS):
            score += evaluate_pattern(row, col, 1, 0)

    # Down-right diagonal windows
    for row in range(ROWS - 3):
        for col in range(COLUMNS - 3):
            score += evaluate_pattern(row, col, 1, 1)

    # Down-left diagonal windows
    for row in range(ROWS - 3):
        for col in range(3, COLUMNS):
            score += evaluate_pattern(row, col, 1, -1)

    # Gravity Awareness bonus:
    # Reward Yellow's playable threats
    # Penalize Red's playable threats
    score += PLAYABLE_THREAT_WEIGHT * (
        len(yellow_threats) - len(red_threats)
    )

    # Return the final heuristic evaluation
    return score
