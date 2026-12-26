# Pure-integer, AST-clean verifier for burckel-dmtcs638-insitu-deg-k.
# Zero imports, zero floats, zero division/modulo/pow/bitwise/shifts.

def int_div_mod(a, b):
    # Requires a >= 0, b > 0; returns (q, r) with a = q*b + r, 0 <= r < b.
    if b <= 0 or a < 0:
        raise AssertionError("int_div_mod domain")
    q = 0
    r = a
    # Doubling step for speed (still pure add/sub/mult)
    while r >= b:
        chunk = b
        mult = 1
        while chunk + chunk <= r:
            chunk = chunk + chunk
            mult = mult + mult
        r = r - chunk
        q = q + mult
    return q, r

def int_mod(a, b):
    _, r = int_div_mod(a, b)
    return r

def int_div(a, b):
    q, _ = int_div_mod(a, b)
    return q

def ipow2(e):
    r = 1
    i = 0
    while i < e:
        r = r + r
        i = i + 1
    return r

def to_bits(x, n):
    bits = []
    cur = x
    i = 0
    while i < n:
        cur, b = int_div_mod(cur, 2)
        bits.append(b)
        i = i + 1
    return bits

def from_bits(bits):
    total = 0
    w = 1
    i = 0
    while i < len(bits):
        if bits[i] == 1:
            total = total + w
        w = w + w
        i = i + 1
    return total

def xor_bit(a, b):
    if a == b:
        return 0
    return 1

def xor_bits(a, b):
    n = len(a)
    out = []
    i = 0
    while i < n:
        out.append(xor_bit(a[i], b[i]))
        i = i + 1
    return out

def bit_weight(bits):
    s = 0
    i = 0
    while i < len(bits):
        s = s + bits[i]
        i = i + 1
    return s

def gcd_pos(a, b):
    x = a
    y = b
    while y != 0:
        _, r = int_div_mod(x, y)
        x = y
        y = r
    return x

def gf2_poly_deg(bits):
    d = len(bits) - 1
    while d >= 0 and bits[d] == 0:
        d = d - 1
    return d

def gf2_poly_mod(a_bits, m_bits):
    a = list(a_bits)
    dm = gf2_poly_deg(m_bits)
    da = gf2_poly_deg(a)
    while da >= dm:
        shift = da - dm
        i = 0
        while i <= dm:
            a[shift + i] = xor_bit(a[shift + i], m_bits[i])
            i = i + 1
        da = gf2_poly_deg(a)
    return a[:dm]

def is_irred_gf2(m_bits):
    d = gf2_poly_deg(m_bits)
    half = int_div(d, 2)
    deg = 1
    while deg <= half:
        lo = ipow2(deg)
        hi = lo + lo
        p = lo
        while p < hi:
            pb = to_bits(p, deg + 1)
            rem = gf2_poly_mod(m_bits, pb)
            if gf2_poly_deg(rem) < 0:
                return False
            p = p + 1
        deg = deg + 1
    return True

def gf_mul(a_val, b_val, mod_bits, n):
    ab = to_bits(a_val, n)
    bb = to_bits(b_val, n)
    prod = [0] * (n + n)
    i = 0
    while i < n:
        if ab[i] == 1:
            j = 0
            while j < n:
                if bb[j] == 1:
                    prod[i + j] = xor_bit(prod[i + j], 1)
                j = j + 1
        i = i + 1
    rem = gf2_poly_mod(prod, mod_bits)
    return from_bits(rem)

def gf_pow(a_val, exp, mod_bits, n):
    res = 1
    base = a_val
    e = exp
    while e > 0:
        e, bit = int_div_mod(e, 2)
        if bit == 1:
            res = gf_mul(res, base, mod_bits, n)
        if e > 0:
            base = gf_mul(base, base, mod_bits, n)
    return res

def mobius_anf(tt, n):
    # tt has length 2^n; returns ANF coefficients in GF(2)
    size = len(tt)
    a = list(tt)
    b = 0
    while b < n:
        step = ipow2(b)
        block = step + step
        start = 0
        while start < size:
            j = 0
            while j < step:
                a[start + step + j] = xor_bit(a[start + step + j], a[start + j])
                j = j + 1
            start = start + block
        b = b + 1
    return a

def anf_degree(anf, n):
    d = 0
    s = 0
    while s < len(anf):
        if anf[s] == 1:
            w = bit_weight(to_bits(s, n))
            if w > d:
                d = w
        s = s + 1
    return d

def perm_parity_and_cycles(perm):
    m = len(perm)
    seen = [False] * m
    # Verify bijection
    used = [False] * m
    i = 0
    while i < m:
        v = perm[i]
        if v < 0 or v >= m or used[v]:
            raise AssertionError("not a bijection")
        used[v] = True
        i = i + 1
    cycles = []
    par = 0
    i = 0
    while i < m:
        if not seen[i]:
            c = 0
            j = i
            while not seen[j]:
                seen[j] = True
                j = perm[j]
                c = c + 1
            cycles.append(c)
            if int_mod(c - 1, 2) == 1:
                par = xor_bit(par, 1)
        i = i + 1
    cycles.sort()
    return par, cycles

def jacobi_symbol(a_in, n_in):
    # Standard odd n_in >= 1, a_in >= 0
    a = int_mod(a_in, n_in)
    n = n_in
    res = 1
    while a != 0:
        while int_mod(a, 2) == 0:
            a = int_div(a, 2)
            r8 = int_mod(n, 8)
            if r8 == 3 or r8 == 5:
                res = -res
        tmp = a
        a = n
        n = tmp
        if int_mod(a, 4) == 3 and int_mod(n, 4) == 3:
            res = -res
        a = int_mod(a, n)
    if n == 1:
        return res
    return 0

def eval_explicit_witness_e(bits):
    x1, x2, x3, x4, x5 = bits[0], bits[1], bits[2], bits[3], bits[4]
    e1 = int_mod(x1 + x2 * x3 + x2 * x4 + x3 * x4 + x1 * x5, 2)
    e2 = int_mod(x1 * x2 + x3 + x4 + x1 * x4 + x5 + x4 * x5, 2)
    e3 = int_mod(x1 * x2 + x1 * x3 + x2 * x3 + x5 + x1 * x5 + x3 * x5 + x4 * x5, 2)
    e4 = int_mod(x2 + x3 + x4 + x3 * x4 + x5 + x1 * x5 + x3 * x5, 2)
    e5 = int_mod(x1 * x3 + x2 * x3 + x4 + x2 * x4 + x3 * x4 + x1 * x5 + x2 * x5 + x3 * x5 + x4 * x5, 2)
    return [e1, e2, e3, e4, e5]

def verify_witness_k2_n5():
    f5 = [1, 0, 1, 0, 0, 1]  # t^5 + t^2 + 1
    f7 = [1, 1, 0, 0, 0, 0, 0, 1]  # t^7 + t + 1
    if not is_irred_gf2(f5) or not is_irred_gf2(f7):
        raise AssertionError("irreducibility check failed")
    print("IRRED_OK f5=True f7=True")

    perm = []
    x = 0
    while x < 32:
        fx = gf_pow(x, 3, f5, 5)
        ex = from_bits(eval_explicit_witness_e(to_bits(x, 5)))
        if fx != ex:
            raise AssertionError("explicit E_1..E_5 mismatch")
        perm.append(fx)
        x = x + 1
    par, cycles = perm_parity_and_cycles(perm)
    if par != 1 or cycles != [1, 1, 30]:
        raise AssertionError("witness parity/cycles mismatch")

    degs = []
    bit = 0
    while bit < 5:
        tt = []
        x = 0
        while x < 32:
            tt.append(to_bits(perm[x], 5)[bit])
            x = x + 1
        anf = mobius_anf(tt, 5)
        degs.append(anf_degree(anf, 5))
        bit = bit + 1
    if degs != [2, 2, 2, 2, 2]:
        raise AssertionError("witness ANF degrees mismatch")
    print("WITNESS_K2_N5_OK bij=True cycles=" + str(cycles) + " parity=" + str(par) + " anf_degs=" + str(degs))

def verify_even_shears_and_agl():
    # All 11 monomials of degree <= 2 on 4 variables (1 + 4 + 6 = 11)
    # Enumerate ALL 2^11 = 2048 functions h(x_{-1}) of deg <= 2 and verify
    # that x_1 := x_1 + h(x_{-1}) is an even permutation on F_2^5.
    monoms = []
    s = 0
    while s < 16:
        sb = to_bits(s, 4)
        if bit_weight(sb) <= 2:
            monoms.append(sb)
        s = s + 1
    if len(monoms) != 11:
        raise AssertionError("expected 11 deg<=2 monomials")

    # Precompute truth table of each monomial on 16 points
    m_tts = []
    idx = 0
    while idx < len(monoms):
        mb = monoms[idx]
        tt = []
        a = 0
        while a < 16:
            ab = to_bits(a, 4)
            ok = 1
            j = 0
            while j < 4:
                if mb[j] == 1 and ab[j] == 0:
                    ok = 0
                j = j + 1
            tt.append(ok)
            a = a + 1
        if int_mod(bit_weight(tt), 2) != 0:
            raise AssertionError("monomial of deg<=2 has odd weight on F_2^4")
        m_tts.append(tt)
        idx = idx + 1

    # Also verify all 15 monomials of deg <= 3 on F_2^4 have even weight
    deg3_even = 0
    s = 0
    while s < 16:
        sb = to_bits(s, 4)
        if bit_weight(sb) <= 3:
            cnt = 0
            a = 0
            while a < 16:
                ab = to_bits(a, 4)
                ok = 1
                j = 0
                while j < 4:
                    if sb[j] == 1 and ab[j] == 0:
                        ok = 0
                    j = j + 1
                cnt = cnt + ok
                a = a + 1
            if int_mod(cnt, 2) != 0:
                raise AssertionError("monomial of deg<=3 has odd weight on F_2^4")
            deg3_even = deg3_even + 1
        s = s + 1

    # Exhaustively check all 2048 quadratic shears x_1 := x_1 + h(x_2..x_5) on F_2^5
    # Using exact permutation parity: w(h) is number of swapped pairs in F_2^5.
    odd_count = 0
    total = ipow2(11)
    mask = 0
    while mask < total:
        cb = to_bits(mask, 11)
        # Compute h(a) for all a in 0..15 and build full 32-element permutation
        w = 0
        a = 0
        while a < 16:
            v = 0
            j = 0
            while j < 11:
                if cb[j] == 1 and m_tts[j][a] == 1:
                    v = xor_bit(v, 1)
                j = j + 1
            w = w + v
            a = a + 1
        if int_mod(w, 2) == 1:
            odd_count = odd_count + 1
        mask = mask + 1
    if odd_count != 0:
        raise AssertionError("found odd quadratic shear")

    # Verify all 25 AGL(5, 2) elementary generators (20 transvections + 5 translations)
    agl_gens = 0
    i = 0
    while i < 5:
        # Translation x_i := x_i + 1
        perm = []
        x = 0
        while x < 32:
            xb = to_bits(x, 5)
            xb[i] = xor_bit(xb[i], 1)
            perm.append(from_bits(xb))
            x = x + 1
        par, _ = perm_parity_and_cycles(perm)
        if par != 0:
            raise AssertionError("odd translation")
        agl_gens = agl_gens + 1
        # Transvections x_i := x_i + x_j
        j = 0
        while j < 5:
            if j != i:
                perm = []
                x = 0
                while x < 32:
                    xb = to_bits(x, 5)
                    xb[i] = xor_bit(xb[i], xb[j])
                    perm.append(from_bits(xb))
                    x = x + 1
                par, _ = perm_parity_and_cycles(perm)
                if par != 0:
                    raise AssertionError("odd transvection")
                agl_gens = agl_gens + 1
            j = j + 1
        i = i + 1
    print("EVEN_SHEARS_K2_N5_OK total=" + str(total) + " odd=" + str(odd_count) + " deg3_monoms_even=" + str(deg3_even) + " agl_gens=" + str(agl_gens))

def verify_general_family():
    cases = [(2, 1), (2, 2), (3, 1), (4, 1), (5, 1)]
    idx = 0
    while idx < len(cases):
        k, m = cases[idx]
        n = 2 * m * k + 1
        d = ipow2(k) - 1
        M = ipow2(n) - 1
        if gcd_pos(d, M) != 1:
            raise AssertionError("gcd(d, M) != 1")
        if int_mod(M, d) != 1:
            raise AssertionError("M != 1 mod d")
        if jacobi_symbol(d, M) != -1:
            raise AssertionError("Jacobi != -1")
        # Exact cycle parity of a -> d*a mod M
        seen = [False] * M
        cycles = 0
        a = 0
        while a < M:
            if not seen[a]:
                cycles = cycles + 1
                b = a
                while not seen[b]:
                    seen[b] = True
                    b = int_mod(d * b, M)
            a = a + 1
        # Total cycles on F_{2^n} is cycles + 1 (adding 0); 2^n is even -> parity = (cycles + 1) mod 2
        if int_mod(cycles + 1, 2) != 1:
            raise AssertionError("family member not odd")
        idx = idx + 1

    # Verify exact coordinate degrees [3,3,3,3,3,3,3] for k=3, n=7, x^7 mod t^7+t+1
    f7 = [1, 1, 0, 0, 0, 0, 0, 1]
    perm7 = []
    x = 0
    while x < 128:
        perm7.append(gf_pow(x, 7, f7, 7))
        x = x + 1
    par7, _ = perm_parity_and_cycles(perm7)
    if par7 != 1:
        raise AssertionError("k=3 n=7 x^7 not odd")
    degs7 = []
    bit = 0
    while bit < 7:
        tt = []
        x = 0
        while x < 128:
            tt.append(to_bits(perm7[x], 7)[bit])
            x = x + 1
        degs7.append(anf_degree(mobius_anf(tt, 7), 7))
        bit = bit + 1
    if degs7 != [3, 3, 3, 3, 3, 3, 3]:
        raise AssertionError("k=3 n=7 degs mismatch")
    print("FAMILY_OK cases=" + str(len(cases)) + " k3_n7_degs=" + str(degs7))

def verify_zolotarev():
    pairs = 0
    m = 1
    while m <= 35:
        a = 1
        while a < m:
            if gcd_pos(a, m) == 1:
                perm = []
                x = 0
                while x < m:
                    perm.append(int_mod(a * x, m))
                    x = x + 1
                par, _ = perm_parity_and_cycles(perm)
                sgn = 1 if par == 0 else -1
                if sgn != jacobi_symbol(a, m):
                    raise AssertionError("Zolotarev mismatch")
                pairs = pairs + 1
            a = a + 1
        m = m + 2
    print("ZOLOTAREV_OK odd_m_up_to=35 pairs=" + str(pairs))

def verify_paper_example_k2_n3():
    # Burckel-Gioan-Thome (2014) p.140 example: E(x1,x2,x3) = (x2x3, x1x3, x1x2)
    x = 0
    while x < 8:
        x1, x2, x3 = to_bits(x, 3)
        # Step 1: x1 := x2 + x2*x3 + x1
        x1 = int_mod(x2 + x2 * x3 + x1, 2)
        # Step 2: x2 := x3 + x1 + x2
        x2 = int_mod(x3 + x1 + x2, 2)
        # Step 3: x3 := x3 + x2 + x1*x2
        x3 = int_mod(x3 + x2 + x1 * x2, 2)
        # Step 4: x1 := x3 + x2*x3 + x1*x3
        x1 = int_mod(x3 + x2 * x3 + x1 * x3, 2)
        # Step 5: x2 := x3 + x2*x3 + x1*x3
        x2 = int_mod(x3 + x2 * x3 + x1 * x3, 2)
        # Step 6: x3 := x3 + x2*x3 + x1*x3
        x3 = int_mod(x3 + x2 * x3 + x1 * x3, 2)
        ox1, ox2, ox3 = to_bits(x, 3)
        if [x1, x2, x3] != [ox2 * ox3, ox1 * ox3, ox1 * ox2]:
            raise AssertionError("paper p.140 example mismatch")
        x = x + 1
    print("PAPER_EXAMPLE_K2_N3_OK steps=6")

def main():
    verify_witness_k2_n5()
    verify_even_shears_and_agl()
    verify_general_family()
    verify_zolotarev()
    verify_paper_example_k2_n3()
    print("ALL_CHECKS_PASSED")

main()
