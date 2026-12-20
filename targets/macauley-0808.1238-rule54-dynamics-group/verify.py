"""Pure-stdlib, zero-float, zero-ast.Div, zero-ast.Pow verification for
Macauley-McCammond-Mortveit (arXiv:0808.1238v2, J. Algebraic Combin. 2011),
Conjecture conj:54: G_54 ~= Alt_{2^n - 1} for all n >= 5.

Left action convention: (p o q)(x) = p(q(x)), [p, q] = p q p^{-1} q^{-1},
conj(p, q) = p q p^{-1}.
"""

from collections import deque


def fmt(x, n):
    return "".join(str((x >> i) & 1) for i in range(n))


def comp(p, q):
    return [p[x] for x in q]


def inv(p):
    r = [0] * len(p)
    for i, v in enumerate(p):
        r[v] = i
    return r


def comm(p, q):
    return comp(comp(p, q), comp(inv(p), inv(q)))


def conj(p, q):
    return comp(comp(p, q), inv(p))


def power(p, e):
    r = list(range(len(p)))
    for _ in range(e):
        r = comp(r, p)
    return r


def cycles(p):
    seen = [False] * len(p)
    cs = []
    for i in range(len(p)):
        if seen[i] or p[i] == i:
            seen[i] = True
            continue
        c = []
        j = i
        while not seen[j]:
            seen[j] = True
            c.append(j)
            j = p[j]
        cs.append(tuple(c))
    return cs


def make_F(n, i):
    l = (i - 1) % n
    r = (i + 1) % n
    bit = 1 << i
    bl = 1 << l
    br = 1 << r
    # Rule 54 = (00110110)_2: flip y_i iff y_{i-1} or y_{i+1} is 1
    out = []
    for x in range(1 << n):
        if (x & bl) or (x & br):
            out.append(x ^ bit)
        else:
            out.append(x)
    # Confirm against raw Wolfram rule 54 truth table!
    for x in range(1 << n):
        a = (x >> l) & 1
        b = (x >> i) & 1
        c = (x >> r) & 1
        idx = (a << 2) | (b << 1) | c
        new_b = (54 >> idx) & 1
        expected = (x & ~bit) | (new_b << i)
        assert out[x] == expected
    return out


def open_word_left(k, bL, bR, left_to_right_gens):
    # Apply generators left-to-right in left action: [g_k, ..., g_1] means g_k o ... o g_1
    M = 1 << k
    gens = []
    for i in range(k):
        p = []
        for x in range(M):
            l = (x >> (i - 1)) & 1 if i > 0 else bL
            r = (x >> (i + 1)) & 1 if i < k - 1 else bR
            p.append(x ^ (1 << i) if (l or r) else x)
        gens.append(p)
    res = list(range(M))
    for i in left_to_right_gens:
        res = comp(gens[i], res)
    return res


def test_identities_and_local_tables():
    # Verify (I1): [(p,q,r), (p,s,t)] = (p,q,s)
    # p=0, q=1, r=2, s=3, t=4
    a = [1, 2, 0, 3, 4]
    b = [3, 1, 2, 4, 0]
    assert cycles(comm(a, b)) == [(0, 1, 3)]

    # Verify (I2): [(a,b,c), (a,b,c')] = (a,b)(c,c')
    # a=0, b=1, c=2, c'=3
    p = [1, 2, 0, 3]
    q = [1, 3, 2, 0]
    assert sorted(cycles(comm(p, q))) == [(0, 1), (2, 3)]

    # Verify (I3): [(a,b)(c,c'), (a,b)(c,c'')] = (c,c',c'')
    # a=0, b=1, c=2, c'=3, c''=4
    v = [1, 0, 3, 2, 4]
    r = [1, 0, 4, 3, 2]
    assert cycles(comm(v, r)) == [(2, 3, 4)]

    # Verify Jordan |Y|=3 subcase gives all 8 3-cycles on {0,1,2,3}
    # alpha=(0,3,2), gamma=(0,1,2)
    alpha = [3, 1, 0, 2]
    gamma = [1, 2, 0, 3]
    gset = {tuple(range(4))}
    dq = deque([tuple(range(4))])
    while dq:
        u = list(dq.popleft())
        for g in (alpha, gamma):
            w = tuple(comp(g, u))
            if w not in gset:
                gset.add(w)
                dq.append(w)
    assert len(gset) == 12  # A_4!

    # Verify Lemma 2 Step 2b: L = (F_0 F_1)^3 under left action F_0 o F_1
    print("Lemma 2 Step 2b table for (F_a F_b)^3 (left action F_a o F_b):")
    for bL in (0, 1):
        for bR in (0, 1):
            p = power(open_word_left(2, bL, bR, [1, 0]), 3)
            cs = [tuple(fmt(v, 2) for v in c) for c in cycles(p)]
            print(f"  (bL={bL}, bR={bR}): {cs}")
            if (bL, bR) == (0, 0):
                assert cs == []
            elif (bL, bR) == (1, 0):
                assert len(cs) == 1 and len(cs[0]) == 4
            elif (bL, bR) == (0, 1):
                assert len(cs) == 1 and len(cs[0]) == 4
            else:
                assert sorted(len(c) for c in cs) == [2, 2]
                assert p[0] == 3  # 00 -> 11

    # Verify Lemma 3 Step 3a: (F_2 F_1 F_0)^8 under left action F_2 o F_1 o F_0
    print("Lemma 3 Step 3a table for F_2 F_1 F_0 and (F_2 F_1 F_0)^8:")
    for bL in (0, 1):
        for bR in (0, 1):
            p = open_word_left(3, bL, bR, [0, 1, 2])
            p8 = power(p, 8)
            cs = [tuple(fmt(v, 3) for v in c) for c in cycles(p)]
            c8 = [tuple(fmt(v, 3) for v in c) for c in cycles(p8)]
            print(f"  (bL={bL}, bR={bR}): shape={sorted(len(c) for c in cs)}, p={cs}, p^8={c8}")
            if (bL, bR) == (0, 0):
                assert len(c8) == 1 and len(c8[0]) == 3
                assert set(c8[0]) == {"110", "101", "011"}
            else:
                assert c8 == []


def test_step2c_algorithm(n, Fs):
    # Execute Step 2c explicitly on every x in X_n \ {e_0}
    L = power(comp(Fs[0], Fs[1]), 3)
    R = power(comp(Fs[0], Fs[n - 1]), 3)
    all_ones = (1 << n) - 1
    assert Fs[0][1] == 1 and L[1] == 1 and R[1] == 1
    for i in range(2, n - 1):
        assert Fs[i][1] == 1
    for x0 in range(2, 1 << n):
        x = x0
        # 1. Propagate 1s across 2..n-2
        changed = True
        while changed:
            changed = False
            for i in range(2, n - 1):
                if not ((x >> i) & 1) and (((x >> (i - 1)) & 1) or ((x >> (i + 1)) & 1)):
                    x = Fs[i][x]
                    changed = True
        for i in range(2, n - 1):
            assert (x >> i) & 1 == 1
        # 2. Force x_{n-1} = 1 via R
        steps = 0
        while not ((x >> (n - 1)) & 1):
            x = R[x]
            steps += 1
            assert steps <= 3
        for i in range(2, n - 1):
            assert (x >> i) & 1 == 1
        # 3. Force (x_0, x_1) = (1, 1) via F_0 and L
        if not ((x >> 1) & 1):
            if (x & 1):
                x = Fs[0][x]
            x = L[x]
        else:
            if not (x & 1):
                x = Fs[0][x]
        assert x == all_ones, (n, fmt(x0, n), fmt(x, n))


def test_all_n():
    for n in range(5, 13):
        Fs = [make_F(n, i) for i in range(n)]
        # Lemma 1: parity & fixed points
        for i in range(n):
            assert Fs[i][0] == 0
            assert comp(Fs[i], Fs[i]) == list(range(1 << n))
            cs = cycles(Fs[i])
            assert len(cs) == 3 * (1 << (n - 3))
            assert all(len(c) == 2 for c in cs)
            assert len(cs) % 2 == 0

        # Lemma 2: explicit Step 2c algorithm for 2-transitivity
        test_step2c_algorithm(n, Fs)

        # Lemma 3: exact 2-step pumping single 3-cycle
        # Under left action, g_i = (F_{i+2} o F_{i+1} o F_i)^8
        g0 = power(comp(comp(Fs[2], Fs[1]), Fs[0]), 8)
        g1 = power(comp(comp(Fs[3], Fs[2]), Fs[1]), 8)
        u1 = comm(g0, g1)
        if n == 5:
            s = u1
        elif n % 2 == 1:
            # Start at m=4: check u1^{-1} is (1100, 0110, 0101)
            s = inv(u1)
            # Check exact m-pinned triple structure
            cs = cycles(s)
            assert len(cs) == (1 << (n - 6)), (n, len(cs))
            for c in cs:
                assert len(c) == 3
                strs = sorted(fmt(v, n) for v in c)
                # Must have y_0..y_4 in {11000, 01100, 01010} and y_{n-1}=0
                assert set(st[:5] for st in strs) == {"11000", "01100", "01010"}, strs
                assert all(st[-1] == "0" for st in strs)
            m = 4
            while m <= n - 3:
                v = comm(s, conj(Fs[m], s))
                s = comm(v, conj(Fs[m + 1], v))
                m += 2
        else:
            # Even n >= 6: u2 = [u1, conj(F_3 o F_4, u1)] is a 5-pinned triple
            u2 = comm(u1, conj(comp(Fs[3], Fs[4]), u1))
            s = u2
            cs = cycles(s)
            assert len(cs) == (1 << max(0, n - 7)), (n, len(cs))
            for c in cs:
                assert len(c) == 3
                strs = sorted(fmt(v, n) for v in c)
                assert set(st[:6] for st in strs) == {"110000", "010100", "010010"}, strs
                assert all(st[-1] == "0" for st in strs)
            m = 5
            while m <= n - 3:
                v = comm(s, conj(Fs[m], s))
                s = comm(v, conj(Fs[m + 1], v))
                m += 2

        final_cs = cycles(s)
        assert len(final_cs) == 1 and len(final_cs[0]) == 3, (n, final_cs)
        assert s[0] == 0
        print(f"n={n:2d}: Lemma 1 (3*2^{n-3} trans.), Lemma 2 (all {(1<<n)-2} -> 1^n), Lemma 3 3-cycle={[fmt(x, n) for x in final_cs[0]]}: PASS")


if __name__ == "__main__":
    test_identities_and_local_tables()
    test_all_n()
    print("ALL CHECKS PASSED")
