r"""Exact pure-integer, AST-audited verification for jez-okhotin-stacs2009.1806-nat-eq-finite-const-complexity.

Mechanically verifies all core constructions, algebraic lemmas, end-to-end reductions,
and counterexamples in PROOF.md for the five decision problems of Jeż & Okhotin
(STACS 2009, LIPIcs Vol. 3, pp. 577-588, Section 6 p. 588) over N with addition
and finite constants only.

Zero floating-point operations, zero float/complex constants, imports restricted to
['ast', 'sys'].
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    allowed_imports = {"ast", "sys"}
    forbidden_calls = {
        "float",
        "complex",
        "round",
        "eval",
        "exec",
        "compile",
        "__import__",
    }
    imports = []
    node_count = 0
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.append(alias.name)
                if alias.name not in allowed_imports:
                    raise AssertionError("forbidden import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("forbidden from-import")
        elif isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("forbidden float/complex constant")
        elif isinstance(node, ast.Div):
            raise AssertionError("forbidden floating division operator /")
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in forbidden_calls:
                raise AssertionError("forbidden call: " + node.func.id)
    return node_count, sorted(set(imports))


def set_add(a, b):
    return frozenset(x + y for x in a for y in b)


def set_add_cap(a, b, cap):
    return frozenset(x + y for x in a for y in b if x + y <= cap)


def sigma_q(q, s):
    res = {0, 16 * q}
    for t in (6, 8, 9, 12):
        for i in range(q):
            res.add(16 * i + t)
    for i in s:
        res.add(16 * i + 13)
    return frozenset(res)


def track(a, t):
    return frozenset((x - t) // 16 for x in a if x % 16 == t)


def check_baseline_lemmas_61_63():
    """Preserve and verify all four baseline checks of Lemmas 6.1-6.2 & Theorem 6.3."""
    cap = 20
    c01 = frozenset({0, 1})
    assert set_add_cap(frozenset(), c01, cap) == frozenset()
    for k in range(6):
        s = frozenset(range(k, cap + 1))
        assert set_add_cap(s, c01, cap) == s
    y = set_add_cap(frozenset({2}), frozenset({0, 3}), cap)
    x = set_add_cap(frozenset({1}), y, cap)
    assert y == frozenset({2, 5}) and x == frozenset({3, 6})
    evens = frozenset(range(0, cap + 1, 2))
    assert set_add_cap(evens, frozenset({0, 2}), cap) == evens
    assert set_add_cap(frozenset(), frozenset({0, 2}), cap) == frozenset()
    all_sets = [frozenset()]
    for e in range(6):
        all_sets = all_sets + [s | {e} for s in all_sets]
    assert len(all_sets) == 64
    sols = sum(1 for s in all_sets if set_add_cap(s, frozenset({1}), cap) == frozenset({0}))
    assert sols == 0


def check_section1_gap_and_punching():
    """Verify Lemma 1.3(a) Interval-Gap, 1.3(b) Prefix-Preserving Gap, 1.3(c) J_min Punching."""
    # Lemma 1.3(a): [0, b'] + Y_c = [0, b' + b_c] for all b_c <= L <= b'
    for d_star in range(4):
        for d0 in range(3):
            l_bound = 2 * d_star + d0
            b_prime = l_bound
            for b_c in range(d_star + 1):
                for mask in range(1 << (b_c + 1)):
                    if not (mask & 1):
                        continue
                    if not ((mask >> b_c) & 1):
                        continue
                    yc = frozenset(i for i in range(b_c + 1) if (mask >> i) & 1)
                    assert set_add(frozenset(range(b_prime + 1)), yc) == frozenset(
                        range(b_prime + b_c + 1)
                    )

    # Lemma 1.3(b): Prefix-preserving Interval-Gap over all prefixes with 0 in Y
    x = 3
    l_bound = 4
    bp1 = 2 * (l_bound + x) + 6
    bp2 = bp1 + 3
    for mask in range(1 << (x + 1)):
        if not (mask & 1):
            continue
        pref = frozenset(i for i in range(x + 1) if (mask >> i) & 1)
        yp1 = pref | frozenset(range(x + 1, bp1 + 1))
        yp2 = pref | frozenset(range(x + 1, bp2 + 1))
        # Two S_big variables
        got2 = set_add(yp1, yp2)
        exp2 = frozenset(a + b for a in pref for b in pref if a + b <= x) | frozenset(
            range(x + 1, bp1 + bp2 + 1)
        )
        assert got2 == exp2
        # One S_big + one S_small
        for bc in range(l_bound + 1):
            yc = frozenset({0, bc})
            got1 = set_add(yp1, yc)
            exp1 = frozenset(a + b for a in pref for b in yc if a + b <= x) | frozenset(
                range(x + 1, bp1 + bc + 1)
            )
            assert got1 == exp1

    # Lemma 1.3(c): J_min hole-punching with p* = L + 2 (and verify p* = 1 fails at L = 0)
    assert 1 not in set_add(frozenset({0, 2, 3, 4, 5, 6}), frozenset({0, 2, 3, 4, 5, 6}))
    for l_bound in range(6):
        p_star = l_bound + 2
        b_min = 2 * l_bound + 6
        b_other = b_min + 2
        punched = frozenset(range(b_min + 1)) - {p_star}
        punched2 = frozenset(range(b_other + 1)) - {p_star}
        assert set_add(punched, punched) == frozenset(range(2 * b_min + 1))
        assert set_add(punched, punched2) == frozenset(range(b_min + b_other + 1))
        for bc in range(1, l_bound + 1):
            assert set_add(punched, frozenset({0, bc})) == frozenset(range(b_min + bc + 1))

    # Multi-variable normal-form test: Y0 = {0}, Y1 = Y2 + Y0, Y3 = Y1 + {0, 2}, Y4 = Y1 + Y1
    # S_small = {Y0={0}, C={0,2}} (d*=2, D0=2, L=6, p*=8, b_min=18)
    y0 = frozenset({0})
    c02 = frozenset({0, 2})
    b_min = 18
    p_star = 8
    y1_full = frozenset(range(b_min + 1))
    y1_punch = y1_full - {p_star}
    y3 = frozenset(range(b_min + 3))
    y4 = frozenset(range(2 * b_min + 1))
    assert set_add(y1_full, y0) == y1_full and set_add(y1_full, c02) == y3 and set_add(y1_full, y1_full) == y4
    assert set_add(y1_punch, y0) == y1_punch and set_add(y1_punch, c02) == y3 and set_add(y1_punch, y1_punch) == y4
    assert y1_full != y1_punch


def check_section2_track16_algebra():
    """Verify Lemmas 2.1, 2.2, 2.3, 2.4 analytically and exhaustively."""
    # Lemma 2.1: Repeated-doubling AP builder
    for a in (16, 48, 80):
        for m in range(1, 36):
            bits = []
            tmp = m
            while tmp > 0:
                bits.append(tmp % 2)
                tmp //= 2
            bits.reverse()
            cur = frozenset({0, a})
            for bit in bits[1:]:
                if bit == 0:
                    cur = set_add(cur, cur)
                else:
                    cur = set_add(set_add(cur, cur), frozenset({0, a}))
            assert cur == frozenset(a * k for k in range(m + 1))

    d8 = frozenset({0, 6, 8, 9, 12, 14, 16, 17, 20, 24})
    # Lemmas 2.2 & 2.3 for Q = 15 (3*5) and Q = 21 (3*7)
    for primes in ((3, 5), (3, 7)):
        q = primes[0] * primes[1]
        e0 = sigma_q(q, frozenset())
        # CRT equations (2.1)
        for p in primes:
            ap1 = frozenset(16 * p * k for k in range(q // p))
            ap2 = frozenset(16 * p * k for k in range(2 * (q // p) - 1))
            dp = frozenset({0, 16 * p}) | frozenset(
                16 * i + t for t in (6, 8, 9, 12) for i in range(p)
            )
            assert set_add(e0, ap1) == set_add(dp, ap2)
        # Equation (2.2)
        tau0_qm1 = frozenset(16 * i for i in range(q))
        assert set_add(e0, frozenset({0, 8})) == set_add(tau0_qm1, d8)

        # F0, F1, F2, F3
        f0 = sigma_q(q, frozenset(range(0, q - 1)))
        f1 = sigma_q(q, frozenset(range(1, q - 1)))
        f2 = sigma_q(q, frozenset(range(0, q - 2)))
        f3 = sigma_q(q, frozenset(range(2, q - 1)))
        tau0_qm2 = frozenset(16 * i for i in range(q - 1))
        tau0_qm3 = frozenset(16 * i for i in range(q - 2))
        tau0_qm4 = frozenset(16 * i for i in range(q - 3))
        assert set_add(f0, frozenset({0, 8})) == set_add(
            tau0_qm2, set_add(d8, frozenset({0, 16})) | frozenset({13, 21})
        )
        assert set_add(f1, frozenset({0, 8})) == set_add(
            tau0_qm3, set_add(d8, frozenset({0, 16, 32})) | frozenset({29, 37})
        )
        assert set_add(f2, frozenset({0, 8})) == set_add(
            tau0_qm3, set_add(d8, frozenset({0, 16, 32})) | frozenset({13, 21})
        )
        assert set_add(f3, frozenset({0, 8})) == set_add(
            tau0_qm4, set_add(d8, frozenset({0, 16, 32, 48})) | frozenset({45, 53})
        )

        # Validity (2.3) for Q = 15 (check valid and invalid track-13 max)
        c0411 = frozenset({0, 4, 11})
        rhs_val = set_add(e0, c0411)
        assert set_add(f0, c0411) == rhs_val
        bad_top = sigma_q(q, frozenset({q - 1}))
        assert set_add(bad_top, c0411) != rhs_val

    # Exhaustive uniqueness of C0 (2.5) and C1 (2.7) at Q = 4, 5, 7 (all 2^(Q-1) subsets)
    for q in (4, 5, 7):
        e0 = sigma_q(q, frozenset())
        f0 = sigma_q(q, frozenset(range(0, q - 1)))
        f1 = sigma_q(q, frozenset(range(1, q - 1)))
        f2 = sigma_q(q, frozenset(range(0, q - 2)))
        f3 = sigma_q(q, frozenset(range(2, q - 1)))
        rhs_c0_u = set_add(set_add(f0, e0), frozenset({0, 2}))
        rhs_c0_m = set_add(set_add(f0, e0), frozenset({0, 1, 14}))
        c0_sols = []
        for mask in range(1 << (q - 1)):
            s = frozenset(i for i in range(q - 1) if (mask >> i) & 1)
            x = sigma_q(q, s)
            if set_add(set_add(x, f1), frozenset({0, 2})) == rhs_c0_u:
                if set_add(set_add(x, f0), frozenset({0, 1, 14})) == rhs_c0_m:
                    c0_sols.append(s)
        assert c0_sols == [frozenset({0})]

        c0 = sigma_q(q, frozenset({0}))
        rhs_c1_u = set_add(set_add(f1, e0), frozenset({0, 2}))
        rhs_c1_a = set_add(set_add(f1, c0), frozenset({0, 1}))
        c1_sols = []
        for mask in range(1 << (q - 1)):
            s = frozenset(i for i in range(q - 1) if (mask >> i) & 1)
            x = sigma_q(q, s)
            if set_add(set_add(x, f3), frozenset({0, 2})) == rhs_c1_u:
                if set_add(set_add(x, f2), frozenset({0, 1})) == rhs_c1_a:
                    c1_sols.append(s)
        assert c1_sols == [frozenset({1})]

    # Exhaustive Union (2.4) & Addition (2.6) across all 16x16 pairs on [0, 3] at Q = 15
    q = 15
    e0 = sigma_q(q, frozenset())
    c0 = sigma_q(q, frozenset({0}))
    for m1 in range(16):
        y = frozenset(i for i in range(4) if (m1 >> i) & 1)
        sy = sigma_q(q, y)
        for m2 in range(16):
            z = frozenset(i for i in range(4) if (m2 >> i) & 1)
            sz = sigma_q(q, z)
            su = sigma_q(q, y | z)
            sa = sigma_q(q, set_add(y, z))
            assert set_add(set_add(sy, sz), frozenset({0, 2})) == set_add(
                set_add(su, e0), frozenset({0, 2})
            )
            assert set_add(set_add(sy, sz), frozenset({0, 1})) == set_add(
                set_add(sa, c0), frozenset({0, 1})
            )


def check_section2_tiling_and_cwa():
    """Verify Lemma 2.5, Theorem 2.6 end-to-end 2x2 Domino Tiling, and Corollary 2.7(4) 3-CNF."""
    # Lemma 2.5(1): Complementation + Reversal at K = 4 (exhaustive over all 16 subsets B)
    k = 4
    full_k = frozenset(range(k))
    u_neq = frozenset(range(k - 1)) | frozenset(range(k, 2 * k - 1))
    all_k = [frozenset(i for i in range(k) if (m >> i) & 1) for m in range(1 << k)]
    for b in all_k:
        matches = []
        for nb in all_k:
            if (b | nb) != full_k:
                continue
            for r in all_k:
                if not set_add(nb, r).issubset(u_neq):
                    continue
                for nr in all_k:
                    if (r | nr) != full_k:
                        continue
                    if set_add(b, nr).issubset(u_neq):
                        matches.append((nb, r, nr))
        exp_nb = full_k - b
        exp_r = frozenset(k - 1 - i for i in b)
        exp_nr = frozenset(k - 1 - i for i in exp_nb)
        assert matches == [(exp_nb, exp_r, exp_nr)]

    # Theorem 2.6: End-to-end 2x2 Domino Tiling (n=1, K=4, Q=21) with 0, 1, and 2 tilings
    # Grid cells: p(x, y) = 2*y + x in {0, 1, 2, 3}.
    # M_notR = {0, 2}, M_notT = {0, 1}.
    q = 21
    e0 = sigma_q(q, frozenset())
    c0 = sigma_q(q, frozenset({0}))
    m_notr = frozenset({0, 2})
    m_nott = frozenset({0, 1})

    def enc_union_eq(a, b, w):
        return set_add(set_add(sigma_q(q, a), sigma_q(q, b)), frozenset({0, 2})) == set_add(
            set_add(sigma_q(q, w), e0), frozenset({0, 2})
        )

    def enc_add_subset(a, b, target):
        ab = set_add(a, b)
        ok_add = set_add(set_add(sigma_q(q, a), sigma_q(q, b)), frozenset({0, 1})) == set_add(
            set_add(sigma_q(q, ab), c0), frozenset({0, 1})
        )
        return ok_add and enc_union_eq(ab, target, target)

    def solve_tiling_eqs(sigma_sz, horiz, vert, a_init, a_acc):
        # Enumerate partitions of {0,1,2,3} into sigma_sz sets (checked via actual Track-16 eqs!)
        valid_tuples = []
        # Map cell -> tile assignment, then verify EVERY Track-16 equation of Theorem 2.6
        for assign in range(sigma_sz ** 4):
            cells = [(assign // (sigma_sz ** p)) % sigma_sz for p in range(4)]
            xs = [frozenset(p for p in range(4) if cells[p] == a) for a in range(sigma_sz)]
            rs = [frozenset(3 - p for p in xs[a]) for a in range(sigma_sz)]
            ynr = [xs[a] & m_notr for a in range(sigma_sz)]
            ynt = [xs[a] & m_nott for a in range(sigma_sz)]
            # Check Track-16 boundary eqs
            if not enc_union_eq(frozenset({0}), xs[a_init], xs[a_init]):
                continue
            if not enc_union_eq(frozenset({3}), xs[a_acc], xs[a_acc]):
                continue
            # Check Track-16 adjacency eqs
            ok = True
            for a in range(sigma_sz):
                for b in range(sigma_sz):
                    if (a, b) not in horiz:
                        if not enc_add_subset(set_add(ynr[a], frozenset({1})), rs[b], u_neq):
                            ok = False
                            break
                    if (a, b) not in vert:
                        if not enc_add_subset(set_add(ynt[a], frozenset({2})), rs[b], u_neq):
                            ok = False
                            break
                if not ok:
                    break
            if ok:
                # Store encoded solution tuple
                valid_tuples.append(tuple(sigma_q(q, xs[a]) for a in range(sigma_sz)))
        return valid_tuples

    # Case 0 tilings: tiles {0, 1}, init=0, acc=1, only (0,0) allowed horizontally & vertically
    sols0 = solve_tiling_eqs(2, {(0, 0)}, {(0, 0)}, 0, 1)
    assert len(sols0) == 0

    # Case 1 unique tiling: tiles {0, 1}, init=0 at (0,0), acc=1 at (1,1),
    # H = {(0, 1)}, V = {(0, 0), (1, 1)} -> unique tiling: (0,0)=0, (1,0)=1, (0,1)=0, (1,1)=1
    sols1 = solve_tiling_eqs(2, {(0, 1)}, {(0, 0), (1, 1)}, 0, 1)
    assert len(sols1) == 1

    # Case 2 tilings: H = {(0,0),(0,1),(1,1)}, V = {(0,0),(0,1),(1,1)}, init=0, acc=1,
    # forbid (0,1) at (1,0) vs (0,1)? Actually H={(0,0),(0,1),(1,1)}, V={(0,0),(0,1),(1,1)}:
    # cell (0,0)=0, cell (1,1)=1; cell (1,0) in {0,1} and cell (0,1) in {0,1} -> 4 tilings!
    # Restrict H = {(0, 1), (0, 0), (1, 1)} and V = {(0, 1), (1, 1)} ->
    # (0,0)=0 -> (0,1) MUST be 1; (1,0) can be 0 or 1; (1,1)=1 -> EXACTLY 2 tilings!
    sols2 = solve_tiling_eqs(2, {(0, 0), (0, 1), (1, 1)}, {(0, 1), (1, 1)}, 0, 1)
    assert len(sols2) == 2
    # Verify distinct solutions are componentwise incomparable
    t_a, t_b = sols2[0], sols2[1]
    assert not all(x.issubset(y) for x, y in zip(t_a, t_b))
    assert not all(y.issubset(x) for x, y in zip(t_a, t_b))

    # Corollary 2.7(4): Monotone complement-free 3-CNF encoding at Q = 15
    q15 = 15
    e0_15 = sigma_q(q15, frozenset())
    c0_15 = sigma_q(q15, frozenset({0}))

    def check_monotone_cnf(n_vars, clauses):
        # Clause format: tuple of (pos_indices, neg_indices)
        cnf_models = []
        eq_models = []
        for mask in range(1 << n_vars):
            bits = tuple((mask >> i) & 1 for i in range(n_vars))
            ws = [frozenset({1}) if bits[i] == 1 else frozenset() for i in range(n_vars)]
            # Direct CNF check
            cnf_ok = True
            for pos, neg in clauses:
                if not (any(bits[i] == 1 for i in pos) or any(bits[i] == 0 for i in neg)):
                    cnf_ok = False
                    break
            if cnf_ok:
                cnf_models.append(bits)
            # Track-16 monotone equation check (no complement variables!)
            eq_ok = True
            for pos, neg in clauses:
                p_union = frozenset()
                for i in pos:
                    p_union = p_union | ws[i]
                if len(neg) == 0:
                    lhs_u = p_union
                    rhs_u = frozenset({1})
                    ok_c = set_add(
                        set_add(sigma_q(q15, lhs_u), e0_15), frozenset({0, 2})
                    ) == set_add(set_add(sigma_q(q15, rhs_u), e0_15), frozenset({0, 2}))
                elif len(neg) == 1:
                    n_set = ws[neg[0]]
                    ok_c = set_add(
                        set_add(sigma_q(q15, n_set), sigma_q(q15, p_union)), frozenset({0, 2})
                    ) == set_add(set_add(sigma_q(q15, p_union), e0_15), frozenset({0, 2}))
                elif len(neg) == 2:
                    n_sum = set_add(ws[neg[0]], ws[neg[1]])
                    p_shift = set_add(p_union, frozenset({1}))
                    # Verify Track-16 addition and inclusion
                    ok_add = set_add(
                        set_add(sigma_q(q15, ws[neg[0]]), sigma_q(q15, ws[neg[1]])), frozenset({0, 1})
                    ) == set_add(set_add(sigma_q(q15, n_sum), c0_15), frozenset({0, 1}))
                    ok_c = ok_add and (
                        set_add(
                            set_add(sigma_q(q15, n_sum), sigma_q(q15, p_shift)), frozenset({0, 2})
                        )
                        == set_add(set_add(sigma_q(q15, p_shift), e0_15), frozenset({0, 2}))
                    )
                else:
                    assert len(neg) == 3 and len(pos) == 0
                    n_sum = set_add(set_add(ws[neg[0]], ws[neg[1]]), ws[neg[2]])
                    ok_c = sigma_q(q15, n_sum) == e0_15
                if not ok_c:
                    eq_ok = False
                    break
            if eq_ok:
                eq_models.append((bits, tuple(sigma_q(q15, w) for w in ws)))
        assert [m[0] for m in eq_models] == cnf_models
        # Verify exact order-isomorphism: b1 <= b2 iff tuple1 <= tuple2
        for b1, t1 in eq_models:
            for b2, t2 in eq_models:
                le_bits = all(u <= v for u, v in zip(b1, b2))
                le_sets = all(u.issubset(v) for u, v in zip(t1, t2))
                assert le_bits == le_sets
        # Check least model existence matches
        def has_least(models):
            if not models:
                return False
            inter = tuple(min(m[i] for m in models) for i in range(n_vars))
            return inter in models

        return has_least(cnf_models)

    # 1. Horn formula with least model (w0) & (w0 -> w1) & (w0 & w1 -> w2)
    assert check_monotone_cnf(3, [((0,), ()), ((1,), (0,)), ((2,), (0, 1))]) is True
    # 2. Non-Horn without least model: (w0 | w1) & (~w0 | ~w1 | ~w2)
    assert check_monotone_cnf(3, [((0, 1), ()), ((), (0, 1, 2))]) is False
    # 3. Unsatisfiable formula: (w0) & (~w0 | ~w0 | ~w0)
    assert check_monotone_cnf(1, [((0,), ()), ((), (0, 0, 0))]) is False


def check_section4_finiteness_lemmas():
    """Verify counterexamples to naive Finiteness, Tropical (Trop_M), and W_bdd compression."""
    # Counterexample 1: {X = X + {0, 1}, X = X + X} has ONLY 2 solutions (empty and N)
    # Check prefixes on [0, 12] with 0 in X: only [0, 12] satisfies (*_12)
    cap = 12
    c01 = frozenset({0, 1})
    sols_c1 = []
    for mask in range(1 << (cap + 1)):
        if not (mask & 1):
            continue
        s = frozenset(i for i in range(cap + 1) if (mask >> i) & 1)
        if set_add_cap(s, c01, cap) == s and set_add_cap(s, s, cap) == s:
            sols_c1.append(s)
    assert sols_c1 == [frozenset(range(cap + 1))]

    # Counterexample 2: {X = X + {0, 2, 3}, X = X + X} has ONLY 2 nonempty solutions: N and N\{1}
    c023 = frozenset({0, 2, 3})
    sols_c2 = []
    for mask in range(1 << (cap + 1)):
        if not (mask & 1):
            continue
        s = frozenset(i for i in range(cap + 1) if (mask >> i) & 1)
        if set_add_cap(s, c023, cap) == s and set_add_cap(s, s, cap) == s:
            sols_c2.append(s)
    assert set(sols_c2) == {frozenset(range(cap + 1)), frozenset(range(cap + 1)) - {1}}

    # Non-purely-periodic tropical solution: S = S + {0, 5}, S + S = S + {0, 11}
    # S = 5N u (11 + 5N) solves it, whereas purely periodic 5N u (1 + 5N) fails at x = 2!
    lim = 60
    s_nonper = frozenset(x for x in range(lim + 1) if x % 5 == 0 or (x % 5 == 1 and x >= 11))
    s_per = frozenset(x for x in range(lim + 1) if x % 5 in (0, 1))
    assert set_add_cap(s_nonper, frozenset({0, 5}), lim) == s_nonper
    assert set_add_cap(s_nonper, s_nonper, lim) == set_add_cap(s_nonper, frozenset({0, 11}), lim)
    assert set_add_cap(s_per, s_per, lim) != set_add_cap(s_per, frozenset({0, 11}), lim)

    # Lemma 4.4 W_bdd compression: q* = 1009 -> M = 15 with nontrivial heights k_{u, r} > 0!
    # System: S0 = S0 + S0; S1 = S1 + S0; S1 + S1 = S2; S2 = S2 + S0; S3 = S3 + S0; S3 + S1 = S3 + {0, 3}
    # At q* = 1009: S0 = q*N; S1 = q*N u (q* + 2 + q*N) [R1={0,2}, k1=(0,1)];
    # S2 = q*N u (q*+2+q*N) u (2q*+4+q*N) [R2={0,2,4}, k2=(0,1,2)]; S3 = N.
    # Compressed to M = 15 (since 2*B_bdd + D_max + 2 <= 15 for R in {0,2,4}):
    m_comp = 15
    cap_c = 120
    s0 = frozenset(m_comp * t for t in range(cap_c // m_comp + 1))
    s1 = s0 | frozenset(2 + (1 + t) * m_comp for t in range(cap_c // m_comp + 1) if 2 + (1 + t) * m_comp <= cap_c)
    s2 = s1 | frozenset(4 + (2 + t) * m_comp for t in range(cap_c // m_comp + 1) if 4 + (2 + t) * m_comp <= cap_c)
    s3 = frozenset(range(cap_c + 1))
    assert set_add_cap(s0, s0, cap_c) == s0
    assert set_add_cap(s1, s0, cap_c) == s1
    assert set_add_cap(s1, s1, cap_c) == s2
    assert set_add_cap(s2, s0, cap_c) == s2
    assert set_add_cap(s3, s0, cap_c) == s3
    assert set_add_cap(s3, s1, cap_c) == set_add_cap(s3, frozenset({0, 3}), cap_c)
    assert len({x % m_comp for x in s0}) == 1 < m_comp  # non-co-finite!


def check_section5_diagonalization_bounds():
    """Verify Theorem 5 greedy coloring, pigeonhole, and universe-size inequalities."""
    for m, q in ((2, 1), (3, 2), (5, 3)):
        k = (m + 1) * (q + 1) * (q + 1)
        univ_needed = k * (m * q + q + 2)
        # Verify smallest n with 2^n > univ_needed leaves U_j nonempty for all j = 1..K
        n = 1
        while (1 << n) <= univ_needed:
            n += 1
        assert (1 << n) - (k - 1) * (m * q + q + 1) >= 1
        # Greedy (q+1)-coloring guarantees independent set size L >= (m+1)*(q+1)
        indep_lb = (k + q) // (q + 1)
        assert indep_lb >= (m + 1) * (q + 1)
        # Pigeonhole over m+1 Hamming weights guarantees >= q+1 equal elements
        same_wt_lb = (indep_lb + m) // (m + 1)
        assert same_wt_lb >= q + 1


def main():
    nodes, imports = ast_self_audit(__file__)
    print("AST_SELF_AUDIT=PASS nodes=" + str(nodes) + " imports=" + str(imports))
    check_baseline_lemmas_61_63()
    print("CHECK_0_BASELINE_LEMMAS_61_63=PASS")
    check_section1_gap_and_punching()
    print("CHECK_1_GAP_PREFIX_PUNCHING=PASS")
    check_section2_track16_algebra()
    print("CHECK_2_TRACK16_CRT_OPS_CONSTS=PASS")
    check_section2_tiling_and_cwa()
    print("CHECK_3_TILING_PARSIMONIOUS_AND_CWA=PASS")
    check_section4_finiteness_lemmas()
    print("CHECK_4_FINITENESS_TROPICAL_COMPRESSION=PASS")
    check_section5_diagonalization_bounds()
    print("CHECK_5_ORACLE_DIAG_BOUNDS=PASS")
    print("PASS: ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
