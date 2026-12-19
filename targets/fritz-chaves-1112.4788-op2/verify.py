"""Pure-stdlib exact Fraction verifier for
targets/fritz-chaves-1112.4788-op2/PROOF.md (arXiv:1112.4788v2 Section VIII Problem 5).
Zero IEEE-754 floating point.
"""

from fractions import Fraction


def exact_entropy_dyadic(dist):
    """Exact log_2 entropy when every positive probability is 2^{-k} for integer k >= 0."""
    total = Fraction(0)
    for p in dist.values():
        if p == 0:
            continue
        assert p.numerator == 1 and p.denominator > 0 and (p.denominator & (p.denominator - 1)) == 0
        k = p.denominator.bit_length() - 1
        total += p * k
    return total


def rank_fraction(rows):
    M = [[Fraction(x) for x in r] for r in rows]
    nr, nc = len(M), len(M[0])
    r = 0
    for c in range(nc):
        piv = next((i for i in range(r, nr) if M[i][c] != 0), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        inv = Fraction(1) / M[r][c]
        M[r] = [x * inv for x in M[r]]
        for i in range(r + 1, nr):
            f = M[i][c]
            if f != 0:
                M[i] = [M[i][j] - f * M[r][j] for j in range(nc)]
        r += 1
    return r


def marg(P, pos):
    m = {0: Fraction(0), 1: Fraction(0), 2: Fraction(0)}
    for k, v in P.items():
        m[k[pos]] += v
    return m


def main():
    F = Fraction
    pairs = {
        (0, 1): {(0, 0): F(1, 4), (1, 1): F(1, 4), (1, 2): F(1, 4), (2, 0): F(1, 4)},
        (0, 2): {(0, 0): F(1, 4), (1, 1): F(1, 2), (2, 2): F(1, 4)},
        (1, 2): {(0, 1): F(1, 2), (1, 2): F(1, 4), (2, 0): F(1, 4)},
        (0, 3): {(0, 2): F(1, 4), (1, 1): F(1, 2), (2, 0): F(1, 4)},
        (1, 3): {(0, 1): F(1, 2), (1, 2): F(1, 4), (2, 0): F(1, 4)},
        (2, 3): {(0, 0): F(1, 4), (1, 1): F(1, 2), (2, 2): F(1, 4)},
    }

    # 1. Verify valid distributions, full marginal support on {0,1,2}, and exact compatibility
    for p, P in pairs.items():
        assert all(v > 0 for v in P.values())
        assert sum(P.values()) == 1
        assert len(P) in (3, 4)

    # Verify the five deterministic bijection rules stated in PROOF.md
    for (a, b) in pairs[(0, 2)]: assert b == a
    for (a, b) in pairs[(1, 2)]: assert b == (a + 1) % 3
    for (a, b) in pairs[(0, 3)]: assert b == (2 - a) % 3
    for (a, b) in pairs[(1, 3)]: assert b == (a + 1) % 3
    for (a, b) in pairs[(2, 3)]: assert b == a

    margs = {}
    for v in range(4):
        ms = [marg(P, 0 if p[0] == v else 1) for p, P in pairs.items() if v in p]
        assert len(ms) == 3 and all(m == ms[0] for m in ms)
        assert all(ms[0][a] > 0 for a in (0, 1, 2)), f"Variable {v} lacks full support!"
        margs[v] = ms[0]
    print("OK: All 6 pairwise distributions valid, compatible, full marginal support on {0,1,2}.")

    # 2. Verify extreme-point property: support linear system has full column rank 19/19 over Q
    supp_vars = [(p, k) for p in sorted(pairs) for k in sorted(pairs[p])]
    assert len(supp_vars) == 19
    vidx = {sv: i for i, sv in enumerate(supp_vars)}
    rows = []
    # Normalization equations
    for p in sorted(pairs):
        row = [F(0)] * 19
        for k in pairs[p]:
            row[vidx[(p, k)]] = F(1)
        rows.append(row)
    # Marginal compatibility equations
    for v in range(4):
        inc = [(p, 0 if p[0] == v else 1) for p in sorted(pairs) if v in p]
        p0, pos0 = inc[0]
        for p1, pos1 in inc[1:]:
            for a in (0, 1, 2):
                row = [F(0)] * 19
                for k in pairs[p0]:
                    if k[pos0] == a:
                        row[vidx[(p0, k)]] += F(1)
                for k in pairs[p1]:
                    if k[pos1] == a:
                        row[vidx[(p1, k)]] -= F(1)
                if any(row):
                    rows.append(row)
    rk = rank_fraction(rows)
    assert rk == 19, (rk, 19)
    print(f"OK: Support constraint matrix has full column rank {rk}/19 over Q (unique extreme point!).")

    # 3. Verify exact Shannon entropies (dyadic probabilities!) and +1/2 bit violation
    H0 = exact_entropy_dyadic(margs[0])
    H1 = exact_entropy_dyadic(margs[1])
    H2 = exact_entropy_dyadic(margs[2])
    H3 = exact_entropy_dyadic(margs[3])
    H01 = exact_entropy_dyadic(pairs[(0, 1)])
    H02 = exact_entropy_dyadic(pairs[(0, 2)])
    H12 = exact_entropy_dyadic(pairs[(1, 2)])
    H03 = exact_entropy_dyadic(pairs[(0, 3)])
    H13 = exact_entropy_dyadic(pairs[(1, 3)])
    H23 = exact_entropy_dyadic(pairs[(2, 3)])
    assert (H0, H1, H2, H3) == (F(3, 2), F(3, 2), F(3, 2), F(3, 2))
    assert (H01, H02, H12, H03, H13, H23) == (F(2), F(3, 2), F(3, 2), F(3, 2), F(3, 2), F(3, 2))

    # Partial polymatroid check for all S, T in M with S u T in M (follows from Shannon entropy on each pair)
    f_vals = {
        frozenset(): F(0),
        frozenset([0]): H0, frozenset([1]): H1, frozenset([2]): H2, frozenset([3]): H3,
        frozenset([0, 1]): H01, frozenset([0, 2]): H02, frozenset([1, 2]): H12,
        frozenset([0, 3]): H03, frozenset([1, 3]): H13, frozenset([2, 3]): H23,
    }
    for S in f_vals:
        assert f_vals[S] >= 0
        for T in f_vals:
            if S <= T:
                assert f_vals[S] <= f_vals[T]
            if (S | T) in f_vals:
                assert f_vals[S & T] + f_vals[S | T] <= f_vals[S] + f_vals[T]

    # Exact 3-cycle violation: f({0,1}) + f({2}) <= f({0,2}) + f({1,2})
    lhs = H01 + H2
    rhs = H02 + H12
    assert lhs == F(7, 2) and rhs == F(3) and lhs - rhs == F(1, 2)
    print(f"OK: Exact entropies H(0)=H(1)=H(2)=H(3)=H(02)=H(12)=H(03)=H(13)=H(23)=3/2, H(01)=2;")
    print(f"    partial polymatroid axioms hold; 3-cycle violated: {lhs} > {rhs} (gap = +{lhs - rhs} bit!).")

    # 4. Also check binary A_3 remark (A_3 = 1[A_0=2] = 1[A_1=1] = 1[A_2=0]) has full rank 19/19!
    pairs_bin = dict(pairs)
    pairs_bin[(0, 3)] = {(0, 0): F(1, 4), (1, 0): F(1, 2), (2, 1): F(1, 4)}
    pairs_bin[(1, 3)] = {(0, 0): F(1, 2), (1, 1): F(1, 4), (2, 0): F(1, 4)}
    pairs_bin[(2, 3)] = {(0, 1): F(1, 4), (1, 0): F(1, 2), (2, 0): F(1, 4)}
    svb = [(p, k) for p in sorted(pairs_bin) for k in sorted(pairs_bin[p])]
    vidxb = {sv: i for i, sv in enumerate(svb)}
    rowsb = []
    for p in sorted(pairs_bin):
        r = [F(0)] * len(svb)
        for k in pairs_bin[p]: r[vidxb[(p, k)]] = F(1)
        rowsb.append(r)
    for v in range(4):
        inc = [(p, 0 if p[0] == v else 1) for p in sorted(pairs_bin) if v in p]
        p0, pos0 = inc[0]
        for p1, pos1 in inc[1:]:
            for a in (0, 1, 2):
                r = [F(0)] * len(svb)
                for k in pairs_bin[p0]:
                    if k[pos0] == a: r[vidxb[(p0, k)]] += F(1)
                for k in pairs_bin[p1]:
                    if k[pos1] == a: r[vidxb[(p1, k)]] -= F(1)
                if any(r): rowsb.append(r)
    assert rank_fraction(rowsb) == len(svb) == 19
    print("OK: Binary A_3 remark also verified (rank 19/19 over Q).")
    # Check exact remark inequality 2^3 < 3^2 < 2^4 (used? No, remove from PROOF.md if unused — wait, H3=3/2 here!)
    print("PASS")


if __name__ == "__main__":
    main()
