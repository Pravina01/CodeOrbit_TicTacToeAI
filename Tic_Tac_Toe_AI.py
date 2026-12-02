
import math

board = [" " for i in range(9)]

def display_board():
    print()
    print("       |       |")
    print("   " + board[0] + "   |   " + board[1] + "   |   " + board[2])
    print("_______|_______|_______")
    print("       |       |")
    print("   " + board[3] + "   |   " + board[4] + "   |   " + board[5])
    print("_______|_______|_______")
    print("       |       |")
    print("   " + board[6] + "   |   " + board[7] + "   |   " + board[8])
    print("       |       |")
    print()

def check_winner():
    winning_combinations = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]

    for a, b, c in winning_combinations:
        if board[a] == board[b] == board[c] and board[a] != " ":
            return board[a]

    if " " not in board:
        return "Draw"

    return None

def minimax(is_maximizing, depth):
    winner = check_winner()

    if winner == "O":
        return 10 - depth

    if winner == "X":
        return depth - 10

    if winner == "Draw":
        return 0

    if is_maximizing:
        best_score = -math.inf

        for i in range(9):
            if board[i] == " ":
                board[i] = "O"
                score = minimax(False, depth + 1)
                board[i] = " "
                best_score = max(score, best_score)

        return best_score

    else:
        best_score = math.inf

        for i in range(9):
            if board[i] == " ":
                board[i] = "X"
                score = minimax(True, depth + 1)
                board[i] = " "
                best_score = min(score, best_score)

        return best_score

def computer_move():
    best_score = -math.inf
    best_move = None

    for i in range(9):
        if board[i] == " ":
            board[i] = "O"
            score = minimax(False, 0)
            board[i] = " "

            if score > best_score:
                best_score = score
                best_move = i

    if best_move is not None:
        board[best_move] = "O"
        print("Computer chose position:", best_move + 1)

def user_move():
    while True:
        try:
            position = int(input("Enter your position (1-9): "))

            if position < 1 or position > 9:
                print("Please enter a number between 1 and 9.")
            elif board[position - 1] != " ":
                print("This position is already occupied.")
            else:
                board[position - 1] = "X"
                break

        except ValueError:
            print("Please enter a valid number.")

def play_game():
    print("================================")
    print("       TIC TAC TOE GAME")
    print("================================")
    print("You are X")
    print("Computer is O")
    print()
    print("Board positions:")
    print(" 1 | 2 | 3 ")
    print("-----------")
    print(" 4 | 5 | 6 ")
    print("-----------")
    print(" 7 | 8 | 9 ")

    display_board()

    while True:
        user_move()
        display_board()

        result = check_winner()

        if result == "X":
            print("Congratulations! You Win!")
            break

        if result == "Draw":
            print("Game Draw!")
            break

        print("Computer is thinking...")
        computer_move()
        display_board()

        result = check_winner()

        if result == "O":
            print("Computer Wins! Better luck next time.")
            break

        if result == "Draw":
            print("Game Draw!")
            break

    print("Thank you for playing!")

play_game()
