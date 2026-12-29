#!/usr/bin/env python3
"""Exact zero-float verifier for targets/campeanu-1407.0160-fmin-compute.

Checks:
  suite_0_ast_audit                      Zero banned float/complex/div/pow/mod/eval/exec AST nodes.
  suite_1_algorithm_vs_bruteforce        Exact agreement ComputeFmin == ProductBFS (250 random minimal
                                         DFAs n=2..5, plus n=1 trivial languages) and == BruteForce
                                         over all words up to cutoff (n=2,3); checks infix closure,
                                         |F_min(L)| <= M - 1, and max |w| <= n^2 - 1.
  suite_2_curated_witnesses_and_bounds   Verifies A_4 (|F_min|=13, |R|=14, M=50), Brzozowski U_2..U_6
                                         (|F_min|=3,6,11,18,27), cyc_swap_4 (|F_min|=9, max|w|=4),
                                         and remark |E_min(U_2)| = 2 = n > n - 1.
  suite_3_alternative_alphabet_order     Verifies ComputeFmin == ProductBFS under reversed/permuted
                                         alphabet orders.
"""

import ast
import os
import random
from collections import deque


def suite_0_ast_audit():
    path = os.path.abspath(__file__)
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    banned_names = (
        "fl" + "oat",
        "comp" + "lex",
        "Dec" + "imal",
        "Frac" + "tion",
        "ev" + "al",
        "ex" + "ec",
        "com" + "pile",
    )
    banned_ops = (ast.Div, ast.FloorDiv, ast.Pow, ast.Mod)
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and not isinstance(
            node.value, (int, bool, str, bytes, type(None))
        ):
            bad.append(("const", getattr(node, "lineno", 0), repr(node.value)))
        elif isinstance(node, ast.Name) and node.id in banned_names:
            bad.append(("name", getattr(node, "lineno", 0), node.id))
        elif isinstance(node, banned_ops):
            bad.append(("op", getattr(node, "lineno", 0), type(node).__name__))
    print("AST_BAD:", bad)
    assert not bad, f"AST audit failed: {bad}"
    print("PASS suite_0_ast_audit")


def is_minimal_complete_dfa(n, trans, F):
    k = len(trans[0])
    # Reachability from state 0
    seen = {0}
    dq = deque([0])
    while dq:
        q = dq.popleft()
        for a in range(k):
            nq = trans[q][a]
            if nq not in seen:
                seen.add(nq)
                dq.append(nq)
    if len(seen) != n:
        return False
    # Pairwise distinguishability
    dist = set()
    for i in range(n):
        for j in range(i + 1, n):
            if ((i in F) != (j in F)):
                dist.add((i, j))
    changed = True
    while changed:
        changed = False
        for i in range(n):
            for j in range(i + 1, n):
                if (i, j) in dist:
                    continue
                for a in range(k):
                    p1, p2 = trans[i][a], trans[j][a]
                    if p1 == p2:
                        continue
                    if p1 > p2:
                        p1, p2 = p2, p1
                    if (p1, p2) in dist:
                        dist.add((i, j))
                        changed = True
                        break
    return len(dist) * 2 == n * (n - 1)


def compute_atoms(n, trans, F):
    """Returns list of integer bitmasks representing R = {pre(F, y) : y in Sigma*}."""
    k = len(trans[0])
    s0 = 0
    for q in F:
        s0 |= 1 << q
    atoms = [s0]
    seen = {s0}
    dq = deque([s0])
    while dq:
        s = dq.popleft()
        for a in range(k):
            ns = 0
            for q in range(n):
                if (s >> trans[q][a]) & 1:
                    ns |= 1 << q
            if ns not in seen:
                seen.add(ns)
                atoms.append(ns)
                dq.append(ns)
    return atoms


def compute_fmin_partition_refinement(n, trans, F, order=None):
    """Theorem 1 algorithm: infix-pruned quasi-lex partition refinement on Q x R."""
    k = len(trans[0])
    if order is None:
        order = tuple(range(k))
    atoms = compute_atoms(n, trans, F)
    na = len(atoms)
    # Build initial single block containing all (q, ai) encoded as q * na + ai
    init_block = [(q, ai) for q in range(n) for ai in range(na)]
    blocks = [init_block]
    out = []
    dq = deque()

    def try_split(img):
        nonlocal blocks
        new_blocks = []
        split_any = False
        for blk in blocks:
            b_pos = []
            b_neg = []
            for q, ai in blk:
                if (atoms[ai] >> img[q]) & 1:
                    b_pos.append((q, ai))
                else:
                    b_neg.append((q, ai))
            if b_pos and b_neg:
                split_any = True
                new_blocks.append(b_pos)
                new_blocks.append(b_neg)
            else:
                new_blocks.append(blk)
        if split_any:
            blocks = new_blocks
        return split_any

    # Test empty word
    img0 = tuple(range(n))
    if try_split(img0):
        out.append(())
        dq.append(((), img0))

    # Infix-pruned quasi-lex BFS
    while dq:
        w, img = dq.popleft()
        for a in order:
            nimg = tuple(trans[img[q]][a] for q in range(n))
            if try_split(nimg):
                nw = w + (a,)
                out.append(nw)
                dq.append((nw, nimg))
    return set(out), len(atoms), len(blocks)


def compute_fmin_product_bfs(n, trans, F, order=None):
    """Independent reference algorithm: quasi-lex BFS on Q x Q for every pair of quotients."""
    k = len(trans[0])
    if order is None:
        order = tuple(range(k))
    atoms = compute_atoms(n, trans, F)
    bfs = {}
    for q1 in range(n):
        for q2 in range(n):
            seen = {(q1, q2)}
            lst = [(q1, q2, ())]
            dq = deque([(q1, q2, ())])
            while dq:
                p1, p2, w = dq.popleft()
                for a in order:
                    np = (trans[p1][a], trans[p2][a])
                    if np not in seen:
                        seen.add(np)
                        nw = w + (a,)
                        lst.append((np[0], np[1], nw))
                        dq.append((np[0], np[1], nw))
            bfs[(q1, q2)] = lst
    ts = [(q, ai) for q in range(n) for ai in range(len(atoms))]
    parent = list(range(len(ts)))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    out = set()
    for i in range(len(ts)):
        q1, a1 = ts[i]
        m1 = atoms[a1]
        for j in range(i + 1, len(ts)):
            q2, a2 = ts[j]
            m2 = atoms[a2]
            found = False
            for p1, p2, w in bfs[(q1, q2)]:
                if ((m1 >> p1) & 1) != ((m2 >> p2) & 1):
                    out.add(w)
                    found = True
                    break
            if not found:
                ri, rj = find(i), find(j)
                if ri != rj:
                    parent[rj] = ri
    M = len({find(i) for i in range(len(ts))})
    return out, len(atoms), M


def compute_fmin_bruteforce_words(n, trans, F, order, max_len):
    """Brute-force definition check directly over all words up to max_len."""
    atoms = compute_atoms(n, trans, F)
    # Enumerate all words in quasi-lex order up to max_len
    words = [()]
    cur = [()]
    for _ in range(max_len):
        nxt = []
        for w in cur:
            for a in order:
                nw = w + (a,)
                nxt.append(nw)
                words.append(nw)
        cur = nxt

    def run(q, w):
        s = q
        for a in w:
            s = trans[s][a]
        return s

    ts = [(q, ai) for q in range(n) for ai in range(len(atoms))]
    sigs = []
    for q, ai in ts:
        m = atoms[ai]
        sigs.append([((m >> run(q, w)) & 1) for w in words])
    out = set()
    for i in range(len(ts)):
        for j in range(i + 1, len(ts)):
            for wi, w in enumerate(words):
                if sigs[i][wi] != sigs[j][wi]:
                    out.add(w)
                    break
    return out


def check_infix_closed(S):
    for w in S:
        for i in range(len(w)):
            for j in range(i, len(w) + 1):
                if w[i:j] not in S:
                    return False
    return True


def suite_1_algorithm_vs_bruteforce():
    # Trivial n=1 languages: empty and Sigma*
    for F in (set(), {0}):
        f1, r1, m1 = compute_fmin_partition_refinement(1, [[0, 0]], F)
        f2, r2, m2 = compute_fmin_product_bfs(1, [[0, 0]], F)
        assert f1 == set() and f2 == set() and r1 == r2 == 1 and m1 == m2 == 1

    rng = random.Random(14070160)
    tested = 0
    bf_tested = 0
    max_ratio_seen = 0
    while tested < 250:
        n = rng.choice([2, 3, 4, 5])
        k = rng.choice([2, 3])
        if n == 5 and k == 3:
            k = 2
        trans = [[rng.randrange(n) for _ in range(k)] for _ in range(n)]
        F = {q for q in range(n) if rng.randrange(2) == 1}
        if not F or len(F) == n:
            continue
        if not is_minimal_complete_dfa(n, trans, F):
            continue
        tested += 1
        order = tuple(range(k))
        f1, r1, m1 = compute_fmin_partition_refinement(n, trans, F, order)
        f2, r2, m2 = compute_fmin_product_bfs(n, trans, F, order)
        assert f1 == f2, f"Mismatch PR vs ProductBFS: n={n} trans={trans} F={F}"
        assert r1 == r2 and m1 == m2
        assert check_infix_closed(f1), f"Not infix closed: {f1}"
        assert len(f1) <= m1 - 1, f"|F_min| > M - 1: {len(f1)} vs {m1 - 1}"
        for w in f1:
            assert len(w) <= n * n - 1, f"Word too long: {w} for n={n}"
        if len(f1) > max_ratio_seen:
            max_ratio_seen = len(f1)
        if (n == 2 and bf_tested < 20) or (n == 3 and k == 2 and bf_tested < 40):
            # Brute-force check over all words up to length n^2 - 1 (3 for n=2, 8 for n=3)
            f3 = compute_fmin_bruteforce_words(n, trans, F, order, n * n - 1)
            assert f1 == f3, f"Mismatch vs BruteForce: {f1} vs {f3}"
            bf_tested += 1
    print(f"STATS suite_1: random_minimal={tested} bruteforce_checked={bf_tested} max_fmin={max_ratio_seen}")
    assert tested == 250 and bf_tested >= 25
    print("PASS suite_1_algorithm_vs_bruteforce")


def brz_U(n):
    trans = []
    for q in range(n):
        a = 0 if q + 1 == n else q + 1
        b = 1 if q == 0 else (0 if q == 1 else q)
        c = 0 if q == n - 1 else q
        trans.append([a, b, c])
    return n, trans, {n - 1}


def compute_emin(n, trans, F):
    k = len(trans[0])
    atoms = compute_atoms(n, trans, F)
    # Shortest quasi-lex word reaching each state from 0
    xA = {0: ()}
    dq = deque([0])
    while dq:
        q = dq.popleft()
        for a in range(k):
            nq = trans[q][a]
            if nq not in xA:
                xA[nq] = xA[q] + (a,)
                dq.append(nq)
    emin = set()
    for i in range(len(atoms)):
        for j in range(i + 1, len(atoms)):
            diff = atoms[i] ^ atoms[j]
            best = min((xA[q] for q in range(n) if (diff >> q) & 1), key=lambda w: (len(w), w))
            emin.add(best)
    return emin


def suite_2_curated_witnesses_and_bounds():
    # A_4: binary 4-state minimal DFA achieving |F_min| = 13 > 3 = n - 1
    A4_trans = [[1, 0], [2, 0], [3, 1], [0, 2]]
    A4_F = {3}
    assert is_minimal_complete_dfa(4, A4_trans, A4_F)
    f1, r1, m1 = compute_fmin_partition_refinement(4, A4_trans, A4_F)
    f2, r2, m2 = compute_fmin_product_bfs(4, A4_trans, A4_F)
    expected_A4 = {
        (), (0,), (1,),
        (0, 0), (0, 1), (1, 0), (1, 1),
        (0, 0, 0), (0, 0, 1), (0, 1, 0), (0, 1, 1), (1, 0, 0), (1, 1, 0),
    }
    assert f1 == f2 == expected_A4
    assert r1 == r2 == 14 and m1 == m2 == 50 and len(f1) == 13
    assert check_infix_closed(f1)

    # Brzozowski universal witnesses U_2..U_6
    expected_U = {2: 3, 3: 6, 4: 11, 5: 18, 6: 27}
    for n, exp_sz in expected_U.items():
        nn, tr, ff = brz_U(n)
        assert is_minimal_complete_dfa(nn, tr, ff)
        fp, rp, mp = compute_fmin_partition_refinement(nn, tr, ff)
        assert rp == (1 << n), f"U_{n} atom count {rp}"
        assert len(fp) == exp_sz, f"U_{n} |F_min|={len(fp)} expected {exp_sz}"
        assert check_infix_closed(fp)
        assert len(fp) <= mp - 1
        if n <= 4:
            fb, rb, mb = compute_fmin_product_bfs(nn, tr, ff)
            assert fp == fb and rp == rb and mp == mb

    # cyc_swap_4: achieves maxlen = 4 on n = 4
    cs_trans = [[1, 1], [2, 0], [3, 2], [0, 3]]
    cs_F = {3}
    assert is_minimal_complete_dfa(4, cs_trans, cs_F)
    fcs, rcs, mcs = compute_fmin_partition_refinement(4, cs_trans, cs_F)
    fcs2, _, _ = compute_fmin_product_bfs(4, cs_trans, cs_F)
    assert fcs == fcs2 and len(fcs) == 9 and max(len(w) for w in fcs) == 4
    assert rcs == 4 and mcs == 16 and check_infix_closed(fcs)

    # Remark on E_min(U_2) = {eps, a}, size 2 = n > n - 1
    _, tr2, ff2 = brz_U(2)
    emin2 = compute_emin(2, tr2, ff2)
    assert emin2 == {(), (0,)}, f"E_min(U_2)={emin2}"
    print("PASS suite_2_curated_witnesses_and_bounds")


def suite_3_alternative_alphabet_order():
    A4_trans = [[1, 0], [2, 0], [3, 1], [0, 2]]
    A4_F = {3}
    f_fwd, r1, m1 = compute_fmin_partition_refinement(4, A4_trans, A4_F, (0, 1))
    f_rev, r2, m2 = compute_fmin_partition_refinement(4, A4_trans, A4_F, (1, 0))
    f_rev_bfs, r3, m3 = compute_fmin_product_bfs(4, A4_trans, A4_F, (1, 0))
    assert f_rev == f_rev_bfs and r1 == r2 == r3 == 14 and m1 == m2 == m3 == 50
    assert check_infix_closed(f_rev)
    assert f_fwd != f_rev
    # Also check all 6 permutations of U_3 alphabet
    _, tr3, ff3 = brz_U(3)
    for perm in [(0, 1, 2), (0, 2, 1), (1, 0, 2), (1, 2, 0), (2, 0, 1), (2, 1, 0)]:
        fp, _, _ = compute_fmin_partition_refinement(3, tr3, ff3, perm)
        fb, _, _ = compute_fmin_product_bfs(3, tr3, ff3, perm)
        assert fp == fb and check_infix_closed(fp)
    print(f"STATS suite_3: A4_fwd={len(f_fwd)} A4_rev={len(f_rev)}")
    print("PASS suite_3_alternative_alphabet_order")


def main():
    suite_0_ast_audit()
    suite_1_algorithm_vs_bruteforce()
    suite_2_curated_witnesses_and_bounds()
    suite_3_alternative_alphabet_order()
    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
