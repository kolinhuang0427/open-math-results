"""Independent pure-integer zero-float verifier for targets/mprj-1606.05837-weighted-plurality-weak-fdrp.

Written directly from PROOF.md and arXiv:1606.05837v1 (plurality.TEAC_new.tex, f_star.tex)
BEFORE reading finder's verify.py. Zero floats, zero `/`, pure stdlib int.
"""

import ast
from collections import deque
import itertools

NAMES = "abcd"
S_HAT = (0, 1, 2, 3)
W = (1, 2, 3)
# Preference orders: rank[i][c] = smaller is better
PREFS = [
    (0, 3, 2, 1),  # v1: a > d > c > b
    (1, 2, 3, 0),  # v2: b > c > d > a
    (0, 1, 2, 3),  # v3: a > b > c > d
]
RANK = [{c: r for r, c in enumerate(p)} for p in PREFS]


def scores_and_winner(prof):
    s = list(S_HAT)
    for i, c in enumerate(prof):
        s[c] += W[i]
    best_c = 0
    for c in range(1, 4):
        if s[c] > s[best_c]:  # strict > keeps smaller index => a > b > c > d tie-break!
            best_c = c
    return tuple(s), best_c


def direct_replies(prof):
    _, cur_w = scores_and_winner(prof)
    out = []
    for i in range(3):
        for x in range(4):
            if x == prof[i]:
                continue
            nxt = prof[:i] + (x,) + prof[i + 1:]
            _, nw = scores_and_winner(nxt)
            if nw == x and RANK[i][x] < RANK[i][cur_w]:
                out.append((i, x, nxt))
    return out


def better_replies(prof):
    _, cur_w = scores_and_winner(prof)
    out = []
    for i in range(3):
        for x in range(4):
            if x == prof[i]:
                continue
            nxt = prof[:i] + (x,) + prof[i + 1:]
            _, nw = scores_and_winner(nxt)
            if RANK[i][nw] < RANK[i][cur_w]:
                out.append((i, x, nxt))
    return out


def main():
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=__file__)
    for node in ast.walk(tree):
        assert not (isinstance(node, ast.Constant) and isinstance(node.value, float))
        assert not isinstance(node, ast.Div)

    # 1. Cross-check winner() against all 12 profiles labeled in f_star.tex L20-31!
    f_star_labels = {
        (2, 2, 3): 3, (2, 2, 1): 2, (2, 2, 0): 2,
        (3, 2, 3): 3, (3, 2, 1): 1, (3, 2, 0): 2,
        (2, 1, 3): 3, (2, 1, 1): 1, (2, 1, 0): 0,
        (3, 1, 3): 3, (3, 1, 1): 1, (3, 1, 0): 3,
    }
    for prof, exp_w in f_star_labels.items():
        _, got_w = scores_and_winner(prof)
        assert got_w == exp_w, f"f_star mismatch on {prof}: {got_w} != {exp_w}"
    print("OK 12/12 profiles match f_star.tex L20-31 verbatim")

    # 2. Truthful profile check
    start = tuple(p[0] for p in PREFS)
    assert start == (0, 1, 0)  # (a, b, a)

    # 3. Direct-reply closure R from truthful start
    R = {start}
    q = deque([start])
    adj = {}
    while q:
        u = q.popleft()
        reps = direct_replies(u)
        adj[u] = [nxt for _, _, nxt in reps]
        for _, _, nxt in reps:
            if nxt not in R:
                R.add(nxt)
                q.append(nxt)
    assert len(R) == 13, f"|R|={len(R)}"
    for u in R:
        assert len(adj[u]) >= 1, f"Dead end in R: {u}"
        assert all(v in R for v in adj[u])
    # Single forced step from (a,b,a) -> (a,d,a)
    assert adj[start] == [(0, 3, 0)]

    # 4. Check R \ {start} is a single 12-state strongly connected component
    sink = R - {start}
    assert len(sink) == 12
    for s in sink:
        vis = {s}
        dq = deque([s])
        while dq:
            u = dq.popleft()
            for v in adj[u]:
                if v not in vis:
                    vis.add(v)
                    dq.append(v)
        assert vis == sink, f"Not strongly connected from {s}: {len(vis)}"
    print("OK R (13 states), forced step (a,b,a)->(a,d,a), 12-state sink SCC, 0 equilibria in R")

    # 5. Exact check of all 13 rows in PROOF.md L42-105
    expected_rows = [
        ((0, 1, 0), (4, 3, 2, 3), 0, {(1, 3)}),
        ((0, 2, 0), (4, 1, 4, 3), 0, {(1, 3)}),
        ((0, 3, 0), (4, 1, 2, 5), 3, {(2, 2)}),
        ((0, 3, 2), (1, 1, 5, 5), 2, {(0, 3)}),
        ((3, 3, 2), (0, 1, 5, 6), 3, {(1, 2)}),
        ((3, 2, 2), (0, 1, 7, 4), 2, {(2, 1)}),
        ((3, 2, 1), (0, 4, 4, 4), 1, {(0, 2)}),
        ((2, 2, 1), (0, 4, 5, 3), 2, {(1, 1)}),
        ((2, 1, 1), (0, 6, 3, 3), 1, {(2, 0)}),
        ((2, 1, 0), (3, 3, 3, 3), 0, {(1, 2), (1, 3)}),
        ((2, 2, 0), (3, 1, 5, 3), 2, {(0, 0)}),
        ((2, 3, 0), (3, 1, 3, 5), 3, {(1, 2), (2, 2)}),
        ((2, 3, 2), (0, 1, 6, 5), 2, {(0, 3)}),
    ]
    assert {row[0] for row in expected_rows} == R
    for prof, exp_s, exp_w, exp_moves in expected_rows:
        s, w = scores_and_winner(prof)
        assert (s, w) == (exp_s, exp_w), f"Row mismatch on {prof}"
        got_moves = {(i, x) for i, x, _ in direct_replies(prof)}
        assert got_moves == exp_moves, f"Moves mismatch on {prof}: {got_moves} != {exp_moves}"
    print("OK all 13/13 PROOF.md table rows match scores, winner, and exact direct replies")

    # 6. Check PROOF.md L112 facts across all 64 states
    all_profs = list(itertools.product(range(4), repeat=3))
    pure_nes = {p for p in all_profs if len(better_replies(p)) == 0}
    assert (3, 1, 1) in pure_nes
    # Reverse BFS on direct replies from pure NEs
    rev_dr = {p: [] for p in all_profs}
    for p in all_profs:
        for _, _, nxt in direct_replies(p):
            rev_dr[nxt].append(p)
    can_reach_ne = set(pure_nes)
    dq = deque(pure_nes)
    while dq:
        u = dq.popleft()
        for prev in rev_dr[u]:
            if prev not in can_reach_ne:
                can_reach_ne.add(prev)
                dq.append(prev)
    assert len(all_profs) - len(can_reach_ne) == 43
    # Indirect better-reply reachability from start
    br_vis = {start}
    dq = deque([start])
    while dq:
        u = dq.popleft()
        for _, _, nxt in better_replies(u):
            if nxt not in br_vis:
                br_vis.add(nxt)
                dq.append(nxt)
    assert len(br_vis) == 23 and (3, 1, 1) in br_vis
    print("OK PROOF.md L112 facts: 43/64 cannot reach pure NE by direct replies; better-reply reach=23 incl. (d,b,b)")

    # 7. Independent check of the s_hat = (0,0,0,0) Corollary (n=15, w'=(2,4,6,1^12))
    w15 = (2, 4, 6) + (1,) * 12
    prefs15 = PREFS + [(1, 0, 2, 3)] * 2 + [(2, 0, 1, 3)] * 4 + [(3, 0, 1, 2)] * 6
    rank15 = [{c: r for r, c in enumerate(p)} for p in prefs15]
    dummy_votes = (1,) * 2 + (2,) * 4 + (3,) * 6
    truth15 = tuple(p[0] for p in prefs15)
    assert truth15 == start + dummy_votes

    def winner15(prof):
        sc = [0, 0, 0, 0]
        for i, c in enumerate(prof):
            sc[c] += w15[i]
        bc = 0
        for c in range(1, 4):
            if sc[c] > sc[bc]:
                bc = c
        return tuple(sc), bc

    R15 = {a + dummy_votes for a in R}
    tied_max_profiles = set()
    for a in R:
        p15 = a + dummy_votes
        sc15, w_cur = winner15(p15)
        sc3, w3 = scores_and_winner(a)
        assert sc15 == tuple(2 * x for x in sc3) and w_cur == w3
        mx = max(sc15)
        if sc15.count(mx) >= 2:
            tied_max_profiles.add(a)
        dr15 = set()
        for i in range(15):
            for x in range(4):
                if x == p15[i]:
                    continue
                np15 = p15[:i] + (x,) + p15[i + 1:]
                _, nw = winner15(np15)
                if rank15[i][nw] < rank15[i][w_cur]:
                    if i >= 3:
                        raise AssertionError(f"Unit voter {i} has improving move (x={x}) at {a}!")
                    if nw == x:
                        dr15.add((i, x, np15))
        assert len(dr15) >= 1
        assert all(np15 in R15 for _, _, np15 in dr15)
        # Verify exact match to 3-voter direct replies
        dr3 = {(i, x, np3 + dummy_votes) for i, x, np3 in direct_replies(a)}
        assert dr15 == dr3
    assert tied_max_profiles == {(0, 2, 0), (0, 3, 2), (3, 2, 1), (2, 1, 0)}
    print("OK s_hat=0 Corollary (n=15, w'=(2,4,6,1^12)): 0 direct/indirect moves for all 12 unit voters, R' closed, 4 tied profiles exact")

    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
