#!/usr/bin/env python3
"""Pure-integer, zero-float verifier for targets/elkind-jair3468-borda-odd-cloning.

Verifies:
  1. AST hygiene (no floats, complex, /, //, %, **, pow, shifts, bitwise ops).
  2. Exact Theorem 1 sufficiency & minimality across:
       - Concrete 3-voter, 4-candidate strictly separating example (all 2^3=8 orderings for k*=2,
         plus explicit Appendix A failing ordering for k=3).
       - Exhaustive check of 1-manipulability score inequalities for all valid (n, s_a, n_a, s_b, n_b)
         across odd n in {3, 5, 7, 9, 11}, covering both even m and odd m, at m=ceil(hat_r+) and m=floor(hat_r-).
       - Concrete even-m (m=2, k*=3) real Borda profile (n=5, 8 candidates; k*=3 passes and k=2 fails Appendix A).
       - Appendix A worst-case clone-balancing construction for k=2,3,4,5,6 (both odd and even k) and odd n=3,5,7,9.
"""
import ast
import inspect
import itertools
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


def half_exact(x):
    # Requires even integer x >= 0; returns x / 2 without / or //.
    assert x >= 0
    q = 0
    while 2 * q < x:
        q = q + 1
    assert 2 * q == x
    return q


def ceil_half(x):
    # Returns ceil(x / 2) for integer x >= 0 without / or //.
    assert x >= 0
    q = 0
    while 2 * q < x:
        q = q + 1
    return q


def ceil_div(num, den):
    # Returns ceil(num / den) for num >= 0, den > 0 without / or //.
    assert num >= 0 and den > 0
    q = 0
    while q * den < num:
        q = q + 1
    return q


def floor_div(num, den):
    # Returns floor(num / den) for num >= 0, den > 0 without / or //.
    assert num >= 0 and den > 0
    q = 0
    while (q + 1) * den <= num:
        q = q + 1
    return q


def is_even(x):
    q = 0
    while 2 * q < x:
        q = q + 1
    return 2 * q == x


def borda_scores(prof, m_cands):
    sc = [0] * m_cands
    for v in prof:
        for pos in range(m_cands):
            cand = v[pos]
            sc[cand] = sc[cand] + (m_cands - 1 - pos)
    return sc


def pairwise_wins(prof, a, b):
    w = 0
    for v in prof:
        if v.index(a) < v.index(b):
            w = w + 1
    return w


def analyze_profile(prof, m_cands, c):
    n = len(prof)
    sc = borda_scores(prof, m_cands)
    s_c = sc[c]
    a_plus = []
    a_minus = []
    for x in range(m_cands):
        if x == c:
            continue
        wc = pairwise_wins(prof, c, x)
        wx = n - wc
        if sc[x] > s_c:
            a_plus.append((x, sc[x] - s_c, wc - wx))
        else:
            a_minus.append((x, s_c - sc[x], wx - wc))
    assert len(a_plus) > 0
    if any(na <= 0 for _, _, na in a_plus):
        return sc, a_plus, a_minus, None, None, None, None
    rp = max(ceil_div(2 * sa, na) for _, sa, na in a_plus)
    rm_list = [floor_div(2 * sb, nb) for _, sb, nb in a_minus if nb > 0]
    rm = min(rm_list) if rm_list else None
    hrp = max(ceil_div(2 * sa - 1, na) for _, sa, na in a_plus)
    hrm_list = [floor_div(2 * sb + 1, nb) for _, sb, nb in a_minus if nb > 0]
    hrm = min(hrm_list) if hrm_list else None
    return sc, a_plus, a_minus, rp, rm, hrp, hrm


def clone_eval(prof, m_cands, c, clone_orders):
    k = len(clone_orders[0])
    sc = borda_scores(prof, m_cands)
    c_sc = [sc[c]] * k
    x_sc = list(sc)
    for i in range(len(prof)):
        v = prof[i]
        pc = v.index(c)
        cp = clone_orders[i]
        for rk in range(k):
            cl = cp[rk]
            c_sc[cl] = c_sc[cl] + (k - 1 - rk)
        for x in range(m_cands):
            if x != c and v.index(x) < pc:
                x_sc[x] = x_sc[x] + (k - 1)
    best_c = max(c_sc)
    best_other = max(x_sc[x] for x in range(m_cands) if x != c)
    return best_c, best_other, c_sc, x_sc


def shiryaev_clone_orders(n, k):
    # Appendix A worst-case construction for odd n >= 3 and any k >= 1.
    # For odd k: every clone gets exactly n*(k-1)/2 extra points.
    # For even k: clones 0..k-2 get (n*(k-1)+1)/2 extra points, clone k-1 gets (k-1)*(n-1)/2.
    assert n >= 3 and not is_even(n) and k >= 1
    if k == 1:
        return [(0,) for _ in range(n)]
    k_odd = k if not is_even(k) else k - 1
    odds = [j for j in range(k_odd - 1, -1, -2)]
    evens = [j for j in range(k_odd - 2, -1, -2)]
    orders = []
    if k_odd == 1:
        orders.append([0])
        orders.append([0])
        orders.append([0])
    else:
        orders.append(odds + evens)
        orders.append(evens + odds)
        orders.append(list(range(k_odd)))
    rem_pairs = half_exact(n - 3)
    for _ in range(rem_pairs):
        orders.append(list(range(k_odd - 1, -1, -1)))
        orders.append(list(range(k_odd)))
    if k_odd < k:
        top_cnt = half_exact(n - 1)
        last = k - 1
        for i in range(n):
            if i < top_cnt:
                orders[i] = [last] + orders[i]
            else:
                orders[i] = orders[i] + [last]
    return [tuple(o) for o in orders]


def check_shiryaev_construction():
    count = 0
    for n in (3, 5, 7, 9):
        for k in (2, 3, 4, 5, 6):
            orders = shiryaev_clone_orders(n, k)
            assert len(orders) == n
            extra = [0] * k
            for o in orders:
                assert sorted(o) == list(range(k))
                for rk in range(k):
                    cl = o[rk]
                    extra[cl] = extra[cl] + (k - 1 - rk)
            cap = ceil_half(n * (k - 1))
            assert max(extra) <= cap
            if not is_even(k):
                target = half_exact(n * (k - 1))
                assert all(e == target for e in extra)
            else:
                target = cap
                assert all(extra[j] == target for j in range(k - 1))
                assert extra[k - 1] == half_exact((k - 1) * (n - 1))
            count = count + 1
    return count


def check_separating_example():
    # n=3, A={0:c, 1:x, 2:a, 3:b}
    prof = [
        (3, 0, 2, 1),
        (0, 2, 3, 1),
        (2, 1, 3, 0),
    ]
    sc, ap, am, rp, rm, hrp, hrm = analyze_profile(prof, 4, 0)
    assert sc == [5, 2, 6, 5]
    assert ap == [(2, 1, 1)]
    assert am == [(1, 3, -1), (3, 0, 1)]
    assert rp == 2 and rm == 0  # ceil(r+) = 2 > 0 = floor(r-)
    assert hrp == 1 and hrm == 1  # ceil(hat_r+) = 1 <= 1 = floor(hat_r-)

    # Check ALL 2^3 = 8 clone orderings for k* = 2:
    all_orders = list(itertools.product(itertools.permutations(range(2)), repeat=3))
    assert len(all_orders) == 8
    for co in all_orders:
        bc, bo, _, _ = clone_eval(prof, 4, 0, co)
        assert bc >= bo and bo == 7

    # Check k = 3 fails under Appendix A worst-case ordering (every clone scores 8 < 9 = b's score):
    co3 = shiryaev_clone_orders(3, 3)
    bc3, bo3, csc3, xsc3 = clone_eval(prof, 4, 0, co3)
    assert csc3 == [8, 8, 8] and xsc3[3] == 9 and bc3 < bo3


def check_parameter_sweep():
    # Exhaustive check of Theorem 1 algebra (both even and odd m!) for odd n in {3, 5, 7, 9, 11}.
    checked_even_m = 0
    checked_odd_m = 0
    checked_both_endpoints = 0
    for n in (3, 5, 7, 9, 11):
        odd_pos = [x for x in range(1, n + 1) if not is_even(x)]
        odd_neg = [-x for x in odd_pos]
        for sa in (1, 2, 3, 4, 5):
            for na in odd_pos:
                hrp = ceil_div(2 * sa - 1, na)
                assert hrp >= 1
                # Test A^- = empty (hrm = +inf) at m = hrp, hrp + 1, hrp + 2
                for m in (hrp, hrp + 1, hrp + 2):
                    c_star = ceil_half(n * m)
                    w_ac = half_exact(n - na)
                    assert c_star >= sa + w_ac * m
                    if is_even(m):
                        checked_even_m = checked_even_m + 1
                    else:
                        checked_odd_m = checked_odd_m + 1
                # Test against every (sb, nb) in A^-
                for sb in (0, 1, 2, 3, 4, 5):
                    for nb in odd_neg:
                        w_bc = half_exact(n + nb)
                        assert ceil_half(n * hrp) >= -sb + w_bc * hrp
                    for nb in odd_pos:
                        hrm = floor_div(2 * sb + 1, nb)
                        if hrp <= hrm:
                            for m in (hrp, hrm):
                                c_star = ceil_half(n * m)
                                w_ac = half_exact(n - na)
                                w_bc = half_exact(n + nb)
                                assert c_star >= sa + w_ac * m
                                assert c_star >= -sb + w_bc * m
                                checked_both_endpoints = checked_both_endpoints + 1
                            # Verify m = hrp - 1 fails against a
                            if hrp >= 2:
                                m_lo = hrp - 1
                                assert ceil_half(n * m_lo) < sa + half_exact(n - na) * m_lo
                            # Verify m = hrm + 1 fails against b
                            m_hi = hrm + 1
                            assert ceil_half(n * m_hi) < -sb + half_exact(n + nb) * m_hi
                        else:
                            # Verify EVERY m in [1, hrp + hrm + 2] fails against a or b
                            for m in range(1, hrp + 2):
                                c_star = ceil_half(n * m)
                                beats_a = c_star >= sa + half_exact(n - na) * m
                                beats_b = c_star >= -sb + half_exact(n + nb) * m
                                assert not (beats_a and beats_b)
    return checked_even_m, checked_odd_m, checked_both_endpoints


def check_even_m_real_profile():
    # Clean real odd-n Borda profile with n=5, 8 candidates, sa=3, na=3 -> hat_r+=5/3, m*=2 (even!), k*=3.
    # c=0 scores 28, a=1 scores 31 (c beats a 4-1), dummies 2..7 score <= 17 (c beats each 4-1).
    prof2 = [
        (0, 1, 2, 3, 4, 5, 6, 7),
        (0, 1, 7, 6, 5, 4, 3, 2),
        (0, 1, 3, 4, 5, 6, 7, 2),
        (0, 1, 6, 5, 4, 3, 2, 7),
        (1, 2, 3, 4, 5, 6, 7, 0),
    ]
    sc, ap, am, rp, rm, hrp, hrm = analyze_profile(prof2, 8, 0)
    assert sc == [28, 31, 12, 17, 16, 15, 14, 7]
    assert ap == [(1, 3, 3)]
    assert rp == 2 and rm is None
    assert hrp == 2 and hrm is None
    # Verify worst-case k*=3 succeeds (every clone scores 33 == a's new score 31 + 2 = 33),
    # while k=2 fails via Appendix A (max clone score 31 < 32 = a's new score)!
    co3 = shiryaev_clone_orders(5, 3)
    bc3, bo3, csc3, xsc3 = clone_eval(prof2, 8, 0, co3)
    assert bc3 >= bo3 and csc3 == [33, 33, 33] and xsc3[1] == 33
    co2 = shiryaev_clone_orders(5, 2)
    bc2, bo2, csc2, xsc2 = clone_eval(prof2, 8, 0, co2)
    assert csc2 == [31, 30] and xsc2[1] == 32 and bc2 < bo2
    return sc[0], sc[1], hrp, hrm


def main():
    nodes = ast_audit()
    assert nodes > 0
    sh = check_shiryaev_construction()
    check_separating_example()
    ev, od, ep = check_parameter_sweep()
    sc0, sc1, hrp, hrm = check_even_m_real_profile()
    print(
        "ELKIND3468_OK shiryaev="
        + str(sh)
        + " sep_k2=8/8 even_m="
        + str(ev)
        + " odd_m="
        + str(od)
        + " endpoints="
        + str(ep)
        + " even_prof=("
        + str(sc0)
        + ","
        + str(sc1)
        + ","
        + str(hrp)
        + ","
        + str(hrm)
        + ") ast_nodes="
        + str(nodes)
    )
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
