import random

board = [" " for _ in range(9)]

def print_board():
    print()
    for i in range(0, 9, 3):
        print(board[i] + " | " + board[i+1] + " | " + board[i+2])
        if i < 6:
            print("--+---+--")
    print()

def check_winner(player):
    win_combinations = [
        (0,1,2),(3,4,5),(6,7,8),
        (0,3,6),(1,4,7),(2,5,8),
        (0,4,8),(2,4,6)
    ]
    for combo in win_combinations:
        if board[combo[0]] == board[combo[1]] == board[combo[2]] == player:
            return True
    return False

def is_full():
    return " " not in board

print("Welcome to Tic Tac Toe!")
print_board()

while True:
    # Player move
    move = int(input("Enter position (1-9): ")) - 1

    if board[move] != " ":
        print("Invalid move! Try again.")
        continue

    board[move] = "X"
    print_board()

    if check_winner("X"):
        print("You Win! 🎉")
        break

    if is_full():
        print("It's a Draw!")
        break

    # Computer move
    print("Computer's turn...")
    comp_move = random.choice([i for i in range(9) if board[i] == " "])
    board[comp_move] = "O"

    print_board()

    if check_winner("O"):
        print("Computer Wins! 😢")
        break

    if is_full():
        print("It's a Draw!")
        break