import pygame

# Screen settings
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
FPS = 60

# Colors
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (200, 200, 200)
DARK_GRAY = (50, 50, 50)
RED = (255, 0, 0)
GREEN = (0, 255, 0)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
CYAN = (0, 255, 255)
MAGENTA = (255, 0, 255)
ORANGE = (255, 165, 0)

# Board settings
BOARD_WIDTH = 8
BOARD_HEIGHT = 8
GEM_SIZE = 64
BOARD_OFFSET_X = (SCREEN_WIDTH - (BOARD_WIDTH * GEM_SIZE)) // 2
BOARD_OFFSET_Y = (SCREEN_HEIGHT - (BOARD_HEIGHT * GEM_SIZE)) // 2

# Game settings
GEM_TYPES = [
    'red', 'green', 'blue', 'yellow', 'cyan', 'magenta', 'orange'
]
GEM_COLORS = {
    'red': RED,
    'green': GREEN,
    'blue': BLUE,
    'yellow': YELLOW,
    'cyan': CYAN,
    'magenta': MAGENTA,
    'orange': ORANGE
}

# Animation speeds
ANIMATION_SPEED = 10  # Pixels per frame
SWAP_SPEED = 5
DROP_SPEED = 15

# Gameplay settings
MATCH_MIN_LENGTH = 3
INITIAL_MOVES = 20
TARGET_SCORE = 1000

# Debug settings
DEBUG_SHOW_ALL_HINTS = False
