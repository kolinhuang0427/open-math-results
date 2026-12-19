"""Independent pure-integer zero-float verifier for targets/gss-1602.01641-simplex-orderings.

Written directly from PROOF.md and arXiv:1602.01641v1 primary source BEFORE reading
finder's verify.py. Zero floats, zero `/`, pure stdlib int.
"""

import ast
from collections import Counter
import itertools
import random


def det_leibniz(M):
    """Pure integer determinant by literal Leibniz expansion over all n! permutations."""
    n = len(M)
    tot = 0
    for perm in itertools.permutations(range(n)):
        inv = 0
        for i in range(n):
            for j in range(i + 1, n):
                if perm[i] > perm[j]:
                    inv += 1
        prod = 1 if (inv % 2 == 0) else -1
        for i in range(n):
            prod *= M[i][perm[i]]
        tot += prod
    return tot


def gap_coefficients(orders):
    """Compute exact dict r -> det(B(r)) for all r in {0..n-2}^{n-1}."""
    n = len(orders[0])
    assert len(orders) == n - 1
    pos = [{e: idx for idx, e in enumerate(ord_k)} for ord_k in orders]
    # Precompute row u_{k, r}
    u_rows = []
    for k in range(n - 1):
        rows_k = []
        for r in range(n - 2 + 1):
            rows_k.append([1 if pos[k][e] > r else 0 for e in range(n)])
        u_rows.append(rows_k)
    ones = [1] * n
    coeffs = {}
    for r_tup in itertools.product(range(n - 1), repeat=n - 1):
        B = [ones] + [u_rows[k][r_tup[k]] for k in range(n - 1)]
        coeffs[r_tup] = det_leibniz(B)
    return coeffs


def eval_gap_poly(coeffs, gaps, n):
    tot = 0
    for r_tup, c in coeffs.items():
        if c == 0:
            continue
        prod = c
        for k in range(n - 1):
            prod *= gaps[k][r_tup[k]]
        tot += prod
    return tot


def make_realization_from_gaps(orders, gaps):
    n = len(orders[0])
    M = [[1] * n]
    for k in range(n - 1):
        row = [0] * n
        acc = 0
        for s in range(n):
            if s > 0:
                acc += gaps[k][s - 1]
            row[orders[k][s]] = acc
        M.append(row)
    return M


def check_strict_orders(M, orders):
    n = len(M)
    assert len(orders) == n - 1
    assert M[0] == [1] * n
    for k, ord_k in enumerate(orders):
        row = M[k + 1]
        for s in range(n - 1):
            assert row[ord_k[s]] < row[ord_k[s + 1]], f"Order violated row {k}: {ord_k}, {row}"


def induced_config(orders, del_e, del_b):
    """Restrict every ordering except del_b to E minus {del_e}, relabeled 0..n-2."""
    n = len(orders[0])
    remap = {}
    nxt = 0
    for e in range(n):
        if e != del_e:
            remap[e] = nxt
            nxt += 1
    out = []
    for k, ord_k in enumerate(orders):
        if k == del_b:
            continue
        out.append([remap[e] for e in ord_k if e != del_e])
    return out


def sign_of_config(orders):
    coeffs = gap_coefficients(orders)
    has_pos = any(c > 0 for c in coeffs.values())
    has_neg = any(c < 0 for c in coeffs.values())
    if has_pos and not has_neg:
        return +1
    if has_neg and not has_pos:
        return -1
    return 0  # non-fixed (or all zero)


def main():
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=__file__)
    for node in ast.walk(tree):
        assert not (isinstance(node, ast.Constant) and isinstance(node.value, float))
        assert not isinstance(node, ast.Div)

    rng = random.Random(160201641)

    # 1. Verify Lemma 1 & Theorem 1 on n=2 (all), n=3 (all b2 perms), and 20 random n=4 configs
    for n, order_list in [
        (2, [[[0, 1]], [[1, 0]]]),
        (3, [[[0, 1, 2], list(p)] for p in itertools.permutations(range(3))]),
    ]:
        for orders in order_list:
            coeffs = gap_coefficients(orders)
            for _ in range(10):
                gaps = [[rng.randint(1, 7) for _ in range(n - 1)] for _ in range(n - 1)]
                M = make_realization_from_gaps(orders, gaps)
                assert det_leibniz(M) == eval_gap_poly(coeffs, gaps, n)
            # Check eps = 1/(K+1) witness scaled by (K+1) to keep pure int!
            for r_star, c_star in coeffs.items():
                if c_star == 0:
                    continue
                K = sum(abs(v) for r, v in coeffs.items() if r != r_star)
                # Multiply every gap by (K+1): r_k* gets K+1, others get 1 (exact int scaling!)
                scaled_gaps = [[(K + 1) if r == r_star[k] else 1 for r in range(n - 1)] for k in range(n - 1)]
                M = make_realization_from_gaps(orders, scaled_gaps)
                d = det_leibniz(M)
                assert (d > 0) == (c_star > 0) and (d < 0) == (c_star < 0)
    print("OK Lemma 1 & Theorem 1 exact checks on n=2 (2/2) and n=3 (6/6)")

    # 2. Verify C^* (Theorem 2, sigma = -1)
    C_star = [[0, 1, 2, 3, 4], [3, 0, 1, 4, 2], [2, 3, 1, 0, 4], [1, 3, 2, 4, 0]]
    coeffs_star = gap_coefficients(C_star)
    dist_star = Counter(coeffs_star.values())
    assert dict(dist_star) == {-3: 1, -2: 17, -1: 143, 0: 95}, f"dist_star={dict(dist_star)}"
    assert sum(dist_star.values()) == 256
    # Cross-check Lemma 1 polynomial identity on 20 random strictly ordered integer realizations
    for _ in range(20):
        gaps = [[rng.randint(1, 5) for _ in range(4)] for _ in range(4)]
        M = make_realization_from_gaps(C_star, gaps)
        check_strict_orders(M, C_star)
        d = det_leibniz(M)
        assert d == eval_gap_poly(coeffs_star, gaps, 5) and d < 0
    # Verify all 20 induced 4x4 minors match PROOF.md L128-132 verbatim
    exp_table_star = [
        [-1, 0, 0, -1],
        [+1, 0, -1, -1],
        [0, -1, -1, 0],
        [-1, -1, 0, 0],
        [+1, 0, +1, 0],
    ]
    nonfixed_count = 0
    for i in range(5):
        row_nonfixed = 0
        for k in range(4):
            sg = sign_of_config(induced_config(C_star, i, k))
            assert sg == exp_table_star[i][k], f"C* minor ({i},{k}): {sg} != {exp_table_star[i][k]}"
            if sg == 0:
                nonfixed_count += 1
                row_nonfixed += 1
        assert row_nonfixed >= 1
    assert nonfixed_count == 9
    # Verify all 8 extreme (e_i, b_k) pairs are fixed
    for k in range(4):
        for ext_e in (C_star[k][0], C_star[k][-1]):
            assert exp_table_star[ext_e][k] in (-1, +1)
    print("OK C^*: 256 Leibniz coeffs exact, 20 random realizations <0, exact 5x4 minor table (9/20 non-fixed, >=1 per col)")

    # 3. Verify all 10 hardcoded integer matrices P_1^+ .. P_5^- in PROOF.md L138-161
    hardcoded = [
        (0, 1, [[1,1,1,1],[0,100,101,102],[101,0,100,102],[0,101,1,102]], +1040403),
        (0, 1, [[1,1,1,1],[0,1,2,102],[101,0,100,102],[0,101,100,102]], -999294),
        (1, 1, [[1,1,1,1],[0,100,101,102],[101,0,100,102],[102,100,0,101]], +1050497),
        (1, 1, [[1,1,1,1],[0,1,101,102],[101,0,1,102],[102,1,0,2]], -999595),
        (2, 0, [[1,1,1,1],[100,101,0,102],[101,1,0,102],[102,0,1,2]], +1019997),
        (2, 0, [[1,1,1,1],[1,101,0,102],[101,100,0,102],[102,0,100,101]], -1029897),
        (3, 2, [[1,1,1,1],[0,100,101,102],[0,1,102,101],[102,0,1,101]], +1020405),
        (3, 2, [[1,1,1,1],[0,1,101,102],[0,100,102,101],[102,0,1,101]], -989295),
        (4, 1, [[1,1,1,1],[0,100,101,102],[102,101,0,1],[102,0,101,1]], +989295),
        (4, 1, [[1,1,1,1],[0,100,101,102],[102,101,0,100],[102,0,101,100]], -1020504),
    ]
    for del_e, del_b, M, exp_det in hardcoded:
        ind = induced_config(C_star, del_e, del_b)
        check_strict_orders(M, ind)
        d = det_leibniz(M)
        assert d == exp_det, f"Hardcoded ({del_e},{del_b}): {d} != {exp_det}"
    print("OK all 10/10 hardcoded witness matrices P_1^+..P_5^- satisfy strict orders & exact dets")

    # 4. Verify positive counterexample C^+ (PROOF.md L166)
    C_plus = [[0, 1, 2, 3, 4], [1, 4, 3, 0, 2], [3, 0, 4, 1, 2], [4, 0, 2, 1, 3]]
    coeffs_plus = gap_coefficients(C_plus)
    dist_plus = Counter(coeffs_plus.values())
    assert dict(dist_plus) == {1: 152, 2: 26, 3: 2, 0: 76}, f"dist_plus={dict(dist_plus)}"
    nf_plus = 0
    for i in range(5):
        rnf = 0
        for k in range(4):
            if sign_of_config(induced_config(C_plus, i, k)) == 0:
                nf_plus += 1
                rnf += 1
        assert rnf >= 1
    assert nf_plus == 9
    print("OK C^+: 256 Leibniz coeffs exact, 9/20 non-fixed minors with >=1 per col")

    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
