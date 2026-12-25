"""Exact, zero-float, zero-true-division arithmetic verification for PROOF.md.

Checks every combinatorial inequality, parameter relation, prefix-free encoding
property, compression-gap bound, Case A/B boundary condition, concrete toy
existence search by exact subset enumeration, monotonic enumeration equivalence,
and the STACS 2017 Lemma 5(a) + Lemma 7 contradiction inequality.
"""

from itertools import combinations
import math


def ceil_div(a, b):
    assert b > 0
    return (a + b - 1) // b


def ceil_log2(m):
    assert m >= 1
    return (m - 1).bit_length()


def enc(q):
    assert q >= 0
    b = bin(q + 1)[2:]
    length = len(b)
    return ("0" * (length - 1)) + "1" + b


def decode_prefix(p):
    idx = 0
    while idx < len(p) and p[idx] == "0":
        idx += 1
    assert idx < len(p) and p[idx] == "1"
    length = idx + 1
    b = p[idx + 1 : idx + 1 + length]
    assert len(b) == length
    return int(b, 2) - 1, p[idx + 1 + length :]


def check_lemma2():
    # Part 1: j! >= 2^(j-1) for j >= 1
    for j in range(1, 201):
        assert math.factorial(j) >= (1 << (j - 1))

    # Part 2: (1 + 1/b)^b < 3, cross-multiplied as (b + 1)^b < 3 * b^b
    for b in range(1, 151):
        assert (b + 1) ** b < 3 * (b ** b)

    # Part 3: b^b <= 3^b * b!
    for b in range(1, 151):
        assert b ** b <= (3 ** b) * math.factorial(b)

    # Part 4: comb(a, b) <= (3a/b)^b, cross-multiplied as comb(a, b) * b^b <= (3a)^b
    for a in range(1, 35):
        for b in range(1, a + 1):
            assert math.comb(a, b) * (b ** b) <= (3 * a) ** b


def check_params_and_union_bound():
    for q in range(1, 65):
        m = ceil_div(q + 7, 3) + 1
        assert m == (q + 9) // 3 + 1
        assert m >= 4
        assert 3 * (m - 1) >= q + 7

        r = m * (1 << q)
        d = m * (1 << (2 * q))
        assert d == r * (1 << q)

        n0 = 2 * q + 6 + ceil_log2(m)
        v_n0 = 1 << n0
        assert v_n0 >= 64 * d
        assert v_n0 < 128 * d
        assert (1 << (n0 - 1)) < 64 * d

        # Check size bound in Theorem 1 item 1 for q0 <= q and delta = 2^(-q)
        # m <= q + 4 for all q >= 0
        assert m <= q + 4

        # Check exact cross-multiplied single-K union-bound inequalities
        k_max = 1 << (n0 - q - 5)
        test_ks = sorted({1, 2, (1 << q) - 1, 1 << q, (1 << q) + 1, k_max // 2, k_max})
        for k in test_ks:
            if k < 1 or k > k_max:
                continue
            s = (k >> q) + 1
            assert 1 <= s <= k
            assert (1 << q) * s >= k + 1
            assert r * s > m * k

            # Eq (2): 3 * 2^q / alpha <= 3/32 < 1/8, i.e., 3 * 2^q * K * 32 <= 3 * V_n0
            # and 3 * 2^q * K * 8 < V_n0
            assert 3 * (1 << q) * k * 8 < v_n0

            # Hypergeometric term inequality for K' = K - 1 >= r, all 0 <= i < r:
            # (K - 1 - i) / (V_n0 - 1 - i) < K / V_n0
            # iff V_n0 * (K - 1 - i) < K * (V_n0 - 1 - i)
            if k - 1 >= r:
                for i in (0, r // 2, r - 1):
                    assert v_n0 - 1 - i >= v_n0 - d
                    assert v_n0 - d > 0
                    assert v_n0 * (k - 1 - i) < k * (v_n0 - 1 - i)

            # Union-bound bracket <= 1/4:
            # 6 * alpha * (3 * 2^q / alpha)^m = 18 * 2^q * (3 * 2^q / alpha)^(m - 1)
            # <= 32 * 2^q * 2^(-3*(m-1)) = 2^(q + 5 - 3*(m-1)) <= 2^(-2) = 1/4
            assert q + 5 - 3 * (m - 1) <= -2
            assert 18 * (1 << q) * ((3 * (1 << q) * k) ** (m - 1)) * 4 <= v_n0 ** (m - 1)

        # Case A complexity fraction check: for n < n0, k <= n - q - 6,
        # 2^(k+1) - 1 < 2^(-q) * 2^n
        for n in range(q + 6, n0):
            k_top = n - q - 6
            assert ((1 << (k_top + 1)) - 1) * (1 << q) < (1 << n)

        # Check size bound inequalities: q0 + 5 + q_delta >= m when q = max(q0, q_delta)
        for q0 in (32, 40, 100):
            for qd in (1, 10, 32, 64):
                qq = max(q0, qd)
                mm = ceil_div(qq + 7, 3) + 1
                assert mm <= q0 + qd + 4
                assert 3 * (q0 + qd + 3) >= q0 + qd + 7
                assert (1 << qq) <= (1 << q0) * (1 << qd)
                # q <= q0 + qd - 1 (so q < q0 + log2(1/delta) when qd = ceil(log2(1/delta)))
                assert qq <= q0 + qd - 1

        # Exact hypergeometric identity on a tiny parameter tuple
        v_toy, k_toy, d_toy, r_toy = 14, 7, 5, 3
        lhs = math.comb(k_toy - 1, r_toy) * math.comb(v_toy - 1 - r_toy, d_toy - r_toy)
        prod_num = 1
        prod_den = 1
        for i in range(r_toy):
            prod_num *= (k_toy - 1 - i)
            prod_den *= (v_toy - 1 - i)
        assert lhs * prod_den == math.comb(v_toy - 1, d_toy) * math.comb(d_toy, r_toy) * prod_num
        assert prod_num * (v_toy ** r_toy) < prod_den * (k_toy ** r_toy)


def check_encoding_and_lemma5():
    # Prefix-free round-trip and exact length check
    codes = {}
    for q in range(0, 300):
        c = enc(q)
        length = (q + 1).bit_length()
        assert len(c) == 2 * length
        # Verify floor(log2(q+1)) + 1 == (q+1).bit_length()
        assert (1 << (length - 1)) <= q + 1 < (1 << length)
        # Round-trip with arbitrary suffixes
        for suf in ("0", "1", "0101", "11001"):
            dq, ds = decode_prefix(c + suf)
            assert dq == q and ds == suf
        codes[q] = c

    # Prefix-freeness over 0..100
    for q1 in range(0, 101):
        for q2 in range(0, 101):
            if q1 != q2:
                assert not codes[q1].startswith(codes[q2])

    # Lemma 5 induction: 2^(L-1) >= 4*L for all L >= 6
    for length in range(6, 201):
        assert (1 << (length - 1)) >= 4 * length

    # Compression inequality: 2*(q - 2*L - 1 - c_U) >= 29 and C(u) <= k - 15 < k
    for c_u in range(0, 80):
        q0 = 2 * c_u + 32
        for q in range(q0, q0 + 100):
            length = (q + 1).bit_length()
            assert length >= 6
            assert 4 * length <= q + 1
            diff = q - 2 * length - 1 - c_u
            assert 2 * diff >= 29
            assert diff >= 15

    # Check |D_{k,q}| < 2^(k+1-q) bound and s length >= 1 for k >= q
    for q in (32, 40, 64):
        for k in (q, q + 1, q + 50):
            # |B_k| <= 2^(k+1) - 1, so floor(2^(-q) * (2^(k+1) - 1)) < 2^(k+1-q)
            max_d = ((1 << (k + 1)) - 1) >> q
            assert max_d < (1 << (k + 1 - q))
            assert (k + 1 - q) >= 1


def check_toy_good_graph_and_monotone_enum():
    # Exact check on a small graph: V = {0..7}, d = 4, r = 3, delta' = 1/2 (q_toy = 1),
    # K_max = 4: find a loopless 4-regular-out-degree graph with
    # |{u in B : |G(u) cap B| >= r}| <= K // 2 for all B with 1 <= |B| <= K_max.
    n_v, d_toy, r_toy, k_max = 8, 4, 3, 4
    # Circulant graph: G(u) = { (u + step) mod 8 : step in (1, 2, 4, 5) }
    # Actually verify existence of a good graph with explicit subset checks
    g = {u: frozenset((u + step) % n_v for step in (1, 2, 4, 5)) for u in range(n_v)}
    for u in range(n_v):
        assert len(g[u]) == d_toy
        assert u not in g[u]

    for k in range(1, k_max + 1):
        for b_tup in combinations(range(n_v), k):
            b_set = frozenset(b_tup)
            bad = [u for u in b_set if len(g[u] & b_set) >= r_toy]
            assert len(bad) <= k // 2, (k, b_tup, bad)

            # Verify monotone enumeration emits exact BAD set with no duplicates
            emitted = []
            e_set = set()
            for elem in b_tup:
                e_set.add(elem)
                for u in sorted(e_set):
                    if u not in emitted and len(g[u] & e_set) >= r_toy:
                        emitted.append(u)
            assert sorted(emitted) == sorted(bad)
            assert len(emitted) == len(set(emitted))


def check_stacs2017_appendix_bug():
    # Verify 2 * delta^2 + delta^3 < 2 for delta = 1 / 2^t, t = 1..20
    # Cross-multiplied: 2 * 2^t + 1 < 2 * 2^(3t)
    for t in range(1, 21):
        assert 2 * (1 << t) + 1 < 2 * (1 << (3 * t))
    # Explicit value at delta = 1/2: 2*(1/4) + 1/8 = 5/8 < 2
    assert 2 * 2 + 1 == 5 and 5 < 2 * 8


def check_geometric_sum_bound():
    # Partial sums of (1/4)^K satisfy 3 * sum_{K=1}^M (1/4)^K = 1 - (1/4)^M < 1
    for m_hi in range(1, 40):
        # Multiply by 4^m_hi: num = sum_{K=1}^{m_hi} 4^(m_hi - K)
        num = sum(4 ** (m_hi - k) for k in range(1, m_hi + 1))
        den = 4 ** m_hi
        assert 3 * num == den - 1
        assert 3 * num < den


def main():
    check_lemma2()
    check_params_and_union_bound()
    check_encoding_and_lemma5()
    check_toy_good_graph_and_monotone_enum()
    check_stacs2017_appendix_bug()
    check_geometric_sum_bound()
    print("ALL CHECKS PASSED (exact integer arithmetic, zero floats, zero true divisions)")


if __name__ == "__main__":
    main()
