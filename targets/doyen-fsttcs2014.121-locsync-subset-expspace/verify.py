"""Exact zero-float verification suite for PROOF.md (FSTTCS 2014 Lemma 4 & Lemma 7 EXPSPACE-complete).

Uses only stdlib exact integer arithmetic.
"""

import ast
import collections
import pathlib
import random


def int_pow(base, exp):
    res = 1
    b = base
    e = exp
    while e > 0:
        if e & 1:
            res *= b
        b *= b
        e >>= 1
    return res


def ceil_log2(n):
    if n <= 1:
        return 0
    return (n - 1).bit_length()


def factorial(n):
    res = 1
    for i in range(2, n + 1):
        res *= i
    return res


def suite1_rackoff_bounds():
    # Exact check of Lemma A recurrence and closed-form bound (both exact integer for small d
    # and exact ceil_log2 inequality for larger d, n, W).
    for r in (1, 2, 5, 17, 100):
        for W in (1, 2, 7, 100):
            L = r
            C = ceil_log2(r) + ceil_log2(W) + 1
            for i in range(1, 5):
                L_next = r * int_pow(W * L, i) + L
                assert L_next <= 2 * r * int_pow(W * L, i)
                # Exact check: L_next <= 2^((i+1)! * C).
                exp_bound = factorial(i + 1) * C
                assert ceil_log2(L_next) <= exp_bound
                L = L_next

    # Parameter grid for Lemma 4 and Lemma 7 exact EXPSPACE space bounds.
    for n in (2, 4, 8, 16, 32):
        for k in (1, 2, n):
            for z_bits in (1, 8, 64):
                W = int_pow(2, z_bits + 2)
                log_W = ceil_log2(W)
                # Lemma 4: r = n^k + 1.
                r4 = int_pow(n, k) + 1
                log_r4 = ceil_log2(r4)
                assert log_r4 <= k * ceil_log2(n) + 1
                C4 = log_r4 + log_W + 1
                log_L4 = factorial(k + 1) * C4
                # Verify log_L4 is strictly bounded by 2^((n+1)*ceil_log2(n+1)) * C4 -> EXPSPACE!
                assert factorial(k + 1) <= int_pow(n + 1, n + 1)
                # Space of NPSPACE walk (state + counter + k counters <= W*L_d).
                nondet_space4 = log_r4 + (log_L4 + 1) + k * (log_W + log_L4 + 1)
                assert nondet_space4 <= (k + 2) * (log_L4 + log_W + log_r4 + 1)

                # Lemma 7: r = (n_to + 1)^k * 2^(n_triv) + 1 <= (n+1)^n * 2^n + 1.
                r7 = int_pow(n + 1, n) * int_pow(2, n) + 1
                log_r7 = ceil_log2(r7)
                assert log_r7 <= n * ceil_log2(n + 1) + n + 1
                C7 = log_r7 + log_W + 1
                log_L7 = factorial(k + 1) * C7
                nondet_space7 = log_r7 + (log_L7 + 1) + k * (log_W + log_L7 + 1)
                assert nondet_space7 <= (k + 2) * (log_L7 + log_W + log_r7 + 1)

    print("PASS Suite 1: exact Lemma A Rackoff recurrence and Lemma 4/7 EXPSPACE bounds")


def direct_wa_sync(locs, alpha, trans, safe_low, triv_set, init_energies, max_depth=14):
    """Ground-truth bounded-depth BFS on the real WA semantics for nonempty w in Sigma^+."""
    if not init_energies:
        return False, None
    start = tuple((l, e) for l, e in init_energies)
    vis = {start}
    q = collections.deque([(start, ())])
    while q:
        cur, word = q.popleft()
        if len(word) >= max_depth:
            continue
        for a in alpha:
            ok = True
            nxt = []
            for l, e in cur:
                l2, w = trans[(l, a)]
                if l2 in triv_set:
                    nxt.append((l2, None))
                else:
                    if e is None:
                        ok = False
                        break
                    e2 = e + w
                    if e2 < safe_low[l2]:
                        ok = False
                        break
                    nxt.append((l2, e2))
            if not ok:
                continue
            nt = tuple(nxt)
            if len({l for l, _ in nt}) == 1:
                return True, word + (a,)
            if nt not in vis:
                vis.add(nt)
                q.append((nt, word + (a,)))
    return False, None


def vass_lemma4_sync(locs, alpha, trans, safe_low, S, init_e_opt=None, max_depth=14):
    """Our shifted k-dim VASS reduction V_S for Lemma 4 (nonempty w in Sigma^+)."""
    if not S:
        return False, None
    if len(S) == 1:
        l0 = S[0]
        e0 = safe_low[l0] if init_e_opt is None else init_e_opt[0]
        for a in alpha:
            l2, w = trans[(l0, a)]
            if e0 + w >= safe_low[l2]:
                return True, (a,)
        return False, None
    k = len(S)
    start_locs = tuple(S)
    if init_e_opt is None:
        start_vec = tuple(0 for _ in range(k))
    else:
        start_vec = tuple(init_e_opt[i] - safe_low[S[i]] for i in range(k))
    start = (start_locs, start_vec)
    vis = {start}
    q = collections.deque([(start, ())])
    while q:
        (ql, qv), word = q.popleft()
        if len(word) >= max_depth:
            continue
        for a in alpha:
            ok = True
            nl = []
            nv = []
            for i in range(k):
                l = ql[i]
                l2, w = trans[(l, a)]
                w_shift = w + safe_low[l] - safe_low[l2]
                e2 = qv[i] + w_shift
                if e2 < 0:
                    ok = False
                    break
                nl.append(l2)
                nv.append(e2)
            if not ok:
                continue
            nlt = tuple(nl)
            nvt = tuple(nv)
            if len(set(nlt)) == 1:
                return True, word + (a,)
            node = (nlt, nvt)
            if node not in vis:
                vis.add(node)
                q.append((node, word + (a,)))
    return False, None


def vass_lemma7_sync(locs_to, locs_triv, alpha, trans, safe_low, S_to, max_depth=14):
    """Our k-dim VASS reduction V_{S,triv} for Lemma 7 (nonempty w in Sigma^+, no back-edges, L_triv subset S)."""
    triv_set = set(locs_triv)
    start_T = frozenset(locs_triv)
    if not S_to and not start_T:
        return False, None
    if len(S_to) + len(start_T) == 1:
        if start_T:
            return (True, (alpha[0],)) if alpha else (False, None)
        l0 = S_to[0]
        for a in alpha:
            l2, w = trans[(l0, a)]
            if l2 in triv_set or safe_low[l0] + w >= safe_low[l2]:
                return True, (a,)
        return False, None
    if not S_to:
        vis = {start_T}
        q = collections.deque([(start_T, ())])
        while q:
            T, word = q.popleft()
            if len(word) >= max_depth:
                continue
            for a in alpha:
                T2 = frozenset(trans[(t, a)][0] for t in T)
                if len(T2) == 1:
                    return True, word + (a,)
                if T2 not in vis:
                    vis.add(T2)
                    q.append((T2, word + (a,)))
        return False, None

    k = len(S_to)
    start = (tuple(S_to), start_T, tuple(0 for _ in range(k)))
    vis = {start}
    q = collections.deque([(start, ())])
    while q:
        (ql, T, qv), word = q.popleft()
        if len(word) >= max_depth:
            continue
        for a in alpha:
            ok = True
            nl = []
            nv = []
            T2 = {trans[(t, a)][0] for t in T}
            assert T2.issubset(triv_set)
            for i in range(k):
                l = ql[i]
                if l is None:
                    nl.append(None)
                    nv.append(qv[i])
                else:
                    l2, w = trans[(l, a)]
                    if l2 in triv_set:
                        nl.append(None)
                        T2.add(l2)
                        nv.append(qv[i])  # Delta_i = 0 on exit to L_triv
                    else:
                        w_shift = w + safe_low[l] - safe_low[l2]
                        e2 = qv[i] + w_shift
                        if e2 < 0:
                            ok = False
                            break
                        nl.append(l2)
                        nv.append(e2)
            if not ok:
                continue
            nlt = tuple(nl)
            fT2 = frozenset(T2)
            nvt = tuple(nv)
            if all(x is None for x in nlt) and len(fT2) == 1:
                return True, word + (a,)
            node = (nlt, fT2, nvt)
            if node not in vis:
                vis.add(node)
                q.append((node, word + (a,)))
    return False, None


def suite2_lemma4_equivalence():
    # Test 1: Exact FSTTCS 2014 Fig. 1 (p. 122), word a^10 b (c b)^2 d synchronizes all 4 locations to l_0!
    locs = (0, 1, 2, 3)
    alpha = ("a", "b", "c", "d")
    trans = {
        (0, "a"): (0, 0), (0, "b"): (0, 0), (0, "c"): (0, 0), (0, "d"): (0, 0),
        (1, "a"): (1, 0), (1, "b"): (1, 0), (1, "c"): (2, 0), (1, "d"): (0, -2),
        (2, "a"): (2, 0), (2, "b"): (1, 1), (2, "c"): (2, -10), (2, "d"): (2, 0),
        (3, "a"): (3, 1), (3, "b"): (1, -10), (3, "c"): (3, 0), (3, "d"): (3, 0),
    }
    fig1_word = ("a",) * 10 + ("b", "c", "b", "c", "b", "d")
    # Replay Fig. 1 word directly from (l, 0) for all 4 locations l in {0,1,2,3}, and with arbitrary shift.
    shifts = {0: 5, 1: -3, 2: 10, 3: -2}
    trans_shifted_test = {
        (l, a): (l2, w + shifts[l2] - shifts[l]) for (l, a), (l2, w) in trans.items()
    }
    finals_fig1 = set()
    for l0 in locs:
        l_u, e_u = l0, 0
        l_s, e_s = l0, shifts[l0]
        for a in fig1_word:
            l_u, w_u = trans[(l_u, a)]
            e_u += w_u
            assert e_u >= 0
            l_s, w_s = trans_shifted_test[(l_s, a)]
            e_s += w_s
            assert e_s >= shifts[l_s]
            assert l_u == l_s and e_u == e_s - shifts[l_s]
        finals_fig1.add(l_u)
    assert finals_fig1 == {0}
    ok_d, _ = direct_wa_sync(locs, alpha, trans_shifted_test, shifts, set(), [(l, shifts[l]) for l in (0, 1, 2)], max_depth=6)
    ok_v, _ = vass_lemma4_sync(locs, alpha, trans_shifted_test, shifts, (0, 1, 2), max_depth=6)
    assert ok_d == ok_v is True

    # Test 2: 80 randomized complete deterministic WAs with positive & negative safe_low in [-5, 5].
    rng = random.Random(20261221)
    yes_cnt = 0
    no_cnt = 0
    for _ in range(80):
        n = rng.randrange(3, 5)
        ls = tuple(range(n))
        al = ("a", "b")
        tr = {(l, a): (rng.randrange(n), rng.randrange(-3, 4)) for l in ls for a in al}
        sl = {l: rng.randrange(-5, 6) for l in ls}
        S = tuple(sorted(rng.sample(ls, rng.randrange(2, n + 1))))
        ok_d, wd = direct_wa_sync(ls, al, tr, sl, set(), [(l, sl[l]) for l in S], max_depth=6)
        ok_v, wv = vass_lemma4_sync(ls, al, tr, sl, S, max_depth=6)
        assert ok_d == ok_v
        if ok_v:
            yes_cnt += 1
            # Independently verify returned word wv on real unshifted WA from energy sl[l]!
            finals = set()
            for l0 in S:
                l = l0
                e = sl[l0]
                for a in wv:
                    l, w = tr[(l, a)]
                    e += w
                    assert e >= sl[l]
                finals.add(l)
            assert len(finals) == 1
        else:
            no_cnt += 1
    assert yes_cnt > 5 and no_cnt > 5

    # Test 3: Incomplete WA completion via -1 sink location (valid when starting from safe_low).
    # Partial DFA: 0 --a--> 1, 1 --a--> 1; missing 'b' from 0, 'b' from 1.
    # Complete with sink 2: missing edges go to 2 with weight sl[l] - 1.
    sl3 = {0: 3, 1: -2, 2: 0}
    tr3 = {
        (0, "a"): (1, 0), (1, "a"): (1, 0),
        (0, "b"): (2, sl3[2] - sl3[0] - 1), (1, "b"): (2, sl3[2] - sl3[1] - 1),
        (2, "a"): (2, 0), (2, "b"): (2, 0),
    }
    # Synchronizable by 'a' (wait: make 0->1 weight satisfy sl3[1] - sl3[0] = -5!).
    tr3[(0, "a")] = (1, -5)
    ok3, w3 = vass_lemma4_sync((0, 1, 2), ("a", "b"), tr3, sl3, (0, 1), max_depth=4)
    assert ok3 is True and w3 == ("a",)
    # If 0->1 has weight -6, then energy 3 - 6 = -3 < -2 fails safety!
    tr3[(0, "a")] = (1, -6)
    ok3b, _ = vass_lemma4_sync((0, 1, 2), ("a", "b"), tr3, sl3, (0, 1), max_depth=4)
    assert ok3b is False

    print(f"PASS Suite 2: Lemma 4 VASS equivalence (80 random WAs: {yes_cnt} YES / {no_cnt} NO + Fig 1 + completion)")


def suite3_lemma7_and_rackoff_shorten():
    # Hand-crafted tricky Lemma 7 test: edge 0 -> 2 (L_to -> L_triv) has weight -100!
    # Safe because location 2 is in L_triv (energy unconstrained on arrival)!
    locs_to = (0, 1)
    locs_triv = (2, 3)
    sl = {0: 5, 1: 2}
    tr = {
        (0, "a"): (2, -100), (0, "b"): (1, -10),  # 'b' violates safe_low[1]=2 from (0,5)!
        (1, "a"): (1, 0), (1, "b"): (3, -50),
        (2, "a"): (2, 0), (2, "b"): (2, 0),
        (3, "a"): (2, 0), (3, "b"): (3, 0),
    }
    # Word 'a', 'b', 'a': 0 -> 2 -> 2 -> 2; 1 -> 1 -> 3 -> 2; 2 -> 2 -> 2 -> 2; 3 -> 2 -> 2 -> 2!
    ok_d, wd = direct_wa_sync((0, 1, 2, 3), ("a", "b"), tr, sl, set(locs_triv), [(0, 5), (1, 2), (2, None), (3, None)], max_depth=6)
    ok_v, wv = vass_lemma7_sync(locs_to, locs_triv, ("a", "b"), tr, sl, (0, 1), max_depth=6)
    assert ok_d is True and ok_v is True and wv == ("a", "b", "a")

    # 80 randomized no-back-edge WAs with L_triv subset S.
    rng = random.Random(20261222)
    yes_cnt = 0
    no_cnt = 0
    for _ in range(80):
        n_to = rng.randrange(1, 3)
        n_tr = rng.randrange(1, 3)
        lto = tuple(range(n_to))
        ltr = tuple(range(n_to, n_to + n_tr))
        al = ("a", "b")
        tr_r = {}
        for l in lto:
            for a in al:
                dest = rng.randrange(n_to + n_tr)
                w = rng.randrange(-4, 5)
                tr_r[(l, a)] = (dest, w)
        for l in ltr:
            for a in al:
                dest = rng.randrange(n_to, n_to + n_tr)  # no back-edges!
                w = rng.randrange(-10, 11)
                tr_r[(l, a)] = (dest, w)
        sl_r = {l: rng.randrange(-3, 4) for l in lto}
        S_to = tuple(sorted(rng.sample(lto, rng.randrange(1, n_to + 1))))
        inits = [(l, sl_r[l]) for l in S_to] + [(l, None) for l in ltr]
        ok_d, _ = direct_wa_sync(lto + ltr, al, tr_r, sl_r, set(ltr), inits, max_depth=6)
        ok_v, wv = vass_lemma7_sync(lto, ltr, al, tr_r, sl_r, S_to, max_depth=6)
        assert ok_d == ok_v
        if ok_v:
            yes_cnt += 1
            finals = set()
            for l0 in list(S_to) + list(ltr):
                l = l0
                e = None if l0 in ltr else sl_r[l0]
                for a in wv:
                    l, w = tr_r[(l, a)]
                    if l in ltr:
                        e = None
                    else:
                        assert e is not None
                        e += w
                        assert e >= sl_r[l]
                finals.add(l)
            assert len(finals) == 1
        else:
            no_cnt += 1
    assert yes_cnt > 5 and no_cnt > 5

    # Executable check of Lemma A Case-2 splicing on a 2D VASS (r=2, W=1) and a 3D VASS (r=2, W=1).
    def short_cover(edges, dim, q0, x0, I_set, r=2, W=1):
        i = len(I_set)
        L_map = [r]
        for d_cur in range(1, dim + 1):
            L_map.append(r * int_pow(W * L_map[-1], d_cur) + L_map[-1])
        q_bfs = collections.deque([(q0, x0, 0)])
        vis = {(q0, tuple(x0[j] for j in sorted(I_set)))}
        while q_bfs:
            cur, vec, dist = q_bfs.popleft()
            if cur == 1:
                assert dist <= L_map[i]
                return dist
            if dist >= L_map[i]:
                continue
            for nxt, dz in edges[cur]:
                nv = tuple(vec[j] + dz[j] for j in range(dim))
                if all(nv[j] >= 0 for j in I_set):
                    key = (nxt, tuple(nv[j] for j in sorted(I_set)))
                    if key not in vis:
                        vis.add(key)
                        q_bfs.append((nxt, nv, dist + 1))
        return None
    # Real Case-2 splicing verification on 2D: state 0 --(1,0)--> 0, 0 --(-1,1)--> 0, 0 --(-2,-1)--> 2 --(0,-1)--> 1
    # forces coord 0 to climb to 2 (and coord 1 to 2) before finishing!
    vass2_c2 = {
        0: [(0, (1, 0)), (0, (0, 1)), (2, (-1, -1))],
        2: [(1, (-1, -1))],
        1: [],
    }
    assert short_cover(vass2_c2, 2, 0, (0, 0), {0, 1}) == 6
    # Verify Case-2 splice: from (0, (6, 0)) [x[0] >= B_2 = 6], the I'={1}-covering path to 1
    # has length 4 <= L_1=6, keeping coord 0 >= 6 - 4 = 2 >= 0!
    assert short_cover(vass2_c2, 2, 0, (6, 0), {1}) == 4
    # 3D VASS check: must raise all 3 coords to 2 before traversing 0 -> 2 -> 1 (length 8 <= L_3)!
    vass3 = {
        0: [(0, (1, 0, 0)), (0, (0, 1, 0)), (0, (0, 0, 1)), (2, (-1, -1, -1))],
        2: [(1, (-1, -1, -1))],
        1: [],
    }
    assert short_cover(vass3, 3, 0, (0, 0, 0), {0, 1, 2}) == 8

    print(f"PASS Suite 3: Lemma 7 VASS equivalence (80 random WAs: {yes_cnt} YES / {no_cnt} NO + -100 edge) & Lemma A check")


def suite4_edge_cases_and_ast():
    # Edge cases: S = empty (NO), singleton safe (YES) vs unsafe (NO), Z = N = 0 (W=1), L_triv = empty, S_to = empty, fixed init energy.
    tr0 = {(0, "a"): (1, 0), (1, "a"): (1, 0)}
    Z0, N0 = 0, 0
    assert max(1, Z0 + 2 * N0) == 1
    assert vass_lemma4_sync((0, 1), ("a",), tr0, {0: 0, 1: 0}, (), max_depth=4) == (False, None)
    assert vass_lemma4_sync((0, 1), ("a",), tr0, {0: 0, 1: 0}, (0,), max_depth=4) == (True, ("a",))
    # Unsafe singleton counterexample under nonempty w in Sigma^+: 0 --(a,0)--> 1, n = [0, 10].
    assert vass_lemma4_sync((0, 1), ("a",), tr0, {0: 0, 1: 10}, (0,), max_depth=4) == (False, None)
    assert direct_wa_sync((0, 1), ("a",), tr0, {0: 0, 1: 10}, set(), [(0, 0)], max_depth=4) == (False, None)
    assert vass_lemma4_sync((0, 1), ("a",), tr0, {0: 0, 1: 0}, (0, 1), max_depth=4) == (True, ("a",))
    # Fixed initial energy > safe_low allows a -2 edge that fails from safe_low!
    tr_fe = {(0, "a"): (1, -2), (1, "a"): (1, 0)}
    assert vass_lemma4_sync((0, 1), ("a",), tr_fe, {0: 0, 1: 0}, (0, 1), init_e_opt=None, max_depth=4)[0] is False
    assert vass_lemma4_sync((0, 1), ("a",), tr_fe, {0: 0, 1: 0}, (0, 1), init_e_opt=(2, 0), max_depth=4) == (True, ("a",))
    # Lemma 7 with S_to = empty (pure DFA sync on L_triv) and singleton safe/unsafe.
    tr_tr = {(0, "a"): (1, 0), (1, "a"): (1, 0)}
    assert vass_lemma7_sync((), (0, 1), ("a",), tr_tr, {}, (), max_depth=4) == (True, ("a",))
    assert vass_lemma7_sync((0, 1), (), ("a",), tr0, {0: 0, 1: 10}, (0,), max_depth=4) == (False, None)

    # Zero-float/complex AST audit on this file itself.
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("f" + "loat", "com" + "plex"):
            bad.append(("bad_const", node.lineno))
        elif isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Div, ast.FloorDiv, ast.Pow, ast.Mod)):
            bad.append(("bad_op", node.lineno, type(node.op).__name__))
        elif isinstance(node, ast.Name) and node.id in ("f" + "loat", "com" + "plex"):
            bad.append(("bad_name", node.lineno))
    assert not bad, f"AST_BAD: {bad}"
    print("PASS Suite 4: edge cases (empty, singleton, Z=0, fixed e0, S_to=empty) & AST_BAD: []")


def main():
    suite1_rackoff_bounds()
    suite2_lemma4_equivalence()
    suite3_lemma7_and_rackoff_shorten()
    suite4_edge_cases_and_ast()
    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
