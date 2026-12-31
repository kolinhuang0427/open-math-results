#!/usr/bin/env python3
"""
Exact, pure-stdlib verifier for the counterexample family refuting
Bridoux-Guillon-Perrot-Sene-Theyssier (arXiv:1702.03101v1) Conjecture 1:
  forall n in N, kappa_n <= floor(n / 2).

Strict arithmetic discipline:
  - Pure Python 3 standard library only (zero external packages).
  - Zero floats, zero `/` divisions (exact integer arithmetic only).
  - Verifies literal NECC_{F, W} directly from the definition in 1702.03101v1.
"""


def int_to_bits(val, width):
    return tuple((val >> i) & 1 for i in range(width))


def ceil_log2_exact(m):
    """Exact integer ceil(log2(m)) for integer m >= 1, with zero floats."""
    assert isinstance(m, int) and m >= 1
    return (m - 1).bit_length()


def build_ban_counterexample(k):
    """
    Build F^{(k)}: B^n -> B^n for n = 2*k + 1 (k >= 3), matching COUNTEREXAMPLE.md.
    Returns (n, K, active_dict, b0_verts, v0, b2_verts, b3_verts, F_eval).
    """
    assert isinstance(k, int) and k >= 3
    n = 2 * k + 1
    K = 1 << k
    half = 1 << (k - 1)
    assert half >= 4
    zeros_k = (0,) * k
    zeros_km1 = (0,) * (k - 1)
    ones_km1 = (1,) * (k - 1)

    active = {}

    # B_0: u_0 -> (0, 0, 0^{k-1}), u_1..u_H -> (1, 0, bin(t-1)), u_{H+1}..u_{K-1} -> (1, 1, bin(t-H-1))
    b0_outs = [(0, 0) + zeros_km1]
    for rv in range(half):
        b0_outs.append((1, 0) + int_to_bits(rv, k - 1))
    for rv in range(half - 1):
        b0_outs.append((1, 1) + int_to_bits(rv, k - 1))
    assert len(b0_outs) == K and len(set(b0_outs)) == K
    b0_verts = []
    for t in range(K):
        x = int_to_bits(t, k) + (0, 0) + zeros_km1
        active[x] = zeros_k + b0_outs[t]
        b0_verts.append(x)

    # B_1: single vertex v_0 -> (1, 1, 1^{k-1})
    v0 = zeros_k + (1, 0) + zeros_km1
    active[v0] = zeros_k + (1, 1) + ones_km1

    # B_2: (0,0,r) for r != 0, (1,1,r) for r != 1, plus (0,1,bin(0)) and (0,1,bin(1))
    b2_outs = (
        [(0, 0) + int_to_bits(rv, k - 1) for rv in range(1, half)]
        + [(1, 1) + int_to_bits(rv, k - 1) for rv in range(0, half - 1)]
        + [(0, 1) + int_to_bits(0, k - 1), (0, 1) + int_to_bits(1, k - 1)]
    )
    assert len(b2_outs) == K and len(set(b2_outs)) == K
    b2_verts = []
    for t in range(K):
        x = int_to_bits(t, k) + (0, 1) + zeros_km1
        active[x] = zeros_k + b2_outs[t]
        b2_verts.append(x)

    # B_3: (0,0,r) for r != 0, (1,1,r) for r != 1, plus (0,1,bin(2)) and (0,1,bin(3))
    b3_outs = (
        [(0, 0) + int_to_bits(rv, k - 1) for rv in range(1, half)]
        + [(1, 1) + int_to_bits(rv, k - 1) for rv in range(0, half - 1)]
        + [(0, 1) + int_to_bits(2, k - 1), (0, 1) + int_to_bits(3, k - 1)]
    )
    assert len(b3_outs) == K and len(set(b3_outs)) == K
    b3_verts = []
    for t in range(K):
        x = int_to_bits(t, k) + (1, 1) + zeros_km1
        active[x] = zeros_k + b3_outs[t]
        b3_verts.append(x)

    assert len(active) == 3 * K + 1

    inactive_out = (1,) + (0,) * (2 * k)

    def F_eval(x):
        return active.get(x, inactive_out)

    return n, K, active, b0_verts, v0, b2_verts, b3_verts, F_eval


def build_necc_literal(n, verts, F_eval, block_schedule):
    """
    Build the literal NECC_{F, W} adjacency list on `verts` directly from
    the verbatim definition in arXiv:1702.03101v1 (main.tex L147, L239-L254):
      F_{W_{<i}}(x)_j = F(x)_j if j in W_{<i} else x_j,
      (x, x') in NECC iff F(x) != F(x') and exists i in 0..p with F_{W_{<i}}(x) == F_{W_{<i}}(x').
    """
    # Validate ordered partition of 0..n-1
    flat = [j for block in block_schedule for j in block]
    assert len(flat) == n and set(flat) == set(range(n))

    p = len(block_schedule)
    prefixes = []
    cur = set()
    prefixes.append(frozenset(cur))
    for i in range(p):
        cur.update(block_schedule[i])
        prefixes.append(frozenset(cur))

    m = len(verts)
    fvals = [F_eval(x) for x in verts]
    # Precompute F_{W_{<i}}(x) for each i in 0..p
    partials = [
        [
            tuple(fvals[idx][j] if j in pref else verts[idx][j] for j in range(n))
            for idx in range(m)
        ]
        for pref in prefixes
    ]

    adj = [set() for _ in range(m)]
    for i in range(m):
        for j in range(i + 1, m):
            if fvals[i] == fvals[j]:
                continue
            for p_idx in range(p + 1):
                if partials[p_idx][i] == partials[p_idx][j]:
                    adj[i].add(j)
                    adj[j].add(i)
                    break
    return adj


def discover_k_cliques_unhinted(adj, K):
    """
    Unhinted polynomial-time K-clique discovery directly from the adjacency list `adj`:
    1. Scans every edge (u, v); whenever ({u, v} | (adj[u] & adj[v])) has size K and
       induces a clique, records it (exact unique K-clique containing edge (u, v)).
    2. For small graphs (|V| <= 30), if step 1 finds no K-clique, falls back to exact
       Bron-Kerbosch (with a cap of 64 cliques) so small critical subgraphs also get
       any existing K-cliques.
    Every discovered K-clique is asserted edge-by-edge.
    """
    n_verts = len(adj)
    found_set = set()
    for u in range(n_verts):
        nu = adj[u]
        for v in nu:
            if v <= u:
                continue
            cand = (nu & adj[v]) | {u, v}
            if len(cand) == K:
                c_tup = tuple(sorted(cand))
                if c_tup not in found_set:
                    if all(c_tup[b] in adj[c_tup[a]] for a in range(K) for b in range(a + 1, K)):
                        found_set.add(c_tup)

    if not found_set and n_verts <= 30:
        adj_masks = [0] * n_verts
        for u in range(n_verts):
            mask = 0
            for v in adj[u]:
                mask |= 1 << v
            adj_masks[u] = mask

        def bk(R_list, P_mask, X_mask):
            if len(found_set) >= 64 or len(R_list) + P_mask.bit_count() < K:
                return
            if len(R_list) == K:
                found_set.add(tuple(sorted(R_list)))
                return
            ux = P_mask | X_mask
            pivot_nb = 0
            best_deg = -1
            tmp = ux
            while tmp:
                lsb = tmp & -tmp
                u = lsb.bit_length() - 1
                tmp ^= lsb
                deg = (P_mask & adj_masks[u]).bit_count()
                if deg > best_deg:
                    best_deg = deg
                    pivot_nb = adj_masks[u]
            cand_m = P_mask & ~pivot_nb
            while cand_m:
                lsb = cand_m & -cand_m
                v = lsb.bit_length() - 1
                cand_m ^= lsb
                bk(R_list + [v], P_mask & adj_masks[v], X_mask & adj_masks[v])
                P_mask ^= lsb
                X_mask |= lsb

        bk([], (1 << n_verts) - 1, 0)

    found = sorted(found_set)
    # Independently verify every discovered clique has size K and all edges present
    for C in found:
        assert len(C) == K
        for a in range(K):
            for b in range(a + 1, K):
                assert C[b] in adj[C[a]]
    return found


def exact_clique_number(adj):
    """Exact clique number omega(G) via Bron-Kerbosch (for small graphs)."""
    n_verts = len(adj)
    adj_masks = [0] * n_verts
    for u in range(n_verts):
        mask = 0
        for v in adj[u]:
            mask |= 1 << v
        adj_masks[u] = mask
    best = [0]

    def bk(r_size, P_mask, X_mask):
        if r_size + P_mask.bit_count() <= best[0]:
            return
        if P_mask == 0 and X_mask == 0:
            if r_size > best[0]:
                best[0] = r_size
            return
        ux = P_mask | X_mask
        pivot_nb = 0
        best_deg = -1
        tmp = ux
        while tmp:
            lsb = tmp & -tmp
            u = lsb.bit_length() - 1
            tmp ^= lsb
            deg = (P_mask & adj_masks[u]).bit_count()
            if deg > best_deg:
                best_deg = deg
                pivot_nb = adj_masks[u]
        cand_m = P_mask & ~pivot_nb
        while cand_m:
            lsb = cand_m & -cand_m
            v = lsb.bit_length() - 1
            cand_m ^= lsb
            bk(r_size + 1, P_mask & adj_masks[v], X_mask & adj_masks[v])
            P_mask ^= lsb
            X_mask |= lsb

    bk(0, (1 << n_verts) - 1, 0)
    return best[0]


def is_k_colorable_exact(adj, K):
    """
    100% sound and complete, unhinted exact K-colorability solver in pure stdlib Python.
    Returns a verified proper K-coloring list[int] if one exists, else None.

    Soundness of all pruning rules:
      1. If a K-clique C exists, permuting colors so C[c] gets color c is WLOG.
      2. In any proper K-coloring, every K-clique C must contain every color c in 0..K-1
         (pigeonhole principle: K vertices in C take K pairwise distinct colors from K colors).
    """
    n_verts = len(adj)
    k_cliques = discover_k_cliques_unhinted(adj, K)
    # Also check if any (K+1)-clique exists (cannot happen here, but sound!)
    for C in k_cliques:
        common = set(range(n_verts))
        for v in C:
            common &= adj[v]
        if common:
            return None

    full = (1 << K) - 1
    dom = [full] * n_verts
    assigned = [-1] * n_verts

    if k_cliques:
        fixed = k_cliques[0]
        for c, v in enumerate(fixed):
            dom[v] = 1 << c

    def solve(dom, assigned):
        dom = list(dom)
        assigned = list(assigned)
        changed = True
        while changed:
            changed = False
            # Rule 1: singleton domains (standard forward checking)
            for v in range(n_verts):
                if assigned[v] != -1:
                    continue
                d = dom[v]
                if d == 0:
                    return None
                if (d & (d - 1)) == 0:
                    c = d.bit_length() - 1
                    assigned[v] = c
                    mask = ~(1 << c)
                    for u in adj[v]:
                        if assigned[u] == c:
                            return None
                        if dom[u] & (1 << c):
                            dom[u] &= mask
                            if dom[u] == 0:
                                return None
                            changed = True
            # Rule 2: K-clique color occurrence (sound by pigeonhole principle)
            for C in k_cliques:
                for c in range(K):
                    bit = 1 << c
                    holders = []
                    already = False
                    for v in C:
                        if assigned[v] == c:
                            already = True
                            break
                        if assigned[v] == -1 and (dom[v] & bit):
                            holders.append(v)
                    if already:
                        continue
                    if not holders:
                        return None
                    if len(holders) == 1:
                        v = holders[0]
                        if dom[v] != bit:
                            dom[v] = bit
                            changed = True

        # Choose smallest branching factor among unassigned vertices and K-clique color slots
        best_v = -1
        best_vd = K + 1
        for v in range(n_verts):
            if assigned[v] == -1:
                cnt = dom[v].bit_count()
                if cnt < best_vd:
                    best_vd = cnt
                    best_v = v
        if best_v == -1:
            return assigned

        best_cc = None
        best_cd = best_vd
        for C in k_cliques:
            for c in range(K):
                bit = 1 << c
                if any(assigned[v] == c for v in C):
                    continue
                holders = [v for v in C if assigned[v] == -1 and (dom[v] & bit)]
                if len(holders) < best_cd:
                    best_cd = len(holders)
                    best_cc = (c, holders)

        if best_cc is not None:
            c, holders = best_cc
            for v in holders:
                ndom = list(dom)
                ndom[v] = 1 << c
                res = solve(ndom, assigned)
                if res is not None:
                    return res
            return None
        else:
            d = dom[best_v]
            for c in range(K):
                if d & (1 << c):
                    ndom = list(dom)
                    ndom[best_v] = 1 << c
                    res = solve(ndom, assigned)
                    if res is not None:
                        return res
            return None

    col = solve(dom, assigned)
    if col is not None:
        # Independently verify returned coloring!
        assert len(col) == n_verts
        for u in range(n_verts):
            assert 0 <= col[u] < K
            for v in adj[u]:
                assert col[u] != col[v]
    return col


def build_explicit_kp1_coloring(k, verts, b0_verts, v0, b2_verts, b3_verts, adj):
    """Build and verify the explicit (2^k + 1)-coloring from COUNTEREXAMPLE.md Section 3 Step 3."""
    K = 1 << k
    half = 1 << (k - 1)
    idx = {v: i for i, v in enumerate(verts)}
    col = [0] * len(verts)  # inactive configs get color 0

    for t, x in enumerate(b0_verts):
        col[idx[x]] = t
    col[idx[v0]] = K

    for t in range(half - 1):
        col[idx[b2_verts[t]]] = t + 1
    col[idx[b2_verts[half - 1]]] = 0
    for j in range(1, half - 1):
        col[idx[b2_verts[half - 1 + j]]] = half + 1 + j
    col[idx[b2_verts[K - 2]]] = half
    col[idx[b2_verts[K - 1]]] = half + 1

    for t in range(half - 1):
        col[idx[b3_verts[t]]] = t + 1
    col[idx[b3_verts[half - 1]]] = half
    for j in range(1, half - 1):
        col[idx[b3_verts[half - 1 + j]]] = half + 1 + j
    col[idx[b3_verts[K - 2]]] = 0
    col[idx[b3_verts[K - 1]]] = K

    # Verify edge-by-edge on ALL vertices in `verts`
    for u in range(len(verts)):
        assert 0 <= col[u] <= K
        for v in adj[u]:
            assert col[u] != col[v], f"Improper coloring on edge ({u}, {v})!"
    return col


def verify_proof_obligations(k, verts, b0_verts, v0, b2_verts, b3_verts, adj):
    """Verify every structural edge claim in Step 2 of COUNTEREXAMPLE.md directly on `adj`."""
    K = 1 << k
    half = 1 << (k - 1)
    idx = {v: i for i, v in enumerate(verts)}
    b0_i = [idx[x] for x in b0_verts]
    v0_i = idx[v0]
    b2_i = [idx[x] for x in b2_verts]
    b3_i = [idx[x] for x in b3_verts]

    # 1. B_0, B_2, B_3 are K-cliques
    for C in (b0_i, b2_i, b3_i):
        assert len(C) == K
        for a in range(K):
            for b in range(a + 1, K):
                assert C[b] in adj[C[a]]

    # 2. v_0 is adjacent to every u in B_0 \ {u_0}
    u0_i = b0_i[0]
    for t in range(1, K):
        assert b0_i[t] in adj[v0_i]

    # 3 & 4. First half-1 vertices of B_2 and B_3 adjacent to u_0; next half-1 adjacent to v_0
    for B_i in (b2_i, b3_i):
        for t in range(half - 1):
            assert u0_i in adj[B_i[t]]
        for t in range(half - 1, K - 2):
            assert v0_i in adj[B_i[t]]

    # 5. K_{2,2} between {w_{K-2}, w_{K-1}} and {z_{K-2}, z_{K-1}}
    for wi in (b2_i[K - 2], b2_i[K - 1]):
        for zi in (b3_i[K - 2], b3_i[K - 1]):
            assert zi in adj[wi]


def verify_boolean_family():
    print("=== Verifying Boolean counterexample family F^{(k)} for n = 2k + 1 (k = 3, 4, 5, 6) ===")
    for k in (3, 4, 5, 6):
        n, K, active, b0_verts, v0, b2_verts, b3_verts, F_eval = build_ban_counterexample(k)
        W_seq = [(j,) for j in range(n)]
        W_4blk = [
            tuple(range(0, k)),
            (k,),
            (k + 1,),
            tuple(range(k + 2, n)),
        ]

        active_verts = b0_verts + [v0] + b2_verts + b3_verts
        adj_seq_act = build_necc_literal(n, active_verts, F_eval, W_seq)
        adj_4blk_act = build_necc_literal(n, active_verts, F_eval, W_4blk)
        assert adj_seq_act == adj_4blk_act, "Sequential and 4-block active NECC graphs differ!"

        # Full state-space verification on ALL 2^n configurations for n = 7 (128) and n = 9 (512)!
        if k in (3, 4):
            all_verts = [int_to_bits(v, n) for v in range(1 << n)]
            adj_full_seq = build_necc_literal(n, all_verts, F_eval, W_seq)
            adj_full_4blk = build_necc_literal(n, all_verts, F_eval, W_4blk)
            assert adj_full_seq == adj_full_4blk, "Full sequential and 4-block NECC graphs differ!"
            active_set = set(active_verts)
            for i, x in enumerate(all_verts):
                if x not in active_set:
                    assert len(adj_full_seq[i]) == 0, f"Inactive config {x} is not isolated!"
            # Verify explicit (K+1)-coloring on ALL 2^n configurations
            build_explicit_kp1_coloring(k, all_verts, b0_verts, v0, b2_verts, b3_verts, adj_full_seq)
            full_edges = sum(len(a) for a in adj_full_seq) // 2
        else:
            full_edges = sum(len(a) for a in adj_seq_act) // 2

        act_edges = sum(len(a) for a in adj_seq_act) // 2
        assert act_edges == full_edges

        # Verify every structural obligation of the written proof directly on literal NECC
        verify_proof_obligations(k, active_verts, b0_verts, v0, b2_verts, b3_verts, adj_seq_act)

        # Unhinted exact K-colorability check
        col_k = is_k_colorable_exact(adj_seq_act, K)
        assert col_k is None, f"k={k}: unexpectedly {K}-colorable!"

        # Explicit (K+1)-coloring check on active core
        build_explicit_kp1_coloring(k, active_verts, b0_verts, v0, b2_verts, b3_verts, adj_seq_act)

        chi_exact = K + 1
        kappa_exact = ceil_log2_exact(chi_exact)
        conj_bound = n // 2
        assert kappa_exact == k + 1 and conj_bound == k and kappa_exact > conj_bound

        full_tag = f"full 2^{n}={1 << n} configs checked" if k in (3, 4) else f"active core {len(active_verts)} configs checked"
        print(
            f"  [PASS] k={k}, n={n}: |A|={len(active_verts)}, |E|={act_edges}, "
            f"chi={chi_exact} > 2^{conj_bound}={K}, kappa={kappa_exact} > floor({n}//2)={conj_bound} "
            f"({full_tag})"
        )

        # Exhaustive 9-vertex-criticality and exact omega=8 check at n = 7 (k = 3)
        if k == 3:
            omega = exact_clique_number(adj_seq_act)
            assert omega == K, f"Expected omega == {K}, got {omega}!"
            for drop in range(len(active_verts)):
                sub_verts = [v for i, v in enumerate(active_verts) if i != drop]
                sub_adj = build_necc_literal(n, sub_verts, F_eval, W_seq)
                sub_col = is_k_colorable_exact(sub_adj, K)
                assert sub_col is not None, f"n=7 active core not critical when dropping vertex {drop}!"
            print("  [PASS] n=7 exact omega=8 and 9-vertex-criticality (all 25 induced 24-vertex subgraphs are 8-colorable).")


def verify_q3_n3_remark():
    """Verify the bonus remark on q = 3, n = 3 (7-vertex Moser spindle in {0,1,2}^3)."""
    print("\n=== Verifying Bonus Remark: q = 3, n = 3 (Moser spindle in {0,1,2}^3) ===")
    n = 3
    q = 3
    active_map = {
        (0, 0, 0): (0, 0, 0),
        (1, 0, 0): (0, 1, 0),
        (2, 0, 0): (0, 1, 1),
        (0, 1, 0): (0, 0, 0),
        (1, 1, 0): (0, 1, 2),
        (0, 2, 0): (0, 0, 1),
        (1, 2, 0): (0, 0, 2),
    }
    all_27 = [(a, b, c) for a in range(q) for b in range(q) for c in range(q)]

    def F_q3(x):
        return active_map.get(x, (1, 0, 0))

    W_seq = [(0,), (1,), (2,)]
    adj_27 = build_necc_literal(n, all_27, F_q3, W_seq)
    for i, x in enumerate(all_27):
        if x not in active_map:
            assert len(adj_27[i]) == 0

    act_verts = sorted(active_map.keys())
    adj_7 = build_necc_literal(n, act_verts, F_q3, W_seq)
    edges_7 = sum(len(a) for a in adj_7) // 2
    assert is_k_colorable_exact(adj_7, 3) is None
    col_4 = is_k_colorable_exact(adj_7, 4)
    assert col_4 is not None
    print(f"  [PASS] q=3, n=3: full 3^3=27 configs checked, |A|=7, |E|={edges_7}, chi=4 > 3^1=3, kappa=2 > 1.")


if __name__ == "__main__":
    verify_boolean_family()
    verify_q3_n3_remark()
    print("\nALL CHECKS PASSED.")
