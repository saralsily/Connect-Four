ROWS = 6
COLUMNS = 7

EMPTY = 0
YELLOW = 1
RED = 2 

def create_board():
    
    return [[EMPTY for _ in range(COLUMNS)] for _ in range(ROWS)]


def legal_moves(board): 
   #will return a list of available columns for a legal move    
    available_columns = [] 
   #star with an empty list to store the available columns 

    for column in range(COLUMNS):
       #the loop will go through each column in the board 0-6
        if board[0][column] == EMPTY: 
            #if the top row of the column is empty, it means that the column is available for a legal move   

            available_columns.append(column)
            #remove the column number from the list of available columns  
    return available_columns
# after checking all the columns, the function will return the list of available columns for a legal move  
            


def apply_move(board, column, player): # current baard 
    if column not in legal_moves(board): # to check if the column has room 
        raise ValueError("This column is full or does not exist.")

    new_board = [] # start a list for the copid rows

    for board_row in board: # we will go through each row of the original board
        new_board.append(board_row.copy())
        # each row of the board is copied to a new list called new_board. This is done to avoid modifying the original board directly

    # Look for an empty cell from the bottom row up.
    for row_index in range(ROWS - 1, -1, -1):
        # start from row 5  to 0
        if new_board[row_index][column] == EMPTY:
            # find the first empty cell in the chosen col
            new_board[row_index][column] = player
            # place the player's piece in it 

            return new_board
        # return the new board as soon as the piece is placed, so we don't continue searching for empty cells in the column 
    
def game_result(board):
    # each pair tells us how to move one cell in that direction.d
    directions = [
        (0, 1),   # Right
        (1, 0),   # Down
        (1, 1),   # Down and right
        (1, -1),  # Down and left
    ]

    for row in range(ROWS):
        for column in range(COLUMNS):
            player = board[row][column]

            if player == EMPTY:
                continue  # start checking only from a cell with a piece

            for row_step, column_step in directions:
                # the first piece is here, so the fourth is three steps away
                last_row = row + 3 * row_step
                last_column = column + 3 * column_step

                if not (0 <= last_row < ROWS and 0 <= last_column < COLUMNS):
                    continue  # four cells would go outside the board

                matching_pieces = 1  # count the starting piece

                for step in range(1, 4):
                    next_row = row + step * row_step
                    next_column = column + step * column_step

                    if board[next_row][next_column] != player:
                        break  # the line ended before reaching four

                    matching_pieces += 1

                if matching_pieces == 4:
                    if player == YELLOW:
                        return "yellow_win"
                    return "red_win"

    # check for a draw after checking for a win
    if not legal_moves(board):
        return "draw"

    return "ongoing"

def display_board(board):
    # choose the symbol to show for each cell value
    symbols = {EMPTY: ".", YELLOW: "Y", RED: "R"}

    # print column numbers as the player sees them
    print("1 2 3 4 5 6 7")

    for row in board:
        displayed_cells = []

        for cell in row:
            displayed_cells.append(symbols[cell])

        # print one row with spaces between the cells
        print(" ".join(displayed_cells))