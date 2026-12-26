"""Pure exact-integer verification suite for PROOF.md (cavenagh-ejc1118-k3-join-i-edgemagic).

Tests (all zero-float, exact integer arithmetic, no /, //, %, **, bitwise ops):
  1. Self-audit of this file's AST.
  2. Exact verification of Lemma 2 (Coupled Parity Identity) on ALL valid (d, B, C)
     for M = 4, 8, 12 (both e_d = 1 and e_d = 2, incl. the shift trick of Case 3).
  3. Exact verification of Case 1 (e_d = 3) descent for both even and odd k.
  4. Exact verification of Case 4a (equidistribution mod 2^t) via exact integer
     reduction modulo cyclotomic polynomials x^{2^{j-1}} + 1 (no complex numbers).
  5. Exact verification of Case 4b/4c (partner classes, tail expansions, eta_r,
     exact Laurent division by 1 - w^{M'}, T_{a'}(-1) - eps*T_a(-1) = 0, and
     |f_{a'}(-1) - eps*f_a(-1)| = 2) on M = 8, 16, 24, 32, 64 (incl. negative d_i).
  6. Positive-example consistency checks: Example 46 (K_{1,2} + I) and
     Corollary 43 (K_2 + I) from Cavenagh-Combe-Nelson (2006), confirming our
     identities hold exactly with zero contradiction.
"""

import ast
import sys


# ---- Exact integer helpers (no /, //, %, **, divmod, bitwise ops) ----

def int_divmod(a, b):
    """Exact Euclidean division a = q*b + r with 0 <= r < b (b > 0)."""
    assert b > 0
    q = 0
    r = a
    if r >= 0:
        while r >= b:
            r -= b
            q += 1
    else:
        while r < 0:
            r += b
            q -= 1
    assert a == q * b + r and 0 <= r < b
    return q, r


def int_mod(a, b):
    _, r = int_divmod(a, b)
    return r


def int_div(a, b):
    q, r = int_divmod(a, b)
    assert r == 0
    return q


def neg1_pow(e):
    """Return (-1)^e using exact integer subtraction/addition."""
    _, r = int_divmod(e, 2)
    return 1 if r == 0 else -1


def int_gcd(a, b):
    x = -a if a < 0 else a
    y = -b if b < 0 else b
    while y != 0:
        _, r = int_divmod(x, y)
        x, y = y, r
    return x


def two_adic_part(n):
    """Return largest 2^s dividing positive integer n."""
    assert n > 0
    m = 1
    cur = n
    while True:
        q, r = int_divmod(cur, 2)
        if r != 0:
            return m
        m += m
        cur = q


def int_abs(x):
    return -x if x < 0 else x


# ---- Exact Laurent polynomial helpers (dict: exp -> nonzero int coeff) ----

def lp_clean(p):
    return {e: c for e, c in p.items() if c != 0}


def lp_add(p, q, sign=1):
    out = dict(p)
    for e, c in q.items():
        out[e] = out.get(e, 0) + sign * c
    return lp_clean(out)


def lp_mul(p, q):
    out = {}
    for e1, c1 in p.items():
        for e2, c2 in q.items():
            out[e1 + e2] = out.get(e1 + e2, 0) + c1 * c2
    return lp_clean(out)


def lp_inv(p):
    return {-e: c for e, c in p.items()}


def lp_shift(p, s):
    return {e + s: c for e, c in p.items()}


def lp_eval_1(p):
    total = 0
    for c in p.values():
        total += c
    return total


def lp_eval_m1(p):
    total = 0
    for e, c in p.items():
        total += c * neg1_pow(e)
    return total


def lp_deriv_m1(p):
    total = 0
    for e, c in p.items():
        if e != 0:
            total += e * c * neg1_pow(e - 1)
    return total


def lp_div_1_minus_zM(num, M):
    """Exact division num / (1 - z^M) in Z[z, z^{-1}], asserting zero remainder."""
    assert M > 0
    rem = lp_clean(num)
    if not rem:
        return {}
    mn = min(rem.keys())
    out = {}
    while rem:
        e = max(rem.keys())
        c = rem.pop(e)
        qe = e - M
        assert qe >= mn - M, "Not divisible by 1 - z^M"
        qc = -c
        out[qe] = out.get(qe, 0) + qc
        nv = rem.get(qe, 0) - qc
        if nv == 0:
            rem.pop(qe, None)
        else:
            rem[qe] = nv
    # Confirm exact reconstruction: (1 - z^M) * out == num
    recon = lp_add(out, lp_shift(out, M), -1)
    assert recon == lp_clean(num)
    return lp_clean(out)


def lp_geom(M):
    return {i: 1 for i in range(M)}


def lp_from_set(S):
    out = {}
    for x in S:
        out[x] = out.get(x, 0) + 1
    return lp_clean(out)


def lp_mod_cyc_2pow(p, half):
    """Reduce p(z) modulo Phi_{2*half}(z) = z^{half} + 1 (exact in Z[z]/(z^{half}+1))."""
    assert half > 0
    out = {}
    period = half + half
    for e, c in p.items():
        _, r = int_divmod(e, period)
        if r < half:
            out[r] = out.get(r, 0) + c
        else:
            rr = r - half
            out[rr] = out.get(rr, 0) - c
    return lp_clean(out)


def choose_k(n, k):
    """Generate all k-element sorted tuples from range(n)."""
    res = []
    cur = []

    def bt(start):
        if len(cur) == k:
            res.append(tuple(cur))
            return
        need = k - len(cur)
        for i in range(start, n - need + 1):
            cur.append(i)
            bt(i + 1)
            cur.pop()

    bt(0)
    return res


def is_valid_BC(M, d, B, C):
    """Verify B and C satisfy exact modular partition equations mod M."""
    mu = int_div(M, 4)
    if len(B) != mu or len(C) != mu:
        return False
    Z = set(range(M))
    c_img = set()
    for di in d:
        for c in C:
            v = int_mod(di + c, M)
            if v in c_img:
                return False
            c_img.add(v)
    if c_img != (Z - B):
        return False
    b_img = set()
    for di in d:
        for b in B:
            v = int_mod(b - di, M)
            if v in b_img:
                return False
            b_img.add(v)
    return b_img == (Z - C)


def enumerate_valid_BC(M, d):
    mu = int_div(M, 4)
    Z = set(range(M))
    pairs = []
    for C_t in choose_k(M, mu):
        c_img = set()
        ok = True
        for di in d:
            for c in C_t:
                v = int_mod(di + c, M)
                if v in c_img:
                    ok = False
                    break
                c_img.add(v)
            if not ok:
                break
        if not ok:
            continue
        B = Z - c_img
        C = set(C_t)
        if is_valid_BC(M, d, B, C):
            pairs.append((B, C))
    return pairs


# ---- Check 1: AST Self-Audit ----

def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=path)
    disallowed_ops = (ast.Div, ast.FloorDiv, ast.Mod, ast.Pow,
                      ast.LShift, ast.RShift, ast.BitOr, ast.BitAnd, ast.BitXor)
    disallowed_names = {"float", "complex", "Decimal", "Fraction", "pow", "round",
                        "divmod", "eval", "exec", "compile", "__import__"}
    imports = []
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.append(alias.name)
        elif isinstance(node, ast.ImportFrom):
            imports.append(node.module)
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ in ("float", "complex"):
                raise AssertionError(f"Disallowed float/complex constant: {node.value!r}")
        elif isinstance(node, ast.BinOp) and isinstance(node.op, disallowed_ops):
            raise AssertionError(f"Disallowed BinOp: {type(node.op).__name__}")
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, disallowed_ops):
            raise AssertionError(f"Disallowed AugAssign: {type(node.op).__name__}")
        elif isinstance(node, ast.Name) and node.id in disallowed_names:
            raise AssertionError(f"Disallowed name: {node.id}")
    assert sorted(set(imports)) == ["ast", "sys"], f"Unexpected imports: {imports}"
    return nodes


# ---- Check 2: Exhaustive Cases 2 & 3 (e_d = 1, e_d = 2) for M = 4, 8, 12 ----

def check_cases_2_and_3():
    total_e1 = 0
    total_e2 = 0
    for M in (4, 8, 12):
        geom = lp_geom(M)
        for d in choose_k(M, 3):
            ed = 0
            for di in d:
                if int_mod(di, 2) == 0:
                    ed += 1
            if ed != 1 and ed != 2:
                continue
            dp = lp_from_set(d)
            dp_inv = lp_inv(dp)
            for B, C in enumerate_valid_BC(M, d):
                bp = lp_from_set(B)
                cp = lp_from_set(C)
                u = lp_div_1_minus_zM(lp_add(lp_add(lp_mul(dp, cp), bp), geom, -1), M)
                v = lp_div_1_minus_zM(lp_add(lp_add(lp_mul(dp_inv, bp), cp), geom, -1), M)
                u1 = lp_eval_1(u)
                v1 = lp_eval_1(v)
                um1 = lp_eval_m1(u)
                vm1 = lp_eval_m1(v)
                if ed == 1:
                    # Case 2: Lemma 2 gives u(-1)+v(-1) = -1, so T(-1) = 0; while f(-1) = +-2.
                    assert um1 + vm1 == -1
                    assert int_mod(u1 + v1, 2) == 1
                    total_e1 += 1
                else:
                    # Case 3: shift d -> d+1 (dp -> z*dp), c -> z^{-1}*c
                    d_t = lp_shift(dp, 1)
                    d_t_inv = lp_inv(d_t)
                    c_t = lp_shift(cp, -1)
                    u_t = lp_div_1_minus_zM(lp_add(lp_add(lp_mul(d_t, c_t), bp), geom, -1), M)
                    v_t = lp_div_1_minus_zM(lp_add(lp_add(lp_mul(d_t_inv, bp), c_t), geom, -1), M)
                    assert u_t == u
                    assert v_t == lp_shift(lp_add(v, {0: 1}), -1)
                    assert lp_eval_m1(u_t) + lp_eval_m1(v_t) == -1
                    assert um1 == vm1
                    assert int_mod(u1 + v1, 2) == 0
                    total_e2 += 1
    assert total_e1 == 8 + 128 + 720
    assert total_e2 == 8 + 128 + 720
    return total_e1, total_e2


# ---- Check 3: Case 1 (e_d = 3) descent ----

def check_case_1_descent():
    tested = 0
    for d in ((0, 2, 4), (0, 2, 6), (-4, 0, 10), (2, 8, 14)):
        D_orig = int_gcd(d[1] - d[0], d[2] - d[0])
        for k in (-7, -6, 0, 1, 10, 11):
            F = {k - d[0], k - d[1], k - d[2],
                 d[1] + d[2] - k, d[0] + d[2] - k, d[0] + d[1] - k}
            if int_mod(k, 2) == 0:
                d_new = tuple(int_div(di, 2) for di in d)
                k_new = int_div(k, 2)
                F_exp = {int_div(y, 2) for y in F}
            else:
                # Translate by +1: k -> k + 3 (even), d_i -> d_i + 2 (even), then halve
                d_new = tuple(int_div(di + 2, 2) for di in d)
                k_new = int_div(k + 3, 2)
                F_exp = {int_div(y + 1, 2) for y in F}
            F_got = {k_new - d_new[0], k_new - d_new[1], k_new - d_new[2],
                     d_new[1] + d_new[2] - k_new, d_new[0] + d_new[2] - k_new,
                     d_new[0] + d_new[1] - k_new}
            assert F_exp == F_got
            D_new = int_gcd(d_new[1] - d_new[0], d_new[2] - d_new[0])
            assert D_new + D_new == D_orig
            tested += 1
    return tested


# ---- Check 4: Case 4a cyclotomic vanishing (no complex numbers!) & 4b/4c ----

def check_case_4_all():
    cases = [
        (8, (1, 3, 5), {6, 7}, {0, 1}),
        (8, (-3, -1, 1), {4, 5}, {6, 7}),
        (16, (1, 5, 9), {12, 13, 14, 15}, {0, 1, 14, 15}),
        (16, (-7, -3, 1), {8, 9, 10, 11}, {10, 11, 12, 13}),
        (16, (1, 5, 9), {6, 8, 11, 13}, {0, 2, 5, 7}),
        (24, (1, 7, 13), set(range(18, 24)), {0, 1, 20, 21, 22, 23}),
        (24, (1, 3, 5), {0, 5, 8, 13, 16, 21}, {2, 7, 10, 15, 18, 23}),
        (32, (1, 9, 17), set(range(24, 32)), {0, 1, 26, 27, 28, 29, 30, 31}),
        (64, (1, 17, 33), set(range(48, 64)), {0, 1}.union(range(50, 64))),
    ]
    checked_pairs = 0
    checked_f = 0
    for M, d, B, S in cases:
        C = {int_mod(-s, M) for s in S}
        assert is_valid_BC(M, d, B, C)
        mu = int_div(M, 4)
        g = int_gcd(d[1] - d[0], d[2] - d[0])
        m = two_adic_part(g)
        assert m >= 2
        # Check Claim 4a: b(z) ≡ 0 and c(z) ≡ 0 mod Phi_{2^t'}(z) = z^{2^{t'-1}} + 1
        # for every 1 <= t' <= log2(m), directly verifying equidistribution mod m!
        bp = lp_from_set(B)
        cp = lp_from_set(C)
        half = 1
        while half < m:
            assert lp_mod_cyc_2pow(bp, half) == {}
            assert lp_mod_cyc_2pow(cp, half) == {}
            half += half
        Mp = int_div(M, m)
        mup = int_div(Mp, 4)
        assert mup * m == mu
        # Check equidistribution counts mod m
        for r in range(m):
            cnt_b = sum(1 for x in B if int_mod(x, m) == r)
            cnt_c = sum(1 for j in C if int_mod(j, m) == r)
            assert cnt_b == mup and cnt_c == mup
        # Check Claim 4b + Lemma 2 + Claim 4c for EVERY residue a in 0..m-1!
        Kp = Mp + Mp
        K = m * Kp
        geom = lp_geom(Mp)
        for a in range(m):
            ap = int_mod(d[0] - a, m)
            assert a != ap
            delta = int_div(d[0] - a - ap, m)
            ep = tuple(int_div(di - d[0], m) + delta for di in d)
            eps = 0
            for ei in ep:
                eps += neg1_pow(ei)
            assert eps == 1 or eps == -1
            dp = lp_from_set(ep)
            dp_inv = lp_inv(dp)

            def build_bc(r):
                r_star = int_mod(-r, m)
                eta = int_div(r + r_star, m)
                assert eta == 0 or eta == 1
                Br = {int_div(x - r, m) for x in B if int_mod(x, m) == r}
                Cr = {int_div(j - r_star, m) for j in C if int_mod(j, m) == r_star}
                assert len(Br) == mup and len(Cr) == mup
                # Verify tail correspondence on window of width 2*Mp
                for t in range(Kp, Kp + Mp + Mp):
                    lhs_t = int_mod(m * t + r, M) in B
                    rhs_t = int_mod(t, Mp) in Br
                    assert lhs_t == rhs_t
                for t in range(-Kp - Mp - Mp, -Kp - eta + 1):
                    lhs_t = int_mod(-(m * t + r), M) in C
                    rhs_t = int_mod(-t - eta, Mp) in Cr
                    assert lhs_t == rhs_t
                return lp_from_set(Br), lp_shift(lp_from_set(Cr), eta)

            ba, tca = build_bc(a)
            bap, tcap = build_bc(ap)
            u1 = lp_div_1_minus_zM(lp_add(lp_add(lp_mul(dp, tca), bap), geom, -1), Mp)
            v1 = lp_div_1_minus_zM(lp_add(lp_add(lp_mul(dp_inv, ba), tcap), geom, -1), Mp)
            u2 = lp_div_1_minus_zM(lp_add(lp_add(lp_mul(dp, tcap), ba), geom, -1), Mp)
            v2 = lp_div_1_minus_zM(lp_add(lp_add(lp_mul(dp_inv, bap), tca), geom, -1), Mp)
            u1m = lp_eval_m1(u1)
            v1m = lp_eval_m1(v1)
            u2m = lp_eval_m1(u2)
            v2m = lp_eval_m1(v2)
            half_1_m_eps = 0 if eps == 1 else 1
            assert u1m - eps * v2m == -half_1_m_eps
            assert v1m - eps * u2m == -half_1_m_eps
            # Verify K' sum identity directly: sum_{y=-Kp+1}^{Kp-1} (-1)^y == -1
            alt_sum = 0
            for y in range(-Kp + 1, Kp):
                alt_sum += neg1_pow(y)
            assert alt_sum == -1
            Tap_m1 = u1m + v1m - alt_sum
            Ta_m1 = u2m + v2m - alt_sum
            assert Tap_m1 - eps * Ta_m1 == 0
            checked_pairs += 1
            # Check Claim 4c for two values of q (even and odd)
            for q in (-3, 4):
                k = d[0] + m * q + a
                F = [k - d[0], k - d[1], k - d[2],
                     d[1] + d[2] - k, d[0] + d[2] - k, d[0] + d[1] - k]
                Fa = [int_div(y - a, m) for y in F if int_mod(y, m) == a]
                Fap = [int_div(y - ap, m) for y in F if int_mod(y, m) == ap]
                assert len(Fa) == 3 and len(Fap) == 3
                fa_m1 = sum(neg1_pow(t) for t in Fa)
                fap_m1 = sum(neg1_pow(t) for t in Fap)
                assert int_abs(fap_m1 - eps * fa_m1) == 2
                checked_f += 1
    # Also check Claim 4c across signed (e2, e3) not both even for s = 1, 2, 3
    for m in (2, 4, 8):
        for d1 in (-5, 1, 7):
            for e2 in (-3, -2, -1, 1, 2, 3):
                for e3 in (-4, -3, -1, 1, 2, 4):
                    if e2 == e3:
                        continue
                    if int_mod(e2, 2) == 0 and int_mod(e3, 2) == 0:
                        continue
                    d = (d1, d1 + m * e2, d1 + m * e3)
                    for a in range(m):
                        ap = int_mod(d1 - a, m)
                        delta = int_div(d1 - a - ap, m)
                        ep = (delta, e2 + delta, e3 + delta)
                        eps = sum(neg1_pow(ei) for ei in ep)
                        for q in (0, 1):
                            k = d1 + m * q + a
                            F = [k - d[0], k - d[1], k - d[2],
                                 d[1] + d[2] - k, d[0] + d[2] - k, d[0] + d[1] - k]
                            Fa = [int_div(y - a, m) for y in F if int_mod(y, m) == a]
                            Fap = [int_div(y - ap, m) for y in F if int_mod(y, m) == ap]
                            fa_m1 = sum(neg1_pow(t) for t in Fa)
                            fap_m1 = sum(neg1_pow(t) for t in Fap)
                            assert int_abs(fap_m1 - eps * fa_m1) == 2
                            checked_f += 1
    return checked_pairs, checked_f


# ---- Check 5: Consistency with positive Examples 46 & 48 of Cavenagh-Combe-Nelson ----

def check_positive_examples():
    # Example 46: H = K_{1,2} (star T_2), HV = {0,1,2}, HE = {-1,-2}, k = 0.
    # Shift by t = 2 so d_i >= 0: HV = {2,3,4}, HE = {0,1}, k = 6, d = (2,3,4),
    # I_V = {5,9,13,...} U {-4,-8,-12,...}, M = 4, B = {1}, C = {0}, F = {0,1,2,3,4} (|F|=5 odd).
    M = 4
    d = (2, 3, 4)
    B = {1}
    C = {0}
    F = {0, 1, 2, 3, 4}
    assert is_valid_BC(M, d, B, C)
    dp = lp_from_set(d)
    dp_inv = lp_inv(dp)
    bp = lp_from_set(B)
    cp = lp_from_set(C)
    geom = lp_geom(M)
    u = lp_div_1_minus_zM(lp_add(lp_add(lp_mul(dp, cp), bp), geom, -1), M)
    v = lp_div_1_minus_zM(lp_add(lp_add(lp_mul(dp_inv, bp), cp), geom, -1), M)
    assert int_mod(lp_eval_1(u) + lp_eval_1(v), 2) == 0  # matches |F| = 5 (odd)
    assert lp_eval_m1(u) == lp_eval_m1(v)
    # Verify exact Lemma 3 identity (7) with K = 8
    K = 8
    I_mid = {5, -4}
    Im = lp_from_set(I_mid)
    T = lp_add(lp_add(lp_shift(u, K), lp_shift(lp_inv(v), -K)),
               {y: -1 for y in range(-K + 1, K)})
    lhs = lp_add(lp_add(lp_mul(dp, lp_inv(Im)), Im), T)
    rhs = {y: -1 for y in F}
    assert lhs == rhs
    # Verify concrete window coverage on [-20, 20]
    IV_win = {x for x in range(-40, 41) if (x >= 5 and int_mod(x, 4) == 1) or (x <= -4 and int_mod(x, 4) == 0)}
    for y in range(-20, 21):
        hits = (1 if y in IV_win else 0) + sum(1 for di in d if (di - y) in IV_win)
        assert hits == (0 if y in F else 1)

    # Corollary 43: H = K_2 (2 vertices, 1 edge), HV = {-1, 1}, HE = {0}, k = 0.
    # M = 3, I_V = {3*i : i != 0}, B = {0}, C = {0}, F = {-1, 0, 1} (|F| = 3).
    d2 = (-1, 1)
    F2 = {-1, 0, 1}
    IV2 = {3 * i for i in range(-20, 21) if i != 0}
    for y in range(-40, 41):
        hits = (1 if y in IV2 else 0) + sum(1 for di in d2 if (di - y) in IV2)
        assert hits == (0 if y in F2 else 1)
    dp2 = lp_from_set(d2)
    geom3 = lp_geom(3)
    u2 = lp_div_1_minus_zM(lp_add(lp_add(lp_mul(dp2, {0: 1}), {0: 1}), geom3, -1), 3)
    v2 = lp_div_1_minus_zM(lp_add(lp_add(lp_mul(lp_inv(dp2), {0: 1}), {0: 1}), geom3, -1), 3)
    T2 = lp_add(lp_add(lp_shift(u2, 3), lp_shift(lp_inv(v2), -3)),
                {y: -1 for y in range(-2, 3)})
    assert T2 == {y: -1 for y in F2}
    return True


def main():
    nodes = ast_self_audit(__file__)
    print(f"AST_SELF_AUDIT=PASS nodes={nodes}")
    e1, e2 = check_cases_2_and_3()
    print(f"CASES_2_3_EXHAUSTIVE_OK M=4,8,12 e1={e1} e2={e2}")
    d_cnt = check_case_1_descent()
    print(f"CASE_1_DESCENT_OK tested={d_cnt}")
    cp, cf = check_case_4_all()
    print(f"CASE_4_CYCLOTOMIC_AND_COUPLED_OK pairs={cp} f_checks={cf}")
    assert check_positive_examples()
    print("POSITIVE_EXAMPLES_EX46_COR43_OK")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
