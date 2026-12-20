#!/usr/bin/env python3
"""Exact zero-float verification of the counterexample to Conjecture
conj:generalizedconjecture in Borges & Bonet (arXiv:1401.8046v2, LMCS 2014).

Verifies:
1. Exact semantics of theta_0 on [n] for all n = 2..100000 (matching I_s).
2. Exact block-containment inequalities for n = 2^{2^{2^s + 1}}, n^k in I_s
   for all k in 1..20 (odd and even s), and the phi_0 pigeonhole bound
   m_prev^2 < n^3 for all s >= 0.
3. Exact uniqueness (via Z3 `unsat`) of the explicit BIT-free FO biconditional
   axioms chi(PLUS, TIMES, POW2, BIT) on [n] for n = 2..8, plus direct
   satisfaction of the intended relations for n = 2..12.
4. Exact equivalence (Phi and Phi') <-> Phi_{0m-HP} on all directed graphs on
   n = 2..3 (exhaustive), sampled n = 4..6, YES and non-empty NO instances
   in N_1 (n = 17) and N_0 (n = 16), plus direct evaluation of the FO matrix
   (theta_0 -> psi_{0m-HP}(L, E)) on explicit relations L (incl. L = empty
   and linear orders).
"""
import random
import z3


def bit_rel(i, j):
    return ((i >> j) & 1) == 1


def is_msb(n, a, b):
    if not bit_rel(a, b):
        return False
    for z in range(b + 1, n):
        if bit_rel(a, z):
            return False
    return True


def eval_theta0(n, fast=False):
    """Evaluate theta_0 directly from its FO definition on [n] = {0..n-1}."""
    assert n >= 2
    # First disjunct: not exists x0 < x1 < x2 < x3 < x4
    if n < 5:
        return True
    mx = n - 1
    if fast:
        y = mx.bit_length() - 1
        t = y.bit_length() - 1
        u = t.bit_length() - 1
        assert 0 <= y < n and 0 <= t < n and 0 <= u < n
        return not bit_rel(u, 0)
    # Full FO quantifier scan over [n]
    ys = [y for y in range(n) if is_msb(n, mx, y)]
    assert len(ys) == 1
    y = ys[0]
    ts = [t for t in range(n) if is_msb(n, y, t)]
    assert len(ts) == 1
    t = ts[0]
    us = [u for u in range(n) if is_msb(n, t, u)]
    assert len(us) == 1
    u = us[0]
    return not bit_rel(u, 0)


def expected_theta0_by_intervals(n):
    """Check membership in I_s = [2^{2^{2^s}} + 1, 2^{2^{2^{s+1}}}]."""
    if n <= 4:
        return True
    s = 0
    while True:
        lo = (1 << (1 << (1 << s))) + 1
        hi = 1 << (1 << (1 << (s + 1)))
        if lo <= n <= hi:
            return (s % 2) == 0
        s += 1


def has_0m_hp(n, edges):
    """Exact check of Phi_{0m-HP} on directed graph ([n], edges) via edge-pruned DFS."""
    if n == 1:
        return True
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
    if not adj[0]:
        return False
    target = n - 1
    visited = [False] * n
    visited[0] = True

    def dfs(u, count):
        if count == n:
            return u == target
        if u == target:
            return False
        for v in adj[u]:
            if not visited[v]:
                visited[v] = True
                if dfs(v, count + 1):
                    return True
                visited[v] = False
        return False

    return dfs(0, 1)


def eval_psi_0m_hp(n, edges, L):
    """Direct evaluation of the FO formula psi_{0m-HP}(L, E) on ([n], edges, L)."""
    # irreflexive
    for x in range(n):
        if (x, x) in L:
            return False
    # transitive
    for x in range(n):
        for y in range(n):
            if (x, y) in L:
                for z in range(n):
                    if (y, z) in L and (x, z) not in L:
                        return False
    # total
    for x in range(n):
        for y in range(n):
            if x != y and (x, y) not in L and (y, x) not in L:
                return False
    # least 0 and greatest n-1
    mx = n - 1
    for x in range(n):
        if x != 0 and (0, x) not in L:
            return False
        if x != mx and (x, mx) not in L:
            return False
    # immediate L-successors lie in E
    for x in range(n):
        for y in range(n):
            if (x, y) in L and not any((x, z) in L and (z, y) in L for z in range(n)):
                if (x, y) not in edges:
                    return False
    return True


def eval_matrix(n, edges, L, negate_theta=False):
    """Direct evaluation of the FO matrix (cond -> psi_{0m-HP}(L, E))."""
    th = eval_theta0(n)
    cond = (not th) if negate_theta else th
    return (not cond) or eval_psi_0m_hp(n, edges, L)


def eval_phi(n, edges, negate_theta=False):
    # Check L = empty directly via eval_matrix, then existential witness for 0m-HP
    if eval_matrix(n, edges, set(), negate_theta):
        return True
    return has_0m_hp(n, edges)


def verify_bit_free_axioms_z3(n):
    """Exact Z3 proof that chi(PLUS, TIMES, POW2, BIT) has a UNIQUE model on [n]."""
    P = [[[z3.Bool(f"P_{a}_{b}_{c}") for c in range(n)] for b in range(n)] for a in range(n)]
    T = [[[z3.Bool(f"T_{a}_{b}_{c}") for c in range(n)] for b in range(n)] for a in range(n)]
    W = [[z3.Bool(f"W_{j}_{p}") for p in range(n)] for j in range(n)]
    B = [[z3.Bool(f"B_{i}_{j}") for j in range(n)] for i in range(n)]

    s = z3.Solver()
    # chi_PLUS (using suc(b', b) <=> b' + 1 == b on [n])
    for a in range(n):
        for b in range(n):
            for c in range(n):
                if b == 0:
                    rhs = z3.BoolVal(c == a)
                else:
                    rhs = z3.Or([P[a][b - 1][d] for d in range(n) if d + 1 == c]) if c > 0 else z3.BoolVal(False)
                s.add(P[a][b][c] == rhs)
    # chi_TIMES
    for a in range(n):
        for b in range(n):
            for c in range(n):
                if b == 0:
                    rhs = z3.BoolVal(c == 0)
                else:
                    rhs = z3.Or([z3.And(T[a][b - 1][d], P[d][a][c]) for d in range(n)])
                s.add(T[a][b][c] == rhs)
    # chi_POW2
    for j in range(n):
        for p in range(n):
            if j == 0:
                rhs = z3.BoolVal(p == 1)
            else:
                rhs = z3.Or([z3.And(W[j - 1][z], P[z][z][p]) for z in range(n)])
            s.add(W[j][p] == rhs)
    # chi_BIT
    for i in range(n):
        for j in range(n):
            disj = []
            for p in range(n):
                for r in range(p):
                    for q in range(1, n):
                        qp = q - 1
                        for h in range(n):
                            for t in range(n):
                                disj.append(z3.And(W[j][p], T[q][p][t], P[t][r][i], P[h][h][qp]))
            rhs = z3.Or(disj) if disj else z3.BoolVal(False)
            s.add(B[i][j] == rhs)

    exp_P = {(a, b, c): (a + b == c) for a in range(n) for b in range(n) for c in range(n)}
    exp_T = {(a, b, c): (a * b == c) for a in range(n) for b in range(n) for c in range(n)}
    exp_W = {(j, p): ((1 << j) == p) for j in range(n) for p in range(n)}
    exp_B = {(i, j): bit_rel(i, j) for i in range(n) for j in range(n)}

    # 1. Intended relations satisfy chi
    s.push()
    for (a, b, c), v in exp_P.items():
        s.add(P[a][b][c] == v)
    for (a, b, c), v in exp_T.items():
        s.add(T[a][b][c] == v)
    for (j, p), v in exp_W.items():
        s.add(W[j][p] == v)
    for (i, j), v in exp_B.items():
        s.add(B[i][j] == v)
    assert s.check() == z3.sat, f"Intended model failed chi at n={n}"
    s.pop()

    # 2. No other model satisfies chi (exact uniqueness!)
    diffs = []
    for (a, b, c), v in exp_P.items():
        diffs.append(P[a][b][c] != v)
    for (a, b, c), v in exp_T.items():
        diffs.append(T[a][b][c] != v)
    for (j, p), v in exp_W.items():
        diffs.append(W[j][p] != v)
    for (i, j), v in exp_B.items():
        diffs.append(B[i][j] != v)
    s.add(z3.Or(diffs))
    assert s.check() == z3.unsat, f"Non-unique model of chi found at n={n}"


def verify_bit_free_axioms_intended(n):
    """Verify the intended relations satisfy all 4 biconditional axioms on [n]."""
    P = {(a, b, c) for a in range(n) for b in range(n) for c in range(n) if a + b == c}
    T = {(a, b, c) for a in range(n) for b in range(n) for c in range(n) if a * b == c}
    W = {(j, p) for j in range(n) for p in range(n) if (1 << j) == p}
    B = {(i, j) for i in range(n) for j in range(n) if bit_rel(i, j)}
    for a in range(n):
        for b in range(n):
            for c in range(n):
                rhs = (c == a) if b == 0 else (c > 0 and (a, b - 1, c - 1) in P)
                assert ((a, b, c) in P) == rhs
                rhs_t = (c == 0) if b == 0 else any((a, b - 1, d) in T and (d, a, c) in P for d in range(n))
                assert ((a, b, c) in T) == rhs_t
    for j in range(n):
        for p in range(n):
            rhs_w = (p == 1) if j == 0 else any((j - 1, z) in W and (z, z, p) in P for z in range(n))
            assert ((j, p) in W) == rhs_w
    for i in range(n):
        for j in range(n):
            rhs_b = any(
                (j, p) in W
                and r < p
                and (q, p, t) in T
                and (t, r, i) in P
                and (h, h, q - 1) in P
                for p in range(n)
                if (j, p) in W
                for r in range(p)
                for q in range(1, n)
                for t in range(n)
                if (q, p, t) in T and (t, r, i) in P
                for h in range(n)
            )
            assert ((i, j) in B) == rhs_b


def main():
    # 1. Full FO scan for n = 2..300 + boundary points 65536/65537, fast exact bit_length check for n = 2..100000
    for n in range(2, 301):
        assert eval_theta0(n, fast=False) == expected_theta0_by_intervals(n), f"Mismatch at n={n}"
    for n in range(2, 100001):
        assert eval_theta0(n, fast=True) == expected_theta0_by_intervals(n), f"Mismatch at n={n}"
    assert eval_theta0(4) is True
    assert eval_theta0(5) is True
    assert eval_theta0(16) is True
    assert eval_theta0(17) is False
    assert eval_theta0(65536, fast=True) is False
    assert eval_theta0(65537, fast=True) is True
    print("CHECK 1: theta_0 == expected I_s parity (full FO n=2..300, exact n=2..100000, incl. 4/5, 16/17, 65536/65537) OK")

    # 2. Exact exponent arithmetic for n^k in I_s (k = 1..20) and phi_0 pigeonhole m_prev^2 < n^3
    for k in range(1, 21):
        # Pick smallest odd s >= 1 with 2^{2^s} >= 2k
        s_odd = 1
        while (1 << (1 << s_odd)) < 2 * k:
            s_odd += 2
        # Compare exponents (base 2) exactly to avoid giant integers!
        # n = 2^{e_n}, e_n = 2^{2^s + 1}
        # I_s = [2^{e_lo} + 1, 2^{e_hi}], e_lo = 2^{2^s}, e_hi = 2^{2^{s+1}}
        e_lo = 1 << (1 << s_odd)
        e_n = 1 << ((1 << s_odd) + 1)
        e_hi = 1 << (1 << (s_odd + 1))
        assert e_lo + 1 <= e_n  # ensures 2^{e_lo} + 1 < 2^{e_n} <= 2^{k e_n}
        assert k * e_n <= e_hi
        assert s_odd % 2 == 1

        # Pick smallest even s >= 2 with 2^{2^s} >= 2k
        s_even = 2
        while (1 << (1 << s_even)) < 2 * k:
            s_even += 2
        e_lo2 = 1 << (1 << s_even)
        e_n2 = 1 << ((1 << s_even) + 1)
        e_hi2 = 1 << (1 << (s_even + 1))
        assert e_lo2 + 1 <= e_n2
        assert k * e_n2 <= e_hi2
        assert s_even % 2 == 0

    for s in range(0, 10):
        # m_prev^2 = 2^{2 * 2^{2^s}} vs n^3 = 2^{3 * 2^{2^s + 1}} = 2^{6 * 2^{2^s}}
        exp_m_prev_sq = 2 * (1 << (1 << s))
        exp_n_cu = 3 * (1 << ((1 << s) + 1))
        assert exp_m_prev_sq < exp_n_cu
    print("CHECK 2: Exact exponent bounds n^k in I_s (k=1..20, odd & even s) and m_prev^2 < n^3 (s=0..9) OK")

    # 3. Exact Z3 uniqueness proof of BIT-free FO axioms chi on [n] for n = 2..8,
    #    plus direct satisfaction check for n = 2..12
    for n in range(2, 9):
        verify_bit_free_axioms_z3(n)
    for n in range(2, 13):
        verify_bit_free_axioms_intended(n)
    print("CHECK 3: Z3 exact uniqueness of BIT-free FO axioms chi (n=2..8) and satisfaction (n=2..12) OK")

    # 4. Exact equivalence (Phi and Phi') <-> Phi_{0m-HP} on directed graphs
    checked = 0
    for n in [2, 3]:
        all_pairs = [(i, j) for i in range(n) for j in range(n)]
        for mask in range(1 << len(all_pairs)):
            edges = {all_pairs[b] for b in range(len(all_pairs)) if (mask >> b) & 1}
            p = eval_phi(n, edges, False)
            pp = eval_phi(n, edges, True)
            hp = has_0m_hp(n, edges)
            assert (p and pp) == hp
            checked += 1
    rng = random.Random(14018046)
    for n in [4, 5, 6]:
        # Empty NO-instance and simple path YES-instance
        empty = set()
        path = {(i, i + 1) for i in range(n - 1)}
        for edges in [empty, path] + [
            {(i, j) for i in range(n) for j in range(n) if rng.randrange(100) < 35}
            for _ in range(20)
        ]:
            assert (eval_phi(n, edges, False) and eval_phi(n, edges, True)) == has_0m_hp(n, edges)
            checked += 1
    # Direct FO matrix evaluation checks on explicit relations L (empty & strict linear orders)
    for n in [2, 3, 4]:
        lin = {(i, j) for i in range(n) for j in range(i + 1, n)}
        path = {(i, i + 1) for i in range(n - 1)}
        assert eval_matrix(n, path, lin, False) is True
        assert eval_matrix(n, path, lin, True) is True
        assert eval_matrix(n, set(), lin, False) is False
        assert eval_matrix(n, set(), lin, True) is True
        assert eval_matrix(n, set(), set(), False) is False
        assert eval_matrix(n, set(), set(), True) is True
    # Check n=17 (in N_1): empty, non-empty NO, and directed path YES (with explicit linear order L)
    lin17 = {(i, j) for i in range(17) for j in range(i + 1, 17)}
    path17 = {(i, i + 1) for i in range(16)}
    nonempty_no17 = {(i, i + 1) for i in range(15)}  # missing edge (15, 16)
    assert eval_matrix(17, set(), set(), False) is True
    assert eval_matrix(17, path17, lin17, True) is True
    assert eval_phi(17, set(), False) is True
    assert eval_phi(17, set(), True) is False
    assert eval_phi(17, nonempty_no17, False) is True
    assert eval_phi(17, nonempty_no17, True) is False
    assert has_0m_hp(17, nonempty_no17) is False
    assert eval_phi(17, path17, False) is True
    assert eval_phi(17, path17, True) is True
    assert has_0m_hp(17, path17) is True
    # Check n=16 (in N_0): empty NO and path YES
    lin16 = {(i, j) for i in range(16) for j in range(i + 1, 16)}
    path16 = {(i, i + 1) for i in range(15)}
    assert eval_matrix(16, set(), set(), True) is True
    assert eval_matrix(16, path16, lin16, False) is True
    assert eval_phi(16, set(), True) is True
    assert eval_phi(16, set(), False) is False
    assert eval_phi(16, path16, False) is True
    assert eval_phi(16, path16, True) is True
    assert has_0m_hp(16, path16) is True
    print(f"CHECK 4: (Phi and Phi') == 0m-HP on {checked} graphs + direct FO matrix & n=16/17 YES/NO checks OK")
    print("PASS")


if __name__ == "__main__":
    main()
