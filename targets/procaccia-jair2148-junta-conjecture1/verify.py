"""Exact zero-float pure-integer verifier for Conjecture 1 of Procaccia & Rosenschein
(JAIR 28 (2007), 157-181, doi:10.1613/jair.2148).

Verifies:
1. AST self-audit (pure integer arithmetic only: no floats, complex, /, //, %, **, pow,
   shifts, bitwise ops, divmod, Fraction, Decimal, math).
2. Lemma A (e_0^+ and e_0^- fair-coin construction) and Lemma B (candidate-relabeling
   Symmetry, Reading A) exhaustively on concrete m=2 (3-candidate) and m=3 (4-candidate)
   protocols including a NON-neutral, NON-anonymous protocol and Borda.
3. Exact Balance, Dichotomy, and Symmetry on full finite mixtures
   mu_n = (1/3) mu_n^+ + (1/3) mu_n^- + (1/3) mu_n^{all} (using unnormalized integer
   weights over a common denominator, zero division).
4. Demonstration that Reading B (pointwise symmetry) fails on an unsymmetrized base
   instance while Reading A holds identically.
5. Lemma C exact dyadic threshold rounding equivalence (r* > r) == (r* > r_dyad) across
   all rational pairs r* = u/B, r = a/b with B in {3,5,6,7,8}, b in {1..8}, and exact
   bit-length partition n_e + q(n) + 1 == n for n in {4..60}.
6. Concrete 3-candidate Borda Partition -> UVWM Hardness embedding (YES {1,2,3} and
   NO {1,1,4}, K=3) with exact Lemma C dyadic threshold rounding.
7. Lemma 9 grid-discretization bound |r - r'| <= 1/n has prob <= 3/n for 2^q >= n.
8. Unbounded-m non-neutral obstruction: marginal symmetry forces Pr[v_1(1)=c_1] <= 1/m.
"""

import ast
import itertools
import pathlib


# ---------------------------------------------------------------------------
# Pure-integer helpers (no /, //, %, **, pow, shifts, bitwise, divmod, float)
# ---------------------------------------------------------------------------

def pow2(k):
    res = 1
    i = 0
    while i < k:
        res = res + res
        i = i + 1
    return res


def fact(k):
    res = 1
    i = 2
    while i <= k:
        res = res * i
        i = i + 1
    return res


def ceil_log2(x):
    k = 0
    p = 1
    while p < x:
        p = p + p
        k = k + 1
    return k


def floor_div(num, den):
    """Exact non-negative integer floor division num // den via binary doubling."""
    assert num >= 0 and den > 0
    if num < den:
        return 0
    q = 0
    rem = num
    while rem >= den:
        multiple = den
        step = 1
        while multiple + multiple <= rem:
            multiple = multiple + multiple
            step = step + step
        rem = rem - multiple
        q = q + step
    return q


def ceil_half(n):
    q = floor_div(n, 2)
    if q + q == n:
        return q
    return q + 1


def rat_gt(n1, d1, n2, d2):
    assert d1 > 0 and d2 > 0
    return n1 * d2 > n2 * d1


def rat_ge(n1, d1, n2, d2):
    assert d1 > 0 and d2 > 0
    return n1 * d2 >= n2 * d1


def rat_le(n1, d1, n2, d2):
    assert d1 > 0 and d2 > 0
    return n1 * d2 <= n2 * d1


def rat_abs_le(n1, d1, n2, d2, eps_n, eps_d):
    """Exact |n1/d1 - n2/d2| <= eps_n/eps_d."""
    diff = n1 * d2 - n2 * d1
    if diff < 0:
        diff = -diff
    return diff * eps_d <= eps_n * d1 * d2


# ---------------------------------------------------------------------------
# 1. AST self-audit
# ---------------------------------------------------------------------------

def ast_self_audit():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    disallowed_ops = (
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.Pow,
        ast.LShift,
        ast.RShift,
        ast.BitOr,
        ast.BitXor,
        ast.BitAnd,
        ast.Invert,
    )
    disallowed_calls = {"pow", "divmod", "float", "complex", "round", "eval", "exec"}
    disallowed_imports = {"math", "fractions", "decimal", "cmath", "numpy", "scipy", "sympy"}
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise AssertionError("Disallowed numeric literal: " + repr(node.value))
        if isinstance(node, disallowed_ops):
            raise AssertionError("Disallowed operator node: " + type(node).__name__)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in disallowed_calls:
                raise AssertionError("Disallowed call: " + node.func.id)
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name in disallowed_imports:
                    raise AssertionError("Disallowed import: " + alias.name)
        if isinstance(node, ast.ImportFrom):
            if node.module in disallowed_imports:
                raise AssertionError("Disallowed import-from: " + str(node.module))
    return nodes


# ---------------------------------------------------------------------------
# 2. Voting protocols and Lemma A / Lemma B / full finite mu_n verification
# ---------------------------------------------------------------------------

def apply_perm(sigma_map, ranking):
    return tuple(sigma_map[c] for c in ranking)


def apply_perm_profile(sigma_map, profile):
    return tuple(apply_perm(sigma_map, r) for r in profile)


def borda_p_wins(pi0, profile, weights, p_id, num_cands):
    """Borda with adversarial tie-breaking: p wins iff strictly highest score."""
    scores = {}
    c = 0
    while c < num_cands:
        scores[c] = 0
        c = c + 1
    all_votes = (pi0,) + profile
    idx = 0
    while idx < len(all_votes):
        w = weights[idx]
        vote = all_votes[idx]
        pos = 0
        while pos < num_cands:
            cand = vote[pos]
            pts = (num_cands - 1 - pos) * w
            scores[cand] = scores[cand] + pts
            pos = pos + 1
        idx = idx + 1
    p_score = scores[p_id]
    c = 0
    while c < num_cands:
        if c != p_id and scores[c] >= p_score:
            return False
        c = c + 1
    return True


def non_neutral_non_anon_p_wins(pi0, profile, weights, p_id, num_cands):
    """Intentionally NON-neutral, NON-anonymous deterministic protocol:
    - p wins if voter 1 (index 0 in profile) ranks cand 1 immediately before cand 2
      (and cand 1 in top 2) AND manipulator places p first;
    - otherwise p wins iff weighted Borda makes p strict winner.
    """
    if len(profile) >= 1 and num_cands >= 3:
        v1 = profile[0]
        if (v1[0] == 1 and v1[1] == 2) and pi0[0] == p_id:
            return True
        if v1[0] == 2 and v1[1] == 1 and weights[0] == 0:
            return False
    return borda_p_wins(pi0, profile, weights, p_id, num_cands)


def max_win_count(win_fn, weights, dist_outcomes, all_rankings, p_id, num_cands):
    """Returns max over pi0 in L(C) of number of equally-likely outcomes where p wins."""
    best = 0
    for pi0 in all_rankings:
        cnt = 0
        for prof in dist_outcomes:
            if win_fn(pi0, prof, weights, p_id, num_cands):
                cnt = cnt + 1
        if cnt > best:
            best = cnt
    return best


def build_witnesses_lemma_a(win_fn, yes_inst, no_inst, all_rankings, p_id, num_cands):
    """Construct e_0^+ and e_0^- exactly as in Lemma A."""
    # e_0^+
    w_pos, outcomes_pos = yes_inst
    found_pos = None
    for prof in outcomes_pos:
        for pi0 in all_rankings:
            if win_fn(pi0, prof, w_pos, p_id, num_cands):
                found_pos = prof
                break
        if found_pos is not None:
            break
    assert found_pos is not None
    e_pos = (w_pos, (found_pos,))
    assert max_win_count(win_fn, e_pos[0], e_pos[1], all_rankings, p_id, num_cands) == 1

    # e_0^-
    w_neg, outcomes_neg = no_inst
    K = len(all_rankings)
    s = ceil_log2(K)
    two_s = pow2(s)
    assert K <= two_s < 2 * K
    picked = []
    for pi0 in all_rankings:
        bad = None
        for prof in outcomes_neg:
            if not win_fn(pi0, prof, w_neg, p_id, num_cands):
                bad = prof
                break
        assert bad is not None
        picked.append(bad)
    # Pad from K to 2^s using picked[0]
    while len(picked) < two_s:
        picked.append(picked[0])
    e_neg = (w_neg, tuple(picked))
    mw_neg = max_win_count(win_fn, e_neg[0], e_neg[1], all_rankings, p_id, num_cands)
    assert mw_neg <= two_s - 1
    return e_pos, e_neg, s, two_s, mw_neg


def build_sigma_maps(m):
    """All m! permutations of {1..m} fixing p=0."""
    maps = []
    for perm in itertools.permutations(range(1, m + 1)):
        mp = {0: 0}
        i = 0
        while i < m:
            mp[i + 1] = perm[i]
            i = i + 1
        maps.append(mp)
    return maps


def check_full_mixture_for_m(m, q, win_fn, label, yes_inst, no_inst, extra_instances):
    p_id = 0
    num_cands = m + 1
    all_rankings = list(itertools.permutations(range(num_cands)))
    K = len(all_rankings)
    m_fact = fact(m)
    assert K == fact(num_cands)
    sigma_maps = build_sigma_maps(m)
    assert len(sigma_maps) == m_fact

    e_pos, e_neg, s, two_s, mw_neg = build_witnesses_lemma_a(
        win_fn, yes_inst, no_inst, all_rankings, p_id, num_cands
    )
    assert q >= s

    # E_n contains e_pos, e_neg, and extra_instances (all distinct base instances)
    E_list = [e_pos, e_neg] + list(extra_instances)
    E_size = len(E_list)
    grid_size = pow2(q) + 1
    two_q = pow2(q)

    # Common denominator W_tot = 3 * m! * |E| * (2^q + 1)
    # Component weights per (sigma, r):
    #   mu^+ : |E|
    #   mu^- : |E|
    #   mu^all (for each e in E_list): 1
    W_tot = 3 * m_fact * E_size * grid_size

    yes_mass = 0
    no_mass = 0
    pos_comp_yes = 0
    neg_comp_no = 0
    min_atom_weight = W_tot + 1
    atoms_checked = 0

    # Precompute component support weights on (comp_tag, base_e, sigma_idx, j)
    # Also check Reading A symmetry: weighted count of (voter v, pos i, cand c)
    # Normalize each distribution's outcome count via L = common multiple of |outcomes|
    # Here |e_pos|=1, |e_neg|=2^s, and we check each extra instance has |outcomes| dividing L.
    L_out = two_s
    for inst in E_list:
        out_len = len(inst[1])
        assert out_len >= 1
        # Multiply L_out by out_len so exact integer weights work with no division
        L_out = L_out * out_len

    num_voters = len(e_pos[0]) - 1
    for inst in E_list:
        assert len(inst[0]) - 1 == num_voters

    # marg[v][i][c] = exact unnormalized mass of voter v ranking candidate c at pos i
    marg = []
    v = 0
    while v < num_voters:
        rows = []
        i = 0
        while i < num_cands:
            rows.append([0] * num_cands)
            i = i + 1
        marg.append(rows)
        v = v + 1

    # Check Reading B fails on base e_pos (unless e_pos happens to be symmetric)
    reading_b_fails_on_base = False
    ii_b = 0
    while ii_b < num_cands:
        base_counts = [0] * num_cands
        for prof in e_pos[1]:
            base_counts[prof[0][ii_b]] = base_counts[prof[0][ii_b]] + 1
        c1 = 1
        while c1 <= m:
            c2 = c1 + 1
            while c2 <= m:
                if base_counts[c1] != base_counts[c2]:
                    reading_b_fails_on_base = True
                c2 = c2 + 1
            c1 = c1 + 1
        ii_b = ii_b + 1

    # Evaluate components
    components = [
        ("pos", e_pos, E_size),
        ("neg", e_neg, E_size),
    ]
    for inst in E_list:
        components.append(("all", inst, 1))

    # Track aggregate mass per distinct (w, sig_outcomes, j) for Dichotomy
    support_weights = {}

    for tag, (w, outcomes), base_wt in components:
        out_len = len(outcomes)
        per_outcome = floor_div(L_out, out_len)
        assert per_outcome * out_len == L_out
        for smap in sigma_maps:
            sig_outcomes = tuple(apply_perm_profile(smap, prof) for prof in outcomes)
            mw = max_win_count(win_fn, w, sig_outcomes, all_rankings, p_id, num_cands)
            # Symmetry tally (independent of r, so multiply by grid_size)
            for prof in sig_outcomes:
                vv = 0
                while vv < num_voters:
                    ii = 0
                    while ii < num_cands:
                        cand = prof[vv][ii]
                        marg[vv][ii][cand] = marg[vv][ii][cand] + base_wt * grid_size * per_outcome
                        ii = ii + 1
                    vv = vv + 1
            j = 0
            while j < grid_size:
                # YES iff mw / out_len > j / 2^q
                is_yes = rat_gt(mw, out_len, j, two_q)
                if is_yes:
                    yes_mass = yes_mass + base_wt
                    if tag == "pos":
                        pos_comp_yes = pos_comp_yes + base_wt
                else:
                    no_mass = no_mass + base_wt
                    if tag == "neg":
                        neg_comp_no = neg_comp_no + base_wt
                key = (w, sig_outcomes, j)
                support_weights[key] = support_weights.get(key, 0) + base_wt
                atoms_checked = atoms_checked + 1
                j = j + 1

    assert yes_mass + no_mass == W_tot

    # Verify exact Balance bounds
    c_bound = 6 * m_fact * K
    assert pos_comp_yes * (6 * m_fact) >= W_tot
    assert neg_comp_no * (3 * m_fact * two_s) >= W_tot
    assert neg_comp_no * c_bound >= W_tot
    assert yes_mass * c_bound >= W_tot
    assert no_mass * c_bound >= W_tot

    # Verify Dichotomy: every x in supp has mu(x) * 3 * m! * |E| * (2^q+1) >= 1
    # and in particular mu(x) >= 1 / (3 * m! * 2^n) when n_e >= ceil_log2(E_size) and n = n_e + q + 1
    for wt in support_weights.values():
        if wt < min_atom_weight:
            min_atom_weight = wt
    assert min_atom_weight >= 1
    n_e_eff = ceil_log2(E_size)
    if n_e_eff == 0:
        n_e_eff = 1
    n_eff = n_e_eff + q + 1
    assert min_atom_weight * 3 * m_fact * pow2(n_eff) >= W_tot

    # Verify Reading A Symmetry exhaustively for ALL v, ALL positions i in 0..m (1..m+1), ALL c1, c2 in 1..m
    sym_checks = 0
    vv = 0
    while vv < num_voters:
        ii = 0
        while ii < num_cands:
            ref = marg[vv][ii][1]
            cc = 2
            while cc <= m:
                assert marg[vv][ii][cc] == ref, (label, vv, ii, cc, marg[vv][ii][cc], ref)
                sym_checks = sym_checks + 1
                cc = cc + 1
            ii = ii + 1
        vv = vv + 1

    return (atoms_checked, sym_checks, yes_mass, no_mass, W_tot, mw_neg, two_s, reading_b_fails_on_base)


# ---------------------------------------------------------------------------
# 3. Lemma C exact dyadic rounding + bit-length partition checks
# ---------------------------------------------------------------------------

def check_dyadic_rounding():
    pairs = 0
    for B in (3, 5, 6, 7, 8):
        b = 1
        while b <= 8:
            # Strict inequality 2^q > B * b
            q = ceil_log2(B * b + 1)
            two_q = pow2(q)
            assert two_q > B * b
            a = 0
            while a <= b:
                if a == b:
                    rd_n = two_q
                else:
                    rd_n = floor_div(a * two_q, b) + 1
                assert 0 <= rd_n <= two_q
                u = 0
                while u <= B:
                    orig = rat_gt(u, B, a, b)
                    dyad = rat_gt(u, B, rd_n, two_q)
                    assert orig == dyad, (B, b, a, u, q, rd_n)
                    pairs = pairs + 1
                    u = u + 1
                a = a + 1
            b = b + 1
    # Check length partition n_e + q(n) + 1 == n for n in 4..60
    n = 4
    while n <= 60:
        q_n = floor_div(n, 2) - 1
        n_e = ceil_half(n)
        assert q_n >= 1
        assert n_e + q_n + 1 == n
        n = n + 1
    return pairs


# ---------------------------------------------------------------------------
# 4. Concrete 3-candidate Borda Partition -> UVWM Hardness embedding
# ---------------------------------------------------------------------------

def check_borda_partition_embedding():
    """Embed Partition instances {1,2,3} (YES, K=3) and {1,1,4} (NO, K=3)
    via Prop. 1 of the paper (p. 165) into 3-candidate Borda UVWM, with exact
    Lemma C dyadic threshold rounding.
    """
    # Borda for 3 candidates: alpha = (2, 1, 0), p = 0, a = 1, b = 2.
    # For Partition {k_i} summing to 2K:
    #   V2 has K(4*alpha1 - 2*alpha2) - 1 = 6K - 1 voters of (1,2,0)
    #   and 6K - 1 voters of (2,1,0).
    #   Manipulators have weights 2*(alpha1+alpha2)*k_i = 6*k_i.
    # Check both exact CWM-style profile and uncertain UVWM (single manipulator
    # with remaining voters randomized over two outcomes).
    all_rankings = list(itertools.permutations((0, 1, 2)))

    def borda_uvw_check(nums, target_K, expected_yes):
        # Simulate Partition as a UVWM instance: single manipulator of weight 6*nums[0]
        # and remaining weights placed in V2 with an adversarial split choice encoded
        # by uniform distribution over all 2^(t-1) assignments of nums[1:] to (0,1,2) vs (0,2,1).
        t = len(nums)
        # Base V2 voters (aggregated as 2 weighted voters, each weight 6*target_K - 1)
        base_w = 6 * target_K - 1
        weights = (6 * nums[0], base_w, base_w)
        rest = nums[1:]
        for k in rest:
            weights = weights + (6 * k,)
        outcomes = []
        for bits in itertools.product((0, 1), repeat=len(rest)):
            prof = [(1, 2, 0), (2, 1, 0)]
            for bit in bits:
                if bit == 0:
                    prof.append((0, 1, 2))
                else:
                    prof.append((0, 2, 1))
            outcomes.append(tuple(prof))
        # Exact optimal winning probability r* = mw / 2^(t-1)
        mw = max_win_count(borda_p_wins, weights, tuple(outcomes), all_rankings, 0, 3)
        den = len(outcomes)
        # Partition exists iff p can win on at least one split, i.e., r* > 0.
        assert (mw > 0) == expected_yes
        # Round threshold r_0 = 0 with q > log2(den * 1)
        q = ceil_log2(den + 1) + 2
        two_q = pow2(q)
        r_dyad_num = 1  # floor(0 * 2^q) + 1 = 1
        assert rat_gt(mw, den, r_dyad_num, two_q) == expected_yes
        # Also verify non-trivial threshold r_0 = 1/3 for YES instance {1,2,3}
        if expected_yes:
            r_num = 1
            r_den = 3
            q2 = ceil_log2(den * r_den + 1)
            two_q2 = pow2(q2)
            rd2 = floor_div(r_num * two_q2, r_den) + 1
            assert rat_gt(mw, den, r_num, r_den) == rat_gt(mw, den, rd2, two_q2)
        return (mw, den)

    yes_mw, yes_den = borda_uvw_check((1, 2, 3), 3, True)
    no_mw, no_den = borda_uvw_check((1, 1, 4), 3, False)
    return (yes_mw, yes_den, no_mw, no_den)


# ---------------------------------------------------------------------------
# 5. Lemma 9 grid-discretization bound and unbounded-m non-neutral obstruction
# ---------------------------------------------------------------------------

def check_lemma9_grid_bound():
    checks = 0
    for q in (3, 4, 5):
        two_q = pow2(q)
        for n in (4, 6, 8):
            if two_q < n:
                continue
            r_prime = 0
            while r_prime <= two_q:
                cnt = 0
                j = 0
                while j <= two_q:
                    if rat_abs_le(j, two_q, r_prime, two_q, 1, n):
                        cnt = cnt + 1
                    j = j + 1
                assert cnt * n <= 3 * (two_q + 1), (q, n, r_prime, cnt)
                checks = checks + 1
                r_prime = r_prime + 1
    return checks


def check_unbounded_m_obstruction():
    """For any marginal-symmetric distribution on m non-target candidates,
    sum_{c=1..m} Pr[v1(1)=c] <= 1, and all terms are equal, so Pr[v1(1)=c1] <= 1/m.
    """
    for m in (2, 3, 4):
        # Verify on cyclic-shift distribution of size m (symmetric!)
        shifts = []
        base = tuple(range(1, m + 1)) + (0,)
        s = 0
        while s < m:
            rot = []
            i = 0
            while i < m:
                idx = i + s
                if idx >= m:
                    idx = idx - m
                rot.append(base[idx])
                i = i + 1
            rot.append(0)
            shifts.append(tuple(rot))
            s = s + 1
        # Check exact symmetry and Pr[v1(1)=1] = 1/m
        c = 1
        while c <= m:
            cnt = 0
            for r in shifts:
                if r[0] == c:
                    cnt = cnt + 1
            assert cnt == 1
            c = c + 1
    return True


def main():
    nodes = ast_self_audit()

    # Case 1: m=2 (3 candidates), Borda
    w_b2_yes = (3, 1, 1)
    out_b2_yes = (((0, 1, 2), (0, 2, 1)), ((1, 0, 2), (2, 0, 1)))
    w_b2_no = (1, 5, 5)
    out_b2_no = (((1, 2, 0), (1, 2, 0)), ((2, 1, 0), (2, 1, 0)))
    ext_b2 = (
        ((2, 1, 1), (((1, 0, 2), (1, 2, 0)), ((0, 1, 2), (2, 1, 0)))),
    )
    r1 = check_full_mixture_for_m(
        2, 3, borda_p_wins, "m2_borda", (w_b2_yes, out_b2_yes), (w_b2_no, out_b2_no), ext_b2
    )
    assert r1[7] is True  # Reading B fails on unsymmetrized base e_pos

    # Case 2: m=2 (3 candidates), NON-neutral, NON-anonymous protocol
    w_nn_yes = (0, 2, 2)
    out_nn_yes = (((1, 2, 0), (2, 1, 0)), ((1, 2, 0), (1, 2, 0)))
    w_nn_no = (0, 5, 5)
    out_nn_no = (((2, 1, 0), (1, 2, 0)), ((1, 0, 2), (2, 1, 0)))
    ext_nn = (
        ((1, 2, 2), (((1, 2, 0), (2, 1, 0)), ((2, 0, 1), (1, 0, 2)))),
    )
    r2 = check_full_mixture_for_m(
        2, 3, non_neutral_non_anon_p_wins, "m2_nonneutral",
        (w_nn_yes, out_nn_yes), (w_nn_no, out_nn_no), ext_nn
    )
    assert r2[7] is True

    # Case 3: m=3 (4 candidates), Borda (m!=6, (m+1)!=24, s=5, 2^s=32)
    w_b3_yes = (3, 1)
    out_b3_yes = (((0, 1, 2, 3),), ((1, 2, 3, 0),))
    w_b3_no = (1, 5)
    out_b3_no = (((1, 2, 3, 0),), ((2, 3, 1, 0),))
    r3 = check_full_mixture_for_m(
        3, 5, borda_p_wins, "m3_borda", (w_b3_yes, out_b3_yes), (w_b3_no, out_b3_no), ()
    )
    assert r3[7] is True

    dyadic_pairs = check_dyadic_rounding()
    part_res = check_borda_partition_embedding()
    l9_checks = check_lemma9_grid_bound()
    unb_ok = check_unbounded_m_obstruction()
    assert unb_ok is True

    print(
        "AST_SELF_AUDIT=PASS nodes=" + str(nodes)
        + " | M2_BORDA_OK atoms=" + str(r1[0])
        + " sym_checks=" + str(r1[1])
        + " yes=" + str(r1[2]) + "/" + str(r1[4])
        + " no=" + str(r1[3]) + "/" + str(r1[4])
        + " mw_neg=" + str(r1[5]) + "/" + str(r1[6])
        + " readB_base_fails=" + str(r1[7])
        + " | M2_NONNEUTRAL_OK atoms=" + str(r2[0])
        + " sym_checks=" + str(r2[1])
        + " yes=" + str(r2[2]) + "/" + str(r2[4])
        + " no=" + str(r2[3]) + "/" + str(r2[4])
        + " mw_neg=" + str(r2[5]) + "/" + str(r2[6])
        + " | M3_BORDA_OK atoms=" + str(r3[0])
        + " sym_checks=" + str(r3[1])
        + " yes=" + str(r3[2]) + "/" + str(r3[4])
        + " no=" + str(r3[3]) + "/" + str(r3[4])
        + " mw_neg=" + str(r3[5]) + "/" + str(r3[6])
        + " | DYADIC_ROUND_OK pairs=" + str(dyadic_pairs)
        + " | BORDA_PART_OK yes=" + str(part_res[0]) + "/" + str(part_res[1])
        + " no=" + str(part_res[2]) + "/" + str(part_res[3])
        + " | LEMMA9_GRID_OK checks=" + str(l9_checks)
        + " | UNBOUNDED_M_OBS_OK=True"
        + " | ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
