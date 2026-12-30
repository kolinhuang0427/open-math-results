#!/usr/bin/env python3
"""Exact zero-float verifier for the proof of Marchant (EJC 27(1) 2020, #P1.7)
Conjectures 17 and 18 (Section 7.2, arXiv:1812.05064v3 main.tex:2184-2220).

Pure Python stdlib, integer arithmetic only (zero floats).
"""

import itertools
from functools import lru_cache


def std(seq):
    """Standardize a sequence of distinct integers to a 1-indexed permutation tuple."""
    order = {v: i + 1 for i, v in enumerate(sorted(seq))}
    return tuple(order[v] for v in seq)


def inv(p):
    """Inverse of a 1-indexed permutation tuple."""
    out = [0] * len(p)
    for idx, val in enumerate(p, 1):
        out[val - 1] = idx
    return tuple(out)


def oplus(*ps):
    """Direct sum of zero or more permutations."""
    out = []
    for p in ps:
        off = len(out)
        out.extend(x + off for x in p)
    return tuple(out)


def ominus(a, b):
    """Skew sum of two permutations."""
    k = len(b)
    return tuple(x + k for x in a) + tuple(b)


def ballgen(alpha, i, j, beta):
    """Verbatim generalized balloon alpha (x)_{i,j} beta from main.tex:2125-2140."""
    a, b = len(alpha), len(beta)
    assert 0 <= i <= a and 0 <= j <= a
    out = []
    for x in range(1, a + b + 1):
        if x <= i and alpha[x - 1] <= j:
            out.append(alpha[x - 1])
        elif x <= i and alpha[x - 1] > j:
            out.append(alpha[x - 1] + b)
        elif i < x <= i + b:
            out.append(beta[x - i - 1] + j)
        elif x > i + b and alpha[x - b - 1] <= j:
            out.append(alpha[x - b - 1])
        else:
            assert x > i + b and alpha[x - b - 1] > j
            out.append(alpha[x - b - 1] + b)
    return tuple(out)


def F(gamma):
    m = len(gamma)
    return tuple(x + 1 for x in gamma) + (m + 3, 1, m + 2)


def H(eta):
    return ballgen((2, 3, 1), 1, 0, eta)


def G(beta):
    return ballgen((2, 4, 1, 3), 1, 0, beta)


def bottom_wedge_S(alpha, i, S, eta):
    """W_S(eta) for W = alpha (x)_{i,0} - and subset S of 1-indexed positions of alpha."""
    a = len(alpha)
    S_sorted = sorted(S)
    ell = sum(1 for s in S_sorted if s <= i)
    alpha_S = std([alpha[s - 1] for s in S_sorted])
    return ballgen(alpha_S, ell, 0, eta)


def core_wedge(alpha, i, sigma):
    """Compute (core_W(sigma), t*(sigma)) for nonempty sigma."""
    a = len(alpha)
    r = len(sigma)
    for t in range(min(a, r), -1, -1):
        eta = tuple(v for v in sigma if v <= r - t)
        for S in itertools.combinations(range(1, a + 1), t):
            if bottom_wedge_S(alpha, i, S, eta) == sigma:
                return eta, t
    raise AssertionError(f"Unreachable for {sigma}")


def t_star_H(s):
    r = len(s)
    if r >= 3 and s[0] == r - 1 and s[-2:] == (r, r - 2):
        return 3
    if r >= 2 and (
        (s[0] == r - 1 and s[-1] == r)
        or (s[0] == r and s[-1] == r - 1)
        or s[-2:] == (r, r - 1)
    ):
        return 2
    if r >= 1 and (s[0] == r or s[-1] == r):
        return 1
    return 0


def t_star_G(s):
    r = len(s)
    if r >= 4 and s[0] == r - 2 and s[-3:] == (r, r - 3, r - 1):
        return 4
    if r >= 3 and (
        s[-3:] == (r, r - 2, r - 1)
        or (s[0] == r - 1 and s[-2:] == (r - 2, r))
        or (s[0] == r - 2 and s[-2:] == (r, r - 1))
        or (s[0] == r - 1 and s[-2:] == (r, r - 2))
    ):
        return 3
    if r >= 2 and (
        (s[0] == r - 1 and s[-1] == r)
        or (s[0] == r and s[-1] == r - 1)
        or s[-2:] == (r, r - 1)
        or s[-2:] == (r - 1, r)
    ):
        return 2
    if r >= 1 and (s[0] == r or s[-1] == r):
        return 1
    return 0


@lru_cache(maxsize=None)
def lower_set(pi):
    """Nonempty permutations in [1, pi]."""
    n = len(pi)
    res = {pi}
    if n <= 1:
        return res
    for k in range(n):
        res |= lower_set(std(pi[:k] + pi[k + 1 :]))
    return res


@lru_cache(maxsize=None)
def mu(pi):
    """Exact principal Mobius function mu[1, pi]."""
    assert len(pi) >= 1
    if len(pi) == 1:
        return 1
    return -sum(mu(s) for s in lower_set(pi) if s != pi)


def pred_RH(eta, S):
    m = len(eta)
    assert m >= 1
    if S in ((1, 2), (1, 3), (2, 3)):
        return True
    if S == (1,):
        return eta[-1] != m
    if S == (2,):
        return eta[0] != m
    if S == ():
        return t_star_H(eta) == 0
    raise AssertionError


def pred_RG(beta, S):
    m = len(beta)
    assert m >= 1
    if S in ((2, 3, 4), (1, 3, 4), (1, 2, 4), (1, 2, 3), (3, 4)):
        return True
    if S in ((1, 2), (1,)):
        return beta[-1] != m
    if S == (1, 3):
        return m >= 2
    if S == (2, 3):
        return beta[0] != m
    if S == (2,):
        return beta[0] != m and beta[-1] != m
    if S == ():
        return t_star_G(beta) == 0
    raise AssertionError


def is_H_form(p):
    r = len(p)
    return r >= 3 and p[0] == r - 1 and p[-2:] == (r, r - 2)


def is_F_form(p):
    r = len(p)
    return r >= 3 and p[-3:] == (r, 1, r - 1)


def is_G_form(p):
    r = len(p)
    return r >= 4 and p[0] == r - 2 and p[-3:] == (r, r - 3, r - 1)


def theorem_H_pred(eta):
    if eta == (1,):
        return -3
    if eta == (2, 1):
        return 2
    if is_H_form(eta):  # includes 231 = H(eps)
        return 0
    return -mu(eta)


def theorem_F_pred(gamma):
    if gamma == (1,):
        return -3
    if gamma == (2, 1):
        return 2
    if is_F_form(gamma):  # includes 312 = F(eps)
        return 0
    return -mu(gamma)


def conj17_corrected_pred(i, j, beta):
    m = len(beta)
    assert m >= 1
    if beta == (1,) and (i, j) in ((0, 2), (1, 1)):
        return 2  # boundary omission in literal Conj. 17: mu[32514] = 2
    if (i, j) == (0, 1) and m >= 2 and beta[-1] == m:
        return 0
    if (i, j) == (0, 2) and m >= 2 and beta[-1] == 1:
        return 0
    if (i, j) == (1, 1) and ((m >= 2 and beta[0] == m) or beta == (1, 2)):
        return 0
    if (i, j) == (1, 2) and m >= 2 and beta[0] == 1:
        return 0
    return mu(beta)


def conj18_pred(beta):
    if beta == (1,):
        return 6
    if beta == (2, 1):
        return -2
    if beta == (3, 1, 2):
        return 0
    if is_G_form(beta):  # includes 2413 = G(eps)
        return 2 * mu(beta)
    return mu(beta)


def sum_append_pred(eta, omega):
    k_len = len(omega)
    if eta == (1,):
        return -mu(omega)
    if len(eta) % k_len == 0:
        r = len(eta) // k_len
        if eta == oplus(*([omega] * r)):
            return mu(omega)
    if len(eta) >= 1 and eta[0] == 1 and (len(eta) - 1) % k_len == 0:
        r = (len(eta) - 1) // k_len
        if eta == oplus((1,), *([omega] * r)):
            return -mu(omega)
    return 0


def main():
    # 1. Verify exact algebraic identities for ballgen_{i,j} and F(gamma) = inv(H(inv(gamma)))
    for m in range(1, 6):
        for beta in itertools.permutations(range(1, m + 1)):
            assert ballgen((2, 4, 1, 3), 0, 1, beta) == F(oplus(beta, (1,)))
            assert ballgen((2, 4, 1, 3), 0, 2, beta) == F(ominus(beta, (1,)))
            assert ballgen((2, 4, 1, 3), 1, 1, beta) == F(ominus((1,), beta))
            assert ballgen((2, 4, 1, 3), 1, 2, beta) == F(oplus((1,), beta))
            assert F(beta) == inv(H(inv(beta)))
            assert H(beta) == (m + 2,) + beta + (m + 3, m + 1)
            assert G(beta) == (m + 2,) + beta + (m + 4, m + 1, m + 3)
    print("PASS 1: ballgen_{i,j} == F(gamma) and F == inv o H o inv for all |beta| <= 5 (153 perms)")

    # 2. Verify duplicate collapses, distinctness of canonical reps, t_star, and membership predicates
    reps_H = [(1, 2), (1, 3), (2, 3), (1,), (2,), ()]
    reps_G = [(2, 3, 4), (1, 3, 4), (1, 2, 4), (1, 2, 3), (1, 2), (1, 3), (2, 3), (3, 4), (1,), (2,), ()]
    for m in range(1, 7):
        for p in itertools.permutations(range(1, m + 1)):
            assert core_wedge((2, 3, 1), 1, p)[1] == t_star_H(p)
            assert core_wedge((2, 4, 1, 3), 1, p)[1] == t_star_G(p)
            # Duplicate collapses
            assert bottom_wedge_S((2, 3, 1), 1, (2,), p) == bottom_wedge_S((2, 3, 1), 1, (3,), p)
            assert bottom_wedge_S((2, 4, 1, 3), 1, (1, 2), p) == bottom_wedge_S((2, 4, 1, 3), 1, (1, 4), p)
            assert bottom_wedge_S((2, 4, 1, 3), 1, (2, 3), p) == bottom_wedge_S((2, 4, 1, 3), 1, (2, 4), p)
            b_g = bottom_wedge_S((2, 4, 1, 3), 1, (2,), p)
            assert b_g == bottom_wedge_S((2, 4, 1, 3), 1, (3,), p) == bottom_wedge_S((2, 4, 1, 3), 1, (4,), p)
            # Pairwise distinctness of representatives
            assert len({bottom_wedge_S((2, 3, 1), 1, S, p) for S in reps_H}) == 6
            assert len({bottom_wedge_S((2, 4, 1, 3), 1, S, p) for S in reps_G}) == 11
            # Membership predicates
            for S in reps_H:
                s = bottom_wedge_S((2, 3, 1), 1, S, p)
                assert (t_star_H(s) == len(S)) == pred_RH(p, S)
            for S in reps_G:
                s = bottom_wedge_S((2, 4, 1, 3), 1, S, p)
                assert (t_star_G(s) == len(S)) == pred_RG(p, S)
    print("PASS 2: t_star, collapses, distinctness, and R_H/R_G membership verified for all |p| <= 6 (873 perms)")

    # 3. Verify Galois connection and closure identity on [1, H(eta)] and [1, G(beta)] for |eta|,|beta| <= 4
    for m in range(0, 5):
        for p in itertools.permutations(range(1, m + 1)):
            for alpha, i, reps, name in [
                ((2, 3, 1), 1, reps_H, "H"),
                ((2, 4, 1, 3), 1, reps_G, "G"),
            ]:
                wp = ballgen(alpha, i, 0, p)
                ls = lower_set(wp)
                rw = {s for s in ls if s != wp and core_wedge(alpha, i, s)[0] == p}
                if m >= 1:
                    rw2 = {
                        bottom_wedge_S(alpha, i, S, p)
                        for S in reps
                        if (t_star_H if name == "H" else t_star_G)(bottom_wedge_S(alpha, i, S, p)) == len(S)
                    }
                    assert rw == rw2
                assert mu(wp) == -sum(mu(s) for s in rw)
    print("PASS 3: Rota closure identity verified exhaustively for H and G on all |p| <= 4 (incl. empty)")

    # 4. Verify Corner Lemma and Sum-Appending Lemma (omega = 21, 312)
    for m in range(1, 6):
        for tau in itertools.permutations(range(1, m + 1)):
            assert mu(oplus((1,), tau)) == (0 if (tau[0] == 1 and m >= 2) else -mu(tau))
            assert mu(oplus(tau, (1,))) == (0 if (tau[-1] == m and m >= 2) else -mu(tau))
            assert mu(ominus((1,), tau)) == (0 if (tau[0] == m and m >= 2) else -mu(tau))
            assert mu(ominus(tau, (1,))) == (0 if (tau[-1] == 1 and m >= 2) else -mu(tau))
            assert mu(oplus(tau, (2, 1))) == sum_append_pred(tau, (2, 1))
            if m <= 5:
                assert mu(oplus(tau, (3, 1, 2))) == sum_append_pred(tau, (3, 1, 2))
    # Extra structured len-6 checks for Sum-Appending Lemma
    for tau in [
        oplus((2, 1), (2, 1), (2, 1)),
        oplus((3, 1, 2), (3, 1, 2)),
        oplus((1,), (3, 1, 2)),
        oplus((1,), (2, 1), (2, 1)),
    ]:
        assert mu(oplus(tau, (2, 1))) == sum_append_pred(tau, (2, 1))
        assert mu(oplus(tau, (3, 1, 2))) == sum_append_pred(tau, (3, 1, 2))
    print("PASS 4: Corner Lemma and Sum-Appending Lemma (omega=21, 312) verified for all |tau| <= 5 + structured 6")

    # 5. Verify exact formulas for H(eta) and F(gamma) for ALL |p| <= 6 (873 perms)
    for m in range(1, 7):
        for p in itertools.permutations(range(1, m + 1)):
            assert mu(H(p)) == theorem_H_pred(p)
            assert mu(F(p)) == theorem_F_pred(p)
    print("PASS 5: Theorem A' (H) and Theorem A (F) verified for ALL |p| <= 6 (873 perms each)")

    # 6. Verify Conjecture 17 (with explicit beta=1 corrections) for ALL |beta| <= 5 (153 perms)
    assert mu(ballgen((2, 4, 1, 3), 0, 1, (1,))) == 1
    assert mu(ballgen((2, 4, 1, 3), 1, 2, (1,))) == 1
    assert mu(ballgen((2, 4, 1, 3), 0, 2, (1,))) == 2
    assert mu(ballgen((2, 4, 1, 3), 1, 1, (1,))) == 2
    for m in range(1, 6):
        for beta in itertools.permutations(range(1, m + 1)):
            for i, j in ((0, 1), (0, 2), (1, 1), (1, 2)):
                assert mu(ballgen((2, 4, 1, 3), i, j, beta)) == conj17_corrected_pred(i, j, beta)
    print("PASS 6: Conjecture 17 (incl. exact beta=1 values 1,2,2,1) verified for ALL |beta| <= 5 (4*153=612 cases)")

    # 7. Verify Conjecture 18 (with beta=2413=G(eps)) for ALL |beta| <= 5 (153 perms) + structured |beta|=6
    assert G(()) == (2, 4, 1, 3) and mu(G((2, 4, 1, 3))) == -6 == 2 * mu((2, 4, 1, 3))
    print("  Base cases |beta| <= 3 for G(beta):")
    for m in range(1, 4):
        for beta in itertools.permutations(range(1, m + 1)):
            mg = mu(G(beta))
            assert mg == conj18_pred(beta)
            print(f"    beta={beta} mu(beta)={mu(beta):2d} G(beta)={G(beta)} mu(G(beta))={mg:2d}")
    for m in range(4, 6):
        for beta in itertools.permutations(range(1, m + 1)):
            assert mu(G(beta)) == conj18_pred(beta)
    structured_6 = [
        G((1, 2)),
        G((2, 1)),
        H((1, 2, 3)),
        H((2, 3, 1)),
        H((3, 1, 2)),
        oplus((3, 1, 2), (3, 1, 2)),
        oplus((2, 1), (2, 1), (2, 1)),
        oplus((2, 4, 1, 3), (2, 1)),
        oplus((1,), (2, 4, 1, 3)),
        ominus((1,), oplus((2, 4, 1, 3), (1,))),
        (3, 5, 1, 6, 2, 4),
    ]
    for beta in structured_6:
        assert mu(G(beta)) == conj18_pred(beta), f"Failed on {beta}"
    print(f"PASS 7: Conjecture 18 verified for ALL |beta| <= 5 (153 perms) + {len(structured_6)} structured |beta|=6")

    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
