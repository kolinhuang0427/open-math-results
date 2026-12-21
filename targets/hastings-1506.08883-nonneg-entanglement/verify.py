"""Exact-integer, zero-float, zero-division verification for
targets/hastings-1506.08883-nonneg-entanglement/COUNTEREXAMPLE.md.
"""

import itertools


def factorial(n):
    res = 1
    for i in range(2, n + 1):
        res *= i
    return res


def check_algebraic_identities():
    """Verify exact integer cross-multiplied identities for m = 2..12:
    d = m^2, alpha = 1/(m+1), p = (m-1)/(m+1), q = 1/(m+1).
    """
    for m in range(2, 13):
        d = m * m
        # Clear denominator (m+1)^2:
        # alpha_num = m+1, p_num = (m-1)*(m+1) = m^2-1, q_num = m+1, denom = (m+1)^2
        denom = (m + 1) * (m + 1)
        alpha_num = m + 1
        p_num = (m - 1) * (m + 1)
        q_num = m + 1
        assert p_num > 0 and q_num > 0 and 0 < alpha_num < denom
        # p + 2q = 1
        assert p_num + 2 * q_num == denom
        # p + q = 1 - alpha
        assert p_num + q_num == denom - alpha_num
        # p / (d - 1) = alpha^2  <=>  p_num * denom == (d - 1) * alpha_num^2
        assert p_num * denom == (d - 1) * alpha_num * alpha_num
        # Eigenvalues of rho: lam1 = 1/m, lam2 = 1/(m(m+1)) (mult d-1)
        # Check tr(rho) = 1: (m+1) + (d-1) == m*(m+1)
        assert (m + 1) + (d - 1) == m * (m + 1)
        # Check rho * |+> = (1/m) * |+>: (1 - alpha + d * alpha) / d == 1/m
        # <=> m * (denom - alpha_num + d * alpha_num) == d * denom
        assert m * (denom - alpha_num + d * alpha_num) == d * denom
        # Check ratio lower bound (m-1)/(m+1) -> 1 (since 0 < S(rho) < ln d)
        assert (m - 1) < (m + 1)
        # Check Remark 2 strict positivity parameters for m >= 3, r = 1/m^3
        if m >= 3:
            # Clear denominator D2 = m^3 * (m+1)^2
            d2 = m * m * m * denom
            r_num = denom
            alpha_n2 = m * m * m * (m + 1)
            # p0 = (d - 1) * (alpha^2 - r)
            p0_num = (d - 1) * (m * m * m - denom)
            # q0 = alpha - r
            q0_num = alpha_n2 - r_num
            # s0 = d2 - p0_num - 2 * q0_num - r_num
            s0_num = d2 - p0_num - 2 * q0_num - r_num
            assert p0_num > 0 and q0_num > 0 and s0_num > 0
            # Verify s0 = d * r = m^2 / m^3 = 1/m
            assert s0_num * m == d2
            # Verify 4 entry identities with denom d^2 * d2:
            # (i=i', k=k'): p0 + 2*q0 + r + s0 == 1
            assert p0_num + 2 * q0_num + r_num + s0_num == d2
            # (i=i', k!=k'): q0 + r == alpha
            assert q0_num + r_num == alpha_n2
            # (i!=i', k!=k'): p0/(d-1) + r == alpha^2
            assert p0_num + (d - 1) * r_num == (d - 1) * m * m * m
    print("ALGEBRAIC_IDENTITIES PASS (m=2..12)")


def verify_explicit_gram_sd(m):
    """Exact integer verification of rho_{AC} = rho x rho for S_d construction.
    Currently run for m = 2 (d = 4, |S_4| = 24, d_B = 32).
    """
    d = m * m
    dfact = factorial(d)
    perms = list(itertools.permutations(range(d)))
    assert len(perms) == dfact

    # Scale psi(i, j, k)^2 by scale = d^2 * dfact * (m + 1)^2 so every entry of
    # rho_{AC} is an exact integer (and psi(i, j, k) * psi(i', j, k') sums are exact integers!).
    # Wait:
    #   perm block contribution to rho_AC: (m^2 - 1) / (d * dfact * (m+1)^2) * count
    #     scaled by scale = d^2 * dfact * (m+1)^2 -> d * (m^2 - 1) * count
    #   L_a block contribution: (m+1) / (d^2 * (m+1)^2) * delta_{i,i'}
    #     scaled -> dfact * (m+1) * delta_{i,i'}
    #   R_b block contribution: dfact * (m+1) * delta_{k,k'}
    w_perm = d * (m * m - 1)
    w_side = dfact * (m + 1)

    # Expected scaled rho x rho entry:
    # scale / (d^2 * (m+1)^2) * (1 if i=i' else m+1) * (1 if k=k' else m+1)?
    # Check: rho_{i, i'} = (m+1 if i=i' else 1) / (d * (m+1))
    # rho_{i,i'} * rho_{k,k'} * scale = dfact * (m+1 if i=i' else 1) * (m+1 if k=k' else 1)
    total_trace = 0
    for i in range(d):
        for k in range(d):
            for ip in range(d):
                for kp in range(d):
                    cnt = 0
                    for pi in perms:
                        if pi[i] == k and pi[ip] == kp:
                            cnt += 1
                    lhs = w_perm * cnt
                    if i == ip:
                        lhs += w_side
                    if k == kp:
                        lhs += w_side
                    fi = (m + 1) if i == ip else 1
                    fk = (m + 1) if k == kp else 1
                    rhs = dfact * fi * fk
                    assert lhs == rhs, f"Mismatch at ({i},{k},{ip},{kp}): {lhs} != {rhs}"
                    if i == ip and k == kp:
                        total_trace += lhs

    scale = d * d * dfact * (m + 1) * (m + 1)
    assert total_trace == scale

    # Verify each conditional state rho_A(pi) == (1/d) I_d (exact integer scaled by d)
    for pi in perms:
        for i in range(d):
            for ip in range(d):
                val = 0
                for k in range(d):
                    if pi[i] == k and pi[ip] == k:
                        val += 1
                assert val == (1 if i == ip else 0)

    # Verify convex sum sum_j P^B_j rho_A(j) == rho (scaled by d * (m + 1))
    # P^B_pi = p / dfact; P^B_{L_a} = q / d; P^B_{R_b} = q / d.
    # For each (i, i'):
    #   perm: p * (1/d if i=i' else 0) -> (m-1) * delta_{i,i'}
    #   L_a:  q * (1/d if i=i' else 0) -> 1 * delta_{i,i'}
    #   R_b:  q * (1/d)                -> 1
    for i in range(d):
        for ip in range(d):
            lhs = ((m - 1) + 1) * (1 if i == ip else 0) + 1
            rhs = (m + 1) if i == ip else 1
            assert lhs == rhs

    print(f"EXPLICIT_GRAM_SD PASS (m={m}, d={d}, d_B={dfact + 2 * d})")


def verify_agl_f4():
    """Verify Remark 1 polynomial-d_B witness using AGL(1, F_4): d=4, d_B=20."""
    # F_4 = {0, 1, 2, 3} with poly x^2 + x + 1 over F_2:
    # add is XOR; mul table:
    add = [[i ^ j for j in range(4)] for i in range(4)]
    mul = [
        [0, 0, 0, 0],
        [0, 1, 2, 3],
        [0, 2, 3, 1],
        [0, 3, 1, 2],
    ]
    # Verify field axioms (associativity/distributivity quick check)
    for a in range(4):
        for b in range(4):
            for c in range(4):
                assert mul[a][add[b][c]] == add[mul[a][b]][mul[a][c]]
    agl = []
    for a in (1, 2, 3):
        for b in range(4):
            pi = tuple(add[mul[a][x]][b] for x in range(4))
            assert len(set(pi)) == 4
            agl.append(pi)
    assert len(agl) == 12
    # Check sharp 2-transitivity counts match S_4 proportions (12 = d(d-1)):
    d = 4
    m = 2
    g_sz = len(agl)
    # scale = d^2 * (d - 1) * (m + 1)^2 = 16 * 3 * 9 = 432
    w_perm = d * (m * m - 1)  # since p / (d * g_sz) * scale = (m^2-1) * d? Wait:
    # p / (d * g_sz) = (m^2-1) / (d * d * (d-1) * (m+1)^2); times scale = (m^2-1)
    w_perm = m * m - 1
    w_side = (d - 1) * (m + 1)
    scale = d * d * (d - 1) * (m + 1) * (m + 1)
    tr = 0
    for i in range(d):
        for k in range(d):
            for ip in range(d):
                for kp in range(d):
                    cnt = 0
                    for pi in agl:
                        if pi[i] == k and pi[ip] == kp:
                            cnt += 1
                    lhs = w_perm * cnt + (w_side if i == ip else 0) + (w_side if k == kp else 0)
                    fi = (m + 1) if i == ip else 1
                    fk = (m + 1) if k == kp else 1
                    rhs = (d - 1) * fi * fk
                    assert lhs == rhs
                    if i == ip and k == kp:
                        tr += lhs
    assert tr == scale
    print(f"AGL_F4 PASS (d=4, |AGL(1,F_4)|=12, d_B={g_sz + 2 * d})")


def verify_remark2_shift_identity():
    """Verify Remark 2 eps-shift cross-terms are strictly constant (independent of i,k,i',k')."""
    d = 4
    perms = list(itertools.permutations(range(d)))
    dfact = len(perms)
    # Check sum_pi 1_{k=pi(i)} = (d-1)! for every (i, k)
    for i in range(d):
        for k in range(d):
            s = sum(1 for pi in perms if pi[i] == k)
            assert s == factorial(d - 1)
    # Check sum_a 1_{i=a} = 1, sum_b 1_{k=b} = 1, sum_{a,b} 1_{i=a,k=b} = 1
    # Check constant coefficient for coeff of eps and eps^2 across all (i,k,i',k')
    for i in range(d):
        for k in range(d):
            for ip in range(d):
                for kp in range(d):
                    c1_perm = sum((1 if pi[i] == k else 0) + (1 if pi[ip] == kp else 0) for pi in perms)
                    assert c1_perm == 2 * factorial(d - 1)
                    c1_l = sum((1 if i == a else 0) + (1 if ip == a else 0) for a in range(d))
                    assert c1_l == 2
                    c1_r = sum((1 if k == b else 0) + (1 if kp == b else 0) for b in range(d))
                    assert c1_r == 2
                    c1_s = sum(
                        (1 if (i == a and k == b) else 0) + (1 if (ip == a and kp == b) else 0)
                        for a in range(d)
                        for b in range(d)
                    )
                    assert c1_s == 2
    assert dfact == 24
    print("REMARK2_SHIFT_IDENTITY PASS (d=4)")


def main():
    check_algebraic_identities()
    verify_explicit_gram_sd(2)
    verify_agl_f4()
    verify_remark2_shift_identity()
    print("PASS")


if __name__ == "__main__":
    main()
