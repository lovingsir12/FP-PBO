import pygame
import sys
from settings import *

from board import Board
from player import Player
from input_handler import InputHandler
from ui import UI

class GameEngine:
    """
    Main class driving the game execution.
    Manages the game loop, state transitions, event handling, and rendering.
    """
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Gem Match!")
        self.clock = pygame.time.Clock()
        
        self.board = Board()
        self.player = Player()
        self.input_handler = InputHandler(self.board)
        self.ui = UI()
        
        # Game State Machine
        # PLAYING: Waiting for user input
        # ANIMATING: Gems are moving/falling
        # CHECK_MATCH: Checking logic for matches
        # GAME_OVER: Session ended
        # NO_MOVES: Reshuffling state
        self.state = "PLAYING" 
        self.swap_pair = None
        self.last_input_time = pygame.time.get_ticks()
        self.hint_timer = 3000 # Time in ms before showing hints
        self.reshuffle_timer = 0
        self.combo_multiplier = 0

    def run(self):
        """
        Main game loop.
        """
        while True:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)

    def handle_events(self):
        """
        Processes system events (quit) and user input.
        """
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            if self.state == "GAME_OVER":
                if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                    self.reset_game()
            
            
            elif self.state == "PLAYING":
                current_time = pygame.time.get_ticks()
                
                # Pass event to InputHandler
                input_result = self.input_handler.handle_input(event)
                
                # Reset idle timer on interaction
                if event.type in [pygame.MOUSEBUTTONDOWN, pygame.KEYDOWN]:
                    self.last_input_time = current_time
                    self.board.clear_hints()

                if input_result:
                    # Gems have been swapped
                    self.board.clear_hints() 
                    self.swap_pair = input_result 
                    self.state = "ANIMATING"
                    self.next_state = "CHECK_MATCH"
                    
                    # Reset combo because this is a new manual move
                    self.combo_multiplier = 0
                    
    def update(self):
        """
        Updates game logic based on current state.
        Transition handling between Animation -> Match Checking -> Playing.
        """
        self.ui.update() # Update floating texts
        
        if self.state == "ANIMATING":
            self.board.clear_hints() # Safety clear
            # Wait until all gems stop moving
            if not self.board.is_animating():
                self.state = self.next_state
                
        elif self.state == "CHECK_MATCH":
            # Find matches on the board
            matches = self.board.find_matches()
            
            # Check for Super Gem Combo (Two Special Gems swapped)
            is_super_combo = False
            if self.swap_pair:
                g1, g2 = self.swap_pair
                if hasattr(g1, 'type') and g1.type == 'special' and \
                   hasattr(g2, 'type') and g2.type == 'special':
                    is_super_combo = True
            
            if is_super_combo:
                self.handle_super_combo()
            elif matches:
                # If matches found, process them (score, remove, gravity)
                self.handle_matches(matches)
            else:
                # If no matches, handle the outcome (revert swap or end cascade)
                self.handle_no_matches()
        
        elif self.state in ["PLAYING", "NO_MOVES"]:
            # In these states, check for game end conditions, hints, or reshuffles
            self.check_game_state()

    def handle_super_combo(self):
        """
        Executes the Mega Explosion effect.
        """
        gem1, gem2 = self.swap_pair
        
        # Get all gems in the 3x3 zone
        matches = self.board.explode_super_combo(gem1, gem2)
        
        # Huge score bonus
        points = len(matches) * 20 # Double points for mega clear
        self.player.add_score(points, 2) # x2 Multiplier
        
        # Visuals
        cx = (gem1.rect.centerx + gem2.rect.centerx) // 2
        cy = (gem1.rect.centery + gem2.rect.centery) // 2
        self.ui.add_floating_text(cx, cy, "MEGA COMBO!", CYAN)
        self.ui.add_floating_text(cx, cy + 30, f"+{points*2}", YELLOW)
        
        # Remove gems
        self.board.remove_matches(matches)
        
        # Valid move
        self.player.decrement_move()
        self.swap_pair = None
        
        # Physics
        self.board.apply_gravity()
        self.state = "ANIMATING"
        self.next_state = "CHECK_MATCH"

    def handle_matches(self, matches):
        """
        Processes a set of valid matches.
        Calculates score, spawns floating text, clears gems, and triggers gravity.
        """
        # Increment cascade multiplier
        self.combo_multiplier += 1
        
        # Group matches by connectivity
        match_groups = self.board.group_matches(matches)
        
        # Check for Match-4+ (Super Gem Creation)
        spawn_instruction = None
        
        for group in match_groups:
            if len(group) >= 4:
                # We have a candidate for a bomb!
                # Try to spawn it at the user's last moved location if it's in the group
                target_gem = group[0] # Default to first gem
                
                if self.swap_pair:
                    for gem in self.swap_pair:
                        if gem in group:
                            target_gem = gem
                            break
                
                # Only create one bomb per turn per group (simplification)
                # Store instruction: (x, y, color)
                spawn_instruction = (target_gem.grid_x, target_gem.grid_y, target_gem.color_name)
                # Floating text for Creation
                self.ui.add_floating_text(target_gem.rect.centerx, target_gem.rect.centery, "SUPER!", CYAN)
                break 

        self.board.remove_matches(matches, spawn_instruction) 
        
        total_points = 0
        for group in match_groups:
            # Score formula: 10 points per gem * combo level
            points = len(group) * 10
            final_score = points * self.combo_multiplier
            total_points += final_score
            
            # Floating text for this specific group
            cx = sum(g.rect.centerx for g in group) // len(group)
            cy = sum(g.rect.centery for g in group) // len(group)
            self.ui.add_floating_text(cx, cy, f"+{final_score}", YELLOW)
            
        self.player.add_score(total_points, 1) # Multiplier already applied
        
        # Valid move confirmed: decrement player moves
        if self.swap_pair:
            self.player.decrement_move()
            self.swap_pair = None
            
        self.board.apply_gravity()
        
        # Return to checking state to catch cascades
        self.state = "ANIMATING"
        self.next_state = "CHECK_MATCH"

    def handle_no_matches(self):
        """
        Handles the scenario where no matches are found after a swap or cascade.
        """
        if self.swap_pair:
            # Invalid move: was a user swap but resulted in no match
            # Swap back and don't cost a move
            gem1, gem2 = self.swap_pair
            self.board.swap_gems(gem1, gem2)
            self.swap_pair = None
            self.state = "ANIMATING"
            self.next_state = "PLAYING"
        else:
            # Settled state: Cascade finished
            self.combo_multiplier = 0 # Reset combo when cascade finishes
            self.check_game_state()

    def check_game_state(self):
        """
        Checks global game conditions: Win/Loss, hints, or reshuffles.
        """
         # 1. Check Win/Loss
        if not self.player.has_moves() or self.player.score >= TARGET_SCORE:
            self.state = "GAME_OVER"
        else:
             # 2. Check if board has any valid moves
            if not self.board.find_hint():
                self.state = "NO_MOVES"
                self.reshuffle_timer = pygame.time.get_ticks()
            else:
                self.state = "PLAYING" 

        # 3. Check for idle hint
        if self.state == "PLAYING" and self.board.selected_gem is None:
             self.update_hints()
        
        # 4. Handle auto-reshuffle
        elif self.state == "NO_MOVES":
            # Delay reshuffle for effect
            if pygame.time.get_ticks() - self.reshuffle_timer > 2000: # Wait 2 seconds
                self.board.reshuffle()
                self.state = "PLAYING"
                self.last_input_time = pygame.time.get_ticks() # Reset idle timer

    def update_hints(self):
         """
         Manages the auto-hint system.
         """
         # Check idle time
         if pygame.time.get_ticks() - self.last_input_time > self.hint_timer:
             # Performance optimization: Don't recalculate if we already have hints showing
             if self.board.active_hints:
                 return # Hints already showing

             if DEBUG_SHOW_ALL_HINTS:
                 all_hints = self.board.find_all_moves()
                 if all_hints:
                     self.board.set_hints(all_hints)
                 else:
                     self.state = "NO_MOVES"
                     self.reshuffle_timer = pygame.time.get_ticks()
             else:
                 # Find single hint
                 hints = self.board.find_hint()
                 if hints:
                    self.board.set_hints([hints])
                 else:
                     self.state = "NO_MOVES"
                     self.reshuffle_timer = pygame.time.get_ticks()
        


    def draw(self):
        """
        Renders the game scene.
        """
        self.screen.fill(BLACK)
        self.board.draw(self.screen)
        self.ui.draw_score(self.screen, self.player.score, self.player.moves_left)
        self.ui.draw_floating_texts(self.screen)
        
        # Show combo if active
        if self.combo_multiplier > 1:
            self.ui.draw_combo(self.screen, self.combo_multiplier)
        
        if self.state == "GAME_OVER":
            self.ui.draw_game_over(self.screen, self.player.score, self.player.score >= TARGET_SCORE)
        elif self.state == "NO_MOVES":
            self.ui.draw_message(self.screen, "No Moves! Reshuffling...", YELLOW)
            
        pygame.display.flip()

    def reset_game(self):
        """
        Restarts the session.
        """
        self.board = Board()
        self.player.reset()
        self.input_handler = InputHandler(self.board)
        self.state = "PLAYING"
        self.check_game_state()
