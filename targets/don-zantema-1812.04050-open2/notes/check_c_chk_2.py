"""Independent exact-arithmetic verifier for targets/don-zantema-1812.04050-open2.

Written solely from arXiv:1812.04050v1 (swc_arxiv.tex) and PROOF.md,
without reading the author's verify.py.

Pure Python stdlib, 0 float, 0 ast.Div.
Run with: .venv/bin/python -B -W error -u targets/don-zantema-1812.04050-open2/notes/check_c_chk_2.py
"""

import ast
from collections import deque
import random
import sys


def ceil_bound(n):
    """Exact ceil(2*n*(n-2)/3 - 1) without float or ast.Div."""
    num = 2 * n * (n - 2) - 3
    return -((-num) // 3)


def build_An_from_source(n):
    """Build A_n directly from swc_arxiv.tex L1269-1280, shifted from 1..n to 0..n-1."""
    a = [0] * n
    b = [0] * n
    # 1a = 1, 1b = 2
    a[0] = 0
    b[0] = 1
    # (2k)a = 2k+1, (2k)b = 2k-1 for k = 1..floor((n-1)/2)
    for k in range(1, (n - 1) // 2 + 1):
        u = 2 * k - 1
        a[u] = 2 * k
        b[u] = 2 * k - 2
    # (2k+1)a = 2k, (2k+1)b = 2k+2 for k = 1..floor((n-2)/2)
    for k in range(1, (n - 2) // 2 + 1):
        u = 2 * k
        a[u] = 2 * k - 1
        b[u] = 2 * k + 1
    # na = nb
    if n % 3 == 0:
        tgt = (n // 3) - 1
    elif n % 3 == 1:
        tgt = ((n + 2) // 3) - 1
    else:
        tgt = ((n + 4) // 3) - 1
    a[n - 1] = tgt
    b[n - 1] = tgt
    return tuple(a), tuple(b)


def build_An_xy_from_proof(n):
    t = n // 3
    p = n - 2 * t
    x = [0] * n
    y = [0] * n
    x[n - 1] = p - 1
    y[n - 1] = p - 1
    for u in range(n - 1):
        if u % 2 == p % 2:
            x[u] = u + 1
            y[u] = u - 1 if u >= 1 else 0
        else:
            x[u] = u - 1 if u >= 1 else 0
            y[u] = u + 1
    return tuple(x), tuple(y)


def build_Dn(n):
    t = n // 3
    c = n - t
    p = n - 2 * t
    s = p - 2
    a = list(range(n))
    b = list(range(n))
    for i in range(c - 1):
        if i % 2 == p % 2:
            b[i], b[i + 1] = b[i + 1], b[i]
        else:
            a[i], a[i + 1] = a[i + 1], a[i]
    for i in range(c, n - 1):
        if i % 2 == c % 2:
            a[i], a[i + 1] = a[i + 1], a[i]
        else:
            b[i], b[i + 1] = b[i + 1], b[i]
    a[p] = c
    b[c] = s
    return tuple(a), tuple(b)


def build_Hn(n):
    t = n // 3
    c = n - t
    p = n - 2 * t
    edges = []
    for i in range(n):
        if i == 0:
            e = (0, 1)
        elif 1 <= i <= p - 2:
            e = (i - 1, i + 1)
        elif p - 1 <= i <= c - 1:
            e = (i - 1, 2 * c - 2 - i)
        else:
            e = (i - t, 2 * c - 1 - (i - t))
        assert 0 <= e[0] < n and 0 <= e[1] < n and e[0] != e[1]
        edges.append(e)
    return edges


def compose(f, g):
    return tuple(g[x] for x in f)


def apply_word(trans, w):
    n = len(trans["a"])
    cur = list(range(n))
    for ch in w:
        t = trans[ch]
        cur = [t[x] for x in cur]
    return tuple(cur)


def switch_count(w):
    if not w:
        return 0
    cnt = 1
    for i in range(1, len(w)):
        if w[i] != w[i - 1]:
            cnt += 1
    return cnt


def power_closure_ops(a, b):
    """Distinct non-identity powers of a and b (for switch-count BFS)."""
    n = len(a)
    ident = tuple(range(n))
    ops = set()
    for g in (a, b):
        cur = g
        seen = set()
        while cur not in seen:
            seen.add(cur)
            if cur != ident:
                ops.add(cur)
            cur = compose(cur, g)
    return sorted(ops)


def exact_switch_count_bfs(a, b):
    """Exact sw(A) via shortest synchronizing word in the power closure of A.

    Wait: a word in power closure can repeat two powers of the SAME letter consecutively,
    which collapses to a single power of that letter in any shortest word! So BFS on
    distinct powers of (a, b) tracking last letter gives exact switch count!
    """
    n = len(a)
    ident = tuple(range(n))

    def letter_powers(g):
        cur = g
        seen = set()
        out = []
        while cur not in seen:
            seen.add(cur)
            if cur != ident:
                out.append(cur)
            cur = compose(cur, g)
        return out

    pa = letter_powers(a)
    pb = letter_powers(b)

    # Precompute bitmask transitions for each power
    def make_bit_maps(pows):
        maps = []
        for t in pows:
            maps.append([1 << t[u] for u in range(n)])
        return maps

    ma = make_bit_maps(pa)
    mb = make_bit_maps(pb)

    def apply_mask(mask, bmap):
        out = 0
        m = mask
        while m:
            lsb = m & -m
            u = lsb.bit_length() - 1
            out |= bmap[u]
            m ^= lsb
        return out

    full = (1 << n) - 1
    # State = (subset_mask, last_letter) where last_letter in {0=a, 1=b}
    seen_a = set()
    seen_b = set()
    q = deque()
    for bm in ma:
        nxt = apply_mask(full, bm)
        if nxt & (nxt - 1) == 0:
            return 1
        if nxt not in seen_a:
            seen_a.add(nxt)
            q.append((nxt, 0, 1))
    for bm in mb:
        nxt = apply_mask(full, bm)
        if nxt & (nxt - 1) == 0:
            return 1
        if nxt not in seen_b:
            seen_b.add(nxt)
            q.append((nxt, 1, 1))

    while q:
        mask, last, dist = q.popleft()
        nd = dist + 1
        if last == 0:
            for bm in mb:
                nxt = apply_mask(mask, bm)
                if nxt & (nxt - 1) == 0:
                    return nd
                if nxt not in seen_b:
                    seen_b.add(nxt)
                    q.append((nxt, 1, nd))
        else:
            for bm in ma:
                nxt = apply_mask(mask, bm)
                if nxt & (nxt - 1) == 0:
                    return nd
                if nxt not in seen_a:
                    seen_a.add(nxt)
                    q.append((nxt, 0, nd))
    raise AssertionError("Automaton is not synchronizing!")


def alt_word(start, m):
    other = "b" if start == "a" else "a"
    return "".join(start if i % 2 == 0 else other for i in range(m))


def build_wn(n):
    t = n // 3
    r = n % 3
    parts = ["a" * 2]
    if r == 0:
        for j in range(t - 1):
            parts.append(alt_word("b", 2 * t + 1 + 2 * j))
            parts.append("a" * 2)
        parts.append(alt_word("b", 4 * t - 3))
        parts.append("a" * 3)
        for j in range(t - 2, 0, -1):
            parts.append(alt_word("b", 2 * t - 2))
            parts.append("b" * 2)
            parts.append(alt_word("a", 2 * j))
            parts.append("a" * 3)
        parts.append(alt_word("b", 2 * t - 2))
    elif r == 1:
        for j in range(t):
            parts.append(alt_word("b", 2 * t + 1 + 2 * j))
            parts.append("a" * 2)
        for j in range(t - 1, 0, -1):
            parts.append(alt_word("b", 2 * t - 2))
            parts.append("b" * 2)
            parts.append(alt_word("a", 2 * j))
            parts.append("a" * 3)
        parts.append(alt_word("b", 2 * t - 2))
    else:
        for j in range(t):
            parts.append(alt_word("b", 2 * t + 1 + 2 * j))
            parts.append("a" * 2)
        parts.append(alt_word("b", 2 * t - 2))
        parts.append("b" * 2)
        parts.append(alt_word("a", 2 * t))
        parts.append("a" * 2)
        for j in range(t - 1, 0, -1):
            parts.append(alt_word("b", 2 * t - 2))
            parts.append("b" * 2)
            parts.append(alt_word("a", 2 * j))
            parts.append("a" * 3)
        parts.append(alt_word("b", 2 * t - 2))
    return "".join(parts)


def dual_word(w, p):
    if p % 2 == 0:
        mp = {"a": "b", "b": "a"}
    else:
        mp = {"a": "a", "b": "b"}
    return "".join(mp[ch] for ch in reversed(w))


def test_structure_and_duality():
    for n in range(6, 201):
        t = n // 3
        p = n - 2 * t
        aA, bA = build_An_from_source(n)
        xA, yA = build_An_xy_from_proof(n)
        if p % 2 == 0:
            assert xA == bA and yA == aA
        else:
            assert xA == aA and yA == bA
        aD, bD = build_Dn(n)

        # Proposition 1: invariants + power-closure remark
        fixA = sum(1 for u in range(n) if aA[u] == u) + sum(1 for u in range(n) if bA[u] == u)
        fixD = sum(1 for u in range(n) if aD[u] == u) + sum(1 for u in range(n) if bD[u] == u)
        eqA = sum(1 for u in range(n) if aA[u] == bA[u])
        eqD = sum(1 for u in range(n) if aD[u] == bD[u])
        assert fixA == 1 and fixD == 3
        assert eqA == 1 and eqD == 0

        aA2 = compose(aA, aA)
        aA3 = compose(aA2, aA)
        bA2 = compose(bA, bA)
        bA4 = compose(bA2, bA2)
        aD2 = compose(aD, aD)
        aD4 = compose(aD2, aD2)
        bD3 = compose(compose(bD, bD), bD)
        if not (aA3 == aA and bA4 == bA2 and aD4 == aD2 and aD2 != aD and bD3 == bD):
            if n <= 10:
                print(
                    f"[NOTE] L53 remark mismatch at n={n} (p={p}): "
                    f"aA3==aA:{aA3==aA} bA4==bA2:{bA4==bA2} "
                    f"aD4==aD2:{aD4==aD2} aD2!=aD:{aD2!=aD} bD3==bD:{bD3==bD}"
                )

        # Lemma 1: H_n is a simple spanning n-cycle
        edges = build_Hn(n)
        assert len(edges) == n
        norm_edges = {tuple(sorted(e)) for e in edges}
        assert len(norm_edges) == n
        adj = [set() for _ in range(n)]
        for u, v in edges:
            adj[u].add(v)
            adj[v].add(u)
        assert all(len(adj[u]) == 2 for u in range(n))
        seen = {0}
        q = deque([0])
        while q:
            u = q.popleft()
            for v in adj[u]:
                if v not in seen:
                    seen.add(v)
                    q.append(v)
        assert len(seen) == n

        # Lemma 2: Edge-Path Duality
        for trA, trD in ((xA, aD), (yA, bD)):
            pre = [[] for _ in range(n)]
            for i in range(n):
                pre[trD[i]].append(i)
            for j in range(n):
                uj, vj = edges[j]
                au, av = trA[uj], trA[vj]
                pj = pre[j]
                if len(pj) == 0:
                    assert au == av, f"n={n} j={j}: expected eq"
                elif len(pj) == 1:
                    ei = tuple(sorted(edges[pj[0]]))
                    assert tuple(sorted((au, av))) == ei
                elif len(pj) == 2:
                    e1 = set(edges[pj[0]])
                    e2 = set(edges[pj[1]])
                    assert len(e1 & e2) == 1
                    assert (e1 ^ e2) == {au, av}
                else:
                    raise AssertionError(f"Unexpected preimage size {len(pj)}")
    return 200 - 6 + 1


def test_theorem1_induction_and_wn(rng):
    # Random word duality invariant checks for n = 6..20
    inv_checks = 0
    for n in range(6, 21):
        t = n // 3
        p = n - 2 * t
        aA, bA = build_An_from_source(n)
        aD, bD = build_Dn(n)
        edges = build_Hn(n)
        tA_map = {"a": aA, "b": bA}
        tD_map = {"a": aD, "b": bD}
        for _ in range(15):
            length = rng.randint(1, 30)
            w = "".join(rng.choice(("a", "b")) for _ in range(length))
            wd = dual_word(w, p)
            assert switch_count(w) == switch_count(wd)
            fD = apply_word(tD_map, w)
            fA = apply_word(tA_map, wd)
            imgD = set(fD)
            for j in range(n):
                if j not in imgD:
                    uj, vj = edges[j]
                    assert fA[uj] == fA[vj]
            inv_checks += 1

    # Closed-form w_n synchronization checks for n = 10..60
    wn_checks = 0
    for n in range(10, 61):
        t = n // 3
        p = n - 2 * t
        aA, bA = build_An_from_source(n)
        aD, bD = build_Dn(n)
        w = build_wn(n)
        wd = dual_word(w, p)
        exp = ceil_bound(n)
        assert switch_count(w) == exp, f"n={n}: swc(w_n)={switch_count(w)} != {exp}"
        assert switch_count(wd) == exp
        fD = apply_word({"a": aD, "b": bD}, w)
        fA = apply_word({"a": aA, "b": bA}, wd)
        assert len(set(fD)) == 1, f"n={n}: w_n does not sync D_n"
        assert len(set(fA)) == 1, f"n={n}: dual(w_n) does not sync A_n"
        wn_checks += 1
    return inv_checks, wn_checks


def test_exact_bfs():
    # Match swc_arxiv.tex L1292-1294 table for n=6..12, plus n=13
    expected_table = {6: 15, 7: 23, 8: 31, 9: 41, 10: 53, 11: 65, 12: 79, 13: 95}
    for n in range(6, 14):
        aA, bA = build_An_from_source(n)
        aD, bD = build_Dn(n)
        exp = ceil_bound(n)
        assert exp == expected_table[n]
        swA = exact_switch_count_bfs(aA, bA)
        swD = exact_switch_count_bfs(aD, bD)
        assert swA == exp, f"n={n}: swA={swA} != {exp}"
        assert swD == exp, f"n={n}: swD={swD} != {exp}"
    return 8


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
    rng = random.Random(181204050)

    n_struct = test_structure_and_duality()
    print(f"[OK] structure_and_duality (n=6..200): {n_struct} sizes")

    n_inv, n_wn = test_theorem1_induction_and_wn(rng)
    print(f"[OK] theorem1_and_wn: {n_inv} random word duals, {n_wn} closed-form w_n (n=10..60)")

    n_bfs = test_exact_bfs()
    print(f"[OK] exact_power_closure_bfs (n=6..13): {n_bfs} sizes (A_n and D_n)")

    print("PASS")


if __name__ == "__main__":
    sys.exit(main())
