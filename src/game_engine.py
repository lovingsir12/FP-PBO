import pygame
import sys
from settings import *
from board import Board
from player import Player
from input_handler import InputHandler
from ui import UI

class GameEngine:
    def __init__(self):
        pygame.init()
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption("Gem Match!")
        self.clock = pygame.time.Clock()
        
        self.board = Board()
        self.player = Player()
        self.input_handler = InputHandler(self.board)
        self.ui = UI()
        
        self.state = "PLAYING" # PLAYING, ANIMATING, CHECK_MATCH, GAME_OVER, SWAPPING_BACK
        self.swap_pair = None
        self.last_input_time = pygame.time.get_ticks()
        self.hint_timer = 3000 # 3 seconds
        self.reshuffle_timer = 0
        self.combo_multiplier = 0

    def run(self):
        while True:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)

    def handle_events(self):
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            
            if self.state == "GAME_OVER":
                if event.type == pygame.KEYDOWN and event.key == pygame.K_SPACE:
                    self.reset_game()
            
            
            elif self.state == "PLAYING":
                current_time = pygame.time.get_ticks()
                
                # Input handling
                input_result = self.input_handler.handle_input(event)
                if event.type in [pygame.MOUSEBUTTONDOWN, pygame.KEYDOWN]:
                    self.last_input_time = current_time
                    self.board.clear_hints()

                if input_result:
                    # Swap happened
                    self.board.clear_hints() # Ensure hints are gone
                    self.swap_pair = input_result 
                    self.state = "ANIMATING"
                    self.next_state = "CHECK_MATCH"
                    
                    # Reset combo on new move
                    self.combo_multiplier = 0
                    
    def update(self):
        self.ui.update()
        if self.state == "ANIMATING":
            self.board.clear_hints() # Safety clear
            if not self.board.is_animating():
                self.state = self.next_state
                
        elif self.state == "CHECK_MATCH":
            matches = self.board.find_matches()
            if matches:
                self.handle_matches(matches)
            else:
                self.handle_no_matches()
        
        elif self.state in ["PLAYING", "NO_MOVES"]:
            self.check_game_state()

    def handle_matches(self, matches):
        # Increment combo level for this match set
        self.combo_multiplier += 1
        
        # Group matches by connectivity
        match_groups = self.board.group_matches(matches)
        self.board.remove_matches(matches) # Remove all at once
        
        total_points = 0
        for group in match_groups:
            points = len(group) * 10
            final_score = points * self.combo_multiplier
            total_points += final_score
            
            # Floating text for this specific group
            cx = sum(g.rect.centerx for g in group) // len(group)
            cy = sum(g.rect.centery for g in group) // len(group)
            self.ui.add_floating_text(cx, cy, f"+{final_score}", YELLOW)
            
        self.player.add_score(total_points, 1) # Multiplier already applied
        
        # If this was a user swap, decrement move now that we know it's valid
        if self.swap_pair:
            self.player.decrement_move()
            self.swap_pair = None
            
        self.board.apply_gravity()
        
        self.state = "ANIMATING"
        self.next_state = "CHECK_MATCH"

    def handle_no_matches(self):
        if self.swap_pair:
            # User made a bad swap, revert it
            gem1, gem2 = self.swap_pair
            self.board.swap_gems(gem1, gem2)
            self.swap_pair = None
            self.state = "ANIMATING"
            self.next_state = "PLAYING"
        else:
            self.combo_multiplier = 0 # Reset combo when cascade finishes
            self.check_game_state()

    def check_game_state(self):
         # Check end game
        if not self.player.has_moves() or self.player.score >= TARGET_SCORE:
            self.state = "GAME_OVER"
        else:
             # Check for possible moves
            if not self.board.find_hint():
                self.state = "NO_MOVES"
                self.reshuffle_timer = pygame.time.get_ticks()
            else:
                self.state = "PLAYING" 

        if self.state == "PLAYING" and self.board.selected_gem is None:
             self.update_hints()
        
        elif self.state == "NO_MOVES":
            if pygame.time.get_ticks() - self.reshuffle_timer > 2000: # Wait 2 seconds
                self.board.reshuffle()
                self.state = "PLAYING"
                self.last_input_time = pygame.time.get_ticks() # Reset idle timer

    def update_hints(self):
         # Check idle time
         if pygame.time.get_ticks() - self.last_input_time > self.hint_timer:
             # Performance optimization: Don't recalculate if we already have hints showing
             if self.board.active_hints:
                 return

             if DEBUG_SHOW_ALL_HINTS:
                 all_hints = self.board.find_all_moves()
                 if all_hints:
                     self.board.set_hints(all_hints)
                 else:
                     self.state = "NO_MOVES"
                     self.reshuffle_timer = pygame.time.get_ticks()
             else:
                 hints = self.board.find_hint()
                 if hints:
                    self.board.set_hints([hints])
                 else:
                     self.state = "NO_MOVES"
                     self.reshuffle_timer = pygame.time.get_ticks()
        


    def draw(self):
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
        self.board = Board()
        self.player.reset()
        self.input_handler = InputHandler(self.board)
        self.state = "PLAYING"
        self.check_game_state()
