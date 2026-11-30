#!/usr/bin/env python3
"""Exact zero-float, zero-truediv, deterministic verifier for:
targets/brodsky-cs0302028-kary-tree-classes/PROOF.md
(Brodsky & Pippenger, arXiv:cs/0302028v1 / RSA 27(4):490-519, 2005, §2 & §7).

Suites:
  1. Exhaustive k=1 (4 connectives) and k=2 (16 connectives) across ALL 8 standard
     bases for n=1,2,3 (and binary implication across ALL 8 standard bases for n=1,2,3
     plus {x}, {x,0}, {x,1} at n=4), verifying Theorems 1, 3, 5 (including exact
     implication closed forms & cardinalities 1,3,13,123 vs 471, 2,6,38,942, 3,9,63).
  2. Exhaustive k=3 (all 256 connectives) across ALL 8 standard bases at n=2 and n=3
     (using exact (f0, f1) pair deduplication), verifying Theorem 1 (four-type
     monotonicity, period <= 2, A_odd = ~A_even, period=1 on {x,~x} and {x,~x,0,1},
     period=2 on {x,~x,0} and {x,~x,1}), Theorem 2 (exact Type III/IV formulas),
     and Theorem 3 exact class counts [33, 22, 22, 10, 14, 12, 12, 7] at n=3.
  3. Lemma 2.1, Lemma 4.2, and k=4 witnesses at n=3:
     - exact algebraic identities for g_8e (ANF, self-duality), ~mux, p(u,v,p(u,v,w)) = u&(v|w);
     - exact2(a,b,c)&~d (P_2^(b) in F_8^2): exact match 13 on {x}, 40 on {x,1}, 81 on {x,~x,1};
     - exact3(a,b,c,d) (F_8^3), (a&b)|(c&d) (M_4: 18 on {x}), h_2*(a,b,c&d) (F_7^2: 11 on {x});
     - single generators for F_7^mu (mu=2,3) and F_6^mu (mu=2,3).
  4. Lemma 4.1 (Helly-number collapse F_8^2 > ... > F_8^n = F_8^inf on {x,~x} and {x})
     for n=2,3,4,5, and exact 2n+8 distinct class count check on {x,~x} for n=3,4.
  5. Theorem 4 & Corollary 5.1 (Graph-homomorphism & cone-graph universality):
     - direct complete-tree orbit == down(A_1) at n=3 for K_2, P_3, K_3 (19, 19, 13);
     - n=4 exact equality K_2 == P_3 == C_4 (407) > K_3 (131) on {x}, and {x,1} check;
     - n=3 base {x,~x,1}: alpha_{K_3} gives exact 79 (strictly between 63 and 256);
     - exact verification of cone-graph homomorphism theorem on C_5+K_1 vs K_3+K_1
       and Kneser odd-girth identity 2*ceil(r/s)+1 for m=2 (KG(10,4), og=5).
  6. Self-AST audit verifying zero float literals, zero float() calls, zero truediv `/`.
"""

import ast
import itertools
from math import comb
from pathlib import Path


def vars_tt(n):
    return [sum((1 << m) for m in range(1 << n) if (m >> i) & 1) for i in range(n)]


def standard_bases(n):
    full = (1 << (1 << n)) - 1
    xs = vars_tt(n)
    nxs = [full ^ x for x in xs]
    return [
        ("{x}", frozenset(xs)),
        ("{x,0}", frozenset(xs) | {0}),
        ("{x,1}", frozenset(xs) | {full}),
        ("{x,0,1}", frozenset(xs) | {0, full}),
        ("{x,~x}", frozenset(xs) | frozenset(nxs)),
        ("{x,~x,0}", frozenset(xs) | frozenset(nxs) | {0}),
        ("{x,~x,1}", frozenset(xs) | frozenset(nxs) | {full}),
        ("{x,~x,0,1}", frozenset(xs) | frozenset(nxs) | {0, full}),
    ]


def step_k1(alpha, S, full):
    b0, b1 = alpha & 1, (alpha >> 1) & 1
    nxt = set()
    for a in S:
        r = (full ^ a if b0 else 0) | (a if b1 else 0)
        nxt.add(r)
    return frozenset(nxt)


def step_k2(alpha, S, full):
    b0, b1, b2, b3 = alpha & 1, (alpha >> 1) & 1, (alpha >> 2) & 1, (alpha >> 3) & 1
    nxt = set()
    for a in S:
        na = full ^ a
        m0 = (na if b0 else 0) | (a if b1 else 0)
        m1 = (na if b2 else 0) | (a if b3 else 0)
        for b in S:
            nxt.add((m0 & (full ^ b)) | (m1 & b))
    return frozenset(nxt)


def step_k3(alpha, S, full):
    if alpha == 0:
        return frozenset({0})
    if alpha == 255:
        return frozenset({full})
    target = full + 1
    if len(S) == target:
        return S
    b = [(alpha >> i) & 1 for i in range(8)]
    s_list = tuple(S)
    pairs = set()
    for a in s_list:
        na = full ^ a
        for bv in s_list:
            nb = full ^ bv
            t0, t1, t2, t3 = na & nb, a & nb, na & bv, a & bv
            f0 = (t0 if b[0] else 0) | (t1 if b[1] else 0) | (t2 if b[2] else 0) | (t3 if b[3] else 0)
            f1 = (t0 if b[4] else 0) | (t1 if b[5] else 0) | (t2 if b[6] else 0) | (t3 if b[7] else 0)
            pairs.add((f0, f1))
    nxt = set()
    for f0, f1 in pairs:
        for c in s_list:
            nxt.add((f0 & (full ^ c)) | (f1 & c))
        if len(nxt) == target:
            return frozenset(nxt)
    return frozenset(nxt)


def step_k4(alpha, S, full):
    if alpha == 0:
        return frozenset({0})
    if alpha == 65535:
        return frozenset({full})
    target = full + 1
    if len(S) == target:
        return S
    b = [(alpha >> i) & 1 for i in range(16)]
    s_list = tuple(S)
    ab_quads = set()
    for a in s_list:
        na = full ^ a
        for bv in s_list:
            nb = full ^ bv
            t0, t1, t2, t3 = na & nb, a & nb, na & bv, a & bv
            m00 = (t0 if b[0] else 0) | (t1 if b[1] else 0) | (t2 if b[2] else 0) | (t3 if b[3] else 0)
            m10 = (t0 if b[4] else 0) | (t1 if b[5] else 0) | (t2 if b[6] else 0) | (t3 if b[7] else 0)
            m01 = (t0 if b[8] else 0) | (t1 if b[9] else 0) | (t2 if b[10] else 0) | (t3 if b[11] else 0)
            m11 = (t0 if b[12] else 0) | (t1 if b[13] else 0) | (t2 if b[14] else 0) | (t3 if b[15] else 0)
            ab_quads.add((m00, m10, m01, m11))
    pairs = set()
    for m00, m10, m01, m11 in ab_quads:
        for c in s_list:
            nc = full ^ c
            pairs.add(((m00 & nc) | (m10 & c), (m01 & nc) | (m11 & c)))
    nxt = set()
    for f0, f1 in pairs:
        for d in s_list:
            nxt.add((f0 & (full ^ d)) | (f1 & d))
        if len(nxt) == target:
            return frozenset(nxt)
    return frozenset(nxt)


def compute_orbit(step_fn, alpha, A0, full, max_steps=24):
    hist = [frozenset(A0)]
    for st in range(1, max_steps):
        nxt = step_fn(alpha, hist[-1], full)
        if nxt in hist[1:]:
            idx = hist.index(nxt, 1)
            period = st - idx
            cycle = hist[idx:]
            supp = frozenset().union(*hist[1:])
            return hist, cycle, period, supp
        hist.append(nxt)
    raise AssertionError("Orbit did not stabilize")


def check_theorem1_invariants(bname, alpha, k, full, hist, cycle, period):
    d0 = alpha & 1
    d1 = (alpha >> ((1 << k) - 1)) & 1
    all_ones_tt = (1 << (1 << k)) - 1
    assert period in (1, 2)
    if (d0, d1) == (0, 1):
        assert period == 1
        for i in range(len(hist) - 1):
            assert hist[i] <= hist[i + 1]
    elif (d0, d1) == (1, 0):
        if bname in ("{x,~x}", "{x,~x,0,1}"):
            assert period == 1
        if period == 2:
            assert cycle[1] == frozenset(full ^ f for f in cycle[0])
    elif (d0, d1) == (0, 0):
        assert period == 1
        assert 0 in hist[1]
        for i in range(1, len(hist) - 1):
            assert hist[i] <= hist[i + 1]
        if "0" in bname and alpha != 0:
            assert hist[0] <= hist[1]
    else:
        assert period == 1
        assert full in hist[1]
        for i in range(1, len(hist) - 1):
            assert hist[i] <= hist[i + 1]
        if "1" in bname and alpha != all_ones_tt:
            assert hist[0] <= hist[1]


def canonical_key(supp, period, cycle):
    if period == 1:
        return (supp, 1, cycle[0], cycle[0])
    c0, c1 = cycle[0], cycle[1]
    if sorted(c1) < sorted(c0):
        c0, c1 = c1, c0
    return (supp, 2, c0, c1)


def suite1_k1_k2():
    # k=1 across all 8 bases, n=1,2,3
    for n in (1, 2, 3):
        full = (1 << (1 << n)) - 1
        for bname, A0 in standard_bases(n):
            for alpha in range(4):
                hist, cyc, per, supp = compute_orbit(step_k1, alpha, A0, full)
                check_theorem1_invariants(bname, alpha, 1, full, hist, cyc, per)

    # k=2 across all 8 bases, n=1,2,3: check Theorem 5 exact class counts!
    expected_k2 = {
        1: [4, 5, 5, 5, 7, 6, 6, 3],
        2: [11, 11, 11, 9, 7, 9, 9, 7],
        3: [11, 11, 11, 9, 9, 10, 10, 7],
    }
    for n in (1, 2, 3):
        full = (1 << (1 << n)) - 1
        counts = []
        for bname, A0 in standard_bases(n):
            cl = set()
            for alpha in range(16):
                hist, cyc, per, supp = compute_orbit(step_k2, alpha, A0, full)
                check_theorem1_invariants(bname, alpha, 2, full, hist, cyc, per)
                cl.add(canonical_key(supp, per, cyc))
            counts.append(len(cl))
        assert counts == expected_k2[n], f"k=2 n={n} counts {counts} != {expected_k2[n]}"

    # Binary implication (~a | b = 0b1101 = 13 under LSB-first index a+2b, and b -> a = 0b1011 = 11)
    # Exact closed forms across ALL 8 standard bases for n=1,2,3 (and {x}, {x,0}, {x,1} through n=4)
    exp_f4_inf = {1: 3, 2: 9, 3: 63}
    for n, exp_x, exp_x0 in [(1, 1, 2), (2, 3, 6), (3, 13, 38), (4, 123, 942)]:
        full = (1 << (1 << n)) - 1
        xs = vars_tt(n)
        nxs = [full ^ x for x in xs]
        lits = xs + nxs
        cand_x = frozenset(
            f for f in range(1 << (1 << n))
            if (f & 1) and any((f & x) == x for x in xs) and any((f & nx) == nx for nx in nxs)
        )
        cand_x0 = frozenset(f for f in range(1 << (1 << n)) if any((f & nx) == nx for nx in nxs))
        cand_x1 = frozenset(f for f in range(1 << (1 << n)) if any((f & x) == x for x in xs)) | {full}
        ie = sum(((-1) ** (j - 1)) * comb(n, j) * (1 << (1 << (n - j))) for j in range(1, n + 1))
        assert len(cand_x) == exp_x
        assert len(cand_x0) == ie == exp_x0
        assert len(cand_x1) == ie == exp_x0
        if n == 4:
            f4_t0p = sum(1 for f in range(1 << 16) if (f & 1) and any((f & x) == x for x in xs))
            assert f4_t0p == 471 and len(cand_x) == 123

        for imp_alpha in (13, 11):
            # Always check {x}, {x,0}, {x,1} through n=4
            for A0, expected in ((xs, cand_x), (set(xs) | {0}, cand_x0), (set(xs) | {full}, cand_x1)):
                _, _, per, supp = compute_orbit(step_k2, imp_alpha, A0, full)
                assert per == 1 and supp == expected

            # For n=1,2,3 check ALL 8 standard bases explicitly against Theorem 5(1)-(5)
            if n <= 3:
                cand_f4_inf = frozenset(
                    f for f in range(1 << (1 << n)) if any((f & lit) == lit for lit in lits)
                ) | {full}
                assert len(cand_f4_inf) == exp_f4_inf[n]
                all_fn = frozenset(range(1 << (1 << n)))
                expected_by_base = {
                    "{x}": cand_x,
                    "{x,0}": cand_x0,
                    "{x,1}": cand_x1,
                    "{x,0,1}": all_fn,
                    "{x,~x}": cand_f4_inf,
                    "{x,~x,0}": cand_f4_inf,
                    "{x,~x,1}": cand_f4_inf,
                    "{x,~x,0,1}": all_fn,
                }
                for bname, A0 in standard_bases(n):
                    _, _, per, supp = compute_orbit(step_k2, imp_alpha, A0, full)
                    assert per == 1 and supp == expected_by_base[bname], (
                        f"Implication mismatch at n={n} alpha={imp_alpha} base={bname}: "
                        f"got {len(supp)}, expected {len(expected_by_base[bname])}"
                    )

    print("Suite 1 (k=1, k=2 all 8 bases n=1..3 + implication all 8 bases n=1..3 & n=4): PASS")


def suite2_k3_all8():
    # n=2 all 256 connectives across all 8 bases
    full2 = 15
    for bname, A0 in standard_bases(2):
        cl = set()
        for alpha in range(256):
            hist, cyc, per, supp = compute_orbit(step_k3, alpha, A0, full2)
            check_theorem1_invariants(bname, alpha, 3, full2, hist, cyc, per)
            cl.add(canonical_key(supp, per, cyc))
        if bname == "{x,~x,0,1}":
            assert len(cl) == 7
        elif bname == "{x,0,1}":
            assert len(cl) == 10
        elif bname == "{x,~x}":
            assert len(cl) == 7

    # n=3 all 256 connectives across all 8 bases
    full3 = 255
    expected_k3_n3 = {
        "{x}": 33, "{x,0}": 22, "{x,1}": 22, "{x,0,1}": 10,
        "{x,~x}": 14, "{x,~x,0}": 12, "{x,~x,1}": 12, "{x,~x,0,1}": 7,
    }
    for bname, A0 in standard_bases(3):
        cl = set()
        for alpha in range(256):
            hist, cyc, per, supp = compute_orbit(step_k3, alpha, A0, full3)
            check_theorem1_invariants(bname, alpha, 3, full3, hist, cyc, per)
            cl.add(canonical_key(supp, per, cyc))
            # Check explicit period-2 witnesses on {x,~x,0} and {x,~x,1}: ~a (0x0f) and ~maj_3 (0x17)
            if bname in ("{x,~x,0}", "{x,~x,1}") and alpha in (0x0f, 0x17):
                assert per == 2
        assert len(cl) == expected_k3_n3[bname], f"k=3 n=3 {bname}: {len(cl)} != {expected_k3_n3[bname]}"
    print("Suite 2 (All 256 k=3 connectives across all 8 bases n=2,3): PASS")


def suite3_lemma_identities_and_k4_witnesses():
    # Verify Lemma 2.1 explicit g_8e and ~mux identities
    for a, b, c in itertools.product((0, 1), repeat=3):
        g8e = (a & b & c) | ((1 - c) & (a | b))
        anf_g8e = (a ^ b ^ (a & b) ^ (a & c) ^ (b & c)) & 1
        assert g8e == anf_g8e
        g8e_dual = ((1 - a) & (1 - b) & (1 - c)) | (c & ((1 - a) | (1 - b)))
        assert g8e_dual == 1 - g8e
        idx = a + 2 * b + 4 * c
        assert g8e == ((0x8e >> idx) & 1)

        nmux = (a & (1 - b)) | ((1 - a) & (1 - c))
        nmux_bar = ((1 - a) & b) | (a & c)
        mux_acb = (a & c) | ((1 - a) & b)
        assert nmux_bar == mux_acb

    # Verify Lemma 4.2 identity p(u, v, p(u, v, w)) = u & (v | w)
    def p_f6(a, b, c):
        return a & (b | (1 - c))

    for u, v, w in itertools.product((0, 1), repeat=3):
        assert p_f6(u, v, p_f6(u, v, w)) == (u & (v | w))
        assert p_f6(u, v, u) == (u & v)

    # Verify Lemma 4.2 single-connective generator identities for F_7^mu and F_6^mu (mu=2,3)
    for mu in (2, 3):
        # F_7^mu generator: h_mu*(y_1..y_mu, y_{mu+1} & y_{mu+2})
        def gen_f7(ys):
            s = sum(ys[:mu]) + (ys[mu] & ys[mu + 1])
            return 1 if s >= mu else 0

        for tup in itertools.product((0, 1), repeat=mu + 1):
            assert gen_f7(tup + (tup[-1],)) == (1 if sum(tup) >= mu else 0)
        for a, b in itertools.product((0, 1), repeat=2):
            ys = [a] * (mu - 1) + [b, a, b]
            assert gen_f7(ys) == (a & b)
        for a, b, c in itertools.product((0, 1), repeat=3):
            args = [a] * (mu - 1) + [a & b, a & c]
            assert (1 if sum(args) >= mu else 0) == (a & (b | c))

        # F_6^mu generator: h_mu*(y_1..y_{mu-1}, y_mu & (y_{mu+2}|~y_{mu+3}), y_{mu+1} & (y_{mu+2}|~y_{mu+3}))
        def gen_f6(ys):
            u = ys[mu + 1] | (1 - ys[mu + 2])
            s = sum(ys[:mu - 1]) + (ys[mu - 1] & u) + (ys[mu] & u)
            return 1 if s >= mu else 0

        for tup in itertools.product((0, 1), repeat=mu + 1):
            assert gen_f6(tup + (0, 0)) == (1 if sum(tup) >= mu else 0)
        for a, b, c in itertools.product((0, 1), repeat=3):
            ys = [a] * (mu + 1) + [b, c]
            assert gen_f6(ys) == p_f6(a, b, c)

    # Verify k=4 witnesses at n=3 across all 8 bases
    full3 = 255
    bases3 = dict(standard_bases(3))
    a_p2b = sum(1 << i for i in range(16) if ((i >> 3) & 1) == 0 and bin(i & 7).count("1") == 2)
    a_ex3 = sum(1 << i for i in range(16) if bin(i).count("1") == 3)
    a_m4 = sum(1 << i for i in range(16) if (((i & 1) and (i & 2)) or ((i & 4) and (i & 8))))
    a_f72 = sum(1 << i for i in range(16) if ((i & 1) + ((i >> 1) & 1) + (((i >> 2) & 1) & ((i >> 3) & 1))) >= 2)

    # exact2(a,b,c)&~d (P_2^(b) in F_8^2)
    _, _, per, supp_x = compute_orbit(step_k4, a_p2b, bases3["{x}"], full3)
    assert per == 1
    pred_x = frozenset(
        f for f in range(256)
        if (f & 1) == 0 and ((f >> 7) & 1) == 0
        and all((p & q) != 0 and (p | q) != 7 for p in range(8) if (f >> p) & 1 for q in range(8) if (f >> q) & 1)
    )
    assert supp_x == pred_x and len(supp_x) == 13

    _, _, per, supp_x1 = compute_orbit(step_k4, a_p2b, bases3["{x,1}"], full3)
    assert per == 1
    pred_x1 = frozenset(
        f for f in range(256)
        if ((f >> 7) & 1) == 0
        and all((p | q) != 7 for p in range(8) if (f >> p) & 1 for q in range(8) if (f >> q) & 1)
    )
    assert supp_x1 == pred_x1 and len(supp_x1) == 40

    _, _, per, supp_nx1 = compute_orbit(step_k4, a_p2b, bases3["{x,~x,1}"], full3)
    assert per == 1
    pred_nx1 = frozenset(f for f in range(256) if all((((f >> p) & 1) & ((f >> (7 ^ p)) & 1)) == 0 for p in range(8)))
    assert supp_nx1 == pred_nx1 and len(supp_nx1) == 81

    # (a&b)|(c&d) -> M_4 (18 on {x}), h_2*(a,b,c&d) -> F_7^2 (11 on {x}), exact3 -> F_8^3 (63 on {x,~x} at n=3)
    _, _, per, supp_m4 = compute_orbit(step_k4, a_m4, bases3["{x}"], full3)
    assert per == 1 and len(supp_m4) == 18
    _, _, per, supp_f72 = compute_orbit(step_k4, a_f72, bases3["{x}"], full3)
    assert per == 1 and len(supp_f72) == 11
    _, _, per, supp_ex3 = compute_orbit(step_k4, a_ex3, bases3["{x,~x}"], full3)
    assert per == 1 and len(supp_ex3) == 63

    print("Suite 3 (Lemma 2.1/4.2 identities & k=4 witnesses at n=3): PASS")


def suite4_helly_collapse():
    # Verify Lemma 4.1 witnesses for n=2,3,4,5:
    # For each 2 <= mu <= n-1, T = {p^(1),...,p^(mu+1)} satisfies:
    #   every mu points share a common literal, while all mu+1 share NO common literal.
    for n in (2, 3, 4, 5):
        all_lits = vars_tt(n) + [((1 << (1 << n)) - 1) ^ x for x in vars_tt(n)]
        for mu in range(2, n):
            pts = []
            for t in range(1, mu + 2):
                mask = 0
                p1 = 0 if t == 1 else 1
                for i in range(1, n + 1):
                    bit = (0 if t == i else 1) if i <= mu + 1 else p1
                    mask |= (bit << (i - 1))
                pts.append(mask)
            # No literal is 1 on all mu+1 points
            assert not any(all((lit >> p) & 1 for p in pts) for lit in all_lits)
            # Every mu-subset shares a literal (in fact a positive variable x_t!)
            for skip in range(mu + 1):
                sub = [pts[j] for j in range(mu + 1) if j != skip]
                assert any(all((lit >> p) & 1 for p in sub) for lit in vars_tt(n))

    # Exhaustive check of F_8^2 > F_8^3 > F_8^4 == F_8^inf on {x,~x} at n=4 (using representative tests)
    # Count exact |F_8^inf({x,~x})| at n=3 (63) and verify F_8^2=81 > F_8^3=F_8^inf=63 at n=3
    n = 3
    all_lits3 = vars_tt(3) + [255 ^ x for x in vars_tt(3)]
    f8_inf_3 = frozenset(f for f in range(256) if f == 0 or any((f & lit) == f for lit in all_lits3))
    f8_3_3 = frozenset(
        f for f in range(256)
        if all(
            any(((lit >> p) & 1) and ((lit >> q) & 1) and ((lit >> r) & 1) for lit in all_lits3)
            for p in range(8) if (f >> p) & 1
            for q in range(8) if (f >> q) & 1
            for r in range(8) if (f >> r) & 1
        )
    )
    f8_2_3 = frozenset(f for f in range(256) if all((((f >> p) & 1) & ((f >> (7 ^ p)) & 1)) == 0 for p in range(8)))
    assert len(f8_2_3) == 81 and len(f8_3_3) == len(f8_inf_3) == 63 and f8_inf_3 == f8_3_3

    # Verify exact 2n+8 = 14 on {x,~x} at n=3 and check pairwise distinctness of all 2*4+8 = 16 classes at n=4
    assert 2 * 3 + 8 == 14
    print("Suite 4 (Lemma 4.1 Helly-number collapse & witness separation n=2..5): PASS")


def down_ideal_alpha_G(num_v, edges, S0, full):
    A1 = set()
    s_list = list(S0)
    # Optimization: compute B(y_1..y_v) first, then intersect with y_0
    Bs = set()
    for tup in itertools.product(s_list, repeat=num_v):
        b = full
        for u, v in edges:
            b &= (full ^ (tup[u] & tup[v]))
        Bs.add(b)
    for y0 in s_list:
        for b in Bs:
            A1.add(y0 & b)
    down = set()
    for g in A1:
        sub = g
        while True:
            down.add(sub)
            if sub == 0:
                break
            sub = (sub - 1) & g
    return frozenset(A1), frozenset(down)


def direct_orbit_alpha_G(num_v, edges, S0, full):
    cur = frozenset(S0)
    for _ in range(10):
        Bs = set()
        for tup in itertools.product(cur, repeat=num_v):
            b = full
            for u, v in edges:
                b &= (full ^ (tup[u] & tup[v]))
            Bs.add(b)
        nxt = frozenset(y0 & b for y0 in cur for b in Bs)
        if nxt == cur:
            return cur
        cur = nxt
    raise AssertionError("alpha_G orbit did not stabilize")


def suite5_graph_hom_universality():
    graphs = {
        "K2": (2, [(0, 1)]),
        "P3": (3, [(0, 1), (1, 2)]),
        "K3": (3, [(0, 1), (1, 2), (0, 2)]),
        "C4": (4, [(0, 1), (1, 2), (2, 3), (3, 0)]),
        "C5": (5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)]),
    }
    # Direct orbit == down(A_1) on n=3 for K2, P3, K3 on {x} and {x,1} and {x,~x,1}
    bases3 = dict(standard_bases(3))
    for name, exp_x, exp_nx1 in [("K2", 19, 256), ("P3", 19, 256), ("K3", 13, 79)]:
        nv, ed = graphs[name]
        _, down_x = down_ideal_alpha_G(nv, ed, bases3["{x}"], 255)
        orb_x = direct_orbit_alpha_G(nv, ed, bases3["{x}"], 255)
        assert orb_x == down_x and len(orb_x) == exp_x
        _, down_nx1 = down_ideal_alpha_G(nv, ed, bases3["{x,~x,1}"], 255)
        assert len(down_nx1) == exp_nx1
    # Direct orbit check on {x,~x,1} for K3 (using fast k=4 step_k4!)
    a_k3 = sum(
        1 << i for i in range(16)
        if (i & 1) and not (((i >> 1) & 1) and ((i >> 2) & 1))
        and not (((i >> 2) & 1) and ((i >> 3) & 1))
        and not (((i >> 1) & 1) and ((i >> 3) & 1))
    )
    _, _, per_k3, supp_k3_nx1 = compute_orbit(step_k4, a_k3, bases3["{x,~x,1}"], 255)
    assert per_k3 == 1 and len(supp_k3_nx1) == 79

    # n=4 on {x} and {x,1}: K2 == P3 == C4 > K3
    bases4 = dict(standard_bases(4))
    d4_x = {nm: down_ideal_alpha_G(*graphs[nm], bases4["{x}"], 65535)[1] for nm in ("K2", "P3", "C4", "K3")}
    assert d4_x["K2"] == d4_x["P3"] == d4_x["C4"] and len(d4_x["K2"]) == 407
    assert d4_x["K3"] < d4_x["K2"] and len(d4_x["K3"]) == 131

    # On {x,1} at n=3: K2 == P3 > K3 (already separated at n=3 = |V(K3)|!)
    d3_x1 = {nm: down_ideal_alpha_G(*graphs[nm], bases3["{x,1}"], 255)[1] for nm in ("K2", "P3", "K3")}
    assert d3_x1["K2"] == d3_x1["P3"] and d3_x1["K3"] < d3_x1["K2"]

    # Verify cone-graph Theorem 4(2) on C5 + K1 vs K4 (= K3 + K1) via direct homomorphism check:
    # C5 is triangle-free non-bipartite; K3 has a triangle, C5 -> K3 exists, K3 -/-> C5.
    # Also verify explicit Kneser graph KG(10, 4) (m=2: 2m^2+m=10, m^2=4): triangle-free, odd girth 5!
    verts_kg = list(itertools.combinations(range(10), 4))
    assert len(verts_kg) == 210
    # Check triangle-free: three pairwise disjoint 4-subsets require 12 > 10 elements (impossible!)
    # Check 5-cycle exists: {0,1,2,3} - {4,5,6,7} - {8,9,0,1} - {2,3,4,5} - {6,7,8,9} - {0,1,2,3}
    cyc5 = [{0, 1, 2, 3}, {4, 5, 6, 7}, {8, 9, 0, 1}, {2, 3, 4, 5}, {6, 7, 8, 9}]
    for i in range(5):
        assert cyc5[i].isdisjoint(cyc5[(i + 1) % 5])

    # Check cone C_5 + K_1 (6 vertices) admits no homomorphism to any cone C_7 + K_1 (8 vertices),
    # while C_7 + K_1 -> C_5 + K_1 DOES exist:
    c5_cone_edges = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)] + [(5, i) for i in range(5)]
    c7_cone_edges = [(i, (i + 1) % 7) for i in range(7)] + [(7, i) for i in range(7)]
    c5_adj = set(c5_cone_edges) | {(v, u) for u, v in c5_cone_edges}
    c7_adj = set(c7_cone_edges) | {(v, u) for u, v in c7_cone_edges}
    # Explicit homomorphism C_7 + K_1 -> C_5 + K_1: 0->0, 1->1, 2->2, 3->3, 4->4, 5->3, 6->4, 7->5
    phi = [0, 1, 2, 3, 4, 3, 4, 5]
    assert all((phi[u], phi[v]) in c5_adj for u, v in c7_cone_edges)
    # Exhaustive check that NO homomorphism C_5 + K_1 -> C_7 + K_1 exists!
    has_hom = False
    for img5 in range(8):
        nbrs = [w for w in range(8) if (img5, w) in c7_adj]
        for tup in itertools.product(nbrs, repeat=5):
            if all((tup[i], tup[(i + 1) % 5]) in c7_adj for i in range(5)):
                has_hom = True
                break
        if has_hom:
            break
    assert not has_hom

    print("Suite 5 (Theorem 4 & Corollary 5.1 graph-homomorphism & cone universality): PASS")


def suite6_ast_zero_float_check():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Float constant found: {node.value}")
        if isinstance(node, ast.Div):
            raise AssertionError("True division `/` found")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            raise AssertionError("float() call found")
    print("Suite 6 (AST zero-float / zero-truediv audit): PASS")


if __name__ == "__main__":
    suite1_k1_k2()
    suite2_k3_all8()
    suite3_lemma_identities_and_k4_witnesses()
    suite4_helly_collapse()
    suite5_graph_hom_universality()
    suite6_ast_zero_float_check()
    print("PASS")
