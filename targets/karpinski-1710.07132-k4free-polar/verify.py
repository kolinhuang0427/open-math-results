"""Zero-float, pure-stdlib exhaustive verification of PROOF.md for
targets/karpinski-1710.07132-k4free-polar (Question 2 of arXiv:1710.07132v1).
"""

from itertools import combinations


def triangles(n, E):
    return [
        (a, b, c)
        for a, b, c in combinations(range(n), 3)
        if (a, b) in E and (a, c) in E and (b, c) in E
    ]


def cliques4(n, E):
    return [
        q
        for q in combinations(range(n), 4)
        if all((q[i], q[j]) in E for i, j in combinations(range(4), 2))
    ]


def verify_G11():
    proof_tris = [
        (0, 1, 2), (0, 1, 3), (0, 1, 4), (0, 1, 5),
        (0, 6, 10), (0, 8, 10), (3, 6, 7), (2, 8, 9),
        (4, 9, 10), (5, 7, 10), (1, 7, 9),
    ]
    E = set()
    for a, b, c in proof_tris:
        E.add(tuple(sorted((a, b))))
        E.add(tuple(sorted((a, c))))
        E.add(tuple(sorted((b, c))))

    expected_E = {
        # V1
        (0, 1),
        # V1 - V2
        (0, 2), (0, 3), (0, 4), (0, 5),
        (1, 2), (1, 3), (1, 4), (1, 5),
        # V1 - V3
        (0, 6), (0, 8), (0, 10), (1, 7), (1, 9),
        # V2 - V3
        (2, 8), (2, 9), (3, 6), (3, 7),
        (4, 9), (4, 10), (5, 7), (5, 10),
        # V3
        (6, 7), (6, 10), (7, 9), (7, 10), (8, 9), (8, 10), (9, 10),
    }
    assert E == expected_E
    assert len(E) == 29

    # K4-free (all 330 quadruples)
    assert cliques4(11, E) == []

    # Triangle count
    tris = triangles(11, E)
    assert len(tris) == 22

    # Explicit witness 2-coloring
    c0 = {0, 4, 5, 6, 7, 8, 9}
    c1 = {1, 2, 3, 10}
    assert c0 | c1 == set(range(11)) and not (c0 & c1)
    for a, b, c in tris:
        assert not (a in c0 and b in c0 and c in c0)
        assert not (a in c1 and b in c1 and c in c1)

    # Exhaustive check over all 2^11 = 2048 2-colorings
    valid_cnt = 0
    same_cnt = 0
    for mask in range(1 << 11):
        ok = True
        for a, b, c in tris:
            ca = (mask >> a) & 1
            cb = (mask >> b) & 1
            cc = (mask >> c) & 1
            if ca == cb == cc:
                ok = False
                break
        if ok:
            valid_cnt += 1
            if (mask & 1) == ((mask >> 1) & 1):
                same_cnt += 1
    assert valid_cnt > 0 and same_cnt == 0
    print(f"OK: G_11 verified: |V|=11, |E|={len(E)}, |T|={len(tris)}, K4-free, {valid_cnt}/2048 valid 2-colorings, 0 with c(0)=c(1).")
    return E, tris


def verify_H30(E11):
    # Glue 3 copies of G_11 along polar edges (0,1), (1,2), (2,0)
    # Vertices 0,1,2 are the triangle; copies use 3..11, 12..20, 21..29
    EH = set()
    polar_pairs = [(0, 1), (1, 2), (2, 0)]
    for k, (pu, pv) in enumerate(polar_pairs):
        base = 3 + 9 * k
        def mp(x):
            if x == 0:
                return pu
            if x == 1:
                return pv
            return base + (x - 2)
        for a, b in E11:
            u, v = mp(a), mp(b)
            EH.add((u, v) if u < v else (v, u))
    assert len(EH) == 87
    assert cliques4(30, EH) == []
    trisH = triangles(30, EH)
    assert len(trisH) == 1 + 3 * (22 - 0)  # each copy shares only edge {pu,pv}
    # Explicit triangle-free 3-coloring: 0->0, 1->1, 2->2; each copy uses {c(pu), c(pv)}
    col = [0] * 30
    col[0], col[1], col[2] = 0, 1, 2
    c0_set = {0, 4, 5, 6, 7, 8, 9}
    for k, (pu, pv) in enumerate(polar_pairs):
        base = 3 + 9 * k
        for x in range(2, 11):
            col[base + (x - 2)] = col[pu] if x in c0_set else col[pv]
    for a, b, c in trisH:
        assert not (col[a] == col[b] == col[c])
    print(f"OK: Corollary 2 graph H verified: |V|=30, |E|={len(EH)}, |T|={len(trisH)}, K4-free, valid triangle-free 3-coloring (no 2-coloring by polarity of G_11).")


def verify_paper_figure():
    # Exact edge list traced from k4free.pdf in arXiv:1710.07132v1
    E_fig = {
        (0, 1),
        (0, 2), (0, 3), (0, 4), (0, 5),
        (1, 2), (1, 3), (1, 4), (1, 5),
        (6, 7), (1, 6), (1, 7),
        (2, 8), (2, 6), (3, 6), (6, 8), (6, 9), (8, 9), (0, 8), (0, 9), (3, 9),
        (5, 11), (5, 7), (4, 7), (7, 11), (7, 10), (10, 11), (0, 11), (0, 10), (4, 10),
    }
    assert len(E_fig) == 30
    assert cliques4(12, E_fig) == []
    tris = triangles(12, E_fig)
    assert len(tris) == 21
    valid_cnt = 0
    same_cnt = 0
    for mask in range(1 << 12):
        ok = True
        for a, b, c in tris:
            if ((mask >> a) & 1) == ((mask >> b) & 1) == ((mask >> c) & 1):
                ok = False
                break
        if ok:
            valid_cnt += 1
            if (mask & 1) == ((mask >> 1) & 1):
                same_cnt += 1
    assert valid_cnt > 0 and same_cnt == 0
    print(f"OK: Paper figure k4free.pdf verified: |V|=12, |E|=30, |T|={len(tris)} (caption says 20), K4-free, {valid_cnt}/4096 valid 2-colorings, 0 with c(0)=c(1).")


def main():
    E11, _ = verify_G11()
    verify_H30(E11)
    verify_paper_figure()
    print("PASS")


if __name__ == "__main__":
    main()
