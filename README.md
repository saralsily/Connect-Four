# Connect Four

This is our CS1360 AI project. We're building Connect Four in Python and comparing how Alpha–Beta search and Monte Carlo Tree Search play the game.

## How the board works

The board has 6 rows and 7 columns. Row `0` is at the top. Each cell contains `0` for empty, `1` for Yellow, or `2` for Red. Yellow plays first.

The terminal shows columns `1` to `7`, but Python uses indices `0` to `6`. If the player picks column `4`, pass `3` to `apply_move()`.

## Using `board.py`

| Function | When to use it |
|---|---|
| `create_board()` | Start a game with an empty board. |
| `legal_moves(board)` | Find which columns still have room. |
| `apply_move(board, column, player)` | Drop a piece into the chosen column. It returns a new board and raises `ValueError` if the column is full or out of range. |
| `game_result(board)` | Check whether the game ended. It returns `yellow_win`, `red_win`, `draw`, or `ongoing`. |
| `display_board(board)` | Print the board in the terminal. `Y` is Yellow, `R` is Red, and `.` is an empty cell. |

## Try one move

```python
from board import YELLOW, apply_move, create_board, display_board, game_result

board = create_board()
board = apply_move(board, 3, YELLOW)  # Drop a piece into column 4.

display_board(board)
print(game_result(board))  # ongoing
```

During a game, use `board = apply_move(...)` to continue from the updated board. When the AI is trying a possible move, save the result in a separate variable such as `next_board`. That way it can try another move from the same starting position.