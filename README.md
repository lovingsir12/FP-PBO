# 💎 Gem Match!

**Gem Match!** is a polished, feature-rich Match-3 puzzle game built with Python and Pygame. It demonstrates Object-Oriented Programming (OOP) principles with a robust game engine, state management, and particle-like effects.

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python)
![Pygame](https://img.shields.io/badge/Pygame-2.x-green?style=for-the-badge&logo=python)

## ✨ Features

*   **Classic Match-3 Gameplay**: Swap adjacent gems to form lines of 3 or more.
*   **Dynamic Combo System**:
    *   Chain reactions increment a **Combo Multiplier**.
    *   "COMBO xN!" visuals pop up for satisfying cascades.
*   **💣 Super Gems**:
    *   **Create**: Match **4 gems** (Line or 2x2 Square) to spawn a **Super Gem** (Star).
    *   **Effect**: Matching a Super Gem clears its entire **ROW and COLUMN**.
*   **🎇 MEGA EXPLOSION**:
    *   **Ultimate Move**: Swap **ANY TWO** Super Gems together.
    *   **Result**: A massive **3x3 Area Explosion** that clears the board and awards huge points!
*   **Polished UI**:
    *   Floating score popups (+100, +200!) at the exact match location.
    *   Smooth animations for falling and swapping gems.
    *   High-contrast text and clean HUD.

## 🚀 Installation & How to Run

1.  **Clone the Repository**:
    ```bash
    git clone https://github.com/lovingsir12/FP-PBO.git
    cd FP-PBO
    ```

2.  **Install Dependencies**:
    Requires [Python](https://www.python.org/) and `pygame`.
    ```bash
    pip install pygame
    ```

3.  **Run the Game**:
    ```bash
    python main.py
    ```

## 🎮 Controls

*   **Mouse Left Click**: Select a gem.
*   **Mouse Left Click (Adjacent Gem)**: Swap the selected gem with the target.
*   **Objective**: Reach the target score before running out of moves!

## 📂 Project Structure

*   `main.py`: Entry point.
*   `src/game_engine.py`: Central state machine and game loop.
*   `src/board.py`: Grid logic, match detection (BFS/FloodFill), and gravity.
*   `src/gem.py`: Gem classes (Normal, Special) and rendering.
*   `src/ui.py`: HUD overlay, floating text system.
*   `src/player.py`: Score and move tracking.
*   `src/settings.py`: Configuration constants.

## 👨‍💻 Credits

Final Project - Object Oriented Programming (FP PBO).
Developed by **lovin/lovingsir12**.
