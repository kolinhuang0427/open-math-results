#!/usr/bin/env python3
"""Pure-stdlib exact-arithmetic verification suite for:
  targets/atserias-1409.2731-narrow-proofs-exponent/PROOF.md

Resolves Open Problem 2 of Atserias, Lauria, and Nordstrom (CCC 2014 /
ACM ToCL 2016, arXiv:1409.2731v1, Section 6) on tree-like LS, tree-like LS+,
static LS+ (SA + linear squares), and the sharp degree-2 vs. degree-4
(Rank-4 Lasserre) phase transition on RPHP and ERPHP.

All arithmetic is exact (int and fractions.Fraction only):
zero float/complex, zero ast.Div, zero negative ast.Pow.
"""

import ast
from fractions import Fraction
from itertools import permutations
from pathlib import Path
import random
import sys


# ---------------------------------------------------------------------------
# Suite 0: AST Purity Audit
# ---------------------------------------------------------------------------
def suite_0_ast_purity():
    print("=== Suite 0: AST purity audit (zero float/complex/Div/neg-Pow) ===")
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(__file__))
    allowed_imports = {"ast", "fractions", "itertools", "pathlib", "random", "sys"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, f"Disallowed import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            assert node.module in allowed_imports, f"Disallowed from-import: {node.module}"
        elif isinstance(node, ast.Constant):
            assert not isinstance(node.value, (float, complex)), f"Float/complex literal at line {node.lineno}"
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            raise AssertionError(f"ast.Div found at line {node.lineno}")
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            if isinstance(node.right, ast.UnaryOp) and isinstance(node.right.op, ast.USub):
                raise AssertionError(f"Negative exponent at line {node.lineno}")
            if isinstance(node.right, ast.Constant) and isinstance(node.right.value, int) and node.right.value < 0:
                raise AssertionError(f"Negative exponent at line {node.lineno}")
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            assert node.func.id not in {"float", "complex"}, f"Call to {node.func.id} at line {node.lineno}"
    print("  PASS: Pure stdlib, zero float/complex, zero ast.Div, zero negative ast.Pow.")


# ---------------------------------------------------------------------------
# Exact multivariate polynomial ring Q[vars] (monomial = sorted tuple of str)
# ---------------------------------------------------------------------------
def p_add(a, b, sign=1):
    res = dict(a)
    for m, c in b.items():
        nc = res.get(m, Fraction(0)) + sign * c
        if nc == 0:
            res.pop(m, None)
        else:
            res[m] = nc
    return res


def p_mul(a, b):
    res = {}
    for m1, c1 in a.items():
        for m2, c2 in b.items():
            m = tuple(sorted(m1 + m2))
            nc = res.get(m, Fraction(0)) + c1 * c2
            if nc == 0:
                res.pop(m, None)
            else:
                res[m] = nc
    return res


def p_scale(a, s):
    s = Fraction(s)
    if s == 0:
        return {}
    return {m: c * s for m, c in a.items()}


def p_const(c):
    c = Fraction(c)
    return {} if c == 0 else {(): c}


def p_var(name):
    return {(name,): Fraction(1)}


def p_deg(a):
    return max((len(m) for m in a), default=0)


def p_sub_twins(poly, twin_map):
    """Apply the ring homomorphism xbar -> 1 - x for every (xbar, x) in twin_map."""
    one = p_const(1)
    res = {}
    for m, c in poly.items():
        term = p_const(c)
        for v in m:
            if v in twin_map:
                term = p_mul(term, p_add(one, p_var(twin_map[v]), -1))
            else:
                term = p_mul(term, p_var(v))
        res = p_add(res, term)
    return res


def clause_to_ineq(lits):
    """Exact ALN14 translation: sum_{pos} x + sum_{neg} (1 - x) - 1 >= 0."""
    res = p_const(-1)
    one = p_const(1)
    for vp, is_pos in lits:
        if is_pos:
            res = p_add(res, vp)
        else:
            res = p_add(res, p_add(one, vp, -1))
    return res


# ---------------------------------------------------------------------------
# Suite 1: Lemma 2 — Column SOS Inequality
# ---------------------------------------------------------------------------
def suite_1_column_sos():
    print("=== Suite 1: Lemma 2 (exact SOS identity for column quadratic form) ===")
    rng = random.Random(12345)
    for kp in range(3, 13):
        j = kp - 2
        for trial in range(40):
            if trial % 4 == 0:
                xs = [Fraction(rng.choice([-1, 1]) * (10 ** 6)) for _ in range(j)] + [
                    Fraction(rng.randint(-10, 10)),
                    Fraction(rng.randint(-10, 10)),
                ]
            else:
                xs = [Fraction(rng.randint(-20, 20), rng.randint(1, 5)) for _ in range(kp)]
            phi = sum((x * x for x in xs), Fraction(0)) - Fraction(1, kp - 1) * (sum(xs, Fraction(0)) ** 2)
            S = sum(xs[:j], Fraction(0))
            T = xs[kp - 2] + xs[kp - 1]
            sos1 = Fraction(0)
            for a in range(j):
                for b in range(a + 1, j):
                    sos1 += (xs[a] - xs[b]) ** 2
            sos1 = sos1 * Fraction(1, j)
            sos2 = ((S - j * T) ** 2) * Fraction(1, j * (j + 1))
            diff = phi + 2 * xs[kp - 2] * xs[kp - 1]
            assert diff == sos1 + sos2
            assert diff >= 0
    print("  PASS: Exact SOS identity verified for k'=3..12 (400 trials incl. 10^6 weights).")


# ---------------------------------------------------------------------------
# Suite 2: Lemma 3 — PHP(k', k'-1) Spectral Bound & Sub-Hole Monotonicity
# ---------------------------------------------------------------------------
def exact_php_moment(k_prime):
    m = k_prime - 1
    dim = 1 + k_prime * m
    M = [[Fraction(0) for _ in range(dim)] for _ in range(dim)]
    M[0][0] = Fraction(1)
    for v in range(k_prime):
        for w in range(m):
            idx = 1 + v * m + w
            M[0][idx] = Fraction(1, m)
            M[idx][0] = Fraction(1, m)
            M[idx][idx] = Fraction(1, m)
    for v1 in range(k_prime):
        for v2 in range(k_prime):
            if v1 == v2:
                continue
            for w1 in range(m):
                for w2 in range(m):
                    if w1 == w2:
                        continue
                    M[1 + v1 * m + w1][1 + v2 * m + w2] = Fraction(1, m * (m - 1))
    return M


def eval_quad_exact(M, vec):
    s = Fraction(0)
    n = len(vec)
    for i in range(n):
        if vec[i] == 0:
            continue
        for j in range(n):
            if vec[j] == 0:
                continue
            s += vec[i] * M[i][j] * vec[j]
    return s


def suite_2_spectral_and_monotonicity():
    print("=== Suite 2: Lemma 3 (PHP spectral identity, LB, and sub-hole monotonicity) ===")
    rng = random.Random(2026)
    for kp in range(3, 8):
        m = kp - 1
        M = exact_php_moment(kp)
        for _ in range(25):
            C = Fraction(rng.randint(-5, 5), rng.randint(1, 3))
            B = [[Fraction(rng.randint(-5, 5), rng.randint(1, 3)) for _ in range(m)] for _ in range(kp)]
            vec = [C] + [B[v][w] for v in range(kp) for w in range(m)]
            lhs = eval_quad_exact(M, vec)

            row_mean = [sum(B[v], Fraction(0)) * Fraction(1, m) for v in range(kp)]
            C_prime = C + sum(row_mean, Fraction(0))
            B_tilde = [[B[v][w] - row_mean[v] for w in range(m)] for v in range(kp)]

            rhs = C_prime ** 2
            for w in range(m):
                col = [B_tilde[v][w] for v in range(kp)]
                rhs += Fraction(1, m - 1) * (
                    sum((x * x for x in col), Fraction(0)) - Fraction(1, m) * (sum(col, Fraction(0)) ** 2)
                )
            assert lhs == rhs

            W_cent = [sum((B_tilde[v][w] ** 2 for w in range(m)), Fraction(0)) for v in range(kp)]
            # Check bound holds for EVERY distinct pair (v*, v**) in B
            for v1 in range(kp):
                for v2 in range(v1 + 1, kp):
                    assert lhs >= -Fraction(1, kp - 2) * (W_cent[v1] + W_cent[v2])

    # Sub-hole monotonicity check
    for full_m in range(3, 8):
        for _ in range(30):
            vvec = [Fraction(rng.randint(-10, 10), rng.randint(1, 4)) for _ in range(full_m)]
            mu_full = sum(vvec, Fraction(0)) * Fraction(1, full_m)
            W_full = sum(((x - mu_full) ** 2 for x in vvec), Fraction(0))
            for sub_size in range(1, full_m + 1):
                sub_idx = rng.sample(range(full_m), sub_size)
                sub = [vvec[i] for i in sub_idx]
                mu_sub = sum(sub, Fraction(0)) * Fraction(1, sub_size)
                W_sub = sum(((x - mu_sub) ** 2 for x in sub), Fraction(0))
                assert W_sub <= W_full
    print("  PASS: Exact spectral identity, all-pairs LB, and sub-hole monotonicity verified.")


# ---------------------------------------------------------------------------
# Suite 3: Lemma 4 — Conditioning, Multilinearization with Powers, One-Hot Stage-2
# ---------------------------------------------------------------------------
def suite_3_conditioning_and_stage12():
    print("=== Suite 3: Lemma 4 (conditioning with higher powers, one-hot Stage-2, clauses) ===")
    rng = random.Random(777)
    for k, a_size in [(4, 1), (5, 2)]:
        m = k - 1
        kp = k - a_size
        A = list(range(a_size))
        B = list(range(a_size, k))
        nz = max(0, m - 2)
        all_phi = list(permutations(range(m), a_size))

        def eval_monom_exp(pigeon_dict):
            S = list(pigeon_dict.keys())
            assert len(S) <= k - 1
            injs = list(permutations(range(m), len(S)))
            tot = 0
            for img in injs:
                val = 1
                for idx, v in enumerate(S):
                    hole = img[idx]
                    for kind, w in pigeon_dict[v]:
                        bit = (1 if hole == w else 0) if kind == "q" else (1 if hole > w else 0)
                        val *= bit
                tot += val
            return Fraction(tot, len(injs))

        for _ in range(10):
            # Include repeated factors (exponents 1 or 2) in M(q_A, z_A) to test non-multilinear M!
            M_factors = []
            for v in A:
                kind = rng.choice(["q", "z"]) if nz > 0 else "q"
                w = rng.randrange(m if kind == "q" else nz)
                sign = rng.choice([0, 1])
                power = rng.choice([1, 2])
                M_factors.append((v, kind, w, sign, power))

            c0 = Fraction(rng.randint(-3, 3))
            beta = [[Fraction(rng.randint(-4, 4)) for _ in range(m)] for _ in range(k)]
            gamma = [[Fraction(rng.randint(-4, 4)) for _ in range(nz)] for _ in range(k)]
            sigma2 = Fraction(rng.randint(0, 10), rng.randint(1, 3))

            # Effective vectors & one-hot Stage-2 variance
            W_onehot = []
            for v in B:
                tbeta = [beta[v][h] + sum(gamma[v][: min(h, nz)], Fraction(0)) for h in range(m)]
                tmean = sum(tbeta, Fraction(0)) * Fraction(1, m)
                W_cent = sum(((x - tmean) ** 2 for x in tbeta), Fraction(0))
                W_onehot.append(W_cent)
                # Verify Stage-2 one-hot assignments satisfy ALL ERPHP clauses for v not in V*
                for h in range(m):
                    q = [1 if w == h else 0 for w in range(m)]
                    z = [1 if h > w else 0 for w in range(nz)]
                    # (QdefinedNarrowA) with r_v = 0: (1 - 0) + q_{v,0} + z_{v,0} - 1 >= 0
                    if nz >= 1:
                        assert 1 + q[0] + z[0] - 1 >= 0
                    else:
                        assert 1 + q[0] + q[1] - 1 >= 0
                    for w in range(nz - 1):
                        assert (1 - z[w]) + q[w + 1] + z[w + 1] - 1 >= 0
                    if nz >= 1:
                        assert (1 - z[nz - 1]) + q[m - 2] + q[m - 1] - 1 >= 0
                # Also verify Stage-1 constant assignment q = z = b in {0, 1} with r_v = 0
                for b in (0, 1):
                    q = [b] * m
                    z = [b] * nz
                    if nz >= 1:
                        assert 1 + q[0] + z[0] - 1 >= 0
                    for w in range(nz - 1):
                        assert (1 - z[w]) + q[w + 1] + z[w + 1] - 1 >= 0
                    if nz >= 1:
                        assert (1 - z[nz - 1]) + q[m - 2] + q[m - 1] - 1 >= 0

            # Conditioning formula for a_{V^*}(mu(M * (L^2 + sigma^2)))
            cond_val = Fraction(0)
            em = Fraction(0)
            for phi in all_phi:
                m_val = 1
                for v, kind, w, sign, power in M_factors:
                    hole = phi[v]
                    bit = (1 if hole == w else 0) if kind == "q" else (1 if hole > w else 0)
                    fac = bit if sign == 1 else (1 - bit)
                    m_val *= fac ** power
                em += m_val
                if m_val == 0:
                    continue
                c_phi = c0
                for v in A:
                    hole = phi[v]
                    c_phi += beta[v][hole] + sum(gamma[v][: min(hole, nz)], Fraction(0))
                rem_holes = [h for h in range(m) if h not in phi]
                M_sub = exact_php_moment(kp)
                sub_vec = [c_phi]
                for v in B:
                    for h in rem_holes:
                        sub_vec.append(beta[v][h] + sum(gamma[v][: min(h, nz)], Fraction(0)))
                cond_val += Fraction(m_val) * (eval_quad_exact(M_sub, sub_vec) + sigma2)
            cond_val = cond_val * Fraction(1, len(all_phi))
            em = em * Fraction(1, len(all_phi))

            # Direct expansion & multilinearization verification
            M_terms = [(Fraction(1), {v: [] for v in A})]
            for v, kind, w, sign, power in M_factors:
                for _ in range(power):
                    new_terms = []
                    for coef, pdict in M_terms:
                        if sign == 1:
                            nd = {kk: list(vv) for kk, vv in pdict.items()}
                            nd[v].append((kind, w))
                            new_terms.append((coef, nd))
                        else:
                            new_terms.append((coef, {kk: list(vv) for kk, vv in pdict.items()}))
                            nd1 = {kk: list(vv) for kk, vv in pdict.items()}
                            nd1[v].append((kind, w))
                            new_terms.append((-coef, nd1))
                    M_terms = new_terms

            l_terms = [(c0, None, None, None)]
            for v in range(k):
                for w in range(m):
                    if beta[v][w] != 0:
                        l_terms.append((beta[v][w], v, "q", w))
                for w in range(nz):
                    if gamma[v][w] != 0:
                        l_terms.append((gamma[v][w], v, "z", w))

            direct_val = Fraction(0)
            cache = {}
            for mcoef, pdict in M_terms:
                # sigma^2 part
                key0 = tuple(sorted((kk, tuple(sorted(set(vv)))) for kk, vv in pdict.items()))
                if key0 not in cache:
                    cache[key0] = eval_monom_exp({kk: list(vv) for kk, vv in key0})
                direct_val += mcoef * sigma2 * cache[key0]
                # L^2 part
                for c1, v1, k1, w1 in l_terms:
                    for c2, v2, k2, w2 in l_terms:
                        coef = mcoef * c1 * c2
                        if coef == 0:
                            continue
                        nd = {kk: list(vv) for kk, vv in pdict.items()}
                        if v1 is not None:
                            nd.setdefault(v1, []).append((k1, w1))
                        if v2 is not None:
                            nd.setdefault(v2, []).append((k2, w2))
                        key = tuple(sorted((kk, tuple(sorted(set(vv)))) for kk, vv in nd.items()))
                        if key not in cache:
                            cache[key] = eval_monom_exp({kk: list(vv) for kk, vv in key})
                        direct_val += coef * cache[key]
            assert cond_val == direct_val

            W_sorted = sorted(W_onehot)
            assert cond_val >= em * (sigma2 - Fraction(1, kp - 2) * (W_sorted[0] + W_sorted[1]))
    print("  PASS: Exact conditioning (with non-multilinear M), Stage-1/2 clauses, and LB verified.")


# ---------------------------------------------------------------------------
# Suite 4: Theorem 3 — Exact Symbolic Rank-4 Lasserre Refutation of ERPHP & RPHP
# ---------------------------------------------------------------------------
def suite_4_rank4_lasserre():
    print("=== Suite 4: Theorem 3 (exact symbolic Rank-4 Lasserre refutation of ERPHP & RPHP) ===")
    one = p_const(1)

    def bool_ax(x):
        return p_add(p_mul(x, x), x, -1)

    for k, n in [(3, 4), (3, 5), (4, 5), (4, 6)]:
        m = k - 1
        p = {(u, v): p_var(f"p_{u}_{v}") for u in range(k) for v in range(n)}
        y = {(u, v): p_var(f"y_{u}_{v}") for u in range(k) for v in range(1, n - 2)}
        r = {v: p_var(f"r_{v}") for v in range(n)}
        rpair = {(v1, v2): p_var(f"rp_{v1}_{v2}") for v1 in range(n) for v2 in range(n) if v1 != v2}
        q = {(v, w): p_var(f"q_{v}_{w}") for v in range(n) for w in range(m)}
        nz = max(0, m - 2)
        z = {(v, w): p_var(f"z_{v}_{w}") for v in range(n) for w in range(nz)}

        total = {}
        max_deg = 0
        summands = 0

        def add_term(mult, poly, label):
            nonlocal total, max_deg, summands
            prod = p_mul(mult, poly)
            d = p_deg(prod)
            assert d <= 4, f"Degree {d} > 4 in {label}"
            if d > max_deg:
                max_deg = d
            total = p_add(total, prod)
            summands += 1

        # Part A: derive sum_v r_v - k >= 0 in rank 3 (ALN14 Lasserre)
        for v in range(n):
            for u1 in range(k):
                for u2 in range(k):
                    if u1 == u2:
                        continue
                    ax = clause_to_ineq([(p[(u1, v)], False), (p[(u2, v)], False)])
                    add_term(p_mul(r[v], p[(u2, v)]), ax, "Pinj")
            for u in range(k):
                add_term(p_scale(r[v], k - 2), bool_ax(p[(u, v)]), "Pbool")
            L_v = one
            for u in range(k):
                L_v = p_add(L_v, p[(u, v)], -1)
            add_term(r[v], p_mul(L_v, L_v), "Psq_rank3")

            one_minus_r = p_add(one, r[v], -1)
            for u in range(k):
                ax_img = clause_to_ineq([(p[(u, v)], False), (r[v], True)])
                add_term(one_minus_r, ax_img, "Pimg")
                add_term(one, bool_ax(r[v]), "RboolA")

        # Literal 3-CNF PdefinedNarrowA/B/C
        for u in range(k):
            add_term(one, clause_to_ineq([(p[(u, 0)], True), (p[(u, 1)], True), (y[(u, 1)], True)]), "PdefA")
            for v in range(1, n - 3):
                add_term(one, clause_to_ineq([(y[(u, v)], False), (p[(u, v + 1)], True), (y[(u, v + 1)], True)]), "PdefB")
            add_term(one, clause_to_ineq([(y[(u, n - 3)], False), (p[(u, n - 2)], True), (p[(u, n - 1)], True)]), "PdefC")

        expected_A = p_const(-k)
        for v in range(n):
            expected_A = p_add(expected_A, r[v])
        assert total == expected_A

        # Part B: derive k - 1 - sum_v r_v >= 0 in rank 4 (literal 3-CNF ERPHP clauses)
        for w in range(m):
            for l in range(n):
                for j in range(n):
                    if l == j:
                        continue
                    ax_rpair = clause_to_ineq([(r[l], False), (r[j], False), (rpair[(l, j)], True)])
                    ax_qinj = clause_to_ineq([(rpair[(l, j)], False), (q[(l, w)], False), (q[(j, w)], False)])
                    mult = p_mul(p_mul(q[(l, w)], r[j]), q[(j, w)])
                    add_term(mult, ax_rpair, "Rpair")
                    add_term(mult, ax_qinj, "Qinj")
                    add_term(p_mul(r[j], q[(j, w)]), bool_ax(q[(l, w)]), "B_b1")
                    add_term(p_mul(r[j], q[(l, w)]), bool_ax(q[(j, w)]), "B_b2")
                    add_term(p_mul(q[(l, w)], q[(j, w)]), bool_ax(r[j]), "B_b3")
                    add_term(q[(l, w)], p_scale(bool_ax(r[l]), -1), "B_b4")
                    add_term(p_mul(r[l], r[l]), p_scale(bool_ax(q[(l, w)]), -1), "B_b5")

            for l in range(n):
                add_term(p_scale(p_mul(q[(l, w)], q[(l, w)]), n - 2), bool_ax(r[l]), "B_zb1")
                add_term(p_scale(r[l], n - 2), bool_ax(q[(l, w)]), "B_zb2")

            S_w = one
            for l in range(n):
                S_w = p_add(S_w, p_mul(r[l], q[(l, w)]), -1)
            add_term(one, p_mul(S_w, S_w), "B_sq")

        # Literal 3-CNF QdefinedNarrowA/B/C multiplied by r_v + (r_v^2 - r_v)
        for v in range(n):
            if k == 3:
                add_term(r[v], clause_to_ineq([(r[v], False), (q[(v, 0)], True), (q[(v, 1)], True)]), "Qdef3")
            else:
                add_term(r[v], clause_to_ineq([(r[v], False), (q[(v, 0)], True), (z[(v, 0)], True)]), "QdefA")
                for w in range(nz - 1):
                    add_term(r[v], clause_to_ineq([(z[(v, w)], False), (q[(v, w + 1)], True), (z[(v, w + 1)], True)]), "QdefB")
                add_term(r[v], clause_to_ineq([(z[(v, nz - 1)], False), (q[(v, m - 2)], True), (q[(v, m - 1)], True)]), "QdefC")
            add_term(one, bool_ax(r[v]), "RboolB")

        assert total == p_const(-1)
        print(f"  PASS: Literal 3-CNF ERPHP({k},{n},{k-1}): exact sum == -1, max_deg={max_deg}, summands={summands}")


# ---------------------------------------------------------------------------
# Suite 5: Exact Rational Verification of Union Bound & Parameter Inequalities
# ---------------------------------------------------------------------------
def suite_5_exact_union_bound_constants():
    print("=== Suite 5: Exact rational verification of all union-bound constants ===")
    # 1. Exact rational proof that e < 272/100:
    #    e = sum_{j=0}^{8} 1/j! + sum_{j>=9} 1/j! < sum_{j=0}^{8} 1/j! + 2/9!
    fact = 1
    e_ub = Fraction(1)
    for j in range(1, 9):
        fact *= j
        e_ub += Fraction(1, fact)
    fact9 = fact * 9
    e_ub += Fraction(2, fact9)  # since sum_{r>=0} 1/(9+r)! < (1/9!) * sum_{r>=0} 1/10^r < 2/9!
    e_bound = Fraction(272, 100)
    assert e_ub < e_bound

    # 2. Exact rational tail constants:
    #    (3/4)^3 = 27/64 < 1/2
    assert Fraction(3, 4) ** 3 == Fraction(27, 64) < Fraction(1, 2)
    #    (2^{1/4} * 3/4)^8 = 2^2 * (3/4)^8 = 6561/16384 < 1/2
    assert 4 * (Fraction(3, 4) ** 8) == Fraction(6561, 16384) < Fraction(1, 2)

    # 3. Exact rational coefficient constants & exact n >= 4683 threshold:
    assert 3 * e_bound * 4 < 33  # 3 * 4 * e < 33
    assert Fraction(3, 2) * e_bound * 14 < 58  # (3/2) * 14 * e < 58
    assert (1 << 4682) < (4682 ** 384)
    assert (1 << 4683) > (4683 ** 384)

    # 4. Exact integer verification over representative powers-of-two n = 2^L
    #    Theorem 1 (LS): 2 <= k <= n / (4 L)
    for L in [6, 10, 20, 40]:
        n = 1 << L
        for k in [2, 3, 10, n // (4 * L)]:
            if k < 2 or k > n // (4 * L):
                continue
            D_ls = k + k * L
            assert D_ls + 2 <= 2 * k * L
            assert 2 * k * L <= n // 2

    #    Theorem 2 (LS+, k>=3): 3 <= k <= n / (128 L)
    for L in [13, 16, 20, 30]:
        n = 1 << L
        for k in [3, 4, 10, n // (128 * L)]:
            if k < 3 or k > n // (128 * L):
                continue
            D = k + 3 * k * L
            M = 8 * k * L
            assert D <= 4 * k * L
            assert D + 2 <= 4 * k * L
            assert M <= 9 * k * L
            assert M >= 4 * (2 * (k - 1) + 1)  # M/4 > 2(k-1)
            assert D + M + k - 2 <= 14 * k * L
            assert n - D >= M + k - 2
            assert Fraction(58 * k * L, n) <= Fraction(58, 128) < Fraction(1, 2)
            assert Fraction(1, n * n) < Fraction(1, 4)
            assert 58 * k * L >= 1
    print("  PASS: All exact rational inequalities and parameter thresholds verified.")


# ---------------------------------------------------------------------------
# Suite 6: Lemma 1 — Explicit Tree-Like LS / LS+ (with Twin Vars) Unwinding
# ---------------------------------------------------------------------------
def unwind_tree(node):
    """Unwind a tree-like LS+ derivation tree (with optional twin variables)
    into a list of (beta, mult_poly, leaf_kind, leaf_poly) summands.
    Each node is one of:
      ('ax', poly)
      ('sq', linear_poly)
      ('lift', lit_poly, child)
      ('cone', [(alpha, child), ...])
    Returns (derived_poly, summands_list, leaf_count).
    """
    kind = node[0]
    if kind == "ax":
        poly = node[1]
        return poly, [(Fraction(1), p_const(1), "ax", poly)], 1
    elif kind == "sq":
        lin = node[1]
        assert p_deg(lin) <= 1
        sq = p_mul(lin, lin)
        return sq, [(Fraction(1), p_const(1), "sq", lin)], 1
    elif kind == "lift":
        lit, child = node[1], node[2]
        c_poly, c_sum, c_leaves = unwind_tree(child)
        assert p_deg(c_poly) <= 1, "LS+ lift applies to linear polynomial"
        d_poly = p_mul(lit, c_poly)
        new_sum = [(beta, p_mul(lit, mult), lk, lp) for beta, mult, lk, lp in c_sum]
        return d_poly, new_sum, c_leaves
    elif kind == "cone":
        items = node[1]
        d_poly = {}
        new_sum = []
        tot_leaves = 0
        for alpha, child in items:
            alpha = Fraction(alpha)
            assert alpha >= 0
            c_poly, c_sum, c_leaves = unwind_tree(child)
            assert p_deg(c_poly) <= 2, "LS+ cone applies to degree <= 2"
            d_poly = p_add(d_poly, p_scale(c_poly, alpha))
            for beta, mult, lk, lp in c_sum:
                new_sum.append((alpha * beta, mult, lk, lp))
            tot_leaves += c_leaves
        return d_poly, new_sum, tot_leaves
    else:
        raise ValueError(f"Unknown node kind {kind}")


def suite_6_tree_unwinding():
    print("=== Suite 6: Lemma 1 (tree-like LS/LS+ with twin vars -> static LS+) ===")
    one = p_const(1)
    # Example A: Pudlak's tree-like LS derivation of 1 - x1 - x2 - x3 - x4 >= 0 with twin vars
    xs = [p_var(f"x{i}") for i in range(4)]
    xbars = [p_var(f"xb{i}") for i in range(4)]
    twin_map = {f"xb{i}": f"x{i}" for i in range(4)}

    def ax_pair(i, j):
        return p_add(p_add(one, xs[i], -1), xs[j], -1)

    def ax_bool(i):
        return p_add(p_mul(xs[i], xs[i]), xs[i], -1)

    def ax_comp_pos(i):
        return p_add(p_add(one, xs[i], -1), xbars[i], -1)  # 1 - x_i - xb_i

    # Build Pudlak tree inductively: f_r = 1 - x_0 - ... - x_{r-1}
    # f_2 = 1 - x_0 - x_1 (axiom)
    tree = ("ax", ax_pair(0, 1))
    for r in range(2, 4):
        # f_{r+1} = xb_r * f_r + (1 - x_r - xb_r) * f_r? Even simpler: lift f_r by (1 - x_r) via xb_r + comp
        # Using twin variable xb_r directly: lift f_r by xb_r, lift (1-x_r-xb_r) by ... no,
        # just lift f_r by (1 - x_r) or lift by xb_r + sum_j x_j (1 - x_j - x_r) + (x_j^2 - x_j)
        # To exercise twin-var substitution, lift by xb_r AND add f_r * (1 - x_r - xb_r) via twin axioms!
        # Wait: (1 - x_r - xb_r) is linear so lift by x_0..x_{r-1} and 1!
        # Even cleaner: lift f_r by (1 - x_r) for r=2, and for r=3 use twin var xb_3 + comp!
        children = []
        if r == 2:
            children.append((1, ("lift", p_add(one, xs[r], -1), tree)))
        else:
            # xb_3 * f_3 + (1 - x_3 - xb_3) - sum_{j=0}^2 x_j * (xb_3 + x_3 - 1)
            children.append((1, ("lift", xbars[r], tree)))
            children.append((1, ("ax", ax_comp_pos(r))))
            comp_neg = p_scale(ax_comp_pos(r), -1)  # x_3 + xb_3 - 1
            for j in range(r):
                children.append((1, ("lift", xs[j], ("ax", comp_neg))))
        for j in range(r):
            children.append((1, ("lift", xs[j], ("ax", ax_pair(j, r)))))
            children.append((1, ("ax", ax_bool(j))))
        tree = ("cone", children)

    d_poly, summands, leaves = unwind_tree(tree)
    expected = one
    for i in range(4):
        expected = p_add(expected, xs[i], -1)
    assert d_poly == expected
    assert len(summands) == leaves

    # Apply twin-variable elimination homomorphism xb_i -> 1 - x_i and check exact identity!
    reconstructed = {}
    for beta, mult, lk, lp in summands:
        m_sub = p_sub_twins(mult, twin_map)
        p_sub = p_sub_twins(lp, twin_map)
        reconstructed = p_add(reconstructed, p_scale(p_mul(m_sub, p_sub), beta))
    assert reconstructed == expected

    # Example B: Tree-like LS+ refutation of PHP(3, 2) using linear squares (1 - sum_i x_{i,w})^2
    # Variables x_{i,w} for i in {0,1,2}, w in {0,1}
    px = {(i, w): p_var(f"x_{i}_{w}") for i in range(3) for w in range(2)}
    children_php = []
    for i in range(3):
        children_php.append((1, ("ax", p_add(p_add(px[(i, 0)], px[(i, 1)]), one, -1))))
    for w in range(2):
        for i in range(3):
            for j in range(3):
                if i == j:
                    continue
                ax = p_add(p_add(one, px[(i, w)], -1), px[(j, w)], -1)
                children_php.append((1, ("lift", px[(j, w)], ("ax", ax))))
        for i in range(3):
            children_php.append((1, ("ax", p_add(p_mul(px[(i, w)], px[(i, w)]), px[(i, w)], -1))))
        lin = p_add(p_add(p_add(one, px[(0, w)], -1), px[(1, w)], -1), px[(2, w)], -1)
        children_php.append((1, ("sq", lin)))
    php_tree = ("cone", children_php)
    d_php, sum_php, leaves_php = unwind_tree(php_tree)
    assert d_php == p_const(-1)
    assert len(sum_php) == leaves_php
    recon_php = {}
    for beta, mult, lk, lp in sum_php:
        base = p_mul(lp, lp) if lk == "sq" else lp
        recon_php = p_add(recon_php, p_scale(p_mul(mult, base), beta))
    assert recon_php == p_const(-1)
    print(f"  PASS: Tree-like LS (with twins, {leaves} leaves) and LS+ PHP(3,2) ({leaves_php} leaves) unwind exactly.")


def main():
    suite_0_ast_purity()
    suite_1_column_sos()
    suite_2_spectral_and_monotonicity()
    suite_3_conditioning_and_stage12()
    suite_4_rank4_lasserre()
    suite_5_exact_union_bound_constants()
    suite_6_tree_unwinding()
    print("\nALL 7 SUITES PASS")


if __name__ == "__main__":
    main()
