


from board import (
    YELLOW,
    RED,
    legal_moves,
    apply_move,
    game_result
)

from evaluation import evaluate_board

import math
import time


WIN_SCORE = 10000000


def alpha_beta(board, depth, alpha, beta,
               maximizing_player, stats=None):

    # Check the game time limit
    if stats is not None and stats.get("deadline") is not None:
        if time.perf_counter() >= stats["deadline"]:
            raise TimeoutError("Game time limit reached")

    # Count visited nodes
    if stats is not None:
        stats["nodes_visited"] += 1

    # Check the game result
    result = game_result(board)

    if result == "yellow_win":
        return None, WIN_SCORE + depth

    if result == "red_win":
        return None, -WIN_SCORE - depth

    if result == "draw":
        return None, 0

    # Depth-limited search
    if depth == 0:
        return None, evaluate_board(board)

    # Get legal moves
    valid_moves = legal_moves(board)

    # Search center columns first
    valid_moves.sort(key=lambda col: abs(col - 3))

    # MAX player (Yellow)
    if maximizing_player:

        best_score = -math.inf
        best_col = valid_moves[0]

        for index, col in enumerate(valid_moves):

            new_board = apply_move(board, col, YELLOW)

            _, score = alpha_beta(
                new_board,
                depth - 1,
                alpha,
                beta,
                False,
                stats
            )

            if score > best_score:
                best_score = score
                best_col = col

            alpha = max(alpha, best_score)

            # Alpha-Beta pruning
            if alpha >= beta:

                if stats is not None:

                    remaining = len(valid_moves) - index - 1

                    if remaining > 0:
                        stats["pruning_events"] += 1
                        stats["skipped_moves"] += remaining

                break

        return best_col, best_score

    # MIN player (Red)
    else:

        best_score = math.inf
        best_col = valid_moves[0]

        for index, col in enumerate(valid_moves):

            new_board = apply_move(board, col, RED)

            _, score = alpha_beta(
                new_board,
                depth - 1,
                alpha,
                beta,
                True,
                stats
            )

            if score < best_score:
                best_score = score
                best_col = col

            beta = min(beta, best_score)

            # Alpha-Beta pruning
            if alpha >= beta:

                if stats is not None:

                    remaining = len(valid_moves) - index - 1

                    if remaining > 0:
                        stats["pruning_events"] += 1
                        stats["skipped_moves"] += remaining

                break

        return best_col, best_score


def get_best_move(board, depth, player,
                  return_stats=False, deadline=None):

    # Validate inputs
    if depth < 1:
        raise ValueError("Depth must be at least 1")

    if player not in (YELLOW, RED):
        raise ValueError("Invalid player")

    # Initialize performance statistics
    stats = {
        "nodes_visited": 0,
        "pruning_events": 0,
        "skipped_moves": 0,
        "deadline": deadline
    }

    # Start measuring execution time
    start = time.perf_counter()

    column, score = alpha_beta(
        board,
        depth,
        -math.inf,
        math.inf,
        player == YELLOW,
        stats
    )

    # Calculate execution time
    stats["execution_time"] = time.perf_counter() - start

    # Remove internal deadline
    stats.pop("deadline", None)

    # Return results with statistics if requested
    if return_stats:
        return column, score, stats

    return column, score
