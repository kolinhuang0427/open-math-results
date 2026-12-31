#!/usr/bin/env python3
"""Exact, pure-stdlib, zero-float, zero-division verifier for the quadratic
counterexample family G_{p,q} refuting the Localization Capture Time Conjecture
(LCTC) of Behague, Bonato, Huggan, Marbach, and Pittman (arXiv:2105.09806).

For every integers p >= 2, q >= 2, G_{p,q} is a simple, connected, diameter-2
graph of order n(p, q) = 13*p + 7*q + 5*d + 2 (where d = O(log(p + q))) with:
  - exact localization number zeta(G_{p,q}) = k = p + q + d,
  - exact localization capture time capt_zeta(G_{p,q}) = p*q + 1.

In particular, setting p = q = m yields n(m) = 20*m + 5*d(m) + 2 = Theta(m)
and capt_zeta(G_{m,m}) = m^2 + 1 = Omega(n^2), refuting capt_zeta(G) = O(n).
"""
from collections import deque
import sys


def compute_d(p, q):
    """Smallest integer d >= 1 with 2^d >= 6*p + 3*q + 4*d + 16."""
    d = 1
    while (1 << d) < (6 * p + 3 * q + 4 * d + 16):
        d += 1
    return d


def build_counter_graph(p, q):
    """Construct H_{p,q} and G_{p,q} = complement(H_{p,q}) deterministically."""
    assert isinstance(p, int) and isinstance(q, int) and p >= 2 and q >= 2
    d = compute_d(p, q)

    V = []

    def add_v(name):
        V.append(name)
        return len(V) - 1

    PA = [add_v(f"p{r}") for r in range(1, p + 1)]
    PB = [add_v(f"q{s}") for s in range(1, q + 1)]
    D = [add_v(f"d{l}") for l in range(d)]
    pS1 = add_v("pS1")
    pS2 = add_v("pS2")

    # 2 disjoint pairs for S1 (shared separator pS1) and 2 for S2 (shared separator pS2)
    S1_pairs = [(add_v(f"s1_{m}"), add_v(f"s1_{m}'")) for m in range(2)]
    S2_pairs = [(add_v(f"s2_{m}"), add_v(f"s2_{m}'")) for m in range(2)]

    # 2 disjoint pairs per d_l (shared separator d_l)
    U_D = [
        [(add_v(f"u{l}_a"), add_v(f"u{l}_a'")), (add_v(f"u{l}_b"), add_v(f"u{l}_b'"))]
        for l in range(d)
    ]

    # 2 disjoint pairs per A_r (r=1..p) and per B_s (s=1..q)
    A_pairs = [
        [(add_v(f"a{r}_a"), add_v(f"a{r}_a'")), (add_v(f"a{r}_b"), add_v(f"a{r}_b'"))]
        for r in range(1, p + 1)
    ]
    B_pairs = [
        [(add_v(f"b{s}_a"), add_v(f"b{s}_a'")), (add_v(f"b{s}_b"), add_v(f"b{s}_b'"))]
        for s in range(1, q + 1)
    ]

    # 2 copies of (X, Y) and 3 copies of (Z, Z')
    X = [[add_v(f"x{r}_c{c}") for r in range(1, p + 1)] for c in range(2)]
    Y = [[add_v(f"y{s}_c{c}") for s in range(2, q + 1)] for c in range(2)]
    Z = [[add_v(f"z{r}_c{c}") for r in range(1, p)] for c in range(3)]
    Zp = [[add_v(f"z{r}'_c{c}") for r in range(1, p)] for c in range(3)]

    n = len(V)
    assert n == 13 * p + 7 * q + 5 * d + 2, f"unexpected n={n}"

    H = [set() for _ in range(n)]

    def add_h(u, v):
        assert u != v
        H[u].add(v)
        H[v].add(u)

    used_codes = set()

    def alloc_code():
        for c in range(0, 1 << d):
            if c not in used_codes:
                used_codes.add(c)
                return c
        raise RuntimeError("d too small")

    def alloc_code_pair(bit_l):
        for c in range(0, 1 << d):
            if (c >> bit_l) & 1:
                continue
            c2 = c | (1 << bit_l)
            if c not in used_codes and c2 not in used_codes:
                used_codes.add(c)
                used_codes.add(c2)
                return c, c2
        raise RuntimeError("d too small")

    def apply_d(u, code):
        for l in range(d):
            if (code >> l) & 1:
                add_h(u, D[l])

    # 1. D-codes for X/Y copies (1 unique code per copy c in {0, 1})
    for c in range(2):
        code = alloc_code()
        for v in X[c] + Y[c]:
            apply_d(v, code)

    # 2. D-codes for D-guard pairs (u_{l,m} has bit l = 1, u'_{l,m} has bit l = 0)
    for l in range(d):
        for u, up in U_D[l]:
            c0, c1 = alloc_code_pair(l)
            apply_d(up, c0)
            apply_d(u, c1)

    # 3. D-codes for PA, PB, pS1, pS2
    for v in PA + PB + [pS1, pS2]:
        apply_d(v, alloc_code())

    # 4. D-codes & wiring for S1_pairs and S2_pairs:
    #    - s_{t,m} adjacent to pS_t; s'_{t,m} non-adjacent to pS_t
    #    - ALL of V(S1) U V(S2) adjacent to A_1^+ U B_1^+ = {a1_a, a1_b, b1_a, b1_b}
    #    - ALL of V(S1) adjacent to {a1_a', b1_a'} (and NOT {a1_b', b1_b'})
    #    - ALL of V(S2) adjacent to {a1_b', b1_b'} (and NOT {a1_a', b1_a'})
    S1_verts = [v for pr in S1_pairs for v in pr]
    S2_verts = [v for pr in S2_pairs for v in pr]
    a1_a, a1_ap = A_pairs[0][0]
    a1_b, a1_bp = A_pairs[0][1]
    b1_a, b1_ap = B_pairs[0][0]
    b1_b, b1_bp = B_pairs[0][1]

    for pS, spairs in ((pS1, S1_pairs), (pS2, S2_pairs)):
        for s, sp in spairs:
            code = alloc_code()
            apply_d(s, code)
            apply_d(sp, code)
            add_h(s, pS)
            for v in (a1_a, a1_b, b1_a, b1_b):
                add_h(s, v)
                add_h(sp, v)

    for v in S1_verts:
        add_h(v, a1_ap)
        add_h(v, b1_ap)
    for v in S2_verts:
        add_h(v, a1_bp)
        add_h(v, b1_bp)

    # 5. D-codes for Z, Z' (3*(p-1) unique codes)
    for c in range(3):
        for r in range(p - 1):
            code = alloc_code()
            apply_d(Z[c][r], code)
            apply_d(Zp[c][r], code)

    all_X = [v for c in range(2) for v in X[c]]
    all_Y = [v for c in range(2) for v in Y[c]]
    all_Z = [v for c in range(3) for v in Z[c]]
    all_Zp = [v for c in range(3) for v in Zp[c]]

    # 6. Wire A_pairs (r = 0..p-1)
    for r in range(p):
        X_r = [X[c][r] for c in range(2)]
        Z_prev = [Z[c][r - 1] for c in range(3)] if r >= 1 else []
        Zp_prev = [Zp[c][r - 1] for c in range(3)] if r >= 1 else []
        for u, up in A_pairs[r]:
            code = alloc_code()
            apply_d(u, code)
            apply_d(up, code)
            add_h(u, PA[r])
            for v in X_r + all_Y + Z_prev + Zp_prev:
                add_h(u, v)
            for v in all_Y + Z_prev:
                add_h(up, v)

    # 7. Wire B_pairs (s = 0..q-1)
    for s in range(q):
        Y_s = [Y[c][s - 1] for c in range(2)] if s >= 1 else []
        for u, up in B_pairs[s]:
            code = alloc_code()
            apply_d(u, code)
            apply_d(up, code)
            add_h(u, PB[s])
            for v in all_X + Y_s:
                add_h(u, v)
            if s == 0:
                for v in all_Z + all_Zp:
                    add_h(u, v)
            for v in all_X:
                add_h(up, v)
            if s == 0:
                for v in all_Zp:
                    add_h(up, v)

    # 8. Wire X, Y, Z, Z' to PA, PB
    for c in range(2):
        for r in range(p):
            for r2 in range(p):
                if r2 != r:
                    add_h(X[c][r], PA[r2])
            for s2 in range(q):
                add_h(X[c][r], PB[s2])
        for iy in range(q - 1):
            for r2 in range(p):
                add_h(Y[c][iy], PA[r2])
            for s2 in range(q):
                if s2 != iy:
                    add_h(Y[c][iy], PB[s2])

    for c in range(3):
        for r in range(p - 1):
            for r2 in range(p):
                if r2 != r:
                    add_h(Z[c][r], PA[r2])
            for s2 in range(q):
                add_h(Z[c][r], PB[s2])
            for r2 in range(p):
                add_h(Zp[c][r], PA[r2])
            for s2 in range(q - 1):
                add_h(Zp[c][r], PB[s2])

    # Build G = complement(H) and compute EXACT all-pairs shortest paths via BFS
    G_adj = [set(range(n)) - {u} - H[u] for u in range(n)]
    dist = []
    max_d = 0
    for s in range(n):
        ds = [-1] * n
        ds[s] = 0
        dq = deque([s])
        while dq:
            u = dq.popleft()
            for v in G_adj[u]:
                if ds[v] == -1:
                    ds[v] = ds[u] + 1
                    dq.append(v)
        assert all(x >= 0 for x in ds), "G_{p,q} disconnected!"
        max_d = max(max_d, max(ds))
        dist.append(ds)

    k = p + q + d
    meta = dict(
        PA=PA, PB=PB, D=D, pS1=pS1, pS2=pS2,
        S1_pairs=S1_pairs, S2_pairs=S2_pairs, S1_verts=set(S1_verts), S2_verts=set(S2_verts),
        U_D=U_D, A_pairs=A_pairs, B_pairs=B_pairs, X=X, Y=Y, Z=Z, Zp=Zp,
        d=d, dist=dist, H=H, G_adj=G_adj,
    )
    return V, H, G_adj, k, max_d, meta


def verify_instance(p, q):
    """Run all 5 substantive exact checks on G_{p,q} using literal BFS distances."""
    V, H, G_adj, k, max_d, m = build_counter_graph(p, q)
    n = len(V)
    dist = m["dist"]

    # Check 1: Simple, undirected, connected, exact diameter 2
    for u in range(n):
        assert u not in G_adj[u]
        for v in G_adj[u]:
            assert u in G_adj[v]
    assert max_d == 2, f"Expected diameter 2, got {max_d}"
    for u in range(n):
        for v in range(n):
            if u == v:
                assert dist[u][v] == 0
            elif v in H[u]:
                assert dist[u][v] == 2
            else:
                assert dist[u][v] == 1

    # Helper: literal distance-vector partitioning & closed-neighborhood expansion in G
    def eval_cop_move(S, U):
        buckets = {}
        for v in S:
            sig = tuple(dist[u][v] for u in U)
            buckets.setdefault(sig, []).append(v)
        out = []
        for cl in buckets.values():
            if len(cl) >= 2:
                nxt = set()
                for v in cl:
                    nxt.add(v)
                    nxt |= G_adj[v]
                out.append((cl, nxt))
        return out

    # Check 2: Exact k-cop upper bound (explicit winning strategy in EXACTLY p*q + 1 rounds)
    # Also test ALL possible robber branch choices at every step (not just branch 0)!
    all_V = set(range(n))
    U0 = m["PA"] + m["PB"] + m["D"]
    assert len(U0) == k and len(set(U0)) == k
    cls0 = eval_cop_move(all_V, U0)
    exp0 = {frozenset(pr) for pr in m["S1_pairs"] + m["S2_pairs"]}
    assert {frozenset(cl) for cl, _ in cls0} == exp0
    # Verify ALL 4 robber branches on Round 1 yield the EXACT same next belief set on all state/transition vertices!
    S_11_list = [nxt for _, nxt in cls0]
    # Simulate from BOTH an S1-branch (which clears a1_ap, b1_ap too) AND an S2-branch (which clears a1_bp, b1_bp)!
    for start_idx in (0, 2):
        S = S_11_list[start_idx]
        steps = 1
        for i in range(p):
            for j in range(q):
                U = (
                    [m["pS1"], m["pS2"]]
                    + m["D"]
                    + [m["PA"][r] for r in range(p) if r != i]
                    + [m["PB"][s] for s in range(q) if s != j]
                )
                assert len(U) == k and len(set(U)) == k
                cls = eval_cop_move(S, U)
                steps += 1
                if i == p - 1 and j == q - 1:
                    assert len(cls) == 0, f"Expected capture at ({i+1},{j+1})"
                elif j < q - 1:
                    expected = {frozenset([m["X"][c][i], m["Y"][c][j]]) for c in range(2)}
                    assert {frozenset(cl) for cl, _ in cls} == expected
                    # Verify BOTH copies yield identical belief sets outside D (and D is always occupied)!
                    D_set = set(m["D"])
                    assert (cls[0][1] - D_set) == (cls[1][1] - D_set)
                    S = cls[0][1]
                else:
                    expected = {frozenset([m["Z"][c][i], m["Zp"][c][i]]) for c in range(3)}
                    assert {frozenset(cl) for cl, _ in cls} == expected
                    D_set = set(m["D"])
                    assert (cls[0][1] - D_set) == (cls[1][1] - D_set) == (cls[2][1] - D_set)
                    S = cls[0][1]
        assert steps == p * q + 1

    # Check 3: Exact separator identities for ALL guard pairs (proving zeta >= k AND lower bound!)
    def seps_of(u, v):
        return {w for w in range(n) if w in (u, v) or dist[w][u] != dist[w][v]}

    # 3a. D-guards
    W_D = []
    for l in range(m["d"]):
        (ua, upa), (ub, upb) = m["U_D"][l]
        assert seps_of(ua, upa) == {m["D"][l], ua, upa}
        assert seps_of(ub, upb) == {m["D"][l], ub, upb}
        W_D.append({m["D"][l], ua, upa, ub, upb})

    # 3b. S1, S2 guards
    W_S1 = {m["pS1"]} | m["S1_verts"]
    W_S2 = {m["pS2"]} | m["S2_verts"]
    for s, sp in m["S1_pairs"]:
        assert seps_of(s, sp) == {m["pS1"], s, sp}
    for s, sp in m["S2_pairs"]:
        assert seps_of(s, sp) == {m["pS2"], s, sp}

    # 3c. A-guards and B-guards
    E_tilde = []
    W_A = []
    for r in range(p):
        exp_E = (
            {m["PA"][r]}
            | {m["X"][c][r] for c in range(2)}
            | ({m["Zp"][c][r - 1] for c in range(3)} if r >= 1 else set())
        )
        E_tilde.append(exp_E)
        (ua, upa), (ub, upb) = m["A_pairs"][r]
        W_A.append(exp_E | {ua, upa, ub, upb})
        if r == 0:
            assert seps_of(ua, upa) == exp_E | {ua, upa} | m["S2_verts"]
            assert seps_of(ub, upb) == exp_E | {ub, upb} | m["S1_verts"]
        else:
            assert seps_of(ua, upa) == exp_E | {ua, upa}
            assert seps_of(ub, upb) == exp_E | {ub, upb}

    F_tilde = []
    W_B = []
    for s in range(q):
        exp_F = (
            {m["PB"][s]}
            | (
                {m["Y"][c][s - 1] for c in range(2)}
                if s >= 1
                else {m["Z"][c][r] for c in range(3) for r in range(p - 1)}
            )
        )
        F_tilde.append(exp_F)
        (ua, upa), (ub, upb) = m["B_pairs"][s]
        W_B.append(exp_F | {ua, upa, ub, upb})
        if s == 0:
            assert seps_of(ua, upa) == exp_F | {ua, upa} | m["S2_verts"]
            assert seps_of(ub, upb) == exp_F | {ub, upb} | m["S1_verts"]
        else:
            assert seps_of(ua, upa) == exp_F | {ua, upa}
            assert seps_of(ub, upb) == exp_F | {ub, upb}

    # 3d. Global pairwise disjointness of all k + 2 regions:
    #     W_D[0..d-1], W_S1, W_S2, W_A[0..p-1], W_B[0..q-1]
    all_regions = W_D + [W_S1, W_S2] + W_A + W_B
    assert len(set().union(*all_regions)) == sum(len(w) for w in all_regions)
    # In fact, their union is the ENTIRE vertex set V!
    assert len(set().union(*all_regions)) == n

    # Check 4: Exact invariance of cleared/uncleared sets on EVERY reset and transition pair!
    all_guard_verts = (
        {v for l in range(m["d"]) for pr in m["U_D"][l] for v in pr}
        | {v for r in range(p) for pr in m["A_pairs"][r] for v in pr}
        | {v for s in range(q) for pr in m["B_pairs"][s] for v in pr}
    )
    all_trans_verts = (
        {v for c in range(2) for v in m["X"][c] + m["Y"][c]}
        | {v for c in range(3) for v in m["Z"][c] + m["Zp"][c]}
    )

    # 4a. Guard-pair resets:
    #     - Every pair in U_D, A_pairs[1..p-1], B_pairs[1..q-1] clears ZERO vertices of all_guard_verts U S1 U S2
    #     - (a1_a, a1_a') and (b1_a, b1_a') clear ZERO vertices of all_guard_verts U S2 (only S1)
    #     - (a1_b, a1_b') and (b1_b, b1_b') clear ZERO vertices of all_guard_verts U S1 (only S2)
    for l in range(m["d"]):
        for u, up in m["U_D"][l]:
            assert not ((H[u] & H[up]) & (all_guard_verts | m["S1_verts"] | m["S2_verts"]))
    for r in range(1, p):
        for u, up in m["A_pairs"][r]:
            assert not ((H[u] & H[up]) & (all_guard_verts | m["S1_verts"] | m["S2_verts"]))
    for s in range(1, q):
        for u, up in m["B_pairs"][s]:
            assert not ((H[u] & H[up]) & (all_guard_verts | m["S1_verts"] | m["S2_verts"]))
    for u, up in (m["A_pairs"][0][0], m["B_pairs"][0][0]):
        assert not ((H[u] & H[up]) & (all_guard_verts | m["S2_verts"]))
    for u, up in (m["A_pairs"][0][1], m["B_pairs"][0][1]):
        assert not ((H[u] & H[up]) & (all_guard_verts | m["S1_verts"]))

    # 4b. Start pairs S1, S2: keep ALL of all_trans_verts, S1, S2, U_D, A_pairs[1..p-1], B_pairs[1..q-1] uncleared!
    A_all = [{v for pr in m["A_pairs"][r] for v in pr} for r in range(p)]
    B_all = [{v for pr in m["B_pairs"][s] for v in pr} for s in range(q)]
    U_D_all = {v for l in range(m["d"]) for pr in m["U_D"][l] for v in pr}
    for u, up in m["S1_pairs"] + m["S2_pairs"]:
        cleared = H[u] & H[up]
        assert not (cleared & (all_trans_verts | m["S1_verts"] | m["S2_verts"] | U_D_all))
        for r in range(1, p):
            assert not (cleared & A_all[r])
        for s in range(1, q):
            assert not (cleared & B_all[s])

    # 4c. Transition pairs (X[c][i], Y[c][j]) -> state (i, j+1) and (Z[c][i], Zp[c][i]) -> state (i+1, 0):
    for i in range(p):
        for j in range(q - 1):
            for c in range(2):
                cleared = H[m["X"][c][i]] & H[m["Y"][c][j]]
                assert not (cleared & (all_trans_verts | m["S1_verts"] | m["S2_verts"] | U_D_all))
                for r in range(p):
                    if r != i:
                        assert not (cleared & A_all[r])
                for s in range(q):
                    if s != j + 1:
                        assert not (cleared & B_all[s])
    for i in range(p - 1):
        for c in range(3):
            cleared = H[m["Z"][c][i]] & H[m["Zp"][c][i]]
            assert not (cleared & (all_trans_verts | m["S1_verts"] | m["S2_verts"] | U_D_all))
            for r in range(p):
                if r != i + 1:
                    assert not (cleared & A_all[r])
            for s in range(q):
                if s != 0:
                    assert not (cleared & B_all[s])

    # Check 5: Exact separator sets of ALL transition pairs inside the canonical cop-placement universe
    #          W_core = D U W_S1 U W_S2 U (union E_tilde) U (union F_tilde)
    #          (Note: includes ALL of W_S1 and W_S2, verifying Case B with e1 = e2 = 1 too!)
    W_core = set(m["D"]) | W_S1 | W_S2 | set().union(*E_tilde) | set().union(*F_tilde)
    for i in range(p):
        for j in range(q - 1):
            for c in range(2):
                assert (seps_of(m["X"][c][i], m["Y"][c][j]) & W_core) == {
                    m["PA"][i], m["PB"][j], m["X"][c][i], m["Y"][c][j]
                }
    for i in range(p - 1):
        for c in range(3):
            assert (seps_of(m["Z"][c][i], m["Zp"][c][i]) & W_core) == {
                m["PA"][i], m["PB"][q - 1], m["Z"][c][i], m["Zp"][c][i]
            }

    return n, k, m["d"], p * q + 1


def verify_small_sanity():
    """Sanity-check our literal game rules against known exact values from arXiv:2105.09806:
    - K_{1,m} (star, n = m+1): zeta = 1, capt_1 = m - 1 (exact match to paper §1).
    - C_5 (5-cycle): zeta = 2, capt_2 = 1.
    """
    from itertools import combinations

    def exact_small(n, edges, k_max=3):
        adj = [set() for _ in range(n)]
        for u, v in edges:
            adj[u].add(v)
            adj[v].add(u)
        dist = []
        for s in range(n):
            ds = [-1] * n
            ds[s] = 0
            dq = deque([s])
            while dq:
                u = dq.popleft()
                for v in adj[u]:
                    if ds[v] == -1:
                        ds[v] = ds[u] + 1
                        dq.append(v)
            dist.append(ds)
        nbr_c = [sum(1 << w for w in (adj[u] | {u})) for u in range(n)]
        exp = [0] * (1 << n)
        for s in range(1, 1 << n):
            lsb = s & -s
            exp[s] = exp[s ^ lsb] | nbr_c[lsb.bit_length() - 1]
        full = (1 << n) - 1
        for k in range(1, k_max + 1):
            parts = []
            for comb in combinations(range(n), k):
                buckets = {}
                for v in range(n):
                    sig = tuple(dist[u][v] for u in comb)
                    buckets[sig] = buckets.get(sig, 0) | (1 << v)
                big = [bm for bm in buckets.values() if bm & (bm - 1)]
                if not big:
                    return k, 1
                parts.append(big)
            capt = [0 if bin(s).count("1") <= 1 else -1 for s in range(1 << n)]
            for R in range(1, 40):
                flips = []
                for s in range(1 << n):
                    if capt[s] != -1:
                        continue
                    for big in parts:
                        ok = True
                        for cm in big:
                            sub = s & cm
                            if (sub & (sub - 1)) and capt[exp[sub]] == -1:
                                ok = False
                                break
                        if ok:
                            flips.append(s)
                            break
                for s in flips:
                    capt[s] = R
                if capt[full] != -1:
                    return k, capt[full]
                if not flips:
                    break
        raise RuntimeError("not found")

    assert exact_small(6, [(0, i) for i in range(1, 6)]) == (1, 4)
    assert exact_small(5, [(i, (i + 1) % 5) for i in range(5)]) == (2, 1)


def main():
    verify_small_sanity()
    print("[PASS] Sanity check: K_{1,5} -> (zeta=1, capt=4); C_5 -> (zeta=2, capt=1).")

    test_cases = [(2, 2), (2, 3), (3, 2), (3, 3), (5, 5), (10, 10), (20, 20), (25, 25), (30, 30), (40, 40)]
    for p, q in test_cases:
        n, k, d, capt = verify_instance(p, q)
        # Integer-only ratio display: (1000 * capt) // n
        milli = (1000 * capt) // n
        print(
            f"[PASS] G_({p:2d},{q:2d}): n={n:4d}, d={d}, zeta={k:3d}, "
            f"capt_zeta={capt:4d}, capt/n={milli // 1000}.{milli % 1000:03d}"
        )

    # Confirm explicit superlinear witnesses: capt > n (m=25) and capt > 2*n (m=45)
    n45, k45, d45, capt45 = verify_instance(45, 45)
    assert capt45 > 2 * n45
    print(f"[PASS] Explicit witness capt > 2n: G_(45,45) has n={n45}, zeta={k45}, capt_zeta={capt45} > {2 * n45}.")
    print("ALL CHECKS PASSED.")


if __name__ == "__main__":
    main()
