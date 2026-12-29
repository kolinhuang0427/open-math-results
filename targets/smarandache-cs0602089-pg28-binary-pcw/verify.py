"""Zero-import, zero-float, exact-integer verifier for Smarandache-Vontobel
(arXiv:cs/0602089v1, L1562-1567): {0,1} minimal pseudo-codeword counterexample
in PG(2, 8).
"""


def gf8_mul(a, b):
    # F_8 = F_2[alpha] / (alpha^3 + alpha + 1), poly = 0b1011
    r = 0
    x = a
    y = b
    while y:
        if y & 1:
            r ^= x
        y >>= 1
        x <<= 1
        if x & 8:
            x ^= 11
    return r


def verify_gf8():
    # Verify irreducible polynomial alpha^3 + alpha + 1 has no root in F_2
    assert (0 ^ 0 ^ 1) != 0
    assert (1 ^ 1 ^ 1) != 0
    # Verify commutativity, distributivity, associativity, and multiplicative inverses
    for a in range(8):
        assert gf8_mul(a, 0) == 0
        assert gf8_mul(a, 1) == a
        for b in range(8):
            assert gf8_mul(a, b) == gf8_mul(b, a)
            for c in range(8):
                assert gf8_mul(gf8_mul(a, b), c) == gf8_mul(a, gf8_mul(b, c))
                assert gf8_mul(a, b ^ c) == (gf8_mul(a, b) ^ gf8_mul(a, c))
    for a in range(1, 8):
        invs = [b for b in range(1, 8) if gf8_mul(a, b) == 1]
        assert len(invs) == 1


def build_pg28():
    pts = []
    for b in range(8):
        for c in range(8):
            pts.append((1, b, c))
    for c in range(8):
        pts.append((0, 1, c))
    pts.append((0, 0, 1))
    assert len(pts) == 73
    assert len(set(pts)) == 73

    lines = []
    pt_masks = [0] * 73
    for li, l in enumerate(pts):
        mem = []
        for pi, p in enumerate(pts):
            val = gf8_mul(l[0], p[0]) ^ gf8_mul(l[1], p[1]) ^ gf8_mul(l[2], p[2])
            if val == 0:
                mem.append(pi)
                pt_masks[pi] |= 1 << li
        assert len(mem) == 9
        lines.append(mem)
    assert len(lines) == 73

    # Verify every point lies on 9 lines
    for pi in range(73):
        deg = 0
        m = pt_masks[pi]
        while m:
            deg += m & 1
            m >>= 1
        assert deg == 9

    # Verify any two distinct points lie on exactly 1 line
    for i in range(73):
        for j in range(i + 1, 73):
            common = pt_masks[i] & pt_masks[j]
            assert common != 0 and (common & (common - 1)) == 0

    # Verify any two distinct lines meet in exactly 1 point
    line_masks = []
    for mem in lines:
        lm = 0
        for pi in mem:
            lm |= 1 << pi
        line_masks.append(lm)
    for i in range(73):
        for j in range(i + 1, 73):
            common = line_masks[i] & line_masks[j]
            assert common != 0 and (common & (common - 1)) == 0

    return pts, lines, line_masks


def rank_f2(masks):
    basis = {}
    for m in masks:
        x = m
        while x:
            lsb = x & -x
            if lsb in basis:
                x ^= basis[lsb]
            else:
                basis[lsb] = x
                break
    return len(basis)


def check_local_polytope_scaled_12(line_pts, w_vec):
    # Verify 12 * ((1/3) * w_vec) = 4 * w_vec restricted to line_pts is a sum of
    # even-weight {0,1}-vectors with nonnegative integer weights summing to 12.
    supp = [p for p in line_pts if w_vec[p] == 1]
    for p in line_pts:
        assert w_vec[p] in (0, 1)
    s = len(supp)
    acc = {}
    total_wt = 0
    if s == 0:
        acc[0] = 12
        total_wt = 12
    elif s in (2, 4, 6):
        mask = 0
        for p in supp:
            mask |= 1 << p
        acc[mask] = 4
        acc[0] = 8
        total_wt = 12
    elif s == 3:
        for drop in supp:
            mask = 0
            for p in supp:
                if p != drop:
                    mask |= 1 << p
            acc[mask] = acc.get(mask, 0) + 2
            total_wt += 2
        assert total_wt == 6
        acc[0] = 6
        total_wt = 12
    elif s == 5:
        for drop in supp:
            mask = 0
            for p in supp:
                if p != drop:
                    mask |= 1 << p
            acc[mask] = acc.get(mask, 0) + 1
            total_wt += 1
        assert total_wt <= 12
        acc[0] = 12 - total_wt
        total_wt = 12
    else:
        raise AssertionError("Unexpected secant size: " + str(s))

    assert total_wt == 12
    for mask, wt in acc.items():
        assert wt >= 0
        # Verify mask is an even-weight subset of line_pts
        pop = 0
        m = mask
        while m:
            pop += m & 1
            m >>= 1
        assert (pop & 1) == 0
    for p in line_pts:
        lhs = 0
        for mask, wt in acc.items():
            if (mask >> p) & 1:
                lhs += wt
        assert lhs == 4 * w_vec[p]


def verify_3cover_and_no_2cover(lines, w_vec):
    # 1. Impossibility of 2-cover realizing 2 * w_vec:
    #    Every i in S must have lifted values (1, 1) and i not in S must have (0, 0),
    #    so for any permutation in S_2 on each incident edge, BOTH lifted check nodes
    #    on any odd-secant line receive odd weight (3 or 5).
    odd_checks_fail_2cover = 0
    for l in lines:
        s = sum(w_vec[p] for p in l)
        if s & 1:
            odd_checks_fail_2cover += 1
    assert odd_checks_fail_2cover == 32

    # 2. Explicit 3-cover realization of 2 * w_vec:
    #    Variable sheets: (1, 1, 0) for i in S, (0, 0, 0) for i not in S.
    #    For every edge (li, p) with p in lines[li], specify explicit permutation
    #    pi in S_3 mapping variable sheet k -> check sheet pi[k], verify pi is a
    #    bijection on {0, 1, 2}, and check parity on all 3 * 73 = 219 lifted checks.
    var_sheets = [(1, 1, 0) if w_vec[i] == 1 else (0, 0, 0) for i in range(73)]
    for i in range(73):
        assert sum(var_sheets[i]) == 2 * w_vec[i]

    lifted_checks_checked = 0
    for l in lines:
        supp = [p for p in l if w_vec[p] == 1]
        s = len(supp)
        # Choose which check sheet receives the 0-sheet of each p in supp:
        #   s in {0, 2, 4, 6}: all p send 0-sheet to check sheet 2 -> active sheets (S n l, S n l, empty)
        #   s == 3 (a, b, c): zero sheets at (2, 1, 0) -> active sheets ({a,b}, {a,c}, {b,c})
        #   s == 5 (a, b, c, d, e): zero sheets at (2, 2, 2, 1, 0) -> active sheets ({a,b,c,d}, {a,b,c,e}, {d,e})
        zero_target = {}
        if s in (0, 2, 4, 6):
            for p in supp:
                zero_target[p] = 2
        elif s == 3:
            zero_target[supp[0]] = 2
            zero_target[supp[1]] = 1
            zero_target[supp[2]] = 0
        elif s == 5:
            zero_target[supp[0]] = 2
            zero_target[supp[1]] = 2
            zero_target[supp[2]] = 2
            zero_target[supp[3]] = 1
            zero_target[supp[4]] = 0
        else:
            raise AssertionError("Unexpected secant size: " + str(s))

        # Permutations pi[k] = check sheet receiving variable sheet k (k=0,1,2)
        # Sheet 2 holds the 0-bit for i in S, so map k=2 -> zt, and k=0,1 -> other two sheets
        check_sums = [0, 0, 0]
        for p in l:
            if p in zero_target:
                zt = zero_target[p]
                others = [sh for sh in (0, 1, 2) if sh != zt]
                pi = (others[0], others[1], zt)
            else:
                pi = (0, 1, 2)
            assert sorted(pi) == [0, 1, 2]
            for k in range(3):
                check_sums[pi[k]] += var_sheets[p][k]
        for cs in check_sums:
            assert (cs & 1) == 0
            lifted_checks_checked += 1
        assert sum(check_sums) == 2 * s
    assert lifted_checks_checked == 219


def main():
    verify_gf8()
    print("OK F_8 field axioms verified (alpha^3 + alpha + 1 = 0)")

    pts, lines, line_masks = build_pg28()
    rk = rank_f2(line_masks)
    assert rk == 28
    print("OK PG(2,8) axioms and rank_F2(H)=28 (k=45) verified")

    S = [1, 3, 4, 9, 13, 17, 19, 22, 30, 31, 34, 39, 43, 44, 45, 53, 55, 58, 62, 68, 69, 70]
    assert len(S) == 22
    assert len(set(S)) == 22
    for idx in S:
        assert 0 <= idx < 73
    S_set = set(S)
    w = [1 if i in S_set else 0 for i in range(73)]

    # Verify type: t_0 = 51, t_1 = 22, all others 0
    t0 = 0
    t1 = 0
    for val in w:
        assert val in (0, 1)
        if val == 0:
            t0 += 1
        else:
            t1 += 1
    assert t0 == 51 and t1 == 22

    # Verify all 73 + 73*9 = 730 fundamental cone inequalities
    ineq_checked = 0
    for val in w:
        assert val >= 0
        ineq_checked += 1

    hist = {}
    odd_lines = 0
    adj = {u: [] for u in S}
    sec2_count = 0
    for l in lines:
        s_sum = 0
        inter = []
        for p in l:
            s_sum += w[p]
            if w[p] == 1:
                inter.append(p)
        assert s_sum == len(inter)
        hist[s_sum] = hist.get(s_sum, 0) + 1
        if s_sum & 1:
            odd_lines += 1
        for p in l:
            assert s_sum - w[p] >= w[p]
            ineq_checked += 1
        if s_sum == 2:
            u, v = inter[0], inter[1]
            adj[u].append(v)
            adj[v].append(u)
            sec2_count += 1
        # Check exact scaled membership of (1/3)*w in local parity-check polytope
        check_local_polytope_scaled_12(l, w)
        # Check 2*w has even row sum
        assert ((2 * s_sum) & 1) == 0

    assert ineq_checked == 730
    assert hist.get(1, 0) == 0
    assert hist == {0: 6, 2: 26, 3: 28, 4: 6, 5: 4, 6: 3}
    assert sec2_count == 26
    assert odd_lines == 32
    print("OK all 730 fundamental cone inequalities hold; hist=" + str(sorted(hist.items())))
    print("OK NOT a codeword: 32 odd-weight lines (28 3-secants, 4 5-secants)")

    # Exact proof of dim(ker(tight equalities)) == 1 over R (and Q):
    # - w_i = 0 for all 51 i not in S forces v_i = 0.
    # - For each 2-secant l with l n S = {u, v}, sum_{i' in l\{u}} v_{i'} = v_u reduces to v_v = v_u.
    # - DFS verifies G_2(S) is connected, so v_u is constant across all u in S, hence v in R * w.
    vis = {S[0]}
    stack = [S[0]]
    while stack:
        u = stack.pop()
        for v in adj[u]:
            if v not in vis:
                vis.add(v)
                stack.append(v)
    assert len(vis) == 22
    print("OK G_2(S) connected (22/22 vertices via 26 2-secants) => rank=72, extreme ray of K(H)")
    verify_3cover_and_no_2cover(lines, w)
    print("OK (1/3)*1_S in P(H) (exact integer weights / 12); explicit 3-cover for 2*1_S verified on all 219 lifted checks (no 2-cover exists)")

    # Verify Lemma (L1576) and Theorem 5.1 consistency: 13 <= 22 <= 29
    assert 13 <= t1 <= (73 - 45 + 1)
    print("PASS")


if __name__ == "__main__":
    main()
