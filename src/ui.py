import pygame
from settings import *

class FloatingText:
    """
    Represents a temporary text popup that floats upwards and fades out.
    Used for showing scores (+30) at match locations.
    """
    def __init__(self, x, y, text, color):
        self.x = x
        self.y = y
        self.text = text
        self.color = color
        self.life = 60 # Lifetime in frames (approx 1 sec at 60 FPS)
        self.y_offset = 0
        
    def update(self):
        """Advances animation state (float up and decrease life)."""
        self.y_offset -= 1 # Moves pixel up
        self.life -= 1
        
    def is_alive(self):
        return self.life > 0

class UI:
    """
    Handles all Heads-Up Display (HUD) rendering.
    Draws Score, Moves, Game Over screen, and Score Popups.
    """
    def __init__(self):
        self.font = pygame.font.SysFont('Arial', 24)
        self.large_font = pygame.font.SysFont('Arial', 48)
        self.floating_texts = []

    def draw_text_with_outline(self, surface, text, font, color, center, outline_color=BLACK):
        """
        Helper to draw text with a contrasting outline for better visibility.
        Draws the text 8 times in a circle around the center to create the border.
        """
        # Draw outline
        for dx, dy in [(-1, -1), (-1, 1), (1, -1), (1, 1), (0, -1), (0, 1), (-1, 0), (1, 0)]:
            surf = font.render(text, True, outline_color)
            rect = surf.get_rect(center=(center[0] + dx * 2, center[1] + dy * 2))
            surface.blit(surf, rect)
            
        # Draw main text
        surf = font.render(text, True, color)
        rect = surf.get_rect(center=center)
        surface.blit(surf, rect)

    def draw_score(self, surface, score, moves):
        """Draws the HUD at the bottom of the screen."""
        y_pos = SCREEN_HEIGHT - 40
        
        score_text = self.font.render(f"Score: {score}", True, WHITE)
        moves_text = self.font.render(f"Moves: {moves}", True, WHITE)
        
        surface.blit(score_text, (20, y_pos))
        surface.blit(moves_text, (SCREEN_WIDTH - 150, y_pos))
        
        # Target score (Keep at top for reference)
        target_text = self.font.render(f"Target: {TARGET_SCORE}", True, YELLOW)
        surface.blit(target_text, (20, 20))

    def draw_game_over(self, surface, score, won):
        """Draws the Game Over overlay screen."""
        # Semi-transparent overlay
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(128)
        overlay.fill(BLACK)
        surface.blit(overlay, (0, 0))
        
        status = "YOU WIN!" if won else "GAME OVER"
        color = GREEN if won else RED
        
        text = self.large_font.render(status, True, color)
        score_text = self.font.render(f"Final Score: {score}", True, WHITE)
        restart_text = self.font.render("Press SPACE to Restart", True, GRAY)
        
        rect = text.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 - 50))
        score_rect = score_text.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 + 10))
        restart_rect = restart_text.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2 + 60))
        
        surface.blit(text, rect)
        surface.blit(score_text, score_rect)
        surface.blit(restart_text, restart_rect)

    def draw_message(self, surface, message, color=WHITE):
        """Draws a generic message (e.g., 'No Moves!')."""
        # Overlay
        overlay = pygame.Surface((SCREEN_WIDTH, SCREEN_HEIGHT))
        overlay.set_alpha(128)
        overlay.fill(BLACK)
        surface.blit(overlay, (0, 0))
        
        text = self.large_font.render(message, True, color)
        rect = text.get_rect(center=(SCREEN_WIDTH//2, SCREEN_HEIGHT//2))
        surface.blit(text, rect)

    def draw_combo(self, surface, multiplier):
        """Draws the Combo Multiplier text."""
        self.draw_text_with_outline(surface, f"COMBO x{multiplier}!", self.large_font, YELLOW, (SCREEN_WIDTH//2, 100))

    def add_floating_text(self, x, y, text, color=WHITE):
        """Spawns a new floating text object."""
        self.floating_texts.append(FloatingText(x, y, text, color))
        
    def update(self):
        """Updates all active floating texts."""
        for ft in self.floating_texts:
            ft.update()
        # Remove dead texts
        self.floating_texts = [ft for ft in self.floating_texts if ft.is_alive()]
        
    def draw_floating_texts(self, surface):
        """Draws all active floating texts with fading."""
        for ft in self.floating_texts:
            alpha = min(255, ft.life * 5)
            
            # For floating text, we need manual handling because of alpha
            # It's expensive to render outline every frame with alpha, but for a few texts it's fine
            center = (ft.x, ft.y + ft.y_offset)
            
            # Inverse color for outline (Black supports most bright colors)
            outline_color = BLACK 
            
            # Draw outline
            for dx, dy in [(-1, -1), (-1, 1), (1, -1), (1, 1)]: # Thinner outline for small text
                surf = self.font.render(ft.text, True, outline_color)
                surf.set_alpha(alpha)
                surface.blit(surf, (center[0] - surf.get_width()//2 + dx*2, center[1] - surf.get_height()//2 + dy*2))
            
            # Draw main text
            text_surf = self.font.render(ft.text, True, ft.color)
            text_surf.set_alpha(alpha)
            surface.blit(text_surf, (center[0] - text_surf.get_width()//2, center[1] - text_surf.get_height()//2))
