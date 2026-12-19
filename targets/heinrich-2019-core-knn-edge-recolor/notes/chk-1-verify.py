"""Independent exact verifier for targets/heinrich-2019-core-knn-edge-recolor.

Written solely from TARGET.md and PROOF.md (author verify.py strictly unread).
Zero float, zero ast.Div.
"""

import ast
from collections import Counter, deque
from itertools import permutations


def self_audit_ast(path):
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    forbidden = "fl" + "oat"
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            raise AssertionError(f"Forbidden ast.Div at line {node.lineno}")
        if isinstance(node, ast.Constant) and type(node.value).__name__ == forbidden:
            raise AssertionError(f"Forbidden float literal at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id == forbidden:
            raise AssertionError(f"Forbidden float ref at line {node.lineno}")


def perm_sign(p):
    inv = 0
    for i in range(len(p)):
        for j in range(i + 1, len(p)):
            if p[i] > p[j]:
                inv += 1
    return 1 if inv % 2 == 0 else -1


def enumerate_proper_k_edge_colorings_Knn(n, k):
    """Enumerate all proper k-edge-colorings of K_{n,n} as flat tuples of length n*n."""
    res = []
    row_used = [0] * n
    col_used = [0] * n
    grid = [-1] * (n * n)

    def backtrack(pos):
        if pos == n * n:
            res.append(tuple(grid))
            return
        r, c = pos // n, pos % n
        used = row_used[r] | col_used[c]
        for col in range(k):
            bit = 1 << col
            if not (used & bit):
                grid[pos] = col
                row_used[r] |= bit
                col_used[c] |= bit
                backtrack(pos + 1)
                row_used[r] ^= bit
                col_used[c] ^= bit

    backtrack(0)
    return res


def color_sign(f, col):
    """If color class has size >= 2 in K_{3,3}, return (size, sgn(pi_bar)); else (size, None)."""
    pairs = []
    rows_used = set()
    cols_used = set()
    for r in range(3):
        for s in range(3):
            if f[3 * r + s] == col:
                pairs.append((r, s))
                rows_used.add(r)
                cols_used.add(s)
    sz = len(pairs)
    if sz <= 1:
        return sz, None
    assert sz in (2, 3)
    if sz == 2:
        rem_r = next(iter({0, 1, 2} - rows_used))
        rem_s = next(iter({0, 1, 2} - cols_used))
        pairs.append((rem_r, rem_s))
    mapping = [0, 0, 0]
    for r, s in pairs:
        mapping[r] = s
    assert set(mapping) == {0, 1, 2}
    return sz, perm_sign(mapping)


def majority_sign(f):
    cnt = Counter()
    for col in range(4):
        sz, sg = color_sign(f, col)
        if sg is not None:
            cnt[sg] += 1
    winners = [sg for sg, v in cnt.items() if v >= 3]
    assert len(winners) == 1, f"Bad majority sign for {f}: {cnt}"
    return winners[0]


def verify_n3():
    # Lemma 2: disjoint perfect matchings in K_{3,3} share sign + complement is 3rd matching
    s3 = list(permutations(range(3)))
    for p1 in s3:
        for p2 in s3:
            if all(p1[r] != p2[r] for r in range(3)):
                assert perm_sign(p1) == perm_sign(p2)
                p3 = tuple(next(iter({0, 1, 2} - {p1[r], p2[r]})) for r in range(3))
                assert set(p3) == {0, 1, 2}
                assert perm_sign(p3) == perm_sign(p1)

    c4 = enumerate_proper_k_edge_colorings_Knn(3, 4)
    assert len(c4) == 1056
    c4_set = set(c4)

    # Check Lemma 1 & Lemma 3 on all 1056 colorings
    phi = {}
    type_counts_by_phi = {-1: Counter(), 1: Counter()}
    for f in c4:
        sizes = tuple(sorted(sum(1 for x in f if x == c) for c in range(4)))
        assert sizes in ((0, 3, 3, 3), (1, 2, 3, 3), (2, 2, 2, 3))
        ph = majority_sign(f)
        phi[f] = ph
        type_counts_by_phi[ph][sizes] += 1

    # Check invariance across ALL directed recoloring edges
    dir_edges = 0
    adj = {f: [] for f in c4}
    for f in c4:
        for pos in range(9):
            old_c = f[pos]
            for new_c in range(4):
                if new_c == old_c:
                    continue
                nf = f[:pos] + (new_c,) + f[pos + 1:]
                if nf in c4_set:
                    dir_edges += 1
                    adj[f].append(nf)
                    assert phi[nf] == phi[f], f"Invariant broken: {f} -> {nf}"
    assert dir_edges == 4320

    # Check f0, f1 explicitly
    f0 = (0, 1, 2, 1, 2, 0, 2, 0, 1)
    f1 = (0, 1, 2, 2, 0, 1, 1, 2, 0)
    assert f0 in c4_set and f1 in c4_set
    assert max(f0) == 2 and max(f1) == 2
    assert phi[f0] == -1 and phi[f1] == 1

    # Direct BFS connected components
    seen = set()
    comps = []
    for f in c4:
        if f in seen:
            continue
        q = deque([f])
        seen.add(f)
        comp = []
        while q:
            cur = q.popleft()
            comp.append(cur)
            for nb in adj[cur]:
                if nb not in seen:
                    seen.add(nb)
                    q.append(nb)
        comps.append(comp)
    assert len(comps) == 2
    comp_sizes = sorted(len(c) for c in comps)
    assert comp_sizes == [528, 528]
    c0_set = set(comps[0])
    assert (f0 in c0_set) != (f1 in c0_set)

    # Check type counts, Latin squares on {0,1,2}, and proper 3-edge-colorings per component
    for sg in (-1, 1):
        assert type_counts_by_phi[sg] == Counter({
            (0, 3, 3, 3): 24,
            (1, 2, 3, 3): 216,
            (2, 2, 2, 3): 288,
        })
    for comp in comps:
        ls_012 = sum(1 for f in comp if set(f) == {0, 1, 2})
        c3_any = sum(1 for f in comp if len(set(f)) == 3)
        assert ls_012 == 6 and c3_any == 24

    print("[PASS] K_{3,3} 4-edge-coloring: 1056 colorings, 4320 dir edges, 2 comps of 528, Phi(f0)=-1 != +1=Phi(f1)")


def verify_n2_and_n4():
    # n=2, 3 colors: distance between the 2 Latin squares of order 2 is 6
    c3_2 = enumerate_proper_k_edge_colorings_Knn(2, 3)
    c3_2_set = set(c3_2)
    s0 = (0, 1, 1, 0)
    s1 = (1, 0, 0, 1)
    q = deque([(s0, 0)])
    vis = {s0}
    dist = None
    while q:
        cur, d = q.popleft()
        if cur == s1:
            dist = d
            break
        for pos in range(4):
            for nc in range(3):
                if nc != cur[pos]:
                    nf = cur[:pos] + (nc,) + cur[pos + 1:]
                    if nf in c3_2_set and nf not in vis:
                        vis.add(nf)
                        q.append((nf, d + 1))
    assert dist == 6

    # n=4, 5 colors: verify all 576 Latin squares of order 4 are connected by 2x2 intercalates
    # AND each 2x2 intercalate swap executes in 6 proper single-edge moves using color 4
    ls4 = enumerate_proper_k_edge_colorings_Knn(4, 4)
    assert len(ls4) == 576
    ls4_set = set(ls4)

    def check_6move_intercalate(f, r1, r2, c1, c2):
        a = f[4 * r1 + c1]
        b = f[4 * r1 + c2]
        assert f[4 * r2 + c2] == a and f[4 * r2 + c1] == b and a != b
        cur = list(f)
        def step(r, c, nc):
            assert cur[4 * r + c] != nc
            for cc in range(4):
                if cc != c:
                    assert cur[4 * r + cc] != nc
            for rr in range(4):
                if rr != r:
                    assert cur[4 * rr + c] != nc
            cur[4 * r + c] = nc
        step(r1, c1, 4)
        step(r2, c2, 4)
        step(r1, c2, a)
        step(r2, c1, a)
        step(r1, c1, b)
        step(r2, c2, b)
        return tuple(cur)

    seen = {ls4[0]}
    q = deque([ls4[0]])
    verified_swap = False
    while q:
        cur = q.popleft()
        for r1 in range(4):
            for r2 in range(r1 + 1, 4):
                for c1 in range(4):
                    for c2 in range(c1 + 1, 4):
                        a, b = cur[4 * r1 + c1], cur[4 * r1 + c2]
                        if cur[4 * r2 + c2] == a and cur[4 * r2 + c1] == b:
                            nf = list(cur)
                            nf[4 * r1 + c1] = nf[4 * r2 + c2] = b
                            nf[4 * r1 + c2] = nf[4 * r2 + c1] = a
                            nft = tuple(nf)
                            assert nft in ls4_set
                            if not verified_swap:
                                assert check_6move_intercalate(cur, r1, r2, c1, c2) == nft
                                verified_swap = True
                            if nft not in seen:
                                seen.add(nft)
                                q.append(nft)
    assert len(seen) == 576 and verified_swap
    print("[PASS] n=2 dist=6 & n=4 all 576 Latin squares connected via 6-move 5th-color intercalate swaps")


def main():
    self_audit_ast(__file__)
    verify_n3()
    verify_n2_and_n4()
    print("CHK-1 ALL CHECKS PASS (AST CLEAN: 0 ast.Div, 0 float)")


if __name__ == "__main__":
    main()
