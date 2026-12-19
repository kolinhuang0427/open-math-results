"""Exact zero-float verifier for targets/borchert-rampersad-1509.05396-tribonacci-pp."""

TAU = {"0": "01", "1": "02", "2": "0"}

SEEDS = (
    ((7, 4, 3), "20100102010102"),
    ((8, 4, 3), "201001020101020"),
    ((8, 5, 3), "1020100102010102"),
    ((9, 5, 3), "10102010010201020"),
    ((9, 6, 3), "101020100102010201"),
    ((10, 6, 3), "1010201001020102010"),
    ((11, 6, 3), "10102010010201020100"),
    ((12, 6, 3), "010201010201001020100"),
    ((12, 7, 3), "0102010102010010201001"),
    ((13, 7, 3), "10010201010201001020100"),
    ((13, 8, 3), "100102010102010010201001"),
    ((14, 7, 4), "0102010102010010201020100"),
)

SMALL_NON_PP = (
    (3, "102"),
    (5, "01020"),
    (6, "020100"),
    (7, "1020101"),
    (8, "10201001"),
    (9, "010201001"),
    (10, "1020100102"),
    (11, "01001020101"),
    (12, "010201001020"),
    (13, "0201001020102"),
)


def tau(s):
    return "".join(TAU[c] for c in s)


def tau_k(s, k):
    res = s
    for _ in range(k):
        res = tau(res)
    return res


def is_pal(s):
    return s == s[::-1]


def is_pp(s):
    n = len(s)
    for k in range(n + 1):
        if is_pal(s[:k]) and is_pal(s[k:]):
            return True
    return False


def is_two_gap_free(s):
    n = len(s)
    for i in range(n + 1):
        if is_pal(s[:i]):
            for gap in range(3):
                if i + gap <= n and is_pal(s[i + gap :]):
                    return False
    return True


def vec(s):
    return (s.count("0"), s.count("1"), s.count("2"))


def main():
    # Generate tau^8(0) (exact prefix of Tribonacci word, length 149)
    p = {}
    cur = "0"
    for k in range(12):
        p[k] = cur
        if k < 11:
            cur = tau(cur)
    # p[8] has length 149; use p[10] (length 504) for checking small factors & seeds
    tr = p[10]
    assert len(p[8]) == 149 and len(tr) == 504

    # 1. Verify forbidden bigrams in tr prefix (sanity)
    for bad in ("11", "12", "21", "22", "000"):
        assert bad not in tr

    # 2. Verify small non-PP witnesses in tau^8(0)
    for n, w in SMALL_NON_PP:
        assert len(w) == n
        assert w in p[8], (n, w)
        assert not is_pp(w), (n, w)
    # Also verify n in {1, 2, 4} really have all 2n+1 factors being PP in tau^8(0)
    for n in (1, 2, 4):
        facs = {p[8][i : i + n] for i in range(len(p[8]) - n + 1)}
        assert len(facs) == 2 * n + 1, (n, len(facs))
        assert all(is_pp(f) for f in facs)
    print("PASS: small lengths n=1..13 (PP iff n in {1,2,4}; explicit witnesses in tau^8(0))")

    # 3. Verify all 12 seeds: 0u_i in tau^8(0), exact Parikh vector, 2-gap-free
    for idx, (expected_vec, u) in enumerate(SEEDS, 1):
        assert len(u) == idx + 13
        assert vec(u) == expected_vec, (idx, vec(u), expected_vec)
        assert ("0" + u) in p[8], (idx, u)
        assert is_two_gap_free(u), (idx, u)
    print("PASS: all 12 seeds verified (0u_i in tau^8(0), Parikh vectors, 2-gap-free)")

    # 4. Verify Parikh vector differences and wraparound vec(u_12) == vec(tau(u_1))
    expected_diffs = (
        (1, 0, 0), (0, 1, 0), (1, 0, 0), (0, 1, 0), (1, 0, 0),
        (1, 0, 0), (1, 0, 0), (0, 1, 0), (1, 0, 0), (0, 1, 0),
        (1, -1, 1),
    )
    for i, ed in enumerate(expected_diffs):
        v1 = SEEDS[i][0]
        v2 = SEEDS[i + 1][0]
        assert (v2[0] - v1[0], v2[1] - v1[1], v2[2] - v1[2]) == ed
    assert SEEDS[11][0] == vec(tau(SEEDS[0][1]))
    print("PASS: exact Parikh differences and wraparound vec(u_12) == vec(tau(u_1))")

    # 5. Verify A_k, B_k, C_k recurrence, monotonicity A_k >= B_k >= C_k >= 1, and y_k identity
    A, B, C = [1], [1], [1]
    yk = ""
    for k in range(10):
        assert A[k] == len(tau_k("0", k))
        assert B[k] == len(tau_k("1", k))
        assert C[k] == len(tau_k("2", k))
        assert A[k] >= B[k] >= C[k] >= 1
        if k > 0:
            yk_next = tau(yk) + "0"
            assert yk_next == p[k] + yk
            yk = yk_next
        else:
            assert yk == ""
            yk = "0"
        A.append(A[k] + B[k])
        B.append(A[k] + C[k])
        C.append(A[k])
    print("PASS: A_k >= B_k >= C_k >= 1 and y_{k+1} = p_k y_k for k=0..9")

    # 6. Directly construct explicit factors from Lemma 2 for k=0..3 and verify 2-gap-free + in tr!
    # Check full coverage of [14 .. 160] explicitly!
    y = {0: ""}
    for k in range(4):
        y[k + 1] = tau(y[k]) + "0"
    covered = set()
    tr_big = p[11]  # length 927 (more than enough for k <= 3)
    for k in range(4):
        pk = p[k]
        for _, u in SEEDS:
            tu = tau_k(u, k)
            for j in range(len(pk)):
                xj = pk[len(pk) - j :]
                cj = pk[len(pk) - 1 - j]
                w = xj + tu + y[k]
                assert (cj + w) in tr_big, (k, j, len(w))
                if k <= 2:
                    assert is_two_gap_free(w), (k, j, w)
                else:
                    # Also check 2-gap-free for k=3 on a sample (j in {0, len//2, len-1})
                    if j in (0, len(pk) // 2, len(pk) - 1):
                        assert is_two_gap_free(w), (k, j, len(w))
                covered.add(len(w))
    expected_top = max(covered)
    assert all(n in covered for n in range(14, expected_top + 1))
    print(f"PASS: explicit Lemma 2 construction verified in tau^11(0), zero-gap coverage [14..{expected_top}]")

    # 7. Sanity-check Lemma 1 directly on every 2-gap-free factor of len 2..20 in tau^9(0)
    tr9 = p[9]
    checked = [0, 0, 0]
    for n in range(2, 21):
        for i in range(1, len(tr9) - n):
            u = tr9[i : i + n]
            if not is_two_gap_free(u):
                continue
            v0 = tau(u) + "0"
            assert is_two_gap_free(v0)
            checked[0] += 1
            if tr9[i - 1] == "0":
                assert is_two_gap_free("1" + v0)
                checked[1] += 1
            if tr9[i - 1] == "1":
                assert is_two_gap_free("2" + v0)
                checked[2] += 1
    print(f"PASS: Lemma 1 sanity-checked on (R0, L1, L2) counts={checked}")

    # 8. Sanity-check palindrome reflection identity (tau(z)0)^R == tau(z^R)0 on all words len <= 6
    from itertools import product
    for L in range(7):
        for tup in product(("0", "1", "2"), repeat=L):
            z = "".join(tup)
            assert (tau(z) + "0")[::-1] == tau(z[::-1]) + "0"
    print("PASS: palindrome reflection identity verified on all 3^0..3^6 words")
    print("ALL SUITES PASSED")


if __name__ == "__main__":
    main()
