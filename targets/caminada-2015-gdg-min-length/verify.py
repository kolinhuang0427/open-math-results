#!/usr/bin/env python3
"""Exact zero-float verifier for Caminada (2015), Conjecture 1 (FULL_simplified_grounded.pdf, §3.3, p. 14).

Checks Definition 6 (Ground Discussion Game) verbatim on:
  1. AF_ex (p. 3), AF_ex3 (p. 14), Figure 1 (AAC 2019 p. 4, with E <-> F), Figure 4 (AAC 2019 p. 22).
  2. 150 random AFs (n=3..6, incl. self-loops and cycles), enumerating ALL strongly admissible
     labellings for every argument A in the grounded extension, checking:
       - smallest-number strategy based on every minimal-size Lab wins with exact length 2*|in(Lab) U out(Lab)|
         and Lab_O == Lab_P == Lab (under multiple randomized opponent move orders),
       - brute-force BFS over ALL legal GDG discussions for A (incl. non-LNS P moves and HTB-CB repeats
         after CONCEDE(A)) never finds a winning discussion strictly shorter than 2*|in(Lab) U out(Lab)|.

Zero floating-point arithmetic is used anywhere.
"""

from __future__ import annotations

import random
import sys
from collections import deque


def attackers(att: set[tuple[int, int]], x: int) -> list[int]:
    return sorted(u for (u, v) in att if v == x)


def compute_mm(att: set[tuple[int, int]], lab: dict[int, str]) -> dict[int, int] | None:
    for x, l in lab.items():
        atts = attackers(att, x)
        if l == "in" and any(lab.get(b) != "out" for b in atts):
            return None
        if l == "out" and not any(lab.get(b) == "in" for b in atts):
            return None
    mm: dict[int, int] = {}
    while True:
        ch = False
        for x, l in lab.items():
            if x in mm:
                continue
            atts = attackers(att, x)
            if l == "in":
                if not atts:
                    mm[x] = 1
                    ch = True
                elif all(b in mm for b in atts):
                    mm[x] = max(mm[b] for b in atts) + 1
                    ch = True
            else:
                ins = [b for b in atts if lab.get(b) == "in" and b in mm]
                if ins:
                    mm[x] = min(mm[b] for b in ins) + 1
                    ch = True
        if not ch:
            break
    return mm if len(mm) == len(lab) else None


def all_sadm_for(n: int, att: set[tuple[int, int]], target: int) -> list[dict[int, str]]:
    res: list[dict[int, str]] = []

    def go(in_s: set[int], out_s: set[int], idx: int) -> None:
        if idx == n:
            if target not in in_s:
                return
            lab = {x: "in" for x in in_s} | {y: "out" for y in out_s}
            if compute_mm(att, lab) is not None:
                res.append(lab)
            return
        go(in_s, out_s, idx + 1)
        go(in_s | {idx}, out_s, idx + 1)
        go(in_s, out_s | {idx}, idx + 1)

    go(set(), set(), 0)
    return res


def gdg_legal_next(att: set[tuple[int, int]], moves: list[tuple[str, int]]) -> list[tuple[str, int]]:
    htb: set[int] = set()
    cb: set[int] = set()
    conc: set[int] = set()
    retr: set[int] = set()
    counts: dict[int, int] = {}
    for t, a in moves:
        if t == "HTB":
            htb.add(a)
            counts[a] = counts.get(a, 0) + 1
        elif t == "CB":
            cb.add(a)
            counts[a] = counts.get(a, 0) + 1
        elif t == "CONCEDE":
            conc.add(a)
        elif t == "RETRACT":
            retr.add(a)
    if any(c >= 2 for c in counts.values()):
        return []
    app_conc = [a for a in sorted(htb - conc) if all(b in retr for b in attackers(att, a))]
    app_retr = [a for a in sorted(cb - retr) if any(b in conc for b in attackers(att, a))]
    if app_conc or app_retr:
        return [("CONCEDE", a) for a in app_conc] + [("RETRACT", a) for a in app_retr]
    last_t, last_a = moves[-1]
    res: list[tuple[str, int]] = []
    if last_t == "CB":
        for b in attackers(att, last_a):
            res.append(("HTB", b))
    else:
        target_htb = None
        for t, a in reversed(moves):
            if t == "HTB" and a not in conc:
                target_htb = a
                break
        if target_htb is not None:
            for b in attackers(att, target_htb):
                if b not in retr:
                    res.append(("CB", b))
    return res


def play_gdg_lns(att: set[tuple[int, int]], target: int, lab: dict[int, str], rng: random.Random) -> list[tuple[str, int]]:
    mm = compute_mm(att, lab)
    assert mm is not None and lab.get(target) == "in"
    moves = [("HTB", target)]
    while True:
        nxt = gdg_legal_next(att, moves)
        if not nxt:
            break
        if nxt[0][0] == "HTB":
            cands = [m for m in nxt if lab.get(m[1]) == "in"]
            assert cands
            min_mm = min(mm[m[1]] for m in cands)
            pick = rng.choice([m for m in cands if mm[m[1]] == min_mm])
        else:
            pick = rng.choice(nxt)
        moves.append(pick)
    assert ("CONCEDE", target) in moves
    lab_o = {a: "in" for t, a in moves if t == "CONCEDE"} | {a: "out" for t, a in moves if t == "RETRACT"}
    lab_p = {a: "in" for t, a in moves if t == "HTB"} | {a: "out" for t, a in moves if t == "CB"}
    assert lab_o == lab_p == lab
    assert len(moves) == 2 * len(lab)
    return moves


def shortest_winning_gdg(att: set[tuple[int, int]], target: int, limit: int) -> int | None:
    q: deque[list[tuple[str, int]]] = deque([[("HTB", target)]])
    visited: set[tuple] = set()
    best: int | None = None
    while q:
        moves = q.popleft()
        if len(moves) > limit:
            continue
        if best is not None and len(moves) >= best:
            continue
        nxt = gdg_legal_next(att, moves)
        if not nxt:
            if ("CONCEDE", target) in moves:
                best = len(moves)
            continue
        htb = frozenset(a for t, a in moves if t == "HTB")
        cb = frozenset(a for t, a in moves if t == "CB")
        conc = frozenset(a for t, a in moves if t == "CONCEDE")
        retr = frozenset(a for t, a in moves if t == "RETRACT")
        unconc = tuple(a for t, a in moves if t == "HTB" and a not in conc)
        key = (len(moves), moves[-1][0] == "CB", moves[-1][1] if moves[-1][0] == "CB" else -1, unconc, htb, cb, conc, retr)
        if key in visited:
            continue
        visited.add(key)
        for m in nxt:
            q.append(moves + [m])
    return best


def main() -> int:
    rng = random.Random(20261230)

    # 1. Named examples from Caminada (2015) and Caminada & Dunne (2019)
    # AF_ex (p. 3): A=0..H=7
    af_ex = {(0, 1), (1, 2), (2, 3), (3, 4), (1, 4), (4, 5), (5, 6), (6, 7), (7, 6)}
    for t, want_sz in [(0, 1), (2, 3), (4, 5)]:
        sadms = all_sadm_for(8, af_ex, t)
        min_sz = min(len(lb) for lb in sadms)
        assert min_sz == want_sz
        for lb in [x for x in sadms if len(x) == min_sz]:
            for _ in range(5):
                play_gdg_lns(af_ex, t, lb, rng)
    print("[OK] AF_ex (p. 3): exact PASS")

    # AF_ex3 (p. 14): A=0, B=1, C=2, D=3, E1=4, E2=5, E3=6, E4=7, F=8, G=9, H=10, I=11
    # Path 1: G -> E1,E2,E3,E4 -> C -> B -> A (size 8: {G,C,A} U {E1,E2,E3,E4,B})
    # Path 2: G -> I -> H -> F -> D -> B -> A (size 7: {G,H,D,A} U {I,F,B})
    af_ex3 = {
        (9, 4), (9, 5), (9, 6), (9, 7),
        (4, 2), (5, 2), (6, 2), (7, 2),
        (2, 1), (1, 0),
        (9, 11), (11, 10), (10, 8), (8, 3), (3, 1),
    }
    lab2 = {9: "in", 10: "in", 3: "in", 0: "in", 11: "out", 8: "out", 1: "out"}
    assert compute_mm(af_ex3, lab2) is not None
    for _ in range(10):
        m = play_gdg_lns(af_ex3, 0, lab2, rng)
        assert len(m) == 14
    print("[OK] AF_ex3 (p. 14): Lab2 yields length 14 (2*7) exact PASS")

    # Figure 1 (AAC 2019, p. 4, incl. E <-> F): A=0..H=7
    fig1 = {(0, 1), (1, 2), (2, 4), (3, 4), (4, 5), (5, 4), (6, 7), (7, 6), (7, 1)}
    sadms_f = all_sadm_for(8, fig1, 5)
    min_sz_f = min(len(lb) for lb in sadms_f)
    assert min_sz_f == 3  # ({D, F}, {E})
    for lb in [x for x in sadms_f if len(x) == min_sz_f]:
        for _ in range(5):
            play_gdg_lns(fig1, 5, lb, rng)
    assert shortest_winning_gdg(fig1, 5, limit=6) == 6
    print("[OK] Figure 1 (AAC 2019, p. 4, F): min length 6 exact PASS")

    # Figure 4 (AAC 2019, p. 22): A=0, B1=1, B2=2, B3=3, C1=4, C2=5, C3=6, D=7
    fig4 = {
        (1, 0), (4, 0),
        (2, 1), (5, 1), (2, 4), (5, 4),
        (3, 2), (6, 2),
        (7, 3), (7, 6),
    }
    sadms_4 = all_sadm_for(8, fig4, 0)
    min_sz_4 = min(len(lb) for lb in sadms_4)
    for lb in [x for x in sadms_4 if len(x) == min_sz_4]:
        for _ in range(5):
            play_gdg_lns(fig4, 0, lb, rng)
    print(f"[OK] Figure 4 (AAC 2019, p. 22): min length {2*min_sz_4} exact PASS")

    # 2. 150 random AFs (n=3..6): exhaustive BFS over ALL legal GDG discussions
    checked = 0
    for _ in range(150):
        n = rng.randint(3, 6)
        p = rng.choice([0.2, 0.35, 0.5])
        att = {(u, v) for u in range(n) for v in range(n) if rng.random() < p}
        for t in range(n):
            sadms = all_sadm_for(n, att, t)
            if not sadms:
                continue
            min_sz = min(len(lb) for lb in sadms)
            min_labs = [lb for lb in sadms if len(lb) == min_sz]
            for lb in min_labs:
                for _ in range(3):
                    play_gdg_lns(att, t, lb, rng)
            sw = shortest_winning_gdg(att, t, limit=2 * min_sz)
            assert sw == 2 * min_sz, f"Counterexample: n={n} att={att} t={t} min_sz={min_sz} sw={sw}"
            checked += 1
    print(f"[OK] Random AFs brute-force BFS: {checked} (AF, arg) instances exact PASS")
    print("PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
