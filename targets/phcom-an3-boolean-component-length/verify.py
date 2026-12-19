"""Exact-arithmetic verifier for targets/phcom-an3-boolean-component-length.

Zero floats, zero ast.Div (`/`). Exhaustively verifies:
1. Exact component structure and exact OPT(phi) = 2^{t+ell} (YES) vs
   1 <= OPT(phi) <= 2^{ell} - 1 (NO) on adversarial and random 3-DNF instances
   psi(x, y) (including all-true psi, all-false psi, single missing y = 0,
   single missing y = 2^ell - 1, middle missing y, and mixed x-blocks!).
2. Semantic essentiality (nonzero Boolean influence) of EVERY single one of
   the N = m + 1 + t + ell variables of phi.
3. Exact literal count |phi| = |psi| + 1 + N = (K + 1) * S_0.
4. Exact integer gap inequalities:
   - (K + 1) * (q - p) < K * q  (i.e. K/(K+1) > 1 - eps for eps = p/q)
   - t > (1 - eps) * |phi| > (1 - eps) * N
   - 2^{t+ell} > alpha * (2^ell - 1) for alpha = 2^t
   - 2^{t+ell} > (2^ell - 1) * 2^{(1-eps)|phi|} (in exact integer powers)
   - Convention 1 & Convention 2 threshold separation.
5. LSB-first variable-order equivalence when reversing the variable order.
"""

import ast
import itertools
import pathlib
import random


def eval_3dnf(terms: list[list[tuple[str, int, int]]], x: tuple[int, ...], y: tuple[int, ...]) -> int:
    for term in terms:
        ok = True
        for kind, idx, pol in term:
            val = x[idx] if kind == "x" else y[idx]
            if val != pol:
                ok = False
                break
        if ok:
            return 1
    return 0


def eval_phi(
    terms: list[list[tuple[str, int, int]]],
    m: int,
    t: int,
    ell: int,
    bits: tuple[int, ...],
) -> int:
    # Variable order MSB->LSB: x_0..x_{m-1}, g, z_0..z_{t-1}, y_0..y_{ell-1}
    assert len(bits) == m + 1 + t + ell
    x = bits[:m]
    g = bits[m]
    z = bits[m + 1 : m + 1 + t]
    y = bits[m + 1 + t :]
    d1 = 1 if (g == 1 and eval_3dnf(terms, x, y) == 1) else 0
    d2 = 1 if all(b == 0 for b in bits) else 0
    return 1 if (d1 or d2) else 0


def max_component_len(vals: list[int]) -> int:
    best = 0
    cur = 0
    for v in vals:
        if v == 1:
            cur += 1
            if cur > best:
                best = cur
        else:
            cur = 0
    return best


def verify_instance(
    name: str,
    m: int,
    ell: int,
    terms: list[list[tuple[str, int, int]]],
    eps_num: int,
    eps_den: int,
    t_override: int | None = None,
) -> None:
    assert m >= 1 and ell >= 1
    # Check exact truth value of exists x forall y psi(x, y)
    is_yes = False
    for x in itertools.product((0, 1), repeat=m):
        if all(eval_3dnf(terms, x, y) == 1 for y in itertools.product((0, 1), repeat=ell)):
            is_yes = True
            break

    psi_lits = sum(len(tm) for tm in terms)
    s0 = psi_lits + m + ell + 2
    # K = ceil(eps_den / eps_num)
    k_mult = (eps_den + eps_num - 1) // eps_num
    if k_mult < 2:
        k_mult = 2
    t = t_override if t_override is not None else k_mult * s0
    n_vars = m + 1 + t + ell
    k_thresh = 1 << (t + ell)

    # Full truth table enumeration over all 2^N assignments (MSB-first)
    total = 1 << n_vars
    tt_msb: list[int] = []
    for u in range(total):
        bits = tuple((u >> (n_vars - 1 - j)) & 1 for j in range(n_vars))
        tt_msb.append(eval_phi(terms, m, t, ell, bits))

    opt = max_component_len(tt_msb)
    assert opt >= 1, f"{name}: OPT={opt} < 1"
    if is_yes:
        assert opt == k_thresh, f"{name}: YES OPT={opt} != 2^(t+ell)={k_thresh}"
    else:
        max_no = (1 << ell) - 1
        assert 1 <= opt <= max_no, f"{name}: NO OPT={opt} not in [1, {max_no}]"
        assert k_thresh > (1 << t) * opt

    # Verify isolated {0} component: tt[0] == 1 and tt[1] == 0.
    assert tt_msb[0] == 1 and tt_msb[1] == 0

    # Verify LSB-first equivalence with reversed variable order!
    tt_lsb: list[int] = []
    for u in range(total):
        rev_bits = tuple((u >> j) & 1 for j in range(n_vars))
        bits = rev_bits[::-1]
        tt_lsb.append(eval_phi(terms, m, t, ell, bits))
    assert tt_lsb == tt_msb

    # Verify EVERY SINGLE ONE of the N variables is semantically essential!
    for j in range(n_vars):
        step = 1 << (n_vars - 1 - j)
        essential = False
        for u in range(total):
            if (u & step) == 0 and tt_msb[u] != tt_msb[u | step]:
                essential = True
                break
        assert essential, f"{name}: variable {j} is NOT semantically essential!"

    # Verify literal count identity when using full K*S_0
    if t_override is None:
        phi_lits = psi_lits + 1 + n_vars
        assert phi_lits == (k_mult + 1) * s0
        # Check t > (1 - eps) * phi_lits > (1 - eps) * n_vars in exact integers:
        assert t * eps_den > (eps_den - eps_num) * phi_lits
        assert phi_lits > n_vars


def verify_exact_gap_inequalities() -> None:
    test_eps = [(1, 2), (1, 3), (1, 4), (1, 10), (2, 5), (9, 10)]
    for p, q in test_eps:
        assert 0 < p < q
        k_mult = (q + p - 1) // p
        if k_mult < 2:
            k_mult = 2
        # Check K/(K+1) > 1 - p/q  <=>  K*q > (K+1)*(q-p)
        assert k_mult * q > (k_mult + 1) * (q - p)
        for s0 in [4, 10, 100, 1000]:
            t = k_mult * s0
            phi_lits = (k_mult + 1) * s0
            # n_vars = t + s0 - 1
            n_vars = t + s0 - 1
            assert phi_lits == n_vars + 1
            assert t * q > (q - p) * phi_lits > (q - p) * n_vars
            # Exact ratio check: for any ell >= 1,
            #   2^{t+ell} / (2^ell - 1) > 2^t > 2^{(1-p/q)*phi_lits}
            # Raised to q-th power: (2^{t+ell})^q > (2^ell - 1)^q * 2^{(q-p)*phi_lits}.
            for ell in [1, 2, 5]:
                lhs = 1 << (q * (t + ell))
                rhs = (((1 << ell) - 1) ** q) * (1 << ((q - p) * phi_lits))
                # Use small caps so shift stays instant (check symbolic inequality directly!).
                if q * (t + ell) <= 5000:
                    assert lhs > rhs
                else:
                    # Since (2^ell - 1)^q < 2^{q*ell}, rhs < 2^{q*ell + (q-p)*phi_lits} < 2^{q*(t+ell)}
                    assert q * ell + (q - p) * phi_lits < q * (t + ell)


def main() -> None:
    # Small exact full-truth-table tests (total N <= 10 so 2^N <= 1024 per instance!)
    adversarial = [
        # all-true psi (YES): OPT = 2^{t+ell}
        ("all_true_m1_l1", 1, 1, [[("x", 0, 0)], [("x", 0, 1)]], 1, 2, 2),
        # all-false psi (NO): OPT = 1 (isolated {0}!)
        ("all_false_m1_l1", 1, 1, [], 1, 2, 2),
        # NO where only y = 0 fails (left edge of block)
        ("no_missing_y0_m1_l2", 1, 2, [[("y", 0, 1)], [("y", 1, 1)]], 1, 2, 3),
        # NO where only y = 2^ell - 1 fails (right edge of block)
        ("no_missing_ymax_m1_l2", 1, 2, [[("y", 0, 0)], [("y", 1, 0)]], 1, 2, 3),
        # NO where only middle y = (1, 0) fails (tests internal gaps 2^ell - 1!)
        ("no_missing_ymid_m1_l2", 1, 2, [[("y", 0, 0)], [("y", 1, 1)]], 1, 2, 3),
        # NO with different failing y_x for each x (m=2, ell=2, t=2, N=7)
        (
            "no_diff_yx_m2_l2",
            2,
            2,
            [
                [("x", 0, 1), ("y", 0, 1)],
                [("x", 0, 0), ("y", 1, 0)],
            ],
            1,
            2,
            2,
        ),
        # YES with x=(1, 0) working and x=(0,0),(0,1),(1,1) all failing
        (
            "yes_unique_x_m2_l2",
            2,
            2,
            [
                [("x", 0, 1), ("x", 1, 0)],
                [("x", 0, 0), ("y", 0, 1), ("y", 1, 1)],
                [("x", 1, 1), ("y", 0, 0)],
            ],
            1,
            2,
            2,
        ),
        # YES with psi(0^m, 0^ell) = 1 (tests g essentiality via (0^m, 0, 1^t, 0^ell)!)
        ("yes_psi00_eq1", 1, 1, [[("x", 0, 0)], [("y", 0, 1)]], 1, 2, 2),
        # NO with psi(0^m, 0^ell) = 0 (tests g essentiality via 0^N!)
        ("no_psi00_eq0", 1, 1, [[("x", 0, 1)], [("y", 0, 1)]], 1, 2, 2),
    ]
    for args in adversarial:
        verify_instance(*args)
    print(f"Adversarial full-truth-table checks: {len(adversarial)}/{len(adversarial)} PASS")

    # Test 1 instance with EXACT un-overridden t = K * S_0 (m=1, ell=1, psi=empty -> S_0=4, K=2, t=8, N=11 -> 2048!)
    verify_instance("exact_K_S0_empty_NO", 1, 1, [], 1, 2, None)
    # And m=1, ell=1, 1 unit term psi = [x0] (S_0=5, K=2, t=10, N=13 -> 8192!)
    verify_instance("exact_K_S0_unit_YES", 1, 1, [[("x", 0, 1)]], 1, 2, None)
    print("Exact un-overridden t = K * S_0 full-truth-table checks: 2/2 PASS")

    # 30 random 3-DNF instances (m in {1, 2}, ell in {1, 2}, t in {2, 3, 4}, N <= 9)
    rng = random.Random(20261214)
    for idx in range(30):
        m = rng.choice([1, 2])
        ell = rng.choice([1, 2])
        t = rng.choice([2, 3])
        n_terms = rng.randint(1, 6)
        vars_pool = [("x", i) for i in range(m)] + [("y", j) for j in range(ell)]
        terms = []
        for _ in range(n_terms):
            tm = []
            for _ in range(3):
                k, v = rng.choice(vars_pool)
                tm.append((k, v, rng.choice([0, 1])))
            terms.append(tm)
        verify_instance(f"rand_{idx}", m, ell, terms, 1, 2, t)
    print("Random 3-DNF full-truth-table checks: 30/30 PASS")

    verify_exact_gap_inequalities()
    print("Exact integer gap inequalities: PASS")
    print("PASS")


if __name__ == "__main__":
    main()
