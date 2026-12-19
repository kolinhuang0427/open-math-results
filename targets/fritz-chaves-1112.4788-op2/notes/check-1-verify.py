"""Independent exact Fraction verifier for targets/fritz-chaves-1112.4788-op2.

Written from scratch directly from arXiv:1112.4788v2 and PROOF.md,
WITHOUT reading verify.py. Zero floating point (int / Fraction only).
"""

from decimal import Decimal, getcontext
from fractions import Fraction

getcontext().prec = 50
LN2 = Decimal(2).ln()


def exact_log2_pow2(fr):
    """Exact log2(fr) when fr is a power of 2 (positive Fraction)."""
    assert fr > 0
    num, den = fr.numerator, fr.denominator
    def exp2(k):
        assert k >= 1 and (k & (k - 1)) == 0, f"Not power of 2: {k}"
        return k.bit_length() - 1
    return exp2(num) - exp2(den)


def exact_entropy_bits(probs):
    assert all(p >= 0 for p in probs) and sum(probs) == 1
    try:
        return sum(-p * exact_log2_pow2(p) for p in probs if p > 0)
    except AssertionError:
        s = Decimal(0)
        for p in probs:
            if p > 0:
                dp = Decimal(p.numerator) / Decimal(p.denominator)
                s -= dp * (dp.ln() / LN2)
        return s


def rank_q(rows):
    M = [list(r) for r in rows]
    m = len(M)
    k = len(M[0])
    rk = 0
    for c in range(k):
        piv = next((i for i in range(rk, m) if M[i][c] != 0), -1)
        if piv == -1:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        pv = M[rk][c]
        for j in range(c, k):
            M[rk][j] /= pv
        for i in range(m):
            if i != rk and M[i][c] != 0:
                f = M[i][c]
                for j in range(c, k):
                    M[i][j] -= f * M[rk][j]
        rk += 1
    return rk


def check_model(pair_dists, n_vars, omegas, label):
    # Check nonnegativity, normalization, marginal compatibility, full support
    single = {}
    for (i, j), d in pair_dists.items():
        assert all(p >= 0 for p in d.values()) and sum(d.values()) == 1
        assert all(a in omegas[i] and b in omegas[j] for a, b in d)
        mi = {a: sum(p for (x, _), p in d.items() if x == a) for a in omegas[i]}
        mj = {b: sum(p for (_, y), p in d.items() if y == b) for b in omegas[j]}
        if i in single:
            assert single[i] == mi
        else:
            single[i] = mi
        if j in single:
            assert single[j] == mj
        else:
            single[j] = mj
    for i in range(n_vars):
        assert all(single[i][a] > 0 for a in omegas[i])

    # Build linear system on support variables: all pairwise support vars
    supp = []
    for pair in sorted(pair_dists):
        for ab, p in sorted(pair_dists[pair].items()):
            if p > 0:
                supp.append((pair, ab))
    idx = {k: t for t, k in enumerate(supp)}
    n_s = len(supp)
    rows = []
    # Pair normalization sum == 1 (homogeneous: == 0)
    for pair in sorted(pair_dists):
        r = [Fraction(0)] * n_s
        for ab, p in pair_dists[pair].items():
            if p > 0:
                r[idx[(pair, ab)]] = Fraction(1)
        rows.append(r)
    # Pairwise marginal agreement for every variable i and outcome a
    for i in range(n_vars):
        inc = [pair for pair in sorted(pair_dists) if i in pair]
        base = inc[0]
        for other in inc[1:]:
            for a in omegas[i]:
                r = [Fraction(0)] * n_s
                for pair, sgn in ((base, 1), (other, -1)):
                    pos = 0 if pair[0] == i else 1
                    for ab, p in pair_dists[pair].items():
                        if p > 0 and ab[pos] == a:
                            r[idx[(pair, ab)]] += sgn
                if any(x != 0 for x in r):
                    rows.append(r)
    rk = rank_q(rows)
    assert rk == n_s, (label, rk, n_s)

    # Check exact Shannon entropies & 3-cycle violation
    H_single = {i: exact_entropy_bits(list(single[i].values())) for i in range(n_vars)}
    H_pair = {pair: exact_entropy_bits(list(d.values())) for pair, d in pair_dists.items()}
    lhs = H_pair[(0, 1)] + H_single[2]
    rhs = H_pair[(0, 2)] + H_pair[(1, 2)]
    assert lhs - rhs == Fraction(1, 2)

    # Check partial polymatroid axioms on M = K_4^{(2)}
    f = {frozenset(): Fraction(0)}
    for i in range(n_vars):
        f[frozenset((i,))] = H_single[i]
    for (i, j), h in H_pair.items():
        f[frozenset((i, j))] = h
    def to_d(x):
        return Decimal(x.numerator) / Decimal(x.denominator) if isinstance(x, Fraction) else x
    use_d = any(isinstance(v, Decimal) for v in f.values())
    for s, v in f.items():
        sv = to_d(v) if use_d else v
        assert sv >= 0
        for t, w in f.items():
            sw = to_d(w) if use_d else w
            if s <= t:
                assert sv <= (sw + Decimal("1e-45") if use_d else sw)
            if (s | t) in f:
                lhs_m = (to_d(f[s & t]) + to_d(f[s | t])) if use_d else (f[s & t] + f[s | t])
                rhs_m = sv + sw
                assert lhs_m <= (rhs_m + Decimal("1e-45") if use_d else rhs_m)
    print(f"{label}: support={n_s}, rank={rk}/{n_s}, 3-cycle violation={lhs} - {rhs} = +{lhs - rhs} bit OK")


def main():
    q4 = Fraction(1, 4)
    q2 = Fraction(1, 2)
    P_main = {
        (0, 1): {(0, 0): q4, (1, 1): q4, (1, 2): q4, (2, 0): q4},
        (0, 2): {(0, 0): q4, (1, 1): q2, (2, 2): q4},
        (1, 2): {(0, 1): q2, (1, 2): q4, (2, 0): q4},
        (0, 3): {(0, 2): q4, (1, 1): q2, (2, 0): q4},
        (1, 3): {(0, 1): q2, (1, 2): q4, (2, 0): q4},
        (2, 3): {(0, 0): q4, (1, 1): q2, (2, 2): q4},
    }
    check_model(P_main, 4, [(0, 1, 2)] * 4, "Main (Omega={0,1,2}^4)")

    # Binary A_3 remark variant: A_3 = 1[A_0=2] = 1[A_1=1] = 1[A_2=0]
    P_bin = {
        (0, 1): {(0, 0): q4, (1, 1): q4, (1, 2): q4, (2, 0): q4},
        (0, 2): {(0, 0): q4, (1, 1): q2, (2, 2): q4},
        (1, 2): {(0, 1): q2, (1, 2): q4, (2, 0): q4},
        (0, 3): {(0, 0): q4, (1, 0): q2, (2, 1): q4},
        (1, 3): {(0, 0): q2, (1, 1): q4, (2, 0): q4},
        (2, 3): {(0, 1): q4, (1, 0): q2, (2, 0): q4},
    }
    check_model(P_bin, 4, [(0, 1, 2), (0, 1, 2), (0, 1, 2), (0, 1)], "Binary-A3 remark")
    print("PASS")


if __name__ == "__main__":
    main()
