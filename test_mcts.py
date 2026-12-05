
import random

from board import (
    create_board,
    apply_move,
    legal_moves,
    YELLOW,
    RED
)

from mcts import mcts_move

random.seed(42)

# Test 1: Legal move
board = create_board()
move = mcts_move(board, YELLOW, 100)
assert move in legal_moves(board)
print("Test 1 - Legal move: PASS")

# Test 2: Full column
board = create_board()

for i in range(6):
    player = YELLOW if i % 2 == 0 else RED
    board = apply_move(board, 0, player)

move = mcts_move(board, YELLOW, 100)
assert move in legal_moves(board)
assert move != 0
print("Test 2 - Full column: PASS")

# Test 3: Red player
board = apply_move(create_board(), 3, YELLOW)
move = mcts_move(board, RED, 100)
assert move in legal_moves(board)
print("Test 3 - Red player: PASS")

# Test 4: Original board
board = create_board()
original = [row.copy() for row in board]

mcts_move(board, YELLOW, 100)

assert board == original
print("Test 4 - Board unchanged: PASS")

# Test 5: Terminal state
board = create_board()

for column in range(3):
    board = apply_move(board, column, YELLOW)
    board = apply_move(board, 6, RED)

# Test 6: Immediate winning move
move = mcts_move(board, YELLOW, 1000)

if move == 3:
    print("Test 6 - Winning move: PASS")
else:
    print("Test 6 - Winning move: FAIL")

board = apply_move(board, 3, YELLOW)

try:
    mcts_move(board, RED, 100)
except ValueError:
    print("Test 5 - Terminal state: PASS")
else:
    raise AssertionError("Terminal state test failed")
