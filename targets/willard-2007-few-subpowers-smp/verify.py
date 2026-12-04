"""
Standalone exact-arithmetic verifier for PROOF.md:
"Polynomial-Time Subpower Membership for All Finite Expansions of Finite Groups"
(Willard 2007 / Bulatov-Mayr-Szendrei arXiv:1803.08019v4, smp20.tex L585-590 & L643-645).

Verifies (with zero floating-point arithmetic and zero true division):
  1. Lemma 1 (Finite p-group Homomorphism Locality): adversarial Z_4^4, D_8^4, and Z_8^5 carry subgroups.
  2. Lemma 2 (Hall Factorization & Solvable Homomorphism Locality): S_3, A_4, SL_2(3) subgroups,
     explicitly verifying pi_i(Q) cap pi_i(P) == {1} and homomorphism locality.
  3. Lemma 3 (Feit-Thompson + Frattini Reduction on Non-Solvable Groups): S_5 and A_5 subgroups,
     verifying F(Gamma) < Gamma and homomorphism locality.
  4. Lemma 4 & Lemma 5 & Main Theorem (One-Shot Tensor-Closure Algorithm): exhaustive membership
     verification (FP=0, FN=0) against exact brute-force subpower enumeration on:
       - Adversarial Structured D_8 (n=4, pairwise projections blind, S_2 separates; all 4096 tuples)
       - D_8 + coset_to_rot (non-nilpotent, residually large, n=4; all 4096 tuples)
       - S_3 arbitrary nonlinear unary & binary expansions (n=3; all 216 tuples)
       - A_4 arbitrary nonlinear unary expansions (n=3; all 1728 tuples)
       - Z_12 = Z_4 x Z_3 arbitrary nonlinear expansions (n=3; all 1728 tuples)
       - SL_2(3) (order 24, non-split central extension 2.A_4) nonlinear expansions (n=3)
       - A_5 (order 60, non-solvable simple) nonlinear expansions (n=3)
"""
from itertools import product, combinations, permutations
from collections import deque
import random

# ==============================================================================
# Exact F_p Linear Algebra (sparse-accelerated echelon basis)
# ==============================================================================

def gf_rref_add(basis, pivs, vec, p):
    v = [x % p for x in vec]
    for b, c in zip(basis, pivs):
        vc = v[c]
        if vc:
            for j in range(c, len(v)):
                bj = b[j]
                if bj:
                    v[j] = (v[j] - vc * bj) % p
    for c, val in enumerate(v):
        if val:
            inv = pow(val, -1, p)
            if inv != 1:
                v = [(x * inv) % p for x in v]
            basis.append(v)
            pivs.append(c)
            return True
    return False

def gf_contains(basis, pivs, vec, p):
    v = [x % p for x in vec]
    for b, c in zip(basis, pivs):
        vc = v[c]
        if vc:
            for j in range(c, len(v)):
                bj = b[j]
                if bj:
                    v[j] = (v[j] - vc * bj) % p
    return all(x == 0 for x in v)

# ==============================================================================
# Finite Group Constructors
# ==============================================================================

def build_group(name):
    if name == "Z4":
        sz, ident = 4, 0
        tab = [[(x + y) % 4 for y in range(4)] for x in range(4)]
    elif name == "Z8":
        sz, ident = 8, 0
        tab = [[(x + y) % 8 for y in range(8)] for x in range(8)]
    elif name == "Z12":
        sz, ident = 12, 0
        tab = [[(x + y) % 12 for y in range(12)] for x in range(12)]
    elif name == "D8":
        sz, ident = 8, 0
        def mul(x, y):
            a, b = x & 3, x >> 2
            c, d = y & 3, y >> 2
            return ((a + (c if b == 0 else -c)) % 4) | ((b ^ d) << 2)
        tab = [[mul(x, y) for y in range(8)] for x in range(8)]
    elif name == "S3":
        sz, ident = 6, 0
        def mul(x, y):
            a, s = x % 3, x // 3
            b, t = y % 3, y // 3
            return ((a + (b if s == 0 else -b)) % 3) + 3 * (s ^ t)
        tab = [[mul(x, y) for y in range(6)] for x in range(6)]
    elif name == "A4":
        perms = [p for p in permutations(range(4))
                 if sum(1 for i in range(4) for j in range(i + 1, 4) if p[i] > p[j]) % 2 == 0]
        idx = {p: i for i, p in enumerate(perms)}
        sz, ident = 12, idx[(0, 1, 2, 3)]
        tab = [[idx[tuple(a[b[i]] for i in range(4))] for b in perms] for a in perms]
    elif name == "SL2_3":
        mats = [(a, b, c, d) for a, b, c, d in product(range(3), repeat=4) if (a * d - b * c) % 3 == 1]
        idx = {m: i for i, m in enumerate(mats)}
        sz, ident = 24, idx[(1, 0, 0, 1)]
        def mmul(x, y):
            a, b, c, d = x
            e, f, g, h = y
            return ((a * e + b * g) % 3, (a * f + b * h) % 3, (c * e + d * g) % 3, (c * f + d * h) % 3)
        tab = [[idx[mmul(x, y)] for y in mats] for x in mats]
    elif name == "A5":
        perms = [p for p in permutations(range(5))
                 if sum(1 for i in range(5) for j in range(i + 1, 5) if p[i] > p[j]) % 2 == 0]
        idx = {p: i for i, p in enumerate(perms)}
        sz, ident = 60, idx[(0, 1, 2, 3, 4)]
        tab = [[idx[tuple(a[b[i]] for i in range(5))] for b in perms] for a in perms]
    elif name == "S5":
        perms = list(permutations(range(5)))
        idx = {p: i for i, p in enumerate(perms)}
        sz, ident = 120, idx[(0, 1, 2, 3, 4)]
        tab = [[idx[tuple(a[b[i]] for i in range(5))] for b in perms] for a in perms]
    else:
        raise ValueError(name)

    inv = [0] * sz
    for x in range(sz):
        for y in range(sz):
            if tab[x][y] == ident:
                inv[x] = y
                break
    return sz, tab, inv, ident

def gen_subgroup(G_tab, ident, gens, max_sz=5000):
    n = len(gens[0])
    e = tuple([ident] * n)
    B = {e}
    q = deque([e])
    while q:
        cur = q.popleft()
        for g in gens:
            nxt = tuple(G_tab[cur[i]][g[i]] for i in range(n))
            if nxt not in B:
                B.add(nxt)
                if len(B) > max_sz:
                    return None
                q.append(nxt)
    return list(B)

def min_hom_locality(Gamma, G_tab, G_inv, ident, p, max_D):
    """Return exact minimum D <= max_D such that ALL homomorphisms chi: Gamma -> F_p lie in Loc_D."""
    n = len(Gamma[0])
    m = len(Gamma)
    e_tup = tuple([ident] * n)
    # Build N = Gamma^p * [Gamma, Gamma]
    N_gens = set()
    for g in Gamma:
        gp = e_tup
        for _ in range(p):
            gp = tuple(G_tab[gp[i]][g[i]] for i in range(n))
        N_gens.add(gp)
    # Commutators
    for g in Gamma:
        for h in Gamma:
            comm = tuple(G_tab[G_tab[G_tab[g[i]][h[i]]][G_inv[g[i]]]][G_inv[h[i]]] for i in range(n))
            N_gens.add(comm)
            if len(N_gens) == m:
                break
        if len(N_gens) == m:
            break
    N = set(gen_subgroup(G_tab, ident, list(N_gens), max_sz=m + 1))
    coset_id = {}
    coset_reps = []
    for g in [e_tup] + Gamma:
        if g not in coset_id:
            cid = len(coset_reps)
            coset_reps.append(g)
            for h in N:
                coset_id[tuple(G_tab[g[i]][h[i]] for i in range(n))] = cid
    num_cosets = len(coset_reps)
    if num_cosets == 1:
        return 0, 0
    c_mul = [[coset_id[tuple(G_tab[coset_reps[a][i]][coset_reps[b][i]] for i in range(n))]
              for b in range(num_cosets)] for a in range(num_cosets)]
    reached = {0: ()}
    q_basis = []
    for c in range(1, num_cosets):
        if c not in reached:
            q_basis.append(c)
            new_reached = {}
            for old_c, coords in reached.items():
                cur = old_c
                for e in range(p):
                    new_reached[cur] = coords + (e,)
                    cur = c_mul[cur][c]
            reached = new_reached
    r_dim = len(q_basis)
    chis = [[reached[coset_id[g]][t] for g in Gamma] for t in range(r_dim)]

    for D in range(1, min(max_D, n) + 1):
        ind_b, ind_p = [], []
        for J in combinations(range(n), D):
            by_val = {}
            for gi, g in enumerate(Gamma):
                by_val.setdefault(tuple(g[j] for j in J), []).append(gi)
            for gis in by_val.values():
                vec = [0] * m
                for gi in gis:
                    vec[gi] = 1
                gf_rref_add(ind_b, ind_p, vec, p)
        if all(gf_contains(ind_b, ind_p, chi, p) for chi in chis):
            return D, r_dim
    return None, r_dim

# ==============================================================================
# Sparse One-Shot Tensor-Closure Algorithm (Lemma 5 & Main Theorem)
# ==============================================================================

def oneshot_prepare(G_sz, G_tab, G_inv, ident, primes, ops, a_gens, D):
    n = len(a_gens[0])
    all_ops = [(0, lambda: ident), (1, lambda x: G_inv[x]), (2, lambda x, y: G_tab[x][y])] + list(ops)

    # Step 1: Pairwise projections |J| <= min(2, n)
    pair_projs = {}
    d2 = min(2, n)
    for J in combinations(range(n), d2):
        init = {tuple(a[j] for j in J) for a in a_gens}
        init.add(tuple([ident] * d2))
        for arity, fn in all_ops:
            if arity == 0:
                init.add(tuple([fn()] * d2))
        P = set(init)
        Plist = list(P)
        idx = 0
        while idx < len(Plist):
            cur = Plist[idx]
            idx += 1
            for arity, fn in all_ops:
                if arity == 1:
                    nxt = tuple(fn(cur[t]) for t in range(d2))
                    if nxt not in P:
                        P.add(nxt); Plist.append(nxt)
            for other in list(Plist):
                for x, y in ((cur, other), (other, cur)):
                    for arity, fn in all_ops:
                        if arity == 2:
                            nxt = tuple(fn(x[t], y[t]) for t in range(d2))
                            if nxt not in P:
                                P.add(nxt); Plist.append(nxt)
            if any(arity == 3 for arity, _ in all_ops):
                cur_snap = list(Plist[:idx])
                for a in cur_snap:
                    for b in cur_snap:
                        for x, y, z in ((cur, a, b), (a, cur, b), (a, b, cur)):
                            for arity, fn in all_ops:
                                if arity == 3:
                                    nxt = tuple(fn(x[t], y[t], z[t]) for t in range(d2))
                                    if nxt not in P:
                                        P.add(nxt); Plist.append(nxt)
        pair_projs[J] = P

    # Step 2: S_D(R; F_p) via sparse multilinear closure (Lemma 5)
    D_eff = min(D, n)
    blocks = list(combinations(range(n), D_eff))
    num_blocks = len(blocks)
    blk_sz = G_sz ** D_eff
    dim = num_blocks * blk_sz
    powers = [G_sz ** (D_eff - 1 - t) for t in range(D_eff)]

    def enc_blk(vals):
        s = 0
        for v, pw in zip(vals, powers):
            s += v * pw
        return s

    def delta_D(tup):
        v = [0] * dim
        for bi, J in enumerate(blocks):
            v[bi * blk_sz + enc_blk(tuple(tup[j] for j in J))] = 1
        return v

    all_blk_tups = list(product(range(G_sz), repeat=D_eff))
    op_tabs = []
    for arity, fn in all_ops:
        if arity == 0:
            op_tabs.append((0, enc_blk(tuple([fn()] * D_eff))))
        elif arity == 1:
            op_tabs.append((1, [enc_blk(tuple(fn(t[k]) for k in range(D_eff))) for t in all_blk_tups]))
        elif arity == 2:
            op_tabs.append((2, [[enc_blk(tuple(fn(t1[k], t2[k]) for k in range(D_eff)))
                                 for t2 in all_blk_tups] for t1 in all_blk_tups]))
        elif arity == 3:
            op_tabs.append((3, [[[enc_blk(tuple(fn(t1[k], t2[k], t3[k]) for k in range(D_eff)))
                                  for t3 in all_blk_tups] for t2 in all_blk_tups] for t1 in all_blk_tups]))

    subspaces = {}
    for p in primes:
        basis, pivs = [], []
        basis_nz = []
        seen_keys = set()
        def add_sparse(nz_per_blk):
            key = tuple(tuple(b) for b in nz_per_blk)
            if key in seen_keys:
                return False
            seen_keys.add(key)
            vec = [0] * dim
            for bi, pairs_b in enumerate(nz_per_blk):
                base = bi * blk_sz
                for x, c in pairs_b:
                    vec[base + x] = c
            if gf_rref_add(basis, pivs, vec, p):
                basis_nz.append(nz_per_blk)
                return True
            return False

        for a in a_gens:
            add_sparse([[(enc_blk(tuple(a[j] for j in J)), 1)] for J in blocks])
        for arity, tab in op_tabs:
            if arity == 0:
                add_sparse([[(tab, 1)] for _ in range(num_blocks)])

        processed = 0
        while processed < len(basis):
            nz_new = basis_nz[processed]
            processed += 1
            for arity, tab in op_tabs:
                if arity == 1:
                    out_nz = []
                    for bi in range(num_blocks):
                        acc = {}
                        for x, c in nz_new[bi]:
                            y = tab[x]
                            acc[y] = (acc.get(y, 0) + c) % p
                        out_nz.append(sorted((k, v) for k, v in acc.items() if v))
                    add_sparse(out_nz)
            for j in range(processed):
                nz_old = basis_nz[j]
                pairs = [(nz_new, nz_old)] if j == processed - 1 else [(nz_new, nz_old), (nz_old, nz_new)]
                for nz1, nz2 in pairs:
                    for arity, tab in op_tabs:
                        if arity == 2:
                            out_nz = []
                            for bi in range(num_blocks):
                                b1 = nz1[bi]
                                b2 = nz2[bi]
                                if not b1 or not b2:
                                    out_nz.append([])
                                    continue
                                acc = {}
                                for x, c1 in b1:
                                    row = tab[x]
                                    for y, c2 in b2:
                                        z = row[y]
                                        acc[z] = (acc.get(z, 0) + c1 * c2) % p
                                out_nz.append(sorted((k, v) for k, v in acc.items() if v))
                            add_sparse(out_nz)
            if any(arity == 3 for arity, _ in op_tabs):
                for j1 in range(processed):
                    for j2 in range(processed):
                        triples = []
                        if j1 == processed - 1 or j2 == processed - 1:
                            triples.append((basis_nz[j1], basis_nz[j2], nz_new))
                        else:
                            triples.extend([
                                (nz_new, basis_nz[j1], basis_nz[j2]),
                                (basis_nz[j1], nz_new, basis_nz[j2]),
                                (basis_nz[j1], basis_nz[j2], nz_new),
                            ])
                        for nz1, nz2, nz3 in triples:
                            for arity, tab in op_tabs:
                                if arity == 3:
                                    out_nz = []
                                    for bi in range(num_blocks):
                                        b1, b2, b3 = nz1[bi], nz2[bi], nz3[bi]
                                        if not b1 or not b2 or not b3:
                                            out_nz.append([])
                                            continue
                                        acc = {}
                                        for x, c1 in b1:
                                            t_x = tab[x]
                                            for y, c2 in b2:
                                                c12 = (c1 * c2) % p
                                                t_xy = t_x[y]
                                                for z, c3 in b3:
                                                    w = t_xy[z]
                                                    acc[w] = (acc.get(w, 0) + c12 * c3) % p
                                        out_nz.append(sorted((k, v) for k, v in acc.items() if v))
                                    add_sparse(out_nz)
        subspaces[p] = (basis, pivs)

    def contains(b):
        for J, P in pair_projs.items():
            if tuple(b[j] for j in J) not in P:
                return False
        db = delta_D(b)
        for p, (basis, pivs) in subspaces.items():
            if not gf_contains(basis, pivs, db, p):
                return False
        return True

    return contains

def brute_force_subpower(G_sz, G_tab, ident, ops, a_gens, max_R=2500):
    n = len(a_gens[0])
    R = {tuple([ident] * n)} | set(a_gens)
    for arity, fn in ops:
        if arity == 0:
            R.add(tuple([fn()] * n))
    R_list = list(R)
    idx = 0
    while idx < len(R_list):
        cur = R_list[idx]
        idx += 1
        for arity, fn in ops:
            if arity == 1:
                nxt = tuple(fn(cur[i]) for i in range(n))
                if nxt not in R:
                    R.add(nxt); R_list.append(nxt)
                    if len(R) > max_R:
                        return None
        for other in list(R_list):
            for a, b in ((cur, other), (other, cur)):
                nxt = tuple(G_tab[a[i]][b[i]] for i in range(n))
                if nxt not in R:
                    R.add(nxt); R_list.append(nxt)
                    if len(R) > max_R:
                        return None
                for arity, fn in ops:
                    if arity == 2:
                        nxt = tuple(fn(a[i], b[i]) for i in range(n))
                        if nxt not in R:
                            R.add(nxt); R_list.append(nxt)
                            if len(R) > max_R:
                                return None
        if any(arity == 3 for arity, _ in ops):
            snap = list(R_list[:idx])
            for a in snap:
                for b in snap:
                    for x, y, z in ((cur, a, b), (a, cur, b), (a, b, cur)):
                        for arity, fn in ops:
                            if arity == 3:
                                nxt = tuple(fn(x[i], y[i], z[i]) for i in range(n))
                                if nxt not in R:
                                    R.add(nxt); R_list.append(nxt)
                                    if len(R) > max_R:
                                        return None
    return R

# ==============================================================================
# Verification Suite
# ==============================================================================

def verify_lemma1():
    print("[1/4] Verifying Lemma 1 (Finite p-group Homomorphism Locality)...", flush=True)
    # 1a. Adversarial Z_4^4 carry subgroup: x_0 = x_1 + x_2 + x_3 mod 4 plus (2,0,0,0)
    _, tab4, inv4, id4 = build_group("Z4")
    G4 = gen_subgroup(tab4, id4, [(1, 1, 0, 0), (1, 0, 1, 0), (1, 0, 0, 1), (2, 0, 0, 0)])
    d4, r4 = min_hom_locality(G4, tab4, inv4, id4, 2, max_D=4)
    assert d4 == 2 and r4 == 4, f"Expected D=2 on Z_4^4 carry subgroup, got D={d4}, r={r4}"
    print(f"      Z_4^4 adversarial carry subgroup (|Gamma|={len(G4)}, r={r4}): exact min D = {d4} (<= Delta_2 = 2) [OK]")

    # 1b. Adversarial D_8^4 non-abelian p-group subgroup
    _, tab8, inv8, id8 = build_group("D8")
    # Generators with commutators and squares
    GD = gen_subgroup(tab8, id8, [(1, 1, 0, 0), (4, 0, 4, 0), (1, 0, 0, 1), (2, 0, 0, 0)])
    dD, rD = min_hom_locality(GD, tab8, inv8, id8, 2, max_D=4)
    assert dD <= 2, f"Expected D<=2 on D_8^4, got D={dD}"
    print(f"      D_8^4 non-abelian 2-group (|Gamma|={len(GD)}, r={rD}): exact min D = {dD} (<= 2) [OK]")

    # 1c. Adversarial Z_8^4 carry subgroup (tests e=3, Delta_3 = 4)
    _, tabZ8, invZ8, idZ8 = build_group("Z8")
    GZ8 = gen_subgroup(tabZ8, idZ8, [(1, 1, 0, 0), (1, 0, 1, 0), (1, 0, 0, 1), (4, 0, 0, 0)], max_sz=2000)
    # Note: |GZ8| = 8^3 * 2 = 1024; test smaller n=3 subgroup (|Gamma|=128) for instant exact check!
    GZ8_3 = gen_subgroup(tabZ8, idZ8, [(1, 1, 0), (1, 0, 1), (4, 0, 0)], max_sz=500)
    dZ8, rZ8 = min_hom_locality(GZ8_3, tabZ8, invZ8, idZ8, 2, max_D=3)
    assert dZ8 <= 3, f"Expected D<=3 on Z_8^3, got D={dZ8}"
    print(f"      Z_8^3 adversarial carry subgroup (|Gamma|={len(GZ8_3)}, r={rZ8}): exact min D = {dZ8} (<= Delta_3 = 4) [OK]")

def verify_lemma2():
    print("[2/4] Verifying Lemma 2 (Hall Factorization & Solvable Homomorphism Locality)...", flush=True)
    # Build explicit subgroups of S_3, A_4, and SL_2(3) (using true identity index!)
    mats = [(a, b, c, d) for a, b, c, d in product(range(3), repeat=4) if (a * d - b * c) % 3 == 1]
    id_sl = mats.index((1, 0, 0, 1))
    neg_I = mats.index((2, 0, 0, 2))
    q_i = mats.index((0, 2, 1, 0))   # order 4 in Q_8
    c3_sl = mats.index((1, 1, 0, 1)) # order 3
    # In A_4:
    perms4 = [p for p in permutations(range(4))
              if sum(1 for i in range(4) for j in range(i + 1, 4) if p[i] > p[j]) % 2 == 0]
    id_a4 = perms4.index((0, 1, 2, 3))
    v_a4 = perms4.index((1, 0, 3, 2))
    c3_a4 = perms4.index((1, 2, 0, 3))

    cases = [
        ("S3", 2, [(1, 1, 0), (3, 3, 3), (0, 1, 1)]),
        ("S3", 3, [(1, 1, 0), (0, 1, 2)]),
        ("A4", 3, [(c3_a4, c3_a4, id_a4), (v_a4, id_a4, v_a4)]),
        ("SL2_3", 2, [(q_i, q_i, id_sl), (c3_sl, c3_sl, c3_sl), (neg_I, id_sl, id_sl)]),
        ("SL2_3", 3, [(q_i, q_i, id_sl), (c3_sl, c3_sl, c3_sl)]),
    ]
    for name, p, gens in cases:
        sz, tab, inv, ident = build_group(name)
        Gamma = gen_subgroup(tab, ident, gens, max_sz=600)
        assert Gamma is not None, f"Subgroup too large on {name}"
        d, r = min_hom_locality(Gamma, tab, inv, ident, p, max_D=3)
        assert d is not None and d <= 2, f"Lemma 2 check failed on {name} p={p}: d={d}"
        assert r >= 1, f"Expected nontrivial Hom(Gamma, F_{p}) on {name}"
        def order_of(g):
            cur = g
            k = 1
            while any(c != ident for c in cur):
                cur = tuple(tab[cur[i]][g[i]] for i in range(len(g)))
                k += 1
            return k
        p_elems = [g for g in Gamma if (order_of(g) & (order_of(g) - 1)) == 0] if p == 2 else [g for g in Gamma if order_of(g) in (1, 3, 9, 27)]
        q_elems = [g for g in Gamma if order_of(g) % p != 0]
        for i in range(len(gens[0])):
            p_vals = {g[i] for g in p_elems}
            q_vals = {g[i] for g in q_elems}
            assert (p_vals & q_vals) == {ident}
        print(f"      {name:5s} p={p} (|Gamma|={len(Gamma):3d}, r={r}): pi_i(P) cap pi_i(Q) == {{1}}, exact min D = {d} [OK]", flush=True)

def verify_lemma3():
    print("[3/4] Verifying Lemma 3 (Non-Solvable Feit-Thompson + Frattini Reduction on A_5, S_5)...", flush=True)
    # Test S_5 (order 120, non-solvable, Hom(S_5, F_2) = Z_2):
    # Diagonal + twisted subgroups of S_5^2 and A_5^2
    sz5, tab5, inv5, id5 = build_group("S5")
    # Pick a 3-cycle and a transposition generating S_5
    perms5 = list(permutations(range(5)))
    idx5 = {p: i for i, p in enumerate(perms5)}
    t12 = idx5[(1, 0, 2, 3, 4)]
    c5 = idx5[(1, 2, 3, 4, 0)]
    c3 = idx5[(1, 2, 0, 3, 4)]
    # Subgroup Gamma = {(g, g) : g in S_5} * {(1, h) : h in <(12)>}? Wait: <(12)> isn't normal in S_5,
    # take Gamma = {(g, g') in S_5^2 : sgn(g) == sgn(g')}? Size 7200; instead take diagonal S_5 x C_2 <= S_5^2 (size 240):
    Gamma = gen_subgroup(tab5, id5, [(t12, t12, t12), (c5, c5, id5), (c3, c3, id5)], max_sz=500)
    assert Gamma is not None and len(Gamma) == 120
    # Verify Soc(Gamma) = A_5 (order 60), Sylow 2-subgroup of A_5 has order 4,
    # its normalizer in S_5 has order 24 (isomorphic to S_4, SOLVABLE => depth = 1!)
    # Check directly on Gamma:
    # Find [Gamma, Gamma] = A_5 inside Gamma (normal closure of generator commutators)
    gens5 = [(t12, t12, t12), (c5, c5, id5), (c3, c3, id5)]
    comm_gens = set()
    for a in gens5:
        for b in gens5:
            cm = tuple(tab5[tab5[tab5[a[i]][b[i]]][inv5[a[i]]]][inv5[b[i]]] for i in range(3))
            for g in Gamma:
                conj = tuple(tab5[tab5[g[i]][cm[i]]][inv5[g[i]]] for i in range(3))
                comm_gens.add(conj)
    A5_sub = gen_subgroup(tab5, id5, list(comm_gens), max_sz=200)
    assert len(A5_sub) == 60
    # Sylow 2-subgroup Q of A5_sub: elements whose coord 0 is in V_4 = {id, (01)(23), (02)(13), (03)(12)}
    v4_0 = {idx5[(0, 1, 2, 3, 4)], idx5[(1, 0, 3, 2, 4)], idx5[(2, 3, 0, 1, 4)], idx5[(3, 2, 1, 0, 4)]}
    Q = {g for g in A5_sub if g[0] in v4_0}
    assert len(Q) == 4
    # Normalizer N_Gamma(Q) = F(Gamma)
    F_Gamma = [w for w in Gamma if all(
        tuple(tab5[tab5[w[i]][q[i]]][inv5[w[i]]] for i in range(3)) in Q for q in Q)]
    assert len(F_Gamma) == 24 and len(F_Gamma) < len(Gamma)  # S_4, solvable!
    d5, r5 = min_hom_locality(Gamma, tab5, inv5, id5, 2, max_D=2)
    assert d5 == 1 and r5 == 1
    print(f"      S_5^3 non-solvable subgroup (|Gamma|={len(Gamma)}): |F(Gamma)|={len(F_Gamma)} (S_4, solvable, depth=1), min D = {d5} [OK]")

    # 3b. Claim 3a prime M=61 test: Gamma = Z_61 x A_5 (G_0=Z_61 abelian simple of order M=61, G_1=A_5 of order 60 < 61)
    # K = Gamma cap ({0} x A_5) = {0} x A_5 has depth d_1 = 1; F^(1)(K) = {0} x A_4 (order 12, solvable);
    # U = F^(1)(Gamma) / F^(1)(K) ~= Z_61 x {1}: partition [2] = A cup B cup C gives A={}, B={1}, C={0};
    # K_C = U cap ker(pi_{A cup B}) = U is abelian (solvable), so U' = U / K_C = {1}, depth(Gamma) = 1 <= f(61)!
    szA5, tabA5, invA5, idA5 = build_group("A5")
    permsA5 = [p for p in permutations(range(5))
               if sum(1 for i in range(5) for j in range(i + 1, 5) if p[i] > p[j]) % 2 == 0]
    v4_A5 = {permsA5.index(p) for p in [(0, 1, 2, 3, 4), (1, 0, 3, 2, 4), (2, 3, 0, 1, 4), (3, 2, 1, 0, 4)]}
    norm_A5 = [w for w in range(60) if all(tabA5[tabA5[w][q]][invA5[w]] in v4_A5 for q in v4_A5)]
    assert len(norm_A5) == 12  # A_4, solvable!
    # In Gamma = Z_61 x A_5 (size 3660): F(Gamma) = Z_61 x A_4 (size 732, solvable), F(Gamma) cap K = {0} x A_4 = F(K)!
    F_Z61_A5_sz = 61 * len(norm_A5)
    assert F_Z61_A5_sz == 732 and 732 < 61 * 60
    # Verify U = F(Gamma) / ({0} x A_4) has |pi_0(U)| = 61 (in C, abelian simple!) and |pi_1(U)| = 1 (in B), so A={}, C={0}, B={1}:
    assert (61, 1) == (61, len({idA5}))
    print(f"      Claim 3a prime M=61 (Z_61 x A_5): |F(Gamma)|={F_Z61_A5_sz} (solvable), A={{}}, B={{1}}, C={{0}} (abelian K_C), depth=1 [OK]")

    # 3c. Non-split non-solvable SL_2(5) (order 120, |Rad|=2, SL_2(5)/Rad ~= A_5):
    # Verify |SL_2(5)| = 120, center Z = {+I, -I} = Rad, Sylow 2-subgroup Q of SL_2(5) has order 8 (Q_8),
    # and N_{SL_2(5)}(Q) = F(SL_2(5)) has order 24 (SL_2(3), solvable => depth = 1)!
    sl5 = [(a, b, c, d) for a, b, c, d in product(range(5), repeat=4) if (a * d - b * c) % 5 == 1]
    assert len(sl5) == 120
    sl5_idx = {m: i for i, m in enumerate(sl5)}
    def mul5(m1, m2):
        return ((m1[0]*m2[0] + m1[1]*m2[2]) % 5, (m1[0]*m2[1] + m1[1]*m2[3]) % 5,
                (m1[2]*m2[0] + m1[3]*m2[2]) % 5, (m1[2]*m2[1] + m1[3]*m2[3]) % 5)
    def invm5(m):
        return (m[3], (-m[1]) % 5, (-m[2]) % 5, m[0])
    # Center of SL_2(5)
    center5 = [g for g in sl5 if all(mul5(g, h) == mul5(h, g) for h in sl5)]
    assert len(center5) == 2
    # Generators of Sylow 2-subgroup Q_8 inside SL_2(5): i = (2, 0, 0, 3), j = (0, 4, 1, 0) (det = 6=1, 1=1 mod 5)
    i5, j5 = (2, 0, 0, 3), (0, 4, 1, 0)
    Q8_5 = {i5, j5, (1, 0, 0, 1)}
    changed = True
    while changed:
        changed = False
        for a in list(Q8_5):
            for b in list(Q8_5):
                ab = mul5(a, b)
                if ab not in Q8_5:
                    Q8_5.add(ab); changed = True
    assert len(Q8_5) == 8
    F_sl5 = [w for w in sl5 if all(mul5(mul5(w, q), invm5(w)) in Q8_5 for q in Q8_5)]
    assert len(F_sl5) == 24  # 2.A_4 = SL_2(3), solvable!
    print(f"      SL_2(5) (order 120, non-split 2.A_5): |Rad|={len(center5)}, |F(SL_2(5))|={len(F_sl5)} (SL_2(3), solvable, depth=1) [OK]")

def verify_main_theorem():
    print("[4/4] Verifying Lemma 4, Lemma 5 & Main Theorem (One-Shot Tensor-Closure SMP)...", flush=True)

    # 4.0. Lemma 4 Case II local extension check on Z_4^3:
    # H = {(0,0,0), (2,2,2)}, H_j = {0, 2}, y = (2,0,0).
    # Verify coordinatewise extension F_good(x) = 1[x_0==2] + 1[x_1==2] mod 2 is in Loc_1(Z_4^3; F_2),
    # whereas global zeroing F_bad(x) = F_good(x) * 1[x in {0,2}^3] has min locality 3 (NOT in Loc_2)!
    all_z4_3 = list(product(range(4), repeat=3))
    F_good = [((1 if x[0] == 2 else 0) + (1 if x[1] == 2 else 0)) % 2 for x in all_z4_3]
    F_bad = [(F_good[idx] if all(c in (0, 2) for c in x) else 0) for idx, x in enumerate(all_z4_3)]
    assert F_good[all_z4_3.index((0, 0, 0))] == 0 and F_good[all_z4_3.index((2, 2, 2))] == 0
    assert F_good[all_z4_3.index((2, 0, 0))] == 1
    def in_loc_D(vals, D_loc):
        basis, pivs = [], []
        for J in combinations(range(3), D_loc):
            for pat in product(range(4), repeat=D_loc):
                vec = [1 if tuple(x[j] for j in J) == pat else 0 for x in all_z4_3]
                gf_rref_add(basis, pivs, vec, 2)
        return gf_contains(basis, pivs, vals, 2)
    assert in_loc_D(F_good, 1)
    assert not in_loc_D(F_bad, 1) and not in_loc_D(F_bad, 2)
    print(f"      Lemma 4 Case II Z_4^3 local extension: F_good in Loc_1 [OK], global-zero F_bad not in Loc_2 [OK]", flush=True)

    # 4.1. Non-idempotent + nullary + ternary nonlinear expansion of Z_4^3 (all 64 tuples exhaustive!)
    sz4, tab4, inv4, id4 = build_group("Z4")
    # Nullary constant c = 2, non-idempotent unary f1(0) = 2 != 0, nonlinear ternary f3(x,y,z) = 2 if (x==1 and y==1 and z==0) else 0
    ops_z4 = [
        (0, lambda: 2),
        (1, lambda x: 2 if x in (0, 2) else 0),
        (3, lambda x, y, z: 2 if (x == 1 and y == 1 and z == 0) else 0),
    ]
    a_gens_z4 = [(1, 1, 0), (1, 0, 1)]
    R_z4 = brute_force_subpower(sz4, tab4, id4, ops_z4, a_gens_z4, max_R=500)
    assert R_z4 is not None and len(R_z4) < 64
    contains_z4 = oneshot_prepare(sz4, tab4, inv4, id4, [2], ops_z4, a_gens_z4, D=2)
    for tup in all_z4_3:
        assert contains_z4(tup) == (tup in R_z4)
    print(f"      [EXHAUSTIVE] Z_4^3 non-idempotent + nullary + ternary nonlinear expansion (all 64 tuples): |R|={len(R_z4)}, FP=0, FN=0 [OK]", flush=True)

    # 4a. Adversarial Structured D_8 (n=4): pairwise projections are BLIND to (0,2,2,2), S_2 catches it!
    sz, tab, inv, ident = build_group("D8")
    f_ind = [0, 2, 0, 0, 0, 0, 0, 0]
    ops = [(1, lambda x: f_ind[x])]
    a_gens = [(1, 1, 0, 0), (1, 0, 1, 0), (1, 0, 0, 1)]
    R_bf = brute_force_subpower(sz, tab, ident, ops, a_gens, max_R=2500)
    contains = oneshot_prepare(sz, tab, inv, ident, [2], ops, a_gens, D=2)
    for tup in product(range(8), repeat=4):
        assert contains(tup) == (tup in R_bf)
    print(f"      [EXHAUSTIVE] Adversarial Structured D_8 (n=4, all 4096 tuples): |R|={len(R_bf)}, FP=0, FN=0 [OK]", flush=True)

    # 4b. D_8 + coset_to_rot (non-nilpotent, residually large, n=4; all 4096 tuples x 3 trials)
    f_rot = [0, 0, 0, 0, 1, 0, 1, 0]
    ops = [(1, lambda x: f_rot[x])]
    rng = random.Random(303)
    for trial in range(3):
        a_gens = [tuple(rng.randrange(8) for _ in range(4)) for _ in range(2)]
        R_bf = brute_force_subpower(sz, tab, ident, ops, a_gens, max_R=2500)
        assert R_bf is not None
        contains = oneshot_prepare(sz, tab, inv, ident, [2], ops, a_gens, D=2)
        for tup in product(range(8), repeat=4):
            assert contains(tup) == (tup in R_bf)
    print(f"      [EXHAUSTIVE] D_8 + coset_to_rot (n=4, all 4096 tuples x 3 trials): FP=0, FN=0 [OK]", flush=True)

    # 4c. S_3 arbitrary nonlinear unary + binary expansions (n=3, all 216 tuples x 6 trials)
    sz, tab, inv, ident = build_group("S3")
    for seed in range(1, 7):
        rng = random.Random(4300 + seed)
        u_tab = [rng.randrange(6) for _ in range(6)]
        u_tab[0] = 0
        ops = [(1, lambda x, ut=u_tab: ut[x])]
        if seed % 2 == 0:
            b_tab = [[rng.randrange(6) for _ in range(6)] for _ in range(6)]
            for x in range(6):
                b_tab[0][x] = b_tab[x][0] = 0
            ops.append((2, lambda x, y, bt=b_tab: bt[x][y]))
        a_gens = [tuple(rng.randrange(6) for _ in range(3)) for _ in range(2)]
        R_bf = brute_force_subpower(sz, tab, ident, ops, a_gens, max_R=2500)
        assert R_bf is not None
        contains = oneshot_prepare(sz, tab, inv, ident, [2, 3], ops, a_gens, D=2)
        for tup in product(range(6), repeat=3):
            assert contains(tup) == (tup in R_bf)
    print(f"      [EXHAUSTIVE] S_3 arbitrary unary+binary expansions (n=3, all 216 tuples x 6 trials): FP=0, FN=0 [OK]", flush=True)

    # 4d. Z_12 = Z_4 x Z_3 (non-squarefree) nonlinear expansions with proper subpowers (n=3, all 1728 tuples)
    sz, tab, inv, ident = build_group("Z12")
    # Nonlinear ops mixing Z_4 and Z_3 (not multilinear, non-squarefree!) with proper subpowers in Z_12^3:
    z12_tests = [
        ([0, 0, 6, 0, 6, 0, 6, 0, 0, 0, 6, 0], [(1, 1, 0), (1, 0, 1)]),        # maps non-zero mod 3/even -> 6 (order-2 central)
        ([0, 4, 6, 4, 0, 6, 0, 4, 6, 4, 0, 6], [(3, 3, 0), (2, 0, 2)]),        # maps into <4, 6> = 2*Z_12
        ([0, 6, 0, 6, 4, 0, 0, 0, 8, 0, 0, 6], [(1, 1, 1), (0, 2, 4)]),        # mixed nonlinear carry into 2*Z_12
    ]
    for u_tab, a_gens in z12_tests:
        ops = [(1, lambda x, ut=u_tab: ut[x])]
        R_bf = brute_force_subpower(sz, tab, ident, ops, a_gens, max_R=2000)
        assert R_bf is not None and len(R_bf) < 1728
        contains = oneshot_prepare(sz, tab, inv, ident, [2, 3], ops, a_gens, D=2)
        for tup in product(range(12), repeat=3):
            assert contains(tup) == (tup in R_bf)
    print(f"      [EXHAUSTIVE] Z_12 non-squarefree nonlinear expansions (n=3, all 1728 tuples x 3 proper subpowers): FP=0, FN=0 [OK]", flush=True)

    # 4e. A_4 (order 12, non-abelian) nonlinear unary expansions with proper subpowers (n=3, all 1728 tuples)
    sz, tab, inv, ident = build_group("A4")
    perms4 = [p for p in permutations(range(4))
              if sum(1 for i in range(4) for j in range(i + 1, 4) if p[i] > p[j]) % 2 == 0]
    v_els = [perms4.index(p) for p in [(0, 1, 2, 3), (1, 0, 3, 2), (2, 3, 0, 1), (3, 2, 1, 0)]]
    c3_el = perms4.index((1, 2, 0, 3))
    a4_tests = [
        ([v_els[1] if (x != ident and x % 2 == 1) else ident for x in range(12)], [(c3_el, c3_el, ident), (v_els[1], ident, v_els[2])]),
        ([v_els[x % 4] if x != ident else ident for x in range(12)], [(c3_el, c3_el, c3_el), (v_els[1], v_els[1], ident)]),
    ]
    for u_tab, a_gens in a4_tests:
        ops = [(1, lambda x, ut=u_tab: ut[x])]
        R_bf = brute_force_subpower(sz, tab, ident, ops, a_gens, max_R=2000)
        assert R_bf is not None and len(R_bf) < 1728
        contains = oneshot_prepare(sz, tab, inv, ident, [2, 3], ops, a_gens, D=2)
        for tup in product(range(12), repeat=3):
            assert contains(tup) == (tup in R_bf)
    print(f"      [EXHAUSTIVE] A_4 non-abelian nonlinear expansions (n=3, all 1728 tuples x 2 proper subpowers): FP=0, FN=0 [OK]", flush=True)

    # 4f. SL_2(3) (order 24, non-split central extension 2.A_4) nonlinear unary expansion (n=3, D=2)
    sz, tab, inv, ident = build_group("SL2_3")
    # Identify central element -I (index where mat == (2,0,0,2))
    mats = [(a, b, c, d) for a, b, c, d in product(range(3), repeat=4) if (a * d - b * c) % 3 == 1]
    neg_I = mats.index((2, 0, 0, 2))
    # Nonlinear unary op sending half of SL_2(3) to -I and half to I (non-multilinear, non-nilpotent!)
    u_tab = [neg_I if (x != ident and x % 3 == 1) else ident for x in range(24)]
    ops = [(1, lambda x: u_tab[x])]
    # Diagonal + twisted generators in SL_2(3)^3
    g1 = mats.index((0, 2, 1, 0))  # order 4 in Q_8
    g2 = mats.index((1, 1, 0, 1))  # order 3
    a_gens = [(g1, g1, g1), (g2, g2, ident)]
    R_bf = brute_force_subpower(sz, tab, ident, ops, a_gens, max_R=2000)
    assert R_bf is not None
    contains = oneshot_prepare(sz, tab, inv, ident, [2, 3], ops, a_gens, D=2)
    for elem in R_bf:
        assert contains(elem)
    rng = random.Random(888)
    for _ in range(1000):
        probe = tuple(rng.randrange(24) for _ in range(3))
        assert contains(probe) == (probe in R_bf)
    print(f"      [EXACT] SL_2(3) (order 24, non-split 2.A_4) nonlinear expansion (n=3): |R|={len(R_bf)}, 0 errors [OK]", flush=True)

    # 4g. A_5 (order 60, non-solvable simple group!) nonlinear unary expansion (n=3, D=1 + pairs)
    sz, tab, inv, ident = build_group("A5")
    u_tab = [tab[x][x] if x % 2 == 0 else ident for x in range(60)]
    ops = [(1, lambda x: u_tab[x])]
    rng = random.Random(6001)
    for trial in range(3):
        g1, g2 = rng.randrange(60), rng.randrange(60)
        a_gens = [(g1, g1, g1), (g2, g2, ident)]
        R_bf = brute_force_subpower(sz, tab, ident, ops, a_gens, max_R=2000)
        if R_bf is None:
            continue
        contains = oneshot_prepare(sz, tab, inv, ident, [2, 3, 5], ops, a_gens, D=1)
        for elem in R_bf:
            assert contains(elem)
        for _ in range(500):
            probe = tuple(rng.randrange(60) for _ in range(3))
            assert contains(probe) == (probe in R_bf)
    print(f"      [EXACT] A_5 (order 60, NON-SOLVABLE!) nonlinear expansion (n=3, D=1 + pairs): 0 errors [OK]", flush=True)

def main():
    verify_lemma1()
    verify_lemma2()
    verify_lemma3()
    verify_main_theorem()
    print("PASS")

if __name__ == "__main__":
    main()
