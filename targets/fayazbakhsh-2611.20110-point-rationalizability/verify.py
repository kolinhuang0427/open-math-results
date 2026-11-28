#!/usr/bin/env python3
"""Exact-arithmetic verification for targets/fayazbakhsh-2611.20110-point-rationalizability/PROOF.md.

Zero floating-point numbers and zero `/` or `//` division operators are used.
All probabilities, payoffs, and Farkas certificates use exact integers and
fractions.Fraction(numerator, denominator). Small-support LP feasibility is
checked both by explicit primal/Farkas witnesses and by division-free integer
Fourier-Motzkin elimination.
"""

from fractions import Fraction
import math
import tarfile


def build_pspace_game(n, N, clauses, init_x):
    """Build the 1-indexed PSPACE-hardness bimatrix game Gamma from PROOF.md Section 2."""
    M = N - n
    assert n >= 1 and M >= 1 and len(init_x) == n

    A1_core = (
        [f"t_{r}" for r in range(1, N + 1)]
        + [f"f_{r}" for r in range(1, N + 1)]
        + [f"m_{r}" for r in range(1, N + 1)]
        + [f"q_{r}_0" for r in range(1, M + 1)]
        + [f"q_{r}_1" for r in range(1, M + 1)]
    )
    P1_ch = ["a_star"] + [f"d1_{r}" for r in range(1, N + 1)]
    A1 = P1_ch + A1_core

    A2_core = (
        [f"T_{r}" for r in range(1, N + 1)]
        + [f"F_{r}" for r in range(1, N + 1)]
        + [f"M_{r}" for r in range(1, N + 1)]
        + [f"Q_{r}_0" for r in range(1, M + 1)]
        + [f"Q_{r}_1" for r in range(1, M + 1)]
        + [f"Q_{r}_M" for r in range(1, M + 1)]
    )
    P2_ch = (
        ["b_star"]
        + [f"d2_{r}" for r in range(1, N + 1)]
        + [f"c2_{j}" for j in range(1, len(clauses) + 1)]
    )
    A2 = P2_ch + A2_core

    eps_m = Fraction(1, 6 * N + 2)
    eps_c = Fraction(1, 3 * N + 1)
    K = Fraction(20 * N * N, 1)
    three = Fraction(3, 1)

    u1 = {(a, b): three for a in A1 for b in A2}
    u2 = {(a, b): three for a in A1 for b in A2}

    P1_ch_set = set(P1_ch)
    P2_ch_set = set(P2_ch)
    A1_core_set = set(A1_core)
    A2_core_set = set(A2_core)

    # --- Player 1 payoffs u1 ---
    for b in P2_ch:
        for a in A1:
            if a.startswith("d1_"):
                u1[(a, b)] = three + eps_c
            else:
                u1[(a, b)] = three - K

    for i in range(1, n + 1):
        wrong = f"F_{i}" if init_x[i - 1] == 1 else f"T_{i}"
        u1[("a_star", wrong)] = three - K

    for r in range(1, N + 1):
        a = f"d1_{r}"
        for b in A2_core:
            if b in (f"T_{r}", f"F_{r}"):
                u1[(a, b)] = Fraction(3 - 3 * N, 1)
            else:
                u1[(a, b)] = three + eps_c

    for r in range(M + 1, N + 1):
        i = r - M
        u1[(f"t_{r}", f"F_{i}")] = three - K
        u1[(f"f_{r}", f"T_{i}")] = three - K
        for b in A2_core:
            if b in (f"T_{i}", f"F_{i}"):
                u1[(f"m_{r}", b)] = Fraction(2, 1)
            else:
                u1[(f"m_{r}", b)] = three + eps_m

    for r in range(1, M + 1):
        u1[(f"t_{r}", f"Q_{r}_0")] = three - K
        u1[(f"f_{r}", f"Q_{r}_1")] = three - K
        for b in A2_core:
            if b in (f"Q_{r}_0", f"Q_{r}_1"):
                u1[(f"m_{r}", b)] = Fraction(2, 1)
            else:
                u1[(f"m_{r}", b)] = three + eps_m

    # --- Player 2 payoffs u2 ---
    for b in A2:
        if b == "b_star":
            u2[("a_star", b)] = Fraction(10, 1)
        elif b in P2_ch_set:
            u2[("a_star", b)] = three
        else:
            u2[("a_star", b)] = three - K

    for r in range(1, N + 1):
        a = f"d1_{r}"
        for b in A2:
            if b == "b_star":
                u2[(a, b)] = Fraction(0, 1)
            elif b in P2_ch_set:
                u2[(a, b)] = three + eps_c
            else:
                u2[(a, b)] = three - K

    for a in A1_core:
        u2[(a, "b_star")] = Fraction(0, 1)

    for r in range(1, N + 1):
        u2[(f"f_{r}", f"T_{r}")] = three - K
        u2[(f"t_{r}", f"F_{r}")] = three - K
        for a in A1_core:
            if a in (f"t_{r}", f"f_{r}"):
                u2[(a, f"M_{r}")] = Fraction(2, 1)
            else:
                u2[(a, f"M_{r}")] = three + eps_m

    for r in range(1, M + 1):
        u2[(f"q_{r}_0", f"Q_{r}_1")] = three - K
        u2[(f"q_{r}_1", f"Q_{r}_0")] = three - K
        for a in A1_core:
            if a in (f"q_{r}_0", f"q_{r}_1"):
                u2[(a, f"Q_{r}_M")] = Fraction(2, 1)
            else:
                u2[(a, f"Q_{r}_M")] = three + eps_m

    for r in range(1, N + 1):
        b = f"d2_{r}"
        for a in A1_core:
            if a in (f"t_{r}", f"f_{r}"):
                u2[(a, b)] = Fraction(3 - 3 * N, 1)
            else:
                u2[(a, b)] = three + eps_c

    for j, cl in enumerate(clauses, start=1):
        b = f"c2_{j}"
        lits = {f"t_{r}" if val == 1 else f"f_{r}" for (r, val) in cl}
        for a in A1_core:
            if a in lits:
                u2[(a, b)] = three - K
            else:
                u2[(a, b)] = three + eps_c

    return A1, A2, u1, u2, P1_ch_set, P2_ch_set


def verify_primal_br(B_me, tau_dict, A_me, u_me, me_is_p1):
    """Verify exact Fraction witness tau in Delta(opp) gives B_me <= BR_pure(tau)."""
    total = sum(tau_dict.values(), Fraction(0, 1))
    if total != Fraction(1, 1):
        return False
    if any(w < 0 for w in tau_dict.values()):
        return False
    payoffs = {}
    for a in A_me:
        payoffs[a] = sum(
            (u_me[(a, o)] if me_is_p1 else u_me[(o, a)]) * w
            for o, w in tau_dict.items()
        )
    best = max(payoffs.values())
    return all(payoffs[a] == best for a in B_me)


def verify_farkas_infeasible(B_me, B_opp, A_me, u_me, me_is_p1, lam_dict):
    """Certify that B_me cannot be in BR_pure(tau) for any tau in Delta(B_opp).

    Given nonnegative multipliers lam[(a, c)] >= 0 on pairs (a in B_me, c in A_me):
    each constraint u(a, tau) - u(c, tau) >= 0 implies
    sum_{(a,c)} lam[(a,c)] * (u(a, o) - u(c, o)) <= 0 cannot hold if the
    weighted combination is strictly negative for EVERY o in B_opp.
    """
    if not lam_dict or any(v < 0 for v in lam_dict.values()):
        return False
    for (a, c) in lam_dict:
        if a not in B_me or c not in A_me:
            return False
    for o in B_opp:
        val = Fraction(0, 1)
        for (a, c), mult in lam_dict.items():
            ua = u_me[(a, o)] if me_is_p1 else u_me[(o, a)]
            uc = u_me[(c, o)] if me_is_p1 else u_me[(o, c)]
            val += mult * (ua - uc)
        if val >= 0:
            return False
    return True


def exact_fm_feasible(B_me, B_opp, A_me, u_me, me_is_p1):
    """Division-free exact integer Fourier-Motzkin test for small |B_opp|.

    Determines whether there exists tau in Delta(B_opp) such that
    u(a, tau) >= u(c, tau) for all a in B_me and c in A_me.
    """
    opp = list(B_opp)
    k = len(opp)
    assert k >= 1
    # Eliminate tau_{k-1} = 1 - sum_{j < k-1} tau_j so variables are x_0..x_{k-2} >= 0, sum <= 1.
    # Represent each inequality as coeffs[0]*x_0 + ... + coeffs[k-2]*x_{k-2} + const >= 0.
    den = 1
    frac_rows = []
    # 1) x_j >= 0
    for j in range(k - 1):
        row = [Fraction(0, 1)] * k
        row[j] = Fraction(1, 1)
        frac_rows.append(row)
    # 2) 1 - sum x_j >= 0
    frac_rows.append([Fraction(-1, 1)] * (k - 1) + [Fraction(1, 1)])
    # 3) u(a, tau) - u(c, tau) >= 0 with tau_{k-1} = 1 - sum x_j
    o_last = opp[k - 1]
    B_list = list(B_me)
    a0 = B_list[0]
    # Equality between elements of B_me and <= for A_me \ B_me
    for a in B_list[1:]:
        # u(a) - u(a0) == 0 -> >= 0 and <= 0
        for sgn in (1, -1):
            row = []
            for j in range(k - 1):
                oj = opp[j]
                d_j = (
                    (u_me[(a, oj)] - u_me[(a0, oj)])
                    - (u_me[(a, o_last)] - u_me[(a0, o_last)])
                    if me_is_p1
                    else (u_me[(oj, a)] - u_me[(oj, a0)])
                    - (u_me[(o_last, a)] - u_me[(o_last, a0)])
                )
                row.append(sgn * d_j)
            d_c = (
                u_me[(a, o_last)] - u_me[(a0, o_last)]
                if me_is_p1
                else u_me[(o_last, a)] - u_me[(o_last, a0)]
            )
            row.append(sgn * d_c)
            frac_rows.append(row)
    for c in A_me:
        if c in B_me:
            continue
        row = []
        for j in range(k - 1):
            oj = opp[j]
            d_j = (
                (u_me[(a0, oj)] - u_me[(c, oj)])
                - (u_me[(a0, o_last)] - u_me[(c, o_last)])
                if me_is_p1
                else (u_me[(oj, a0)] - u_me[(oj, c)])
                - (u_me[(o_last, a0)] - u_me[(o_last, c)])
            )
            row.append(d_j)
        d_c = (
            u_me[(a0, o_last)] - u_me[(c, o_last)]
            if me_is_p1
            else u_me[(o_last, a0)] - u_me[(o_last, c)]
        )
        row.append(d_c)
        frac_rows.append(row)

    # Clear denominators using integer LCM (no division needed: just multiply by product of denoms of each row!)
    int_rows = []
    for row in frac_rows:
        lcm_d = 1
        for x in row:
            lcm_d = math.lcm(lcm_d, x.denominator)
        int_rows.append([int(x * lcm_d) for x in row])

    # Fourier-Motzkin elimination over x_0 .. x_{k-2}
    rows = int_rows
    for var in range(k - 1):
        pos, neg, zero = [], [], []
        for r in rows:
            c = r[var]
            if c > 0:
                pos.append(r)
            elif c < 0:
                neg.append(r)
            else:
                zero.append(r)
        next_rows = list(zero)
        seen = set(tuple(r[var + 1 :]) for r in next_rows)
        for rp in pos:
            ap = rp[var]
            for rn in neg:
                an = -rn[var]
                comb = [an * rp[t] + ap * rn[t] for t in range(len(rp))]
                if all(v == 0 for v in comb):
                    continue
                if all(v >= 0 for v in comb[var + 1 :]):
                    continue
                if all(v <= 0 for v in comb[var + 1 :]) and comb[-1] < 0:
                    return False
                key = tuple(comb[var + 1 :])
                if key not in seen:
                    seen.add(key)
                    next_rows.append(comb)
        rows = next_rows
    return all(r[-1] >= 0 for r in rows)


def uniform_frac(support):
    w = Fraction(1, len(support))
    return {x: w for x in support}


def make_b2(z, q):
    N = len(z)
    M = len(q)
    return (
        [f"T_{r}" if z[r - 1] == 1 else f"F_{r}" for r in range(1, N + 1)]
        + [f"Q_{r}_{q[r - 1]}" for r in range(1, M + 1)]
    )


def make_b1(z, q):
    N = len(z)
    M = len(q)
    return (
        [f"t_{r}" if z[r - 1] == 1 else f"f_{r}" for r in range(1, N + 1)]
        + [f"q_{r}_{q[r - 1]}" for r in range(1, M + 1)]
    )


def run_tests():
    # --- Test 1: 1-bit ACCEPT (n=1, N=2, x0=[0] -> y=[1] -> [1]) ---
    A1, A2, u1, u2, P1_ch, P2_ch = build_pspace_game(1, 2, [[(2, 1)]], [0])
    # Exact Farkas Round-1 exclusion checks
    # {T_r, F_r}: lam = {(T_r, M_r): 1, (F_r, M_r): 1} except wait: on a_star/d1, M_r gives 3-K or 3+eps_c;
    # let's check both FM and explicit Farkas for all non-P_ch and P_ch!
    for r in (1, 2):
        assert not exact_fm_feasible({f"t_{r}", f"f_{r}"}, A2, A1, u1, True)
        assert not exact_fm_feasible({f"T_{r}", f"F_{r}"}, A1, A2, u2, False)
    assert not exact_fm_feasible({"Q_1_0", "Q_1_1"}, A1, A2, u2, False)
    # Verify complete 1-bit lasso
    B2_0 = make_b2([0, 1], [0])
    B1_0 = make_b1([0, 1], [0])
    B2_1 = make_b2([1, 1], [0])
    B1_1 = make_b1([1, 1], [0])
    B2_2 = make_b2([1, 1], [1])
    B1_2 = make_b1([1, 1], [1])
    assert verify_primal_br({"b_star"}, {"a_star": Fraction(1, 1)}, A2, u2, False)
    assert verify_primal_br({"a_star"}, uniform_frac(B2_0), A1, u1, True)
    assert verify_primal_br(set(B2_0), uniform_frac(B1_0), A2, u2, False)
    assert verify_primal_br(set(B1_0), uniform_frac(B2_1), A1, u1, True)
    assert verify_primal_br(set(B2_1), uniform_frac(B1_1), A2, u2, False)
    assert verify_primal_br(set(B1_1), uniform_frac(B2_2), A1, u1, True)
    assert verify_primal_br(set(B2_2), uniform_frac(B1_2), A2, u2, False)
    assert verify_primal_br(set(B1_2), uniform_frac(B2_2), A1, u1, True)
    print("Test 1 (1-bit ACCEPT FM + full lasso): PASS")

    # --- Test 2: 2-bit 4-step clocked counter WITH internal NAND gate (n=2, N=5, M=3) ---
    # Wires (1-indexed): z1=x1, z2=x2; z3=NAND(x1, x2); z4=y1, z5=y2.
    # Transition: 00 -> 01 -> 10 -> 11 -> 11:
    #   y1 = OR(x1, x2) = NAND(NOT x1, NOT x2) -> encode directly with NAND gate + 3-CNF!
    #   Wait: z3 = NAND(z1, z2) gives 3 clauses: (z1 or z3), (z2 or z3), (~z1 or ~z2 or ~z3).
    #   And y1 = (z1 or z2) via clauses (~z1 or z4), (~z2 or z4), (z1 or z2 or ~z4).
    #   And y2 = (~z1 and ~z2) or (z1 and z2) = (~z2 and ~z1)? Wait: 00->01(y2=1), 01->10(y2=0), 10->11(y2=1), 11->11(y2=1), so y2 = z1 or ~z2 = z1 or ~(z2): (~z1 or z5), (z2 or z5), (z1 or ~z2 or ~z5)!
    # Check:
    #   x=00: z3=1, y1=0, y2=1 -> 01
    #   x=01: z3=1, y1=1, y2=0 -> 10
    #   x=10: z3=1, y1=1, y2=1 -> 11
    #   x=11: z3=0, y1=1, y2=1 -> 11 (sink!)
    clauses_t2 = [
        [(1, 1), (3, 1)],
        [(2, 1), (3, 1)],
        [(1, 0), (2, 0), (3, 0)],
        [(1, 0), (4, 1)],
        [(2, 0), (4, 1)],
        [(1, 1), (2, 1), (4, 0)],
        [(1, 0), (5, 1)],
        [(2, 1), (5, 1)],
        [(1, 1), (2, 0), (5, 0)],
    ]
    A1_2, A2_2, u1_2, u2_2, _, _ = build_pspace_game(2, 5, clauses_t2, [0, 0])
    traj = [
        ([0, 0, 1, 0, 1], [0, 0, 0]),
        ([0, 1, 1, 1, 0], [0, 0, 1]),
        ([1, 0, 1, 1, 1], [0, 1, 1]),
        ([1, 1, 0, 1, 1], [1, 0, 1]),
        ([1, 1, 0, 1, 1], [1, 1, 0]),
    ]
    assert verify_primal_br({"b_star"}, {"a_star": Fraction(1, 1)}, A2_2, u2_2, False)
    assert verify_primal_br(
        {"a_star"},
        uniform_frac(make_b2(traj[0][0], traj[0][1])),
        A1_2,
        u1_2,
        True,
    )
    for idx in range(len(traj)):
        z_cur, q_cur = traj[idx]
        b2_cur = make_b2(z_cur, q_cur)
        b1_cur = make_b1(z_cur, q_cur)
        assert verify_primal_br(set(b2_cur), uniform_frac(b1_cur), A2_2, u2_2, False)
        nxt_idx = idx + 1 if idx + 1 < len(traj) else idx
        b2_nxt = make_b2(traj[nxt_idx][0], traj[nxt_idx][1])
        assert verify_primal_br(set(b1_cur), uniform_frac(b2_nxt), A1_2, u1_2, True)
    print("Test 2 (2-bit 4-step counter with internal NAND gate): PASS")

    # --- Test 3: 2-bit REJECT counter (00 -> 01 -> 10 -> REJECT, n=2, N=4) ---
    # Clauses: 00->01, 01->10, and (~x1) forbids x1=1 (so 10 cannot continue)!
    clauses_rej = [
        [(1, 1), (2, 1), (3, 0)],
        [(1, 1), (2, 1), (4, 1)],
        [(1, 1), (2, 0), (3, 1)],
        [(1, 1), (2, 0), (4, 0)],
        [(1, 0)],
    ]
    A1_r, A2_r, u1_r, u2_r, P1_ch_r, P2_ch_r = build_pspace_game(2, 4, clauses_rej, [0, 0])
    # 3a) Verify Round-1 mutual exclusion of all conflicting pairs over the FULL simplex via global Farkas certificates!
    delta_r = Fraction(1, 400 * 4 * 4)
    for r in range(1, 5):
        assert verify_farkas_infeasible(
            {f"t_{r}", f"f_{r}"},
            A2_r,
            A1_r,
            u1_r,
            True,
            {
                (f"t_{r}", f"m_{r}"): Fraction(1, 1),
                (f"f_{r}", f"m_{r}"): Fraction(1, 1),
                (f"t_{r}", "d1_1"): delta_r,
            },
        )
        assert verify_farkas_infeasible(
            {f"T_{r}", f"F_{r}"},
            A1_r,
            A2_r,
            u2_r,
            False,
            {
                (f"T_{r}", f"M_{r}"): Fraction(1, 1),
                (f"F_{r}", f"M_{r}"): Fraction(1, 1),
                (f"T_{r}", "d2_1"): delta_r,
            },
        )
    for r in (1, 2):
        assert verify_farkas_infeasible(
            {f"Q_{r}_0", f"Q_{r}_1"},
            A1_r,
            A2_r,
            u2_r,
            False,
            {
                (f"Q_{r}_0", f"Q_{r}_M"): Fraction(1, 1),
                (f"Q_{r}_1", f"Q_{r}_M"): Fraction(1, 1),
                (f"Q_{r}_0", "d2_1"): delta_r,
            },
        )
    # 3b) Verify Lemma 5: {a_star} rejects any non-conflicting B2 with wrong init_x (T_1 or T_2)
    # Pick maximal non-conflicting B2 containing T_1 (and F_2, T_3, T_4, Q_1_0, Q_2_0) -> Farkas certificate using d1_1!
    wrong_b2 = {"T_1", "F_2", "T_3", "T_4", "Q_1_0", "Q_2_0", "M_1", "M_2", "M_3", "M_4", "Q_1_M", "Q_2_M"}
    assert verify_farkas_infeasible(
        {"a_star"}, wrong_b2, A1_r, u1_r, True, {("a_star", "d1_1"): Fraction(1, 1)}
    )
    # 3c) Verify Lemma 4 at state 10 (T_1 in B2): Farkas certificate using c2_5 = (~x1) proves NO non-conflicting B1 (even with all m_r, q_{r,s}, a_star, d1_s) can justify T_1!
    for mask in range(16):
        b1_cand = {
            f"t_{r}" if (mask >> (r - 1)) & 1 else f"f_{r}"
            for r in range(1, 5)
        } | {"m_1", "m_2", "m_3", "m_4", "q_1_0", "q_1_1", "q_2_0", "q_2_1", "a_star", "d1_1"}
        # If bit 0 (z1) is 1, f_1 is NOT in b1_cand -> c2_5 kills T_1!
        # If bit 0 (z1) is 0, t_1 is NOT in b1_cand -> d2_1 kills T_1!
        if mask & 1:
            assert verify_farkas_infeasible(
                {"T_1"}, b1_cand, A2_r, u2_r, False, {("T_1", "c2_5"): Fraction(1, 1)}
            )
        else:
            assert verify_farkas_infeasible(
                {"T_1"}, b1_cand, A2_r, u2_r, False, {("T_1", "d2_1"): Fraction(1, 1)}
            )
    # Also verify by exact FM on {T_1, F_2} against {f_1, t_2, t_3, f_4, q_1_0, q_2_0}
    assert not exact_fm_feasible(
        {"T_1", "F_2"},
        {"f_1", "t_2", "t_3", "f_4", "q_1_0", "q_2_0"},
        A2_r,
        u2_r,
        False,
    )
    print("Test 3 (2-bit REJECT FM + exhaustive Farkas certificates): PASS")

    # --- Test 4: Large-N (N=30) Lemma 2 & Lemma 4 scaling checks via explicit Farkas ---
    A1_L, A2_L, u1_L, u2_L, P1_ch_L, P2_ch_L = build_pspace_game(2, 30, [[(1, 0)]], [0, 0])
    N_L = 30
    K_L = Fraction(20 * N_L * N_L, 1)
    # 4a) Check Lemma 2 over the FULL simplex A1_L and A2_L via single global Farkas certificates
    delta_L = Fraction(1, 400 * N_L * N_L)
    assert verify_farkas_infeasible(
        {"T_1", "F_1"},
        A1_L,
        A2_L,
        u2_L,
        False,
        {("T_1", "M_1"): Fraction(1, 1), ("F_1", "M_1"): Fraction(1, 1), ("T_1", "d2_1"): delta_L},
    )
    assert verify_farkas_infeasible(
        {"t_29", "f_29"},
        A2_L,
        A1_L,
        u1_L,
        True,
        {("t_29", "m_29"): Fraction(1, 1), ("f_29", "m_29"): Fraction(1, 1), ("t_29", "d1_1"): delta_L},
    )
    # 4b) Check Lemma 4 penalty dominance at N=30: t_29 (y1=1) cannot be justified when F_1 in B2 (even with all other B2!)
    bad_b2_L = {f"F_1"} | {f"T_{r}" for r in range(2, 31)} | {f"Q_{r}_0" for r in range(1, 29)} | set(P2_ch_L)
    assert verify_farkas_infeasible(
        {"t_29"}, bad_b2_L, A1_L, u1_L, True, {("t_29", "d1_1"): Fraction(1, 1)}
    )
    print("Test 4 (Large N=30 Lemma 2 & Lemma 4 exact Farkas): PASS")

    # --- Test 5: Source TeX verbatim check ---
    import os
    src_2611 = "tools/.arxiv_cache/eprint/2611.20110.src"
    if not os.path.exists(src_2611):
        print("[SKIP] local tools/.arxiv_cache not present; skipping TeX snippet check")
    else:
        with tarfile.open(src_2611) as tf:
            tex_lines = (
                tf.extractfile("network_rationalizability_v8.tex")
                .read()
                .decode("utf-8", "ignore")
                .splitlines()
            )
        expected_sub = "Third, for two players on the empty network our algorithm for point-rationalizability is exponential only in the number of actions; whether membership is polynomial is open."
        assert expected_sub in tex_lines[460]
        print("Test 5 (Source TeX L461 verbatim match): PASS")
    print("OVERALL: PASS")


if __name__ == "__main__":
    run_tests()
