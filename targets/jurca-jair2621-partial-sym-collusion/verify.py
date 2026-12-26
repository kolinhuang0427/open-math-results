#!/usr/bin/env python3
"""Pure-integer, zero-float verifier for targets/jurca-jair2621-partial-sym-collusion.

Verifies:
  1. AST hygiene (no floats, complex, /, //, %, **, pow, shifts, bitwise ops).
  2. Exact integer identities and all 4 Farkas dual cancellations for N=3, N_col=2:
       - 2-type symmetric family Q/D (sweep over 24 values including Q/D = 1/10, 1/100, 49/100, 1/1000)
       - 3-type and 4-type symmetric integer-weight distributions (10 instances)
       - Concrete q=1/10 Farkas multipliers (73,9,64), (9,73,64), (9,9,32,32), (41,41,32,32)
       - Concrete q=1/10 Prop. 3.1 mechanism makes both s^pos and s^neg strict NE
  3. Boundary remarks for q=1/10:
       - OR-Pareto witness tau(0,.)=(10,5,0), tau(1,.)=(0,0,20) (both factored and exact joint)
       - Perturbed asymmetric prior (51/100, 49/100) witness d=(217/1000, -1, 23/100)
       - N=4, N_col=3 symmetric q=1/10 witness d=(-1, 1, -1, 1)
"""
import ast
import inspect
import sys


def ast_audit():
    src = inspect.getsource(sys.modules[__name__])
    tree = ast.parse(src)
    forbidden_ops = (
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
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Forbidden float/complex constant: " + repr(node.value))
        if isinstance(node, forbidden_ops):
            raise AssertionError("Forbidden op: " + type(node).__name__)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "pow":
            raise AssertionError("Forbidden pow() call")
    return len(list(ast.walk(tree)))


def ipow(base, exp):
    res = 1
    for _ in range(exp):
        res = res * base
    return res


def binom(n, k):
    # Exact small binomials needed (n <= 3) without division
    table = {
        (0, 0): 1,
        (1, 0): 1, (1, 1): 1,
        (2, 0): 1, (2, 1): 2, (2, 2): 1,
        (3, 0): 1, (3, 1): 3, (3, 2): 3, (3, 3): 1,
    }
    return table[(n, k)]


def check_farkas_4branches(p0, p1, p2, A, B, S):
    """Check scaled integer probabilities satisfying:
      p0 + p1 + p2 == D_tot, A + B == S, S * a_int == p0 + p2, etc.
      Here A = S * a, B = S * b share the exact same denominator as p0, p1, p2.
    """
    assert p0 > p2 >= 0
    assert A > B >= 0
    assert A == p0 + p2
    assert B == p1
    assert p1 == 2 * p2
    assert p0 + p1 + p2 == A + B
    assert p0 - p2 == A - B
    assert S > 0

    diff = p0 - p2
    assert diff > 0

    # Branch (3_0) and (4_0): u*(1) + v*(2) + z*(4_0) == 0, RHS = (u+v)*Lambda > 0
    u, v, z = p0, p2, diff
    assert u > 0 and v >= 0 and z > 0 and u + v > 0
    c0 = u * (-p0) + v * p2 + z * A
    c1 = u * (-p1) + v * p1 + z * B
    c2 = u * (-p2) + v * p0
    assert c0 == 0 and c1 == 0 and c2 == 0
    assert u + v == A

    # Branch (3_1) and (4_1): u*(1) + v*(2) + w*(-(3_1)) == 0, RHS = (u+v)*Lambda > 0
    u, v, w = p2, p0, diff
    assert u >= 0 and v > 0 and w > 0 and u + v > 0
    c0 = u * (-p0) + v * p2
    c1 = u * (-p1) + v * p1 - w * B
    c2 = u * (-p2) + v * p0 - w * A
    assert c0 == 0 and c1 == 0 and c2 == 0
    assert u + v == A

    # Branch (3_0) and (4_1): u*(1) + v*(2) + w*(-(3_0)) + z*(4_1) == 0
    u, v, w, z = B, B, diff, diff
    assert u >= 0 and v >= 0 and w > 0 and z > 0
    c0 = u * (-p0) + v * p2 + z * B
    c1 = u * (-p1) + v * p1 - w * A + z * A
    c2 = u * (-p2) + v * p0 - w * B
    assert c0 == 0 and c1 == 0 and c2 == 0

    # Branch (3_1) and (4_0): u*(1) + v*(2) + w*(-(3_1)) + z*(4_0) == 0
    u, v, w, z = A, A, diff, diff
    assert u > 0 and v > 0 and w > 0 and z > 0
    c0 = u * (-p0) + v * p2 + z * A
    c1 = u * (-p1) + v * p1 - w * B + z * B
    c2 = u * (-p2) + v * p0 - w * A
    assert c0 == 0 and c1 == 0 and c2 == 0


def check_general_symmetric_model(weights, r_nums, D):
    """Verify exact N=3, N_col=2 identities for an arbitrary symmetric integer model.
    weights[t] = scaled prior pi_t > 0 (sum = W); r_nums[t] = Pr[1|theta_t] * D in [0, D].
    Model symmetry requires weights[::-1] == weights and r_nums[t] + r_nums[-1-t] == D.
    """
    m = len(weights)
    assert weights == list(reversed(weights))
    for t in range(m):
        assert 0 <= r_nums[t] <= D
        assert r_nums[t] + r_nums[m - 1 - t] == D
    assert any(2 * r_nums[t] != D for t in range(m))

    W = sum(weights)
    # Pr[0] = Pr[1] = 1/2, so Pr[theta | 0] = 2 * (weights[t]/W) * ((D - r_nums[t])/D)
    # Drop the common positive denominator W * D^3 for p_n (and W * D^2 for a, b -> multiply a,b by D)
    p = [0, 0, 0]
    ab = [0, 0]
    e_sq = 0
    for t in range(m):
        r = r_nums[t]
        q = D - r
        wt0 = 2 * weights[t] * q  # denominator W * D
        for n in range(3):
            p[n] = p[n] + wt0 * binom(2, n) * ipow(r, n) * ipow(q, 2 - n)
        ab[0] = ab[0] + wt0 * D * q
        ab[1] = ab[1] + wt0 * D * r
        e_sq = e_sq + weights[t] * D * (D - 2 * r) * (D - 2 * r)

    # Check mirror symmetry for o_i = 1
    p_one = [0, 0, 0]
    ab_one = [0, 0]
    for t in range(m):
        r = r_nums[t]
        q = D - r
        wt1 = 2 * weights[t] * r
        for n in range(3):
            p_one[n] = p_one[n] + wt1 * binom(2, n) * ipow(r, n) * ipow(q, 2 - n)
        ab_one[0] = ab_one[0] + wt1 * D * q
        ab_one[1] = ab_one[1] + wt1 * D * r

    assert p_one[0] == p[2] and p_one[1] == p[1] and p_one[2] == p[0]
    assert ab_one[0] == ab[1] and ab_one[1] == ab[0]

    # Check p0 - p2 == E[(1 - 2 r_theta)^2] (same denominator W * D^3)
    assert p[0] - p[2] == e_sq
    assert e_sq > 0
    assert p[0] + p[1] + p[2] == W * D * D * D
    assert ab[0] + ab[1] == W * D * D * D

    check_farkas_4branches(p[0], p[1], p[2], ab[0], ab[1], W * D * D * D)


def check_concrete_q10():
    # q = 1/10, p = (73, 18, 9)/100, a = 82/100, b = 18/100
    p0, p1, p2 = 73, 18, 9
    a, b = 82, 18
    assert p0 + p1 + p2 == 100 and a + b == 100

    # Explicit reduced integer Farkas certificates from COUNTEREXAMPLE.md Sec. 4
    # (3_0) and (4_0): 73*(1) + 9*(2) + 64*(4_0)
    assert 73 * (-p0) + 9 * p2 + 64 * a == 0
    assert 73 * (-p1) + 9 * p1 + 64 * b == 0
    assert 73 * (-p2) + 9 * p0 == 0
    assert 73 + 9 == 82

    # (3_1) and (4_1): 9*(1) + 73*(2) - 64*(3_1)
    assert 9 * (-p0) + 73 * p2 == 0
    assert 9 * (-p1) + 73 * p1 - 64 * b == 0
    assert 9 * (-p2) + 73 * p0 - 64 * a == 0
    assert 9 + 73 == 82

    # (3_0) and (4_1): 9*(1) + 9*(2) + 32*((4_1) - (3_0))
    assert 9 * (-p0) + 9 * p2 + 32 * b == 0
    assert 9 * (-p1) + 9 * p1 + 32 * (a - a) == 0
    assert 9 * (-p2) + 9 * p0 - 32 * b == 0
    assert 9 + 9 == 18

    # (3_1) and (4_0): 41*(1) + 41*(2) + 32*((4_0) - (3_1))
    assert 41 * (-p0) + 41 * p2 + 32 * a == 0
    assert 41 * (-p1) + 41 * p1 + 32 * (b - b) == 0
    assert 41 * (-p2) + 41 * p0 - 32 * a == 0
    assert 41 + 41 == 82

    # Prop. 3.1 consensus mechanism scaled by 64 (so Lambda = 64):
    # tau(0,0) = 100, tau(1,2) = 100, others 0 -> d = (-100, 0, 100)
    d = [-100, 0, 100]
    ic0 = -(p0 * d[0] + p1 * d[1] + p2 * d[2])
    ic1 = p2 * d[0] + p1 * d[1] + p0 * d[2]
    assert ic0 == 6400 and ic1 == 6400  # 100 * Lambda (since p_n scaled by 100)
    # s^pos: strictly prefers 1 over 0 for both o=0 and o=1
    assert a * d[1] + b * d[2] == 1800 > 0
    assert b * d[1] + a * d[2] == 8200 > 0
    # s^neg: strictly prefers 0 over 1 for both o=0 and o=1
    assert -(a * d[0] + b * d[1]) == 8200 > 0
    assert -(b * d[0] + a * d[1]) == 1800 > 0


def check_or_pareto_witness():
    # q = 1/10, tau(0,.) = (10, 5, 0), tau(1,.) = (0, 0, 20), Lambda = 1
    # Use common denominator 10000 for all joint probabilities
    p0 = [7300, 1800, 900]
    p1 = [900, 1800, 7300]
    bp0 = [82, 18]
    bp1 = [18, 82]
    x = [10, 5, 0]
    y = [0, 0, 20]
    d = [y[n] - x[n] for n in range(3)]

    ic0 = sum(p0[n] * (x[n] - y[n]) for n in range(3))
    ic1 = sum(p1[n] * (y[n] - x[n]) for n in range(3))
    assert ic0 == 64000 and ic1 == 128000  # 32/5 and 64/5 (>= 1)

    ev_num = sum(p0[n] * x[n] for n in range(3)) + sum(p1[n] * y[n] for n in range(3))
    # E[V(sbar)] = ev_num / 20000
    assert ev_num == 228000  # 57/5 = 11.4

    # s^pos not-NE at o=0: sum bp0[n] * d[n+1] < 0 (scaled by 100)
    spos0_dev = bp0[0] * d[1] + bp0[1] * d[2]
    assert spos0_dev == -50  # -1/2 < 0

    # s^neg interim payoffs strictly below E[V(sbar)] (multiply by 20000)
    sneg0 = 200 * (bp0[0] * x[0] + bp0[1] * x[1])
    sneg1 = 200 * (bp1[0] * x[0] + bp1[1] * x[1])
    assert sneg0 == 182000 < ev_num  # 9.1 < 11.4
    assert sneg1 == 118000 < ev_num  # 5.9 < 11.4
    assert sneg0 + sneg1 < 2 * ev_num  # ex-ante 7.5 < 11.4

    # s^lie not-NE at o=0 under factored distribution (denominator 10000)
    slie0_fact = 0
    for n in range(2):
        for z in range(2):
            slie0_fact = slie0_fact + bp0[n] * bp0[1 - z] * d[n + z]
    assert slie0_fact == -20480  # -256/125 < 0

    # s^lie not-NE at o=0 under EXACT Bayesian joint distribution (denominator 1000)
    # theta_0: post 9/10, r=1/10, q=9/10; theta_1: post 1/10, r=9/10, q=1/10
    slie0_exact = 0
    for post_num, r, q in [(9, 1, 9), (1, 9, 1)]:
        for n in range(2):
            p_n = r if n == 1 else q
            for z in range(2):
                p_other = r if (1 - z) == 1 else q
                slie0_exact = slie0_exact + post_num * p_n * p_other * d[n + z]
    assert slie0_exact == -3200  # -16/5 < 0


def check_boundary_feasible_examples():
    # 1. Perturbed asymmetric prior at N=3, N_col=2:
    #    pi = (51, 49)/100, r = (1, 9)/10, d = (217, -1000, 230) / 1000
    #    Pr[0] = (51*9 + 49*1)/1000 = 508/1000; Pr[1] = 492/1000
    #    Wait: clear denom 508*1000 for o=0, 492*1000 for o=1 (keep strictly positive denominators)
    wt0 = [(51 * 9, 1, 9), (49 * 1, 9, 1)]
    wt1 = [(51 * 1, 1, 9), (49 * 9, 9, 1)]
    p0 = [sum(w * binom(2, n) * ipow(r, n) * ipow(q, 2 - n) for w, r, q in wt0) for n in range(3)]
    p1 = [sum(w * binom(2, n) * ipow(r, n) * ipow(q, 2 - n) for w, r, q in wt1) for n in range(3)]
    bp0 = [sum(w * (q if n == 0 else r) for w, r, q in wt0) for n in range(2)]
    d = [217, -1000, 230]
    ic0 = -sum(p0[n] * d[n] for n in range(3))
    ic1 = sum(p1[n] * d[n] for n in range(3))
    sp0 = sum(bp0[n] * d[n + 1] for n in range(2))
    sn0 = sum(bp0[n] * d[n] for n in range(2))
    sl0_fact = sum(bp0[n] * bp0[1 - z] * d[n + z] for n in range(2) for z in range(2))
    sl0_exact = sum(
        w * (q if n == 0 else r) * (q if (1 - z) == 0 else r) * d[n + z]
        for w, r, q in wt0
        for n in range(2)
        for z in range(2)
    )
    assert ic0 > 0 and ic1 > 0
    assert sp0 < 0 and sn0 > 0
    assert sl0_fact < 0 and sl0_exact < 0

    # 2. N=4, N_col=3 (m=1, k=2) symmetric q=1/10 with d=(-1, 1, -1, 1)
    wt0_4 = [(9, 1, 9), (1, 9, 1)]
    wt1_4 = [(1, 1, 9), (9, 9, 1)]
    p0_4 = [sum(w * binom(3, n) * ipow(r, n) * ipow(q, 3 - n) for w, r, q in wt0_4) for n in range(4)]
    p1_4 = [sum(w * binom(3, n) * ipow(r, n) * ipow(q, 3 - n) for w, r, q in wt1_4) for n in range(4)]
    bp0_4 = [sum(w * (q if n == 0 else r) for w, r, q in wt0_4) for n in range(2)]
    bp1_4 = [sum(w * (q if n == 0 else r) for w, r, q in wt1_4) for n in range(2)]
    hp0_4 = [sum(w * binom(2, x) * ipow(r, x) * ipow(q, 2 - x) for w, r, q in wt0_4) for x in range(3)]
    d4 = [-1, 1, -1, 1]
    assert -sum(p0_4[n] * d4[n] for n in range(4)) > 0
    assert sum(p1_4[n] * d4[n] for n in range(4)) > 0
    assert sum(bp0_4[n] * d4[n + 2] for n in range(2)) < 0  # s^pos o=0
    assert sum(bp1_4[n] * d4[n] for n in range(2)) > 0      # s^neg o=1
    assert sum(bp0_4[n] * hp0_4[2 - z] * d4[n + z] for n in range(2) for z in range(3)) < 0  # s^lie factored o=0
    sl0_4_exact = sum(
        w * (q if n == 0 else r) * binom(2, 2 - z) * ipow(r, 2 - z) * ipow(q, z) * d4[n + z]
        for w, r, q in wt0_4
        for n in range(2)
        for z in range(3)
    )
    assert sl0_4_exact < 0  # s^lie exact o=0


def main():
    nodes = ast_audit()
    assert nodes > 0

    # 2-type symmetric sweep (24 instances incl. boundary q=0)
    two_type_pairs = [(q, 40) for q in range(0, 20)] + [(1, 10), (1, 100), (49, 100), (1, 1000)]
    for q, D in two_type_pairs:
        check_general_symmetric_model([1, 1], [q, D - q], D)

    # 3-type and 4-type symmetric integer-weight models (10 instances)
    multi_models = [
        ([1, 1, 1], [1, 5, 9], 10),
        ([1, 2, 1], [1, 5, 9], 10),
        ([3, 1, 3], [0, 5, 10], 10),
        ([2, 7, 2], [2, 5, 8], 10),
        ([1, 10, 1], [4, 5, 6], 10),
        ([1, 1, 1, 1], [1, 3, 7, 9], 10),
        ([1, 3, 3, 1], [1, 4, 6, 9], 10),
        ([5, 2, 2, 5], [0, 2, 8, 10], 10),
        ([1, 2, 2, 1], [1, 49, 51, 99], 100),
        ([2, 1, 1, 2], [1, 2, 98, 99], 100),
    ]
    for wts, rns, D in multi_models:
        check_general_symmetric_model(wts, rns, D)

    check_concrete_q10()
    check_or_pareto_witness()
    check_boundary_feasible_examples()

    print(
        "JURCA2621_OK two_type="
        + str(len(two_type_pairs))
        + " multi_type="
        + str(len(multi_models))
        + " concrete_q10=4 or_pareto=1 boundary=2 ast_nodes="
        + str(nodes)
    )
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
