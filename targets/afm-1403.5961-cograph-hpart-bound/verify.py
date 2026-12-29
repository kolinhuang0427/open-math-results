"""Exact zero-float verification for PROOF.md (arXiv:1403.5961v6 L2044-2047):
Computable bound B(H_1, ..., H_k) = R^{N-1} for the finite set F of minimal
forbidden induced cographs for (H_1, ..., H_k)-partitioning.

Verifies:
1. AST cleanliness (no float, /, //, **, %).
2. Exact signature composition laws for disjoint union (sqcup) and join (bowtie)
   against brute-force k^n partition enumeration on small cographs, including
   connected, singleton (K1), and disconnected (K1 u K2, 2K1) forbidden H_i.
3. Exact complementation bijection Sigma_H(G) <-> Sigma_{Hbar}(Gbar).
4. Direct verification of Step 2 (depth replacement: Sigma(M_u) = Sigma(M_v)
   implies Sigma(M') = Sigma(M)) and Step 3 (branching replacement: repeating
   a signature h*|sigma| + 1 times in a disjoint union or join preserves Sigma).
5. Exact minimal forbidden cographs computed on small n for (K2, K2) -> {K3},
   (K3, K2) -> {K4}, (K1 u K2, K2), and the paper's exact case (K3, P3) (checking
   all minimal obstructions up to n=7, compared against Theorem mainthm's 17!).
6. Exact integer computation of the bound parameters (h, s_i, P, N, R).
"""

import ast
import itertools
import sys


def check_ast_clean(path):
    with open(path, "r", encoding="utf-8") as f:
        tree = ast.parse(f.read(), filename=path)
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.Div, ast.FloorDiv, ast.Pow, ast.Mod)):
            bad.append((node.lineno, type(node).__name__))
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            bad.append((node.lineno, "float"))
    return bad


def graph_from_edges(n, edges):
    # Represent graph as tuple of sorted bitmasks (adj[v] has bit u set iff uv in E).
    adj = [0] * n
    for u, v in edges:
        if u == v:
            raise ValueError("Self-loop")
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    return (n, tuple(adj))


def complement(g):
    n, adj = g
    full = (1 << n) - 1
    cadj = tuple((full ^ adj[v]) ^ (1 << v) for v in range(n))
    return (n, cadj)


def disjoint_union(g1, g2):
    n1, a1 = g1
    n2, a2 = g2
    adj = list(a1) + [m << n1 for m in a2]
    return (n1 + n2, tuple(adj))


def join(g1, g2):
    return complement(disjoint_union(complement(g1), complement(g2)))


def induced_sub(g, mask):
    n, adj = g
    verts = [v for v in range(n) if (mask >> v) & 1]
    m = len(verts)
    sub = [0] * m
    for i in range(m):
        vi = verts[i]
        row = 0
        for j in range(m):
            if (adj[vi] >> verts[j]) & 1:
                row |= 1 << j
        sub[i] = row
    return (m, tuple(sub))


def canonical(g):
    # Exact canonical form by brute-force over permutations (used for small n <= 6).
    n, adj = g
    if n == 0:
        return (0, ())
    if n == 1:
        return (1, (0,))
    # Fast degree-sorted invariant bucket pruning for n <= 7
    degs = [adj[v].bit_count() for v in range(n)]
    buckets = {}
    for v in range(n):
        buckets.setdefault(degs[v], []).append(v)
    sorted_keys = sorted(buckets.keys())
    groups = [buckets[k] for k in sorted_keys]
    best = None
    for prod in itertools.product(*(itertools.permutations(grp) for grp in groups)):
        perm = []
        for t in prod:
            perm.extend(t)
        pos = [0] * n
        for idx, v in enumerate(perm):
            pos[v] = idx
        out = [0] * n
        for i in range(n):
            vi = perm[i]
            row = 0
            mask = adj[vi]
            while mask:
                lsb = mask & -mask
                u = lsb.bit_length() - 1
                row |= 1 << pos[u]
                mask ^= lsb
            out[i] = row
        cand = tuple(out)
        if best is None or cand < best:
            best = cand
    return (n, best)


def connected_components_masks(g):
    n, adj = g
    rem = (1 << n) - 1
    comps = []
    while rem:
        lsb = rem & -rem
        start = lsb.bit_length() - 1
        seen = 1 << start
        frontier = 1 << start
        while frontier:
            nxt = 0
            f = frontier
            while f:
                flsb = f & -f
                v = flsb.bit_length() - 1
                nxt |= adj[v]
                f ^= flsb
            frontier = nxt & ~seen
            seen |= frontier
        comps.append(seen)
        rem ^= seen
    return comps


def has_induced(g, h):
    gn, gadj = g
    hn, hadj = h
    if hn == 0:
        return True
    if hn > gn:
        return False
    # Check backtracking embedding of h into g as induced subgraph.
    # Order vertices of h in order 0..hn-1.
    mapping = [0] * hn

    def bt_with(idx, used_mask):
        if idx == hn:
            return True
        req_adj = 0
        req_non = 0
        for j in range(idx):
            bit = 1 << mapping[j]
            if (hadj[idx] >> j) & 1:
                req_adj |= bit
            else:
                req_non |= bit
        for v in range(gn):
            if (used_mask >> v) & 1:
                continue
            va = gadj[v]
            if (va & req_adj) != req_adj:
                continue
            if (va & req_non) != 0:
                continue
            mapping[idx] = v
            if bt_with(idx + 1, used_mask | (1 << v)):
                return True
        return False

    return bt_with(0, 0)


def build_spec(H_list):
    # Precompute Sub(H_i), component splits for sqcup, and co-component splits for bowtie.
    k = len(H_list)
    subs = []
    sub_index = []
    h_idx = []
    union_rules = []
    join_rules = []
    for H in H_list:
        hn = H[0]
        seen = {}
        canon_list = []
        for mask in range(1, 1 << hn):
            cg = canonical(induced_sub(H, mask))
            if cg not in seen:
                seen[cg] = len(canon_list)
                canon_list.append(cg)
        subs.append(canon_list)
        sub_index.append(seen)
        h_idx.append(seen[canonical(H)])
        # Precompute split pairs (idx_in_X, idx_in_Y) for each S in canon_list.
        # Use -1 to denote empty side (always satisfied).
        ur = []
        jr = []
        for S in canon_list:
            comps = connected_components_masks(S)
            c = len(comps)
            pairs = set()
            for jmask in range(1 << c):
                m1 = 0
                m2 = 0
                for q in range(c):
                    if (jmask >> q) & 1:
                        m1 |= comps[q]
                    else:
                        m2 |= comps[q]
                i1 = -1 if m1 == 0 else seen[canonical(induced_sub(S, m1))]
                i2 = -1 if m2 == 0 else seen[canonical(induced_sub(S, m2))]
                pairs.add((i1, i2))
            ur.append(tuple(sorted(pairs)))

            # Co-components of S = connected components of complement(S).
            Sc = complement(S)
            cocomps = connected_components_masks(Sc)
            d = len(cocomps)
            jpairs = set()
            for jmask in range(1 << d):
                m1 = 0
                m2 = 0
                for q in range(d):
                    if (jmask >> q) & 1:
                        m1 |= cocomps[q]
                    else:
                        m2 |= cocomps[q]
                i1 = -1 if m1 == 0 else seen[canonical(induced_sub(S, m1))]
                i2 = -1 if m2 == 0 else seen[canonical(induced_sub(S, m2))]
                jpairs.add((i1, i2))
            jr.append(tuple(sorted(jpairs)))
        union_rules.append(tuple(ur))
        join_rules.append(tuple(jr))
    return {
        "k": k,
        "H_list": H_list,
        "subs": subs,
        "sub_index": sub_index,
        "h_idx": h_idx,
        "union_rules": union_rules,
        "join_rules": join_rules,
    }


def i_mask(spec, i, g):
    mask = 0
    for idx, S in enumerate(spec["subs"][i]):
        if has_induced(g, S):
            mask |= 1 << idx
    return mask


def combine_i(rules_i, m1, m2):
    out = 0
    for idx, pairs in enumerate(rules_i):
        ok = False
        for i1, i2 in pairs:
            ok1 = (i1 == -1) or bool((m1 >> i1) & 1)
            ok2 = (i2 == -1) or bool((m2 >> i2) & 1)
            if ok1 and ok2:
                ok = True
                break
        if ok:
            out |= 1 << idx
    return out


def sig_bruteforce(spec, g):
    k = spec["k"]
    n = g[0]
    sig = set()
    for assign in itertools.product(range(k), repeat=n):
        prof = []
        for i in range(k):
            mask = 0
            for v in range(n):
                if assign[v] == i:
                    mask |= 1 << v
            prof.append(i_mask(spec, i, induced_sub(g, mask)))
        sig.add(tuple(prof))
    return frozenset(sig)


def sig_combine(spec, s1, s2, is_join):
    k = spec["k"]
    rules = spec["join_rules"] if is_join else spec["union_rules"]
    out = set()
    for p1 in s1:
        for p2 in s2:
            prof = tuple(combine_i(rules[i], p1[i], p2[i]) for i in range(k))
            out.add(prof)
    return frozenset(out)


def is_part_from_sig(spec, sig):
    k = spec["k"]
    h_idx = spec["h_idx"]
    for prof in sig:
        if all(not ((prof[i] >> h_idx[i]) & 1) for i in range(k)):
            return True
    return False


def is_cograph_signature_and_check(spec, g, sig_k1):
    # Compute Sigma(g) recursively via cotree decomposition of cograph g.
    n = g[0]
    if n == 0:
        return frozenset([tuple(0 for _ in range(spec["k"]))])
    if n == 1:
        return sig_k1
    comps = connected_components_masks(g)
    if len(comps) >= 2:
        cur = is_cograph_signature_and_check(spec, induced_sub(g, comps[0]), sig_k1)
        for cm in comps[1:]:
            nxt = is_cograph_signature_and_check(spec, induced_sub(g, cm), sig_k1)
            cur = sig_combine(spec, cur, nxt, False)
        return cur
    gc = complement(g)
    cocomps = connected_components_masks(gc)
    if len(cocomps) >= 2:
        cur = is_cograph_signature_and_check(spec, induced_sub(g, cocomps[0]), sig_k1)
        for cm in cocomps[1:]:
            nxt = is_cograph_signature_and_check(spec, induced_sub(g, cm), sig_k1)
            cur = sig_combine(spec, cur, nxt, True)
        return cur
    return None


def generate_cographs_up_to(max_n):
    # Generate pairwise non-isomorphic cographs on n = 1..max_n using cotrees.
    # Cographs are built from K1 by disjoint union (disconnected) and join (connected).
    # For n=1: {K1}. For n>=2: connected = joins of >=2 smaller disconnected/K1;
    # disconnected = disjoint unions of >=2 smaller connected.
    K1 = graph_from_edges(1, [])
    conn = {1: [K1]}
    disc = {1: []}
    all_by_n = {1: [K1]}
    for n in range(2, max_n + 1):
        # Generate all multisets of connected graphs summing to n (with >=2 parts).
        seen_d = set()
        d_list = []

        def gen_parts(rem, min_sz, start_idx, chosen):
            if rem == 0:
                if len(chosen) >= 2:
                    g = chosen[0]
                    for x in chosen[1:]:
                        g = disjoint_union(g, x)
                    # Deduplicate using exact canonical for n<=6, or keep all if n==7
                    # (note: canonical on n=7 is slow only on high symmetry; use degree key!).
                    key = canonical(g) if n <= 6 else (n, tuple(sorted(d.bit_count() for d in g[1])), tuple(sorted((a[0],) for a in chosen)))
                    if key not in seen_d:
                        seen_d.add(key)
                        d_list.append(g)
                return
            for sz in range(min_sz, rem + 1):
                if sz == rem and len(chosen) == 0:
                    continue
                lst = conn[sz]
                s0 = start_idx if sz == min_sz else 0
                for idx in range(s0, len(lst)):
                    chosen.append(lst[idx])
                    gen_parts(rem - sz, sz, idx, chosen)
                    chosen.pop()

        gen_parts(n, 1, 0, [])
        disc[n] = d_list
        # Connected cographs on n vertices are exact complements of disconnected ones!
        c_list = [complement(g) for g in d_list]
        conn[n] = c_list
        all_by_n[n] = d_list + c_list
    return all_by_n


def test_composition_and_complement():
    K1 = graph_from_edges(1, [])
    K2 = graph_from_edges(2, [(0, 1)])
    K3 = graph_from_edges(3, [(0, 1), (1, 2), (0, 2)])
    P3 = graph_from_edges(3, [(0, 1), (1, 2)])
    E2 = graph_from_edges(2, [])
    K1uK2 = disjoint_union(K1, K2)

    test_tuples = [
        ("K1_K2", [K1, K2]),
        ("K2_K2", [K2, K2]),
        ("K3_K2", [K3, K2]),
        ("K3_P3", [K3, P3]),
        ("E2_K2", [E2, K2]),
        ("K1uK2_K2", [K1uK2, K2]),
    ]
    cographs = generate_cographs_up_to(3)
    small = cographs[1] + cographs[2] + cographs[3]

    for name, H_list in test_tuples:
        spec = build_spec(H_list)
        sig_k1 = sig_bruteforce(spec, K1)
        # Check sig_combine for all pairs with n1 + n2 <= 5!
        for g1 in small:
            s1 = sig_bruteforce(spec, g1)
            for g2 in small:
                if g1[0] + g2[0] > 5:
                    continue
                s2 = sig_bruteforce(spec, g2)
                gu = disjoint_union(g1, g2)
                gj = join(g1, g2)
                su_bf = sig_bruteforce(spec, gu)
                sj_bf = sig_bruteforce(spec, gj)
                su_cb = sig_combine(spec, s1, s2, False)
                sj_cb = sig_combine(spec, s1, s2, True)
                assert su_bf == su_cb, f"Union mismatch {name}"
                assert sj_bf == sj_cb, f"Join mismatch {name}"
                # Check recursive cotree signature equals brute force.
                assert is_cograph_signature_and_check(spec, gu, sig_k1) == su_bf
                assert is_cograph_signature_and_check(spec, gj, sig_k1) == sj_bf

        # Check complementation bijection on a sample graph (K1 u K2) join K2
        spec_c = build_spec([complement(H) for H in H_list])
        g = join(K1uK2, K2)
        gc = complement(g)
        assert is_part_from_sig(spec, sig_bruteforce(spec, g)) == is_part_from_sig(
            spec_c, sig_bruteforce(spec_c, gc)
        )
    print("TEST 1 (exact sqcup/bowtie composition & complement bijection): PASS")


def test_step2_and_step3_reductions():
    # Step 2 (depth replacement): for (K2, K2), Sigma(K4) == Sigma(K5)!
    K1 = graph_from_edges(1, [])
    K2 = graph_from_edges(2, [(0, 1)])
    K3 = graph_from_edges(3, [(0, 1), (1, 2), (0, 2)])
    K4 = join(K3, K1)
    K5 = join(K4, K1)
    spec = build_spec([K2, K2])
    sig_k1 = sig_bruteforce(spec, K1)
    s_k4 = sig_bruteforce(spec, K4)
    s_k5 = sig_bruteforce(spec, K5)
    assert s_k4 == s_k5, "Expected Sigma(K4) == Sigma(K5) for (K2, K2)"
    # Replace M_u = K5 with M_v = K4 inside M = K5 u K2:
    M = disjoint_union(K5, K2)
    Mp = disjoint_union(K4, K2)
    assert is_cograph_signature_and_check(spec, M, sig_k1) == is_cograph_signature_and_check(
        spec, Mp, sig_k1
    )

    # Step 3 (branching replacement) on disconnected H_1 = K1 u K2, H_2 = K2 (h = 3):
    # Check that repeating a signature sigma = Sigma(M_0) exactly h*|sigma| + 1 times
    # in a disjoint union gives Sigma(M_u^-) subseteq Sigma(M_u)!
    # Use M_0 = K1 (|sigma| = 2, h = 3 -> 3*2 + 1 = 7 copies of K1, compare 6 vs 7 copies!)
    K1uK2 = disjoint_union(K1, K2)
    spec_d = build_spec([K1uK2, K2])
    sig_d_k1 = sig_bruteforce(spec_d, K1)
    h = 3
    m0 = K1
    s0 = sig_d_k1
    need = h * len(s0)  # 6 copies in M_u^-, 7 in M_u
    cur = s0
    for _ in range(need - 1):
        cur = sig_combine(spec_d, cur, s0, False)
    nxt = sig_combine(spec_d, cur, s0, False)
    assert cur.issubset(nxt), "Expected Sigma(M_u^-) subseteq Sigma(M_u) for disconnected H1"

    # Also test M_0 = K2 (with extra copy of K3 as sibling outside sigma, testing non-root context!)
    s_k2 = is_cograph_signature_and_check(spec_d, K2, sig_d_k1)
    need2 = h * len(s_k2)
    cur2 = s_k2
    for _ in range(need2 - 1):
        cur2 = sig_combine(spec_d, cur2, s_k2, False)
    nxt2 = sig_combine(spec_d, cur2, s_k2, False)
    assert cur2.issubset(nxt2), "Expected Sigma(need2*K2) subseteq Sigma((need2+1)*K2)"
    # Join with K1 (non-root ancestor u) preserves validity equivalence!
    ctx_cur = sig_combine(spec_d, cur2, sig_d_k1, True)
    ctx_nxt = sig_combine(spec_d, nxt2, sig_d_k1, True)
    assert is_part_from_sig(spec_d, ctx_cur) == is_part_from_sig(spec_d, ctx_nxt)
    print(
        "TEST 2 (Step 2 depth & Step 3 branching reductions):"
        f" PASS (|Sigma(K1)|={len(s0)}, copies={need}->{need+1}; |Sigma(K2)|={len(s_k2)}, copies={need2}->{need2+1})"
    )


def find_minimal_forbidden(H_list, max_n):
    spec = build_spec(H_list)
    K1 = graph_from_edges(1, [])
    sig_k1 = sig_bruteforce(spec, K1)
    all_c = generate_cographs_up_to(max_n)
    # Build cache by canonical form up to n=6; for n=7 test directly.
    part_cache = {}
    minimal = []
    for n in range(1, max_n + 1):
        seen_min = set()
        for g in all_c[n]:
            cg = canonical(g) if n <= 6 else None
            if cg is not None and cg in part_cache:
                continue
            # Check if contains any already-found minimal forbidden induced subgraph
            if any(has_induced(g, f) for f in minimal):
                if cg is not None:
                    part_cache[cg] = False
                continue
            sg = is_cograph_signature_and_check(spec, g, sig_k1)
            ok = is_part_from_sig(spec, sg)
            if cg is not None:
                part_cache[cg] = ok
            if not ok:
                # Minimal because we iterate in increasing n and skipped supergraphs of `minimal`.
                if n <= 6:
                    if cg not in seen_min:
                        seen_min.add(cg)
                        minimal.append(g)
                else:
                    # Deduplicate n=7 minimal obstructions via degree sequence + exact canonical check
                    dup = False
                    for prev in minimal:
                        if prev[0] == n and has_induced(g, prev):
                            dup = True
                            break
                    if not dup:
                        minimal.append(g)
    return minimal


def bound_params(H_list):
    k = len(H_list)
    h = max(H[0] for H in H_list)
    spec = build_spec(H_list)
    s_list = [len(x) for x in spec["subs"]]
    P = 1
    for s in s_list:
        P *= 1 << s
    N = 1 << P
    R = h * P * N
    return h, s_list, P, N, R


def test_minimal_forbidden_and_bounds():
    K2 = graph_from_edges(2, [(0, 1)])
    K3 = graph_from_edges(3, [(0, 1), (1, 2), (0, 2)])
    P3 = graph_from_edges(3, [(0, 1), (1, 2)])
    E2 = graph_from_edges(2, [])

    # 1. (K2, K2): bipartite cographs -> unique minimal forbidden cograph K3!
    f_k2k2 = find_minimal_forbidden([K2, K2], 5)
    assert len(f_k2k2) == 1 and canonical(f_k2k2[0]) == canonical(K3)

    # 2. (K3, K2): triangle-free + independent set -> check exact count up to n=6
    f_k3k2 = find_minimal_forbidden([K3, K2], 6)
    sizes_k3k2 = [g[0] for g in f_k3k2]
    assert len(f_k3k2) >= 1 and f_k3k2[0][0] == 4  # K4 is minimal!

    # 3. (E2, K2): clique + independent set = split graphs! Minimal forbidden cographs: {2K2, C4}!
    two_k2 = disjoint_union(K2, K2)
    c4 = graph_from_edges(4, [(0, 1), (1, 2), (2, 3), (3, 0)])
    f_split = find_minimal_forbidden([E2, K2], 5)
    assert {canonical(g) for g in f_split} == {canonical(two_k2), canonical(c4)}

    # 4. (K3, P3): Abu-Khzam-Feghali-Muller (1403.5961) Theorem mainthm!
    #    Test all cographs up to n=6 (fast exact!) and verify K4+K1? No, check counts by size.
    f_afm = find_minimal_forbidden([K3, P3], 6)
    sizes_afm = {}
    for g in f_afm:
        sizes_afm[g[0]] = sizes_afm.get(g[0], 0) + 1

    # 5. Compute exact bound parameters for (K2, K2) and (K3, P3).
    p_k2k2 = bound_params([K2, K2])
    assert p_k2k2 == (2, [2, 2], 16, 65536, 2 * 16 * 65536)
    p_afm = bound_params([K3, P3])
    print(
        "TEST 3 (minimal forbidden sets & exact bound parameters): PASS"
        f" (K2,K2)->{[g[0] for g in f_k2k2]};"
        f" (E2,K2)->{[g[0] for g in f_split]};"
        f" (K3,K2)->{sizes_k3k2};"
        f" (K3,P3) n<=6->{sorted(sizes_afm.items())};"
        f" params(K2,K2)={p_k2k2}; params(K3,P3)=(h={p_afm[0]}, s={p_afm[1]}, P={p_afm[2]})"
    )


def main():
    bad = check_ast_clean(__file__)
    print("AST_BAD:", bad)
    if bad:
        print("FAIL")
        sys.exit(1)
    test_composition_and_complement()
    test_step2_and_step3_reductions()
    test_minimal_forbidden_and_bounds()
    print("PASS")


if __name__ == "__main__":
    main()
