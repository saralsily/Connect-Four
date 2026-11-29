
import math
import random

from board import (
    YELLOW,
    RED,
    legal_moves,
    apply_move,
    game_result
)


def other_player(player):
    return RED if player == YELLOW else YELLOW


class Node:
    def __init__(self, board, player, parent=None, move=None):
        self.board = board
        self.player = player
        self.parent = parent
        self.move = move

        self.children = []
        self.visits = 0
        self.wins = 0

        self.result = game_result(board)

        self.untried_moves = (
            legal_moves(board)
            if self.result == "ongoing"
            else []
        )

    # Phase 1: Selection
    def select_child(self):
        def ucb(child):
            if child.visits == 0:
                return float("inf")

            exploitation = child.wins / child.visits

            exploration = math.sqrt(
                2 * math.log(self.visits) / child.visits
            )

            return exploitation + exploration

        return max(self.children, key=ucb)

    # Phase 2: Expansion
    def expand(self):
        move = random.choice(self.untried_moves)
        self.untried_moves.remove(move)

        next_board = apply_move(
            self.board, move, self.player
        )

        child = Node(
            next_board,
            other_player(self.player),
            parent=self,
            move=move
        )

        self.children.append(child)
        return child


# Phase 3: Simulation
def simulate(board, player):
    result = game_result(board)

    while result == "ongoing":
        move = random.choice(legal_moves(board))

        board = apply_move(board, move, player)
        player = other_player(player)

        result = game_result(board)

    return result


# Phase 4: Backpropagation
def backpropagate(node, result):
    while node is not None:
        node.visits += 1

        previous_player = other_player(node.player)

        if result == "draw":
            node.wins += 0.5

        elif (
            result == "yellow_win"
            and previous_player == YELLOW
        ):
            node.wins += 1

        elif (
            result == "red_win"
            and previous_player == RED
        ):
            node.wins += 1

        node = node.parent


# Main MCTS algorithm
def mcts_move(board, player, simulations=1000):

    if game_result(board) != "ongoing":
        raise ValueError("The game has already ended.")

    if simulations <= 0:
        raise ValueError("Simulations must be positive.")

    root = Node(board, player)

    for _ in range(simulations):
        node = root

        # 1. Selection
        while (
            node.result == "ongoing"
            and not node.untried_moves
            and node.children
        ):
            node = node.select_child()

        # 2. Expansion
        if node.untried_moves:
            node = node.expand()

        # 3. Simulation
        result = simulate(node.board, node.player)

        # 4. Backpropagation
        backpropagate(node, result)

    # Choose the move with the highest average reward
    best_child = max(
        root.children,
        key=lambda child: (
            child.wins / child.visits,
            child.visits
        )
    )

    return best_child.move
