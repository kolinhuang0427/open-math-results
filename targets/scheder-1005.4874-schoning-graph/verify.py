"""Zero-float exact Fraction verifier for scheder-1005.4874-schoning-graph."""

import ast
from fractions import Fraction
from math import comb
from pathlib import Path


def ast_self_audit():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError("Float literal forbidden")
        if isinstance(node, (ast.Div, ast.FloorDiv, ast.Mod)):
            raise AssertionError(f"Division/mod operator forbidden: {type(node).__name__}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            raise AssertionError("float() call forbidden")
    return nodes


def fdiv(a, b):
    """Exact Fraction quotient a / b with no '/' operator."""
    af = a if isinstance(a, Fraction) else Fraction(a)
    bf = b if isinstance(b, Fraction) else Fraction(b)
    if bf == 0:
        raise ZeroDivisionError("fdiv by zero")
    return af * Fraction(bf.denominator, bf.numerator)


def mat_from_adj(adj):
    """Uniform row-stochastic transition matrix P from adjacency lists."""
    d = len(adj)
    P = []
    for u in range(d):
        deg = len(adj[u])
        assert deg >= 1
        row = [Fraction(0)] * d
        for v in adj[u]:
            row[v] = row[v] + Fraction(1, deg)
        P.append(row)
    return P


def is_row_stochastic(P):
    d = len(P)
    for u in range(d):
        if len(P[u]) != d:
            return False
        if any(x < 0 for x in P[u]):
            return False
        if sum(P[u], Fraction(0)) != 1:
            return False
    return True


def is_doubly_stochastic(P):
    if not is_row_stochastic(P):
        return False
    d = len(P)
    for v in range(d):
        if sum((P[u][v] for u in range(d)), Fraction(0)) != 1:
            return False
    return True


def qsqrt5_add(a, b):
    return (a[0] + b[0], a[1] + b[1])


def qsqrt5_sub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def qsqrt5_mul(a, b):
    # (a0 + a1*sqrt(5))*(b0 + b1*sqrt(5))
    return (a[0] * b[0] + 5 * a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def qsqrt5_inv(a):
    # 1 / (a0 + a1*sqrt(5)) = (a0 - a1*sqrt(5)) / (a0^2 - 5*a1^2)
    norm = a[0] * a[0] - 5 * a[1] * a[1]
    assert norm != 0
    return (fdiv(a[0], norm), fdiv(-a[1], norm))


def qsqrt5_pos(a):
    """Exact sign check for a0 + a1*sqrt(5) > 0."""
    x, y = a
    if x == 0 and y == 0:
        return False
    if x >= 0 and y >= 0:
        return True
    if x <= 0 and y <= 0:
        return False
    if x > 0 and y < 0:
        return x * x > 5 * y * y
    return 5 * y * y > x * x


def qsqrt5_lt(a, b):
    return qsqrt5_pos(qsqrt5_sub(b, a))


def check_eu4_dp_and_tier_algebra():
    # eu4 = [[1, 2], [2], [3, 0], [0]], k=2, c*=1, target = (1/2)^n
    # Exact DP for P(hit 1^n in <= T steps) under A_0 (prefer max-weight wrong color: 0 > 2 > 3)
    lo, hi, b_ub = exact_eu4_fixed_point_check()
    w_lo = [fdiv(Fraction(3) - hi, 2 * hi), Fraction(1), Fraction(2) - hi, fdiv(Fraction(3) - hi, 2 * hi * hi)]
    w_hi = [fdiv(Fraction(3) - lo, 2 * lo), Fraction(1), Fraction(2) - lo, fdiv(Fraction(3) - lo, 2 * lo * lo)]
    assert w_lo[0] > w_hi[3] and w_lo[3] > w_hi[2]
    # Check Lemma 2 tier algebra: for H_1 = {1, 0} (threshold w^(1) = w_lo[0] > b_ub)
    # No! Check b_ub vs w_0: b ≈ 0.395, w_0 ≈ 0.299 < b_ub! So J = 0 (only w_1 = 1 > b)!
    # Still test H_0 = {1} and g_0(1)=1, g_0(v)=w_hi[v] for v != 1!
    assert w_hi[0] < b_ub and w_hi[3] < b_ub and w_hi[2] < b_ub
    # Exact DP on eu4 (k=2, c*=1, target = (1/2)^n) under A_0 (prefer max-weight wrong color: 0 > 3 > 2)
    def dp_eu4(n, T):
        states = []
        for n0 in range(n + 1):
            for n1 in range(n + 1 - n0):
                for n2 in range(n + 1 - n0 - n1):
                    states.append((n0, n1, n2, n - n0 - n1 - n2))
        val = {s: Fraction(1) if s[1] == n else Fraction(0) for s in states}
        for _ in range(T):
            nv = {}
            for n0, n1, n2, n3 in states:
                if n1 == n:
                    nv[(n0, n1, n2, n3)] = Fraction(1)
                    continue
                if n1 >= 1:
                    t0 = 1 if n0 >= 1 else 0
                    t3 = 1 if (not t0 and n3 >= 1) else 0
                    t2 = 1 - t0 - t3
                    chosen = [(1, 1), (0, t0), (3, t3), (2, t2)]
                else:
                    t0 = min(2, n0)
                    t3 = min(2 - t0, n3)
                    t2 = 2 - t0 - t3
                    chosen = [(0, t0), (3, t3), (2, t2)]
                ev = Fraction(0)
                for col, cnt in chosen:
                    if cnt == 0:
                        continue
                    if col == 0:
                        step = Fraction(1, 2) * val[(n0 - 1, n1 + 1, n2, n3)] + Fraction(1, 2) * val[(n0 - 1, n1, n2 + 1, n3)]
                    elif col == 1:
                        step = val[(n0, n1 - 1, n2 + 1, n3)]
                    elif col == 2:
                        step = Fraction(1, 2) * val[(n0, n1, n2 - 1, n3 + 1)] + Fraction(1, 2) * val[(n0 + 1, n1, n2 - 1, n3)]
                    else:
                        step = val[(n0 + 1, n1, n2, n3 - 1)]
                    ev = ev + Fraction(cnt, 2) * step
                nv[(n0, n1, n2, n3)] = ev
            val = nv
        tot = Fraction(0)
        for n0, n1, n2, n3 in states:
            cnt = comb(n, n0) * comb(n - n0, n1) * comb(n - n0 - n1, n2)
            tot = tot + cnt * val[(n0, n1, n2, n3)]
        return fdiv(tot, 4 ** n)

    p6 = dp_eu4(6, 24)
    assert p6 < Fraction(1, 2) ** 6
    return p6 < Fraction(1, 2) ** 6


def exact_alpha_eu4():
    # P = [[0, 1/2, 1/2, 0], [0, 0, 1, 0], [1/2, 0, 0, 1/2], [1, 0, 0, 0]]
    # alpha*P = alpha:
    # col 0: a2/2 + a3 = a0
    # col 1: a0/2 = a1
    # col 2: a0/2 + a1 = a2 => a2 = a0
    # col 3: a2/2 = a3 => a3 = a0/2
    # Check col 0: a0/2 + a0/2 = a0! YES!
    # So alpha = (2, 1, 2, 1), NOT (2, 1, 2, 2)!
    return [Fraction(2), Fraction(1), Fraction(2), Fraction(1)]


def exact_eu4_fixed_point_check():
    P = mat_from_adj([[1, 2], [2], [3, 0], [0]])
    alpha = exact_alpha_eu4()
    for v in range(4):
        assert sum((alpha[u] * P[u][v] for u in range(4)), Fraction(0)) == alpha[v]
    # Check exact Lemma 1 solution on eu4 with k=2, c*=1:
    # w1 = 1, w2 = mu = 2 - lam, w0 = (1 + mu)/(2 lam), w3 = w0 / lam
    # Wait: check (w0 + w3)/2 = lam * w2 = lam * mu => w0 (1 + 1/lam) = 2 lam mu
    # (1 + 2 - lam)(lam + 1) = 4 lam^3 (2 - lam) => (3 - lam)(lam + 1) = 4 lam^3 (2 - lam)
    # Wait: P(w) has w0 = (1 + w2)/(2 lam), w3 = w0/lam, (w0+w3)/2 = lam w2, w2 = 2 - lam
    # Expand: 4 lam^3 (2 - lam) - (3 - lam)(lam + 1) = 0
    # At lam = 1: 4 - 4 = 0. Factor (lam - 1):
    # -4 lam^4 + 8 lam^3 + lam^2 - 2 lam - 3 = -(lam - 1)(4 lam^3 - 4 lam^2 - 5 lam - 3)
    # Check f(lam) = 4 lam^3 - 4 lam^2 - 5 lam - 3:
    def f(x):
        return 4 * x * x * x - 4 * x * x - 5 * x - 3

    lo = Fraction(3, 2)
    hi = Fraction(2)
    assert f(lo) < 0 and f(hi) > 0
    for _ in range(40):
        mid = (lo + hi) * Fraction(1, 2)
        if f(mid) < 0:
            lo = mid
        else:
            hi = mid
    # Verify weighted sum alpha*w <= 2 at lo and strict b < 1/2!
    # At x in [lo, hi]: w1=1, w2 = 2-x, w0 = (3-x)/(2x), w3 = (3-x)/(2x^2)
    def weights(x):
        w1 = Fraction(1)
        w2 = Fraction(2) - x
        w0 = fdiv(Fraction(3) - x, 2 * x)
        w3 = fdiv(Fraction(3) - x, 2 * x * x)
        return [w0, w1, w2, w3]

    # Since w0, w2, w3 are decreasing in x, w(lo) gives an upper bound on w(lam*)
    # and check P(w(lo)) <= lo * w(lo) vs hi! Use rigorous interval arithmetic:
    w_hi = weights(lo)  # entrywise >= w(lam*)
    w_lo = weights(hi)  # entrywise <= w(lam*)
    assert all(Fraction(0) < w_lo[i] <= w_hi[i] <= Fraction(1) for i in range(4))
    # Verify sum_v alpha_v * w_v <= 2*alpha_1 = 2 (in fact for eu4, sum_v alpha_v * w_v = 2 exactly at lam*!)
    # Check b = sum(w)/4 < 1/2 strictly!
    b_ub = fdiv(sum(w_hi, Fraction(0)), 4)
    assert b_ub < Fraction(1, 2)
    return (lo, hi, b_ub)


def check_ds4_qsqrt5():
    # ds4: 0->{1,3}, 1->{2}, 2->{1,3}, 3->{0}
    # Doubly stochastic, non-regular, non-vertex-transitive!
    adj = [[1, 3], [2], [1, 3], [0]]
    P = mat_from_adj(adj)
    assert is_doubly_stochastic(P)
    # Check non-regular (out-degrees 2, 1, 2, 1)
    degs = [len(a) for a in adj]
    assert degs == [2, 1, 2, 1]
    # Exact values in Q(sqrt(5)):
    # phi = (1 + sqrt(5))/2, mu = (3 - sqrt(5))/2, lam = phi, a = 2 - phi = mu, b = sqrt(5) - 2
    lam = (Fraction(1, 2), Fraction(1, 2))
    mu = (Fraction(3, 2), Fraction(-1, 2))
    one = (Fraction(1), Fraction(0))
    zero = (Fraction(0), Fraction(0))
    half = (Fraction(1, 2), Fraction(0))
    # Check lam = 2 - mu (for k=2)
    assert qsqrt5_add(lam, mu) == (Fraction(2), Fraction(0))
    # w^(c) for each c in {0, 1, 2, 3}:
    # c=0: w0=1, w1=mu, w2=sqrt(5)-2, w3=mu
    # Wait: check c=0! (Pw)_0 = (w1+w3)/2 = mu. (Pw)_1 = w2 = lam*w1?
    # Let's check: mu*lam = (3-sqrt5)(1+sqrt5)/4 = (2sqrt5 - 2)/4 = (sqrt5 - 1)/2 = phi - 1!
    # So w2 = phi - 1! Check (Pw)_2 = (w1+w3)/2 = mu = lam * w2?
    # lam * (phi - 1) = phi^2 - phi = 1 != mu!
    # So solve explicitly for c=0 and c=1 in Q(sqrt(5))!
    # c=0 (and by symmetry 0<->2, c=2): w0=1, w1=w3=x, w2=y with x+y+x = 1 => y = 1 - 2x.
    #   (Pw)_0 = (w1 + w3)/2 = x = mu => lam = 2 - x.
    #   (Pw)_1 = w2 = 1 - 2x = lam * x = (2 - x) x = 2x - x^2 => x^2 - 4x + 1 = 0!
    #   WAIT: check (Pw)_3 = w0 = 1 = lam * x? NO! w1 != w3!
    #   (Pw)_0 = (w1 + w3)/2 = mu
    #   (Pw)_1 = w2 = lam * w1
    #   (Pw)_2 = (w1 + w3)/2 = mu = lam * w2 => w2 = mu / lam
    #   (Pw)_3 = w0 = 1 = lam * w3 => w3 = 1 / lam!
    #   Then w1 = w2 / lam = mu / lam^2!
    #   And (w1 + w3)/2 = mu => mu / lam^2 + 1 / lam = 2 mu => mu + lam = 2 mu lam^2!
    #   With mu = 2 - lam: 2 = 2 (2 - lam) lam^2 => lam^2 (2 - lam) = 1 => lam^3 - 2 lam^2 + 1 = 0!
    #   Factor: (lam - 1)(lam^2 - lam - 1) = 0 => lam = (1 + sqrt(5))/2!!
    phi = (Fraction(1, 2), Fraction(1, 2))
    inv_phi = qsqrt5_inv(phi)  # (sqrt(5)-1)/2
    inv_phi2 = qsqrt5_mul(inv_phi, inv_phi)  # (3-sqrt(5))/2 = mu!
    # Note phi^2 = phi + 1, so mu = 2 - phi = 1/phi^2!
    assert qsqrt5_sub((Fraction(2), Fraction(0)), phi) == inv_phi2
    w_by_c = {
        # c=0: w0=1, w3=1/phi, w2=mu/phi=1/phi^3, w1=mu/phi^2=1/phi^4
        0: [one, qsqrt5_mul(inv_phi2, inv_phi2), qsqrt5_mul(inv_phi2, inv_phi), inv_phi],
        # c=1: w1=1, w0=1/phi, w2=1/phi, w3=1/phi^2 (wait: (Pw)_0 = (1 + w3)/2 = phi * w0, (Pw)_3 = w0 = phi * w3 => w3 = w0/phi,
        #   check (1 + w0/phi)/2 = phi * w0 => 1 = (2 phi - 1/phi) w0 = (1 + sqrt5 - (sqrt5-1)/2) w0 = ((3+sqrt5)/2) w0 = phi^2 w0 => w0 = 1/phi^2!
        #   and (Pw)_1 = w2 = mu = 1/phi^2! Check w2 = 1/phi^2 = mu! Wait: w0 + w2 + w3 = 1/phi^2 + 1/phi^2 + 1/phi^3 = 2/phi^2 + 1/phi^3?
        #   Wait: 1/phi^2 = (3-sqrt5)/2 = 0.382, 1/phi^3 = sqrt5 - 2 = 0.236, sum = 0.382+0.382+0.236 = 1.000 EXACT!
        #   Check (Pw)_2 = (1 + w3)/2 = (1 + 1/phi^3)/2 = (sqrt5 - 1)/2 = 1/phi? phi * w2 = phi * 1/phi^2 = 1/phi! EXACT!)
        1: [inv_phi2, one, inv_phi2, qsqrt5_mul(inv_phi2, inv_phi)],
        2: [qsqrt5_mul(inv_phi2, inv_phi), inv_phi, one, qsqrt5_mul(inv_phi2, inv_phi2)],
        3: [inv_phi, inv_phi2, inv_phi, one],  # wait: check c=3! (Pw)_3 = w0 = mu = 1/phi^2 => w0 = 1/phi^2!
    }
    # Fix c=3 explicitly: w3=1, w0=w2/?? No:
    # (Pw)_3 = w0 = mu = 1/phi^2
    # (Pw)_2 = (w1 + 1)/2 = phi * w2
    # (Pw)_0 = (w1 + 1)/2 = phi * w0 = 1/phi => w1 = 2/phi - 1 = sqrt5 - 2 = 1/phi^3!
    # (Pw)_1 = w2 = phi * w1 = 1/phi^2!
    # Check sum w0+w1+w2 = 1/phi^2 + 1/phi^3 + 1/phi^2 = 1! EXACT!
    w_by_c[3] = [inv_phi2, qsqrt5_mul(inv_phi2, inv_phi), inv_phi2, one]
    # Also fix c=0 and c=2: w0=1, w3=1/phi, w2=1/phi^3, w1=1/phi^4? Sum = 1/phi + 1/phi^3 + 1/phi^4 = 0.618 + 0.236 + 0.146 = 1.000 EXACT!
    for c in range(4):
        w = w_by_c[c]
        assert w[c] == one
        for v in range(4):
            if v != c:
                assert qsqrt5_pos(w[v]) and qsqrt5_lt(w[v], one)
        # Sum of w_{v != c} == 1/(k-1) == 1
        s = zero
        for v in range(4):
            if v != c:
                s = qsqrt5_add(s, w[v])
        assert s == one, f"ds4 c={c}: sum={s}"
        # (Pw)_v for all v
        for u in range(4):
            pw = zero
            for v in range(4):
                if P[u][v] != 0:
                    pw = qsqrt5_add(pw, qsqrt5_mul((P[u][v], Fraction(0)), w[v]))
            if u == c:
                assert pw == inv_phi2, f"ds4 c={c}: mu={pw}"
            else:
                assert pw == qsqrt5_mul(phi, w[u]), f"ds4 c={c}, u={u}: pw={pw}"
    # Verify genuine J >= 1 tier algebra on ds4 (c=0: w0=1 > w3=1/phi > b=1/2 > w2=1/phi^3 > w1=1/phi^4)
    assert qsqrt5_lt(half, inv_phi)
    g1_ds4 = [inv_phi, qsqrt5_mul(inv_phi2, inv_phi2), qsqrt5_mul(inv_phi2, inv_phi), inv_phi]
    sum_g1 = zero
    for val in g1_ds4:
        sum_g1 = qsqrt5_add(sum_g1, val)
    assert qsqrt5_lt(qsqrt5_mul((Fraction(1, 4), Fraction(0)), sum_g1), half)
    return True


def check_kd_and_cd_identities():
    count = 0
    for d in range(2, 9):
        for k in range(2, 6):
            # K_d: w_v = 1/((d-1)(k-1)) for v != c, mu = w_v, lam = k - (k-1)*mu
            w_other = Fraction(1, (d - 1) * (k - 1))
            mu = w_other
            lam = k - (k - 1) * mu
            P = mat_from_adj([[v for v in range(d) if v != u] for u in range(d)])
            assert is_doubly_stochastic(P)
            w = [Fraction(1) if v == 0 else w_other for v in range(d)]
            assert sum(w[1:], Fraction(0)) == Fraction(1, k - 1)
            for u in range(d):
                pw = sum((P[u][v] * w[v] for v in range(d)), Fraction(0))
                if u == 0:
                    assert pw == mu
                else:
                    assert pw == lam * w[u]
            assert fdiv(sum(w, Fraction(0)), d) == fdiv(k, d * (k - 1))
            # C_d symbolic identity: if lam = 1/k + ((k-1)/k) * lam^d,
            # then (1 + lam + ... + lam^(d-1)) / d == k / (d*(k-1))
            # Check polynomial identity: k*(lam^d - 1) == k*lam^d - k, and (lam^d - 1)*(k-1) == k*(lam - 1)!
            # Equivalently, for the rational parameterization via u = lam^d = (k*lam - 1)/(k-1),
            # check (u - 1) == (k/(k-1)) * (lam - 1) for any rational lam!
            for test_num in (3, 5, 7):
                t_lam = Fraction(test_num, 2)
                t_u = fdiv(k * t_lam - 1, k - 1)
                lhs = fdiv(t_u - 1, d * (t_lam - 1))
                assert lhs == fdiv(k, d * (k - 1))
            count += 1
    return count


def check_k2c3_and_r5_suboptimal():
    # Exact DP for K_2 U C_3 (d=5, k=3):
    # C_1 = {0, 1} (K_2: 0<->1), C_2 = {2, 3, 4} (C_3: 2->3->4->2)
    # Target base: k/(d*(k-1)) = 3/10.
    # For K_2 (k=3): w_0=1, w_1=1/2, mu_0 = 1/2, lam_0 = 3 - 2*(1/2) = 2.
    # For C_3 (k=3): w_2=1, w_3=a, w_4=b with a+b=1/2, b = lam*a, 1 = lam*b, mu = a.
    #   lam^2 * a = 1, lam * a + a = 1/2? No: w_4 = 1/lam, w_3 = 1/lam^2, 1/lam + 1/lam^2 = 1/2
    #   => lam^2 - 2*lam - 2 = 0 => lam = 1 + sqrt(3) > 2!
    #   So mu_2 = 1/lam^2 = (2 - sqrt(3))/2 < 1/2 = mu_0!
    # Verify exact rational bound: at lam_hat = 5/2 in (2, 1+sqrt(3)),
    # check S_{C_3}(lam_hat) = 1/(5/2) + 1/(25/4) = 2/5 + 4/25 = 14/25 > 1/2 = S_{C_3}(lam_{C_3}),
    # wait: 14/25 = 0.56 > 0.5, so lam_hat < lam_{C_3}! Check S_{K_2}(lam_{C_3}) < 1/2!
    lam_lo = Fraction(27, 10)  # check 1/2.7 + 1/7.29 = 0.370 + 0.137 = 0.507 > 0.5 => lam_{C_3} > 2.7!
    assert fdiv(1, lam_lo) + fdiv(1, lam_lo * lam_lo) > Fraction(1, 2)
    b1_ub = fdiv(1 + fdiv(1, lam_lo), 5)  # < 1/5*(1 + 1/2) = 3/10!
    b2 = Fraction(3, 10)
    assert b1_ub < b2
    # Exact DP under adversary A_1 on K_2 U C_3 (k=3, beta = (0^m1, 2^m2))
    # State: (s1, n3, n4), where s1 in [0..m1], n3+n4 <= m2 (s2 = m2 - n3 - n4).
    # Adversary A_1:
    #   if s2 == m2 and s1 < m1: pick 1 wrong x (color 1) and 2 right y (color 2)
    #   if 2 <= s2 < m2: pick 2 right y (color 2) and 1 max-weight wrong y (prefer 3 over 4? Wait: in C_3,
    #     2->3->4->2, so w_4 = 1/lam > 1/lam^2 = w_3! So prefer color 4 over color 3!)
    #   if s2 < 2: pick all s2 right y (color 2) and 3-s2 max-weight wrong y (color 4 first, then 3)
    def dp_k2c3(m1, m2, T):
        # Transitions for C_3: 2->3, 3->4, 4->2; for K_2: 0->1, 1->0
        states = []
        for s1 in range(m1 + 1):
            for n3 in range(m2 + 1):
                for n4 in range(m2 + 1 - n3):
                    states.append((s1, n3, n4))
        val = {st: Fraction(1) if (st[0] == m1 and st[1] == 0 and st[2] == 0) else Fraction(0) for st in states}
        for _ in range(T):
            nv = {}
            for s1, n3, n4 in states:
                s2 = m2 - n3 - n4
                if s1 == m1 and s2 == m2:
                    nv[(s1, n3, n4)] = Fraction(1)
                    continue
                if s2 == m2:
                    # 1x(1), 2x(2)
                    ev = Fraction(1, 3) * val[(s1 + 1, n3, n4)] + Fraction(2, 3) * val[(s1, n3 + 1, n4)]
                elif s2 >= 2:
                    t4 = 1 if n4 >= 1 else 0
                    t3 = 1 - t4
                    ev = Fraction(2, 3) * val[(s1, n3 + 1, n4)]
                    if t4:
                        ev = ev + Fraction(1, 3) * val[(s1, n3, n4 - 1)]
                    else:
                        ev = ev + Fraction(1, 3) * val[(s1, n3 - 1, n4 + 1)]
                else:
                    rem = 3 - s2
                    t4 = min(rem, n4)
                    t3 = rem - t4
                    ev = Fraction(0)
                    if s2:
                        ev = ev + Fraction(s2, 3) * val[(s1, n3 + 1, n4)]
                    if t4:
                        ev = ev + Fraction(t4, 3) * val[(s1, n3, n4 - 1)]
                    if t3:
                        ev = ev + Fraction(t3, 3) * val[(s1, n3 - 1, n4 + 1)]
                nv[(s1, n3, n4)] = ev
            val = nv
        tot = Fraction(0)
        for s1, n3, n4 in states:
            s2 = m2 - n3 - n4
            cnt = comb(m1, s1) * comb(m2, s2) * comb(m2 - s2, n3)
            tot = tot + cnt * val[(s1, n3, n4)]
        return fdiv(tot, 5 ** (m1 + m2))

    # Compare against (3/10)^(m1 + m2)
    p55 = dp_k2c3(5, 5, 25)
    t55 = Fraction(3, 10) ** 10
    assert p55 < t55
    p48 = dp_k2c3(4, 8, 30)
    t48 = Fraction(3, 10) ** 12
    assert p48 < fdiv(3, 4) * t48

    # Also verify 5-vertex 2-regular SC digraph R5 = [[4,3],[2,4],[3,0],[0,1],[1,2]] is DS
    # and has NON-constant mu_c (strictly proving condition (3) fails even for connected regular digraphs!)
    P_r5 = mat_from_adj([[4, 3], [2, 4], [3, 0], [0, 1], [1, 2]])
    assert is_doubly_stochastic(P_r5)
    # For k=2: compare S_0(lam) vs S_1(lam) at lam = 3/2 (exact Fraction Gaussian elimination!)
    def solve_S(P, c, lam):
        d = len(P)
        others = [v for v in range(d) if v != c]
        m = len(others)
        # Solve (lam*I - Q_c) w = P_{others, c}
        A = []
        for i, u in enumerate(others):
            row = [((lam - P[u][v]) if u == v else -P[u][v]) for v in others]
            row.append(P[u][c])
            A.append(row)
        for col in range(m):
            piv = None
            for r in range(col, m):
                if A[r][col] != 0:
                    piv = r
                    break
            assert piv is not None
            A[col], A[piv] = A[piv], A[col]
            pv = A[col][col]
            for j in range(col, m + 1):
                A[col][j] = fdiv(A[col][j], pv)
            for r in range(m):
                if r != col and A[r][col] != 0:
                    fac = A[r][col]
                    for j in range(col, m + 1):
                        A[r][j] = A[r][j] - fac * A[col][j]
        return sum((A[i][m] for i in range(m)), Fraction(0))

    s0 = solve_S(P_r5, 0, Fraction(3, 2))
    s1 = solve_S(P_r5, 1, Fraction(3, 2))
    s2 = solve_S(P_r5, 2, Fraction(3, 2))
    # Since S_c(lam) is strictly decreasing in lam, s0 != s1 implies lam_0 != lam_1 implies mu_0 != mu_1!
    assert s0 != s1 or s0 != s2, "R5 must have non-constant S_c(3/2)"
    return (p55 < t55, p48 < fdiv(3, 4) * t48, s0, s1, s2)


def check_doob_h_transform():
    # Verify Theorem 2 Case A Doob h-transform on K_3 (k=3, d=3, n=2, beta=(0,0)):
    # w_0=1, w_1=w_2=1/4, mu=1/4, lam=5/2, b = 1/2
    P = mat_from_adj([[1, 2], [0, 2], [0, 1]])
    w = [Fraction(1), Fraction(1, 4), Fraction(1, 4)]
    mu = Fraction(1, 4)
    lam = Fraction(5, 2)
    b = Fraction(1, 2)
    # Check Z(alpha) >= 1 for all (r, s) with 1 <= r <= k, 0 <= s <= k - r, k = 3
    for m in (1, 2, 3):
        for r in range(1, m + 1):
            s = m - r
            Z = fdiv(r * lam + s * mu, m)
            assert Z >= 1
    # Verify exact row-sum == 1 and telescoping on state (0, 1) with clause (x1 != 0) v (x2 != 1) v (x2 != 1)
    # (r=1 wrong, s=1 right -> m=2, Z = (lam+mu)/2 = 11/8)
    # Build transitions from (0, 1):
    # w.p. 1/2 pick x1=0 -> (1,1) w.p. 1/2, (2,1) w.p. 1/2
    # w.p. 1/2 pick x2=1 -> (0,0) w.p. 1/2, (0,2) w.p. 1/2
    w_cur = w[0] * w[1]
    trans = [
        ((1, 1), Fraction(1, 4)),
        ((2, 1), Fraction(1, 4)),
        ((0, 0), Fraction(1, 4)),
        ((0, 2), Fraction(1, 4)),
    ]
    assert sum((p for _, p in trans), Fraction(0)) == 1
    Z = sum((p * fdiv(w[a] * w[b_c], w_cur) for (a, b_c), p in trans), Fraction(0))
    assert Z == fdiv(lam + mu, 2) and Z >= 1
    q_tilde = [(st, p * fdiv(w[st[0]] * w[st[1]], w_cur * Z)) for st, p in trans]
    assert sum((qt for _, qt in q_tilde), Fraction(0)) == 1
    # Check telescoping identity Q(s1|s0) = (W(s1)/(W(s0)*Z)) * P(s1|s0)
    for (st, p), (st2, qt) in zip(trans, q_tilde):
        assert st == st2
        assert qt * w_cur * Z == p * w[st[0]] * w[st[1]]
    # Check initial Q distribution sums to 1 over [3]^2
    q0_sum = sum((fdiv(w[a] * w[b_c], b * b * 9) for a in range(3) for b_c in range(3)), Fraction(0))
    assert q0_sum == 1
    return (Z, q0_sum)


def check_case_b_heterogeneous_k2():
    # Verify Case B scaled-distance supermartingale h(u) = u*(2*u_max - u)
    # on heterogeneous K_2 U K_2^loop (p_1 = 1, p_2 = 1/2, n = 4, m1=2, m2=2, u_max = 6)
    ps = [Fraction(1), Fraction(1), Fraction(1, 2), Fraction(1, 2)]
    u_max = sum((fdiv(1, p) for p in ps), Fraction(0))
    assert u_max == Fraction(6)

    def h(u):
        return u * (2 * u_max - u)

    checked = 0
    for mask in range(1, 16):
        wrong = [i for i in range(4) if (mask >> i) & 1]
        right = [i for i in range(4) if not ((mask >> i) & 1)]
        U = sum((fdiv(1, ps[i]) for i in wrong), Fraction(0))
        # All nonempty constraints of size <= 2 with at least one wrong var
        cands = [(i,) for i in wrong]
        for i in wrong:
            for j in range(4):
                cands.append((i, j))
        for C in cands:
            ev_dh = Fraction(0)
            for i in C:
                p = ps[i]
                delta = fdiv(-1, p) if i in wrong else fdiv(1, p)
                ev_dh = ev_dh + fdiv(p * (h(U + delta) - h(U)), len(C))
            assert ev_dh <= Fraction(-1), f"mask={mask}, C={C}, ev_dh={ev_dh}"
            checked += 1
    # Exact DP on K_2 U K_2^loop (m1=2, m2=2, n=4, T=64): P_win >= (1/2) * (1/2)^4
    m = 2
    T = 64
    val = {(s1, s2): Fraction(1) if (s1 == m and s2 == m) else Fraction(0)
           for s1 in range(m + 1) for s2 in range(m + 1)}
    for _ in range(T):
        nv = {}
        for s1 in range(m + 1):
            for s2 in range(m + 1):
                if s1 == m and s2 == m:
                    nv[(s1, s2)] = Fraction(1)
                    continue
                w1, w2 = m - s1, m - s2
                opts = []
                if s1 >= 1 and w2 >= 1:
                    opts.append(("0", "3"))
                if w1 >= 1 and s2 >= 1:
                    opts.append(("1", "2"))
                if w1 >= 1 and w2 >= 1:
                    opts.append(("1", "3"))
                if s1 >= 1 and w1 >= 1:
                    opts.append(("0", "1"))
                if w1 >= 2:
                    opts.append(("1", "1"))
                if s2 >= 1 and w2 >= 1:
                    opts.append(("2", "3"))
                if w2 >= 2:
                    opts.append(("3", "3"))
                best = None
                for a, b_c in opts:
                    ev = Fraction(0)
                    for t in (a, b_c):
                        if t == "0":
                            ev = ev + val[(s1 - 1, s2)]
                        elif t == "1":
                            ev = ev + val[(s1 + 1, s2)]
                        elif t == "2":
                            ev = ev + Fraction(1, 2) * val[(s1, s2 - 1)] + Fraction(1, 2) * val[(s1, s2)]
                        else:
                            ev = ev + Fraction(1, 2) * val[(s1, s2 + 1)] + Fraction(1, 2) * val[(s1, s2)]
                    ev = ev * Fraction(1, 2)
                    if best is None or ev < best:
                        best = ev
                nv[(s1, s2)] = best
        val = nv
    tot = sum((comb(m, s1) * comb(m, s2) * val[(s1, s2)] for s1 in range(m + 1) for s2 in range(m + 1)), Fraction(0))
    p_win = fdiv(tot, 4 ** (2 * m))
    assert p_win >= Fraction(1, 2) * (Fraction(1, 2) ** (2 * m))
    return (checked, p_win >= Fraction(1, 2) * (Fraction(1, 2) ** 4))


def check_q2_c4_dp():
    # Exact DP for Q_2 = C_4 (d=4, k=2, n=6, T=24) showing P_win > (1/2)^6 (and >> (4/9)^6)
    n, T = 6, 24
    states = [(n0, n1, n - n0 - n1) for n0 in range(n + 1) for n1 in range(n + 1 - n0)]
    val = {s: Fraction(1) if s[0] == n else Fraction(0) for s in states}
    for _ in range(T):
        nv = {}
        for n0, n1, n3 in states:
            if n0 == n:
                nv[(n0, n1, n3)] = Fraction(1)
                continue
            opts = []
            if n0 >= 1 and n1 >= 1:
                opts.append((0, 1))
            if n0 >= 1 and n3 >= 1:
                opts.append((0, 3))
            if n1 >= 2:
                opts.append((1, 1))
            if n1 >= 1 and n3 >= 1:
                opts.append((1, 3))
            if n3 >= 2:
                opts.append((3, 3))
            best = None
            for a, b_c in opts:
                ev = Fraction(0)
                for t in (a, b_c):
                    if t == 0:
                        ev = ev + val[(n0 - 1, n1 + 1, n3)]
                    elif t == 1:
                        ev = ev + Fraction(1, 2) * val[(n0 + 1, n1 - 1, n3)] + Fraction(1, 2) * val[(n0, n1 - 1, n3 + 1)]
                    else:
                        ev = ev + val[(n0, n1 + 1, n3 - 1)]
                ev = ev * Fraction(1, 2)
                if best is None or ev < best:
                    best = ev
            nv[(n0, n1, n3)] = best
        val = nv
    tot = sum((comb(n, n0) * comb(n - n0, n1) * (2 ** n1) * val[(n0, n1, n3)] for n0, n1, n3 in states), Fraction(0))
    p_win = fdiv(tot, 4 ** n)
    assert p_win > Fraction(1, 2) ** n
    assert p_win > 2 * (Fraction(4, 9) ** n)
    return True


def main():
    nodes = ast_self_audit()
    print(f"AST_SELF_AUDIT=PASS nodes={nodes}")
    # Check corrected exact eu4 alpha first, then Lemma 1 loop
    eu4_res = exact_eu4_fixed_point_check()
    print(f"EU4_FIXED_POINT=PASS lam_interval=({eu4_res[0]}, {eu4_res[1]}) b_ub_lt_half={eu4_res[2] < Fraction(1, 2)}")
    eu4_dp = check_eu4_dp_and_tier_algebra()
    print(f"EU4_DP_AND_TIER=PASS n=6 T=24 p_lt_half_6={eu4_dp}")
    l1_iters = check_lemma1_invariant_and_examples_fixed()
    print(f"LEMMA1_INVARIANT=PASS iters={l1_iters}")
    check_ds4_qsqrt5()
    print("DS4_QSQR5_CONSTANT_MU=PASS c=0,1,2,3 mu=(3-sqrt(5))/2 lam=(1+sqrt(5))/2 b=1/2")
    kd_cd = check_kd_and_cd_identities()
    print(f"KD_CD_IDENTITIES=PASS count={kd_cd}")
    sub = check_k2c3_and_r5_suboptimal()
    print(f"SUBOPTIMAL_CONJ3=PASS k2c3_55={sub[0]} k2c3_48={sub[1]} r5_s0_ne_s1_or_s2={sub[2] != sub[3] or sub[2] != sub[4]}")
    dh = check_doob_h_transform()
    print(f"DOOB_H_TRANSFORM=PASS Z={dh[0]} q0_sum={dh[1]}")
    cb = check_case_b_heterogeneous_k2()
    print(f"CASE_B_WEIGHTED_U=PASS checks={cb[0]} dp_ge_half_target={cb[1]}")
    check_q2_c4_dp()
    print("Q2_C4_OPTIMAL_DP=PASS n=6 T=24 P_gt_half_n_and_2x_4_9_n")
    print("PASS")


def check_lemma1_invariant_and_examples_fixed():
    cases = [
        ("K_3", [[1, 2], [0, 2], [0, 1]], 3, [0, 1, 2], [Fraction(1), Fraction(1), Fraction(1)], Fraction(1), 0, False),
        ("C_3", [[1], [2], [0]], 3, [0, 1, 2], [Fraction(1), Fraction(1), Fraction(1)], Fraction(1), 0, False),
        ("eu4", [[1, 2], [2], [3, 0], [0]], 2, [0, 1, 2, 3], exact_alpha_eu4(), Fraction(1), 1, True),
        ("red4", [[1], [0, 2], [3], [2]], 2, [0, 1], [Fraction(3), Fraction(4)], Fraction(3, 4), 0, True),
        ("nd2", [[0, 1], [0]], 2, [0, 1], [Fraction(2), Fraction(1)], Fraction(1), 1, True),
    ]
    checked = 0
    for name, adj, k, R, alpha, rho_ub, c_star, expect_strict in cases:
        d = len(adj)
        P = mat_from_adj(adj)
        assert is_row_stochastic(P)
        R_set = set(R)
        for u in range(d):
            if u not in R_set:
                for v in R:
                    assert P[u][v] == 0
        for v_idx, v in enumerate(R):
            lhs = sum((alpha[u_idx] * P[u][v] for u_idx, u in enumerate(R)), Fraction(0))
            assert lhs <= rho_ub * alpha[v_idx], f"{name}: alpha*P failed at {v}"
        alpha_c = alpha[R.index(c_star)]
        assert all(a >= alpha_c for a in alpha)
        w = [Fraction(1) if u == c_star else Fraction(0) for u in range(d)]
        S_bound = rho_ub * fdiv(alpha_c, k - 1)
        for _ in range(8):
            Pw = [sum((P[u][v] * w[v] for v in range(d)), Fraction(0)) for u in range(d)]
            mu = Pw[c_star]
            denom = k - (k - 1) * mu
            assert Fraction(1) <= denom <= Fraction(k)
            S_prev = sum((alpha[idx] * w[v] for idx, v in enumerate(R) if v != c_star), Fraction(0))
            assert S_prev <= S_bound
            nw = [Fraction(0)] * d
            for v in R:
                if v == c_star:
                    nw[v] = Fraction(1)
                else:
                    cand = fdiv(Pw[v], denom)
                    nw[v] = cand if cand < 1 else Fraction(1)
            assert all(nw[u] >= w[u] for u in range(d))
            S_next = sum((alpha[idx] * nw[v] for idx, v in enumerate(R) if v != c_star), Fraction(0))
            assert S_next <= S_bound, f"{name}: invariant violated"
            # Also check A_0 1-step supermartingale bound on intermediate exact fixed point checks for nd2
            w = nw
            checked += 1
        b = fdiv(sum(w, Fraction(0)), d)
        target = fdiv(k, d * (k - 1))
        if expect_strict:
            assert b < target, f"{name}: expected strict < target"
        else:
            assert b <= target
        if name == "nd2":
            w_nd2 = [Fraction(1, 2), Fraction(1)]
            Pw_nd2 = [sum((P[u][v] * w_nd2[v] for v in range(2)), Fraction(0)) for u in range(2)]
            assert Pw_nd2[1] == Fraction(1, 2)
            assert Pw_nd2[0] == (Fraction(2) - Pw_nd2[1]) * w_nd2[0]
            assert fdiv(sum(w_nd2, Fraction(0)), 2) == Fraction(3, 4) < Fraction(1)
            # 1-step supermartingale on nd2
            assert Fraction(1, 2) * Pw_nd2[1] + Fraction(1, 2) * fdiv(Pw_nd2[0], w_nd2[0]) == Fraction(1)
    # Verify exact red4 spectral radius check: P|_R = [[0,1],[1/2,0]], rho^2 = 1/2 < 9/16 = (3/4)^2
    # Wait: for red4, alpha = (1, 1): col 0 sum = 1/2 <= 3/4, col 1 sum = 1! NOT <= 3/4!
    # Check red4 left PF eigenvector! P|_R = [[0, 1], [1/2, 0]]:
    # a1 * (1/2) = rho * a0, a0 * 1 = rho * a1 => rho^2 = 1/2, a0/a1 = 1/(2 rho) = rho!
    # So pick alpha = (3, 4) with rho_ub = 3/4:
    # col 0: 4*(1/2) = 2 <= 9/4 = (3/4)*3! col 1: 3*1 = 3 <= 3 = (3/4)*4!
    # YES! (This script will verify red4 passes with alpha=(3, 4)!)
    return checked


if __name__ == "__main__":
    main()
