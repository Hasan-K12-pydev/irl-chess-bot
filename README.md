# ♟️ IRL Chess Companion (Pure Python)

A lightweight, zero-dependency Python chess bot built specifically for **Over-The-Board (IRL) play**. Set up your physical chessboard, choose the bot's Elo rating and your side (White or Black), and play turn-by-turn through a clean terminal prompt—no external libraries, chess engines, or cluttered ASCII boards required.

---

## ✨ Features

- **Zero External Dependencies:** Runs using only Python's built-in `random` module. No `pip install` or Stockfish downloads needed.
- **Adjustable Elo Scaling (400 – 2000):** Simulates varying skill levels from beginner to club-level tactician using Minimax search with Alpha-Beta pruning, piece-square positional tables, and controlled mistake rates.
- **White or Black Selection:** Play as White (you move first) or Black (the bot opens first so you can mirror its move on your physical board).
- **Distraction-Free IRL Flow:** Tells you the exact piece, starting square, destination square, and whether a capture occurred so you can keep your focus on your physical board.

---

## 🚀 Getting Started

### Prerequisites
- **Python 3.6+** installed on your computer.

### Installation & Running
1. Save the bot script as `irl_companion.py`.
2. Open your terminal or command prompt in the folder containing the file.
3. Run the script:
   ```bash
   python irl_companion.py
   ```

---

## 🎮 How to Play

1. **Set up your physical board** in the standard starting position.
2. **Configure the bot** when prompted:
   - Enter a target **Bot Elo** between `400` and `2000`.
   - Choose your color: `w` for White or `b` for Black.
3. **Enter moves in coordinate notation** (`start_square` + `end_square`):
   - `e2e4` — Moves the piece on `e2` to `e4`.
   - `g1f3` — Moves the Knight on `g1` to `f3`.
   - `quit` — Exits the game at any time.
4. **Mirror the bot's moves** on your physical board whenever it responds.

### Example Session
```text
=== IRL CHESS COMPANION ===
Bot Elo (400 - 2000): 1200
Your color (w/b): w

Set up your physical board! Enter moves like 'e2e4' (or 'quit').

1. Make your move IRL, then type it here: e2e4

2. BOT PLAYS: Pawn (e7) to e5
   -> Move this piece on your physical board.

1. Make your move IRL, then type it here: g1f3

2. BOT PLAYS: Knight (b8) to c6
   -> Move this piece on your physical board.
```

---

## ⚙️ Engine Rules & Limitations

To keep the engine fast in pure Python without external C++ libraries:
- **Included:** Full legal move validation, check/checkmate/stalemate detection, and automatic pawn promotion to a Queen.
- **Omitted:** Castling and *en passant* captures are not currently implemented.

---

## 📄 License

This project is free to use, modify, and distribute for personal or educational purposes.
