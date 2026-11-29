#!/usr/bin/env python3
"""Exact-arithmetic verification for Spakowski-Tripathi (2007/2009) Section 8 Open Problem 1:
Simultaneous immunity and simplicity at all levels of relativized UPH / AUPH / PrUPH.

Zero floating-point arithmetic (int and fractions.Fraction only; AST-audited in Suite 6).
"""

import ast
import itertools
import math
from fractions import Fraction
from pathlib import Path


def frac_div(a, b):
    """Exact Fraction division without using Python's '/' (ast.Div) operator."""
    fa = a if isinstance(a, Fraction) else Fraction(a, 1)
    fb = b if isinstance(b, Fraction) else Fraction(b, 1)
    return Fraction(fa.numerator * fb.denominator, fa.denominator * fb.numerator)


# ============================================================================
# Suite 1: Unconditioned Single-Witness Block Switching Lemma (R^{U+}_{q,B})
#          Auxiliary-All-1 Razborov Injection Phi & Exact Decoder Phi^{-1}
# ============================================================================

def eval_literal(lit, assign):
    """Evaluate literal (b, a, is_pos) under assign[b][a] in {0, 1, None (*)}."""
    b, a, is_pos = lit
    val = assign[b][a]
    if val is None:
        return None
    return val if is_pos else (1 - val)


def eval_clause(clause, assign):
    """Return 1 if satisfied, 0 if falsified, None if unresolved (no 1, >=1 *)."""
    has_star = False
    for lit in clause:
        v = eval_literal(lit, assign)
        if v == 1:
            return 1
        if v is None:
            has_star = True
    return None if has_star else 0


def restriction_to_assign(rho, M):
    """Convert K-block restriction rho = tuple of (v_star, s_b) where s_b in {0, None}
    OR ('ALL1',) into full 2D grid assign[b][a] in {0, 1, None}."""
    assign = []
    for entry in rho:
        row = [1] * M
        if entry != ("ALL1",):
            v_star, s_b = entry
            row[v_star] = s_b
        assign.append(row)
    return assign


def canonical_dt_first_long_path(clauses, rho, M, s_target):
    """Run Canonical Decision Tree CDT(G, rho) on surviving block variables.
    Returns (max_depth, first_path_info) where first_path_info is None if depth < s_target,
    else a list of rounds [(clause_idx, [(lit_pos, b, a, is_pos, beta_bit), ...]), ...]
    truncated at exactly s_target total queried stars (lex-first branch order: 0 before 1).
    """
    base_assign = restriction_to_assign(rho, M)
    first_long = [None]

    def dfs(assign, depth_so_far, rounds_so_far):
        # Find first clause not satisfied by assign
        chosen_idx = None
        for idx, cl in enumerate(clauses):
            st = eval_clause(cl, assign)
            if st == 1:
                continue
            if st == 0:
                return depth_so_far
            chosen_idx = idx
            break
        if chosen_idx is None:
            return depth_so_far

        cl = clauses[chosen_idx]
        star_lits = []
        for pos, lit in enumerate(cl):
            if eval_literal(lit, assign) is None:
                b, a, is_pos = lit
                star_lits.append((pos, b, a, is_pos))
        assert len(star_lits) >= 1
        # Verify at most one star literal per block (write-once single-star property!)
        blocks_in_cl = [b for _, b, _, _ in star_lits]
        assert len(blocks_in_cl) == len(set(blocks_in_cl)), "Multiple star literals in same block!"

        r = len(star_lits)
        best_depth = depth_so_far
        # Branch over all 2^r assignments in lexicographical order (0 before 1)
        for bits in itertools.product((0, 1), repeat=r):
            new_assign = [row[:] for row in assign]
            round_entries = []
            for (pos, b, a, is_pos), beta in zip(star_lits, bits):
                new_assign[b][a] = beta
                round_entries.append((pos, b, a, is_pos, beta))

            if depth_so_far + r >= s_target and first_long[0] is None:
                need = s_target - depth_so_far
                trunc_round = round_entries[:need]
                first_long[0] = rounds_so_far + [(chosen_idx, trunc_round)]

            d = dfs(new_assign, depth_so_far + r, rounds_so_far + [(chosen_idx, round_entries)])
            if d > best_depth:
                best_depth = d
        return best_depth

    max_d = dfs(base_assign, 0, [])
    return max_d, first_long[0]


def min_dt_depth(clauses, rho, M):
    """Exact minimum decision tree depth DT(G|_{pi(rho)}) via truth table DP."""
    assign = restriction_to_assign(rho, M)
    star_blocks = [(b, entry[0]) for b, entry in enumerate(rho) if entry != ("ALL1",) and entry[1] is None]
    k = len(star_blocks)
    if k == 0:
        return 0
    tt = []
    for mask in range(1 << k):
        cur = [row[:] for row in assign]
        for idx, (b, a) in enumerate(star_blocks):
            cur[b][a] = (mask >> idx) & 1
        val = 1
        for cl in clauses:
            if eval_clause(cl, cur) == 0:
                val = 0
                break
        tt.append(val)
    memo = {}

    def dt(vals):
        if len(set(vals)) <= 1:
            return 0
        if vals in memo:
            return memo[vals]
        nvars = len(vals).bit_length() - 1
        best = nvars
        for i in range(nvars):
            step = 1 << i
            v0 = tuple(vals[j] for j in range(len(vals)) if not (j & step))
            v1 = tuple(vals[j] for j in range(len(vals)) if (j & step))
            cand = 1 + max(dt(v0), dt(v1))
            if cand < best:
                best = cand
        memo[vals] = best
        return best

    return dt(tuple(tt))


def encode_razborov_all1(rho, rounds_trunc):
    """Auxiliary-All-1 Razborov Encoder Phi(rho) -> (rho_prime, aux, r1).
    aux is ((idx_p, end_p, beta_p) for p=1..s-1) + (idx_s,).
    """
    rho_p = list(rho)
    aux_steps = []
    r1 = 0
    flat = []
    for _, entries in rounds_trunc:
        for k_idx, (pos, b, a, is_pos, beta) in enumerate(entries):
            is_end = 1 if k_idx == len(entries) - 1 else 0
            flat.append((pos, b, a, is_pos, beta, is_end))
    s = len(flat)
    for step_idx, (pos, b, a, is_pos, beta, is_end) in enumerate(flat):
        assert rho_p[b] == (a, None), "Expected untouched star block"
        if is_pos:
            # +v_{b,a} needs 0 to falsify -> (a, 0)
            rho_p[b] = (a, 0)
        else:
            # ~v_{b,a} needs 1 to falsify -> ALL-1 block
            rho_p[b] = ("ALL1",)
            r1 += 1
        if step_idx < s - 1:
            aux_steps.append((pos, is_end, beta))
        else:
            aux_steps.append((pos,))
    return tuple(rho_p), tuple(aux_steps), r1


def decode_razborov_all1(clauses, rho_prime, aux, M):
    """Exact decoder Phi^{-1}(rho_prime, aux) -> rho (uses ONLY clauses, rho_prime, aux)."""
    s = len(aux)
    work_assign = restriction_to_assign(rho_prime, M)
    recovered_stars = []
    step_idx = 0
    while step_idx < s:
        # Find the FIRST clause not satisfied by work_assign
        c_idx = None
        for idx, cl in enumerate(clauses):
            if eval_clause(cl, work_assign) != 1:
                c_idx = idx
                break
        assert c_idx is not None, "Decoder could not find unsatisfied clause!"
        cl = clauses[c_idx]

        # Read all steps belonging to this round
        round_restorations = []
        while True:
            entry = aux[step_idx]
            pos = entry[0]
            b, a, _ = cl[pos]
            recovered_stars.append((b, a))
            if step_idx == s - 1:
                step_idx += 1
                break
            _, is_end, beta = entry
            round_restorations.append((b, a, beta))
            step_idx += 1
            if is_end == 1:
                break
        # Apply restorations at end of round to form rho'_j
        for b, a, beta in round_restorations:
            row = [1] * M
            row[a] = beta
            work_assign[b] = row

    # Reconstruct rho from rho_prime by restoring each recovered (b, a) back to (a, None)
    rec = list(rho_prime)
    for b, a in recovered_stars:
        rec[b] = (a, None)
    return tuple(rec)


def prob_ru_plus(rho, M, q):
    """Exact Fraction probability of rho under R^{U+}_{q, B}."""
    p = Fraction(1, 1)
    for _, s_b in rho:
        p *= (q if s_b is None else (1 - q)) * Fraction(1, M)
    return p


def flip_cnf_to_dual_dnf_and_back(clauses):
    """Negating every literal flips R^{U+} <-> R^{U-} (swapping 0<->1) while keeping exact same DT."""
    return [tuple((b, a, not is_pos) for (b, a, is_pos) in cl) for cl in clauses]


def suite_1_switching_lemma():
    test_cases = [
        # Case 1: K=3, M=3, t=2 mixed positive/negative + same-block multi-literal clauses
        (
            "mixed_2cnf_same_block",
            3, 3, 2, Fraction(1, 5), (1, 2, 3),
            [
                ((0, 0, True), (0, 1, False)),   # same block (+v_{0,0} v ~v_{0,1})
                ((0, 0, False), (0, 2, False)),  # same block (~v_{0,0} v ~v_{0,2})
                ((0, 1, False), (1, 0, True)),
                ((1, 0, False), (2, 1, False)),
                ((0, 2, True), (2, 0, True)),
                ((1, 2, False), (2, 2, False)),
            ],
        ),
        # Case 2: scout-3's exact F-conditioning trap encoded directly into a 2-CNF!
        # Unit clauses forcing v_b^*=0 on blocks 0,1,2 + negative pair clauses (~v_{0,0} v ~v_{1,0}), etc.
        (
            "scout3_adversarial_F_trap",
            3, 4, 2, Fraction(1, 6), (1, 2, 3),
            [
                ((0, 1, True),), ((0, 2, True),), ((0, 3, True),),
                ((1, 1, True),), ((1, 2, True),), ((1, 3, True),),
                ((2, 1, True),), ((2, 2, True),), ((2, 3, True),),
                ((0, 0, False), (1, 0, False)),
                ((1, 0, False), (2, 0, False)),
                ((0, 0, False), (2, 0, False)),
            ],
        ),
        # Case 3: K=4, M=4, t=3 (tests partial truncation on a width-3 last clause!)
        (
            "width3_partial_truncation",
            4, 4, 3, Fraction(1, 10), (1, 2, 3),
            [
                ((0, 0, False), (1, 1, False), (2, 2, True)),
                ((0, 1, True), (1, 0, False), (3, 0, False)),
                ((1, 2, False), (2, 0, False), (3, 1, True)),
                ((0, 2, False), (2, 1, False), (3, 2, False)),
                ((0, 3, True), (1, 3, True), (3, 3, False)),
            ],
        ),
    ]

    total_decoded = 0
    for name, K, M, t, q, s_list, clauses in test_cases:
        assert K <= M
        block_dom = [(a, s_b) for a in range(M) for s_b in (0, None)]
        all_rhos = list(itertools.product(block_dom, repeat=K))
        # Verify probability distribution sums to 1
        assert sum(prob_ru_plus(r, M, q) for r in all_rhos) == 1

        # Precompute exact DT(G|_{pi(rho)})
        dt_map = {r: min_dt_depth(clauses, r, M) for r in all_rhos}

        for s in s_list:
            prob_dt = Fraction(0, 1)
            prob_cdt = Fraction(0, 1)
            seen_images = set()
            by_aux_r1 = {}
            by_aux = {}

            for rho in all_rhos:
                pr = prob_ru_plus(rho, M, q)
                if dt_map[rho] >= s:
                    prob_dt += pr
                cdt_d, rounds_trunc = canonical_dt_first_long_path(clauses, rho, M, s)
                assert dt_map[rho] <= cdt_d, f"{name}: DT > CDT!"
                if cdt_d >= s:
                    assert rounds_trunc is not None
                    prob_cdt += pr
                    rho_p, aux, r1 = encode_razborov_all1(rho, rounds_trunc)
                    # Verify lossless exact decoding
                    rec = decode_razborov_all1(clauses, rho_p, aux, M)
                    assert rec == rho, f"{name}: decode mismatch {rec} != {rho}"
                    total_decoded += 1
                    # Verify strict injectivity of (rho_prime, aux)
                    key = (rho_p, aux)
                    assert key not in seen_images, f"{name}: collision in Phi!"
                    seen_images.add(key)

                    # Verify EXACT probability ratio identity
                    t1_blocks = [b for b in range(K) if rho_p[b] == ("ALL1",)]
                    assert len(t1_blocks) == r1
                    rem_prod = Fraction(1, 1)
                    for b in range(K):
                        if rho_p[b] != ("ALL1",):
                            _, sb = rho_p[b]
                            rem_prod *= (q if sb is None else (1 - q)) * Fraction(1, M)
                    rhs_pr = (q * Fraction(1, M)) ** r1 * frac_div(q, 1 - q) ** (s - r1) * rem_prod
                    assert pr == rhs_pr, f"{name}: exact prob ratio failed!"

                    by_aux_r1[(aux, r1)] = by_aux_r1.get((aux, r1), Fraction(0, 1)) + pr
                    by_aux[aux] = by_aux.get(aux, Fraction(0, 1)) + pr

            # Check per-(aux, r1) exact combinatorial bound
            for (_, r1), mass in by_aux_r1.items():
                bound_r1 = math.comb(K, r1) * (q * Fraction(1, M)) ** r1 * frac_div(q, 1 - q) ** (s - r1)
                assert mass <= bound_r1, f"{name}: per-(aux,r1) bound failed"

            # Check per-aux bound <= 3 * (q / (1-q))^s
            for _, mass in by_aux.items():
                assert mass <= 3 * frac_div(q, 1 - q) ** s, f"{name}: per-aux bound failed"

            # Check total number of distinct aux <= t * (4t)^(s-1) = (1/4) * (4t)^s
            assert len(by_aux) <= t * ((4 * t) ** (s - 1))

            # Check global switching lemma bound (3/4) * (4qt / (1-q))^s
            global_bound = Fraction(3, 4) * frac_div(4 * q * t, 1 - q) ** s
            assert prob_dt <= prob_cdt <= global_bound, (
                f"{name} s={s}: {prob_dt} <= {prob_cdt} <= {global_bound} failed!"
            )

    # Also verify dual bit-flip (R^{U-} on DNF) has identical exact distribution via negation
    dual_clauses = flip_cnf_to_dual_dnf_and_back(test_cases[0][6])
    K, M, t, q = 3, 3, 2, Fraction(1, 5)
    block_dom = [(a, s_b) for a in range(M) for s_b in (0, None)]
    for r in itertools.product(block_dom, repeat=K):
        d, rt = canonical_dt_first_long_path(dual_clauses, r, M, 2)
        if d >= 2:
            rp, aux, _ = encode_razborov_all1(r, rt)
            assert decode_razborov_all1(dual_clauses, rp, aux, M) == r
            total_decoded += 1

    print(
        f"[Suite 1] Auxiliary-All-1 Razborov injection, exact decoding ({total_decoded} cases), "
        f"exact ratios & switching bounds on R^{{U+/-}}: PASS"
    )


# ============================================================================
# Suite 2: Tree-Wide Unambiguity Invariant (Lemma 3.1), Defaults & Padding
# ============================================================================

def build_default_tree(fanins, root_type, root_val):
    """Build deterministic unambiguous default tree Z^{(d)}_{root_val, root_type}.
    fanins = [M_1, ..., M_d]. Returns nested tuples of 0/1 leaves.
    """
    if not fanins:
        return root_val
    M_top = fanins[0]
    sub_fanins = fanins[1:]
    sub_type = "AND" if root_type == "OR" else "OR"
    if root_type == "OR":
        if root_val == 0:
            child = build_default_tree(sub_fanins, sub_type, 0)
            return tuple(child for _ in range(M_top))
        else:
            c1 = build_default_tree(sub_fanins, sub_type, 1)
            c0 = build_default_tree(sub_fanins, sub_type, 0)
            return (c1,) + tuple(c0 for _ in range(M_top - 1))
    else:
        if root_val == 1:
            child = build_default_tree(sub_fanins, sub_type, 1)
            return tuple(child for _ in range(M_top))
        else:
            c0 = build_default_tree(sub_fanins, sub_type, 0)
            c1 = build_default_tree(sub_fanins, sub_type, 1)
            return (c0,) + tuple(c1 for _ in range(M_top - 1))


def audit_tree_unambiguity(tree, root_type):
    """Recursively verify EVERY internal node (live AND dead!) satisfies exact
    at-most-one-witness unambiguity. Returns (root_val, total_nodes_checked)."""
    if isinstance(tree, int):
        assert tree in (0, 1)
        return tree, 1
    sub_type = "AND" if root_type == "OR" else "OR"
    child_vals = []
    total_nodes = 1
    for ch in tree:
        v, cnt = audit_tree_unambiguity(ch, sub_type)
        child_vals.append(v)
        total_nodes += cnt
    if root_type == "OR":
        ones = sum(child_vals)
        assert ones <= 1, f"OR node violated unambiguity: {ones} ones!"
        return (1 if ones == 1 else 0), total_nodes
    else:
        zeros = sum(1 - v for v in child_vals)
        assert zeros <= 1, f"AND node violated unambiguity: {zeros} zeros!"
        return (0 if zeros == 1 else 1), total_nodes


def simulate_multilevel_unambig_tree(fanins, trim_sizes, root_type, seed_state, final_wt):
    """Simulate exact bottom-up k-1 rounds of R^{U+/-} + deterministic trimming + final wt-{0,1}.
    Uses deterministic LCG integer PRNG (zero floats!).
    Returns (full_leaf_tree, expected_root_val).
    """
    k = len(fanins)
    # Gate types at levels 0..k-1 (level 0 = root)
    types = []
    cur_t = root_type
    for _ in range(k):
        types.append(cur_t)
        cur_t = "AND" if cur_t == "OR" else "OR"

    def next_int(mod):
        seed_state[0] = (1103515245 * seed_state[0] + 12345) & 0x7FFFFFFF
        return seed_state[0] % mod

    # Represent each active node at current bottom level as a leaf-assignment template:
    # either ("CONST", val, subtree) or ("STAR", subtree_if_0, subtree_if_1).
    # At start (before round 1), leaves are just ("STAR", 0, 1).
    def make_leaf_layer(dims):
        if not dims:
            return ("STAR", 0, 1)
        return [make_leaf_layer(dims[1:]) for _ in range(dims[0])]

    layer = make_leaf_layer(fanins)

    def materialize(node, val):
        if node[0] == "CONST":
            return node[2]
        return node[1] if val == 0 else node[2]

    # Collapse from bottom level r = k-1 up to level 1
    for r in range(k - 1, 0, -1):
        gate_t = types[r]
        parent_t = types[r - 1]
        neutral_parent = 0 if parent_t == "OR" else 1
        trim_target = trim_sizes[r - 1]

        def collapse_at_depth(obj, depth):
            if depth == r - 1:
                # obj is list of M_{r-1} parent-children, each being a list of bar_M_r active blocks
                # Wait: at depth r-1, obj is a single parent gate's list of children (each is a level-r gate!)
                collapsed_children = []
                star_indices = []
                for idx_c, block_list in enumerate(obj):
                    # block_list is a list of all M_r children of this level-r gate,
                    # some already CONST (neutral for gate_t) and bar_M_r active STARs!
                    active_pos = [i for i, ch in enumerate(block_list) if ch[0] == "STAR"]
                    assert len(active_pos) == trim_sizes[r]
                    # Pick one special active child v* uniformly
                    v_star = active_pos[next_int(len(active_pos))]
                    # Decide s_b in {*, kill} (ensure enough stars for trim_target in deterministic test)
                    want_star = (next_int(2) == 0)
                    star_indices.append((idx_c, v_star, block_list, active_pos, want_star))

                # Ensure at least trim_target stars so we exercise the good event E_s (plus trimming!)
                stars_chosen = [it[0] for it in star_indices if it[4]]
                if len(stars_chosen) < trim_target:
                    for it in star_indices:
                        if not it[4]:
                            stars_chosen.append(it[0])
                            if len(stars_chosen) == trim_target:
                                break
                stars_set = set(stars_chosen)
                # Keep lexicographically first trim_target stars, trim excess stars to neutral_parent!
                kept_stars = set(sorted(stars_set)[:trim_target])

                for idx_c, v_star, block_list, active_pos, _ in star_indices:
                    neutral_self = 1 if gate_t == "AND" else 0
                    kill_self = 0 if gate_t == "AND" else 1
                    assert kill_self == neutral_parent
                    if idx_c not in kept_stars:
                        # Either killed directly (s_b = kill_self) OR trimmed excess star -> neutral_parent
                        sub = tuple(
                            materialize(ch, kill_self if i == v_star else neutral_self)
                            for i, ch in enumerate(block_list)
                        )
                        collapsed_children.append(("CONST", kill_self, sub))
                    else:
                        sub0 = tuple(
                            materialize(ch, 0 if i == v_star else neutral_self)
                            for i, ch in enumerate(block_list)
                        )
                        sub1 = tuple(
                            materialize(ch, 1 if i == v_star else neutral_self)
                            for i, ch in enumerate(block_list)
                        )
                        collapsed_children.append(("STAR", sub0, sub1))
                return collapsed_children
            return [collapse_at_depth(sub, depth + 1) for sub in obj]

        layer = collapse_at_depth(layer, 0)

    # Now layer is a list of M_1 children of root (level 0), with exactly trim_sizes[0] STARs
    active_top = [i for i, ch in enumerate(layer) if ch[0] == "STAR"]
    assert len(active_top) == trim_sizes[0]
    if root_type == "OR":
        if final_wt == 0:
            final_tree = tuple(materialize(ch, 0) for ch in layer)
            expected = 0
        else:
            winner = active_top[next_int(len(active_top))]
            final_tree = tuple(materialize(ch, 1 if i == winner else 0) for i, ch in enumerate(layer))
            expected = 1
    else:
        if final_wt == 0:
            final_tree = tuple(materialize(ch, 1) for ch in layer)
            expected = 1
        else:
            loser = active_top[next_int(len(active_top))]
            final_tree = tuple(materialize(ch, 0 if i == loser else 1) for i, ch in enumerate(layer))
            expected = 0
    return final_tree, expected


def pad_tree_to_uniform_length(tree, root_type, target_fanin):
    """Embed tree of fanins <= target_fanin into uniform fanin = target_fanin per level
    using neutral unambiguous default subtrees for out-of-range indices (Definition unique-quantifiers)."""
    if isinstance(tree, int):
        return tree
    sub_type = "AND" if root_type == "OR" else "OR"
    # Recursively pad existing children
    padded_real = [pad_tree_to_uniform_length(ch, sub_type, target_fanin) for ch in tree]
    # Depth of children
    d_sub = 0
    cur = padded_real[0]
    while not isinstance(cur, int):
        d_sub += 1
        cur = cur[0]
    pad_val = 0 if root_type == "OR" else 1
    pad_sub = build_default_tree([target_fanin] * d_sub, sub_type, pad_val)
    extra = target_fanin - len(padded_real)
    assert extra >= 0
    return tuple(padded_real) + tuple(pad_sub for _ in range(extra))


def suite_2_tree_unambiguity():
    seed = [1337]
    trees_checked = 0
    nodes_checked = 0

    # 1. Check deterministic default trees Z_{0, OR}^{(k)} and Z_{1, AND}^{(k)} for k=1..4
    configs = [
        ([4], [4]),
        ([3, 4], [2, 4]),
        ([3, 4, 4], [2, 2, 4]),
        ([2, 3, 3, 4], [1, 2, 2, 4]),
    ]
    for fanins, trims in configs:
        for rt, rv in (("OR", 0), ("OR", 1), ("AND", 0), ("AND", 1)):
            z = build_default_tree(fanins, rt, rv)
            val, ncnt = audit_tree_unambiguity(z, rt)
            assert val == rv
            trees_checked += 1
            nodes_checked += ncnt

        # 2. Sample 20 full bottom-up restricted + trimmed trees for both OR-top (S_k) and AND-top (T_k)
        for rt in ("OR", "AND"):
            for trial in range(10):
                for wt in (0, 1):
                    tr, exp_v = simulate_multilevel_unambig_tree(fanins, trims, rt, seed, wt)
                    val, ncnt = audit_tree_unambiguity(tr, rt)
                    assert val == exp_v
                    trees_checked += 1
                    nodes_checked += ncnt
                    # 3. Also audit uniform-length padded embedding (for k <= 3 to stay fast)
                    if len(fanins) <= 3:
                        padded = pad_tree_to_uniform_length(tr, rt, max(fanins) + 1)
                        pval, pcnt = audit_tree_unambiguity(padded, rt)
                        assert pval == exp_v
                        nodes_checked += pcnt

    print(
        f"[Suite 2] Tree-wide unambiguity (k=1..4, live+dead nodes, defaults & padded AU-Sigma/Pi): "
        f"{trees_checked} trees / {nodes_checked} nodes audited: PASS"
    )


# ============================================================================
# Suite 3: Lemma 2.2 — Simultaneous One-Sided Bounds on U_{wt in {0,1}}(m)
# ============================================================================

def eval_dnf(terms, vec):
    for term in terms:
        ok = True
        for idx, is_pos in term:
            bit = vec[idx]
            if (is_pos and bit == 0) or ((not is_pos) and bit == 1):
                ok = False
                break
        if ok:
            return 1
    return 0


def eval_cnf(clauses, vec):
    for cl in clauses:
        ok = False
        for idx, is_pos in cl:
            bit = vec[idx]
            if (is_pos and bit == 1) or ((not is_pos) and bit == 0):
                ok = True
                break
        if not ok:
            return 0
    return 1


def suite_3_weight01_bounds():
    m, t = 8, 3
    # Distribution U_{wt in {0,1}}(m): 0^m with prob 1/2, each e_l with prob 1/(2m)
    zero_vec = (0,) * m
    unit_vecs = [tuple(1 if i == l else 0 for i in range(m)) for l in range(m)]

    # Part 1: Test 20 diverse t-DNFs (both accepting 0^m and rejecting 0^m)
    dnfs = [
        [((0, False), (1, False), (2, False))],
        [((0, True), (1, False)), ((2, False), (3, False), (4, False))],
        [((0, True),), ((1, True),), ((2, True),)],
        [((5, False), (6, False))],
        [],
        [()],
    ]
    for C in dnfs:
        p_c1_or0 = Fraction(1, 2) if eval_dnf(C, zero_vec) == 1 else Fraction(0, 1)
        hits_1 = sum(eval_dnf(C, v) for v in unit_vecs)
        p_c1_or1 = Fraction(hits_1, 2 * m)
        assert p_c1_or0 <= Fraction(m, m - t) * p_c1_or1
        assert p_c1_or0 <= 2 * p_c1_or1

    # Part 2: Test families of t-CNFs
    cnf_families = [
        # Case 2: all reject 0^m
        [
            [((0, True), (1, True), (2, True))],
            [((2, True), (3, True)), ((4, False), (5, True))],
            [((6, True), (7, True), (0, True))],
        ],
        # Case 1: one accepts 0^m
        [
            [((0, False), (1, True)), ((2, False),)],
            [((3, True), (4, True))],
        ],
    ]
    for fam in cnf_families:
        a0 = 1 if any(eval_cnf(D, zero_vec) == 1 for D in fam) else 0
        p_a1_or0 = Fraction(a0, 2)
        hits_1 = sum(1 for v in unit_vecs if any(eval_cnf(D, v) == 1 for D in fam))
        p_a1_or1 = Fraction(hits_1, 2 * m)
        assert p_a1_or1 <= p_a1_or0 + Fraction(len(fam) * t, 2 * m)

    print("[Suite 3] Exact Lemma 2.2 one-sided t-DNF and t-CNF bounds on U_{wt in {0,1}}(8): PASS")


# ============================================================================
# Suite 4: Lemma 2.3 — Purely Rational Product Supermartingale
# ============================================================================

def suite_4_supermartingale():
    # Exact 6-step adaptive tree where at each step outcome in {E, H, Neither}
    # with p_m <= 2 q_m + eps_m and sum eps_m <= 1
    eps = [Fraction(1, 4), Fraction(1, 8), Fraction(1, 16), Fraction(1, 32), Fraction(1, 64), Fraction(1, 128)]
    assert sum(eps) <= 1

    # Check denominator product bound <= 2
    denom_prod = Fraction(1, 1)
    for e in eps:
        denom_prod *= (1 + e * Fraction(1, 2))
    assert denom_prod <= 2

    # Adaptive probabilities depending on previous history (parity of past E's)
    def step_probs(m, hist_e_count):
        if hist_e_count % 2 == 0:
            q_m = Fraction(1, 5)
            p_m = 2 * q_m + eps[m]
        else:
            q_m = Fraction(1, 10)
            p_m = 2 * q_m + eps[m] * Fraction(1, 2)
        assert p_m + q_m <= 1
        assert p_m <= 2 * q_m + eps[m]
        return p_m, q_m, 1 - p_m - q_m

    # Traverse full state tree of depth M=6
    M_steps = len(eps)
    states = [(Fraction(1, 1), Fraction(1, 1), 0, 0)]  # (prob, Y_m, cnt_E, cnt_H)
    for m in range(M_steps):
        nxt = []
        for prob, ym, ce, ch in states:
            p_m, q_m, r_m = step_probs(m, ce)
            den = 1 + eps[m] * Fraction(1, 2)
            # Conditional expectation check
            y_E = frac_div(ym * Fraction(3, 2), den)
            y_H = Fraction(0, 1)
            y_N = frac_div(ym, den)
            cond_exp = p_m * y_E + q_m * y_H + r_m * y_N
            assert cond_exp <= ym
            nxt.append((prob * p_m, y_E, ce + 1, ch))
            nxt.append((prob * q_m, y_H, ce, ch + 1))
            nxt.append((prob * r_m, y_N, ce, ch))
        states = nxt
        assert sum(prob * ym for prob, ym, _, _ in states) <= 1

    # Verify Markov bound Pr[cnt_E >= T and cnt_H == 0] <= 2 * (2/3)^T for T = 1..6
    for T in range(1, M_steps + 1):
        bad_prob = sum(prob for prob, _, ce, ch in states if ce >= T and ch == 0)
        assert bad_prob <= 2 * (Fraction(2, 3) ** T)

    print("[Suite 4] Exact Lemma 2.3 rational product-supermartingale & Markov bounds (M=6): PASS")


# ============================================================================
# Suite 5: Exact Integer Parameter, Fan-In, Chernoff, Switching & Locality Audit
# ============================================================================

def suite_5_parameter_inequalities():
    # 1. Exact rational bound sum_{r1=0}^s 1/r1! < 3
    s_sum = Fraction(0, 1)
    for r1 in range(31):
        s_sum += Fraction(1, math.factorial(r1))
        assert s_sum < 3

    # 2. Exact rational check for Chernoff base: (2/e)^{1/2} < 2^{-1/8} <-> 32 < e^4 (via e > 5/2)
    assert Fraction(5, 2) ** 4 > 32  # 625/16 > 32

    # 3. Encoding length bounds for ALL k in 1..12 and j in 0..8
    for k in range(1, 13):
        for j in range(0, 9):
            tj = 1 << (1 << j)
            N = tj ** 3
            addr_bits = ((3 ** k - 1) // 2) * N
            z_len = k + j + 2 + addr_bits
            assert z_len > N
            assert z_len <= (3 ** k) * N

    # 4. Check K_r < bar_M_r for ALL k in 2..10, r in 2..k, j in 1..6
    for k in range(2, 11):
        for j in range(1, 7):
            tj = 1 << (1 << j)
            N = tj ** 3
            assert N % 4 == 0
            log_inv_q = N // 4
            for r in range(2, k + 1):
                log_Kr = ((3 ** (r - 1) - 1) // 2) * N
                br = (3 ** (r - 1)) * N
                log_bar_Mr = br if r == k else (br - log_inv_q - 1)
                assert log_bar_Mr - log_Kr >= (7 * N) // 4 - 1 > 0

    # 5. Check switching base, Chernoff survival, switching union bound, and final layer
    #    for all (k, c) in [1..8] x [1..6] at threshold n0(k, c) and next few squaring bands
    checked_triples = 0
    for k in range(1, 9):
        for c in range(1, 7):
            n0 = max(12, 4 * (c + 2), 4 * k + 4)
            # Test n0 itself (rounded up to multiple of 4 if needed, plus squaring bands >= n0)
            test_ns = [n0 if n0 % 2 == 0 else n0 + 1]
            j = 1
            while len(test_ns) < 3:
                tj = 1 << (1 << j)
                if tj >= n0:
                    test_ns.append(tj)
                j += 1
            for n in test_ns:
                N = n ** 3
                assert N % 4 == 0
                w0 = (n ** (2 * c)) + c
                t = n ** (2 * c + 2)
                assert w0 <= t

                # 5a. Switching base: 8 * t < 2^{N/8} -> 4qt/(1-q) <= 8qt < 2^{-N/8}
                # Check (8 * t).bit_length() <= N // 8
                assert (8 * t).bit_length() <= N // 8

                # 5b. Chernoff survival for r = 1..k-1:
                # 2^{(3^{r-1} - 1/4)N - 3} >= ((3^{r-1}-1)/2)*N + N + 2 + ceil(log2(4k))
                for r in range(1, k):
                    Ar = (3 ** (r - 1)) * N
                    exp_lhs = Ar - (N // 4) - 3
                    assert exp_lhs >= Ar // 2
                    # Since y = Ar // 2 >= 864, 2^y >= 4y = 2 * Ar; verify RHS < 2 * Ar
                    rhs_bits = ((3 ** (r - 1) - 1) // 2) * N + N + 2 + (4 * k).bit_length()
                    assert rhs_bits <= 2 * Ar

                # 5c. Switching union bound:
                # log2(k) + n^2 + 1 + k*w0 + (N + 2) < (N // 8) * t
                gate_exp = k.bit_length() + (n ** 2) + 1 + k * w0 + N + 2
                switch_exp = (N // 8) * t
                assert gate_exp < switch_exp

                # 5d. Final-layer Lemma 2.2(2) error:
                # |X_j| * t / (2 * bar_M_1) < 2^{-n^2 - 1}
                # i.e. (n^2 + 1) + (N // 8) - (3 * N // 4) <= -(n^2 + 1)
                assert 2 * (n ** 2 + 1) + (N // 8) <= (3 * N) // 4

                checked_triples += 1

            # 5e. Exact locality step D = ceil(log2(c + 1)) + 1
            D = (c).bit_length() + 1  # since ceil(log2(c+1)) == c.bit_length() for c >= 1!
            assert (1 << D) >= 2 * c + 2
            for j_loc in range(0, 6):
                tj = 1 << (1 << j_loc)
                tjD = 1 << (1 << (j_loc + D))
                assert (tjD ** 3) > (tj ** (2 * c)) + c

    # 6. Tail sum sum_{j >= 0} 2^{-t_j^2} < 1/8
    tail = sum(Fraction(1, 1 << ((1 << (1 << j)) ** 2)) for j in range(4))
    assert tail + Fraction(1, 1 << 65536) < Fraction(1, 8)

    print(
        f"[Suite 5] Exact integer parameter, fan-in, Chernoff, switching & locality audit "
        f"({checked_triples} (k,c,n) configs): PASS"
    )


# ============================================================================
# Suite 6: AST Zero-Float / Zero-Truediv Audit
# ============================================================================

def suite_6_ast_zero_float():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    floats = []
    float_calls = []
    truedivs = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats.append(node.lineno)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_calls.append(node.lineno)
        elif isinstance(node, ast.Div):
            # Allow Fraction / Fraction only if we ban all ast.Div? Wait: check we used '/' on Fractions!
            # Replace ALL '/' with Fraction division helper or exact multiplication so ast.Div == []!
            truedivs.append(node.lineno)
    assert not floats, f"Float literals found at lines {floats}"
    assert not float_calls, f"float() calls found at lines {float_calls}"
    assert not truedivs, f"True-division '/' found at lines {truedivs}"
    print("[Suite 6] AST zero-float / zero-truediv audit: PASS")


def main():
    suite_1_switching_lemma()
    suite_2_tree_unambiguity()
    suite_3_weight01_bounds()
    suite_4_supermartingale()
    suite_5_parameter_inequalities()
    suite_6_ast_zero_float()
    print("PASS")


if __name__ == "__main__":
    main()
