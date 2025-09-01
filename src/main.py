from game_logic import TicTacToe
from voice_interface import listen_for_command, parse_command_to_coords

def game_loop():
    """Main game loop for the voice-controlled Tic-Tac-Toe."""
    game = TicTacToe()
    print("Welcome to Voice-Controlled Tic-Tac-Toe!")
    print("Speak your move (e.g., 'top left', 'center') or type it.")
    print(game.render_board())

    while game.check_winner() is None:
        player_char = 'X' if game.current_player == 1 else 'O'
        print(f"\nPlayer {player_char}'s turn.")
        
        # Get and parse command
        command = listen_for_command()
        
        # Fallback to text input if voice fails
        if "[error" in command:
            print(f"Voice recognition failed: {command}. Please type your move.")
            command = input("Enter move (e.g., 'top left'): ")

        coords = parse_command_to_coords(command)

        if coords is None:
            print("Invalid move. Please try again.")
            continue

        if not game.make_move(coords[0], coords[1]):
            print("Cell is already occupied. Please choose another.")
        else:
            print(game.render_board())

    # Announce the result
    winner = game.check_winner()
    if winner == 1:
        print("\nGame over. Player X wins!")
    elif winner == -1:
        print("\nGame over. Player O wins!")
    else:
        print("\nGame over. It's a draw!")

if __name__ == "__main__":
    game_loop()