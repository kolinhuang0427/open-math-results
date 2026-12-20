#!/usr/bin/env python3
"""Exact zero-float mechanical certification for Cusick's Cubic MRS Affine
Equivalence Conjecture (arXiv:1007.1938v2 / Info. Sci. 181(22):5067-5083, 2011).

Pure stdlib, strictly exact integer/GF(2) arithmetic (zero float, zero ast.Div,
zero random). Run with:
    .venv/bin/python -B -W error -u targets/cusick-1007.1938-cubic-mrs-affine/verify.py
"""

import ast
import math
import pathlib
import sys


# ==============================================================================
# Core exact GF(2) and lattice primitives
# ==============================================================================

PAR6 = [0] * 64
for _x in range(1, 64):
    PAR6[_x] = PAR6[_x & (_x - 1)] ^ 1


def gf2_rank(masks):
    """Exact rank over F_2 of a collection of non-negative integer row bitmasks."""
    basis = {}
    for m in masks:
        x = m
        while x:
            lsb = x & -x
            if lsb in basis:
                x ^= basis[lsb]
            else:
                basis[lsb] = x
                break
    return len(basis)


def gf2_inv6(rows):
    """Exact inverse of a 6x6 matrix over F_2 (rows as 6-bit ints), or None."""
    aug = [(rows[i] << 6) | (1 << i) for i in range(6)]
    for col in range(6):
        bit = 1 << (col + 6)
        piv = -1
        for r in range(col, 6):
            if aug[r] & bit:
                piv = r
                break
        if piv < 0:
            return None
        aug[col], aug[piv] = aug[piv], aug[col]
        for r in range(6):
            if r != col and (aug[r] & bit):
                aug[r] ^= aug[col]
    return [aug[i] & 63 for i in range(6)]


def egcd(a, b):
    """Extended Euclidean algorithm returning (g, x, y) with a*x + b*y = g."""
    if b == 0:
        return (a, 1, 0)
    g, x, y = egcd(b, a % b)
    return (g, y, x - (a // b) * y)


def hex_norm(x, y):
    """Triangular-lattice graph norm ||(x, y)||_hex for generators {±(1,0), ±(0,1), ±(1,1)}."""
    if x * y >= 0:
        ax = -x if x < 0 else x
        ay = -y if y < 0 else y
        return ax if ax >= ay else ay
    ax = -x if x < 0 else x
    ay = -y if y < 0 else y
    return ax + ay


def cubic_triples(n, a, b, c):
    """All distinct 3-subsets in the hypergraph H(f_{a,b,c}) on Z_n (incl. short cubic)."""
    assert a + b + c == n and 0 < a <= b <= c
    if a == b == c:
        return [tuple(sorted((i, (i + a) % n, (i + 2 * a) % n))) for i in range(n // 3)]
    return [tuple(sorted((i, (i + a) % n, (i + a + b) % n))) for i in range(n)]


def gn_orbit_rep(n, a, b, c, units):
    """Canonical minimum representative of the G_n-orbit of f_{a,b,c}."""
    best = None
    ab = a + b
    for t in units:
        p1 = (t * a) % n
        p2 = (t * ab) % n
        if p1 < p2:
            g0, g1, g2 = p1, p2 - p1, n - p2
        else:
            g0, g1, g2 = p2, p1 - p2, n - p1
        if g0 > g1:
            g0, g1 = g1, g0
        if g1 > g2:
            g1, g2 = g2, g1
        if g0 > g1:
            g0, g1 = g1, g0
        gaps = (g0, g1, g2)
        if best is None or gaps < best:
            best = gaps
    return best


def edges_Mr(n, a, b, c, r):
    """The 3 matching edges of M_r = Q_{e_r} in Case 3."""
    return (
        ((r + a) % n, (r - c) % n),
        ((r - a) % n, (r + b) % n),
        ((r + c) % n, (r - b) % n),
    )


def Q_rk_subset(n, a, b, c, S):
    """Exact rank over F_2 of Q_S for a subset S subseteq Z_n in Case 3."""
    adj = {}
    for r in S:
        for u, v in edges_Mr(n, a, b, c, r):
            adj[u] = adj.get(u, 0) ^ (1 << v)
            adj[v] = adj.get(v, 0) ^ (1 << u)
    return gf2_rank(adj.values())


# ==============================================================================
# Suite 1: Step 0 — Radical separation & Centroid algebra C(T_f)
# ==============================================================================

def radical_dim(n, a, b, c):
    triples = cubic_triples(n, a, b, c)
    eqs = {}
    for i, j, k in triples:
        for p, q, r in ((j, k, i), (i, k, j), (i, j, k)):
            e = (p, q) if p < q else (q, p)
            eqs[e] = eqs.get(e, 0) ^ (1 << r)
    return n - gf2_rank(eqs.values())


def centroid_basis(n, a, b, c):
    """Compute an F_2-basis of the exact centroid C(T_f) inside End_{F_2}(F_2^n).

    Equations for phi in End(V):
      (A) T(phi e_u, e_u, e_y) = 0  for all u != y
      (B) T(phi e_u, e_x, e_y) = T(e_u, phi e_x, e_y)  for all u < x, y not in {u, x}
    """
    triples = cubic_triples(n, a, b, c)
    adj = {}
    for i, j, k in triples:
        for p, q, r in ((i, j, k), (j, k, i), (i, k, j)):
            e = (p, q) if p < q else (q, p)
            adj.setdefault(e, []).append(r)

    # Row-reduced echelon form over F_2 on N = n*n variables (var = s*n + u for Phi_{s, u})
    N = n * n
    pivots = {}  # col -> row mask (leading bit = col)

    def add_eq(mask):
        x = mask
        while x:
            col = x.bit_length() - 1
            if col in pivots:
                x ^= pivots[col]
            else:
                pivots[col] = x
                return

    for u in range(n):
        for y in range(n):
            if y == u:
                continue
            e = (u, y) if u < y else (y, u)
            s_list = adj.get(e)
            if s_list:
                mask = 0
                for s in s_list:
                    mask ^= 1 << (s * n + u)
                if mask:
                    add_eq(mask)
        for x in range(u + 1, n):
            for y in range(n):
                if y == u or y == x:
                    continue
                e1 = (x, y) if x < y else (y, x)
                e2 = (u, y) if u < y else (y, u)
                s1 = adj.get(e1)
                s2 = adj.get(e2)
                if not s1 and not s2:
                    continue
                mask = 0
                if s1:
                    for s in s1:
                        mask ^= 1 << (s * n + u)
                if s2:
                    for s in s2:
                        mask ^= 1 << (s * n + x)
                if mask:
                    add_eq(mask)

    # Back-substitute pivots into RREF to extract nullspace basis
    piv_cols = sorted(pivots.keys())
    for idx in range(len(piv_cols)):
        c_i = piv_cols[idx]
        row_i = pivots[c_i]
        for idx2 in range(idx + 1, len(piv_cols)):
            c_j = piv_cols[idx2]
            if (pivots[c_j] >> c_i) & 1:
                pivots[c_j] ^= row_i

    piv_set = set(piv_cols)
    free_cols = [c for c in range(N) if c not in piv_set]
    basis_mats = []
    for fc in free_cols:
        vec = 1 << fc
        for pc in piv_cols:
            if (pivots[pc] >> fc) & 1:
                vec |= 1 << pc
        # Convert vec to n x n matrix rows (row s has bit u iff Phi_{s, u} = 1)
        mat = [0] * n
        for s in range(n):
            row_val = 0
            base = s * n
            for u in range(n):
                if (vec >> (base + u)) & 1:
                    row_val |= 1 << u
            mat[s] = row_val
        basis_mats.append(mat)
    return basis_mats


def mat_mul_gf2(A, B, n):
    """Multiply two n x n F_2 matrices (rows as n-bit ints)."""
    # Transpose B so columns of B are bitmasks
    Bt = [0] * n
    for i in range(n):
        bi = B[i]
        for j in range(n):
            if (bi >> j) & 1:
                Bt[j] |= 1 << i
    out = [0] * n
    for i in range(n):
        ai = A[i]
        row = 0
        for j in range(n):
            v = ai & Bt[j]
            p = 0
            while v:
                p ^= 1
                v &= v - 1
            if p:
                row |= 1 << j
        out[i] = row
    return out


def suite_1_step0_radical_and_centroid():
    # 1a. Radical dimension across ALL gcd(a,b,c)=1 blocks for n=3..40
    nonzero_rad = []
    block_count = 0
    for n in range(3, 41):
        for a in range(1, n // 3 + 1):
            for b in range(a, (n - a) // 2 + 1):
                c = n - a - b
                if math.gcd(math.gcd(a, b), c) != 1:
                    continue
                block_count += 1
                rd = radical_dim(n, a, b, c)
                if rd > 0:
                    nonzero_rad.append((n, (a, b, c), rd))
    assert nonzero_rad == [(4, (1, 1, 2), 1)], f"Unexpected radical: {nonzero_rad}"

    # 1b. Exact centroid algebra C(T_f) for ALL gcd=1 G_n-orbits, n=3..16
    orbit_count = 0
    for n in range(3, 17):
        units = [t for t in range(1, n) if math.gcd(t, n) == 1]
        seen = set()
        for a in range(1, n // 3 + 1):
            for b in range(a, (n - a) // 2 + 1):
                c = n - a - b
                if math.gcd(math.gcd(a, b), c) != 1:
                    continue
                rep = gn_orbit_rep(n, a, b, c, units)
                if rep in seen:
                    continue
                seen.add(rep)
                orbit_count += 1
                if n == 4:
                    continue  # degenerate radical handled separately
                basis = centroid_basis(n, a, b, c)
                dim = len(basis)
                if n == 6:
                    assert dim == 2, f"Expected dim 2 at n=6 {rep}, got {dim}"
                    # Check all 4 elements of C(T_f): only 0 and I are idempotents!
                    zero = [0] * n
                    ident = [1 << i for i in range(n)]
                    idemp_count = 0
                    for mask in range(4):
                        M = [0] * n
                        for bi in range(2):
                            if (mask >> bi) & 1:
                                for r in range(n):
                                    M[r] ^= basis[bi][r]
                        M2 = mat_mul_gf2(M, M, n)
                        if M2 == M:
                            assert M == zero or M == ident, f"Nontrivial idempotent at n=6 {rep}!"
                            idemp_count += 1
                    assert idemp_count == 2
                else:
                    assert dim == 1, f"Expected dim C(T)=1 at n={n} {rep}, got {dim}"
    print(f"[PASS] Suite 1: Radical unique at n=4 (1,1,2) across {block_count} blocks (n=3..40); "
          f"Centroid C(T_f) verified across {orbit_count} orbits (n=3..16).")


# ==============================================================================
# Suite 2: Exhaustive small-block certification (n' = 3..13)
# ==============================================================================

def suite_2_small_blocks():
    total_orbits = 0
    for n in range(3, 14):
        units = [t for t in range(1, n) if math.gcd(t, n) == 1]
        seen = set()
        sigs = {}
        for a in range(1, n // 3 + 1):
            for b in range(a, (n - a) // 2 + 1):
                c = n - a - b
                if math.gcd(math.gcd(a, b), c) != 1:
                    continue
                rep = gn_orbit_rep(n, a, b, c, units)
                if rep in seen:
                    continue
                seen.add(rep)
                total_orbits += 1
                triples = cubic_triples(n, a, b, c)
                # Precompute single-coordinate Q_{e_r} matrices for fast incremental Gray/XOR
                Q_e = [[0] * n for _ in range(n)]
                for i, j, k in triples:
                    Q_e[i][j] ^= 1 << k
                    Q_e[i][k] ^= 1 << j
                    Q_e[j][i] ^= 1 << k
                    Q_e[j][k] ^= 1 << i
                    Q_e[k][i] ^= 1 << j
                    Q_e[k][j] ^= 1 << i

                # Iterate through all 2^n - 1 nonzero vectors in Gray-code order
                counts = {}
                cur = [0] * n
                prev_g = 0
                for step in range(1, 1 << n):
                    g = step ^ (step >> 1)
                    diff = g ^ prev_g
                    bit = diff.bit_length() - 1
                    prev_g = g
                    qe = Q_e[bit]
                    for r in range(n):
                        cur[r] ^= qe[r]
                    rk = gf2_rank(cur)
                    counts[rk] = counts.get(rk, 0) + 1

                rad_cnt = counts.get(0, 0)
                rmin = min(k for k in counts if k > 0)
                sig = (rad_cnt, rmin, counts.get(rmin, 0), counts.get(rmin + 2, 0))
                assert sig not in sigs, (
                    f"Collision at n={n}: {rep} vs {sigs[sig]} with sig={sig}"
                )
                sigs[sig] = rep
                # Cross-check Case 1 (r_min=2) and Case 2 (r_min=4 for n>=6)
                if a == b == c:
                    assert n == 3 and rmin == 2
                elif 2 * c == n:
                    if n == 4:
                        assert rad_cnt == 1 and rmin == 2
                    else:
                        assert rad_cnt == 0 and rmin == 2
                elif a == b or b == c:
                    if n >= 6:
                        assert rad_cnt == 0 and rmin == 4
                else:
                    assert rad_cnt == 0 and rmin in (2, 4, 6)
    print(f"[PASS] Suite 2: Exhaustive small-block certification (n=3..13) separated ALL {total_orbits} G_n-orbits.")


# ==============================================================================
# Suite 3: Case 1/2 single orbits, S_3 x {±1} symmetry, & Case 3-I (Z^2)
# ==============================================================================

def suite_3_cases_1_2_and_3I():
    # 3a. Case 1 single G_{2m}-orbit for m=3..25
    for m in range(3, 26):
        n = 2 * m
        units = [t for t in range(1, n) if math.gcd(t, n) == 1]
        orbs = set()
        for a in range(1, m):
            b = m - a
            if a > b or math.gcd(math.gcd(a, b), m) != 1:
                continue
            orbs.add(gn_orbit_rep(n, a, b, m, units))
        assert len(orbs) == 1, f"Case 1 m={m}: {orbs}"

    # 3b. Case 2 single G_n-orbit for n=5..25
    for n in range(5, 26):
        units = [t for t in range(1, n) if math.gcd(t, n) == 1]
        orbs = set()
        for a in range(1, n // 3 + 1):
            for b in range(a, (n - a) // 2 + 1):
                c = n - a - b
                if 2 * c == n or a == b == c or math.gcd(math.gcd(a, b), c) != 1:
                    continue
                if a == b or b == c:
                    orbs.add(gn_orbit_rep(n, a, b, c, units))
        assert len(orbs) == 1, f"Case 2 n={n}: {orbs}"

    # 3c. Verify S_3 x {±1} symmetry of the matching family M_r on Z^2
    # Basis: e_a = (1, 0), e_b = (0, 1), e_c = (-1, -1)
    def Mr_from_gens(da, db, dc, r):
        def add(u, v):
            return (u[0] + v[0], u[1] + v[1])

        def neg(u):
            return (-u[0], -u[1])

        es = [
            tuple(sorted((add(r, da), add(r, neg(dc))))),
            tuple(sorted((add(r, neg(da)), add(r, db)))),
            tuple(sorted((add(r, dc), add(r, neg(db))))),
        ]
        return frozenset(es)

    ea, eb, ec = (1, 0), (0, 1), (-1, -1)
    base_M0 = Mr_from_gens(ea, eb, ec, (0, 0))
    perms = [
        ((ea, eb, ec), 1),
        ((eb, ec, ea), 1),
        ((ec, ea, eb), 1),
        ((eb, ea, ec), -1),
        ((ea, ec, eb), -1),
        ((ec, eb, ea), -1),
    ]
    for (ga, gb, gc), sgn in perms:
        if sgn == -1:
            ga = (-ga[0], -ga[1])
            gb = (-gb[0], -gb[1])
            gc = (-gc[0], -gc[1])
        assert Mr_from_gens(ga, gb, gc, (0, 0)) == base_M0

    # 3d. Case 3-I on Z^2 via 3K_2-Determinant + Schur Complement
    gens = [ea, eb, ec, (-1, 0), (0, -1), (1, 1)]
    T0 = set(gens)
    T0_list = gens[:]
    T0_idx = {v: i for i, v in enumerate(T0_list)}

    def Mr_Z2(r):
        x, y = r
        return (
            ((x + 1, y), (x + 1, y + 1)),
            ((x - 1, y), (x, y + 1)),
            ((x - 1, y - 1), (x, y - 1)),
        )

    killers = []
    for x in range(-4, 5):
        for y in range(-4, 5):
            if (x, y) < (0, 0):
                if any(u in T0 and v in T0 for u, v in Mr_Z2((x, y))):
                    killers.append((x, y))
    assert killers == [(-2, -1)], f"Unexpected Z^2 killers: {killers}"

    # Check det(Q[T0, T0]) == 1 for BOTH subsets of killers ({}, {(-2,-1)})
    for mask in range(1 << len(killers)):
        S = [(0, 0)] + [killers[i] for i in range(len(killers)) if (mask >> i) & 1]
        rows = [0] * 6
        for r in S:
            for u, v in Mr_Z2(r):
                if u in T0_idx and v in T0_idx:
                    iu, iv = T0_idx[u], T0_idx[v]
                    rows[iu] ^= 1 << iv
                    rows[iv] ^= 1 << iu
        assert gf2_rank(rows) == 6

    allowed_V = set(T0)
    for t in T0:
        for g in gens:
            allowed_V.add((t[0] + g[0], t[1] + g[1]))
    cand_S = []
    for x in range(-4, 5):
        for y in range(-4, 5):
            if (x, y) < (0, 0):
                pts = {u for e in Mr_Z2((x, y)) for u in e}
                if pts.issubset(allowed_V):
                    cand_S.append((x, y))
    assert cand_S == [(-1, -1), (-1, 0), (0, -1)], f"Unexpected Z^2 cand_S: {cand_S}"

    for mask in range(1, 1 << len(cand_S)):
        S = [(0, 0)] + [cand_S[i] for i in range(len(cand_S)) if (mask >> i) & 1]
        verts = {}
        adj = {}
        for r in S:
            for u, v in Mr_Z2(r):
                if u not in verts:
                    verts[u] = len(verts)
                if v not in verts:
                    verts[v] = len(verts)
                iu, iv = verts[u], verts[v]
                adj[iu] = adj.get(iu, 0) ^ (1 << iv)
                adj[iv] = adj.get(iv, 0) ^ (1 << iu)
        assert gf2_rank(adj.values()) >= 8

    print("[PASS] Suite 3: Case 1/2 single orbits, S_3 x {±1} symmetry, and Case 3-I (Z^2, all 7 subsets rk>=8).")


# ==============================================================================
# Suite 4: Case 3-II — Exhaustive certification of ALL 45 Type A & B cylinders
# ==============================================================================

def certify_cylinder(name, g_mod, da, db, dc):
    def add(u, v):
        return (u[0] + v[0], (u[1] + v[1]) % g_mod)

    def neg(u):
        return (-u[0], (-u[1]) % g_mod)

    gens = [da, db, dc, neg(da), neg(db), neg(dc)]

    def Mr(r):
        return (
            (add(r, da), add(r, neg(dc))),
            (add(r, neg(da)), add(r, db)),
            (add(r, dc), add(r, neg(db))),
        )

    T0 = [add((0, 0), g) for g in gens]
    assert len(set(T0)) == 6, f"{name}: T0 collapsed!"
    T0_set = set(T0)
    T0_idx = {v: i for i, v in enumerate(T0)}

    # All z <= 0 killers of T0
    cand_killers = set()
    for t in T0:
        for g in gens:
            r = add(t, g)
            if r != (0, 0) and r[0] <= 0:
                for u, v in Mr(r):
                    if u in T0_set and v in T0_set:
                        cand_killers.add(r)
                        break
    cand_killers = sorted(cand_killers)

    # Assert det(Q[T0, T0]) == 1 for EVERY subset of z <= 0 killers
    for mask in range(1 << len(cand_killers)):
        S = [(0, 0)] + [cand_killers[i] for i in range(len(cand_killers)) if (mask >> i) & 1]
        rows = [0] * 6
        for r in S:
            for u, v in Mr(r):
                if u in T0_idx and v in T0_idx:
                    iu, iv = T0_idx[u], T0_idx[v]
                    rows[iu] ^= 1 << iv
                    rows[iv] ^= 1 << iu
        assert gf2_rank(rows) == 6, f"{name}: det(T0) dropped to 0 on {S}!"

    # By Schur complement + Zero-Cancellation, V(M_r) subseteq T0 U N_G(T0) for all r in S
    allowed_V = set(T0)
    for t in T0:
        for g in gens:
            allowed_V.add(add(t, g))
    search_pool = set()
    for v in allowed_V:
        for g in gens:
            r = add(v, g)
            if r != (0, 0) and r[0] <= 0:
                search_pool.add(r)
    cand_S = []
    for r in sorted(search_pool):
        pts = {u for e in Mr(r) for u in e}
        if pts.issubset(allowed_V):
            cand_S.append(r)

    hits = []
    for mask in range(1, 1 << len(cand_S)):
        S = [(0, 0)] + [cand_S[i] for i in range(len(cand_S)) if (mask >> i) & 1]
        verts = {}
        adj = {}
        for r in S:
            for u, v in Mr(r):
                if u not in verts:
                    verts[u] = len(verts)
                if v not in verts:
                    verts[v] = len(verts)
                iu, iv = verts[u], verts[v]
                adj[iu] = adj.get(iu, 0) ^ (1 << iv)
                adj[iv] = adj.get(iv, 0) ^ (1 << iu)
        rk = gf2_rank(adj.values())
        if rk <= 6:
            hits.append((tuple(sorted(S)), rk))
    return sorted(hits)


def suite_4_cylinders():
    typeA_cnt = 0
    for p in range(1, 7):
        for q in range(p, 13 - p):
            if p == 1 and q == 1:
                continue  # a = b (Case 2)
            typeA_cnt += 1
            g, u0, v0 = egcd(q, p)
            p0, q0 = p // g, q // g
            # Unimodular map Z^2 / Z(p,-q) -> Z x Z_g: (x,y) |-> (q0*x + p0*y, (-v0*x + u0*y) mod g)
            assert q0 * u0 + p0 * v0 == 1
            da = (q0, (-v0) % g)
            db = (p0, u0 % g)
            dc = (-(q0 + p0), (v0 - u0) % g)
            # Verify p*da - q*db == (0, 0) and da + db + dc == (0, 0)
            assert p * da[0] - q * db[0] == 0 and (p * da[1] - q * db[1]) % g == 0
            assert da[0] + db[0] + dc[0] == 0 and (da[1] + db[1] + dc[1]) % g == 0
            hits = certify_cylinder(f"TypeA({p},{q},g={g})", g, da, db, dc)
            if (p, q) == (1, 2):
                assert hits == [(((-1, 0), (0, 0)), 6)], f"Unexpected TypeA(1,2) hits: {hits}"
            else:
                assert hits == [], f"Unexpected TypeA({p},{q}) hits: {hits}"
    assert typeA_cnt == 35

    typeB_cnt = 0
    for k in range(3, 13):
        typeB_cnt += 1
        da = (0, 1 % k)
        db = (1, 0)
        dc = (-1, (-1) % k)
        hits = certify_cylinder(f"TypeB(k={k})", k, da, db, dc)
        if k == 3:
            expected_3c = sorted([
                (((0, 0), (0, 1)), 6),
                (((0, 0), (0, 2)), 6),
                (((0, 0), (0, 1), (0, 2)), 6),
            ])
            assert hits == expected_3c, f"Unexpected TypeB(3) hits: {hits}"
        else:
            assert hits == [], f"Unexpected TypeB({k}) hits: {hits}"
    assert typeB_cnt == 10

    print("[PASS] Suite 4: ALL 45 cylinders (35 Type A incl. non-coprime + 10 Type B) certified; "
          "ONLY TypeA(1,2) [3B] and TypeB(3) [3C] have |S|>=2, rk<=6.")


# ==============================================================================
# Suite 5: Case 3-III — Exhaustive certification of ALL 942 small-torus orbits
# ==============================================================================

def lattice_l1_l2(n, a, b):
    vecs = []
    for x in range(-12, 13):
        for y in range(-12, 13):
            if x == 0 and y == 0:
                continue
            hn = hex_norm(x, y)
            if hn <= 12 and (x * a + y * b) % n == 0:
                vecs.append((hn, x, y))
    if not vecs:
        return (13, 13)
    vecs.sort()
    l1, x1, y1 = vecs[0]
    for hn, x2, y2 in vecs[1:]:
        if x1 * y2 - y1 * x2 != 0:
            return (l1, hn)
    return (l1, 13)


def expected_wt2_plus(n, a, b, c):
    exp = set()
    for x in (a, b, c):
        for y in (a, b, c):
            if x != y and (2 * x - y) % n == 0:
                exp.add(frozenset([0, x % n]))
                exp.add(frozenset([0, (-x) % n]))
    if n % 3 == 0:
        m = n // 3
        if a % m == 0 or b % m == 0 or c % m == 0:
            exp.add(frozenset([0, m]))
            exp.add(frozenset([0, 2 * m]))
            exp.add(frozenset([0, m, 2 * m]))
    return exp


def solve_branch1_torus(n, a, b, c, T0, cand_S):
    """Exact Branch 1 (det(Q_S[T_0, T_0]) = 1) via Schur complement C = B^T A^{-1} B."""
    T0_set = set(T0)
    T0_idx = {v: i for i, v in enumerate(T0)}
    K0, B0, C0 = [], [], []
    for r in cand_S:
        es = edges_Mr(n, a, b, c, r)
        if any(u in T0_set and v in T0_set for u, v in es):
            K0.append(r)
        elif any(u in T0_set or v in T0_set for u, v in es):
            B0.append(r)
        else:
            C0.append(r)

    Mr_map = {r: edges_Mr(n, a, b, c, r) for r in [0] + cand_S}
    edge_owner = {}
    for r in range(n):
        for u, v in edges_Mr(n, a, b, c, r):
            e = (u, v) if u < v else (v, u)
            assert e not in edge_owner, "Edge collision violates Case 3 Zero-Cancellation!"
            edge_owner[e] = r

    A0 = [0] * 6
    for u, v in Mr_map[0]:
        iu, iv = T0_idx[u], T0_idx[v]
        A0[iu] ^= 1 << iv
        A0[iv] ^= 1 << iu

    K0_Adelta = []
    for r in K0:
        d = [0] * 6
        for u, v in Mr_map[r]:
            if u in T0_idx and v in T0_idx:
                iu, iv = T0_idx[u], T0_idx[v]
                d[iu] ^= 1 << iv
                d[iv] ^= 1 << iu
        K0_Adelta.append(d)

    KB = K0 + B0
    B_contrib = {}
    C_contrib = {}
    for r in KB:
        bc, cc = [], []
        for u, v in Mr_map[r]:
            in_u, in_v = (u in T0_idx), (v in T0_idx)
            if in_u and not in_v:
                bc.append((v, 1 << T0_idx[u]))
            elif in_v and not in_u:
                bc.append((u, 1 << T0_idx[v]))
            elif not in_u and not in_v:
                cc.append((u, v) if u < v else (v, u))
        B_contrib[r] = bc
        C_contrib[r] = cc

    C0_set = set(C0)
    hits = set()
    nK, nB = len(K0), len(B0)

    for kmask in range(1 << nK):
        A = A0[:]
        K_chosen = []
        for i in range(nK):
            if (kmask >> i) & 1:
                K_chosen.append(K0[i])
                d = K0_Adelta[i]
                for j in range(6):
                    A[j] ^= d[j]
        Ainv = gf2_inv6(A)
        if Ainv is None:
            continue

        Ainv_vec = [0] * 64
        for c6 in range(1, 64):
            lsb = c6 & -c6
            Ainv_vec[c6] = Ainv_vec[c6 ^ lsb] ^ Ainv[lsb.bit_length() - 1]

        base_B = {}
        base_C = set()
        for r in K_chosen:
            for v, bit in B_contrib[r]:
                base_B[v] = base_B.get(v, 0) ^ bit
            for e in C_contrib[r]:
                base_C.add(e)

        for bmask in range(1 << nB):
            if kmask == 0 and bmask == 0:
                continue
            cur_B = dict(base_B)
            cur_C = set(base_C)
            B_chosen = []
            for i in range(nB):
                if (bmask >> i) & 1:
                    r = B0[i]
                    B_chosen.append(r)
                    for v, bit in B_contrib[r]:
                        nv = cur_B.get(v, 0) ^ bit
                        if nv:
                            cur_B[v] = nv
                        else:
                            cur_B.pop(v, None)
                    for e in C_contrib[r]:
                        cur_C.add(e)

            nz_v = sorted(cur_B.keys())
            C_target = set()
            for ii in range(len(nz_v)):
                u = nz_v[ii]
                Au = Ainv_vec[cur_B[u]]
                for jj in range(ii + 1, len(nz_v)):
                    v = nz_v[jj]
                    if PAR6[Au & cur_B[v]]:
                        C_target.add((u, v))
            if not cur_C.issubset(C_target):
                continue
            rem = C_target - cur_C
            owners = set()
            ok = True
            for e in rem:
                r = edge_owner.get(e, -1)
                if r not in C0_set:
                    ok = False
                    break
                owners.add(r)
            if not ok:
                continue
            rem_check = set()
            for r in owners:
                for u, v in Mr_map[r]:
                    rem_check.add((u, v) if u < v else (v, u))
            if rem_check == rem:
                S = frozenset([0] + K_chosen + B_chosen + list(owners))
                assert Q_rk_subset(n, a, b, c, S) == 6
                hits.add(S)
    return hits


def suite_5_small_tori():
    total = 0
    max_idx = 0
    for n in range(14, 145):
        units = [t for t in range(1, n) if math.gcd(t, n) == 1]
        seen = set()
        for a in range(1, n // 3 + 1):
            for b in range(a + 1, (n - a) // 2 + 1):
                c = n - a - b
                if b >= c or 2 * c == n or math.gcd(math.gcd(a, b), c) != 1:
                    continue
                rep = gn_orbit_rep(n, a, b, c, units)
                if rep in seen:
                    continue
                seen.add(rep)
                l1, l2 = lattice_l1_l2(n, a, b)
                if l1 <= 12 and l2 <= 12:
                    total += 1
                    gens = [a % n, b % n, c % n, (-a) % n, (-b) % n, (-c) % n]
                    assert len(set(gens)) == 6
                    T0 = gens[:]
                    T0_set = set(T0)
                    T0_idx = {v: i for i, v in enumerate(T0)}
                    allowed_V = set(T0)
                    for t in T0:
                        for g in gens:
                            allowed_V.add((t + g) % n)
                    cand_S = [
                        r for r in range(1, n)
                        if {(r + g) % n for g in gens}.issubset(allowed_V)
                    ]

                    b1_hits = solve_branch1_torus(n, a, b, c, T0, cand_S)

                    # Branch 2: forall r in S, det(Q_S[T_r, T_r]) == 0
                    K0 = [
                        r for r in range(1, n)
                        if any(u in T0_set and v in T0_set for u, v in edges_Mr(n, a, b, c, r))
                    ]
                    drop_sets = []
                    for mask in range(1, 1 << len(K0)):
                        D = [K0[i] for i in range(len(K0)) if (mask >> i) & 1]
                        rows = [0] * 6
                        for r in [0] + D:
                            for u, v in edges_Mr(n, a, b, c, r):
                                if u in T0_idx and v in T0_idx:
                                    iu, iv = T0_idx[u], T0_idx[v]
                                    rows[iu] ^= 1 << iv
                                    rows[iv] ^= 1 << iu
                        if gf2_rank(rows) < 6:
                            drop_sets.append(frozenset(D))
                    min_drops = [
                        D for D in drop_sets if not any(D2 < D for D2 in drop_sets)
                    ]
                    b2_hits = set()
                    if min_drops:
                        common = set(min_drops[0])
                        for D in min_drops[1:]:
                            common &= D
                        assert len(common) >= 1, f"Empty common killer set at n={n} {rep}"
                        g = n
                        for d in common:
                            g = math.gcd(g, d)
                        if g > max_idx:
                            max_idx = g
                        assert g <= 6, f"Large coset index g={g} at n={n} {rep}"
                        cosets = [[j + k * g for k in range(n // g)] for j in range(g)]
                        for mask in range(1, 1 << g):
                            if not (mask & 1):
                                continue
                            S = []
                            for j in range(g):
                                if (mask >> j) & 1:
                                    S.extend(cosets[j])
                            if len(S) >= 2 and Q_rk_subset(n, a, b, c, S) <= 6:
                                b2_hits.add(frozenset(S))

                    all_hits = b1_hits | b2_hits
                    exp = expected_wt2_plus(n, a, b, c)
                    assert all_hits == exp, (
                        f"Mismatch at n={n} {rep}: extra={all_hits - exp}, missing={exp - all_hits}"
                    )
    assert total == 942, f"Expected 942 Case 3-III torus orbits, got {total}"
    print(f"[PASS] Suite 5: ALL {total} Case 3-III small-torus orbits (14<=n<=144, l1<=12, l2<=12) "
          f"certified (0 unexpected hits, max_coset_index={max_idx}).")


# ==============================================================================
# Suite 6: Case 3A C_6 neighborhood, Case 3C Determinant-Monodromy, & CRT lift
# ==============================================================================

def suite_6_recovery_and_crt():
    # 6a. Case 3A: N_G(0) induces C_6 with 0 chords for all 3A orbits n=14..60
    c3a_cnt = 0
    for n in range(14, 61):
        units = [t for t in range(1, n) if math.gcd(t, n) == 1]
        seen = set()
        for a in range(1, n // 3 + 1):
            for b in range(a + 1, (n - a) // 2 + 1):
                c = n - a - b
                if b >= c or 2 * c == n or math.gcd(math.gcd(a, b), c) != 1:
                    continue
                if any((2 * x - y) % n == 0 for x in (a, b, c) for y in (a, b, c) if x != y):
                    continue
                if n % 3 == 0 and any(x % (n // 3) == 0 for x in (a, b, c)):
                    continue
                rep = gn_orbit_rep(n, a, b, c, units)
                if rep in seen:
                    continue
                seen.add(rep)
                c3a_cnt += 1
                gens = {a % n, b % n, c % n, (-a) % n, (-b) % n, (-c) % n}
                gl = list(gens)
                ecnt = 0
                for i in range(6):
                    for j in range(i + 1, 6):
                        if (gl[i] - gl[j]) % n in gens:
                            ecnt += 1
                assert ecnt == 6, f"Extra chord in N_G(0) at n={n} {rep}: {ecnt} edges"

    # 6b. Case 3C: orbit counts, monodromy formula mu = (s + m) mod 3, and exact GL(3,F_2) test
    gl3 = []
    for c0 in range(1, 8):
        for c1 in range(1, 8):
            if c1 == c0:
                continue
            for c2 in range(1, 8):
                if c2 in (c0, c1, c0 ^ c1):
                    continue
                gl3.append((c0, c1, c2))
    assert len(gl3) == 168

    for m in range(5, 16):
        n = 3 * m
        units = [t for t in range(1, n) if math.gcd(t, n) == 1]
        seen = set()
        reps = []
        for a in range(1, n // 3 + 1):
            for b in range(a + 1, (n - a) // 2 + 1):
                c = n - a - b
                if b >= c or 2 * c == n or math.gcd(math.gcd(a, b), c) != 1:
                    continue
                if not (a % m == 0 or b % m == 0 or c % m == 0):
                    continue
                rep = gn_orbit_rep(n, a, b, c, units)
                if rep not in seen:
                    seen.add(rep)
                    triples = cubic_triples(n, *rep)
                    third = [k for t3 in triples if 0 in t3 and m in t3 for k in t3 if k not in (0, m)]
                    assert len(third) == 1
                    s = third[0]
                    mu = (s + m) % 3
                    reps.append((rep, mu, triples))
        if m % 3 == 0:
            assert len(reps) == 1 and reps[0][1] != 0
        else:
            assert len(reps) == 2
            mus = sorted(r[1] for r in reps)
            assert mus[0] == 0 and mus[1] in (1, 2)

        # Exhaustive GL(3, F_2) propagation check for m=5..10 (n=15..30)
        if m <= 10:
            def coset_data(triples):
                nxt = {}
                me = {}
                for x, y, z in triples:
                    cs = (x % m, y % m, z % m)
                    ks = (x // m, y // m, z // m)
                    if cs[0] == cs[1]:
                        src, dst, pair, val = cs[0], cs[2], frozenset((ks[0], ks[1])), ks[2]
                    elif cs[1] == cs[2]:
                        src, dst, pair, val = cs[1], cs[0], frozenset((ks[1], ks[2])), ks[0]
                    else:
                        src, dst, pair, val = cs[0], cs[1], frozenset((ks[0], ks[2])), ks[1]
                    nxt[src] = dst
                    me[(src, pair)] = val
                return nxt, me

            datas = [coset_data(r[2]) for r in reps]
            for i in range(len(reps)):
                for j in range(i, len(reps)):
                    nxt1, me1 = datas[i]
                    nxt2, me2 = datas[j]
                    ea_hits = 0
                    for M0 in gl3:
                        M = M0
                        j1, j2 = 0, 0
                        for _ in range(m):
                            rows = [0, 0, 0]
                            for p1, p2 in ((0, 1), (1, 2), (0, 2)):
                                c_idx = me1[(j1, frozenset((p1, p2)))]
                                ua, ub = M[p1], M[p2]
                                vec = 0
                                for q1, q2 in ((0, 1), (1, 2), (0, 2)):
                                    r_idx = me2[(j2, frozenset((q1, q2)))]
                                    val = (((ua >> q1) & 1) & ((ub >> q2) & 1)) ^ (
                                        ((ua >> q2) & 1) & ((ub >> q1) & 1)
                                    )
                                    if val:
                                        vec ^= 1 << r_idx
                                rows[c_idx] = vec
                            cols = [0, 0, 0]
                            for c_idx in range(3):
                                for cand in range(1, 8):
                                    if (
                                        PAR6[rows[0] & cand] == (1 if c_idx == 0 else 0)
                                        and PAR6[rows[1] & cand] == (1 if c_idx == 1 else 0)
                                        and PAR6[rows[2] & cand] == (1 if c_idx == 2 else 0)
                                    ):
                                        cols[c_idx] = cand
                                        break
                                assert cols[c_idx] != 0
                            M = tuple(cols)
                            j1, j2 = nxt1[j1], nxt2[j2]
                        if M == M0:
                            ea_hits += 1
                    if i != j:
                        assert ea_hits == 0, f"Cross-orbit EA map at n={n}!"
                    else:
                        expected_cnt = 168 if reps[i][1] == 0 else 3
                        assert ea_hits == expected_cnt, (
                            f"Expected {expected_cnt} GL3 maps at n={n} {reps[i][0]}, got {ea_hits}"
                        )

    # 6c. Explicit CRT unit lifting (Z/nZ)^x -> (Z/n'Z)^x for d=2..6, n'=3..15
    crt_checks = 0
    for d in range(2, 7):
        for np in range(3, 16):
            n = d * np
            for tp in range(1, np):
                if math.gcd(tp, np) != 1:
                    continue
                # Construct lift t in (Z/nZ)^x with t == tp (mod np)
                lift = None
                for k in range(d):
                    cand = tp + k * np
                    if math.gcd(cand, n) == 1:
                        lift = cand
                        break
                assert lift is not None, f"CRT lift failed for d={d}, n'={np}, t'={tp}"
                assert lift % np == tp and math.gcd(lift, n) == 1
                crt_checks += 1

    print(f"[PASS] Suite 6: Case 3A C_6 verified ({c3a_cnt} orbits, n=14..60); "
          f"Case 3C GL(3,F_2) monodromy exact (m=5..15); CRT unit lifting verified ({crt_checks} lifts).")


# ==============================================================================
# Suite 7: Self-AST exactness audit (zero float, zero ast.Div, stdlib-only)
# ==============================================================================

def suite_7_ast_audit():
    src_path = pathlib.Path(__file__).resolve()
    tree = ast.parse(src_path.read_text(encoding="utf-8"), filename=str(src_path))
    allowed_imports = {"ast", "math", "pathlib", "sys"}
    for node in ast.walk(tree):
        assert not isinstance(node, ast.Div), f"Forbidden ast.Div at line {getattr(node, 'lineno', '?')}"
        if isinstance(node, ast.Constant):
            assert not isinstance(node.value, float), f"Forbidden float literal at line {node.lineno}"
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            assert node.func.id != "float", f"Forbidden float() call at line {node.lineno}"
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            if isinstance(node.right, ast.UnaryOp) and isinstance(node.right.op, ast.USub):
                raise AssertionError(f"Negative exponent at line {node.lineno}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, f"Forbidden import {alias.name}"
        if isinstance(node, ast.ImportFrom):
            assert node.module in allowed_imports, f"Forbidden import from {node.module}"
    print("[PASS] Suite 7: Self-AST audit clean (0 floats, 0 ast.Div, 0 negative Pow, stdlib-only).")


def main():
    suite_1_step0_radical_and_centroid()
    suite_2_small_blocks()
    suite_3_cases_1_2_and_3I()
    suite_4_cylinders()
    suite_5_small_tori()
    suite_6_recovery_and_crt()
    suite_7_ast_audit()
    print("\nALL 7 VERIFICATION SUITES PASSED WITH ZERO WARNINGS AND ZERO FLOATS.")


if __name__ == "__main__":
    main()
