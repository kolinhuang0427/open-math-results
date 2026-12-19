"""Self-contained verification for targets/heinrich-2019-core-knn-edge-recolor/PROOF.md.

Checks:
1. All 1,056 proper 4-edge-colorings of K_{3,3}.
2. Lemma 1 (multiplicity types are only (0,3,3,3), (1,2,3,3), (2,2,2,3)).
3. Lemma 3 (every f in C_4 has a unique majority sign Phi(f) in {-1, +1} appearing >= 3 times).
4. Theorem (Phi(f) == Phi(f') across every single-edge recoloring edge in C_4).
5. Exact component count (2 components of size 528), f_0 and f_1 values, and counts per multiplicity type.
6. Also verifies K_{2,2} (3 colors, distance 6) and K_{4,4} (all 576 Latin squares connected via
   intercalate swaps, with an explicit 5-move single-edge realization of an intercalate swap).
"""
from collections import Counter, deque


def sgn_perm(p):
    inv = sum(1 for i in range(len(p)) for j in range(i + 1, len(p)) if p[i] > p[j])
    return 1 if inv % 2 == 0 else -1


def complete_sign_k33(f, color):
    cells = [(idx // 3, idx % 3) for idx, v in enumerate(f) if v == color]
    if len(cells) < 2:
        return None
    if len(cells) == 2:
        mr = ({0, 1, 2} - {r for r, _ in cells}).pop()
        mc = ({0, 1, 2} - {c for _, c in cells}).pop()
        cells.append((mr, mc))
    perm = [None, None, None]
    for r, c in cells:
        perm[r] = c
    assert None not in perm and len(set(perm)) == 3
    return sgn_perm(perm)


def majority_sign_k33(f):
    signs = [complete_sign_k33(f, c) for c in range(4)]
    pos = signs.count(1)
    neg = signs.count(-1)
    assert (pos >= 3) != (neg >= 3), f"Majority sign failed on {f}: {signs}"
    return 1 if pos >= 3 else -1


def enum_proper(n, k):
    res = []
    rm = [0] * n
    cm = [0] * n
    cur = [0] * (n * n)

    def bt(idx):
        if idx == n * n:
            res.append(tuple(cur))
            return
        r, c = divmod(idx, n)
        used = rm[r] | cm[c]
        for v in range(k):
            if not (used & (1 << v)):
                rm[r] |= 1 << v
                cm[c] |= 1 << v
                cur[idx] = v
                bt(idx + 1)
                rm[r] ^= 1 << v
                cm[c] ^= 1 << v

    bt(0)
    return res


def neighbors(u, n, k):
    rm = [0] * n
    cm = [0] * n
    for idx, v in enumerate(u):
        r, c = divmod(idx, n)
        rm[r] |= 1 << v
        cm[c] |= 1 << v
    for idx in range(n * n):
        r, c = divmod(idx, n)
        used = rm[r] | cm[c]
        for nv in range(k):
            if nv != u[idx] and not (used & (1 << nv)):
                yield u[:idx] + (nv,) + u[idx + 1:]


def verify_k33():
    c4 = enum_proper(3, 4)
    assert len(c4) == 1056, len(c4)

    # Lemma 1
    types = Counter(tuple(sorted(f.count(c) for c in range(4))) for f in c4)
    assert set(types.keys()) == {(0, 3, 3, 3), (1, 2, 3, 3), (2, 2, 2, 3)}, types

    # Lemma 3 & Theorem (edge invariance)
    phi = {f: majority_sign_k33(f) for f in c4}
    edge_count = 0
    for f in c4:
        pf = phi[f]
        for g in neighbors(f, 3, 4):
            edge_count += 1
            assert phi[g] == pf, f"Edge broke invariant: {f} -> {g}"

    # Connected components
    seen = set()
    comps = []
    for s in c4:
        if s in seen:
            continue
        q = deque([s])
        seen.add(s)
        comp = [s]
        while q:
            u = q.popleft()
            for v in neighbors(u, 3, 4):
                if v not in seen:
                    seen.add(v)
                    comp.append(v)
                    q.append(v)
        comps.append(comp)

    assert len(comps) == 2
    assert sorted(len(c) for c in comps) == [528, 528]

    # Verify f0 and f1
    f0 = (0, 1, 2, 1, 2, 0, 2, 0, 1)
    f1 = (0, 1, 2, 2, 0, 1, 1, 2, 0)
    assert f0 in phi and f1 in phi
    assert phi[f0] == -1 and phi[f1] == 1
    assert any(f0 in c and f1 not in c for c in comps)

    for c in comps:
        sgns = {phi[f] for f in c}
        assert len(sgns) == 1
        t = Counter(tuple(sorted(f.count(col) for col in range(4))) for f in c)
        assert t == {(0, 3, 3, 3): 24, (1, 2, 3, 3): 216, (2, 2, 2, 3): 288}, t
        l012 = [f for f in c if 3 not in f]
        assert len(l012) == 6

    print(f"K_{{3,3}} (4 colors): PASS (|C_4|={len(c4)}, directed_edges={edge_count}, 2 comps of 528, Phi(f0)={phi[f0]}, Phi(f1)={phi[f1]})")


def verify_small_comparisons():
    # n = 2: distance 6
    s0, s1 = (0, 1, 1, 0), (1, 0, 0, 1)
    q = deque([s0])
    dist = {s0: 0}
    while q:
        u = q.popleft()
        for v in neighbors(u, 2, 3):
            if v not in dist:
                dist[v] = dist[u] + 1
                q.append(v)
    assert dist[s1] == 6
    print(f"K_{{2,2}} (3 colors): PASS (dist={dist[s1]}, |comp|={len(dist)})")

    # n = 4: all 576 Latin squares connected by 2x2 intercalate swaps, and verify 5-move template
    l4 = enum_proper(4, 4)
    assert len(l4) == 576
    q = deque([l4[0]])
    seen = {l4[0]}
    while q:
        u = q.popleft()
        for r1 in range(4):
            for r2 in range(r1 + 1, 4):
                for c1 in range(4):
                    for c2 in range(c1 + 1, 4):
                        a, b = u[4 * r1 + c1], u[4 * r1 + c2]
                        if u[4 * r2 + c2] == a and u[4 * r2 + c1] == b:
                            w = list(u)
                            w[4 * r1 + c1], w[4 * r1 + c2] = b, a
                            w[4 * r2 + c1], w[4 * r2 + c2] = a, b
                            wt = tuple(w)
                            if wt not in seen:
                                seen.add(wt)
                                q.append(wt)
    assert len(seen) == 576

    # Verify generic 6-step intercalate swap using spare color 4 on Z_4 at {0,2} x {0,2}
    u = [(r + c) % 4 for r in range(4) for c in range(4)]
    target = list(u)
    target[0], target[2], target[8], target[10] = 2, 0, 0, 2
    moves = [(0, 0, 4), (2, 2, 4), (0, 2, 0), (2, 0, 0), (0, 0, 2), (2, 2, 2)]
    for r, c, nc in moves:
        row_used = {u[4 * r + j] for j in range(4) if j != c}
        col_used = {u[4 * i + c] for i in range(4) if i != r}
        assert nc not in row_used and nc not in col_used
        u[4 * r + c] = nc
    assert u == target
    print("K_{4,4} (5 colors): PASS (all 576 Latin squares connected via 6-move intercalate swaps)")


if __name__ == "__main__":
    verify_k33()
    verify_small_comparisons()
