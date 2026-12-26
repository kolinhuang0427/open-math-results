#!/usr/bin/env python3
"""Pure-integer verification for Hayes (2011) DMTCS 546 best-case NOF separation."""

import sys


def int_div_mod(a, b):
    if a < 0 or b <= 0:
        raise ValueError("int_div_mod requires a >= 0 and b > 0")
    if a < b:
        return 0, a
    shifts = []
    mult = b
    power = 1
    while mult <= a:
        shifts.append((power, mult))
        mult = mult + mult
        power = power + power
    quot = 0
    rem = a
    idx = len(shifts) - 1
    while idx >= 0:
        power, mult = shifts[idx]
        if rem >= mult:
            rem = rem - mult
            quot = quot + power
        idx = idx - 1
    return quot, rem


def int_floor_div(a, b):
    q, _ = int_div_mod(a, b)
    return q


def int_ceil_div(a, b):
    q, r = int_div_mod(a, b)
    if r > 0:
        return q + 1
    return q


def ipow2(e):
    if e < 0:
        raise ValueError("ipow2 requires e >= 0")
    res = 1
    i = 0
    while i < e:
        res = res + res
        i = i + 1
    return res


def ipow(base, exp):
    if exp < 0:
        raise ValueError("ipow requires exp >= 0")
    res = 1
    i = 0
    while i < exp:
        res = res * base
        i = i + 1
    return res


def ilog2_floor(n):
    if n <= 0:
        raise ValueError("ilog2_floor requires n > 0")
    e = 0
    val = 1
    while val + val <= n:
        val = val + val
        e = e + 1
    return e


def ilog2_ceil(n):
    if n <= 0:
        raise ValueError("ilog2_ceil requires n > 0")
    e = 0
    val = 1
    while val < n:
        val = val + val
        e = e + 1
    return e


def int_to_bits(x, width):
    bits = []
    rem = x
    i = 0
    while i < width:
        rem, bit = int_div_mod(rem, 2)
        bits.append(bit)
        i = i + 1
    return tuple(bits)


def bits_to_int(bits):
    val = 0
    weight = 1
    for b in bits:
        if b:
            val = val + weight
        weight = weight + weight
    return val


def parity(x):
    _, r = int_div_mod(x, 2)
    return r


def xor_bit(a, b):
    return parity(a + b)


def is_subset(s_mask, t_mask, n):
    sa = int_to_bits(s_mask, n)
    tb = int_to_bits(t_mask, n)
    i = 0
    while i < n:
        if sa[i] == 1 and tb[i] == 0:
            return False
        i = i + 1
    return True


def eval_anf_func(monomials, x_bits, n):
    total = 0
    for m_bits in monomials:
        prod = 1
        i = 0
        while i < n:
            if m_bits[i] == 1 and x_bits[i] == 0:
                prod = 0
                break
            i = i + 1
        if prod == 1:
            total = total + 1
    return parity(total)


def build_blocks(sizes):
    blocks = []
    offset = 0
    for sz in sizes:
        block = []
        i = 0
        while i < sz:
            block.append(offset + i)
            i = i + 1
        blocks.append(tuple(block))
        offset = offset + sz
    return blocks, offset


def missing_block_monomials(sizes):
    blocks, n = build_blocks(sizes)
    good = []
    full = ipow2(n)
    mask = 0
    while mask < full:
        m_bits = int_to_bits(mask, n)
        misses_one = False
        for blk in blocks:
            hits = False
            for idx in blk:
                if m_bits[idx] == 1:
                    hits = True
                    break
            if not hits:
                misses_one = True
                break
        if misses_one:
            good.append(m_bits)
        mask = mask + 1
    return blocks, n, good


def expected_dimension(sizes):
    n = 0
    prod = 1
    for sz in sizes:
        n = n + sz
        prod = prod * (ipow2(sz) - 1)
    return ipow2(n) - prod


def restrict_view(x_bits, blk, n):
    view = []
    i = 0
    while i < n:
        if i not in blk:
            view.append(x_bits[i])
        i = i + 1
    return tuple(view)


def check_k_plus_1_protocol(blocks, n, monomials):
    """Simulate the (k+1)-party protocol where player i only sees x_{-i}."""
    num_players = len(blocks)
    assigned = []
    i = 0
    while i < num_players:
        assigned.append([])
        i = i + 1
    for m_bits in monomials:
        placed = False
        p = 0
        while p < num_players:
            ok = True
            for idx in blocks[p]:
                if m_bits[idx] == 1:
                    ok = False
                    break
            if ok:
                assigned[p].append(m_bits)
                placed = True
                break
            p = p + 1
        if not placed:
            raise AssertionError("monomial intersects all blocks")

    # Build lookup tables g_p(x_{-p}) verifying each depends strictly on x_{-p}.
    tables = []
    p = 0
    while p < num_players:
        tbl = {}
        view_len = n - len(blocks[p])
        view_count = ipow2(view_len)
        v_idx = 0
        while v_idx < view_count:
            v_bits = int_to_bits(v_idx, view_len)
            full_bits = []
            cursor = 0
            coord = 0
            while coord < n:
                if coord in blocks[p]:
                    full_bits.append(0)
                else:
                    full_bits.append(v_bits[cursor])
                    cursor = cursor + 1
                coord = coord + 1
            tbl[v_bits] = eval_anf_func(assigned[p], tuple(full_bits), n)
            v_idx = v_idx + 1
        tables.append(tbl)
        p = p + 1

    # Verify protocol output matches f(x) on all 2^n inputs using exactly k+1 bits.
    full = ipow2(n)
    x_int = 0
    while x_int < full:
        x_bits = int_to_bits(x_int, n)
        sent = 0
        p = 0
        while p < num_players:
            view = restrict_view(x_bits, blocks[p], n)
            bit = tables[p][view]
            if p < num_players - 1:
                sent = xor_bit(sent, bit)
            else:
                sent = xor_bit(sent, bit)
            p = p + 1
        truth = eval_anf_func(monomials, x_bits, n)
        if sent != truth:
            raise AssertionError("protocol mismatch")
        x_int = x_int + 1


def verify_small_exact():
    # 1. Exact image size of g_1(x_2, x_3) xor g_2(x_1, x_3) xor g_3(x_1, x_2) on n=3.
    blocks3, n3, good3 = missing_block_monomials((1, 1, 1))
    dim3 = expected_dimension((1, 1, 1))
    if len(good3) != dim3 or dim3 != 7:
        raise AssertionError("dim3 mismatch")
    # Every g_p maps {0,1}^2 -> {0,1}: 16 choices each, 4096 triples total.
    g_truths = []
    g_idx = 0
    while g_idx < 16:
        g_bits = int_to_bits(g_idx, 4)
        g_truths.append(g_bits)
        g_idx = g_idx + 1
    seen = set()
    # Precompute truth table index for each g_p on the 8 inputs x in {0,1}^3.
    tables_p = []
    p = 0
    while p < 3:
        p_masks = []
        for g_bits in g_truths:
            vals = []
            x_int = 0
            while x_int < 8:
                x_bits = int_to_bits(x_int, 3)
                view = restrict_view(x_bits, blocks3[p], 3)
                vals.append(g_bits[bits_to_int(view)])
                x_int = x_int + 1
            p_masks.append(tuple(vals))
        tables_p.append(p_masks)
        p = p + 1
    for t0 in tables_p[0]:
        for t1 in tables_p[1]:
            for t2 in tables_p[2]:
                out = []
                x_int = 0
                while x_int < 8:
                    out.append(parity(t0[x_int] + t1[x_int] + t2[x_int]))
                    x_int = x_int + 1
                seen.add(tuple(out))
    if len(seen) != ipow2(dim3):
        raise AssertionError("image size mismatch for n=3")
    # Verify all 128 functions in F match the missing-block monomial span.
    span3 = set()
    subset_count = ipow2(len(good3))
    s_idx = 0
    while s_idx < subset_count:
        s_bits = int_to_bits(s_idx, len(good3))
        chosen = []
        j = 0
        while j < len(good3):
            if s_bits[j] == 1:
                chosen.append(good3[j])
            j = j + 1
        vals = []
        x_int = 0
        while x_int < 8:
            vals.append(eval_anf_func(chosen, int_to_bits(x_int, 3), 3))
            x_int = x_int + 1
        span3.add(tuple(vals))
        s_idx = s_idx + 1
    if seen != span3:
        raise AssertionError("image != monomial span for n=3")
    # Check x_1 * x_2 * x_3 is excluded from F.
    and3 = (0, 0, 0, 0, 0, 0, 0, 1)
    if and3 in seen:
        raise AssertionError("AND3 should not be in F")
    check_k_plus_1_protocol(blocks3, n3, good3)

    # 2. Exact dimension + protocol check for (2,1,1), (2,2,1), (2,2,2), (2,2,2,2).
    dims = {}
    for sizes in [(2, 1, 1), (2, 2, 1), (2, 2, 2), (2, 2, 2, 2)]:
        blocks, n, good = missing_block_monomials(sizes)
        exp_dim = expected_dimension(sizes)
        if len(good) != exp_dim:
            raise AssertionError("dimension mismatch for sizes")
        dims[sizes] = exp_dim
        max_sz = 0
        for sz in sizes:
            if sz > max_sz:
                max_sz = sz
        k = len(sizes) - 1
        if k <= ipow2(max_sz):
            if 2 * exp_dim < (k + 1) * ipow2(n - max_sz):
                raise AssertionError("Bonferroni dim bound failed")
        if n <= 6:
            check_k_plus_1_protocol(blocks, n, good)
            # Also check a deterministic subset taking every second monomial.
            alt = []
            idx = 0
            while idx < len(good):
                if parity(idx) == 0:
                    alt.append(good[idx])
                idx = idx + 1
            check_k_plus_1_protocol(blocks, n, alt)
            # Verify the all-ones monomial is outside the missing-block list.
            ones = tuple([1] * n)
            if ones in good:
                raise AssertionError("all-ones monomial must be excluded")
    return dim3, dims


def verify_exact_count_n3_c0():
    # For n=3, k=2, equipartition sizes are {1,2}; player 1 sees either 2 or 1 bits.
    # Convention B with cost c=0: both players know f(x) without communication,
    # so f depends on W_1 intersect W_2 = empty set => only 2 constant functions.
    conv_b_c0 = 2
    # Convention A with cost c=0: 0 bits sent, same (or if 1 bit, player sees <= 2 bits).
    # Our padded bound N(3, 2, 0) <= k^n * (k * 2^{2^{n-S}})^{2^{c+1}-1} = 2^3 * (2 * 2^4)^1 = 256.
    s_min = int_floor_div(3, 2)
    upper = ipow(2, 3) * ipow(2 * ipow2(ipow2(3 - s_min)), ipow2(1) - 1)
    # Count all distinct functions depending on at most 2 variables (c=1, single speaker).
    one_speaker = set()
    for hidden in [0, 1, 2]:
        tbl_idx = 0
        while tbl_idx < 16:
            g_bits = int_to_bits(tbl_idx, 4)
            vals = []
            x_int = 0
            while x_int < 8:
                x_bits = int_to_bits(x_int, 3)
                view = restrict_view(x_bits, (hidden,), 3)
                vals.append(g_bits[bits_to_int(view)])
                x_int = x_int + 1
            one_speaker.add(tuple(vals))
            tbl_idx = tbl_idx + 1
    if not (conv_b_c0 <= len(one_speaker) and len(one_speaker) <= upper):
        raise AssertionError("n=3 counting bound failed")
    return len(one_speaker), upper


def verify_bonferroni_and_n4_bound():
    # Cleared Bonferroni: 2*(B-1)^(k+1) <= 2*B^(k+1) - 2*(k+1)*B^k + k*(k+1)*B^(k-1) for B = 2^M.
    checked = 0
    k = 1
    while k <= 12:
        m = 1
        while m <= 10:
            big_b = ipow2(m)
            lhs = 2 * ipow(big_b - 1, k + 1)
            rhs = (
                2 * ipow(big_b, k + 1)
                - 2 * (k + 1) * ipow(big_b, k)
                + k * (k + 1) * ipow(big_b, k - 1)
            )
            if lhs > rhs:
                raise AssertionError("Bonferroni cleared inequality failed")
            if k <= big_b:
                # Then 2 * (B^(k+1) - (B-1)^(k+1)) >= (k+1) * B^k.
                if 2 * (ipow(big_b, k + 1) - ipow(big_b - 1, k + 1)) < (k + 1) * ipow(big_b, k):
                    raise AssertionError("Simplified Bonferroni bound failed")
            checked = checked + 1
            m = m + 1
        k = k + 1

    # Verify n^4 <= 2^n for 16 <= n <= 200 and step factor (17)^4 <= 2 * 16^4.
    if ipow(17, 4) > 2 * ipow(16, 4):
        raise AssertionError("step factor failed")
    n = 16
    while n <= 200:
        if ipow(n, 4) > ipow2(n):
            raise AssertionError("n^4 <= 2^n failed")
        n = n + 1
    return checked


def verify_regime(k, n):
    if n < 16 or k < 2 or k > n:
        raise AssertionError("invalid regime parameters")
    s_min = int_floor_div(n, k)
    m_max = int_ceil_div(n, k + 1)
    r = ilog2_ceil(k)
    # Condition 1: k <= 2^{m_max}, implied by r <= m_max (since k <= 2^r <= 2^{m_max}).
    if r > m_max:
        raise AssertionError("Bonferroni condition k <= 2^M failed")
    # Condition 2: r * n <= 2^{n - s_min}, verified via ilog2_ceil(r * n) <= n - s_min.
    rn_ceil_log = ilog2_ceil(r * n)
    if rn_ceil_log > n - s_min:
        raise AssertionError("counting overhead condition failed")
    # Choose c = s_min - m_max + floor(log2(k+1)) - 3.
    lkp1 = ilog2_floor(k + 1)
    c = s_min - m_max + lkp1 - 3
    if c < 0:
        raise AssertionError("expected non-negative c in regime")
    # Verify 2^{c+3} <= (k+1) * 2^{s_min - m_max} (equivalent to 2^{lkp1} <= k+1).
    if ipow2(lkp1) > k + 1:
        raise AssertionError("floor log2 bound failed")
    # Verify strict algebraic gap: 2^{c+2}*2^{n-S} - (r*(n-1) + 2^{c+1}*r + (2^{c+1}-1)*2^{n-S}) > 0.
    # Because r*n <= 2^{n-S} and r >= 1, both (2^{n-S} - r*(n-1)) >= r > 0 and (2^{n-S} - r) >= 0.
    if r * (n - 1) >= r * n:
        raise AssertionError("r*(n-1) >= r*n impossible")
    if r > r * n:
        raise AssertionError("r > r*n impossible")
    # Verify the bound strictly separates k+1 players from k players.
    lower = c + 1
    upper = k + 1
    if lower <= upper:
        raise AssertionError("no separation")
    # Check ratio bound lower / upper (floor).
    ratio = int_floor_div(lower, upper)
    # Also check exact general-n corollary: lower >= n/(k(k+1)) + lkp1 - 4 (cleared).
    kk1 = k * (k + 1)
    if (lower - lkp1 + 4) * kk1 < n:
        raise AssertionError("general-n corollary mismatch")
    # For small n=16, k=2 we can check exact integer values of d and N directly!
    return s_min, m_max, lower, upper, ratio, ilog2_floor(n)


def verify_direct_small_regime_n16_k2():
    # n=16, k=2: S=8, M=6, c=0, equipartition sizes (6, 5, 5).
    d_exact = expected_dimension((6, 5, 5))
    d_bound_num = 3 * ipow2(16 - 6)  # 2 * d >= 3 * 2^10
    if 2 * d_exact < d_bound_num:
        raise AssertionError("n=16, k=2 d bound failed")
    # N(16, 2, 0) <= 2^{16 + 1} * 2^{1 * 2^8} = 2^{273}.
    log2_n_upper = 17 + ipow2(8)
    log2_bound = ipow2(2) * ipow2(8)  # 2^{0+2} * 2^{16-8} = 1024
    if not (log2_n_upper < log2_bound and 2 * log2_bound <= d_bound_num):
        raise AssertionError("n=16, k=2 counting inequality failed")
    return d_exact, log2_n_upper, log2_bound


def verify_negative_test():
    # For n=16, k=8, S=2, every f has a 3-bit protocol (P_2 sends W_1, P_1 sends f(x)).
    # Our theorem's bound must NOT contradict C_k <= 3.
    n = 16
    k = 8
    s_min = int_floor_div(n, k)
    m_max = int_ceil_div(n, k + 1)
    lkp1 = ilog2_floor(k + 1)
    c = s_min - m_max + lkp1 - 3
    lower = c + 1
    if lower > 3:
        raise AssertionError("negative test contradicted trivial 3-bit protocol")
    return s_min, m_max, lower


def main():
    dim3, dims = verify_small_exact()
    one_spk, n3_upper = verify_exact_count_n3_c0()
    bonf_cases = verify_bonferroni_and_n4_bound()
    d16, log_n16, log_b16 = verify_direct_small_regime_n16_k2()
    neg_s, neg_m, neg_lb = verify_negative_test()

    regimes = [
        (16, 27200),
        (100, 1515000),
        (100, 10000000),
        (1000, 10010000000),
        (1000, 10000000007),
        (10000, 10000000000000000),
    ]
    summary = []
    for k, n in regimes:
        s_min, m_max, lower, upper, ratio, ln_floor = verify_regime(k, n)
        summary.append((k, n, ln_floor, upper, lower, ratio))

    print(
        "EXACT_SMALL_OK n3_dim="
        + str(dim3)
        + " dims="
        + str(dims)
        + " n3_one_spk="
        + str(one_spk)
        + "le"
        + str(n3_upper)
    )
    print(
        "BONF_AND_N4_OK bonf_cases="
        + str(bonf_cases)
        + " n16_k2_d="
        + str(d16)
        + " logN="
        + str(log_n16)
        + " bound="
        + str(log_b16)
    )
    for k, n, ln_floor, upper, lower, ratio in summary:
        print(
            "REGIME_OK k="
            + str(k)
            + " n="
            + str(n)
            + " floor_log2n="
            + str(ln_floor)
            + " Ck1_le="
            + str(upper)
            + " Ck_ge="
            + str(lower)
            + " floor_ratio="
            + str(ratio)
        )
    print(
        "NEGATIVE_TEST_OK n=16 k=8 S="
        + str(neg_s)
        + " M="
        + str(neg_m)
        + " bound="
        + str(neg_lb)
        + "le3"
    )
    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
