"""Exact zero-float verifier for Cutwidth parameterized by vertex integrity (arXiv:2611.34501v1).

Verifies:
1. Lemma 1 & Lemma 3 (Composition law and Intermediate Value Property of kappa)
   exhaustively on all (u_A, d_A, u_B, d_B) in {0..10}^4.
2. Theorem 4 (Chain Interleaving Minimax Theorem) against exact state-space DP
   on structured adversarial instances (ties, valleys, peaks, identical copies) and
   deterministic PRNG multi-chain instances.
3. Lemma 5 & Main Theorem (Exact ILP characterization & layout reconstruction)
   against exact brute-force min-permutation cutwidth on diverse graphs with
   vi <= 6, including:
   - graphs with S = empty, |S| = 1, 2, 3;
   - graphs with repeated component types W_T >= 2 where interleaving components
     inside an epoch strictly beats contiguous-component orderings;
   - graphs where components split vertices across multiple epochs;
   - disconnected graphs and isolated vertices.
"""

from __future__ import annotations

import itertools
import random
import sys


def kappa(u: int, d: int) -> tuple[int, int]:
    """Return the exact integer Johnson preorder key for block (u, d)."""
    if u < d:
        return (0, u)
    if u == d:
        return (1, 0)
    return (2, -d)


def merge_blocks(A: tuple[int, int], B: tuple[int, int]) -> tuple[int, int]:
    """Compose adjacent blocks A = (uA, dA) and B = (uB, dB)."""
    uA, dA = A
    uB, dB = B
    uAB = max(uA, uA - dA + uB)
    dAB = max(dB, dA - uB + dB)
    assert uAB - dAB == (uA - dA) + (uB - dB)
    assert uAB >= 0 and dAB >= 0
    return (uAB, dAB)


def eval_block_seq(H0: int, seq: list[tuple[int, int]]) -> tuple[int, int]:
    """Return (peak, final_height) of executing block sequence from H0."""
    cur = H0
    peak = H0
    for u, d in seq:
        peak = max(peak, cur + u)
        cur = cur + u - d
        peak = max(peak, cur)
    return peak, cur


def decompose_chain(w_seq: list[int]) -> list[tuple[int, int]]:
    """Decompose weight sequence [w_0, ..., w_r] into canonical kappa-nondecreasing blocks."""
    blks: list[tuple[int, int]] = []
    for a, b in zip(w_seq, w_seq[1:]):
        if b >= a:
            blks.append((b - a, 0))
        else:
            blks.append((0, a - b))
    changed = True
    while changed:
        changed = False
        nxt: list[tuple[int, int]] = []
        i = 0
        while i < len(blks):
            if i + 1 < len(blks) and kappa(*blks[i]) > kappa(*blks[i + 1]):
                nxt.append(merge_blocks(blks[i], blks[i + 1]))
                i += 2
                changed = True
            else:
                nxt.append(blks[i])
                i += 1
        blks = nxt
    for a, b in zip(blks, blks[1:]):
        assert kappa(*a) <= kappa(*b)
    return blks


def decompose_chain_with_spans(w_seq: list[int]) -> list[tuple[int, int, int, int]]:
    """Decompose w_seq and track [start_idx, end_idx] vertex-step spans in w_seq."""
    # Each element: (u, d, start_step, end_step), covering w_seq[start_step..end_step]
    blks: list[tuple[int, int, int, int]] = []
    for idx, (a, b) in enumerate(zip(w_seq, w_seq[1:])):
        if b >= a:
            blks.append((b - a, 0, idx, idx + 1))
        else:
            blks.append((0, a - b, idx, idx + 1))
    changed = True
    while changed:
        changed = False
        nxt: list[tuple[int, int, int, int]] = []
        i = 0
        while i < len(blks):
            if i + 1 < len(blks) and kappa(blks[i][0], blks[i][1]) > kappa(blks[i + 1][0], blks[i + 1][1]):
                uAB, dAB = merge_blocks((blks[i][0], blks[i][1]), (blks[i + 1][0], blks[i + 1][1]))
                assert blks[i][3] == blks[i + 1][2]
                nxt.append((uAB, dAB, blks[i][2], blks[i + 1][3]))
                i += 2
                changed = True
            else:
                nxt.append(blks[i])
                i += 1
        blks = nxt
    return blks


def exact_dp_interleave(chains: list[list[int]]) -> int:
    """Exact state-space DP for min-peak interleaving of weighted chains."""
    k = len(chains)
    goal = tuple(len(c) - 1 for c in chains)
    memo: dict[tuple[int, ...], int] = {goal: sum(c[-1] for c in chains)}

    def dp(st: tuple[int, ...]) -> int:
        if st in memo:
            return memo[st]
        cur = sum(chains[i][st[i]] for i in range(k))
        best = 10**12
        for i in range(k):
            if st[i] + 1 < len(chains[i]):
                nxt = list(st)
                nxt[i] += 1
                val = dp(tuple(nxt))
                if val < best:
                    best = val
        res = max(cur, best)
        memo[st] = res
        return res

    return dp((0,) * k)


def johnson_interleave_value(chains: list[list[int]]) -> int:
    """Evaluate Theorem 4 Johnson-sorted canonical blocks peak."""
    H0 = sum(c[0] for c in chains)
    all_blks: list[tuple[int, int]] = []
    for c in chains:
        all_blks.extend(decompose_chain(c))
    all_blks.sort(key=lambda b: kappa(b[0], b[1]))
    peak, final_h = eval_block_seq(H0, all_blks)
    assert final_h == sum(c[-1] for c in chains)
    return peak


def check_lemmas_1_to_3() -> None:
    """Check Composition Law, Pairwise Exchange, and Intermediate Value Property."""
    rng = range(11)
    for uA in rng:
        for dA in rng:
            for uB in rng:
                for dB in rng:
                    A = (uA, dA)
                    B = (uB, dB)
                    AB = merge_blocks(A, B)
                    BA = merge_blocks(B, A)
                    # Lemma 1(2): peak preservation from arbitrary baseline H0=17
                    p_seq, f_seq = eval_block_seq(17, [A, B])
                    p_comp, f_comp = eval_block_seq(17, [AB])
                    assert p_seq == p_comp and f_seq == f_comp
                    # Lemma 2(1): u(A o B) = uA + uB - min(uB, dA)
                    assert AB[0] == uA + uB - min(uB, dA)
                    # Lemma 2(2): pairwise exchange
                    if kappa(*A) <= kappa(*B):
                        assert AB[0] <= BA[0]
                    if kappa(*A) == kappa(*B):
                        assert AB[0] == BA[0]
                    # Lemma 3: Intermediate Value Property
                    if kappa(*A) > kappa(*B):
                        assert kappa(*B) <= kappa(*AB) <= kappa(*A)


def check_theorem_4() -> None:
    """Check Chain Interleaving Minimax Theorem against exact DP."""
    adversarial = [
        # Valley-interleaving twin chains where contiguous execution is strictly worse
        [[9, 5, 12, 8], [9, 5, 12, 8]],
        [[9, 5, 12, 8], [9, 5, 12, 8], [9, 5, 12, 8]],
        # Neutral / zero-net chains + drops + rises
        [[4, 7, 4, 9, 4], [4, 2, 6, 3], [0]],
        [[5, 5, 5], [3, 1, 4, 2, 6], [2, 8, 2]],
        # Multi-valley merges
        [[10, 12, 9, 15, 7, 11], [8, 13, 6, 10, 4]],
    ]
    for inst in adversarial:
        assert exact_dp_interleave(inst) == johnson_interleave_value(inst)

    prng = random.Random(20261127)
    for t in range(400):
        k = 3 if t < 250 else 4
        L = 6 if t < 250 else 5
        hi = 6 if t % 2 == 0 else 25
        inst = [[prng.randint(0, hi) for _ in range(L)] for _ in range(k)]
        assert exact_dp_interleave(inst) == johnson_interleave_value(inst)


def exact_cutwidth(n: int, edges: list[tuple[int, int]]) -> int:
    """Exact brute-force cutwidth over all permutations of [0..n-1]."""
    if n <= 1:
        return 0
    best = 10**12
    for perm in itertools.permutations(range(n)):
        pos = [0] * n
        for idx, v in enumerate(perm):
            pos[v] = idx
        mx = 0
        for cut in range(1, n):
            c = sum(1 for u, v in edges if (pos[u] < cut) != (pos[v] < cut))
            if c > mx:
                mx = c
                if mx >= best:
                    break
        if mx < best:
            best = mx
    return best


def eval_ordering_cut(n: int, edges: list[tuple[int, int]], perm: list[int]) -> int:
    """Compute exact maxcut_G(perm)."""
    assert sorted(perm) == list(range(n))
    if n <= 1:
        return 0
    pos = [0] * n
    for idx, v in enumerate(perm):
        pos[v] = idx
    mx = 0
    for cut in range(1, n):
        c = sum(1 for u, v in edges if (pos[u] < cut) != (pos[v] < cut))
        if c > mx:
            mx = c
    return mx


def classify_components(
    n: int, edges: list[tuple[int, int]], S: list[int]
) -> tuple[list[tuple[int, dict[int, int], list[int]]], dict[int, set[int]]]:
    """Find components of G - S and group them by S-fixing isomorphism type.

    Returns (types_info, adj) where types_info is a list of
    (rep_size, rep_edges_mask, member_vertex_lists) -- actually we store:
      each type T: (rep_verts, comp_instances)
      where each comp_instance is a list `phi` mapping 0..r_T-1 -> actual vertices in V(C)
      such that edges(phi[a], phi[b]) == edges(rep[a], rep[b]) and S-neighbors match.
    """
    S_set = set(S)
    s_idx = {s: idx for idx, s in enumerate(S)}
    adj: dict[int, set[int]] = {v: set() for v in range(n)}
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)

    vis: set[int] = set()
    raw_comps: list[list[int]] = []
    for v in range(n):
        if v not in S_set and v not in vis:
            comp: list[int] = []
            q = [v]
            vis.add(v)
            while q:
                cur = q.pop()
                comp.append(cur)
                for nb in adj[cur]:
                    if nb not in S_set and nb not in vis:
                        vis.add(nb)
                        q.append(nb)
            comp.sort()
            raw_comps.append(comp)

    # Canonical signature of a component fixing S
    by_sig: dict[tuple, tuple[tuple, list[list[int]]]] = {}
    for comp in raw_comps:
        r = len(comp)
        best_sig = None
        best_order = None
        for p in itertools.permutations(comp):
            pos = {v: idx for idx, v in enumerate(p)}
            internal = tuple(
                1 if p[b] in adj[p[a]] else 0
                for a in range(r)
                for b in range(a + 1, r)
            )
            to_S = tuple(
                1 if S[si] in adj[p[a]] else 0
                for a in range(r)
                for si in range(len(S))
            )
            sig = (r, internal, to_S)
            if best_sig is None or sig < best_sig:
                best_sig = sig
                best_order = list(p)
        assert best_sig is not None and best_order is not None
        if best_sig not in by_sig:
            by_sig[best_sig] = (best_sig, [])
        by_sig[best_sig][1].append(best_order)

    types_list = [(sig, instances) for sig, instances in sorted(by_sig.values())]
    return types_list, adj


def solve_vi_ilp_exact(n: int, edges: list[tuple[int, int]], S: list[int]) -> tuple[int, list[int]]:
    """Run the exact PROOF.md ILP algorithm (solving each ILP exactly) and reconstruct pi."""
    if n <= 1:
        return 0, list(range(n))

    types_list, adj = classify_components(n, edges, S)
    s_len = len(S)
    S_set = set(S)

    # Precompute type adjacency tables on abstract vertices 0..r-1
    type_tables = []
    for sig, instances in types_list:
        r, internal, to_S = sig
        t_internal = [[False] * r for _ in range(r)]
        idx = 0
        for a in range(r):
            for b in range(a + 1, r):
                if internal[idx]:
                    t_internal[a][b] = t_internal[b][a] = True
                idx += 1
        t_to_S = [[False] * s_len for _ in range(r)]
        idx = 0
        for a in range(r):
            for si in range(s_len):
                if to_S[idx]:
                    t_to_S[a][si] = True
                idx += 1
        type_tables.append((r, t_internal, t_to_S, instances))

    best_cw = 10**12
    best_perm: list[int] = []

    pi_S_list = [()] if s_len == 0 else list(itertools.permutations(range(s_len)))
    for pi_S_idx in pi_S_list:
        # pi_S_idx orders S-indices; S_actual[pos] = S[pi_S_idx[pos]]
        # Map original S-index si -> position in pi_S
        s_pos = [0] * s_len
        for pos, si in enumerate(pi_S_idx):
            s_pos[si] = pos

        # Build schedules for each type T
        # Schedule: (tau_tuple, ep_tuple)
        all_scheds: list[tuple[int, int, tuple[int, ...], tuple[int, ...]]] = []
        scheds_by_type: list[list[int]] = [[] for _ in type_tables]
        for t_id, (r, t_int, t_S, instances) in enumerate(type_tables):
            for tau in itertools.permutations(range(r)):
                for ep in itertools.combinations_with_replacement(range(s_len + 1), r):
                    gid = len(all_scheds)
                    all_scheds.append((t_id, len(all_scheds), tau, ep))
                    scheds_by_type[t_id].append(gid)

        # For each epoch i in 0..s_len and each schedule gid, compute w_seq, H0 coeff, and blocks
        H0_const = [0] * (s_len + 1)
        for i in range(s_len + 1):
            # edges inside S crossing S_i
            cnt = 0
            for a in range(s_len):
                for b in range(a + 1, s_len):
                    if S[b] in adj[S[a]]:
                        if (s_pos[a] < i) != (s_pos[b] < i):
                            cnt += 1
            H0_const[i] = cnt

        w0_coeff = [[0] * len(all_scheds) for _ in range(s_len + 1)]
        # epoch_step_verts[i][gid] = list of abstract vertices placed in epoch i
        epoch_step_verts: list[list[list[int]]] = [[[] for _ in all_scheds] for _ in range(s_len + 1)]
        # epoch_blocks[i] = list of (kappa_key, gid, ell, u, d, delta, span_start, span_end)
        epoch_blocks: list[list[tuple]] = [[] for _ in range(s_len + 1)]

        for gid, (t_id, _, tau, ep) in enumerate(all_scheds):
            r, t_int, t_S, _ = type_tables[t_id]
            for i in range(s_len + 1):
                U = {tau[j] for j in range(r) if ep[j] < i}
                steps = [tau[j] for j in range(r) if ep[j] == i]
                epoch_step_verts[i][gid] = steps

                def comp_w(U_cur: set[int]) -> int:
                    c = 0
                    for a in range(r):
                        in_a = a in U_cur
                        for b in range(a + 1, r):
                            if t_int[a][b] and (in_a != (b in U_cur)):
                                c += 1
                        for si in range(s_len):
                            if t_S[a][si] and (in_a != (s_pos[si] < i)):
                                c += 1
                    return c

                w_seq = [comp_w(U)]
                U_cur = set(U)
                for v_abs in steps:
                    U_cur.add(v_abs)
                    w_seq.append(comp_w(U_cur))
                w0_coeff[i][gid] = w_seq[0]

                sp_blks = decompose_chain_with_spans(w_seq)
                for ell, (u_b, d_b, st_idx, en_idx) in enumerate(sp_blks):
                    epoch_blocks[i].append(
                        (kappa(u_b, d_b), gid, ell, u_b, d_b, u_b - d_b, st_idx, en_idx)
                    )

        for i in range(s_len + 1):
            epoch_blocks[i].sort(key=lambda item: (item[0], item[1], item[2]))

        # Enumerate all integer x vectors satisfying sum_{gid in T} x[gid] = W_T
        # (Exact ILP feasibility evaluation on small test graphs)
        W_list = [len(instances) for (_, _, _, instances) in type_tables]

        def gen_compositions(total: int, bins: int):
            if bins == 1:
                yield (total,)
                return
            for first in range(total + 1):
                for rest in gen_compositions(total - first, bins - 1):
                    yield (first,) + rest

        per_type_choices = [
            list(gen_compositions(W_list[t_id], len(scheds_by_type[t_id])))
            for t_id in range(len(type_tables))
        ]

        if not type_tables:
            per_type_choices = [[()]]

        for combo in itertools.product(*per_type_choices):
            x = [0] * len(all_scheds)
            if type_tables:
                for t_id, counts in enumerate(combo):
                    for gid, cnt in zip(scheds_by_type[t_id], counts):
                        x[gid] = cnt
            y = [1 if val >= 1 else 0 for val in x]
            # Verify indicator constraints explicitly
            for gid in range(len(all_scheds)):
                assert y[gid] <= x[gid] <= n * y[gid]

            # Evaluate the EXACT ILP lower bound on c for this (x, y)
            c_ilp = 0
            for i in range(s_len + 1):
                H0 = H0_const[i] + sum(x[gid] * w0_coeff[i][gid] for gid in range(len(all_scheds)))
                c_ilp = max(c_ilp, H0)
                P = H0
                for _, gid, _, u_b, d_b, delta, _, _ in epoch_blocks[i]:
                    if delta <= 0:
                        rhs = P + y[gid] * u_b
                    else:
                        rhs = P + (x[gid] - y[gid]) * delta + y[gid] * u_b
                    c_ilp = max(c_ilp, rhs)
                    P += x[gid] * delta
                    c_ilp = max(c_ilp, P)

            if c_ilp < best_cw:
                # Reconstruct explicit vertex ordering pi from (x, y)
                # Assign each component instance of type t_id to a gid
                comp_gid_and_inst: dict[int, list[list[int]]] = {gid: [] for gid in range(len(all_scheds))}
                for t_id, (_, _, _, instances) in enumerate(type_tables):
                    cursor = 0
                    for gid in scheds_by_type[t_id]:
                        for _ in range(x[gid]):
                            comp_gid_and_inst[gid].append(instances[cursor])
                            cursor += 1
                    assert cursor == len(instances)

                perm: list[int] = []
                for i in range(s_len + 1):
                    for _, gid, _, _, _, _, st_idx, en_idx in epoch_blocks[i]:
                        steps = epoch_step_verts[i][gid]
                        for inst in comp_gid_and_inst[gid]:
                            for step_pos in range(st_idx, en_idx):
                                v_abs = steps[step_pos]
                                perm.append(inst[v_abs])
                    if i < s_len:
                        perm.append(S[pi_S_idx[i]])

                actual_cut = eval_ordering_cut(n, edges, perm)
                assert actual_cut <= c_ilp, f"Reconstructed cut {actual_cut} > ILP {c_ilp}"
                best_cw = c_ilp
                best_perm = perm

    return best_cw, best_perm


def check_end_to_end_cutwidth() -> None:
    """Compare ILP optimal value & reconstructed layout against exact brute force."""
    # 1. Explicit interleaving witness graph:
    #    S = {0,1,2,3} (0,1 on left; 2,3 on right; heavy edges 0-1, 2-3 force order)
    #    Actually let S = {0,1} (or S={0,1,2,3,4,5,6}?) No, brute force needs n<=9!
    #    Wait: let n=8, S={0,1} where S={0,1} has 2 vertices, and 2 identical components of size 3!
    #    With 2 components of size 3: C1={2,3,4}, C2={5,6,7}.
    #    Let's test BOTH structured graphs and 25 random bounded-vi graphs with n <= 8!
    structured = [
        # (n, S, edges)
        (1, [], []),
        (3, [0], [(0, 1), (0, 2), (1, 2)]),
        # Interleaving-friendly split-component triangle attached to S={0,1,2}
        (6, [0, 1, 2], [(0, 3), (1, 4), (2, 5), (3, 4), (4, 5), (3, 5)]),
        # Repeated component types W_T = 2 with S = {0, 1}
        (8, [0, 1], [(0, 1), (0, 2), (2, 3), (3, 4), (4, 1), (0, 5), (5, 6), (6, 7), (7, 1)]),
        # Repeated component type W_T = 2, non-trivial internal peak/dip
        (8, [0, 1], [(0, 2), (0, 3), (2, 3), (3, 4), (4, 1), (2, 4),
                     (0, 5), (0, 6), (5, 6), (6, 7), (7, 1), (5, 7)]),
        # Empty S, disconnected components
        (6, [], [(0, 1), (1, 2), (0, 2), (3, 4)]),
        # Only S (no components)
        (4, [0, 1, 2, 3], [(0, 1), (1, 2), (2, 3), (0, 3)]),
    ]
    for n, S, edges in structured:
        cw_bf = exact_cutwidth(n, edges)
        cw_ilp, perm = solve_vi_ilp_exact(n, edges, S)
        assert cw_bf == cw_ilp, f"Mismatch structured n={n}: bf={cw_bf}, ilp={cw_ilp}"
        assert eval_ordering_cut(n, edges, perm) == cw_bf

    prng = random.Random(34501)
    for trial in range(25):
        n = prng.randint(4, 7)
        s_sz = prng.randint(0, min(3, n))
        S = list(range(s_sz))
        rem = list(range(s_sz, n))
        edges_set: set[tuple[int, int]] = set()
        for a in range(s_sz):
            for b in range(a + 1, s_sz):
                if prng.randrange(20) < 9:
                    edges_set.add((a, b))
        idx = 0
        while idx < len(rem):
            csz = prng.randint(1, min(3, len(rem) - idx))
            comp = rem[idx : idx + csz]
            idx += csz
            for a in range(len(comp)):
                for b in range(a + 1, len(comp)):
                    if prng.randrange(20) < 11:
                        u, v = comp[a], comp[b]
                        edges_set.add((min(u, v), max(u, v)))
            for u in comp:
                for s in S:
                    if prng.randrange(2) == 0:
                        edges_set.add((min(u, s), max(u, s)))
        edges = sorted(edges_set)
        cw_bf = exact_cutwidth(n, edges)
        cw_ilp, perm = solve_vi_ilp_exact(n, edges, S)
        assert cw_bf == cw_ilp, f"Mismatch trial={trial}: bf={cw_bf}, ilp={cw_ilp}"
        assert eval_ordering_cut(n, edges, perm) == cw_bf


def main() -> int:
    check_lemmas_1_to_3()
    print("Lemmas 1-3 (Composition, Exchange, Intermediate Value Property): PASS")
    check_theorem_4()
    print("Theorem 4 (Chain Interleaving Minimax vs Exact DP): PASS")
    check_end_to_end_cutwidth()
    print("Lemma 5 & Main Theorem (ILP + Reconstruction vs Brute-Force Cutwidth): PASS")
    print("OVERALL: PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
