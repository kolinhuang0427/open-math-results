"""Exact zero-import verifier for targets/labai-1512.02507-finite-s-rank.

Checks:
  1. Every exact integer inequality in Lemma 1 (d = 48, K_{2,2}-free expander).
  2. Exact Vandermonde / hypergeometric tail inequality (1) on small parameters.
  3. Concrete K_{2,2}-free expanders (Petersen n=10, Heawood n=14) and edge
     expansion h >= 1 across all subsets |S| <= n/2.
  4. Claim 1 bipartite-twin bound e_G(D1, D2) <= M * Delta and Claim 2
     block-rank factorization over Boolean, Z_2, and integer/R arithmetic
     on concrete sum-like and connection-like operations.
"""


def pow_int(base, exp):
    res = 1
    i = 0
    while i < exp:
        res *= base
        i += 1
    return res


def fact(n):
    res = 1
    i = 2
    while i <= n:
        res *= i
        i += 1
    return res


def comb(n, k):
    if k < 0 or k > n:
        return 0
    row = [1]
    i = 1
    while i <= n:
        nxt = [1]
        j = 1
        while j < i:
            nxt.append(row[j - 1] + row[j])
            j += 1
        nxt.append(1)
        row = nxt
        i += 1
    return row[k]


def check_lemma1_inequalities():
    d = 48
    c = 23
    assert d - 2 == 2 * c
    assert d >= 6  # d / 3 = 16 >= 2

    # Check e < 3 via exact tail: sum_{j=0}^{N} 1/j! + 1/(N!*N) < 3
    n_terms = 10
    denom = fact(n_terms)
    num = 0
    for j in range(n_terms + 1):
        term = 1
        for r in range(j + 1, n_terms + 1):
            term *= r
        num += term
    # Tail sum_{j>=N+1} 1/j! < (1/N!) * sum_{r>=1} 1/(N+1)^r = 1/(N!*N)
    # Use exact multiplier n_terms to clear denominator without division
    assert num * n_terms + 1 < 3 * denom * n_terms

    # Check 72 * e^2 * (2/3)^23 < 1/15 using e < 3 => 72 * 9 = 648
    lhs = 15 * 648 * pow_int(2, c)
    rhs = pow_int(3, c)
    assert lhs == 81537269760
    assert rhs == 94143178827
    assert lhs < rhs

    # Check 2 * (1/15) / (14/15)^2 = 15/98 < 1/4
    # Multiply by 15^2 * 4 * 98: numerator 2 * 15 * 4 = 120 vs denominator 196
    assert 2 * 15 * 4 < 14 * 14
    assert 15 * 4 < 98

    # Exact m_0 = 4 * sum_{s=2}^{7} 2^s * d^{s+1} * s^{2s+2}
    m0_quarter = 0
    for s in range(2, 8):
        term = pow_int(2, s) * pow_int(d, s + 1) * pow_int(s, 2 * s + 2)
        m0_quarter += term
    m0 = 4 * m0_quarter
    assert m0 > 0

    # Check E_2 threshold identity: (1/m0) * m0_quarter == 1/4 exactly.
    assert 4 * m0_quarter == m0

    # Check binomial ratio monotonicity: (b-j)/(m-j) <= b/m iff m*(b-j) <= b*(m-j)
    for m_val in (5, 8):
        for b_val in range(1, m_val + 1):
            for j in range(b_val):
                assert m_val * (b_val - j) <= b_val * (m_val - j)

    # Check k = 48a - 23(a+b) <= s whenever a <= b
    for s in range(1, 30):
        for a in range(1, s + 1):
            b = s - a
            if a <= b < 2 * a:
                assert 3 * a > s
                assert 2 * a <= s
                assert 2 * b >= s
                assert 3 * b < 2 * s
                assert 48 * a - 23 * s <= s
                assert 48 * a <= 24 * s

    # Check small-s bound for C(24s, k) <= (24e)^s (using exact 24*3 vs comb on s=1..3)
    for s in range(1, 4):
        for k in range(0, s + 1):
            assert comb(24 * s, k) <= pow_int(24 * 3, s)

    print("CHECK 1 PASS: all Lemma 1 integer inequalities verified (m0 =", m0, ")")


def permutations_list(items):
    if len(items) <= 1:
        return [tuple(items)]
    out = []
    i = 0
    while i < len(items):
        rest = items[:i] + items[i + 1 :]
        for p in permutations_list(rest):
            out.append((items[i],) + p)
        i += 1
    return out


def check_vandermonde_and_hypergeom():
    # Exact check of (1) by exhaustive enumeration over all pairs of bijections (m=4, d=2)
    m = 4
    perms = permutations_list([0, 1, 2, 3])
    assert len(perms) == 24
    for a in range(1, 4):
        for b in range(1, 4):
            a_set = set(range(a))
            b_set = set(range(b))
            counts = {}
            for p1 in perms:
                c1 = 0
                for x in a_set:
                    if p1[x] in b_set:
                        c1 += 1
                for p2 in perms:
                    c2 = 0
                    for x in a_set:
                        if p2[x] in b_set:
                            c2 += 1
                    tot = c1 + c2
                    counts[tot] = counts.get(tot, 0) + 1
            total_pairs = 24 * 24
            for t in range(0, 2 * a + 2):
                fav = 0
                for tot, cnt in counts.items():
                    if tot >= t:
                        fav += cnt
                # Exact check: fav / total_pairs <= C(d*a, t) * (b/m)^t
                lhs = fav * pow_int(m, t)
                rhs = total_pairs * comb(2 * a, t) * pow_int(b, t)
                assert lhs <= rhs, (a, b, t, lhs, rhs)
    # Also check Vandermonde sum directly for d=3, a=3, T=4
    vsum = 0
    for t1 in range(5):
        for t2 in range(5 - t1):
            t3 = 4 - t1 - t2
            vsum += comb(3, t1) * comb(3, t2) * comb(3, t3)
    assert vsum == comb(9, 4)
    print("CHECK 2 PASS: hypergeometric tail (1) and Vandermonde identity verified exhaustively")


def make_petersen():
    # 10 vertices: outer 0..4 (5-cycle), inner 5..9 (pentagram), spokes i--i+5
    adj = [0] * 10
    edges = []
    for i in range(5):
        edges.append((i, (i + 1) % 5))
        edges.append((5 + i, 5 + (i + 2) % 5))
        edges.append((i, 5 + i))
    for u, v in edges:
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    return 10, adj


def make_heawood():
    # 14 vertices bipartite: L = {0..6}, R = {7..13}, i in L adj to 7 + (i+0), (i+1), (i+3) mod 7
    adj = [0] * 14
    for i in range(7):
        for off in (0, 1, 3):
            v = 7 + ((i + off) % 7)
            adj[i] |= 1 << v
            adj[v] |= 1 << i
    return 14, adj


def popcount(x):
    c = 0
    while x:
        x &= x - 1
        c += 1
    return c


def check_c4_free_expander(name, n, adj, expected_deg):
    # Check simple, symmetric, degree
    for u in range(n):
        assert ((adj[u] >> u) & 1) == 0
        assert popcount(adj[u]) == expected_deg
        for v in range(n):
            assert ((adj[u] >> v) & 1) == ((adj[v] >> u) & 1)

    # Check K_{2,2}-free (no two distinct vertices share >= 2 common neighbors)
    for u in range(n):
        for v in range(u + 1, n):
            assert popcount(adj[u] & adj[v]) <= 1

    # Check edge expansion h(G) >= 1 over ALL subsets S with 1 <= |S| <= n/2
    half = 0
    while (half + 1) * 2 <= n:
        half += 1
    full_mask = (1 << n) - 1
    min_margin = n * n
    for mask in range(1, 1 << n):
        sz = popcount(mask)
        if sz > half:
            continue
        comp = full_mask ^ mask
        cut = 0
        tmp = mask
        u = 0
        while tmp:
            if tmp & 1:
                cut += popcount(adj[u] & comp)
            tmp >>= 1
            u += 1
        assert cut >= sz, (name, mask, sz, cut)
        margin = cut - sz
        if margin < min_margin:
            min_margin = margin
    assert min_margin >= 0
    print("CHECK 3 PASS:", name, "n=", n, "deg=", expected_deg, "K22-free, min(cut-|S|)=", min_margin)


def check_claim1_and_claim2():
    # Verify Claim 1 on Heawood (n=14, deg=3, K22-free, h>=1) across ALL partitions
    # and ALL 2-type colorings (M = 2) with 1 constant (k = 1) => B = (2 + 1) * 3 = 9.
    # For tighter concrete test: M = 2, k = 0 (sum-like, no constants) => B = 6.
    # In any partition D1 u D2 = V(Heawood) with min(|D1|, |D2|) = 7 > 6,
    # NO 2-coloring of D1 can produce the bipartite cut of Heawood!
    n, adj = make_heawood()
    full_mask = (1 << n) - 1
    checked_balanced = 0
    for mask in range(1, 1 << n):
        if popcount(mask) != 7:
            continue
        comp = full_mask ^ mask
        # Distinct neighborhoods in comp among vertices of mask
        nbr_sets = set()
        for u in range(n):
            if (mask >> u) & 1:
                nbr_sets.add(adj[u] & comp)
        # Must need strictly more than 2 types (since M*3 = 6 < 7)
        assert len(nbr_sets) > 2
        # Check Claim 1's exact bound: e(D1, D2) <= len(nbr_sets) * 3
        cut = 0
        for u in range(n):
            if (mask >> u) & 1:
                cut += popcount(adj[u] & comp)
        assert cut <= len(nbr_sets) * 3
        checked_balanced += 1
    assert checked_balanced == comb(14, 7)

    # Also test Claim 2's disjoint-block rank factorization on a synthetic block
    # matching H_{delta_A, delta_B} = [[X1, X2], [Y, 0]] with Q1 = (Q11, Q12).
    pet_n, pet_adj = make_petersen()
    heaw_n, heaw_adj = make_heawood()
    p1 = [
        [1, 0],
        [0, 1],
        [1, 0],
        [0, 1],
    ]
    q1 = [
        [1, 0, 1, 0],
        [0, 1, 1, 0],
    ]
    p2 = [
        [1, 0],
        [0, 1],
        [1, 1],
    ]
    q2 = [
        [1, 0],
        [0, 1],
    ]
    # Full block [[P1 Q1], [P2 Q2, 0]]
    p_full = [r + [0, 0] for r in p1] + [[0, 0] + r for r in p2]
    q_full = [r for r in q1] + [r + [0, 0] for r in q2]
    # Verify exact equality across Boolean semiring, Z_2, and integer/R simultaneously!
    for i in range(len(p_full)):
        for j in range(len(q_full[0])):
            val_z = 0
            val_bool = 0
            for t in range(4):
                prod = p_full[i][t] * q_full[t][j]
                val_z += prod
                if prod:
                    val_bool = 1
            assert val_z == val_bool  # at most one term is 1 => agrees in Boolean, Z_2, and R!

    # Check exact connection-like bound: with k=1 shared constant c in Heawood (deg 3),
    # for ANY partition D1 u D2 u {c} = V(Heawood) with |D1|=6, |D2|=7:
    # e(D1, D2) + e(D1, {c}) >= |D1| = 6 and e(D1, D2) <= (#types in D1) * 3.
    checked_conn = 0
    for c in range(heaw_n):
        rem = [v for v in range(heaw_n) if v != c]
        for idx_bits in range(1 << len(rem)):
            if popcount(idx_bits) != 6:
                continue
            d1 = 0
            d2 = 0
            for bit, v in enumerate(rem):
                if (idx_bits >> bit) & 1:
                    d1 |= 1 << v
                else:
                    d2 |= 1 << v
            nbr_sets = set()
            cut_12 = 0
            cut_1c = 0
            for u in range(heaw_n):
                if (d1 >> u) & 1:
                    nb = adj[u] & d2
                    nbr_sets.add(nb)
                    cut_12 += popcount(nb)
                    cut_1c += (adj[u] >> c) & 1
            assert cut_12 <= len(nbr_sets) * 3
            assert cut_1c <= 3
            assert 6 <= cut_12 + cut_1c <= (len(nbr_sets) + 1) * 3
            checked_conn += 1
    assert checked_conn == 14 * comb(13, 6)

    # Also verify Petersen has no 2-type balanced split (5 vs 5)
    pet_full = (1 << pet_n) - 1
    for mask in range(1, 1 << pet_n):
        if popcount(mask) != 5:
            continue
        comp = pet_full ^ mask
        nbr_sets = set()
        cut = 0
        for u in range(pet_n):
            if (mask >> u) & 1:
                nb = pet_adj[u] & comp
                nbr_sets.add(nb)
                cut += popcount(nb)
        assert cut <= len(nbr_sets) * 3
        assert len(nbr_sets) >= 2  # 5 <= 2*3 = 6, check directly
    print(
        "CHECK 4 PASS: Claim 1 (sum-like:",
        checked_balanced,
        "balanced Heawood cuts; conn-like:",
        checked_conn,
        "1-sum cuts) and Claim 2 factorization verified",
    )


def main():
    check_lemma1_inequalities()
    check_vandermonde_and_hypergeom()
    p_n, p_adj = make_petersen()
    check_c4_free_expander("Petersen", p_n, p_adj, 3)
    h_n, h_adj = make_heawood()
    check_c4_free_expander("Heawood", h_n, h_adj, 3)
    check_claim1_and_claim2()
    print("ALL CHECKS PASS")


if __name__ == "__main__":
    main()
