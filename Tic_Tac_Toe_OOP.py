import numpy as np

def create_board():
    return np.zeros((3, 3), dtype=int)

def display_board(board):
    symbols = {0: ' ', 1: 'X', 2: 'O'}
    for row in board:
        print('|'.join(symbols[num] for num in row))
        print('-' * 5)

def is_valid_move(board, row, col):
    return board[row, col] == 0

def make_move(board, row, col, player):
    if is_valid_move(board, row, col):
        board[row, col] = player
        return True
    return False

def check_winner(board):
    # Check rows, columns, and diagonals
    for i in range(3):
        if np.all(board[i, :] == board[i, 0]) and board[i, 0] != 0:
            return board[i, 0]  # Winner found in row
        if np.all(board[:, i] == board[0, i]) and board[0, i] != 0:
            return board[0, i]  # Winner found in column

    if np.all(np.diag(board) == board[0, 0]) and board[0, 0] != 0:
        return board[0, 0]  # Winner found in main diagonal

    if np.all(np.diag(np.fliplr(board)) == board[0, 2]) and board[0, 2] != 0:
        return board[0, 2]  # Winner found in secondary diagonal

    return 0  # No winner

def is_board_full(board):
    return not any(0 in row for row in board)

def main():
    board = create_board()
    current_player = 1

    while True:
        display_board(board)

        row = int(input(f"Player {current_player}, enter row (0, 1, or 2): "))
        col = int(input(f"Player {current_player}, enter column (0, 1, or 2): "))

        if make_move(board, row, col, current_player):
            winner = check_winner(board)
            if winner:
                display_board(board)
                print(f"Player {winner} wins!")
                break
            elif is_board_full(board):
                display_board(board)
                print("It's a tie!")
                break

            # Switch to the other player
            current_player = 3 - current_player  # 1 -> 2, 2 -> 1

if _name_ == "_main_":
    main()