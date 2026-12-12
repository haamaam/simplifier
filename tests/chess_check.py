# Checks the chess claims in course files with python-chess (pip install chess):
#   line   every solution move is legal; 'alt' moves are legal at their ply
#   mate   n <= 2: the side to move really forces mate in n, and the sol line ends in mate
#   reach  / clear: 'max' is the true minimum (breadth-first search; enemy pieces never move,
#          squares they attack are forbidden when 'avoid' is set)
#   chessq / info boards: the position is a legal one (kingless drill boards are allowed)
# Usage: python tests/chess_check.py courses/satranc.json
import sys, json, chess
from collections import deque

def forced(b, n):
    for m in list(b.legal_moves):
        b.push(m); ok = mates(b, n); b.pop()
        if ok: return True
    return False
def mates(b, n):
    if b.is_checkmate(): return True
    if n <= 1 or b.is_game_over(): return False
    for r in list(b.legal_moves):
        b.push(r); ok = forced(b, n - 1); b.pop()
        if not ok: return False
    return True
def mating_moves(b, n):
    out = []
    for m in list(b.legal_moves):
        b.push(m); ok = mates(b, n); b.pop()
        if ok: out.append(m.uci())
    return out

def drill_min(fen, s):
    """fewest own moves to reach the target / clear the enemy pieces; the enemy never moves"""
    b0 = chess.Board(fen); me = b0.turn
    target = chess.parse_square(s['target']) if s.get('target') else None
    def key(b): return b.board_fen()
    def danger(b):
        bad = set()
        if not s.get('avoid'): return bad
        for sq, p in b.piece_map().items():
            if p.color != me: bad |= set(b.attacks(sq))
        return {q for q in bad if not (b.piece_at(q) and b.piece_at(q).color != me)}
    def done(b):
        if target is not None: return b.piece_at(target) is not None and b.piece_at(target).color == me
        return not any(p.color != me for p in b.piece_map().values())
    seen = {key(b0)}; q = deque([(b0, 0, [])])
    while q:
        b, d, path = q.popleft()
        if d > 12: break
        bad = danger(b)
        for m in list(b.pseudo_legal_moves):
            if m.to_square in bad: continue
            c = b.copy(stack=False); c.push(m); c.turn = me; c.ep_square = None
            if done(c): return d + 1, path + [m.uci()]
            k = key(c)
            if k not in seen: seen.add(k); q.append((c, d + 1, path + [m.uci()]))
    return None, None

errs = 0
def bad(where, msg):
    global errs; errs += 1; print('HATA', where, msg)
course = json.load(open(sys.argv[1], encoding='utf-8'))
for u in course['units']:
    for l in u['lessons']:
        for i, s in enumerate(l['steps']):
            where = f"{l['id']} #{i+1} ({s['t']})"
            if 'fen' not in s: continue
            b = chess.Board(s['fen'])
            kingless = not b.king(chess.WHITE) and not b.king(chess.BLACK)
            if not kingless and not b.is_valid(): bad(where, f'geçersiz konum: {b.status()!r}')
            if s['t'] != 'chess': continue
            goal = s.get('goal', 'line')
            if goal in ('reach', 'clear'):
                m, path = drill_min(s['fen'], s)
                if m is None or not s.get('max') or not (m <= s['max'] <= m + 1): bad(where, f'en kısa çözüm {m} hamle ({path}), max={s.get("max")} (max en kısa ya da bir fazlası olmalı)')
                else: print('ok  ', where, f'en kısa {m}: {" ".join(path)}')
                if path and len(s.get('sol', [])) > s.get('max', 0): bad(where, 'sol max hamleden uzun')
                if not s.get('sol'): bad(where, f'sol yok; öneri: {path}')
                continue
            if goal == 'mate' and s.get('n', 1) <= 2:
                n = s.get('n', 1); mm = mating_moves(b, n)
                if not mm: bad(where, f'{n} hamlede zorunlu mat yok')
                else: print('ok  ', where, f'mat-{n} ilk hamleleri: {mm}')
            for k, u_ in enumerate(s.get('sol', [])):
                mv = chess.Move.from_uci(u_ if len(u_) == 4 or b.piece_at(chess.parse_square(u_[:2])) else u_)
                if mv not in b.legal_moves:
                    # promotions are written without the piece letter; queen is implied
                    mq = chess.Move.from_uci(u_ + 'q')
                    if mq in b.legal_moves: mv = mq
                    else: bad(where, f'{k+1}. hamle {u_} yasal değil'); break
                for a in (s.get('alt') or {}).get(str(k), []):
                    if chess.Move.from_uci(a) not in b.legal_moves: bad(where, f'alternatif {a} yasal değil')
                b.push(mv)
            else:
                if goal == 'mate' and s.get('n', 1) <= 2 and not b.is_checkmate(): bad(where, 'sol satırı matla bitmiyor')
                if goal == 'line': print('ok  ', where, ' '.join(s['sol']), '→', 'mat' if b.is_checkmate() else 'şah' if b.is_check() else '')
print('HATA YOK' if not errs else f'{errs} hata'); sys.exit(1 if errs else 0)
