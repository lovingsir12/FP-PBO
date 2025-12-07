import pygame
from settings import *

class InputHandler:
    def __init__(self, board):
        self.board = board

    def handle_input(self, event):
        if event.type == pygame.MOUSEBUTTONDOWN:
            if event.button == 1: # Left click
                x, y = event.pos
                gem = self.board.get_gem_at(x, y)
                
                if gem:
                    if self.board.selected_gem is None:
                        self.board.selected_gem = gem
                    else:
                        # Second click
                        gem2 = gem
                        gem1 = self.board.selected_gem
                        
                        # Check adjacency
                        if self.is_adjacent(gem1, gem2):
                            self.board.swap_gems(gem1, gem2)
                            self.board.selected_gem = None
                            return (gem1, gem2) # Return the pair
                        else:
                            # Select the new one instead
                            self.board.selected_gem = gem2
                            
        return None

    def is_adjacent(self, gem1, gem2):
        dx = abs(gem1.grid_x - gem2.grid_x)
        dy = abs(gem1.grid_y - gem2.grid_y)
        return (dx == 1 and dy == 0) or (dx == 0 and dy == 1)
