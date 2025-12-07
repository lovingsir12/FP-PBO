import pygame
import random
from settings import *
from gem import NormalGem

class Board:
    def __init__(self):
        self.width = BOARD_WIDTH
        self.height = BOARD_HEIGHT
        self.grid = [[None for _ in range(self.width)] for _ in range(self.height)]
        self.selected_gem = None
        self.active_hints = []
        self.fill_board()

    def fill_board(self):
        for y in range(self.height):
            for x in range(self.width):
                if self.grid[y][x] is None:
                    # Prevent initial matches
                    while True:
                        color = random.choice(GEM_TYPES)
                        if (x >= 2 and self.grid[y][x-1].color_name == color and self.grid[y][x-2].color_name == color):
                            continue
                        if (y >= 2 and self.grid[y-1][x].color_name == color and self.grid[y-2][x].color_name == color):
                            continue
                        break
                    self.grid[y][x] = NormalGem(x, y, color)

    def draw(self, surface):
        # Draw background grid
        pygame.draw.rect(surface, DARK_GRAY, 
                         (BOARD_OFFSET_X - 5, BOARD_OFFSET_Y - 5, 
                          BOARD_WIDTH * GEM_SIZE + 10, BOARD_HEIGHT * GEM_SIZE + 10))
        
        for row in self.grid:
            for gem in row:
                if gem:
                    gem.update()
                    gem.draw(surface)
        
        # Highlight selection
        if self.selected_gem:
            pygame.draw.rect(surface, WHITE, self.selected_gem.rect, 3)

        # Draw hint rectangles
        if hasattr(self, 'active_hints') and self.active_hints:
            # List of high-contrast colors for cycling
            hint_colors = [CYAN, MAGENTA, YELLOW, ORANGE, GREEN, RED, BLUE, (255, 128, 255), (128, 255, 128)]
            
            for i, group in enumerate(self.active_hints):
                if not group: continue
                # Calculate bounding box for this specific group
                min_x = min(g.rect.x for g in group)
                min_y = min(g.rect.y for g in group)
                max_x = max(g.rect.right for g in group)
                max_y = max(g.rect.bottom for g in group)
                
                hint_rect = pygame.Rect(min_x, min_y, max_x - min_x, max_y - min_y)
                
                # Cycle through colors based on index
                color = hint_colors[i % len(hint_colors)]
                
                pygame.draw.rect(surface, color, hint_rect, 5)

    def set_hints(self, hints_list):
        # hints_list is a list of lists/tuples of gems
        # e.g. [[gem1, gem2], [gem3, gem4]]
        self.active_hints = hints_list

    def clear_hints(self):
        self.active_hints = []

    def get_gem_at(self, screen_x, screen_y):
        grid_x = (screen_x - BOARD_OFFSET_X) // GEM_SIZE
        grid_y = (screen_y - BOARD_OFFSET_Y) // GEM_SIZE
        
        if 0 <= grid_x < self.width and 0 <= grid_y < self.height:
            return self.grid[grid_y][grid_x]
        return None

    def swap_gems(self, gem1, gem2):
        self.clear_hints() # Invalidate hints on any swap
        # Update grid positions
        x1, y1 = gem1.grid_x, gem1.grid_y
        x2, y2 = gem2.grid_x, gem2.grid_y
        
        self.grid[y1][x1] = gem2
        self.grid[y2][x2] = gem1
        
        gem1.set_target(x2, y2)
        gem2.set_target(x1, y1)

    def find_matches(self):
        line_matches = set()
        
        # Horizontal matches
        for y in range(self.height):
            for x in range(self.width - 2):
                gem1 = self.grid[y][x]
                gem2 = self.grid[y][x+1]
                gem3 = self.grid[y][x+2]
                
                if gem1 and gem2 and gem3:
                    if gem1.color_name == gem2.color_name == gem3.color_name:
                        line_matches.add(gem1)
                        line_matches.add(gem2)
                        line_matches.add(gem3)
        
        # Vertical matches
        for x in range(self.width):
            for y in range(self.height - 2):
                gem1 = self.grid[y][x]
                gem2 = self.grid[y+1][x]
                gem3 = self.grid[y+2][x]
                
                if gem1 and gem2 and gem3:
                    if gem1.color_name == gem2.color_name == gem3.color_name:
                        line_matches.add(gem1)
                        line_matches.add(gem2)
                        line_matches.add(gem3)

        # 2x2 Square matches (Explicit check)
        for y in range(self.height - 1):
            for x in range(self.width - 1):
                gem1 = self.grid[y][x]
                gem2 = self.grid[y][x+1]
                gem3 = self.grid[y+1][x]
                gem4 = self.grid[y+1][x+1]
                
                if gem1 and gem2 and gem3 and gem4:
                    if (gem1.color_name == gem2.color_name == 
                        gem3.color_name == gem4.color_name):
                        line_matches.add(gem1)
                        line_matches.add(gem2)
                        line_matches.add(gem3)
                        line_matches.add(gem4)
        
        # Flood fill from matched gems to finding connected components
        final_matches = set()
        for seed_gem in line_matches:
            if seed_gem in final_matches:
                continue
                
            stack = [seed_gem]
            while stack:
                gem = stack.pop()
                if gem in final_matches:
                    continue
                final_matches.add(gem)
                
                # Check neighbors
                cx, cy = gem.grid_x, gem.grid_y
                neighbors = []
                if cx > 0: neighbors.append(self.grid[cy][cx-1])
                if cx < self.width - 1: neighbors.append(self.grid[cy][cx+1])
                if cy > 0: neighbors.append(self.grid[cy-1][cx])
                if cy < self.height - 1: neighbors.append(self.grid[cy+1][cx])
                
                for neighbor in neighbors:
                    if neighbor and neighbor.color_name == gem.color_name and neighbor not in final_matches:
                        stack.append(neighbor)
                        
        return list(final_matches)

    def remove_matches(self, matches):
        for gem in matches:
            if gem: # Safety check
                self.grid[gem.grid_y][gem.grid_x] = None

    def group_matches(self, matches):
        # Separate a list of matches into connected groups
        groups = []
        visited = set()
        matches_set = set(matches)
        
        for gem in matches:
            if gem in visited:
                continue
                
            # Start flood fill for this group
            stack = [gem]
            visited.add(gem)
            current_group = [gem]
            
            while stack:
                current = stack.pop()
                cx, cy = current.grid_x, current.grid_y
                
                # Check neighbors
                neighbors = []
                # Only check standard 4-way matching connectivity
                possible_coords = [(cx-1, cy), (cx+1, cy), (cx, cy-1), (cx, cy+1)]
                
                for nx, ny in possible_coords:
                     if 0 <= nx < self.width and 0 <= ny < self.height:
                        neighbor = self.grid[ny][nx]
                        if neighbor and neighbor in matches_set and neighbor not in visited:
                            # Must be same color to be part of same match group
                            if neighbor.color_name == current.color_name:
                                visited.add(neighbor)
                                current_group.append(neighbor)
                                stack.append(neighbor)
            
            groups.append(current_group)
            
        return groups
                
    def apply_gravity(self):
        moves_made = False
        
        # Make gems fall
        for x in range(self.width):
            for y in range(self.height - 1, -1, -1):
                if self.grid[y][x] is None:
                    # Look for gem above
                    for k in range(y - 1, -1, -1):
                        if self.grid[k][x]:
                            # Move gem down
                            self.grid[y][x] = self.grid[k][x]
                            self.grid[k][x] = None
                            self.grid[y][x].set_target(x, y)
                            moves_made = True
                            break
                            
        # Refill top
        for x in range(self.width):
            for y in range(self.height):
                if self.grid[y][x] is None:
                    color = random.choice(GEM_TYPES)
                    new_gem = NormalGem(x, y - self.height, color) # Start above board
                    new_gem.set_target(x, y)
                    self.grid[y][x] = new_gem
                    moves_made = True
                    
        return moves_made

    def is_animating(self):
        for row in self.grid:
            for gem in row:
                if gem and gem.is_moving:
                    return True
        return False



    def find_hint(self):
        # Brute force check all swaps
        # Return list of gems involved in a valid move
        for y in range(self.height):
            for x in range(self.width):
                gem = self.grid[y][x]
                if not gem: continue
                
                # Check right
                if x < self.width - 1:
                    other = self.grid[y][x+1]
                    if other:
                        # Swap
                        self.grid[y][x], self.grid[y][x+1] = other, gem
                        # Check match
                        matches = self.find_matches()
                        # Swap back
                        self.grid[y][x], self.grid[y][x+1] = gem, other
                        
                        if matches:
                            return [gem, other]
                            
                # Check down
                if y < self.height - 1:
                    other = self.grid[y+1][x]
                    if other:
                        # Swap
                        self.grid[y][x], self.grid[y+1][x] = other, gem
                        # Check match
                        matches = self.find_matches()
                        # Swap back
                        self.grid[y][x], self.grid[y+1][x] = gem, other
                        
                        if matches:
                            return [gem, other]
        return None

    def find_all_moves(self):
        # Debug method: Find ALL valid moves on the board
        moves = []
        for y in range(self.height):
            for x in range(self.width):
                gem = self.grid[y][x]
                if not gem: continue
                
                # Check right
                if x < self.width - 1:
                    other = self.grid[y][x+1]
                    if other:
                        self.grid[y][x], self.grid[y][x+1] = other, gem
                        if self.find_matches():
                            moves.append((gem, other))
                        self.grid[y][x], self.grid[y][x+1] = gem, other
                            
                # Check down
                if y < self.height - 1:
                    other = self.grid[y+1][x]
                    if other:
                        self.grid[y][x], self.grid[y+1][x] = other, gem
                        if self.find_matches():
                            moves.append((gem, other))
                        self.grid[y][x], self.grid[y+1][x] = gem, other
        return moves

    def reshuffle(self):
        while True:
            # Clear grid
            self.grid = [[None for _ in range(self.width)] for _ in range(self.height)]
            self.fill_board()
            # Ensure at least one move exists
            if self.find_hint():
                break
