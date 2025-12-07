import pygame
import random
from settings import *
from gem import NormalGem, SpecialGem

class Board:
    """
    Represents the game grid and handles gem logic.
    Responsible for:
    - Grid management (2D array of Gems)
    - Detecting matches (Lines and Squares)
    - Gravity and Refilling
    - Hint calculation
    """
    def __init__(self):
        self.width = BOARD_WIDTH
        self.height = BOARD_HEIGHT
        # 2D grid: grid[y][x]
        self.grid = [[None for _ in range(self.width)] for _ in range(self.height)]
        self.selected_gem = None
        self.active_hints = []
        self.fill_board()

    def fill_board(self):
        """
        Populates the board with random gems.
        Ensures no initial matches exist to start the game cleanly.
        """
        for y in range(self.height):
            for x in range(self.width):
                if self.grid[y][x] is None:
                    # Prevent initial matches
                    while True:
                        color = random.choice(GEM_TYPES)
                        # Check horizontal conflict
                        if (x >= 2 and self.grid[y][x-1].color_name == color and self.grid[y][x-2].color_name == color):
                            continue
                        # Check vertical conflict
                        if (y >= 2 and self.grid[y-1][x].color_name == color and self.grid[y-2][x].color_name == color):
                            continue
                        break
                    self.grid[y][x] = NormalGem(x, y, color)

    def draw(self, surface):
        """
        Draws the board background, all gems, selection highlights, and hints.
        """
        # Draw background grid
        pygame.draw.rect(surface, DARK_GRAY, 
                         (BOARD_OFFSET_X - 5, BOARD_OFFSET_Y - 5, 
                          BOARD_WIDTH * GEM_SIZE + 10, BOARD_HEIGHT * GEM_SIZE + 10))
        
        # Draw gems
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
            # List of high-contrast colors for distinct match suggestions
            hint_colors = [CYAN, MAGENTA, YELLOW, ORANGE, GREEN, RED, BLUE, (255, 128, 255), (128, 255, 128)]
            
            for i, group in enumerate(self.active_hints):
                if not group: continue
                # Calculate bounding box for this group of hints
                min_x = min(g.rect.x for g in group)
                min_y = min(g.rect.y for g in group)
                max_x = max(g.rect.right for g in group)
                max_y = max(g.rect.bottom for g in group)
                
                hint_rect = pygame.Rect(min_x, min_y, max_x - min_x, max_y - min_y)
                
                # Cycle through colors based on index
                color = hint_colors[i % len(hint_colors)]
                
                pygame.draw.rect(surface, color, hint_rect, 5)

    def set_hints(self, hints_list):
        """Sets the current active hints to be displayed."""
        self.active_hints = hints_list

    def clear_hints(self):
        """Clears displayed hints."""
        self.active_hints = []

    def get_gem_at(self, screen_x, screen_y):
        """Converts screen coordinates to a Gem object (if clicked)."""
        grid_x = (screen_x - BOARD_OFFSET_X) // GEM_SIZE
        grid_y = (screen_y - BOARD_OFFSET_Y) // GEM_SIZE
        
        if 0 <= grid_x < self.width and 0 <= grid_y < self.height:
            return self.grid[grid_y][grid_x]
        return None

    def swap_gems(self, gem1, gem2):
        """swaps two gems in the grid array and updates their target positions."""
        self.clear_hints() 
        # Update grid positions
        x1, y1 = gem1.grid_x, gem1.grid_y
        x2, y2 = gem2.grid_x, gem2.grid_y
        
        self.grid[y1][x1] = gem2
        self.grid[y2][x2] = gem1
        
        gem1.set_target(x2, y2)
        gem2.set_target(x1, y1)

    def find_matches(self):
        """
        Scans the board for any valid matches.
        Supports:
        - Horizontal lines (3+)
        - Vertical lines (3+)
        - 2x2 Squares
        Returns a list of all gems participating in a match (connected via flood fill).
        """
        line_matches = set()
        
        # 1. Horizontal matches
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
        
        # 2. Vertical matches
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

        # 3. 2x2 Square matches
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
        
        # 4. Flood fill to clear connected clusters
        # (e.g. T-shapes or blobs connected to the line)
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
                    # Neighbor must be same color and not already processed
                    if neighbor and neighbor.color_name == gem.color_name and neighbor not in final_matches:
                        stack.append(neighbor)
        
        # 5. Expand matches for Special Gems (Explosions)
        final_matches = self.expand_matches(final_matches)
                        
        return list(final_matches)

    def expand_matches(self, matches_set):
        """
        Recursively adds gems to the match set if a Special Gem is triggered.
        """
        processed_bombs = set()
        stack = list(matches_set)
        
        while stack:
            gem = stack.pop()
            
            if gem.type == 'special' and gem not in processed_bombs:
                processed_bombs.add(gem)
                # Row/Col Bomb Effect
                cx, cy = gem.grid_x, gem.grid_y
                
                # Add entire row
                for x in range(self.width):
                    g = self.grid[cy][x]
                    if g and g not in matches_set:
                        matches_set.add(g)
                        stack.append(g) # Add to stack to check if it's also a bomb
                
                # Add entire column
                for y in range(self.height):
                    g = self.grid[y][cx]
                    if g and g not in matches_set:
                        matches_set.add(g)
                        stack.append(g)
                        
        return matches_set

    def remove_matches(self, matches, spawn_instruction=None):
        """
        Removes matched gems.
        If spawn_instruction is provided as (x, y, color), creates a Special Gem there.
        """
        # First, mark slots to be removed
        for gem in matches:
            if gem: 
                self.grid[gem.grid_y][gem.grid_x] = None
                
        # Handle Special Gem Creation
        if spawn_instruction:
            sx, sy, color = spawn_instruction
            # Create the bomb
            new_gem = SpecialGem(sx, sy, color)
            self.grid[sy][sx] = new_gem

    def explode_super_combo(self, gem1, gem2):
        """
        Calculates the set of gems to remove for a Super Gem Combo (Mega Explosion).
        Clears 3 rows and 3 columns centered on the interaction.
        """
        matches_set = set()
        
        # Center points for the explosion (using both gems covers the area nicely)
        centers = [gem1, gem2]
        
        rows_to_clear = set()
        cols_to_clear = set()
        
        for gem in centers:
            # Add neighbors to range
            cy, cx = gem.grid_y, gem.grid_x
            rows_to_clear.add(cy)
            rows_to_clear.add(cy-1)
            rows_to_clear.add(cy+1)
            cols_to_clear.add(cx)
            cols_to_clear.add(cx-1)
            cols_to_clear.add(cx+1)
            
        # Collect gems
        for y in range(self.height):
            for x in range(self.width):
                if y in rows_to_clear or x in cols_to_clear:
                    gem = self.grid[y][x]
                    if gem:
                        matches_set.add(gem)
                        
        return list(matches_set)

    def group_matches(self, matches):
        """
        Separates a list of all matched gems into disjoint spatial groups.
        Used for scoring multiple separate explosions at once.
        """
        groups = []
        visited = set()
        matches_set = set(matches)
        
        for gem in matches:
            if gem in visited:
                continue
                
            # Start flood fill for this specific cluster
            stack = [gem]
            visited.add(gem)
            current_group = [gem]
            
            while stack:
                current = stack.pop()
                cx, cy = current.grid_x, current.grid_y
                
                # Check 4-way neighbors
                possible_coords = [(cx-1, cy), (cx+1, cy), (cx, cy-1), (cx, cy+1)]
                
                for nx, ny in possible_coords:
                     if 0 <= nx < self.width and 0 <= ny < self.height:
                        neighbor = self.grid[ny][nx]
                        # Neighbor must be in the match set and same color
                        if neighbor and neighbor in matches_set and neighbor not in visited:
                            if neighbor.color_name == current.color_name:
                                visited.add(neighbor)
                                current_group.append(neighbor)
                                stack.append(neighbor)
            
            groups.append(current_group)
            
        return groups
                
    def apply_gravity(self):
        """
        Makes suspended gems fall down and refills empty spaces at the top.
        Returns True if any movement occurred.
        """
        moves_made = False
        
        # 1. Fall logic
        for x in range(self.width):
            for y in range(self.height - 1, -1, -1):
                if self.grid[y][x] is None:
                    # Find nearest gem above
                    for k in range(y - 1, -1, -1):
                        if self.grid[k][x]:
                            # Move gem down to current slot
                            self.grid[y][x] = self.grid[k][x]
                            self.grid[k][x] = None
                            self.grid[y][x].set_target(x, y) # Start animation
                            moves_made = True
                            break
                            
        # 2. Refill logic
        for x in range(self.width):
            for y in range(self.height):
                if self.grid[y][x] is None:
                    # Create new gem
                    color = random.choice(GEM_TYPES)
                    new_gem = NormalGem(x, y - self.height, color) # Spawn above screen
                    new_gem.set_target(x, y)
                    self.grid[y][x] = new_gem
                    moves_made = True
                    
        return moves_made

    def is_animating(self):
        """Checks if any gem on the board is currently moving."""
        for row in self.grid:
            for gem in row:
                if gem and gem.is_moving:
                    return True
        return False

    def find_hint(self):
        """
        Finds a single valid move to use as a hint.
        Tries every possible horizontal and vertical swap.
        """
        for y in range(self.height):
            for x in range(self.width):
                gem = self.grid[y][x]
                if not gem: continue
                
                # Check Horizontal Swap
                if x < self.width - 1:
                    other = self.grid[y][x+1]
                    if other:
                        # Simulate swap
                        self.grid[y][x], self.grid[y][x+1] = other, gem
                        matches = self.find_matches()
                        self.grid[y][x], self.grid[y][x+1] = gem, other # Swap back
                        
                        if matches:
                            return [gem, other]
                            
                # Check Vertical Swap
                if y < self.height - 1:
                    other = self.grid[y+1][x]
                    if other:
                        # Simulate swap
                        self.grid[y][x], self.grid[y+1][x] = other, gem
                        matches = self.find_matches()
                        self.grid[y][x], self.grid[y+1][x] = gem, other # Swap back
                        
                        if matches:
                            return [gem, other]
        return None

    def find_all_moves(self):
        """
        Finds ALL valid moves on the board.
        Used for Debug mode to visualize all options.
        """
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
        """
        Regenerates the entire board. 
        Guarantees that at least one move is possible.
        """
        while True:
            self.grid = [[None for _ in range(self.width)] for _ in range(self.height)]
            self.fill_board()
            if self.find_hint():
                break
