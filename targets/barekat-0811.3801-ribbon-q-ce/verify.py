#!/usr/bin/env python3
"""Exact zero-float, pure-stdlib verifier for the counterexample to
Conjecture 5.11 of Barekat and van Willigenburg,
"Composition of transpositions and equality of ribbon Schur Q-functions",
Electron. J. Combin. 16(1) (2009), #R110 (doi:10.37236/199; arXiv:0811.3801v2).

Checks:
1. Exact integer polynomial equality of 2^12 * r_alpha and 2^12 * r_beta in
   Z[q_1, q_3, q_5, q_7, q_9, q_11] for alpha = (1, 5, 1, 2, 3) and
   beta = (1, 3, 2, 1, 1, 1, 3) (and all 8 members of their equality class) via
   THREE independent formulas from E-JC 16(1):R110 (Proposition 3.3, p. 9):
     (a) coarsening expansion, eq. (3.6)
     (b) Jacobi-Trudi determinant, eq. (3.5)
     (c) multiplication recurrence, eq. (3.8)
   plus exact agreement with the explicit 9-term polynomial.
2. Direct combinatorial verification via weakly amenable tableaux (Section 3,
   eq. (3.1), pp. 6-7) on m = 2 and m = 3 variables (alphabet 1' < 1 < ... < m' < m),
   checking both small-shape sanity (n=2,3) and alpha = beta != 3 bullet (1,3)
   at n=12, plus [r_alpha]_{x_1^12} = 2 and [r_beta]_{x_1^12} = 2 (Prop. 5.3, pp. 23-24).
3. Exact verification of the paper's diagram-operation definitions (rot, trans,
   circ, bullet) in the top-right-to-bottom-left convention (Sec. 2.1, eq. (2.1),
   pp. 4-5) against Examples 2.4 (p. 5), 5.8, and 5.10 (p. 25), plus an
   asymmetric even-|u| test.
4. Exhaustive proof that none of the 8 equal size-12 ribbons admits any
   non-trivial circ- or bullet-factorization (over all proper divisors
   d in {2, 3, 4, 6} of 12), hence Conjecture 5.11 permits only the 4-element
   orbit {alpha, alpha^t, alpha^o, (alpha^t)^o}, which does not contain beta.
5. Exhaustive scan of all 2^11 = 2048 ribbons of size 12 confirming the exact
   equality class of alpha has size 8 and consists strictly of those two disjoint
   4-element orbits.
6. Bonus: computational confirmation of the companion witnesses at n=15, 16, 18
   (including D_k = (1, k) for k=3, 4, 5).
"""

def pow2(e):
    return 1 << e


# --- Polynomial arithmetic in Z[q_1, q_3, q_5, ...] ---
# Monomials are sorted tuples of odd positive integers (e.g., (1, 1, 3) = q_1^2 q_3).
def poly_add(a, b, sign=1):
    res = dict(a)
    for mon, coeff in b.items():
        nv = res.get(mon, 0) + sign * coeff
        if nv == 0:
            res.pop(mon, None)
        else:
            res[mon] = nv
    return res


def poly_mul(a, b):
    res = {}
    for ma, ca in a.items():
        for mb, cb in b.items():
            m = tuple(sorted(ma + mb))
            nv = res.get(m, 0) + ca * cb
            if nv == 0:
                res.pop(m, None)
            else:
                res[m] = nv
    return res


def poly_scale(a, s):
    if s == 0:
        return {}
    return {m: c * s for m, c in a.items()}


def build_scaled_q(max_n):
    """Return Q[k] = 2^(k-1) * q_k in Z[q_1, q_3, ...] for 1 <= k <= max_n,
    with Q[0] = 1 (note: Q[k] for k>=1 satisfies Q[k] = sum_{r=1}^{k-1} (-1)^(r-1) Q[r] Q[k-r]
    for even k, derived by multiplying E-JC 16(1):R110 eq. (3.11) (p. 10) by 2^(k-2))."""
    Q = {0: {(): 1}}
    for k in range(1, max_n + 1):
        if k % 2 == 1:
            Q[k] = {(k,): pow2(k - 1)}
        else:
            acc = {}
            for r in range(1, k):
                sgn = 1 if (r % 2 == 1) else -1
                acc = poly_add(acc, poly_mul(Q[r], Q[k - r]), sgn)
            Q[k] = acc
    return Q


def coarsenings(comp):
    k = len(comp)
    out = []
    for mask in range(pow2(k - 1)):
        cur = [comp[0]]
        for i in range(1, k):
            if (mask >> (i - 1)) & 1:
                cur.append(comp[i])
            else:
                cur[-1] += comp[i]
        out.append(tuple(cur))
    return out


def qr_scaled_coarsening(comp, Q):
    """Compute 2^n * r_comp via E-JC 16(1):R110 Proposition 3.3, eq. (3.6) (p. 9):
    2^n * r_alpha = (-1)^l(alpha) sum_{beta < alpha} (-1)^l(beta) 2^l(beta) prod_{b in beta} Q_b."""
    la = len(comp)
    acc = {}
    for beta in coarsenings(comp):
        prod = {(): 1}
        for part in beta:
            prod = poly_mul(prod, Q[part])
        lb = len(beta)
        sgn = 1 if ((la - lb) % 2 == 0) else -1
        acc = poly_add(acc, poly_scale(prod, sgn * pow2(lb)))
    return acc


def comp_to_skew(comp):
    """Convert ribbon composition (top-to-bottom row lengths) to (lambda, mu)
    in English notation (matching E-JC 16(1):R110 Section 2.1, pp. 4-5)."""
    k = len(comp)
    starts = [0] * k
    ends = [0] * k
    starts[k - 1] = 0
    ends[k - 1] = comp[k - 1]
    for i in range(k - 2, -1, -1):
        starts[i] = ends[i + 1] - 1
        ends[i] = starts[i] + comp[i]
    return tuple(ends), tuple(starts)


def qr_scaled_jt(comp, Q):
    """Compute 2^n * r_comp via E-JC 16(1):R110 Proposition 3.3, eq. (3.5) (p. 9): det(q_{lambda_i - mu_j - i + j}),
    using M'[i][j] = 2^d * q_d = 2 * Q[d] (d>=1), 1 (d==0), 0 (d<0),
    so det(M') = 2^(sum(lambda_i - mu_i)) * det(M) = 2^n * r_comp."""
    lam, mu = comp_to_skew(comp)
    k = len(lam)
    M = []
    for i in range(k):
        row = []
        for j in range(k):
            d = lam[i] - mu[j] - i + j
            if d < 0:
                row.append({})
            elif d == 0:
                row.append({(): 1})
            else:
                row.append(poly_scale(Q[d], 2))
        M.append(row)
    memo = {}

    def det_rec(r, used):
        if r == k:
            return {(): 1}
        key = (r, used)
        if key in memo:
            return memo[key]
        acc = {}
        pos = 0
        for c in range(k):
            if (used >> c) & 1:
                continue
            entry = M[r][c]
            if entry:
                sub = det_rec(r + 1, used | (1 << c))
                sgn = 1 if (pos % 2 == 0) else -1
                acc = poly_add(acc, poly_mul(entry, sub), sgn)
            pos += 1
        memo[key] = acc
        return acc

    return det_rec(0, 0)


def qr_scaled_mult_rec(comp, Q, memo):
    """Compute 2^n * r_comp via E-JC 16(1):R110 Proposition 3.3, eq. (3.8) (p. 9):
    2^n * r_(a_1, a_2, ...) = (2 * Q[a_1]) * (2^(n-a_1) * r_(a_2, ...)) - 2^n * r_(a_1+a_2, ...)."""
    if len(comp) == 1:
        return poly_scale(Q[comp[0]], 2)
    if comp in memo:
        return memo[comp]
    a, b = comp[0], comp[1]
    t1 = poly_mul(poly_scale(Q[a], 2), qr_scaled_mult_rec(comp[1:], Q, memo))
    t2 = qr_scaled_mult_rec((a + b,) + comp[2:], Q, memo)
    res = poly_add(t1, t2, -1)
    memo[comp] = res
    return res


# --- Weakly amenable tableaux (E-JC 16(1):R110 Section 3, eq. (3.1), pp. 6-7) on m variables ---
def wat_poly(comp, m):
    """Exact generating polynomial sum_T x^T over weakly amenable tableaux T
    of ribbon shape comp on alphabet 1' < 1 < 2' < 2 < ... < m' < m.
    Since a ribbon has no 2x2 subdiagram, each row and each column is a
    contiguous segment along the bottom-left-to-top-right path."""
    dirs = []
    for idx, part in enumerate(reversed(comp)):
        for j in range(part):
            if idx == 0 and j == 0:
                dirs.append("S")
            elif j == 0:
                dirs.append("U")
            else:
                dirs.append("R")
    alpha = 2 * m
    dp = {}
    for v in range(alpha):
        cnt = [0] * m
        cnt[v >> 1] = 1
        dp[(v, tuple(cnt))] = 1
    for d in dirs[1:]:
        ndp = {}
        for (lv, cnt), ways in dp.items():
            for nv in range(alpha):
                if d == "R":
                    if nv < lv:
                        continue
                    if nv == lv and nv % 2 == 0:
                        continue  # at most one i' per row
                else:  # "U": upper cell <= lower cell
                    if nv > lv:
                        continue
                    if nv == lv and nv % 2 == 1:
                        continue  # at most one i per column
                nc = list(cnt)
                nc[nv >> 1] += 1
                key = (nv, tuple(nc))
                ndp[key] = ndp.get(key, 0) + ways
        dp = ndp
    out = {}
    for (_, cnt), ways in dp.items():
        out[cnt] = out.get(cnt, 0) + ways
    return out


# --- Ribbon diagram operations (E-JC 16(1):R110 Section 2.1, eq. (2.1), pp. 4-5) ---
# Encode a ribbon of size n as a word w of length n-1 in {0, 1} read from
# top-right to bottom-left: 0 = dot (vertical step down), 1 = odot (horizontal step left).
def comp_to_word(comp):
    w = []
    for idx, part in enumerate(comp):
        if idx > 0:
            w.append(0)
        w.extend([1] * (part - 1))
    return tuple(w)


def word_to_comp(w):
    rows = [1]
    for b in w:
        if b == 0:
            rows.append(1)
        else:
            rows[-1] += 1
    return tuple(rows)


def rot(w):
    return tuple(reversed(w))


def trans(w):
    return tuple(1 - b for b in reversed(w))


def circ(u, v):
    res = list(v)
    for b in u:
        res.append(b)
        res.extend(v)
    return tuple(res)


def bullet(u, v):
    vt = trans(v)
    res = list(v)
    for i, b in enumerate(u):
        res.append(b)
        res.extend(vt if (i % 2 == 0) else v)
    return tuple(res)


def non_trivial_circ_decomps(w):
    n = len(w) + 1
    res = []
    for d in range(2, n):
        for m in range(2, n):
            if d * m != n:
                continue
            blk = w[: m - 1]
            ok = True
            u = []
            for i in range(1, d):
                u.append(w[i * m - 1])
                if w[i * m : (i + 1) * m - 1] != blk:
                    ok = False
                    break
            if ok:
                res.append((word_to_comp(tuple(u)), word_to_comp(blk)))
    return res


def non_trivial_bullet_decomps(w):
    n = len(w) + 1
    res = []
    for d in range(2, n):
        for m in range(2, n):
            if d * m != n:
                continue
            blk = w[: m - 1]
            blkt = trans(blk)
            ok = True
            u = []
            for i in range(1, d):
                u.append(w[i * m - 1])
                exp = blkt if (i % 2 == 1) else blk
                if w[i * m : (i + 1) * m - 1] != exp:
                    ok = False
                    break
            if ok:
                res.append((word_to_comp(tuple(u)), word_to_comp(blk)))
    return res


def d4_orbit(comp):
    w = comp_to_word(comp)
    assert rot(trans(w)) == trans(rot(w))
    return (
        word_to_comp(w),
        word_to_comp(trans(w)),
        word_to_comp(rot(w)),
        word_to_comp(rot(trans(w))),
    )


def all_comps(n):
    out = []
    for mask in range(pow2(n - 1)):
        c = [1]
        for i in range(n - 1):
            if (mask >> i) & 1:
                c[-1] += 1
            else:
                c.append(1)
        out.append(tuple(c))
    return out


def eval_scaled_poly_mod(poly, q_odd_vals, p):
    acc = 0
    for mon, coeff in poly.items():
        term = coeff % p
        for idx in mon:
            term = (term * q_odd_vals[idx]) % p
        acc = (acc + term) % p
    return acc


def main():
    Q = build_scaled_q(18)

    # 0. Verify E-JC 16(1):R110 examples (Example 2.4 p. 5; Examples 5.8 & 5.10 p. 25)
    # and asymmetric even-|u| bullet orientation check.
    assert word_to_comp(bullet(comp_to_word((2,)), comp_to_word((2, 1)))) == (2, 3, 1)
    assert word_to_comp(bullet(trans(comp_to_word((2,))), comp_to_word((2, 1)))) == (2, 1, 2, 1)
    assert word_to_comp(bullet(comp_to_word((2,)), comp_to_word((1, 2)))) == (1, 3, 2)
    assert word_to_comp(bullet(trans(comp_to_word((2,))), comp_to_word((1, 2)))) == (1, 2, 1, 2)
    assert d4_orbit((2, 3, 1)) == ((2, 3, 1), (2, 1, 2, 1), (1, 3, 2), (1, 2, 1, 2))
    assert word_to_comp(circ(comp_to_word((2, 1)), comp_to_word((3, 1)))) == (3, 4, 1, 3, 1)
    assert word_to_comp(bullet(comp_to_word((2, 1)), comp_to_word((3, 1)))) == (3, 3, 1, 1, 3, 1)
    assert word_to_comp(bullet(comp_to_word((3, 1, 2)), comp_to_word((2,)))) == (3, 3, 1, 1, 3, 1)
    assert word_to_comp(bullet(comp_to_word((3,)), comp_to_word((3, 1)))) == (3, 3, 1, 4, 1)
    assert word_to_comp(bullet(comp_to_word((1, 1, 1)), comp_to_word((3, 1)))) == (3, 1, 2, 1, 1, 3, 1)
    assert word_to_comp(bullet(comp_to_word((2, 1, 1)), comp_to_word((1, 3)))) == (1, 4, 1, 2, 1, 3, 1, 1, 2)
    # Also check Proposition 3.1 / eq. (3.11) sanity: r_2 == r_11, r_3 == r_111, r_4 == r_1111
    memo = {}
    for m in (2, 3, 4):
        assert qr_scaled_coarsening((m,), Q) == qr_scaled_coarsening((1,) * m, Q)
        assert qr_scaled_jt((m,), Q) == qr_scaled_coarsening((m,), Q)
        assert qr_scaled_mult_rec((m,), Q, memo) == qr_scaled_coarsening((m,), Q)
    print("CHECK 0 PASS: paper examples (incl. Ex 2.4, 5.8, 5.10, even-|u|) & small-shape identities verified")

    # 1. Primary counterexample at n = 12 (smaller than E-JC 16(1):R110 p. 26 "up to 13 cells").
    alpha = (1, 5, 1, 2, 3)
    beta = (1, 3, 2, 1, 1, 1, 3)
    assert sum(alpha) == 12 and sum(beta) == 12
    assert comp_to_skew(alpha) == ((8, 8, 4, 4, 3), (7, 3, 3, 2, 0))
    assert comp_to_skew(beta) == ((6, 6, 4, 3, 3, 3, 3), (5, 3, 2, 2, 2, 2, 0))

    # Block structure: alpha = D odot (D^t)^o odot D, beta = D dot (D^t)^o dot D for D = (1, 3).
    D3 = comp_to_word((1, 3))
    D3to = rot(trans(D3))
    assert word_to_comp(D3 + (1,) + D3to + (1,) + D3) == alpha
    assert word_to_comp(D3 + (0,) + D3to + (0,) + D3) == beta
    # Contrast with 3 bullet (1, 3) = D dot/odot D^t dot/odot D:
    gamma_3bullet = word_to_comp(bullet(comp_to_word((3,)), D3))
    assert gamma_3bullet == (1, 4, 1, 3, 3)

    expected_4096 = {
        (1,) * 12: -100,
        (1,) * 9 + (3,): 960,
        (1,) * 7 + (5,): -1024,
        (1,) * 6 + (3, 3): -1920,
        (1,) * 5 + (7,): 1536,
        (1,) * 4 + (3, 5): 1536,
        (1,) * 3 + (9,): -2048,
        (1, 1, 5, 5): 1024,
        (3, 3, 3, 3): 512,
    }
    orbit_a = d4_orbit(alpha)
    orbit_b = d4_orbit(beta)
    assert len(set(orbit_a)) == 4
    assert len(set(orbit_b)) == 4
    assert set(orbit_a).isdisjoint(set(orbit_b))
    cls8 = sorted(set(orbit_a) | set(orbit_b))
    assert len(cls8) == 8

    for comp in cls8:
        p_c = qr_scaled_coarsening(comp, Q)
        p_j = qr_scaled_jt(comp, Q)
        p_m = qr_scaled_mult_rec(comp, Q, memo)
        assert p_c == expected_4096, (comp, p_c)
        assert p_j == expected_4096, (comp, p_j)
        assert p_m == expected_4096, (comp, p_m)
    assert qr_scaled_coarsening(gamma_3bullet, Q) != expected_4096
    assert qr_scaled_jt(gamma_3bullet, Q) != expected_4096
    # Verify [r_alpha]_{x_1^12} = 2 using q_k(x_1) = 2 * x_1^k (so 4096 * [r_alpha]_{x_1^12} = 8192).
    x1_coeff_scaled = sum(c * pow2(len(mon)) for mon, c in expected_4096.items())
    assert x1_coeff_scaled == 2 * pow2(12)
    print("CHECK 1 PASS: all 8 ribbons match 9-term 2^12*r_alpha across eqs. (3.6), (3.5), (3.8); != 3 bullet (1,3)")

    # 2. Direct weakly amenable tableaux check (E-JC 16(1):R110 Sec. 3, eq. (3.1), pp. 6-7).
    assert wat_poly((2,), 2) == {(2, 0): 2, (1, 1): 4, (0, 2): 2}
    assert wat_poly((1, 1), 2) == {(2, 0): 2, (1, 1): 4, (0, 2): 2}
    assert wat_poly((2, 1), 2) == {(3, 0): 2, (2, 1): 8, (1, 2): 8, (0, 3): 2}
    assert wat_poly((1, 2), 2) == {(3, 0): 2, (2, 1): 8, (1, 2): 8, (0, 3): 2}
    wa2 = wat_poly(alpha, 2)
    wb2 = wat_poly(beta, 2)
    wg2 = wat_poly(gamma_3bullet, 2)
    assert wa2 == wb2 and wa2 != wg2
    assert wa2[(12, 0)] == 2 and wb2[(12, 0)] == 2
    wa3 = wat_poly(alpha, 3)
    wb3 = wat_poly(beta, 3)
    wg3 = wat_poly(gamma_3bullet, 3)
    assert wa3 == wb3 and wa3 != wg3 and len(wa3) == 91
    assert wa3[(12, 0, 0)] == 2 and wb3[(12, 0, 0)] == 2
    print("CHECK 2 PASS: weakly amenable tableaux agree for m=2 (13 terms) and m=3 (91 terms); != 3 bullet (1,3)")

    # 3. Exhaustive non-factorability under circ and bullet for all 8 members of cls8.
    for comp in cls8:
        w = comp_to_word(comp)
        assert non_trivial_circ_decomps(w) == [], (comp, non_trivial_circ_decomps(w))
        assert non_trivial_bullet_decomps(w) == [], (comp, non_trivial_bullet_decomps(w))
    assert beta not in orbit_a
    print("CHECK 3 PASS: all 8 ribbons have zero non-trivial circ- or bullet-factorizations; beta not in D4 orbit of alpha")

    # 4. Exhaustive scan of all 2048 ribbons of size 12 via DP mod p = 2^61 - 1.
    p = pow2(61) - 1
    q_eval_pt = {1: 1234567, 3: 89101112, 5: 314159265, 7: 271828182, 9: 577215664, 11: 161803398}
    target_val = eval_scaled_poly_mod(expected_4096, q_eval_pt, p)
    Q_vals = [0] * 13
    Q_vals[0] = 1
    for k in range(1, 13):
        if k % 2 == 1:
            Q_vals[k] = (pow2(k - 1) * q_eval_pt[k]) % p
        else:
            s = 0
            for r in range(1, k):
                sgn = 1 if (r % 2 == 1) else -1
                s = (s + sgn * Q_vals[r] * Q_vals[k - r]) % p
            Q_vals[k] = s
    P_vals = [1] + [(2 * Q_vals[k]) % p for k in range(1, 13)]
    cur = {0: P_vals[1:13]}
    for t in range(1, 12):
        nxt = {}
        rem = 12 - t
        for w_int, F in cur.items():
            f0 = F[0]
            nxt[w_int] = [(f0 * P_vals[1 + s] - F[1 + s]) % p for s in range(rem)]
            nxt[w_int | pow2(t - 1)] = F[1:]
        cur = nxt
    exact_hits = []
    for w_int, F in cur.items():
        if F[0] == target_val:
            w_tup = tuple((w_int >> i) & 1 for i in range(11))
            c = word_to_comp(w_tup)
            assert qr_scaled_coarsening(c, Q) == expected_4096
            exact_hits.append(c)
    assert sorted(exact_hits) == cls8
    print("CHECK 4 PASS: exhaustive scan of all 2048 size-12 ribbons finds exact class size 8 = orbit(alpha) U orbit(beta)")

    # 5. Bonus computationally verified companion witnesses (n = 15, 16, 18).
    # Note: for k = 4 (n = 15) and k = 5 (n = 18), D_k = (1, k) gives the same pattern
    # D_k odot (D_k^t)^o odot D_k vs D_k dot (D_k^t)^o dot D_k, and neither factors under circ/bullet.
    for k in (4, 5):
        Dk = comp_to_word((1, k))
        Dkto = rot(trans(Dk))
        ak = word_to_comp(Dk + (1,) + Dkto + (1,) + Dk)
        bk = word_to_comp(Dk + (0,) + Dkto + (0,) + Dk)
        assert sum(ak) == 3 * (k + 1) and sum(bk) == 3 * (k + 1)
        assert bk not in d4_orbit(ak)
        for c in set(d4_orbit(ak)) | set(d4_orbit(bk)):
            wc = comp_to_word(c)
            assert non_trivial_circ_decomps(wc) == []
            assert non_trivial_bullet_decomps(wc) == []
        assert qr_scaled_mult_rec(ak, Q, memo) == qr_scaled_mult_rec(bk, Q, memo)
        gk = word_to_comp(bullet(comp_to_word((3,)), Dk))
        assert qr_scaled_mult_rec(ak, Q, memo) != qr_scaled_mult_rec(gk, Q, memo)
    # Second n=15 pair and two n=16 pairs:
    extra_pairs = [
        ((1, 1, 2, 1, 3, 2, 1, 1, 2, 1), (1, 1, 2, 4, 3, 1, 2, 1)),
        ((1, 1, 2, 3, 1, 1, 1, 5, 1), (1, 1, 5, 1, 1, 1, 2, 3, 1)),
        ((1, 1, 2, 3, 2, 1, 5, 1), (1, 1, 5, 2, 1, 2, 3, 1)),
    ]
    for x, y in extra_pairs:
        assert sum(x) == sum(y)
        assert y not in d4_orbit(x)
        for c in set(d4_orbit(x)) | set(d4_orbit(y)):
            wc = comp_to_word(c)
            assert non_trivial_circ_decomps(wc) == []
            assert non_trivial_bullet_decomps(wc) == []
        assert qr_scaled_mult_rec(x, Q, memo) == qr_scaled_mult_rec(y, Q, memo)
    print("CHECK 5 PASS: bonus witnesses verified at n=15 (2 pairs), n=16 (2 pairs), n=18 (1 pair)")
    print("PASS")


if __name__ == "__main__":
    main()
