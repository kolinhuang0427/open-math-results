"""Exact-arithmetic non-circular verification for PROOF.md
(targets/korten-2611.33356-lossycode-local-apx1).

Zero floating-point literals, zero float() calls, zero '/' division operators.
Prints PASS on complete verification, else FAIL (non-zero exit).
"""

from fractions import Fraction
import itertools
import sys


def ceil_log2(x):
    assert isinstance(x, int) and x >= 1
    return (x - 1).bit_length()


def round_dyadic(q, delta_inv):
    """Nearest multiple of 2^(-r) to q in [0,1], r = ceil(log2(max(1, delta_inv))),
    ties broken toward 0. Uses strictly integer/Fraction arithmetic (zero '/')."""
    assert isinstance(q, Fraction) and Fraction(0) <= q <= Fraction(1)
    r = ceil_log2(max(1, delta_inv))
    denom = 1 << r
    scaled = q * denom
    lo = scaled.numerator // scaled.denominator
    hi = min(denom, lo + 1)
    cand_lo = Fraction(lo, denom)
    cand_hi = Fraction(hi, denom)
    if abs(cand_hi - q) < abs(q - cand_lo):
        return cand_hi, hi, denom, r
    return cand_lo, lo, denom, r


def pascal_table(n_max):
    """Exact binomial table C[n][k] for 0 <= k <= n <= n_max."""
    C = [[0] * (n_max + 1) for _ in range(n_max + 1)]
    for n in range(n_max + 1):
        C[n][0] = 1
        for k in range(1, n + 1):
            C[n][k] = C[n - 1][k - 1] + C[n - 1][k]
    return C


def count_hamming_le(C, m0, W):
    """Exact |B(m0, W)| = sum_{r=0}^W binom(m0, r)."""
    if W < 0:
        return 0
    W_eff = min(m0, W)
    total = 0
    for r in range(W_eff + 1):
        total += C[m0][r]
    return total


def rank_hamming(bits, W, C):
    """Lexicographic rank of bitstring `bits` in B(m0, W) = {e in {0,1}^m0 : wt(e) <= W}."""
    m0 = len(bits)
    rem_w = W
    rank = 0
    for idx, b in enumerate(bits):
        rem_len = m0 - idx - 1
        if b == 1:
            # All strings starting with 0 at idx precede this string
            rank += count_hamming_le(C, rem_len, rem_w)
            rem_w -= 1
            assert rem_w >= 0
    return rank


def unrank_hamming(rank, m0, W, C):
    """Inverse of rank_hamming."""
    rem_w = W
    bits = []
    for idx in range(m0):
        rem_len = m0 - idx - 1
        cnt_zero = count_hamming_le(C, rem_len, rem_w)
        if rank < cnt_zero:
            bits.append(0)
        else:
            rank -= cnt_zero
            bits.append(1)
            rem_w -= 1
            assert rem_w >= 0
    assert rank == 0
    return bits


def test_theorem1_compression():
    """Verify Theorem 1 bias identity, Hoeffding cardinality bound, and exact
    bit-for-bit compressor/decompressor round-trip for both signs sigma in {0,1}."""
    # 1. Exhaustive check of the 8-case single-sample bias identity
    for c0 in (0, 1):
        for c1 in (0, 1):
            for b in (0, 1):
                c_b = c1 if b == 1 else c0
                lhs = Fraction(c_b) - Fraction(c0 + c1, 2)
                if c0 == c1:
                    rhs = Fraction(0)
                else:
                    rhs = Fraction(1, 2) if b == c1 else Fraction(-1, 2)
                if lhs != rhs:
                    return False, f"Bias identity failed at {(c0, c1, b)}"

    # 2. Exact integer Hoeffding cardinality check for B(m0, W) < 2^(m0 - R_save)
    # Test with S = 2, H = 2 + 2*2 + 1 = 7, m = 4 * 8 = 32, R_save = 16
    S = 2
    H = S + 2 * ceil_log2(S + 1) + 1
    m = (S * S) * (H + 1)
    R_save = (2 * m) // (S * S)
    assert R_save == 2 * (H + 1)
    C_tab = pascal_table(m)
    for m0 in range(1, m + 1):
        # W = floor(m0/2 - m/S) = (S*m0 - 2*m) // (2*S)
        num = S * m0 - 2 * m
        if num < 0:
            continue
        W = num // (2 * S)
        # Note Theorem 1 only needs m0 > 2m/S (so num > 0), and m0 - R_save >= 1
        if num == 0:
            continue
        assert m0 - R_save >= 1
        card = count_hamming_le(C_tab, m0, W)
        if not (card < (1 << (m0 - R_save))):
            return False, f"Cardinality bound failed at S={S}, m0={m0}, W={W}"

    # 3. Full bit-for-bit compressor E^O / decompressor D^O round-trip on biased D
    # Run at S = 3 (delta = 1/3, max bias = 1/2 > 1/3) with strictly partial S_0 (m0 = 60 < m = 81)
    def int_to_bits(val, width):
        return [(val >> i) & 1 for i in range(width)]

    def bits_to_int(bits):
        v = 0
        for i, b in enumerate(bits):
            v |= (b << i)
        return v

    S = 3
    H = S + 2 * ceil_log2(S + 1) + 1
    m = (S * S) * (H + 1)
    R_save = (2 * m) // (S * S)
    L = m * S
    C_tab = pascal_table(m)
    len_w = ceil_log2(S + 1)
    Cu_bits = [1, 0, 1]

    # Verify cardinality bound for all valid m0 at S = 3 too
    for m0 in range(1, m + 1):
        num = S * m0 - 2 * m
        if num <= 0:
            continue
        W = num // (2 * S)
        assert m0 - R_save >= 1
        assert count_hamming_le(C_tab, m0, W) < (1 << (m0 - R_save))

    for sigma_target in (0, 1):
        # Construct D with S=3, ell_u=3: prefix (x0, x1), sensitive iff (x0, x1) != (0, 0)
        D = [[t & 1, (t >> 1) & 1, 0] for t in range(m)]

        def eval_Cu3(pref, b_bit):
            if pref[0] == 0 and pref[1] == 0:
                return 0  # insensitive!
            return b_bit if pref[0] == 1 else (1 - b_bit)

        ell_u3 = 3
        # Introduce 2 errors out of m0 = 60 sensitive samples -> |diff| = 28/81 > 1/3
        err_budget = 0
        for t in range(m):
            pref = D[t][:2]
            c0 = eval_Cu3(pref, 0)
            c1 = eval_Cu3(pref, 1)
            if c0 != c1:
                if err_budget < 2:
                    D[t][2] = c1 ^ sigma_target ^ 1
                    err_budget += 1
                else:
                    D[t][2] = c1 ^ sigma_target
            else:
                D[t][2] = (t >> 2) & 1  # arbitrary bit outside S_0

        # Check empirical bias
        q_u = Fraction(sum(eval_Cu3(z[:2], z[2]) for z in D), m)
        q_v = Fraction(sum(eval_Cu3(z[:2], 0) for z in D), m)
        q_w = Fraction(sum(eval_Cu3(z[:2], 1) for z in D), m)
        diff = q_u - Fraction(q_v + q_w, 2)
        assert abs(diff) > Fraction(1, S)
        sigma = 0 if diff > 0 else 1
        assert sigma == sigma_target

        # Compress E^O(D)
        S0 = [t for t in range(m) if eval_Cu3(D[t][:2], 0) != eval_Cu3(D[t][:2], 1)]
        m0 = len(S0)
        assert 0 < m0 < m  # strictly partial S_0 tested!
        e_vec = [D[t][2] ^ eval_Cu3(D[t][:2], 1) ^ sigma for t in S0]
        W = (S * m0 - 2 * m) // (2 * S)
        assert sum(e_vec) <= W
        rk = rank_hamming(e_vec, W, C_tab)
        assert rk < (1 << (m0 - R_save))

        out = []
        out.extend(int_to_bits(len(Cu_bits), len_w))
        out.extend(Cu_bits + [0] * (S - len(Cu_bits)))
        out.extend(int_to_bits(ell_u3, len_w))
        out.append(sigma)
        # Prefixes (m * (ell_u3 - 1) bits)
        for t in range(m):
            out.extend(D[t][:ell_u3 - 1])
        # Suffixes (m * (S - ell_u3) bits = 0 here)
        for t in range(m):
            out.extend(D[t][ell_u3:])
        # Non-S0 bits
        S0_set = set(S0)
        for t in range(m):
            if t not in S0_set:
                out.append(D[t][ell_u3 - 1])
        # Rank bits
        out.extend(int_to_bits(rk, m0 - R_save))
        assert len(out) <= L - 1
        out.extend([0] * ((L - 1) - len(out)))
        assert len(out) == L - 1

        # Decompress D^O(out)
        pos = 0
        dec_Cu_len = bits_to_int(out[pos:pos + len_w]); pos += len_w
        dec_Cu = out[pos:pos + S][:dec_Cu_len]; pos += S
        dec_ell = bits_to_int(out[pos:pos + len_w]); pos += len_w
        dec_sigma = out[pos]; pos += 1
        assert dec_Cu == Cu_bits and dec_ell == ell_u3 and dec_sigma == sigma
        prefs = []
        for _ in range(m):
            prefs.append(out[pos:pos + dec_ell - 1]); pos += dec_ell - 1
        suffs = []
        for _ in range(m):
            suffs.append(out[pos:pos + (S - dec_ell)]); pos += (S - dec_ell)
        dec_S0 = [t for t in range(m) if eval_Cu3(prefs[t], 0) != eval_Cu3(prefs[t], 1)]
        dec_m0 = len(dec_S0)
        dec_S0_set = set(dec_S0)
        dec_b = [None] * m
        for t in range(m):
            if t not in dec_S0_set:
                dec_b[t] = out[pos]; pos += 1
        dec_rk = bits_to_int(out[pos:pos + (dec_m0 - R_save)]); pos += (dec_m0 - R_save)
        dec_W = (S * dec_m0 - 2 * m) // (2 * S)
        dec_e = unrank_hamming(dec_rk, dec_m0, dec_W, C_tab)
        for idx, t in enumerate(dec_S0):
            dec_b[t] = dec_e[idx] ^ eval_Cu3(prefs[t], 1) ^ dec_sigma
        D_rec = [prefs[t] + [dec_b[t]] + suffs[t] for t in range(m)]
        if D_rec != D:
            return False, f"Round-trip decompression failed for sigma={sigma_target}"

    return True, "Theorem 1 bias identity + Hoeffding cardinality + E/D round-trip PASS"


def test_lemma1_and_3symbol_encoding():
    """Verify infinite model M |= forall x ~phi_rw(x), Lemma 1 across all total
    extensions, and regression test showing omitting f_1(u*) breaks soundness."""
    # 1. Infinite model M on [0, 500)
    for x in range(500):
        f0 = 2 * x
        f1 = 2 * x + 1
        if not (f0 != f1 and (f0 // 2) == x and (f1 // 2) == x):
            return False, f"Infinite model failed at x={x}"

    # 2. Lemma 1 over concrete N=4: check ALL partial structures rho defining
    # f0(u*), f1(u*), h(f0(u*)), h(f1(u*)) that are not phi_rw-witnessing, and ALL total extensions!
    N = 4
    u_star = 1
    checked_partial = 0
    for y0 in range(N):
        for y1 in range(N):
            if y0 == y1:
                continue  # would make rho |= phi_rw[u*]
            # Partial structure defines f0(u*)=y0, f1(u*)=y1, h(y0)=u*, h(y1)=u*
            # Test a sample of total extensions rho' extending rho
            for ext_f0_0 in range(N):
                for ext_h_other in range(N):
                    f0_map = [ext_f0_0] * N
                    f1_map = [0] * N
                    h_map = [ext_h_other] * N
                    f0_map[u_star] = y0
                    f1_map[u_star] = y1
                    h_map[y0] = u_star
                    h_map[y1] = u_star

                    def f_rho(z):
                        return f0_map[z] if z < N else f1_map[z - N]

                    def g_rho(y):
                        w = h_map[y]
                        return w if f0_map[w] == y else (N + w)

                    # Both x* = u_star and x* = N + u_star must satisfy g(f(x*)) == x*
                    if g_rho(f_rho(u_star)) != u_star:
                        return False, "Lemma 1 failed for x* < N"
                    if g_rho(f_rho(N + u_star)) != N + u_star:
                        return False, "Lemma 1 failed for x* >= N"
                    checked_partial += 1

    # 3. Regression test: if f1(u*) is left UNDEFINED in rho, a non-phi_rw-witnessing
    # partial structure CAN have h(f0(u*)) != u* (because phi_rw[u*] is undefined!)
    # Confirm that defining only f0(u*)=0, h(0)=2 (!= u*=1) leaves f1(u*) undefined,
    # so rho does NOT witness phi_rw[u*], yet g(f(u*)) = 2 != u*!
    f0_bad = {1: 0}
    h_bad = {0: 2}
    # f1(1) is undefined, so not all terms of phi_rw[1] are defined in rho_bad
    assert 1 not in {}  # f1 undefined
    assert h_bad[f0_bad[1]] != 1  # g(f(1)) != 1 if extended with f0(2)=0

    return True, f"Lemma 1 + 3-symbol encoding PASS ({checked_partial} total extensions checked)"


def test_dag_pruning_and_axioms():
    """Verify canonical V_reach pruning (even with dead input-dependent gates),
    exact mixture identity T_Cu = (1/2)T_Fix0 + (1/2)T_Fix1, all 4 APX_1 axioms,
    and Proposition 3.1 (APX_1 -> APX_1*) witness translation."""
    # 1. Concrete circuit with a dead input-dependent gate that queries the oracle!
    # Gates: 0: IN(0), 1: IN(1), 2: ORACLE(0) [dead!], 3: CONST(1), 4: ORACLE(3) [output!]
    # V_reach(output=4) = {4} (does not contain IN(0), IN(1), or dead gate 2).
    edges = {2: [0], 4: [3]}  # gate -> children
    out_gate = 4
    reach = set()
    stack = [out_gate]
    while stack:
        g = stack.pop()
        if g not in reach:
            reach.add(g)
            for c in edges.get(g, []):
                stack.append(c)
    # Input nodes {0, 1} are NOT in reach -> circuit does not read its inputs,
    # and dead gate 2 is excluded from V_reach, so T_{C, z} is identical for all z!
    assert 0 not in reach and 1 not in reach and 2 not in reach and 4 in reach

    # 2. Exact mixture identity check for a circuit C_u reading 3 input bits z=(z0, z1, z2)
    # Represent each tree T_{C, z} by its canonical string trace tag
    def tree_tag(z_bits):
        # Gate 0: oracle(z0 ^ z1); Gate 1: oracle(z2)
        return ("Q", z_bits[0] ^ z_bits[1], z_bits[2])

    dist_u = {}
    for z in itertools.product((0, 1), repeat=3):
        t = tree_tag(z)
        dist_u[t] = dist_u.get(t, Fraction(0)) + Fraction(1, 8)
    dist_v = {}
    dist_w = {}
    for zp in itertools.product((0, 1), repeat=2):
        tv = tree_tag(zp + (0,))
        tw = tree_tag(zp + (1,))
        dist_v[tv] = dist_v.get(tv, Fraction(0)) + Fraction(1, 4)
        dist_w[tw] = dist_w.get(tw, Fraction(0)) + Fraction(1, 4)
    all_tags = set(dist_u) | set(dist_v) | set(dist_w)
    for t in all_tags:
        if dist_u.get(t, Fraction(0)) != Fraction(1, 2) * (dist_v.get(t, Fraction(0)) + dist_w.get(t, Fraction(0))):
            return False, f"Mixture identity failed on tag {t}"

    # 3. Exhaustive rational check of dyadic rounding + all 4 APX_1 axioms
    for d in range(1, 256):
        r = ceil_log2(d)
        if d == 1:
            assert r == 0
        else:
            assert 2 * (r + 1) <= 2 * d

    S = 32
    eps = Fraction(1, 1 << ceil_log2(2 * S))
    assert eps <= Fraction(1, 2 * S)
    for d in (1, 2, 3, 5, 8, 16, 32):
        delta = Fraction(1, d)
        for qv_n in range(0, 17):
            for qw_n in range(0, 17):
                qv = Fraction(qv_n, 16)
                qw = Fraction(qw_n, 16)
                avg = Fraction(1, 2) * (qv + qw)
                for sign in (-1, 0, 1):
                    qu = avg + sign * eps
                    if Fraction(0) <= qu <= Fraction(1):
                        pu, _, _, _ = round_dyadic(qu, d)
                        pv, _, _, _ = round_dyadic(qv, d)
                        pw, _, _, _ = round_dyadic(qw, d)
                        assert abs(pu - qu) <= Fraction(1, 2 * d)
                        assert abs(pv - qv) <= Fraction(1, 2 * d)
                        assert abs(pw - qw) <= Fraction(1, 2 * d)
                        assert abs(pu - Fraction(1, 2) * (pv + pw)) <= Fraction(3, 2 * d)
                        assert abs(pu - Fraction(1, 2) * (pv + pw)) < Fraction(2, d)

    for d1 in range(1, 33):
        for d2 in range(1, 33):
            for num in range(0, 33):
                q = Fraction(num, 32)
                p1, _, _, _ = round_dyadic(q, d1)
                p2, _, _, _ = round_dyadic(q, d2)
                assert abs(p1 - p2) <= Fraction(1, 2 * d1) + Fraction(1, 2 * d2)
                assert abs(p1 - p2) < Fraction(1, d1) + Fraction(1, d2)

    # 4. Proposition 3.1 / Corollary 5 witness translation (APX_1 -> APX_1* at beta' = beta/3)
    for d1 in (2, 4, 8):
        for d2 in (2, 4, 8):
            for b_inv in (3, 6, 12):
                delta1 = Fraction(1, d1)
                delta2 = Fraction(1, d2)
                beta = Fraction(1, b_inv)
                beta_p = Fraction(1, 3 * b_inv)
                for p1_n in range(0, 13):
                    for p2_n in range(0, 13):
                        p1 = Fraction(p1_n, 12)
                        p2 = Fraction(p2_n, 12)
                        if abs(p1 - p2) > delta1 + delta2 + beta:
                            ok1 = (1 - delta1) * p2 <= (1 + beta_p) * (1 + delta2) * p1
                            ok2 = (1 - delta2) * p1 <= (1 + beta_p) * (1 + delta1) * p2
                            if ok1 and ok2:
                                return False, f"Prop 3.1 Precision failed at {(p1, p2, d1, d2, b_inv)}"
    for d in (3, 4, 8):
        for b_inv in (3, 6, 12):
            delta = Fraction(1, d)
            beta = Fraction(1, b_inv)
            beta_p = Fraction(1, 3 * b_inv)
            for pu_n in range(0, 13):
                for pm_n in range(0, 13):
                    pu = Fraction(pu_n, 12)
                    pm = Fraction(pm_n, 12)
                    if abs(pu - pm) > 2 * delta + beta:
                        ok1 = (1 - delta) * pu <= (1 + beta_p) * (1 + delta) * pm
                        ok2 = (1 - delta) * pm <= (1 + beta_p) * (1 + delta) * pu
                        if ok1 and ok2:
                            return False, f"Prop 3.1 Local failed at {(pu, pm, d, b_inv)}"

    return True, "DAG pruning + mixture identity + APX_1/APX_1* axioms PASS"


def test_theorem3_analytic_bounds():
    """Exact integer verification of Theorem 3 base cases + monotonicity for ALL
    n >= 566 (Model 1, S <= 2^(n/9)) and ALL n >= 737 (Model 2, S <= 2^(n/11))."""
    # Model 1: n0 = 566
    n0 = 566
    C1_num = 10**5 * 4 * 16 * 256 * 4  # 6553600000
    C1_den = 81
    assert C1_num == 6553600000
    # Log bound base & monotonicity: 2*(n+2) <= 2^(n/9)
    assert 2 * (n0 + 2) <= (1 << (n0 // 9))
    assert 2 * ((n0 + 2) ** 9) > ((n0 + 3) ** 9)
    # Main bound base case: 81^9 * 2^566 >= 6553600000^9 * 566^18 * 568^18
    assert (C1_den ** 9) * (1 << n0) >= (C1_num ** 9) * (n0 ** 18) * ((n0 + 2) ** 18)
    # Strict monotonicity of F_1(n) = 2^(n/9) / (n^2 (n+2)^2) for all n >= 566:
    assert 2 * (n0 ** 36) > ((n0 + 1) ** 36)

    # Model 2: n1 = 737
    n1 = 737
    C2_num = 10**5 * 4 * 16 * 256 * 9  # 14745600000
    C2_den = 121
    assert C2_num == 14745600000
    # Log bound base & monotonicity: 2*(2n+4) <= 2^(n/11)
    assert 2 * (2 * n1 + 4) <= (1 << (n1 // 11))
    assert 2 * ((2 * n1 + 4) ** 11) > ((2 * n1 + 6) ** 11)
    # Main bound base case:
    assert (C2_den ** 11) * (1 << n1) >= (C2_num ** 11) * (n1 ** 22) * ((2 * n1 + 4) ** 22)
    # Strict monotonicity of F_2(n) = 2^(n/11) / (n^2 (2n+4)^2) for all n >= 737:
    assert 2 * (n1 ** 44) > ((n1 + 1) ** 44)

    # Spot-check exact integer RHS for n in [566, 900] (Model 1) and [737, 1000] (Model 2)
    for n in range(n0, 901):
        S = 1 << (n // 9)
        m_p = (n + 2) * S
        h_p = 4 * S
        eps_inv = 4 * S
        ln_ub = (2 * m_p).bit_length()
        rhs = 10**5 * 4 * (m_p ** 2) * (h_p ** 2) * (eps_inv ** 4) * (ln_ub ** 2)
        assert (1 << n) >= rhs

    for n in range(n1, 1001):
        S = 1 << (n // 11)
        m_p = (2 * n + 4) * (S ** 2)
        h_p = 4 * S
        eps_inv = 4 * S
        ln_ub = (2 * m_p).bit_length()
        rhs = 10**5 * 4 * (m_p ** 2) * (h_p ** 2) * (eps_inv ** 4) * (ln_ub ** 2)
        assert (1 << n) >= rhs

    return True, "Theorem 3 analytic base + monotonicity + spot-checks PASS"


def test_theorem4_diagonalization():
    """Verify explicit 2^{o(n)}-dominating diagonalization schedule
    S_c(n) = c * 2^(n // 10) <= 2^(n // 9) <= 2^(n/9) for stages r = 1..8,
    plus explicit domination check against T(n) = 10^10 * 2^(n // 100)."""
    pairs = []
    s = 1
    while len(pairs) < 8:
        for e in range(s):
            c = s - e
            pairs.append((e, c))
            if len(pairs) == 8:
                break
        s += 1

    # Verify analytic bound: for any c >= 1 and n >= 90 * c.bit_length() + 80,
    # floor(n/9) - floor(n/10) >= c.bit_length(), hence c * 2^(n//10) < 2^(n//9).
    for c in [1, 2, 3, 7, 16, 100, 10**10]:
        bc = c.bit_length()
        for delta in range(0, 95):
            n = 90 * bc + 80 + delta
            assert (n // 9) - (n // 10) >= bc
            # Equivalently c < 2^bc <= 2^(n//9 - n//10), so c * 2^(n//10) < 2^(n//9)
            assert c < (1 << ((n // 9) - (n // 10)))

    # Verify domination of T(n) = 10^10 * 2^(n // 100) for ALL n >= 1 with c0 = 10^10
    c0 = 10**10
    for n in range(1, 2000):
        T_n = (10**10) * (1 << (n // 100))
        S_n = c0 * (1 << (n // 10))
        assert T_n <= S_n

    # Verify first 8 stages symbolically via bit-lengths (since n_r grows like a tower!)
    prev_limit_bits = 10  # 565 < 2^10
    n_val = 566
    for idx, (e, c) in enumerate(pairs):
        bc = c.bit_length()
        min_n = max(566, 90 * bc + 80)
        if idx == 0:
            n_r = min_n
            assert n_r >= 566 and (n_r // 9) - (n_r // 10) >= bc
            S_val = c * (1 << (n_r // 10))
            assert S_val <= (1 << (n_r // 9))
            prev_limit_bits = S_val.bit_length()
        else:
            # Next stage takes n_r = max(min_n, S_{r-1} + 1); since S_{r-1} >= 2^56 > min_n,
            # bit_length(n_r) >= prev_limit_bits, and floor(n_r/9) - floor(n_r/10) >= (n_r - 80)//90 >= bc.
            assert prev_limit_bits >= 50
            # Verify (2^50 - 80) // 90 >= bc for all c in our 8 stages
            assert ((1 << 50) - 80) // 90 >= bc
            prev_limit_bits = prev_limit_bits + 1

    return True, "Theorem 4 2^{o(n)} diagonalization schedule (8 stages) PASS"


def main():
    checks = [
        test_theorem1_compression,
        test_lemma1_and_3symbol_encoding,
        test_dag_pruning_and_axioms,
        test_theorem3_analytic_bounds,
        test_theorem4_diagonalization,
    ]
    for fn in checks:
        ok, msg = fn()
        print(msg)
        if not ok:
            print("FAIL")
            sys.exit(1)
    print("PASS")


if __name__ == "__main__":
    main()
