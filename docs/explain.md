# 🚀 Space Blaster Game — File Structure Overview

## 🟩 1️⃣ `main.py` — The Entry Point of the Game
This is the starting file you run (`python main.py`).  
It initializes Pygame, creates the game window, sets the title, and starts the main game loop.

**Responsibilities:**
- Imports and uses the `Game` class from `game.py`
- Opens and closes the game window
- Handles “Quit” and “Restart” keys
- Delegates all game logic and drawing to the `Game` class

> 🧠 Think of it like the **manager** that just starts and monitors the game.

---

## 🟦 2️⃣ `game.py` — The Core Game Logic
This is the **heart of the game**.  
Contains the `Game` class, which brings together the player, enemies, and boss.

**Responsibilities:**
- Manages game states (`game_over`, `game_won`, `level`, `score`, etc.)
- Handles time countdown and level progression
- Detects collisions between player, enemies, and boss
- Updates and draws all objects on the screen
- Resets the game and saves high scores
- Draws “Game Over” and “Game Won” screens

> 🎬 Think of it as the **game director** that controls all moving parts.

---

## 🟨 3️⃣ `player.py` — Player Logic
Defines the `Player` class.

**Responsibilities:**
- Handles player movement (left/right)
- Shoots bullets and updates their positions
- Draws the player and bullets on screen
- Manages invincibility blinking after being hit
- Tracks player’s position, speed, bullets, and invincibility state

> 🚀 Think of it as the **spaceship** code — all behavior related to the player.

---

## 🟥 4️⃣ `enemy.py` — Enemy Management
Defines an `EnemyManager` class.

**Responsibilities:**
- Spawns enemies at random positions
- Moves enemies downward
- Removes enemies that go off-screen
- Draws enemies on the screen
- Keeps a list of active enemies

> 💀 Think of it as the **enemy spawner** and **enemy controller**.

---

## 🟪 5️⃣ `boss.py` — Boss Behavior
Defines the `Boss` class.

**Responsibilities:**
- Handles boss appearance after certain score/level
- Moves the boss side to side
- Manages boss health and HP bar
- Draws the boss and its health bar

> 👑 Think of it as the **final boss controller**.

---

## ⚪ 6️⃣ `utils.py` — Helper Tools and Shared Data
Contains shared constants and utility functions used by all files.

**Includes:**
- Colors and fonts
- Text drawing helper (`draw_text()`)
- High score load/save functions

> 🧩 Keeps the main files cleaner and avoids duplication.

---

# 🧱 Summary
|-------------|------------------|---------------------------------------|
| File        | Role             |              Description              |
|-------------|------------------|---------------------------------------|
| `main.py`   | Manager          | Starts the game, handles quit/restart |
| `game.py`   | Game Director    | Controls all gameplay logic           |
| `player.py` | Player           | Handles player actions and bullets    |
| `enemy.py`  | Enemy Controller | Spawns and manages enemies            |
| `boss.py`   | Boss             | Controls the boss behavior            |
| `utils.py`  | Helper           | Provides shared functions/constants   |
|-------------|------------------|---------------------------------------|