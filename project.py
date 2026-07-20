import random
import art

def main():
    while True:
        print(art.text2art("GAMES!!"))
        game = getgame()

        if game == 1:
            Tic_Tac_Toe()
        elif game == 2:
            Magic_Ball_Game()
        elif game == 3:
            Rock_Paper_Scissors()

        request = input("\nDo you want to play another game? (y/n): ").upper()
        if request in ["NO", "N"]:
            print("Thanks for playing! Goodbye!")
            break

def getgame():
    while True:
        try:
            user_input = input("Welcome to the arcade :), if you want to exit: press ctrl + c\nSelect a game:\n- 1 for TicTacToe\n- 2 for Magic Ball game\n- 3 for Rock Paper Scissors\nAnswer: ")
            n = int(user_input)
            if n in [1, 2, 3]:
                return n
            print("Please enter 1, 2, or 3.\n")
        except ValueError:
            print("Invalid input. Please enter a number.\n")

def Rock_Paper_Scissors():
    print("\n--- Welcome to Rock Paper Scissors ---")
    user = input("Choose 'r' for rock, 's' for scissors, 'p' for paper: ").lower()

    if user not in ['r', 's', 'p']:
        print("Invalid choice! Returning to main menu.")
        return

    computer = random.choice(['r', 's', 'p'])
    choices = {'r': 'Rock', 'p': 'Paper', 's': 'Scissors'}
    print(f"Computer chose: {choices[computer]}")

    if user == computer:
        print("You tied!")
    elif is_win(user, computer):
        print("You won!! 🎉")
    else:
        print("You lost :)")

def is_win(player1, player2):
    return (player1 == 'r' and player2 == 's') or \
           (player1 == 's' and player2 == 'p') or \
           (player1 == 'p' and player2 == 'r')

def Magic_Ball_Game():
    print("\n--- Magic 8-Ball ---")
    input("What do you want to be when you grow up? ")
    responses = [
        "It is certain", "It is decidedly so",
        "Yes, try to make it happen, it will happen",
        "Reply hazy try again", "Ask again later",
        "Concentrate and ask again", "My reply is No",
        "Outlook not so good", "Very doubtful"
    ]
    print(f"Magic Ball says: {random.choice(responses)}")

def Tic_Tac_Toe():
    print("\n--- Tic Tac Toe Started! ---")
    board = Define_Board()
    current_Player, next_Player = 'X', 'O'

    while True:
        print("\n" + Display_Board(board))
        position = input(f"Player {current_Player}, choose a spot (1-9): ")

        # Validate input safely before converting to int
        if not position.isdigit() or int(position) not in range(1, 10):
            print("Invalid input! Enter a number from 1 to 9.")
            continue

        pos_int = int(position)

        if Check_Spot(board, pos_int):
            Update_Board(board, current_Player, pos_int)

            if Winner(board, current_Player):
                print("\n" + Display_Board(board))
                print(f"🎉 Player {current_Player} has won the game!! 🎉")
                break

            if Check_Full_Board(board):
                print("\n" + Display_Board(board))
                print("It's a tie! Game Over :)")
                break

            current_Player, next_Player = next_Player, current_Player
        else:
            print("That spot is already taken! Try again.")

def Define_Board():
    return {i: ' ' for i in range(1, 10)}

def Update_Board(board, player, position):
    board[position] = player

def Check_Spot(board, position):
    return board[position] == ' '

def Winner(board, player):
    win_conditions = [
        (1, 2, 3), (4, 5, 6), (7, 8, 9),  # Rows
        (1, 4, 7), (2, 5, 8), (3, 6, 9),  # Columns
        (1, 5, 9), (3, 5, 7)              # Diagonals
    ]
    return any(board[a] == board[b] == board[c] == player for a, b, c in win_conditions)

def Check_Full_Board(board):
    return ' ' not in board.values()

def Display_Board(board):
    return f"{board[1]}|{board[2]}|{board[3]}   1 2 3\n-----\n{board[4]}|{board[5]}|{board[6]}   4 5 6\n-----\n{board[7]}|{board[8]}|{board[9]}   7 8 9"

if __name__ == "__main__":
    main()
