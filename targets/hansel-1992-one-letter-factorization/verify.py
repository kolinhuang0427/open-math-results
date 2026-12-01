"""Exact integer verification for the refutation of the Hansel-Krob one-letter factorization question.

Zero floats, zero divisions, zero randomness. Uses exact integer polynomial arithmetic only.
"""


def poly_trim(coeffs):
    out = list(coeffs)
    while len(out) > 1 and out[-1] == 0:
        out.pop()
    return out


def poly_mul(p, q):
    res = [0] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        if a == 0:
            continue
        for j, b in enumerate(q):
            res[i + j] += a * b
    return poly_trim(res)


def poly_sub(p, q):
    n = max(len(p), len(q))
    res = []
    for i in range(n):
        a = p[i] if i < len(p) else 0
        b = q[i] if i < len(q) else 0
        res.append(a - b)
    return poly_trim(res)


def all_ones(n_terms):
    return [1] * n_terms


def exact_quotient_if_divides_all_ones(p, n_terms):
    """Given monic/unit-constant p with p[0] == 1, solve p * q = 1 + a + ... + a^(n_terms-1) in Z[a].

    Uses exact back-substitution q[k] = 1 - sum_{j=1..k} p[j]*q[k-j] (no division since p[0] == 1).
    Returns quotient q if deg(p) + deg(q) == n_terms - 1 and p * q == all_ones(n_terms), else None.
    """
    p = poly_trim(p)
    if p[0] != 1:
        return None
    deg_p = len(p) - 1
    if deg_p >= n_terms:
        return None
    deg_q = (n_terms - 1) - deg_p
    q = [0] * (deg_q + 1)
    for k in range(deg_q + 1):
        s = 0
        for j in range(1, min(k, deg_p) + 1):
            s += p[j] * q[k - j]
        q[k] = 1 - s
    if poly_mul(p, q) == all_ones(n_terms):
        return poly_trim(q)
    return None


def suite_1_minimal_counterexample():
    P = [1, 0, 1, 1, 0, 1]       # 1 + a^2 + a^3 + a^5
    Q = [1, 1, 0, -1, 0, 1, 1]    # 1 + a - a^3 + a^5 + a^6

    assert all(c in (0, 1) for c in P), f"P must have 0-1 coeffs: {P}"
    assert Q[3] == -1, f"Expected Q[3] == -1, got {Q[3]}"
    assert not all(c in (0, 1) for c in Q), "Q must not be 0-1"
    assert not all(c in (0, 1) for c in [-x for x in Q]), "-Q must not be 0-1"

    prod = poly_mul(P, Q)
    assert prod == all_ones(12), f"Expected 1 + ... + a^11, got {prod}"

    # Code factorization: C - 1 = a^12 - 1 = Q(a) * (a - 1) * P(a)
    a_minus_1 = [-1, 1]
    a12_minus_1 = [-1] + [0] * 11 + [1]
    code_lhs = poly_mul(poly_mul(Q, a_minus_1), P)
    assert code_lhs == a12_minus_1, f"Code factorization mismatch: {code_lhs}"
    print("Suite 1 PASS: n=11 (N=12) counterexample and code factorization exact.")


def suite_2_infinite_family():
    P = [1, 0, 1, 1, 0, 1]
    Q = [1, 1, 0, -1, 0, 1, 1]

    for m in range(1, 21):
        N = 12 * m
        Qm = [0] * (12 * (m - 1) + len(Q))
        for j in range(m):
            for idx, c in enumerate(Q):
                Qm[12 * j + idx] += c
        Qm = poly_trim(Qm)
        assert poly_mul(P, Qm) == all_ones(N), f"Product failed at m={m}"
        neg_indices = [i for i, c in enumerate(Qm) if c < 0]
        expected_neg = [12 * j + 3 for j in range(m)]
        assert neg_indices == expected_neg, f"Unexpected negative indices at m={m}: {neg_indices}"
        assert all(Qm[i] == -1 for i in neg_indices)
    print("Suite 2 PASS: Infinite family verified for m=1..20 (n=11..239).")


def suite_3_exhaustive_minimality():
    total_ce = 0
    for N in range(2, 13):
        n = N - 1
        found = []
        # Enumerate all P with P[0] = 1, deg P <= N-1, coeffs in {0,1}
        for mask in range(1 << (N - 1)):
            P = [1] + [(mask >> i) & 1 for i in range(N - 1)]
            Q = exact_quotient_if_divides_all_ones(P, N)
            if Q is not None:
                if not all(c in (0, 1) for c in Q):
                    found.append((poly_trim(P), Q))
        if N <= 11:
            assert len(found) == 0, f"Unexpected counterexample at N={N} (n={n}): {found}"
        else:
            assert len(found) == 1, f"Expected unique counterexample at N=12, got {found}"
            assert found[0] == ([1, 0, 1, 1, 0, 1], [1, 1, 0, -1, 0, 1, 1]), f"Mismatch: {found}"
        total_ce += len(found)
    assert total_ce == 1
    print("Suite 3 PASS: Exhaustive search N=2..12 confirms n=11 is the unique smallest counterexample.")


def suite_4_cyclotomic_and_hajos():
    Phi2 = [1, 1]
    Phi3 = [1, 1, 1]
    Phi4 = [1, 0, 1]
    Phi6 = [1, -1, 1]
    Phi12 = [1, 0, -1, 0, 1]

    P = poly_mul(poly_mul(Phi2, Phi4), Phi6)
    Q = poly_mul(Phi3, Phi12)
    assert P == [1, 0, 1, 1, 0, 1]
    assert Q == [1, 1, 0, -1, 0, 1, 1]
    assert poly_mul(P, Q) == all_ones(12)

    # Hajos tiling I + T = Z_12 with I = {0,2,3,5}, T = {0,4,8}
    I_set = [0, 2, 3, 5]
    T_set = [0, 4, 8]
    sums_mod_12 = [(i + t) % 12 for i in I_set for t in T_set]
    assert sorted(sums_mod_12) == list(range(12)), f"Not a Z_12 tiling: {sums_mod_12}"

    # Polynomial tiling identity: P(a) * (1 + a^4 + a^8) - (1 + ... + a^11) = a * (a^12 - 1)
    T_poly = [1, 0, 0, 0, 1, 0, 0, 0, 1]
    diff = poly_sub(poly_mul(P, T_poly), all_ones(12))
    expected_diff = [0, -1] + [0] * 11 + [1]  # -a + a^13 = a*(a^12 - 1)
    assert diff == expected_diff, f"Unexpected tiling difference: {diff}"
    print("Suite 4 PASS: Cyclotomic decomposition and Z_12 Hajos tiling verified.")


def main():
    suite_1_minimal_counterexample()
    suite_2_infinite_family()
    suite_3_exhaustive_minimality()
    suite_4_cyclotomic_and_hajos()
    print("PASS")


if __name__ == "__main__":
    main()
