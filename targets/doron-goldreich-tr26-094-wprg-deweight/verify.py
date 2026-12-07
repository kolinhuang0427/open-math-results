#!/usr/bin/env python3
"""
Exact zero-floating-point verification script for:
  targets/doron-goldreich-tr26-094-wprg-deweight/PROOF.md

Pure Python stdlib ONLY (zero third-party imports, zero float, zero complex,
zero ast.Div '/', zero negative ast.Pow, exact-integer math.* allowlist).

Suites:
  1. Strict AST purity guard + 8 negative AST self-tests.
  2. Theorem 1 ROBP gadgets: exhaustive width-d^L permutation ROBP B_pi for
     (d, L) in {(2,2), (2,3), (3,2)}, singleton ROBP for w >= d^n, odd-n
     padded-half ROBP for w >= d^{ceil(n/2)}, and exact a_- = 0 check for N=2..50.
  3. Lemmas 2.1 & 2.2 (Exact Multiplicative Form): zero-float verification of
     Bipartite Entropy-Matching and Signed Matching via Held-Karp exact max/min
     permutation matching on 120 adversarial signed integer matrices (N=2..6).
  4. Lemma 2.3 (Exact Multiplicative Form): zero-float verification of
     Marginalization Entropy-Mass Monotonicity (positive & negative parts,
     both coordinates) on 150 adversarial signed integer matrices.
  5. Lemma 2.4: exact rational bracketed verification of Bound 1 and Bound 2
     across 27 exact minimal monotone sequences.
  6. Theorems 2 & 3: exact Fraction verification of Theorem 2(a) (0-fooling for
     B in {4/3, 8/5, 2, 8/3, 4}), Theorem 2(b) (exact B=3 total inversion & B=4
     strict inversion for Observation 7), and Theorem 3(1)-(2) (exact dyadic
     1-junta weight compilation + width-2 permutation ROBP bit computation).
"""

from __future__ import annotations

import ast
import itertools
import math
import pathlib
import random
from fractions import Fraction


# ---------------------------------------------------------------------------
# 1. Strict AST Purity Guard
# ---------------------------------------------------------------------------

ALLOWED_STDLIB_IMPORTS = {
    "__future__", "ast", "fractions", "itertools", "math", "pathlib", "random",
}
ALLOWED_MATH_ATTRS = {"gcd", "lcm", "comb", "factorial", "isqrt"}


def check_ast_purity_source(src: str, filename: str = "<string>") -> None:
    tree = ast.parse(src, filename=filename)
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                root_mod = alias.name.split(".")[0]
                if root_mod not in ALLOWED_STDLIB_IMPORTS:
                    raise AssertionError(f"Disallowed import {alias.name!r} at line {node.lineno}")
        if isinstance(node, ast.ImportFrom):
            mod = (node.module or "").split(".")[0]
            if mod not in ALLOWED_STDLIB_IMPORTS:
                raise AssertionError(f"Disallowed from-import {node.module!r} at line {node.lineno}")
            if mod == "math":
                for alias in node.names:
                    if alias.name not in ALLOWED_MATH_ATTRS:
                        raise AssertionError(f"Disallowed math import {alias.name!r} at line {node.lineno}")
        if isinstance(node, ast.Attribute) and isinstance(node.value, ast.Name) and node.value.id == "math":
            if node.attr not in ALLOWED_MATH_ATTRS:
                raise AssertionError(f"Disallowed math attribute math.{node.attr} at line {node.lineno}")
        if isinstance(node, ast.Constant):
            if isinstance(node.value, float):
                raise AssertionError(f"Float literal {node.value!r} at line {node.lineno}")
            if isinstance(node.value, complex):
                raise AssertionError(f"Complex literal {node.value!r} at line {node.lineno}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in {"float", "complex"}:
                raise AssertionError(f"Disallowed call {node.func.id}() at line {node.lineno}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            raise AssertionError(f"True division '/' (ast.Div) at line {node.lineno}")
        if isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Div):
            raise AssertionError(f"True division '/=' (ast.Div) at line {node.lineno}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            exp = node.right
            if isinstance(exp, ast.UnaryOp) and isinstance(exp.op, ast.USub):
                raise AssertionError(f"Negative exponent in ast.Pow at line {node.lineno}")
            if isinstance(exp, ast.Constant) and isinstance(exp.value, int) and exp.value < 0:
                raise AssertionError(f"Negative constant exponent in ast.Pow at line {node.lineno}")


def suite_1_ast_purity() -> None:
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    check_ast_purity_source(src, filename=__file__)
    bad_snippets = [
        ("float_literal", "x = 1.5\n"),
        ("complex_literal", "x = 1j\n"),
        ("float_call", "x = float(3)\n"),
        ("complex_call", "x = complex(1, 2)\n"),
        ("true_div", "x = 3 / 2\n"),
        ("neg_pow", "x = 2 ** -3\n"),
        ("third_party", "import numpy\n"),
        ("math_float", "import math\nx = math.log(2)\n"),
    ]
    for label, snippet in bad_snippets:
        caught = False
        try:
            check_ast_purity_source(snippet, filename=f"<{label}>")
        except AssertionError:
            caught = True
        assert caught, f"AST guard failed to reject negative test {label!r}"
    print("[PASS] Suite 1: AST purity guard + 8 negative self-tests")


# ---------------------------------------------------------------------------
# 2. Suite 2: Theorem 1 Permutation ROBP Gadgets & Exact Part (3) Inequalities
# ---------------------------------------------------------------------------

def vec_to_int(vec: tuple[int, ...], d: int) -> int:
    val = 0
    for c in vec:
        val = val * d + c
    return val


def int_to_vec(idx: int, d: int, length: int) -> tuple[int, ...]:
    out = [0] * length
    for i in range(length - 1, -1, -1):
        out[i] = idx % d
        idx //= d
    return tuple(out)


def suite_2_robp_gadgets() -> None:
    rng = random.Random(2609401)

    # 2A. Exhaustive width-d^L permutation ROBP B_pi for (d, L) in {(2,2), (2,3), (3,2)}
    for d, L in [(2, 2), (2, 3), (3, 2)]:
        N = d ** L
        for _ in range(5):
            pi = list(range(N))
            rng.shuffle(pi)
            pi_inv = [0] * N
            for u, v in enumerate(pi):
                pi_inv[v] = u

            # Verify every layer transition is a bijection on [N]
            for r in range(L):
                for sig in range(d):
                    img1 = set()
                    img2 = set()
                    for state in range(N):
                        vec = list(int_to_vec(state, d, L))
                        vec[r] = (vec[r] + sig) % d
                        img1.add(vec_to_int(tuple(vec), d))

                        pvec = list(int_to_vec(pi[state], d, L))
                        pvec[r] = (pvec[r] - sig) % d
                        img2.add(pi_inv[vec_to_int(tuple(pvec), d)])
                    assert len(img1) == N and len(img2) == N

            # Exhaustive evaluation on all d^(2L) inputs
            v_acc = pi_inv[0]
            accepts = 0
            for x1 in itertools.product(range(d), repeat=L):
                for x2 in itertools.product(range(d), repeat=L):
                    state = 0
                    for r in range(L):
                        vec = list(int_to_vec(state, d, L))
                        vec[r] = (vec[r] + x1[r]) % d
                        state = vec_to_int(tuple(vec), d)
                    for r in range(L):
                        pvec = list(int_to_vec(pi[state], d, L))
                        pvec[r] = (pvec[r] - x2[r]) % d
                        state = pi_inv[vec_to_int(tuple(pvec), d)]
                    got = 1 if state == v_acc else 0
                    exp = 1 if pi[vec_to_int(x1, d)] == vec_to_int(x2, d) else 0
                    assert got == exp
                    accepts += got
            assert accepts == N  # exact acceptance prob N / N^2 = 1/N

    # 2B. Singleton ROBP for w >= d^n: (d, n) in {(2,3), (3,2)}
    for d, n in [(2, 3), (3, 2)]:
        N = d ** n
        for x_star in [0, N - 1, N // 2]:
            accepts = 0
            for x in itertools.product(range(d), repeat=n):
                state = 0
                for r in range(n):
                    vec = list(int_to_vec(state, d, n))
                    vec[r] = (vec[r] + x[r]) % d
                    state = vec_to_int(tuple(vec), d)
                got = 1 if state == x_star else 0
                exp = 1 if vec_to_int(x, d) == x_star else 0
                assert got == exp
                accepts += got
            assert accepts == 1

    # 2C. Odd-n padded-half ROBP (n=3, d=2, L1=1, L2=2, N=4) for Theorem 1(3)(b)
    d, L1, L2 = 2, 1, 2
    N = d ** L2
    pi = [2, 0, 3, 1]
    pi_inv = [0] * N
    for u, v in enumerate(pi):
        pi_inv[v] = u
    v_acc = pi_inv[0]
    accepts = 0
    for x1 in itertools.product(range(d), repeat=L1):
        for x2 in itertools.product(range(d), repeat=L2):
            state = 0
            for r in range(L1):
                vec = list(int_to_vec(state, d, L2))
                vec[r] = (vec[r] + x1[r]) % d
                state = vec_to_int(tuple(vec), d)
            for r in range(L2):
                pvec = list(int_to_vec(pi[state], d, L2))
                pvec[r] = (pvec[r] - x2[r]) % d
                state = pi_inv[vec_to_int(tuple(pvec), d)]
            padded_x1 = vec_to_int(x1 + (0,) * (L2 - L1), d)
            got = 1 if state == v_acc else 0
            exp = 1 if pi[padded_x1] == vec_to_int(x2, d) else 0
            assert got == exp
            accepts += got
    assert accepts == d ** L1  # prob d^L1 / d^(L1+L2) = 1 / d^L2 = 1/N

    # 2D. Exact a_- = 0 algebraic check in Theorem 1(3)(b) for all N in [2, 50]
    for eps in [Fraction(1, 10), Fraction(1, 100), Fraction(1, 1000)]:
        for N_val in range(2, 51):
            lhs = -Fraction(1 - eps, N_val - 1)
            rhs = eps - Fraction(1, N_val)
            assert lhs < rhs

    print("[PASS] Suite 2: Theorem 1 ROBP gadgets (B_pi, singleton, odd-n padded-half, a_-=0 bound)")


# ---------------------------------------------------------------------------
# 3. Suite 3: Lemmas 2.1 & 2.2 (Exact Multiplicative Form via Held-Karp DP)
# ---------------------------------------------------------------------------

def exact_opt_matching(mat: list[list[int]], maximize: bool = True) -> int:
    """Exact maximum (or minimum) weight permutation sum via Held-Karp bitmask DP (N <= 8)."""
    N = len(mat)
    dp: dict[int, int] = {0: 0}
    for row in range(N):
        nxt: dict[int, int] = {}
        for mask, val in dp.items():
            for col in range(N):
                bit = 1 << col
                if not (mask & bit):
                    nmask = mask | bit
                    cand = val + mat[row][col]
                    if nmask not in nxt or (cand > nxt[nmask] if maximize else cand < nxt[nmask]):
                        nxt[nmask] = cand
        dp = nxt
    return dp[(1 << N) - 1]


def suite_3_matching_lemmas() -> None:
    rng = random.Random(2609403)
    checked = 0
    for N in [2, 3, 4, 5, 6]:
        theta_N = Fraction(N // 2, N)
        for trial in range(24):
            # Build adversarial signed integer matrix with bounded positive/negative entries
            mat = [[0] * N for _ in range(N)]
            for i in range(N):
                for j in range(N):
                    if trial % 4 == 0:
                        # Sparse concentrated signed matrix
                        mat[i][j] = rng.choice([-3, -1, 0, 0, 0, 1, 2, 4])
                    elif trial % 4 == 1:
                        # Heavy cancellation near diagonal
                        mat[i][j] = rng.randint(1, 4) if i == j else rng.randint(-2, 1)
                    elif trial % 4 == 2:
                        # Rank-1 / correlated positive with negative noise
                        mat[i][j] = (1 if (i + j) % 2 == 0 else -1) * rng.randint(0, 3)
                    else:
                        mat[i][j] = rng.randint(-3, 4)

            pos = [[max(mat[i][j], 0) for j in range(N)] for i in range(N)]
            neg = [[max(-mat[i][j], 0) for j in range(N)] for i in range(N)]
            a_pos = sum(pos[i][j] for i in range(N) for j in range(N))
            a_neg = sum(neg[i][j] for i in range(N) for j in range(N))
            if a_pos == 0:
                mat[0][0] = 2
                pos[0][0] = 2
                a_pos = 2

            # Verify Lemma 2.1 exact multiplicative form on mu_+ = pos / a_pos:
            # (max_match(pos) / a_pos)^{a_pos} >= prod_{pos[i][j] > 0} (pos[i][j]^2 / (r_i * c_j))^{pos[i][j]}
            max_pos = exact_opt_matching(pos, maximize=True)
            row_p = [sum(pos[i]) for i in range(N)]
            col_p = [sum(pos[i][j] for i in range(N)) for j in range(N)]
            rhs_pos = Fraction(1)
            for i in range(N):
                for j in range(N):
                    n_ij = pos[i][j]
                    if n_ij > 0:
                        rhs_pos *= Fraction(n_ij * n_ij, row_p[i] * col_p[j]) ** n_ij
            lhs_21 = Fraction(max_pos, a_pos) ** a_pos
            assert lhs_21 >= rhs_pos, f"Lemma 2.1 failed at N={N}, trial={trial}"

            # Verify Lemma 2.2(1) exact multiplicative form:
            # ((max_match(mat) + 2*a_neg/N) / (theta_N * a_pos))^{a_pos} >= rhs_pos
            max_mat = exact_opt_matching(mat, maximize=True)
            eff_pos = Fraction(max_mat) + Fraction(2 * a_neg, N)
            assert eff_pos > 0
            lhs_22_pos = (eff_pos * Fraction(1, theta_N * a_pos)) ** a_pos
            assert lhs_22_pos >= rhs_pos, f"Lemma 2.2(1) failed at N={N}, trial={trial}"

            # Verify Lemma 2.2(2) exact multiplicative form whenever a_neg > 0:
            if a_neg > 0:
                min_mat = exact_opt_matching(mat, maximize=False)
                row_n = [sum(neg[i]) for i in range(N)]
                col_n = [sum(neg[i][j] for i in range(N)) for j in range(N)]
                rhs_neg = Fraction(1)
                for i in range(N):
                    for j in range(N):
                        n_ij = neg[i][j]
                        if n_ij > 0:
                            rhs_neg *= Fraction(n_ij * n_ij, row_n[i] * col_n[j]) ** n_ij
                eff_neg = Fraction(-min_mat) + Fraction(2 * a_pos, N)
                assert eff_neg > 0
                lhs_22_neg = (eff_neg * Fraction(1, theta_N * a_neg)) ** a_neg
                assert lhs_22_neg >= rhs_neg, f"Lemma 2.2(2) failed at N={N}, trial={trial}"
            checked += 1

    assert checked == 120
    print("[PASS] Suite 3: Lemmas 2.1 & 2.2 exact multiplicative verification (120 adversarial matrices)")


# ---------------------------------------------------------------------------
# 4. Suite 4: Lemma 2.3 (Exact Multiplicative Entropy-Mass Monotonicity)
# ---------------------------------------------------------------------------

def suite_4_marginalization_lemma() -> None:
    rng = random.Random(2609404)
    checked = 0
    for trial in range(150):
        rows = rng.randint(2, 6)
        cols = rng.randint(2, 6)
        mat = [[rng.randint(-4, 4) for _ in range(cols)] for _ in range(rows)]
        pos = [[max(mat[i][j], 0) for j in range(cols)] for i in range(rows)]
        neg = [[max(-mat[i][j], 0) for j in range(cols)] for i in range(rows)]

        a_I = sum(pos[i][j] for i in range(rows) for j in range(cols))
        b_I = sum(neg[i][j] for i in range(rows) for j in range(cols))

        # Check both row marginal (L_1) and column marginal (L_2), for + and - parts
        for is_col in (False, True):
            margs = (
                [sum(mat[i][j] for i in range(rows)) for j in range(cols)]
                if is_col
                else [sum(mat[i][j] for j in range(cols)) for i in range(rows)]
            )
            pos_margs = (
                [sum(pos[i][j] for i in range(rows)) for j in range(cols)]
                if is_col
                else [sum(pos[i][j] for j in range(cols)) for i in range(rows)]
            )
            neg_margs = (
                [sum(neg[i][j] for i in range(rows)) for j in range(cols)]
                if is_col
                else [sum(neg[i][j] for j in range(cols)) for i in range(rows)]
            )

            # Positive part: prod (a_I / pos_marg_x)^{pos_marg_x} >= prod (a_L / m+_x)^{m+_x}
            m_pos = [max(v, 0) for v in margs]
            a_L = sum(m_pos)
            assert a_L <= a_I
            lhs_p = Fraction(1)
            for pm in pos_margs:
                if pm > 0:
                    lhs_p *= Fraction(a_I, pm) ** pm
            rhs_p = Fraction(1)
            for mp in m_pos:
                if mp > 0:
                    rhs_p *= Fraction(a_L, mp) ** mp
            assert lhs_p >= rhs_p, f"Lemma 2.3(+) failed at trial={trial}, is_col={is_col}"

            # Negative part: prod (b_I / neg_marg_x)^{neg_marg_x} >= prod (b_L / m-_x)^{m-_x}
            m_neg = [max(-v, 0) for v in margs]
            b_L = sum(m_neg)
            assert b_L <= b_I
            lhs_n = Fraction(1)
            for nm in neg_margs:
                if nm > 0:
                    lhs_n *= Fraction(b_I, nm) ** nm
            rhs_n = Fraction(1)
            for mn in m_neg:
                if mn > 0:
                    rhs_n *= Fraction(b_L, mn) ** mn
            assert lhs_n >= rhs_n, f"Lemma 2.3(-) failed at trial={trial}, is_col={is_col}"
        checked += 1

    assert checked == 150
    print("[PASS] Suite 4: Lemma 2.3 exact multiplicative verification (150 matrices, +/- and L1/L2)")


# ---------------------------------------------------------------------------
# 5. Suite 5: Lemma 2.4 (Exact Rational Brackets for ln / log2 & Recurrence)
# ---------------------------------------------------------------------------

def ln_rat_bounds(x: Fraction, terms: int = 16) -> tuple[Fraction, Fraction]:
    """Return exact rational (lo, hi) with lo <= ln(x) <= hi for rational x > 0."""
    assert x > 0
    # Precompute ln(2) = 2 * sum_{j=0}^\infty 1 / ((2j+1) * 3^{2j+1})
    ln2_lo = Fraction(0)
    p3 = 3
    for j in range(terms):
        ln2_lo += Fraction(2, (2 * j + 1) * p3)
        p3 *= 9
    # Tail bound: 2 / ((2*terms+1) * 3^{2*terms+1}) * (9/8)
    ln2_tail = Fraction(9, 4 * (2 * terms + 1) * (3 ** (2 * terms + 1)))
    ln2_hi = ln2_lo + ln2_tail

    # Reduce x = 2^k * y with y in [2/3, 4/3]
    k = 0
    y = x
    while y > Fraction(4, 3):
        y *= Fraction(1, 2)
        k += 1
    while y < Fraction(2, 3):
        y *= Fraction(2)
        k -= 1

    # ln(y) = 2 * sum_{j=0}^\infty z^{2j+1} / (2j+1), where z = (y - 1) / (y + 1), |z| <= 1/5
    z = (y - Fraction(1)) * Fraction(1, y + Fraction(1))
    z2 = z * z
    # Wait: if z >= 0, all terms >= 0; if z < 0, all terms <= 0!
    s_part = Fraction(0)
    zp = z
    for j in range(terms):
        s_part += Fraction(2, 2 * j + 1) * zp
        zp *= z2
    # Remainder magnitude <= 2 * |z|^{2*terms+1} / ((2*terms+1) * (1 - z^2))
    abs_z = z if z >= 0 else -z
    rem = Fraction(2, 2 * terms + 1) * (abs_z ** (2 * terms + 1)) * Fraction(1, Fraction(1) - z2)
    if z >= 0:
        lny_lo, lny_hi = s_part, s_part + rem
    else:
        lny_lo, lny_hi = s_part - rem, s_part

    if k >= 0:
        return k * ln2_lo + lny_lo, k * ln2_hi + lny_hi
    return k * ln2_hi + lny_lo, k * ln2_lo + lny_hi


def log2_rat_bounds(x: Fraction, terms: int = 16) -> tuple[Fraction, Fraction]:
    lnx_lo, lnx_hi = ln_rat_bounds(x, terms=terms)
    ln2_lo, ln2_hi = ln_rat_bounds(Fraction(2), terms=terms)
    # Handle sign of lnx properly
    if lnx_lo >= 0:
        return lnx_lo * Fraction(1, ln2_hi), lnx_hi * Fraction(1, ln2_lo)
    if lnx_hi <= 0:
        return lnx_lo * Fraction(1, ln2_lo), lnx_hi * Fraction(1, ln2_hi)
    return lnx_lo * Fraction(1, ln2_lo), lnx_hi * Fraction(1, ln2_lo)


def suite_5_recurrence_lemma() -> None:
    # Sanity check ln(2) and e brackets
    ln2_lo, ln2_hi = ln_rat_bounds(Fraction(2))
    assert Fraction(693147, 1000000) < ln2_lo < ln2_hi < Fraction(693148, 1000000)
    # 2e exact bracket: 2 * sum_{k=0}^{14} 1/k!
    e_lo = sum(Fraction(1, math.factorial(k)) for k in range(15))
    e_hi = e_lo + Fraction(1, math.factorial(14))

    checked = 0
    configs = [
        (t, eps, gamma, s_val)
        for t in [4, 8, 12, 16]
        for eps, gamma in [(Fraction(1, 20), Fraction(1, 4)), (Fraction(1, 100), Fraction(1, 10))]
        for s_val in [Fraction(3), Fraction(5), Fraction(8), Fraction(12), Fraction(20)]
    ]
    for t, eps, gamma, s_val in configs:
        # Build minimal non-decreasing sequence w_1..w_t satisfying (dagger) using lower bound on log2(w_j / gamma)
        # Specifically: pick w_1 = 1 - eps; for k = 1..t, require 2 s w_k >= sum_{j=1}^k w_j * log2_lo(w_j / gamma)
        # Wait: to test that ANY valid sequence satisfies Bounds 1 & 2, generate a sequence where
        # 2 s w_k >= sum_{j=1}^k w_j * log2_hi(w_j / gamma) so it STRICTLY satisfies exact (dagger)!
        w_seq: list[Fraction] = [Fraction(1) - eps]
        ok_seq = True
        prefix_hi = Fraction(0)
        for k in range(1, t + 1):
            w_cand = w_seq[-1]
            # Solve 2 s w_cand >= prefix_hi + w_cand * log2_hi(w_cand / gamma)
            # Check if even feasible (requires 2 s > log2_hi(w_cand / gamma))
            l2_lo, l2_hi = log2_rat_bounds(w_cand * Fraction(1, gamma), terms=10)
            if Fraction(2) * s_val <= l2_hi:
                ok_seq = False
                break
            if k > 1:
                # Raise w_cand to make inequality hold strictly
                while True:
                    _, l2_hi = log2_rat_bounds(w_cand * Fraction(1, gamma), terms=10)
                    if Fraction(2) * s_val <= l2_hi:
                        ok_seq = False
                        break
                    if Fraction(2) * s_val * w_cand >= prefix_hi + w_cand * l2_hi:
                        break
                    # Increase w_cand proportionally
                    need = prefix_hi * Fraction(1, Fraction(2) * s_val - l2_hi)
                    w_cand = max(w_cand * Fraction(11, 10), need * Fraction(101, 100))
                    # Keep compact rational denominators via ceiling over 10000
                    w_cand = Fraction(w_cand.numerator * 10000 // w_cand.denominator + 1, 10000)
                if not ok_seq:
                    break
                w_seq.append(w_cand)
            _, l2_hi_final = log2_rat_bounds(w_seq[-1] * Fraction(1, gamma), terms=10)
            if Fraction(2) * s_val * w_seq[-1] < prefix_hi + w_seq[-1] * l2_hi_final:
                ok_seq = False
                break
            prefix_hi += w_seq[-1] * l2_hi_final

        if not ok_seq:
            continue

        W = w_seq[-1]
        u0_lo, u0_hi = log2_rat_bounds((Fraction(1) - eps) * Fraction(1, gamma), terms=12)
        assert u0_lo > 0

        # Bound 1 exact check: s >= (t * u0) / (2 * ln(2 e W / (1 - eps)))
        # Even using lower bound on u0 and upper bound on denominator -> must hold;
        # stronger check: verify s >= (t * u0_lo) / (2 * ln_hi(2 * e_hi * W / (1 - eps)))
        arg1_hi = Fraction(2) * e_hi * W * Fraction(1, Fraction(1) - eps)
        _, ln_arg1_hi = ln_rat_bounds(arg1_hi, terms=12)
        b1_lo = (Fraction(t) * u0_lo) * Fraction(1, Fraction(2) * ln_arg1_hi)
        assert s_val >= b1_lo, f"Lemma 2.4 Bound 1 failed: s={s_val} < {b1_lo}"

        # Bound 2 exact check:
        _, log2_W_hi = log2_rat_bounds(W * Fraction(1, Fraction(1) - eps), terms=12)
        arg2_hi = Fraction(2) + Fraction(2) * log2_W_hi * Fraction(1, u0_lo)
        _, ln_arg2_hi = ln_rat_bounds(arg2_hi, terms=12)
        _, ln_2e_hi = ln_rat_bounds(Fraction(2) * e_hi, terms=12)
        denom2_hi = Fraction(2) * (ln_arg2_hi + Fraction(2) * ln_2e_hi * Fraction(1, u0_lo))
        b2_lo = Fraction(t) * Fraction(1, denom2_hi)
        assert s_val >= b2_lo, f"Lemma 2.4 Bound 2 failed: s={s_val} < {b2_lo}"
        checked += 1

    assert checked >= 20, f"Too few feasible recurrence configs checked: {checked}"
    print(f"[PASS] Suite 5: Lemma 2.4 exact rational-bracket verification ({checked} minimal sequences)")


# ---------------------------------------------------------------------------
# 6. Suite 6: Theorems 2 & 3 (Exact Fraction Verification)
# ---------------------------------------------------------------------------

def suite_6_theorems_2_and_3() -> None:
    rng = random.Random(2609406)

    # 6A. Theorem 2(a): exact 0-fooling separation for B in {4/3, 8/5, 2, 8/3, 4}
    # Dyadic pairs (k, M_-) giving exact B = 2^k / (2^k - 2*M_-)
    cases_2a = [
        (3, 1, Fraction(4, 3)),
        (4, 3, Fraction(8, 5)),
        (2, 1, Fraction(2, 1)),
        (4, 5, Fraction(8, 3)),
        (3, 3, Fraction(4, 1)),
    ]
    for k, M_minus, B_exact in cases_2a:
        M = 1 << k
        M_plus = M - M_minus
        assert Fraction(M, M_plus - M_minus) == B_exact
        r = M >> 1
        n = k + 2
        N_dom = 1 << n
        A = list(range(M_plus))
        B_set = list(range(M_plus, M))
        weights = {x: B_exact for x in A}
        for x in B_set:
            weights[x] = -B_exact
        assert sum(weights.values()) * Fraction(1, M) == Fraction(1)

        max_supp = (N_dom >> 1) - M
        for _ in range(12):
            # Adversarial distribution p supported on <= max_supp points
            supp_sz = rng.randint(1, max_supp)
            T = rng.sample(range(N_dom), supp_sz)
            raw = [rng.randint(1, 20) for _ in range(supp_sz)]
            tot = sum(raw)
            p = {x: Fraction(w, tot) for x, w in zip(T, raw)}

            # Select A_0: (M_plus - r) elements of A with smallest p-mass
            A_sorted = sorted(A, key=lambda x: p.get(x, Fraction(0)))
            A0 = set(A_sorted[: M_plus - r])
            A_keep = set(A) - A0
            outside_T = [x for x in T if x >= M]
            need_out = (N_dom >> 1) - (r + M_minus)
            pool = [x for x in range(M, N_dom) if x not in set(outside_T)]
            S_prime = set(outside_T) | set(pool[: need_out - len(outside_T)])
            assert len(S_prime) == need_out

            ones = A_keep | set(B_set) | S_prime
            assert len(ones) == (N_dom >> 1)
            e_unif = Fraction(len(ones), N_dom)
            e_wprg = sum(weights[x] for x in range(M) if x in ones) * Fraction(1, M)
            assert e_wprg == e_unif == Fraction(1, 2)  # exact 0-fooling!

            e_p = sum(val for x, val in p.items() if x in ones)
            err = e_p - e_unif
            lb = (B_exact - Fraction(1)) * Fraction(1, Fraction(2) * (B_exact + Fraction(1)))
            assert err >= lb, f"Thm 2(a) failed at B={B_exact}: err={err} < lb={lb}"

    # 6B. Theorem 2(b): exact B = 3 total inversion and B = 4 strict inversion (Observation 7)
    for k in [4, 6]:
        M = 1 << k
        assert (M - 1) % 3 == 0
        q = (M - 1) // 3
        eps = Fraction(2, M)  # so 2^{-k} = eps / 2
        n = k + 3
        N_dom = 1 << n
        # Need (eps/2) * 2^n > 2^k -> 2^{n-k} > 2^k; ensure n = 2k + 1 for small k=4 -> n=9 (512)
        if k == 4:
            n = 9
            N_dom = 1 << n
        else:
            n = 13
            N_dom = 1 << n
        max_supp = int(eps * Fraction(1, 2) * N_dom) - M
        assert max_supp >= 1
        A = list(range(2 * q))
        B_set = list(range(2 * q, 3 * q))
        # Seed 3q maps to A[0] with weight 0
        e_omega = Fraction(3 * (2 * q) - 3 * q, M)
        assert e_omega == Fraction(1) - Fraction(1, M)

        for _ in range(10):
            supp_sz = rng.randint(1, min(max_supp, 40))
            T = rng.sample(range(N_dom), supp_sz)
            raw = [rng.randint(1, 15) for _ in range(supp_sz)]
            tot = sum(raw)
            p = {x: Fraction(w, tot) for x, w in zip(T, raw)}

            A_desc = sorted(A, key=lambda x: p.get(x, Fraction(0)), reverse=True)
            A_hi = set(A_desc[:q])
            D0_ones = (set(T) - set(A) - set(B_set)) | set(B_set) | A_hi
            e_u_D0 = Fraction(len(D0_ones), N_dom)
            e_u_D1 = Fraction(1) - e_u_D0
            e_w_D0 = Fraction(3 * len(A_hi) - 3 * len(B_set), M)
            e_w_D1 = e_omega - e_w_D0
            assert e_w_D0 == Fraction(0)
            assert e_u_D0 <= eps * Fraction(1, 2)
            assert abs(e_w_D0 - e_u_D0) <= eps and abs(e_w_D1 - e_u_D1) <= eps

            e_p_D0 = sum(val for x, val in p.items() if x in D0_ones)
            e_p_D1 = Fraction(1) - e_p_D0
            assert e_p_D0 >= Fraction(1, 2) and e_p_D1 <= Fraction(1, 2)

    # Strict inversion at B = 4 (k = 3, M = 8, M_- = 3, M_+ = 5, n = 9, eps = 1/4)
    k, M_minus, B_val = 3, 3, Fraction(4)
    M, M_plus = 8, 5
    eps, n, N_dom = Fraction(1, 4), 9, 512
    max_supp = int(eps * Fraction(1, 2) * N_dom) - M
    A = list(range(M_plus))
    B_set = list(range(M_plus, M))
    for _ in range(15):
        T = rng.sample(range(N_dom), rng.randint(1, 30))
        raw = [rng.randint(1, 20) for _ in T]
        tot = sum(raw)
        p = {x: Fraction(w, tot) for x, w in zip(T, raw)}
        A_hi = set(sorted(A, key=lambda x: p.get(x, Fraction(0)), reverse=True)[:M_minus])
        D0_ones = (set(T) - set(A) - set(B_set)) | set(B_set) | A_hi
        e_u_D0 = Fraction(len(D0_ones), N_dom)
        assert e_u_D0 <= eps * Fraction(1, 2)
        e_p_D0 = sum(val for x, val in p.items() if x in D0_ones)
        e_p_D1 = Fraction(1) - e_p_D0
        assert e_p_D0 >= Fraction(3, 5) > Fraction(1, 2) > Fraction(2, 5) >= e_p_D1

    # 6C. Theorem 3(1)-(2): exact dyadic 1-junta weight compilation + width-2 permutation ROBP check
    k_orig = 4
    M_orig = 1 << k_orig
    n_out = 6
    eps_orig = Fraction(1, 8)  # >= 2^{-4}
    B_orig = Fraction(4)
    # Build explicit WPRG with rational weights in [-4, +4] summing to M_orig
    G_orig = [rng.randrange(1 << n_out) for _ in range(M_orig)]
    w_orig = [Fraction(rng.randint(-40, 40), 10) for _ in range(M_orig)]
    # Normalize mean to 1
    avg_w = sum(w_orig) * Fraction(1, M_orig)
    if avg_w <= Fraction(1, 2):
        w_orig = [w + (Fraction(1) - avg_w) for w in w_orig]
        B_orig = max(abs(w) for w in w_orig) + Fraction(1)
    else:
        w_orig = [w * Fraction(1, avg_w) for w in w_orig]
        B_orig = max(abs(w) for w in w_orig) + Fraction(1)

    # Quantize to Delta = 2^{-m} <= eps/8 -> m = 6 (Delta = 1/64)
    m_quant = 6
    Delta = Fraction(1, 1 << m_quant)
    assert Delta <= eps_orig * Fraction(1, 8)

    def round_nearest_int(q_frac: Fraction) -> int:
        # Exact round-half-up on |q_frac|
        neg = q_frac < 0
        a = -q_frac if neg else q_frac
        fl = a.numerator // a.denominator
        rem = a - Fraction(fl)
        res = fl + (1 if rem >= Fraction(1, 2) else 0)
        return -res if neg else res

    q_int = [round_nearest_int(w * (1 << m_quant)) for w in w_orig]
    q_pos = [max(q, 0) for q in q_int]
    q_neg = [max(-q, 0) for q in q_int]
    Q_pos = sum(q_pos)
    Q_neg = sum(q_neg)
    assert Q_pos > 0
    alpha = Fraction(Q_pos, 1 << (m_quant + k_orig))
    beta = -Fraction(Q_neg, 1 << (m_quant + k_orig))

    # Choose k' with 2^{k'} >= max(Q_pos, Q_neg, 1) * ceil(16 * B / eps)
    mult_req = 16 * B_orig * Fraction(1, eps_orig)
    mult_int = (mult_req.numerator + mult_req.denominator - 1) // mult_req.denominator
    need_2kp = max(Q_pos, Q_neg, 1) * mult_int
    k_prime = 1
    while (1 << k_prime) < need_2kp:
        k_prime += 1
    # Verify exact Theorem 3(1) upper bound k' <= (2*c0 + 3)*k + 8 (here B_orig = 5 <= 2^{1*4}, c0 = 1)
    c0_orig = 0
    while (1 << (c0_orig * k_orig)) < B_orig:
        c0_orig += 1
    assert k_prime <= (2 * c0_orig + 3) * k_orig + 8, f"k' bound violated: {k_prime}"

    # Explicitly test extreme (c0, k) instances (including c0 in {0, 1, 2}, B = 2^{c0*k}, eps = 2^{-k})
    for c0_ex, k_ex in ((0, 2), (1, 10), (2, 10), (3, 8)):
        B_ex = 1 << (c0_ex * k_ex)
        # m = ceil(log2(8 / eps)) = k_ex + 3 -> 1/Delta = 2^{k_ex + 3}
        inv_delta = 1 << (k_ex + 3)
        # Max possible Q_+ <= 2^{k_ex} * (B_ex * inv_delta) (exact integer weights here)
        # Plus test worst-case non-integer rounding upper bound 2^{k_ex} * (B_ex * inv_delta + 1/2)
        Q_max_num = (1 << k_ex) * (2 * B_ex * inv_delta + 1)
        Q_max = Q_max_num // 2
        mult_ex = 16 * B_ex * (1 << k_ex)
        need_ex = max(Q_max, 1) * mult_ex
        kp_ex = (need_ex - 1).bit_length()
        assert (1 << kp_ex) >= need_ex and (1 << (kp_ex - 1)) < need_ex
        assert kp_ex <= (2 * c0_ex + 3) * k_ex + 8, (
            f"Extreme k' bound failed at c0={c0_ex}, k={k_ex}: {kp_ex} > {(2*c0_ex+3)*k_ex+8}"
        )
    # Exact distribution of u mod Q_pos over u in [0, 2^{k'}):
    # r in [0, rem_p) appears q_p + 1 times; r in [rem_p, Q_pos) appears q_p times
    two_kp = 1 << k_prime
    quot_p, rem_p = divmod(two_kp, Q_pos)
    # Build exact prefix-sum sampler counts for each original seed s
    cnt_Gp = [0] * M_orig
    acc = 0
    for s_idx, qp in enumerate(q_pos):
        lo_r, hi_r = acc, acc + qp
        # Overlap of [lo_r, hi_r) with [0, rem_p)
        ov = max(0, min(hi_r, rem_p) - lo_r)
        cnt_Gp[s_idx] = qp * quot_p + ov
        acc = hi_r
    assert sum(cnt_Gp) == two_kp

    cnt_Gn = [0] * M_orig
    if Q_neg > 0:
        quot_n, rem_n = divmod(two_kp, Q_neg)
        acc = 0
        for s_idx, qn in enumerate(q_neg):
            lo_r, hi_r = acc, acc + qn
            ov = max(0, min(hi_r, rem_n) - lo_r)
            cnt_Gn[s_idx] = qn * quot_n + ov
            acc = hi_r
        assert sum(cnt_Gn) == two_kp

    # Verify compiled 1-junta WPRG expectation matches original within 5*eps/16 on 30 distinguishers!
    for _ in range(30):
        D_vals = [Fraction(rng.randint(0, 10), 10) for _ in range(1 << n_out)]
        orig_exp = sum(w_orig[s] * D_vals[G_orig[s]] for s in range(M_orig)) * Fraction(1, M_orig)
        e_Gp = sum(cnt_Gp[s] * D_vals[G_orig[s]] for s in range(M_orig)) * Fraction(1, two_kp)
        e_Gn = (
            sum(cnt_Gn[s] * D_vals[G_orig[s]] for s in range(M_orig)) * Fraction(1, two_kp)
            if Q_neg > 0
            else Fraction(0)
        )
        # 1-junta WPRG: prob 1/2 weight 2*alpha on G', prob 1/2 weight 2*beta on G''
        comp_exp = Fraction(1, 2) * (Fraction(2) * alpha) * e_Gp + Fraction(1, 2) * (Fraction(2) * beta) * e_Gn
        assert abs(comp_exp - orig_exp) <= Fraction(5, 16) * eps_orig

    # Verify width-2 permutation ROBP computes every bit function in {0, 1, b, not b}
    for fn_name in ("zero", "one", "b", "not_b"):
        for b_in in (0, 1):
            state = 0
            if fn_name in ("b", "not_b") and b_in == 1:
                state = 1 - state  # transposition (0 <-> 1)
            v_acc = 1 if fn_name in ("zero", "b") else 0
            got = 1 if state == v_acc else 0
            exp = {"zero": 0, "one": 1, "b": b_in, "not_b": 1 - b_in}[fn_name]
            assert got == exp

    print("[PASS] Suite 6: Theorems 2 & 3 (exact 0-fooling, B=3 threshold, B=4 strict inversion, 1-junta compiler)")


def main() -> None:
    suite_1_ast_purity()
    suite_2_robp_gadgets()
    suite_3_matching_lemmas()
    suite_4_marginalization_lemma()
    suite_5_recurrence_lemma()
    suite_6_theorems_2_and_3()
    print("PASS")


if __name__ == "__main__":
    main()
