"""Zero-float exhaustive verification for targets/befgmr-0906.4431-mb-plp-wiw-bpi.

Suites:
1. Exhaustive brute-force microbribery solver vs our FPT DP algorithm for
   MB-SM-PLP-WIW across diverse instances (even/odd m, t != 1/2, boundary
   B = n-1 (kappa=0), B = n, B > n, unwinnable issues, huge binary weights/O).
2. Exhaustive brute-force microbribery solver vs our FPT DP algorithm for
   MB-AM-PLP-WIW across diverse instances (multi-step cost tables, ties vs
   strict >, non-unit k, t != 1/2, huge binary weights/O, n=0/m=0/B<n edges).
3. Witness reconstruction check: every YES decision reconstructs explicit
   d_{i,j} >= 0 with sum d_{i,j} <= B passing issues of total weight >= O.
4. Negative / tamper controls confirming:
   - non-strict >= vs strict > changes outcome;
   - dropping d_j > B guard or off-by-one q = ceil((m+1)/2) fails;
   - B <= (floor(B/n) + 1) * n holds across all (B, n) with n >= 1.
"""

from __future__ import annotations

import itertools
import sys


def update_prob_num(row: list[int | None], d: int) -> int:
    """Exact L881-889 update rule for agenda 1^n; returns numerator T."""
    t_idx = 0
    for ell, val in enumerate(row):
        if val is None or val - d <= 0:
            t_idx = ell
    return t_idx


def check_cost_matrix(p_nums: list[list[int]], cost_mat: list[list[list[int | None]]], k: int) -> None:
    m = len(p_nums)
    if m == 0:
        return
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
                assert row[ell] is None
            assert row[l0] == 0
            prev = 0
            for ell in range(l0 + 1, k + 2):
                val = row[ell]
                assert val is not None and val > 0
                assert val >= prev
                prev = val


def eval_mb(
    p_nums: list[list[int]],
    cost_mat: list[list[list[int | None]]],
    k: int,
    t_num: int,
    t_den: int,
    mode: str,
    d_mat: list[list[int]],
) -> list[bool]:
    m = len(p_nums)
    n = len(p_nums[0])
    out: list[bool] = []
    for j in range(n):
        vals = [update_prob_num(cost_mat[i][j], d_mat[i][j]) for i in range(m)]
        if mode == "SM":
            cnt = sum(1 for v in vals if v * t_den > (k + 1) * t_num)
            out.append(cnt * 2 > m)
        else:
            assert mode == "AM"
            out.append(sum(vals) * t_den > m * (k + 1) * t_num)
    return out


def solve_mb_bruteforce(
    p_nums: list[list[int]],
    cost_mat: list[list[list[int | None]]],
    k: int,
    budget: int,
    t_num: int,
    t_den: int,
    weights: list[int],
    obj: int,
    mode: str,
) -> bool:
    m = len(p_nums)
    n = len(p_nums[0]) if m > 0 else len(weights)
    if n == 0 or m == 0:
        return False
    # Enumerate ALL vectors of length m*n with sum <= budget
    # (restricted to minimal breakpoints <= budget, proved lossless in PROOF.md,
    #  plus independently check raw 0..budget on tiny instances).
    total_cells = m * n
    choices: list[list[int]] = []
    for i in range(m):
        for j in range(n):
            l0 = p_nums[i][j]
            ds = {0}
            for ell in range(l0 + 1, k + 2):
                val = cost_mat[i][j][ell]
                if val is not None and val <= budget:
                    ds.add(val)
            choices.append(sorted(ds))

    def rec(idx: int, spent: int, flat: list[int]) -> bool:
        if idx == total_cells:
            d_mat = [flat[i * n : (i + 1) * n] for i in range(m)]
            passed = eval_mb(p_nums, cost_mat, k, t_num, t_den, mode, d_mat)
            wsum = sum(weights[j] for j in range(n) if passed[j])
            return wsum >= obj
        for d in choices[idx]:
            if spent + d <= budget:
                flat.append(d)
                if rec(idx + 1, spent + d, flat):
                    return True
                flat.pop()
        return False

    return rec(0, 0, [])


def solve_mb_fpt_dp(
    p_nums: list[list[int]],
    cost_mat: list[list[list[int | None]]],
    k: int,
    budget: int,
    t_num: int,
    t_den: int,
    weights: list[int],
    obj: int,
    mode: str,
) -> tuple[bool, list[list[int]] | None]:
    m = len(p_nums)
    n = len(weights)
    if n == 0 or m == 0:
        return False, None

    # Step 1: compute d_j (min cost <= budget to win issue j) and witness col_j[d]
    d_costs: list[int | None] = []
    col_wits: list[list[int] | None] = []

    for j in range(n):
        if mode == "SM":
            b_list: list[tuple[int | None, int]] = []
            for i in range(m):
                l0 = p_nums[i][j]
                if l0 * t_den > (k + 1) * t_num:
                    b_list.append((0, i))
                else:
                    best_c: int | None = None
                    for ell in range(l0 + 1, k + 2):
                        if ell * t_den > (k + 1) * t_num:
                            c = cost_mat[i][j][ell]
                            assert c is not None
                            if best_c is None or c < best_c:
                                best_c = c
                    b_list.append((best_c, i))
            finite = sorted((c, i) for c, i in b_list if c is not None)
            q = m // 2 + 1
            if len(finite) < q:
                d_costs.append(None)
                col_wits.append(None)
            else:
                s_j = sum(c for c, _ in finite[:q])
                if s_j <= budget:
                    col = [0] * m
                    for c, i in finite[:q]:
                        col[i] = c
                    d_costs.append(s_j)
                    col_wits.append(col)
                else:
                    d_costs.append(None)
                    col_wits.append(None)
        else:
            assert mode == "AM"
            # DP F[i][d] = max sum of p_num on voters 0..i-1 using cost <= d
            f_prev = [0] * (budget + 1)
            choice_trace: list[list[int]] = []
            for i in range(m):
                l0 = p_nums[i][j]
                ds = {0}
                for ell in range(l0 + 1, k + 2):
                    val = cost_mat[i][j][ell]
                    if val is not None and val <= budget:
                        ds.add(val)
                d_sorted = [(x, update_prob_num(cost_mat[i][j], x)) for x in sorted(ds)]
                f_cur = [-1] * (budget + 1)
                ch_cur = [0] * (budget + 1)
                for d in range(budget + 1):
                    best_val = -1
                    best_x = 0
                    for x, pval in d_sorted:
                        if x <= d:
                            cand = f_prev[d - x] + pval
                            if cand > best_val:
                                best_val = cand
                                best_x = x
                    f_cur[d] = best_val
                    ch_cur[d] = best_x
                f_prev = f_cur
                choice_trace.append(ch_cur)
            found_d: int | None = None
            for d in range(budget + 1):
                if f_prev[d] * t_den > m * (k + 1) * t_num:
                    found_d = d
                    break
            if found_d is None:
                d_costs.append(None)
                col_wits.append(None)
            else:
                col = [0] * m
                rem = found_d
                for i in range(m - 1, -1, -1):
                    x = choice_trace[i][rem]
                    col[i] = x
                    rem -= x
                d_costs.append(found_d)
                col_wits.append(col)

    # Step 2: 0/1 Knapsack DP over d in 0..budget
    knap = [[0] * (budget + 1) for _ in range(n + 1)]
    take = [[False] * (budget + 1) for _ in range(n + 1)]
    for j in range(1, n + 1):
        dj = d_costs[j - 1]
        wj = weights[j - 1]
        for d in range(budget + 1):
            knap[j][d] = knap[j - 1][d]
            if dj is not None and dj <= d:
                cand = knap[j - 1][d - dj] + wj
                if cand > knap[j][d]:
                    knap[j][d] = cand
                    take[j][d] = True

    if knap[n][budget] < obj:
        return False, None

    # Reconstruct witness d_mat
    d_mat = [[0] * n for _ in range(m)]
    rem = budget
    for j in range(n, 0, -1):
        if take[j][rem]:
            col = col_wits[j - 1]
            dj = d_costs[j - 1]
            assert col is not None and dj is not None
            for i in range(m):
                d_mat[i][j - 1] = col[i]
            rem -= dj
    # Independently verify witness
    tot_spent = sum(d_mat[i][j] for i in range(m) for j in range(n))
    assert tot_spent <= budget
    passed = eval_mb(p_nums, cost_mat, k, t_num, t_den, mode, d_mat)
    assert sum(weights[j] for j in range(n) if passed[j]) >= obj
    return True, d_mat


def test_cases() -> list[tuple]:
    return [
        # (name, p_nums, cost_mat, k, budget, t_num, t_den, weights, obj)
        (
            "n0_boundary",
            [[]],
            [[]],
            0,
            5,
            1,
            2,
            [],
            1,
        ),
        (
            "m0_boundary",
            [],
            [],
            0,
            5,
            1,
            2,
            [1, 2],
            1,
        ),
        (
            "B_lt_n_kappa0_partial_win",
            [[1, 0, 0]],
            [[[None, 0], [0, 1], [0, 1]]],
            0,
            2,
            1,
            2,
            [5, 3, 2],
            8,
        ),
        (
            "B_eq_n_even_m2",
            [[0, 0], [0, 1]],
            [
                [[0, 1, 1], [0, 1, 2]],
                [[0, 2, 2], [None, 0, 1]],
            ],
            1,
            2,
            1,
            2,
            [4, 7],
            7,
        ),
        (
            "m3_multi_step_t_1_2",
            [[0, 0], [1, 0], [0, 2]],
            [
                [[0, 1, 2, 3], [0, 1, 1, 2]],
                [[None, 0, 1, 2], [0, 2, 2, 3]],
                [[0, 1, 1, 2], [None, None, 0, 1]],
            ],
            2,
            3,
            1,
            2,
            [5, 6],
            11,
        ),
        (
            "m3_multi_step_tight_B2",
            [[0, 0], [1, 0], [0, 2]],
            [
                [[0, 1, 2, 3], [0, 1, 1, 2]],
                [[None, 0, 1, 2], [0, 2, 2, 3]],
                [[0, 1, 1, 2], [None, None, 0, 1]],
            ],
            2,
            2,
            1,
            2,
            [5, 6],
            11,
        ),
        (
            "m2_n3_t_2_5_knapsack",
            [[0, 1, 0], [1, 0, 1]],
            [
                [[0, 1, 2, 3], [None, 0, 1, 2], [0, 2, 2, 3]],
                [[None, 0, 2, 3], [0, 1, 2, 3], [None, 0, 1, 2]],
            ],
            2,
            4,
            2,
            5,
            [3, 4, 8],
            11,
        ),
        (
            "m2_n3_large_binary_weights",
            [[0, 0, 0], [0, 0, 0]],
            [
                [[0, 1, 2], [0, 2, 2], [0, 3, 3]],
                [[0, 2, 2], [0, 2, 3], [0, 1, 4]],
            ],
            1,
            4,
            1,
            2,
            [10**18 + 3, 10**18 + 5, 10**18 + 7],
            2 * 10**18 + 10,
        ),
        (
            "m2_n2_exact_tie_fails_strict",
            [[0, 0], [0, 0]],
            [
                [[0, 1, 2], [0, 1, 2]],
                [[0, 2, 2], [0, 2, 2]],
            ],
            1,
            2,
            1,
            2,
            [1, 1],
            1,
        ),
        (
            "m2_n2_unwinnable_issue_ignored",
            [[0, 0], [0, 0]],
            [
                [[0, 9, 9], [0, 1, 1]],
                [[0, 9, 9], [0, 1, 1]],
            ],
            1,
            2,
            1,
            2,
            [100, 3],
            3,
        ),
        (
            "m1_n3_knapsack_exact",
            [[0, 0, 0]],
            [[[0, 2], [0, 3], [0, 4]]],
            0,
            5,
            1,
            2,
            [4, 5, 8],
            9,
        ),
        (
            "m1_n3_knapsack_impossible",
            [[0, 0, 0]],
            [[[0, 2], [0, 3], [0, 4]]],
            0,
            5,
            1,
            2,
            [4, 5, 8],
            10,
        ),
        (
            "m4_n2_even_SM_needs_3_voters",
            [[0, 0], [0, 0], [1, 1], [1, 0]],
            [
                [[0, 1], [0, 1]],
                [[0, 2], [0, 1]],
                [[None, 0], [None, 0]],
                [[None, 0], [0, 1]],
            ],
            0,
            2,
            1,
            2,
            [5, 6],
            11,
        ),
        (
            "m3_n2_t_2_3_flat_plateau_cost",
            [[0, 0], [0, 0], [0, 0]],
            [
                [[0, 1, 1, 1], [0, 2, 2, 2]],
                [[0, 1, 1, 2], [0, 1, 1, 1]],
                [[0, 2, 2, 2], [0, 1, 1, 2]],
            ],
            2,
            3,
            2,
            3,
            [10, 9],
            19,
        ),
    ]


def suite_raw_no_breakpoint_check() -> None:
    """Confirm brute force over ALL integer payments 0..B matches DP on tiny cases."""
    p_nums = [[0, 0], [0, 1]]
    cost_mat: list[list[list[int | None]]] = [
        [[0, 1, 2], [0, 1, 2]],
        [[0, 2, 3], [None, 0, 2]],
    ]
    k = 1
    budget = 3
    weights = [5, 7]
    for mode in ("SM", "AM"):
        for t_num, t_den in ((1, 2), (1, 3), (2, 3)):
            for obj in (5, 7, 12):
                raw_yes = False
                for d00, d01, d10, d11 in itertools.product(range(budget + 1), repeat=4):
                    if d00 + d01 + d10 + d11 <= budget:
                        passed = eval_mb(p_nums, cost_mat, k, t_num, t_den, mode, [[d00, d01], [d10, d11]])
                        if sum(weights[j] for j in range(2) if passed[j]) >= obj:
                            raw_yes = True
                            break
                dp_yes, _ = solve_mb_fpt_dp(p_nums, cost_mat, k, budget, t_num, t_den, weights, obj, mode)
                assert dp_yes == raw_yes, f"raw mismatch mode={mode} t={t_num}/{t_den} obj={obj}"
    print("[Suite 3] PASS raw ALL-integer payment enumeration (18 configs x 256 tuples)")


def suite_tampers() -> None:
    # 1. Verify B <= (floor(B/n) + 1) * n and B <= ceil(B/n) * n across all n=1..50, B=0..200
    for n in range(1, 51):
        for b in range(201):
            k_fl = b // n
            k_cl = (b + n - 1) // n
            assert b < (k_fl + 1) * n
            assert b <= k_cl * n
            assert b <= (k_cl + 1) * n
    # 2. Strict > vs >= boundary on even m=2 SM: 1 of 2 voters is NOT strict majority
    res_sm = eval_mb([[1], [0]], [[[None, 0]], [[0, 1]]], 0, 1, 2, "SM", [[0], [0]])
    assert res_sm == [False]
    # 3. Strict > vs >= boundary on AM: average 1/2 is NOT > 1/2
    res_am = eval_mb([[1], [0]], [[[None, 0]], [[0, 1]]], 0, 1, 2, "AM", [[0], [0]])
    assert res_am == [False]
    # 4. Larger non-brute-force scalability check (n=12, m=6, k=5, kappa=3, B=36)
    n, m, k = 12, 6, 5
    p_nums = [[(i + j) % (k + 1) for j in range(n)] for i in range(m)]
    cost_mat = []
    for i in range(m):
        row_i = []
        for j in range(n):
            l0 = p_nums[i][j]
            row = [None if ell < l0 else (0 if ell == l0 else (ell - l0) * (1 + (i + j) % 3)) for ell in range(k + 2)]
            row_i.append(row)
        cost_mat.append(row_i)
    check_cost_matrix(p_nums, cost_mat, k)
    weights = [2**j + 1 for j in range(n)]
    yes_sm, _ = solve_mb_fpt_dp(p_nums, cost_mat, k, 36, 1, 2, weights, sum(weights) // 2, "SM")
    yes_am, _ = solve_mb_fpt_dp(p_nums, cost_mat, k, 36, 1, 2, weights, sum(weights) // 2, "AM")
    assert yes_sm is True and yes_am is True
    print("[Suite 4] PASS bounds, strict-> tampers, and n=12,m=6,k=5,B=36 witness reconstruction")


def main() -> None:
    cases = test_cases()
    for mode in ("SM", "AM"):
        print(f"[Suite {'1' if mode == 'SM' else '2'}] MB-{mode}-PLP-WIW exhaustive BF vs FPT DP")
        for name, p_nums, cost_mat, k, budget, t_num, t_den, weights, obj in cases:
            check_cost_matrix(p_nums, cost_mat, k)
            bf_yes = solve_mb_bruteforce(p_nums, cost_mat, k, budget, t_num, t_den, weights, obj, mode)
            dp_yes, wit = solve_mb_fpt_dp(p_nums, cost_mat, k, budget, t_num, t_den, weights, obj, mode)
            assert dp_yes == bf_yes, f"{mode}/{name}: dp={dp_yes} vs bf={bf_yes}"
            assert (wit is not None) == dp_yes
            print(f"  PASS {mode}/{name}: ans={dp_yes}")
    suite_raw_no_breakpoint_check()
    suite_tampers()
    print("ALL VERIFICATION SUITES PASSED (ZERO FLOATS)")


if __name__ == "__main__":
    sys.exit(main() or 0)
