import random

PIECE_NAMES = {
    'P': 'Pawn', 'N': 'Knight', 'B': 'Bishop',
    'R': 'Rook', 'Q': 'Queen', 'K': 'King'
}
PIECE_VALS = {'P': 100, 'N': 320, 'B': 330, 'R': 500, 'Q': 900, 'K': 20000}
PST = {
    'P': [
        0,  0,  0,  0,  0,  0,  0,  0,
        50, 50, 50, 50, 50, 50, 50, 50,
        10, 10, 20, 30, 30, 20, 10, 10,
        5,  5, 10, 25, 25, 10,  5,  5,
        0,  0,  0, 20, 20,  0,  0,  0,
        5, -5,-10,  0,  0,-10, -5,  5,
        5, 10, 10,-20,-20, 10, 10,  5,
        0,  0,  0,  0,  0,  0,  0,  0
    ],
    'N': [
        -50,-40,-30,-30,-30,-30,-40,-50,
        -40,-20,  0,  0,  0,  0,-20,-40,
        -30,  0, 10, 15, 15, 10,  0,-30,
        -30,  5, 15, 20, 20, 15,  5,-30,
        -30,  0, 15, 20, 20, 15,  0,-30,
        -30,  5, 10, 15, 15, 10,  5,-30,
        -40,-20,  0,  5,  5,  0,-20,-40,
        -50,-40,-30,-30,-30,-30,-40,-50
    ]
}

class ChessEngine:
    def __init__(self):
        self.board = [
            ['r', 'n', 'b', 'q', 'k', 'b', 'n', 'r'],
            ['p', 'p', 'p', 'p', 'p', 'p', 'p', 'p'],
            ['.', '.', '.', '.', '.', '.', '.', '.'],
            ['.', '.', '.', '.', '.', '.', '.', '.'],
            ['.', '.', '.', '.', '.', '.', '.', '.'],
            ['.', '.', '.', '.', '.', '.', '.', '.'],
            ['P', 'P', 'P', 'P', 'P', 'P', 'P', 'P'],
            ['R', 'N', 'B', 'Q', 'K', 'B', 'N', 'R']
        ]
        self.turn = 'w'

    def is_white(self, p): return p.isupper()
    def is_black(self, p): return p.islower()
    def is_enemy(self, p, color): return self.is_black(p) if color == 'w' else self.is_white(p)
    def is_ally(self, p, color): return self.is_white(p) if color == 'w' else self.is_black(p)

    def get_pseudo_moves(self, color):
        moves = []
        for r in range(8):
            for c in range(8):
                p = self.board[r][c]
                if p == '.' or not self.is_ally(p, color):
                    continue
                pt = p.upper()
                if pt == 'P':
                    d = -1 if color == 'w' else 1
                    start_r = 6 if color == 'w' else 1
                    if 0 <= r + d < 8 and self.board[r + d][c] == '.':
                        moves.append(((r, c), (r + d, c)))
                        if r == start_r and self.board[r + 2 * d][c] == '.':
                            moves.append(((r, c), (r + 2 * d, c)))
                    for dc in [-1, 1]:
                        if 0 <= r + d < 8 and 0 <= c + dc < 8:
                            target = self.board[r + d][c + dc]
                            if target != '.' and self.is_enemy(target, color):
                                moves.append(((r, c), (r + d, c + dc)))
                elif pt == 'N':
                    for dr, dc in [(-2,-1),(-2,1),(-1,-2),(-1,2),(1,-2),(1,2),(2,-1),(2,1)]:
                        nr, nc = r + dr, c + dc
                        if 0 <= nr < 8 and 0 <= nc < 8 and not self.is_ally(self.board[nr][nc], color):
                            moves.append(((r, c), (nr, nc)))
                elif pt == 'K':
                    for dr in [-1, 0, 1]:
                        for dc in [-1, 0, 1]:
                            if dr == 0 and dc == 0: continue
                            nr, nc = r + dr, c + dc
                            if 0 <= nr < 8 and 0 <= nc < 8 and not self.is_ally(self.board[nr][nc], color):
                                moves.append(((r, c), (nr, nc)))
                elif pt in ['R', 'B', 'Q']:
                    dirs = []
                    if pt in ['R', 'Q']: dirs += [(-1,0),(1,0),(0,-1),(0,1)]
                    if pt in ['B', 'Q']: dirs += [(-1,-1),(-1,1),(1,-1),(1,1)]
                    for dr, dc in dirs:
                        nr, nc = r + dr, c + dc
                        while 0 <= nr < 8 and 0 <= nc < 8:
                            target = self.board[nr][nc]
                            if target == '.':
                                moves.append(((r, c), (nr, nc)))
                            elif self.is_enemy(target, color):
                                moves.append(((r, c), (nr, nc)))
                                break
                            else:
                                break
                            nr += dr
                            nc += dc
        return moves

    def make_move(self, move):
        (r1, c1), (r2, c2) = move
        captured = self.board[r2][c2]
        piece = self.board[r1][c1]
        self.board[r2][c2] = piece
        self.board[r1][c1] = '.'
        if piece == 'P' and r2 == 0: self.board[r2][c2] = 'Q'
        if piece == 'p' and r2 == 7: self.board[r2][c2] = 'q'
        self.turn = 'b' if self.turn == 'w' else 'w'
        return captured, piece

    def undo_move(self, move, captured, orig_piece):
        (r1, c1), (r2, c2) = move
        self.board[r1][c1] = orig_piece
        self.board[r2][c2] = captured
        self.turn = 'b' if self.turn == 'w' else 'w'

    def in_check(self, color):
        king = 'K' if color == 'w' else 'k'
        k_pos = None
        for r in range(8):
            for c in range(8):
                if self.board[r][c] == king:
                    k_pos = (r, c)
                    break
        if not k_pos: return True
        enemy = 'b' if color == 'w' else 'w'
        for _, end in self.get_pseudo_moves(enemy):
            if end == k_pos:
                return True
        return False

    def get_legal_moves(self, color):
        legal = []
        for m in self.get_pseudo_moves(color):
            cap, orig = self.make_move(m)
            if not self.in_check(color):
                legal.append(m)
            self.undo_move(m, cap, orig)
        return legal

    def evaluate(self):
        score = 0
        for r in range(8):
            for c in range(8):
                p = self.board[r][c]
                if p == '.': continue
                pt = p.upper()
                val = PIECE_VALS[pt]
                idx = r * 8 + c if self.is_white(p) else (7 - r) * 8 + c
                pos_bonus = PST.get(pt, [0]*64)[idx]
                if self.is_white(p):
                    score += (val + pos_bonus)
                else:
                    score -= (val + pos_bonus)
        return score

    def minimax(self, depth, alpha, beta, maximizing):
        color = 'w' if maximizing else 'b'
        moves = self.get_legal_moves(color)
        if depth == 0 or not moves:
            if not moves:
                if self.in_check(color):
                    return (-99999 if maximizing else 99999), None
                return 0, None
            return self.evaluate(), None

        random.shuffle(moves)
        best_move = moves[0]
        if maximizing:
            max_eval = -float('inf')
            for m in moves:
                cap, orig = self.make_move(m)
                ev, _ = self.minimax(depth - 1, alpha, beta, False)
                self.undo_move(m, cap, orig)
                if ev > max_eval:
                    max_eval = ev
                    best_move = m
                alpha = max(alpha, ev)
                if beta <= alpha: break
            return max_eval, best_move
        else:
            min_eval = float('inf')
            for m in moves:
                cap, orig = self.make_move(m)
                ev, _ = self.minimax(depth - 1, alpha, beta, True)
                self.undo_move(m, cap, orig)
                if ev < min_eval:
                    min_eval = ev
                    best_move = m
                beta = min(beta, ev)
                if beta <= alpha: break
            return min_eval, best_move

    def get_bot_move(self, elo):
        moves = self.get_legal_moves(self.turn)
        if not moves: return None
        if elo < 800:
            if random.random() < 0.65: return random.choice(moves)
            depth = 1
        elif elo < 1200:
            if random.random() < 0.30: return random.choice(moves)
            depth = 2
        elif elo < 1600:
            if random.random() < 0.10: return random.choice(moves)
            depth = 2
        else:
            depth = 3
        _, move = self.minimax(depth, -float('inf'), float('inf'), self.turn == 'w')
        return move

def coords_to_alg(r, c):
    return f"{chr(ord('a') + c)}{8 - r}"

def alg_to_coords(move_str):
    if len(move_str) != 4: return None
    c1, r1, c2, r2 = move_str[0], move_str[1], move_str[2], move_str[3]
    if c1 not in 'abcdefgh' or c2 not in 'abcdefgh': return None
    if r1 not in '12345678' or r2 not in '12345678': return None
    return ((8 - int(r1), ord(c1) - ord('a')), (8 - int(r2), ord(c2) - ord('a')))

def main():
    print("=== IRL CHESS COMPANION ===")
    while True:
        try:
            elo = int(input("Bot Elo (400 - 2000): "))
            if 400 <= elo <= 2000: break
        except ValueError:
            pass
        print("Enter a number between 400 and 2000.")

    while True:
        c = input("Your color (w/b): ").strip().lower()
        if c in ['w', 'white']: user_color = 'w'; break
        if c in ['b', 'black']: user_color = 'b'; break

    engine = ChessEngine()
    print("\nSet up your physical board! Enter moves like 'e2e4' (or 'quit').\n")

    while True:
        legal_moves = engine.get_legal_moves(engine.turn)
        if not legal_moves:
            if engine.in_check(engine.turn):
                winner = "Bot" if engine.turn == user_color else "You"
                print(f"\nCHECKMATE! {winner} won!")
            else:
                print("\nSTALEMATE! Draw.")
            break

        if engine.turn == user_color:
            if engine.in_check(user_color):
                print("! You are in CHECK !")
            while True:
                raw = input("1. Make your move IRL, then type it here: ").strip().lower()
                if raw == 'quit': return
                move = alg_to_coords(raw)
                if move and move in legal_moves:
                    engine.make_move(move)
                    break
                print("Illegal or invalid format. Use start+end square (e.g., e2e4).")
        else:
            bot_move = engine.get_bot_move(elo)
            p_char = engine.board[bot_move[0][0]][bot_move[0][1]].upper()
            p_name = PIECE_NAMES[p_char]
            captured = engine.board[bot_move[1][0]][bot_move[1][1]] != '.'
            engine.make_move(bot_move)
            start_sq = coords_to_alg(*bot_move[0])
            end_sq = coords_to_alg(*bot_move[1])
            action = "captures on" if captured else "to"
            print(f"\n2. BOT PLAYS: {p_name} ({start_sq}) {action} {end_sq}")
            print("   -> Move this piece on your physical board.\n")

if __name__ == "__main__":
    main()