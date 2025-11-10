board = [' ' for _ in range(9)]

def print_board():
    print()
    print(f" {board[0]} | {board[1]} | {board[2]} ")
    print("---|---|---")
    print(f" {board[3]} | {board[4]} | {board[5]} ")
    print("---|---|---")
    print(f" {board[6]} | {board[7]} | {board[8]} ")
    print()

def check_win(player):
    win_conditions = [
        (0, 1, 2), (3, 4, 5), (6, 7, 8),
        (0, 3, 6), (1, 4, 7), (2, 5, 8),
        (0, 4, 8), (2, 4, 6)
    ]
    
    for combo in win_conditions:
        if board[combo[0]] == player and board[combo[1]] == player and board[combo[2]] == player:
            return True
    return False

def check_draw():
    return ' ' not in board

def main_game():
    current_player = 'X'
    game_over = False

    while not game_over:
        print_board()
        
        while True:
            try:
                move = input(f"Player {current_player}, enter your move (1-9): ")
                move = int(move)

                if 1 <= move <= 9:
                    index = move - 1
                    
                    if board[index] == ' ':
                        board[index] = current_player
                        break
                    else:
                        print("That spot is already taken. Try again.")
                else:
                    print("Invalid move. Please enter a number between 1-9.")
            except ValueError:
                print("Invalid input. Please enter a number.")
        
        if check_win(current_player):
            print_board()
            print(f"Congratulations! Player {current_player} wins!")
            game_over = True
        
        elif check_draw():
            print_board()
            print("It's a draw! Good game.")
            game_over = True
        
        else:
            if current_player == 'X':
                current_player = 'O'
            else:
                current_player = 'X'

if __name__ == "__main__":
    main_game()