# Pure-Python, zero-import, zero-float, zero-Div/Pow verifier for
# targets/cusick-math0608369-wt-bound/ (arXiv:math/0608369v1, Conjecture 2).


def bit_weight(x):
    return bin(x).count("1")


def dominates(d, i):
    return (i & d) == d


def pascal_row(n):
    row = [1]
    for k in range(1, n + 1):
        new_row = [1] * (k + 1)
        for j in range(1, k):
            new_row[j] = row[j - 1] + row[j]
        row = new_row
    return row


def wt_from_row(d, row):
    total = 0
    for i in range(d, len(row)):
        if dominates(d, i):
            total += row[i]
    return total


def brute_force_wt(d, n):
    # Direct evaluation of X(d, n) on all 2^n binary vectors of length n.
    # For vector x with Hamming weight h, X(d, n)(x) = C(h, d) mod 2.
    # Compute C(h, d) mod 2 independently via subset enumeration on {0..h-1}
    # by Pascal recurrence mod 2, avoiding any reliance on Lucas's theorem.
    parity = [[0] * (n + 1) for _ in range(n + 1)]
    for h in range(n + 1):
        parity[h][0] = 1
        for k in range(1, h + 1):
            parity[h][k] = parity[h - 1][k - 1] ^ parity[h - 1][k]
    total = 0
    limit = 1 << n
    for x in range(limit):
        h = bit_weight(x)
        if parity[h][d] == 1:
            total += 1
    return total


def check_lemma1_bruteforce():
    for n in range(1, 11):
        row = pascal_row(n)
        assert sum(row) == (1 << n)
        for d in range(1, n + 1):
            bf = brute_force_wt(d, n)
            fl = wt_from_row(d, row)
            assert bf == fl, (d, n, bf, fl)
    print("PASS: Lemma 1 brute-force truth-table check for all 1 <= d <= n <= 10 (55 pairs)")


def check_direct_subset_eval_small():
    # Literally sum over all d-subsets of {0..n-1} for all 1 <= d <= n <= 6
    for n in range(1, 7):
        row = pascal_row(n)
        for d in range(1, n + 1):
            subsets = []
            for mask in range(1 << n):
                if bit_weight(mask) == d:
                    subsets.append(mask)
            total = 0
            for x in range(1 << n):
                acc = 0
                for mask in subsets:
                    if (x & mask) == mask:
                        acc ^= 1
                total += acc
            fl = wt_from_row(d, row)
            assert total == fl, (d, n, total, fl)
    print("PASS: Literal ANF monomial evaluation check for all 1 <= d <= n <= 6 (21 pairs)")


def check_counterexample_even():
    d = 1008  # 63 * 2^4 = 0b1111110000
    n = 2014  # 2 * (d - 1)
    assert d == 63 * (1 << 4)
    assert d % 2 == 0
    assert bit_weight(d) == 6
    assert n == 2 * (d - 1)
    row = pascal_row(n)
    assert sum(row) == (1 << n)
    dom_indices = [i for i in range(n + 1) if dominates(d, i)]
    assert dom_indices == list(range(1008, 1024))
    w = sum(row[i] for i in dom_indices)
    assert w == wt_from_row(d, row)
    target = 1 << (n - 2)
    assert w > target
    # Exact scaled bounds: 10401 / 10000 <= w / 2^(n-2) <= 10402 / 10000
    assert 10401 * target <= 10000 * w
    assert 10000 * w <= 10402 * target
    print(
        "PASS: Even counterexample d=1008 (wt=6), n=2014=2(d-1): "
        "wt(X(d,n)) > 2^(n-2), scaled ratio in [10401, 10402]/10000"
    )


def check_counterexample_odd():
    d = 993  # 31 * 2^5 + 1 = 0b1111100001
    n = 2015  # > 1984 = 2 * (d - 1)
    assert d == 31 * (1 << 5) + 1
    assert d % 2 == 1
    assert bit_weight(d) == 6
    assert n >= 2 * (d - 1)
    row = pascal_row(n)
    assert sum(row) == (1 << n)
    dom_indices = [i for i in range(n + 1) if dominates(d, i)]
    assert dom_indices == [993 + 2 * m for m in range(16)]
    w = sum(row[i] for i in dom_indices)
    assert w == wt_from_row(d, row)
    # Also verify exact symmetry identity wt(X(993, 2015)) == wt(X(1008, 2015))
    w_even_same_n = wt_from_row(1008, row)
    assert w == w_even_same_n
    target = 1 << (n - 2)
    assert w > target
    assert 10481 * target <= 10000 * w
    assert 10000 * w <= 10482 * target
    print(
        "PASS: Odd counterexample d=993 (wt=6), n=2015>2(d-1): "
        "wt(X(d,n)) > 2^(n-2), scaled ratio in [10481, 10482]/10000, "
        "and equals wt(X(1008, 2015))"
    )


def check_infinite_family_algebra():
    # Exact integer checks of all inequalities in Theorem 2 (Chebyshev proof)
    # for boundary and sample parameters 6 <= w <= 12, w+4 <= k <= w+8.
    for w in range(6, 13):
        for k in range(w + 4, w + 9):
            # Part A: even
            d_even = ((1 << w) - 1) * (1 << k)
            n_even = 2 * d_even + (1 << (k - 1))
            assert d_even % 2 == 0
            assert bit_weight(d_even) == w
            assert n_even > 2 * (d_even - 1)
            # Check interval [d_even + 1, d_even + 2^(k-1) - 1]
            # (integer i with |i - n_even/2| < 2^(k-2))
            for i in (d_even + 1, d_even + (1 << (k - 1)) - 1):
                assert dominates(d_even, i)
                assert i < n_even
            # Chebyshev: 4*n_even / 2^(2k) < 1/2  <=>  8*n_even < 2^(2k)
            assert 8 * n_even < (1 << (2 * k))
            # Part B: odd
            d_odd = ((1 << (w - 1)) - 1) * (1 << k) + 1
            n_odd = 2 * d_odd + (1 << (k - 1))
            assert d_odd % 2 == 1
            assert bit_weight(d_odd) == w
            assert n_odd > 2 * (d_odd - 1)
            # Check odd endpoints i in [d_odd + 2, d_odd + 2^(k-1) - 2]
            for i in (d_odd + 2, d_odd + (1 << (k - 1)) - 2):
                assert i % 2 == 1
                assert dominates(d_odd, i)
                assert i < n_odd
            # Chebyshev: 4*n_odd / 2^(2k) < 1/4  <=>  16*n_odd < 2^(2k)
            assert 16 * n_odd < (1 << (2 * k))
            # Also check exact upper bound in PROOF.md: n_odd < 2^w * 2^k
            assert n_odd < (1 << (w + k))
    print(
        "PASS: Theorem 2 infinite-family algebraic inequalities verified "
        "for 6 <= w <= 12, w+4 <= k <= w+8 (both even and odd)"
    )


def main():
    check_direct_subset_eval_small()
    check_lemma1_bruteforce()
    check_counterexample_even()
    check_counterexample_odd()
    check_infinite_family_algebra()
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
