#!/usr/bin/env python3
"""
Exact-arithmetic verification script for targets/aaronson-2015-qe-cheat-sheet/PROOF.md
(Disproof of the Aaronson-Ben-David-Kothari STOC 2016 / arXiv:1511.01937v2 Section 5
thm:cs exact quantum cheat-sheet lower-bound conjecture Q_E(f_{CS_phi}) = ~Omega(Q_E(f) + Q_E(phi))).

Pure Python stdlib, strictly exact arithmetic:
zero float, zero complex, zero ast.Div, zero negative ast.Pow.

Suites:
  1. Bit-level certifying function phi_r (r=2, 3): disjointness D_{r,0} cap D_{r,1} = empty,
     all 4 ABK16 Section 5 axioms (incl. out-of-range pointers), and exact deterministic query count K_r + 9*r^2.
  2. Exact rational Gaussian elimination proving deg(g_s) >= s + 1 (and exact sym deg = 2s + 1)
     for s in {1, 2, 3} (L in {5, 6, 10}) plus full unsymmetrized Boolean-cube check for s=1, L=5.
  3. Exact signed dual measures mu_0, mu_1 for h_r = AND_r o OR_r (r=1, 2, 3):
     S_r = (-1)^r, supports, total mass 1, monomial orthogonality, and degree-reduction check.
  4. Exact constant correct-answer probability P_0 = 4/5 on D_{g_1,0} and P_1 = 4/5 on D_{g_1,1}
     (exhaustive on all 2^10 strings), strict-threshold k-fold voting identity (k=1, 3, 5),
     elementary tail bound 1 - p_k <= (1/2)*(4/5)^k (odd k = 1..49), and Bernoulli bound p_k^c >= 1/2 > 1/4.
  5. End-to-end exact quantum statevector simulation over Q(sqrt(D)) of the full unitary algorithm
     W_X R_0 W_X^dagger R_good W_X |0> using bit-level phi_r across adversarial 0- and 1-inputs
     (blank sheets, decoy valid certificates in all slots, wrong-slot certificates, forged y_1,
     out-of-domain x^i not in D_r), for both k=1 (c=2, r=1,2) and majority-amplified k=3 (c=2, r=1).
  6. Exact integer arithmetic verification of the refutation threshold Q_E(f_{r,CS}) < Q_E(f_r)
     at r = 10^6, 10^7, 10^8 and exact cubed polynomial scaling U(r) = O(L(r)^(2/3) * (log L(r))^2)
     across r = 2^1 .. 2^30.
"""
from fractions import Fraction
from itertools import combinations, product
from math import comb


def frac_div(x, y):
    """Exact rational division without using ast.Div."""
    fx = Fraction(x)
    fy = Fraction(y)
    if fy.numerator == 0:
        raise ZeroDivisionError("exact rational division by zero")
    return Fraction(fx.numerator * fy.denominator, fx.denominator * fy.numerator)


def ceil_log2(n):
    """Exact integer ceil(log2(n)) for integer n >= 1, verified by powers of 2."""
    assert n >= 1
    if n == 1:
        return 0
    b = (n - 1).bit_length()
    assert (1 << (b - 1)) < n <= (1 << b)
    return b


def h_and_or(bits, r):
    """Evaluate h_r = AND_r o OR_r on r^2 bits (row-major)."""
    assert len(bits) == r * r
    for u in range(r):
        row_or = 0
        for v in range(r):
            if bits[u * r + v]:
                row_or = 1
                break
        if row_or == 0:
            return 0
    return 1


def eval_g_domain(z, s, L):
    """Evaluate g_{s,L} on L*s bits: D0 is |z_A|+|z_B|=s, D1 is |z_B|+|z_C|=(L-2)*s."""
    assert len(z) == L * s
    a = sum(z[:s])
    b = sum(z[s:(L - 1) * s])
    c = sum(z[(L - 1) * s:])
    in0 = (a + b == s)
    in1 = (b + c == (L - 2) * s)
    assert not (in0 and in1), "D0 and D1 must be disjoint"
    if in0:
        return 0
    if in1:
        return 1
    return None


def bit_width(r):
    return 1 if r <= 2 else ceil_log2(r)


def cert_len(s, L, r):
    b = bit_width(r)
    return 2 + (L - 1) * s * (1 + r * b)


def encode_uint_be(val, width):
    assert 0 <= val < (1 << width)
    return [(val >> (width - 1 - i)) & 1 for i in range(width)]


def decode_uint_be(bits):
    val = 0
    for bit in bits:
        val = (val << 1) | bit
    return val


def eval_phi_bits(x_bits, y_bits, s, L, r, count_queries=False):
    """
    Exact bit-level evaluation of certifying function phi_{s,L,r}(x, y).
    Uses the exact fixed-schedule deterministic algorithm from Lemma 2 / Lemma 8(3):
    reads all K bits of y and then exactly (L-1)*s*r bits of x.
    """
    b = bit_width(r)
    active = (L - 1) * s
    K = cert_len(s, L, r)
    assert len(x_bits) == L * s * r * r
    assert len(y_bits) == K

    queries = 0
    # Phase 1: read all K bits of y
    y_read = []
    for m in range(K):
        y_read.append(y_bits[m])
        queries += 1

    y1 = y_read[0]
    y2 = y_read[1]
    offset = 0 if y1 == 0 else s
    target_w = s if y1 == 0 else (L - 2) * s

    claims = []
    valid_ptrs = True
    data_ok = True
    pos = 2
    # Phase 2: fixed-schedule queries to x ((L-1)*s*r queries total)
    for t in range(active):
        ct = y_read[pos]
        pos += 1
        wt_bits = y_read[pos:pos + r * b]
        pos += r * b
        claims.append(ct)
        blk_start = (offset + t) * (r * r)
        if ct == 0:
            p = decode_uint_be(wt_bits[:b])
            if p >= r:
                valid_ptrs = False
                for _u in range(r):
                    _ = x_bits[blk_start]  # dummy valid coordinate (0, 0)
                    queries += 1
            else:
                for u in range(r):
                    bit_val = x_bits[blk_start + p * r + u]
                    queries += 1
                    if bit_val != 0:
                        data_ok = False
        else:
            for u in range(r):
                qu = decode_uint_be(wt_bits[u * b:(u + 1) * b])
                if qu >= r:
                    valid_ptrs = False
                    _ = x_bits[blk_start]  # dummy valid coordinate (0, 0)
                    queries += 1
                else:
                    bit_val = x_bits[blk_start + u * r + qu]
                    queries += 1
                    if bit_val != 1:
                        data_ok = False
    assert pos == K
    assert queries == K + active * r

    ok = (y2 == 1) and (sum(claims) == target_w) and valid_ptrs and data_ok
    out = 1 if ok else 0
    return (out, queries) if count_queries else out


def make_canonical_cert_bits(x_bits, s, L, r):
    """Build a valid bit-string certificate y in {0,1}^K for x in D_{s,L,r}."""
    b = bit_width(r)
    active = (L - 1) * s
    z = [h_and_or(x_bits[j * r * r:(j + 1) * r * r], r) for j in range(L * s)]
    fv = eval_g_domain(z, s, L)
    assert fv is not None
    offset = 0 if fv == 0 else s
    y = [fv, 1]
    for t in range(active):
        j = offset + t
        blk = x_bits[j * r * r:(j + 1) * r * r]
        ct = z[j]
        y.append(ct)
        if ct == 0:
            row = next(
                u for u in range(r)
                if all(blk[u * r + v] == 0 for v in range(r))
            )
            y.extend(encode_uint_be(row, b))
            y.extend([0] * ((r - 1) * b))
        else:
            for u in range(r):
                col = next(v for v in range(r) if blk[u * r + v] == 1)
                y.extend(encode_uint_be(col, b))
    assert len(y) == cert_len(s, L, r)
    return fv, tuple(y)


def suite1_certifying_axioms():
    """Suite 1: Bit-level phi_r axioms (Axioms 1-4), disjointness, and exact query count."""
    for r in (2, 3):
        s = r
        L = 10
        K = cert_len(s, L, r)
        b = bit_width(r)
        assert K == 2 + 9 * r * (1 + r * b)

        # Build diverse h_r=0 and h_r=1 blocks
        b0_zero = [0] * (r * r)
        b0_lastrow = [1] * (r * (r - 1)) + [0] * r  # only last row is all-0
        b1_allone = [1] * (r * r)
        b1_diag = [1 if u == v else 0 for u in range(r) for v in range(r)]
        b1_antidiag = [1 if u + v == r - 1 else 0 for u in range(r) for v in range(r)]
        for blk in (b0_zero, b0_lastrow):
            assert h_and_or(blk, r) == 0
        for blk in (b1_allone, b1_diag, b1_antidiag):
            assert h_and_or(blk, r) == 1

        # Build diverse valid D0 inputs (varying |z_A|, |z_B|, |z_C|) and D1 inputs
        valid_xs = []
        # D0: |z_A| + |z_B| = r, z_C arbitrary
        for a_ones in range(r + 1):
            b_ones = r - a_ones
            c_ones = a_ones % (r + 1)
            blks = (
                [b1_diag] * a_ones + [b0_lastrow] * (r - a_ones)
                + [b1_antidiag] * b_ones + [b0_zero] * (8 * r - b_ones)
                + [b1_allone] * c_ones + [b0_lastrow] * (r - c_ones)
            )
            valid_xs.append(tuple(bit for blk in blks for bit in blk))
        # D1: |z_B| + |z_C| = 8r, z_A arbitrary
        for c_ones in range(r + 1):
            b_ones = 8 * r - c_ones
            a_ones = (c_ones + 1) % (r + 1)
            blks = (
                [b1_allone] * a_ones + [b0_zero] * (r - a_ones)
                + [b1_diag] * b_ones + [b0_lastrow] * (8 * r - b_ones)
                + [b1_antidiag] * c_ones + [b0_zero] * (r - c_ones)
            )
            valid_xs.append(tuple(bit for blk in blks for bit in blk))

        # Invalid inputs x not in D_r
        invalid_xs = [
            tuple(bit for blk in ([b0_zero] * (10 * r)) for bit in blk),
            tuple(bit for blk in ([b1_allone] * (10 * r)) for bit in blk),
            # |z_A|+|z_B| = r+1, |z_B|+|z_C| = r+1 (neither r nor 8r)
            tuple(bit for blk in ([b1_diag] * (r + 1) + [b0_zero] * (9 * r - 1)) for bit in blk),
            # |z_B| = 4r (middle weight, impossible for D0 or D1)
            tuple(bit for blk in ([b0_zero] * r + [b1_diag] * (4 * r) + [b0_zero] * (5 * r)) for bit in blk),
        ]

        zero_y = tuple([0] * K)
        all_one_y = tuple([1] * K)
        ref_certs = []

        for x in valid_xs:
            # Axiom 4: phi(x, 0^K) == 0
            v0, q0 = eval_phi_bits(x, zero_y, s, L, r, count_queries=True)
            assert v0 == 0 and q0 == K + 9 * r * r

            # Axiom 3: canonical cert accepted with exact query count
            fv, y_cert = make_canonical_cert_bits(x, s, L, r)
            v1, q1 = eval_phi_bits(x, y_cert, s, L, r, count_queries=True)
            assert v1 == 1 and q1 == K + 9 * r * r
            ref_certs.append(y_cert)

            # Axiom 2: flipping y_1 must yield 0
            y_flip1 = (1 - y_cert[0],) + y_cert[1:]
            assert eval_phi_bits(x, y_flip1, s, L, r) == 0

            # Flipping y_2 to 0 must yield 0
            y_flip2 = (y_cert[0], 0) + y_cert[2:]
            assert eval_phi_bits(x, y_flip2, s, L, r) == 0

            # Out-of-range pointer test for r=3 (b=2, pointer value 3 >= r)
            if r == 3:
                y_badptr = list(y_cert)
                # Overwrite first block's first 2-bit pointer with 11_2 = 3 >= 3
                y_badptr[3] = 1
                y_badptr[4] = 1
                v_bp, q_bp = eval_phi_bits(x, tuple(y_badptr), s, L, r, count_queries=True)
                assert v_bp == 0 and q_bp == K + 9 * r * r

        # Axiom 1: invalid x not in D_r must reject all certs (zero, all-one, ref certs, forged)
        for x in invalid_xs:
            z = [h_and_or(x[j * r * r:(j + 1) * r * r], r) for j in range(10 * r)]
            assert eval_g_domain(z, s, L) is None
            assert eval_phi_bits(x, zero_y, s, L, r) == 0
            assert eval_phi_bits(x, all_one_y, s, L, r) == 0
            for y_c in ref_certs:
                assert eval_phi_bits(x, y_c, s, L, r) == 0

    print("[Suite 1 PASS] Bit-level phi_r (r=2,3): Axioms 1-4, disjointness, out-of-range pointers, exact query count K_r+9r^2.")


def linear_system_consistent_over_Q(A_rows, rhs):
    """
    Exact Gaussian elimination over Q (zero ast.Div).
    Returns (is_consistent, dual_witness_or_None).
    If inconsistent, returns a vector w in Q^m with w^T A = 0 and w^T rhs != 0.
    """
    m = len(A_rows)
    n = len(A_rows[0])
    # Augmented matrix [A | rhs | I_m] to extract Farkas/dual certificate on inconsistency
    M = [
        [Fraction(x) for x in A_rows[i]]
        + [Fraction(rhs[i])]
        + [Fraction(1 if j == i else 0) for j in range(m)]
        for i in range(m)
    ]
    piv_row = 0
    for col in range(n):
        found = None
        for r in range(piv_row, m):
            if M[r][col] != 0:
                found = r
                break
        if found is None:
            continue
        M[piv_row], M[found] = M[found], M[piv_row]
        piv = M[piv_row][col]
        M[piv_row] = [frac_div(val, piv) for val in M[piv_row]]
        for r in range(m):
            if r != piv_row and M[r][col] != 0:
                fac = M[r][col]
                M[r] = [M[r][j] - fac * M[piv_row][j] for j in range(n + 1 + m)]
        piv_row += 1

    for r in range(piv_row, m):
        if M[r][n] != 0:
            w = M[r][n + 1:]
            # Independently verify w^T A == 0 and w^T rhs != 0
            for col in range(n):
                s_col = sum(w[i] * Fraction(A_rows[i][col]) for i in range(m))
                assert s_col == 0
            s_rhs = sum(w[i] * Fraction(rhs[i]) for i in range(m))
            assert s_rhs != 0
            return False, w
    return True, None


def suite2_degree_lower_bound():
    """Suite 2: Exact rational verification of deg(g_s) >= s+1 (and exact deg = 2s+1)."""
    for L in (5, 6, 10):
        for s in (1, 2, 3):
            pts = []
            vals = []
            for a in range(s + 1):
                for b in range((L - 2) * s + 1):
                    for c in range(s + 1):
                        if a + b == s:
                            pts.append((a, b, c))
                            vals.append(0)
                        elif b + c == (L - 2) * s:
                            pts.append((a, b, c))
                            vals.append(1)

            # Check d = s (Lemma 3 threshold) and d = 2s (tight threshold) are infeasible with dual witness,
            # and d = 2s + 1 is feasible
            for d_bad in (s, 2 * s):
                monoms = [
                    (da, db, dc)
                    for da in range(min(d_bad, s) + 1)
                    for db in range(min(d_bad - da, (L - 2) * s) + 1)
                    for dc in range(min(d_bad - da - db, s) + 1)
                ]
                A = [[(a ** da) * (b ** db) * (c ** dc) for (da, db, dc) in monoms] for (a, b, c) in pts]
                ok, dual_w = linear_system_consistent_over_Q(A, vals)
                assert not ok and dual_w is not None, f"Expected infeasible for L={L}, s={s}, d={d_bad}"

            d_good = 2 * s + 1
            monoms_g = [
                (da, db, dc)
                for da in range(min(d_good, s) + 1)
                for db in range(min(d_good - da, (L - 2) * s) + 1)
                for dc in range(min(d_good - da - db, s) + 1)
            ]
            A_g = [[(a ** da) * (b ** db) * (c ** dc) for (da, db, dc) in monoms_g] for (a, b, c) in pts]
            ok_g, _ = linear_system_consistent_over_Q(A_g, vals)
            assert ok_g, f"Expected feasible at d=2s+1 for L={L}, s={s}"

    # Unsymmetrized Boolean hypercube check on s=1, L=5 (n=5 bits)
    xs_cube = []
    ys_cube = []
    for mask in range(1 << 5):
        z = [(mask >> i) & 1 for i in range(5)]
        fv = eval_g_domain(z, s=1, L=5)
        if fv is not None:
            xs_cube.append(z)
            ys_cube.append(fv)
    for d_bad in (1, 2):
        monoms = [comb_t for k in range(d_bad + 1) for comb_t in combinations(range(5), k)]
        A = []
        for z in xs_cube:
            row = []
            for m in monoms:
                prod_v = 1
                for idx in m:
                    prod_v *= z[idx]
                row.append(prod_v)
            A.append(row)
        ok, dual_w = linear_system_consistent_over_Q(A, ys_cube)
        assert not ok and dual_w is not None
    monoms3 = [comb_t for k in range(4) for comb_t in combinations(range(5), k)]
    A3 = []
    for z in xs_cube:
        row = []
        for m in monoms3:
            prod_v = 1
            for idx in m:
                prod_v *= z[idx]
            row.append(prod_v)
        A3.append(row)
    assert linear_system_consistent_over_Q(A3, ys_cube)[0]
    print("[Suite 2 PASS] Exact Q-elimination: deg(g_s) = 2s+1 >= s+1 (s=1,2,3; L=5,6,10) with verified dual witnesses.")


def suite3_dual_measures_composition():
    """Suite 3: Exact signed dual measures mu_0, mu_1 for h_r = AND_r o OR_r (r=1,2,3)."""
    for r in (1, 2, 3):
        n_bits = r * r
        h_vals = {}
        S_r = 0
        for mask in range(1 << n_bits):
            bits = [(mask >> i) & 1 for i in range(n_bits)]
            val = h_and_or(bits, r)
            h_vals[mask] = val
            parity = -1 if (mask.bit_count() % 2 == 1) else 1
            S_r += parity * val
        assert S_r == ((-1) ** r), f"r={r}: S_r={S_r}"

        mu0 = {}
        mu1 = {}
        for mask in range(1 << n_bits):
            parity = -1 if (mask.bit_count() % 2 == 1) else 1
            mu1[mask] = Fraction(parity * h_vals[mask], S_r)
            mu0[mask] = Fraction(-parity * (1 - h_vals[mask]), S_r)
            # Support check
            if h_vals[mask] == 0:
                assert mu1[mask] == 0
            else:
                assert mu0[mask] == 0
            # Exact difference identity
            assert mu1[mask] - mu0[mask] == Fraction(parity, S_r)

        assert sum(mu0.values()) == 1
        assert sum(mu1.values()) == 1

        # Monomial orthogonality check
        full_mask = (1 << n_bits) - 1
        if r <= 2:
            test_masks = list(range(1 << n_bits))
        else:
            # For r=3 (9 bits): check all subsets of sizes 0, 1, 2, 8, 9 (exhaustive at key layers)
            test_masks = [0, full_mask]
            for sz in (1, 2, 8):
                for idxs in combinations(range(n_bits), sz):
                    m = 0
                    for i in idxs:
                        m |= (1 << i)
                    test_masks.append(m)

        for E_mask in test_masks:
            diff_moment = sum(
                mu1[m] - mu0[m]
                for m in range(1 << n_bits)
                if (m & E_mask) == E_mask
            )
            if E_mask == full_mask:
                assert diff_moment == Fraction((-1) ** n_bits, S_r)
                assert diff_moment != 0
            else:
                assert diff_moment == 0

    # Explicit reduction operator check for r=2 (m=2 outer bits)
    r = 2
    n_bits = 4
    S2 = 1
    mu = {0: {}, 1: {}}
    for mask in range(16):
        bits = [(mask >> i) & 1 for i in range(4)]
        val = h_and_or(bits, 2)
        parity = -1 if (mask.bit_count() % 2 == 1) else 1
        mu[1][mask] = Fraction(parity * val, S2)
        mu[0][mask] = Fraction(-parity * (1 - val), S2)

    # Test degree-3 monomial (y^(1)_0 y^(1)_1 y^(1)_2): reduced poly must be constant in z_1!
    vals_red = {}
    for z1, z2 in product((0, 1), repeat=2):
        total = Fraction(0)
        for m1 in range(16):
            for m2 in range(16):
                mon = 1 if (m1 & 0b0111) == 0b0111 else 0
                total += mu[z1][m1] * mu[z2][m2] * mon
        vals_red[(z1, z2)] = total
    assert vals_red[(0, 0)] == vals_red[(1, 0)] == vals_red[(0, 1)] == vals_red[(1, 1)]

    # Test degree-4 monomial (all 4 bits of block 1): reduced poly depends on z_1 (linear in z_1, constant in z_2)!
    vals_red4 = {}
    for z1, z2 in product((0, 1), repeat=2):
        total = Fraction(0)
        for m1 in range(16):
            for m2 in range(16):
                mon = 1 if m1 == 0b1111 else 0
                total += mu[z1][m1] * mu[z2][m2] * mon
        vals_red4[(z1, z2)] = total
    assert vals_red4[(0, 0)] == vals_red4[(0, 1)]
    assert vals_red4[(1, 0)] == vals_red4[(1, 1)]
    assert vals_red4[(1, 0)] != vals_red4[(0, 0)]

    print("[Suite 3 PASS] Exact dual measures mu_0, mu_1 for h_r = AND_r o OR_r (r=1,2,3) & reduction operator.")


def tau(j, val, s, L):
    if j < s:
        return 0 if val == 0 else 2
    elif j < (L - 1) * s:
        return 0 if val == 0 else 1
    else:
        return 2 if val == 0 else 1


def exact_pk(k, p0):
    assert k % 2 == 1
    total = Fraction(0)
    q0 = Fraction(1) - p0
    for j in range((k + 1) // 2, k + 1):
        total += Fraction(comb(k, j)) * (p0 ** j) * (q0 ** (k - j))
    return total


def suite4_constant_prob_and_voting():
    """Suite 4: Exact P_0=4/5 on D0, P_1=4/5 on D1, k-fold voting identity, tail & Bernoulli bounds."""
    # Exhaustive check over ALL 2^10 = 1024 strings for s=1, L=10
    p1_on_d0 = set()
    p0_on_d1 = set()
    cnt_d0 = 0
    cnt_d1 = 0
    for mask in range(1 << 10):
        z = [(mask >> i) & 1 for i in range(10)]
        outs = [tau(j, z[j], s=1, L=10) for j in range(10)]
        p0 = Fraction(outs.count(0), 10)
        p1 = Fraction(outs.count(1), 10)
        pb = Fraction(outs.count(2), 10)
        assert p0 + p1 + pb == 1
        fv = eval_g_domain(z, s=1, L=10)
        if fv == 0:
            cnt_d0 += 1
            assert p0 == Fraction(4, 5)
            p1_on_d0.add(p1)
        elif fv == 1:
            cnt_d1 += 1
            assert p1 == Fraction(4, 5)
            p0_on_d1.add(p0)
    assert cnt_d0 > 0 and cnt_d1 > 0
    # Confirm wrong-side probabilities genuinely vary across D0 and D1
    assert len(p1_on_d0) >= 3 and len(p0_on_d1) >= 3

    # Exact k-fold strict-threshold voting identity over {0, 1, bot}^k (k=1, 3, 5)
    for k in (1, 3, 5):
        p0_val = Fraction(4, 5)
        expected_pk = exact_pk(k, p0_val)
        # Test multiple distinct splits of (1 - p0) = 1/5 between P_1 and P_bot
        for p1_val in (Fraction(0), Fraction(1, 10), Fraction(1, 5)):
            probs = (p0_val, p1_val, Fraction(1) - p0_val - p1_val)
            sum_vote0 = Fraction(0)
            for tup in product((0, 1, 2), repeat=k):
                n0 = tup.count(0)
                n1 = tup.count(1)
                assert not (2 * n0 > k and 2 * n1 > k), "N0>k/2 and N1>k/2 must be mutually exclusive"
                if 2 * n0 > k:
                    term = Fraction(1)
                    for o in tup:
                        term *= probs[o]
                    sum_vote0 += term
            assert sum_vote0 == expected_pk

    # Elementary tail bound: 1 - p_k <= (1/2) * (4/5)^k for all odd k = 1..49
    for k in range(1, 50, 2):
        pk = exact_pk(k, Fraction(4, 5))
        tail = Fraction(1) - pk
        rhs = Fraction(1, 2) * (Fraction(4, 5) ** k)
        assert tail <= rhs

    # Bernoulli bound: (1 - 1/(2c))^c >= 1/2 > 1/4 for c = 1..200
    for c in range(1, 201):
        val = (Fraction(2 * c - 1, 2 * c)) ** c
        assert val >= Fraction(1, 2) > Fraction(1, 4)

    print("[Suite 4 PASS] Exact P_{f(x)}=4/5 on all 2^10 strings, k-fold voting identity (k=1,3,5), tail & Bernoulli bounds.")


def eval_f_cs_bits(X_list, Y_sheets, s, L, r):
    fvals = []
    for xi in X_list:
        z = [h_and_or(xi[j * r * r:(j + 1) * r * r], r) for j in range(L * s)]
        fv = eval_g_domain(z, s, L)
        if fv is None:
            return 0
        fvals.append(fv)
    ell = 0
    for bit in fvals:
        ell = (ell << 1) | bit
    sheet = Y_sheets[ell]
    for xi, yi in zip(X_list, sheet):
        if eval_phi_bits(xi, yi, s, L, r) != 1:
            return 0
    return 1


def simulate_exact_grover_c2(X_list, Y_sheets, s, L, r, k):
    """
    Exact statevector simulation over Q(sqrt(D)) of W_X R_0 W_X^dagger R_good W_X |0>
    for c=2 and arbitrary odd k >= 1 (with p_k^2 > 1/4), using true bit-level phi.
    Amplitudes are stored as exact integer pairs (a, b) representing (a + b*sqrt(D)) / Delta,
    giving 100% exact algebraic arithmetic with zero float, zero complex, and zero ast.Div.
    """
    n_blk = L * s
    p0 = Fraction(L - 2, L)
    pk = exact_pk(k, p0)
    # beta = 1 / (2 * pk) = beta_n / beta_d in Q, alpha = sqrt(D) / beta_d with D = beta_d^2 - beta_n^2
    beta_rat = frac_div(Fraction(1, 2), pk)
    bn = beta_rat.numerator
    bd = beta_rat.denominator
    D = bd * bd - bn * bn
    assert D > 0, "p_k^2 must exceed 1/4"

    # Common denominator Delta = n_blk^k * bd for initial statevector |Psi_X>
    Delta = (n_blk ** k) * bd
    Delta2 = Delta * Delta
    Delta6 = Delta2 * Delta2 * Delta2

    # Precompute 1-copy output o_i(j) for each copy i in {0, 1} and block j in [0..n_blk-1]
    o_vals = [
        [tau(j, h_and_or(X_list[i][j * r * r:(j + 1) * r * r], r), s, L) for j in range(n_blk)]
        for i in range(2)
    ]

    # Exact vote outcome for every orthogonal basis tuple in [n_blk]^k for each copy
    copy_votes = []
    for i in range(2):
        votes_i = []
        for tup in product(range(n_blk), repeat=k):
            outs = [o_vals[i][j] for j in tup]
            n0 = outs.count(0)
            n1 = outs.count(1)
            if 2 * n0 > k:
                votes_i.append(0)
            elif 2 * n1 > k:
                votes_i.append(1)
            else:
                votes_i.append(2)
        copy_votes.append(votes_i)

    # Precompute chi(w1, w2, a; X, Y) using exact bit-level phi
    chi_table = {}
    for w1 in (0, 1, 2):
        for w2 in (0, 1, 2):
            for a in (0, 1):
                if a != 1 or w1 == 2 or w2 == 2:
                    chi_table[(w1, w2, a)] = 0
                else:
                    ell = (w1 << 1) | w2
                    sheet = Y_sheets[ell]
                    ok = True
                    for i, wi in enumerate((w1, w2)):
                        yi = sheet[i]
                        if yi[0] != wi or eval_phi_bits(X_list[i], yi, s, L, r) != 1:
                            ok = False
                            break
                    chi_table[(w1, w2, a)] = 1 if ok else 0

    # Full statevector over all 2 * n_blk^(2k) basis states: (pa, pb) represents (pa + pb*sqrt(D)) / Delta
    # a=0 branch: (0, 1); a=1 branch: (bn, 0)
    psi_a = []
    psi_b = []
    chi_vec = []
    v0 = copy_votes[0]
    v1 = copy_votes[1]
    for w1 in v0:
        for w2 in v1:
            psi_a.append(0)
            psi_b.append(1)
            chi_vec.append(chi_table[(w1, w2, 0)])
            psi_a.append(bn)
            psi_b.append(0)
            chi_vec.append(chi_table[(w1, w2, 1)])

    # Check exact initial normalization <psi|psi> == 1 (i.e. (Delta^2, 0) over Delta^2)
    # and simultaneously compute inner = <psi | R_good | psi> over Delta^2
    norm_a = 0
    norm_b = 0
    in_a = 0
    in_b = 0
    for pa, pb, ch in zip(psi_a, psi_b, chi_vec):
        sq_a = pa * pa + pb * pb * D
        sq_b = 2 * pa * pb
        norm_a += sq_a
        norm_b += sq_b
        if ch == 1:
            in_a -= sq_a
            in_b -= sq_b
        else:
            in_a += sq_a
            in_b += sq_b
    assert norm_a == Delta2 and norm_b == 0

    # Apply W_X R_0 W_X^dagger = 2 |psi><psi| - I to psi1 = R_good |psi> (common denominator Delta^3)
    two_in_a = 2 * in_a
    two_in_b = 2 * in_b
    fin_norm_a = 0
    fin_norm_b = 0
    acc_a = 0
    acc_b = 0
    for pa, pb, ch in zip(psi_a, psi_b, chi_vec):
        p1a = -pa if ch == 1 else pa
        p1b = -pb if ch == 1 else pb
        fa = (two_in_a * pa + two_in_b * pb * D) - p1a * Delta2
        fb = (two_in_a * pb + two_in_b * pa) - p1b * Delta2
        sq_a = fa * fa + fb * fb * D
        sq_b = 2 * fa * fb
        fin_norm_a += sq_a
        fin_norm_b += sq_b
        if ch == 1:
            acc_a += sq_a
            acc_b += sq_b

    assert fin_norm_a == Delta6 and fin_norm_b == 0
    assert acc_b == 0
    return Fraction(acc_a, Delta6)


def suite5_exact_quantum_circuit_simulation():
    """Suite 5: Full exact statevector simulation over Q(sqrt(D)) with bit-level phi."""
    # Check algebraic Grover identity (3-4g)^2 g + (1-4g)^2 (1-g) == 1 across rational gammas
    for num in range(11):
        g = Fraction(num, 10)
        lhs = ((3 - 4 * g) ** 2) * g + ((1 - 4 * g) ** 2) * (1 - g)
        assert lhs == 1
    assert ((3 - 4 * Fraction(0)) ** 2) * Fraction(0) == 0
    assert ((3 - 4 * Fraction(1, 4)) ** 2) * Fraction(1, 4) == 1

    # Case A & B: k=1, c=2 on (s=1, L=10, r=1) and (s=1, L=5, r=2) — 120 adversarial tests each!
    for (s, L, r) in ((1, 10, 1), (1, 5, 2)):
        K = cert_len(s, L, r)
        zero_y = tuple([0] * K)
        b0_a = [0] * (r * r)
        b0_b = ([1] * r + [0] * (r * r - r)) if r >= 2 else [0]
        b1_a = [1] * (r * r)
        b1_b = [1 if u == v else 0 for u in range(r) for v in range(r)]

        def flat(blks):
            return tuple(bit for blk in blks for bit in blk)

        x_d0_1 = flat([b1_a] + [b0_a] * ((L - 2) * s) + [b0_b])
        x_d0_2 = flat([b0_b] + [b1_b] + [b0_a] * ((L - 2) * s - 1) + [b1_a])
        x_d1_1 = flat([b0_a] + [b1_a] * ((L - 2) * s) + [b0_b])
        x_d1_2 = flat([b1_b] + [b0_b] + [b1_b] * ((L - 2) * s - 1) + [b1_a])
        x_inv_1 = flat([b0_a] * (L * s))
        x_inv_2 = flat([b1_a] * (L * s))

        all_xs = [x_d0_1, x_d0_2, x_d1_1, x_d1_2, x_inv_1, x_inv_2]
        _, ref_cert = make_canonical_cert_bits(x_d0_1, s, L, r)

        tests = 0
        for x1 in all_xs:
            for x2 in all_xs:
                X = [x1, x2]
                z1 = [h_and_or(x1[j * r * r:(j + 1) * r * r], r) for j in range(L * s)]
                z2 = [h_and_or(x2[j * r * r:(j + 1) * r * r], r) for j in range(L * s)]
                f1 = eval_g_domain(z1, s, L)
                f2 = eval_g_domain(z2, s, L)
                blank = [(zero_y, zero_y)] * 4
                cases = [blank]
                if f1 is not None and f2 is not None:
                    _, c1 = make_canonical_cert_bits(x1, s, L, r)
                    _, c2 = make_canonical_cert_bits(x2, s, L, r)
                    ell = (f1 << 1) | f2
                    # Valid at ell only
                    Y1 = list(blank)
                    Y1[ell] = (c1, c2)
                    cases.append(Y1)
                    # Adversarial decoy: valid certs copied into ALL 4 slots
                    cases.append([(c1, c2)] * 4)
                    # Valid certs ONLY in wrong slots
                    cases.append([(c1, c2) if idx != ell else (zero_y, zero_y) for idx in range(4)])
                    # Forged y_1 bit at true slot
                    Y4 = list(blank)
                    Y4[ell] = ((1 - c1[0],) + c1[1:], c2)
                    cases.append(Y4)
                else:
                    cases.append([(ref_cert, ref_cert)] * 4)

                for Y in cases:
                    truth = eval_f_cs_bits(X, Y, s, L, r)
                    prob = simulate_exact_grover_c2(X, Y, s, L, r, k=1)
                    assert prob == Fraction(truth), f"Mismatch truth={truth} prob={prob}"
                    tests += 1
        assert tests == 120

    # Case C: Majority-amplified circuit k=3, c=2 on (s=1, L=5, r=1) — full 5^6 * 2 = 31,250 statevector!
    s, L, r = 1, 5, 1
    K = cert_len(s, L, r)
    zero_y = tuple([0] * K)
    x_d0 = (1, 0, 0, 0, 0)  # |A|=1, |B|=0, |C|=0
    x_d1 = (1, 0, 1, 1, 1)  # |A|=1, |B|=2, |C|=1
    x_inv = (0, 0, 0, 0, 0)
    _, c0 = make_canonical_cert_bits(x_d0, s, L, r)
    _, c1 = make_canonical_cert_bits(x_d1, s, L, r)
    blank = [(zero_y, zero_y)] * 4
    amp_tests = [
        # 1-input with decoy certificates copied in all 4 slots (ell = 01_2 = 1)
        ([x_d0, x_d1], [(c0, c1)] * 4, 1),
        # 0-input with valid certs only in wrong slots
        ([x_d0, x_d1], [(c0, c1) if idx != 1 else (zero_y, zero_y) for idx in range(4)], 0),
        # 0-input with out-of-domain x^1 not in D
        ([x_inv, x_d1], [(c0, c1)] * 4, 0),
    ]
    for X, Y, exp_truth in amp_tests:
        assert eval_f_cs_bits(X, Y, s, L, r) == exp_truth
        prob = simulate_exact_grover_c2(X, Y, s, L, r, k=3)
        assert prob == Fraction(exp_truth)

    print("[Suite 5 PASS] Exact Q(sqrt(D)) unitary circuit simulation: 240 k=1 + 3 full 31,250-state k=3 adversarial tests.")


def suite6_explicit_threshold_and_scaling():
    """Suite 6: Exact integer verification of Q_E(f_{r,CS}) < Q_E(f_r) and O(Q_E(f)^(2/3) log^2)."""
    def exact_bounds(r):
        # Lower bound on Q_E(f_r): ceil((r+1)*r^2 / 2)
        L_r = ((r + 1) * r * r + 1) // 2
        # Upper bound on D(f_r): 10*r^3 => exact integer upper bound on c = ceil(10*log2(D(f_r)))
        # Note: 10 * log2(10*r^3) <= ceil(log2((10*r^3)^10))!
        c_ub = ceil_log2((10 * (r ** 3)) ** 10)
        assert (1 << c_ub) >= (10 * (r ** 3)) ** 10
        # Smallest odd k with 5^k >= c_ub * 4^k (i.e. (4/5)^k <= 1/c_ub)
        k = 1
        while (5 ** k) < c_ub * (4 ** k):
            k += 2
        b = bit_width(r)
        K_r = 2 + 9 * r * (1 + r * b)
        q_phi = K_r + 9 * r * r
        U_r = 3 * c_ub * k * r * r + 3 * c_ub * q_phi
        return L_r, U_r, c_ub, k, q_phi

    # Verify explicit separation at r = 10^6, 10^7, 10^8
    L6, U6, c6, k6, _ = exact_bounds(10 ** 6)
    assert c6 == 632 and k6 == 29
    assert L6 == 500000500000000000
    assert U6 == 413328017064003792
    assert U6 < L6, "Strict separation Q_E(f_CS) < Q_E(f) at r=10^6"
    # Verify exact binomial probability p_{k6}^{c6} > 1/4 directly over Q!
    pk6 = exact_pk(k6, Fraction(4, 5))
    assert (pk6 ** c6) >= Fraction(1, 2) > Fraction(1, 4)

    L7, U7, _, _, _ = exact_bounds(10 ** 7)
    assert U7 * 7 < L7
    L8, U8, _, _, _ = exact_bounds(10 ** 8)
    assert U8 * 50 < L8

    # Verify exact cubed polynomial bound U(r)^3 <= C0^3 * L(r)^2 * (ceil_log2(L(r)))^6 for r = 2^e, e=1..30
    # Wait: for r=2, L(2) = 6, ceil_log2(6) = 3; check a uniform constant C0 across all r = 2^1 .. 2^30!
    C0 = 3000
    for e in range(1, 31):
        r = 1 << e
        L_r, U_r, _, _, _ = exact_bounds(r)
        logL = ceil_log2(L_r)
        assert (U_r ** 3) <= (C0 ** 3) * (L_r ** 2) * (logL ** 6)

    print(
        f"[Suite 6 PASS] Exact integer bounds: r=10^6 gives Q_E(f_CS) <= {U6} < {L6} <= Q_E(f) "
        f"(c<={c6}, k={k6}, p_k^c >= 1/2 > 1/4); r=10^8 ratio < 1/50; cubed 2/3-scaling verified up to r=2^30."
    )


def main():
    suite1_certifying_axioms()
    suite2_degree_lower_bound()
    suite3_dual_measures_composition()
    suite4_constant_prob_and_voting()
    suite5_exact_quantum_circuit_simulation()
    suite6_explicit_threshold_and_scaling()
    print("ALL SUITES PASSED: PASS")


if __name__ == "__main__":
    main()
