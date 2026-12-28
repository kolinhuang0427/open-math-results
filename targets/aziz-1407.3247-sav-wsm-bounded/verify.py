"""Exact zero-float stdlib verifier for bounded-parameter WSM under SAV (arXiv:1407.3247v1)."""

import ast
import itertools


def gcd(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b:
        a, b = b, a % b
    return a


def lcm(a, b):
    if a == 0 or b == 0:
        return 0
    return (a // gcd(a, b)) * b


def lcm_seq(vals):
    res = 1
    for v in vals:
        if v > 0:
            res = lcm(res, v)
    return res


def rat_norm(num, den):
    assert den != 0
    if den < 0:
        num, den = -num, -den
    if num == 0:
        return (0, 1)
    g = gcd(num, den)
    return (num // g, den // g)


def rat_add(a, b):
    return rat_norm(a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def rat_sub(a, b):
    return rat_norm(a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def rat_cmp(a, b):
    lhs = a[0] * b[1]
    rhs = b[0] * a[1]
    if lhs < rhs:
        return -1
    if lhs > rhs:
        return 1
    return 0


def fact(n):
    res = 1
    for i in range(2, n + 1):
        res *= i
    return res


def sav_scores(cands, ballots):
    """Exact SAV scores as reduced (num, den) pairs; empty ballots contribute 0."""
    scores = {c: (0, 1) for c in cands}
    for b in ballots:
        sz = len(b)
        if sz == 0:
            continue
        inc = (1, sz)
        for c in b:
            scores[c] = rat_add(scores[c], inc)
    return scores


def committee_score(scores, comm):
    tot = (0, 1)
    for c in comm:
        tot = rat_add(tot, scores[c])
    return tot


def lex_better(c1, c2, rank):
    """True iff k-committee c1 beats c2 lexicographically (smaller rank index = higher priority)."""
    r1 = sorted(rank[x] for x in c1)
    r2 = sorted(rank[x] for x in c2)
    return r1 < r2


def is_winning_exact(cands, ballots, k, target_p, mode, order=None):
    """Direct definition check of WSM outcome (supports both |P|=k and |P|<k subset variant)."""
    p_set = set(target_p)
    if len(p_set) > k:
        return False
    scores = sav_scores(cands, ballots)
    all_comms = list(itertools.combinations(cands, k))
    best = None
    winners = []
    for w in all_comms:
        sc = committee_score(scores, w)
        if best is None:
            best = sc
            winners = [w]
        else:
            cmp = rat_cmp(sc, best)
            if cmp > 0:
                best = sc
                winners = [w]
            elif cmp == 0:
                winners.append(w)
    if mode == "opt":
        return any(p_set.issubset(w) for w in winners)
    if mode == "uniq":
        return all(p_set.issubset(w) for w in winners)
    if mode == "lex":
        assert order is not None
        rank = {c: i for i, c in enumerate(order)}
        best_w = winners[0]
        for w in winners[1:]:
            if lex_better(w, best_w, rank):
                best_w = w
        return p_set.issubset(best_w)
    raise ValueError(mode)


def reduce_to_thresholds(cands, honest_ballots, k, target_p, mode, order=None):
    """Compute (deltas, strict_flags, d_star) per Lemma 1 / Fact 1."""
    p_list = list(target_p)
    p_set = set(p_list)
    p = len(p_list)
    assert 1 <= p <= k < len(cands)
    s0 = sav_scores(cands, honest_ballots)
    outside = [c for c in cands if c not in p_set]
    if mode == "lex":
        assert order is not None
        rank = {c: i for i, c in enumerate(order)}
        # Sort descending by (s0(d), -rank[d]) using exact integer common denominator
        common = lcm_seq([s0[d][1] for d in outside])
        outside.sort(key=lambda d: (-(s0[d][0] * (common // s0[d][1])), rank[d]))
    else:
        common = lcm_seq([s0[d][1] for d in outside])
        outside.sort(key=lambda d: -(s0[d][0] * (common // s0[d][1])))
    d_star = outside[k - p]
    deltas = []
    stricts = []
    for c in p_list:
        deltas.append(rat_sub(s0[d_star], s0[c]))
        if mode == "opt":
            stricts.append(False)
        elif mode == "uniq":
            stricts.append(True)
        elif mode == "lex":
            stricts.append(rank[d_star] < rank[c])
        else:
            raise ValueError(mode)
    return deltas, stricts, d_star


def check_thresholds(target_p, manip_ballots, deltas, stricts):
    scores = {c: (0, 1) for c in target_p}
    for b in manip_ballots:
        if len(b) == 0:
            continue
        inc = (1, len(b))
        for c in b:
            if c in scores:
                scores[c] = rat_add(scores[c], inc)
    for c, d, st in zip(target_p, deltas, stricts):
        cmp = rat_cmp(scores[c], d)
        if st and cmp <= 0:
            return False
        if not st and cmp < 0:
            return False
    return True


def nondec_tuples(j, max_val, start=1):
    if j == 0:
        yield ()
        return
    for x in range(start, max_val + 1):
        for rest in nondec_tuples(j - 1, max_val, x):
            yield (x,) + rest


def subset_ok(mask, sizes, delta, strict):
    num = 0
    den = 1
    for r, m_r in enumerate(sizes):
        if (mask >> r) & 1:
            l = lcm(den, m_r)
            num = num * (l // den) + (l // m_r)
            den = l
    lhs = num * delta[1]
    rhs = delta[0] * den
    return lhs > rhs if strict else lhs >= rhs


def solve_dp_fixed_j(target_p, j, deltas, stricts):
    """Exact XP(j) dynamic program (Section 4), returning (feasible, witness_ballots)."""
    p = len(target_p)
    if j == 0:
        ok = all((0 > d[0]) if st else (0 >= d[0]) for d, st in zip(deltas, stricts))
        return ok, ([] if ok else None)

    num_masks = 1 << j
    for sizes in nondec_tuples(j, p):
        # Precompute allowed masks per candidate i
        allowed = []
        impossible = False
        for i in range(p):
            ms = [mask for mask in range(num_masks) if subset_ok(mask, sizes, deltas[i], stricts[i])]
            if not ms:
                impossible = True
                break
            allowed.append(ms)
        if impossible:
            continue

        # DP states: dicts mapping tuple u -> (prev_u, chosen_mask) for exact sparse/dense match
        layers = [{(0,) * j: None}]
        for i in range(p):
            cur = {}
            rem = p - 1 - i
            ms = allowed[i]
            for u in layers[-1]:
                for mask in ms:
                    nu = []
                    valid = True
                    for r in range(j):
                        val = u[r] + ((mask >> r) & 1)
                        if val > sizes[r] or val + rem < sizes[r]:
                            valid = False
                            break
                        nu.append(val)
                    if valid:
                        t_nu = tuple(nu)
                        if t_nu not in cur:
                            cur[t_nu] = (u, mask)
            layers.append(cur)
            if not cur:
                break

        goal = sizes
        if len(layers) == p + 1 and goal in layers[p]:
            # Backtrack witness
            masks = [0] * p
            state = goal
            for i in range(p - 1, -1, -1):
                prev_state, chosen = layers[i + 1][state]
                masks[i] = chosen
                state = prev_state
            ballots = []
            for r in range(j):
                b = tuple(target_p[i] for i in range(p) if (masks[i] >> r) & 1)
                assert len(b) == sizes[r]
                ballots.append(b)
            return True, ballots
    return False, None


def build_ilp_fixed_k(target_p, j, deltas, stricts):
    """Build exact integer ILP (subsets, A_rows, b_rows, L_rows) for fixed k (Section 3)."""
    p = len(target_p)
    subsets = []
    for r in range(1, p + 1):
        for sub in itertools.combinations(range(p), r):
            subsets.append(sub)
    lp = lcm_seq(range(1, p + 1))
    a_rows = []
    b_rows = []
    l_rows = []
    for i in range(p):
        p_i, q_i = deltas[i]
        l_i = lp * q_i
        row = [l_i // len(sub) if i in sub else 0 for sub in subsets]
        assert all(l_i % len(sub) == 0 for sub in subsets if i in sub)
        rhs = lp * p_i + (1 if stricts[i] else 0)
        a_rows.append(row)
        b_rows.append(rhs)
        l_rows.append(l_i)
    return subsets, a_rows, b_rows, l_rows


def solve_ilp_exact_small(target_p, j, subsets, a_rows, b_rows):
    """Exact integer feasibility checker over x in Z_{>=0}^d, sum x = j (for small d, j)."""
    d = len(subsets)
    p = len(a_rows)
    # Precompute max coefficient per row for simple admissible upper-bound pruning
    rem_max = [[0] * p for _ in range(d + 1)]
    for idx in range(d - 1, -1, -1):
        for i in range(p):
            c = a_rows[i][idx]
            nxt = rem_max[idx + 1][i]
            rem_max[idx][i] = c if c > nxt else nxt

    cur_x = [0] * d
    cur_lhs = [0] * p

    def dfs(idx, rem_j):
        for i in range(p):
            if cur_lhs[i] + rem_j * rem_max[idx][i] < b_rows[i]:
                return False
        if idx == d - 1:
            cur_x[idx] = rem_j
            for i in range(p):
                if cur_lhs[i] + rem_j * a_rows[i][idx] < b_rows[i]:
                    return False
            return True
        if rem_j == 0:
            cur_x[idx] = 0
            for i in range(idx + 1, d):
                cur_x[i] = 0
            return all(cur_lhs[i] >= b_rows[i] for i in range(p))
        for val in range(rem_j, -1, -1):
            cur_x[idx] = val
            for i in range(p):
                cur_lhs[i] += val * a_rows[i][idx]
            if dfs(idx + 1, rem_j - val):
                return True
            for i in range(p):
                cur_lhs[i] -= val * a_rows[i][idx]
        cur_x[idx] = 0
        return False

    if not dfs(0, j):
        return False, None
    ballots = []
    for sub, cnt in zip(subsets, cur_x):
        b = tuple(target_p[i] for i in sub)
        for _ in range(cnt):
            ballots.append(b)
    assert len(ballots) == j
    return True, ballots


def all_subsets(seq, allow_empty=True):
    start = 0 if allow_empty else 1
    out = []
    for r in range(start, len(seq) + 1):
        out.extend(itertools.combinations(seq, r))
    return out


def brute_force_wsm(cands, honest, k, j, target_p, mode, order, universe, allow_empty):
    opts = all_subsets(universe, allow_empty=allow_empty)
    for tup in itertools.combinations_with_replacement(opts, j):
        if is_winning_exact(cands, honest + list(tup), k, target_p, mode, order):
            return True, list(tup)
    return False, None


def suite1_bruteforce_equivalence():
    cases = [
        # (name, cands, honest, k, j, P, modes, order, check_full_C)
        (
            "av1_L649_nonidentical_yes",
            ("a", "b", "c", "d", "e", "f", "g"),
            [("a", "b"), ("d", "e", "f", "g"), ("d", "e", "f", "g"), ("d", "e", "f", "g")],
            3, 2, ("a", "b", "c"), ("opt", "uniq", "lex"),
            ("a", "b", "c", "d", "e", "f", "g"), False,
        ),
        (
            "av1_L649_revlex",
            ("a", "b", "c", "d", "e", "f", "g"),
            [("a", "b"), ("d", "e", "f", "g"), ("d", "e", "f", "g"), ("d", "e", "f", "g")],
            3, 2, ("a", "b", "c"), ("lex",),
            ("d", "e", "f", "g", "a", "b", "c"), False,
        ),
        (
            "small_full_C_ties",
            ("a", "b", "c", "d"),
            [("a", "d"), ("c",), ("b", "c")],
            2, 2, ("a", "b"), ("opt", "uniq", "lex"),
            ("d", "c", "a", "b"), True,
        ),
        (
            "small_full_C_j1_subset",
            ("a", "b", "c", "d", "e"),
            [("c",), ("d", "e"), ("a", "e")],
            3, 1, ("a", "b"), ("opt", "uniq", "lex"),
            ("e", "d", "c", "b", "a"), True,
        ),
        (
            "small_full_C_j2_subset_nonempty",
            ("a", "b", "c", "d"),
            [("c",), ("d",), ("d",)],
            3, 2, ("a", "b"), ("opt", "uniq", "lex"),
            ("c", "b", "a", "d"), True,
        ),
        (
            "j0_boundary",
            ("a", "b", "c", "d"),
            [("a",), ("b",), ("c",)],
            2, 0, ("a", "b"), ("opt", "uniq", "lex"),
            ("a", "b", "c", "d"), True,
        ),
        (
            "j0_boundary_rev",
            ("a", "b", "c", "d"),
            [("a",), ("b",), ("c",)],
            2, 0, ("a", "b"), ("opt", "uniq", "lex"),
            ("c", "d", "a", "b"), True,
        ),
        (
            "j3_nonidentical_k2",
            ("a", "b", "c", "d"),
            [("c",), ("c",), ("d",), ("a", "b", "d")],
            2, 3, ("a", "b"), ("opt", "uniq", "lex"),
            ("d", "c", "b", "a"), True,
        ),
        (
            "j3_tight_no",
            ("a", "b", "c", "d"),
            [("c",), ("c",), ("c",), ("d",), ("d",)],
            2, 3, ("a", "b"), ("opt", "uniq", "lex"),
            ("a", "b", "c", "d"), False,
        ),
        (
            "j4_k2_split",
            ("a", "b", "c"),
            [("c",), ("c",), ("c",), ("a", "c")],
            2, 4, ("a", "b"), ("opt", "uniq", "lex"),
            ("c", "b", "a"), True,
        ),
        (
            "empty_honest_and_neg_deficits",
            ("a", "b", "c", "d"),
            [(), ("a",), ("a",), ("b", "c")],
            2, 1, ("a", "b"), ("opt", "uniq", "lex"),
            ("c", "a", "b", "d"), True,
        ),
        (
            "j2_k3_tight_lex_flip",
            ("a", "b", "c", "d", "e"),
            [("d",), ("d", "e"), ("a", "b")],
            3, 2, ("a", "b", "c"), ("opt", "uniq", "lex"),
            ("d", "a", "b", "c", "e"), False,
        ),
        (
            "j2_k3_tight_lex_favor",
            ("a", "b", "c", "d", "e"),
            [("d",), ("d", "e"), ("a", "b")],
            3, 2, ("a", "b", "c"), ("lex",),
            ("a", "b", "c", "d", "e"), False,
        ),
        (
            "ex1_2302_11291_j3_k2",
            ("a", "b", "x", "y", "z"),
            [("a",), ("a", "b", "x"), ("a", "b", "y"), ("b", "z"), ("x", "y", "z"), ("x", "y", "z"), ("x", "y", "z")],
            2, 3, ("a", "b"), ("opt", "uniq", "lex"),
            ("x", "y", "z", "a", "b"), False,
        ),
    ]

    checked = 0
    yes_cnt = 0
    for name, cands, honest, k, j, target_p, modes, order, check_full_c in cases:
        for mode in modes:
            deltas, stricts, _ = reduce_to_thresholds(cands, honest, k, target_p, mode, order)
            dp_ok, dp_wit = solve_dp_fixed_j(target_p, j, deltas, stricts)
            subs, a_rows, b_rows, _ = build_ilp_fixed_k(target_p, j, deltas, stricts)
            ilp_ok, ilp_wit = solve_ilp_exact_small(target_p, j, subs, a_rows, b_rows)
            bf_p_ok, _ = brute_force_wsm(cands, honest, k, j, target_p, mode, order, target_p, allow_empty=False)
            assert dp_ok == ilp_ok == bf_p_ok, (name, mode, dp_ok, ilp_ok, bf_p_ok)
            if check_full_c:
                for ae in (False, True):
                    bf_c_ok, _ = brute_force_wsm(cands, honest, k, j, target_p, mode, order, cands, allow_empty=ae)
                    assert bf_c_ok == dp_ok, (name, mode, ae, bf_c_ok, dp_ok)
            if dp_ok:
                assert check_thresholds(target_p, dp_wit, deltas, stricts), (name, mode, dp_wit)
                assert is_winning_exact(cands, honest + dp_wit, k, target_p, mode, order), (name, mode, dp_wit)
                assert check_thresholds(target_p, ilp_wit, deltas, stricts), (name, mode, ilp_wit)
                assert is_winning_exact(cands, honest + ilp_wit, k, target_p, mode, order), (name, mode, ilp_wit)
                yes_cnt += 1
            checked += 1
    print(f"Suite 1 PASS: {checked} (case,mode) checks ({yes_cnt} YES), full-2^C + nonempty-2^P + DP + ILP agree")


def suite2_scale_and_bitlength():
    # Part A: k=4, m=20, j=10 — verify exact integer ILP bit-length bound and explicit non-identical YES
    cands = tuple(f"c{i}" for i in range(20))
    target_p = cands[:4]
    honest = [tuple(cands[4:])] * 10  # each outside cand gets 10/16 = 5/8
    # Add extra ballots of sizes 1..16 cyclically over c4..c19 so denominator involves many primes <= 16
    outside = cands[4:]
    for sz in range(1, 17):
        start = sz % len(outside)
        grp = [outside[(start + t) % len(outside)] for t in range(sz)]
        honest.append(tuple(grp))
    # Give c4 score exactly 2.0 + 1/16*... via 2 extra singletons; actually pick honest ballots
    # so d* has score strictly < 2.5 (e.g. just drop the 10 full ballots down to 2)
    honest = [tuple(cands[4:])] * 2
    for sz in range(1, 17):
        start = sz % len(outside)
        grp = [outside[(start + t) % len(outside)] for t in range(sz)]
        honest.append(tuple(grp))
    honest.append((cands[0], cands[4]))
    honest.append((cands[1], cands[5], cands[6]))
    honest.append((cands[2], cands[7], cands[8], cands[9], cands[10]))
    honest.append((cands[3],) + cands[4:11])
    # Add 1 singleton on c4 so d* = c4 is well above c0..c3 yet strictly < 3.0
    honest.append((cands[4],))
    s_init = sav_scores(cands, honest)
    # Use enough j so 2x{c0}, 2x{c1}, 2x{c2}, 2x{c3}, 2x{c0,c1,c2,c3} (giving +2.5 each) or
    # scale cleanly with j = 10 by checking honest score of d* < 2.5:
    honest = [b for b in honest if b != (cands[4],)]
    s_init = sav_scores(cands, honest)
    m = len(cands)
    n = len(honest)
    k = 4
    j = 10
    deltas, stricts, d_star = reduce_to_thresholds(cands, honest, k, target_p, "uniq")
    subs, a_rows, b_rows, l_rows = build_ilp_fixed_k(target_p, j, deltas, stricts)
    assert len(subs) == (1 << k) - 1 == 15
    assert rat_cmp(s_init[d_star], (5, 2)) < 0, (d_star, s_init[d_star])
    max_entry = max(
        [abs(x) for row in a_rows for x in row] + [abs(b) for b in b_rows]
    )
    bound = fact(k) * (n + 1) * fact(m)
    assert max_entry <= bound, (max_entry.bit_length(), bound.bit_length())
    # Construct explicit witness of 10 non-identical ballots giving +2.5 to each of c0..c3
    # 2x{c0}, 2x{c1}, 2x{c2}, 2x{c3} + 2x{c0,c1,c2,c3} => each gets 2 + 2/4 = 5/2 > s_init[d*]
    witness = (
        [(cands[0],)] * 2
        + [(cands[1],)] * 2
        + [(cands[2],)] * 2
        + [(cands[3],)] * 2
        + [target_p] * 2
    )
    assert len(witness) == j
    sub_idx = {tuple(sorted(s)): idx for idx, s in enumerate(subs)}
    x_vec = [0] * len(subs)
    for b in witness:
        idx = sub_idx[tuple(sorted(target_p.index(c) for c in b))]
        x_vec[idx] += 1
    assert sum(x_vec) == j
    for i in range(k):
        lhs = sum(a_rows[i][t] * x_vec[t] for t in range(len(subs)))
        assert lhs >= b_rows[i], (i, lhs, b_rows[i])
    assert check_thresholds(target_p, witness, deltas, stricts)

    # Part B: j=3, k=6, m=20 YES requiring 3 distinct ballot sizes (2, 3, 4)
    c20 = tuple(f"x{i}" for i in range(20))
    p6 = c20[:6]
    # d* = x6 with score 2
    h20 = [(c20[6],)] * 2
    # Unit fraction decompositions of 2 - deficit (all in 1/12):
    # x0: 11/12 = 1/2 + 1/4 + 1/6  -> deficit 13/12
    # x1: 14/12 = 1 + 1/6          -> deficit 10/12 = 1/2 + 1/3
    # x2: 17/12 = 1 + 1/4 + 1/6    -> deficit 7/12  = 1/3 + 1/4
    # x3: 21/12 = 1 + 1/2 + 1/4    -> deficit 3/12  = 1/4
    # x4: 21/12 = 1 + 1/2 + 1/4    -> deficit 3/12  = 1/4
    # x5: 24/12 = 2                -> deficit 0
    # Use pads x7..x19 (13 pads); assign each pad at most 1 vote so pad score <= 1/2 < 2
    pads = list(c20[7:])
    pad_ptr = 0

    def add_unit(cand, sz):
        nonlocal pad_ptr
        if sz == 1:
            h20.append((cand,))
        else:
            need = sz - 1
            group = pads[pad_ptr : pad_ptr + need]
            if len(group) < need:
                pad_ptr = 0
                group = pads[0:need]
            else:
                pad_ptr += need
            h20.append((cand,) + tuple(group))

    spec = [
        (c20[0], [2, 4, 6]),
        (c20[1], [1, 6]),
        (c20[2], [1, 4, 6]),
        (c20[3], [1, 2, 4]),
        (c20[4], [1, 2, 4]),
        (c20[5], [1, 1]),
    ]
    for cand, szs in spec:
        for sz in szs:
            add_unit(cand, sz)
    # Verify honest scores of pads are all < 2 (in fact reset wrap gives <= 1/2+1/4+1/6 < 2)
    s20 = sav_scores(c20, h20)
    assert all(rat_cmp(s20[p], (2, 1)) < 0 for p in pads)
    del6, st6, ds6 = reduce_to_thresholds(c20, h20, 6, p6, "opt")
    assert ds6 == c20[6]
    ok6, wit6 = solve_dp_fixed_j(p6, 3, del6, st6)
    assert ok6 and check_thresholds(p6, wit6, del6, st6)
    # Verify exact ballot scores against all candidates outside p6
    sf20 = sav_scores(c20, h20 + wit6)
    for c in p6:
        for d in c20[6:]:
            assert rat_cmp(sf20[c], sf20[d]) >= 0
    wit_sizes = tuple(sorted(len(b) for b in wit6))
    assert wit_sizes == (2, 3, 4), wit_sizes

    # Part C: j=3, k=5 NO instance (impossible deficit sum: 1/3+1/3+1/3+1/3+1/3? Make 5 cands each need 7/12;
    # sum of deficits = 35/12, max total manipulator mass for j=3 is 3 = 36/12, yet check no (m1,m2,m3) covers it!)
    # Each needs 13/20 = 0.65 -> sum = 3.25 > 3? No, even tighter: each of 5 cands needs 3/5 = 0.6 (sum=3 exactly!).
    # Can 3 ballots cover 5 candidates each with >= 3/5?
    # Total mass = 3 = sum of deficits, so EVERY candidate must get EXACTLY 3/5.
    # Only unit fractions <= 3/5? Ballot sizes >= 2 give <= 1/2 each; ballot size 1 gives 1 > 3/5 (wasted mass!).
    # So all 3 sizes >= 2. Sum of sizes m1+m2+m3 is covered by exact 3/5 per cand:
    # Two size-2 gives 1, size-2+size-3=5/6, size-3+size-3=2/3, size-2+size-4=3/4, size-2+size-5=7/10,
    # size-3+size-4=7/12<3/5, three size-5 gives 3/5! Wait: 3x{all 5} gives 3/5 each! Make it uniq (strict > 3/5)!
    c6 = tuple(f"y{i}" for i in range(6))
    p5 = c6[:5]
    # d* = y5 with score 1; each y0..y4 has score 2/5 (two size-5 ballots with distinct dummies? Use 2 pads!)
    c8 = tuple(f"y{i}" for i in range(8))
    h5 = [(c8[5],)] + [(c8[0], c8[1], c8[2], c8[3], c8[4])] * 2
    del5, st5, ds5 = reduce_to_thresholds(c8, h5, 5, c8[:5], "uniq")
    assert ds5 == c8[5]
    assert del5 == [(3, 5)] * 5
    ok5_opt, wit5_opt = solve_dp_fixed_j(c8[:5], 3, del5, [False] * 5)
    ok5_uniq, _ = solve_dp_fixed_j(c8[:5], 3, del5, st5)
    assert ok5_opt and not ok5_uniq  # opt achievable via 3x{all 5}, uniq impossible (sum > 3)!

    print(
        f"Suite 2 PASS: k=4/m=20/j=10 ILP (d=15, max_bits={max_entry.bit_length()}<={bound.bit_length()}), "
        f"j=3/k=6 DP wit_sizes={wit_sizes}, j=3/k=5 opt=YES/uniq=NO"
    )


def suite3_lex_characterization():
    # Exhaustively verify Fact 1 lex characterization on small elections with many exact ties
    cands = ("a", "b", "c", "d", "e")
    k = 3
    ballot_lists = [
        [("a", "b"), ("c", "d"), ("a", "c"), ("b", "d"), ("e",)],
        [("a",), ("b",), ("c",), ("d",), ("e",)],
        [("a", "b", "c"), ("c", "d", "e"), ("a", "d"), ("b", "e")],
    ]
    orders = [
        ("a", "b", "c", "d", "e"),
        ("e", "d", "c", "b", "a"),
        ("c", "a", "e", "b", "d"),
    ]
    checked = 0
    for ballots in ballot_lists:
        scores = sav_scores(cands, ballots)
        for order in orders:
            rank = {c: i for i, c in enumerate(order)}
            for p_size in (1, 2, 3):
                for target_p in itertools.combinations(cands, p_size):
                    want = is_winning_exact(cands, ballots, k, target_p, "lex", order)
                    deltas, stricts, _ = reduce_to_thresholds(cands, ballots, k, target_p, "lex", order)
                    got = check_thresholds(target_p, [], deltas, stricts)
                    assert want == got, (ballots, order, target_p, want, got)
                    checked += 1
    print(f"Suite 3 PASS: {checked} exact lex tie-breaking checks match Fact 1")


def suite4_ast_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    banned_imports = {"math", "numpy", "scipy", "sympy", "fractions", "decimal", "random", "cmath", "statistics"}
    banned_calls = {"float", "complex", "round"}
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in banned_imports:
                    bad.append(("import", node.lineno, alias.name))
        elif isinstance(node, ast.ImportFrom):
            if node.module and node.module.split(".")[0] in banned_imports:
                bad.append(("from", node.lineno, node.module))
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ in ("float", "complex"):
                bad.append(("const", node.lineno, repr(node.value)))
        elif isinstance(node, (ast.Div, ast.Pow)):
            bad.append(("op", node.lineno, type(node).__name__))
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in banned_calls:
                bad.append(("call", node.lineno, node.func.id))
    assert not bad, f"AST_BAD: {bad}"
    print(f"Suite 4 PASS: AST_BAD: {bad}")


def main():
    suite1_bruteforce_equivalence()
    suite2_scale_and_bitlength()
    suite3_lex_characterization()
    suite4_ast_audit()
    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
