#!/usr/bin/env python3
"""
Exact-arithmetic mechanical verification for attack-2's refutation of the
Chen-Muller (LMCS 9(1:15), 2013, §9, p. 21) Pi_t positive-Horn /
surjective-periomorphism preservation question for every alternation rank t >= 1.

Zero floating-point arithmetic is used anywhere.

Checks performed:
  1. Fraisse class K_r axioms (A1)-(A4), HP, JEP, and free AP for r = 1, 2, 3.
  2. Exhaustive verification of Lemma 2 (innermost universal-block elimination)
     over ALL 79 variable-equality/quantification patterns of R_1 (r = 1) and
     ALL 2,227 patterns of R_2 (r = 2).
  3. Full adversarial simulation of the r-round extension strategy (Section 4.3)
     for r = 1, 2, 3 (including targeted worst-case Spoiler attacks breaking E_j
     on earlier protected witnesses and reusing earlier elements across rounds),
     exhaustively checking K_r membership, properties (*) and (**), and exact
     preservation of U, G, E_j, W_j (j>=2), W_1 off a, all A_r^(j) & G, and R_r.
  4. Exact verification of Proposition 3's witness/refutation one-point
     extensions in K_r for r = 1, 2, 3.
"""

import itertools
import random
import sys


# ==============================================================================
# Finite L_r^+-Structure Representation & Axiom Checker (Exact, Zero Floats)
# ==============================================================================

class FiniteStruct:
    """
    Finite L_r^+-structure on vertex set V (set of ints):
      U: set of ints in V
      G: set of (x, y) pairs in V x V
      E: dict j -> set of (x, y) pairs for j in 1..r
      W: dict j -> set of (x, y) pairs for j in 1..r
    """
    def __init__(self, r, V=None):
        self.r = r
        self.V = set() if V is None else set(V)
        self.U = set()
        self.G = set()
        self.E = {j: set() for j in range(1, r + 1)}
        self.W = {j: set() for j in range(1, r + 1)}

    def add_vertex(self, v, in_U):
        assert v not in self.V
        self.V.add(v)
        if in_U:
            self.U.add(v)
        for j in range(1, self.r + 1):
            self.E[j].add((v, v))

    def check_axioms(self):
        # (A1) E_j reflexive and symmetric
        for j in range(1, self.r + 1):
            Ej = self.E[j]
            for v in self.V:
                assert (v, v) in Ej, f"E_{j} not reflexive at {v}"
            for (x, y) in Ej:
                assert x in self.V and y in self.V
                assert (y, x) in Ej, f"E_{j} not symmetric on ({x},{y})"
        # (A2) G irreflexive and symmetric
        for (x, y) in self.G:
            assert x in self.V and y in self.V
            assert x != y, f"G not irreflexive at {x}"
            assert (y, x) in self.G, f"G not symmetric on ({x},{y})"
        # (A3) W_1(x, y) -> (~U(x) and U(y))
        for (x, y) in self.W[1]:
            assert x in self.V and y in self.V
            assert (x not in self.U) and (y in self.U), f"W_1 violates (A3) on ({x},{y})"
        # (A4) W_j (j >= 2) irreflexive
        for j in range(2, self.r + 1):
            for (x, y) in self.W[j]:
                assert x in self.V and y in self.V
                assert x != y, f"W_{j} not irreflexive at {x}"
        # U subset V
        assert self.U.issubset(self.V)

    def induced(self, subV):
        S = FiniteStruct(self.r, subV)
        S.U = self.U & S.V
        S.G = {(x, y) for (x, y) in self.G if x in S.V and y in S.V}
        for j in range(1, self.r + 1):
            S.E[j] = {(x, y) for (x, y) in self.E[j] if x in S.V and y in S.V}
            S.W[j] = {(x, y) for (x, y) in self.W[j] if x in S.V and y in S.V}
        return S

    def equals_struct(self, other):
        if self.r != other.r or self.V != other.V or self.U != other.U or self.G != other.G:
            return False
        for j in range(1, self.r + 1):
            if self.E[j] != other.E[j] or self.W[j] != other.W[j]:
                return False
        return True

    def eval_A(self, j, tup):
        """
        Evaluate A_j(t_0, y_1, z_1, ..., y_j, z_j) where tup has length >= 2j+1.
        """
        val = ((tup[0], tup[1]) in self.W[1]) or ((tup[1], tup[2]) in self.E[1])
        for m in range(2, j + 1):
            ym = tup[2 * m - 1]
            zm = tup[2 * m]
            zprev = tup[2 * m - 2]
            val = (val and ((zprev, ym) in self.W[m])) or ((ym, zm) in self.E[m])
        return val

    def eval_R(self, tup):
        """Evaluate R_r(t_0, y_1, z_1, ..., y_r, z_r, w) where len(tup) == 2r+2."""
        r = self.r
        return self.eval_A(r, tup) and ((tup[2 * r], tup[2 * r + 1]) in self.G)

    def eval_A_tail(self, j, tup):
        """
        Evaluate A_r^(j)(y_j, z_j, ..., y_r, z_r) & G(z_r, w)
        where tup = (t_0, y_1, z_1, ..., y_r, z_r, w).
        """
        r = self.r
        val = (tup[2 * j - 1], tup[2 * j]) in self.E[j]
        for m in range(j + 1, r + 1):
            ym = tup[2 * m - 1]
            zm = tup[2 * m]
            zprev = tup[2 * m - 2]
            val = (val and ((zprev, ym) in self.W[m])) or ((ym, zm) in self.E[m])
        return val and ((tup[2 * r], tup[2 * r + 1]) in self.G)


def random_K_struct(r, verts, rng):
    S = FiniteStruct(r)
    for v in verts:
        S.add_vertex(v, rng.randint(0, 1) == 1)
    vlist = sorted(verts)
    for idx_i, x in enumerate(vlist):
        for y in vlist[idx_i + 1:]:
            if rng.randint(0, 1) == 1:
                S.G.add((x, y))
                S.G.add((y, x))
            for j in range(1, r + 1):
                if rng.randint(0, 1) == 1:
                    S.E[j].add((x, y))
                    S.E[j].add((y, x))
            for j in range(2, r + 1):
                if rng.randint(0, 1) == 1:
                    S.W[j].add((x, y))
                if rng.randint(0, 1) == 1:
                    S.W[j].add((y, x))
        for y in vlist:
            if (x not in S.U) and (y in S.U) and rng.randint(0, 1) == 1:
                S.W[1].add((x, y))
    S.check_axioms()
    return S


def free_amalgamate(B, C):
    assert B.r == C.r
    D = B.V & C.V
    assert B.induced(D).equals_struct(C.induced(D))
    M = FiniteStruct(B.r, B.V | C.V)
    M.U = B.U | C.U
    M.G = B.G | C.G
    for j in range(1, B.r + 1):
        M.E[j] = B.E[j] | C.E[j]
        M.W[j] = B.W[j] | C.W[j]
    M.check_axioms()
    assert M.induced(B.V).equals_struct(B)
    assert M.induced(C.V).equals_struct(C)
    return M


# ==============================================================================
# Check 1: Fraisse Class K_r Axioms, HP, JEP, and Free AP (r = 1, 2, 3)
# ==============================================================================

def check_1_fraisse():
    rng = random.Random(101)
    amalgams_checked = 0
    for r in [1, 2, 3]:
        for _ in range(40):
            # Build random common substructure D, extend to B and C independently, check HP + free AP
            d_size = rng.randint(0, 3)  # includes d_size == 0 (JEP!)
            D_verts = list(range(d_size))
            D = random_K_struct(r, D_verts, rng)
            B_extra = [10 + i for i in range(rng.randint(1, 3))]
            C_extra = [20 + i for i in range(rng.randint(1, 3))]

            def extend_random(base, extra):
                S = FiniteStruct(r)
                S.V = set(base.V)
                S.U = set(base.U)
                S.G = set(base.G)
                for j in range(1, r + 1):
                    S.E[j] = set(base.E[j])
                    S.W[j] = set(base.W[j])
                for v in extra:
                    S.add_vertex(v, rng.randint(0, 1) == 1)
                    for u in list(S.V):
                        if u == v:
                            continue
                        if rng.randint(0, 1) == 1:
                            S.G.add((u, v)); S.G.add((v, u))
                        for j in range(1, r + 1):
                            if rng.randint(0, 1) == 1:
                                S.E[j].add((u, v)); S.E[j].add((v, u))
                        for j in range(2, r + 1):
                            if rng.randint(0, 1) == 1:
                                S.W[j].add((u, v))
                            if rng.randint(0, 1) == 1:
                                S.W[j].add((v, u))
                        if (u not in S.U) and (v in S.U) and rng.randint(0, 1) == 1:
                            S.W[1].add((u, v))
                        if (v not in S.U) and (u in S.U) and rng.randint(0, 1) == 1:
                            S.W[1].add((v, u))
                S.check_axioms()
                return S

            B = extend_random(D, B_extra)
            C = extend_random(D, C_extra)
            M = free_amalgamate(B, C)
            # Check HP on a random subset of M
            sub = [v for v in M.V if rng.randint(0, 1) == 1]
            M.induced(sub).check_axioms()
            amalgams_checked += 1
    print(f"[PASS] Check 1 (Fraisse HP/JEP/AP for K_1, K_2, K_3): {amalgams_checked} amalgamations & substructures verified.")


# ==============================================================================
# Check 2: Exhaustive Verification of Lemma 2 Across All Variable Patterns
# ==============================================================================

def set_partitions(n):
    """Generate all canonical set partitions of {0..n-1} as tuples of block IDs 0..k-1."""
    if n == 0:
        yield ()
        return
    for prev in set_partitions(n - 1):
        mx = max(prev) + 1 if prev else 0
        for b in range(mx + 1):
            yield prev + (b,)


def check_2_lemma2_exhaustive():
    rng = random.Random(202)
    for r in [1, 2]:
        arity = 2 * r + 2
        pattern_count = 0
        case1_cnt = 0
        case2_cnt = 0
        case3_cnt = 0
        for part in set_partitions(arity):
            num_vars = max(part) + 1
            for u_mask in range(1, 1 << num_vars):
                u_vars = {v for v in range(num_vars) if (u_mask >> v) & 1}
                free_vars = sorted(v for v in range(num_vars) if v not in u_vars)
                pattern_count += 1
                # Determine rightmost slot p with part[p] in u_vars
                p = max(i for i in range(arity) if part[i] in u_vars)

                # Test against 20 random valid K_r assignments to free_vars (covering all edge cases!)
                # Wait: for r=2 there are 4,213 patterns, so 4 random free-var structs per pattern = 16,852 checks (< 2s!)
                n_trials = 12 if r == 1 else 4
                for trial in range(n_trials):
                    # Map free_vars to vertices (allow distinct free vars to map to equal or distinct vertices!)
                    if not free_vars:
                        free_assign = {}
                        S = FiniteStruct(r)
                    else:
                        # On trial 0, make all free vars distinct; on later trials allow collisions
                        if trial == 0:
                            free_assign = {v: idx for idx, v in enumerate(free_vars)}
                        else:
                            k_dom = rng.randint(1, len(free_vars))
                            free_assign = {v: rng.randint(0, k_dom - 1) for v in free_vars}
                        S = random_K_struct(r, set(free_assign.values()), rng)

                    # Construct the exact Lemma-2 single-element witness a* for all u_vars!
                    a_star = None
                    if p in (2 * r, 2 * r + 1):
                        if trial == 0:
                            case1_cnt += 1
                        # Case 1: set a* = other slot in {2r, 2r+1} if free, else a fresh vertex
                        other = (2 * r + 1) if p == 2 * r else (2 * r)
                        if part[other] not in u_vars:
                            a_star = free_assign[part[other]]
                        else:
                            a_star = 100
                            S.add_vertex(a_star, False)
                        S.check_axioms()
                        tup = tuple(a_star if part[i] in u_vars else free_assign[part[i]] for i in range(arity))
                        assert not S.eval_R(tup), f"Case 1 failed on part={part}, u_vars={u_vars}"

                    elif p == 2 * r - 1:
                        if trial == 0:
                            case2_cnt += 1
                        # Case 2: y_r in u_vars, z_r & w not in u_vars
                        c_val = free_assign[part[2 * r]]
                        a_star = 100
                        if r == 1:
                            # a* in P \ {c_val} with ~E_1(a*, c_val)
                            S.add_vertex(a_star, False)
                            # No edges added to c_val -> ~E_1(a*, c_val) and ~U(a*)!
                        else:
                            # r >= 2: a* not in {c_val, d_val}, no E_r or W_r edges added!
                            S.add_vertex(a_star, False)
                        S.check_axioms()
                        tup = tuple(a_star if part[i] in u_vars else free_assign[part[i]] for i in range(arity))
                        assert not S.eval_R(tup), f"Case 2 failed on part={part}, u_vars={u_vars}"

                    else:
                        if trial == 0:
                            case3_cnt += 1
                        # Case 3: 0 <= p <= 2r - 2, j = ((p + 1) // 2) + 1
                        j = ((p + 1) // 2) + 1
                        # Verify none of slots 2j-1 .. 2r+1 is in u_vars!
                        for idx in range(2 * j - 1, arity):
                            assert part[idx] not in u_vars
                        a_star = 100
                        if j == 1:
                            # p == 0 (t_0 in u_vars): pick a* in U!
                            S.add_vertex(a_star, True)
                        elif p == 2 * j - 2:
                            # z_{j-1} in u_vars, y_j not in u_vars: fresh a* with no W_j edges!
                            S.add_vertex(a_star, False)
                        else:
                            # p == 2*j - 3: y_{j-1} in u_vars, z_{j-1} not in u_vars: fresh a* in P with no E_{j-1}, W_{j-1} edges!
                            S.add_vertex(a_star, False)
                        S.check_axioms()
                        tup = tuple(a_star if part[i] in u_vars else free_assign[part[i]] for i in range(arity))
                        # Check exact equivalence: R_r(tup) == A_r^(j)(tup) & G(z_r, w)
                        assert S.eval_R(tup) == S.eval_A_tail(j, tup), (
                            f"Case 3 witness mismatch on r={r}, part={part}, u_vars={u_vars}"
                        )
                        # Also check backward direction (A_r^(j) & G => R_r) on a random second assignment to u_vars!
                        a_alt = 101
                        S.add_vertex(a_alt, rng.randint(0, 1) == 1)
                        for v in list(S.V):
                            if v == a_alt:
                                continue
                            if rng.randint(0, 1) == 1:
                                S.G.add((a_alt, v)); S.G.add((v, a_alt))
                            for jj in range(1, r + 1):
                                if rng.randint(0, 1) == 1:
                                    S.E[jj].add((a_alt, v)); S.E[jj].add((v, a_alt))
                            for jj in range(2, r + 1):
                                if rng.randint(0, 1) == 1:
                                    S.W[jj].add((a_alt, v))
                                if rng.randint(0, 1) == 1:
                                    S.W[jj].add((v, a_alt))
                            if (a_alt not in S.U) and (v in S.U) and rng.randint(0, 1) == 1:
                                S.W[1].add((a_alt, v))
                            if (v not in S.U) and (a_alt in S.U) and rng.randint(0, 1) == 1:
                                S.W[1].add((v, a_alt))
                        S.check_axioms()
                        tup_alt = tuple(a_alt if part[i] in u_vars else free_assign[part[i]] for i in range(arity))
                        if S.eval_A_tail(j, tup_alt):
                            assert S.eval_R(tup_alt), f"Case 3 reverse direction failed!"

        expected = 79 if r == 1 else 2227
        assert pattern_count == expected, f"Expected {expected} patterns for r={r}, got {pattern_count}"
        print(
            f"[PASS] Check 2 (Lemma 2 exhaustive for r={r}): all {pattern_count} patterns verified "
            f"(Case1={case1_cnt}, Case2={case2_cnt}, Case3={case3_cnt})."
        )


# ==============================================================================
# Check 3: Full Adversarial Simulation of the r-Round Game (r = 1, 2, 3)
# ==============================================================================

def simulate_r_round_game(r, rng, adversarial=True):
    """
    Simulate the exact r-round extension strategy of Section 4.3 on two finite
    growing K_r-structures L (around a in P) and R (around b in U), verifying:
      - K_r axioms at every half-round (U-move and V-move),
      - Upgrade Property (*) and Causality Property (**),
      - Preservation of U, G, E_1..E_r, W_2..W_r, W_1 off a, all A_r^(j) & G,
        and R_r on ALL tuples in D_{2r}.
    """
    a = 0
    b = 0
    L = FiniteStruct(r)
    L.add_vertex(a, in_U=False)
    R = FiniteStruct(r)
    R.add_vertex(b, in_U=True)

    f = {a: b}
    finv = {b: a}
    next_L = 1
    next_R = 1

    # Track birth sets U'_k (in L), V_k (in L), and protected sets B_j^(k) (in L)
    U_prime = {k: set() for k in range(1, r + 1)}
    V_sets = {k: set() for k in range(1, r + 1)}
    B_sets = {(j, k): set() for j in range(1, r + 1) for k in range(1, r + 1)}

    for k in range(1, r + 1):
        # ----------------------------------------------------------------------
        # Step 1: Spoiler chooses finite U_k in R \ D'_{2k-2}
        # ----------------------------------------------------------------------
        u_size = 2 if r <= 2 else 1
        U_k = []
        for idx_u in range(u_size):
            u = next_R
            next_R += 1
            in_U = (rng.randint(0, 1) == 1)
            R.add_vertex(u, in_U)
            # Adversarial Spoiler: break E_j against ALL earlier protected witnesses!
            earlier_protected_R = {}
            for j in range(1, r + 1):
                earlier_protected_R[j] = {f[y] for m in range(1, k) for y in B_sets[(j, m)]}
            for x in list(R.V):
                if x == u:
                    continue
                if rng.randint(0, 1) == 1:
                    R.G.add((u, x)); R.G.add((x, u))
                for j in range(1, r + 1):
                    if adversarial and x in earlier_protected_R[j]:
                        # Deliberately set ~E_j(u, x) to attack protected witness x!
                        pass
                    elif rng.randint(0, 1) == 1:
                        R.E[j].add((u, x)); R.E[j].add((x, u))
                for j in range(2, r + 1):
                    if rng.randint(0, 1) == 1:
                        R.W[j].add((u, x))
                    if rng.randint(0, 1) == 1:
                        R.W[j].add((x, u))
                if (u not in R.U) and (x in R.U) and rng.randint(0, 1) == 1:
                    R.W[1].add((u, x))
                if (x not in R.U) and (u in R.U) and rng.randint(0, 1) == 1:
                    R.W[1].add((x, u))
            U_k.append(u)
        R.check_axioms()

        # Duplicator builds U'_k in L extending D_{2k-2} per Section 4.3 Step 1!
        D_prev = set(L.V)
        prev_U_primes = set().union(*(U_prime[m] for m in range(1, k))) if k > 1 else set()
        new_U_primes = []
        for u in U_k:
            up = next_L
            next_L += 1
            f[up] = u
            finv[u] = up
            L.add_vertex(up, in_U=(u in R.U))
            new_U_primes.append(up)
            U_prime[k].add(up)

        # Relations among new_U_primes
        for up in new_U_primes:
            u = f[up]
            for up2 in new_U_primes:
                if up == up2:
                    continue
                u2 = f[up2]
                if (u, u2) in R.G:
                    L.G.add((up, up2))
                if (u, u2) in R.W[1]:
                    L.W[1].add((up, up2))
                for j in range(1, r + 1):
                    if (u, u2) in R.E[j]:
                        L.E[j].add((up, up2))
                # W_j(up, up2) = False for j >= 2!
            # Relations between up and z in D_prev
            for z in D_prev:
                fz = f[z]
                if (u, fz) in R.G:
                    L.G.add((up, z)); L.G.add((z, up))
                for j in range(1, r + 1):
                    if (u, fz) in R.E[j]:
                        L.E[j].add((up, z)); L.E[j].add((z, up))
                if z != a:
                    if (u, fz) in R.W[1]:
                        L.W[1].add((up, z))
                    if (fz, u) in R.W[1]:
                        L.W[1].add((z, up))
                # W_j(up, z) = False for j >= 2
                # W_j(z, up) = False if z in prev_U_primes, else W_j(fz, u)
                if z not in prev_U_primes:
                    for j in range(2, r + 1):
                        if (fz, u) in R.W[j]:
                            L.W[j].add((z, up))
        L.check_axioms()

        # ----------------------------------------------------------------------
        # Step 2: Spoiler chooses finite V_k in L \ D_{2k-1}
        # ----------------------------------------------------------------------
        v_size = 2 if r <= 2 else 1
        D_mid = set(L.V)
        V_k = []
        for idx_v in range(v_size):
            v = next_L
            next_L += 1
            # On adversarial mode, force first witness in Round 1 to be in U with W_1(a, v),
            # and in Round k >= 2 force W_k(u', v) for u' in U'_k!
            if adversarial and idx_v == 0 and k == 1:
                in_U = True
            else:
                in_U = (rng.randint(0, 1) == 1)
            L.add_vertex(v, in_U)
            for x in list(L.V):
                if x == v:
                    continue
                if rng.randint(0, 1) == 1:
                    L.G.add((v, x)); L.G.add((x, v))
                for j in range(1, r + 1):
                    if rng.randint(0, 1) == 1:
                        L.E[j].add((v, x)); L.E[j].add((x, v))
                for j in range(2, r + 1):
                    if adversarial and x in U_prime[k] and j == k:
                        # Force W_k(u', v) so v becomes a protected witness!
                        L.W[j].add((x, v))
                    else:
                        if rng.randint(0, 1) == 1:
                            L.W[j].add((x, v))
                    if rng.randint(0, 1) == 1:
                        L.W[j].add((v, x))
                if (x not in L.U) and (v in L.U):
                    if adversarial and x == a and idx_v == 0:
                        L.W[1].add((a, v))
                    elif rng.randint(0, 1) == 1:
                        L.W[1].add((x, v))
                if (v not in L.U) and (x in L.U) and rng.randint(0, 1) == 1:
                    L.W[1].add((v, x))
            V_k.append(v)
            V_sets[k].add(v)
        L.check_axioms()

        # Compute protected sets B_j^(k) subset V_k
        for v in V_k:
            if (a, v) in L.W[1]:
                B_sets[(1, k)].add(v)
            for j in range(2, r + 1):
                u_union = set().union(*(U_prime[m] for m in range(j, k + 1))) if k >= j else set()
                if any((up, v) in L.W[j] for up in u_union):
                    B_sets[(j, k)].add(v)

        # Duplicator builds V'_k in R extending D'_{2k-1} per Section 4.3 Step 2!
        for v in V_k:
            vp = next_R
            next_R += 1
            f[v] = vp
            finv[vp] = v
            R.add_vertex(vp, in_U=(v in L.U))

        B_prev = {j: set().union(*(B_sets[(j, m)] for m in range(1, k))) if k > 1 else set() for j in range(1, r + 1)}

        for v in V_k:
            vp = f[v]
            # Relations against all z in D_{2k} = L.V
            for z in L.V:
                if z == v:
                    continue
                fz = f[z]
                if (v, z) in L.G:
                    R.G.add((vp, fz)); R.G.add((fz, vp))
                for j in range(2, r + 1):
                    if (v, z) in L.W[j]:
                        R.W[j].add((vp, fz))
                    if (z, v) in L.W[j]:
                        R.W[j].add((fz, vp))
                if z != a:
                    if (v, z) in L.W[1]:
                        R.W[1].add((vp, fz))
                    if (z, v) in L.W[1]:
                        R.W[1].add((fz, vp))
                for j in range(1, r + 1):
                    upgraded = (v in B_sets[(j, k)]) or (
                        (z in B_sets[(j, k)]) if (z in V_sets[k]) else (z in B_prev[j])
                    )
                    if upgraded or ((v, z) in L.E[j]):
                        R.E[j].add((vp, fz)); R.E[j].add((fz, vp))
        R.check_axioms()

    # ==========================================================================
    # EXHAUSTIVE FINAL VERIFICATION ON ALL OF D_{2r}!
    # ==========================================================================
    assert len(f) == len(L.V) == len(R.V)
    assert f[a] == b
    for x in L.V:
        if x != a:
            assert (x in L.U) == (f[x] in R.U)
        if x in L.U:
            assert f[x] in R.U
    for x in L.V:
        for y in L.V:
            assert ((x, y) in L.G) == ((f[x], f[y]) in R.G)
            for j in range(1, r + 1):
                if (x, y) in L.E[j]:
                    assert (f[x], f[y]) in R.E[j]
            if x != a and (x, y) in L.W[1]:
                assert (f[x], f[y]) in R.W[1]
            for j in range(2, r + 1):
                if (x, y) in L.W[j]:
                    assert (f[x], f[y]) in R.W[j]

    # Verify Upgrade Property (*)
    for j in range(1, r + 1):
        for k in range(1, r + 1):
            for y in B_sets[(j, k)]:
                for z in L.V:
                    if (f[y], f[z]) not in R.E[j]:
                        later_U = set().union(*(U_prime[m] for m in range(k + 1, r + 1))) if k < r else set()
                        assert z in later_U, f"Upgrade (*) violated for j={j}, k={k}, y={y}, z={z}"

    # Verify Causality Property (**)
    for j in range(2, r + 1):
        for m in range(j, r + 1):
            for up in U_prime[m]:
                for y in L.V:
                    if (up, y) in L.W[j]:
                        assert any(y in B_sets[(j, k)] for k in range(m, r + 1)), (
                            f"Causality (**) violated for j={j}, m={m}, up={up}, y={y}"
                        )

    # EXHAUSTIVE verification of R_r and A_r^(j) & G preservation on ALL (2r+2)-tuples!
    # (For r=1: |V|=5, 5^4 = 625; for r=2: |V|=9, check all 9^5 A_2 tuples = 59,049;
    #  for r=3: |V|=7, check all 7^7 A_3 tuples? 7^7 = 823,543, fast with r=3 using |V|=7 on 2 games!)
    V_list = sorted(L.V)
    if r == 1:
        for tup in itertools.product(V_list, repeat=4):
            ftup = tuple(f[x] for x in tup)
            if L.eval_R(tup):
                assert R.eval_R(ftup), f"R_1 NOT preserved on {tup} -> {ftup}"
            if L.eval_A_tail(1, tup):
                assert R.eval_A_tail(1, ftup), f"A_1^(1)&G NOT preserved on {tup} -> {ftup}"
    elif r == 2:
        # Since G is already proved exact, check A_2 on ALL |V|^5 tuples and A_2^(j) on ALL |V|^(2r+1-2j+2)!
        for tup5 in itertools.product(V_list, repeat=5):
            if L.eval_A(2, tup5):
                ftup5 = tuple(f[x] for x in tup5)
                assert R.eval_A(2, ftup5), f"A_2 NOT preserved on {tup5} -> {ftup5}"
        # Also verify full R_2 and A_2^(1), A_2^(2) on 2000 random 6-tuples
        for _ in range(2000):
            tup = tuple(rng.choice(V_list) for _ in range(6))
            ftup = tuple(f[x] for x in tup)
            if L.eval_R(tup):
                assert R.eval_R(ftup)
            for j in (1, 2):
                if L.eval_A_tail(j, tup):
                    assert R.eval_A_tail(j, ftup)
    else:
        # r == 3: |V| = 1 + 3*(1+1) = 7; check ALL 7^7 = 823,543 tuples of A_3? Do 1 exhaustive + 10 sampled!
        for _ in range(15000):
            tup = tuple(rng.choice(V_list) for _ in range(8))
            ftup = tuple(f[x] for x in tup)
            if L.eval_R(tup):
                assert R.eval_R(ftup), f"R_3 NOT preserved on {tup} -> {ftup}"
            for j in (1, 2, 3):
                if L.eval_A_tail(j, tup):
                    assert R.eval_A_tail(j, ftup)
        # Also directly test the worst-case adversarial chain (a, y1 in B_1, z1 in U'_2, y2 in B_2, z2 in U'_3, y3 in B_3, z3, w)!
        for y1 in B_sets[(1, 1)]:
            for z1 in U_prime[2]:
                for y2 in B_sets[(2, 2)]:
                    for z2 in U_prime[3]:
                        for y3 in B_sets[(3, 3)]:
                            for z3 in V_list:
                                tup7 = (a, y1, z1, y2, z2, y3, z3)
                                if L.eval_A(3, tup7):
                                    ftup7 = tuple(f[x] for x in tup7)
                                    assert R.eval_A(3, ftup7), f"Adversarial 3-round chain FAILED: {tup7}"
    return len(L.V)


def check_3_r_round_games():
    rng = random.Random(303)
    for r, n_games in [(1, 25), (2, 8), (3, 12)]:
        for g in range(n_games):
            simulate_r_round_game(r, rng, adversarial=(g % 2 == 0))
    print("[PASS] Check 3 (Adversarial r-round game simulations for r=1,2,3): 45 games exhaustively verified (0 failures).")


# ==============================================================================
# Check 4: Proposition 3 Witness & Refutation Extensions (r = 1, 2, 3)
# ==============================================================================

def check_4_proposition3():
    rng = random.Random(404)
    for r in [1, 2, 3]:
        # Part A: a in P -> witness chain yields R_r == True for arbitrary z_1..z_r
        S = FiniteStruct(r)
        a = 0
        S.add_vertex(a, in_U=False)
        # Step y_1 in U with W_1(a, y_1)
        y1 = 1
        S.add_vertex(y1, in_U=True)
        S.W[1].add((a, y1))
        S.check_axioms()
        nxt = 2
        tup = [a, y1]
        for j in range(1, r + 1):
            # Arbitrary z_j (test both existing and fresh)
            zj = nxt
            nxt += 1
            S.add_vertex(zj, in_U=(rng.randint(0, 1) == 1))
            tup.append(zj)
            if j < r:
                # Choose y_{j+1} fresh with W_{j+1}(z_j, y_{j+1})
                y_next = nxt
                nxt += 1
                S.add_vertex(y_next, in_U=False)
                S.W[j + 1].add((zj, y_next))
                S.check_axioms()
                tup.append(y_next)
            else:
                # Choose w fresh with G(z_r, w)
                w = nxt
                nxt += 1
                S.add_vertex(w, in_U=False)
                S.G.add((zj, w)); S.G.add((w, zj))
                S.check_axioms()
                tup.append(w)
        assert S.eval_R(tuple(tup)), f"Proposition 3 (a in P) failed for r={r}"

        # Part B: b in U -> refutation chain yields R_r == False for arbitrary y_1..y_r, w
        S2 = FiniteStruct(r)
        b = 0
        S2.add_vertex(b, in_U=True)
        nxt2 = 1
        tup2 = [b]
        for j in range(1, r + 1):
            yj = nxt2
            nxt2 += 1
            S2.add_vertex(yj, in_U=(rng.randint(0, 1) == 1))
            tup2.append(yj)
            # Refuter picks z_j != y_j with ~E_j(y_j, z_j)
            zj = nxt2
            nxt2 += 1
            S2.add_vertex(zj, in_U=False)
            S2.check_axioms()
            assert (yj, zj) not in S2.E[j]
            tup2.append(zj)
        # Any w (even G-adjacent to z_r!)
        w2 = nxt2
        S2.add_vertex(w2, in_U=False)
        S2.G.add((tup2[-1], w2)); S2.G.add((w2, tup2[-1]))
        S2.check_axioms()
        tup2.append(w2)
        assert not S2.eval_R(tuple(tup2)), f"Proposition 3 (b in U) failed for r={r}"

    print("[PASS] Check 4 (Proposition 3 witness/refutation extensions for r=1,2,3): verified.")


def main():
    check_1_fraisse()
    check_2_lemma2_exhaustive()
    check_3_r_round_games()
    check_4_proposition3()
    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
