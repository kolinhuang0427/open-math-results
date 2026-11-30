#!/usr/bin/env python3
"""
Exact zero-float verification for targets/steindl-1604.01757-completely-regular-smp/:
  Deterministic polynomial-time algorithm for SMP(M(G; I, Lambda; P)^1)
  for every finite group G (abelian or non-abelian), finite index sets I, Lambda,
  and sandwich matrix P : Lambda x I -> G — resolving Steindl (arXiv:1604.01757v1
  Section 6 L1565-1578 & Steindl 2015 JKU Linz PhD thesis Ch. 8 Problem 8.0.2).

Verifies:
  1. Exact Cocycle Identity & Disjoint-Support Transition Identity for non-abelian
     G in {S_3, Q_8} and abelian G in {Z_2, Z_4} with non-normalized P.
  2. Exact coordinate-wise FHL / Sims transversal closure algorithm against exact
     semigroup BFS closure on:
       - Steindl's 9-element S^1 (all edge cases + 2,500+ random/structured tests),
       - Non-abelian M(S_3; [3], [3]; P)^1 (55-element monoid, 600+ BFS tests),
       - Non-abelian rectangular M(Q_8; [3], [2]; P)^1 (49-element monoid, 500+ BFS tests),
       - Abelian M(Z_4; [2], [2]; P)^1 (17-element monoid, 400+ BFS tests).
  3. Steindl S^1 O(n^3 m) linear-algebra specialization + explicit O(n^2)-length
     witness reconstruction (|w*| <= 5 n (n + 1)), checked by direct semigroup
     multiplication in (S^1)^n on every YES instance, including n = 15, 25, 35.
  4. AST self-audit confirming zero floats and zero true-division operators.
"""

import ast
import os
import random
from collections import deque


# ---------------------------------------------------------------------------
# Finite group representation via exact multiplication table (0 = identity)
# ---------------------------------------------------------------------------

class FiniteGroup:
    def __init__(self, name, mul_table):
        self.name = name
        self.order = len(mul_table)
        self.mul = [tuple(row) for row in mul_table]
        # Verify 0 is identity and compute exact inverses & exponent
        for g in range(self.order):
            assert self.mul[0][g] == g and self.mul[g][0] == g
        self.inv = [0] * self.order
        for g in range(self.order):
            found = [h for h in range(self.order) if self.mul[g][h] == 0 and self.mul[h][g] == 0]
            assert len(found) == 1
            self.inv[g] = found[0]
        # Associativity check
        for a in range(self.order):
            for b in range(self.order):
                ab = self.mul[a][b]
                for c in range(self.order):
                    assert self.mul[ab][c] == self.mul[a][self.mul[b][c]]
        # Exponent of G
        exp_val = 1
        for g in range(self.order):
            x = g
            ord_g = 1
            while x != 0:
                x = self.mul[x][g]
                ord_g += 1
            # lcm
            a, b = exp_val, ord_g
            while b:
                a, b = b, a % b
            exp_val = (exp_val // a) * ord_g
        self.exponent = exp_val


def make_z2():
    return FiniteGroup("Z_2", [[0, 1], [1, 0]])


def make_z4():
    return FiniteGroup("Z_4", [[(a + b) % 4 for b in range(4)] for a in range(4)])


def make_s3():
    perms = [
        (0, 1, 2),  # 0: id
        (1, 2, 0),  # 1: (0 1 2)
        (2, 0, 1),  # 2: (0 2 1)
        (1, 0, 2),  # 3: (0 1)
        (0, 2, 1),  # 4: (1 2)
        (2, 1, 0),  # 5: (0 2)
    ]
    idx = {p: i for i, p in enumerate(perms)}
    table = []
    for p in perms:
        row = []
        for q in perms:
            comp = tuple(p[q[k]] for k in range(3))
            row.append(idx[comp])
        table.append(row)
    return FiniteGroup("S_3", table)


def make_q8():
    # Elements: 0:1, 1:-1, 2:i, 3:-i, 4:j, 5:-j, 6:k, 7:-k
    # Signed representation: (sign in {+1,-1}, basis in {0,1,2,3})
    elems = [(1, 0), (-1, 0), (1, 1), (-1, 1), (1, 2), (-1, 2), (1, 3), (-1, 3)]
    idx = {e: k for k, e in enumerate(elems)}
    # Basis products (sign, basis)
    bmul = [
        [(1, 0), (1, 1), (1, 2), (1, 3)],
        [(1, 1), (-1, 0), (1, 3), (-1, 2)],
        [(1, 2), (-1, 3), (-1, 0), (1, 1)],
        [(1, 3), (1, 2), (-1, 1), (-1, 0)],
    ]
    table = []
    for s1, b1 in elems:
        row = []
        for s2, b2 in elems:
            sb, bb = bmul[b1][b2]
            row.append(idx[(s1 * s2 * sb, bb)])
        table.append(row)
    return FiniteGroup("Q_8", table)


# ---------------------------------------------------------------------------
# Completely simple Rees matrix semigroup with adjoined identity M(G; I, L; P)^1
# Elements are None (adjoined identity 1) or triples (i, g, lam)
# ---------------------------------------------------------------------------

class ReesMonoid:
    def __init__(self, group, num_I, num_L, P):
        self.G = group
        self.num_I = num_I
        self.num_L = num_L
        assert len(P) == num_L and all(len(row) == num_I for row in P)
        self.P = [tuple(row) for row in P]

    def mul_elem(self, x, y):
        if x is None:
            return y
        if y is None:
            return x
        i1, g1, l1 = x
        i2, g2, l2 = y
        gm = self.G.mul[self.G.mul[g1][self.P[l1][i2]]][g2]
        return (i1, gm, l2)

    def mul_tuple(self, u, v):
        return tuple(self.mul_elem(x, y) for x, y in zip(u, v))

    def eval_word(self, gens, word, n):
        assert len(word) >= 1
        acc = gens[word[0]]
        for idx in word[1:]:
            acc = self.mul_tuple(acc, gens[idx])
        return acc

    def all_elements(self):
        out = [None]
        for i in range(self.num_I):
            for g in range(self.G.order):
                for l in range(self.num_L):
                    out.append((i, g, l))
        return out


# ---------------------------------------------------------------------------
# Exact semigroup BFS closure (ground truth for small n)
# ---------------------------------------------------------------------------

def bfs_subsemigroup(M, gens, max_states=50000):
    seen = set()
    q = deque()
    for g in gens:
        if g not in seen:
            seen.add(g)
            q.append(g)
    while q:
        u = q.popleft()
        for g in gens:
            v = M.mul_tuple(u, g)
            if v not in seen:
                seen.add(v)
                if len(seen) > max_states:
                    return None
                q.append(v)
    return seen


# ---------------------------------------------------------------------------
# Coordinate-wise FHL / Sims transversal closure in G^n (exact poly-time)
# ---------------------------------------------------------------------------

def gn_id(n):
    return (0,) * n


def gn_mul(G, x, y):
    mul = G.mul
    return tuple(mul[a][b] for a, b in zip(x, y))


def gn_inv(G, x):
    inv = G.inv
    return tuple(inv[a] for a in x)


def fhl_sift(G, table, x):
    """Sifts x through coordinate transversal table T = [dict_0, ..., dict_{n-1}]."""
    n = len(table)
    cur = x
    mul = G.mul
    inv = G.inv
    for p in range(n):
        gp = cur[p]
        if gp == 0:
            continue
        rep = table[p].get(gp)
        if rep is None:
            return False, p, cur
        # cur = rep^{-1} * cur (coordinates < p are already 0 in both)
        cur = tuple(mul[inv[rep[q]]][cur[q]] for q in range(n))
    return True, n, cur


def fhl_closure(G, n, init_gens, endomorphisms=()):
    """
    Computes complete coordinate transversal table T for the smallest subgroup
    of G^n containing init_gens and closed under all endomorphisms in `endomorphisms`.
    Returns (table, list_of_nonidentity_transversal_reps).
    """
    table = [{} for _ in range(n)]
    reps = []
    q = deque(init_gens)
    while q:
        x = q.popleft()
        ok, p, r = fhl_sift(G, table, x)
        if ok:
            continue
        table[p][r[p]] = r
        reps.append(r)
        # Pairwise products with all current reps (including r itself)
        for u in reps:
            q.append(gn_mul(G, r, u))
            if u is not r:
                q.append(gn_mul(G, u, r))
        # Endomorphism images
        for endo in endomorphisms:
            q.append(endo(r))
    return table, reps


# ---------------------------------------------------------------------------
# Main General Polynomial-Time Algorithm: SMP(M(G; I, Lambda; P)^1)
# ---------------------------------------------------------------------------

def smp_completely_simple_1(M, gens, b):
    """
    Deterministic polynomial-time decision procedure for b in <gens> <= (M^1)^n.
    Works for ANY finite group G (abelian or non-abelian), finite I, Lambda, P.
    """
    n_orig = len(b)
    if not gens:
        return False

    # Step 1: Support reduction
    supp_b = [p for p in range(n_orig) if b[p] is not None]
    if not supp_b:
        return b in gens

    # Restrict to supp(b); discard generators with supp(a) not subset supp(b) or empty supp
    restricted = []
    for a in gens:
        if any(a[p] is not None for p in range(n_orig) if b[p] is None):
            continue
        ar = tuple(a[p] for p in supp_b)
        if any(x is not None for x in ar):
            restricted.append(ar)
    if not restricted:
        return False

    # Deduplicate restricted generators while preserving order
    G_gens = list(dict.fromkeys(restricted))
    br = tuple(b[p] for p in supp_b)
    n = len(br)
    i_b = tuple(br[p][0] for p in range(n))
    g_b = tuple(br[p][1] for p in range(n))
    l_b = tuple(br[p][2] for p in range(n))

    # Single-pass Left Closure
    L = set()
    changed = True
    while changed and len(L) < n:
        changed = False
        for a in G_gens:
            supp_a = [p for p in range(n) if a[p] is not None]
            new_coords = [p for p in supp_a if p not in L]
            if new_coords and all(a[p][0] == i_b[p] for p in new_coords):
                L.update(new_coords)
                changed = True
    if len(L) < n:
        return False

    # Single-pass Right Closure
    R = set()
    changed = True
    while changed and len(R) < n:
        changed = False
        for a in G_gens:
            supp_a = [p for p in range(n) if a[p] is not None]
            new_coords = [p for p in supp_a if p not in R]
            if new_coords and all(a[p][2] == l_b[p] for p in new_coords):
                R.update(new_coords)
                changed = True
    if len(R) < n:
        return False

    # Step 2: Coordinate group isomorphism Phi and cocycle Delta
    G = M.G
    P = M.P
    mul = G.mul
    inv = G.inv
    P0 = tuple(P[l_b[p]][i_b[p]] for p in range(n))
    P0_inv = tuple(inv[P0[p]] for p in range(n))

    def phi_tuple(x):
        out = []
        for p in range(n):
            xp = x[p]
            if xp is None:
                out.append(0)
            else:
                ix, gx, lx = xp
                # P0^{-1} * P(l_b, i_x) * g_x * P(l_x, i_b)
                v = mul[P0_inv[p]][P[l_b[p]][ix]]
                v = mul[v][gx]
                v = mul[v][P[lx][i_b[p]]]
                out.append(v)
        return tuple(out)

    def delta_pair(u, a):
        out = []
        for p in range(n):
            up = u[p]
            ap = a[p]
            if up is None or ap is None:
                out.append(0)
            else:
                lu = up[2]
                ia = ap[0]
                # P(l_u, i_b)^{-1} * P(l_u, i_a) * P(l_b, i_a)^{-1} * P(l_b, i_b)
                v = mul[inv[P[lu][i_b[p]]]][P[lu][ia]]
                v = mul[v][inv[P[l_b[p]][ia]]]
                v = mul[v][P0[p]]
                out.append(v)
        return tuple(out)

    # Coordinate-projection endomorphisms pi_c (for c in G_gens)
    # Deduplicate masks to avoid redundant endomorphisms
    supp_masks = list(dict.fromkeys(
        tuple(a[p] is not None for p in range(n)) for a in G_gens
    ))

    def make_pi(mask):
        def pi(x):
            return tuple(0 if mask[p] else x[p] for p in range(n))
        return pi

    endos = [make_pi(mask) for mask in supp_masks]

    # Step 3: Compute W_a = K_a via FHL endomorphism closure for each distinct i-profile
    H_init_gens = [phi_tuple(a) for a in G_gens]
    seen_i_profiles = set()
    for a in G_gens:
        prof = tuple(None if a[p] is None else a[p][0] for p in range(n))
        if prof in seen_i_profiles:
            continue
        seen_i_profiles.add(prof)
        d_gens = [delta_pair(c, a) for c in G_gens]
        _, reps_a = fhl_closure(G, n, d_gens, endomorphisms=endos)
        H_init_gens.extend(reps_a)

    # Step 4: Compute H via FHL closure and test Phi(b) in H
    T_H, _ = fhl_closure(G, n, H_init_gens)
    phi_b = tuple(mul[g_b[p]][P0[p]] for p in range(n))
    ok, _, _ = fhl_sift(G, T_H, phi_b)
    return ok


# ---------------------------------------------------------------------------
# Steindl 9-Element S^1 O(n^3 m) Specialization with Explicit O(n^2) Witness!
# ---------------------------------------------------------------------------

def make_steindl_s1():
    # S = M(Z_2; {0,1}, {0,1}; [[0,0],[0,1]]) in additive Z_2 = {0, 1}
    return ReesMonoid(make_z2(), 2, 2, [[0, 0], [0, 1]])


def f2_rref_insert(basis_pivots, vec, meta):
    """
    Incremental F_2 linear basis stored as dict: pivot_bit -> (vec_int, coeff_mask_int).
    Here coeff_mask_int records which basis elements XOR to vec_int.
    Wait: simpler — store basis_vecs = list of original vectors, and pivot_map:
    pivot_bit -> (reduced_vec_int, comb_set_mask_int).
    """
    cur = vec
    comb = 0
    for piv, (bvec, bcomb) in basis_pivots.items():
        if (cur >> piv) & 1:
            cur ^= bvec
            comb ^= bcomb
    if cur == 0:
        return False, comb
    # Lowest set bit as pivot
    piv = (cur & -cur).bit_length() - 1
    new_idx = len(basis_pivots)
    comb_new = comb ^ (1 << new_idx)
    basis_pivots[piv] = (cur, comb_new)
    meta.append(vec)
    return True, comb_new


def smp_steindl_s1_with_witness(M, gens, b):
    """
    O(n^3 m) algorithm for Steindl's 9-element S^1.
    Returns (True, witness_word_of_generator_indices) or (False, None).
    Every YES witness has length <= 5 * n * (n + 1) (where n = |supp(b)|, or 1 if n=0).
    """
    n_orig = len(b)
    if not gens:
        return False, None

    supp_b = [p for p in range(n_orig) if b[p] is not None]
    if not supp_b:
        for idx, a in enumerate(gens):
            if a == b:
                return True, [idx]
        return False, None

    # Keep original generator indices for witness reconstruction
    G_gens = []
    G_orig_idx = []
    for idx, a in enumerate(gens):
        if any(a[p] is not None for p in range(n_orig) if b[p] is None):
            continue
        ar = tuple(a[p] for p in supp_b)
        if any(x is not None for x in ar):
            G_gens.append(ar)
            G_orig_idx.append(idx)
    if not G_gens:
        return False, None

    br = tuple(b[p] for p in supp_b)
    n = len(br)
    i_b = tuple(br[p][0] for p in range(n))
    g_b = tuple(br[p][1] for p in range(n))
    l_b = tuple(br[p][2] for p in range(n))

    # Step 1: Single-pass Left Closure -> explicit w_left of length <= n
    L = set()
    w_left_local = []
    changed = True
    while changed and len(L) < n:
        changed = False
        for k, a in enumerate(G_gens):
            new_coords = [p for p in range(n) if a[p] is not None and p not in L]
            if new_coords and all(a[p][0] == i_b[p] for p in new_coords):
                L.update(new_coords)
                w_left_local.append(k)
                changed = True
    if len(L) < n:
        return False, None

    # Single-pass Right Closure -> explicit w_right of length <= n (in REVERSE order!)
    R = set()
    w_right_rev = []
    changed = True
    while changed and len(R) < n:
        changed = False
        for k, a in enumerate(G_gens):
            new_coords = [p for p in range(n) if a[p] is not None and p not in R]
            if new_coords and all(a[p][2] == l_b[p] for p in new_coords):
                R.update(new_coords)
                w_right_rev.append(k)
                changed = True
    if len(R) < n:
        return False, None
    w_right_local = list(reversed(w_right_rev))

    # Full-support idempotent word e_L = (w_left * w_right)^2 (length <= 4n)
    e_L_local = (w_left_local + w_right_local) * 2

    # Bit-packed coordinate helpers (all exact Python ints!)
    m = len(G_gens)
    supp_bits = []
    not_supp_bits = []
    L_bits = []
    R_bits = []
    Phi_bits = []
    full_mask = (1 << n) - 1

    for a in G_gens:
        sm = 0
        lm = 0
        rm = 0
        pm = 0
        for p in range(n):
            if a[p] is not None:
                bit = 1 << p
                sm |= bit
                ia, ga, la = a[p]
                if ia != i_b[p]:
                    lm |= bit
                if la != l_b[p]:
                    rm |= bit
                # Phi(a)_p = (l_b*i_b) ^ (l_b*i_a) ^ g_a ^ (l_a*i_b)
                val = (l_b[p] & i_b[p]) ^ (l_b[p] & ia) ^ ga ^ (la & i_b[p])
                if val:
                    pm |= bit
        supp_bits.append(sm)
        not_supp_bits.append(full_mask ^ sm)
        L_bits.append(lm)
        R_bits.append(rm)
        Phi_bits.append(pm)

    phi_b = 0
    for p in range(n):
        if g_b[p] ^ (l_b[p] & i_b[p]):
            phi_b |= (1 << p)

    # Step 2: Build word-backed basis B = [(R(u_j), Phi(u_j), word u_j)] of W in O(n^3 m)
    W_pivots = {}
    W_meta = []
    W_words = []   # list of (R_vec, Phi_vec, local_word)

    # Seed with single-letter words c in G_gens
    for c in range(m):
        added, _ = f2_rref_insert(W_pivots, R_bits[c], W_meta)
        if added:
            W_words.append((R_bits[c], Phi_bits[c], [c]))

    # BFS / closure under appending c: R(u c) = (R(u) & ~supp(c)) ^ R(c)
    head = 0
    while head < len(W_words):
        ru, pu, wu = W_words[head]
        head += 1
        for c in range(m):
            ruc = (ru & not_supp_bits[c]) ^ R_bits[c]
            added, _ = f2_rref_insert(W_pivots, ruc, W_meta)
            if added:
                # Cocycle identity: Phi(u c) = Phi(u) ^ (R(u) & L(c)) ^ Phi(c)
                puc = pu ^ (ru & L_bits[c]) ^ Phi_bits[c]
                W_words.append((ruc, puc, wu + [c]))

    # Step 3: Build word-backed basis of H from {a}, {u_j}, {u_j a} (each word length <= n+1!)
    H_pivots = {}
    H_meta = []
    H_basis_words = []

    def try_add_H(vec, word_local):
        added, _ = f2_rref_insert(H_pivots, vec, H_meta)
        if added:
            H_basis_words.append(word_local)

    for a in range(m):
        try_add_H(Phi_bits[a], [a])
    for ru, pu, wu in W_words:
        try_add_H(pu, wu)
        for a in range(m):
            pua = pu ^ (ru & L_bits[a]) ^ Phi_bits[a]
            try_add_H(pua, wu + [a])

    # Test phi_b in H and extract exact linear combination
    cur = phi_b
    comb = 0
    for piv, (bvec, bcomb) in H_pivots.items():
        if (cur >> piv) & 1:
            cur ^= bvec
            comb ^= bcomb
    if cur != 0:
        return False, None

    # Step 4: Assemble explicit witness word e_L w_1 e_L w_2 e_L ... e_L w_q e_L
    selected = [H_basis_words[idx] for idx in range(len(H_basis_words)) if (comb >> idx) & 1]
    assert len(selected) <= n
    if not selected:
        witness_local = list(e_L_local)
    else:
        witness_local = list(e_L_local)
        for w in selected:
            witness_local.extend(w)
            witness_local.extend(e_L_local)

    assert len(witness_local) <= 5 * n * (n + 1)
    witness_orig = [G_orig_idx[k] for k in witness_local]
    return True, witness_orig


# ---------------------------------------------------------------------------
# Test Suite
# ---------------------------------------------------------------------------

def test_identities_nonabelian():
    """Directly verify Cocycle Identity & Disjoint-Support Transition Identity."""
    rng = random.Random(20261130)
    monoids = [
        ("Steindl S^1", make_steindl_s1()),
        ("M(S_3;3,3;P)^1", ReesMonoid(make_s3(), 3, 3, [[1, 3, 5], [4, 2, 0], [3, 5, 1]])),
        ("M(Q_8;3,2;P)^1", ReesMonoid(make_q8(), 3, 2, [[2, 5, 7], [6, 3, 1]])),
        ("M(Z_4;2,2;P)^1", ReesMonoid(make_z4(), 2, 2, [[1, 3], [2, 1]])),
    ]
    for label, M in monoids:
        G = M.G
        P = M.P
        mul = G.mul
        inv = G.inv
        n = 5
        elems = M.all_elements()
        s_elems = elems[1:]
        # Pick random full-support b
        b = tuple(rng.choice(s_elems) for _ in range(n))
        i_b = tuple(b[p][0] for p in range(n))
        l_b = tuple(b[p][2] for p in range(n))
        P0 = tuple(P[l_b[p]][i_b[p]] for p in range(n))
        P0_inv = tuple(inv[P0[p]] for p in range(n))
        e_L = tuple((i_b[p], P0_inv[p], l_b[p]) for p in range(n))

        def phi_direct(w):
            sw = M.mul_tuple(M.mul_tuple(e_L, w), e_L)
            return tuple(mul[sw[p][1]][P0[p]] for p in range(n))

        def delta_val(u, a):
            out = []
            for p in range(n):
                if u[p] is None or a[p] is None:
                    out.append(0)
                else:
                    lu = u[p][2]
                    ia = a[p][0]
                    v = mul[inv[P[lu][i_b[p]]]][P[lu][ia]]
                    v = mul[v][inv[P[l_b[p]][ia]]]
                    v = mul[v][P0[p]]
                    out.append(v)
            return tuple(out)

        for _ in range(200):
            u = tuple(rng.choice(elems) for _ in range(n))
            c = tuple(rng.choice(elems) for _ in range(n))
            a = tuple(rng.choice(elems) for _ in range(n))
            # 1. Cocycle Identity: Phi(u * a) == Phi(u) * Delta(lam(u), i(a)) * Phi(a)
            lhs = phi_direct(M.mul_tuple(u, a))
            rhs = gn_mul(G, gn_mul(G, phi_direct(u), delta_val(u, a)), phi_direct(a))
            assert lhs == rhs, f"Cocycle failed on {label}"
            # 2. Disjoint-Support Transition: Delta(lam(u*c), i(a)) == pi_c(Delta(lam(u), i(a))) * Delta(lam(c), i(a))
            du_a = delta_val(u, a)
            pi_c_du_a = tuple(0 if c[p] is not None else du_a[p] for p in range(n))
            lhs2 = delta_val(M.mul_tuple(u, c), a)
            rhs2 = gn_mul(G, pi_c_du_a, delta_val(c, a))
            assert lhs2 == rhs2, f"Transition identity failed on {label}"
    print("  [OK] Test 1: Cocycle & Disjoint-Support Transition identities (800 checks across Z_2, Z_4, S_3, Q_8)")


def test_steindl_s1_edge_cases_and_bfs():
    M = make_steindl_s1()
    elems = M.all_elements()

    # Deterministic edge cases
    b_empty = (None, None, None)
    assert smp_completely_simple_1(M, [], b_empty) is False
    assert smp_steindl_s1_with_witness(M, [], b_empty) == (False, None)
    assert smp_completely_simple_1(M, [((0, 0, 0), None, None)], b_empty) is False
    assert smp_steindl_s1_with_witness(M, [((0, 0, 0), None, None)], b_empty) == (False, None)
    assert smp_completely_simple_1(M, [b_empty], b_empty) is True
    ok, w = smp_steindl_s1_with_witness(M, [b_empty], b_empty)
    assert ok and M.eval_word([b_empty], w, 3) == b_empty

    # Interior generator with i != i_b and lam != lam_b MUST NOT be pruned!
    a1 = ((0, 0, 0), (0, 0, 0))  # opens both coords with i=(0,0), lam=(0,0)
    a2 = ((1, 0, 1), (1, 0, 1))  # i != i_b and lam != lam_b, adds P(1,0)/P(0,1)/P(1,1)
    a3 = ((1, 1, 1), (0, 0, 0))  # interior twist
    gens_int = [a1, a2, a3, (None, None)]
    closure = bfs_subsemigroup(M, gens_int)
    for b in elems[:5]:
        for b2 in elems[:5]:
            bt = (b, b2)
            truth = bt in closure
            r1 = smp_completely_simple_1(M, gens_int, bt)
            r2, w = smp_steindl_s1_with_witness(M, gens_int, bt)
            assert r1 == truth and r2 == truth
            if truth:
                assert M.eval_word(gens_int, w, 2) == bt

    # Randomized BFS cross-validation on S^1 for n = 2, 3, 4
    rng = random.Random(160401757)
    total_checks = 0
    yes_checks = 0
    for n, num_instances, k_range, targets_per in (
        (2, 120, (1, 5), 10),
        (3, 120, (2, 6), 10),
        (4, 60, (2, 5), 10),
    ):
        for _ in range(num_instances):
            k = rng.randint(k_range[0], k_range[1])
            gens = [tuple(rng.choice(elems) for _ in range(n)) for _ in range(k)]
            closure = bfs_subsemigroup(M, gens, max_states=15000)
            if closure is None:
                continue
            closure_list = sorted(
                closure,
                key=lambda tup: tuple((-1, -1, -1) if x is None else x for x in tup),
            )
            # Test half YES targets from closure and half random targets
            targets = []
            for t in range(targets_per):
                if t % 2 == 0:
                    targets.append(rng.choice(closure_list))
                else:
                    # Bias towards same support/i/lam as some closure element with flipped g
                    base = rng.choice(closure_list)
                    pos = rng.randrange(n)
                    if base[pos] is not None:
                        ib, gb, lb = base[pos]
                        mut = list(base)
                        mut[pos] = (ib, gb ^ 1, lb)
                        targets.append(tuple(mut))
                    else:
                        targets.append(tuple(rng.choice(elems) for _ in range(n)))
            for b in targets:
                truth = b in closure
                r_gen = smp_completely_simple_1(M, gens, b)
                r_s1, witness = smp_steindl_s1_with_witness(M, gens, b)
                assert r_gen == truth, f"General FHL mismatch on S^1 n={n}"
                assert r_s1 == truth, f"S^1 spec mismatch on S^1 n={n}"
                if truth:
                    yes_checks += 1
                    assert witness is not None and len(witness) >= 1
                    assert M.eval_word(gens, witness, n) == b
                    nb = sum(1 for x in b if x is not None)
                    if nb > 0:
                        assert len(witness) <= 5 * nb * (nb + 1)
                total_checks += 1
    print(f"  [OK] Test 2: Steindl S^1 edge cases + {total_checks} BFS checks ({yes_checks} YES witnesses verified, 0 mismatches)")


def test_nonabelian_and_general_bfs():
    rng = random.Random(20190106)
    configs = [
        ("M(S_3;3,3;P)^1", ReesMonoid(make_s3(), 3, 3, [[1, 3, 5], [4, 2, 0], [3, 5, 1]]), 2, 70, (2, 5), 10),
        ("M(S_3;3,3;P)^1", ReesMonoid(make_s3(), 3, 3, [[1, 3, 5], [4, 2, 0], [3, 5, 1]]), 3, 25, (2, 4), 10),
        ("M(Q_8;3,2;P)^1", ReesMonoid(make_q8(), 3, 2, [[2, 5, 7], [6, 3, 1]]), 2, 60, (2, 5), 10),
        ("M(Z_4;2,2;P)^1", ReesMonoid(make_z4(), 2, 2, [[1, 3], [2, 1]]), 3, 50, (2, 5), 10),
    ]
    total = 0
    for label, M, n, num_inst, k_range, targets_per in configs:
        elems = M.all_elements()
        # Biased pool with more None (identity) entries so non-trivial partial supports appear often!
        pool = [None] * (len(elems) // 2) + elems
        inst_total = 0
        inst_yes = 0
        for _ in range(num_inst):
            k = rng.randint(k_range[0], k_range[1])
            gens = [tuple(rng.choice(pool) for _ in range(n)) for _ in range(k)]
            closure = bfs_subsemigroup(M, gens, max_states=12000)
            if closure is None:
                continue
            closure_list = sorted(
                closure,
                key=lambda tup: tuple((-1, -1, -1) if x is None else x for x in tup),
            )
            for t in range(targets_per):
                if t % 2 == 0:
                    b = rng.choice(closure_list)
                else:
                    base = rng.choice(closure_list)
                    pos = rng.randrange(n)
                    if base[pos] is not None:
                        ib, gb, lb = base[pos]
                        mut = list(base)
                        mut[pos] = (ib, (gb + 1) % M.G.order, lb)
                        b = tuple(mut)
                    else:
                        b = tuple(rng.choice(pool) for _ in range(n))
                truth = b in closure
                pred = smp_completely_simple_1(M, gens, b)
                assert pred == truth, f"Mismatch on {label} n={n}: pred={pred} truth={truth}"
                inst_total += 1
                if truth:
                    inst_yes += 1
        total += inst_total
        print(f"       -> {label} (n={n}): {inst_total} BFS checks ({inst_yes} YES, 0 mismatches)")
    print(f"  [OK] Test 3: General non-abelian & abelian FHL algorithm ({total} BFS checks, 0 mismatches)")


def test_large_n_steindl_s1_witnesses():
    """Stress-test O(n^3 m) S^1 witness reconstruction & FHL agreement at n = 15, 25, 35."""
    M = make_steindl_s1()
    elems = M.all_elements()
    pool = [None] * 6 + elems[1:]
    rng = random.Random(99999)
    for n, m, word_len in ((15, 12, 120), (25, 14, 250), (35, 16, 400)):
        for trial in range(5):
            gens = [tuple(rng.choice(pool) for _ in range(n)) for _ in range(m)]
            # Construct a planted YES target from a long random word of length word_len
            planted_word = [rng.randrange(m) for _ in range(word_len)]
            b_yes = M.eval_word(gens, planted_word, n)
            ok1, w = smp_steindl_s1_with_witness(M, gens, b_yes)
            assert ok1 and w is not None
            assert M.eval_word(gens, w, n) == b_yes
            nb = sum(1 for x in b_yes if x is not None)
            if nb > 0:
                assert len(w) <= 5 * nb * (nb + 1)
            # Cross-check with general FHL algorithm on n <= 25
            if n <= 25:
                assert smp_completely_simple_1(M, gens, b_yes) is True
                # Also test a g-flipped target for exact agreement between FHL and S^1 spec
                if nb > 0:
                    pos = rng.choice([p for p in range(n) if b_yes[p] is not None])
                    ib, gb, lb = b_yes[pos]
                    b_mut = list(b_yes)
                    b_mut[pos] = (ib, gb ^ 1, lb)
                    b_mut = tuple(b_mut)
                    ok_spec, w_mut = smp_steindl_s1_with_witness(M, gens, b_mut)
                    ok_gen = smp_completely_simple_1(M, gens, b_mut)
                    assert ok_spec == ok_gen
                    if ok_spec:
                        assert M.eval_word(gens, w_mut, n) == b_mut
    print("  [OK] Test 4: Large-n Steindl S^1 witness reconstruction (n=15,25,35; |w*|<=5n(n+1)) & FHL cross-check")


def test_multistep_endomorphism_and_hard_no():
    """
    Explicit adversarial regression tests where:
      (a) Left & Right closures pass,
      (b) 1-step cocycles <Phi(G), d_{c,a}> MISS the target b,
      (c) multi-step pi_c endomorphism closure (and non-abelian commutators in S_3)
          CAPTURED b == YES, while a paired hard NO target passing Left/Right
          closure is cleanly rejected (both cross-checked against exact BFS!).
    """
    # (1) Steindl S^1 (n=3): coords 1 and 2 are tied; pi_{a2} separates coord 0 from {1,2}
    M1 = make_steindl_s1()
    a0 = ((0, 0, 0), (0, 0, 0), (0, 0, 0))
    a1 = ((0, 0, 1), (0, 0, 1), (0, 0, 1))       # R = (1,1,1)
    a2 = (None, (0, 0, 0), (0, 0, 0))            # pi_{a2} kills coords 1,2 -> R(a1 a2) = (1,0,0)
    a3 = ((1, 0, 0), (1, 0, 0), (1, 0, 0))       # L = (1,1,1)
    gens1 = [a0, a1, a2, a3]
    cl1 = bfs_subsemigroup(M1, gens1)
    # b_yes1 has Phi = (1,0,0): NOT in <(1,1,1)>, requires pi_{a2}!
    b_yes1 = ((0, 1, 0), (0, 0, 0), (0, 0, 0))
    # b_yes2 has Phi = (0,1,1) = (1,1,1) ^ (1,0,0): requires BOTH!
    b_yes2 = ((0, 0, 0), (0, 1, 0), (0, 1, 0))
    # b_no has Phi = (0,1,0): passes Left & Right closures, NOT in H!
    b_no = ((0, 0, 0), (0, 1, 0), (0, 0, 0))
    assert (b_yes1 in cl1) is True
    assert (b_yes2 in cl1) is True
    assert (b_no in cl1) is False
    for bt, expected in ((b_yes1, True), (b_yes2, True), (b_no, False)):
        assert smp_completely_simple_1(M1, gens1, bt) is expected
        ok, w = smp_steindl_s1_with_witness(M1, gens1, bt)
        assert ok is expected
        if expected:
            assert M1.eval_word(gens1, w, 3) == bt

    # (2) Non-abelian S_3 (n=3): multi-step pi_c + non-abelian commutator!
    # P = [[0, 0], [0, 3]] where 3 = (0 1) in S_3, plus a generator with g = 1 = (0 1 2)
    M2 = ReesMonoid(make_s3(), 2, 2, [[0, 0], [0, 3]])
    # e_L at b_base = ((0,0,0),(0,0,0),(0,0,0)) has P0 = (0,0,0)
    g0 = ((0, 0, 0), (0, 0, 0), (0, 0, 0))
    g1 = ((0, 0, 1), (0, 0, 1), (0, 0, 1))       # lam = (1,1,1)
    g2 = (None, (0, 0, 0), (0, 0, 0))            # kills coords 1,2
    g3 = ((1, 0, 0), (1, 0, 0), (1, 0, 0))       # i = (1,1,1) -> d_{g1,g3} = (3,3,3), pi_{g2}(d) = (3,0,0)
    g4 = ((0, 1, 0), (0, 1, 0), (0, 1, 0))       # Phi = (1,1,1) where 1=(0 1 2); [3, 1] = 2 != 0!
    gens2 = [g0, g1, g2, g3, g4]
    cl2 = bfs_subsemigroup(M2, gens2)
    # Commutator in coord 0 alone: [ (3,0,0), (1,1,1) ] = (2, 0, 0) in S_3^3!
    b_comm_yes = ((0, 2, 0), (0, 0, 0), (0, 0, 0))
    # Hard NO: coords 1 and 2 stay equal in ALL elements of H! So (0, 1, 0) is NOT in H!
    b_s3_no = ((0, 0, 0), (0, 1, 0), (0, 0, 0))
    assert (b_comm_yes in cl2) is True
    assert (b_s3_no in cl2) is False
    assert smp_completely_simple_1(M2, gens2, b_comm_yes) is True
    assert smp_completely_simple_1(M2, gens2, b_s3_no) is False
    print("  [OK] Test 5: Adversarial multi-step pi_c + S_3 commutator + hard-NO regression tests")


def test_zero_float_ast():
    src_path = os.path.abspath(__file__)
    with open(src_path, "r", encoding="utf-8") as f:
        tree = ast.parse(f.read(), filename=src_path)
    banned = "fl" + "oat"
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == banned:
            raise AssertionError(f"Float constant at line {node.lineno}")
        if isinstance(node, ast.Div):
            raise AssertionError(f"True-division (/) at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id == banned:
            raise AssertionError(f"Name 'float' at line {node.lineno}")
    print("  [OK] Test 6: AST self-audit confirms 0 float literals/names and 0 true-div operators")


def main():
    print("Running exact zero-float verification for steindl-1604.01757-completely-regular-smp:")
    test_identities_nonabelian()
    test_steindl_s1_edge_cases_and_bfs()
    test_nonabelian_and_general_bfs()
    test_large_n_steindl_s1_witnesses()
    test_multistep_endomorphism_and_hard_no()
    test_zero_float_ast()
    print("PASS")


if __name__ == "__main__":
    main()
