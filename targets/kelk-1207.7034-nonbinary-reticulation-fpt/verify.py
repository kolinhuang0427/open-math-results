"""Exact zero-float verifier for kelk-1207.7034-nonbinary-reticulation-fpt (R3 pure multi-anchor).

Verifies the binarization-invariant, contraction-exact W[1]-hardness FPT-reduction from
k-Multicolored Clique to Nonbinary Phylogenetic Network Reticulation Number
parameterized by r alone (K = k + C(k, 2), m = 2K + 2, r* = 8K + 4,
L = 2*r* + 3 = 16K + 11), matching PROOF.md sections 3-5 verbatim:
  1. AST self-audit (pure integer/stdlib, zero floats/complex/ast.Div/eval/exec/open).
  2. Exact end-to-end softwired tree display & laminarity on k=2, N=2 (912 taxa,
     L=59, r=28): all 4 vertex assignments tested via full bottom-up evaluation
     cross-checked with the exact incremental evaluator; YES (1, 2) has 0 fails;
     NO assignments fail on dom_* with exhaustive switching confirmation.
  3. Exact end-to-end softwired tree display & laminarity on k=3, N=2 (2,945 taxa,
     L=107, r=52): YES triangle (1, 1, 1) has 0 fails across all trees; NO graph
     missing edge (2, 3) fails dom_2_3_1_1 (incremental evaluator cross-checked
     against naive full bottom-up evaluation on 200 diverse trees across all 8 families).
  4. Binarization invariance & equality-family checks (B1 + Split C regression): on full
     k=2, N=2 at r=28, verifies N_bin (binary hub chains), N_bin2 (resolved binary
     leaves p1, p2, zero suppressible nodes), N_bin_ct (zero-cost d^-=1 binary resolution
     nodes ct_x at all anchor exits), N_V0_DISJOINT, N_CYCLE_GOOD, and N_swapped_hub
     (Split C equality family) all display 100% of trees, and explicitly computes the
     Quotient DAG Q(N) confirming exact graph isomorphism Q(N) == Q(N_bin) == Q(N_bin2)
     == Q(N_bin_ct).
  5. Adversarial soundness kills (14 attacks at r=28): empty-graph q_j=0, q_jb=M
     and q_j+q_jb=M (including w_t <- q_j escape in N_V0_DISJOINT) killed by T^{ge};
     N_{b-z2, ct} WITH zero-cost ct_x resolution nodes and zero suppressible nodes
     (R2-B1 regression!) killed by T^{3hub, 1}; NOCUT and m=2 TIGHT_RP killed by
     T^{3hub, 1}; N_{p1->z2} killed by T^{3hub, 2}; half-swapped killed by T^{disj};
     N_CROSS_ESCAPE and N_DOUBLE_CROSS killed by T^{esc}; N_SWAP_45_MODE_B (empty-graph
     Mode-B cross-escape) killed by T^{allZ}; Config 4' killed by T^{ge}; h=3 split-hub
     killed by T^{esc}; z2<-aa0 killed by T^{all-cat}.
  6. Exhaustive abstract gadget verification with strict `<` pollution semantics
     (M=2..4, N=2..3), Step 0 pigeonhole & Step 1-2 budget arithmetic (K=3..20),
     and exhaustive pure multi-anchor Lemma 2.2 (M1.2 & M1.3) and Lemma 2.3
     (Split A |B_+|=1 incl. v*=u1 R2-B2 regression, and Case A/C) verification (0 hits).
"""

import ast
import inspect
import itertools
import sys


def ast_self_audit():
    src = inspect.getsource(sys.modules[__name__])
    tree = ast.parse(src)
    banned_names = {
        "fl" + "oat",
        "comp" + "lex",
        "ev" + "al",
        "ex" + "ec",
        "__imp" + "ort__",
        "op" + "en",
    }
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Constant) and type(node.value).__name__ in (
            "fl" + "oat",
            "comp" + "lex",
        ):
            raise AssertionError(f"Banned constant type: {type(node.value).__name__}")
        if isinstance(node, ast.Div):
            raise AssertionError("Banned true division operator ast.Div")
        if isinstance(node, ast.Name) and node.id in banned_names:
            raise AssertionError(f"Banned identifier: {node.id}")
    print(f"AST_SELF_AUDIT=PASS nodes={nodes}")


def comp(j1, j2):
    return j1 >= 2 and j2 >= 2 and (j1 - 2) // 2 == (j2 - 2) // 2


def parent_for_x(j):
    return f"v{j}" if j <= 1 else f"aa{(j - 2) // 2}"


def check_laminar_masks(masks, full_mask):
    """Exact O(|C| * width) laminarity check for distinct nontrivial cluster bitmasks."""
    uniq = sorted(set(masks), key=lambda x: x.bit_count())
    roots = []
    for c in uniq:
        assert c > 0 and c != full_mask and c.bit_count() >= 2, "Trivial/invalid cluster"
        new_roots = []
        for r in roots:
            inter = r & c
            if inter == 0:
                new_roots.append(r)
            elif inter == r:
                pass
            else:
                raise AssertionError("Crossing clusters detected")
        new_roots.append(c)
        roots = new_roots


def build_instance(k, N, edge_sets, check_laminarity=True):
    """Build exact upgraded reduction instance (PROOF.md §3) using integer bitmasks."""
    pairs_ij = [(i, j) for i in range(1, k + 1) for j in range(i + 1, k + 1)]
    K = k + len(pairs_ij)
    m = 2 * K + 2
    r_star = 8 * K + 4
    L = 2 * r_star + 3
    Ms = [N] * k + [N * N] * len(pairs_ij)
    edge_t = {p: k + idx for idx, p in enumerate(pairs_ij)}

    # Build ordered taxon list and bitmask lookup
    taxa = []
    for j in range(m):
        for l in range(1, L + 1):
            taxa.append(f"x{j}_{l}")
    for l in range(1, L + 1):
        taxa.append(f"r0_{l}")
    for j in range(2, m):
        for l in range(1, L + 1):
            taxa.append(f"y{j}_{l}")
    for t in range(K):
        for j in (2 * t + 2, 2 * t + 3):
            for u in range(1, Ms[t] + 1):
                taxa.append(f"a{j}_{u}")
    taxa.extend(["p1", "p2"])
    for j in range(2, m):
        taxa.append(f"z{j}")
    for t in range(K):
        taxa.append(f"w{t}")

    bit = {x: 1 << idx for idx, x in enumerate(taxa)}
    full_mask = (1 << len(taxa)) - 1
    assert len(bit) == len(taxa)

    # Precompute prefix bitmasks
    X_pref = {}
    for j in range(m):
        acc = 0
        arr = [0] * (L + 1)
        for l in range(1, L + 1):
            acc |= bit[f"x{j}_{l}"]
            arr[l] = acc
        X_pref[j] = arr

    R_pref = [0] * (L + 1)
    acc = 0
    for l in range(1, L + 1):
        acc |= bit[f"r0_{l}"]
        R_pref[l] = acc

    Y_pref = {}
    for j in range(2, m):
        acc = 0
        arr = [0] * (L + 1)
        for l in range(1, L + 1):
            acc |= bit[f"y{j}_{l}"]
            arr[l] = acc
        Y_pref[j] = arr

    D_mask = {}
    C_mask = {}
    for t in range(K):
        M = Ms[t]
        for j in (2 * t + 2, 2 * t + 3):
            d_arr = [0] * (M + 2)
            c_arr = [0] * (M + 1)
            acc = X_pref[j][L]
            d_arr[0] = acc
            c_arr[0] = acc | bit[f"z{j}"]
            for u in range(1, M + 1):
                acc |= bit[f"a{j}_{u}"]
                d_arr[u] = acc
                c_arr[u] = acc | bit[f"z{j}"]
            d_arr[M + 1] = acc | bit[f"y{j}_1"]
            D_mask[j] = d_arr
            C_mask[j] = c_arr

    bp1, bp2 = bit["p1"], bit["p2"]
    bp12 = bp1 | bp2

    def x_chain(j, add_mask):
        return [X_pref[j][l] | add_mask for l in range(1, L + 1)]

    def r_chain(add_mask):
        return [R_pref[l] | add_mask for l in range(1, L + 1)]

    trees = []

    # 1. Backbone & guard trees (B1, B2, B0')
    b1 = [X_pref[1][l] for l in range(2, L + 1)] + r_chain(bp12)
    b2 = [X_pref[0][l] for l in range(2, L + 1)] + r_chain(bp12)
    for t in range(K):
        j, jb, M = 2 * t + 2, 2 * t + 3, Ms[t]
        b1.extend(X_pref[j][l] for l in range(2, L + 1))
        b1.extend(D_mask[j][u] for u in range(1, M + 1))
        b1.extend(D_mask[j][M] | Y_pref[j][l] for l in range(1, L + 1))
        b2.extend(X_pref[jb][l] for l in range(2, L + 1))
        b2.extend(D_mask[jb][u] for u in range(1, M + 1))
        b2.extend(D_mask[jb][M] | Y_pref[jb][l] for l in range(1, L + 1))
    b0p = [R_pref[l] for l in range(2, L + 1)] + x_chain(0, bp12)
    trees.append(("B1", b1))
    trees.append(("B2", b2))
    trees.append(("B0p", b0p))

    # 2. All-caterpillar trees (T^{all-cat}, T^{all-cat}') including {X_i(L) : 2 <= i < m}
    ac1 = x_chain(0, bp1) + x_chain(1, bp2) + [X_pref[i][L] for i in range(2, m)]
    ac2 = x_chain(0, bp1) + x_chain(1, bp2) + [X_pref[i][L] for i in range(2, m)]
    for t in range(K):
        j, jb, M = 2 * t + 2, 2 * t + 3, Ms[t]
        bw = bit[f"w{t}"]
        bz_j, bz_jb = bit[f"z{j}"], bit[f"z{jb}"]
        ac1.extend(C_mask[j][M] | Y_pref[j][l] for l in range(1, L + 1))
        ac1.append(bw | bz_jb)
        ac1.extend(D_mask[jb][M] | Y_pref[jb][l] | bw | bz_jb for l in range(1, L + 1))
        ac2.extend(C_mask[jb][M] | Y_pref[jb][l] for l in range(1, L + 1))
        ac2.append(bw | bz_j)
        ac2.extend(D_mask[j][M] | Y_pref[j][l] | bw | bz_j for l in range(1, L + 1))
    trees.append(("allcat_1", ac1))
    trees.append(("allcat_2", ac2))

    # 3. Anchor disjointness & root-separation trees (T^{disj}, T^{sep})
    j_pairs = [
        (j1, j2)
        for j1, j2 in itertools.permutations(range(m), 2)
        if not comp(j1, j2)
    ]
    for j1, j2 in j_pairs:
        trees.append((f"disj_{j1}_{j2}", x_chain(j1, bp1) + x_chain(j2, bp2)))
    for j in range(m):
        trees.append((f"sep1_{j}", x_chain(j, bp1) + r_chain(bp2)))
        trees.append((f"sep2_{j}", r_chain(bp1) + x_chain(j, bp2)))

    # 4. Pure multi-anchor hub-forcing trees (T^{esc}, T^{pin}, T^{both2}, T^{3hub}, T^{allZ})
    #    ZERO single-anchor subclusters!
    z_range = list(range(2, m))
    all_z_mask = 0
    for zi in z_range:
        all_z_mask |= bit[f"z{zi}"]
    r_p12 = r_chain(bp12)
    r_p1 = r_chain(bp1)
    r_p2 = r_chain(bp2)
    r_pure = [R_pref[l] for l in range(2, L + 1)]
    for j1, j2 in j_pairs:
        x1_p1 = x_chain(j1, bp1)
        x2_p2 = x_chain(j2, bp2)
        for i1, i2 in itertools.permutations(z_range, 2):
            bz1, bz2 = bit[f"z{i1}"], bit[f"z{i2}"]
            x1_p1_z1 = x_chain(j1, bp1 | bz1)
            x2_z2 = x_chain(j2, bz2)
            trees.append((
                f"esc_{j1}_{j2}_{i1}_{i2}",
                x1_p1_z1 + x_chain(j2, bp2 | bz2),
            ))
            trees.append((
                f"pin_{j1}_{j2}_{i1}_{i2}",
                r_p12 + x_chain(j1, bz1) + x2_z2,
            ))
            trees.append((
                f"threehub1_{j1}_{j2}_{i1}_{i2}",
                r_p2 + x1_p1_z1 + x2_z2,
            ))
            trees.append((
                f"threehub2_{j1}_{j2}_{i1}_{i2}",
                r_p1 + x_chain(j1, bp2 | bz1) + x2_z2,
            ))
            if i1 < i2:
                bz12 = bz1 | bz2
                trees.append((
                    f"both2_1_{j1}_{j2}_{i1}_{i2}",
                    x_chain(j1, bp1 | bz12) + x2_p2,
                ))
                trees.append((
                    f"both2_2_{j1}_{j2}_{i1}_{i2}",
                    x1_p1 + x_chain(j2, bp2 | bz12),
                ))
        for i in z_range:
            bzi = bit[f"z{i}"]
            rest_z = all_z_mask ^ bzi
            trees.append((
                f"allz1_{j1}_{j2}_{i}",
                x_chain(j1, bp1 | bzi) + x_chain(j2, bp2 | rest_z),
            ))
            trees.append((
                f"allz2_{j1}_{j2}_{i}",
                x_chain(j1, bp1 | rest_z) + x_chain(j2, bp2 | bzi),
            ))

    # 5. Not-top trees (T^{nottop})
    x0_p1 = x_chain(0, bp1)
    x1_p2 = x_chain(1, bp2)
    for t in range(K):
        j, jb, M = 2 * t + 2, 2 * t + 3, Ms[t]
        trees.append((f"nottop_{t}_a", [C_mask[j][M]] + x0_p1 + x1_p2))
        trees.append((f"nottop_{t}_b", [C_mask[jb][M]] + x0_p1 + x1_p2))

    # 6. Complementation trees (T^{\le}, upgraded T^{\ge})
    for t in range(K):
        j, jb, M = 2 * t + 2, 2 * t + 3, Ms[t]
        bz_pair = bit[f"z{j}"] | bit[f"z{jb}"]
        x0_p1_zz = x_chain(0, bp1 | bz_pair)
        for u in range(M + 1):
            trees.append((f"le_{t}_{u}", [C_mask[j][u], C_mask[jb][M - u]] + x0_p1 + r_p2))
        for u in range(1, M + 2):
            trees.append((
                f"ge_{t}_{u}",
                [D_mask[j][u], D_mask[jb][M + 2 - u]] + x0_p1_zz + x1_p2 + r_pure,
            ))

    # 7. Edge-domain trees (T^{dom})
    for (i, j) in pairs_ij:
        t = edge_t[(i, j)]
        jj, jb = 2 * t + 2, 2 * t + 3
        Eij = edge_sets[(i, j)]
        for u in range(1, N + 1):
            for v in range(1, N + 1):
                if (u, v) not in Eij:
                    c = N * (u - 1) + v
                    trees.append((
                        f"dom_{i}_{j}_{u}_{v}",
                        [C_mask[jj][c - 1], C_mask[jb][N * N - c]] + x0_p1 + r_p2,
                    ))

    # 8. Base-N encoding trees (T^{enc1}, T^{enc2})
    for (i, j) in pairs_ij:
        ti, tj, tij = i - 1, j - 1, edge_t[(i, j)]
        for u in range(1, N + 1):
            for v in range(1, N + 1):
                c = N * (u - 1) + v
                trees.append((
                    f"enc1_{i}_{j}_{u}_{v}",
                    [
                        C_mask[2 * ti + 2][u - 1],
                        C_mask[2 * tj + 2][v - 1],
                        C_mask[2 * tij + 3][N * N + 1 - c],
                    ] + r_p12,
                ))
                trees.append((
                    f"enc2_{i}_{j}_{u}_{v}",
                    [
                        C_mask[2 * ti + 3][N - u],
                        C_mask[2 * tj + 3][N - v],
                        C_mask[2 * tij + 2][c],
                    ] + r_p12,
                ))

    if check_laminarity:
        for _, cls in trees:
            check_laminar_masks(cls, full_mask)

    return {
        "taxa": taxa,
        "bit": bit,
        "full_mask": full_mask,
        "Ms": Ms,
        "K": K,
        "m": m,
        "r_star": r_star,
        "L": L,
        "edge_t": edge_t,
        "trees": trees,
    }


def check_dag_and_leaves(parents, expected_r, expected_taxa):
    indeg = {v: len(ps) for v, ps in parents.items()}
    children = {v: [] for v in parents}
    for v, ps in parents.items():
        for p in ps:
            children[p].append(v)
    q = [v for v, d in indeg.items() if d == 0]
    assert q == ["R"], f"Expected unique root R, got {q}"
    seen = 0
    while q:
        u = q.pop()
        seen += 1
        for c in children[u]:
            indeg[c] -= 1
            if indeg[c] == 0:
                q.append(c)
    assert seen == len(parents), "Network is not a DAG"
    r = sum(max(0, len(ps) - 1) for ps in parents.values())
    assert r == expected_r, f"Expected r={expected_r}, got {r}"
    leaves = {v for v, cs in children.items() if not cs}
    assert leaves == set(expected_taxa), "Leaf set mismatch"
    return r, leaves


def build_network(k, N, qs, custom_q=None):
    """Build canonical phylogenetic network N (PROOF.md §4) on all taxa."""
    pairs_ij = [(i, j) for i in range(1, k + 1) for j in range(i + 1, k + 1)]
    K = k + len(pairs_ij)
    m = 2 * K + 2
    r_star = 8 * K + 4
    L = 2 * r_star + 3
    Ms = [N] * k + [N * N] * len(pairs_ij)
    vals = list(qs) + [N * (qs[i - 1] - 1) + qs[j - 1] for (i, j) in pairs_ij]

    parents = {}

    def add(v, ps):
        assert v not in parents, f"Duplicate node {v}"
        parents[v] = list(ps)

    add("R", [])

    # 1. Root-anchor caterpillar R_0
    prev = "R"
    for l in range(L, 0, -1):
        cur = f"cR_{l}"
        add(cur, [prev])
        add(f"r0_{l}", [cur])
        prev = cur

    # 2. Anchor caterpillars X_0, X_1
    for a in (0, 1):
        prev = "R"
        for l in range(L, 0, -1):
            cur = f"c{a}_{l}"
            add(cur, [prev])
            add(f"x{a}_{l}", [cur])
            prev = cur

    # 3. Pair caterpillars S_j U Y_j (2 <= j < m)
    q_map = {}
    for t in range(K):
        M = Ms[t]
        j_pair = (2 * t + 2, 2 * t + 3)
        default_qs = (vals[t], M + 1 - vals[t])
        for s_idx, q_def in zip(j_pair, default_qs):
            q = custom_q[s_idx] if (custom_q is not None and s_idx in custom_q) else q_def
            q_map[s_idx] = q
            assert 0 <= q <= M + 1
            prev = "R"
            if q == M + 1:
                add(f"b{s_idx}", [prev])
                add(f"t{s_idx}", [f"b{s_idx}"])
                prev = f"b{s_idx}"
            for l in range(L, 0, -1):
                cur = f"d{s_idx}_{l}"
                add(cur, [prev])
                add(f"y{s_idx}_{l}", [cur])
                prev = cur
            for u in range(M, 0, -1):
                if u == q:
                    add(f"b{s_idx}", [prev])
                    add(f"t{s_idx}", [f"b{s_idx}"])
                    prev = f"b{s_idx}"
                cur = f"n{s_idx}_{u}"
                add(cur, [prev])
                add(f"a{s_idx}_{u}", [cur])
                prev = cur
            if q == 0:
                add(f"b{s_idx}", [prev])
                add(f"t{s_idx}", [f"b{s_idx}"])
                prev = f"b{s_idx}"
            for l in range(L, 0, -1):
                cur = f"c{s_idx}_{l}"
                add(cur, [prev])
                add(f"x{s_idx}_{l}", [cur])
                prev = cur
        add(f"aa{t}", [f"c{2 * t + 2}_1", f"c{2 * t + 3}_1"])

    hub_ps = ["c0_1", "c1_1"] + [f"aa{t}" for t in range(K)]
    add("h1", hub_ps)
    add("h2", hub_ps)
    add("p1", ["h1", "cR_1"])
    add("p2", ["h2", "cR_1"])

    for t in range(K):
        j, jb = 2 * t + 2, 2 * t + 3
        add(f"z{j}", [f"t{j}", "h1", "h2"])
        add(f"z{jb}", [f"t{jb}", "h1", "h2"])
        add(f"w{t}", [f"t{j}", f"t{jb}"])

    return parents, r_star, vals, q_map


class SwitchingEvaluator:
    """Exact bitmask softwired switching evaluator with incremental dirty-ancestor updates."""

    def __init__(self, parents, bit, full_mask, default_choice=None):
        self.parents = parents
        self.bit = bit
        self.full_mask = full_mask

        # Compute deterministic topological order (leaves first, R last)
        indeg = {v: len(ps) for v, ps in parents.items()}
        children_all = {v: [] for v in parents}
        for v, ps in parents.items():
            for p in ps:
                children_all[p].append(v)
        order_top = []
        stack = ["R"]
        while stack:
            u = stack.pop()
            order_top.append(u)
            for c in children_all[u]:
                indeg[c] -= 1
                if indeg[c] == 0:
                    stack.append(c)
        assert len(order_top) == len(parents)
        self.order_bot = list(reversed(order_top))
        self.rank = {v: idx for idx, v in enumerate(self.order_bot)}
        self.n = len(self.order_bot)
        self.root_id = self.rank["R"]

        # Base switching (integer-indexed for fast exact incremental updates)
        self.retics = {v: list(ps) for v, ps in parents.items() if len(ps) > 1}
        self.base_parent_name = {}
        self.base_parent_i = [-1] * self.n
        self.base_children_i = [[] for _ in range(self.n)]
        self.leaf_bit_i = [0] * self.n
        for u_id, v in enumerate(self.order_bot):
            self.leaf_bit_i[u_id] = bit.get(v, 0)
            ps = parents[v]
            if not ps:
                self.base_parent_name[v] = None
                self.base_parent_i[u_id] = -1
            else:
                p = default_choice[v] if (default_choice is not None and v in default_choice) else ps[0]
                assert p in ps
                self.base_parent_name[v] = p
                p_id = self.rank[p]
                self.base_parent_i[u_id] = p_id
                self.base_children_i[p_id].append(u_id)

        self.base_mask_i = [0] * self.n
        self.base_mask_verts = {}
        for u_id in range(self.n):
            m = self.leaf_bit_i[u_id]
            for c_id in self.base_children_i[u_id]:
                m |= self.base_mask_i[c_id]
            self.base_mask_i[u_id] = m
            if m.bit_count() >= 2:
                self.base_mask_verts.setdefault(m, []).append(u_id)
        assert self.base_mask_i[self.root_id] == full_mask

    def naive_clusters(self, choice):
        """Full bottom-up computation over all V(N) (reference oracle)."""
        ch_children = [[] for _ in range(self.n)]
        rank = self.rank
        for u_id, v in enumerate(self.order_bot):
            ps = self.parents[v]
            if ps:
                p = choice[v] if v in choice else self.base_parent_name[v]
                ch_children[rank[p]].append(u_id)
        memo = [0] * self.n
        out = set()
        leaf_bit_i = self.leaf_bit_i
        for u_id in range(self.n):
            m = leaf_bit_i[u_id]
            for c_id in ch_children[u_id]:
                m |= memo[c_id]
            memo[u_id] = m
            if m.bit_count() >= 2:
                out.add(m)
        assert memo[self.root_id] == self.full_mask
        return out

    def displays_fast(self, choice, target_clusters):
        """Exact incremental check updating only ancestors of changed reticulations."""
        rank = self.rank
        base_parent_i = self.base_parent_i
        override = {}
        removed_from = {}
        added_to = {}
        for v, p in choice.items():
            u_id = rank[v]
            new_p = rank[p]
            old_p = base_parent_i[u_id]
            if new_p != old_p:
                override[u_id] = new_p
                rem = removed_from.get(old_p)
                if rem is None:
                    removed_from[old_p] = {u_id}
                else:
                    rem.add(u_id)
                add = added_to.get(new_p)
                if add is None:
                    added_to[new_p] = [u_id]
                else:
                    add.append(u_id)

        if not override:
            bmv = self.base_mask_verts
            return all(c in bmv for c in target_clusters)

        # Collect every vertex whose leaf set can differ from base_mask_i
        dirty = set()
        for old_p in removed_from:
            u = old_p
            while u != -1 and u not in dirty:
                dirty.add(u)
                u = base_parent_i[u]
        for new_p in added_to:
            u = new_p
            while u != -1 and u not in dirty:
                dirty.add(u)
                u = override.get(u, base_parent_i[u])

        # Recompute new_mask for dirty vertices in bottom-up topological order
        base_children_i = self.base_children_i
        base_mask_i = self.base_mask_i
        leaf_bit_i = self.leaf_bit_i
        new_mask = {}
        new_set = set()
        for u in sorted(dirty):
            m = leaf_bit_i[u]
            rem = removed_from.get(u)
            if rem is None:
                for c in base_children_i[u]:
                    m |= new_mask[c] if c in new_mask else base_mask_i[c]
            else:
                for c in base_children_i[u]:
                    if c not in rem:
                        m |= new_mask[c] if c in new_mask else base_mask_i[c]
            add = added_to.get(u)
            if add is not None:
                for c in add:
                    m |= new_mask[c] if c in new_mask else base_mask_i[c]
            new_mask[u] = m
            new_set.add(m)
        assert new_mask[self.root_id] == self.full_mask

        bmv = self.base_mask_verts
        for cl in target_clusters:
            if cl in new_set:
                continue
            verts = bmv.get(cl)
            if verts is None or all(v in dirty for v in verts):
                return False
        return True


def make_canonical_choice(parents, Ms, K, q_map, name, variant="canonical"):
    """Construct explicit switching (PROOF.md §4) for canonical and equality-family variants."""
    retics = {v: ps for v, ps in parents.items() if len(ps) > 1}
    ch = {v: ps[0] for v, ps in retics.items()}

    h1_top = "h1_0" if variant in ("N_bin", "N_bin2") else "h1"
    h2_top = "h2_0" if variant in ("N_bin", "N_bin2") else "h2"
    p1_node = "u_p1" if variant == "N_bin2" else "p1"
    p2_node = "u_p2" if variant == "N_bin2" else "p2"
    p1_h = "h1_5" if variant in ("N_bin", "N_bin2") else "h1"
    p2_h = "h2_5" if variant in ("N_bin", "N_bin2") else "h2"
    sw = variant == "N_swapped_hub"
    ct = variant == "N_bin_ct"

    def hub_node(which):
        return (p1_h if which == "h1" else p2_h)

    def set_z(idx, mode):
        # mode in ("t", "h1", "h2")
        zv = f"z{idx}"
        if variant in ("N_bin", "N_bin2"):
            if mode == "t":
                ch[zv] = f"t{idx}"
            elif mode == "h1":
                ch[zv] = f"h1_{idx - 2}"
            else:
                ch[zv] = f"h2_{idx - 2}"
        elif variant == "N_V0_DISJOINT" and idx == 2:
            if mode == "t":
                ch["q2"] = "t2"
                ch["z2"] = "q2"
            elif mode == "h1":
                ch["q2"] = "h1"
                ch["z2"] = "q2"
            else:
                ch["q2"] = "t2"
                ch["z2"] = "h2"
        elif variant == "N_CYCLE_GOOD" and idx == 2:
            if mode == "t":
                ch["z2"] = "t2"
            elif mode == "h1":
                ch["q2"] = "h1"
                ch["z2"] = "q2"
            else:
                ch["q2"] = "h2"
                ch["z2"] = "q2"
        else:
            ch[zv] = f"t{idx}" if mode == "t" else mode

    def anchor_exit(j):
        base = f"c{j}_1" if j <= 1 else f"aa{(j - 2) // 2}"
        return f"ct_{base}" if ct else base

    def attach_hub(h_which, j):
        ht = h1_top if h_which == "h1" else h2_top
        ch[ht] = anchor_exit(j)
        if j >= 2:
            t = (j - 2) // 2
            ch[f"aa{t}"] = f"c{j}_1"
            other = (2 * t + 3) if j == 2 * t + 2 else (2 * t + 2)
            ch[f"w{t}"] = f"t{other}"

    # Defaults (note in N_swapped_hub: h1 misses c0_1, h2 misses c1_1!)
    ch[p1_node] = "cR_1"
    ch[p2_node] = "cR_1"
    ch[h1_top] = anchor_exit(1 if sw else 0)
    ch[h2_top] = anchor_exit(0)
    for t in range(K):
        ch[f"aa{t}"] = f"c{2 * t + 2}_1"
        set_z(2 * t + 2, "t")
        set_z(2 * t + 3, "t")
        ch[f"w{t}"] = f"t{2 * t + 3}"

    def pair_hubs(j1, j2):
        # Return (hub_for_j1, hub_for_j2) respecting N_swapped_hub constraints
        if sw and (j1 == 0 or j2 == 1):
            return "h2", "h1"
        return "h1", "h2"

    parts = name.split("_")
    kind = parts[0]

    if name == "B1":
        h_z = "h2" if sw else "h1"
        ch[h1_top] = anchor_exit(1 if sw else 0)
        ch[h2_top] = anchor_exit(0)
        for t in range(K):
            set_z(2 * t + 2, h_z)
            set_z(2 * t + 3, h_z)
            ch[f"w{t}"] = f"t{2 * t + 3}"
    elif name == "B2":
        h_z = "h1"
        ch[h1_top] = anchor_exit(1)
        ch[h2_top] = anchor_exit(0 if sw else 1)
        for t in range(K):
            set_z(2 * t + 2, h_z)
            set_z(2 * t + 3, h_z)
            ch[f"w{t}"] = f"t{2 * t + 2}"
    elif name == "B0p":
        if sw:
            ch[h2_top] = anchor_exit(0)
            ch[p1_node] = "h2"
            ch[p2_node] = "h2"
        else:
            ch[h1_top] = anchor_exit(0)
            ch[h2_top] = anchor_exit(0)
            ch[p1_node] = p1_h
            ch[p2_node] = p2_h
    elif name in ("allcat_1", "allcat_2"):
        ha, hb = pair_hubs(0, 1)
        attach_hub(ha, 0)
        attach_hub(hb, 1)
        ch[p1_node] = hub_node(ha)
        ch[p2_node] = hub_node(hb)
        side_off = 3 if name == "allcat_1" else 2
        for t in range(K):
            ch[f"w{t}"] = f"t{2 * t + side_off}"
    elif kind == "disj":
        j1, j2 = int(parts[1]), int(parts[2])
        ha, hb = pair_hubs(j1, j2)
        attach_hub(ha, j1)
        attach_hub(hb, j2)
        ch[p1_node] = hub_node(ha)
        ch[p2_node] = hub_node(hb)
    elif kind == "sep1":
        j = int(parts[1])
        ha = "h2" if (sw and j == 0) else "h1"
        attach_hub(ha, j)
        ch[p1_node] = hub_node(ha)
        ch[p2_node] = "cR_1"
    elif kind == "sep2":
        j = int(parts[1])
        hb = "h1" if (sw and j == 1) else "h2"
        attach_hub(hb, j)
        ch[p1_node] = "cR_1"
        ch[p2_node] = hub_node(hb)
    elif kind in ("esc", "pin"):
        j1, j2, i1, i2 = int(parts[1]), int(parts[2]), int(parts[3]), int(parts[4])
        ha, hb = pair_hubs(j1, j2)
        attach_hub(ha, j1)
        attach_hub(hb, j2)
        if kind == "esc":
            ch[p1_node] = hub_node(ha)
            ch[p2_node] = hub_node(hb)
        set_z(i1, ha)
        set_z(i2, hb)
    elif kind == "both2":
        side, j1, j2, i1, i2 = int(parts[1]), int(parts[2]), int(parts[3]), int(parts[4]), int(parts[5])
        ha, hb = pair_hubs(j1, j2)
        attach_hub(ha, j1)
        attach_hub(hb, j2)
        ch[p1_node] = hub_node(ha)
        ch[p2_node] = hub_node(hb)
        hub_target = ha if side == 1 else hb
        set_z(i1, hub_target)
        set_z(i2, hub_target)
    elif kind == "threehub1":
        j1, j2, i1, i2 = int(parts[1]), int(parts[2]), int(parts[3]), int(parts[4])
        ha, hb = pair_hubs(j1, j2)
        attach_hub(ha, j1)
        attach_hub(hb, j2)
        ch[p1_node] = hub_node(ha)
        ch[p2_node] = "cR_1"
        set_z(i1, ha)
        set_z(i2, hb)
    elif kind == "threehub2":
        j1, j2, i1, i2 = int(parts[1]), int(parts[2]), int(parts[3]), int(parts[4])
        ha, hb = pair_hubs(j1, j2)
        if not sw:
            ha, hb = "h2", "h1"
        attach_hub(ha, j1)
        attach_hub(hb, j2)
        ch[p1_node] = "cR_1"
        ch[p2_node] = hub_node(ha)
        set_z(i1, ha)
        set_z(i2, hb)
    elif kind in ("allz1", "allz2"):
        j1, j2, i = int(parts[1]), int(parts[2]), int(parts[3])
        ha, hb = pair_hubs(j1, j2)
        attach_hub(ha, j1)
        attach_hub(hb, j2)
        ch[p1_node] = hub_node(ha)
        ch[p2_node] = hub_node(hb)
        hi_single = ha if kind == "allz1" else hb
        hi_rest = hb if kind == "allz1" else ha
        for zi in range(2, 2 * K + 2):
            set_z(zi, hi_single if zi == i else hi_rest)
    elif kind == "nottop":
        t, side = int(parts[1]), parts[2]
        j = 2 * t + (2 if side == "a" else 3)
        other = 2 * t + (3 if side == "a" else 2)
        ha, hb = pair_hubs(0, 1)
        attach_hub(ha, 0)
        attach_hub(hb, 1)
        ch[p1_node] = hub_node(ha)
        ch[p2_node] = hub_node(hb)
        set_z(j, "t")
        ch[f"w{t}"] = f"t{other}"
    elif kind == "ge":
        t, u = int(parts[1]), int(parts[2])
        j, jb, M = 2 * t + 2, 2 * t + 3, Ms[t]
        ha, hb = pair_hubs(0, 1)
        attach_hub(ha, 0)
        attach_hub(hb, 1)
        ch[p1_node] = hub_node(ha)
        ch[p2_node] = hub_node(hb)
        set_z(j, ha)
        set_z(jb, ha)
        if q_map[j] >= u:
            ch[f"w{t}"] = f"t{j}"
        elif q_map[jb] >= M + 2 - u:
            ch[f"w{t}"] = f"t{jb}"
        else:
            return None
    elif kind in ("le", "dom"):
        if kind == "le":
            t, u1 = int(parts[1]), int(parts[2])
            j1, j2, M = 2 * t + 2, 2 * t + 3, Ms[t]
            u2 = M - u1
        else:
            i_c, j_c, u_v, v_v = int(parts[1]), int(parts[2]), int(parts[3]), int(parts[4])
            N_val = Ms[0]
            k_val = sum(1 for x in Ms if x == N_val)
            pairs_ij = [(a, b) for a in range(1, k_val + 1) for b in range(a + 1, k_val + 1)]
            t = k_val + pairs_ij.index((i_c, j_c))
            j1, j2 = 2 * t + 2, 2 * t + 3
            c_val = N_val * (u_v - 1) + v_v
            u1, u2 = c_val - 1, N_val * N_val - c_val
        ha, hb = ("h2", "h1") if sw else ("h1", "h2")
        attach_hub(ha, 0)
        ch[p1_node] = hub_node(ha)
        ch[p2_node] = "cR_1"
        if q_map[j1] <= u1 and q_map[j2] > u2:
            attach_hub(hb, j2)
            set_z(j1, "t")
            ch[f"w{t}"] = f"t{j2}"
            set_z(j2, hb)
        elif q_map[j2] <= u2 and q_map[j1] > u1:
            attach_hub(hb, j1)
            set_z(j2, "t")
            ch[f"w{t}"] = f"t{j1}"
            set_z(j1, hb)
        else:
            return None
    elif kind in ("enc1", "enc2"):
        i_c, j_c, u_v, v_v = int(parts[1]), int(parts[2]), int(parts[3]), int(parts[4])
        N_val = Ms[0]
        k_val = sum(1 for x in Ms if x == N_val)
        pairs_ij = [(a, b) for a in range(1, k_val + 1) for b in range(a + 1, k_val + 1)]
        ti, tj, tij = i_c - 1, j_c - 1, k_val + pairs_ij.index((i_c, j_c))
        c_val = N_val * (u_v - 1) + v_v
        if kind == "enc1":
            tri = [
                (2 * ti + 2, u_v - 1),
                (2 * tj + 2, v_v - 1),
                (2 * tij + 3, N_val * N_val + 1 - c_val),
            ]
        else:
            tri = [
                (2 * ti + 3, N_val - u_v),
                (2 * tj + 3, N_val - v_v),
                (2 * tij + 2, c_val),
            ]
        winners = [(j, u) for (j, u) in tri if q_map[j] <= u]
        losers = [(j, u) for (j, u) in tri if q_map[j] > u]
        if not winners:
            return None
        assert len(losers) <= 2
        for (j, _) in tri:
            t = (j - 2) // 2
            other = (2 * t + 3) if j == 2 * t + 2 else (2 * t + 2)
            ch[f"w{t}"] = f"t{other}"
        for (j, _) in winners:
            set_z(j, "t")
        for ha, (j, _) in zip(("h1", "h2"), losers):
            set_z(j, ha)
            attach_hub(ha, j)
    else:
        raise ValueError(f"Unknown tree family: {name}")

    for v, p in ch.items():
        assert p in parents[v], f"Invalid parent {p} for {v} in {name} ({variant})"
    return ch


def exhaustive_search(ev, target_clusters, rel_vars):
    base = {v: ev.base_parent_name[v] for v in ev.retics}
    rv = [v for v in rel_vars if v in ev.retics]
    for choices in itertools.product(*(ev.retics[v] for v in rv)):
        ch = dict(base)
        for v, p in zip(rv, choices):
            ch[v] = p
        if ev.displays_fast(ch, target_clusters):
            return True
    return False


def default_canonical_choice(parents, K):
    ch = {v: ps[0] for v, ps in parents.items() if len(ps) > 1}
    if "p1" in ch and "cR_1" in parents["p1"]:
        ch["p1"] = "cR_1"
    if "p2" in ch and "cR_1" in parents["p2"]:
        ch["p2"] = "cR_1"
    if "h1" in ch and "c0_1" in parents["h1"]:
        ch["h1"] = "c0_1"
    if "h2" in ch and "c0_1" in parents["h2"]:
        ch["h2"] = "c0_1"
    for t in range(K):
        if f"aa{t}" in ch and f"c{2 * t + 2}_1" in parents[f"aa{t}"]:
            ch[f"aa{t}"] = f"c{2 * t + 2}_1"
        if f"w{t}" in ch and f"t{2 * t + 3}" in parents[f"w{t}"]:
            ch[f"w{t}"] = f"t{2 * t + 3}"
    return ch


def verify_end_to_end():
    # 1. k=2, N=2 (K=3, m=8, r*=28, L=59, |X|=912)
    inst2 = build_instance(2, 2, {(1, 2): {(1, 2)}}, check_laminarity=True)
    assert inst2["K"] == 3 and inst2["m"] == 8 and inst2["r_star"] == 28 and inst2["L"] == 59
    assert len(inst2["taxa"]) == 912
    for q1, q2 in itertools.product((1, 2), repeat=2):
        parents, r, _, q_map = build_network(2, 2, (q1, q2))
        check_dag_and_leaves(parents, 28, inst2["taxa"])
        ev = SwitchingEvaluator(
            parents, inst2["bit"], inst2["full_mask"], default_canonical_choice(parents, 3)
        )
        fails = []
        for idx, (name, cls) in enumerate(inst2["trees"]):
            ch = make_canonical_choice(parents, inst2["Ms"], inst2["K"], q_map, name)
            if ch is None:
                ok = False
            else:
                ok = ev.displays_fast(ch, cls)
                if (q1, q2) == (1, 2) and idx % 20 == 0:
                    naive_set = ev.naive_clusters(ch)
                    naive_ok = all(c in naive_set for c in cls)
                    assert ok == naive_ok, f"Fast/naive mismatch on {name}"
            if not ok and name.startswith("dom_"):
                rel = ["p1", "p2", "h1", "h2", "aa2", "z6", "z7", "w2"]
                assert not exhaustive_search(ev, cls, rel), f"Unexpected bypass on {name}"
            if not ok:
                fails.append(name)
        if (q1, q2) == (1, 2):
            assert fails == [], f"YES (1,2) failed: {fails[:5]}"
        else:
            assert fails == [f"dom_1_2_{q1}_{q2}"], f"Wrong fails for {(q1, q2)}: {fails}"
    print(
        f"K2_N2_END_TO_END=PASS |X|={len(inst2['taxa'])} L={inst2['L']} "
        f"|T|={len(inst2['trees'])} r=28 yes_fails=0 no_fails=1,1,1"
    )

    # 2. k=3, N=2 (K=6, m=14, r*=52, L=107, |X|=2,945)
    yes_edges = {(1, 2): {(1, 1)}, (1, 3): {(1, 1)}, (2, 3): {(1, 1)}}
    inst3 = build_instance(3, 2, yes_edges, check_laminarity=True)
    assert inst3["K"] == 6 and inst3["m"] == 14 and inst3["r_star"] == 52 and inst3["L"] == 107
    assert len(inst3["taxa"]) == 2945
    parents3, _, _, q_map3 = build_network(3, 2, (1, 1, 1))
    check_dag_and_leaves(parents3, 52, inst3["taxa"])
    ev3 = SwitchingEvaluator(
        parents3, inst3["bit"], inst3["full_mask"], default_canonical_choice(parents3, 6)
    )
    fails3 = []
    checked_naive = 0
    for idx, (name, cls) in enumerate(inst3["trees"]):
        ch = make_canonical_choice(parents3, inst3["Ms"], inst3["K"], q_map3, name)
        ok = (ch is not None) and ev3.displays_fast(ch, cls)
        if not ok:
            fails3.append(name)
        if idx < 15 or (idx % 580 == 0 and checked_naive < 200):
            naive_set = ev3.naive_clusters(ch)
            naive_ok = all(c in naive_set for c in cls)
            assert ok == naive_ok, f"k=3 fast/naive mismatch on {name}"
            checked_naive += 1
    assert fails3 == [], f"k=3 YES failed: {fails3[:5]}"

    no_edges = {(1, 2): {(1, 1)}, (1, 3): {(1, 1)}, (2, 3): {(1, 2)}}
    inst3n = build_instance(3, 2, no_edges, check_laminarity=False)
    yes_map = dict(inst3["trees"])
    no_map = dict(inst3n["trees"])
    only_in_no = sorted(set(no_map) - set(yes_map))
    assert only_in_no == ["dom_2_3_1_1"], f"Unexpected NO diff: {only_in_no}"
    assert all(no_map[k] == yes_map[k] for k in set(no_map) & set(yes_map))
    # Verify dom_2_3_1_1 fails both constructively and exhaustively on its relevant retics
    assert make_canonical_choice(parents3, inst3n["Ms"], 6, q_map3, "dom_2_3_1_1") is None
    assert not exhaustive_search(
        ev3, no_map["dom_2_3_1_1"], ["p1", "p2", "h1", "h2", "aa5", "z12", "z13", "w5"]
    ), "k=3 dom_2_3_1_1 unexpectedly bypassed"
    print(
        f"K3_N2_END_TO_END=PASS |X|={len(inst3['taxa'])} L={inst3['L']} "
        f"|T|={len(inst3['trees'])} r=52 yes_fails=0 no_fails=dom_2_3_1_1 naive_xcheck={checked_naive}"
    )


def compute_quotient_dag(parents, K, m, L):
    """Compute exact Quotient DAG Q(N) (PROOF.md Step 0) using canonical clean subtrees T_j*."""
    # Cut incoming edges of R_ret(N) AND the m+1 anchor edges (c_{j,3}, c_{j,2})
    # (in our networks every anchor spine is reticulation-free, so ell_1=2, ell_2=3 gives
    # u_j* = c_{j,3}, c_j* = c_{j,2}, T_j* = subtree rooted at c_{j,2}).
    retics = {v for v, ps in parents.items() if len(ps) >= 2}
    anchor_roots = {f"c{j}_2": f"s{j}" for j in range(m)}
    anchor_roots["cR_2"] = "sR"

    # Build forest after cutting E^-(R_ret(N)) and (u_j*, c_j*)
    children = {v: [] for v in parents}
    for v, ps in parents.items():
        if v in retics or v in anchor_roots:
            continue
        if ps:
            children[ps[0]].append(v)

    comp_of = {}
    roots = ["R"] + sorted(anchor_roots.keys()) + sorted(retics)
    for root in roots:
        if root == "R":
            label = "v0"
        elif root in anchor_roots:
            label = anchor_roots[root]
        else:
            label = f"ret:{root}"
        st = [root]
        while st:
            u = st.pop()
            comp_of[u] = label
            for c in children[u]:
                st.append(c)

    # Restore ONLY reticulation edges E^-(R_ret(N)), preserving multiplicity
    q_edges = []
    for r in sorted(retics):
        dst = comp_of[r]
        for p in parents[r]:
            q_edges.append((comp_of[p], dst))
    return comp_of, q_edges


def verify_binarization_and_equality_families():
    inst = build_instance(2, 2, {(1, 2): {(1, 2)}}, check_laminarity=False)
    K, m, L = inst["K"], inst["m"], inst["L"]
    p_can, _, _, q_map = build_network(2, 2, (1, 2))
    _, q_can_edges = compute_quotient_dag(p_can, K, m, L)

    # 1. N_bin: replace h1, h2 with binary chains h_{a,0}->...->h_{a,5}, zero suppressible nodes
    p_bin = {v: list(ps) for v, ps in p_can.items()}
    h1_ps, h2_ps = p_bin.pop("h1"), p_bin.pop("h2")
    for a, hps in ((1, h1_ps), (2, h2_ps)):
        p_bin[f"h{a}_0"] = list(hps)
        for idx in range(1, 6):
            p_bin[f"h{a}_{idx}"] = [f"h{a}_{idx - 1}"]
    p_bin["p1"] = ["h1_5", "cR_1"]
    p_bin["p2"] = ["h2_5", "cR_1"]
    for i in range(2, 8):
        p_bin[f"z{i}"] = [f"t{i}", f"h1_{i - 2}", f"h2_{i - 2}"]
    check_dag_and_leaves(p_bin, 28, inst["taxa"])

    # 2. N_bin2: also resolve reticulation leaves p1, p2 below u_p1, u_p2 (zero suppressible nodes!)
    p_bin2 = {v: list(ps) for v, ps in p_bin.items()}
    p_bin2["u_p1"] = p_bin2["p1"]
    p_bin2["p1"] = ["u_p1"]
    p_bin2["u_p2"] = p_bin2["p2"]
    p_bin2["p2"] = ["u_p2"]
    check_dag_and_leaves(p_bin2, 28, inst["taxa"])
    # Verify zero suppressible (d^- == 1 and d^+ == 1) internal vertices in N_bin2!
    # (Only t_j and b_j on side-branches? No: b_j has d^+=2, t_j has children z_j, w_t => d^+=2!)
    ch_bin2 = {v: [] for v in p_bin2}
    for v, ps in p_bin2.items():
        for p in ps:
            ch_bin2[p].append(v)
    supp_bin2 = [v for v, ps in p_bin2.items() if len(ps) == 1 and len(ch_bin2[v]) == 1]
    # Note u_p1, u_p2 have d^-=2, d^+=1 (not suppressible); c_j, n_j, d_j have d^+=2; t_j has d^+=2!
    assert supp_bin2 == [], f"Unexpected suppressible nodes in N_bin2: {supp_bin2}"

    # Verify exact Quotient DAG isomorphism Q(N) == Q(N_bin) == Q(N_bin2)!
    def normalize_q(q_edges, remap):
        return sorted((remap.get(u, u), remap.get(v, v)) for u, v in q_edges)

    _, q_bin_edges = compute_quotient_dag(p_bin, K, m, L)
    _, q_bin2_edges = compute_quotient_dag(p_bin2, K, m, L)
    remap_bin = {"ret:h1_0": "ret:h1", "ret:h2_0": "ret:h2"}
    remap_bin2 = {
        "ret:h1_0": "ret:h1",
        "ret:h2_0": "ret:h2",
        "ret:u_p1": "ret:p1",
        "ret:u_p2": "ret:p2",
    }
    assert normalize_q(q_can_edges, {}) == normalize_q(q_bin_edges, remap_bin)
    assert normalize_q(q_can_edges, {}) == normalize_q(q_bin2_edges, remap_bin2)

    # 3. N_bin_ct: insert zero-cost d^-=1 binary resolution vertices ct_x between every
    #    anchor exit x in {c0_1, c1_1, aa0, aa1, aa2} and {h1, h2} (R2-B1/R2-B2 regression!)
    p_ct = {v: list(ps) for v, ps in p_can.items()}
    exits = ["c0_1", "c1_1", "aa0", "aa1", "aa2"]
    for ex in exits:
        p_ct[f"ct_{ex}"] = [ex]
    p_ct["h1"] = [f"ct_{ex}" for ex in exits]
    p_ct["h2"] = [f"ct_{ex}" for ex in exits]
    check_dag_and_leaves(p_ct, 28, inst["taxa"])
    _, q_ct_edges = compute_quotient_dag(p_ct, K, m, L)
    assert normalize_q(q_can_edges, {}) == normalize_q(q_ct_edges, {})

    # 4. N_V0_DISJOINT: q2 <- {t2, h1}, z2 <- {q2, h2}
    p_v0 = {v: list(ps) for v, ps in p_can.items()}
    p_v0["q2"] = ["t2", "h1"]
    p_v0["z2"] = ["q2", "h2"]
    check_dag_and_leaves(p_v0, 28, inst["taxa"])

    # 5. N_CYCLE_GOOD: q2 <- {h1, h2}, z2 <- {t2, q2}
    p_cyc = {v: list(ps) for v, ps in p_can.items()}
    p_cyc["q2"] = ["h1", "h2"]
    p_cyc["z2"] = ["t2", "q2"]
    check_dag_and_leaves(p_cyc, 28, inst["taxa"])

    # 6. N_swapped_hub (Split C equality family at r=28: Delta(A12)=0, Delta_out=2, 2-cut {h1,h2})
    p_sw = {v: list(ps) for v, ps in p_can.items()}
    p_sw["h1"] = ["c1_1", "aa0", "aa1", "aa2"]
    p_sw["h2"] = ["c0_1", "aa0", "aa1", "aa2"]
    p_sw["p1"] = ["h1", "h2", "cR_1"]
    p_sw["p2"] = ["h1", "h2", "cR_1"]
    check_dag_and_leaves(p_sw, 28, inst["taxa"])

    variants = [
        ("N_bin", p_bin),
        ("N_bin2", p_bin2),
        ("N_bin_ct", p_ct),
        ("N_V0_DISJOINT", p_v0),
        ("N_CYCLE_GOOD", p_cyc),
        ("N_swapped_hub", p_sw),
    ]
    n_trees = len(inst["trees"])
    for vname, vp in variants:
        ev = SwitchingEvaluator(
            vp, inst["bit"], inst["full_mask"], default_canonical_choice(vp, K)
        )
        for name, cls in inst["trees"]:
            ch = make_canonical_choice(vp, inst["Ms"], K, q_map, name, variant=vname)
            assert ch is not None and ev.displays_fast(ch, cls), f"{vname} failed {name}"
    print(
        f"BINARIZATION_AND_EQUALITY_FAMILIES=PASS variants=6 trees={n_trees}/{n_trees}@r=28 "
        f"Q_iso=PASS N_bin2_supp=0"
    )


def verify_adversarial_kills():
    inst = build_instance(2, 2, {(1, 2): set()}, check_laminarity=False)
    tree_map = dict(inst["trees"])

    # 1. Empty-graph q_j = 0, q_jb = M attack (killed by ge_0_1!)
    p_q0, _, _, _ = build_network(2, 2, (1, 2), custom_q={2: 0, 3: 2})
    check_dag_and_leaves(p_q0, 28, inst["taxa"])
    ev_q0 = SwitchingEvaluator(p_q0, inst["bit"], inst["full_mask"], default_canonical_choice(p_q0, 3))
    assert not exhaustive_search(
        ev_q0, tree_map["ge_0_1"], ["p1", "p2", "h1", "h2", "aa0", "z2", "z3", "w0"]
    ), "q_2=0, q_3=2 unexpectedly passed ge_0_1"

    # 2. q_6 = 1, q_7 = 3 (q_j + q_jb = M = 4) attack (killed by ge_2_2!)
    p_sumM, _, _, _ = build_network(2, 2, (1, 2), custom_q={6: 1, 7: 3})
    check_dag_and_leaves(p_sumM, 28, inst["taxa"])
    ev_sumM = SwitchingEvaluator(p_sumM, inst["bit"], inst["full_mask"], default_canonical_choice(p_sumM, 3))
    assert not exhaustive_search(
        ev_sumM, tree_map["ge_2_2"], ["p1", "p2", "h1", "h2", "aa2", "z6", "z7", "w2"]
    ), "q_6=1, q_7=3 unexpectedly passed ge_2_2"

    # 3. N_V0_DISJOINT with w_0 <- q_2 escape attempt at q_2 = 0, q_3 = 2 (killed by ge_0_1!)
    p_esc = {v: list(ps) for v, ps in p_q0.items()}
    p_esc["q2"] = ["t2", "h1"]
    p_esc["z2"] = ["q2", "h2"]
    p_esc["w0"] = ["q2", "t3"]
    check_dag_and_leaves(p_esc, 28, inst["taxa"])
    ev_esc = SwitchingEvaluator(p_esc, inst["bit"], inst["full_mask"], default_canonical_choice(p_esc, 3))
    assert not exhaustive_search(
        ev_esc, tree_map["ge_0_1"], ["p1", "p2", "h1", "h2", "aa0", "q2", "z2", "z3", "w0"]
    ), "w0<-q2 escape unexpectedly passed ge_0_1"

    # 4. R2-B1 CRITICAL REGRESSION: N_{b-z2, ct} WITH zero-cost d^-=1 binary resolution
    #    nodes ct_x at all 5 anchor exits AND ZERO suppressible nodes at r=28!
    #    (Bypassed ALL 5,546 R2 trees; now exhaustively KILLED by pure 3-anchor threehub1_0_1_2_3!)
    p_bz2, _, _, _ = build_network(2, 2, (1, 2))
    exits = ["c0_1", "c1_1", "aa0", "aa1", "aa2"]
    for ex in exits:
        p_bz2[f"ct_{ex}"] = [ex]
    p_bz2["h1"] = [f"ct_{ex}" for ex in exits]
    p_bz2["h2"] = [f"ct_{ex}" for ex in exits]
    p_bz2["b"] = ["cR_1", "h1"]
    p_bz2["p1"] = ["b", "h2"]
    p_bz2["p2"] = ["b", "h2"]
    p_bz2["z2"] = ["t2", "h1"]
    check_dag_and_leaves(p_bz2, 28, inst["taxa"])
    ch_bz2 = {v: [] for v in p_bz2}
    for v, ps in p_bz2.items():
        for pr in ps:
            ch_bz2[pr].append(v)
    supp_bz2 = [v for v, ps in p_bz2.items() if len(ps) == 1 and len(ch_bz2[v]) == 1]
    assert supp_bz2 == [], f"Unexpected suppressible nodes in N_{{b-z2,ct}}: {supp_bz2}"
    ev_bz2 = SwitchingEvaluator(p_bz2, inst["bit"], inst["full_mask"], default_canonical_choice(p_bz2, 3))
    assert not exhaustive_search(
        ev_bz2, tree_map["threehub1_0_1_2_3"], ["p1", "p2", "b", "h1", "h2", "aa0", "z2", "z3", "w0"]
    ), "N_{b-z2,ct} unexpectedly passed threehub1_0_1_2_3"

    # 5. NOCUT 3-path bypass (with ct_x resolution nodes) at r=28: killed by threehub1_1_0_4_2!
    p_nc, _, _, _ = build_network(2, 2, (1, 2))
    del p_nc["h1"]
    del p_nc["h2"]
    p_nc["h0"] = ["c0_1", "c1_1", "aa0", "aa1"]
    p_nc["vs"] = ["c1_1", "aa0", "aa1", "aa2"]
    p_nc["u"] = ["h0", "aa2"]
    p_nc["B"] = ["cR_1", "vs"]
    p_nc["p1"] = ["B", "u"]
    p_nc["p2"] = ["B", "u"]
    p_nc["z2"] = ["t2", "h0", "vs"]
    for i in range(3, 8):
        p_nc[f"z{i}"] = [f"t{i}", "vs", "u"]
    check_dag_and_leaves(p_nc, 28, inst["taxa"])
    ev_nc = SwitchingEvaluator(p_nc, inst["bit"], inst["full_mask"], default_canonical_choice(p_nc, 3))
    assert not exhaustive_search(
        ev_nc, tree_map["threehub1_1_0_4_2"], ["p1", "p2", "B", "u", "h0", "vs", "aa0", "aa1", "z2", "z4"]
    ), "NOCUT unexpectedly passed threehub1_1_0_4_2"

    # 6. m=2 TIGHT_RP at r=28: killed by threehub1_0_6_2_4!
    p_rp, _, _, _ = build_network(2, 2, (1, 2))
    del p_rp["h1"]
    p_rp["h0"] = ["c0_1", "c1_1", "aa0", "aa1"]
    p_rp["h2"] = ["h0", "c1_1", "aa0", "aa1", "aa2"]
    p_rp["B"] = ["cR_1", "h0"]
    p_rp["p1"] = ["B", "h2"]
    p_rp["p2"] = ["B", "h2"]
    for i in range(2, 8):
        p_rp[f"z{i}"] = [f"t{i}", "h0", "h2"]
    check_dag_and_leaves(p_rp, 28, inst["taxa"])
    ev_rp = SwitchingEvaluator(p_rp, inst["bit"], inst["full_mask"], default_canonical_choice(p_rp, 3))
    assert not exhaustive_search(
        ev_rp, tree_map["threehub1_0_6_2_4"], ["p1", "p2", "B", "h0", "h2", "aa2", "z2", "z4"]
    ), "m=2 TIGHT_RP unexpectedly passed threehub1_0_6_2_4"

    # 7. N_{p1->z2} (e_{p->A}=1 at r=28): killed by threehub2_0_1_3_2!
    p_p1z2, _, _, _ = build_network(2, 2, (1, 2))
    p_p1z2["u_p1"] = ["h1", "cR_1"]
    p_p1z2["p1"] = ["u_p1"]
    p_p1z2["z2"] = ["t2", "u_p1", "h2"]
    check_dag_and_leaves(p_p1z2, 28, inst["taxa"])
    ev_p1z2 = SwitchingEvaluator(p_p1z2, inst["bit"], inst["full_mask"], default_canonical_choice(p_p1z2, 3))
    assert not exhaustive_search(
        ev_p1z2, tree_map["threehub2_0_1_3_2"], ["u_p1", "p2", "h1", "h2", "aa0", "z2", "z3", "w0"]
    ), "N_{p1->z2} unexpectedly passed threehub2_0_1_3_2"

    # 8. Half-swapped hub (Delta(A12)=1, Delta_out=1 at r=28): killed by disj_0_1!
    p_hs, _, _, _ = build_network(2, 2, (1, 2))
    p_hs["h1"] = ["c1_1", "aa0", "aa1", "aa2"]
    p_hs["p1"] = ["h1", "h2", "cR_1"]
    check_dag_and_leaves(p_hs, 28, inst["taxa"])
    ev_hs = SwitchingEvaluator(p_hs, inst["bit"], inst["full_mask"], default_canonical_choice(p_hs, 3))
    assert not exhaustive_search(
        ev_hs, tree_map["disj_0_1"], ["p1", "p2", "h1", "h2"]
    ), "half-swapped unexpectedly passed disj_0_1"

    # 9. N_CROSS_ESCAPE (empty-graph q6=0, q7=4 cross-pair escape at r=28): killed by esc_0_1_2_6!
    p_ce, _, _, _ = build_network(2, 2, (1, 1), custom_q={6: 0, 7: 4})
    p_ce["p1"] = ["h2", "cR_1"]
    p_ce["p2"] = ["h1", "cR_1"]
    p_ce["q4"] = ["t4", "h1"]
    p_ce["q6"] = ["t6", "q4"]
    p_ce["z4"] = ["q4", "h2"]
    p_ce["z6"] = ["q6", "h2"]
    p_ce["w2"] = ["q6", "t7"]
    check_dag_and_leaves(p_ce, 28, inst["taxa"])
    ev_ce = SwitchingEvaluator(p_ce, inst["bit"], inst["full_mask"], default_canonical_choice(p_ce, 3))
    assert not exhaustive_search(
        ev_ce, tree_map["esc_0_1_2_6"], ["p1", "p2", "h1", "h2", "q4", "q6", "z2", "z4", "z6", "w2"]
    ), "N_CROSS_ESCAPE unexpectedly passed esc_0_1_2_6"

    # 10. N_DOUBLE_CROSS (empty-graph q6=0, q7=4 at r=28): killed by esc_0_1_5_6!
    p_dc, _, _, _ = build_network(2, 2, (1, 1), custom_q={6: 0, 7: 4})
    p_dc["p1"] = ["h2", "cR_1"]
    p_dc["p2"] = ["h1", "cR_1"]
    p_dc["q4"] = ["t4", "h1"]
    p_dc["q5"] = ["t5", "h2"]
    p_dc["q6"] = ["t6", "q4"]
    p_dc["z4"] = ["q4", "q5"]
    p_dc["z5"] = ["q5", "h1"]
    p_dc["z6"] = ["q6", "h2"]
    p_dc["w2"] = ["q6", "t7"]
    check_dag_and_leaves(p_dc, 28, inst["taxa"])
    ev_dc = SwitchingEvaluator(p_dc, inst["bit"], inst["full_mask"], default_canonical_choice(p_dc, 3))
    assert not exhaustive_search(
        ev_dc, tree_map["esc_0_1_5_6"], ["p1", "p2", "h1", "h2", "q4", "q5", "q6", "z4", "z5", "z6", "w2"]
    ), "N_DOUBLE_CROSS unexpectedly passed esc_0_1_5_6"

    # 11. N_SWAP_45_MODE_B (empty-graph q6=0, q7=4 Mode-B cross-escape bypassing ALL esc/pin/both2/3hub/ge
    #     at r=28!): exhaustively KILLED by allz1_0_1_6!
    p_s45, _, _, _ = build_network(2, 2, (1, 1), custom_q={6: 0, 7: 4})
    p_s45["r2"] = ["h1", "h2"]
    p_s45["z2"] = ["t2", "r2"]
    p_s45["r3"] = ["h1", "h2"]
    p_s45["z3"] = ["t3", "r3"]
    p_s45["r7"] = ["h1", "h2"]
    p_s45["z7"] = ["t7", "r7"]
    p_s45["q4"] = ["t4", "r2"]
    p_s45["z4"] = ["q4", "q5"]
    p_s45["q5"] = ["t5", "r7"]
    p_s45["z5"] = ["q5", "q4"]
    p_s45["q6"] = ["t6", "q4"]
    p_s45["z6"] = ["q6", "r3"]
    p_s45["w2"] = ["q6", "t7"]
    check_dag_and_leaves(p_s45, 28, inst["taxa"])
    ev_s45 = SwitchingEvaluator(p_s45, inst["bit"], inst["full_mask"], default_canonical_choice(p_s45, 3))
    # Note in allz1_0_1_6, p1<-h1<-c0_1 and p2<-h2<-c1_1 are forced, so fix h1/h2/p1/p2/aa* and exhaust over all 12 selector retics!
    base_s45 = default_canonical_choice(p_s45, 3)
    base_s45["h1"] = "c0_1"
    base_s45["h2"] = "c1_1"
    base_s45["p1"] = "h1"
    base_s45["p2"] = "h2"
    ev_s45_pin = SwitchingEvaluator(p_s45, inst["bit"], inst["full_mask"], base_s45)
    assert not exhaustive_search(
        ev_s45_pin,
        tree_map["allz1_0_1_6"],
        ["r2", "z2", "r3", "z3", "r7", "z7", "q4", "z4", "q5", "z5", "q6", "z6"],
    ), "N_SWAP_45_MODE_B unexpectedly passed allz1_0_1_6"

    # 12. Config 4' (qa<-{h1,t2}, qb<-{h2,t4}, z2,z4<-{qa,qb} at r=28): killed by ge_1_3!
    p_c4, _, _, _ = build_network(2, 2, (1, 2))
    p_c4["qa"] = ["h1", "t2"]
    p_c4["qb"] = ["h2", "t4"]
    p_c4["z2"] = ["qa", "qb"]
    p_c4["z4"] = ["qa", "qb"]
    check_dag_and_leaves(p_c4, 28, inst["taxa"])
    ev_c4 = SwitchingEvaluator(p_c4, inst["bit"], inst["full_mask"], default_canonical_choice(p_c4, 3))
    assert not exhaustive_search(
        ev_c4, tree_map["ge_1_3"], ["p1", "p2", "h1", "h2", "qa", "qb", "z2", "z4", "z5", "w1"]
    ), "Config4p unexpectedly passed ge_1_3"

    # 13. h=3 split-hub at r=28 (killed by esc_4_6_2_3!)
    p_h3, _, _, _ = build_network(2, 2, (1, 2))
    p_h3["h1"] = ["c0_1", "c1_1", "aa0"]
    p_h3["h3"] = ["aa1", "aa2"]
    p_h3["p1"] = ["h1", "h3", "cR_1"]
    check_dag_and_leaves(p_h3, 28, inst["taxa"])
    ev_h3 = SwitchingEvaluator(p_h3, inst["bit"], inst["full_mask"], default_canonical_choice(p_h3, 3))
    assert not exhaustive_search(
        ev_h3, tree_map["esc_4_6_2_3"], ["p1", "p2", "h1", "h2", "h3", "aa1", "aa2", "z2", "z3"]
    ), "h=3 split-hub unexpectedly passed esc_4_6_2_3"

    # 14. z2 <- {aa0, h1, h2} (below T_2*!) with t2/b2 spliced out: killed by allcat_1!
    p_z2aa, _, _, _ = build_network(2, 2, (1, 2))
    b2_par = p_z2aa["b2"][0]
    for v, ps in p_z2aa.items():
        p_z2aa[v] = [b2_par if x == "b2" else x for x in ps]
    del p_z2aa["t2"]
    del p_z2aa["b2"]
    p_z2aa["z2"] = ["aa0", "h1", "h2"]
    p_z2aa["w0"] = ["aa0", "t3"]
    check_dag_and_leaves(p_z2aa, 28, inst["taxa"])
    ev_z2aa = SwitchingEvaluator(p_z2aa, inst["bit"], inst["full_mask"], default_canonical_choice(p_z2aa, 3))
    assert not exhaustive_search(
        ev_z2aa, tree_map["allcat_1"], ["p1", "p2", "h1", "h2", "aa0", "z2", "z3", "w0"]
    ), "z2<-aa0 unexpectedly passed allcat_1"

    print(
        "ADVERSARIAL_KILLS=PASS count=14 q0_ge=KILLED sumM_ge=KILLED w_q2_esc=KILLED "
        "bz2_ct_3hub1=KILLED(supp=0) nocut_3hub1=KILLED tight_rp_3hub1=KILLED p1z2_3hub2=KILLED "
        "half_swapped_disj=KILLED cross_esc=KILLED double_cross_esc=KILLED "
        "swap45_modeb_allz1=KILLED c4p_ge=KILLED h3_esc=KILLED z2_aa0_allcat=KILLED"
    )


def verify_abstract_gadgets_and_bounds():
    # 1. Exact pair gadget with STRICT `<` pollution semantics (M = 2, 3, 4)
    for M in (2, 3, 4):
        ok_set = set()
        for q in range(M + 2):
            for qb in range(M + 2):
                if not (q <= M and qb <= M):
                    continue
                le_ok = True
                for u in range(M + 1):
                    found = False
                    for zc in ("t", "h2"):
                        for zbc in ("tb", "h2"):
                            if zc == "h2" and zbc == "h2":
                                continue
                            for wc in ("t", "tb"):
                                ok1 = (q <= u and wc != "t") if zc == "t" else not (wc == "t" and q < u)
                                ok2 = (qb <= M - u and wc != "tb") if zbc == "tb" else not (wc == "tb" and qb < M - u)
                                if ok1 and ok2:
                                    found = True
                                    break
                            if found:
                                break
                        if found:
                            break
                    if not found:
                        le_ok = False
                        break
                if not le_ok:
                    continue
                ge_ok = True
                for u in range(1, M + 2):
                    u2 = M + 2 - u
                    if not ((not (q < u)) or (not (qb < u2))):
                        ge_ok = False
                        break
                if ge_ok:
                    ok_set.add((q, qb))
        expected = {(q, M + 1 - q) for q in range(1, M + 1)}
        assert ok_set == expected, f"Pair gadget mismatch M={M}: {ok_set} vs {expected}"

    # 2. Exhaustive base-N encoding + domain clauses (N = 2, 3)
    for N in (2, 3):
        E12 = {(u, v) for u in range(1, N + 1) for v in range(1, N + 1) if (u + v) % 2 == 1}
        accepted = set()
        for q1, q2 in itertools.product(range(1, N + 1), repeat=2):
            for e12 in range(1, N * N + 1):
                q1b, q2b, eb = N + 1 - q1, N + 1 - q2, N * N + 1 - e12
                ok = True
                for u in range(1, N + 1):
                    for v in range(1, N + 1):
                        c = N * (u - 1) + v
                        if (u, v) not in E12 and not (e12 <= c - 1 or eb <= N * N - c):
                            ok = False
                        if not (q1 <= u - 1 or q2 <= v - 1 or eb <= N * N + 1 - c):
                            ok = False
                        if not (q1b <= N - u or q2b <= N - v or e12 <= c):
                            ok = False
                if ok:
                    accepted.add((q1, q2, e12))
        expected = {(q1, q2, N * (q1 - 1) + q2) for (q1, q2) in E12}
        assert accepted == expected, f"Encoding mismatch N={N}"

    # 3. Step 0 pigeonhole & Step 1-2 budget identities for K = 3..20
    for K in range(3, 21):
        r_star = 8 * K + 4
        L = 2 * r_star + 3
        assert L == 16 * K + 11
        assert (L - 1) == 2 * (r_star + 1) and (L - 1) // 2 == r_star + 1 > r_star
        assert (5 * K + 4) + 2 * K + K == r_star
        assert (2 * K + 2) - 2 + (K + 2) + 2 + (2 * K - 2) + 2 == 5 * K + 4

    def check_disj_graph(adj, reach, r1, t1, r2, t2):
        def paths(u, d):
            if u == d:
                return [frozenset((u,))]
            if d not in reach[u]:
                return []
            return [p | {u} for nx in adj[u] for p in paths(nx, d)]

        def trees(root, tgts):
            ps = [paths(root, t) for t in tgts]
            if any(not p for p in ps):
                return []
            return list({frozenset().union(*c) for c in itertools.product(*ps)})

        A, B = trees(r1, t1), trees(r2, t2)
        return bool(A and B and any(a.isdisjoint(b) for a in A for b in B))

    # 4. Exhaustive pure multi-anchor Lemma 2.2 M1.2 check:
    #    s_sink=2, Delta=1, single Fact-U u1 on non-complementary (a0, a1) => 0 hits!
    m12_hits = 0
    for extra in ([], ["vs"]):
        mids = ["a0", "a1", "u1"] + extra
        vstars = ["vs"] if extra else ["a0", "a1", "u1"]
        for vstar in vstars:
            degs = {v: (2 if v in ("a0", "a1") else 1) for v in mids}
            degs[vstar] += 1
            for perm in itertools.permutations(mids):
                if perm.index("a0") > perm.index("a1"):
                    continue
                order = list(perm) + ["w1", "w2"]
                pos = {v: i for i, v in enumerate(order)}
                pools = []
                for v in perm:
                    cands = [t for t in order if pos[t] > pos[v]]
                    if len(cands) < degs[v]:
                        pools = None
                        break
                    pools.append((v, list(itertools.combinations(cands, degs[v]))))
                if pools is None:
                    continue
                for comb in itertools.product(*(cs for _, cs in pools)):
                    adj = {v: () for v in order}
                    for (v, _), ch in zip(pools, comb):
                        adj[v] = ch
                    reach = {}
                    for v in reversed(order):
                        r = {v}
                        for nx in adj[v]:
                            r |= reach[nx]
                        reach[v] = r
                    if not ({"u1", "w1", "w2"} <= reach["a0"] and {"u1", "w1", "w2"} <= reach["a1"]):
                        continue
                    if (
                        check_disj_graph(adj, reach, "a0", ("u1", "w1"), "a1", ("w2",))
                        and check_disj_graph(adj, reach, "a0", ("u1", "w2"), "a1", ("w1",))
                        and check_disj_graph(adj, reach, "a1", ("u1", "w1"), "a0", ("w2",))
                        and check_disj_graph(adj, reach, "a1", ("u1", "w2"), "a0", ("w1",))
                    ):
                        m12_hits += 1
    assert m12_hits == 0, f"M1.2 unexpectedly hit: {m12_hits}"

    # 5. Exhaustive pure multi-anchor Lemma 2.2 M1.3 check:
    #    s_sink=1, Delta=1, BOTH u1 and u2 satisfy Fact U on (a0, a1) => 0 hits!
    m13_hits = 0
    for extra in ([], ["vs"]):
        mids = ["a0", "a1", "u1", "u2", "w1"] + extra
        vstars = ["vs"] if extra else ["a0", "u1", "u2", "w1"]
        for vstar in vstars:
            degs = {v: (2 if v in ("a0", "a1") else 1) for v in mids}
            degs[vstar] += 1
            for perm in itertools.permutations(mids):
                if perm.index("a0") > perm.index("a1"):
                    continue
                if perm.index("u1") > perm.index("u2") and vstar not in ("u1", "u2"):
                    continue
                order = list(perm) + ["w2"]
                pos = {v: i for i, v in enumerate(order)}
                pools = []
                for v in perm:
                    cands = [t for t in order if pos[t] > pos[v]]
                    if len(cands) < degs[v]:
                        pools = None
                        break
                    pools.append((v, list(itertools.combinations(cands, degs[v]))))
                if pools is None:
                    continue
                for comb in itertools.product(*(cs for _, cs in pools)):
                    adj = {v: () for v in order}
                    for (v, _), ch in zip(pools, comb):
                        adj[v] = ch
                    reach = {}
                    for v in reversed(order):
                        r = {v}
                        for nx in adj[v]:
                            r |= reach[nx]
                        reach[v] = r
                    if not ({"u1", "u2", "w1", "w2"} <= reach["a0"] and {"u1", "u2", "w1", "w2"} <= reach["a1"]):
                        continue
                    if (
                        check_disj_graph(adj, reach, "a0", ("u1",), "a1", ("u2",))
                        and check_disj_graph(adj, reach, "a0", ("u2",), "a1", ("u1",))
                        and check_disj_graph(adj, reach, "a0", ("u1", "w1"), "a1", ("w2",))
                        and check_disj_graph(adj, reach, "a0", ("u1", "w2"), "a1", ("w1",))
                        and check_disj_graph(adj, reach, "a1", ("u1", "w1"), "a0", ("w2",))
                        and check_disj_graph(adj, reach, "a1", ("u1", "w2"), "a0", ("w1",))
                        and check_disj_graph(adj, reach, "a0", ("u2", "w1"), "a1", ("w2",))
                        and check_disj_graph(adj, reach, "a0", ("u2", "w2"), "a1", ("w1",))
                        and check_disj_graph(adj, reach, "a1", ("u2", "w1"), "a0", ("w2",))
                        and check_disj_graph(adj, reach, "a1", ("u2", "w2"), "a0", ("w1",))
                    ):
                        m13_hits += 1
    assert m13_hits == 0, f"M1.3 unexpectedly hit: {m13_hits}"

    # 6. Exhaustive pure multi-anchor Lemma 2.3 Split A |B_+|=1 check (incl. v*=u1 R2-B2 #3!) => 0 hits!
    b1_hits = 0
    for vstar, extra in (("u1", []), ("a0", []), ("vs", ["vs"])):
        mids = ["a0", "a1", "u1", "u2"] + extra
        degs = {v: (2 if v in ("a0", "a1") else 1) for v in mids}
        degs[vstar] += 2
        for perm in itertools.permutations(mids):
            if perm.index("a0") > perm.index("a1"):
                continue
            if vstar == "vs" and perm.index("u1") > perm.index("u2"):
                continue
            order = list(perm) + ["w1", "w2"]
            pos = {v: i for i, v in enumerate(order)}
            pools = []
            for v in perm:
                cands = [t for t in order if pos[t] > pos[v]]
                if len(cands) < degs[v]:
                    pools = None
                    break
                pools.append((v, list(itertools.combinations(cands, degs[v]))))
            if pools is None:
                continue
            for comb in itertools.product(*(cs for _, cs in pools)):
                adj = {v: () for v in order}
                for (v, _), ch in zip(pools, comb):
                    adj[v] = ch
                reach = {}
                for v in reversed(order):
                    r = {v}
                    for nx in adj[v]:
                        r |= reach[nx]
                    reach[v] = r
                if not ({"u1", "u2", "w1", "w2"} <= reach["a0"] and {"u1", "u2", "w1", "w2"} <= reach["a1"]):
                    continue
                if (
                    check_disj_graph(adj, reach, "a0", ("u1",), "a1", ("u2",))
                    and check_disj_graph(adj, reach, "a0", ("u2",), "a1", ("u1",))
                    and check_disj_graph(adj, reach, "a0", ("u1", "w1"), "a1", ("w2",))
                    and check_disj_graph(adj, reach, "a0", ("u1", "w2"), "a1", ("w1",))
                    and check_disj_graph(adj, reach, "a1", ("u1", "w1"), "a0", ("w2",))
                    and check_disj_graph(adj, reach, "a1", ("u1", "w2"), "a0", ("w1",))
                    and check_disj_graph(adj, reach, "a0", ("u2", "w1"), "a1", ("w2",))
                    and check_disj_graph(adj, reach, "a0", ("u2", "w2"), "a1", ("w1",))
                    and check_disj_graph(adj, reach, "a1", ("u2", "w1"), "a0", ("w2",))
                    and check_disj_graph(adj, reach, "a1", ("u2", "w2"), "a0", ("w1",))
                    and check_disj_graph(adj, reach, "a0", ("u1", "w1", "w2"), "a1", ("u2",))
                    and check_disj_graph(adj, reach, "a1", ("u1", "w1", "w2"), "a0", ("u2",))
                    and check_disj_graph(adj, reach, "a0", ("u1",), "a1", ("u2", "w1", "w2"))
                    and check_disj_graph(adj, reach, "a1", ("u1",), "a0", ("u2", "w1", "w2"))
                ):
                    b1_hits += 1
    assert b1_hits == 0, f"Split A |B_+|=1 unexpectedly hit: {b1_hits}"

    print("ABSTRACT_GADGETS_AND_BOUNDS=PASS M=2..4 N=2..3 K=3..20 M12_hits=0 M13_hits=0 splitA_B1_hits=0")


def main():
    ast_self_audit()
    verify_end_to_end()
    verify_binarization_and_equality_families()
    verify_adversarial_kills()
    verify_abstract_gadgets_and_bounds()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
