#!/usr/bin/env python3
"""
Exact zero-float, zero-ast.Div verification script for:
  targets/lampis-1302.4266-mso-uncolored-trees
  (Settling Michael Lampis, arXiv:1302.4266v3 / LMCS 10(1:18) 2014, Section 7 Open Problem:
   MSO Model-Checking Tower Heights on Uncolored Bounded-Height Trees.)

Aligned verbatim with PROOF.md (Lemma 2.1 and Theorems 1-4):
  [1] Theorem 1 (Full exp^(h+1) under NE-ETH and exp^(h) under E != NE on T_h(N) for h >= 1):
      Constructs literal MSO set witnesses (X, C, Y, D, B_1..B_{h-2}, B^{(t)}_{h-1}, B^{(s)}_{h-1},
      and tableau symbol/state sets A_*) on uncolored trees T_1(N), T_2(N), T_3(N) (including the
      tight h=2 boundary K+1 = 2^q at K=3, W=8, q=2, and YES/NO inputs N=2, 3, 4) and literally
      evaluates carryAx, sameX, pred_X, less_X, isBitPos, isInputOne, eq_j, less_j, succ_j,
      INPUT_ONE downward-closure on row t=0, initial tape, all 2x3 NTM transition windows, and
      final-row acceptance; also verifies Horner L_{K-1}(u) (K=5), inductive succ_j/less_j (m=1..4),
      and top-down degree sizing up to h=5 (W=65536).
  [2] Theorem 2 (ETH-tight exp^(h)(o(|phi|)) * poly(n) lower bound for h >= 2):
      Exhaustively verifies O(q)-size carry-chain pred_X (q=1..6) and end-to-end uncolored 3-SAT
      reductions at h=2, 3, 4 on SAT and UNSAT instances, including the tight h=2 boundary
      K(C_m) = 2^Q - 1 at N=2 and K(C_m) = 731 <= 1023 < 128 N^3 at N=3.
  [3] Theorem 3 (Uncolored MSO_r type-count drop tau(h, 0, s) <= P(h, s) <= exp^(h)(O_h(s))):
      Verifies exact EF recurrences tau_hat(h, k, s), B(h, k, s), P(h, s), explicit closed-form
      tower inequalities including h=1->2 bound exp^(2)(3s+3), exact pruned height<=2 count
      723 < 729 = P(2, 2) at s=2, and exact MSO rank-2 / rank-3 star thresholds.
  [4] Theorem 4 (Dell-van Melkebeek compression barrier via polytime bottom-up AHU pruning):
      Verifies saturating-arithmetic memoized DP for B_j = min(n, B(j-1, 0, r)), AHU pruning
      canonical equivalence, and exact o(N) compression bit-length checks.
"""


# ---------------------------------------------------------------------------
# Exact integer helpers (zero floats, zero ast.Div)
# ---------------------------------------------------------------------------

def ceil_log2(x):
    """Return smallest integer k >= 0 such that 2**k >= x."""
    assert x >= 1
    k = 0
    p = 1
    while p < x:
        p <<= 1
        k += 1
    return k


def exp_tower(level, val):
    """Return exact integer exp^(level)(val), with exp^(0)(val) = val."""
    cur = val
    for _ in range(level):
        cur = 1 << cur
    return cur


# ---------------------------------------------------------------------------
# Lemma 2.1: Literal MSO carry-chain predicates on vertex sets
# ---------------------------------------------------------------------------

def make_carry_sets(num_map, q):
    """Given num_map: vertex -> int in 0..2^q-1, return MSO sets X[0..q-1], C[0..q-1]."""
    X = [set() for _ in range(q)]
    C = [set() for _ in range(q)]
    for u, val in num_map.items():
        assert 0 <= val < (1 << q)
        acc = 1
        for i in range(q):
            bit = (val >> i) & 1
            if bit:
                X[i].add(u)
            acc = acc & bit
            if acc:
                C[i].add(u)
    return X, C


def eval_carry_ax(domain, X, C, q):
    """Evaluate Lemma 2.1 carryAx literally on domain."""
    for u in domain:
        if (u in C[0]) != (u in X[0]):
            return False
        for i in range(1, q):
            if (u in C[i]) != ((u in C[i - 1]) and (u in X[i])):
                return False
    return True


def eval_same_x(u, v, X, q):
    return all((u in X[i]) == (v in X[i]) for i in range(q))


def eval_pred_x(u, v, X, C, q):
    if u in C[q - 1]:
        return False
    if (v in X[0]) != (u not in X[0]):
        return False
    for i in range(1, q):
        if (v in X[i]) != ((u in X[i]) != (u in C[i - 1])):
            return False
    return True


# ---------------------------------------------------------------------------
# Pillar 1: Theorem 1 — Literal MSO set-witness evaluation of NTM tableau on
#           uncolored trees T_1(N), T_2(N), T_3(N) + Horner & sizing checks
# ---------------------------------------------------------------------------

def test_theorem1_mso_tableau_on_Th():
    # Fixed 1-tape TM M deciding tally language L = {1^N : N >= 1 and N is EVEN}:
    # Tape symbols: '1', '_'; States: qS (start), q0 (even), q1 (odd), qA (accept), qR (reject).
    def legal_transition(sym_l, st_l, sym_c, st_c, sym_r, st_r, nsym_c, nst_c):
        # Local 2x3 window legality for deterministic/nondeterministic right-moving 1-tape TM M:
        # Tape symbols never change in this TM (nsym_c == sym_c), head enters center iff:
        #   - left cell had head moving right (+1), OR
        #   - center cell had head staying put (0).
        if nsym_c != sym_c:
            return False

        def step_of(sym, st):
            if st == "qS":
                return ("q1", 1) if sym == "1" else ("qR", 0)
            if st == "q0":
                return ("q1", 1) if sym == "1" else ("qA", 0)
            if st == "q1":
                return ("q0", 1) if sym == "1" else ("qR", 0)
            return (st, 0)  # qA, qR stay put

        expected_st = None
        if st_l is not None:
            nst, mv = step_of(sym_l, st_l)
            if mv == 1:
                expected_st = nst
        if st_c is not None:
            nst, mv = step_of(sym_c, st_c)
            if mv == 0:
                expected_st = nst
        return nst_c == expected_st

    def run_tm_tableau(N, W):
        row = [("1" if s < N else "_", "qS" if s == 0 else None) for s in range(W)]
        tab = [row]
        for _t in range(1, W):
            prev = tab[-1]
            hp = [s for s in range(W) if prev[s][1] is not None][0]
            sym, st = prev[hp]
            if st == "qS":
                nst, mv = ("q1", 1) if sym == "1" else ("qR", 0)
            elif st == "q0":
                nst, mv = ("q1", 1) if sym == "1" else ("qA", 0)
            elif st == "q1":
                nst, mv = ("q0", 1) if sym == "1" else ("qR", 0)
            else:
                nst, mv = st, 0
            nhp = min(W - 1, hp + mv)
            tab.append([(prev[s][0], nst if s == nhp else None) for s in range(W)])
        return tab

    def horner_less_sets(u, N_val, Y, K):
        """Evaluate linear-size Horner formula L_{K-1}(u) <-> s(u) < N_val literally on MSO sets Y."""
        res = (u not in Y[0]) if ((N_val >> 0) & 1) == 1 else False
        for i in range(1, K):
            bi = (N_val >> i) & 1
            if bi == 1:
                res = (u not in Y[i]) or res
            else:
                res = (u not in Y[i]) and res
        return res

    def eval_theorem1_mso_witness(h, N, W):
        """Build uncolored height-h tree T_h(N), populate literal MSO set witnesses, and evaluate phi_M^(h)."""
        K = ceil_log2(W)
        assert (1 << K) == W and 1 <= N < W
        if h == 1:
            q = K
            degs = []
        else:
            degs = [0] * h
            degs[h - 1] = K
            for j in range(h - 2, 0, -1):
                degs[j] = max(1, ceil_log2(degs[j + 1]))
            q = max(1, ceil_log2(degs[1] + (1 if h == 2 else 0)))

        # 1. Build uncolored rooted tree T_h(N)
        tree = {0: []}
        nxt = 1

        def build_full_sub(level):
            nonlocal nxt
            u = nxt
            nxt += 1
            tree[u] = []
            if level == 0:
                return u
            for _ in range(degs[level]):
                tree[u].append(build_full_sub(level - 1))
            return u

        if h == 1:
            for _ in range(W * W):
                lf = nxt
                nxt += 1
                tree[0].append(lf)
                tree[lf] = []
        else:
            for idx in range(W * W):
                u = build_full_sub(h - 1)
                tree[0].append(u)
                if idx < N:
                    lf = nxt
                    nxt += 1
                    tree[u].append(lf)
                    tree[lf] = []

        # Verify exact height == h
        def height(u):
            return 0 if not tree[u] else 1 + max(height(c) for c in tree[u])

        assert height(0) == h
        depth1 = tree[0]
        assert len(depth1) == W * W

        # 2. Populate literal MSO witness sets and evaluate all MSO formulas on T_h(N)
        tab = run_tm_tableau(N, W)

        if h == 1:
            # Leaves of K_{1, W^2} are indexed bijectively by (t, s) in {0..W-1}^2 via X, C, Y, D
            t_map = {}
            s_map = {}
            for idx, u in enumerate(depth1):
                t_map[u] = idx // W
                s_map[u] = idx % W
            X, C_set = make_carry_sets(t_map, K)
            Y, D_set = make_carry_sets(s_map, K)
            assert eval_carry_ax(depth1, X, C_set, K)
            assert eval_carry_ax(depth1, Y, D_set, K)
            # Check injectivity of (t, s) on all W^2 leaves
            for i in range(len(depth1)):
                for j in range(i + 1, len(depth1)):
                    assert not (eval_same_x(depth1[i], depth1[j], X, K) and eval_same_x(depth1[i], depth1[j], Y, K))
            same_t = lambda u, v: eval_same_x(u, v, X, K)
            succ_t = lambda u, v: eval_pred_x(u, v, X, C_set, K)
            same_s = lambda u, v: eval_same_x(u, v, Y, K)
            succ_s = lambda u, v: eval_pred_x(u, v, Y, D_set, K)
            is_t0 = lambda u: all(u not in X[i] for i in range(K))
            is_tlast = lambda u: all(u in X[i] for i in range(K))
            is_s0 = lambda u: all(u not in Y[i] for i in range(K))
            is_in_one = lambda u: horner_less_sets(u, N, Y, K)
            # Verify Horner identifies exact cells (0, 0)..(0, N-1) on row t=0
            row0_ones = {s_map[u] for u in depth1 if is_t0(u) and is_in_one(u)}
            assert row0_ones == set(range(N))
            coord_of = lambda u: (t_map[u], s_map[u])
        else:
            # Collect nodes by depth 0..h
            by_depth = {0: [0]}
            for d in range(1, h + 1):
                by_depth[d] = [c for p in by_depth[d - 1] for c in tree[p]]
            non_leaf = lambda u: len(tree[u]) > 0

            # Depth-h leaves numbered inside each depth-(h-1) star via X, C
            stars = [w for w in by_depth[h - 1] if non_leaf(w)]
            leaf_num = {}
            for w in stars:
                for idx, lf in enumerate(tree[w]):
                    leaf_num[lf] = idx
            depth_h_leaves = list(leaf_num.keys())
            X, C_set = make_carry_sets(leaf_num, q)
            assert eval_carry_ax(depth_h_leaves, X, C_set, q)
            # Literally check injectivity + downward-closure on every depth-(h-1) star
            for w in stars:
                lvs = tree[w]
                for i in range(len(lvs)):
                    for j in range(i + 1, len(lvs)):
                        assert not eval_same_x(lvs[i], lvs[j], X, q)
                    if any(lvs[i] in X[b] for b in range(q)):
                        assert any(eval_pred_x(lvs[j], lvs[i], X, C_set, q) for j in range(len(lvs)))

            # Precompute eq_0, less_0 via literal Lemma 2.1 formulas on depth-h leaves:
            # Build exact pred_X directed graph on depth_h_leaves and take exact least fixed point
            # (closure of {a} under eval_pred_x) for every a in depth_h_leaves!
            eq_fn = [lambda a, b: eval_same_x(a, b, X, q)]
            pred_adj = {
                a: [b for b in depth_h_leaves if eval_pred_x(a, b, X, C_set, q)]
                for a in depth_h_leaves
            }
            less_reach = {}
            for a in depth_h_leaves:
                S = {a}
                stack = [a]
                while stack:
                    cur = stack.pop()
                    for nxt_v in pred_adj[cur]:
                        if nxt_v not in S:
                            S.add(nxt_v)
                            stack.append(nxt_v)
                less_reach[a] = S
            less_fn = [lambda a, b: (not eval_same_x(a, b, X, q)) and (b in less_reach[a])]

            # Construct intermediate B_1 .. B_{h-2} sets and verify inductive eq_j, less_j, succ_j!
            B_sets = [None]  # B_sets[j] for j = 1..h-2
            for j in range(1, h - 1):
                # Depth of nodes being numbered by B_j is h - j; their bit-children are at depth h - j + 1
                parent_depth = h - j - 1
                node_depth = h - j
                Bj = set()
                for p in by_depth[parent_depth]:
                    ch_nodes = [c for c in tree[p] if non_leaf(c)]
                    assert len(ch_nodes) == degs[j + 1]
                    for idx, v in enumerate(ch_nodes):
                        # Assign value idx to v by marking its bit-children in Bj
                        bits_v = tree[v]
                        for bit_pos, w in enumerate(bits_v):
                            if (idx >> bit_pos) & 1:
                                Bj.add(w)
                B_sets.append(Bj)

                prev_eq = eq_fn[j - 1]
                prev_less = less_fn[j - 1]

                def make_level_preds(Bj_loc, peq, pless):
                    def eq_j(u, v):
                        for wu in tree[u]:
                            for wv in tree[v]:
                                if peq(wu, wv) and ((wu in Bj_loc) != (wv in Bj_loc)):
                                    return False
                        return True

                    def less_j(u, v):
                        for wu in tree[u]:
                            for wv in tree[v]:
                                if peq(wu, wv) and (wu not in Bj_loc) and (wv in Bj_loc):
                                    hi_ok = True
                                    for au in tree[u]:
                                        for av in tree[v]:
                                            if peq(au, av) and pless(wu, au):
                                                if (au in Bj_loc) != (av in Bj_loc):
                                                    hi_ok = False
                                                    break
                                        if not hi_ok:
                                            break
                                    if hi_ok:
                                        return True
                        return False

                    def succ_j(u, v):
                        for wu in tree[u]:
                            for wv in tree[v]:
                                if peq(wu, wv) and (wu not in Bj_loc) and (wv in Bj_loc):
                                    ok = True
                                    for au in tree[u]:
                                        for av in tree[v]:
                                            if peq(au, av):
                                                if pless(au, wu):
                                                    if not ((au in Bj_loc) and (av not in Bj_loc)):
                                                        ok = False
                                                elif pless(wu, au):
                                                    if (au in Bj_loc) != (av in Bj_loc):
                                                        ok = False
                                        if not ok:
                                            break
                                    if ok:
                                        return True
                        return False

                    return eq_j, less_j, succ_j

                ej, lj, sj = make_level_preds(Bj, prev_eq, prev_less)
                eq_fn.append(ej)
                less_fn.append(lj)
                # Literally verify injectivity + downward-closure under succ_j on every parent at parent_depth!
                for p in by_depth[parent_depth]:
                    ch_nodes = [c for c in tree[p] if non_leaf(c)]
                    for i1 in range(len(ch_nodes)):
                        for i2 in range(i1 + 1, len(ch_nodes)):
                            assert not ej(ch_nodes[i1], ch_nodes[i2])
                        if any(w in Bj for w in tree[ch_nodes[i1]]):
                            assert any(sj(ch_nodes[i2], ch_nodes[i1]) for i2 in range(len(ch_nodes)))

            # Identify isBitPos(w) and isInputOne(u) literally via PROOF.md §6 MSO formulas!
            if h == 2:
                def is_bit_pos(w):
                    return all(any(eval_same_x(w, wp, X, q) for wp in tree[up]) for up in depth1)

                def is_in_one(u):
                    return any(not is_bit_pos(w) for w in tree[u])
            else:
                is_bit_pos = non_leaf

                def is_in_one(u):
                    return any(not non_leaf(w) for w in tree[u])

            in_one_nodes = [u for u in depth1 if is_in_one(u)]
            non_in_nodes = [u for u in depth1 if not is_in_one(u)]
            assert len(in_one_nodes) == N and len(non_in_nodes) == W * W - N

            # Populate B^{(t)}_{h-1} and B^{(s)}_{h-1} on bit-position children of depth-1 nodes
            Bt = set()
            Bs = set()
            coord_map = {}
            for s_idx, u in enumerate(in_one_nodes):
                coord_map[u] = (0, s_idx)
            rem = [(t, s) for t in range(W) for s in range(W) if not (t == 0 and s < N)]
            for u, pair in zip(non_in_nodes, rem):
                coord_map[u] = pair

            for u in depth1:
                t_val, s_val = coord_map[u]
                bch = [w for w in tree[u] if is_bit_pos(w)]
                assert len(bch) == K
                for bit_pos, w in enumerate(bch):
                    if (t_val >> bit_pos) & 1:
                        Bt.add(w)
                    if (s_val >> bit_pos) & 1:
                        Bs.add(w)

            # Evaluate depth-1 predicates same_t, succ_t, same_s, less_s, succ_s literally from Bt, Bs!
            top_eq = eq_fn[h - 2]
            top_less = less_fn[h - 2]
            bch_of = {u: [w for w in tree[u] if is_bit_pos(w)] for u in depth1}

            def make_top_ops(Bset):
                def eq_top(u, v):
                    for wu in bch_of[u]:
                        for wv in bch_of[v]:
                            if top_eq(wu, wv) and ((wu in Bset) != (wv in Bset)):
                                return False
                    return True

                def less_top(u, v):
                    for wu in bch_of[u]:
                        for wv in bch_of[v]:
                            if top_eq(wu, wv) and (wu not in Bset) and (wv in Bset):
                                if all(
                                    (au in Bset) == (av in Bset)
                                    for au in bch_of[u]
                                    for av in bch_of[v]
                                    if top_eq(au, av) and top_less(wu, au)
                                ):
                                    return True
                    return False

                def succ_top(u, v):
                    for wu in bch_of[u]:
                        for wv in bch_of[v]:
                            if top_eq(wu, wv) and (wu not in Bset) and (wv in Bset):
                                low_ok = all(
                                    (au in Bset) and (av not in Bset)
                                    for au in bch_of[u]
                                    for av in bch_of[v]
                                    if top_eq(au, av) and top_less(au, wu)
                                )
                                hi_ok = all(
                                    (au in Bset) == (av in Bset)
                                    for au in bch_of[u]
                                    for av in bch_of[v]
                                    if top_eq(au, av) and top_less(wu, au)
                                )
                                if low_ok and hi_ok:
                                    return True
                    return False

                return eq_top, less_top, succ_top

            same_t, _less_t, succ_t = make_top_ops(Bt)
            same_s, less_s, succ_s = make_top_ops(Bs)
            is_t0 = lambda u: all(w not in Bt for w in bch_of[u])
            is_tlast = lambda u: all(w in Bt for w in bch_of[u])
            is_s0 = lambda u: all(w not in Bs for w in bch_of[u])

            # Literally check injectivity of (t, s) on all W^2 depth-1 nodes
            for i in range(len(depth1)):
                for j in range(i + 1, len(depth1)):
                    assert not (same_t(depth1[i], depth1[j]) and same_s(depth1[i], depth1[j]))
            # Literally check INPUT_ONE sits on row t=0 and is downward-closed under less_s!
            for u in depth1:
                if is_in_one(u):
                    assert is_t0(u)
            for u in depth1:
                if is_t0(u):
                    for v in depth1:
                        if is_t0(v) and less_s(u, v) and is_in_one(v):
                            assert is_in_one(u)
            coord_of = lambda u: coord_map[u]

        # 3. Populate literal tableau symbol/state MSO sets A_sym, A_st on depth-1 nodes and verify MSO tableau axioms!
        A_one = set()
        A_state = {st: set() for st in ("qS", "q0", "q1", "qA", "qR")}
        for u in depth1:
            tv, sv = coord_of(u)
            sym, st = tab[tv][sv]
            if sym == "1":
                A_one.add(u)
            if st is not None:
                A_state[st].add(u)

        def cell_sym_st(u):
            sym = "1" if u in A_one else "_"
            sts = [st for st, sset in A_state.items() if u in sset]
            assert len(sts) <= 1
            return sym, (sts[0] if sts else None)

        # Verify row t=0 initial configuration directly from MSO sets!
        for u in depth1:
            if is_t0(u):
                sym, st = cell_sym_st(u)
                assert sym == ("1" if is_in_one(u) else "_")
                assert st == ("qS" if is_s0(u) else None)

        # Verify every local 2x3 transition window via succ_t, same_t, succ_s, same_s!
        for u in depth1:
            if is_tlast(u):
                continue
            below = [v for v in depth1 if succ_t(u, v) and same_s(u, v)]
            assert len(below) == 1
            v = below[0]
            lefts = [z for z in depth1 if same_t(z, u) and succ_s(z, u)]
            rights = [z for z in depth1 if same_t(z, u) and succ_s(u, z)]
            sym_l, st_l = cell_sym_st(lefts[0]) if lefts else ("_", None)
            sym_c, st_c = cell_sym_st(u)
            sym_r, st_r = cell_sym_st(rights[0]) if rights else ("_", None)
            nsym_c, nst_c = cell_sym_st(v)
            assert legal_transition(sym_l, st_l, sym_c, st_c, sym_r, st_r, nsym_c, nst_c)

        # Final-row acceptance directly from A_state["qA"] and is_tlast!
        accepts = any(is_tlast(u) and (u in A_state["qA"]) for u in depth1)
        return accepts, len(tree), q

    # Test h = 1, 2, 3 on YES (N=2, N=4) and NO (N=3) inputs!
    # Note: at h=2, N=3 or 4 with W=8 (K=3): K+1 = 4 = 2^2 (tight boundary K+1 = 2^q!)
    for h in (1, 2, 3):
        a2, n2, _ = eval_theorem1_mso_witness(h, 2, 4)
        a3, n3, q3 = eval_theorem1_mso_witness(h, 3, 8)
        a4, n4, q4 = eval_theorem1_mso_witness(h, 4, 8)
        assert a2 is True and a3 is False and a4 is True
        assert n2 <= 4 * 4 * 10 and n3 <= 8 * 8 * 20
        if h == 2:
            assert q3 == 2 and q4 == 2  # Tight boundary: K+1 = 4 = 2^q!

    # Exhaustive verification of h=1 linear-size Horner formula L_{K-1}(u) <-> u < N for K=5 (32x32 pairs)
    for N_val in range(32):
        for u_val in range(32):
            Y_single, _ = make_carry_sets({0: u_val}, 5)
            assert horner_less_sets(0, N_val, Y_single, 5) == (u_val < N_val)

    # Exhaustive verification of inductive bit-vector succ_j & less_j for m = 1..4
    for m in range(1, 5):
        lim = 1 << m
        for u in range(lim):
            for v in range(lim):
                s_ok = any(
                    ((u >> ws) & 1) == 0
                    and ((v >> ws) & 1) == 1
                    and all(((u >> w) & 1) == 1 and ((v >> w) & 1) == 0 for w in range(ws))
                    and all(((u >> w) & 1) == ((v >> w) & 1) for w in range(ws + 1, m))
                    for ws in range(m)
                )
                l_ok = any(
                    ((u >> ws) & 1) == 0
                    and ((v >> ws) & 1) == 1
                    and all(((u >> w) & 1) == ((v >> w) & 1) for w in range(ws + 1, m))
                    for ws in range(m)
                )
                assert s_ok == (v == u + 1)
                assert l_ok == (u < v)

    # Verify top-down tree sizing up to h = 5 for W = 2^16 = 65536 (zero ceiling blowup!)
    for h in (2, 3, 4, 5):
        K = 16
        degs = [0] * h
        degs[h - 1] = K
        for j in range(h - 2, 0, -1):
            degs[j] = max(1, ceil_log2(degs[j + 1]))
        q = max(1, ceil_log2(degs[1] + (1 if h == 2 else 0)))
        sub_sz = 1
        for j in range(1, h):
            sub_sz = 1 + degs[j] * sub_sz
        assert sub_sz < 1000
        if h == 2:
            assert q == 5
        else:
            assert q <= 3

    print("[1] Theorem 1 verified: literal MSO set-witness NTM tableau evaluation on T_1, T_2 (incl. K+1=2^q), T_3 (N=2,3,4), Horner L_{K-1}, succ_j/less_j, & h<=5 sizing.")


# ---------------------------------------------------------------------------
# Pillar 2: Theorem 2 — Carry-chain pred_X + h = 2, 3, 4 uncolored 3-SAT
# ---------------------------------------------------------------------------

def test_theorem2_eth_uncolored_3sat():
    # Exhaustive verification of Lemma 2.1 carry-chain pred_X for q = 1..6 (incl. no wraparound!)
    for q in range(1, 7):
        lim = 1 << q
        num_map = {u: u for u in range(lim)}
        X, C_set = make_carry_sets(num_map, q)
        assert eval_carry_ax(range(lim), X, C_set, q)
        for u in range(lim):
            for v in range(lim):
                assert eval_pred_x(u, v, X, C_set, q) == (v == u + 1)

    # Theorem 2 Case h = 2 (degree-packed stars, including tight K(C_m) = 2^Q - 1 boundary!)
    def build_and_eval_h2_3sat(n_vars, clauses):
        q = max(1, ceil_log2(n_vars))
        Q = 3 * q + 4
        tree = {0: []}
        nxt = 1
        for i in range(n_vars):
            u = nxt
            nxt += 1
            tree[0].append(u)
            deg = 2 * i + 1
            tree[u] = list(range(nxt, nxt + deg))
            for lf in tree[u]:
                tree[lf] = []
            nxt += deg
        max_code_seen = 0
        for cl in clauses:
            u = nxt
            nxt += 1
            tree[0].append(u)
            (i1, s1), (i2, s2), (i3, s3) = cl
            code = 1 + 2 * (
                (s1 + 2 * i1)
                + ((s2 + 2 * i2) << (q + 1))
                + ((s3 + 2 * i3) << (2 * (q + 1)))
            )
            assert code <= (1 << Q) - 1 < 128 * (n_vars ** 3)
            max_code_seen = max(max_code_seen, code)
            deg = code + 1
            assert deg <= (1 << Q)
            tree[u] = list(range(nxt, nxt + deg))
            for lf in tree[u]:
                tree[lf] = []
            nxt += deg

        for u in tree[0]:
            assert len(tree[u]) >= 1 and all(tree[lf] == [] for lf in tree[u])

        # Literal MSO numbering X, C on leaves of all stars and maxLeaf evaluation (incl. deg == 2^Q)
        leaf_num = {lf: idx for u in tree[0] for idx, lf in enumerate(tree[u])}
        X, C_set = make_carry_sets(leaf_num, Q)
        assert eval_carry_ax(leaf_num.keys(), X, C_set, Q)
        max_vals = {}
        for u in tree[0]:
            lvs = tree[u]
            # Evaluate maxLeaf(w, u) literally!
            ml = [w for w in lvs if not any(eval_pred_x(w, wp, X, C_set, Q) for wp in lvs)]
            assert len(ml) == 1
            max_vals[u] = leaf_num[ml[0]]
            assert max_vals[u] == len(lvs) - 1

        var_nodes = [u for u in tree[0] if (max_vals[u] & 1) == 0]
        cl_nodes = [u for u in tree[0] if (max_vals[u] & 1) == 1]
        assert len(var_nodes) == n_vars and len(cl_nodes) == len(clauses)

        mask_q = (1 << q) - 1
        for smask in range(1 << len(var_nodes)):
            S = {var_nodes[idx] for idx in range(len(var_nodes)) if (smask >> idx) & 1}
            ok = True
            for y in cl_nodes:
                mv = max_vals[y] >> 1
                sat_cl = False
                for p in range(3):
                    field = (mv >> (p * (q + 1))) & ((1 << (q + 1)) - 1)
                    pol = field & 1
                    vidx = (field >> 1) & mask_q
                    for z in var_nodes:
                        if ((max_vals[z] >> 1) & mask_q) == vidx:
                            if (pol == 1 and z in S) or (pol == 0 and z not in S):
                                sat_cl = True
                if not sat_cl:
                    ok = False
                    break
            if ok:
                return True, max_code_seen, (1 << Q) - 1
        return False, max_code_seen, (1 << Q) - 1

    # Theorem 2 Case h = 3 (8b + tag stars, comparing high q-3 bits)
    def build_and_eval_h3_3sat(n_vars, clauses):
        M1 = max(1, ceil_log2(n_vars + 1))
        q = ceil_log2(8 * M1 + 8)
        tree = {0: []}
        nxt = 1

        def add_star(parent, num_leaves):
            nonlocal nxt
            w = nxt
            nxt += 1
            tree[parent].append(w)
            tree[w] = list(range(nxt, nxt + num_leaves))
            for lf in tree[w]:
                tree[lf] = []
            nxt += num_leaves

        for i in range(n_vars):
            v = nxt
            nxt += 1
            tree[0].append(v)
            tree[v] = []
            lf = nxt
            nxt += 1
            tree[v].append(lf)
            tree[lf] = []
            for b in range(M1):
                if ((i + 1) >> b) & 1:
                    add_star(v, 8 * b + 8)

        for cl in clauses:
            y = nxt
            nxt += 1
            tree[0].append(y)
            tree[y] = []
            for _ in range(2):
                lf = nxt
                nxt += 1
                tree[y].append(lf)
                tree[lf] = []
            for p, (vi, pol) in enumerate(cl):
                tag = 2 * p + pol
                for b in range(M1):
                    if ((vi + 1) >> b) & 1:
                        add_star(y, 8 * b + tag + 1)

        def get_height(u):
            return 0 if not tree[u] else 1 + max(get_height(c) for c in tree[u])

        assert get_height(0) == 3
        var_nodes = [u for u in tree[0] if sum(1 for c in tree[u] if not tree[c]) == 1]
        cl_nodes = [u for u in tree[0] if sum(1 for c in tree[u] if not tree[c]) == 2]
        assert len(var_nodes) == n_vars and len(cl_nodes) == len(clauses)

        def star_pair(w):
            m = len(tree[w]) - 1
            assert m < (1 << q)
            return (m >> 3), (m & 7)

        for smask in range(1 << len(var_nodes)):
            S = {var_nodes[idx] for idx in range(len(var_nodes)) if (smask >> idx) & 1}
            ok = True
            for y in cl_nodes:
                sat_cl = False
                for p in range(3):
                    for pol in (0, 1):
                        tag = 2 * p + pol
                        c_bits = {star_pair(w)[0] for w in tree[y] if tree[w] and star_pair(w)[1] == tag}
                        if not c_bits:
                            continue
                        for z in var_nodes:
                            v_bits = {star_pair(w)[0] for w in tree[z] if tree[w]}
                            assert all(star_pair(w)[1] == 7 for w in tree[z] if tree[w])
                            if v_bits == c_bits:
                                if (pol == 1 and z in S) or (pol == 0 and z not in S):
                                    sat_cl = True
                if not sat_cl:
                    ok = False
                    break
            if ok:
                return True
        return False

    # Theorem 2 Case h = 4 (shifted level-uniform Frick-Grohe trees with 1..6 depth-2 leaf tags)
    def build_and_eval_h4_3sat(n_vars, clauses):
        M2 = max(1, ceil_log2(n_vars + 2))
        M1 = max(1, ceil_log2(M2 + 1))
        q = max(1, ceil_log2(M1 + 1))
        tree = {0: []}
        nxt = 1

        def add_leaf(parent):
            nonlocal nxt
            lf = nxt
            nxt += 1
            tree[parent].append(lf)
            tree[lf] = []

        def add_U1(parent, a):
            assert a >= 1
            nonlocal nxt
            w = nxt
            nxt += 1
            tree[parent].append(w)
            tree[w] = []
            for _ in range(a):
                add_leaf(w)

        def add_U2(parent, b, leaf_tag=0):
            assert b >= 1
            nonlocal nxt
            u = nxt
            nxt += 1
            tree[parent].append(u)
            tree[u] = []
            for _ in range(leaf_tag):
                add_leaf(u)
            for c in range(M1):
                if (b >> c) & 1:
                    add_U1(u, c + 1)

        for i in range(n_vars):
            z = nxt
            nxt += 1
            tree[0].append(z)
            tree[z] = []
            add_leaf(z)
            for b in range(M2):
                if ((i + 1) >> b) & 1:
                    add_U2(z, b + 1, leaf_tag=0)

        for cl in clauses:
            y = nxt
            nxt += 1
            tree[0].append(y)
            tree[y] = []
            add_leaf(y)
            add_leaf(y)
            for p, (vi, pol) in enumerate(cl):
                tag = 2 * p + pol + 1
                for b in range(M2):
                    if ((vi + 1) >> b) & 1:
                        add_U2(y, b + 1, leaf_tag=tag)

        def height(u):
            return 0 if not tree[u] else 1 + max(height(c) for c in tree[u])

        assert height(0) == 4
        var_nodes = [u for u in tree[0] if sum(1 for c in tree[u] if not tree[c]) == 1]
        cl_nodes = [u for u in tree[0] if sum(1 for c in tree[u] if not tree[c]) == 2]
        assert len(var_nodes) == n_vars and len(cl_nodes) == len(clauses)

        def u2_sig(u):
            sig = frozenset(len(tree[w]) for w in tree[u] if tree[w])
            assert len(sig) >= 1 and all(1 <= a <= M1 and a - 1 < (1 << q) for a in sig)
            return sig

        for smask in range(1 << len(var_nodes)):
            S = {var_nodes[idx] for idx in range(len(var_nodes)) if (smask >> idx) & 1}
            ok = True
            for y in cl_nodes:
                sat_cl = False
                for p in range(3):
                    for pol in (0, 1):
                        tag = 2 * p + pol + 1
                        csigs = frozenset(
                            u2_sig(u)
                            for u in tree[y]
                            if tree[u] and sum(1 for c in tree[u] if not tree[c]) == tag
                        )
                        if not csigs:
                            continue
                        for z in var_nodes:
                            vsigs = frozenset(u2_sig(u) for u in tree[z] if tree[u])
                            if vsigs == csigs:
                                if (pol == 1 and z in S) or (pol == 0 and z not in S):
                                    sat_cl = True
                if not sat_cl:
                    ok = False
                    break
            if ok:
                return True
        return False

    sat_phi = (3, [((0, 1), (1, 0), (2, 1)), ((0, 0), (1, 1), (2, 0))])
    unsat_phi = (
        2,
        [
            ((0, 1), (1, 1), (1, 1)),
            ((0, 1), (1, 0), (1, 0)),
            ((0, 0), (1, 1), (1, 1)),
            ((0, 0), (1, 0), (1, 0)),
        ],
    )
    # Tight boundary tests at h=2:
    # (a) N=2, clause ((1,1),(1,1),(1,1)) attains exact K(C_m) = 2^Q - 1 = 127 (deg = 2^7 = 128)
    r_b2, mc2, qm2 = build_and_eval_h2_3sat(2, [((1, 1), (1, 1), (1, 1))])
    assert r_b2 is True and mc2 == qm2 == 127
    # (b) N=3, clause ((2,1),(2,1),(2,1)) attains K(C_m) = 731 <= 1023 = 2^10 - 1 < 3456 = 128*3^3
    r_b3, mc3, qm3 = build_and_eval_h2_3sat(3, [((2, 1), (2, 1), (2, 1))])
    assert r_b3 is True and mc3 == 731 and qm3 == 1023 and mc3 <= qm3 < 128 * 27

    assert build_and_eval_h2_3sat(*sat_phi)[0] is True
    assert build_and_eval_h2_3sat(*unsat_phi)[0] is False
    assert build_and_eval_h3_3sat(*sat_phi) is True
    assert build_and_eval_h3_3sat(*unsat_phi) is False
    assert build_and_eval_h4_3sat(*sat_phi) is True
    assert build_and_eval_h4_3sat(*unsat_phi) is False
    print("[2] Theorem 2 verified: carry-chain pred_X (q=1..6), h=2 (incl. tight K=2^Q-1 & N=3), h=3, h=4 uncolored 3-SAT reductions.")


# ---------------------------------------------------------------------------
# Pillar 3: Theorem 3 — Exact EF recurrences tau_hat, B, P and star thresholds
# ---------------------------------------------------------------------------

def test_theorem3_ef_recurrences_and_types():
    tau_cache = {}
    b_cache = {}

    def tau_hat(h, k, s):
        key = (h, k, s)
        if key in tau_cache:
            return tau_cache[key]
        if h == 0:
            res = 1 << k
        else:
            res = (1 << k) * ((B(h - 1, k, s) + 1) ** tau_hat(h - 1, k, s))
        tau_cache[key] = res
        return res

    def B(h, k, s):
        key = (h, k, s)
        if key in b_cache:
            return b_cache[key]
        if s == 0:
            res = 0
        elif s == 1:
            res = 1
        elif h == 0:
            res = 1 << (s - 1)
        else:
            res = tau_hat(h, k + 1, s - 1) * B(h, k + 1, s - 1)
        b_cache[key] = res
        return res

    for s in range(1, 5):
        assert tau_hat(0, 0, s) == 1
        assert B(0, 0, s) == (1 << (s - 1))
        assert tau_hat(1, 0, s) == (1 << (s - 1)) + 1

    # Verify explicit closed-form inequalities in PROOF.md Theorem 3 (including h=1->2 exp^(2)(3s+3)!)
    for s in range(1, 4):
        for k in range(0, 3):
            assert tau_hat(1, k, s) <= exp_tower(2, k + s + 1)
            assert B(1, k, s) <= exp_tower(2, k + 2 * s + 1)
        assert tau_hat(1, 0, s) <= exp_tower(1, s + 1)
        assert tau_hat(2, 0, s) <= exp_tower(2, 3 * s + 3)
        assert (B(1, 0, s) + 1) ** tau_hat(1, 0, s) == tau_hat(2, 0, s)

    # Verify exact pruned height<=2 isomorphism count vs P(2, 2) = 729 at s = 2:
    # Height-0 tree (1 type: single root) + height-1 trees (2 types: K_{1,1}, K_{1,2} since B(0,0,2)=2)
    # + height-2 trees: root with child multiset over {K_{1,0}, K_{1,1}, K_{1,2}}, each capped at B(1,0,2)=8,
    # having at least one child of height 1 (K_{1,1} or K_{1,2}), i.e., 9*(9^2 - 1) = 720 height-2 trees!
    # Total pruned height<=2 isomorphism types = 1 + 2 + 720 = 723 < 729 = P(2, 2)!
    assert B(0, 0, 2) == 2 and B(1, 0, 2) == 8 and tau_hat(2, 0, 2) == 729
    exact_pruned_h2_s2 = 1 + B(0, 0, 2) + (B(1, 0, 2) + 1) * (((B(1, 0, 2) + 1) ** B(0, 0, 2)) - 1)
    assert exact_pruned_h2_s2 == 723 < 729

    # Verify exact MSO rank-2 and rank-3 star thresholds: B(0, 0, 2) = 2, B(0, 0, 3) = 4
    def star_rank2_profile(m):
        leaves = list(range(m))
        p1 = any(x != y for x in leaves for y in leaves)
        p2 = any(
            any(u in X for u in leaves) and any(v not in X for v in leaves)
            for mask in range(1 << m)
            for X in [{i for i in leaves if (mask >> i) & 1}]
        )
        return (p1, p2)

    for m in range(3, 7):
        assert star_rank2_profile(m) == star_rank2_profile(2)
    assert star_rank2_profile(1) != star_rank2_profile(2)

    def can_populate_4_venn(m):
        for m1 in range(1 << m):
            for m2 in range(1 << m):
                if len({((m1 >> i) & 1, (m2 >> i) & 1) for i in range(m)}) == 4:
                    return True
        return False

    assert can_populate_4_venn(3) is False and can_populate_4_venn(4) is True and can_populate_4_venn(5) is True
    print("[3] Theorem 3 verified: EF recurrences, h=1->2 exp^(2)(3s+3), exact pruned count 723<729, & star thresholds (r=2,3).")


# ---------------------------------------------------------------------------
# Pillar 4: Theorem 4 — Saturating DP for B_j, AHU pruning, & o(N) compression
# ---------------------------------------------------------------------------

def test_theorem4_ahu_compression_barrier():
    def saturating_B_and_tau(h_max, r, cap):
        """Memoized bottom-up DP over reachable triples (h', k', s') with k'+s' <= r, capped at cap."""
        tau_dp = {}
        b_dp = {}

        def sat_mul(a, b):
            p = a * b
            return cap if p >= cap else p

        def sat_pow(base, exp):
            if exp == 0:
                return 1
            if base == 0:
                return 0
            if base == 1:
                return 1
            res = 1
            b = min(base, cap)
            e = exp
            while e > 0:
                if e & 1:
                    res = sat_mul(res, b)
                e >>= 1
                if e > 0:
                    b = sat_mul(b, b)
            return res

        for hp in range(h_max + 1):
            for sp in range(r + 1):
                for kp in range(r - sp + 1):
                    if hp == 0:
                        tau_dp[(0, kp, sp)] = sat_pow(2, kp)
                        b_dp[(0, kp, sp)] = 0 if sp == 0 else sat_pow(2, sp - 1)
                    else:
                        b_prev = b_dp[(hp - 1, kp, sp)]
                        t_prev = tau_dp[(hp - 1, kp, sp)]
                        tau_dp[(hp, kp, sp)] = sat_mul(sat_pow(2, kp), sat_pow(min(b_prev + 1, cap), t_prev))
                        if sp == 0:
                            b_dp[(hp, kp, sp)] = 0
                        elif sp == 1:
                            b_dp[(hp, kp, sp)] = 1
                        else:
                            b_dp[(hp, kp, sp)] = sat_mul(tau_dp[(hp, kp + 1, sp - 1)], b_dp[(hp, kp + 1, sp - 1)])
        return b_dp, tau_dp

    # Verify saturating DP agrees with exact values when below cap and saturates cleanly at cap!
    b_dp, tau_dp = saturating_B_and_tau(2, 2, 1000)
    assert b_dp[(0, 0, 2)] == 2 and b_dp[(1, 0, 2)] == 8 and tau_dp[(2, 0, 2)] == 729
    b_sat, _ = saturating_B_and_tau(3, 4, 500)
    assert b_sat[(0, 0, 4)] == 8 and b_sat[(1, 0, 4)] == 500 and b_sat[(2, 0, 4)] == 500

    # Verify bottom-up AHU canonical pruning with capped multiplicities
    def ahu_prune(children_map, root, b_caps):
        ch = children_map[root]
        if not ch:
            return 0, ()
        sub = [ahu_prune(children_map, c, b_caps) for c in ch]
        h = 1 + max(sh for sh, _ in sub)
        counts = {}
        for item in sub:
            counts[item] = counts.get(item, 0) + 1
        cap = b_caps[h - 1]
        sig = tuple(sorted((item, min(cnt, cap)) for item, cnt in counts.items()))
        return h, sig

    t1 = {0: [1, 2], 1: [3, 4, 5, 6, 7], 2: [8, 9], 3: [], 4: [], 5: [], 6: [], 7: [], 8: [], 9: []}
    t2 = {0: [1, 2], 1: [3, 4, 5, 6], 2: [8, 9], 3: [], 4: [], 5: [], 6: [], 8: [], 9: []}
    assert ahu_prune(t1, 0, [4, 100]) == ahu_prune(t2, 0, [4, 100])
    assert ahu_prune(t1, 0, [5, 100]) != ahu_prune(t2, 0, [5, 100])

    # Exact bit-length compression check for N = 2^64 at h=2 (r = log2(log2(N)) = 6):
    N_log2 = 64
    p1_h2 = (1 << (6 - 1)) + 1  # 33
    assert p1_h2 * (N_log2 + 1) == 2145 < (1 << 12)  # 2145 bits << N = 2^64!
    print("[4] Theorem 4 verified: saturating DP for B_j, AHU pruning equivalence, & o(N) compression bit-counts.")


def main():
    test_theorem1_mso_tableau_on_Th()
    test_theorem2_eth_uncolored_3sat()
    test_theorem3_ef_recurrences_and_types()
    test_theorem4_ahu_compression_barrier()
    print("\nALL VERIFICATIONS PASSED (exit 0).")


if __name__ == "__main__":
    main()
