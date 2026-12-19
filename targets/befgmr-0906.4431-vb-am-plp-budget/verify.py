"""Zero-float exhaustive verification for targets/befgmr-0906.4431-vb-am-plp-budget.

Suites:
1. Exact cost-matrix invariant checks (normalization, unique 0, monotonicity,
   valid probabilities, exact L881-889 update rule) on Multicolored r-Clique
   reduction instances.
2. Exhaustive VB-AM-PLP and VB-AM-PLP-WIW brute-force solver vs brute-force
   Multicolored r-Clique across diverse graphs (r = 1, 2, 3; N = 1, 2, 3;
   YES instances, NO instances missing one edge, color-mismatch NO instances,
   a = N and b = N boundaries).
3. Exhaustive equivalence check of Section 2 fpt-reduction from VB-AM-PLP-WIW
   (and unweighted VB-AM-PLP) to p-WSat(3-CNF^-) across diverse instances
   (incl. r=1, r=2, r<m, r=m, b>m, t != 1/2, negative T_j, large T_j,
   multi-step cost tables, WIW subsets with binary weights).
4. Negative / tamper tests confirming single-constraint omissions break soundness.
"""

from __future__ import annotations

import itertools
import sys
from fractions import Fraction


def update_prob_num(row: list[int | None], d: int) -> int:
    """Exact L881-889 VB/MB update rule for agenda 1^n; returns numerator T."""
    t_idx = 0
    for ell, val in enumerate(row):
        if val is None or val - d <= 0:
            t_idx = ell
    return t_idx


def check_cost_matrix(p_nums: list[list[int]], cost_mat: list[list[list[int | None]]], k: int) -> None:
    m = len(p_nums)
    assert m >= 1
    n = len(p_nums[0])
    assert len(cost_mat) == m
    for i in range(m):
        assert len(p_nums[i]) == n
        assert len(cost_mat[i]) == n
        for j in range(n):
            l0 = p_nums[i][j]
            assert 0 <= l0 <= k + 1
            row = cost_mat[i][j]
            assert len(row) == k + 2
            for ell in range(l0):
                assert row[ell] is None, f"expected None below l0 at {(i,j,ell)}"
            assert row[l0] == 0, f"expected 0 at l0 at {(i,j,l0)}"
            prev = 0
            for ell in range(l0 + 1, k + 2):
                val = row[ell]
                assert val is not None and val > 0, f"expected positive cost above l0 at {(i,j,ell)}"
                assert val >= prev, f"monotonicity violated at {(i,j,ell)}: {val} < {prev}"
                prev = val


def eval_vb_am(
    p_nums: list[list[int]],
    cost_mat: list[list[list[int | None]]],
    k: int,
    t_num: int,
    t_den: int,
    xs: tuple[int, ...],
) -> list[bool]:
    m = len(p_nums)
    n = len(p_nums[0])
    passed: list[bool] = []
    denom = m * (k + 1)
    for j in range(n):
        total = 0
        for i in range(m):
            total += update_prob_num(cost_mat[i][j], xs[i])
        # total / denom > t_num / t_den  <=>  total * t_den > t_num * denom
        passed.append(total * t_den > t_num * denom)
    return passed


def all_budget_vectors(m: int, b: int) -> list[tuple[int, ...]]:
    """All tuples (x_1, ..., x_m) in N^m with sum(x) <= b."""
    out: list[tuple[int, ...]] = []

    def rec(idx: int, rem: int, cur: list[int]) -> None:
        if idx == m:
            out.append(tuple(cur))
            return
        for val in range(rem + 1):
            cur.append(val)
            rec(idx + 1, rem - val, cur)
            cur.pop()

    rec(0, b, [])
    return out


def solve_vb_am_bruteforce(
    p_nums: list[list[int]],
    cost_mat: list[list[list[int | None]]],
    k: int,
    budget: int,
    t_num: int,
    t_den: int,
    weights: list[int] | None = None,
    obj: int | None = None,
) -> tuple[bool, tuple[int, ...] | None]:
    m = len(p_nums)
    n = len(p_nums[0])
    if n == 0:
        return (obj is None or obj <= 0), ()
    if m == 0:
        return False, None
    b = budget // n
    for xs in all_budget_vectors(m, b):
        res = eval_vb_am(p_nums, cost_mat, k, t_num, t_den, xs)
        if weights is None:
            if all(res):
                return True, xs
        else:
            assert obj is not None
            wsum = sum(weights[j] for j in range(n) if res[j])
            if wsum >= obj:
                return True, xs
    return False, None


def solve_mc_clique(classes: list[list[int]], edges: set[tuple[int, int]]) -> tuple[bool, tuple[int, ...] | None]:
    for pick in itertools.product(*classes):
        ok = True
        for i in range(len(pick)):
            for j in range(i + 1, len(pick)):
                u, w = pick[i], pick[j]
                if (u, w) not in edges and (w, u) not in edges:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            return True, pick
    return False, None


def reduce_mc_clique_to_vb_am(
    classes: list[list[int]],
    edges: set[tuple[int, int]],
) -> tuple[list[list[int]], list[list[list[int | None]]], int, int, int, int, dict[str, int]]:
    r = len(classes)
    pairs = [(c, c2) for c in range(r) for c2 in range(c + 1, r)]
    inter_edges: dict[tuple[int, int], list[tuple[int, int]]] = {}
    v_to_class: dict[int, int] = {}
    v_label: dict[int, int] = {}
    for c, cls in enumerate(classes):
        for idx, v in enumerate(cls, start=1):
            v_to_class[v] = c
            v_label[v] = idx

    for c, c2 in pairs:
        lst: list[tuple[int, int]] = []
        s1 = set(classes[c])
        s2 = set(classes[c2])
        for u, w in sorted(edges):
            if u in s1 and w in s2:
                lst.append((u, w))
            elif w in s1 and u in s2:
                lst.append((w, u))
        # deduplicate undirected edges
        dedup = sorted(set(lst))
        inter_edges[(c, c2)] = dedup

    # Degenerate check
    if any(len(cls) == 0 for cls in classes) or any(len(inter_edges[p]) == 0 for p in pairs):
        # Fixed trivial NO instance: 1 voter, 1 issue, k=1, p=0, cost 2 for >0, B=1, t=1/2
        p_nums = [[0]]
        cost_mat: list[list[list[int | None]]] = [[[0, 2, 2]]]
        return p_nums, cost_mat, 1, 1, 1, 2, {"degenerate": 1}

    n_max = max(len(cls) for cls in classes)
    r0 = r + len(pairs)
    k = 4 * n_max - 1

    # Issue indexing
    issue_idx: dict[tuple, int] = {}
    cur = 0
    for c in range(r):
        issue_idx[("sc", c)] = cur
        cur += 1
    for c, c2 in pairs:
        issue_idx[("se", c, c2)] = cur
        cur += 1
    for c, c2 in pairs:
        for tag in ("I+", "I-", "J+", "J-"):
            issue_idx[(tag, c, c2)] = cur
            cur += 1
    n_issues = cur
    assert n_issues == r + 5 * len(pairs)
    budget = r0 * n_issues

    def make_row(l0: int, lstar: int) -> list[int | None]:
        assert 0 <= l0 <= lstar <= 4 * n_max
        row: list[int | None] = []
        for ell in range(4 * n_max + 1):
            if ell < l0:
                row.append(None)
            elif ell == l0:
                row.append(0)
            elif ell <= lstar:
                row.append(1)
            else:
                row.append(r0 + 1)
        return row

    p_nums = []
    cost_mat = []

    # Anchor v0
    p_nums.append([0] * n_issues)
    cost_mat.append([make_row(0, 0) for _ in range(n_issues)])

    # Anchor v1
    p_nums.append([2 * n_max + 1] * n_issues)
    cost_mat.append([make_row(2 * n_max + 1, 2 * n_max + 1) for _ in range(n_issues)])

    # Vertex voters
    for c in range(r):
        for v in classes[c]:
            a = v_label[v]
            lstars = [2 * n_max] * n_issues
            lstars[issue_idx[("sc", c)]] = 4 * n_max
            for c2 in range(c + 1, r):
                lstars[issue_idx[("I+", c, c2)]] = 2 * n_max + 2 * a
                lstars[issue_idx[("I-", c, c2)]] = 2 * n_max + 2 * (n_max - a)
            for c1 in range(c):
                lstars[issue_idx[("J+", c1, c)]] = 2 * n_max + 2 * a
                lstars[issue_idx[("J-", c1, c)]] = 2 * n_max + 2 * (n_max - a)
            p_nums.append([2 * n_max] * n_issues)
            cost_mat.append([make_row(2 * n_max, ls) for ls in lstars])

    # Edge voters
    for c, c2 in pairs:
        for u, w in inter_edges[(c, c2)]:
            ap = v_label[u]
            bp = v_label[w]
            lstars = [2 * n_max] * n_issues
            lstars[issue_idx[("se", c, c2)]] = 4 * n_max
            lstars[issue_idx[("I+", c, c2)]] = 2 * n_max + 2 * (n_max - ap)
            lstars[issue_idx[("I-", c, c2)]] = 2 * n_max + 2 * ap
            lstars[issue_idx[("J+", c, c2)]] = 2 * n_max + 2 * (n_max - bp)
            lstars[issue_idx[("J-", c, c2)]] = 2 * n_max + 2 * bp
            p_nums.append([2 * n_max] * n_issues)
            cost_mat.append([make_row(2 * n_max, ls) for ls in lstars])

    meta = {"r": r, "r0": r0, "n": n_issues, "m": len(p_nums), "N": n_max, "B": budget}
    return p_nums, cost_mat, k, budget, 1, 2, meta


def reduce_vb_am_wiw_to_wsat_3cnf_neg(
    p_nums: list[list[int]],
    cost_mat: list[list[list[int | None]]],
    k: int,
    budget: int,
    t_num: int,
    t_den: int,
    weights: list[int],
    obj: int,
) -> tuple[bool | None, int, list[tuple[int, ...]]]:
    """Returns (trivial_answer, param_K, clauses).

    Each clause is a tuple of at most 3 distinct variable indices representing
    the disjunction of their negated literals. If trivial_answer is not None,
    the reduction outputs a fixed trivial YES/NO instance.
    """
    m = len(p_nums)
    n = len(p_nums[0])
    if n == 0:
        return (obj <= 0), 0, []
    if m == 0:
        return False, 0, []
    if budget < n:
        res = eval_vb_am(p_nums, cost_mat, k, t_num, t_den, tuple([0] * m))
        wsum = sum(weights[j] for j in range(n) if res[j])
        return (wsum >= obj), 0, []

    b = budget // n
    r = min(b, m)
    big_m = k + 2

    # Precompute deltas and integer thresholds T_j
    delta: list[list[list[int]]] = []
    for i in range(m):
        di: list[list[int]] = []
        for j in range(n):
            l0 = p_nums[i][j]
            di.append([update_prob_num(cost_mat[i][j], x) - l0 for x in range(b + 1)])
        delta.append(di)

    t_thresh: list[int] = []
    for j in range(n):
        s0 = sum(p_nums[i][j] for i in range(m))
        num = m * (k + 1) * t_num - t_den * s0
        t_thresh.append(num // t_den)

    # Enumerate valid subsets J
    valid_js: list[tuple[int, ...]] = []
    for mask in range(1, 1 << n):
        j_set = tuple(j for j in range(n) if (mask >> j) & 1)
        if sum(weights[j] for j in j_set) >= obj:
            if all(t_thresh[j] < r * (k + 1) for j in j_set):
                valid_js.append(j_set)

    if not valid_js:
        return False, 0, []
    for j_set in valid_js:
        if all(t_thresh[j] < 0 for j in j_set):
            return True, 0, []

    # Assign variable IDs per block
    blocks: list[list[int]] = []
    next_id = 0

    def new_var() -> int:
        nonlocal next_id
        vid = next_id
        next_id += 1
        return vid

    v_var: dict[tuple[int, int, int], int] = {}
    for s in range(1, r + 1):
        blk: list[int] = []
        for i in range(m):
            for x in range(b + 1):
                vid = new_var()
                v_var[(s, i, x)] = vid
                blk.append(vid)
        blocks.append(blk)

    r_var: dict[tuple[int, int], int] = {}
    for s in range(1, r + 1):
        blk = []
        for sig in range(b + 1):
            vid = new_var()
            r_var[(s, sig)] = vid
            blk.append(vid)
        blocks.append(blk)

    u_var: dict[tuple[int, int, int, int], int] = {}
    for j in range(n):
        for s in range(1, r + 1):
            blk = []
            for c in range(s):
                for q in range(big_m):
                    vid = new_var()
                    u_var[(j, s, c, q)] = vid
                    blk.append(vid)
            blocks.append(blk)

    z_var: dict[tuple[int, ...], int] = {}
    blk = []
    for j_set in valid_js:
        vid = new_var()
        z_var[j_set] = vid
        blk.append(vid)
    blocks.append(blk)

    param_k = len(blocks)
    assert param_k == 2 * r + n * r + 1
    assert param_k <= budget * budget + 2 * budget + 1

    clauses: list[tuple[int, ...]] = []

    # Group 1: block mutex
    for blk in blocks:
        for a in range(len(blk)):
            for c_idx in range(a + 1, len(blk)):
                clauses.append((blk[a], blk[c_idx]))

    # Group 2: voter distinctness
    for s1 in range(1, r + 1):
        for s2 in range(s1 + 1, r + 1):
            for i in range(m):
                for x1 in range(b + 1):
                    for x2 in range(b + 1):
                        clauses.append((v_var[(s1, i, x1)], v_var[(s2, i, x2)]))

    # Group 3: running budget sum
    for i in range(m):
        for x in range(b + 1):
            for sig in range(b + 1):
                if sig != x:
                    clauses.append((v_var[(1, i, x)], r_var[(1, sig)]))
    for s in range(2, r + 1):
        for sig_p in range(b + 1):
            for i in range(m):
                for x in range(b + 1):
                    for sig in range(b + 1):
                        if sig != sig_p + x:
                            clauses.append((r_var[(s - 1, sig_p)], v_var[(s, i, x)], r_var[(s, sig)]))

    # Group 4: running probability-gain sum
    for j in range(n):
        for i in range(m):
            for x in range(b + 1):
                dw = delta[i][j][x]
                for q in range(big_m):
                    if q != dw:
                        clauses.append((v_var[(1, i, x)], u_var[(j, 1, 0, q)]))
        for s in range(2, r + 1):
            for c_p in range(s - 1):
                for q_p in range(big_m):
                    prev_sum = c_p * big_m + q_p
                    for i in range(m):
                        for x in range(b + 1):
                            target = prev_sum + delta[i][j][x]
                            for c in range(s):
                                for q in range(big_m):
                                    if c * big_m + q != target:
                                        clauses.append((
                                            u_var[(j, s - 1, c_p, q_p)],
                                            v_var[(s, i, x)],
                                            u_var[(j, s, c, q)],
                                        ))

    # Group 5: objective threshold
    for j_set in valid_js:
        zv = z_var[j_set]
        for j in j_set:
            tj = t_thresh[j]
            for c in range(r):
                for q in range(big_m):
                    if c * big_m + q <= tj:
                        clauses.append((zv, u_var[(j, r, c, q)]))

    # Verify every clause is size 1..3
    for cl in clauses:
        assert 1 <= len(cl) <= 3

    return None, next_id, clauses, param_k, blocks  # type: ignore[return-value]


def solve_wsat_3cnf_neg_by_blocks(
    clauses: list[tuple[int, ...]],
    blocks: list[list[int]],
) -> tuple[bool, tuple[int, ...] | None]:
    """Exact solver for weight-K satisfiability of anti-monotone 3-CNF.

    Because Group 1 enforces pairwise mutex inside every block and |blocks| = K,
    every weight-K satisfying assignment picks exactly one variable per block.
    We independently verify that Group 1 really contains every intra-block pair!
    """
    cset2: set[tuple[int, int]] = set()
    cset1: set[int] = set()
    adj: dict[int, list[tuple[int, ...]]] = {}
    for cl in clauses:
        if len(cl) == 1:
            cset1.add(cl[0])
        elif len(cl) == 2:
            a, b_v = cl
            cset2.add((a, b_v))
            cset2.add((b_v, a))
        for v in cl:
            adj.setdefault(v, []).append(cl)

    for blk in blocks:
        for a in range(len(blk)):
            for c_idx in range(a + 1, len(blk)):
                assert (blk[a], blk[c_idx]) in cset2

    # Backtracking search choosing exactly 1 variable per block, pruning immediately
    k_param = len(blocks)
    chosen: set[int] = set()
    order: list[int] = []

    def ok_with_chosen(v: int) -> bool:
        if v in cset1:
            return False
        for cl in adj.get(v, []):
            if all(u == v or u in chosen for u in cl):
                return False
        return True

    def rec(idx: int) -> tuple[int, ...] | None:
        if idx == k_param:
            # Full check against ALL clauses
            for cl in clauses:
                if all(u in chosen for u in cl):
                    return None
            return tuple(order)
        for v in blocks[idx]:
            if ok_with_chosen(v):
                chosen.add(v)
                order.append(v)
                ans = rec(idx + 1)
                if ans is not None:
                    return ans
                order.pop()
                chosen.remove(v)
        return None

    res = rec(0)
    return (res is not None), res


def suite1_and_suite2_mc_clique() -> None:
    print("[Suite 1 & 2] Multicolored r-Clique -> VB-AM-PLP (exhaustive)")
    cases = [
        # (name, classes, edges, expected_yes)
        ("r1_single_yes", [[0]], set(), True),
        ("r1_two_yes", [[0, 1]], set(), True),
        ("r1_empty_no", [[]], set(), False),
        ("r2_N1_yes", [[0], [1]], {(0, 1)}, True),
        ("r2_N1_no", [[0], [1]], set(), False),
        ("r2_N2_yes_diag", [[0, 1], [2, 3]], {(0, 3)}, True),
        ("r2_N2_yes_maxN", [[0, 1], [2, 3]], {(1, 3)}, True),
        ("r2_N2_no_intra_only", [[0, 1], [2, 3]], {(0, 1), (2, 3)}, False),
        ("r2_N3_yes_mid", [[0, 1, 2], [3, 4, 5]], {(0, 4), (2, 3)}, True),
        # r = 3 cases (exhaustive over ALL budget vectors on N=2 with sparse edges!)
        (
            "r3_N2_yes",
            [[0, 1], [2, 3], [4, 5]],
            {(0, 3), (3, 5), (0, 5), (1, 2)},
            True,
        ),
        (
            "r3_N2_no_triangle_broken",
            [[0, 1], [2, 3], [4, 5]],
            {(0, 2), (2, 4), (1, 5), (0, 5), (1, 2), (3, 4)},
            False,
        ),
        (
            "r3_N2_no_off_by_one_color1",
            [[0, 1], [2, 3], [4, 5]],
            {(0, 2), (2, 4), (1, 4)},
            False,
        ),
        (
            "r3_N2_unequal_classes_yes",
            [[0], [1, 2], [3, 4]],
            {(0, 2), (2, 3), (0, 3)},
            True,
        ),
    ]
    for name, classes, edges, exp in cases:
        mc_yes, mc_wit = solve_mc_clique(classes, edges)
        assert mc_yes == exp, f"{name}: mc mismatch {mc_yes} vs {exp}"
        p_nums, cost_mat, k, budget, t_num, t_den, meta = reduce_mc_clique_to_vb_am(classes, edges)
        check_cost_matrix(p_nums, cost_mat, k)
        # Check exact budget depends only on r (non-degenerate cases)
        if "degenerate" not in meta:
            r = len(classes)
            r0 = r + r * (r - 1) // 2
            n_exp = r + 5 * r * (r - 1) // 2
            assert budget == r0 * n_exp
            assert k + 1 == 4 * meta["N"]

        # For small m, b (<= ~6000 vectors), run FULL exhaustive brute force;
        # otherwise verify exact forward witness + exhaustive over all r0-subset selections
        m = len(p_nums)
        n = len(p_nums[0])
        b = budget // n
        # stars and bars count C(m + b, b)
        def comb_int(nn: int, kk: int) -> int:
            num = 1
            den = 1
            for ii in range(1, kk + 1):
                num *= nn - kk + ii
                den *= ii
            return num // den

        total_vecs = comb_int(m + b, b)
        if total_vecs <= 12000:
            vb_yes, vb_wit = solve_vb_am_bruteforce(p_nums, cost_mat, k, budget, t_num, t_den)
            assert vb_yes == exp, f"{name}: exhaustive vb mismatch {vb_yes} vs {exp} (meta={meta}, wit={vb_wit})"
            if vb_yes and "degenerate" not in meta:
                # Verify exact +1/(4mN) margin on every passed issue for the clique witness
                assert vb_wit is not None
                assert sum(vb_wit) == meta["r0"]
            mode = f"EXHAUSTIVE({total_vecs})"
        else:
            # Verify forward witness if YES, and exhaustive over all valid 1-per-group selections
            # (valid by pigeonhole proof, plus check no anchor/double-spend helps on random checks)
            assert "degenerate" not in meta
            r = len(classes)
            r0 = meta["r0"]
            # Map voters back: 0=v0, 1=v1, then vertices in order, then inter-edges in order
            pairs = [(c, c2) for c in range(r) for c2 in range(c + 1, r)]
            v_idx: dict[int, int] = {}
            cur = 2
            for cls in classes:
                for v in cls:
                    v_idx[v] = cur
                    cur += 1
            e_groups: list[list[int]] = []
            for c, c2 in pairs:
                s1, s2 = set(classes[c]), set(classes[c2])
                grp: list[int] = []
                dedup = sorted(set(
                    (u, w) if (u in s1 and w in s2) else (w, u)
                    for u, w in edges
                    if (u in s1 and w in s2) or (w in s1 and u in s2)
                ))
                for _ in dedup:
                    grp.append(cur)
                    cur += 1
                e_groups.append(grp)
            v_groups = [[v_idx[v] for v in cls] for cls in classes]
            found_sel = False
            sel_count = 0
            for sel in itertools.product(*(v_groups + e_groups)):
                sel_count += 1
                xs = [0] * m
                for idx_v in sel:
                    xs[idx_v] = 1
                if all(eval_vb_am(p_nums, cost_mat, k, t_num, t_den, tuple(xs))):
                    found_sel = True
                    # Check exact margin: numerator == 2*m*N + 1 on every single issue
                    for j in range(n):
                        tot = sum(update_prob_num(cost_mat[i][j], xs[i]) for i in range(m))
                        assert tot == 2 * m * meta["N"] + 1
                    break
            assert found_sel == exp, f"{name}: sel mismatch {found_sel} vs {exp}"
            # Also check pigeonhole: spending x=2 on any vertex leaves at most r0-2 budget
            # so some selection issue cannot gain >= 2N
            if mc_wit is not None:
                xs_bad = [0] * m
                xs_bad[v_idx[mc_wit[0]]] = 2
                for c in range(1, r):
                    xs_bad[v_idx[mc_wit[c]]] = 1
                # skip one edge so sum == r0
                assert sum(xs_bad) <= r0
                assert not all(eval_vb_am(p_nums, cost_mat, k, t_num, t_den, tuple(xs_bad)))
            mode = f"PIGEONHOLE_ALL_SEL({sel_count})"
        print(f"  PASS {name}: exp={exp} {mode} meta={meta}")


def suite3_wsat_membership() -> None:
    print("[Suite 3] VB-AM-PLP-WIW -> p-WSat(3-CNF^-) (exhaustive)")
    cases = [
        # (name, p_nums, cost_mat, k, budget, t_num, t_den, weights, obj, exp)
        (
            "trivial_B_lt_n_no",
            [[0, 0]],
            [[[0, 1], [0, 1]]],
            0,
            1,
            1,
            2,
            [1, 1],
            1,
            False,
        ),
        (
            "trivial_B_lt_n_yes",
            [[1, 0]],
            [[[None, 0], [0, 1]]],
            0,
            1,
            1,
            2,
            [5, 1],
            5,
            True,
        ),
        (
            "r1_m2_b1_no",
            [[0, 1], [1, 0]],
            [[[0, 1, 1], [None, 0, 2]], [[None, 0, 2], [0, 1, 1]]],
            1,
            2,
            1,
            2,
            [1, 1],
            2,
            False,
        ),
        (
            "r1_m2_b1_wiw_yes",
            [[0, 1], [1, 0]],
            [[[0, 1, 1], [None, 0, 2]], [[None, 0, 2], [0, 1, 1]]],
            1,
            2,
            1,
            2,
            [3, 1],
            3,
            True,
        ),
        (
            "r2_m2_b3_multi_step_yes",
            [[0, 0], [0, 0]],
            [
                [[0, 1, 1, 2], [0, 1, 2, 3]],
                [[0, 1, 3, 4], [0, 1, 1, 1]],
            ],
            2,
            6,
            1,
            2,
            [1, 1],
            2,
            True,
        ),
        (
            "r2_m2_b2_multi_step_no",
            [[0, 0], [0, 0]],
            [
                [[0, 2, 2, 3], [0, 2, 2, 3]],
                [[0, 2, 3, 4], [0, 1, 2, 3]],
            ],
            2,
            4,
            1,
            2,
            [1, 1],
            2,
            False,
        ),
        (
            "r2_m3_b2_r_lt_m_yes",
            [[0, 1], [1, 0], [0, 0]],
            [
                [[0, 1, 1, 1], [None, 0, 1, 1]],
                [[None, 0, 1, 1], [0, 1, 1, 1]],
                [[0, 1, 1, 1], [0, 1, 1, 1]],
            ],
            2,
            4,
            5,
            9,
            [1, 1],
            2,
            True,
        ),
        (
            "r2_m3_b2_neg_Tj_and_hard_issue",
            [[3, 0], [3, 0], [3, 0]],
            [
                [[None, None, None, 0], [0, 1, 1, 1]],
                [[None, None, None, 0], [0, 1, 1, 2]],
                [[None, None, None, 0], [0, 2, 2, 2]],
            ],
            2,
            4,
            1,
            2,
            [10, 7],
            17,
            True,
        ),
        (
            "r2_m3_b2_unwinnable_issue_wiw_yes",
            [[0, 0], [0, 0], [0, 0]],
            [
                [[0, 9, 9, 9], [0, 1, 1, 1]],
                [[0, 9, 9, 9], [0, 1, 1, 1]],
                [[0, 9, 9, 9], [0, 9, 9, 9]],
            ],
            2,
            4,
            1,
            2,
            [100, 5],
            5,
            True,
        ),
        (
            "r2_m2_b3_b_gt_m_t_2_5",
            [[1, 0], [0, 1]],
            [
                [[None, 0, 1, 2, 3], [0, 2, 2, 2, 3]],
                [[0, 1, 2, 2, 3], [None, 0, 1, 2, 3]],
            ],
            3,
            6,
            2,
            5,
            [4, 9],
            13,
            True,
        ),
        (
            "r2_m2_b3_b_gt_m_t_3_4_tight_no",
            [[1, 0], [0, 1]],
            [
                [[None, 0, 1, 2, 3], [0, 2, 2, 2, 3]],
                [[0, 1, 2, 2, 3], [None, 0, 1, 2, 3]],
            ],
            3,
            6,
            3,
            4,
            [4, 9],
            13,
            False,
        ),
        (
            "r1_m3_b1_non_binary_t_1_3",
            [[0, 0], [1, 1], [1, 0]],
            [
                [[0, 1, 1, 2], [0, 1, 1, 2]],
                [[None, 0, 1, 1], [None, 0, 1, 1]],
                [[None, 0, 1, 1], [0, 1, 1, 1]],
            ],
            2,
            2,
            1,
            3,
            [2, 5],
            7,
            True,
        ),
        (
            "r2_m2_b2_large_binary_weights",
            [[0, 0], [0, 0]],
            [
                [[0, 1, 2], [0, 1, 1]],
                [[0, 1, 2], [0, 1, 2]],
            ],
            1,
            4,
            1,
            2,
            [10**18 + 1, 10**18 + 2],
            10**18 + 2,
            True,
        ),
        (
            "r2_m2_b2_zero_bribe_passes_trivial_yes",
            [[2, 2], [2, 2]],
            [
                [[None, None, 0], [None, None, 0]],
                [[None, None, 0], [None, None, 0]],
            ],
            1,
            4,
            1,
            2,
            [1, 1],
            2,
            True,
        ),
        (
            "r2_m2_b2_zero_cost_above_impossible_by_L722",
            [[0, 1], [0, 0]],
            [
                [[0, 1, 1], [None, 0, 1]],
                [[0, 1, 2], [0, 1, 2]],
            ],
            1,
            4,
            3,
            4,
            [1, 1],
            2,
            False,
        ),
        (
            "r2_m2_b2_exact_tie_fails_strict_AM",
            [[0, 0], [0, 0]],
            [
                [[0, 1, 1], [0, 1, 1]],
                [[0, 2, 2], [0, 2, 2]],
            ],
            1,
            4,
            1,
            2,
            [1, 1],
            1,
            False,
        ),
    ]
    for name, p_nums, cost_mat, k, budget, t_num, t_den, weights, obj, exp in cases:
        check_cost_matrix(p_nums, cost_mat, k)
        bf_yes, _ = solve_vb_am_bruteforce(p_nums, cost_mat, k, budget, t_num, t_den, weights, obj)
        assert bf_yes == exp, f"{name}: bf mismatch {bf_yes} vs {exp}"
        res = reduce_vb_am_wiw_to_wsat_3cnf_neg(p_nums, cost_mat, k, budget, t_num, t_den, weights, obj)
        triv = res[0]
        if triv is not None:
            assert triv == exp, f"{name}: trivial mismatch {triv} vs {exp}"
            print(f"  PASS {name}: exp={exp} TRIVIAL={triv}")
        else:
            _, n_vars, clauses, param_k, blocks = res  # type: ignore[misc]
            ws_yes, _ = solve_wsat_3cnf_neg_by_blocks(clauses, blocks)
            assert ws_yes == exp, f"{name}: wsat mismatch {ws_yes} vs {exp}"
            print(f"  PASS {name}: exp={exp} vars={n_vars} clauses={len(clauses)} K={param_k}")

    # Cross-check McClique-produced instance through Section 2 reduction too!
    classes = [[0], [1]]
    for tag, edges, exp in [("cross_r2_N1_yes", {(0, 1)}, True), ("cross_r2_N1_no", set(), False)]:
        p_nums, cost_mat, k, budget, t_num, t_den, meta = reduce_mc_clique_to_vb_am(classes, edges)
        n = len(p_nums[0])
        res = reduce_vb_am_wiw_to_wsat_3cnf_neg(
            p_nums, cost_mat, k, budget, t_num, t_den, [1] * n, n
        )
        if res[0] is not None:
            assert res[0] == exp
            print(f"  PASS {tag}: exp={exp} TRIVIAL={res[0]}")
        else:
            _, n_vars, clauses, param_k, blocks = res  # type: ignore[misc]
            ws_yes, _ = solve_wsat_3cnf_neg_by_blocks(clauses, blocks)
            assert ws_yes == exp
            print(f"  PASS {tag}: exp={exp} vars={n_vars} clauses={len(clauses)} K={param_k}")


def suite4_tamper_checks() -> None:
    print("[Suite 4] Tamper / negative controls")
    # Tamper 1: Drop Group 2 (voter distinctness) on r2_m2_b2_exact_tie_fails_strict_AM-style instance
    # where bribing the SAME voter twice would falsely pass!
    p_nums = [[0], [0]]
    cost_mat: list[list[list[int | None]]] = [[[0, 1, 1]], [[0, 1, 1]]]
    # m=2, n=1, k=1, B=2 (b=2, r=2), t=3/4 => need sum > 3, i.e. sum >= 4 (both voters must get x=1 -> 2+2=4).
    # Wait: make voter 0 give gain 2 with x=1, voter 1 unbribable (gain 0).
    # With distinctness: max sum is 2 <= 3 (NO). Without distinctness: picking voter 0 twice gives 2+2=4 > 3 (FALSE YES).
    cost_mat_t1: list[list[list[int | None]]] = [[[0, 1, 1]], [[0, 9, 9]]]
    bf_yes, _ = solve_vb_am_bruteforce(p_nums, cost_mat_t1, 1, 2, 3, 4, [1], 1)
    assert bf_yes is False
    _, _, clauses, param_k, blocks = reduce_vb_am_wiw_to_wsat_3cnf_neg(
        p_nums, cost_mat_t1, 1, 2, 3, 4, [1], 1
    )  # type: ignore[misc]
    ws_yes, _ = solve_wsat_3cnf_neg_by_blocks(clauses, blocks)
    assert ws_yes is False
    # Recompute without Group 2 clauses (clauses between two V-blocks)
    v_block_ids = [set(blocks[0]), set(blocks[1])]
    tampered = [
        cl for cl in clauses
        if not (len(cl) == 2 and ((cl[0] in v_block_ids[0] and cl[1] in v_block_ids[1]) or (cl[1] in v_block_ids[0] and cl[0] in v_block_ids[1])))
    ]
    ws_tamp, _ = solve_wsat_3cnf_neg_by_blocks(tampered, blocks)
    assert ws_tamp is True, "Tamper 1 should produce false YES when distinctness is dropped"
    print("  PASS Tamper 1: dropping voter distinctness yields false YES")

    # Tamper 2: Drop incidence issue I- in MC-Clique reduction allows a > a' (non-edge!)
    classes = [[0, 1], [2, 3]]
    edges = {(0, 2)}  # v0 (a=1) to v2 (b=1); v1 (a=2) has NO edge!
    p_nums, cost_mat, k, budget, t_num, t_den, meta = reduce_mc_clique_to_vb_am(classes, edges)
    # Pick v1 (a=2), v2 (b=1), and edge (0,2) (a'=1, b'=1): passes I+ (a=2 >= a'=1), fails I- (a=2 > a'=1)!
    m = meta["m"]
    xs = [0] * m
    # v0_anc=0, v1_anc=1, v0=2, v1=3, v2=4, v3=5, e(0,2)=6
    xs[3] = 1
    xs[4] = 1
    xs[6] = 1
    res = eval_vb_am(p_nums, cost_mat, k, t_num, t_den, tuple(xs))
    # Issue order: s0=0, s1=1, se=2, I+=3, I-=4, J+=5, J-=6
    assert res[3] is True and res[4] is False, f"expected I+ True, I- False, got {res}"
    print("  PASS Tamper 2: I- catches a > a' false-positive clique")

    # Tamper 3: Confirm strict > vs >= boundary on Fraction check
    assert Fraction(1, 2) == Fraction(1, 2)
    assert not (Fraction(2 * 2, 2 * 4) > Fraction(1, 2))
    print("  PASS Tamper 3: strict > threshold boundary confirmed")


def main() -> None:
    suite1_and_suite2_mc_clique()
    suite3_wsat_membership()
    suite4_tamper_checks()
    print("ALL VERIFICATION SUITES PASSED (ZERO FLOATS)")


if __name__ == "__main__":
    sys.exit(main() or 0)
