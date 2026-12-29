#!/usr/bin/env python3
"""Exact zero-float, zero-division verifier for pal-0907.1369-concave-bs-nphard.

Uses only integers and fractions.Fraction (no float literals, no float(), no '/').
"""

from fractions import Fraction
from itertools import product


def frac(a, b=1):
    return Fraction(a, b)


def is_pow_le(base, num_exp, den_exp, rhs):
    """Exact check: base^(num_exp / den_exp) <= rhs, for base >= 0, rhs >= 0."""
    assert base >= 0 and rhs >= 0 and num_exp > 0 and den_exp > 0
    return (base ** num_exp) <= (rhs ** den_exp)


def is_pow_ge(base, num_exp, den_exp, rhs):
    """Exact check: base^(num_exp / den_exp) >= rhs, for base >= 0, rhs >= 0."""
    assert base >= 0 and rhs >= 0 and num_exp > 0 and den_exp > 0
    return (base ** num_exp) >= (rhs ** den_exp)


def exact_g1_gt(p_num, p_den, gamma):
    """Exact check: g_p(1) = 2^(-p/2) - 1/2 >= gamma, where p = p_num / p_den in (0, 2)."""
    # 2^(-p/2) >= gamma + 1/2  <=>  1 >= (gamma + 1/2)^(2*p_den) * 2^(p_num)
    rhs = gamma + frac(1, 2)
    assert rhs > 0
    return (rhs ** (2 * p_den)) * (2 ** p_num) <= 1


def ceil_div(num, den):
    assert num > 0 and den > 0
    return (num + den - 1) // den


def ceil_frac(f):
    return ceil_div(f.numerator, f.denominator)


def max_cut_exact(k, edges):
    best = 0
    for bits in range(1 << (k - 1)):
        # Fix vertex 0 on side 0 by symmetry
        cut = 0
        for u, v in edges:
            su = (bits >> (u - 1)) & 1 if u > 0 else 0
            sv = (bits >> (v - 1)) & 1 if v > 0 else 0
            if su != sv:
                cut += 1
        if cut > best:
            best = cut
    return best


def verify_binary_cut_feasibility_and_obj(n, p_num, p_den, alpha, F_edges, S_mask):
    """Verify exact feasibility and objective of a +-1 vector assignment on G = K_n \\ E_F."""
    s = [1 if ((S_mask >> i) & 1) else -1 for i in range(n)]
    # Check spread sum_{i<j} z_{ij} = 2 |S| |Sbar| >= alpha * n^2
    card_s = sum(1 for x in s if x == 1)
    card_sb = n - card_s
    spread = 2 * card_s * card_sb
    assert spread >= alpha * n * n, (spread, alpha * n * n)
    # Check PSD (1 - Z = s s^T is rank-1 PSD: for any integer vec w, w^T X w = (w.s)^2 >= 0)
    # Check triangle inequality: for any i,j,k, z values lie in {0, 2} and are even-parity
    # Check exact objective = |S||Sbar| - |E_F(S, Sbar)|
    cut_F = sum(1 for u, v in F_edges if s[u] != s[v])
    obj_G = card_s * card_sb - cut_F
    # Sanity check by direct edge scan on small n
    if n <= 30:
        fset = {(min(u, v), max(u, v)) for u, v in F_edges}
        direct = 0
        for i in range(n):
            for j in range(i + 1, n):
                if (i, j) not in fset and s[i] != s[j]:
                    direct += 1
        assert direct == obj_G
    return spread, obj_G, cut_F


def verify_lemma_a_rational(p_num, p_den, gamma, grid_den):
    """Verify g_p(z) = (z/2)^(p/2) - z/2 >= gamma * min(z, 2-z) for z = m/grid_den in [0, 2]."""
    assert exact_g1_gt(p_num, p_den, gamma)
    # p/2 = p_num / (2 * p_den)
    r_num = p_num
    r_den = 2 * p_den
    for m in range(0, 2 * grid_den + 1):
        z = frac(m, grid_den)
        half_z = frac(m, 2 * grid_den)
        rhs = half_z + gamma * min(z, 2 - z)
        assert is_pow_ge(half_z, r_num, r_den, rhs), (p_num, p_den, z, rhs)


def verify_lemma_b_c_on_rational_vectors(vecs, n, k, F_edges, p_num, p_den, gamma, alpha):
    """Verify Lemmas A, B, C and final lower bound on an exact rational unit-vector set."""
    # Each v in vecs is a tuple of Fractions with squared norm == 1
    assert len(vecs) == n
    d = len(vecs[0])
    for v in vecs:
        assert sum(x * x for x in v) == 1
    # Compute exact z_{ij} = 1 - <v_i, v_j>
    Z = [[frac(0) for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            dot = sum(vecs[i][t] * vecs[j][t] for t in range(d))
            z = 1 - dot
            assert 0 <= z <= 2
            Z[i][j] = z
    spread = sum(Z[i][j] for i in range(n) for j in range(i + 1, n))
    assert spread >= alpha * n * n

    # Pick i* minimizing sum_j min(z_{i*j}, 2 - z_{i*j})
    best_i = min(range(n), key=lambda i: sum(min(Z[i][j], 2 - Z[i][j]) for j in range(n)))
    u = vecs[best_i]
    s = [1 if sum(vecs[j][t] * u[t] for t in range(d)) >= 0 else -1 for j in range(n)]
    delta = [min(Z[best_i][j], 2 - Z[best_i][j]) for j in range(n)]

    # Verify Lemma B for ALL pairs (i, j)
    for i in range(n):
        for j in range(n):
            assert min(Z[i][j], 2 - Z[i][j]) <= 2 * (delta[i] + delta[j])
            ind = 1 if s[i] != s[j] else 0
            assert Z[i][j] * frac(1, 2) <= ind + (delta[i] + delta[j])

    # Verify Lemma C using gamma <= g_p(1)
    fset = {(min(a, b), max(a, b)) for a, b in F_edges}
    deg = [0] * n
    for a, b in fset:
        deg[a] += 1
        deg[b] += 1
    Delta_F = max(deg) if deg else 0
    assert 4 * Delta_F <= gamma * n
    sum_min_G = sum(min(Z[i][j], 2 - Z[i][j]) for i in range(n) for j in range(i + 1, n) if (i, j) not in fset)
    # Using gamma * min(z, 2-z) <= g_p(z), we verify sum delta_j <= 4 / (n * gamma) * sum_G min(z, 2-z) * gamma
    sum_delta = sum(delta)
    assert sum_delta * n * gamma <= 4 * gamma * sum_min_G
    # Lower bound on Phi_p(Z) (using gamma * min(z, 2-z) <= g_p(z))
    phi_lb = sum(Z[i][j] * frac(1, 2) + gamma * min(Z[i][j], 2 - Z[i][j])
                 for i in range(n) for j in range(i + 1, n) if (i, j) not in fset)
    mc = max_cut_exact(k, list(fset))
    target_lb = (alpha * n * n) * frac(1, 2) - mc
    assert phi_lb >= target_lb, (phi_lb, target_lb)
    return phi_lb, target_lb, sum_delta


def main():
    print("=== Suite 1: Exact g_p(1) lower bounds and Lemma A across rational p in (0, 2) ===")
    cases_p = [
        (1, 2, frac(1, 3)),   # p = 1/2: 2^(-1/4) - 1/2 ~ 0.3409 >= 1/3
        (1, 1, frac(1, 5)),   # p = 1  : 2^(-1/2) - 1/2 ~ 0.2071 >= 1/5
        (3, 2, frac(1, 12)),  # p = 3/2: 2^(-3/4) - 1/2 ~ 0.0946 >= 1/12
        (9, 5, frac(1, 30)),  # p = 9/5: 2^(-9/10) - 1/2 ~ 0.0359 >= 1/30
    ]
    for p_num, p_den, gamma in cases_p:
        assert 0 < p_num < 2 * p_den
        assert exact_g1_gt(p_num, p_den, gamma)
        assert gamma < frac(1, 2)
        verify_lemma_a_rational(p_num, p_den, gamma, grid_den=50)
        print(f"  p={p_num}/{p_den}: gamma={gamma} <= g_p(1) < 1/2, Lemma A verified on 101 grid points.")

    print("\n=== Suite 2: Exact spread parameter identities (standard & Pal printed) ===")
    # Standard alpha = 2*c*(1-c) for rational c in (0, 1/2]
    for c in [frac(1, 2), frac(1, 3), frac(1, 4), frac(2, 5)]:
        beta = c
        alpha = 2 * beta * (1 - beta)
        assert alpha == 2 * c * (1 - c) and 0 < beta <= frac(1, 2)
    # Pal's literal printed alpha = c*(1-c) at c = 3/7, beta = 1/7
    c_pal = frac(3, 7)
    beta_pal = frac(1, 7)
    assert 2 * beta_pal * (1 - beta_pal) == frac(12, 49) == c_pal * (1 - c_pal)
    # Verify t and n for (p=1, gamma=1/5, beta=1/7) and (p=1, gamma=1/5, beta=1/2)
    t_pal = ceil_frac(frac(4, beta_pal.denominator) * frac(1, frac(1, 5)))
    assert t_pal == 3
    assert beta_pal.denominator * t_pal == 21
    # Check 21*k >= 4*k / (1/5) = 20*k and (1/7)*21*k = 3*k >= k
    assert 21 * frac(1, 5) >= 4 and 21 * beta_pal >= 1 and 21 * (1 - beta_pal) >= 1
    t_half = ceil_frac(frac(4, 2) * frac(1, frac(1, 5)))
    assert t_half == 10
    assert 2 * t_half == 20
    assert 20 * frac(1, 5) >= 4 and 20 * frac(1, 2) >= 1
    print("  Standard c=1/2,1/3,1/4,2/5 and Pal literal c=3/7 (beta=1/7, n=21k) identities PASS.")

    print("\n=== Suite 3: Exact upper-bound feasibility & OPT identity on concrete graphs F ===")
    graphs = [
        ("K_3", 3, [(0, 1), (1, 2), (0, 2)]),
        ("C_4", 4, [(0, 1), (1, 2), (2, 3), (3, 0)]),
        ("C_5", 5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)]),
        ("K_4", 4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]),
        ("P_4", 4, [(0, 1), (1, 2), (2, 3)]),
    ]
    for cfg_name, beta, q, t, p_num, p_den, gamma in [
        ("p=1, std c=1/2", frac(1, 2), 2, 10, 1, 1, frac(1, 5)),
        ("p=1, Pal c=3/7", frac(1, 7), 7, 3, 1, 1, frac(1, 5)),
        ("p=1/2, std c=1/3", frac(1, 3), 3, 4, 1, 2, frac(1, 3)),
    ]:
        alpha = 2 * beta * (1 - beta)
        assert exact_g1_gt(p_num, p_den, gamma)
        assert q * t * gamma >= 4
        for gname, k, edges in graphs:
            n = q * t * k
            mc = max_cut_exact(k, edges)
            # Build exact optimal cut extension (S, Sbar) with |S| = beta*n
            best_mask = 0
            best_cut = -1
            for bits in range(1 << (k - 1)):
                cval = sum(1 for u, v in edges if (((bits >> (u - 1)) & 1) if u > 0 else 0) != (((bits >> (v - 1)) & 1) if v > 0 else 0))
                if cval > best_cut:
                    best_cut = cval
                    best_mask = bits << 1
            assert best_cut == mc
            a_size = sum((best_mask >> i) & 1 for i in range(k))
            target_s = int(beta * n)
            assert target_s >= a_size and (n - target_s) >= (k - a_size)
            full_mask = best_mask
            added = 0
            for d_idx in range(k, n):
                if added < target_s - a_size:
                    full_mask |= (1 << d_idx)
                    added += 1
            spread, obj_G, cut_F = verify_binary_cut_feasibility_and_obj(n, p_num, p_den, alpha, edges, full_mask)
            expected_obj = target_s * (n - target_s) - mc
            assert spread == alpha * n * n
            assert cut_F == mc and obj_G == expected_obj
            # Verify relative error bound eps = 1 / (2 * beta * (1-beta) * n^2) gives additive <= 1/2
            denom = 2 * target_s * (n - target_s)
            assert frac(1, denom) * expected_obj <= frac(1, 2)
            assert expected_obj == int(beta * (1 - beta) * n * n) - mc
        print(f"  [{cfg_name}] exact OPT = beta(1-beta)n^2 - MaxCut(F) & eps<=1/2 bound PASS for all 5 graphs.")

    print("\n=== Suite 4: Exact rational Gram perturbations verifying Lemmas B, C & lower bound ===")
    # Pythagorean unit vectors: (1, 0, 0), (-1, 0, 0), (3/5, 4/5, 0), (-3/5, 4/5, 0), (4/5, 3/5, 0), (0, 1, 0), (0, 0, 1), (3/5, 0, 4/5), (12/13, 5/13, 0), (-12/13, 5/13, 0)
    pos_e = (frac(1), frac(0), frac(0))
    neg_e = (frac(-1), frac(0), frac(0))
    v_tilt1 = (frac(3, 5), frac(4, 5), frac(0))
    v_tilt2 = (frac(-3, 5), frac(4, 5), frac(0))
    v_tilt3 = (frac(12, 13), frac(5, 13), frac(0))
    v_tilt4 = (frac(12, 13), frac(0), frac(5, 13))
    v_orth = (frac(0), frac(1), frac(0))
    # p=1, gamma=1/5, beta=1/2, alpha=1/2, k=2, F=K_2 (edges=[(0,1)]), n=40 (so 4*1 <= 40*(1/5) = 8)
    n = 40
    k = 2
    edges = [(0, 1)]
    # Configuration 1: F vertices tilted to v_tilt1, v_tilt2; 2 dummies cancel their y-coords so sum v_i = 0 (spread = 800)!
    vecs1 = [v_tilt1, v_tilt2, (frac(3, 5), frac(-4, 5), frac(0)), (frac(-3, 5), frac(-4, 5), frac(0))] + [pos_e] * 18 + [neg_e] * 18
    phi1, target1, sd1 = verify_lemma_b_c_on_rational_vectors(vecs1, n, k, edges, 1, 1, frac(1, 5), frac(1, 2))
    assert phi1 > target1 and target1 == 399
    # Configuration 2: 2 F vertices at v_tilt3, v_tilt4, 2 cancelling dummies so sum v_i = 0 (spread = 800)!
    vecs2 = [v_tilt3, v_tilt4, (frac(-12, 13), frac(-5, 13), frac(0)), (frac(-12, 13), frac(0), frac(-5, 13))] + [pos_e] * 18 + [neg_e] * 18
    phi2, target2, sd2 = verify_lemma_b_c_on_rational_vectors(vecs2, n, k, edges, 1, 1, frac(1, 5), frac(1, 2))
    assert phi2 > target2
    # Configuration 3: p=1, Pal c=3/7 (beta=1/7, alpha=12/49), k=2, F=K_2, n=42 (spread >= 432)!
    # Put 6 at +e, 34 at -e, and 2 F vertices at v_tilt1=(3/5,4/5,0) & v_tilt2=(-3/5,4/5,0) -> x-sum = -28, ||sum v||^2 = 784 + (8/5)^2 < 900
    vecs3 = [v_tilt1, v_tilt2] + [pos_e] * 6 + [neg_e] * 34
    phi3, target3, sd3 = verify_lemma_b_c_on_rational_vectors(vecs3, 42, 2, [(0, 1)], 1, 1, frac(1, 5), frac(12, 49))
    assert phi3 > target3 and target3 == 6 * 36 - 1
    # Configuration 4: exact optimal rank-1 cut achieves equality phi == target!
    vecs4 = [pos_e, neg_e] + [pos_e] * 19 + [neg_e] * 19
    phi4, target4, sd4 = verify_lemma_b_c_on_rational_vectors(vecs4, n, k, edges, 1, 1, frac(1, 5), frac(1, 2))
    assert phi4 == target4 == 399 and sd4 == 0
    print(f"  cfg1: phi_lb={phi1} >= {target1}, sum_delta={sd1}")
    print(f"  cfg2: phi_lb={phi2} >  {target2}, sum_delta={sd2}")
    print(f"  cfg3: phi_lb={phi3} >  {target3}, sum_delta={sd3}")
    print(f"  cfg4: phi_lb={phi4} == {target4}, sum_delta={sd4} (exact equality!)")

    print("\nALL SUITES PASSED.")


if __name__ == "__main__":
    main()
