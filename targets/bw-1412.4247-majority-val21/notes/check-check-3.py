"""Independent zero-float verifier for targets/bw-1412.4247-majority-val21/PROOF.md.

Written strictly from primary source (arXiv:1412.4247v1) and PROOF.md definitions
before reading verify.py. Uses only Python stdlib int arithmetic (zero floats, zero /).
"""

from functools import lru_cache
from math import comb


def popcount(n: int) -> int:
    assert n >= 0
    return n.bit_count()


def v2(n: int):
    """Return 2-adic valuation of int n, or None for +infinity (n == 0)."""
    if n == 0:
        return None
    n = abs(n)
    k = 0
    while (n & 1) == 0:
        n >>= 1
        k += 1
    return k


def v2_ge(val, bound: int) -> bool:
    return val is None or val >= bound


def v2_le(a, b) -> bool:
    if b is None:
        return True
    if a is None:
        return False
    return a <= b


@lru_cache(maxsize=None)
def W(m_tuple: tuple[int, ...], s: int) -> int:
    assert s >= 0 and m_tuple and sum(m_tuple) >= 2 * s + 1
    if m_tuple[-1] > s:
        return 0
    best = None
    n = len(m_tuple)
    # Try every distinct pair of values (indices i < j)
    seen_pairs = set()
    for i in range(n):
        a = m_tuple[i]
        for j in range(i + 1, n):
            b = m_tuple[j]
            if (a, b) in seen_pairs:
                continue
            seen_pairs.add((a, b))
            rest = m_tuple[:i] + m_tuple[i + 1 : j] + m_tuple[j + 1 :]
            same_m = tuple(sorted(rest + (a + b,)))
            diff_m = tuple(sorted(rest + (b - a,)))
            w_same = W(same_m, s)
            w_diff = W(diff_m, s - a)
            cost = 1 + (w_same if w_same >= w_diff else w_diff)
            if best is None or cost < best:
                best = cost
    assert best is not None
    return best


def poly_mul_trunc(a: list[int], b: list[int], deg_lim: int) -> list[int]:
    out = [0] * (deg_lim + 1)
    for i, ca in enumerate(a):
        if ca == 0 or i > deg_lim:
            continue
        for j, cb in enumerate(b):
            if cb == 0 or i + j > deg_lim:
                continue
            out[i + j] += ca * cb
    return out


def D_e(m_tuple: tuple[int, ...], s: int, e: int) -> int:
    assert e in (1, 2) and s >= 0 and sum(m_tuple) == 2 * s + e
    # Series for (1 + x)^{-e} up to degree s
    if e == 1:
        ser = [1 if j % 2 == 0 else -1 for j in range(s + 1)]
    else:
        ser = [(j + 1) if j % 2 == 0 else -(j + 1) for j in range(s + 1)]
    for c in m_tuple:
        if c == 0:
            ser = [2 * x for x in ser]
        elif c <= s:
            nxt = list(ser)
            for i in range(c, s + 1):
                nxt[i] += ser[i - c]
            ser = nxt
    return ser[s]


def all_multisets_of_sum(total: int, allow_zero: bool = False, max_zeros: int = 1):
    def rec(rem: int, min_v: int, cur: list[int], zeros_left: int):
        if rem == 0:
            if cur:
                yield tuple(cur)
            return
        start = 1 if min_v < 1 else min_v
        for v in range(start, rem + 1):
            cur.append(v)
            yield from rec(rem - v, v, cur, zeros_left)
            cur.pop()

    if not allow_zero:
        yield from rec(total, 1, [], 0)
    else:
        for base in rec(total, 1, [], 0):
            for z in range(max_zeros + 1):
                yield (0,) * z + base


def check_lemma0():
    cnt = 0
    for total in range(1, 12):
        for ms in all_multisets_of_sum(total, allow_zero=True, max_zeros=1):
            for s in range((total - 1) // 2 + 1):
                assert W((0,) + ms, s) == W(ms, s)
                cnt += 1
    print(f"  Lemma 0 (zero-weight invariance): {cnt} cases PASS")


def check_lemma1():
    trans_cnt = 0
    term_cnt = 0
    lb_cnt = 0
    for e in (1, 2):
        for s in range(0, 6):
            total = 2 * s + e
            for ms in all_multisets_of_sum(total, allow_zero=True, max_zeros=1):
                dval = D_e(ms, s, e)
                wval = W(ms, s)
                assert wval >= len(ms) - (v2(dval) if v2(dval) is not None else len(ms)) - e
                lb_cnt += 1
                if ms[-1] > s:
                    # Terminal formula check
                    c_star = ms[-1]
                    rem = ms[:-1]
                    p_neg1 = 1
                    for c in rem:
                        p_neg1 *= 1 + (1 if c % 2 == 0 else -1)
                    if e == 1:
                        expected = p_neg1 if s % 2 == 0 else -p_neg1
                        assert dval == expected
                        assert v2_ge(v2(dval), len(ms) - 1)
                    else:
                        p_prime_neg1 = 0
                        for j, cj in enumerate(rem):
                            if cj == 0:
                                continue
                            term = cj * (1 if (cj - 1) % 2 == 0 else -1)
                            for i, ci in enumerate(rem):
                                if i != j:
                                    term *= 1 + (1 if ci % 2 == 0 else -1)
                            p_prime_neg1 += term
                        raw = (s + 1) * p_neg1 + p_prime_neg1
                        expected = raw if s % 2 == 0 else -raw
                        assert dval == expected
                        if len(ms) >= 3:
                            assert v2_ge(v2(dval), len(ms) - 2)
                    term_cnt += 1
                else:
                    # Transition identity check on every distinct pair
                    n = len(ms)
                    seen = set()
                    for i in range(n):
                        a = ms[i]
                        for j in range(i + 1, n):
                            b = ms[j]
                            if (a, b) in seen:
                                continue
                            seen.add((a, b))
                            rest = ms[:i] + ms[i + 1 : j] + ms[j + 1 :]
                            same_m = tuple(sorted(rest + (a + b,)))
                            diff_m = tuple(sorted(rest + (b - a,)))
                            assert dval == D_e(same_m, s, e) + D_e(diff_m, s - a, e)
                            trans_cnt += 1
    print(f"  Lemma 1 (e=1,2): lb={lb_cnt}, terminal={term_cnt}, transitions={trans_cnt} PASS")


def check_lemma2():
    # Exact generating function vs binomial sum for 0 <= a <= r <= 30
    gf_cnt = 0
    for r in range(0, 31):
        for a in range(0, r + 1):
            p1 = [0] * (r + 1)
            p1[0] = 1
            for _ in range(2 * (r - a)):
                nxt = list(p1)
                for i in range(1, r + 1):
                    nxt[i] += p1[i - 1]
                p1 = nxt
            for _ in range(a):
                nxt = list(p1)
                for i in range(2, r + 1):
                    nxt[i] += p1[i - 2]
                p1 = nxt
            s_gf = p1[r]
            s_bin = sum(((-2) ** j) * comb(a, j) * comb(2 * (r - j), r - j) for j in range(a + 1))
            assert s_gf == s_bin
            gf_cnt += 1
            if r % 2 == 0 or a % 2 == 0:
                assert v2(s_bin) == popcount(r)
    # Valuation check up to r = 100
    val_cnt = 0
    for r in range(0, 101):
        br = popcount(r)
        for a in range(0, r + 1):
            if r % 2 == 0 or a % 2 == 0:
                s_bin = sum(((-2) ** j) * comb(a, j) * comb(2 * (r - j), r - j) for j in range(a + 1))
                assert v2(s_bin) == br
                val_cnt += 1
    # Sanity note: odd r, odd a has S(1,1) = 0
    assert sum(((-2) ** j) * comb(1, j) * comb(2 * (1 - j), 1 - j) for j in range(2)) == 0
    print(f"  Lemma 2 (S(r,a)): gf_match={gf_cnt} (r<=30), v2_exact={val_cnt} (r<=100) PASS")


def check_lemma3():
    ip_cnt = 0
    im_cnt = 0
    for total in range(2, 11):  # ||R|| + c
        for c in range(0, min(total, 5) + 1):
            r_sum = total - c
            # Include R = empty (when r_sum == 0) and nonempty R (with possible 0)
            if r_sum == 0:
                r_list = [()]
            else:
                r_list = list(all_multisets_of_sum(r_sum, allow_zero=True, max_zeros=1))
            for r_ms in r_list:
                for s in range(0, (total - 2) // 2 + 1):
                    w_base = W(tuple(sorted(r_ms + (c,))), s)
                    w_plus = W(tuple(sorted(r_ms + (c + 1,))), s + 1)
                    assert w_plus >= w_base, f"I+ fail: R={r_ms}, c={c}, s={s}"
                    ip_cnt += 1
                    if c >= 1:
                        w_minus = W(tuple(sorted(r_ms + (c - 1,))), s)
                        assert w_minus >= w_base, f"I- fail: R={r_ms}, c={c}, s={s}"
                        im_cnt += 1
    print(f"  Lemma 3 (Two-Sided Unit Monotonicity): I+={ip_cnt}, I-={im_cnt} PASS")


def check_lemma4():
    h_cnt = 0
    for total in range(1, 8):  # ||R|| + t
        for t in range(0, total + 1):
            r_sum = total - t
            r_list = [()] if r_sum == 0 else list(all_multisets_of_sum(r_sum, allow_zero=True, max_zeros=1))
            for r_ms in r_list:
                for s in range(0, (total - 1) // 2 + 1):
                    rhs = W(tuple(sorted(r_ms + (t,))), s)
                    for sigma in (-1, 1):
                        if 2 * t + sigma < 0:
                            continue
                        lhs_m = tuple(sorted((tuple(2 * x for x in r_ms)) + (2 * t + sigma,)))
                        lhs_s = 2 * s + ((sigma + 1) // 2)
                        assert W(lhs_m, lhs_s) <= rhs
                        h_cnt += 1
    print(f"  Lemma 4(1) (2-halving upper bound): {h_cnt} cases PASS")


def check_main_theorem():
    # Exact DP for all 1 <= k <= 10, 0 <= a < k
    tot = 0
    odd_odd = 0
    for k in range(1, 11):
        r = k - 1
        br = popcount(r)
        for a in range(0, k):
            m_ms = tuple(sorted((1,) * (2 * r - 2 * a + 1) + (2,) * a))
            assert sum(m_ms) == 2 * r + 1
            w_val = W(m_ms, r)
            v1_val = len(m_ms) - w_val
            assert w_val == 2 * r - a - br
            assert v1_val == br + 1
            # Also explicitly verify the proof's lower-bound chain!
            if r % 2 == 0 or a % 2 == 0:
                d1 = D_e(m_ms, r, 1)
                s_ra = sum(((-2) ** j) * comb(a, j) * comb(2 * (r - j), r - j) for j in range(a + 1))
                assert d1 == s_ra and v2(d1) == br
            else:
                r0 = r - 1
                a0 = a - 1
                m1 = tuple(sorted((1,) * (2 * r0 - 2 * a0 + 2) + (2,) * a0))
                assert sum(m1) == 2 * r0 + 2
                w1 = W(m1, r0)
                d2 = D_e(m1, r0, 2)
                s_r0a0 = sum(((-2) ** j) * comb(a0, j) * comb(2 * (r0 - j), r0 - j) for j in range(a0 + 1))
                assert d2 == s_r0a0 and v2(d2) == popcount(r0) == br - 1
                assert w_val >= w1 >= len(m1) - (br - 1) - 2 == 2 * r - a - br
                odd_odd += 1
            tot += 1
    print(f"  Main Theorem (Conj 8.3 exact DP, 1<=k<=10, 0<=a<k): {tot} pairs ({odd_odd} odd-odd chains) PASS")


def main():
    print("1. Lemma 0:")
    check_lemma0()
    print("2. Lemma 1:")
    check_lemma1()
    print("3. Lemma 2:")
    check_lemma2()
    print("4. Lemma 3:")
    check_lemma3()
    print("5. Lemma 4(1):")
    check_lemma4()
    print("6. Main Theorem (Conj 8.3):")
    check_main_theorem()
    print("CHECK-3 ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
