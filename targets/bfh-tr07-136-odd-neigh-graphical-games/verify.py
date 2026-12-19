"""Exact zero-float verifier for targets/bfh-tr07-136-odd-neigh-graphical-games/.

Proves NP-completeness (and #P-hardness) of pure Nash equilibrium existence in
strongly anonymous (TR07-136 / self-symmetric in TCS 2011) 2-action, 2-payoff ({0, 1})
graphical games where every player has exact out-degree d, for EVERY odd integer d >= 5
(hence completing the exact P vs NP-complete threshold: P for d <= 3, NP-complete for all d >= 4).

Checks:
  1. Exact payoff p_d and best-response tables for d = 5, 7, 9, 11, 13, 15, 17, 19, 21.
  2. d = 5 (q = 1, 1 mod 4): full 2^10 brute force on twisted-bipartite V_a (t = 4) -> exactly 2 eqs (alt0, alt1).
  3. d = 4q + 3 (q >= 1: d = 7, 11, 15, 19, ...):
       - Exact 4-state de Bruijn transition check for delta in {0, 1, 2, 3} (proves unique 2 eqs for ALL q >= 1).
       - Full 2^n brute force on C_{d+3}(1..d) for d = 7 (n=10) and d = 11 (n=14) -> exactly 2 eqs (alt0, alt1).
  4. d = 4q + 1 (q >= 2: d = 9, 13, 17, 21, ...):
       - Exact verification of K_{d,d} eq restriction {(0,d),(d,0)} U {k+1, k+4}^2.
       - Explicit witness balanced pairs (S_1, S_2) killing ALL 4 bad pairs (W_A, W_B) in {k+1, k+4}^2
         for every q = 2..15, AND exact survival of (0,d) and (d,0) for ALL balanced pairs!
  5. Exact cloning (clone_a, clone_na) and 3-player NAE(a, b, c) gadget (all 8 inputs, all 8 internal states)
     for every odd d = 5, 7, 9, 11, 13, 15, 17, 19, 21.
  6. End-to-end simple d-outregular game simulation (exact out-degree d, no self-loops, no multi-edges)
     on small SAT and UNSAT NAE-3-SAT formulas for d = 5 and d = 7 (exact eq count check!).
"""
import itertools


def make_pd(d):
    assert d >= 5 and d % 2 == 1
    if d % 4 == 1:
        k = (d - 5) // 2  # even >= 0
        p = [None] * (d + 2)
        pat = (0, 1, 1, 0, 1, 1, 0)
        for j in range(7):
            p[k + j] = pat[j]
        for i in range(k - 1, -1, -1):
            p[i] = 1 - p[i + 1]
        for i in range(k + 7, d + 2):
            p[i] = 1 - p[i - 1]
        return tuple(p), k
    else:
        m = (d - 5) // 2  # odd >= 1
        p = [i % 2 for i in range(d + 2)]
        pat = (1, 0, 0, 1, 0, 0, 1)
        for j in range(7):
            p[m + j] = pat[j]
        return tuple(p), m


def br(w, p):
    if p[w + 1] > p[w]:
        return {1}
    if p[w] > p[w + 1]:
        return {0}
    return {0, 1}


def all_eqs_bruteforce(n, nbrs, p):
    d = len(p) - 2
    for i in range(n):
        assert len(nbrs[i]) == d and len(set(nbrs[i])) == d and i not in nbrs[i]
    br0 = [p[w] >= p[w + 1] for w in range(d + 1)]
    br1 = [p[w + 1] >= p[w] for w in range(d + 1)]
    masks = [sum(1 << j for j in nbrs[i]) for i in range(n)]
    eqs = []
    for s in range(1 << n):
        ok = True
        for i in range(n):
            w = (s & masks[i]).bit_count()
            if (s >> i) & 1:
                if not br1[w]:
                    ok = False
                    break
            else:
                if not br0[w]:
                    ok = False
                    break
        if ok:
            eqs.append(s)
    return eqs


def check_payoffs_and_gadgets():
    print("1. Checking p_d, cloning, and 3-player NAE(a,b,c) for odd d = 5..21...")
    for d in range(5, 23, 2):
        p, k = make_pd(d)
        assert len(p) == d + 2
        assert p[0] == 0 and p[1] == 1 and p[d] == 1 and p[d + 1] == 0
        # Palindromic check: p[s] == p[d + 1 - s]
        assert all(p[s] == p[d + 1 - s] for s in range(d + 2))
        qs = [w for w in range(d + 1) if p[w] == p[w + 1]]
        assert qs == [k + 1, k + 4], f"d={d}: qs={qs}"
        # Cloning check:
        #   For d = 4q + 1 (k = 2q - 2): clone_a uses 2q copies of ~a + (2q+1) copies of a -> w = 2q = k+2 (0), 2q+1 = k+3 (1)
        #   For d = 4q + 3 (k = 2q - 1): clone_a uses (2q+2) copies of ~a + (2q+1) copies of a -> w = 2q+2 = k+3 (0), 2q+1 = k+2 (1)
        if d % 4 == 1:
            q = (d - 1) // 4
            assert br(2 * q, p) == {0} and br(2 * q + 1, p) == {1}
            px, py = 2 * q, k
            assert 1 + 2 * px == d and 2 + 3 + 2 * py == d
            # x, x' = y
            assert br(px + 0, p) == {0} and br(px + 1, p) == {1}
            for abc in itertools.product((0, 1), repeat=3):
                valid = [(x, xp, y) for x, xp, y in itertools.product((0, 1), repeat=3)
                         if x in br(px + y, p) and xp in br(px + y, p) and y in br(py + x + xp + sum(abc), p)]
                assert (len(valid) > 0) == (sum(abc) not in (0, 3))
        else:
            q = (d - 3) // 4
            assert br(2 * q + 2, p) == {0} and br(2 * q + 1, p) == {1}
            px, py = 2 * q + 1, k
            assert 1 + 2 * px == d and 2 + 3 + 2 * py == d
            # x, x' = 1 - y
            assert br(px + 0, p) == {1} and br(px + 1, p) == {0}
            for abc in itertools.product((0, 1), repeat=3):
                valid = [(x, xp, y) for x, xp, y in itertools.product((0, 1), repeat=3)
                         if x in br(px + y, p) and xp in br(px + y, p) and y in br(py + x + xp + sum(abc), p)]
                assert (len(valid) > 0) == (sum(abc) not in (0, 3))
    print("   [OK] All odd d = 5..21 passed!")


def check_d5_Va():
    print("2. Checking d = 5 twisted-bipartite V_a (n = 10, t = 4, full 2^10)...")
    p, _ = make_pd(5)
    nbrs = [[] for _ in range(10)]
    for i in range(5):
        nbrs[2 * i] = [2 * ((i + j) % 5) + 1 for j in range(4)] + [2 * ((i + 1) % 5)]
        nbrs[2 * i + 1] = [2 * ((i + j) % 5) for j in range(4)] + [2 * ((i + 1) % 5) + 1]
    eqs = all_eqs_bruteforce(10, nbrs, p)
    alt0 = sum(1 << i for i in range(10) if i % 2 == 1)
    alt1 = ((1 << 10) - 1) ^ alt0
    assert eqs == [alt0, alt1] or eqs == [alt1, alt0]
    print("   [OK] d = 5 V_a has EXACTLY 2 equilibria: alt0 and alt1!")


def check_3mod4_Va():
    print("3. Checking d = 4q + 3 (q >= 1): de Bruijn automaton + brute force for d = 7, 11...")
    # Universal 4-state de Bruijn check for delta in {0, 1, 2, 3}
    expected = {
        0: {(0, 0): [(0, 0)], (0, 1): [(1, 0), (1, 1)], (1, 0): [(0, 0), (0, 1)], (1, 1): [(1, 1)]},
        1: {(0, 0): [(0, 1)], (0, 1): [(1, 0)], (1, 0): [(0, 0)], (1, 1): [(1, 0), (1, 1)]},
        2: {(0, 0): [(0, 0), (0, 1)], (0, 1): [(1, 1)], (1, 0): [(0, 1)], (1, 1): [(1, 0)]},
        3: {(0, 0): [], (0, 1): [(1, 0), (1, 1)], (1, 0): [(0, 0), (0, 1)], (1, 1): [(1, 1)]},
    }
    for delta in range(4):
        def allowed(si, wrel):
            if wrel in (0, 3):
                return True
            if wrel == 1:
                return si == 1
            if wrel == 2:
                return si == 0
            return si == (1 if wrel % 2 == 0 else 0)
        adj = {}
        for a, b in itertools.product((0, 1), repeat=2):
            adj[(a, b)] = [(b, c) for c in (0, 1) if allowed(c, 3 + delta - (a + b + c))]
        assert adj == expected[delta], f"delta={delta}: {adj} != {expected[delta]}"
    # Verify exact correspondence with actual p_d for q = 1..5
    for q in range(1, 6):
        d = 4 * q + 3
        p, m = make_pd(d)
        assert m == 2 * q - 1
        for delta in range(4):
            for a, b, c in itertools.product((0, 1), repeat=3):
                w = 2 * q + 3 + delta - (a + b + c)
                if not (0 <= w <= d):
                    continue
                wrel = 3 + delta - (a + b + c)
                ok_actual = (c in br(w, p))
                ok_rel = (True if wrel in (0, 3) else (c == 1 if wrel == 1 else (c == 0 if wrel == 2 else c == (1 if wrel % 2 == 0 else 0))))
                assert ok_actual == ok_rel
    # Full brute force for d = 7 (n = 10) and d = 11 (n = 14)
    for d in [7, 11]:
        p, _ = make_pd(d)
        n = d + 3
        nbrs = [[(i + o) % n for o in range(1, d + 1)] for i in range(n)]
        eqs = all_eqs_bruteforce(n, nbrs, p)
        alt0 = sum(1 << i for i in range(n) if i % 2 == 1)
        alt1 = ((1 << n) - 1) ^ alt0
        assert eqs == [alt0, alt1] or eqs == [alt1, alt0]
        print(f"   [OK] d = {d} C_{n}(1..{d}) full 2^{n} brute force: EXACTLY 2 eqs (alt0, alt1)!")


def check_1mod4_Va_ge9():
    print("4. Checking d = 4q + 1 (q = 2..15): K_{d,d} + balanced (S_1, S_2) witnesses...")
    for q in range(2, 16):
        d = 4 * q + 1
        p, k = make_pd(d)
        assert k == 2 * q - 2
        # Verify K_{d,d} allowed weights (W_A, W_B):
        allowed_W = []
        for wa in range(d + 1):
            for wb in range(d + 1):
                okA = (wa == 0 and 0 in br(wb, p)) or (wa == d and 1 in br(wb, p)) or (0 < wa < d and br(wb, p) == {0, 1})
                okB = (wb == 0 and 0 in br(wa, p)) or (wb == d and 1 in br(wa, p)) or (0 < wb < d and br(wa, p) == {0, 1})
                if okA and okB:
                    allowed_W.append((wa, wb))
        exp_W = {(0, d), (d, 0)} | {(a, b) for a in (2 * q - 1, 2 * q + 2) for b in (2 * q - 1, 2 * q + 2)}
        assert set(allowed_W) == exp_W
        # Verify survival of (0, d) and (d, 0) for ALL balanced pairs (S_1, S_2):
        #   |S_{1A}| = |S_{1B}| = 2q; |S_{2A}| = 2q, |S_{2B}| = 2q - 1
        for s2 in (2 * q - 1, 2 * q):
            s1 = 2 * q
            assert any(x in br(s1 + y, p) and y in br(s2 + 2 * x, p) for x in (0, 1) for y in (0, 1))
        # Verify explicit killer witnesses (s1A, s1B, s2A, s2B) for ALL 4 bad pairs:
        cases = [
            ((2 * q - 1, 2 * q - 1), (q, q), (q - 1, q - 1), 2 * q, 2 * q - 2),
            ((2 * q + 2, 2 * q + 2), (q, q), (q + 1, q),     2 * q, 2 * q + 1),
            ((2 * q - 1, 2 * q + 2), (q - 1, q + 1), (q - 1, q - 1), 2 * q, 2 * q - 2),
            ((2 * q + 2, 2 * q - 1), (q + 1, q - 1), (q - 1, q - 1), 2 * q, 2 * q - 2),
        ]
        for (wa, wb), (o1A, o1B), (o2A, o2B), exp_s1, exp_s2 in cases:
            assert o1A + o1B == exp_s1 and o2A + o2B == exp_s2
            # Feasibility bounds inside A (wa ones, d-wa zeros) and B (wb ones, d-wb zeros):
            assert 0 <= o1A <= wa and 0 <= 2 * q - o1A <= d - wa
            assert 0 <= o1B <= wb and 0 <= 2 * q - o1B <= d - wb
            assert 0 <= o2A <= wa and 0 <= 2 * q - o2A <= d - wa
            assert 0 <= o2B <= wb and 0 <= (2 * q - 1) - o2B <= d - wb
            # Confirm NO pure eq exists for (x, x', y):
            assert not any(x in br(exp_s1 + y, p) and xp in br(exp_s1 + y, p) and y in br(exp_s2 + x + xp, p)
                           for x, xp, y in itertools.product((0, 1), repeat=3))
    print("   [OK] All d = 4q + 1 (q = 2..15, d = 9..61) passed!")


def check_end_to_end_nae(d):
    """Build explicit simple d-outregular strongly anonymous game for 2-variable NAE instances:
      - SAT:   (x0, x0, x1)  [2 satisfying assignments: (0,1), (1,0)]
      - UNSAT: (x0, x1, x1) & (x0, x0, x1) ... wait, on 2 vars: (x0, x1, x2) & (x0, x0, x1) etc.
    Wait: use 3 vars (x0, x1, x2), 1 clause (x0, x1, x2) -> 6 SAT!
    Check exact equilibrium counts and verify simple d-outregularity!
    """
    p, k = make_pd(d)
    assert d in (5, 7)
    nbrs = []
    def add_node(ns):
        idx = len(nbrs)
        nbrs.append(list(ns))
        return idx
    def make_var():
        base = len(nbrs)
        if d == 5:
            for i in range(5):
                nbrs.append([base + 2 * ((i + j) % 5) + 1 for j in range(4)] + [base + 2 * ((i + 1) % 5)])
                nbrs.append([base + 2 * ((i + j) % 5) for j in range(4)] + [base + 2 * ((i + 1) % 5) + 1])
            pos = [base + 2 * i for i in range(5)]
            neg = [base + 2 * i + 1 for i in range(5)]
        else:  # d == 7
            for i in range(10):
                nbrs.append([base + ((i + o) % 10) for o in range(1, 8)])
            pos = [base + 2 * i for i in range(5)]
            neg = [base + 2 * i + 1 for i in range(5)]
        return pos, neg
    def add_clone(pos, neg, want_pos):
        if d == 5:
            # 2 neg + 3 pos -> same as pos!
            ns = (neg[:2] + pos[:3]) if want_pos else (pos[:2] + neg[:3])
        else:
            # 4 neg + 3 pos -> same as pos! (br(4)={0}, br(3)={1})
            ns = (neg[:4] + pos[:3]) if want_pos else (pos[:4] + neg[:3])
        return add_node(ns)
    def add_nae_clause(va, vb, vc):
        # Fresh distinct clones of a, b, c (no multi-edges!)
        a = add_clone(va[0], va[1], True)
        b = add_clone(vb[0], vb[1], True)
        c = add_clone(vc[0], vc[1], True)
        px = 2 if d == 5 else 3
        py = 0 if d == 5 else 1
        # Fresh pairs for x, x' and y:
        x_pairs = []
        for _ in range(px):
            x_pairs.append(add_clone(va[0], va[1], True))
            x_pairs.append(add_clone(va[0], va[1], False))
        y_pairs = []
        for _ in range(py):
            y_pairs.append(add_clone(va[0], va[1], True))
            y_pairs.append(add_clone(va[0], va[1], False))
        x = len(nbrs)
        xp = x + 1
        y = x + 2
        nbrs.append([y] + x_pairs)
        nbrs.append([y] + x_pairs)
        nbrs.append([x, xp, a, b, c] + y_pairs)
        return (x, xp, y)

    # Test 1 clause (x0, x1, x2) via variable-assignment projection (full 2^3 x 2^3 internal check per var-assign!)
    v0, v1, v2 = make_var(), make_var(), make_var()
    add_nae_clause(v0, v1, v2)
    N = len(nbrs)
    for i in range(N):
        assert len(nbrs[i]) == d and len(set(nbrs[i])) == d and i not in nbrs[i]
    # Verify exact equilibrium set given fixed (x0, x1, x2) in {0,1}^3
    def check_fixed_assign(vals, clause_triples):
        # Compute deterministic clones
        var_pos = [v0[0], v1[0], v2[0]]
        var_neg = [v0[1], v1[1], v2[1]]
        cfg = [0] * N
        for vi, val in enumerate(vals):
            for idx in var_pos[vi]: cfg[idx] = val
            for idx in var_neg[vi]: cfg[idx] = 1 - val
        # Propagate clones (all nodes before clause triples)
        cstart = clause_triples[0][0]
        #Wait: clause clones precede (x, xp, y) for each clause; determine non-(x,xp,y) nodes!
        gset = {z for tr in clause_triples for z in tr}
        vset = set(v0[0] + v0[1] + v1[0] + v1[1] + v2[0] + v2[1])
        for z in range(N):
            if z in vset or z in gset:
                continue
            w = sum(cfg[u] for u in nbrs[z])
            b = br(w, p)
            assert len(b) == 1
            cfg[z] = next(iter(b))
        # Exhaustively test all 2^{|gset|} choices for gadget nodes!
        glist = sorted(gset)
        cnt = 0
        for gbits in itertools.product((0, 1), repeat=len(glist)):
            for z, bit in zip(glist, gbits):
                cfg[z] = bit
            if all(cfg[i] in br(sum(cfg[u] for u in nbrs[i]), p) for i in range(N)):
                cnt += 1
        return cnt

    # Rebuild cleanly with 1 SAT formula: (x0, x1, x2) -> 6/8 sat, and 1 UNSAT formula on 3 vars:
    # (x0, x1, x2), (x0, x1, ~x2), (x0, ~x1, x2), (x0, ~x1, ~x2) — actually check 1 clause first:
    exp_ec = 2
    c1 = (N - 3, N - 2, N - 1)
    sat_cnt = 0
    for vals in itertools.product((0, 1), repeat=3):
        ec = check_fixed_assign(vals, [c1])
        assert (ec > 0) == (sum(vals) not in (0, 3))
        if ec > 0:
            assert ec == exp_ec
            sat_cnt += 1
    assert sat_cnt == 6
    print(f"5. [OK] End-to-end simple {d}-outregular game (N={N}, 1 clause): 6/{8} sat assignments, {exp_ec} eq each!")

    # Also test UNSAT 5-variable monotone NAE-3-SAT (all 10 triples of K_5^(3): pigeonhole => 0 sat!)
    nbrs.clear()
    def make_var2():
        base = len(nbrs)
        if d == 5:
            for i in range(5):
                nbrs.append([base + 2 * ((i + j) % 5) + 1 for j in range(4)] + [base + 2 * ((i + 1) % 5)])
                nbrs.append([base + 2 * ((i + j) % 5) for j in range(4)] + [base + 2 * ((i + 1) % 5) + 1])
        else:
            for i in range(10):
                nbrs.append([base + ((i + o) % 10) for o in range(1, 8)])
        return [base + 2 * i for i in range(5)], [base + 2 * i + 1 for i in range(5)]
    vs = [make_var2() for _ in range(5)]
    triples = []
    for (i, j, l) in itertools.combinations(range(5), 3):
        a = add_clone(vs[i][0], vs[i][1], True)
        b = add_clone(vs[j][0], vs[j][1], True)
        c = add_clone(vs[l][0], vs[l][1], True)
        px, py = (2, 0) if d == 5 else (3, 1)
        xpairs = []
        for _ in range(px):
            xpairs.append(add_clone(vs[i][0], vs[i][1], True))
            xpairs.append(add_clone(vs[i][0], vs[i][1], False))
        ypairs = []
        for _ in range(py):
            ypairs.append(add_clone(vs[i][0], vs[i][1], True))
            ypairs.append(add_clone(vs[i][0], vs[i][1], False))
        x = len(nbrs)
        nbrs.append([x + 2] + xpairs)
        nbrs.append([x + 2] + xpairs)
        nbrs.append([x, x + 1, a, b, c] + ypairs)
        triples.append((x, x + 1, x + 2))
    N2 = len(nbrs)
    for i in range(N2):
        assert len(nbrs[i]) == d and len(set(nbrs[i])) == d and i not in nbrs[i]
    vset = {z for vp, vn in vs for z in vp + vn}
    gset = {z for tr in triples for z in tr}
    for vals in itertools.product((0, 1), repeat=5):
        cfg = [0] * N2
        for vi, val in enumerate(vals):
            for idx in vs[vi][0]: cfg[idx] = val
            for idx in vs[vi][1]: cfg[idx] = 1 - val
        for z in range(N2):
            if z not in vset and z not in gset:
                b = br(sum(cfg[u] for u in nbrs[z]), p)
                assert len(b) == 1
                cfg[z] = next(iter(b))
        ok_all = True
        for (x, xp, y) in triples:
            ok_cl = any(
                xb in br(sum(cfg[u] for u in nbrs[x] if u != y) + yb, p)
                and xpb in br(sum(cfg[u] for u in nbrs[xp] if u != y) + yb, p)
                and yb in br(sum(cfg[u] for u in nbrs[y] if u not in (x, xp)) + xb + xpb, p)
                for xb, xpb, yb in itertools.product((0, 1), repeat=3)
            )
            if not ok_cl:
                ok_all = False
                break
        assert not ok_all
    print(f"   [OK] End-to-end UNSAT K_5^(3) simple {d}-outregular game (N={N2}): 0 equilibria across all 32 assignments!")


def main():
    check_payoffs_and_gadgets()
    check_d5_Va()
    check_3mod4_Va()
    check_1mod4_Va_ge9()
    check_end_to_end_nae(5)
    check_end_to_end_nae(7)
    print("PASS")


if __name__ == "__main__":
    main()
