#!/usr/bin/env python3
"""Pure-stdlib, exact-integer verification for the disproof of
Eriksson, "Toric ideals of homogeneous phylogenetic models"
(arXiv:math/0401175v1; ISSAC 2004, doi:10.1145/1005285.1005308), Conjecture 4.

Zero float, zero complex, zero ast.Div (/), zero ast.Pow (**), zero pow().
"""
import ast
from fractions import Fraction


# ---------------------------------------------------------------------------
# Suite 1: AST Self-Audit
# ---------------------------------------------------------------------------
def run_ast_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            if tname in ("float", "complex"):
                bad.append((node.lineno, f"constant {tname}"))
        elif isinstance(node, ast.Div):
            bad.append((node.lineno, "ast.Div"))
        elif isinstance(node, ast.Pow):
            bad.append((node.lineno, "ast.Pow"))
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("pow", "float", "complex"):
                bad.append((node.lineno, f"call {node.func.id}"))
    assert not bad, f"AST audit failed: {bad}"
    print("[PASS] Suite 1: AST self-audit (0 float/complex/Div/Pow/pow)")


# ---------------------------------------------------------------------------
# Exact binary tree construction
# ---------------------------------------------------------------------------
def attach(t1, t2):
    o1 = 1
    o2 = 1 + len(t1)
    ch = [[o1, o2]]
    for c in t1:
        ch.append([x + o1 for x in c])
    for c in t2:
        ch.append([x + o2 for x in c])
    return ch


def make_C1():
    return attach([[]], [[]])


def make_C2():
    c1 = make_C1()
    return attach(c1, c1)


def make_U(k):
    c2 = make_C2()
    u = [[]]
    for _ in range(k):
        u = attach(c2, attach([[]], u))
    return u


def make_T_m(m):
    t = make_U(1)
    for k in range(2, m + 1):
        t = attach(make_U(k), t)
    return t


def make_T_hat(m):
    return attach([[]], make_T_m(m))


def verify_full_binary_tree(ch):
    n = len(ch)
    seen = [0] * n
    seen[0] = 1
    for u in range(n):
        assert len(ch[u]) in (0, 2), f"Node {u} has {len(ch[u])} children"
        for v in ch[u]:
            assert u < v < n
            seen[v] += 1
    assert seen[0] == 1 and all(seen[v] == 1 for v in range(1, n))


# ---------------------------------------------------------------------------
# Exact piecewise-linear DP verification (exact Fraction arithmetic via
# Fraction(a, b) with zero `/` operator!)
# ---------------------------------------------------------------------------
def F(num, den=1):
    return Fraction(num, den)


def frac_div(a, b):
    assert b != 0
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def eval_pl(pl, t):
    pts, sl, sr = pl
    if t <= pts[0][0]:
        return pts[0][1] + sl * (t - pts[0][0])
    if t >= pts[-1][0]:
        return pts[-1][1] + sr * (t - pts[-1][0])
    for i in range(len(pts) - 1):
        t0, v0 = pts[i]
        t1, v1 = pts[i + 1]
        if t0 <= t <= t1:
            return v0 + frac_div((v1 - v0) * (t - t0), t1 - t0)
    raise AssertionError("Unreachable")


def simplify_pl(pl):
    pts, sl, sr = pl
    pts = sorted(set(pts))
    out = [pts[0]]
    for i in range(1, len(pts)):
        if len(out) >= 2:
            t0, v0 = out[-2]
            t1, v1 = out[-1]
            t2, v2 = pts[i]
            if (v1 - v0) * (t2 - t1) == (v2 - v1) * (t1 - t0):
                out.pop()
        out.append(pts[i])
    while len(out) >= 2 and (out[1][1] - out[0][1]) == sl * (out[1][0] - out[0][0]):
        out.pop(0)
    while len(out) >= 2 and (out[-1][1] - out[-2][1]) == sr * (out[-1][0] - out[-2][0]):
        out.pop()
    return (out, sl, sr)


def clip_pos(pl):
    pts, sl, sr = pl
    zero = F(0)
    new_pts = []
    if sl > 0 and pts[0][1] > 0:
        new_pts.append((pts[0][0] - frac_div(pts[0][1], sl), zero))
        nsl = zero
    elif sl < 0 and pts[0][1] < 0:
        new_pts.append((pts[0][0] - frac_div(pts[0][1], sl), zero))
        nsl = sl
    else:
        nsl = sl if (pts[0][1] > 0 or (pts[0][1] == 0 and sl < 0)) else zero
    for i, (ti, vi) in enumerate(pts):
        new_pts.append((ti, vi if vi > 0 else zero))
        if i + 1 < len(pts):
            t1, v1 = pts[i + 1]
            if (vi < 0 and v1 > 0) or (vi > 0 and v1 < 0):
                tz = ti + frac_div((-vi) * (t1 - ti), v1 - vi)
                new_pts.append((tz, zero))
    if sr > 0 and pts[-1][1] < 0:
        new_pts.append((pts[-1][0] - frac_div(pts[-1][1], sr), zero))
        nsr = sr
    elif sr < 0 and pts[-1][1] > 0:
        new_pts.append((pts[-1][0] - frac_div(pts[-1][1], sr), zero))
        nsr = zero
    else:
        nsr = sr if (pts[-1][1] > 0 or (pts[-1][1] == 0 and sr > 0)) else zero
    return simplify_pl((new_pts, nsl, nsr))


def add_pl(p1, p2):
    ts = sorted({t for t, _ in p1[0]} | {t for t, _ in p2[0]})
    return simplify_pl(([(t, eval_pl(p1, t) + eval_pl(p2, t)) for t in ts], p1[1] + p2[1], p1[2] + p2[2]))


def dp_pl(ch):
    """Exact piecewise-linear (A_S, B_S, M_S, g_S) over ALL real t."""
    n = len(ch)
    data = [None] * n
    zero = F(0)
    one = F(1)
    leaf_a = ([(zero, zero)], zero, zero)
    leaf_b = ([(zero, one)], zero, zero)
    leaf_m = leaf_b
    leaf_g = leaf_b
    t_id = ([(zero, zero)], one, zero)  # dummy unused
    for u in range(n - 1, -1, -1):
        if not ch[u]:
            data[u] = (leaf_a, leaf_b, leaf_m, leaf_g)
        else:
            c1, c2 = ch[u]
            a1, b1, m1, g1 = data[c1]
            a2, b2, m2, g2 = data[c2]
            a = add_pl(m1, m2)
            gp1, gp2 = clip_pos(g1), clip_pos(g2)
            ts_b = sorted({t for t, _ in a1[0]} | {t for t, _ in a2[0]})
            b = simplify_pl(([(t, t + eval_pl(a1, t) + eval_pl(a2, t)) for t in ts_b], one + a1[1] + a2[1], one + a1[2] + a2[2]))
            ts_g = sorted({t for t, _ in gp1[0]} | {t for t, _ in gp2[0]})
            g = simplify_pl(([(t, t - eval_pl(gp1, t) - eval_pl(gp2, t)) for t in ts_g], one - gp1[1] - gp2[1], one - gp1[2] - gp2[2]))
            m = add_pl(a, clip_pos(g))
            data[u] = (a, b, m, g)
    return data[0]


def h_exact(k, t):
    v = F(k) * (t - F(3)) + F(1)
    return v if v > 0 else F(0)


# ---------------------------------------------------------------------------
# Direct tree DP with explicit witness labeling reconstruction
# ---------------------------------------------------------------------------
def edge_count_from_labeling(ch, x):
    cnt = [0, 0, 0, 0]
    for u, kids in enumerate(ch):
        cu = x[u]
        for v in kids:
            cv = x[v]
            cnt[(cu << 1) | cv] += 1
    return tuple(cnt)


def solve_max_with_witness(ch, w, tie_break_zero):
    """Exact integer DP maximizing w . a(ch, x) over ALL x in {0,1}^n.
    Reconstructs an explicit labeling x and checks its edge-count vector directly.
    """
    n = len(ch)
    v0 = [0] * n
    v1 = [0] * n
    pick0 = [None] * n
    pick1 = [None] * n
    for u in range(n - 1, -1, -1):
        s0 = 0
        s1 = 0
        p0 = []
        p1 = []
        for v in ch[u]:
            c00 = v0[v] + w[0]
            c01 = v1[v] + w[1]
            if c00 > c01 or (c00 == c01 and tie_break_zero):
                s0 += c00
                p0.append(0)
            else:
                s0 += c01
                p0.append(1)
            c10 = v0[v] + w[2]
            c11 = v1[v] + w[3]
            if c10 > c11 or (c10 == c11 and tie_break_zero):
                s1 += c10
                p1.append(0)
            else:
                s1 += c11
                p1.append(1)
        v0[u] = s0
        v1[u] = s1
        pick0[u] = p0
        pick1[u] = p1
    if v0[0] > v1[0] or (v0[0] == v1[0] and tie_break_zero):
        rc = 0
        best = v0[0]
    else:
        rc = 1
        best = v1[0]
    x = [0] * n
    x[0] = rc
    for u in range(n):
        ps = pick0[u] if x[u] == 0 else pick1[u]
        for idx, v in enumerate(ch[u]):
            x[v] = ps[idx]
    a = edge_count_from_labeling(ch, x)
    assert w[0] * a[0] + w[1] * a[1] + w[2] * a[2] + w[3] * a[3] == best
    return best, a, x


def main():
    run_ast_audit()

    # Suite 2: Verify Lemma 2 (C_1, C_2, U_1..U_10) identically on [2, 3]
    c1 = make_C1()
    c2 = make_C2()
    verify_full_binary_tree(c1)
    verify_full_binary_tree(c2)
    assert len(c1) == 3 and len(c2) == 7
    _, _, m_c1, g_c1 = dp_pl(c1)
    _, _, m_c2, g_c2 = dp_pl(c2)
    sample_ts = [F(2), F(9, 4), F(5, 2), F(11, 4), F(3)]
    for t in sample_ts:
        assert eval_pl(g_c1, t) == t - F(2)
        assert eval_pl(m_c1, t) == t
        assert eval_pl(g_c2, t) == F(4) - t
        assert eval_pl(m_c2, t) == t + F(4)
    # Check exact breakpoint sets inside [2, 3]
    for k in range(1, 11):
        uk = make_U(k)
        verify_full_binary_tree(uk)
        assert len(uk) == 10 * k + 1
        a_u, _, m_u, g_u = dp_pl(uk)
        test_ts = {F(2), F(3)} | {F(3 * j - 1, j) for j in range(2, k + 2)}
        test_ts |= {t for t, _ in g_u[0] if F(2) <= t <= F(3)}
        test_ts |= {t for t, _ in a_u[0] if F(2) <= t <= F(3)}
        test_ts |= {t for t, _ in m_u[0] if F(2) <= t <= F(3)}
        for t in sorted(test_ts):
            assert eval_pl(a_u, t) == F(2 * k) * t + F(4 * k), (k, t)
            if k == 1:
                assert eval_pl(g_u, t) == t - F(2)
                assert eval_pl(m_u, t) == F(3) * t + F(2)
            else:
                thresh = F(3) - F(1, k - 1)
                exp_g = (t - F(3)) if t <= thresh else (F(k) * (t - F(3)) + F(1))
                assert eval_pl(g_u, t) == exp_g, (k, t, eval_pl(g_u, t), exp_g)
                assert eval_pl(m_u, t) == F(2 * k) * t + F(4 * k) + h_exact(k, t)
    print("[PASS] Suite 2: Lemma 2 exact PL identities for C_1, C_2, U_1..U_10 on [2, 3]")

    # Suite 3: Verify Lemma 3 (T_1..T_12) exact PL identities on [2, 3]
    for m in range(1, 13):
        tm = make_T_m(m)
        verify_full_binary_tree(tm)
        assert len(tm) == 5 * m * m + 7 * m - 1
        _, _, m_t, g_t = dp_pl(tm)
        test_ts = {F(2), F(3)} | {F(3 * j - 1, j) for j in range(2, m + 2)}
        test_ts |= {t for t, _ in g_t[0] if F(2) <= t <= F(3)}
        test_ts |= {t for t, _ in m_t[0] if F(2) <= t <= F(3)}
        for t in sorted(test_ts):
            alt = sum((1 if (k & 1) == 0 else -1) * h_exact(k, t) for k in range(2, m + 1))
            if (m & 1) == 0:
                r = m // 2
                exp_g = F(2) - alt
                assert F(1) <= exp_g <= F(2)
                assert eval_pl(g_t, t) == exp_g, (m, t)
                exp_m = (
                    F(4 * r * r + 3 * r) * t
                    + F(8 * r * r + 4 * r)
                    + sum(h_exact(2 * i + 1, t) for i in range(1, r))
                )
                assert eval_pl(m_t, t) == exp_m, (m, t, eval_pl(m_t, t), exp_m)
            else:
                exp_g = (t - F(2)) + alt
                assert exp_g >= t - F(2) >= 0
                assert eval_pl(g_t, t) == exp_g, (m, t)
    print("[PASS] Suite 3: Lemma 3 exact PL identities for T_1..T_12 on [2, 3]")

    # Suite 4: Verify Theorem 1 direct supporting-hyperplane witnesses for r = 1..8
    for r in range(1, 9):
        m = 2 * r
        th = make_T_hat(m)
        verify_full_binary_tree(th)
        n = len(th)
        assert n == 20 * r * r + 14 * r + 1
        bps = [F(2)] + [F(3 * (2 * i + 1) - 1, 2 * i + 1) for i in range(1, r)] + [F(3)]
        verts = []
        for j in range(r):
            mid = frac_div(bps[j] + bps[j + 1], F(2))
            p, q = mid.numerator, mid.denominator
            M = 2 * q * n + 1
            w = (0, 2 * q, p - q, -M)
            b0, a0, x0 = solve_max_with_witness(th, w, True)
            b1, a1, x1 = solve_max_with_witness(th, w, False)
            assert b0 == b1 and a0 == a1, (r, j, a0, a1)
            assert x0[0] == 0 and a0[3] == 0
            s_j = 4 * r * r + 3 * r + j * j + 2 * j
            assert a0[2] == 2 * s_j, (r, j, a0[2], 2 * s_j)
            exp_m_val = (
                F(4 * r * r + 3 * r) * mid
                + F(8 * r * r + 4 * r)
                + sum(h_exact(2 * i + 1, mid) for i in range(1, r))
            )
            assert F(b0) == F(2 * q) * (F(1) + exp_m_val)
            verts.append(a0)
        # All-1 vertex with a_11 = n - 1
        v_all1 = edge_count_from_labeling(th, [1] * n)
        assert v_all1 == (0, 0, 0, n - 1)
        all_verts = verts + [v_all1]
        assert len(set(all_verts)) == r + 1
        print(f"[PASS] Suite 4 (r={r}, n={n:4d}): {r + 1} strictly exposed distinct vertices verified (a10/2 = {[v[2] // 2 for v in verts]})")

    # Suite 5: Brute-force exact check on small tree C_2 (7 nodes, 2^7=128 labelings)
    c2 = make_C2()
    for p, q in ((2, 1), (5, 2), (11, 4), (3, 1)):
        M = 2 * q * len(c2) + 1
        w = (0, 2 * q, p - q, -M)
        dp_val, dp_a, _ = solve_max_with_witness(c2, w, True)
        bf_val = None
        for mask in range(1 << len(c2)):
            x = [(mask >> i) & 1 for i in range(len(c2))]
            a = edge_count_from_labeling(c2, x)
            val = w[0] * a[0] + w[1] * a[1] + w[2] * a[2] + w[3] * a[3]
            if bf_val is None or val > bf_val:
                bf_val = val
        assert dp_val == bf_val
    print("[PASS] Suite 5: Brute-force cross-check on C_2 (128 labelings, 4 slopes)")
    print("ALL 5 SUITES PASSED")


if __name__ == "__main__":
    main()
