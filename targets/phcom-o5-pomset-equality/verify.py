#!/usr/bin/env python3
"""
Exact-arithmetic verification for targets/phcom-o5-pomset-equality/PROOF.md:
POMSET LANGUAGE EQUALITY (PLE) is Pi_2^p-complete.

Runs cleanly under:
  .venv/bin/python -B -W error -u targets/phcom-o5-pomset-equality/verify.py
"""

from itertools import permutations, product


def normalize_cnf(num_w, num_y, raw_clauses):
    """
    Normalize a forall-exists-3CNF formula:
    - deduplicate literals within each clause,
    - discard tautological clauses (containing a variable both positively and negatively),
    - return (status, clauses) where status in ('NORMAL', 'TRIVIAL_TRUE', 'TRIVIAL_FALSE').
    Each literal is (kind, idx, sign) with kind in ('w', 'y'), sign in (+1, -1).
    """
    clean = []
    for cl in raw_clauses:
        seen = {}
        taut = False
        for kind, idx, sign in cl:
            assert kind in ("w", "y") and sign in (+1, -1)
            if kind == "w":
                assert 0 <= idx < num_w
            else:
                assert 0 <= idx < num_y
            key = (kind, idx)
            if key in seen:
                if seen[key] != sign:
                    taut = True
                    break
            else:
                seen[key] = sign
        if taut:
            continue
        if not seen:
            return "TRIVIAL_FALSE", []
        clean.append(tuple(sorted((k, i, s) for (k, i), s in seen.items())))
    if not clean:
        return "TRIVIAL_TRUE", []
    return "NORMAL", clean


def eval_pi2_cnf(num_w, num_y, raw_clauses):
    """Exact truth evaluation of forall w in {+1,-1}^m exists y in {+1,-1}^n Phi(w, y)."""
    for w_assign in product((-1, +1), repeat=num_w):
        found_y = False
        for y_assign in product((-1, +1), repeat=num_y):
            all_sat = True
            for cl in raw_clauses:
                cl_sat = False
                for kind, idx, sign in cl:
                    val = w_assign[idx] if kind == "w" else y_assign[idx]
                    if val == sign:
                        cl_sat = True
                        break
                if not cl_sat:
                    all_sat = False
                    break
            if all_sat:
                found_y = True
                break
        if not found_y:
            return False, w_assign
    return True, None


def clause_families(w_lits, y_lits, var_to_idx):
    """
    Closed-form construction from PROOF.md for a single non-tautological clause
    with distinct variables:
      w_lits: list of (i, sign) where sign in (+1, -1) is the satisfying sign.
      y_lits: list of (j, sign) where sign in (+1, -1) is the satisfying sign.
    Returns (F_P, F_Q, B_ell, G_ell).
    """
    p = len(w_lits)
    q = len(y_lits)
    assert p + q >= 1

    B_w = frozenset(var_to_idx[("w", i, -s)] for (i, s) in w_lits)
    G_w = [var_to_idx[("w", i, s)] for (i, s) in w_lits]
    B_y = frozenset(var_to_idx[("y", j, -s)] for (j, s) in y_lits)
    G_y = [var_to_idx[("y", j, s)] for (j, s) in y_lits]

    B_ell = B_w | B_y
    G_list = G_w + G_y
    G_ell = frozenset(G_list)

    y_choices = []
    for (j, _) in y_lits:
        vp = var_to_idx[("y", j, +1)]
        vm = var_to_idx[("y", j, -1)]
        y_choices.append((frozenset((vp,)), frozenset((vm,)), frozenset((vp, vm))))

    F_P = set()
    for w_bits in product((0, 1), repeat=p):
        U_w = B_w | frozenset(G_w[r] for r, b in enumerate(w_bits) if b == 1)
        w_par = sum(w_bits)
        for y_sel in product(*y_choices):
            y_par = sum(1 for S_r in y_sel if len(S_r) == 2)
            if (w_par + y_par) % 2 == 0:
                U = U_w
                for S_r in y_sel:
                    U = U | S_r
                F_P.add(U)

    E_ell = set()
    O_ell = set()
    for bits in product((0, 1), repeat=len(G_list)):
        T = frozenset(G_list[r] for r, b in enumerate(bits) if b == 1)
        U = B_ell | T
        if sum(bits) % 2 == 0:
            E_ell.add(U)
        else:
            O_ell.add(U)

    assert E_ell.issubset(F_P), "E_ell must be a subset of F_P"
    assert O_ell.isdisjoint(F_P), "O_ell must be disjoint from F_P"
    assert len(E_ell) == len(O_ell) == (1 << (p + q - 1))

    F_Q = (F_P - E_ell) | O_ell
    assert len(F_P) == len(F_Q)

    expected_size = ((1 << (p - 1)) * (3 ** q)) if p >= 1 else ((3 ** q + 1) // 2)
    assert len(F_P) == expected_size

    sort_key = lambda fs: (len(fs), tuple(sorted(fs)))
    return sorted(F_P, key=sort_key), sorted(F_Q, key=sort_key), B_ell, G_ell


def reduce_pi2_to_ple(num_w, num_y, raw_clauses):
    """
    Polynomial-time many-one reduction from forall-exists-3CNF to PLE.
    Returns (labels, preds_P, preds_Q, meta) representing two height-2 POMSETs
    on the exact same vertex set {0, ..., N-1} and label function labels.
    """
    status, clauses = normalize_cnf(num_w, num_y, raw_clauses)
    if status == "TRIVIAL_TRUE":
        return ["a"], [[]], [[]], {"status": status, "n_var": 0, "clauses": []}
    if status == "TRIVIAL_FALSE":
        return ["a", "b"], [[], []], [[], [0]], {"status": status, "n_var": 0, "clauses": []}

    var_to_idx = {}
    labels = []
    for i in range(num_w):
        for s in (+1, -1):
            var_to_idx[("w", i, s)] = len(labels)
            labels.append(f"w_{i}_{'T' if s == +1 else 'F'}")
    for j in range(num_y):
        for s in (+1, -1):
            var_to_idx[("y", j, s)] = len(labels)
            labels.append(f"y_{j}")

    n_var = len(labels)
    preds_P = [[] for _ in range(n_var)]
    preds_Q = [[] for _ in range(n_var)]

    clause_sizes = []
    for ell, cl in enumerate(clauses):
        w_lits = [(idx, s) for (kind, idx, s) in cl if kind == "w"]
        y_lits = [(idx, s) for (kind, idx, s) in cl if kind == "y"]
        F_P, F_Q, _, _ = clause_families(w_lits, y_lits, var_to_idx)
        clause_sizes.append(len(F_P))
        for U_p, U_q in zip(F_P, F_Q):
            labels.append(f"c_{ell}")
            preds_P.append(sorted(U_p))
            preds_Q.append(sorted(U_q))

    meta = {
        "status": status,
        "n_var": n_var,
        "num_w": num_w,
        "num_y": num_y,
        "var_to_idx": var_to_idx,
        "clauses": clauses,
        "clause_sizes": clause_sizes,
    }
    return labels, preds_P, preds_Q, meta


def verify_dag_height_2(preds, n_var):
    """Verify (V, E) is a height-2 bipartite DAG with all arcs from bottom to top."""
    for v in range(n_var):
        assert preds[v] == [], f"Variable vertex {v} must have in-degree 0"
    for v in range(n_var, len(preds)):
        for u in preds[v]:
            assert 0 <= u < n_var, f"Arc ({u}, {v}) must originate in bottom layer"


def enumerate_language_bruteforce(labels, preds):
    """
    Exact brute-force enumeration of L(P) directly from FKL93 Definition 2.2:
    all strings obtained by reading vertex labels along linear extensions of (V, E).
    """
    n = len(labels)
    pred_mask = [0] * n
    for v, ps in enumerate(preds):
        m = 0
        for u in ps:
            m |= (1 << u)
        pred_mask[v] = m

    memo = {}

    def dfs(used):
        if used in memo:
            return memo[used]
        if used == (1 << n) - 1:
            res = frozenset({()})
            memo[used] = res
            return res
        words = set()
        for v in range(n):
            if not (used & (1 << v)) and (pred_mask[v] & ~used) == 0:
                lbl = labels[v]
                for suf in dfs(used | (1 << v)):
                    words.add((lbl,) + suf)
        res = frozenset(words)
        memo[used] = res
        return res

    return dfs(0)


def check_valid_linear_extension(order, labels, preds, target_word):
    """Directly verify that `order` is a linear extension of (V, E) spelling `target_word`."""
    n = len(labels)
    assert len(order) == n and len(set(order)) == n
    pos = {v: idx for idx, v in enumerate(order)}
    for v, ps in enumerate(preds):
        for u in ps:
            assert pos[u] < pos[v], f"Arc ({u}, {v}) violated in order"
    word = tuple(labels[v] for v in order)
    assert word == target_word, "Word mismatch"


def build_false_witness(labels, preds_P, meta, w_star):
    """
    Construct the explicit witness word x* and its valid linear extension pi* in P
    from the proof of Claim 3 (Phi FALSE => x* in L(P) \\ L(Q)).
    """
    num_w = meta["num_w"]
    num_y = meta["num_y"]
    var_to_idx = meta["var_to_idx"]
    clauses = meta["clauses"]
    n_var = meta["n_var"]

    phase1 = [var_to_idx[("w", i, w_star[i])] for i in range(num_w)]
    phase1 += [var_to_idx[("y", j, +1)] for j in range(num_y)]
    S1 = set(phase1)

    by_clause = [[] for _ in range(len(clauses))]
    for v in range(n_var, len(labels)):
        ell = int(labels[v].split("_")[1])
        by_clause[ell].append(v)

    phase2 = []
    phase4 = []
    for ell, cl in enumerate(clauses):
        w_lits = [(idx, s) for (kind, idx, s) in cl if kind == "w"]
        d_ell = 1 if all(w_star[idx] == -s for (idx, s) in w_lits) else 0
        unlocked = [v for v in by_clause[ell] if set(preds_P[v]).issubset(S1)]
        assert len(unlocked) == d_ell, f"Expected {d_ell} unlocked in P, got {len(unlocked)}"
        phase2.extend(unlocked)
        unlocked_set = set(unlocked)
        phase4.extend([v for v in by_clause[ell] if v not in unlocked_set])

    phase3 = [var_to_idx[("w", i, -w_star[i])] for i in range(num_w)]
    phase3 += [var_to_idx[("y", j, -1)] for j in range(num_y)]

    pi_star = phase1 + phase2 + phase3 + phase4
    x_star = tuple(labels[v] for v in pi_star)
    check_valid_linear_extension(pi_star, labels, preds_P, x_star)
    return x_star, pi_star


def lemma1_greedy_realize(word, labels, preds, n_var, var_order):
    """
    Constructive proof of Lemma 1 (<=): given a variable ordering `var_order` matching
    the bottom-layer subsequence of `word`, greedily assign top-layer vertices and return
    a valid linear extension, or None if the count condition fails.
    """
    N = len(word)
    assert len(var_order) == n_var
    bot_label_set = set(labels[:n_var])

    i_pos = [idx for idx, ch in enumerate(word) if ch in bot_label_set]
    if len(i_pos) != n_var:
        return None
    for t, v in enumerate(var_order):
        if labels[v] != word[i_pos[t]]:
            return None

    var_step = {v: t + 1 for t, v in enumerate(var_order)}
    by_lbl = {}
    for v in range(n_var, len(labels)):
        lbl = labels[v]
        unlock = max((var_step[u] for u in preds[v]), default=0)
        by_lbl.setdefault(lbl, []).append((unlock, v))
    for lbl in by_lbl:
        by_lbl[lbl].sort()

    assigned = [None] * N
    for t, v in enumerate(var_order):
        assigned[i_pos[t]] = v

    bot_before = [0] * N
    cnt = 0
    for idx in range(N):
        bot_before[idx] = cnt
        if assigned[idx] is not None:
            cnt += 1

    ptr = {lbl: 0 for lbl in by_lbl}
    for idx, ch in enumerate(word):
        if assigned[idx] is not None:
            continue
        k = ptr[ch]
        unlock, v = by_lbl[ch][k]
        if unlock > bot_before[idx]:
            return None
        assigned[idx] = v
        ptr[ch] = k + 1

    check_valid_linear_extension(assigned, labels, preds, word)
    return assigned


def test_part1_pointwise_and_symmetry():
    """
    Part 1: Exhaustively verify Lemmas 2 & 3 (orbit invariance, exact counts,
    and exact pointwise Mobius identity f_P(S) - f_Q(S) = 1_{S == B_ell})
    across ALL 9 clause signatures (p, q) with 1 <= p + q <= 3 and ALL sign patterns,
    plus (p, q) = (1, 3) (Normalized B_2, 27 vertices).
    """
    signatures = [
        (1, 0), (0, 1),
        (2, 0), (1, 1), (0, 2),
        (3, 0), (2, 1), (1, 2), (0, 3),
        (1, 3),
    ]
    total_subsets_checked = 0
    for p, q in signatures:
        var_to_idx = {}
        idx = 0
        for i in range(p):
            for s in (+1, -1):
                var_to_idx[("w", i, s)] = idx
                idx += 1
        for j in range(q):
            for s in (+1, -1):
                var_to_idx[("y", j, s)] = idx
                idx += 1
        n_v = idx

        for w_signs in product((-1, +1), repeat=p):
            for y_signs in product((-1, +1), repeat=q):
                w_lits = [(i, w_signs[i]) for i in range(p)]
                y_lits = [(j, y_signs[j]) for j in range(q)]
                F_P, F_Q, B_ell, _ = clause_families(w_lits, y_lits, var_to_idx)

                if p + q <= 3:
                    assert len(F_P) <= 14
                    assert sum(len(U) for U in F_P) <= 54
                    assert sum(len(U) for U in F_Q) <= 54
                    assert max(len(U) for U in F_P) <= 6
                    assert max(len(U) for U in F_Q) <= 6
                if p + q >= 2:
                    assert sum(len(U) for U in F_P) == sum(len(U) for U in F_Q)

                F_P_set = set(F_P)
                for flips in product((0, 1), repeat=q):
                    swap = {}
                    for j, fl in enumerate(flips):
                        if fl:
                            u = var_to_idx[("y", j, +1)]
                            v = var_to_idx[("y", j, -1)]
                            swap[u] = v
                            swap[v] = u
                    flipped = {frozenset(swap.get(x, x) for x in U) for U in F_P_set}
                    assert flipped == F_P_set, "F_P failed Gamma_ell invariance"

                P_masks = []
                for U in F_P:
                    m = 0
                    for u in U:
                        m |= (1 << u)
                    P_masks.append(m)
                Q_masks = []
                for U in F_Q:
                    m = 0
                    for u in U:
                        m |= (1 << u)
                    Q_masks.append(m)
                B_mask = 0
                for u in B_ell:
                    B_mask |= (1 << u)

                for S_mask in range(1 << n_v):
                    fP = sum(1 for pm in P_masks if (pm & ~S_mask) == 0)
                    fQ = sum(1 for qm in Q_masks if (qm & ~S_mask) == 0)
                    expected_diff = 1 if S_mask == B_mask else 0
                    assert fP - fQ == expected_diff, (
                        f"Mobius mismatch for (p={p},q={q}): S={S_mask}, fP={fP}, fQ={fQ}"
                    )
                    total_subsets_checked += 1

    print(f"PART 1 PASS: All 10 clause signatures x all sign patterns verified "
          f"({total_subsets_checked} exact subset evaluations).")


def test_part2_full_word_enumeration():
    """
    Part 2: Literal brute-force enumeration of L(P) and L(Q) directly from FKL93 Def. 2.2
    (NOT assuming Lemma 1!), plus constructive verification of Claim 2 (greedy realization
    for every word in L(P) when Phi is TRUE) and Claim 3 (explicit witness x* in L(P) \\ L(Q)
    when Phi is FALSE).
    """
    small_cases = [
        ("trivial_tautology", True, 1, 1, [[("w", 0, +1), ("w", 0, -1)]]),
        ("trivial_empty_clause", False, 1, 1, [[]]),
        ("0w1y_SAT_single", True, 0, 1, [[("y", 0, +1)]]),
        ("0w1y_SAT_dup", True, 0, 1, [[("y", 0, +1), ("y", 0, +1)], [("y", 0, +1)]]),
        ("0w1y_UNSAT", False, 0, 1, [[("y", 0, +1)], [("y", 0, -1)]]),
        ("1w0y_FALSE_unit", False, 1, 0, [[("w", 0, +1)]]),
        ("2w0y_FALSE_pair", False, 2, 0, [[("w", 0, +1), ("w", 1, -1)]]),
        ("1w1y_TRUE_imp", True, 1, 1, [[("w", 0, -1), ("y", 0, +1)]]),
        ("1w1y_TRUE_iff", True, 1, 1, [[("w", 0, -1), ("y", 0, +1)], [("w", 0, +1), ("y", 0, -1)]]),
        ("1w1y_FALSE_contra", False, 1, 1, [[("w", 0, -1), ("y", 0, +1)], [("w", 0, -1), ("y", 0, -1)]]),
        ("1w1y_TRUE_with_unused", True, 2, 1, [[("w", 0, -1), ("y", 0, +1)]]),
        ("0w2y_TRUE_single_clause", True, 0, 2, [[("y", 0, +1), ("y", 1, -1)]]),
        ("1w1y_TRUE_3clauses", True, 1, 1, [
            [("w", 0, -1), ("y", 0, +1)],
            [("w", 0, +1), ("y", 0, -1)],
            [("y", 0, +1), ("y", 0, -1)],
        ]),
    ]

    for name, expected_truth, nw, ny, raw_cls in small_cases:
        truth, bad_w = eval_pi2_cnf(nw, ny, raw_cls)
        assert truth == expected_truth, f"{name}: formula truth {truth} != expected {expected_truth}"
        labels, preds_P, preds_Q, meta = reduce_pi2_to_ple(nw, ny, raw_cls)
        if meta["status"] == "NORMAL":
            verify_dag_height_2(preds_P, meta["n_var"])
            verify_dag_height_2(preds_Q, meta["n_var"])

        LP = enumerate_language_bruteforce(labels, preds_P)
        LQ = enumerate_language_bruteforce(labels, preds_Q)
        assert LQ.issubset(LP), f"{name}: L(Q) not subset of L(P)"
        assert (LP == LQ) == truth, f"{name}: L(P)==L(Q) is {LP == LQ}, expected {truth}"

        if meta["status"] == "NORMAL":
            if truth:
                var_to_idx = meta["var_to_idx"]
                n_var = meta["n_var"]
                for x in LP:
                    w_star = []
                    for i in range(nw):
                        pT = x.index(f"w_{i}_T")
                        pF = x.index(f"w_{i}_F")
                        w_star.append(+1 if pT < pF else -1)
                    y_star = None
                    for cand_y in product((-1, +1), repeat=ny):
                        if all(
                            any((w_star[idx] if k == "w" else cand_y[idx]) == s for (k, idx, s) in cl)
                            for cl in meta["clauses"]
                        ):
                            y_star = cand_y
                            break
                    assert y_star is not None
                    bot_set = set(labels[:n_var])
                    y_seen = [0] * ny
                    sigma_var = []
                    for ch in x:
                        if ch not in bot_set:
                            continue
                        if ch.startswith("w_"):
                            parts = ch.split("_")
                            i_v = int(parts[1])
                            s_v = +1 if parts[2] == "T" else -1
                            sigma_var.append(var_to_idx[("w", i_v, s_v)])
                        else:
                            j_v = int(ch.split("_")[1])
                            sign = y_star[j_v] if y_seen[j_v] == 0 else -y_star[j_v]
                            y_seen[j_v] += 1
                            sigma_var.append(var_to_idx[("y", j_v, sign)])
                    ext = lemma1_greedy_realize(x, labels, preds_Q, n_var, sigma_var)
                    assert ext is not None, f"{name}: constructive realization failed on {x}"
            else:
                x_star, _ = build_false_witness(labels, preds_P, meta, bad_w)
                assert x_star in LP, f"{name}: x* not in L(P)"
                assert x_star not in LQ, f"{name}: x* unexpectedly in L(Q)"

        print(f"  [full-word] {name:26s}: |V|={len(labels):2d}, |L(P)|={len(LP):5d}, "
              f"|L(Q)|={len(LQ):5d}, truth={str(truth):5s} PASS")

    print(f"PART 2 PASS: All {len(small_cases)} small instances verified by literal full-word enumeration.")


def verify_exact_all_var_perms(name, expected_truth, nw, ny, raw_cls):
    """
    Exhaustive check over ALL (2m + 2n)! variable-vertex permutations using precomputed
    exact f_P(mask) and f_Q(mask) tables (Lemma 1 exact equivalence), plus explicit
    witness verification for FALSE instances.
    """
    truth, bad_w = eval_pi2_cnf(nw, ny, raw_cls)
    assert truth == expected_truth, f"{name}: formula truth {truth} != expected {expected_truth}"
    labels, preds_P, preds_Q, meta = reduce_pi2_to_ple(nw, ny, raw_cls)
    assert meta["status"] == "NORMAL"
    n_var = meta["n_var"]
    num_c = len(meta["clauses"])
    verify_dag_height_2(preds_P, n_var)
    verify_dag_height_2(preds_Q, n_var)

    cP = [[] for _ in range(num_c)]
    cQ = [[] for _ in range(num_c)]
    for v in range(n_var, len(labels)):
        ell = int(labels[v].split("_")[1])
        mP = 0
        for u in preds_P[v]:
            mP |= (1 << u)
        mQ = 0
        for u in preds_Q[v]:
            mQ |= (1 << u)
        cP[ell].append(mP)
        cQ[ell].append(mQ)

    num_masks = 1 << n_var
    fP_tbl = [None] * num_masks
    fQ_tbl = [None] * num_masks
    for mask in range(num_masks):
        rP = tuple(sum(1 for pm in cP[ell] if (pm & ~mask) == 0) for ell in range(num_c))
        rQ = tuple(sum(1 for qm in cQ[ell] if (qm & ~mask) == 0) for ell in range(num_c))
        fP_tbl[mask] = rP
        fQ_tbl[mask] = rQ
        for a, b in zip(rQ, rP):
            assert a <= b, f"{name}: fQ > fP at mask {mask}"

    by_lbl_seq = {}
    for perm in permutations(range(n_var)):
        lbl_seq = tuple(labels[v] for v in perm)
        by_lbl_seq.setdefault(lbl_seq, []).append(perm)

    all_matched = True
    for lbl_seq, perms in by_lbl_seq.items():
        first_p_prof = []
        mask = 0
        for v in perms[0]:
            mask |= (1 << v)
            first_p_prof.append(fP_tbl[mask])
        first_p_prof = tuple(first_p_prof)

        matched_this_seq = False
        for perm in perms:
            mask = 0
            p_ok = True
            q_eq = True
            for step, v in enumerate(perm):
                mask |= (1 << v)
                if fP_tbl[mask] != first_p_prof[step]:
                    p_ok = False
                if fQ_tbl[mask] != first_p_prof[step]:
                    q_eq = False
            assert p_ok, f"{name}: P profile not y-symmetric on {lbl_seq}"
            if q_eq:
                matched_this_seq = True
        if not matched_this_seq:
            all_matched = False

    assert all_matched == truth, f"{name}: exhaustive var-perm result {all_matched} != truth {truth}"

    if not truth:
        x_star, _ = build_false_witness(labels, preds_P, meta, bad_w)
        var_to_idx = meta["var_to_idx"]
        for y_cand in product((-1, +1), repeat=ny):
            sigma_var = (
                [var_to_idx[("w", i, bad_w[i])] for i in range(nw)]
                + [var_to_idx[("y", j, y_cand[j])] for j in range(ny)]
                + [var_to_idx[("w", i, -bad_w[i])] for i in range(nw)]
                + [var_to_idx[("y", j, -y_cand[j])] for j in range(ny)]
            )
            assert lemma1_greedy_realize(x_star, labels, preds_Q, n_var, sigma_var) is None

    print(f"  [all-perms] {name:26s}: |V|={len(labels):3d}, |E_P|={sum(len(p) for p in preds_P):4d}, "
          f"lbl_seqs={len(by_lbl_seq):5d}, truth={str(truth):5s} PASS")


def test_part3_rich_pi2_3cnf_suite():
    """
    Part 3: Exhaustive variable-permutation verification over a rich suite of
    multi-variable forall-exists-3CNF (and Normalized B_2) instances, both TRUE and FALSE.
    """
    suite = [
        ("0w2y_TRUE_2sat", True, 0, 2, [
            [("y", 0, +1), ("y", 1, +1)],
            [("y", 0, -1), ("y", 1, +1)],
            [("y", 0, +1), ("y", 1, -1)],
        ]),
        ("0w2y_FALSE_2unsat", False, 0, 2, [
            [("y", 0, +1), ("y", 1, +1)],
            [("y", 0, -1), ("y", 1, +1)],
            [("y", 0, +1), ("y", 1, -1)],
            [("y", 0, -1), ("y", 1, -1)],
        ]),
        ("0w3y_TRUE_3sat", True, 0, 3, [
            [("y", 0, +1), ("y", 1, +1), ("y", 2, +1)],
            [("y", 0, -1), ("y", 1, -1), ("y", 2, -1)],
            [("y", 0, +1), ("y", 1, -1), ("y", 2, +1)],
            [("y", 0, -1), ("y", 1, +1), ("y", 2, -1)],
        ]),
        ("0w3y_FALSE_3unsat_all8", False, 0, 3, [
            [("y", 0, s0), ("y", 1, s1), ("y", 2, s2)]
            for s0 in (-1, +1) for s1 in (-1, +1) for s2 in (-1, +1)
        ]),
        ("3w0y_FALSE_pure_3w", False, 3, 0, [
            [("w", 0, +1), ("w", 1, -1), ("w", 2, +1)],
        ]),
        ("2w2y_TRUE_switch_breaker", True, 2, 2, [
            [("w", 0, +1), ("y", 0, -1)],
            [("w", 1, -1), ("y", 0, +1), ("y", 1, +1)],
        ]),
        ("2w2y_TRUE_xor_dep", True, 2, 2, [
            [("w", 0, -1), ("w", 1, -1), ("y", 0, +1)],
            [("w", 0, +1), ("w", 1, +1), ("y", 0, +1)],
            [("w", 0, -1), ("w", 1, +1), ("y", 0, -1)],
            [("w", 0, +1), ("w", 1, -1), ("y", 0, -1)],
            [("y", 0, -1), ("y", 1, +1)],
            [("y", 0, +1), ("y", 1, -1)],
        ]),
        ("2w2y_FALSE_single_bad_w", False, 2, 2, [
            [("w", 0, -1), ("w", 1, +1), ("y", 0, +1)],
            [("w", 0, -1), ("w", 1, +1), ("y", 1, +1)],
            [("w", 0, -1), ("y", 0, -1), ("y", 1, -1)],
            [("w", 1, +1), ("y", 0, +1), ("y", 1, -1)],
        ]),
        ("3w1y_TRUE_mixed_types", True, 3, 1, [
            [("w", 0, +1), ("w", 1, +1), ("y", 0, +1)],
            [("w", 0, -1), ("w", 2, +1), ("y", 0, -1)],
            [("w", 1, -1), ("w", 2, -1), ("y", 0, +1)],
        ]),
        ("3w1y_FALSE_mixed_types", False, 3, 1, [
            [("w", 0, +1), ("w", 1, +1), ("w", 2, +1)],
            [("w", 0, -1), ("y", 0, +1)],
        ]),
        ("1w3y_TRUE_normB2", True, 1, 3, [
            [("w", 0, -1), ("y", 0, +1), ("y", 1, +1), ("y", 2, +1)],
            [("w", 0, +1), ("y", 0, -1), ("y", 1, -1), ("y", 2, -1)],
            [("w", 0, -1), ("y", 0, -1), ("y", 1, +1), ("y", 2, -1)],
        ]),
        ("1w3y_FALSE_normB2", False, 1, 3, [
            [("w", 0, -1), ("y", 0, s0), ("y", 1, s1), ("y", 2, s2)]
            for s0 in (-1, +1) for s1 in (-1, +1) for s2 in (-1, +1)
        ]),
    ]

    for name, expected_truth, nw, ny, raw_cls in suite:
        verify_exact_all_var_perms(name, expected_truth, nw, ny, raw_cls)

    print(f"PART 3 PASS: All {len(suite)} multi-variable Pi_2-CNF instances verified exhaustively.")


def main():
    test_part1_pointwise_and_symmetry()
    test_part2_full_word_enumeration()
    test_part3_rich_pi2_3cnf_suite()
    print("PASS")


if __name__ == "__main__":
    main()
