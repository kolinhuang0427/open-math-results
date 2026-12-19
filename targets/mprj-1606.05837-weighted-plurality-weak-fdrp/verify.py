"""Exact pure-integer zero-float verifier for targets/mprj-1606.05837-weighted-plurality-weak-fdrp."""

from collections import deque

# Candidates: 0=a, 1=b, 2=c, 3=d; lexicographic tie-breaking favors smaller index (a > b > c > d).
NAMES = ("a", "b", "c", "d")
S0 = (0, 1, 2, 3)
WEIGHTS = (1, 2, 3)
ORDERS = (
    (0, 3, 2, 1),  # v1: a > d > c > b
    (1, 2, 3, 0),  # v2: b > c > d > a
    (0, 1, 2, 3),  # v3: a > b > c > d
)
RANKS = tuple(tuple(order.index(c) for c in range(4)) for order in ORDERS)
TRUTHFUL = tuple(order[0] for order in ORDERS)

EXPECTED_R = {
    (0, 1, 0): ((1, 3, (0, 3, 0)),),
    (0, 2, 0): ((1, 3, (0, 3, 0)),),
    (0, 3, 0): ((2, 2, (0, 3, 2)),),
    (0, 3, 2): ((0, 3, (3, 3, 2)),),
    (3, 3, 2): ((1, 2, (3, 2, 2)),),
    (3, 2, 2): ((2, 1, (3, 2, 1)),),
    (3, 2, 1): ((0, 2, (2, 2, 1)),),
    (2, 2, 1): ((1, 1, (2, 1, 1)),),
    (2, 1, 1): ((2, 0, (2, 1, 0)),),
    (2, 1, 0): ((1, 2, (2, 2, 0)), (1, 3, (2, 3, 0))),
    (2, 2, 0): ((0, 0, (0, 2, 0)),),
    (2, 3, 0): ((1, 2, (2, 2, 0)), (2, 2, (2, 3, 2))),
    (2, 3, 2): ((0, 3, (3, 3, 2)),),
}


def scores_of(profile):
    sc = list(S0)
    for i, c in enumerate(profile):
        sc[c] += WEIGHTS[i]
    return tuple(sc)


def winner_of(profile):
    sc = scores_of(profile)
    best_c = 0
    best_s = sc[0]
    for c in range(1, 4):
        if sc[c] > best_s:
            best_s = sc[c]
            best_c = c
    return best_c


def outgoing_moves(profile, direct_only):
    cw = winner_of(profile)
    moves = []
    for i in range(3):
        ri = RANKS[i]
        cur_rank = ri[cw]
        for b in range(4):
            if b == profile[i]:
                continue
            nxt = profile[:i] + (b,) + profile[i + 1 :]
            nw = winner_of(nxt)
            if ri[nw] < cur_rank:
                if (not direct_only) or (nw == b):
                    moves.append((i, b, nxt))
    return moves


def is_pure_ne(profile):
    return len(outgoing_moves(profile, direct_only=False)) == 0


def reachable(start, direct_only):
    seen = {start}
    q = deque([start])
    while q:
        u = q.popleft()
        for _, _, v in outgoing_moves(u, direct_only=direct_only):
            if v not in seen:
                seen.add(v)
                q.append(v)
    return seen


def main():
    # 1. Confirm tie-breaking convention matches f_star.tex: (c, b, a) -> scores (3,3,3,3) -> winner a (0).
    assert scores_of((2, 1, 0)) == (3, 3, 3, 3)
    assert winner_of((2, 1, 0)) == 0

    # 2. Confirm truthful start is (a, b, a) = (0, 1, 0).
    assert TRUTHFUL == (0, 1, 0)

    # 3. Verify every profile in EXPECTED_R and every single outgoing direct reply.
    for u, expected_outs in EXPECTED_R.items():
        actual_outs = tuple(sorted(outgoing_moves(u, direct_only=True)))
        assert actual_outs == tuple(sorted(expected_outs)), (u, actual_outs, expected_outs)
        assert len(actual_outs) >= 1
        assert not is_pure_ne(u)
        for _, b, v in actual_outs:
            assert v in EXPECTED_R
            assert winner_of(v) == b

    # 4. Verify exact BFS closure from truthful profile equals EXPECTED_R (13 states, 0 NEs).
    reach_direct = reachable(TRUTHFUL, direct_only=True)
    assert reach_direct == set(EXPECTED_R.keys())
    assert all(not is_pure_ne(u) for u in reach_direct)

    # 5. Verify the 12 profiles R \ {(0,1,0)} form a single strongly connected sink component.
    sink = set(EXPECTED_R.keys()) - {TRUTHFUL}
    assert len(sink) == 12
    for u in sink:
        assert reachable(u, direct_only=True) == sink

    # 6. Verify global statistics over all 64 profiles and weak-FIP remark.
    all_profiles = [(a, b, c) for a in range(4) for b in range(4) for c in range(4)]
    assert len(all_profiles) == 64
    dead_states = [u for u in all_profiles if all(not is_pure_ne(v) for v in reachable(u, direct_only=True))]
    assert len(dead_states) == 43
    assert TRUTHFUL in dead_states

    reach_all = reachable(TRUTHFUL, direct_only=False)
    nes_all = sorted(u for u in reach_all if is_pure_ne(u))
    assert len(reach_all) == 23
    assert nes_all == [(3, 1, 1)]

    # 7. Also double-check direct reply == indirect reply NE equivalence on all 64 profiles.
    for u in all_profiles:
        assert is_pure_ne(u) == (len(outgoing_moves(u, direct_only=True)) == 0)

    # 8. Verify Corollary (zero fixed voters, s_hat = (0,0,0,0), n = 15, w = (2,4,6, 1^12)).
    w15 = (2, 4, 6) + (1,) * 12
    orders15 = ORDERS + ((1, 0, 2, 3),) * 2 + ((2, 0, 1, 3),) * 4 + ((3, 0, 1, 2),) * 6
    ranks15 = tuple(tuple(o.index(c) for c in range(4)) for o in orders15)
    truthful15 = tuple(o[0] for o in orders15)
    dummies = (1,) * 2 + (2,) * 4 + (3,) * 6
    assert truthful15 == TRUTHFUL + dummies

    def winner15(prof):
        sc = [0, 0, 0, 0]
        for i, c in enumerate(prof):
            sc[c] += w15[i]
        bc = 0
        bs = sc[0]
        for c in range(1, 4):
            if sc[c] > bs:
                bs = sc[c]
                bc = c
        return bc, tuple(sc)

    for u in EXPECTED_R:
        prof = u + dummies
        cw, sc = winner15(prof)
        assert cw == winner_of(u)
        assert sc == tuple(2 * x for x in scores_of(u))
        # Strategic voters 0,1,2 have identical outgoing direct replies.
        strat_outs = []
        for i in range(3):
            ri = ranks15[i]
            cr = ri[cw]
            for b in range(4):
                if b == prof[i]:
                    continue
                nw, _ = winner15(prof[:i] + (b,) + prof[i + 1 :])
                if ri[nw] < cr and nw == b:
                    strat_outs.append((i, b, prof[:i][:3] + (b,) + prof[i + 1 : 3]))
        assert tuple(sorted(strat_outs)) == tuple(sorted(EXPECTED_R[u]))
        # All 12 unit-weight voters have ZERO direct AND ZERO indirect better replies.
        for i in range(3, 15):
            ri = ranks15[i]
            cr = ri[cw]
            for b in range(4):
                if b == prof[i]:
                    continue
                nw, _ = winner15(prof[:i] + (b,) + prof[i + 1 :])
                assert ri[nw] >= cr, (u, i, b, cw, nw)

    print("ALL CHECKS PASSED (13 reachable states, 12-state sink SCC, 0 NEs, 43/64 dead states, weak-FIP NE (3,1,1), s_hat=0 15-voter corollary verified)")


if __name__ == "__main__":
    main()
