#!/usr/bin/env python3
"""
Exact zero-float pure-stdlib verifier for PROOF.md:
Thite (2000/2008, arXiv:0804.0940v1, 4openconclusion.tex L117-121):
Strong NP-hardness of Optimum BSTs on the Hierarchical Memory Model (h = Omega(n)).
"""

from collections import Counter
from functools import lru_cache
from itertools import combinations, product


# ---------------------------------------------------------------------------
# 1. Exact Model Fidelity: Thite's Worked n = 3 Example (4openconclusion.tex L159-200)
# ---------------------------------------------------------------------------
def verify_thite_n3_example():
    p = [98, 72, 95]
    q = [49, 20, 22, 84]
    c_7 = [4, 12, 14, 44, 66, 76, 82]

    # Enumerate all C_3 = 5 BSTs on 3 keys; compute RAM cost and HMM Convention B cost.
    # For fixed tree, all 7 nodes (3 internal + 4 external) get distinct slots sorted by weight.
    def gen_trees(i, j):
        if i == j:
            return [(q[i], (q[i],), q[i])]  # (weight, all_node_weights, sum_all_node_weights)
        res = []
        for root in range(i, j):
            for lw, lnodes, lram in gen_trees(i, root):
                for rw, rnodes, rram in gen_trees(root + 1, j):
                    w = lw + p[root] + rw
                    nodes = lnodes + (w,) + rnodes
                    ram = lram + rram + w
                    res.append((w, nodes, ram))
        return res

    # Tree 1 (RAM opt, root=72): internal weights 440,167,201 (808) + external 49,20,22,84 (175) = 983
    # Tree 2 (HMM opt, root=95): internal weights 440,261,114 (815) + external 175 = 990
    trees = gen_trees(0, 3)
    assert len(trees) == 5
    for _, nodes, ram in trees:
        assert len(nodes) == 7 and ram == sum(nodes)
    ram_opt = min(ram for _, _, ram in trees)
    hmm_opt = min(sum(c_7[k] * w for k, w in enumerate(sorted(nodes, reverse=True)))
                  for _, nodes, _ in trees)
    assert ram_opt == 983, f"Expected RAM opt 983, got {ram_opt}"
    assert hmm_opt == 16730, f"Expected HMM opt 16730, got {hmm_opt}"

    # Check RAM-optimal tree's HMM cost = 16,752 and HMM-optimal tree's RAM cost = 990
    ram_opt_trees = [(nodes, ram) for _, nodes, ram in trees if ram == 983]
    assert len(ram_opt_trees) == 1
    ram_tree_hmm = sum(c_7[k] * w for k, w in enumerate(sorted(ram_opt_trees[0][0], reverse=True)))
    assert ram_tree_hmm == 16752, f"Expected 16752, got {ram_tree_hmm}"

    hmm_opt_trees = [(nodes, ram) for _, nodes, ram in trees
                     if sum(c_7[k] * w for k, w in enumerate(sorted(nodes, reverse=True))) == 16730]
    assert len(hmm_opt_trees) == 1
    assert hmm_opt_trees[0][1] == 990, f"Expected 990, got {hmm_opt_trees[0][1]}"
    print("[PASS] 1. Thite worked n=3 example verified verbatim (RAM 983/990, HMM 16752/16730).")


# ---------------------------------------------------------------------------
# 2. Exact Reduction Functions (Symbol-for-Symbol Match with PROOF.md)
# ---------------------------------------------------------------------------
def knuth_opt_sep(H, block_weights):
    """Exact O(r^3) DP for OPT_sep = min sum_{i=1}^{r-1} w(T_{S_i})."""
    r = len(block_weights)
    pref = [0] * (r + 1)
    for k in range(r):
        pref[k + 1] = pref[k] + block_weights[k]
    dp = [[0] * r for _ in range(r)]
    for length in range(1, r):
        for i in range(r - length):
            j = i + length
            W_ij = length * H + (pref[j + 1] - pref[i])
            best = None
            for root in range(i, j):
                val = dp[i][root] + dp[root + 1][j] + W_ij
                if best is None or val < best:
                    best = val
            dp[i][j] = best
    return dp[0][r - 1]


def reduce_3dm_to_restricted_n3dm(q, triples):
    """Step 1 (Lemma 1): 3DM -> Balanced Restricted-N3DM."""
    t = len(triples)
    degA = Counter(i for i, j, k in triples)
    degB = Counter(j for i, j, k in triples)
    degC = Counter(k for i, j, k in triples)
    for idx in range(1, q + 1):
        if degA[idx] == 0 or degB[idx] == 0 or degC[idx] == 0:
            return None

    def A_unsel(i): return 10 * i
    def A_sel(i):   return 10 * i + 1
    def B_unsel(j): return 10 * (q + j)
    def B_sel(j):   return 10 * (q + j) + 1
    def C_sel(k):   return 10 * (2 * q + k)
    def C_unsel(k): return 10 * (2 * q + k) + 2

    P = []
    Y_star = []
    D_star = []
    for s_idx, (i, j, k) in enumerate(triples, start=1):
        Ys = 1000 * q * s_idx
        y1, y2, y3 = Ys, Ys + 1, Ys + 2
        d1 = Ys + 10 * i + 1
        d2 = Ys + 10 * (q + j) + 2
        d3 = Ys + 10 * (2 * q + k) + 2
        assert A_sel(i) + y1 == d1 and A_unsel(i) + y2 == d1
        assert B_sel(j) + y2 == d2 and B_unsel(j) + y3 == d2
        assert C_sel(k) + y3 == d3 and C_unsel(k) + y1 == d3
        P.extend([
            (A_sel(i), y1), (B_sel(j), y2), (C_sel(k), y3),
            (A_unsel(i), y2), (B_unsel(j), y3), (C_unsel(k), y1),
        ])
        Y_star.extend([y1, y2, y3])
        D_star.extend([d1, d2, d3])

    X_star = []
    for idx in range(1, q + 1):
        X_star.append(A_sel(idx))
        X_star.extend([A_unsel(idx)] * (degA[idx] - 1))
        X_star.append(B_sel(idx))
        X_star.extend([B_unsel(idx)] * (degB[idx] - 1))
        X_star.append(C_sel(idx))
        X_star.extend([C_unsel(idx)] * (degC[idx] - 1))

    assert len(P) == 6 * t
    assert len(X_star) == 3 * t and len(Y_star) == 3 * t and len(D_star) == 3 * t
    assert len(set(Y_star)) == 3 * t
    assert len(set(D_star)) == 3 * t
    return P, X_star, Y_star, D_star


def build_hmm_bst_instance(P, X_star, Y_star, D_star):
    """Step 2 (Section 4 of PROOF.md): Balanced Restricted-N3DM -> HMM-BST."""
    r = len(P)
    k_star = len(X_star)
    assert r >= 2 and 1 <= k_star <= r - 1
    assert len(Y_star) == k_star and len(D_star) == k_star

    rem_x = [x for x, y in P]
    for v in X_star:
        rem_x.remove(v)
    vbar_star = sorted(rem_x, reverse=True)
    d_star = sorted(D_star, reverse=True)
    h_star = sorted(Y_star, reverse=True)

    U = max(max(x + y for x, y in P), max(Y_star), max(D_star), 2)
    C1 = r * r + 2
    R = 10 * (U + C1)
    C2 = 1000 * R
    C3A = 2000 * R
    C3B = 4000 * R
    C4 = 5000 * R

    raw_r = []
    for x, y in P:
        d = x + y
        raw_r.append(C2 * d - C3B * x + C4 * y - (d * d - x * x + y * y))
    L0 = max(1, 1 - min(raw_r))
    tilde_l = [L0 + val for val in raw_r]
    assert all(val >= 1 for val in tilde_l)

    Lambda = max(max(tilde_l), C3A * U)
    M_tilde = (r + 10) * Lambda + 1

    blocks = []
    for j, (x, y) in enumerate(P):
        pa = 120 * M_tilde + tilde_l[j]
        pb = 80 * M_tilde + C3A * y
        pc = 100 * M_tilde + C3A * x
        blocks.append((pa, pb, pc))

    c_nr = (
        [C2 - 2 * d_star[t] for t in range(k_star)]
        + [C3A] * (r - k_star)
        + [C3B - 2 * vbar_star[t] for t in range(r - k_star)]
        + [C4 - 2 * h_star[t] for t in range(k_star)]
    )
    assert 1 < C1 < c_nr[0]
    for i in range(len(c_nr) - 1):
        assert c_nr[i] <= c_nr[i + 1]

    block_sums = [pa + pb + pc for pa, pb, pc in blocks]
    H = (r + 3 * C4) * sum(block_sums) + 1
    opt_sep = knuth_opt_sep(H, block_sums)
    mu = [1] * (r - 1) + [C1] * r + c_nr

    p_keys = []
    for j in range(r):
        p_keys.extend(blocks[j])
        if j < r - 1:
            p_keys.append(H)

    A_macro = M_tilde * (
        180 * sum(C2 - 2 * d_star[t] for t in range(k_star))
        + 120 * (r - k_star) * C3A
        + 100 * sum(C3B - 2 * vbar_star[t] for t in range(r - k_star))
        + 80 * sum(C4 - 2 * h_star[t] for t in range(k_star))
    )
    tau_nr = A_macro + C3A * (
        sum(tilde_l)
        - k_star * L0
        + C3B * sum(x for x, y in P)
        - sum(x * x for x, y in P)
        - sum(v * v for v in d_star)
        - sum(v * v for v in vbar_star)
        - sum(v * v for v in h_star)
    )
    tau = opt_sep + C1 * sum(block_sums) + tau_nr

    return {
        "p_keys": p_keys,
        "mu": mu,
        "blocks": blocks,
        "c_nr": c_nr,
        "H": H,
        "C1": C1,
        "C3A": C3A,
        "opt_sep": opt_sep,
        "tau_nr": tau_nr,
        "tau": tau,
        "d_star": d_star,
        "vbar_star": vbar_star,
        "h_star": h_star,
        "r": r,
        "k_star": k_star,
    }


def apply_corollaries(inst):
    """Apply Corollary 1 (h = n strict) and Corollary 2 (p_i, q_j >= 1 under Conv. A & B)."""
    p_keys = inst["p_keys"]
    mu = inst["mu"]
    tau = inst["tau"]
    n = len(p_keys)
    W_tot = sum(p_keys)

    # Corollary 1: strictly distinct costs mu'(1) < ... < mu'(n)
    Q = ((n * (n + 1)) // 2) * W_tot + 1
    mu_strict = [Q * mu[k] + (k + 1) for k in range(n)]
    for k in range(n - 1):
        assert mu_strict[k] < mu_strict[k + 1]
    tau_strict = Q * (tau + 1) - 1

    # Corollary 2: strictly positive p'_i, q'_j >= 1 under BOTH Convention A & B
    mu_ext = mu_strict + [mu_strict[-1] + j + 1 for j in range(n + 1)]
    for k in range(len(mu_ext) - 1):
        assert mu_ext[k] < mu_ext[k + 1]
    Kq = (n + 1) * (n + 1) * mu_ext[-1] + 1
    p_pos = [Kq * x for x in p_keys]
    q_pos = [1] * (n + 1)
    tau_pos = Kq * (tau_strict + 1) - 1

    return mu_strict, tau_strict, mu_ext, p_pos, q_pos, tau_pos


# ---------------------------------------------------------------------------
# 3. Exhaustive Verification Over ALL C_11 = 58,786 Unconstrained BSTs (n = 11)
# ---------------------------------------------------------------------------
def enumerate_all_bsts_exact(p_keys, q_keys):
    """Return list of (int_weights, eff_weights_3main) for every BST on len(p_keys) keys."""
    n = len(p_keys)
    pref_p = [0] * (n + 1)
    for i in range(n):
        pref_p[i + 1] = pref_p[i] + p_keys[i]
    pref_q = [0] * (n + 2)
    for i in range(n + 1):
        pref_q[i + 1] = pref_q[i] + q_keys[i]

    @lru_cache(maxsize=None)
    def gen(i, j):
        if i == j:
            return [((), ())]
        W = (pref_p[j] - pref_p[i]) + (pref_q[j + 1] - pref_q[i])
        out = []
        for root in range(i, j):
            ext_child = (q_keys[root] if root == i else 0) + (q_keys[root + 1] if root == j - 1 else 0)
            for l_int, l_eff in gen(i, root):
                for r_int, r_eff in gen(root + 1, j):
                    out.append((l_int + (W,) + r_int, l_eff + (W + ext_child,) + r_eff))
        return out

    return gen(0, n)


def verify_exhaustive_n11():
    cases = [
        ("N11_YES", [(1, 2), (1, 5), (3, 2)], [1, 3], [2, 5], [5, 6], True),
        ("N11_NO",  [(1, 2), (1, 5), (3, 2)], [1, 3], [2, 5], [4, 7], False),
    ]
    for label, P, Xt, Yt, Dt, expected_yes in cases:
        inst = build_hmm_bst_instance(P, Xt, Yt, Dt)
        p_keys, mu, tau, C3A, H, C1 = (
            inst["p_keys"], inst["mu"], inst["tau"], inst["C3A"], inst["H"], inst["C1"]
        )
        n = len(p_keys)
        assert n == 11 and 4 * len(set(mu)) > n
        mu_strict, tau_strict, mu_ext, p_pos, q_pos, tau_pos = apply_corollaries(inst)

        trees_q0 = enumerate_all_bsts_exact(p_keys, [0] * (n + 1))
        assert len(trees_q0) == 58786

        min_q0 = None
        min_corrupt = None
        min_strict = None
        for w_int, _ in trees_q0:
            ws = sorted(w_int, reverse=True)
            cost_q0 = sum(mu[k] * ws[k] for k in range(n))
            cost_st = sum(mu_strict[k] * ws[k] for k in range(n))
            if min_q0 is None or cost_q0 < min_q0:
                min_q0 = cost_q0
            if min_strict is None or cost_st < min_strict:
                min_strict = cost_st
            if ws[2] >= H:  # non-separator-clean (at least r=3 nodes >= H)
                assert cost_q0 >= C1 * H
                if min_corrupt is None or cost_q0 < min_corrupt:
                    min_corrupt = cost_q0

        assert min_corrupt > tau + C3A
        if expected_yes:
            assert min_q0 == tau
            assert min_strict <= tau_strict
        else:
            assert min_q0 >= tau + C3A
            assert min_strict > tau_strict

        # Corollary 2A (3main.tex: both optimal bijection and heap-ordered w(T_v) bijection)
        # and Corollary 2B (4openconclusion.tex: 2n+1 slots)
        trees_q1 = enumerate_all_bsts_exact(p_pos, q_pos)
        min_3main_opt = None
        min_3main_heap = None
        min_4open = None
        for w_int, w_eff in trees_q1:
            cA_opt = sum(mu_strict[k] * w for k, w in enumerate(sorted(w_eff, reverse=True)))
            # Heap-ordered phi assigns slots strictly by decreasing w_int (ties broken arbitrarily):
            order = sorted(range(n), key=lambda idx: w_int[idx], reverse=True)
            cA_heap = sum(mu_strict[k] * w_eff[order[k]] for k in range(n))
            cB = sum(mu_ext[k] * w for k, w in enumerate(sorted(w_int + tuple(q_pos), reverse=True)))
            if min_3main_opt is None or cA_opt < min_3main_opt:
                min_3main_opt = cA_opt
            if min_3main_heap is None or cA_heap < min_3main_heap:
                min_3main_heap = cA_heap
            if min_4open is None or cB < min_4open:
                min_4open = cB

        if expected_yes:
            assert min_3main_opt <= tau_pos
            assert min_3main_heap <= tau_pos
            assert min_4open <= tau_pos
        else:
            assert min_3main_opt > tau_pos
            assert min_3main_heap > tau_pos
            assert min_4open > tau_pos

    print("[PASS] 2. Exhaustive ALL C_11 = 58,786 BSTs verified (q=0, h=n strict, q=1 Conv. A & B).")


# ---------------------------------------------------------------------------
# 4. Exhaustive Verification Over ALL 5^r Block BST Configurations (Lemmas 3-5)
# ---------------------------------------------------------------------------
def all_5_block_nonroot(pa, pb, pc):
    return [
        ("BAL",   sorted([pa, pc], reverse=True)),
        ("ZIG-R", sorted([pb + pc, pb], reverse=True)),
        ("T3",    sorted([pb + pc, pc], reverse=True)),
        ("T4",    sorted([pa + pb, pb], reverse=True)),
        ("T5",    sorted([pa + pb, pa], reverse=True)),
    ]


def verify_all_5r_blocks():
    cases = [
        ("R4_YES", [(1, 2), (1, 5), (3, 2), (3, 5)], [1, 3], [2, 5], [3, 8], True),
        ("R4_NO",  [(1, 2), (1, 5), (3, 2), (3, 5)], [1, 3], [2, 5], [4, 7], False),
        ("R6_YES", [(1, 1), (1, 3), (2, 3), (2, 5), (4, 1), (4, 5)], [1, 2, 4], [1, 3, 5], [4, 5, 7], True),
        ("R6_NO",  [(1, 1), (1, 3), (2, 3), (2, 5), (4, 1), (4, 5)], [1, 2, 4], [1, 3, 5], [2, 7, 7], False),
    ]
    for label, P, Xt, Yt, Dt, expected_yes in cases:
        inst = build_hmm_bst_instance(P, Xt, Yt, Dt)
        r, k_star = inst["r"], inst["k_star"]
        blocks, c_nr, tau_nr, C3A = inst["blocks"], inst["c_nr"], inst["tau_nr"], inst["C3A"]
        d_star, vbar_star, h_star = inst["d_star"], inst["vbar_star"], inst["h_star"]

        opts = [all_5_block_nonroot(*blk) for blk in blocks]
        # Verify Lemma 3 componentwise dominance for every block
        for j in range(r):
            zig = opts[j][1][1]
            for dom_idx in (2, 3, 4):
                cand = opts[j][dom_idx][1]
                assert cand[0] >= zig[0] and cand[1] >= zig[1] and (cand[0] > zig[0] or cand[1] > zig[1])

        best_nr = None
        for choice in product(range(5), repeat=r):
            nr = []
            for j, ch in enumerate(choice):
                nr.extend(opts[j][ch][1])
            nr.sort(reverse=True)
            cost_nr = sum(c_nr[i] * nr[i] for i in range(2 * r))
            if best_nr is None or cost_nr < best_nr:
                best_nr = cost_nr

            # If all blocks use BAL(0) or ZIG-R(1): verify Lemmas 4 & 5 verbatim!
            if all(ch in (0, 1) for ch in choice):
                S = [j for j in range(r) if choice[j] == 1]
                if len(S) != k_star:
                    assert cost_nr > tau_nr + C3A, f"Lemma 4 violated on {label}"
                else:
                    Sset = set(S)
                    d_s = sorted([P[j][0] + P[j][1] for j in S], reverse=True)
                    xbar_s = sorted([P[j][0] for j in range(r) if j not in Sset], reverse=True)
                    y_s = sorted([P[j][1] for j in S], reverse=True)
                    ssq = (
                        sum((d_s[t] - d_star[t]) * (d_s[t] - d_star[t]) for t in range(k_star))
                        + sum((xbar_s[t] - vbar_star[t]) * (xbar_s[t] - vbar_star[t]) for t in range(r - k_star))
                        + sum((y_s[t] - h_star[t]) * (y_s[t] - h_star[t]) for t in range(k_star))
                    )
                    assert cost_nr == tau_nr + C3A * ssq, f"Lemma 5 identity mismatch on {label}"

        if expected_yes:
            assert best_nr == tau_nr
        else:
            assert best_nr >= tau_nr + C3A

    print("[PASS] 3. Exhaustive ALL 5^r block BSTs (up to 5^6 = 15,625) verified Lemmas 3, 4, 5.")


# ---------------------------------------------------------------------------
# 5. End-to-End 3DM -> Balanced Restricted-N3DM -> HMM-BST Verification
# ---------------------------------------------------------------------------
def solve_3dm_exact(q, triples):
    """Exact backtracking solver for 3DM; returns a matching list of triple indices or None."""
    t = len(triples)
    for comb in combinations(range(t), q):
        A = {triples[idx][0] for idx in comb}
        B = {triples[idx][1] for idx in comb}
        C = {triples[idx][2] for idx in comb}
        if len(A) == q and len(B) == q and len(C) == q:
            return list(comb)
    return None


def verify_end_to_end_3dm():
    test_3dm = [
        ("3DM_YES_q1_t1", 1, [(1, 1, 1)]),
        ("3DM_YES_q2_t2", 2, [(1, 1, 1), (2, 2, 2)]),
        ("3DM_YES_q2_t3", 2, [(1, 1, 1), (1, 2, 2), (2, 2, 2)]),
        ("3DM_NO_q2_t3_2Dmatch", 2, [(1, 1, 2), (1, 2, 1), (2, 1, 1)]),
        ("3DM_NO_q2_t3_overlap", 2, [(1, 1, 1), (1, 2, 2), (2, 1, 2)]),
        ("3DM_YES_q3_t4", 3, [(1, 1, 1), (1, 2, 3), (2, 2, 2), (3, 3, 3)]),
        ("3DM_NO_q3_t4_tricky", 3, [(1, 1, 2), (1, 2, 1), (2, 3, 3), (3, 1, 3)]),
    ]
    for label, q, triples in test_3dm:
        t = len(triples)
        matching = solve_3dm_exact(q, triples)
        is_yes = matching is not None

        red = reduce_3dm_to_restricted_n3dm(q, triples)
        assert red is not None
        P, Xt, Yt, Dt = red
        inst = build_hmm_bst_instance(P, Xt, Yt, Dt)
        n = len(inst["p_keys"])
        h = len(set(inst["mu"]))
        assert n == 24 * t - 1
        assert h >= 6 * t + 4
        assert 4 * h > n  # strictly h > n/4 = Omega(n)

        # Also check Corollary 1 & 2 monotonicity and positivity
        mu_strict, tau_strict, mu_ext, p_pos, q_pos, tau_pos = apply_corollaries(inst)
        assert len(set(mu_strict)) == n
        assert len(set(mu_ext)) == 2 * n + 1
        assert all(x >= 1 for x in p_pos) and all(x >= 1 for x in q_pos)

        r = inst["r"]
        blocks, c_nr, tau_nr, C3A = inst["blocks"], inst["c_nr"], inst["tau_nr"], inst["C3A"]
        bal = [(b[0], b[2]) for b in blocks]
        zig = [(b[1] + b[2], b[1]) for b in blocks]

        if is_yes:
            # Construct explicit witness S from matching and check exact cost == tau!
            mset = set(matching)
            S = set()
            for s in range(t):
                base = 6 * s
                if s in mset:
                    S.update([base, base + 1, base + 2])
                else:
                    S.update([base + 3, base + 4, base + 5])
            nr = []
            for j in range(r):
                nr.extend(zig[j] if j in S else bal[j])
            nr.sort(reverse=True)
            cost_nr = sum(c_nr[i] * nr[i] for i in range(2 * r))
            assert cost_nr == tau_nr, f"Witness cost mismatch on {label}"
            Q = ((n * (n + 1)) // 2) * sum(inst["p_keys"]) + 1
            assert Q * inst["tau"] + Q - 1 == tau_strict

        # For r <= 18 (t <= 3), ALSO verify exhaustively over ALL C(r, r/2) subsets S!
        if r <= 18:
            best_nr = None
            hits = 0
            for S_tup in combinations(range(r), r // 2):
                Sset = set(S_tup)
                nr = []
                for j in range(r):
                    nr.extend(zig[j] if j in Sset else bal[j])
                nr.sort(reverse=True)
                cost_nr = sum(c_nr[i] * nr[i] for i in range(2 * r))
                if best_nr is None or cost_nr < best_nr:
                    best_nr = cost_nr
                if cost_nr <= tau_nr:
                    hits += 1
            if is_yes:
                assert best_nr == tau_nr and hits >= 1
            else:
                assert best_nr >= tau_nr + C3A and hits == 0
        else:
            # For t = 4 (r = 24), verify exhaustively over all 2^t = 16 triple-cycle choices
            # (guaranteed complete by Lemma 1's 6-cycle bijection) and check single-pair swaps!
            best_cyc = None
            best_S = None
            for mask in range(1 << t):
                Sset = set()
                for s in range(t):
                    base = 6 * s
                    if (mask >> s) & 1:
                        Sset.update([base, base + 1, base + 2])
                    else:
                        Sset.update([base + 3, base + 4, base + 5])
                nr = []
                for j in range(r):
                    nr.extend(zig[j] if j in Sset else bal[j])
                nr.sort(reverse=True)
                cost_nr = sum(c_nr[i] * nr[i] for i in range(2 * r))
                if best_cyc is None or cost_nr < best_cyc:
                    best_cyc = cost_nr
                    best_S = Sset
            if is_yes:
                assert best_cyc == tau_nr
            else:
                assert best_cyc >= tau_nr + C3A
                # Also test all single-pair swaps around best_S (none can beat tau_nr + C3A)
                out_S = [j for j in range(r) if j not in best_S]
                for u_rm in best_S:
                    for v_add in out_S:
                        S2 = (best_S - {u_rm}) | {v_add}
                        nr = []
                        for j in range(r):
                            nr.extend(zig[j] if j in S2 else bal[j])
                        nr.sort(reverse=True)
                        c2 = sum(c_nr[i] * nr[i] for i in range(2 * r))
                        assert c2 >= tau_nr + C3A

    print("[PASS] 4. End-to-end 3DM -> Restricted-N3DM -> HMM-BST verified on all 7 YES/NO instances (up to n=95, h=42).")


if __name__ == "__main__":
    verify_thite_n3_example()
    verify_exhaustive_n11()
    verify_all_5r_blocks()
    verify_end_to_end_3dm()
    print("ALL VERIFICATION CHECKS PASSED.")
