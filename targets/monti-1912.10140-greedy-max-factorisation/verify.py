#!/usr/bin/env python3
"""Zero-float exact verifier for monti-1912.10140-greedy-max-factorisation."""

from fractions import Fraction
import itertools


def de_bruijn(q: int, k: int) -> tuple[int, ...]:
    """Return a cyclic de Bruijn sequence of order k over {0, ..., q-1} (length q^k)."""
    assert q >= 1 and k >= 2
    if q == 1:
        return (0,)
    a = [0] * (q * k)
    seq: list[int] = []

    def db(t: int, p: int) -> None:
        if t > k:
            if k % p == 0:
                seq.extend(a[1 : p + 1])
        else:
            a[t] = a[t - p]
            db(t + 1, p)
            for j in range(a[t - p] + 1, q):
                a[t] = j
                db(t + 1, t)

    db(1, 1)
    assert len(seq) == q ** k
    ext = seq + seq[: k - 1]
    seen = {tuple(ext[i : i + k]) for i in range(len(seq))}
    assert len(seen) == q ** k
    return tuple(seq)


def greedy_max_factorisation(w: tuple[int, ...], k: int):
    """Exact implementation of Algorithm algo:2-approx (1912.10140v1 L392-422)."""
    n = len(w)
    p = 0
    D: set[tuple[int, ...]] = set()
    F: list[tuple[int, ...]] = []
    while p < n:
        best_j = None
        best_t = None
        for j in range(p, n):
            # Longest new k-factor ending at j (smallest t >= max(p, j-k+1))
            lo = max(p, j - k + 1)
            for t in range(lo, j + 1):
                sub = w[t : j + 1]
                if sub not in D:
                    best_j = j
                    best_t = t
                    break
            if best_j is not None:
                break
        if best_j is None:
            break
        assert best_t is not None
        chosen = w[best_t : best_j + 1]
        assert chosen not in D and 1 <= len(chosen) <= k
        # Check strict uniqueness of longest k-factor ending at best_j:
        for t2 in range(best_t + 1, best_j + 1):
            assert len(w[t2 : best_j + 1]) < len(chosen)
        D.add(chosen)
        if p < best_t:
            rem = w[p:best_t]
            for i in range(0, len(rem), k):
                F.append(rem[i : i + k])
        F.append(chosen)
        p = best_j + 1
    if p < n:
        rem = w[p:n]
        for i in range(0, len(rem), k):
            F.append(rem[i : i + k])
    # Validate output factorisation and D(F) == D
    assert sum(len(x) for x in F) == n
    assert all(1 <= len(x) <= k for x in F)
    flat: list[int] = []
    for x in F:
        flat.extend(x)
    assert tuple(flat) == w
    assert set(F) == D, "filler chunks introduced unexpected factor"
    return F, D


def build_universal(q: int, k: int):
    X = 0
    A = tuple(range(1, q + 1))
    B = tuple(range(q + 1, 2 * q + 1))
    AB = A + B
    phi = {A[i]: B[i] for i in range(q)}
    Xk = (X,) * k

    # Prefix P = P_0 + R copies of Z_u for all u in (A U B)^{k-1}
    p0 = [X] * (k * (k + 1) // 2)
    R = 2 * k * k
    pref = list(p0)
    for u in itertools.product(AB, repeat=k - 1):
        z_u = Xk + u + Xk
        pref.extend(z_u * R)

    # Middle M = concat_{a in A^k} M_a
    mid: list[int] = []
    opt_F: list[tuple[int, ...]] = []
    for i in range(0, len(pref), k):
        opt_F.append(tuple(pref[i : i + k]))
    A_k = set()
    AB_km1 = set()
    for a_tup in itertools.product(A, repeat=k):
        A_k.add(a_tup)
        b_suf = tuple(phi[x] for x in a_tup[:-1])
        v_tup = (a_tup[-1],) + b_suf
        AB_km1.add(v_tup)
        mid.extend(Xk + a_tup + b_suf + Xk)
        opt_F.append(Xk)
        opt_F.append(a_tup[:-1])
        opt_F.append(v_tup)
        opt_F.append(Xk)

    # Tail S = k copies of X^k T' X^k (cyclic wrap handles q=1, k>=3 too)
    T = tuple(A[i] for i in de_bruijn(q, k))
    L = len(T)
    Tp = T + tuple(T[i % L] for i in range(k - 1))
    tail: list[int] = []
    for r in range(k):
        tail.extend(Xk + Tp + Xk)
        opt_F.append(Xk)
        if r > 0:
            opt_F.append(Tp[:r])
        pos = r
        while pos < L:
            opt_F.append(Tp[pos : pos + k])
            pos += k
        if pos < len(Tp):
            opt_F.append(Tp[pos:])
        opt_F.append(Xk)

    w_p = tuple(pref)
    w_pm = tuple(pref + mid)
    w = tuple(pref + mid + tail)

    # Validate explicit OPT witness F*
    assert sum(len(x) for x in opt_F) == len(w)
    assert all(1 <= len(x) <= k for x in opt_F)
    flat: list[int] = []
    for x in opt_F:
        flat.extend(x)
    assert tuple(flat) == w
    opt_D = set(opt_F)
    assert len(A_k) == q ** k and len(AB_km1) == q ** k
    assert A_k.isdisjoint(AB_km1)
    assert A_k <= opt_D and AB_km1 <= opt_D
    assert len(opt_D) >= 2 * (q ** k)
    return w_p, w_pm, w, A_k, opt_D, p0


def fmt_frac(x: Fraction, digits: int = 5) -> str:
    scale = 10 ** digits
    n = (abs(x.numerator) * scale + x.denominator // 2) // x.denominator
    sign = "-" if x < 0 else ""
    whole, frac = divmod(n, scale)
    return f"{sign}{whole}.{frac:0{digits}d}"


def check_universal(k: int, q: int) -> None:
    w_p, w_pm, w, A_k, opt_D, p0 = build_universal(q, k)
    # Check P_0 exact behaviour
    _, D0 = greedy_max_factorisation(tuple(p0), k)
    assert D0 == {(0,) * s for s in range(1, k + 1)}
    # Check P, P+M, P+M+S exact step behaviour
    _, Dp = greedy_max_factorisation(w_p, k)
    assert Dp.isdisjoint(A_k), "prefix unexpectedly contained a word of A^k"
    assert len(Dp) <= k + 2 * k * k * ((2 * q) ** (k - 1))
    _, Dm = greedy_max_factorisation(w_pm, k)
    assert Dm == Dp | A_k, "middle did not add precisely A^k"
    _, Df = greedy_max_factorisation(w, k)
    assert Df == Dm, "tail unexpectedly added a new factor"
    assert len(opt_D) <= 2 * len(Df)
    print(
        f"UNIV_OK k={k} q={q:2d} n={len(w):6d} q^k={q**k:3d} "
        f"dP={len(Dp):4d} dG={len(Df):4d} dOPT>={len(opt_D):4d} "
        f"ratio>={fmt_frac(Fraction(len(opt_D), len(Df)))}"
    )


def check_minimal_k2(q: int) -> None:
    """Minimal k=2 family: exact dG = q^2 + 5q + 3, dOPT >= 2q^2 + 4q + 2."""
    X = 0
    A = tuple(range(1, q + 1))
    B = tuple(range(q + 1, 2 * q + 1))
    phi = {A[i]: B[i] for i in range(q)}
    pref = [X, X, X, X]
    for s in A + B:
        pref.extend([X, s, X, X, s, X, X])
    # Wait: verify whether (a, X) / (b, X) is added in middle/tail
    # Middle: X X a_1 a_2 b_1 X X (for each (a_1, a_2) in A^2)
    mid: list[int] = []
    opt_F: list[tuple[int, ...]] = [(X,), (X,), (X, X)]
    for s in A + B:
        opt_F.extend([(X, s), (X,), (X,), (s,), (X, X)])
    A2 = set()
    AB = set()
    for a1 in A:
        for a2 in A:
            b1 = phi[a1]
            A2.add((a1, a2))
            AB.add((a2, b1))
            mid.extend([X, X, a1, a2, b1, X, X])
            opt_F.extend([(X, X), (a1,), (a2, b1), (X, X)])
    # Tail: 2 copies of X X T' X X
    T = tuple(A[i] for i in de_bruijn(q, 2))
    L = len(T)
    Tp = T + T[:1]
    tail: list[int] = []
    for r in range(2):
        tail.extend([X, X] + list(Tp) + [X, X])
        opt_F.append((X, X))
        if r > 0:
            opt_F.append(Tp[:r])
        pos = r
        while pos < L:
            opt_F.append(Tp[pos : pos + 2])
            pos += 2
        if pos < len(Tp):
            opt_F.append(Tp[pos:])
        opt_F.append((X, X))
    w = tuple(pref + mid + tail)
    assert sum(len(x) for x in opt_F) == len(w)
    assert all(1 <= len(x) <= 2 for x in opt_F)
    flat: list[int] = []
    for x in opt_F:
        flat.extend(x)
    assert tuple(flat) == w
    opt_D = set(opt_F)
    assert len(opt_D) == 2 * q * q + 4 * q + 2
    _, Dg = greedy_max_factorisation(w, 2)
    # Exact count: {X, XX} (2) + A U B (2q) + {Xs} (2q) + A^2 (q^2) + {bX} (q) + {(T'[L], X)} (1)
    assert len(Dg) == q * q + 5 * q + 3
    assert len(opt_D) <= 2 * len(Dg)
    print(
        f"MIN_K2_OK q={q:3d} |Sigma|={2*q+1:3d} n={len(w):5d} "
        f"dG={len(Dg):5d} (== {q*q+5*q+3}) dOPT={len(opt_D):5d} (== {2*q*q+4*q+2}) "
        f"ratio={fmt_frac(Fraction(len(opt_D), len(Dg)))}"
    )


def check_asymptotic_algebra() -> None:
    """Exact Fraction verification of 2q^k / (q^k + k + 2k^2 (2q)^{k-1}) -> 2."""
    for k in [2, 3, 4, 5]:
        # Choose q so that k + 2*k^2*(2q)^(k-1) <= q^k / 100 (ratio >= 200/101 > 1.98)
        q = 100 * (2 * k * k * (2 ** (k - 1)) + k)
        num = 2 * (q ** k)
        den = q ** k + k + 2 * k * k * ((2 * q) ** (k - 1))
        ratio = Fraction(num, den)
        assert ratio > Fraction(198, 100) and ratio < 2
        print(f"ASYMP_OK k={k} q={q} theor_lb={fmt_frac(ratio, 6)} (> 1.98)")


if __name__ == "__main__":
    for k, qs in [(2, [2, 4, 8, 12]), (3, [2, 3, 4]), (4, [2])]:
        for q in qs:
            check_universal(k, q)
    for q in [2, 5, 10, 20, 40]:
        check_minimal_k2(q)
    check_asymptotic_algebra()
    print("ALL_CHECKS_PASSED")
