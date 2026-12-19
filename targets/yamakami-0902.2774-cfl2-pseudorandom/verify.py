"""Exact zero-float, zero-div, zero-random verifier for yamakami-0902.2774-cfl2-pseudorandom.

Verifies:
1. Explicit real-time 1-way NPDA M with length-preserving advice h matches L_1 = A_0 U B_0
   on every binary string of length m in [0, 12], and M^+ with h^+ matches
   L_1^+ = ((A_0 U B_0) cap Sigma^{>=8}) Sigma^2 on every binary string of length m in [0, 13].
2. Exact IP_3 vs L_1 symmetric-difference and dense-dense biases match closed forms for
   m = 4n + d in [4, 12], and closed forms satisfy >= 7/64 (and >= 5/64) for all n in [2, 60].
3. Yamakami's explicit generator G (arXiv:0902.2774v4 L755-L784) satisfies G(w) in IP^+
   subset L_1^+ for every seed w of length m in [9, 13] (n=2, d=0..3; n=3, d=0), with exact
   distinguishing advantage (2^n - 1)^2 / 2^{2n+2} >= 9/64 against L_1^+ in CFL/n.
4. Theorem 1 exact inequalities max(l_0, l_1, l_2) >= 1/6 and max(l''_0, l''_1, l''_2) >= 1/7
   over all valid integer cardinalities for N in [1, 21], plus tightness witnesses N=3, N=7.
5. Concrete finite witness that independent lexicographic filtering A'_e, B'_e (L1531-L1536)
   violates Condition (2) of Lemma swapping-property.
"""

from fractions import Fraction


def ip_mod2(a, b):
    assert len(a) == len(b)
    s = 0
    for x, y in zip(a, b):
        if x == 1 and y == 1:
            s ^= 1
    return s


def advice_h(m):
    if m <= 3:
        return (2,) * m
    n, d = divmod(m, 4)
    return (2,) * d + (0,) * n + (1,) * n + (3,) * n + (4,) * n


def advice_h_plus(m):
    if m <= 9:
        return (2,) * m
    n, d = divmod(m - 2, 4)
    return (2,) * d + (0,) * n + (1,) * n + (3,) * n + (4,) * n + (5, 5)


def npda_step(state, sym, top, plus_mode):
    """Single deterministic-after-branch transition of real-time NPDA M (or M^+).

    Returns (next_state, replacement_stack_top_tuple) where replacement replaces `top`
    (bottom-to-top order, so () pops, (top,) keeps, (top, bit) pushes).
    Returns None for rejecting sink transition.
    """
    if state == "rej":
        return None
    if sym == "DOLLAR":
        if plus_mode:
            if state in (("A", 6, 0), ("B", 6, 0)) and top == "Z0":
                return ("acc", (top,))
        else:
            if state in (("A", 4, 0), ("B", 4, 0)) and top == "Z0":
                return ("acc", (top,))
        return None

    bit, adv = sym
    assert bit in (0, 1)
    branch = state[0]
    phase = state[1]

    if branch == "A":
        if phase == 0:
            if adv == 2 and top == "Z0":
                return (("A", 0), ("Z0",))
            if adv == 0:
                return (("A", 1), (top, bit))
            return None
        if phase == 1:
            if adv == 0:
                return (("A", 1), (top, bit))
            if adv == 1:
                return (("A", 2), (top,))
            return None
        if phase == 2:
            if adv == 1:
                return (("A", 2), (top,))
            if adv == 3 and top in (0, 1):
                p = 1 if (top == 1 and bit == 1) else 0
                return (("A", 3, p), ())
            return None
        if phase == 3:
            p = state[2]
            if adv == 3 and top in (0, 1):
                np = p ^ (1 if (top == 1 and bit == 1) else 0)
                return (("A", 3, np), ())
            if adv == 4 and top == "Z0":
                return (("A", 4, p), ("Z0",))
            return None
        if phase == 4:
            p = state[2]
            if adv == 4 and top == "Z0":
                return (("A", 4, p), ("Z0",))
            if plus_mode and adv == 5 and top == "Z0":
                return (("A", 5, p), ("Z0",))
            return None
        if plus_mode and phase == 5:
            p = state[2]
            if adv == 5 and top == "Z0":
                return (("A", 6, p), ("Z0",))
            return None
        return None

    if branch == "B":
        if phase == 0:
            if adv == 2 and top == "Z0":
                return (("B", 0), ("Z0",))
            if adv == 0 and top == "Z0":
                return (("B", 1), ("Z0",))
            return None
        if phase == 1:
            if adv == 0 and top == "Z0":
                return (("B", 1), ("Z0",))
            if adv == 1:
                return (("B", 2), (top, bit))
            return None
        if phase == 2:
            if adv == 1:
                return (("B", 2), (top, bit))
            if adv == 3:
                return (("B", 3), (top,))
            return None
        if phase == 3:
            if adv == 3:
                return (("B", 3), (top,))
            if adv == 4 and top in (0, 1):
                p = 1 if (top == 1 and bit == 1) else 0
                return (("B", 4, p), ())
            return None
        if phase == 4:
            p = state[2]
            if adv == 4 and top in (0, 1):
                np = p ^ (1 if (top == 1 and bit == 1) else 0)
                return (("B", 4, np), ())
            if plus_mode and adv == 5 and top == "Z0":
                return (("B", 5, p), ("Z0",))
            return None
        if plus_mode and phase == 5:
            p = state[2]
            if adv == 5 and top == "Z0":
                return (("B", 6, p), ("Z0",))
            return None
        return None

    raise AssertionError("unreachable")


def simulate_npda(bits, adv, plus_mode):
    """Exact simulation of M (or M^+) with single initial branch choice at left endmarker."""
    assert len(bits) == len(adv)
    # Initial nondeterministic choice at left endmarker: branch A or branch B.
    configs = [(("A", 0), ["Z0"]), (("B", 0), ["Z0"])]
    steps = 1  # reading left endmarker
    for b, a in zip(bits, adv):
        steps += 1
        next_configs = []
        for state, stack in configs:
            if state == "rej":
                next_configs.append(("rej", stack))
                continue
            top = stack[-1]
            res = npda_step(state, (b, a), top, plus_mode)
            if res is None:
                next_configs.append(("rej", stack))
            else:
                ns, repl = res
                new_stack = stack[:-1] + list(repl)
                next_configs.append((ns, new_stack))
        configs = next_configs
    steps += 1  # reading right endmarker
    assert steps == len(bits) + 2
    for state, stack in configs:
        if state == "rej":
            continue
        res = npda_step(state, "DOLLAR", stack[-1], plus_mode)
        if res is not None and res[0] == "acc":
            return True
    return False


def spec_a0_b0_ip3(bits):
    """Direct definition of (in_A0, in_B0, in_IP3) for binary tuple `bits`."""
    m = len(bits)
    if m < 4:
        return (False, False, False)
    n, d = divmod(m, 4)
    x = bits[d : d + n]
    y1 = bits[d + n : d + 2 * n]
    y2 = bits[d + 2 * n : d + 3 * n]
    z = bits[d + 3 * n : d + 4 * n]
    d1 = ip_mod2(x, y2[::-1])
    d2 = ip_mod2(z, y1[::-1])
    return (d1 == 0, d2 == 0, (d1 ^ d2) == 1)


def spec_ip_plus(bits):
    m = len(bits)
    if m <= 9:
        return m >= 1 and bits[-1] == 1
    _, _, in_ip3 = spec_a0_b0_ip3(bits[:-2])
    return in_ip3


def spec_l1_plus(bits):
    m = len(bits)
    if m <= 9:
        return False
    in_a0, in_b0, _ = spec_a0_b0_ip3(bits[:-2])
    return in_a0 or in_b0


def yamakami_G(w):
    """Exact implementation of Yamakami's generator G (arXiv:0902.2774v4 L755-L784)."""
    m = len(w)
    if m <= 8:
        return w + (1,)
    # w = a x b y z e, with |a|=d in 0..3, |x|=n>=2, |b|=1, |y|=2n-1, |z|=n-1, |e|=2.
    n, rem = divmod(m - 1, 4)
    d = rem
    assert n >= 2 and 0 <= d <= 3
    a = w[:d]
    x = list(w[d : d + n])
    b = w[d + n]
    y = list(w[d + n + 1 : d + 3 * n])
    z = list(w[d + 3 * n : d + 4 * n - 1])
    e0, e1 = w[d + 4 * n - 1], w[d + 4 * n]
    assert len(x) == n and len(y) == 2 * n - 1 and len(z) == n - 1

    y1 = y[: n - 1]
    y2 = y[n - 1 :]
    d_bit = ip_mod2(x, y2[::-1])
    dp_bit = ip_mod2(z, y1[::-1])
    e_hat = (e0 ^ d_bit, e1 ^ dp_bit)

    xz = x + z
    prod = ip_mod2(xz, y[::-1])
    if prod == 1:
        out = x + [b] + y + z + [1 - b] + list(e_hat)
    elif b == 1:
        out = x + [1] + y + z + [1] + list(e_hat)
    else:
        # b == 0 and prod == 0: minimal 1-based index i with y_i == 1
        idx = None
        for i0, bit in enumerate(y):
            if bit == 1:
                idx = i0 + 1
                break
        if idx is not None and 1 <= idx <= n - 1:
            z_tilde = list(z)
            z_tilde[n - idx - 1] ^= 1  # 1-based (n - i)
            out = x + [0] + y + z_tilde + [0] + list(e_hat)
        elif idx is not None and n <= idx <= 2 * n - 1:
            x_tilde = list(x)
            x_tilde[2 * n - idx - 1] ^= 1  # 1-based (2n - i)
            out = x_tilde + [0] + y + z + [0] + list(e_hat)
        else:
            assert idx is None
            out = x + [1] + y + z + [1] + list(e_hat)
    res = a + tuple(out)
    assert len(res) == m + 1
    return res


def bits_of(val, length):
    return tuple((val >> (length - 1 - i)) & 1 for i in range(length))


def test_npda_and_ip3():
    # 1. Verify M matches L_1 = A_0 U B_0 on ALL binary strings of length 0..12
    checked_l1 = 0
    for m in range(13):
        adv = advice_h(m)
        assert len(adv) == m
        c_a0b0 = 0
        c_a0b1 = 0
        c_a1b0 = 0
        c_a1b1 = 0
        for v in range(1 << m):
            w = bits_of(v, m)
            in_a0, in_b0, in_ip3 = spec_a0_b0_ip3(w)
            want = in_a0 or in_b0
            got = simulate_npda(w, adv, plus_mode=False)
            assert got == want, f"M mismatch at m={m}, w={w}: got={got}, want={want}"
            if m >= 4:
                assert in_ip3 == (in_a0 != in_b0)
                if in_a0 and in_b0:
                    c_a0b0 += 1
                elif in_a0 and not in_b0:
                    c_a0b1 += 1
                elif not in_a0 and in_b0:
                    c_a1b0 += 1
                else:
                    c_a1b1 += 1
            checked_l1 += 1
        if m >= 4:
            n, d = divmod(m, 4)
            tot = 1 << m
            exp_a0b0 = (1 << (2 * n + d - 2)) * ((1 << n) + 1) ** 2
            exp_a1b1 = (1 << (2 * n + d - 2)) * ((1 << n) - 1) ** 2
            exp_cross = (1 << (2 * n + d - 2)) * ((1 << (2 * n)) - 1)
            assert (c_a0b0, c_a0b1, c_a1b0, c_a1b1) == (exp_a0b0, exp_cross, exp_cross, exp_a1b1)
            assert c_a0b0 + c_a0b1 + c_a1b0 + c_a1b1 == tot
            symdiff = c_a0b0  # since IP_3 subset L_1
            ell = abs(Fraction(symdiff, tot) - Fraction(1, 2))
            if n >= 2:
                exp_ell = Fraction((1 << (2 * n)) - (1 << (n + 1)) - 1, 1 << (2 * n + 2))
                assert ell == exp_ell and ell >= Fraction(7, 64)
                ell_dd = Fraction(abs((c_a0b1 + c_a1b0) - c_a0b0), tot)
                exp_dd = Fraction((1 << (2 * n)) - (1 << (n + 1)) - 3, 1 << (2 * n + 2))
                assert ell_dd == exp_dd and ell_dd >= Fraction(5, 64)
    print(f"[PASS] NPDA M == A_0 U B_0 on all {checked_l1} binary strings (m=0..12); exact counts & biases verified.")

    # 2. Verify M^+ matches L_1^+ on ALL binary strings of length 0..13
    checked_lp = 0
    for m in range(14):
        adv = advice_h_plus(m)
        assert len(adv) == m
        for v in range(1 << m):
            w = bits_of(v, m)
            want = spec_l1_plus(w)
            got = simulate_npda(w, adv, plus_mode=True)
            assert got == want, f"M^+ mismatch at m={m}, w={w}: got={got}, want={want}"
            checked_lp += 1
    print(f"[PASS] NPDA M^+ == L_1^+ on all {checked_lp} binary strings (m=0..13).")

    # 3. Verify closed-form bounds for all n in 2..60
    prev = Fraction(0, 1)
    prev_g = Fraction(0, 1)
    for n in range(2, 61):
        ell = Fraction((1 << (2 * n)) - (1 << (n + 1)) - 1, 1 << (2 * n + 2))
        ell_dd = Fraction((1 << (2 * n)) - (1 << (n + 1)) - 3, 1 << (2 * n + 2))
        adv_g = Fraction(((1 << n) - 1) ** 2, 1 << (2 * n + 2))
        assert ell >= Fraction(7, 64) and ell > prev and ell < Fraction(1, 4)
        assert ell_dd >= Fraction(5, 64) and ell_dd < Fraction(1, 4)
        assert adv_g >= Fraction(9, 64) and adv_g > prev_g and adv_g < Fraction(1, 4)
        prev = ell
        prev_g = adv_g
    print("[PASS] Closed-form bias lower bounds >= 7/64 (IP_3), >= 5/64 (dense-dense), >= 9/64 (G) for n=2..60.")


def test_generator_G():
    # Verify Yamakami's G lands in IP^+ subset L_1^+ on ALL seeds of length 9..13
    total_seeds = 0
    for m in range(9, 14):
        n, d = divmod(m - 1, 4)
        hits_g = 0
        imgs = set()
        for v in range(1 << m):
            w = bits_of(v, m)
            gw = yamakami_G(w)
            assert spec_ip_plus(gw), f"G(w) not in IP^+ at m={m}, w={w}, gw={gw}"
            assert spec_l1_plus(gw), f"G(w) not in L_1^+ at m={m}, w={w}, gw={gw}"
            hits_g += 1
            imgs.add(gw)
            total_seeds += 1
        pr_g = Fraction(hits_g, 1 << m)
        assert pr_g == Fraction(1, 1)
        # Uniform probability of L_1^+ on length m+1
        exp_pr_unif = Fraction(1, 1) - Fraction(((1 << n) - 1) ** 2, 1 << (2 * n + 2))
        if m <= 12:
            unif_hits = 0
            for u in range(1 << (m + 1)):
                if spec_l1_plus(bits_of(u, m + 1)):
                    unif_hits += 1
            pr_unif = Fraction(unif_hits, 1 << (m + 1))
            assert pr_unif == exp_pr_unif
        else:
            pr_unif = exp_pr_unif
        adv = abs(pr_g - pr_unif)
        assert adv == Fraction(((1 << n) - 1) ** 2, 1 << (2 * n + 2))
        assert adv >= Fraction(9, 64)
        print(f"  m={m} (n={n}, d={d}): |imgs|={len(imgs)}/{1 << m}, Pr[L_1^+(G)]=1, Pr[L_1^+(U)]={pr_unif}, adv={adv}")
    print(f"[PASS] Generator G fails L_1^+ on all {total_seeds} seeds (m=9..13).")


def test_theorem1_bounds():
    # Exhaustive check of max(l0, l1, l2) >= 1/6 and max(l''0, l''1, l''2) >= 1/7
    # over all valid nonnegative integer Venn diagrams (a=|L|, b=|L1\L|, c=|L2\L|, r=|Sigma^n \ (L1 U L2)|)
    half = Fraction(1, 2)
    sixth = Fraction(1, 6)
    seventh = Fraction(1, 7)
    checked = 0
    saw_tight_sixth = False
    saw_tight_seventh = False
    for N in range(1, 22):
        for a in range(N + 1):
            for b in range(N - a + 1):
                for c in range(N - a - b + 1):
                    # p = a/N, p1 = (a+b)/N, p2 = (a+c)/N
                    d0 = Fraction(N - a, N)
                    d1 = Fraction(b, N)
                    d2 = Fraction(c, N)
                    l0 = abs(d0 - half)
                    l1 = abs(d1 - half)
                    l2 = abs(d2 - half)
                    assert l0 + l1 + l2 >= half
                    m_l = max(l0, l1, l2)
                    assert m_l >= sixth
                    if m_l == sixth:
                        saw_tight_sixth = True

                    del0 = Fraction(2 * a - N, N)
                    del1 = Fraction(a - b, N)
                    del2 = Fraction(a - c, N)
                    assert del1 + del2 - Fraction(3, 2) * del0 >= half
                    m_dd = max(abs(del0), abs(del1), abs(del2))
                    assert m_dd >= seventh
                    if m_dd == seventh:
                        saw_tight_seventh = True
                    checked += 1
    assert saw_tight_sixth and saw_tight_seventh
    print(f"[PASS] Theorem 1 bounds verified over all {checked} Venn configurations (N=1..21); 1/6 and 1/7 tightness witnessed.")


def test_disjointification_bug():
    # Minimal abstract instance of L1531-L1536 showing A'_e x B'_e drops an element of U_e (A_e x B_e).
    # Indices ordered 0 < 1 < 2:
    #   A_0 = {xz1}, B_0 = {y0}
    #   A_1 = {xz0}, B_1 = {y1}
    #   A_2 = {xz1}, B_2 = {y1}
    # Triple (xz1, y1) belongs to A_2 x B_2, yet xz1 in A_0 (not A'_2) and y1 in B_1 (not B'_2),
    # and y1 not in B_0, xz1 not in A_1, so (xz1, y1) is in NONE of A'_e x B'_e!
    A = [{"xz1"}, {"xz0"}, {"xz1"}]
    B = [{"y0"}, {"y1"}, {"y1"}]
    orig_union = set().union(*({(xz, y) for xz in A[e] for y in B[e]} for e in range(3)))
    Ap = []
    Bp = []
    seen_A = set()
    seen_B = set()
    for e in range(3):
        Ap.append(A[e] - seen_A)
        Bp.append(B[e] - seen_B)
        seen_A |= A[e]
        seen_B |= B[e]
    new_union = set().union(*({(xz, y) for xz in Ap[e] for y in Bp[e]} for e in range(3)))
    assert ("xz1", "y1") in orig_union and ("xz1", "y1") not in new_union
    print("[PASS] Disjointification bug (L1531-L1536) witnessed: ('xz1', 'y1') dropped from union.")


def main():
    test_npda_and_ip3()
    test_generator_G()
    test_theorem1_bounds()
    test_disjointification_bug()
    print("ALL VERIFICATION SUITES PASS")


if __name__ == "__main__":
    main()
