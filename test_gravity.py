
from board import create_board, YELLOW, RED
from evaluation import is_playable, evaluate_board


# Display the test result
def check_test(name, actual, expected):
    print(f"\n=== {name} ===")
    print("Expected:", expected)
    print("Actual:", actual)

    if actual == expected:
        print("PASS")
    else:
        print("FAIL")


# Test 1: An empty bottom-row cell is playable
board = create_board()

check_test(
    "Bottom Row Cell",
    is_playable(board, 5, 3),
    True
)


# Test 2: An unsupported empty cell is not playable
check_test(
    "Unsupported Cell",
    is_playable(board, 4, 3),
    False
)


# Test 3: A supported empty cell is playable
board[5][3] = YELLOW

check_test(
    "Supported Cell",
    is_playable(board, 4, 3),
    True
)


# Test 4: An occupied cell is not playable
check_test(
    "Occupied Cell",
    is_playable(board, 5, 3),
    False
)


# Test 5: Yellow has one playable winning threat
board = create_board()
board[5][0:3] = [YELLOW] * 3

check_test(
    "Yellow Playable Threat",
    evaluate_board(board),
    610
)


# Test 6: Red has one playable winning threat
board = create_board()
board[5][0:3] = [RED] * 3

check_test(
    "Red Playable Threat",
    evaluate_board(board),
    -610
)


# Test 7: Yellow has an unsupported winning threat
board = create_board()
board[5][0:3] = [RED, YELLOW, RED]
board[4][0:3] = [YELLOW] * 3

check_test(
    "Non-Playable Winning Threat",
    evaluate_board(board),
    130
)


print("\n=== Gravity Testing Completed ===")
