"""Exact integer verification of Lemmas 1-3 and duality for Problem 4.15 (monotone B-CMP).

Verifies:
1. Lemma 1: theta_{m-1}^m(z) == AND_{|S|=k+1} theta_k^{k+1}(z_S) across all 2^m inputs (k=2,3; m=4..8)
   and dual theta_2^m(z) == OR_{|S|=k+1} theta_2^{k+1}(z_S).
2. Lemma 2: Lexicographic blowup H = G[K_{k+1}] clique cover C_{k+1}(H) covers all edges of H,
   satisfies chi(G) <= chi(H) <= (k+1)*chi(G), and h_G(a) == 1 iff I(a) is an independent set in H,
   and exact clone invariant h_G in MT_0^m iff m < chi(H) on concrete test graphs.
3. Lemma 3: Exact truth-table / invariant check of F(G_0, ..., G_{n-1}) over {theta_k^{k+1}, AND}
   confirming F in MP, F not in MT_1^2, and F in MT_0^{c-1+u} minus MT_0^{c+u} for u=0,1,2.

Pure integer bitmask arithmetic; zero floats and zero true division.
"""

from itertools import combinations


def popcount(x):
    return x.bit_count()


def theta_formula_and_exact(m, k):
    """Verify Lemma 1 for all 2^m truth assignments."""
    for mask in range(1 << m):
        ones = popcount(mask)
        lhs = 1 if ones >= m - 1 else 0
        rhs = 1
        for comb in combinations(range(m), k + 1):
            sub_ones = sum((mask >> i) & 1 for i in comb)
            if sub_ones < k:
                rhs = 0
                break
        assert lhs == rhs, f"Lemma 1 mismatch m={m}, k={k}, mask={mask}"

        # Dual check (theta_2^m vs OR of theta_2^{k+1})
        dlhs = 1 if ones >= 2 else 0
        drhs = 0
        for comb in combinations(range(m), k + 1):
            sub_ones = sum((mask >> i) & 1 for i in comb)
            if sub_ones >= 2:
                drhs = 1
                break
        assert dlhs == drhs, f"Dual Lemma 1 mismatch m={m}, k={k}, mask={mask}"


def blowup_graph(n_v, edges, k):
    """Build H = G[K_{k+1}] and clique family C_{k+1}(H) as in Lemma 2."""
    r = k + 1
    n_h = n_v * r
    adj = [set() for _ in range(n_h)]
    for u in range(n_v):
        for a in range(r):
            for b in range(a + 1, r):
                adj[u * r + a].add(u * r + b)
                adj[u * r + b].add(u * r + a)
    for u, v in edges:
        for a in range(r):
            for b in range(r):
                adj[u * r + a].add(v * r + b)
                adj[v * r + b].add(u * r + a)

    cliques = []
    # Self cliques {u} x [k+1]
    for u in range(n_v):
        cliques.append(tuple(u * r + a for a in range(r)))
    # Edge cliques: for {u,v} in E, {(u,a)} U ({v} x [k]) and {(u,a)} U ({v} x [1..k])
    # (and symmetrically v -> u, though u -> v already covers all edges between u-block and v-block!)
    for u, v in edges:
        for a in range(r):
            cliques.append((u * r + a,) + tuple(v * r + b for b in range(k)))
            cliques.append((u * r + a,) + tuple(v * r + b for b in range(1, r)))

    # Verify every edge of H lies in at least one clique in cliques, and every clique IS a (k+1)-clique
    covered_edges = set()
    for cl in cliques:
        assert len(cl) == r
        for i in range(r):
            for j in range(i + 1, r):
                assert cl[j] in adj[cl[i]], f"Not a clique: {cl}"
                e = (min(cl[i], cl[j]), max(cl[i], cl[j]))
                covered_edges.add(e)
    all_edges = set()
    for w in range(n_h):
        for w2 in adj[w]:
            if w < w2:
                all_edges.add((w, w2))
    assert covered_edges == all_edges, "Not all edges of H covered by C_{k+1}(H)"
    return n_h, adj, cliques


def eval_h_G(mask, cliques, k):
    """Evaluate h_G(mask) over {theta_k^{k+1}, AND}."""
    for cl in cliques:
        # Count ones in cl
        ones = sum((mask >> w) & 1 for w in cl)
        if ones < k:
            return 0
    return 1


def exact_chromatic_number(n_v, adj):
    """Exact chromatic number by backtracking / DP over small graph."""
    # Check m-colorability for m = 1..n_v
    colors = [-1] * n_v

    def can_color(idx, m):
        if idx == n_v:
            return True
        forbidden = {colors[nb] for nb in adj[idx] if colors[nb] != -1}
        for col in range(m):
            if col not in forbidden:
                colors[idx] = col
                if can_color(idx + 1, m):
                    return True
                colors[idx] = -1
        return False

    for m in range(1, n_v + 1):
        colors = [-1] * n_v
        if can_color(0, m):
            return m
    return n_v


def check_r0_membership(one_inputs, n_vars, m):
    """Return True iff there exist <= m elements in one_inputs whose bitwise AND is 0."""
    # Wait: T_0^m means NO m elements have AND == 0. Return True if IN T_0^m (no witness).
    # We test recursively if 'target_mask' of coordinates still having 1 can be reduced to 0 in <= m steps.
    # For small n_vars, prune dominated inputs (keeping only minimal 1-inputs, i.e., maximal zero-sets)!
    minimal_ones = []
    # An input a dominates b if (a & b) == a (a has MORE zeros than b); keep minimal a!
    sorted_inputs = sorted(one_inputs, key=popcount)
    for a in sorted_inputs:
        if not any((b & a) == b for b in minimal_ones):
            minimal_ones.append(a)

    full = (1 << n_vars) - 1

    def has_cover(rem_mask, rem_steps):
        if rem_mask == 0:
            return True
        if rem_steps == 0:
            return False
        # Pick lowest set bit in rem_mask that must be cleared
        lsb = rem_mask & -rem_mask
        for a in minimal_ones:
            if (a & lsb) == 0:
                if has_cover(rem_mask & a, rem_steps - 1):
                    return True
        return False

    return not has_cover(full, m)


def main():
    print("=== 1. Verifying Lemma 1 (theta_{m-1}^m and dual theta_2^m) ===")
    for k in (2, 3):
        for m in range(k + 1, 9):
            theta_formula_and_exact(m, k)
    print("PASS: Lemma 1 exact for k=2,3 and m=k+1..8")

    print("=== 2. Verifying Lemma 2 (G[K_{k+1}] clique cover and h_G in MT_0^m iff m < chi(H)) ===")
    # Test K_2 (chi=2), K_3 (chi=3), C_5 (chi=3) with k=2 (H = G[K_3], n_h <= 9 for K_3)
    test_graphs = [
        ("K2", 2, [(0, 1)], 2),
        ("P3", 3, [(0, 1), (1, 2)], 2),
        ("K3", 3, [(0, 1), (1, 2), (0, 2)], 3),
    ]
    for name, nv, edges, chi_g in test_graphs:
        k = 2
        n_h, adj_h, cliques = blowup_graph(nv, edges, k)
        chi_h = exact_chromatic_number(n_h, adj_h)
        assert chi_g <= chi_h <= (k + 1) * chi_g and chi_h >= k + 1
        # Enumerate all 2^{n_h} assignments (n_h <= 9 -> <= 512)
        one_inputs = []
        for mask in range(1 << n_h):
            val = eval_h_G(mask, cliques, k)
            # Check Lemma 2(4): val == 1 iff zero-set I(mask) is independent set in H
            zeros = [w for w in range(n_h) if ((mask >> w) & 1) == 0]
            is_indep = all(w2 not in adj_h[w1] for i, w1 in enumerate(zeros) for w2 in zeros[i + 1 :])
            assert val == (1 if is_indep else 0)
            if val == 1:
                one_inputs.append(mask)
        for m in range(1, chi_h + 2):
            in_mt0 = check_r0_membership(one_inputs, n_h, m)
            assert in_mt0 == (m < chi_h), f"{name}: m={m}, chi_H={chi_h}, in_mt0={in_mt0}"
        print(f"  {name}: chi(G)={chi_g}, chi(H)={chi_h}, |V(H)|={n_h}, |C_3|={len(cliques)} -> MT_0^m iff m < {chi_h} PASS")

    print("=== 3. Verifying Lemma 3 (F(G_0, G_1) exact clone MPT_0^{c-1+u}) ===")
    # Use small graphs where SAT-type has chi(H) <= c=3 and UNSAT-type has chi(H) > c+n=5!
    # Wait: for k=2, K_2 has chi(K_2[K_3])? Wait: K_2[K_3] = K_6! Let's check with k=1?
    # For k=1 (i.e. {theta_2^3, AND, OR}, using 2-cliques = edges directly in f_G!):
    # Let G_sat = K_3 (chi=3 <= c=3), G_unsat = K_6 (chi=6 > c+n = 3+2 = 5)!
    #Wait: also test k=2 with K_1 (chi(K_3)=3) vs ... wait: for k=2, K_2[K_3] = K_6 (chi=6 > 5)
    # and for SAT-type with c=3, K_1[K_3] = K_3 (chi=3 <= 3), or for c=4: take k=1/2!
    # Let's test k=2 with G_sat = isolated edge? No, nonempty K_1[K_3]=K_3 (chi=3) and G_unsat = K_2[K_3]=K_6 (chi=6)!
    # Even better: test BOTH k=1 (f_G = AND_{(u,v) in E} (y_u OR y_v) on K_3 vs K_6, n=2, c=3, m=5)
    # AND k=2 (H_sat = K_3 on 3 vars, H_unsat = K_6 on 6 vars, n=2, c=3, m=5)!
    for k_mode in (1, 2):
        n_blocks = 2
        c = 3
        m = n_blocks + c  # m = 5
        # Construct block evaluators: SAT block = K_3 (chi=3), UNSAT block = K_6 (chi=6 > c+n=5)
        def make_clique_block(size, k_val):
            # All (k_val+1)-subsets of range(size)
            cls = list(combinations(range(size), k_val + 1))
            return size, cls

        sat_nv, sat_cls = make_clique_block(3, k_mode)
        unsat_nv, unsat_cls = make_clique_block(6, k_mode)

        for u in (0, 1, 2):
            blocks = [unsat_cls if idx < u else sat_cls for idx in range(n_blocks)]
            block_nvs = [unsat_nv if idx < u else sat_nv for idx in range(n_blocks)]
            total_vars = sum(block_nvs) + c
            # Check F in MP and F not in MT_1^2:
            # Build minimal 1-inputs directly (or evaluate if total_vars <= 15: 2^15 = 32768!)
            # Note: for u=2, total_vars = 6+6+3 = 15 (2^15 = 32768, instant in Python!)
            one_inputs = []
            zero_inputs = []
            offsets = [0]
            for bn in block_nvs:
                offsets.append(offsets[-1] + bn)
            x_offset = offsets[-1]

            for mask in range(1 << total_vars):
                # Evaluate each block h_i
                arg_ones = 0
                for bi in range(n_blocks):
                    bmask = (mask >> offsets[bi]) & ((1 << block_nvs[bi]) - 1)
                    if eval_h_G(bmask, blocks[bi], k_mode) == 1:
                        arg_ones += 1
                for j in range(c):
                    if (mask >> (x_offset + j)) & 1:
                        arg_ones += 1
                val = 1 if arg_ones >= m - 1 else 0
                if val == 1:
                    one_inputs.append(mask)
                else:
                    zero_inputs.append(mask)

            assert (0 not in one_inputs) and (((1 << total_vars) - 1) in one_inputs)
            # Check F not in MT_1^2: find two zero_inputs with OR == all_1
            full_mask = (1 << total_vars) - 1
            # Test explicit b0, b1 from Lemma 3 proof!
            b0 = full_mask ^ ((1 << x_offset) | (1 << (x_offset + 1)))
            b1 = full_mask ^ ((1 << block_nvs[0]) - 1) ^ (1 << (x_offset + 2))
            assert b0 in zero_inputs and b1 in zero_inputs and (b0 | b1) == full_mask

            # Check F in MT_0^{c-1+u} and F not in MT_0^{c+u}
            in_low = check_r0_membership(one_inputs, total_vars, c - 1 + u)
            in_high = check_r0_membership(one_inputs, total_vars, c + u)
            assert in_low and (not in_high), f"k_mode={k_mode}, u={u}: in_low={in_low}, in_high={in_high}"
            print(f"  k_mode={k_mode}, u={u} (n={n_blocks}, c={c}): exact clone MPT_0^{c-1+u} VERIFIED!")

    print("ALL MONOTONE B-CMP CHECKS PASSED")


if __name__ == "__main__":
    main()
