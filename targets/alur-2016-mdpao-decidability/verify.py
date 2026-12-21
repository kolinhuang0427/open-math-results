"""Exact zero-float verifier for scout-3's 9-state counterexample disproving
eventual periodicity of optimal strategies for two-register MDPAOs under the
EXACT CSL 2016 Sec. 2-3 semantics (terminating transitions pay current
valuation nu_0(x), nu_0(y) BEFORE register update delta).

(Alur-Faella-Kannan-Singhania, CSL 2016, LIPIcs 62:29:1-29:20,
doi:10.4230/LIPIcs.CSL.2016.29, Sec. 8 p. 29:20.)

Suites:
0. Zero-float AST audit (no float, complex, /, //, **, %).
1. CSL 2016 Fig. 1 self-check (p. 29:4-5): f_{a^w}(0,0)=1, f_{(ab)^w}(0,0)=1/3
   using the exact same eval_state_action helper.
2. Exact 9-state MDPAO validity (incl. q_init, delta in {0,1}^2, row sums == 1,
   sum_X p >= 1/24) and exact reachability prob 2^{-(m+1)} of (q_0, (m, 0)).
3. Exact Bellman optimality of q_pay, l(n), h(n), q_1, q_3, q_{3b}, q_{3c}
   across n in [-20, 400] at both (n, 0) and shifted (n+7, 7), plus
   exact cancellation Delta(n) == (1/2) r_n.
4. Exact polynomial factorization, C_0 = -3/2, order-2 complex recurrence,
   2 cos(2 theta) = -3/2, and monic Chebyshev check P_1..P_9.
5. Explicit period-refutation check for all candidate periods T in 1..30 across
   n in 1..400.
"""

import ast
from fractions import Fraction


def frac_pow(base, exp):
    if exp < 0:
        return frac_pow(Fraction(base.denominator, base.numerator), -exp)
    res = Fraction(1)
    for _ in range(exp):
        res *= base
    return res


def eval_state_action(delta, probs, f_map, q, g, x0, y0):
    """EXACT CSL 2016 Sec. 3 Bellman operator T (p. 29:6):
    terminating transitions pay CURRENT (x0, y0); state transitions apply delta."""
    dx, dy = delta[(q, g)]
    nx, ny = x0 + dx, y0 + dy
    total = Fraction(0)
    for dst, p in probs[(q, g)].items():
        if dst == "x":
            total += p * x0
        elif dst == "y":
            total += p * y0
        else:
            total += p * (f_map[dst][nx - ny] + ny)
    return total


def build_mdpao():
    """Return exact 9-state (Q, Gamma, delta, probs) using Fractions only."""
    Q = ["qinit", "q0", "qH", "q1", "q3", "q3b", "q3c", "qL", "qpay"]
    Gamma = ["a", "b"]
    delta = {
        ("qinit", "a"): (1, 0), ("qinit", "b"): (1, 0),
        ("q0", "a"): (0, 0), ("q0", "b"): (0, 0),
        ("qH", "a"): (0, 0), ("qH", "b"): (0, 0),
        ("q1", "a"): (0, 1), ("q1", "b"): (0, 1),
        ("q3", "a"): (0, 1), ("q3", "b"): (0, 1),
        ("q3b", "a"): (0, 1), ("q3b", "b"): (0, 1),
        ("q3c", "a"): (0, 1), ("q3c", "b"): (0, 1),
        ("qL", "a"): (0, 1), ("qL", "b"): (0, 0),
        ("qpay", "a"): (1, 1), ("qpay", "b"): (1, 1),
    }
    probs = {
        ("qinit", "a"): {"qinit": Fraction(1, 2), "q0": Fraction(1, 4), "y": Fraction(1, 4)},
        ("qinit", "b"): {"qinit": Fraction(1, 2), "q0": Fraction(1, 4), "y": Fraction(1, 4)},
        ("q0", "a"): {"qH": Fraction(1, 2), "y": Fraction(1, 2)},
        ("q0", "b"): {"qL": Fraction(3, 4), "qpay": Fraction(5, 176), "y": Fraction(39, 176)},
        ("qH", "a"): {"q1": Fraction(1, 3), "q3": Fraction(1, 2), "qpay": Fraction(1, 8), "y": Fraction(1, 24)},
        ("qH", "b"): {"x": Fraction(1)},
        ("q1", "a"): {"qH": Fraction(3, 4), "y": Fraction(1, 4)},
        ("q1", "b"): {"qH": Fraction(3, 4), "y": Fraction(1, 4)},
        ("q3", "a"): {"q3b": Fraction(1, 2), "y": Fraction(1, 2)},
        ("q3", "b"): {"q3b": Fraction(1, 2), "y": Fraction(1, 2)},
        ("q3b", "a"): {"q3c": Fraction(1, 2), "y": Fraction(1, 2)},
        ("q3b", "b"): {"q3c": Fraction(1, 2), "y": Fraction(1, 2)},
        ("q3c", "a"): {"qH": Fraction(1, 2), "y": Fraction(1, 2)},
        ("q3c", "b"): {"qH": Fraction(1, 2), "y": Fraction(1, 2)},
        ("qL", "a"): {"qL": Fraction(1, 2), "y": Fraction(1, 2)},
        ("qL", "b"): {"x": Fraction(1)},
        ("qpay", "a"): {"qpay": Fraction(4, 5), "y": Fraction(1, 5)},
        ("qpay", "b"): {"qpay": Fraction(4, 5), "y": Fraction(1, 5)},
    }
    return Q, Gamma, delta, probs


def poly_mul(p, q):
    out = [Fraction(0)] * (len(p) + len(q) - 1)
    for i, a in enumerate(p):
        for j, b in enumerate(q):
            out[i + j] += a * b
    return out


def poly_eval(p, x):
    acc = Fraction(0)
    for c in reversed(p):
        acc = acc * x + c
    return acc


def main():
    # Suite 0: Self-contained zero-float AST audit
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read())
    banned_names = ("fl" + "oat", "comp" + "lex")
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.Constant,)) and type(node.value).__name__ in banned_names:
            bad.append((type(node.value).__name__, node.lineno))
        if isinstance(node, ast.Name) and node.id in banned_names:
            bad.append((node.id, node.lineno))
        if isinstance(node, (ast.Div, ast.FloorDiv, ast.Pow, ast.Mod)):
            bad.append((type(node).__name__, getattr(node, "lineno", -1)))
    assert not bad, f"AST_BAD: {bad}"
    print("AST_BAD: []")

    # Suite 1: CSL 2016 Fig. 1 (p. 29:4-5) exact semantics self-check
    fig1_delta = {("q", "a"): (1, 0), ("q", "b"): (0, 1)}
    fig1_probs = {
        ("q", "a"): {"q": Fraction(1, 2), "x": Fraction(1, 2)},
        ("q", "b"): {"q": Fraction(1, 2), "y": Fraction(1, 2)},
    }
    # Always-alpha: f_{a^w}(x, y) = x + 1, so f(n, 0) = n + 1; check at (0, 0) and (5, 2)
    f_aw = {"q": {n: Fraction(n + 1) for n in range(-5, 10)}}
    for x0, y0 in ((0, 0), (5, 2)):
        assert eval_state_action(fig1_delta, fig1_probs, f_aw, "q", "a", x0, y0) == Fraction(x0 + 1)
    assert f_aw["q"][0] == Fraction(1)
    # Alternating (ab)^w: f_{(ab)^w}(x, y) = (2x + y + 1)/3, f_{(ba)^w}(x, y) = (x + 2y + 1)/3
    f_ab = {"q": {n: Fraction(2 * n + 1, 3) for n in range(-5, 10)}}
    f_ba = {"q": {n: Fraction(n + 1, 3) for n in range(-5, 10)}}
    for x0, y0 in ((0, 0), (4, 1)):
        assert eval_state_action(fig1_delta, fig1_probs, f_ba, "q", "a", x0, y0) == f_ab["q"][x0 - y0] + y0
        assert eval_state_action(fig1_delta, fig1_probs, f_ab, "q", "b", x0, y0) == f_ba["q"][x0 - y0] + y0
    assert f_ab["q"][0] == Fraction(1, 3)
    print("SUITE 1 PASS: CSL 2016 Fig. 1 exact semantics self-check (f_{a^w}(0,0)=1, f_{(ab)^w}(0,0)=1/3)")

    # Suite 2: Exact 9-state MDPAO validity & reachability from (qinit, (0, 0))
    Q, Gamma, delta, probs = build_mdpao()
    assert len(Q) == 9 and len(Gamma) == 2
    for q in Q:
        for g in Gamma:
            dx, dy = delta[(q, g)]
            assert dx in (0, 1) and dy in (0, 1)
            row = probs[(q, g)]
            assert all(v >= 0 for v in row.values())
            assert sum(row.values(), Fraction(0)) == Fraction(1)
            exit_p = row.get("x", Fraction(0)) + row.get("y", Fraction(0))
            assert exit_p >= Fraction(1, 24), f"exit_p too small at {(q, g)}: {exit_p}"
            for dst in row:
                assert dst in Q or dst in ("x", "y")
    # Confirm qinit -> q0 is reached ONLY along qinit^m q0 with valuation (m, 0) and prob 2^{-(m+1)}
    assert probs[("qinit", "a")] == probs[("qinit", "b")]
    assert not any("q0" in probs[(q, g)] for q in Q if q != "qinit" for g in Gamma)
    assert not any("qinit" in probs[(q, g)] for q in Q if q != "qinit" for g in Gamma)
    p_stay = Fraction(1)
    for m in range(1, 51):
        p_reach = p_stay * probs[("qinit", "a")]["q0"]
        assert p_reach == frac_pow(Fraction(1, 2), m + 1) and p_reach > 0
        p_stay *= probs[("qinit", "a")]["qinit"]
    print("SUITE 2 PASS: 9-state 2-reg 2-action MDPAO valid (sum_X p >= 1/24) + (q0,(m,0)) reachable w/ prob 2^{-(m+1)}")

    # Suite 3: Exact Bellman equations for all 9 states (shifted y=0, 7)
    h = {}
    l = {}
    for n in range(-25, 401):
        l[n] = Fraction(n) if n <= 0 else Fraction(1) - frac_pow(Fraction(1, 2), n)
        if n <= 1:
            h[n] = Fraction(n)
        else:
            h[n] = Fraction(19, 16) + Fraction(1, 4) * h[n - 1] + Fraction(1, 16) * h[n - 3]

    f_map = {
        "qH": h,
        "qL": l,
        "qpay": {n: Fraction(4) for n in range(-30, 405)},
        "q3c": {n: Fraction(1, 2) + Fraction(1, 2) * h[n - 1] for n in range(-24, 401)},
    }
    f_map["q3b"] = {n: Fraction(1, 2) + Fraction(1, 2) * f_map["q3c"][n - 1] for n in range(-23, 401)}
    f_map["q3"] = {n: Fraction(1, 2) + Fraction(1, 2) * f_map["q3b"][n - 1] for n in range(-22, 401)}
    f_map["q1"] = {n: Fraction(3, 4) + Fraction(3, 4) * h[n - 1] for n in range(-24, 401)}
    f_map["q0"] = {
        n: min(
            eval_state_action(delta, probs, f_map, "q0", "a", n, 0),
            eval_state_action(delta, probs, f_map, "q0", "b", n, 0),
        )
        for n in range(-20, 401)
    }
    # Also verify qinit's single-step transition semantics (pays y0 before delta=(1,0)):
    dummy_qinit_map = {"qinit": {n: Fraction(0) for n in range(-5, 10)}, "q0": f_map["q0"]}
    assert eval_state_action(delta, probs, dummy_qinit_map, "qinit", "a", 0, 0) == Fraction(1, 4) * f_map["q0"][1]
    assert eval_state_action(delta, probs, dummy_qinit_map, "qinit", "b", 5, 7) == (
        Fraction(1, 2) * 7 + Fraction(1, 4) * (f_map["q0"][-1] + 7) + Fraction(1, 4) * 7
    )

    for n in range(-20, 401):
        for y_shift in (0, 7):
            x0, y0 = n + y_shift, y_shift
            la = eval_state_action(delta, probs, f_map, "qL", "a", x0, y0) - y_shift
            lb = eval_state_action(delta, probs, f_map, "qL", "b", x0, y0) - y_shift
            assert min(la, lb) == l[n]
            if n < 0:
                assert lb < la
            elif n == 0:
                assert lb == la
            else:
                assert la < lb
            ha = eval_state_action(delta, probs, f_map, "qH", "a", x0, y0) - y_shift
            hb = eval_state_action(delta, probs, f_map, "qH", "b", x0, y0) - y_shift
            assert min(ha, hb) == h[n]
            if n <= 1:
                assert hb < ha
            else:
                assert ha < hb
                assert h[n] < Fraction(2)
            assert eval_state_action(delta, probs, f_map, "qpay", "a", x0, y0) - y_shift == Fraction(4)
            assert eval_state_action(delta, probs, f_map, "q1", "a", x0, y0) - y_shift == f_map["q1"][n]
            assert eval_state_action(delta, probs, f_map, "q3", "a", x0, y0) - y_shift == f_map["q3"][n]
            assert eval_state_action(delta, probs, f_map, "q3b", "a", x0, y0) - y_shift == f_map["q3b"][n]
            assert eval_state_action(delta, probs, f_map, "q3c", "a", x0, y0) - y_shift == f_map["q3c"][n]
            # Verify q0 action independence of y_shift
            q0a = eval_state_action(delta, probs, f_map, "q0", "a", x0, y0) - y_shift
            q0b = eval_state_action(delta, probs, f_map, "q0", "b", x0, y0) - y_shift
            assert min(q0a, q0b) == f_map["q0"][n]
    print("SUITE 3 PASS: Exact Bellman optimality for all components across n in [-20, 400] (shifted y=0,7)")

    # Suite 4: Factorization, C_0, order-2 recurrence, exact Delta(n), Chebyshev irrationality
    fac = poly_mul([Fraction(-1, 2), Fraction(1)], [Fraction(1, 8), Fraction(1, 4), Fraction(1)])
    assert fac == [Fraction(-1, 16), Fraction(0), Fraction(-1, 4), Fraction(1)], fac
    c_star = Fraction(19, 11)
    assert c_star == Fraction(19, 16) + Fraction(5, 16) * c_star
    g = {n: h[n] - c_star for n in range(-1, 401)}
    C0 = g[1] + Fraction(1, 4) * g[0] + Fraction(1, 8) * g[-1]
    assert C0 == Fraction(-3, 2)
    r = {n: g[n] - C0 * frac_pow(Fraction(1, 2), n) for n in range(-1, 401)}
    assert r[-1] == Fraction(3, 11)
    assert r[0] == Fraction(-5, 22)
    assert r[1] == Fraction(1, 44)
    for n in range(1, 401):
        assert r[n] == Fraction(-1, 4) * r[n - 1] + Fraction(-1, 8) * r[n - 2]
        v1 = eval_state_action(delta, probs, f_map, "q0", "a", n, 0)
        v2 = eval_state_action(delta, probs, f_map, "q0", "b", n, 0)
        assert v1 - v2 == Fraction(1, 2) * r[n]
        assert eval_state_action(delta, probs, f_map, "q0", "a", n + 5, 5) - eval_state_action(delta, probs, f_map, "q0", "b", n + 5, 5) == Fraction(1, 2) * r[n]

    # Discriminant of lambda^2 + (1/4)lambda + 1/8 is -7/16 < 0; 2*cos(2*theta) = -3/2
    cos_theta_sq = Fraction(1, 8)
    two_cos_2theta = Fraction(2) * (Fraction(2) * cos_theta_sq - Fraction(1))
    assert two_cos_2theta == Fraction(-3, 2)
    P = [[Fraction(2)], [Fraction(0), Fraction(1)]]
    for k in range(2, 10):
        tP = [Fraction(0)] + P[k - 1]
        prev = P[k - 2] + [Fraction(0)] * (len(tP) - len(P[k - 2]))
        P.append([a - b for a, b in zip(tP, prev)])
        assert P[k][-1] == Fraction(1)
        assert all(c.denominator == 1 for c in P[k])
        assert poly_eval(P[k], two_cos_2theta) != Fraction(2)
    print("SUITE 4 PASS: Factorization, C0=-3/2, exact Delta(n)=r_n/2 (n=1..400), 2cos(2theta)=-3/2 & P_1..P_9")

    # Suite 5: Explicit strict optimal action sequence and refutation of every period T=1..30
    seq = {}
    for n in range(1, 401):
        assert r[n] != 0
        seq[n] = "a" if r[n] < 0 else "b"
    witness_13 = None
    for T in range(1, 31):
        found = None
        for n in range(1, 401 - T):
            if seq[n] != seq[n + T]:
                found = (n, n + T, seq[n], seq[n + T])
                break
        assert found is not None, f"Period T={T} survived on 1..400!"
        if T == 13:
            witness_13 = found
    prefix = "".join("1" if seq[n] == "a" else "2" for n in range(1, 40))
    print(f"SUITE 5 PASS: All periods T=1..30 refuted on n=1..400 (T=13 breaks at {witness_13}); prefix(1..39)={prefix}")
    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
