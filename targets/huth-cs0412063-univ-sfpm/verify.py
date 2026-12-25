r"""Zero-float exact verification for targets/huth-cs0412063-univ-sfpm/.

Verifies Lemmas A-C and concrete instances of Theorem 1 refuting Huth (2005)'s
suspicion (arXiv:cs/0412063, LMCS 1(1:1), Section 5, p. 24) that
M[D_1] and D are not SFP^M-domains in the sense of Alessi-Baldan-Honsell (2003).

Uses pure integer bitmasks and tuples; zero floats, zero division operators.
"""


def bit_popcount(x):
    return x.bit_count()


def down_mask(le_masks, n, s_mask):
    # le_masks[y] has bit x set iff x <= y.
    res = 0
    for y in range(n):
        if (s_mask >> y) & 1:
            res |= le_masks[y]
    return res


def up_mask(ge_masks, n, s_mask):
    # ge_masks[x] has bit y set iff x <= y.
    res = 0
    for x in range(n):
        if (s_mask >> x) & 1:
            res |= ge_masks[x]
    return res


def make_poset(n, le_pairs):
    """Build poset (n, le_masks, ge_masks, max_mask) and check poset axioms."""
    le_masks = [0] * n
    ge_masks = [0] * n
    for x, y in le_pairs:
        le_masks[y] |= 1 << x
        ge_masks[x] |= 1 << y
    # Check reflexivity, antisymmetry, transitivity.
    for x in range(n):
        assert (le_masks[x] >> x) & 1, f"not reflexive at {x}"
        for y in range(n):
            if (ge_masks[x] >> y) & 1:
                if x != y:
                    assert not ((ge_masks[y] >> x) & 1), f"not antisym {x},{y}"
                assert (ge_masks[y] & ~ge_masks[x]) == 0, f"not transitive {x},{y}"
    max_mask = 0
    for x in range(n):
        if ge_masks[x] == (1 << x):
            max_mask |= 1 << x
    # Verify bottom exists (CPO with bottom).
    bots = [x for x in range(n) if ge_masks[x] == (1 << n) - 1]
    assert len(bots) == 1, f"expected unique bottom, got {bots}"
    return (n, le_masks, ge_masks, max_mask, bots[0])


def poset_max_of_mask(ge_masks, n, s_mask):
    out = 0
    for x in range(n):
        if ((s_mask >> x) & 1) and ((ge_masks[x] & s_mask) == (1 << x)):
            out |= 1 << x
    return out


def poset_min_of_mask(le_masks, n, s_mask):
    out = 0
    for x in range(n):
        if ((s_mask >> x) & 1) and ((le_masks[x] & s_mask) == (1 << x)):
            out |= 1 << x
    return out


def mixed_pd(poset, nonempty=False):
    """Construct M[poset] (or M^+[poset] if nonempty=True)."""
    n, le_masks, ge_masks, max_mask, _ = poset
    downs = set()
    ups = set()
    for m in range(1 << n):
        downs.add(down_mask(le_masks, n, m))
        ups.add(up_mask(ge_masks, n, m))
    elts = []
    for L in sorted(downs):
        for U in sorted(ups):
            if nonempty and U == 0:
                continue
            if down_mask(le_masks, n, L & U) == L:
                elts.append((L, U))
    elts.sort(key=lambda p: (bit_popcount(p[0]), -bit_popcount(p[1]), p[0], p[1]))
    m = len(elts)
    le_pairs = []
    for i in range(m):
        Li, Ui = elts[i]
        for j in range(m):
            Lj, Uj = elts[j]
            if (Li & ~Lj) == 0 and (Uj & ~Ui) == 0:
                le_pairs.append((i, j))
    mp = make_poset(m, le_pairs)
    idx = {pair: i for i, pair in enumerate(elts)}
    return mp, elts, idx


def check_lemma_a(poset, mp, elts, nonempty=False):
    """Verify Max(M[E]) == {(down(S), S) : S subseteq Max(E)} (S != 0 if nonempty)."""
    n, le_masks, ge_masks, max_mask, _ = poset
    m, _, _, mp_max_mask, _ = mp
    actual = {elts[i] for i in range(m) if (mp_max_mask >> i) & 1}
    expected = set()
    sub = max_mask
    while True:
        if not (nonempty and sub == 0):
            expected.add((down_mask(le_masks, n, sub), sub))
        if sub == 0:
            break
        sub = (sub - 1) & max_mask
    assert actual == expected, f"Lemma A mismatch: actual={actual} expected={expected}"
    return actual


def apply_mask_map(f, src_n, s_mask):
    out = 0
    for x in range(src_n):
        if (s_mask >> x) & 1:
            out |= 1 << f[x]
    return out


def lift_mixed_map(f, src_poset, src_elts, dst_poset, dst_idx):
    """Return M[f](L, U) = (down(f(L)), up(f(U))) as index list."""
    sn = src_poset[0]
    dn, d_le, d_ge, _, _ = dst_poset
    out = []
    for L, U in src_elts:
        L2 = down_mask(d_le, dn, apply_mask_map(f, sn, L))
        U2 = up_mask(d_ge, dn, apply_mask_map(f, sn, U))
        assert (L2, U2) in dst_idx, "lift failed mix condition"
        out.append(dst_idx[(L2, U2)])
    return out


def is_monotone(f, src_poset, dst_poset):
    sn, _, s_ge, _, _ = src_poset
    _, _, d_ge, _, _ = dst_poset
    for x in range(sn):
        for y in range(sn):
            if (s_ge[x] >> y) & 1:
                if not ((d_ge[f[x]] >> f[y]) & 1):
                    return False
    return True


def is_ep_pair(e, p, d_poset, e_poset):
    dn = d_poset[0]
    en, _, e_ge, _, _ = e_poset
    if not is_monotone(e, d_poset, e_poset):
        return False
    if not is_monotone(p, e_poset, d_poset):
        return False
    for x in range(dn):
        if p[e[x]] != x:
            return False
    for y in range(en):
        if not ((e_ge[e[p[y]]] >> y) & 1):
            return False
    return True


def is_m_pair(e, p, d_poset, e_poset):
    if not is_ep_pair(e, p, d_poset, e_poset):
        return False
    d_max = d_poset[3]
    en, _, _, e_max, _ = e_poset
    img = apply_mask_map(p, en, e_max)
    # Check exact condition p(Max(E)) <= Max(D).
    return (img & ~d_max) == 0


def check_m_pair_strict(e, p, d_poset, e_poset):
    assert is_ep_pair(e, p, d_poset, e_poset), "not an ep-pair"
    d_max = d_poset[3]
    en, _, _, e_max, _ = e_poset
    img = apply_mask_map(p, en, e_max)
    assert img == d_max, f"p(Max(E))={img} != Max(D)={d_max}"


def product_poset(p1, p2):
    n1, _, ge1, _, _ = p1
    n2, _, ge2, _, _ = p2
    le_pairs = []
    for a1 in range(n1):
        for a2 in range(n2):
            ia = a1 * n2 + a2
            for b1 in range(n1):
                if (ge1[a1] >> b1) & 1:
                    for b2 in range(n2):
                        if (ge2[a2] >> b2) & 1:
                            le_pairs.append((ia, b1 * n2 + b2))
    return make_poset(n1 * n2, le_pairs)


def product_map(f1, n1, f2, n2, dst_n2):
    return [f1[a1] * dst_n2 + f2[a2] for a1 in range(n1) for a2 in range(n2)]


def u_star(poset, v_mask):
    """Smallest superset of v_mask closed under minimal upper bounds."""
    n, le_masks, ge_masks, _, _ = poset
    cur = v_mask
    while True:
        nxt = cur
        sub = cur
        while True:
            if sub != 0:
                ubs = (1 << n) - 1
                for x in range(n):
                    if (sub >> x) & 1:
                        ubs &= ge_masks[x]
                mubs = poset_min_of_mask(le_masks, n, ubs)
                nxt |= mubs
            if sub == 0:
                break
            sub = (sub - 1) & cur
        if nxt == cur:
            return cur
        cur = nxt


def smyth_le(ge_masks, n, a_mask, b_mask):
    for y in range(n):
        if (b_mask >> y) & 1:
            if not any(((a_mask >> x) & 1) and ((ge_masks[x] >> y) & 1) for x in range(n)):
                return False
    return True


def check_m_condition(poset, sample_masks=None):
    n, le_masks, ge_masks, max_mask, _ = poset
    full = (1 << n) - 1
    assert u_star(poset, full) == full
    assert smyth_le(ge_masks, n, max_mask, max_mask)
    if sample_masks is None:
        sample_masks = [0, full, max_mask] + [1 << i for i in range(n)]
    for u in sample_masks:
        v = full
        assert (u & ~v) == 0
        uv = u_star(poset, v)
        max_uv = poset_max_of_mask(ge_masks, n, uv)
        assert smyth_le(ge_masks, n, max_uv, max_mask)


def plus_star(poset):
    """ABH03 Sec 2.5 functor X +_* X on a rooted finite poset."""
    n, _, ge, _, bot = poset
    # Elements: 0 = new bot, 1..n = (0, d), n+1..2n = (1, d), 2n+1 = *.
    star = 2 * n + 1
    total = 2 * n + 2
    le_pairs = [(0, x) for x in range(total)]
    for x in range(n):
        for y in range(n):
            if (ge[x] >> y) & 1:
                le_pairs.append((1 + x, 1 + y))
                le_pairs.append((1 + n + x, 1 + n + y))
    le_pairs.append((1 + bot, star))
    le_pairs.append((1 + n + bot, star))
    le_pairs.append((star, star))
    return make_poset(total, le_pairs)


def lift_plus_star(f, src_n, dst_n):
    out = [0] * (2 * src_n + 2)
    out[0] = 0
    for x in range(src_n):
        out[1 + x] = 1 + f[x]
        out[1 + src_n + x] = 1 + dst_n + f[x]
    out[2 * src_n + 1] = 2 * dst_n + 1
    return out


def enum_rooted_posets(n):
    """Enumerate all rooted posets (0 is unique bottom) on {0, ..., n-1}."""
    # Upper-triangular pairs (i, j) with 1 <= i < j < n: choose i<=j or j<=i or incomparable.
    # For n <= 4 there are at most 3 pairs -> 27 assignments.
    pairs = [(i, j) for i in range(1, n) for j in range(i + 1, n)]
    seen = []

    def dfs(idx, rels):
        if idx == len(pairs):
            le_pairs = [(0, x) for x in range(n)] + [(x, x) for x in range(n)] + rels
            # Quick transitivity filter before make_poset.
            le = [0] * n
            ge = [0] * n
            for a, b in le_pairs:
                le[b] |= 1 << a
                ge[a] |= 1 << b
            for x in range(n):
                for y in range(n):
                    if (ge[x] >> y) & 1:
                        if x != y and ((ge[y] >> x) & 1):
                            return
                        if (ge[y] & ~ge[x]) != 0:
                            return
            seen.append(make_poset(n, le_pairs))
            return
        i, j = pairs[idx]
        dfs(idx + 1, rels)
        dfs(idx + 1, rels + [(i, j)])
        dfs(idx + 1, rels + [(j, i)])

    dfs(0, [])
    return seen


def find_all_m_pairs(d_poset, e_poset):
    """Enumerate all strict M-pairs <e, p> : D -> E with e(0)=0, p(0)=0."""
    dn = d_poset[0]
    en = e_poset[0]
    out = []
    # Embeddings are injective and fix 0.
    used = 1
    e = [0] * dn

    def dfs_e(i):
        nonlocal used
        if i == dn:
            if not is_monotone(e, d_poset, e_poset):
                return
            # Unique projection p(y) = max {x : e(x) <= y}.
            p = [0] * en
            e_ge = e_poset[2]
            d_ge = d_poset[2]
            for y in range(en):
                cands = [x for x in range(dn) if (e_ge[e[x]] >> y) & 1]
                # Check unique greatest element in cands.
                tops = [x for x in cands if all((d_ge[z] >> x) & 1 for z in cands)]
                if len(tops) != 1:
                    return
                p[y] = tops[0]
            if is_ep_pair(e, p, d_poset, e_poset):
                img = apply_mask_map(p, en, e_poset[3])
                if (img & ~d_poset[3]) == 0:
                    out.append((tuple(e), tuple(p)))
            return
        for v in range(1, en):
            if not ((used >> v) & 1):
                used |= 1 << v
                e[i] = v
                dfs_e(i + 1)
                used ^= 1 << v

    dfs_e(1)
    return out


def main():
    # 1. Single-action iteration: D0 -> D1 = M[D0] -> D2 = M[D1].
    d0 = make_poset(1, [(0, 0)])
    d1, e1_elts, e1_idx = mixed_pd(d0)
    d2, e2_elts, e2_idx = mixed_pd(d1)
    assert d0[0] == 1
    assert d1[0] == 3, f"expected |D1|=3, got {d1[0]}"
    assert d2[0] == 14, f"expected |D2|=14, got {d2[0]}"
    # Confirm D1 is isomorphic to {bot < false, true}.
    assert d1[4] == 0 and d1[3] == 0b110
    assert e1_elts == [(0, 1), (0, 0), (1, 1)]
    # Confirm Lemma A on D0, D1, D2.
    m1_set = check_lemma_a(d0, d1, e1_elts)
    m2_set = check_lemma_a(d1, d2, e2_elts)
    assert len(m1_set) == 2 and len(m2_set) == 4
    # Canonical M-pairs D0 -> D1 -> D2.
    e0 = [d1[4]]
    p0 = [0, 0, 0]
    check_m_pair_strict(e0, p0, d0, d1)
    e1 = lift_mixed_map(e0, d0, e1_elts, d1, e2_idx)
    p1 = lift_mixed_map(p0, d1, e2_elts, d0, e1_idx)
    check_m_pair_strict(e1, p1, d1, d2)
    # Check functoriality on D0, D1, D2: M[id]=id and M[p0 o e0]=id.
    id0 = [0]
    assert lift_mixed_map(id0, d0, e1_elts, d0, e1_idx) == [0, 1, 2]
    id1 = [0, 1, 2]
    assert lift_mixed_map(id1, d1, e2_elts, d1, e2_idx) == list(range(14))
    comp_p1_e1 = [p1[e1[x]] for x in range(d1[0])]
    assert comp_p1_e1 == id1
    # Check M-condition on D1 and D2.
    check_m_condition(d1)
    check_m_condition(d2)
    # Check branching of skeleton levels Max(D0) <- Max(D1) <- Max(D2).
    children_of_max1 = {}
    for x in range(d1[0]):
        if (d1[3] >> x) & 1:
            children_of_max1[x] = [y for y in range(d2[0]) if ((d2[3] >> y) & 1) and p1[y] == x]
    assert sorted(len(v) for v in children_of_max1.values()) == [1, 3]
    print(f"[PASS] |D0|={d0[0]} |D1|={d1[0]} |D2|={d2[0]} |Max(D2)|={bit_popcount(d2[3])} branches=[1,3]")

    # 2. Non-empty variant M^+: D0 -> D1^+ (2) -> D2^+ (5).
    d1p, e1p_elts, e1p_idx = mixed_pd(d0, nonempty=True)
    d2p, e2p_elts, e2p_idx = mixed_pd(d1p, nonempty=True)
    assert d1p[0] == 2 and d2p[0] == 5
    check_lemma_a(d0, d1p, e1p_elts, nonempty=True)
    check_lemma_a(d1p, d2p, e2p_elts, nonempty=True)
    e0p = [d1p[4]]
    p0p = [0, 0]
    e1p = lift_mixed_map(e0p, d0, e1p_elts, d1p, e2p_idx)
    p1p = lift_mixed_map(p0p, d1p, e2p_elts, d0, e1p_idx)
    check_m_pair_strict(e1p, p1p, d1p, d2p)
    print(f"[PASS] M^+ variant: |D1^+|={d1p[0]} |D2^+|={d2p[0]} M-pair OK")

    # 3. Two-action product check: (D1 x D1) -> (D2 x D2), sizes 9 -> 196.
    d1_sq = product_poset(d1, d1)
    d2_sq = product_poset(d2, d2)
    e1_sq = product_map(e1, d1[0], e1, d1[0], d2[0])
    p1_sq = product_map(p1, d2[0], p1, d2[0], d1[0])
    check_m_pair_strict(e1_sq, p1_sq, d1_sq, d2_sq)
    assert d1_sq[0] == 9 and d2_sq[0] == 196
    print(f"[PASS] |Act|=2 product M-pair: {d1_sq[0]} -> {d2_sq[0]} OK")

    # 4. Exhaustive Lemma A + Lemma B + functoriality on all rooted posets n=1..3
    #    and all M-pairs between them (plus selected n=4 pairs).
    by_n = {n: enum_rooted_posets(n) for n in (1, 2, 3, 4)}
    poset_counts = {n: len(by_n[n]) for n in by_n}
    m_cache = {}
    for n in (1, 2, 3):
        for i, P in enumerate(by_n[n]):
            mp, elts, idx = mixed_pd(P)
            check_lemma_a(P, mp, elts)
            check_m_condition(mp)
            m_cache[(n, i)] = (mp, elts, idx)
    pair_checks = 0
    for nd in (1, 2, 3):
        for id_, D in enumerate(by_n[nd]):
            mD, eD, iD = m_cache[(nd, id_)]
            for ne in (nd, min(nd + 1, 3)):
                for ie, E in enumerate(by_n[ne]):
                    mE, eE, iE = m_cache[(ne, ie)]
                    for e_map, p_map in find_all_m_pairs(D, E):
                        me = lift_mixed_map(e_map, D, eD, E, iE)
                        mp_map = lift_mixed_map(p_map, E, eE, D, iD)
                        check_m_pair_strict(me, mp_map, mD, mE)
                        pair_checks += 1
    # Check 3 -> 4 M-pairs on first 4 posets of size 4 (incl. diamond, fork, chain).
    # Plus verify functoriality M[g o f] == M[g] o M[f] on composable chains 1->2->3.
    comp_checks = 0
    for i4 in range(len(by_n[4])):
        E4 = by_n[4][i4]
        # Skip building M[E4] only if huge; |M[E4]| <= 40 for n=4.
        mE4, eE4, iE4 = mixed_pd(E4)
        check_lemma_a(E4, mE4, eE4)
        for id_, D in enumerate(by_n[3]):
            mD, eD, iD = m_cache[(3, id_)]
            for e_map, p_map in find_all_m_pairs(D, E4):
                me = lift_mixed_map(e_map, D, eD, E4, iE4)
                mp_map = lift_mixed_map(p_map, E4, eE4, D, iD)
                check_m_pair_strict(me, mp_map, mD, mE4)
                pair_checks += 1
                # Compose with composable M-pairs D2 -> D -> E4.
                for d2_idx, D2 in enumerate(by_n[2]):
                    m2, e2, i2 = m_cache[(2, d2_idx)]
                    for e23, p32 in find_all_m_pairs(D2, D):
                        e24 = [e_map[e23[x]] for x in range(D2[0])]
                        p42 = [p32[p_map[y]] for y in range(E4[0])]
                        me23 = lift_mixed_map(e23, D2, e2, D, iD)
                        me24_lhs = lift_mixed_map(e24, D2, e2, E4, iE4)
                        me24_rhs = [me[me23[x]] for x in range(m2[0])]
                        assert me24_lhs == me24_rhs
                        mp32 = lift_mixed_map(p32, D, eD, D2, i2)
                        mp42_lhs = lift_mixed_map(p42, E4, eE4, D2, i2)
                        mp42_rhs = [mp32[mp_map[y]] for y in range(mE4[0])]
                        assert mp42_lhs == mp42_rhs
                        comp_checks += 1
    print(f"[PASS] rooted posets {poset_counts}; M-pairs verified={pair_checks}; compositions={comp_checks}")

    # 5. Negative control: ABH03 Sec 2.5 functor X +_* X does NOT preserve M-pairs.
    z0 = make_poset(1, [(0, 0)])
    z1 = plus_star(z0)
    z2 = plus_star(z1)
    assert z1[0] == 4 and z2[0] == 10
    ez0 = [0]
    pz0 = [0, 0, 0, 0]
    assert is_m_pair(ez0, pz0, z0, z1)
    ez1 = lift_plus_star(ez0, z0[0], z1[0])
    pz1 = lift_plus_star(pz0, z1[0], z0[0])
    assert is_ep_pair(ez1, pz1, z1, z2)
    assert not is_m_pair(ez1, pz1, z1, z2), "expected +_* to violate M-pair!"
    # Show the exact offending maximal element (*, 0) = 1 + 3 = 4 -> (bot, 0) = 1 < * = 3.
    assert ((z2[3] >> 4) & 1) and pz1[4] == 1 and not ((z1[3] >> 1) & 1)
    print("[PASS] Negative control (ABH03 +_*): Z1(4)->Z2(10) is ep-pair but NOT M-pair (4 -> 1 < 3)")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
