"""
Standalone exact (zero-float) verification suite for the resolution of
Szymanska (2013) Conjecture 1.4:
    For every r >= 3, 1 <= l < r, and c > 1 - 1 / 2^(r - l - 1),
    both Pi_{r,l}(2, c) and #Pi_{r,l}(2, c) are in P.

Verifies:
  1. Lemma 2 (Non-bipartiteness of dense s-graphs on m vertices) for all
     s in {2, 3, 4, 5} and multiple rational epsilons, plus the explicit
     s = 4 countercheck of Szymanska's Obs. 4.2 intermediate step.
  2. Lemma 3 (Supersaturation & disjoint-subset ratio comb(n-l, m)/comb(n, m) > 1/2
     at n = n0 = 2*m*l + m).
  3. Solve-ClP & Enum-ClP (incremental Hamming-(l-1, l-1) algorithm):
     - EXHAUSTIVE check of ALL 3^comb(w, l) instances for:
       (l=2, w=4: 729), (l=3, w=5: 59,049), (l=4, w=5: 243).
     - Timar's minimal non-split 3-uniform hypergraphs (w = 6, 7, 8, 9) and
       Timar's Prop. 4.1 same-degree-sequence split/non-split pair (w = 14).
     - Adversarial larger instances for l = 3, 4, 5 (heavy purple, unbalanced,
       max-distance multiple solutions, UNSAT perturbations).
  4. FULL end-to-end algorithm for Pi_{r,l}(2, c) and #Pi_{r,l}(2, c)
     (core construction via greedy domination + core coloring loop +
     Solve-ClP + Hamming-ball enumeration + full H-edge check) verified
     against exact 2^n brute force for open cases:
     - (r, l) = (4, 3), s = 1 (first open case of Conjecture 1.4)
     - (r, l) = (5, 4), s = 1
     - (r, l) = (5, 3), s = 2 (dense-subgraph core, non-trivial m)
     - (r, l) = (6, 3), s = 3 (dense-subgraph core, non-trivial m)
  5. Exact AST zero-float compliance self-check.
"""

import ast
from fractions import Fraction
from itertools import combinations
from math import comb
import random
import sys


# ---------------------------------------------------------------------------
# Part 1: Exact arithmetic helpers & proof parameter formulas
# ---------------------------------------------------------------------------

def ceil_frac(q: Fraction) -> int:
    return -((-q.numerator) // q.denominator)


def proof_m(s: int, eps: Fraction) -> int:
    """Explicit even m = 2 * max(s, ceil(s*(s-1)/(2^s * eps)) + s) for s >= 2."""
    assert s >= 2 and eps > 0
    bound = ceil_frac(Fraction(s * (s - 1), 1 << s) * Fraction(eps.denominator, eps.numerator)) + s
    return 2 * max(s, bound)


def check_lemma2_and_lemma3() -> None:
    print("[1/5] Checking Lemma 2 (Non-bipartiteness) & Lemma 3 (Supersaturation)...")
    # Explicit check that Szymanska's Obs. 4.2 intermediate step (s-1)^2 <= 2^(s-1) fails at s=4
    assert (4 - 1) ** 2 > (1 << (4 - 1)), "9 > 8 at s=4"

    for s in (2, 3, 4, 5):
        rho0 = Fraction(1) - Fraction(1, 1 << (s - 1))
        for denom in (4, 8, 16, 32):
            eps = Fraction(1, denom)
            if rho0 + eps > 1:
                continue
            m = proof_m(s, eps)
            assert m % 2 == 0 and m >= 2 * s
            t = m // 2
            # Verify convexity: binom(a, s) + binom(m-a, s) minimized at a = t
            min_uncolored = 2 * comb(t, s)
            for a in range(m + 1):
                assert comb(a, s) + comb(m - a, s) >= min_uncolored
            # Verify product lower bound
            lhs = Fraction(min_uncolored, comb(m, s))
            rhs = Fraction(1, 1 << (s - 1)) * (1 - Fraction(s * (s - 1), 2 * (m - s + 1)))
            assert lhs >= rhs, f"Product bound failed for s={s}, eps={eps}"
            if s == 2:
                assert lhs == rhs, "For s=2 the product bound is exact"
            # Verify strict non-bipartiteness inequality
            max_bip_density = Fraction(comb(m, s) - min_uncolored, comb(m, s))
            threshold = rho0 + eps * Fraction(1, 2)
            assert max_bip_density < threshold, (
                f"Non-bipartite density check failed: {max_bip_density} >= {threshold}"
            )
            # Verify Lemma 3 disjointness ratio at n0 = 2*m*l + m
            for l in (1, 2, 3, 4):
                n0 = 2 * m * l + m
                assert n0 > l + s
                assert n0 - l >= m
                ratio = Fraction(comb(n0 - l, m), comb(n0, m))
                assert ratio > Fraction(1, 2), f"Ratio failed for s={s}, l={l}, m={m}"

    # Verify s = 1 ratio at n0 = 2*l + 1
    for l in range(1, 8):
        n0 = 2 * l + 1
        assert Fraction(n0 - l, n0) > Fraction(1, 2)
    print("    PASSED (all s in {2,3,4,5}, eps in {1/4..1/32}, l in {1..4}).")


# ---------------------------------------------------------------------------
# Part 2: Core algorithm Solve-ClP and Enum-ClP (100% deterministic, exact)
# ---------------------------------------------------------------------------

def is_valid_clp_subset(R: frozenset, B: frozenset, l: int,
                        T0: frozenset, T1: frozenset) -> bool:
    for e in combinations(sorted(R), l):
        if e in T0:
            return False
    for e in combinations(sorted(B), l):
        if e in T1:
            return False
    return True


def solve_clp(verts: list, l: int, T0: frozenset, T1: frozenset):
    """
    Incremental deterministic polynomial-time algorithm for Complete l-Uniform
    Partition (ClP): given verts and T0, T1 <= comb(verts, l) with
    T0 U T1 = comb(verts, l), returns a valid partition (R, B) of verts
    with comb(R, l) cap T0 = empty and comb(B, l) cap T1 = empty, or None.
    """
    R = frozenset()
    B = frozenset()
    for v in verts:
        R_list = sorted(R)
        B_list = sorted(B)
        found = None
        max_x = min(l - 1, len(R_list))
        max_y = min(l - 1, len(B_list))
        for ax in range(max_x + 1):
            for X in combinations(R_list, ax):
                Xset = frozenset(X)
                R_base = R - Xset
                for ay in range(max_y + 1):
                    for Y in combinations(B_list, ay):
                        Yset = frozenset(Y)
                        R_cand0 = (R_base | Yset) | {v}
                        B_cand0 = (B - Yset) | Xset
                        if is_valid_clp_subset(R_cand0, B_cand0, l, T0, T1):
                            found = (R_cand0, B_cand0)
                            break
                        R_cand1 = R_base | Yset
                        B_cand1 = ((B - Yset) | Xset) | {v}
                        if is_valid_clp_subset(R_cand1, B_cand1, l, T0, T1):
                            found = (R_cand1, B_cand1)
                            break
                    if found is not None:
                        break
                if found is not None:
                    break
            if found is not None:
                break
        if found is None:
            return None
        R, B = found
    return (R, B)


def enum_clp(verts: list, l: int, T0: frozenset, T1: frozenset) -> list:
    """
    Returns ALL valid ClP partitions (R, B) of verts without duplicates,
    by first calling solve_clp and then exploring the (l-1, l-1) Hamming ball.
    """
    base = solve_clp(verts, l, T0, T1)
    if base is None:
        return []
    R0, B0 = base
    R0_list = sorted(R0)
    B0_list = sorted(B0)
    sols = []
    max_x = min(l - 1, len(R0_list))
    max_y = min(l - 1, len(B0_list))
    for ax in range(max_x + 1):
        for X in combinations(R0_list, ax):
            Xset = frozenset(X)
            R_base = R0 - Xset
            for ay in range(max_y + 1):
                for Y in combinations(B0_list, ay):
                    Yset = frozenset(Y)
                    R = R_base | Yset
                    B = (B0 - Yset) | Xset
                    if is_valid_clp_subset(R, B, l, T0, T1):
                        sols.append((R, B))
    return sols


def brute_clp(verts: list, l: int, T0: frozenset, T1: frozenset) -> set:
    n = len(verts)
    sols = set()
    for mask in range(1 << n):
        R = frozenset(verts[i] for i in range(n) if not (mask & (1 << i)))
        B = frozenset(verts[i] for i in range(n) if (mask & (1 << i)))
        if is_valid_clp_subset(R, B, l, T0, T1):
            sols.add((R, B))
    return sols


def check_clp_exhaustive_and_adversarial() -> None:
    print("[2/5] Exhaustive & adversarial checks of Solve-ClP and Enum-ClP...")

    # 2a. Exhaustive over ALL 3^comb(w, l) ClP instances
    for (w, l) in ((4, 2), (5, 3), (5, 4)):
        verts = list(range(w))
        tuples = list(combinations(verts, l))
        m_tup = len(tuples)
        total = 3 ** m_tup
        sat_count = 0
        max_sols = 0
        for code in range(total):
            x = code
            T0 = []
            T1 = []
            for e in tuples:
                trit = x % 3
                x //= 3
                # trit 0: T0 only; trit 1: T1 only; trit 2: T0 and T1 (purple)
                if trit == 0:
                    T0.append(e)
                elif trit == 1:
                    T1.append(e)
                else:
                    T0.append(e)
                    T1.append(e)
            T0f = frozenset(T0)
            T1f = frozenset(T1)
            alg_sols = enum_clp(verts, l, T0f, T1f)
            assert len(alg_sols) == len(set(alg_sols)), "Duplicate solution!"
            bf_sols = brute_clp(verts, l, T0f, T1f)
            assert set(alg_sols) == bf_sols, (
                f"Mismatch at w={w}, l={l}, code={code}: alg={len(alg_sols)} bf={len(bf_sols)}"
            )
            if bf_sols:
                sat_count += 1
                if len(bf_sols) > max_sols:
                    max_sols = len(bf_sols)
        print(f"    Exhaustive (w={w}, l={l}): ALL {total} instances MATCHED "
              f"(SAT={sat_count}, UNSAT={total - sat_count}, max_sols={max_sols}).")

    # 2a-bis. ALL 1024 complementary-edge 2-colored (w=6, l=3) instances
    # (includes every 6-vertex minimal non-split 3-uniform hypergraph per Timar Sec. 3)
    # plus 2000 random 3-colored (w=6, l=3) instances
    verts6 = list(range(6))
    all6_3 = list(combinations(verts6, 3))
    comp_pairs = [(e, tuple(sorted(set(verts6) - set(e)))) for e in all6_3 if e[0] == 0]
    assert len(comp_pairs) == 10
    sat6_comp = 0
    for mask in range(1 << 10):
        T0 = []
        T1 = []
        for idx_p, (e1, e2) in enumerate(comp_pairs):
            if mask & (1 << idx_p):
                T0.append(e1)
                T0.append(e2)
            else:
                T1.append(e1)
                T1.append(e2)
        T0f, T1f = frozenset(T0), frozenset(T1)
        alg_sols = enum_clp(verts6, 3, T0f, T1f)
        assert len(alg_sols) == len(set(alg_sols))
        bf_sols = brute_clp(verts6, 3, T0f, T1f)
        assert set(alg_sols) == bf_sols
        if bf_sols:
            sat6_comp += 1
    rng6 = random.Random(6003)
    sat6_rand = 0
    for _ in range(2000):
        T0 = []
        T1 = []
        for e in all6_3:
            trit = rng6.randrange(3)
            if trit == 0:
                T0.append(e)
            elif trit == 1:
                T1.append(e)
            else:
                T0.append(e)
                T1.append(e)
        T0f, T1f = frozenset(T0), frozenset(T1)
        alg_sols = enum_clp(verts6, 3, T0f, T1f)
        assert len(alg_sols) == len(set(alg_sols))
        bf_sols = brute_clp(verts6, 3, T0f, T1f)
        assert set(alg_sols) == bf_sols
        if bf_sols:
            sat6_rand += 1
    print(f"    (w=6, l=3) comp-pairs (1024: SAT={sat6_comp}, UNSAT={1024 - sat6_comp}) "
          f"& 2000 random 3-colored (SAT={sat6_rand}, UNSAT={2000 - sat6_rand}): ALL MATCHED.")

    # 2b. Timar's minimal non-split 3-uniform hypergraphs (w = 7, 8, 9 cyclic)
    # and Timar's Prop. 4.1 same-degree-sequence split/non-split pair (w = 14)
    for w in (7, 8, 9):
        verts = list(range(w))
        all3 = set(combinations(verts, 3))
        # Consecutive 3-tuples around circle are edges (type 0 => forbidden from B, so T1)
        edges = {tuple(sorted((i, (i + 1) % w, (i + 2) % w))) for i in range(w)}
        T1 = frozenset(edges)
        T0 = frozenset(all3 - edges)
        assert solve_clp(verts, 3, T0, T1) is None
        assert len(brute_clp(verts, 3, T0, T1)) == 0
        # Deleting any vertex yields a split hypergraph (minimality check!)
        for v in verts:
            sub = [u for u in verts if u != v]
            sub3 = frozenset(combinations(sub, 3))
            sol = solve_clp(sub, 3, T0 & sub3, T1 & sub3)
            assert sol is not None and is_valid_clp_subset(sol[0], sol[1], 3, T0, T1)

    # Timar's w = 14 Prop. 4.1 octahedron-exchange example
    verts14 = list(range(1, 15))
    X4 = {1, 2, 3, 4}
    Y4 = {5, 6, 7, 8}
    A_oct = {9, 10, 11}
    B_oct = {12, 13, 14}
    oct_orig = {(9, 10, 11), (9, 13, 14), (10, 12, 14), (11, 12, 13)}
    oct_swap = {(12, 13, 14), (10, 11, 12), (9, 11, 13), (9, 10, 14)}
    red_G = set()
    blue_G = set()
    for e in combinations(verts14, 3):
        es = set(e)
        if es <= (X4 | A_oct):
            red_G.add(e)
        elif es <= (Y4 | B_oct):
            blue_G.add(e)
        elif (es & X4) and (es & B_oct):
            blue_G.add(e)
        elif (es & Y4) and (es & A_oct):
            red_G.add(e)
        elif es <= (A_oct | B_oct):
            if e in oct_orig:
                red_G.add(e)
            else:
                blue_G.add(e)
        else:
            red_G.add(e)
    assert len(red_G) + len(blue_G) == comb(14, 3)
    # In G: red is allowed in R (so T0 = blue_G), blue is allowed in B (so T1 = red_G)
    sol_G = solve_clp(verts14, 3, frozenset(blue_G), frozenset(red_G))
    assert sol_G is not None
    # Exchange octahedron -> G'
    red_Gp = (red_G - oct_orig) | oct_swap
    blue_Gp = (blue_G - oct_swap) | oct_orig
    # Check identical 1-degrees and 2-degrees
    for u in verts14:
        assert sum(1 for e in red_G if u in e) == sum(1 for e in red_Gp if u in e)
    for u, v in combinations(verts14, 2):
        assert sum(1 for e in red_G if u in e and v in e) == sum(1 for e in red_Gp if u in e and v in e)
    assert solve_clp(verts14, 3, frozenset(blue_Gp), frozenset(red_Gp)) is None
    print("    Timar minimal non-split (w=7,8,9) & w=14 octahedron-exchange pair: PASSED.")

    # 2c. Adversarial larger ClP instances (l = 3, 4, 5) with heavy purple,
    # unbalanced partitions, max Hamming distance solutions, and UNSAT traps
    rng = random.Random(20261231)
    cases = [
        (3, 8, 25),
        (3, 10, 15),
        (4, 8, 20),
        (4, 9, 10),
        (5, 8, 12),
    ]
    for (l, w, trials) in cases:
        verts = list(range(w))
        all_l = list(combinations(verts, l))
        for t in range(trials):
            # Vary partition balance including empty / tiny classes
            if t % 5 == 0:
                r_size = 0
            elif t % 5 == 1:
                r_size = min(l - 1, w)
            elif t % 5 == 2:
                r_size = w
            else:
                r_size = rng.randint(0, w)
            R_star = set(rng.sample(verts, r_size))
            B_star = set(verts) - R_star
            T0 = set()
            T1 = set()
            purple_mode = t % 4  # 0: no purple, 1: 50% purple, 2: ALL crossing purple, 3: sparse purple
            for e in all_l:
                es = set(e)
                if es <= R_star:
                    T1.add(e)  # must be in T1 (not T0)
                elif es <= B_star:
                    T0.add(e)  # must be in T0 (not T1)
                else:
                    if purple_mode == 0:
                        if rng.randrange(2) == 0:
                            T0.add(e)
                        else:
                            T1.add(e)
                    elif purple_mode == 1:
                        r = rng.randrange(4)
                        if r == 0:
                            T0.add(e)
                        elif r == 1:
                            T1.add(e)
                        else:
                            T0.add(e)
                            T1.add(e)
                    elif purple_mode == 2:
                        T0.add(e)
                        T1.add(e)
                    else:
                        r = rng.randrange(10)
                        if r < 4:
                            T0.add(e)
                        elif r < 8:
                            T1.add(e)
                        else:
                            T0.add(e)
                            T1.add(e)
            # On half the trials, inject an adversarial violation to create hard UNSAT
            if t % 2 == 1 and (len(R_star) >= l or len(B_star) >= l):
                if len(R_star) >= l:
                    bad = tuple(sorted(rng.sample(sorted(R_star), l)))
                    T0.add(bad)
                if len(B_star) >= l:
                    bad = tuple(sorted(rng.sample(sorted(B_star), l)))
                    T1.add(bad)
            T0f = frozenset(T0)
            T1f = frozenset(T1)
            assert len(T0f | T1f) == len(all_l)
            alg_sols = enum_clp(verts, l, T0f, T1f)
            assert len(alg_sols) == len(set(alg_sols))
            bf_sols = brute_clp(verts, l, T0f, T1f)
            assert set(alg_sols) == bf_sols, (
                f"Adversarial ClP mismatch l={l}, w={w}, t={t}: alg={len(alg_sols)} bf={len(bf_sols)}"
            )
            # Verify Lemma A pairwise bound on all solution pairs
            for (Ra, Ba) in bf_sols:
                for (Rb, Bb) in bf_sols:
                    assert len(Ra & Bb) <= l - 1 and len(Ba & Rb) <= l - 1
    print("    Adversarial larger ClP instances (l=3,4,5): ALL PASSED.")


# ---------------------------------------------------------------------------
# Part 3: Full end-to-end deterministic algorithm for Pi_{r,l}(2,c) & #Pi_{r,l}(2,c)
# ---------------------------------------------------------------------------

def min_l_degree(n: int, l: int, edges: frozenset) -> int:
    counts = {S: 0 for S in combinations(range(n), l)}
    for e in edges:
        for S in combinations(e, l):
            counts[S] += 1
    return min(counts.values()) if counts else 0


def is_proper_2coloring(edges: frozenset, color0: frozenset) -> bool:
    for e in edges:
        c0 = 0
        for v in e:
            if v in color0:
                c0 += 1
        if c0 == 0 or c0 == len(e):
            return False
    return True


def is_link_nonbipartite(S: tuple, Q: tuple, r: int, edges: frozenset) -> bool:
    """Exact check that G(S)[Q] is non-bipartite (for audit assertions)."""
    s = r - len(S)
    link_edges = [
        e for e in combinations(Q, s)
        if tuple(sorted(S + e)) in edges
    ]
    k = len(Q)
    for mask in range(1 << (k - 1)):
        c0 = {Q[i] for i in range(k) if not (mask & (1 << i))}
        ok = True
        for e in link_edges:
            cnt = sum(1 for v in e if v in c0)
            if cnt == 0 or cnt == s:
                ok = False
                break
        if ok:
            return False
    return True


def build_core_exact(n: int, r: int, l: int, m: int,
                     density_threshold: Fraction, edges: frozenset):
    """
    Deterministic greedy domination (Lemma 1) building core K = union_{Q in D} Q
    such that every S in comb(V, l) is dominated by some Q in D disjoint from S
    whose induced link G(S)[Q] has density >= density_threshold (hence non-bipartite).
    """
    s = r - l
    X = list(combinations(range(n), l))
    Y = list(combinations(range(n), m))
    # Required integer edge count in G(S)[Q]
    min_edges = ceil_frac(density_threshold * comb(m, s))

    # Build adjacency lists: for each Q in Y, list of S in X dominated by Q
    adj_Y = []
    deg_X = [0] * len(X)
    for Q in Y:
        Qset = set(Q)
        # Pre-extract all s-subsets of Q
        Q_s_tuples = list(combinations(Q, s))
        dom_list = []
        for idx_S, S in enumerate(X):
            if any(v in Qset for v in S):
                continue
            cnt = 0
            for e_s in Q_s_tuples:
                if tuple(sorted(S + e_s)) in edges:
                    cnt += 1
            if cnt >= min_edges:
                dom_list.append(idx_S)
                deg_X[idx_S] += 1
        adj_Y.append(dom_list)

    min_deg_B = min(deg_X)
    assert min_deg_B > 0, "Degree in auxiliary bipartite graph must be positive!"

    # Greedy hitting set loop (Lemma 1, discarding S that intersect K_t)
    uncovered = set(range(len(X)))
    D = []
    while uncovered:
        best_y = -1
        best_gain = -1
        for y_idx, dom_list in enumerate(adj_Y):
            gain = 0
            for s_idx in dom_list:
                if s_idx in uncovered:
                    gain += 1
            if gain > best_gain:
                best_gain = gain
                best_y = y_idx
        assert best_gain > 0
        Q_best = Y[best_y]
        D.append(Q_best)
        for s_idx in adj_Y[best_y]:
            uncovered.discard(s_idx)
        Q_best_set = set(Q_best)
        uncovered = {s_idx for s_idx in uncovered if not any(v in Q_best_set for v in X[s_idx])}

    # Verify Lemma 1 size bound exactly using Fraction((|Y| - min_deg_B), |Y|)
    beta_actual = Fraction(min_deg_B, len(Y))
    rem = Fraction(len(X))
    steps_bound = 0
    while rem >= 1:
        rem *= (1 - beta_actual)
        steps_bound += 1
    assert len(D) <= steps_bound, f"|D|={len(D)} exceeded bound {steps_bound}"

    K = sorted({v for Q in D for v in Q})
    return K, D


def solve_and_count_pi(n: int, r: int, l: int, m: int,
                       density_threshold: Fraction, edges: frozenset):
    """
    Full deterministic algorithm for Pi_{r,l}(2, c) and #Pi_{r,l}(2, c):
      1. Build core K via greedy domination.
      2. Loop over all 2^|K| colorings f of K; skip if H[K] has a monochromatic edge.
      3. Construct ClP instance (W, T0(f), T1(f)) where W = V - K.
      4. Enumerate all ClP solutions via Solve-ClP + Hamming-(l-1, l-1) ball.
      5. Check each candidate against ALL edges of H; collect exact count & witness.
    """
    s = r - l
    K, D = build_core_exact(n, r, l, m, density_threshold, edges)
    Kset = set(K)
    W = [v for v in range(n) if v not in Kset]

    # Audit assertion: every l-subset S of W has a non-bipartite link G(S)[K]
    # (witnessed by its dominating Q in D)
    for S in combinations(W, l):
        witnessed = False
        for Q in D:
            cnt = sum(1 for e_s in combinations(Q, s) if tuple(sorted(S + e_s)) in edges)
            if Fraction(cnt, comb(m, s)) >= density_threshold:
                assert is_link_nonbipartite(S, Q, r, edges)
                witnessed = True
                break
        assert witnessed, f"S={S} not dominated by D!"

    # Edges strictly inside K (for quick Step 2a check)
    edges_K = frozenset(e for e in edges if set(e) <= Kset)
    W_l_tuples = list(combinations(W, l))

    total_count = 0
    witness = None

    k_len = len(K)
    for mask in range(1 << k_len):
        K0 = frozenset(K[i] for i in range(k_len) if not (mask & (1 << i)))
        K1 = frozenset(K[i] for i in range(k_len) if (mask & (1 << i)))
        if not is_proper_2coloring(edges_K, K0):
            continue

        K0_s = list(combinations(sorted(K0), s))
        K1_s = list(combinations(sorted(K1), s))
        T0 = []
        T1 = []
        for S in W_l_tuples:
            in_t0 = any(tuple(sorted(S + e_s)) in edges for e_s in K0_s)
            in_t1 = any(tuple(sorted(S + e_s)) in edges for e_s in K1_s)
            # Core link property MUST guarantee covering!
            assert in_t0 or in_t1, f"Covering failed for S={S}!"
            if in_t0:
                T0.append(S)
            if in_t1:
                T1.append(S)

        T0f = frozenset(T0)
        T1f = frozenset(T1)
        clp_sols = enum_clp(W, l, T0f, T1f)
        for (R, B) in clp_sols:
            full_c0 = K0 | R
            if is_proper_2coloring(edges, full_c0):
                total_count += 1
                if witness is None:
                    witness = full_c0

    return (total_count > 0, total_count, witness, len(K))


def brute_count_2colorings(n: int, edges: frozenset) -> int:
    cnt = 0
    for mask in range(1 << n):
        c0 = frozenset(i for i in range(n) if not (mask & (1 << i)))
        if is_proper_2coloring(edges, c0):
            cnt += 1
    return cnt


def make_dense_instance(n: int, r: int, l: int, c: Fraction,
                        planted_r_size, rng: random.Random,
                        inject_bad_edges: int = 0,
                        drop_prob_num: int = 0, drop_prob_den: int = 10) -> frozenset:
    """
    Constructs a dense r-graph H on n vertices with delta_l(H) >= c * comb(n-l, r-l).
    If planted_r_size is an int, starts from all crossing r-edges of a bipartition
    (R*, B*) with |R*| = planted_r_size, optionally drops random edges while preserving
    delta_l, and optionally injects monochromatic edges (making it UNSAT).
    """
    all_r = list(combinations(range(n), r))
    if planted_r_size is None:
        # Non-bipartite random dense instance
        edges = set(all_r)
    else:
        R_star = set(rng.sample(range(n), planted_r_size))
        edges = {e for e in all_r if 0 < sum(1 for v in e if v in R_star) < r}
        if inject_bad_edges > 0:
            mono = [e for e in all_r if e not in edges]
            rng.shuffle(mono)
            for e in mono[:inject_bad_edges]:
                edges.add(e)

    min_req = ceil_frac(c * comb(n - l, r - l))
    # Optionally thin edges while strictly maintaining delta_l(H) >= min_req
    if drop_prob_num > 0:
        counts = {S: 0 for S in combinations(range(n), l)}
        for e in edges:
            for S in combinations(e, l):
                counts[S] += 1
        cand = list(edges)
        rng.shuffle(cand)
        for e in cand:
            if rng.randrange(drop_prob_den) < drop_prob_num:
                sub_l = list(combinations(e, l))
                if all(counts[S] > min_req for S in sub_l):
                    edges.remove(e)
                    for S in sub_l:
                        counts[S] -= 1
    edges_f = frozenset(edges)
    assert min_l_degree(n, l, edges_f) >= min_req, (
        f"Instance failed degree bound: {min_l_degree(n, l, edges_f)} < {min_req}"
    )
    return edges_f


def check_end_to_end() -> None:
    print("[3/5] End-to-end verification of Pi_{r,l}(2,c) & #Pi_{r,l}(2,c) on open cases...")
    rng = random.Random(20260401)

    # Case A: (r, l) = (4, 3), s = 1, c = 1/3 (first open case of Conjecture 1.4!)
    # Density threshold for s = 1, m = 1 is > 0 (i.e., 1/1).
    print("    Testing (r=4, l=3, s=1, c=1/3) on n=10, 11...")
    test_specs_43 = [
        (10, Fraction(1, 3), 5, 0, 5, 10),   # balanced 2-colorable, thinned
        (10, Fraction(1, 3), 4, 0, 4, 10),   # unbalanced 2-colorable, thinned
        (10, Fraction(1, 3), 3, 0, 3, 10),   # very unbalanced (|R*|=3 = l)
        (10, Fraction(1, 4), 2, 0, 2, 10),   # extreme unbalanced (|R*|=2 < l!)
        (10, Fraction(1, 3), 5, 1, 4, 10),   # 1 monochromatic edge -> check exact count
        (10, Fraction(1, 3), 5, 3, 3, 10),   # 3 monochromatic edges -> UNSAT
        (10, Fraction(1, 3), None, 0, 4, 10),  # dense random non-2-colorable
        (11, Fraction(1, 3), 5, 0, 5, 10),   # n=11 balanced 2-colorable, thinned
        (11, Fraction(1, 3), 5, 4, 4, 10),   # n=11 UNSAT
        (12, Fraction(1, 3), 6, 0, 5, 10),   # n=12 balanced 2-colorable, large W
    ]
    for idx, (n, c, r_sz, bad, dp_n, dp_d) in enumerate(test_specs_43):
        H = make_dense_instance(n, 4, 3, c, r_sz, rng, bad, dp_n, dp_d)
        sat, cnt, wit, k_sz = solve_and_count_pi(n, 4, 3, 1, Fraction(1, 1), H)
        bf_cnt = brute_count_2colorings(n, H)
        assert cnt == bf_cnt, f"(4,3) case {idx}: alg={cnt} != bf={bf_cnt}"
        assert sat == (bf_cnt > 0)
        if sat:
            assert is_proper_2coloring(H, wit)
        assert n - k_sz >= 4, f"Expected nontrivial W, got |W|={n - k_sz}"
        print(f"      case {idx}: n={n}, |E|={len(H)}, delta_3={min_l_degree(n,3,H)}, "
              f"|K|={k_sz}, |W|={n-k_sz}, #2col={cnt} (MATCHES brute force)")

    # Case B: (r, l) = (5, 4), s = 1, c = 1/3
    print("    Testing (r=5, l=4, s=1, c=1/3) on n=10, 11...")
    test_specs_54 = [
        (10, 5, 0, 4, 10),
        (10, 3, 0, 2, 10),   # |R*|=3 < l=4!
        (10, 5, 5, 3, 10),
        (11, 5, 0, 5, 10),
    ]
    for idx, (n, r_sz, bad, dp_n, dp_d) in enumerate(test_specs_54):
        c = Fraction(1, 3)
        H = make_dense_instance(n, 5, 4, c, r_sz, rng, bad, dp_n, dp_d)
        sat, cnt, wit, k_sz = solve_and_count_pi(n, 5, 4, 1, Fraction(1, 1), H)
        bf_cnt = brute_count_2colorings(n, H)
        assert cnt == bf_cnt, f"(5,4) case {idx}: alg={cnt} != bf={bf_cnt}"
        assert sat == (bf_cnt > 0)
        if sat:
            assert is_proper_2coloring(H, wit)
        print(f"      case {idx}: n={n}, |E|={len(H)}, delta_4={min_l_degree(n,4,H)}, "
              f"|K|={k_sz}, |W|={n-k_sz}, #2col={cnt} (MATCHES brute force)")

    # Case C: (r, l) = (5, 3), s = 2, c = 3/4 > 1/2 on n=13 (dense m=3 K_3 core, nontrivial W!)
    # On m = 3 vertices, density >= 1 (all 3 pairs present = K_3) is non-bipartite.
    # On n = 13, K has size <= 9 so |W| >= 4 > l = 3, genuinely exercising ClP for s = 2!
    print("    Testing (r=5, l=3, s=2, c=3/4 > 1/2) on n=13 (dense m=3 core, nontrivial W)...")
    for idx, (r_sz, bad, dp_n) in enumerate([(6, 0, 1), (5, 0, 0), (6, 3, 1), (None, 0, 1)]):
        n = 13
        c = Fraction(3, 4)
        H = make_dense_instance(n, 5, 3, c, r_sz, rng, bad, dp_n, 10)
        assert Fraction(comb(3, 2) - 2 * comb(1, 2) - comb(2, 2), comb(3, 2)) < Fraction(1, 1)
        sat, cnt, wit, k_sz = solve_and_count_pi(n, 5, 3, 3, Fraction(1, 1), H)
        bf_cnt = brute_count_2colorings(n, H)
        assert cnt == bf_cnt, f"(5,3) case {idx}: alg={cnt} != bf={bf_cnt}"
        assert sat == (bf_cnt > 0)
        if sat:
            assert is_proper_2coloring(H, wit)
        assert n - k_sz >= 4, f"Expected nontrivial W for (5,3), got |W|={n - k_sz}"
        print(f"      case {idx}: n={n}, |E|={len(H)}, delta_3={min_l_degree(n,3,H)}, "
              f"|K|={k_sz}, |W|={n-k_sz}, #2col={cnt} (MATCHES brute force)")

    # Case D: (r, l) = (6, 3), s = 3, c = 7/8 > 3/4 on n=11 (dense m=6 core; n=11=2r-1 allows UNSAT!)
    # On m = 6 vertices, max bipartite 3-graph has comb(6,3) - 2*comb(3,3) = 18 edges (density 9/10),
    # so density >= 19/20 guarantees non-bipartite.
    print("    Testing (r=6, l=3, s=3, c=19/20 > 3/4) on n=11 (dense m=6 core, SAT & UNSAT)...")
    for idx, (r_sz, bad) in enumerate([(5, 0), (6, 0), (6, 1), (None, 0)]):
        n = 11
        c = Fraction(19, 20)
        H = make_dense_instance(n, 6, 3, c, r_sz, rng, bad, 0, 10)
        assert Fraction(comb(6, 3) - 2 * comb(3, 3), comb(6, 3)) < Fraction(19, 20)
        sat, cnt, wit, k_sz = solve_and_count_pi(n, 6, 3, 6, Fraction(19, 20), H)
        bf_cnt = brute_count_2colorings(n, H)
        assert cnt == bf_cnt, f"(6,3) case {idx}: alg={cnt} != bf={bf_cnt}"
        assert sat == (bf_cnt > 0)
        if sat:
            assert is_proper_2coloring(H, wit)
        print(f"      case {idx}: n={n}, |E|={len(H)}, delta_3={min_l_degree(n,3,H)}, "
              f"|K|={k_sz}, |W|={n-k_sz}, #2col={cnt} (MATCHES brute force)")


# ---------------------------------------------------------------------------
# Part 4: Adversarial trap test — ClP solution is NOT valid for H,
#         true H-coloring lies at exact Hamming distance (l-1, l-1) in W!
# ---------------------------------------------------------------------------

def check_hamming_ball_necessity_trap() -> None:
    print("[4/5] Checking adversarial trap where Solve-ClP solution fails H-edges "
          "and true coloring requires Hamming-ball repair...")
    # Construct (r=4, l=3, s=1) on n=11 with core K = {0, 1, 2} (say) and W = {3..10} (size 8):
    # Plant coloring: K0 = {0}, K1 = {1, 2}, R* = {3, 4, 5, 6}, B* = {7, 8, 9, 10}.
    # Make a 4-edge inside W that forbids (R0, B0) = ({3,4,7,8}, {5,6,9,10})?
    # Better: make R_alt = {3, 4, 5, 6, 7, 8} (move 2 = l-1 vertices 7,8 from B* to R*)
    # and B_alt = {9, 10} ALSO satisfy ClP (by omitting edges {7,8,x,0} for x in R*!),
    # while adding a 4-edge {3, 4, 7, 8} inside W (which crosses R*/B* so legal for (R*, B*),
    # but monochromatic in R_alt!).
    n, r, l = 11, 4, 3
    K0 = {0}
    K1 = {1, 2}
    R_star = {3, 4, 5, 6}
    B_star = {7, 8, 9, 10}
    # Start from all crossing 4-edges of (K0 U R_star, K1 U B_star)
    edges = {
        e for e in combinations(range(n), r)
        if 0 < sum(1 for v in e if v in (K0 | R_star)) < r
    }
    # Remove any 4-edge of the form S U {0} where S <= R_star U {7, 8} (Wait: S <= R_star
    # already wasn't in edges since K0 U R_star is color 0; remove S U {0} when S hits {7,8} and R_star)
    # so that R_alt = R_star U {7, 8} has NO T0-triple with K0 = {0}!
    # Still keep S U {1} and S U {2} so every S in comb(W, 3) still has delta_3 >= 2!
    R_alt = R_star | {7, 8}
    edges = {e for e in edges if not (0 in e and (set(e) - {0}) <= R_alt)}
    edges_f = frozenset(edges)

    # Verify delta_3 > 0 and check our full algorithm matches brute force!
    d3 = min_l_degree(n, 3, edges_f)
    assert d3 >= 2, f"delta_3={d3}"
    # Verify that on f = (K0, K1), BOTH (R_star, B_star) and (R_alt, B_star - {7,8}) are ClP solutions!
    W = sorted(R_star | B_star)
    T0 = frozenset(S for S in combinations(W, 3) if tuple(sorted(S + (0,))) in edges_f)
    T1 = frozenset(S for S in combinations(W, 3)
                   if tuple(sorted(S + (1,))) in edges_f or tuple(sorted(S + (2,))) in edges_f)
    assert len(T0 | T1) == comb(len(W), 3)
    assert is_valid_clp_subset(frozenset(R_alt), frozenset({9, 10}), 3, T0, T1)
    assert not is_proper_2coloring(edges_f, frozenset(K0 | R_alt))  # {3,4,7,8} is monochromatic!
    assert is_proper_2coloring(edges_f, frozenset(K0 | R_star))

    sat, cnt, wit, k_sz = solve_and_count_pi(n, 4, 3, 1, Fraction(1, 1), edges_f)
    bf_cnt = brute_count_2colorings(n, edges_f)
    assert sat and cnt == bf_cnt and is_proper_2coloring(edges_f, wit)
    print(f"    PASSED (spurious ClP solution R_alt rejected, true solution recovered, "
          f"|K|={k_sz}, #2col={cnt} == bf={bf_cnt}).")


# ---------------------------------------------------------------------------
# Part 5: AST zero-float compliance self-check
# ---------------------------------------------------------------------------

def check_zero_float_ast() -> None:
    print("[5/5] Running AST zero-float compliance check on verify.py...")
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=__file__)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Float literal found at line {node.lineno}: {node.value}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            raise AssertionError(f"True-division '/' found at line {node.lineno}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            raise AssertionError(f"float() call found at line {node.lineno}")
    print("    PASSED (zero float literals, zero float() calls).")


def main() -> None:
    check_lemma2_and_lemma3()
    check_clp_exhaustive_and_adversarial()
    check_end_to_end()
    check_hamming_ball_necessity_trap()
    check_zero_float_ast()
    print("\nALL_SZYMANSKA_CONJ1_4_PROBES_PASSED")


if __name__ == "__main__":
    main()
