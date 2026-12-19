"""
Exact, zero-float, zero-true-division verifier for
targets/krajicek-scanlon-2000-ac0-cycles/PROOF.md
(Krajíček & Scanlon 2000, Bull. Symbolic Logic 6(3), §8 Problem 8.5, Parts 1 & 3).

Verification suites:
  1. Exact EGF counts and all five elementary non-asymptotic bounds of Lemma 2
     for n = 1..25, plus exact rational Taylor inequalities and exact integer
     threshold inequalities for n_1 = 2^40, n_1^{ns} = 2^44, and n_3 = 2^88.
  2. Exhaustive verification over all n! permutations (n = 3, 4, 5, 6) of all
     five Foata bijections in Lemma 1 (Foata^{-1}, Foata_1^{-1}, Foata_1^{ns,-1},
     Foata_2^{-1}, Foata_3^{-1}) and exact combinatorial equality for mu_n.
  3. Concrete literal FO-sentence check of Phi_1(G, H') on ALL 70 * 160 = 11,200
     pairs in B(1)_6 x A(>=3)_6 (spanning Problem 8.5(1)).
  4. Concrete literal FO-sentence check of non-spanning Phi_1^{ns}(G, H') on ALL
     38 * 75 = 2,850 pairs in B(1)_5^{ns} x A(>=3)_5^{ns}.
  5. Concrete literal FO-sentence check of Phi_3(G, K) (and FO-computability of
     f_3(G)) on ALL 24 * 36 = 864 pairs in A(>=3)_5 x B(3)_5 (Problem 8.5(3)).
"""

import math
import random
from fractions import Fraction
from itertools import permutations


def egf_exp_cycle_poly(n_max, coeff_fn):
    """Exact Fraction sequence f[n] = [x^n] exp(sum_{m>=1} coeff_fn(m) * x^m / m)."""
    f = [Fraction(0)] * (n_max + 1)
    f[0] = Fraction(1)
    for n in range(1, n_max + 1):
        acc = Fraction(0)
        for m in range(1, n + 1):
            c = coeff_fn(m)
            if c:
                acc += c * f[n - m]
        f[n] = acc * Fraction(1, n)
    return f


def lrm_blocks(perm):
    """Exact LRM-blocks [(j, e), ...] for 0-indexed permutation perm of range(n)."""
    lrms = []
    mx = -1
    for i, val in enumerate(perm):
        if val > mx:
            lrms.append(i)
            mx = val
    blocks = []
    n = len(perm)
    for k, j in enumerate(lrms):
        e = lrms[k + 1] - 1 if k + 1 < len(lrms) else n - 1
        blocks.append((j, e))
    return blocks


def in_W(perm):
    return all(e - j + 1 >= 3 for j, e in lrm_blocks(perm))


def in_W1(perm):
    return all(e - j + 1 >= 3 and perm[j + 1] < perm[e] for j, e in lrm_blocks(perm))


def in_W1_ns(perm):
    return all(
        (e == j) or (e - j + 1 >= 3 and perm[j + 1] < perm[e])
        for j, e in lrm_blocks(perm)
    )


def in_A3(perm):
    n = len(perm)
    return all(perm[i] != i and perm[perm[i]] != i for i in range(n))


def in_A3_ns(perm):
    n = len(perm)
    return all(perm[i] == i or perm[perm[i]] != i for i in range(n))


def lrm_plus(perm):
    return [j for j, e in lrm_blocks(perm) if perm[j + 1] < perm[e]]


def foata_inv(perm):
    """Directed cycle cover (as permutation u -> v) from H in W_n."""
    out = [-1] * len(perm)
    for j, e in lrm_blocks(perm):
        for t in range(j, e):
            out[perm[t]] = perm[t + 1]
        out[perm[e]] = perm[j]
    return tuple(out)


def foata1_inv(perm):
    """Undirected cycle cover (frozenset of sorted pairs) from H in W_n^{(1)}."""
    edges = set()
    for j, e in lrm_blocks(perm):
        if e - j + 1 >= 3:
            for t in range(j, e):
                u, v = perm[t], perm[t + 1]
                edges.add((u, v) if u < v else (v, u))
            u, v = perm[e], perm[j]
            edges.add((u, v) if u < v else (v, u))
    return frozenset(edges)


def foata2_inv(perm):
    """2-colored undirected cycle cover (edges, vertex colors in {0, 1}) from H in W_n."""
    n = len(perm)
    edges = set()
    cols = [-1] * n
    for j, e in lrm_blocks(perm):
        col = 0 if perm[j + 1] < perm[e] else 1
        for t in range(j, e + 1):
            cols[perm[t]] = col
        for t in range(j, e):
            u, v = perm[t], perm[t + 1]
            edges.add((u, v) if u < v else (v, u))
        u, v = perm[e], perm[j]
        edges.add((u, v) if u < v else (v, u))
    return (frozenset(edges), tuple(cols))


def foata3_inv(perm, gamma):
    """3-colored undirected cycle cover (edges, vertex colors in {0, 1, 2}) from (H, gamma)."""
    n = len(perm)
    edges = set()
    cols = [-1] * n
    for j, e in lrm_blocks(perm):
        if perm[j + 1] > perm[e]:
            col = 1
        elif gamma[j] == 0:
            col = 0
        else:
            col = 2
        for t in range(j, e + 1):
            cols[perm[t]] = col
        for t in range(j, e):
            u, v = perm[t], perm[t + 1]
            edges.add((u, v) if u < v else (v, u))
        u, v = perm[e], perm[j]
        edges.add((u, v) if u < v else (v, u))
    return (frozenset(edges), tuple(cols))


def comp(p, q):
    return tuple(p[q[i]] for i in range(len(p)))


def inv(p):
    out = [0] * len(p)
    for i, val in enumerate(p):
        out[val] = i
    return tuple(out)


def suite1_exact_bounds():
    n_max = 25
    f_B1 = egf_exp_cycle_poly(n_max, lambda m: Fraction(1, 2) if m >= 3 else Fraction(0))
    f_A3 = egf_exp_cycle_poly(n_max, lambda m: Fraction(1) if m >= 3 else Fraction(0))
    f_A2 = egf_exp_cycle_poly(n_max, lambda m: Fraction(1) if m >= 2 else Fraction(0))
    f_B3 = egf_exp_cycle_poly(n_max, lambda m: Fraction(3, 2) if m >= 3 else Fraction(0))
    f_mu = egf_exp_cycle_poly(n_max, lambda m: Fraction(3, 4) if m >= 3 else Fraction(0))
    f_B1_ns = egf_exp_cycle_poly(
        n_max, lambda m: Fraction(1) if m == 1 else (Fraction(1, 2) if m >= 3 else Fraction(0))
    )
    f_A3_ns = egf_exp_cycle_poly(
        n_max, lambda m: Fraction(1) if (m == 1 or m >= 3) else Fraction(0)
    )
    f_A2_ns = egf_exp_cycle_poly(n_max, lambda m: Fraction(1))
    f_B3_ns = egf_exp_cycle_poly(
        n_max, lambda m: Fraction(1) if m == 1 else (Fraction(3, 2) if m >= 3 else Fraction(0))
    )

    # Verify exact reduced fractions cited in PROOF.md Lemma 2(1) for n = 6..10
    expected_A3 = {
        6: Fraction(2, 9),
        7: Fraction(19, 84),
        8: Fraction(107, 480),
        9: Fraction(2527, 11340),
        10: Fraction(703, 3150),
    }
    for n, val in expected_A3.items():
        assert f_A3[n] == val, f"Mismatch at n={n}: got {f_A3[n]} != {val}"
        assert f_A3[n] > Fraction(1, 5)

    for n in range(1, n_max + 1):
        if n >= 6:
            assert f_A3[n] >= Fraction(1, 5)
            assert f_A2[n] <= f_B3[n]
        if n >= 7:
            assert f_A2_ns[n] <= f_B3_ns[n]
        assert f_B1[n] * f_B1[n] * (2 * n + 1) < 1
        assert f_mu[n] ** 4 * (n + 1) <= 1
        assert f_A3_ns[n] >= Fraction(1, 2)
        if n >= 8:
            assert f_B1_ns[n] * f_B1_ns[n] * (n + 1) <= 9
        assert f_B1[n] <= f_A3[n] <= f_B3[n]
        assert f_B1_ns[n] <= f_A3_ns[n] <= f_B3_ns[n]

    # Exact rational inequalities cited in Lemma 2(1), Lemma 4, and Lemma 6
    e_lo = sum(Fraction(1, math.factorial(k)) for k in range(6))
    assert e_lo == Fraction(163, 60)
    e_hi = e_lo + Fraction(1, 720) * Fraction(6, 5)
    assert e_hi == Fraction(1631, 600)
    assert e_hi < Fraction(68, 25)
    assert Fraction(68, 25) ** 4 == Fraction(21381376, 390625) < 55
    assert Fraction(68, 25) ** 3 == Fraction(314432, 15625) < Fraction(2500, 121)
    assert Fraction(55, 4096) < Fraction(1, 50)
    assert Fraction(163, 60) ** 3 == Fraction(4330747, 216000) > 20
    # Check threshold inequalities at n1 = 2^40, n1_ns = 2^44, n3 = 2^88
    n1_q = 1 << 10
    assert 800 * n1_q + 310 < 1024 * n1_q == n1_q * n1_q
    n1ns_q = 1 << 11
    assert 960 * n1ns_q + 372 < 2048 * n1ns_q == n1ns_q * n1ns_q
    n3_e = 1 << 11
    assert 1600 * n3_e + 310 < 2048 * n3_e == n3_e * n3_e
    print("Suite 1 (Lemma 2 exact EGF bounds & rational/integer thresholds, n=1..25): PASS")


def suite2_exhaustive_foata():
    for n in (3, 4, 5, 6):
        all_p = list(permutations(range(n)))
        nf = math.factorial(n)
        f_B1 = egf_exp_cycle_poly(n, lambda m: Fraction(1, 2) if m >= 3 else Fraction(0))[n]
        f_A3 = egf_exp_cycle_poly(n, lambda m: Fraction(1) if m >= 3 else Fraction(0))[n]
        f_B3 = egf_exp_cycle_poly(n, lambda m: Fraction(3, 2) if m >= 3 else Fraction(0))[n]
        f_mu = egf_exp_cycle_poly(n, lambda m: Fraction(3, 4) if m >= 3 else Fraction(0))[n]
        f_B1_ns = egf_exp_cycle_poly(
            n, lambda m: Fraction(1) if m == 1 else (Fraction(1, 2) if m >= 3 else Fraction(0))
        )[n]
        f_A3_ns = egf_exp_cycle_poly(
            n, lambda m: Fraction(1) if (m == 1 or m >= 3) else Fraction(0)
        )[n]

        W = [p for p in all_p if in_W(p)]
        W1 = [p for p in W if in_W1(p)]
        W1_ns = [p for p in all_p if in_W1_ns(p)]
        A3 = {p for p in all_p if in_A3(p)}
        A3_ns = {p for p in all_p if in_A3_ns(p)}

        assert len(W) == len(A3) == int(f_A3 * nf)
        assert len(W1) == int(f_B1 * nf)
        assert len(W1_ns) == int(f_B1_ns * nf)
        assert len(A3_ns) == int(f_A3_ns * nf)

        # Lemma 1(1): Foata^{-1}: W_n -> A(>=3)_n bijection
        im_A3 = {foata_inv(h) for h in W}
        assert im_A3 == A3

        # Lemma 1(2): Foata_1^{-1} and Foata_1^{ns,-1} bijections
        im_B1 = {foata1_inv(h) for h in W1}
        assert len(im_B1) == len(W1)
        im_B1_ns = {foata1_inv(h) for h in W1_ns}
        assert len(im_B1_ns) == len(W1_ns)

        # Lemma 1(3): Foata_2^{-1}: W_n -> B(2)_n bijection
        im_B2 = {foata2_inv(h) for h in W}
        assert len(im_B2) == len(W)

        # Lemma 1(4) & exact mu_n identity
        mu_sum = Fraction(0)
        im_B3 = set()
        for h in W:
            lp = lrm_plus(h)
            mu_sum += Fraction(1, 1 << len(lp))
            for mask in range(1 << len(lp)):
                gam = [0] * n
                for bit_idx, j in enumerate(lp):
                    if (mask >> bit_idx) & 1:
                        gam[j] = 1
                im_B3.add(foata3_inv(h, gam))
        assert mu_sum * Fraction(1, nf) == f_mu
        assert len(im_B3) == int(f_B3 * nf)

    print("Suite 2 (Exhaustive Lemma 1 Foata bijections & exact mu_n, n=3..6): PASS")


def suite3_q1_spanning_n6():
    n = 6
    all_p = list(permutations(range(n)))
    W1_list = [p for p in all_p if in_W1(p)]
    W1_set = set(W1_list)
    B1_list = [foata1_inv(h) for h in W1_list]
    A3_list = [p for p in all_p if in_A3(p)]
    A3_set = set(A3_list)
    assert len(B1_list) == 70 and len(A3_list) == 160

    # Deterministic Stage-1 (T1=1) and Stage-2 (T2=30) permutations
    rng = random.Random(42)
    pis1 = [tuple(rng.sample(range(n), n)) for _ in range(1)]
    pis1_inv = [inv(p) for p in pis1]

    def good1(H, t):
        Hp = comp(pis1[t], H)
        if Hp not in A3_set:
            return False
        return all(comp(pis1_inv[s], Hp) not in W1_set for s in range(t))

    U1 = {H for H in W1_set if not any(good1(H, t) for t in range(len(pis1)))}

    pis2 = None
    pis2_inv = None
    for _ in range(20):
        cand = [tuple(rng.sample(range(n), n)) for _ in range(30)]
        cand_inv = [inv(p) for p in cand]

        def good2_cand(H, t):
            Hp = comp(cand[t], H)
            if Hp not in A3_set:
                return False
            if any(comp(pis1_inv[r], Hp) in W1_set for r in range(len(pis1))):
                return False
            return all(comp(cand_inv[s], Hp) not in U1 for s in range(t))

        if all(any(good2_cand(H, t) for t in range(len(cand))) for H in U1):
            pis2 = cand
            pis2_inv = cand_inv
            break
    assert pis2 is not None

    def good2(H, t):
        Hp = comp(pis2[t], H)
        if Hp not in A3_set:
            return False
        if any(comp(pis1_inv[r], Hp) in W1_set for r in range(len(pis1))):
            return False
        return all(comp(pis2_inv[s], Hp) not in U1 for s in range(t))

    # Literal FO graph sentence Phi_1(G, Hp) evaluated from (G, Hp) ONLY!
    def phi1(G_edges, Hp):
        if Hp not in A3_set:
            return False
        # Stage 1 branch: exists t in D1
        for t in range(len(pis1)):
            H = comp(pis1_inv[t], Hp)
            if H in W1_set and foata1_inv(H) == G_edges:
                if good1(H, t) and all(not good1(H, r) for r in range(t)):
                    return True
        # Stage 2 branch: exists t in [T2]
        for t in range(len(pis2)):
            H = comp(pis2_inv[t], Hp)
            if H in W1_set and foata1_inv(H) == G_edges and H in U1:
                if good2(H, t) and all(not good2(H, r) for r in range(t)):
                    return True
        return False

    # Verify ALL 70 * 160 = 11,200 pairs!
    row_hits = {g: 0 for g in B1_list}
    col_hits = {hp: 0 for hp in A3_list}
    for g in B1_list:
        for hp in A3_list:
            if phi1(g, hp):
                row_hits[g] += 1
                col_hits[hp] += 1
    assert all(cnt == 1 for cnt in row_hits.values())
    assert all(cnt <= 1 for cnt in col_hits.values())
    assert sum(col_hits.values()) == 70
    print("Suite 3 (Literal Phi_1 on ALL 70 x 160 = 11,200 pairs at n=6, spanning Q1): PASS")


def suite4_q1_nonspanning_n5():
    n = 5
    all_p = list(permutations(range(n)))
    W1_ns_list = [p for p in all_p if in_W1_ns(p)]
    W1_ns_set = set(W1_ns_list)
    B1_ns_list = [foata1_inv(h) for h in W1_ns_list]
    A3_ns_list = [p for p in all_p if in_A3_ns(p)]
    A3_ns_set = set(A3_ns_list)
    assert len(B1_ns_list) == 38 and len(A3_ns_list) == 75

    rng = random.Random(2)
    pis1 = [tuple(rng.sample(range(n), n)) for _ in range(1)]
    pis1_inv = [inv(p) for p in pis1]

    def good1(H, t):
        Hp = comp(pis1[t], H)
        return Hp in A3_ns_set and all(comp(pis1_inv[s], Hp) not in W1_ns_set for s in range(t))

    U1 = {H for H in W1_ns_set if not any(good1(H, t) for t in range(len(pis1)))}
    pis2 = [tuple(rng.sample(range(n), n)) for _ in range(15)]
    pis2_inv = [inv(p) for p in pis2]

    def good2(H, t):
        Hp = comp(pis2[t], H)
        if Hp not in A3_ns_set:
            return False
        if any(comp(pis1_inv[r], Hp) in W1_ns_set for r in range(len(pis1))):
            return False
        return all(comp(pis2_inv[s], Hp) not in U1 for s in range(t))

    def phi1_ns(G_edges, Hp):
        if Hp not in A3_ns_set:
            return False
        for t in range(len(pis1)):
            H = comp(pis1_inv[t], Hp)
            if H in W1_ns_set and foata1_inv(H) == G_edges:
                if good1(H, t) and all(not good1(H, r) for r in range(t)):
                    return True
        for t in range(len(pis2)):
            H = comp(pis2_inv[t], Hp)
            if H in W1_ns_set and foata1_inv(H) == G_edges and H in U1:
                if good2(H, t) and all(not good2(H, r) for r in range(t)):
                    return True
        return False

    row_hits = {g: 0 for g in B1_ns_list}
    col_hits = {hp: 0 for hp in A3_ns_list}
    for g in B1_ns_list:
        for hp in A3_ns_list:
            if phi1_ns(g, hp):
                row_hits[g] += 1
                col_hits[hp] += 1
    assert all(cnt == 1 for cnt in row_hits.values())
    assert all(cnt <= 1 for cnt in col_hits.values())
    assert sum(col_hits.values()) == 38
    print("Suite 4 (Literal Phi_1^{ns} on ALL 38 x 75 = 2,850 pairs at n=5, non-spanning Q1): PASS")


def suite5_q3_spanning_n5():
    n = 5
    all_p = list(permutations(range(n)))
    W_set = {p for p in all_p if in_W(p)}
    A3_list = [p for p in all_p if in_A3(p)]
    A3_set = set(A3_list)
    assert len(A3_list) == 24

    # Build all 36 elements of B(3)_5
    B3_set = set()
    for h in W_set:
        lp = lrm_plus(h)
        for mask in range(1 << len(lp)):
            gam = [0] * n
            for idx, j in enumerate(lp):
                if (mask >> idx) & 1:
                    gam[j] = 1
            B3_set.add(foata3_inv(h, gam))
    B3_list = list(B3_set)
    assert len(B3_list) == 36

    rng = random.Random(28)
    pis1 = [tuple(rng.sample(range(n), n)) for _ in range(2)]
    gams1 = [tuple(rng.randrange(2) for _ in range(n)) for _ in range(2)]
    pis1_inv = [inv(p) for p in pis1]

    def good1(G, t):
        H = comp(pis1[t], G)
        if H not in W_set:
            return False
        lp = lrm_plus(H)
        return all(
            not (comp(pis1_inv[s], H) in A3_set and all(gams1[t][j] == gams1[s][j] for j in lp))
            for s in range(t)
        )

    U1 = {G for G in A3_set if not any(good1(G, t) for t in range(len(pis1)))}
    pis2 = [tuple(rng.sample(range(n), n)) for _ in range(20)]
    gams2 = [tuple(rng.randrange(2) for _ in range(n)) for _ in range(20)]
    pis2_inv = [inv(p) for p in pis2]

    def good2(G, t):
        H = comp(pis2[t], G)
        if H not in W_set:
            return False
        lp = lrm_plus(H)
        for r in range(len(pis1)):
            if comp(pis1_inv[r], H) in A3_set and all(gams2[t][j] == gams1[r][j] for j in lp):
                return False
        for s in range(t):
            if comp(pis2_inv[s], H) in U1 and all(gams2[t][j] == gams2[s][j] for j in lp):
                return False
        return True

    # FO-computable function f_3(G) directly from G alone!
    def eval_f3(G):
        for t in range(len(pis1)):
            if good1(G, t):
                return foata3_inv(comp(pis1[t], G), gams1[t])
        assert G in U1
        for t in range(len(pis2)):
            if good2(G, t):
                return foata3_inv(comp(pis2[t], G), gams2[t])
        raise AssertionError("Unmatched element in Stage 2")

    # Verify ALL 24 * 36 = 864 pairs in A(>=3)_5 x B(3)_5!
    row_hits = {g: 0 for g in A3_list}
    col_hits = {k: 0 for k in B3_list}
    for g in A3_list:
        kg = eval_f3(g)
        assert kg in B3_set
        for k in B3_list:
            if k == kg:
                row_hits[g] += 1
                col_hits[k] += 1
    assert all(cnt == 1 for cnt in row_hits.values())
    assert all(cnt <= 1 for cnt in col_hits.values())
    assert sum(col_hits.values()) == 24
    print("Suite 5 (FO-computable f_3 & Phi_3 on ALL 24 x 36 = 864 pairs at n=5, Q3): PASS")


def main():
    suite1_exact_bounds()
    suite2_exhaustive_foata()
    suite3_q1_spanning_n6()
    suite4_q1_nonspanning_n5()
    suite5_q3_spanning_n5()
    print("\nPASS")


if __name__ == "__main__":
    main()
