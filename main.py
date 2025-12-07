"""
Gem Match! - Main Entry Point
Sets up the python path and initializes the Game Engine.
"""
import sys
import os

# Add local src directory to path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from game_engine import GameEngine

if __name__ == "__main__":
    game = GameEngine()
    game.run()
