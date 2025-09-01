import numpy as np
from typing import Optional

class TicTacToe:
    """A simple Tic-Tac-Toe game engine."""

    def __init__(self):
        """Initializes the game board and sets the starting player."""
        self.board = np.zeros((3, 3), dtype=int)
        self.current_player = 1  # Player 1 is 'X', Player -1 is 'O'

    def make_move(self, row: int, col: int) -> bool:
        """
        Places the current player's mark on the board if the cell is empty.

        Args:
            row (int): The row index (0-2).
            col (int): The column index (0-2).

        Returns:
            bool: True if the move was successful, False otherwise.
        """
        if self.board[row, col] == 0:
            self.board[row, col] = self.current_player
            self.current_player *= -1  # Switch players
            return True
        return False

    def check_winner(self) -> Optional[int]:
        """
        Checks for a winner or a draw.

        Returns:
            Optional[int]: 1 if 'X' wins, -1 if 'O' wins, 0 for a draw,
                           or None if the game is still ongoing.
        """
        # Check rows and columns
        for i in range(3):
            if abs(self.board[i, :].sum()) == 3:
                return self.board[i, 0]
            if abs(self.board[:, i].sum()) == 3:
                return self.board[0, i]

        # Check diagonals
        if abs(self.board.trace()) == 3:
            return self.board[0, 0]
        if abs(np.fliplr(self.board).trace()) == 3:
            return self.board[0, 2]

        # Check for a draw (no empty cells left)
        if not (self.board == 0).any():
            return 0
        
        # Game is still ongoing
        return None

    def render_board(self) -> str:
        """
        Returns a string representation of the current board state.
        """
        chars = {1: 'X', -1: 'O', 0: '.'}
        rows = [' '.join(chars[cell] for cell in row) for row in self.board]
        return "\n" + "\n".join(rows)

    def reset(self):
        """Resets the game to its initial state."""
        self.board.fill(0)
        self.current_player = 1