"""Pure-stdlib exact-arithmetic verifier for PROOF.md:
Tightness of Chen et al.'s Subsequence Rank Lemma (arXiv:1911.10381v1 / STOC 2020,
DOI:10.1145/3357713.3384325, Section 6 Conclusions line 3).

Strict purity guarantees:
- Pure Python standard library only (no numpy, scipy, sympy).
- Zero float, zero complex, zero ast.Div ('/'), zero negative ast.Pow / negative pow().
- All rational arithmetic uses fractions.Fraction(num, den) and exact integer arithmetic.
"""

import ast
from fractions import Fraction
import itertools
import math
import pathlib
import random


def exact_rank_int_matrix(rows):
    """Compute exact rank over Q of an integer matrix (list of equal-length int lists)
    using gcd-normalized integer Gaussian elimination (zero floats, zero ast.Div)."""
    if not rows:
        return 0
    num_cols = len(rows[0])
    mat = [list(r) for r in rows]
    rank = 0
    for col in range(num_cols):
        pivot = None
        for r_idx in range(rank, len(mat)):
            if mat[r_idx][col] != 0:
                pivot = r_idx
                break
        if pivot is None:
            continue
        mat[rank], mat[pivot] = mat[pivot], mat[rank]
        piv_row = mat[rank]
        piv_val = piv_row[col]
        if piv_val < 0:
            piv_row = [-x for x in piv_row]
            mat[rank] = piv_row
            piv_val = -piv_val
        for r_idx in range(rank + 1, len(mat)):
            val = mat[r_idx][col]
            if val != 0:
                g = math.gcd(piv_val, abs(val))
                mul_r = piv_val // g
                mul_p = val // g
                row_r = mat[r_idx]
                new_row = [row_r[c] * mul_r - piv_row[c] * mul_p for c in range(num_cols)]
                # Normalize row by gcd to keep integers compact
                row_g = 0
                for x in new_row:
                    if x != 0:
                        row_g = math.gcd(row_g, abs(x))
                        if row_g == 1:
                            break
                if row_g > 1:
                    new_row = [x // row_g for x in new_row]
                mat[r_idx] = new_row
        rank += 1
    return rank


def compute_chi_exact(N, b, gamma_A):
    """Compute chi_gamma(b) directly from the closed-form formula of Lemma 4.2(2)."""
    res = []
    idx = 0
    for nj in N:
        for a in range(nj):
            flips = (b + nj - a) // nj
            sign = -1 if (flips % 2 == 1) else 1
            res.append(gamma_A[idx] * sign)
            idx += 1
    return tuple(res)


def build_octopus_instance(N1, r, m1, D, total_len, seed=20261210):
    """Build a concrete Random-Order Bipartite Multi-Scale Octopus of exact length total_len."""
    rng = random.Random(seed)
    N = [N1 * (3 ** j) for j in range(r)]
    Nr = N[-1]
    m = [m1 * (3 ** k) for k in range(D)]
    q = [2 * mk for mk in m]

    V_layers = []
    vid = 0
    for nj in N:
        V_layers.append(list(range(vid, vid + nj)))
        vid += nj
    A_verts = list(range(vid))
    num_A = vid

    W_buckets = []
    W_layers = []
    for k in range(D):
        layer_v = []
        k_buckets = []
        for _ in range(Nr):
            b0 = list(range(vid, vid + m[k]))
            vid += m[k]
            b1 = list(range(vid, vid + m[k]))
            vid += m[k]
            k_buckets.append((b0, b1))
            layer_v.extend(b0)
            layer_v.extend(b1)
        W_buckets.append(k_buckets)
        W_layers.append(layer_v)
    B_verts = list(range(num_A, vid))
    n_active = vid

    block_len = r + D
    num_blocks = (total_len + block_len - 1) // block_len
    num_ticks = (num_blocks + Nr - 1) // Nr + 2

    sigma_W = []
    for k in range(D):
        qk = q[k]
        mk = m[k]
        num_epochs = (num_ticks + qk - 1) // qk
        k_seq = []
        for c in range(Nr):
            b0, b1 = W_buckets[k][c]
            seq_c = [None] * (num_epochs * qk)
            for e in range(num_epochs):
                p_even = list(b0 if (e % 2 == 0) else b1)
                p_odd = list(b1 if (e % 2 == 0) else b0)
                rng.shuffle(p_even)
                rng.shuffle(p_odd)
                base = e * qk
                for s_idx in range(mk):
                    seq_c[base + 2 * s_idx] = p_even[s_idx]
                    seq_c[base + 2 * s_idx + 1] = p_odd[s_idx]
            k_seq.append(seq_c[:num_ticks])
        sigma_W.append(k_seq)

    H = []
    for b in range(num_blocks):
        t_tick = b // Nr
        c_cls = b % Nr
        for j in range(r):
            H.append(V_layers[j][b % N[j]])
        for k in range(D):
            H.append(sigma_W[k][c_cls][t_tick])
    H = H[:total_len]

    return {
        "N": N,
        "Nr": Nr,
        "m": m,
        "q": q,
        "r": r,
        "D": D,
        "block_len": block_len,
        "V_layers": V_layers,
        "W_layers": W_layers,
        "W_buckets": W_buckets,
        "A_verts": A_verts,
        "B_verts": B_verts,
        "n_active": n_active,
        "H": H,
    }


def compute_sequence_arc_vectors_bipartite(seq, gamma_map, A_verts, B_verts):
    """Compute exact improvement vectors (as sparse dicts edge -> +-2) for every arc of seq
    on the complete bipartite graph A_verts x B_verts, strictly from preliminary.tex definitions.
    Returns list of (i_0based, j_0based, node, vec_dict).
    """
    A_set = set(A_verts)
    state = dict(gamma_map)
    states_before = []
    for v in seq:
        states_before.append(dict(state))
        state[v] = -state[v]

    last_pos = {}
    arcs = []
    for j, u in enumerate(seq):
        if u in last_pos:
            i = last_pos[u]
            gi = states_before[i]
            gj = states_before[j]
            nbrs = B_verts if (u in A_set) else A_verts
            vec = {}
            # Count exact occurrences in seq[i+1 : j] directly from definition
            occ_parity = {}
            for k_idx in range(i + 1, j):
                w = seq[k_idx]
                occ_parity[w] = occ_parity.get(w, 0) ^ 1
            for v in nbrs:
                par = occ_parity.get(v, 0)
                # Cross-check parity against state sign flip when v is in gamma_map
                if v in gi:
                    assert (gi[v] != gj[v]) == (par == 1)
                if par == 1:
                    edge = (u, v) if u < v else (v, u)
                    vec[edge] = 2 * gi[u] * gi[v]
            arcs.append((i, j, u, vec))
        last_pos[u] = j
    return arcs


def suite_1_chi_and_projective_distance():
    """Suite 1: Exhaustively verify Lemma 4.2(2) and Lemma 4.3 (exact chi_gamma and d_pm)."""
    rng = random.Random(191110381)
    test_cases = [(3, 2), (4, 2), (5, 2), (6, 2), (9, 2), (3, 3), (4, 3), (5, 3)]
    total_pairs_checked = 0
    for N1, r in test_cases:
        N = [N1 * (3 ** j) for j in range(r)]
        Nr = N[-1]
        num_A = sum(N)
        offsets = []
        off = 0
        for nj in N:
            offsets.append(off)
            off += nj

        # Test both all-+1 and random initial configuration gamma_A
        for trial in range(2):
            if trial == 0:
                gamma_A = [1] * num_A
            else:
                gamma_A = [rng.choice((-1, 1)) for _ in range(num_A)]

            # Simulate flips directly over 2*Nr blocks
            g = list(gamma_A)
            chis = []
            for b in range(2 * Nr):
                for j in range(r):
                    u = offsets[j] + (b % N[j])
                    g[u] = -g[u]
                chis.append(tuple(g))
                # Verify closed-form formula of Lemma 4.2(2)
                assert chis[-1] == compute_chi_exact(N, b, gamma_A)

            # Verify anti-periodicity chi(b + Nr) == -chi(b)
            for b in range(Nr):
                assert chis[b + Nr] == tuple(-x for x in chis[b])

            # Exhaustively check d_pm(chi(c), chi(c')) over ALL pairs 0 <= c < c' < Nr
            half_N1 = N1 // 2
            for c in range(Nr):
                for cp in range(c + 1, Nr):
                    Delta = cp - c
                    delta = min(Delta, Nr - Delta)
                    d_pos = sum(1 for x, y in zip(chis[c], chis[cp]) if x != y)
                    d_neg = num_A - d_pos
                    d_pm = min(d_pos, d_neg)
                    if delta <= half_N1:
                        assert d_pm == r * delta
                    else:
                        assert d_pm >= delta
                        assert d_pm > half_N1
                    total_pairs_checked += 1

    print(f"[Suite 1 PASS] Lemma 4.2(2) & Lemma 4.3 verified across {len(test_cases)} (N1,r) configs ({total_pairs_checked} pairs).")


def suite_2_arc_vectors_and_partial_blocks():
    """Suite 2: Verify Lemma 4.2 (nontriviality, exact A-arc support D*N_j,
    exact B-arc vector invariance 2*(-1)^p*gamma(w)*chi_gamma(c)) including partial last blocks."""
    rng = random.Random(3384325)
    configs = [
        (3, 2, 1, 2, 0),
        (3, 2, 1, 2, 1),
        (3, 2, 1, 2, 2),
        (3, 2, 1, 2, 3),
        (4, 2, 2, 2, 3),
        (3, 3, 1, 2, 4),
    ]
    total_arcs_checked = 0
    for N1, r, m1, D, rem in configs:
        Nr = N1 * (3 ** (r - 1))
        qD = 2 * m1 * (3 ** (D - 1))
        T_full = 2 * Nr * qD + Nr  # >= 2 full epochs of W_D
        total_len = T_full * (r + D) + rem
        inst = build_octopus_instance(N1, r, m1, D, total_len, seed=100 + rem + N1 * 10 + r)

        # Choose a non-uniform initial configuration gamma
        gamma_map = {v: rng.choice((-1, 1)) for v in range(inst["n_active"])}
        gamma_A = [gamma_map[u] for u in inst["A_verts"]]

        # Verify all active vertices appear >= 2 times
        counts = {}
        for v in inst["H"]:
            counts[v] = counts.get(v, 0) + 1
        assert len(counts) == inst["n_active"]
        assert min(counts.values()) >= 2

        A_layer = {}
        for j, layer in enumerate(inst["V_layers"]):
            for u in layer:
                A_layer[u] = j
        W_info = {}
        for k in range(D):
            for c in range(Nr):
                b0, b1 = inst["W_buckets"][k][c]
                for w in b0:
                    W_info[w] = (k, c, 0)
                for w in b1:
                    W_info[w] = (k, c, 1)

        chis = [compute_chi_exact(inst["N"], c, gamma_A) for c in range(Nr)]
        arcs = compute_sequence_arc_vectors_bipartite(
            inst["H"], gamma_map, inst["A_verts"], inst["B_verts"]
        )
        assert len(arcs) == len(inst["H"]) - inst["n_active"]

        for _, _, u, vec in arcs:
            assert len(vec) >= 2  # nontrivial
            if u in A_layer:
                j = A_layer[u]
                assert len(vec) == D * inst["N"][j]
                # Check exactly N_j neighbors in each layer W_k
                for k in range(D):
                    wk_set = set(inst["W_layers"][k])
                    in_wk = sum(1 for (x, y) in vec if (x in wk_set or y in wk_set))
                    assert in_wk == inst["N"][j]
            else:
                k, c, half = W_info[u]
                assert len(vec) == len(inst["A_verts"])
                sign_p = 1 if half == 0 else -1
                chi_c = chis[c]
                for idx_a, a_v in enumerate(inst["A_verts"]):
                    edge = (a_v, u) if a_v < u else (u, a_v)
                    expected = 2 * sign_p * gamma_map[u] * chi_c[idx_a]
                    assert vec[edge] == expected
            total_arcs_checked += 1

    print(f"[Suite 2 PASS] Lemma 4.2 verified across {len(configs)} full instances with partial blocks ({total_arcs_checked} arcs).")


def suite_3_subsequence_bounds_encoding_and_remark():
    """Suite 3: Verify Lemma 4.4 (Q_A bound via exact rational rank), Lemma 4.5 (run decomposition,
    move lower bounds, exact injectivity of sequence encoding), and Remark 4.1 (reordered B')."""
    N1, r, m1, D = 4, 2, 1, 3
    Nr = N1 * (3 ** (r - 1))  # 12
    qD = 2 * m1 * (3 ** (D - 1))  # 18
    T_full = 2 * Nr * qD  # 432
    inst = build_octopus_instance(N1, r, m1, D, T_full * (r + D), seed=777)
    gamma_map = {v: 1 for v in range(inst["n_active"])}

    # Precompute all exact H-arc improvement vectors (and negations for sign-agnostic matching)
    H_arcs = compute_sequence_arc_vectors_bipartite(
        inst["H"], gamma_map, inst["A_verts"], inst["B_verts"]
    )
    H_vec_set = set()
    for _, _, _, vec in H_arcs:
        items = tuple(sorted(vec.items()))
        neg_items = tuple((e, -val) for e, val in items)
        H_vec_set.add(items)
        H_vec_set.add(neg_items)

    A_set = set(inst["A_verts"])
    B_set = set(inst["B_verts"])
    all_edges = [(a, b) for a in inst["A_verts"] for b in inst["B_verts"]]
    edge_to_col = {e: idx for idx, e in enumerate(all_edges)}

    # Test Lemma 4.4 & Lemma 4.5 on diverse subsequences B = H_P
    rng = random.Random(424242)
    subseq_indices_list = [
        # Contiguous window of 2*Nr blocks
        list(range(0, 2 * Nr * (r + D))),
        # Keep all A and only layer W_0
        [idx for idx, v in enumerate(inst["H"][: 10 * Nr * (r + D)]) if (v in A_set or v in set(inst["W_layers"][0]))],
        # Sparse random subsequence keeping ~60% of first 6*Nr blocks (pure int)
        [idx for idx in range(6 * Nr * (r + D)) if rng.randrange(5) < 3],
        # Periodic class-filtered subsequence (classes 0, 1, 5)
        [idx for idx in range(T_full * (r + D)) if ((idx // (r + D)) % Nr) in (0, 1, 5) or (inst["H"][idx] in A_set and idx < 4 * Nr * (r + D))],
    ]

    for s_id, P in enumerate(subseq_indices_list):
        B = [inst["H"][idx] for idx in P]
        # Use induced configuration tau from H before P[0]
        tau_map = {v: 1 for v in range(inst["n_active"])}
        for idx in range(P[0]):
            v = inst["H"][idx]
            tau_map[v] = -tau_map[v]
        B_arcs = compute_sequence_arc_vectors_bipartite(B, tau_map, inst["A_verts"], inst["B_verts"])
        Q_A_rows = []
        Q_B_arcs = []
        for i_b, j_b, u, vec in B_arcs:
            items = tuple(sorted(vec.items()))
            if items in H_vec_set:
                if u in A_set:
                    row = [0] * len(all_edges)
                    for e, val in items:
                        row[edge_to_col[e]] = val
                    Q_A_rows.append(row)
                else:
                    Q_B_arcs.append((P[i_b], P[j_b], u, items))

        M_A = sum(1 for v in B if v in A_set)
        M_B = sum(1 for v in B if v in B_set)
        rk_A = exact_rank_int_matrix(Q_A_rows)
        # Verify Lemma 4.4: D * rk_A <= r * M_B
        assert D * rk_A <= r * M_B, f"Lemma 4.4 violated on subseq {s_id}: {D}*{rk_A} > {r}*{M_B}"

        # Verify Lemma 4.5 on maximal distinct-vertex subset Q'_B
        seen_w = set()
        Q_B_basis = []
        for eL, eR, u, items in Q_B_arcs:
            if u not in seen_w:
                seen_w.add(u)
                Q_B_basis.append((eL, eR, u))
        if Q_B_basis:
            assert M_A >= len(inst["A_verts"])
            endpoints = sorted([e for (eL, eR, _) in Q_B_basis for e in (eL, eR)])
            assert len(endpoints) == 2 * len(Q_B_basis)
            # Group into maximal runs of constant class b(e) % Nr
            runs = []
            for e in endpoints:
                blk = e // (r + D)
                cls = blk % Nr
                if not runs or runs[-1][0] != cls:
                    runs.append([cls, [e], {blk}])
                else:
                    runs[-1][1].append(e)
                    runs[-1][2].add(blk)
            # Check telescoping span inequality sum(s_m - 1)*Nr <= T_full
            span_sum = sum((len(run[2]) - 1) * Nr for run in runs)
            assert span_sum <= T_full
            # Extract single-block runs and verify move bounds + encoding injectivity
            s_runs = [(run[0], run[1][0], next(iter(run[2]))) for run in runs if len(run[2]) == 1]
            L1 = len(s_runs)
            if L1 >= 2:
                half_N1 = N1 // 2
                short_sum = 0
                long_cnt = 0
                # Encode (b1, dt_list, long_dict, short_list) and verify exact reconstruction!
                b_list = [blk for (_, _, blk) in s_runs]
                dt_list = []
                long_dict = {}
                short_list = []
                for idx_p in range(L1 - 1):
                    c1, e1, blk1 = s_runs[idx_p]
                    c2, e2, blk2 = s_runs[idx_p + 1]
                    assert blk1 < blk2
                    mu_p = sum(1 for t in P if e1 < t < e2 and inst["H"][t] in A_set)
                    d_raw = (c2 - c1) % Nr
                    delta = min(d_raw, Nr - d_raw)
                    assert mu_p >= r
                    if delta <= half_N1:
                        assert mu_p >= r * delta
                        short_sum += delta
                        # Signed step
                        if delta == 0:
                            s_step = 0
                        elif (c1 + delta) % Nr == c2:
                            s_step = delta
                        else:
                            assert (c1 - delta) % Nr == c2
                            s_step = -delta
                        short_list.append(s_step)
                    else:
                        assert mu_p >= delta and mu_p > half_N1
                        long_cnt += 1
                        long_dict[idx_p] = c2
                        short_list.append(0)
                    dt_list.append((blk2 // Nr) - (blk1 // Nr))
                assert M_A >= (L1 - 1) * r
                assert short_sum * r <= M_A
                assert long_cnt * half_N1 <= M_A
                # Reconstruct b_list purely from (b_list[0], dt_list, long_dict, short_list)
                rec = [b_list[0]]
                for idx_p in range(L1 - 1):
                    prev_b = rec[-1]
                    prev_t = prev_b // Nr
                    prev_c = prev_b % Nr
                    next_t = prev_t + dt_list[idx_p]
                    if idx_p in long_dict:
                        next_c = long_dict[idx_p]
                    else:
                        next_c = (prev_c + short_list[idx_p]) % Nr
                    rec.append(next_t * Nr + next_c)
                assert rec == b_list, "Encoding injectivity failed!"

    # Verify Remark 4.1: Reordered non-subsequence B' achieves exact rank |B_lay| and exact Vector-Preservation!
    # Use N1=2, r=2, m1=2, D=3 so |B_lay| = 6 * (4 + 12 + 36) = 312, 2*r*Nr = 24, ratio = 312 / 648 > 45/100!
    inst_rem = build_octopus_instance(2, 2, 2, 3, 4000, seed=999)
    Nr_r = inst_rem["Nr"]
    N_r_list = inst_rem["N"]
    gamma_A_r = [1] * len(inst_rem["A_verts"])
    chi0 = compute_chi_exact(N_r_list, 0, gamma_A_r)

    # Build tau' on S(B')
    tau_prime = {}
    for idx_a, u in enumerate(inst_rem["A_verts"]):
        tau_prime[u] = chi0[idx_a]
    for k in range(inst_rem["D"]):
        for c in range(Nr_r):
            b0, b1 = inst_rem["W_buckets"][k][c]
            for w in b0:
                tau_prime[w] = 1
            for w in b1:
                tau_prime[w] = -1

    # Build reordered sequence B' of length 2*|B_lay| + 2*r*Nr_r
    B_prime = []
    for _half_cycle in range(2):
        for c in range(Nr_r):
            for k in range(inst_rem["D"]):
                b0, b1 = inst_rem["W_buckets"][k][c]
                B_prime.extend(b0)
                B_prime.extend(b1)
            # A-part of block B_{c+1}
            b_next = c + 1
            for j in range(inst_rem["r"]):
                B_prime.append(inst_rem["V_layers"][j][b_next % N_r_list[j]])

    assert len(B_prime) == 2 * len(inst_rem["B_verts"]) + 2 * inst_rem["r"] * Nr_r
    Bp_arcs = compute_sequence_arc_vectors_bipartite(
        B_prime, tau_prime, inst_rem["A_verts"], inst_rem["B_verts"]
    )
    # Build expected H-arc vector lookup for B_verts
    chis_r = [compute_chi_exact(N_r_list, c, gamma_A_r) for c in range(Nr_r)]
    expected_w_vec = {}
    for k in range(inst_rem["D"]):
        for c in range(Nr_r):
            b0, b1 = inst_rem["W_buckets"][k][c]
            for w in b0:
                expected_w_vec[w] = {(a_v, w): 2 * chis_r[c][idx_a] for idx_a, a_v in enumerate(inst_rem["A_verts"])}
            for w in b1:
                expected_w_vec[w] = {(a_v, w): -2 * chis_r[c][idx_a] for idx_a, a_v in enumerate(inst_rem["A_verts"])}

    Q_prime = [arc for arc in Bp_arcs if arc[2] in expected_w_vec]
    assert len(Q_prime) == len(inst_rem["B_verts"])
    for _, _, w, vec in Q_prime:
        assert vec == expected_w_vec[w]
    # Because supports {w} x A are pairwise disjoint across distinct w in B_verts and all nonzero,
    # rank is exactly |B_verts|; cross-check on a subset with exact Gaussian elimination!
    sub_Q = Q_prime[:20]
    sub_edges = sorted({e for _, _, _, v in sub_Q for e in v})
    sub_e2c = {e: i for i, e in enumerate(sub_edges)}
    sub_mat = []
    for _, _, _, v in sub_Q:
        row = [0] * len(sub_edges)
        for e, val in v.items():
            row[sub_e2c[e]] = val
        sub_mat.append(row)
    assert exact_rank_int_matrix(sub_mat) == len(sub_Q)
    # Check ratio exceeds 45/100 (approaching 1/2)
    assert 100 * len(Q_prime) > 45 * len(B_prime)

    print(
        f"[Suite 3 PASS] Lemmas 4.4, 4.5 (incl. injective encoding) & Remark 4.1 "
        f"(reordered ratio {len(Q_prime)}/{len(B_prime)}) verified exactly."
    )


def suite_4_exact_domination_and_moment_identity():
    """Suite 4: Exhaustive exact-Fraction check of Lemma 4.6 conditional domination & moment bound,
    plus exact floor-sum algebraic identity."""
    for mk in (4, 5):
        qk = 2 * mk
        p_bound = Fraction(4 * 2, qk)
        for lam in (1, 2, 3):
            e_theta = 3 ** lam
            exact_mgf = Fraction(mk - 1, mk) * 1 + Fraction(1, mk) * e_theta
            upper_mgf = (1 + p_bound * (e_theta - 1)) ** 2
            assert exact_mgf <= upper_mgf

    # Exhaustive check for ell_c = 3, mk = 6 (qk = 12 = 4*ell_c):
    # (i) 2 ticks in epoch 0 (same parity), 1 tick in epoch 1 (opposite parity -> same half-bucket)
    # (ii) 1 tick in epoch 0 (even), 1 tick in epoch 1 (odd), 1 tick in epoch 2 (even)
    mk = 6
    qk = 12
    ell_c = 3
    p_bound = Fraction(4 * ell_c, qk)
    hist_i = {0: 0, 1: 0}
    total_i = 0
    for a in range(mk):
        for b in range(mk):
            if a == b:
                continue
            for c in range(mk):
                fk = 1 if (c == a or c == b) else 0
                hist_i[fk] += 1
                total_i += 1
    hist_ii = {0: 0, 1: 0}
    total_ii = 0
    for a, b, c in itertools.product(range(mk), repeat=3):
        seen = {}
        for x in (a, b, c):
            seen[x] = seen.get(x, 0) + 1
        fk = sum(1 for cnt in seen.values() if cnt >= 2)
        hist_ii[fk] += 1
        total_ii += 1
    # (iii) ell_c = 3, mk = 7 (qk = 14 > 12, p_bound = 12/14 = 6/7 < 1)
    mk7 = 7
    qk7 = 14
    p_bound7 = Fraction(4 * 3, qk7)
    hist_iii = {0: 0, 1: 0}
    total_iii = 0
    for a, b, c in itertools.product(range(mk7), repeat=3):
        seen = {}
        for x in (a, b, c):
            seen[x] = seen.get(x, 0) + 1
        fk = sum(1 for cnt in seen.values() if cnt >= 2)
        hist_iii[fk] += 1
        total_iii += 1

    for lam in (1, 2, 3):
        e_theta = 3 ** lam
        mgf_i = sum(Fraction(cnt, total_i) * (e_theta ** fk) for fk, cnt in hist_i.items())
        mgf_ii = sum(Fraction(cnt, total_ii) * (e_theta ** fk) for fk, cnt in hist_ii.items())
        ub = (1 + p_bound * (e_theta - 1)) ** ell_c
        assert mgf_i <= ub and mgf_ii <= ub
        mgf_iii = sum(Fraction(cnt, total_iii) * (e_theta ** fk) for fk, cnt in hist_iii.items())
        ub7 = (1 + p_bound7 * (e_theta - 1)) ** ell_c
        assert mgf_iii <= ub7

    # Part B: Verify exact floor-sum algebraic identity across rational Lambda = J + eta
    for J in range(1, 25):
        for num in range(10):
            eta = Fraction(num, 10)
            lam = Fraction(J, 1) + eta
            lhs = sum(lam - j for j in range(J + 1))
            rhs = (lam * lam + lam + eta * (1 - eta)) * Fraction(1, 2)
            assert lhs == rhs
            assert lhs <= (lam * lam + lam) * Fraction(1, 2) + Fraction(1, 8)

    print("[Suite 4 PASS] Lemma 4.6 exact permutation MGF domination and floor-sum identity verified with Fractions.")


def suite_5_exact_constants_and_thresholds():
    """Suite 5: Pure-Fraction verification of all elementary log bounds, Lemma 4.6 exponent margins,
    Lemma 4.1 base cases & inductive steps for all K >= 40, and direct checks for K in [40, 200]."""
    # 1. Exact rational series bounds for ln(2) < 7/10 and 109/100 < ln(3) < 110/100
    ln2_series_hi = 2 * (Fraction(1, 3) + Fraction(1, 81) + Fraction(1, 1215) * Fraction(9, 8))
    assert ln2_series_hi == Fraction(1123, 1620)
    assert ln2_series_hi < Fraction(7, 10)

    ln3_series_lo = 2 * (Fraction(1, 2) + Fraction(1, 24) + Fraction(1, 160))
    assert ln3_series_lo == Fraction(263, 240)
    assert ln3_series_lo > Fraction(109, 100)

    ln3_series_hi = 2 * (Fraction(1, 2) + Fraction(1, 24) + Fraction(1, 160) + Fraction(1, 896) * Fraction(4, 3))
    assert ln3_series_hi == Fraction(923, 840)
    assert ln3_series_hi < Fraction(110, 100)

    # e > sum_{j=0}^5 1/j! = 163/60 > 271/100 -> e^7 > 625 and e^2 > 5
    e_partial = sum(Fraction(1, math.factorial(j)) for j in range(6))
    e_lo = Fraction(271, 100)
    assert e_partial == Fraction(163, 60) and e_partial > e_lo
    assert e_lo ** 7 > 625
    assert e_lo ** 2 > 5

    # 2. Exact Markov and Count exponent bounds in Lemma 4.6 (for all s >= 1)
    ln2_hi = Fraction(7, 10)
    ln3_lo = Fraction(109, 100)
    ln3_hi = Fraction(110, 100)
    M_coeff_lo = 50 * ln3_lo - 6 * ln3_hi - 11 * ln2_hi - Fraction(3, 2)
    C_coeff_hi = 4 * ln2_hi + Fraction(101, 100)
    assert M_coeff_lo == Fraction(387, 10) and M_coeff_lo > 38
    assert C_coeff_hi == Fraction(381, 100) and C_coeff_hi < 4
    assert M_coeff_lo - C_coeff_hi > 34

    # 3. Exact integer verification of ALL inductive step inequalities in Lemma 4.1 (for all K >= 40)
    assert 111 ** 10 < 3 * (100 ** 10)
    assert Fraction(111, 100) > Fraction(41, 40)
    assert 139 ** 10 < (3 ** 3) * (100 ** 10)
    assert Fraction(139, 100) > Fraction(41, 40)
    assert 3 ** 8 < 6 ** 5
    assert 30 * 30 * 3 < 12 * 12 * 20
    assert 124 ** 5 < 3 * (100 ** 5)
    assert Fraction(124, 100) ** 2 > Fraction(41, 40)
    assert (3 ** 8) ** 2 > 72 * 72 * 40
    assert 155 ** 5 < 9 * (100 ** 5)
    assert Fraction(155, 100) > Fraction(41, 40) ** 2
    assert 3 ** 16 > 900 * 40 * 40
    assert Fraction(5, 164) > Fraction(1, 36)
    assert 3 ** 100 < 2 ** 159
    assert 198 * 198 * 159 < 250 * 250 * 100

    # 4. Direct verification of ALL 7 inequalities of Lemma 4.1 for EVERY K in [40, 200]
    for K in range(40, 201):
        n_min = 3 ** K
        n_max = 3 ** (K + 1) - 1
        D = (3 * K) // 20
        r = math.isqrt(D)
        kA = (3 * K) // 5
        assert D >= 6 and r >= 2 and kA >= 24

        N1 = 3 ** (kA - r + 1)
        Nr = 3 ** kA
        qD = 2 * (3 ** (2 * D - 1))

        assert 5 * (kA - r + 1) > 2 * K
        assert N1 > 4 * r

        size_A = N1 * (3 ** r - 1) // 2
        size_B = Nr * (3 ** D) * (3 ** D - 1)
        assert size_A + size_B < n_min

        T_min = (5 * n_min) // (r + D)
        tau_min = T_min // Nr
        assert tau_min >= 4 * qD and tau_min > K

        assert 10 * n_max * r <= Nr * Nr

        ln_5n2_hi = Fraction(2, 1) + 2 * (K + 1) * ln3_hi
        assert Fraction(100 * r, 1) * ln_5n2_hi <= Fraction(N1 // 2, 1)

        ln_625n4_hi = Fraction(7, 1) + 4 * (K + 1) * ln3_hi
        assert ln_625n4_hi < Fraction(34 * tau_min, 1)

        assert 36 * r * r > K + 1

    print("[Suite 5 PASS] All exact rational constants, induction steps, and Lemma 4.1 inequalities (K=40..200) verified.")


def suite_6_ast_purity_check():
    """Suite 6: Verify this script uses pure stdlib and zero float/complex/ast.Div/.random()/negative Pow."""
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    allowed_imports = {"ast", "fractions", "itertools", "math", "pathlib", "random"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, f"Disallowed import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            assert node.module in allowed_imports, f"Disallowed from-import: {node.module}"
        elif isinstance(node, ast.Constant):
            assert not isinstance(node.value, (float, complex)), f"Float/complex literal: {node.value}"
        elif isinstance(node, ast.Div):
            raise AssertionError("Disallowed ast.Div ('/') found in verify.py")
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            if isinstance(node.right, ast.UnaryOp) and isinstance(node.right.op, ast.USub):
                raise AssertionError("Disallowed negative ast.Pow found")
            if isinstance(node.right, ast.Constant) and isinstance(node.right.value, int) and node.right.value < 0:
                raise AssertionError("Disallowed negative ast.Pow constant found")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in {"float", "complex", "eval", "exec", "compile", "__import__"}:
                raise AssertionError(f"Disallowed call: {node.func.id}")
            if isinstance(node.func, ast.Attribute) and node.func.attr == "random":
                raise AssertionError("Disallowed float-returning .random() call found")
            if isinstance(node.func, ast.Name) and node.func.id == "pow" and len(node.args) >= 2:
                exp_arg = node.args[1]
                if isinstance(exp_arg, ast.UnaryOp) and isinstance(exp_arg.op, ast.USub):
                    raise AssertionError("Disallowed negative pow() found")
    print("[Suite 6 PASS] Pure-stdlib AST audit passed (zero float, complex, ast.Div, .random(), negative Pow).")


def main():
    suite_1_chi_and_projective_distance()
    suite_2_arc_vectors_and_partial_blocks()
    suite_3_subsequence_bounds_encoding_and_remark()
    suite_4_exact_domination_and_moment_identity()
    suite_5_exact_constants_and_thresholds()
    suite_6_ast_purity_check()
    print("ALL 6 VERIFICATION SUITES PASSED: PASS")


if __name__ == "__main__":
    main()
