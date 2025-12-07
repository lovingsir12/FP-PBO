from settings import *

class Player:
    def __init__(self, name="Player"):
        self.name = name
        self.score = 0
        self.moves_left = INITIAL_MOVES
        
    def add_score(self, points, multiplier=1):
        self.score += points * multiplier
        
    def decrement_move(self):
        self.moves_left -= 1
        
    def has_moves(self):
        return self.moves_left > 0
        
    def reset(self):
        self.score = 0
        self.moves_left = INITIAL_MOVES
