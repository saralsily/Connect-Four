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


## How to Run the Game

The project is implemented in Python 3.

To start the game, run:

    python main.py

The available game modes are:

- Human vs Alpha-Beta
- Human vs MCTS
- Alpha-Beta vs Alpha-Beta
- MCTS vs MCTS
- Alpha-Beta vs MCTS
- MCTS vs Alpha-Beta

## AI Configurations

- Alpha-Beta depths: 2, 6, and 10.
- MCTS simulations: 100, 1000, and 2000.

## Final Experiment

To run the final experiment:

    python experiment_final.py

The experiment compares Alpha-Beta at depth 10
against MCTS with 2000 simulations.

Two matches are played with swapped colors.
Each match has a time limit of 30 minutes.

The results are saved in:

    results/final_results.csv

## Project Files

- board.py: Game engine.
- evaluation.py: Heuristic evaluation function.
- alpha_beta.py: Alpha-Beta algorithm.
- mcts.py: Monte Carlo Tree Search algorithm.
- game_runner.py: Game and match management.
- main.py: Main menu.
- experiment_final.py: Final experiment.
- results/: Experimental results.
## Heuristic Evaluation

Our Alpha-Beta agent uses a **Gravity-Aware Pattern-Based Heuristic with Center Control**.

The evaluation function combines three strategies:

- **Pattern-Based Evaluation:** Evaluates horizontal, vertical, and diagonal windows of four cells.
- **Center Control:** Encourages control of the center column to increase potential winning combinations.
- **Gravity Awareness:** Distinguishes immediately playable winning positions from unsupported positions.

### Evaluation Weights

| Feature | Yellow | Red |
|---|---:|---:|
| Four pieces in a window | +1000000 | -1000000 |
| Three pieces and one empty cell | +100 | -100 |
| Two pieces and two empty cells | +10 | -10 |
| Center column piece | +3 | -3 |
| Immediately playable winning position | +500 | -500 |

### Gravity Awareness Enhancement

Unlike basic pattern-based evaluation, our heuristic considers the gravity constraint of Connect Four. An empty cell is playable if it is located in the bottom row or has an occupied cell directly beneath it.

Each distinct playable winning position receives an additional weight of 500. This helps the agent prioritize immediate threats over unsupported potential threats. The weight was selected manually as a design parameter.

### Testing

The implementation passed all 21 functional tests:

- 14 original Alpha-Beta and game engine tests.
- 7 additional gravity-awareness tests.

To run the tests:

    python test_alpha_beta.py
    python test_gravity.py

### Experimental Findings

Alpha-Beta at depth 10 won all four matches against the lower search depths. It also won both final matches against MCTS with 2000 simulations.

All final matches were completed within the 30-minute time limit.