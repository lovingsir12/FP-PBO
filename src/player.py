from settings import *

class Player:
    """
    Tracks player stats: Score, Moves, and progress.
    """
    def __init__(self, name="Player"):
        self.name = name
        self.score = 0
        self.moves_left = INITIAL_MOVES
        
    def add_score(self, points, multiplier=1):
        """Adds points to score with an optional multiplier."""
        self.score += points * multiplier
        
    def decrement_move(self):
        """Consumes a move."""
        self.moves_left -= 1
        
    def has_moves(self):
        """Returns True if player still has moves remaining."""
        return self.moves_left > 0
        
    def reset(self):
        """Resets stats for a new game."""
        self.score = 0
        self.moves_left = INITIAL_MOVES
