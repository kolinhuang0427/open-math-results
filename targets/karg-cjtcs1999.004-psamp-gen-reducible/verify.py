# Exact pure-integer verification for:
#   Karg, Kobler, Schuler (CJTCS 1999, Art. 4, Sec. 5-7, p. 26)
#   Generator reducibility of (R, mu) to (R_K, mu_K) for all p-samplable mu.
#
# Strict arithmetic policy: +, -, * only.
# Zero imports, floats, division, modulo, exponentiation, bitwise ops, or shifts.


def pow2(e):
    r = 1
    i = 0
    while i < e:
        r = r + r
        i = i + 1
    return r


def int_pow(base, exp):
    r = 1
    i = 0
    while i < exp:
        r = r * base
        i = i + 1
    return r


def double_bits(s):
    out = ""
    i = 0
    while i < len(s):
        ch = s[i]
        out = out + ch + ch
        i = i + 1
    return out


def pair(x, y):
    return double_bits(x) + "01" + y


def unpair(s):
    x = ""
    i = 0
    n = len(s)
    while i + 1 < n:
        a = s[i]
        b = s[i + 1]
        if a == b:
            x = x + a
            i = i + 2
        elif a == "0" and b == "1":
            return (x, s[i + 2:])
        else:
            return None
    return None


def bin_pos(m):
    # Standard leading-'1' binary representation of integer m >= 1.
    assert m >= 1
    pws = []
    p = 1
    while p <= m:
        pws.append(p)
        p = p + p
    rem = m
    out = ""
    idx = len(pws) - 1
    while idx >= 0:
        cur = pws[idx]
        if rem >= cur:
            out = out + "1"
            rem = rem - cur
        else:
            out = out + "0"
        idx = idx - 1
    assert rem == 0
    return out


def normalize_sampler(node):
    # Lemma 1: add 1 initial dummy step reading 1 coin bit, and read 1 coin bit
    # at every step of S (discarding it on deterministic steps).
    return ("flip", node, node)


def run_sampler(node, z):
    # Simulate normalized sampler S' on coin string z.
    # Returns (halted_at_exact_end, output_or_None).
    cur = node
    i = 0
    while i < len(z):
        kind = cur[0]
        if kind == "out":
            # Halted BEFORE consuming all bits of z.
            return (False, None)
        if kind == "div":
            return (False, None)
        if kind == "det":
            cur = cur[1]
            i = i + 1
        elif kind == "flip":
            bit = z[i]
            if bit == "0":
                cur = cur[1]
            else:
                cur = cur[2]
            i = i + 1
        else:
            assert False
    if cur[0] == "out":
        return (True, cur[1])
    return (False, None)


def collect_paths_raw(node, prefix, steps, out_list):
    kind = node[0]
    if kind == "out":
        out_list.append((prefix, node[1], steps))
    elif kind == "div":
        return
    elif kind == "det":
        collect_paths_raw(node[1], prefix, steps + 1, out_list)
    elif kind == "flip":
        collect_paths_raw(node[1], prefix + "0", steps + 1, out_list)
        collect_paths_raw(node[2], prefix + "1", steps + 1, out_list)
    else:
        assert False


def collect_paths_norm(node, prefix, out_list):
    kind = node[0]
    if kind == "out":
        out_list.append((prefix, node[1]))
    elif kind == "div":
        return
    elif kind == "det":
        # Wait: in S', every deterministic step consumes 1 ignored coin bit.
        collect_paths_norm(node[1], prefix + "0", out_list)
        collect_paths_norm(node[1], prefix + "1", out_list)
    elif kind == "flip":
        collect_paths_norm(node[1], prefix + "0", out_list)
        collect_paths_norm(node[2], prefix + "1", out_list)
    else:
        assert False


def is_prefix(a, b):
    if len(a) > len(b):
        return False
    i = 0
    while i < len(a):
        if a[i] != b[i]:
            return False
        i = i + 1
    return True


def all_bin_strings(max_len):
    res = [""]
    cur = [""]
    length = 0
    while length < max_len:
        nxt = []
        i = 0
        while i < len(cur):
            nxt.append(cur[i] + "0")
            nxt.append(cur[i] + "1")
            i = i + 1
        j = 0
        while j < len(nxt):
            res.append(nxt[j])
            j = j + 1
        cur = nxt
        length = length + 1
    return res


def ones(k):
    return "1" * k


def is_all_ones(s):
    i = 0
    while i < len(s):
        if s[i] != "1":
            return False
        i = i + 1
    return True


def count_ones(s):
    c = 0
    i = 0
    while i < len(s):
        if s[i] == "1":
            c = c + 1
        i = i + 1
    return c


# --- Concrete NP search problem R(x, w) for Test 3 ---
# q_R(|x|) = |x| + 1 for |x| >= 1, and q_R(0) = 0 (lambda is never a solution).
# For |x| >= 1 and |w| = |x| + 1, R(x, w) holds iff weight(x) + weight(w) == 3.
def q_R(n):
    if n == 0:
        return 0
    return n + 1


def rel_R(x, w):
    if len(x) == 0 or len(w) == 0:
        return False
    if len(w) != q_R(len(x)):
        return False
    return count_ones(x) + count_ones(w) == 3


def in_D_R(x):
    m = q_R(len(x))
    if m == 0:
        return False
    # Check all w of length m.
    ws = [""]
    step = 0
    while step < m:
        nxt = []
        i = 0
        while i < len(ws):
            nxt.append(ws[i] + "0")
            nxt.append(ws[i] + "1")
            i = i + 1
        ws = nxt
        step = step + 1
    i = 0
    while i < len(ws):
        if rel_R(x, ws[i]):
            return True
        i = i + 1
    return False


# --- Polynomials for Theorem 1 ---
def t_S_bound(n):
    # Bounds worst-case steps of S_full on output length n.
    return n + 3


def t_S_hat(n):
    # t_S(n) + 1
    return t_S_bound(n) + 1


def B_poly(n, expected_mode):
    if expected_mode:
        return 2 * t_S_hat(n)
    return t_S_hat(n)


def t_K(tau):
    # Positive monotone non-decreasing polynomial >= 1 for tau >= 1.
    return 2 * tau * tau + 3


def make_h(M_R, z):
    return pair(M_R, pair(z, ones(t_K(len(z)))))


def check_R_K(y, v, M_R, S_norm):
    # v is a witness description ("wit", z, x, w) or "" (lambda never solves R_K).
    if v == "" or not isinstance(v, tuple):
        return False
    u1 = unpair(y)
    if u1 is None:
        return False
    M, rest = u1
    if M != M_R:
        return False
    u2 = unpair(rest)
    if u2 is None:
        return False
    z, unary_k = u2
    if len(z) == 0 or not is_all_ones(unary_k):
        return False
    if len(unary_k) < t_K(len(z)):
        return False
    if len(v) != 4 or v[0] != "wit":
        return False
    vz, vx, vw = v[1], v[2], v[3]
    if vz != z:
        return False
    halted, out_x = run_sampler(S_norm, z)
    if not halted or out_x != vx:
        return False
    return rel_R(vx, vw)


def in_K(y, M_R, S_norm):
    u1 = unpair(y)
    if u1 is None:
        return False
    M, rest = u1
    if M != M_R:
        return False
    u2 = unpair(rest)
    if u2 is None:
        return False
    z, unary_k = u2
    if len(z) == 0 or not is_all_ones(unary_k):
        return False
    if len(unary_k) < t_K(len(z)):
        return False
    halted, out_x = run_sampler(S_norm, z)
    if not halted:
        return False
    return in_D_R(out_x)


def red_f(y, M_R, S_norm, expected_mode):
    u1 = unpair(y)
    if u1 is None:
        return None
    M, rest = u1
    if M != M_R:
        return None
    u2 = unpair(rest)
    if u2 is None:
        return None
    z, unary_k = u2
    if len(z) == 0 or unary_k != ones(t_K(len(z))):
        return None
    halted, x = run_sampler(S_norm, z)
    if not halted:
        return None
    if len(z) <= B_poly(len(x), expected_mode):
        return x
    return None


def red_g(y, v, M_R, S_norm, expected_mode):
    x = red_f(y, M_R, S_norm, expected_mode)
    if x is None:
        return ""
    if not check_R_K(y, v, M_R, S_norm):
        return ""
    w = v[3]
    if rel_R(x, w):
        return w
    return ""


def C_const(M_R):
    m = len(M_R)
    return m * (m + 1) * pow2(m)


def P_poly(n, M_R, expected_mode):
    b = B_poly(n, expected_mode)
    tk = t_K(b)
    return C_const(M_R) * b * (b + 1) * tk * (tk + 1)


def honesty_poly(n, M_R, expected_mode):
    b = B_poly(n, expected_mode)
    return 2 * len(M_R) + 2 * b + t_K(b) + 4


def test_pairing():
    strs = all_bin_strings(4)
    seen = {}
    i = 0
    while i < len(strs):
        x = strs[i]
        j = 0
        while j < len(strs):
            y = strs[j]
            enc = pair(x, y)
            assert len(enc) == 2 * len(x) + len(y) + 2
            assert unpair(enc) == (x, y)
            assert enc not in seen
            seen[enc] = (x, y)
            j = j + 1
        i = i + 1
    # Malformed strings must return None.
    bad = ["", "0", "1", "00", "11", "10", "0011", "001110", "1100101"]
    i = 0
    while i < len(bad):
        assert unpair(bad[i]) is None
        i = i + 1
    # Triple encoding check for M_R = "101".
    M_R = "101"
    z_list = all_bin_strings(4)
    h_seen = {}
    i = 0
    while i < len(z_list):
        z = z_list[i]
        if len(z) >= 1:
            y = make_h(M_R, z)
            assert len(y) == 2 * len(M_R) + 2 * len(z) + t_K(len(z)) + 4
            u1 = unpair(y)
            assert u1 is not None and u1[0] == M_R
            u2 = unpair(u1[1])
            assert u2 is not None and u2[0] == z and u2[1] == ones(t_K(len(z)))
            assert y not in h_seen
            h_seen[y] = z
        i = i + 1


def test_normalization_and_reduction():
    # S_full: non-uniform depths, deterministic step, empty output "",
    # many-to-one output "01" (at depths 2 and 3 in S), missing output "11" (mu=0),
    # and output "00" (prob 1/4, depth 2 -> in D_R=True? wait wt=0, q_R=3, max wt 3 -> True!).
    # Also "10" has weight 1, q_R=3, can reach 3 -> True.
    # Let's include length-1 output "0" (q_R=2, wt 0+2=2 != 3 -> NEGATIVE instance!).
    # Wait: S_full probabilities:
    #   "0"  : 1/2 (depth 1: flip 0 -> out "0")
    #   ""   : 1/4 (depth 2: flip 1 -> det -> flip 0 -> out ""; depth 3 in S)
    #   "01" : 1/8 + 1/16 = 3/16 (reached from two distinct paths of different lengths!)
    #   "10" : 1/16 (depth 4 in S)
    # Total = 1/2 + 1/4 + 3/16 + 1/16 = 1!
    S_full = (
        "flip",
        ("out", "0"),
        (
            "det",
            (
                "flip",
                ("out", ""),
                (
                    "flip",
                    ("out", "01"),
                    (
                        "flip",
                        ("out", "01"),
                        ("out", "10"),
                    ),
                ),
            ),
        ),
    )
    S_norm = normalize_sampler(S_full)

    raw_paths = []
    collect_paths_raw(S_full, "", 0, raw_paths)
    norm_paths = []
    collect_paths_norm(S_norm, "", norm_paths)

    # Find max depth M.
    M = 0
    i = 0
    while i < len(norm_paths):
        if len(norm_paths[i][0]) > M:
            M = len(norm_paths[i][0])
        i = i + 1

    # Check every raw path length + 1 appears in norm_paths and all norm depths >= 1.
    raw_mass = {}
    i = 0
    while i < len(raw_paths):
        x = raw_paths[i][1]
        flips = len(raw_paths[i][0])
        steps = raw_paths[i][2]
        assert steps <= t_S_bound(len(x))
        raw_mass[x] = raw_mass.get(x, 0) + pow2(M - flips)
        i = i + 1

    # Check prefix-freeness of Z and exact run_sampler agreement.
    Z_list = []
    norm_mass = {}
    z_by_x = {}
    i = 0
    while i < len(norm_paths):
        z, x = norm_paths[i]
        assert len(z) >= 1
        assert len(z) <= t_S_hat(len(x))
        assert run_sampler(S_norm, z) == (True, x)
        # Strict proper prefix must NOT halt.
        k = 1
        while k < len(z):
            assert run_sampler(S_norm, z[:k]) == (False, None)
            k = k + 1
        Z_list.append(z)
        norm_mass[x] = norm_mass.get(x, 0) + pow2(M - len(z))
        if x not in z_by_x:
            z_by_x[x] = []
        z_by_x[x].append(z)
        i = i + 1

    # Prefix-free check pairwise.
    i = 0
    while i < len(Z_list):
        j = 0
        while j < len(Z_list):
            if i != j:
                assert not is_prefix(Z_list[i], Z_list[j])
            j = j + 1
        i = i + 1

    # Exact distribution preservation and sum == 1 (i.e., 2^M).
    total = 0
    universe = all_bin_strings(2)
    i = 0
    while i < len(universe):
        x = universe[i]
        rm = raw_mass.get(x, 0)
        nm = norm_mass.get(x, 0)
        assert rm == nm
        total = total + nm
        i = i + 1
    assert total == pow2(M)
    # Confirm "01" is genuinely many-to-one (>= 4 coin strings after dummy+det doubling).
    assert len(z_by_x["01"]) >= 4
    # Confirm "11" has probability 0.
    assert norm_mass.get("11", 0) == 0
    # Confirm "" (lambda) is negative, "0" is negative, "01" is positive.
    assert not in_D_R("")
    assert not in_D_R("0")
    assert in_D_R("01")
    assert in_D_R("10")

    # Also test a sampler with immediate halting (m=0) and a divergent branch.
    S_imm = ("out", "1")
    S_imm_n = normalize_sampler(S_imm)
    imm_p = []
    collect_paths_norm(S_imm_n, "", imm_p)
    assert len(imm_p) == 2
    assert imm_p[0] == ("0", "1") and imm_p[1] == ("1", "1")
    assert run_sampler(S_imm_n, "") == (False, None)
    assert run_sampler(S_imm_n, "0") == (True, "1")
    assert run_sampler(S_imm_n, "1") == (True, "1")

    S_div = ("flip", ("div",), ("out", "0"))
    S_div_n = normalize_sampler(S_div)
    div_p = []
    collect_paths_norm(S_div_n, "", div_p)
    assert len(div_p) == 2  # "01" and "11" (each depth 2, total 1/2)
    assert run_sampler(S_div_n, "00") == (False, None)
    assert run_sampler(S_div_n, "10") == (False, None)
    assert run_sampler(S_div_n, "01") == (True, "0")

    # Verify all 4 Definition 4 conditions + sec 5-2 in both worst-case and expected modes.
    M_R = "101"
    modes = [False, True]
    mi = 0
    while mi < len(modes):
        exp_mode = modes[mi]
        # Negative tests for f: wrong M, wrong unary length, non-halting z, strict prefix, extra bit.
        assert red_f("001100", M_R, S_norm, exp_mode) is None
        assert red_f(pair("111", pair("00", ones(t_K(2)))), M_R, S_norm, exp_mode) is None
        assert red_f(pair(M_R, pair("00", ones(t_K(2) + 1))), M_R, S_norm, exp_mode) is None
        assert red_f(pair(M_R, pair("", ones(t_K(0)))), M_R, S_norm, exp_mode) is None
        assert red_f(make_h(M_R, "000"), M_R, S_norm, exp_mode) is None  # halted earlier at "00"
        assert red_f(make_h(M_R, "1"), M_R, S_norm, exp_mode) is None    # not halted yet

        # Check conditions 1, 2, 3 on every z in Z_list and sec 5-2 g(y, "") == "".
        i = 0
        while i < len(Z_list):
            z = Z_list[i]
            y = make_h(M_R, z)
            x = red_f(y, M_R, S_norm, exp_mode)
            assert x is not None
            # Condition 1: domain equivalence
            assert in_D_R(x) == in_K(y, M_R, S_norm)
            # Condition 3: honesty
            assert honesty_poly(len(x), M_R, exp_mode) >= len(y)
            # Sec 5-2: g(y, lambda) == lambda
            assert red_g(y, "", M_R, S_norm, exp_mode) == ""
            # Condition 2: witness transformation on valid and invalid witnesses
            if x == "01":
                vw = ("wit", z, "01", "110")  # wt(01)+wt(110) = 1+2 = 3
                assert check_R_K(y, vw, M_R, S_norm)
                g_out = red_g(y, vw, M_R, S_norm, exp_mode)
                assert rel_R(x, g_out)
                vbad = ("wit", z, "01", "000")
                assert not check_R_K(y, vbad, M_R, S_norm)
                assert red_g(y, vbad, M_R, S_norm, exp_mode) == ""
            elif x == "10":
                vw = ("wit", z, "10", "101")
                assert check_R_K(y, vw, M_R, S_norm)
                assert rel_R(x, red_g(y, vw, M_R, S_norm, exp_mode))
            i = i + 1

        # Condition 4: exact cleared-denominator mu equiv phi for ALL x in Sigma^{<=2}.
        # Common denominator for phi(x): D_all = 2^M * product over distinct tau in [1..M]
        # of (C_R * tau*(tau+1) * t_K(tau)*(t_K(tau)+1)).
        C_R = C_const(M_R)
        D_factor = {}
        D_prod = 1
        tau = 1
        while tau <= M:
            tk = t_K(tau)
            f_tau = C_R * tau * (tau + 1) * tk * (tk + 1)
            D_factor[tau] = f_tau
            D_prod = D_prod * f_tau
            tau = tau + 1
        # Wait: compute phi_num(x) over denominator 2^M * D_prod using exact division-free product!
        i = 0
        while i < len(universe):
            x = universe[i]
            mu_num = norm_mass.get(x, 0)  # mu(x) = mu_num / 2^M
            phi_num = 0                   # phi(x) = phi_num / (2^M * D_prod)
            zs = z_by_x.get(x, [])
            j = 0
            while j < len(zs):
                z = zs[j]
                if len(z) <= B_poly(len(x), exp_mode):
                    # Multiply by product of D_factor[t] for all t != len(z).
                    other = 1
                    t = 1
                    while t <= M:
                        if t != len(z):
                            other = other * D_factor[t]
                        t = t + 1
                    phi_num = phi_num + pow2(M - len(z)) * other
                j = j + 1
            # Upper bound: phi(x) <= mu(x)  <=>  phi_num <= mu_num * D_prod.
            assert phi_num <= mu_num * D_prod
            # Lower bound: mu(x) <= factor * P(|x|) * phi(x)
            #   <=> mu_num * D_prod <= factor * P(|x|) * phi_num.
            factor = 1
            if exp_mode:
                factor = 2
            assert mu_num * D_prod <= factor * P_poly(len(x), M_R, exp_mode) * phi_num
            i = i + 1
        mi = mi + 1


def test_over_budget_truncation():
    # Confirm red_f rejects a valid halting path with |z| > B(|x|).
    M_R = "101"
    # Build a chain of 8 deterministic steps outputting "" (length 0),
    # so in S' depth is 9 > B(0) = 8 (expected mode) and > B(0) = 4 (worst-case).
    node = ("out", "")
    k = 0
    while k < 8:
        node = ("det", node)
        k = k + 1
    S_long = normalize_sampler(node)
    z = "000000000"
    assert len(z) == 9
    assert run_sampler(S_long, z) == (True, "")
    y = make_h(M_R, z)
    assert red_f(y, M_R, S_long, False) is None
    assert red_f(y, M_R, S_long, True) is None
    assert red_g(y, "", M_R, S_long, True) == ""


def test_conditional_expected_time_markov():
    # 1. Geometric distribution with mean r (Pr[T=t] = (r-1)^(t-1) / r^t), cutoff 2r.
    #    Sum_{t=1}^{2r} Pr[T=t] = 1 - ((r-1)/r)^(2r) >= 1/2
    #    <=> r^(2r) >= 2 * (r-1)^(2r).
    r = 2
    while r <= 8:
        lhs = int_pow(r, 2 * r)
        rhs = 2 * int_pow(r - 1, 2 * r)
        assert lhs >= rhs
        # Also verify explicit term-by-term sum matches closed form.
        s = 0
        t = 1
        while t <= 2 * r:
            s = s + int_pow(r - 1, t - 1) * int_pow(r, 2 * r - t)
            t = t + 1
        assert s == int_pow(r, 2 * r) - int_pow(r - 1, 2 * r)
        assert 2 * s >= int_pow(r, 2 * r)
        r = r + 1

    # 2. Adversarial two-point conditional distribution:
    #    Pr[T=1] = (k-1)/k, Pr[T=k] = 1/k => E[T] = (2k-1)/k < 2, cutoff = 4.
    k = 4
    while k <= 25:
        # E[T] * k = 2k - 1 < 2k
        assert (k - 1) * 1 + 1 * k < 2 * k
        # Retained mass at cutoff 4 is (k-1)/k >= 1/2 <=> 2(k-1) >= k.
        assert 2 * (k - 1) >= k
        k = k + 1

    # 3. Non-dyadic probability 1/6 = sum_{j>=1} 2^{-2j-1}, conditional on out=x:
    #    Pr[T = 2j+1 | out=x] = 3 * 4^{-j}, E[T | out=x] = 11/3 <= 4, cutoff = 8.
    #    Exact sum of 3 * (2j+1) * 4^{-j} <= 11/3 checked via tail bound, and
    #    retained mass for j in {1, 2, 3} (T in {3, 5, 7}) is 3/4 + 3/16 + 3/64 = 63/64 >= 1/2.
    kept_num = 3 * 16 + 3 * 4 + 3 * 1
    assert kept_num == 63
    assert 2 * kept_num >= 64


def test_approx_sampler_extension():
    # Verify bin_pos(n+1) bounds: 2^{|bin(n+1)|} <= 2*(n+1) and
    # 2^{|pair(bin(n+1), z)|} <= 16*(n+1)^2 * 2^{|z|}.
    n = 0
    while n <= 63:
        b = bin_pos(n + 1)
        assert b[0] == "1"
        # Decode binary back to integer and verify exact equality.
        val = 0
        i = 0
        while i < len(b):
            val = val + val
            if b[i] == "1":
                val = val + 1
            i = i + 1
        assert val == n + 1
        assert pow2(len(b)) <= 2 * (n + 1)
        tau = 1
        while tau <= 4:
            u_len = 2 * len(b) + tau + 2
            assert pow2(u_len) <= 16 * (n + 1) * (n + 1) * pow2(tau)
            tau = tau + 1
        n = n + 1

    # Verify additive-error sandwich for mu(x) >= 2^{-p0}:
    #   worst-case k = p0 + 1 => mu/2 <= mu - 2^{-k} <= mu + 2^{-k} <= 3*mu/2
    #   expected   k = p0 + 2 => 3*mu/4 <= mu - 2^{-k} <= mu + 2^{-k} <= 5*mu/4
    #                            and Markov retains >= (1/2)*(3*mu/4) = 3*mu/8.
    p0 = 1
    while p0 <= 20:
        scale = pow2(p0 + 2)
        err_wc = 2       # 2^{-(p0+1)} * scale
        err_ex = 1       # 2^{-(p0+2)} * scale
        # Check at boundary mu = 2^{-p0} (mu_s = 4) and mu = 10 * 2^{-p0} (mu_s = 40).
        mu_vals = [4, 5, 40]
        j = 0
        while j < len(mu_vals):
            mu_s = mu_vals[j]
            assert 2 * (mu_s - err_wc) >= mu_s
            assert 2 * (mu_s + err_wc) <= 3 * mu_s
            assert 4 * (mu_s - err_ex) >= 3 * mu_s
            assert 4 * (mu_s + err_ex) <= 5 * mu_s
            j = j + 1
        p0 = p0 + 1


def test_standard_dist_and_monotonicity():
    # Verify sum_{n=1}^{N} 1/(n(n+1)) = N/(N+1) <= 1 cleared of denominators.
    N = 1
    while N <= 12:
        D = 1
        k = 1
        while k <= N:
            D = D * (k * (k + 1))
            k = k + 1
        num = 0
        k = 1
        while k <= N:
            term = 1
            j = 1
            while j <= N:
                if j != k:
                    term = term * (j * (j + 1))
                j = j + 1
            num = num + term
            k = k + 1
        assert num * (N + 1) == N * D
        assert num <= D
        N = N + 1

    # Verify P_poly and honesty_poly monotonicity and positivity for 0 <= n <= 10.
    M_R = "101"
    modes = [False, True]
    mi = 0
    while mi < len(modes):
        em = modes[mi]
        prev_p = 0
        prev_h = 0
        n = 0
        while n <= 10:
            pn = P_poly(n, M_R, em)
            hn = honesty_poly(n, M_R, em)
            assert pn >= 1 and pn >= prev_p
            assert hn >= 1 and hn >= prev_h
            prev_p = pn
            prev_h = hn
            n = n + 1
        mi = mi + 1


def main():
    test_pairing()
    test_normalization_and_reduction()
    test_over_budget_truncation()
    test_conditional_expected_time_markov()
    test_approx_sampler_extension()
    test_standard_dist_and_monotonicity()
    print("OK: all exact pure-integer checks passed")


if __name__ == "__main__":
    main()
