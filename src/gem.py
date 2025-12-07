import pygame
from settings import *

class Gem(pygame.sprite.Sprite):
    def __init__(self, x, y, color):
        super().__init__()
        self.grid_x = x
        self.grid_y = y
        self.color_name = color
        self.color = GEM_COLORS[color]
        
        # Position in pixels
        self.rect = pygame.Rect(
            BOARD_OFFSET_X + x * GEM_SIZE,
            BOARD_OFFSET_Y + y * GEM_SIZE,
            GEM_SIZE,
            GEM_SIZE
        )
        self.target_x = self.rect.x
        self.target_y = self.rect.y
        self.is_moving = False

    def update(self):
        # Smooth movement
        if self.rect.x != self.target_x:
            if self.rect.x < self.target_x:
                self.rect.x = min(self.rect.x + ANIMATION_SPEED, self.target_x)
            else:
                self.rect.x = max(self.rect.x - ANIMATION_SPEED, self.target_x)
                
        if self.rect.y != self.target_y:
            if self.rect.y < self.target_y:
                self.rect.y = min(self.rect.y + DROP_SPEED, self.target_y)
            else:
                self.rect.y = max(self.rect.y - DROP_SPEED, self.target_y)

        self.is_moving = (self.rect.x != self.target_x or self.rect.y != self.target_y)

    def draw(self, surface):
        # Draw gem background (circle or rect)
        center_x = self.rect.x + GEM_SIZE // 2
        center_y = self.rect.y + GEM_SIZE // 2
        radius = (GEM_SIZE // 2) - 4
        
        pygame.draw.circle(surface, self.color, (center_x, center_y), radius)
        # Add a shine/highlight for 3D effect
        pygame.draw.circle(surface, WHITE, (center_x - radius//3, center_y - radius//3), radius//4)

    def set_target(self, grid_x, grid_y):
        self.grid_x = grid_x
        self.grid_y = grid_y
        self.target_x = BOARD_OFFSET_X + grid_x * GEM_SIZE
        self.target_y = BOARD_OFFSET_Y + grid_y * GEM_SIZE

    def destroy(self):
        pass

class NormalGem(Gem):
    def __init__(self, x, y, color):
        super().__init__(x, y, color)
        self.type = 'normal'

class SpecialGem(Gem):
    def __init__(self, x, y, color, special_type):
        super().__init__(x, y, color)
        self.type = 'special'
        self.special_type = special_type
        
    def draw(self, surface):
        super().draw(surface)
        # Add special indicator (e.g., ring or star)
        center_x = self.rect.x + GEM_SIZE // 2
        center_y = self.rect.y + GEM_SIZE // 2
        radius = (GEM_SIZE // 2) - 2
        pygame.draw.circle(surface, WHITE, (center_x, center_y), radius, 2)
