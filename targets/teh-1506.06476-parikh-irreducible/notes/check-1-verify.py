"""Independent exact verifier for targets/teh-1506.06476-parikh-irreducible.

Written from scratch directly from arXiv:1506.06476v1 (main.tex) and PROOF.md,
WITHOUT reading verify.py. Zero floating point.
"""

from collections import deque


def parikh_mat(w):
    # Count a, b, c, ab, bc, abc as scattered subwords
    a = b = c = ab = bc = abc = 0
    for ch in w:
        if ch == 'a':
            a += 1
        elif ch == 'b':
            b += 1
            ab += a
        elif ch == 'c':
            c += 1
            bc += b
            abc += ab
    return (a, b, c, ab, bc, abc)


def gap_vec(w):
    parts = w.split('b')
    assert len(parts) == 4
    al = tuple(p.count('a') for p in parts)
    gm = tuple(p.count('c') for p in parts)
    return al + gm


def phi(s):
    a0, a1, a2, a3, g0, g1, g2, g3 = s
    return a0 * (g1 + 2 * g2 + 3 * g3) + a1 * (g2 + 2 * g3) + a2 * g3


def direct_neighbors(w):
    """All words reachable from w in 1 direct symmetric step of Salomaa's R."""
    out = set()
    L = len(w)
    # R3: ac <-> ca
    for i in range(L - 1):
        pair = w[i:i + 2]
        if pair == 'ac':
            out.add(w[:i] + 'ca' + w[i + 2:])
        elif pair == 'ca':
            out.add(w[:i] + 'ac' + w[i + 2:])
    # R1: abxba <-> baxab; R2: bcxcb <-> cbxbc
    bpos = [i for i, ch in enumerate(w) if ch == 'b']
    for ii in range(len(bpos)):
        for jj in range(ii + 1, len(bpos)):
            p, q = bpos[ii], bpos[jj]
            if p > 0 and q + 1 < L:
                if w[p - 1] == 'a' and w[p + 1] == 'b' and w[q - 1] == 'b':
                    pass
                # ab x ba -> ba x ab (requires p+1 <= q-1, i.e., q - p >= 2)
                if q - p >= 2 and w[p - 1] == 'a' and w[q + 1] == 'a' and w[p + 1] != 'x':
                    # Actually match ab x ba: w[p-1:p+1]=='ab' and w[q:q+2]=='ba'
                    if w[p - 1] == 'a' and w[q + 1] == 'a':
                        pass
            if q - p >= 1 and p >= 1 and q + 1 < L:
                # abxba: left 'a' at p-1, b at p, b at q, right 'a' at q+1 => x = w[p+1:q]
                if w[p - 1] == 'a' and w[q + 1] == 'a':
                    out.add(w[:p - 1] + 'ba' + w[p + 1:q] + 'ab' + w[q + 2:])
                # bcxcb: left 'c' at p-1, b at p, b at q, right 'c' at q+1 => cbxbc -> bcxcb
                if w[p - 1] == 'c' and w[q + 1] == 'c':
                    out.add(w[:p - 1] + 'bc' + w[p + 1:q] + 'cb' + w[q + 2:])
            if q - p >= 3:
                # baxab -> abxba: w[p+1]=='a', w[q-1]=='a'
                if w[p + 1] == 'a' and w[q - 1] == 'a':
                    out.add(w[:p] + 'ab' + w[p + 2:q - 1] + 'ba' + w[q + 1:])
                # bcxcb -> cbxbc: w[p+1]=='c', w[q-1]=='c'
                if w[p + 1] == 'c' and w[q - 1] == 'c':
                    out.add(w[:p] + 'cb' + w[p + 2:q - 1] + 'bc' + w[q + 1:])
    out.discard(w)
    return out


RULES = [
    (0, 0, 0, 0, 0, 0, 0, 0),
    (-1, 2, -1, 0, 0, 0, 0, 0),
    (1, -2, 1, 0, 0, 0, 0, 0),
    (0, -1, 2, -1, 0, 0, 0, 0),
    (0, 1, -2, 1, 0, 0, 0, 0),
    (-1, 1, 1, -1, 0, 0, 0, 0),
    (1, -1, -1, 1, 0, 0, 0, 0),
    (0, 0, 0, 0, 1, -2, 1, 0),
    (0, 0, 0, 0, -1, 2, -1, 0),
    (0, 0, 0, 0, 0, 1, -2, 1),
    (0, 0, 0, 0, 0, -1, 2, -1),
    (0, 0, 0, 0, 1, -1, -1, 1),
    (0, 0, 0, 0, -1, 1, 1, -1),
]
RULE_SET = set(RULES)


def test_lemma1():
    # Verify exact table & Phi formula on w_1, w_2, and all neighbors in 2 steps of 'acbacbacb' / 'abcbabacb'
    seeds = ['aabcbacba', 'abcbacbca', 'cbacbcabca', 'aabcbaaacccb']
    assert all(s.count('b') == 3 for s in seeds), [(s, s.count('b')) for s in seeds]
    checked = 0
    for seed in seeds:
        vis = {seed}
        q = deque([(seed, 0)])
        while q:
            w, d = q.popleft()
            sw = gap_vec(w)
            pmw = parikh_mat(w)
            assert phi(sw) == pmw[5]
            if d < 2:
                for w2 in direct_neighbors(w):
                    sw2 = gap_vec(w2)
                    pmw2 = parikh_mat(w2)
                    assert pmw2[:5] == pmw[:5]
                    diff = tuple(y - x for x, y in zip(sw, sw2))
                    assert diff in RULE_SET, (w, w2, diff)
                    assert phi(sw2) - phi(sw) == pmw2[5] - pmw[5]
                    checked += 1
                    if w2 not in vis and len(vis) < 400:
                        vis.add(w2)
                        q.append((w2, d + 1))
    print(f"Lemma 1 OK: {checked} direct string rewrites verified against table & Phi")


def test_lemma2_and_theorem1():
    # 1. Verify exact (n+1)-step derivation w_n -> w_n' for n = 1..12
    for n in range(1, 13):
        M = 5 * n * n
        wn = 'a' * n + 'bcb' + 'a' * (M - 1) + 'c' * n + 'ab'
        wnp = 'b' + 'a' * n + 'c' + 'a' * (n + 1) + 'b' + 'a' * (M - n - 2) + 'c' * n + 'ba'
        assert parikh_mat(wn) == parikh_mat(wnp)
        cur = wn
        # n applications of R_{1a}
        for step in range(n):
            nxt = 'a' * (n - 1 - step) + 'b' + 'a' * (step + 1) + 'c' + 'a' * (step + 1) + 'b' + 'a' * (M - 2 - step) + 'c' * n + 'ab'
            assert nxt in direct_neighbors(cur)
            cur = nxt
        # 1 application of R_{1d}
        assert wnp in direct_neighbors(cur)
        assert gap_vec(wn) == (n, 0, M, 0, 0, 1, n, 0)
        assert gap_vec(wnp) == (0, 2 * n + 1, M - n - 2, 1, 0, 1, n, 0)
    print("Theorem 1 derivations OK for n = 1..12")

    # 2. Exhaustive BFS in s-vector space for n = 1..4 confirming NO s != s0 with Phi(s)==Phi(s0) within distance <= n!
    for n in (1, 2, 3, 4):
        M = 5 * n * n
        s0 = (n, 0, M, 0, 0, 1, n, 0)
        phi0 = phi(s0)
        vis = {s0: 0}
        q = deque([(s0, 0)])
        while q:
            s, d = q.popleft()
            if d > 0 and phi(s) == phi0:
                assert s == s0
            if d == n:
                continue
            for r in RULES[1:]:
                ns = tuple(x + y for x, y in zip(s, r))
                if all(x >= 0 for x in ns) and ns not in vis:
                    vis[ns] = d + 1
                    q.append((ns, d + 1))
        print(f"Lemma 2 vector BFS n={n} (M={M}): {len(vis)} states at dist <= {n}, 0 escapes OK")

    # 3. Exact string BFS for n = 1 (M = 5): confirm S_1 has NO M-equiv escape at dist == 1, and w_1' is at exact dist 2!
    n, M = 1, 5
    w1 = 'abcb' + 'a' * 4 + 'cab'
    w1p = 'bacaab' + 'a' * 2 + 'cba'
    assert len(w1) == len(w1p)
    pm1 = parikh_mat(w1)
    # Check ALL words in S_1: z in {a,c}^6 with 1 c and 5 a's (only 6 words!)
    for cpos in range(6):
        z = 'a' * cpos + 'c' + 'a' * (5 - cpos)
        u = 'abcb' + z + 'b'
        assert parikh_mat(u) == pm1
        for u2 in direct_neighbors(u):
            if parikh_mat(u2) == pm1:
                assert gap_vec(u2) == (1, 0, 5, 0, 0, 1, 1, 0)
    # Check exact dist(w1, w1p) == 2
    d1 = direct_neighbors(w1)
    assert w1p not in d1
    assert any(w1p in direct_neighbors(x) for x in d1)
    print("Exact string BFS n=1: all 6 words of S_1 closed at dist 1, dist(w1, w1') == 2 OK")


if __name__ == "__main__":
    test_lemma1()
    test_lemma2_and_theorem1()
    print("PASS")
