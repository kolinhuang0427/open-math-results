"""Exact zero-import integer verifier for the PG(2,16) counterexample to
Smarandache-Wauer (arXiv:cs/0510049v1, Ohio.tex:L896-901).

Pure Python 3.9+, zero imports, zero floats, zero complex, zero Div/FloorDiv/Pow.
"""

D_SINGER = [0, 1, 3, 7, 15, 31, 63, 90, 116, 127, 136, 181, 194, 204, 233, 238, 255]

S_POINTS = [
    3, 6, 7, 16, 18, 19, 20, 28, 29, 30, 31, 36, 45, 49, 53, 56,
    71, 82, 84, 92, 94, 98, 99, 100, 102, 111, 113, 114, 117, 118,
    124, 125, 127, 128, 139, 149, 158, 161, 164, 168, 176, 179,
    186, 189, 194, 196, 203, 204, 207, 220, 230, 231, 232, 238,
    240, 246, 249, 253, 261, 267, 270,
]

EXPECTED_HIST = {0: 3, 2: 74, 3: 58, 4: 46, 5: 45, 6: 29, 7: 13, 8: 4, 9: 1}


def build_gf16():
    poly = 0b10011  # x^4 + x + 1
    mul = [[0] * 16 for _ in range(16)]
    for a in range(16):
        for b in range(16):
            r = 0
            x = a
            y = b
            while y:
                if y & 1:
                    r ^= x
                y >>= 1
                x <<= 1
                if x & 16:
                    x ^= poly
            mul[a][b] = r
    inv = [0] * 16
    for a in range(1, 16):
        found = 0
        for b in range(1, 16):
            if mul[a][b] == 1:
                inv[a] = b
                found += 1
        assert found == 1
    # Verify field axioms: associativity, commutativity, distributivity
    for a in range(16):
        for b in range(16):
            assert mul[a][b] == mul[b][a]
            assert mul[a][1] == a
            assert mul[a][0] == 0
            for c in range(16):
                assert mul[mul[a][b]][c] == mul[a][mul[b][c]]
                assert mul[a][b ^ c] == (mul[a][b] ^ mul[a][c])
    # Verify x^4 + x + 1 is irreducible over GF(2): no root in GF(2) and no quadratic factor
    # Wait: x^2+x+1 is the unique irreducible quadratic over GF(2); check (x^2+x+1)^2 = x^4+x^2+1 != x^4+x+1
    assert ((1 << 4) | (1 << 2) | 1) != poly
    return mul, inv


def norm_proj(v, inv, mul):
    for x in v:
        if x != 0:
            iv = inv[x]
            return (mul[iv][v[0]], mul[iv][v[1]], mul[iv][v[2]])
    raise AssertionError("Zero vector cannot be normalized")


def poly3_mul_x(v, mul):
    # Multiply v[0] + v[1]*t + v[2]*t^2 by t modulo t^3 = 2 + 2*t (alpha = 2 in GF(16))
    c2 = v[2]
    return (mul[c2][2], v[0] ^ mul[c2][2], v[1])


def verify_singer_pg216(mul, inv):
    # 1. Verify t^3 + alpha*t + alpha has no root in GF(16) => irreducible cubic over GF(16)
    for t in range(16):
        t2 = mul[t][t]
        t3 = mul[t2][t]
        val = t3 ^ mul[2][t] ^ 2
        assert val != 0

    # 2. Generate the 273-point Singer cycle from beta^i
    cur = (1, 0, 0)
    seq = []
    seen = set()
    for _ in range(273):
        np = norm_proj(cur, inv, mul)
        assert np not in seen
        seen.add(np)
        seq.append(np)
        cur = poly3_mul_x(cur, mul)
    assert norm_proj(cur, inv, mul) == (1, 0, 0)
    assert len(seq) == 273

    # 3. Verify all 273 Desarguesian lines match the 273 cyclic shifts of D_SINGER
    # First build all 273 projective points (canonical leading-1 form)
    canon_pts = (
        [(1, b, c) for b in range(16) for c in range(16)]
        + [(0, 1, c) for c in range(16)]
        + [(0, 0, 1)]
    )
    assert len(canon_pts) == 273
    pt_to_cyc = {}
    for i, v in enumerate(seq):
        # reverse coordinates (v2, v1, v0) to align with leading-1 convention
        pt_to_cyc[norm_proj((v[2], v[1], v[0]), inv, mul)] = i
    assert len(pt_to_cyc) == 273
    assert set(pt_to_cyc.keys()) == set(canon_pts)

    # Check Singer difference set property directly
    assert len(D_SINGER) == 17
    assert len(set(D_SINGER)) == 17
    diffs = set()
    for a in D_SINGER:
        assert 0 <= a < 273
        for b in D_SINGER:
            if a != b:
                diffs.add((a - b) % 273)
    assert len(diffs) == 272

    cyc_lines = []
    cyc_line_set = set()
    for r in range(273):
        lr = tuple(sorted((d + r) % 273 for d in D_SINGER))
        cyc_lines.append(lr)
        cyc_line_set.add(frozenset(lr))
    assert len(cyc_line_set) == 273

    # Verify every Desarguesian line {p : l . p = 0} maps to a cyclic shift of D_SINGER
    for lvec in canon_pts:
        mapped = frozenset(
            pt_to_cyc[p]
            for p in canon_pts
            if (mul[lvec[0]][p[0]] ^ mul[lvec[1]][p[1]] ^ mul[lvec[2]][p[2]]) == 0
        )
        assert len(mapped) == 17
        assert mapped in cyc_line_set

    # Verify projective plane axioms on cyc_lines
    pt_deg = [0] * 273
    for lr in cyc_lines:
        assert len(lr) == 17
        for p in lr:
            pt_deg[p] += 1
    assert all(d == 17 for d in pt_deg)
    # Pairwise distinct lines share exactly 1 point (guaranteed by difference set, double check)
    for r1 in range(273):
        s1 = set(cyc_lines[r1])
        for r2 in range(r1 + 1, 273):
            assert len(s1 & set(cyc_lines[r2])) == 1

    return cyc_lines


def rank_f2_bitmasks(cyc_lines):
    basis = {}
    for lr in cyc_lines:
        row = 0
        for p in lr:
            row |= 1 << p
        while row:
            lsb = row & -row
            piv = lsb.bit_length() - 1
            if piv in basis:
                row ^= basis[piv]
            else:
                basis[piv] = row
                break
    return len(basis)


def main():
    n = 273
    q = 16
    mul, inv = build_gf16()
    cyc_lines = verify_singer_pg216(mul, inv)

    rk_f2 = rank_f2_bitmasks(cyc_lines)
    assert rk_f2 == 82, f"Expected F2-rank 82 (k=191), got {rk_f2}"
    assert n - rk_f2 == 191

    # Validate S
    assert len(S_POINTS) == 61
    S_set = set(S_POINTS)
    assert len(S_set) == 61
    assert all(0 <= p < n for p in S_POINTS)
    w1 = [1 if i in S_set else 0 for i in range(n)]
    w2 = [2 if i in S_set else 0 for i in range(n)]

    # Check fundamental cone inequalities for BOTH w1 and w2, plus secant histogram
    hist = {}
    g2_adj = {p: [] for p in S_POINTS}
    odd_lines = 0
    total_inc = 0
    total_pairs = 0
    for w in (w1, w2):
        for i in range(n):
            assert w[i] >= 0
    for lr in cyc_lines:
        hits = [p for p in lr if p in S_set]
        c = len(hits)
        hist[c] = hist.get(c, 0) + 1
        total_inc += c
        total_pairs += (c * (c - 1)) >> 1
        if c & 1:
            odd_lines += 1
        if c == 2:
            a, b = hits[0], hits[1]
            g2_adj[a].append(b)
            g2_adj[b].append(a)
        for w in (w1, w2):
            line_sum = 0
            for p in lr:
                line_sum += w[p]
            for p in lr:
                # sum_{i' in l \ {p}} w[i'] >= w[p]  <==>  line_sum - 2*w[p] >= 0
                assert line_sum - 2 * w[p] >= 0

    assert hist == EXPECTED_HIST, f"Histogram mismatch: {hist}"
    assert hist.get(1, 0) == 0
    assert sum(hist.values()) == n
    assert total_inc == 61 * 17
    assert total_pairs == ((61 * 60) >> 1)
    assert odd_lines == 117

    # Check exact extreme-ray minimality via DFS connectivity of G_2(S)
    # 212 tight nonnegativity rows force v[i] = 0 for all i not in S.
    # 60 spanning-tree 2-secant tight rows force v[a] = v[b] across all 61 vertices of S.
    visited = {S_POINTS[0]}
    stack = [S_POINTS[0]]
    tree_edges = []
    while stack:
        u = stack.pop()
        for v in g2_adj[u]:
            if v not in visited:
                visited.add(v)
                tree_edges.append((u, v))
                stack.append(v)
    assert len(visited) == 61
    assert len(tree_edges) == 60
    tight_zero_rows = n - len(S_POINTS)
    assert tight_zero_rows == 212
    assert tight_zero_rows + len(tree_edges) == n - 1
    assert n - 1 == 272

    # Explicitly verify that the 272 selected tight rows annihilate w1 and w2
    for i in range(n):
        if i not in S_set:
            assert w1[i] == 0 and w2[i] == 0
    two_sec_pairs = set()
    for lr in cyc_lines:
        hits = [p for p in lr if p in S_set]
        if len(hits) == 2:
            a, b = hits[0], hits[1]
            two_sec_pairs.add((a, b))
            two_sec_pairs.add((b, a))
            line_sum1 = sum(w1[p] for p in lr)
            line_sum2 = sum(w2[p] for p in lr)
            assert line_sum1 - 2 * w1[a] == 0
            assert line_sum2 - 2 * w2[a] == 0
    for u, v in tree_edges:
        assert (u, v) in two_sec_pairs

    # Check explicit membership of (1/2)*w1 in fundamental polytope P(H)
    # using pure integer weights over per-line denominator D_r.
    for lr in cyc_lines:
        hits = [p for p in lr if p in S_set]
        c = len(hits)
        if c == 0:
            denom = 1
            combos = [(1, ())]
        elif (c & 1) == 0:
            denom = 2
            combos = [(1, tuple(hits)), (1, ())]
        else:
            denom = 2 * (c - 1)
            combos = [(1, tuple(hits[:k] + hits[k + 1:])) for k in range(c)]
            combos.append((c - 2, ()))
        wsum = 0
        acc = {p: 0 for p in lr}
        for wt, supp in combos:
            assert wt > 0
            assert (len(supp) & 1) == 0  # local even-weight codeword
            assert set(supp).issubset(set(lr))
            wsum += wt
            for p in supp:
                acc[p] += wt
        assert wsum == denom
        for p in lr:
            # Verify acc[p] / denom == w1[p] / 2  <==>  2 * acc[p] == denom * w1[p]
            assert 2 * acc[p] == denom * w1[p]

    # Check non-codeword (w1 has 117 odd-weight lines; w2 == 0 mod 2 per L454-463 Remark)
    assert odd_lines > 0
    for p in range(n):
        assert (w2[p] & 1) == 0
    assert any(x == 1 for x in w1) and all(x in (0, 1) for x in w1)

    # Check exact AWGNC pseudo-weight > (2q + 1)^2 / (q + 2) = 1089 / 18 = 121 / 2 = 60.5
    bound_num = (2 * q + 1) * (2 * q + 1)
    bound_den = q + 2
    assert bound_num == 1089 and bound_den == 18
    for tag, w in (("w1", w1), ("w2", w2)):
        s1 = sum(w)
        s2 = sum(x * x for x in w)
        assert s1 * s1 == 61 * s2, f"{tag} pseudo-weight is not 61"
        assert bound_den * s1 * s1 > bound_num * s2
        assert 2 * s1 * s1 > 121 * s2

    print("PG(2,16) SINGER VERIFIED: n=273, k=191, rank_F2=82, |D|=17, diffs=272")
    print(f"SECANT HISTOGRAM: {sorted(hist.items())}")
    print(f"CONE INEQS: 4914/4914 OK | G2(S): 61/61 connected ({len(tree_edges)} tree edges, 212 zero rows, rank_R=272)")
    print("POLYTOPE: (1/2)*1_S in P(H_PG(2,16)) verified with exact integer weights on all 273 lines")
    print(f"NON-CODEWORD: {odd_lines} odd-weight lines; 2*1_S == 0 (mod 2)")
    print("PSEUDO-WEIGHT: w_p(1_S) = w_p(2*1_S) = 61 > 121/2 = 1089/18 = 60.5")
    print("PASS")


if __name__ == "__main__":
    main()
