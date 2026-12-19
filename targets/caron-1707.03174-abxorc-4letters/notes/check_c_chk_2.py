"""Independent exact-arithmetic verifier for targets/caron-1707.03174-abxorc-4letters.

Written solely from arXiv:1707.03174v1 (arxiv.tex) and PROOF.md,
without reading the author's verify.py or notes/.

Pure Python stdlib, 0 float, 0 ast.Div.
Run with: .venv/bin/python -B -W error -u targets/caron-1707.03174-abxorc-4letters/notes/check_c_chk_2.py
"""

import ast
from collections import deque
import itertools
import math
import sys


# Represent a tableau T subset Q_4 x Q_4 as a 16-bit int (bit r*4 + c).

def sat_mask(mask):
    """Exact oplus-saturation (3 corners of rectangle -> 4th corner)."""
    while True:
        changed = False
        rows = [(mask >> (4 * r)) & 0xF for r in range(4)]
        for r1 in range(4):
            for r2 in range(r1 + 1, 4):
                inter = rows[r1] & rows[r2]
                if inter:
                    uni = rows[r1] | rows[r2]
                    if uni != rows[r1] or uni != rows[r2]:
                        mask |= (uni << (4 * r1)) | (uni << (4 * r2))
                        changed = True
        if not changed:
            return mask


def apply_trans(mask, f, g):
    out = 0
    for r in range(4):
        rm = (mask >> (4 * r)) & 0xF
        if not rm:
            continue
        fr = f[r]
        for c in range(4):
            if (rm >> c) & 1:
                out |= 1 << (4 * fr + g[c])
    return out


def rect_mask(R, C):
    m = 0
    for r in R:
        for c in C:
            m |= 1 << (4 * r + c)
    return m


def is_accepting(mask, fB, fC):
    for r in range(4):
        rm = (mask >> (4 * r)) & 0xF
        if not rm:
            continue
        rb = (r == fB)
        for c in range(4):
            if (rm >> c) & 1:
                if rb != (c == fC):
                    return True
    return False


def test_saturated_counts_and_lemma1_2():
    # Brute-force ALL 2^16 = 65,536 subsets of Q_4 x Q_4
    sat_set = set()
    c0_cnt = 0
    for m in range(1 << 16):
        if sat_mask(m) == m:
            sat_set.add(m)
            if m & 1:  # (0, 0) in T
                c0_cnt += 1
    assert len(sat_set) == 2100
    assert c0_cnt == 593
    assert 2 * 2100 + 593 == 4793

    # Also verify exact Stirling formula for c(4, 4)
    def stirling2(n, k):
        if n == 0 and k == 0:
            return 1
        if n == 0 or k == 0:
            return 0
        return k * stirling2(n - 1, k) + stirling2(n - 1, k - 1)

    c44 = sum(math.factorial(t) * stirling2(5, t + 1) * stirling2(5, t + 1) for t in range(5))
    assert c44 == 2100

    # Build P_4 and verify actions of all 24 perms in S_4 and all 12 contractions
    P4 = [
        (frozenset([0, 1]), frozenset([2, 3])),
        (frozenset([0, 2]), frozenset([1, 3])),
        (frozenset([0, 3]), frozenset([1, 2])),
    ]

    def act_on_p4(perm, part):
        b0 = frozenset(perm[x] for x in part[0])
        b1 = frozenset(perm[x] for x in part[1])
        norm = (b0, b1) if 0 in b0 else (b1, b0)
        return P4.index(norm)

    brz_perms = []
    for perm in itertools.permutations(range(4)):
        img = tuple(act_on_p4(perm, pt) for pt in P4)
        # Check cycle type
        seen = set()
        lens = []
        for i in range(4):
            if i not in seen:
                cur = i
                ln = 0
                while cur not in seen:
                    seen.add(cur)
                    cur = perm[cur]
                    ln += 1
                lens.append(ln)
        lens.sort()
        # Order <= 2 on P_4 iff NOT a 3-cycle!
        if lens != [1, 3]:
            brz_perms.append((perm, img))
            # Check img^2 == id
            assert all(img[img[k]] == k for k in range(3))
        else:
            # 3-cycle induces a 3-cycle on P_4
            assert img in ((1, 2, 0), (2, 0, 1))
    assert len(brz_perms) == 16  # 1 id + 6 trans + 3 double-trans + 6 4-cycles

    # Contractions: check unique invariant partition Z and Lemma 1 overlap on X != Z
    contractions = []
    for x in range(4):
        for y in range(4):
            if x == y:
                continue
            f = [y if k == x else k for k in range(4)]
            inv_Z = [idx for idx, (b0, b1) in enumerate(P4) if (x in b0) == (y in b0)]
            assert len(inv_Z) == 1
            Z = inv_Z[0]
            for idx, (b0, b1) in enumerate(P4):
                if idx != Z:
                    assert ({f[u] for u in b0} & {f[u] for u in b1}) == {y}
            contractions.append((tuple(f), Z))
    assert len(contractions) == 12

    # Exhaustively verify Lemma 2 for ALL (T, T') in E across ALL 16 (fB, fC) pairs
    # First build all R1, R2 balanced partitions and all nonempty disjoint S1, S2 <= Q_4
    s_pairs = []
    for m1 in range(1, 16):
        rem = 15 ^ m1
        m2 = rem
        while m2:
            s_pairs.append((
                [c for c in range(4) if (m1 >> c) & 1],
                [c for c in range(4) if (m2 >> c) & 1],
            ))
            m2 = (m2 - 1) & rem
    lem2_cnt = 0
    for b0, b1 in P4:
        for S1, S2 in s_pairs:
            T = rect_mask(b0, S1) | rect_mask(b1, S2)
            Tp = rect_mask(range(4), S1 + S2)
            assert sat_mask(T) == T and sat_mask(Tp) == Tp
            for fB in range(4):
                for fC in range(4):
                    assert is_accepting(T, fB, fC) == is_accepting(Tp, fB, fC)
                    lem2_cnt += 1

    # Verify Case 3 orbit bound |H . (Z, W)| <= 6 < 9 for ALL pairs of involutions in S_3 x S_3
    s3_invs = [
        (0, 1, 2),
        (1, 0, 2),
        (2, 1, 0),
        (0, 2, 1),
    ]
    max_orb = 0
    orb_cnt = 0
    for tb1, tc1, tb2, tc2 in itertools.product(s3_invs, repeat=4):
        for Z in range(3):
            for W in range(3):
                seen = {(Z, W)}
                q = deque([(Z, W)])
                while q:
                    x, y = q.popleft()
                    for nx, ny in ((tb1[x], tc1[y]), (tb2[x], tc2[y])):
                        if (nx, ny) not in seen:
                            seen.add((nx, ny))
                            q.append((nx, ny))
                if len(seen) > max_orb:
                    max_orb = len(seen)
                assert len(seen) <= 6 < 9
                orb_cnt += 1
    assert max_orb == 6

    return len(sat_set), c0_cnt, lem2_cnt, orb_cnt


def test_lemma1_start_insert_and_contraction():
    """Verify bullet properties on T^pm(X, Y) vs T_full for all (X, Y) in P4^2 and all (iB, iC)."""
    P4 = [
        (frozenset([0, 1]), frozenset([2, 3])),
        (frozenset([0, 2]), frozenset([1, 3])),
        (frozenset([0, 3]), frozenset([1, 2])),
    ]
    T_full = 0xFFFF
    checks = 0
    for X in P4:
        for Y in P4:
            Tp = rect_mask(X[0], Y[0]) | rect_mask(X[1], Y[1])
            Tm = rect_mask(X[0], Y[1]) | rect_mask(X[1], Y[0])
            assert (Tp & Tm) == 0 and (Tp | Tm) == T_full
            for iB in range(4):
                for iC in range(4):
                    bit = 1 << (4 * iB + iC)
                    for T in (Tp, Tm):
                        res = sat_mask(T | bit)
                        if T & bit:
                            assert res == T
                        else:
                            assert res == T_full
                        checks += 1
    # Check contraction collapses whenever X != Z or Y != W
    c_checks = 0
    for x in range(4):
        for y in range(4):
            if x == y:
                continue
            f = [y if k == x else k for k in range(4)]
            id4 = [0, 1, 2, 3]
            Z = [i for i, (b0, b1) in enumerate(P4) if (x in b0) == (y in b0)][0]
            for xi, X in enumerate(P4):
                for Y in P4:
                    Tp = rect_mask(X[0], Y[0]) | rect_mask(X[1], Y[1])
                    if xi != Z:
                        assert sat_mask(apply_trans(Tp, f, id4)) == sat_mask(apply_trans(T_full, f, id4))
                        c_checks += 1
    return checks, c_checks


def min_dfa_size_abxorc(A_trans, FA, B_trans, fB, C_trans, fC, iA=0, iB=0, iC=0):
    """Exact reachable state count + Moore minimization of saturated A . (B oplus C)."""
    m = len(A_trans[0])
    n_alpha = len(A_trans)
    start_T = sat_mask(1 << (4 * iB + iC)) if iA in FA else 0
    start = (iA, start_T)

    # BFS reachable states
    idx_map = {start: 0}
    states = [start]
    trans = []
    acc = []
    q = deque([start])
    while q:
        i, T = q.popleft()
        acc.append(1 if is_accepting(T, fB, fC) else 0)
        row = []
        for s in range(n_alpha):
            ni = A_trans[s][i]
            nT = apply_trans(T, B_trans[s], C_trans[s])
            if ni in FA:
                nT |= 1 << (4 * iB + iC)
            nT = sat_mask(nT)
            nxt = (ni, nT)
            if nxt not in idx_map:
                idx_map[nxt] = len(states)
                states.append(nxt)
                q.append(nxt)
            row.append(idx_map[nxt])
        trans.append(row)

    n_reach = len(states)
    # Moore partition refinement
    part = list(acc)
    n_cls = 2 if (0 in acc and 1 in acc) else 1
    if n_cls == 1:
        return n_reach, 1
    while True:
        sigs = {}
        new_part = [0] * n_reach
        nxt_cls = 0
        for u in range(n_reach):
            sig = (part[u], tuple(part[trans[u][s]] for s in range(n_alpha)))
            if sig not in sigs:
                sigs[sig] = nxt_cls
                nxt_cls += 1
            new_part[u] = sigs[sig]
        if nxt_cls == n_cls:
            return n_reach, n_cls
        part = new_part
        n_cls = nxt_cls


def test_prop2_and_two_contractions():
    # Proposition 2: A_3 = X_3(a,b,c;empty) and X_3(a,b,-;{c}),
    # B_4 = (a:(0123), b:(012), c:(1->0)), C_4 = (a:(012), b:(0123), c:(1->0))
    c4 = (1, 2, 3, 0)
    c3 = (1, 2, 0, 3)
    cont = (0, 0, 2, 3)
    # Verify |<a, b>| == 576 on Q_4 x Q_4
    ident = (tuple(range(4)), tuple(range(4)))
    gen_a = (c4, c3)
    gen_b = (c3, c4)
    seen = {ident}
    q = deque([ident])
    while q:
        p1, p2 = q.popleft()
        for g1, g2 in (gen_a, gen_b):
            np = (tuple(g1[x] for x in p1), tuple(g2[x] for x in p2))
            if np not in seen:
                seen.add(np)
                q.append(np)
    assert len(seen) == 576

    A_list = [
        ("X3(a,b,c)", [(1, 2, 0), (1, 0, 2), (0, 0, 2)]),
        ("X3(a,b,-;{c})", [(1, 2, 0), (1, 0, 2), (0, 1, 2)]),
    ]
    for nm, At in A_list:
        nr, nm_sz = min_dfa_size_abxorc(At, {2}, [c4, c3, cont], 3, [c3, c4, cont], 3)
        assert nr == 4793 and nm_sz == 4793, f"{nm}: reach={nr}, min={nm_sz}"

    # Verify Caron's 3-letter witness from §1 fails (strictly < 4793)
    _, clp_min = min_dfa_size_abxorc(
        [(1, 2, 0), (1, 0, 2), (0, 0, 2)], {2},
        [(1, 0, 2, 3), (1, 2, 3, 0), (0, 0, 2, 3)], 3,
        [(0, 1, 2, 3), (1, 2, 3, 0), (0, 0, 2, 3)], 3,
    )
    assert clp_min < 4793

    return 576, 4793, clp_min


def check_self_ast_hygiene():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            raise AssertionError(f"Found ast.Div at line {node.lineno}")
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            raise AssertionError(f"Found float literal {node.value} at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id == "float":
            raise AssertionError(f"Found reference to float at line {node.lineno}")


def main():
    check_self_ast_hygiene()

    c44, c0, l2, orbs = test_saturated_counts_and_lemma1_2()
    print(f"[OK] counts_and_lemma2_and_case3: c(4,4)={c44}, c0(4,4)={c0}, lem2={l2}, case3_orbits={orbs}")

    ins, cont = test_lemma1_start_insert_and_contraction()
    print(f"[OK] bullets_start_insert_and_contraction: insert={ins}, contract={cont}")

    grp, p2, clp = test_prop2_and_two_contractions()
    print(f"[OK] prop2: |<a,b>|={grp}, min_dfa={p2} (both A3), brz3_witness={clp}<4793")

    print("PASS")


if __name__ == "__main__":
    sys.exit(main())
