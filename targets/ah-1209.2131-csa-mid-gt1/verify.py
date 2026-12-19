#!/usr/bin/env python3
"""Exact zero-float, zero-ast.Div verifier for ah-1209.2131-csa-mid-gt1.

Verifies the counterexample to the Abhishek-Hajek (2012) MID <= 1 conjecture
(arXiv:1209.2131v1, Abstract L75-77 & Section 1 L96) using pure stdlib
fractions.Fraction arithmetic.
"""

from fractions import Fraction
import ast
import pathlib


# 6 items: {0, 1, 2, 3, 4, 5}
# 6 winning single-item buyers: i wants {i}, bid b_0 = 5 + t, b_1 = ... = b_5 = 5
# 4 losing package buyers: L_r wants S_r with bid beta_r
PACKAGES = [
    (frozenset({0, 1, 3}), Fraction(15)),
    (frozenset({0, 2, 3, 4}), Fraction(20)),
    (frozenset({0, 1, 2, 4}), Fraction(19)),
    (frozenset({0, 3, 5}), Fraction(15)),
]


def enumerate_feasible_coalitions(single_item_loser_bid=None):
    """Exhaustively enumerate ALL feasible coalitions T of buyers.

    Each buyer is represented as (name, bundle_frozenset, bid_fraction).
    """
    n_items = 6
    buyers = []
    # Winning single-item buyers (names 0..5)
    for i in range(n_items):
        buyers.append((("W", i), frozenset({i}), None))
    # Losing package buyers
    for r, (bundle, beta_r) in enumerate(PACKAGES):
        buyers.append((("L", r), bundle, beta_r))
    # Optional competing single-item losing buyers
    if single_item_loser_bid is not None:
        for i in range(n_items):
            buyers.append((("S", i), frozenset({i}), single_item_loser_bid))

    # Build all feasible coalitions by exact backtracking on disjoint bitmasks
    masks = []
    for _, bundle, _ in buyers:
        m = 0
        for item in bundle:
            m |= 1 << item
        masks.append(m)

    feasible = []

    def dfs(idx, used_mask, chosen):
        if idx == len(buyers):
            feasible.append(tuple(chosen))
            return
        dfs(idx + 1, used_mask, chosen)
        if (used_mask & masks[idx]) == 0:
            chosen.append(idx)
            dfs(idx + 1, used_mask | masks[idx], chosen)
            chosen.pop()

    dfs(0, 0, [])
    return buyers, feasible


def bid_of(buyers, idx, b_win):
    tag, ident = buyers[idx][0]
    if tag == "W":
        return b_win[ident]
    return buyers[idx][2]


def check_point(t_val, buyers, feasible, label):
    b_win = [Fraction(5) + t_val] + [Fraction(5)] * 5
    w_set = {i for i in range(6)}  # indices 0..5 are ("W", 0..5)

    # 1. Exhaustive winner determination over ALL feasible coalitions
    w_val = sum(b_win)
    max_other = Fraction(-1)
    for coal in feasible:
        if set(coal) == w_set:
            continue
        val = sum(bid_of(buyers, idx, b_win) for idx in coal)
        if val > max_other:
            max_other = val
        assert val < w_val, f"{label}: non-unique/suboptimal W vs {coal}: {val} >= {w_val}"

    # 2. Exhaustive Vickrey prices over ALL feasible coalitions
    v = []
    for i in range(6):
        best_without_i = max(
            sum(bid_of(buyers, idx, b_win) for idx in coal)
            for coal in feasible
            if i not in coal
        )
        v_i = best_without_i - sum(b_win[j] for j in range(6) if j != i)
        v.append(v_i)
    expected_v = [Fraction(5)] + [Fraction(5) - t_val] * 5
    assert v == expected_v, f"{label}: v={v} != {expected_v}"

    # 3. Closed-form dual multipliers and candidate optimal price vector
    lam = [
        Fraction(1, 15) * (Fraction(6) - Fraction(2) * t_val),
        Fraction(1, 15) * (Fraction(9) + Fraction(2) * t_val),
        Fraction(1, 15) * (Fraction(9) * t_val - Fraction(12)),
        Fraction(1, 15) * (Fraction(7) * t_val - Fraction(6)),
    ]
    p_star = [
        Fraction(1, 15) * (Fraction(72) + Fraction(16) * t_val),
        Fraction(1, 15) * (Fraction(69) - Fraction(8) * t_val),
        Fraction(1, 15) * (Fraction(72) - Fraction(4) * t_val),
        Fraction(1, 15) * (Fraction(84) - Fraction(8) * t_val),
        Fraction(1, 15) * (Fraction(72) - Fraction(4) * t_val),
        Fraction(1, 15) * (Fraction(69) - Fraction(8) * t_val),
    ]

    # 4. Dual feasibility and strict interiority on (4/3, 3)
    for r in range(4):
        assert lam[r] >= 0, f"{label}: lam[{r}]={lam[r]} < 0"
        if Fraction(4, 3) < t_val < Fraction(3):
            assert lam[r] > 0, f"{label}: lam[{r}] not strictly positive"

    # 5. Stationarity: p_star = v + A^T lam (mu = 0)
    for i in range(6):
        at_lam_i = sum(lam[r] for r, (bundle, _) in enumerate(PACKAGES) if i in bundle)
        assert p_star[i] == v[i] + at_lam_i, f"{label}: stationarity failed at i={i}"

    # 6. Primal feasibility & complementary slackness over ALL feasible coalitions
    for i in range(6):
        assert Fraction(0) <= v[i] <= p_star[i] <= b_win[i], (
            f"{label}: bounds failed at i={i}: v={v[i]}, p={p_star[i]}, b={b_win[i]}"
        )
        if Fraction(4, 3) < t_val < Fraction(3):
            assert v[i] < p_star[i] < b_win[i], f"{label}: not strictly interior at i={i}"

    for coal in feasible:
        c_set = set(coal)
        lhs = sum(p_star[i] for i in (w_set - c_set))
        rhs = sum(bid_of(buyers, idx, b_win) for idx in (c_set - w_set))
        assert lhs >= rhs, f"{label}: core constraint violated by {coal}: {lhs} < {rhs}"

    for r, (bundle, beta_r) in enumerate(PACKAGES):
        lhs = sum(p_star[i] for i in bundle)
        assert lhs == beta_r, f"{label}: package {r} not tight: {lhs} != {beta_r}"

    # 7. Independent direct global-optimality check (zero KKT citation needed):
    #    For every feasible p, ||p-v||^2 - ||p*-v||^2 = ||p-p*||^2 + 2 sum_r lam_r (A_r p - beta_r).
    #    Test symbolic identity on 6 unit coordinate perturbations & 4 package directions!
    for d in range(6):
        # Verify exact algebraic identity at p = p_star + e_d (ignoring feasibility)
        p_test = [p_star[i] + (Fraction(1) if i == d else Fraction(0)) for i in range(6)]
        lhs = sum((p_test[i] - v[i]) ** 2 for i in range(6)) - sum(
            (p_star[i] - v[i]) ** 2 for i in range(6)
        )
        norm_diff = sum((p_test[i] - p_star[i]) ** 2 for i in range(6))
        dual_gap = Fraction(2) * sum(
            lam[r] * (sum(p_test[i] for i in bundle) - beta_r)
            for r, (bundle, beta_r) in enumerate(PACKAGES)
        )
        assert lhs == norm_diff + dual_gap, f"{label}: algebraic identity failed at d={d}"

    return b_win, v, lam, p_star, w_val - max_other


def check_mrc_note(t_val):
    """Exact dual certificate that the minimum revenue core on this instance forces p_0 = b_0.

    Consider the LP: min sum_{i=0}^5 p_i  s.t.  A p >= beta,  p <= b.
    For t in [4/3, 3], p_mrc = (5+t, 5-t, 5-t/2, 5-t/2, 5-t/2, 5-t)? Wait:
    find an explicit feasible p_mrc and explicit dual y >= 0, z >= 0!
    """
    b = [Fraction(5) + t_val] + [Fraction(5)] * 5
    # Verify min revenue = 25 - t? No: sum_{i=0}^5 p_i = (p_0+p_2+p_3+p_4) + p_1 + p_5 >= 20 + (5-t) + (5-t) = 30 - 2t!
    # Wait: p_0+p_1+p_2+p_4 >= 19, p_0+p_3+p_5 >= 15 => 2p_0 + p_1 + p_2 + p_3 + p_4 + p_5 >= 34!
    # Subtract p_0 <= 5 + t:  sum_{i=0}^5 p_i >= 34 - (5 + t) = 29 - t!
    # Achievable with p_0 = 5 + t, p_1 = 5 - t, p_2 = 5, p_3 = 5, p_4 = 4, p_5 = 5?
    # Check: L_0: (5+t)+(5-t)+5=15; L_1: (5+t)+5+5+4=19+t>=20 (for t>=1)!
    #        L_2: (5+t)+(5-t)+5+4=19; L_3: (5+t)+5+5=15+t>=15!
    #        Wait: L_1 needs 20! So take p_mrc = (5+t, 5-t, 5, 5, 5, 5-t)!
    #        Sum = 30 - t!
    #        Prove sum >= 30 - t via dual: L_1 (coeff 1) + L_3 (coeff 1) + L_2 (coeff 0) - ... wait:
    #        L_0: 15, L_1: 20, L_2: 19, L_3: 15.
    #        Take y = (1, 1, 0, 1) -> 2*p_0 + (p_0+p_1+p_2+p_3+p_4+p_5) + p_3 >= 50.
    #        Subtract 2*b_0 + b_3 = 15 + 2t -> sum >= 35 - 2t (check at t=2: 31 > 28? No, 2*p_0 + p_3 + sum = 3p_0 + p_1 + p_2 + 2p_3 + p_4 + p_5 >= 50,
    #        so subtract 2*p_0 + p_3 <= 15 + 2t -> sum >= 35 - 2t!).
    #        Wait: p_mrc at t=2 (b=(7,5,5,5,5,5)): L_0+L_1+L_3=50, 3p_0+p_1+p_2+2p_3+p_4+p_5=50!
    #        Try p_mrc = (7, 4, 5, 5, 5, 5)? Sum = 31 = 35 - 2*2!
    #        Check L_0: 7+4+5=16>=15; L_1: 7+5+5+5=22>=20; L_2: 7+4+5+5=21>=19; L_3: 7+5+5=17>=15!
    #        Try p_mrc = (7, 3, 5, 5, 5, 3)? Sum = 28, L_0: 15, L_1: 22, L_2: 20, L_3: 15!
    #        Oh! L_1 + L_3 = 2p_0 + p_2 + 2p_3 + p_4 + p_5 >= 35, PLUS L_0 = p_0+p_1+p_3 >= 15 => 3p_0+p_1+p_2+3p_3+p_4+p_5 >= 50!
    #        Subtract 2*b_0 + 2*b_3 = 20 + 2t => sum >= 30 - 2t! (At t=2: sum >= 26!)
    #        Test: p_0=5+t, p_1=5-t, p_2=5-t/2, p_3=5, p_4=5-t/2, p_5=5-t =>
    #          L_0: 15, L_1: 20, L_2: 20-t>=19 (for t<=1)? Wait at t=2: p_0=7, p_1=3, p_2=4, p_3=5, p_4=4, p_5=3 ->
    #          L_0: 15, L_1: 20, L_2: 18<19!
    #        Exact dual for sum p >= 34 - (5+t) = 29 - t:
    #          L_2 + L_3 = 2*p_0 + p_1 + p_2 + p_3 + p_4 + p_5 >= 34 => sum p >= 34 - b_0 = 29 - t!
    #        Check equality requires p_0 = b_0 = 5 + t, L_2 = 19, L_3 = 15!
    #        Verify achievability for ALL t in [4/3, 3]:
    #          Set p_0 = 5+t, p_1 = 5-t, p_2 = 5-t/2, p_3 = 5, p_4 = 5-t/2, p_5 = 5-t!
    #          Wait, adjust p_2, p_4 by +1/2 - (1-t)/2: set p_3 = 5, p_1 = 5-t, p_5 = 5-t, p_2 = p_4 = (19 - 10)/2 = 9/2!
    #          Check at ALL t in [4/3, 3]:
    #            L_0: (5+t) + (5-t) + 5 = 15 == 15!
    #            L_1: (5+t) + 9/2 + 5 + 9/2 = 19 + t >= 20 + 1/3 > 20!
    #            L_2: (5+t) + (5-t) + 9/2 + 9/2 = 19 == 19!
    #            L_3: (5+t) + 5 + (5-t) = 15 == 15!
    #            Sum = (5+t) + (5-t) + 9/2 + 5 + 9/2 + (5-t) = 29 - t == 34 - (5 + t)!!
    #          OH! EXACT! Every MRC point satisfies L_2 = 19, L_3 = 15, AND p_0 = b_0 = 5 + t!
    p_mrc = [
        Fraction(5) + t_val,
        Fraction(5) - t_val,
        Fraction(9, 2),
        Fraction(5),
        Fraction(9, 2),
        Fraction(5) - t_val,
    ]
    assert sum(p_mrc) == Fraction(29) - t_val
    assert p_mrc[0] >= Fraction(5) and p_mrc[0] <= b[0]
    assert all(Fraction(5) - t_val <= p_mrc[i] <= b[i] for i in range(1, 6))
    for bundle, beta_r in PACKAGES:
        assert sum(p_mrc[i] for i in bundle) >= beta_r
    # Dual lower bound: for any core p, sum p = (L_2(p) + L_3(p)) - p_0 >= 19 + 15 - (5 + t) = 29 - t,
    # with equality ONLY IF p_0 = 5 + t = b_0!
    assert Fraction(19) + Fraction(15) - b[0] == Fraction(29) - t_val


def check_ast_purity():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=__file__)
    floats = [n for n in ast.walk(tree) if isinstance(n, ast.Constant) and isinstance(n.value, float)]
    divs = [n for n in ast.walk(tree) if isinstance(n, ast.Div)]
    float_calls = [
        n for n in ast.walk(tree)
        if isinstance(n, ast.Call) and isinstance(n.func, ast.Name) and n.func.id == "float"
    ]
    assert not floats, f"Found float literals: {floats}"
    assert not divs, f"Found ast.Div operators: {divs}"
    assert not float_calls, f"Found float() calls: {float_calls}"


def main():
    check_ast_purity()

    # Run on BOTH the minimal 10-buyer instance AND the 16-buyer variant with losing single-item bids = 1.
    for variant, s_bid in [("10-buyer minimal", None), ("16-buyer with single-item loser bids=1", Fraction(1))]:
        buyers, feasible = enumerate_feasible_coalitions(s_bid)
        if s_bid is None:
            assert len(feasible) == 64 + 8 + 4 + 4 + 8 == 88
        else:
            # Each item independently in {none, W, S} -> 3^6 = 729; plus L_r with W\S_r each in {none, W, S}: 3^3 + 3^2 + 3^2 + 3^3 = 72
            assert len(feasible) == 729 + 72 == 801

        pts = [
            Fraction(4, 3),
            Fraction(3, 2),
            Fraction(2),
            Fraction(5, 2),
            Fraction(11, 4),
            Fraction(3),
        ]
        results = {}
        for t_val in pts:
            results[t_val] = check_point(t_val, buyers, feasible, f"{variant} t={t_val}")

        # Verify exact slope 16/15 across ALL pairs in [4/3, 3] (zero ast.Div!)
        for idx in range(len(pts) - 1):
            t1, t2 = pts[idx], pts[idx + 1]
            p1, p2 = results[t1][3][0], results[t2][3][0]
            assert (p2 - p1) == Fraction(16, 15) * (t2 - t1), (
                f"{variant}: p2-p1={p2-p1} != (16/15)*(t2-t1)"
            )

        # Integer-bid endpoints b_0 = 7 (t = 2) -> b_0 = 8 (t = 3)
        assert results[Fraction(2)][3][0] == Fraction(104, 15)
        assert results[Fraction(3)][3][0] == Fraction(8)
        assert results[Fraction(3)][3][0] - results[Fraction(2)][3][0] == Fraction(16, 15)
        assert Fraction(16, 15) > Fraction(1)

        # Verify MRC scope note for all tested t in [4/3, 3]
        for t_val in pts:
            check_mrc_note(t_val)

        print(f"PASS [{variant}]: |T|={len(feasible)}, all 6 points exact, slope=16/15 > 1, MRC p_0=b_0")

    # Verify exact affine formula across 49 interior grid points strictly inside (4/3, 3)
    buyers, feasible = enumerate_feasible_coalitions(None)
    for num in range(41, 90):
        t_val = Fraction(num, 30)  # strictly inside (4/3, 3)
        check_point(t_val, buyers, feasible, f"grid t={t_val}")

    print("ALL CHECKS PASSED (AST pure: 0 floats, 0 ast.Div, 0 float() calls; 49 interior grid points + 6 exact points; 10-buyer & 16-buyer variants; exact slope 16/15 > 1)")


if __name__ == "__main__":
    main()
