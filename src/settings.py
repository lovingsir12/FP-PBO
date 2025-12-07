"""
Global configuration file for the Game.
Contains screen dimensions, colors, game rules, and timing constants.
"""
import pygame

# --- Screen Settings ---
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 700
FPS = 60

# --- Colors (RGB) ---
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GRAY = (128, 128, 128)
DARK_GRAY = (50, 50, 50)
RED = (255, 50, 50)
GREEN = (50, 255, 50)
BLUE = (50, 50, 255)
YELLOW = (255, 255, 0)
CYAN = (0, 255, 255)
MAGENTA = (255, 0, 255)
ORANGE = (255, 165, 0)

# --- Game Constants ---
BOARD_WIDTH = 8
BOARD_HEIGHT = 8
GEM_SIZE = 64 # Size of each gem in pixels

# UI Offsets to center the board
BOARD_OFFSET_X = (SCREEN_WIDTH - (BOARD_WIDTH * GEM_SIZE)) // 2
BOARD_OFFSET_Y = (SCREEN_HEIGHT - (BOARD_HEIGHT * GEM_SIZE)) // 2 - 10 

ANIMATION_SPEED = 8 # Moving horizontally
DROP_SPEED = 12    # Falling vertically

GEM_TYPES = ['red', 'green', 'blue', 'yellow', 'purple', 'orange']
GEM_COLORS = {
    'red': RED,
    'green': GREEN,
    'blue': BLUE,
    'yellow': YELLOW,
    'purple': MAGENTA,
    'orange': ORANGE
}

# --- Gameplay Rules ---
INITIAL_MOVES = 20
TARGET_SCORE = 2000

# --- Debug Flags ---
DEBUG_SHOW_ALL_HINTS = False
