#!/usr/bin/env python3
"""Independent exact verification for targets/gonze-1704.04047-three-letter-tn/PROOF.md."""

import ast
from collections import deque
from pathlib import Path


def ast_purity_check(path: Path) -> None:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    floats = []
    truedivs = []
    float_calls = []
    random_refs = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats.append(node.lineno)
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            truedivs.append(node.lineno)
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Div):
            truedivs.append(node.lineno)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_calls.append(node.lineno)
        elif isinstance(node, ast.Name) and node.id == "random":
            random_refs.append(node.lineno)
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if "random" in alias.name:
                    random_refs.append(node.lineno)
        elif isinstance(node, ast.ImportFrom):
            if node.module and "random" in node.module:
                random_refs.append(node.lineno)
    assert floats == [], f"Float literals found at lines {floats}"
    assert truedivs == [], f"True-division ops found at lines {truedivs}"
    assert float_calls == [], f"float() calls found at lines {float_calls}"
    assert random_refs == [], f"random references found at lines {random_refs}"


def build_an_ab(m: int):
    """Build A_n (n = 2m - 1) directly in (A, B) coordinates:
    states 0..m-2 = A_0..A_{m-2}, states m-1..2m-2 = B_0..B_{m-1}.
    """
    n = 2 * m - 1

    def idxA(i: int) -> int:
        return i

    def idxB(j: int) -> int:
        return (m - 1) + j

    a = list(range(n))
    b = list(range(n))
    # a: (A0, A1, B0, B1), A_j <-> A_{m-j} (2<=j<=m-2), B_j <-> B_{m+1-j} (2<=j<=m-1)
    a[idxA(0)] = idxA(1)
    a[idxA(1)] = idxB(0)
    a[idxB(0)] = idxB(1)
    a[idxB(1)] = idxA(0)
    for j in range(2, m - 1):
        a[idxA(j)] = idxA(m - j)
    for j in range(2, m):
        a[idxB(j)] = idxB(m + 1 - j)

    # b': (A0, B2, B0, A2), fixes A1, B1, A_j <-> A_{m+1-j} (3<=j<=m-2), B_j <-> B_{m+2-j} (3<=j<=m-1)
    b[idxA(0)] = idxB(2)
    b[idxB(2)] = idxB(0)
    b[idxB(0)] = idxA(2)
    b[idxA(2)] = idxA(0)
    for j in range(3, m - 1):
        b[idxA(j)] = idxA(m + 1 - j)
    for j in range(3, m):
        b[idxB(j)] = idxB(m + 2 - j)

    c = list(range(n))
    c[idxA(1)] = idxB(1)
    return a, b, c


def build_fn_tweak(n: int):
    """Build A_n via the F_n + (q1, q3) output swap + c(q2 -> q4) construction."""
    a = list(range(n))
    b = list(range(n))
    a[0], a[1], a[2], a[3] = 1, 2, 3, 0
    b[0], b[4], b[2], b[5] = 4, 2, 5, 0
    for x in range(4, n):
        t = (x - 4) // 2
        if t % 2 == 0 and x + 2 < n:
            a[x], a[x + 2] = x + 2, x
        elif t % 2 == 1 and x + 2 < n:
            b[x], b[x + 2] = x + 2, x
    c = list(range(n))
    c[1] = 3
    return a, b, c


def comp(p, q):
    """Right-action composition: x.(pq) = (x.p).q."""
    return [q[p[i]] for i in range(len(p))]


def inv(p):
    r = [0] * len(p)
    for i, x in enumerate(p):
        r[x] = i
    return r


def pow_p(p, k: int):
    n = len(p)
    r = list(range(n))
    base = list(p)
    while k > 0:
        if k & 1:
            r = comp(r, base)
        base = comp(base, base)
        k >>= 1
    return r


def perm_parity(p) -> int:
    seen = [False] * len(p)
    cyc = 0
    for i in range(len(p)):
        if not seen[i]:
            cyc += 1
            j = i
            while not seen[j]:
                seen[j] = True
                j = p[j]
    return (len(p) - cyc) % 2


def N_potential(m: int, u: int, v: int) -> int:
    """Exact potential N({u, v}) defined in PROOF.md Section 3 (in (A, B) indexing)."""
    assert u != v
    is_A_u = u < m - 1
    is_A_v = v < m - 1
    if is_A_u and not is_A_v:
        i, j = u, v - (m - 1)
    elif (not is_A_u) and is_A_v:
        i, j = v, u - (m - 1)
    elif is_A_u and is_A_v:
        i, j = (u, v) if u < v else (v, u)
        d1 = j - i
        d2 = (m - 1) - d1
        if i == 0:
            off1 = 0
        elif i == 1:
            off1 = 1 if d1 == 1 else 3
        else:
            off1 = min(2 * i - 1, 2 * (m - 1 - j) + 2)
        b1 = 2 * m * d1 - 2 + off1
        if i == 0:
            off2 = 0 if d2 == 1 else 2
        elif i == 1:
            off2 = 0
        elif i == 2:
            off2 = -1
        else:
            off2 = 0
        b2 = 2 * m * d2 + off2
        return min(b1, b2)
    else:
        ui, vj = u - (m - 1), v - (m - 1)
        i, j = (ui, vj) if ui < vj else (vj, ui)
        d1 = j - i
        d2 = m - d1
        if i == 0:
            off1 = 2 if d1 == 1 else 3
        elif i == 1:
            off1 = 1
        elif i == 2:
            off1 = -1
        else:
            off1 = min(2 * i - 5, 2 * (m - 1 - j))
        b1 = 2 * (m - 1) * d1 + off1
        if i == 0:
            off2 = 0
        elif i == 1:
            off2 = 4
        else:
            off2 = 6
        b2 = 2 * (m - 1) * d2 - 2 + off2
        return min(b1, b2)

    # A x B block
    if (i, j) == (0, 0):
        return 1
    if (i, j) == (1, 1):
        return 0
    if (i, j) == (0, 1):
        return 2 * m - 1
    if (i, j) == (1, 0):
        return 2 * m
    d = j - i
    if d >= 1:
        f_diag = 2 * d * (m - 1) - 2 * i + 1
    else:
        f_diag = 2 * (-d) * (m - 1) + 2 * i - 2 + (1 if j == 0 else 0)
    f3 = 2 * (m - j + i) * (m - 1) + max(0, 2 * i - 2)
    f4 = 2 * (j - i + m) * (m - 1) - 2 * i + 1
    return min(f_diag, f3, f4)


def exact_reset_threshold_bfs(n: int, a, b, c):
    """Exact BFS on 2^n subsets from Q_n to a singleton."""
    full = (1 << n) - 1
    parent = {full: None}
    q = deque([full])
    while q:
        cur = q.popleft()
        if cur & (cur - 1) == 0:
            word = []
            st = cur
            while parent[st] is not None:
                prev, ch = parent[st]
                word.append(ch)
                st = prev
            return "".join(reversed(word))
        for ch, g in (("a", a), ("b", b), ("c", c)):
            nxt = 0
            t = cur
            while t:
                lsb = t & -t
                idx = lsb.bit_length() - 1
                nxt |= 1 << g[idx]
                t ^= lsb
            if nxt not in parent:
                parent[nxt] = (cur, ch)
                q.append(nxt)
    raise AssertionError("Not synchronizing")


def suite_1_monoid_tn() -> None:
    # Check isomorphism with F'_n, Lemma 1, Lemma 2 (3-cycle, parity, n=7 full group)
    for m in range(4, 27):
        n = 2 * m - 1
        a, b, c = build_an_ab(m)
        a_fn, b_fn, c_fn = build_fn_tweak(n)
        # Check exact isomorphism via ab cycle extraction on build_fn_tweak
        ab_fn = comp(a_fn, b_fn)
        seen = [False] * n
        cycs = []
        for i in range(n):
            if not seen[i]:
                cc = []
                j = i
                while not seen[j]:
                    seen[j] = True
                    cc.append(j)
                    j = ab_fn[j]
                cycs.append(cc)
        if len(cycs[0]) > len(cycs[1]):
            cycs = [cycs[1], cycs[0]]
        phi = cycs[0] + cycs[1]  # maps AB index -> F'_n index
        for x in range(n):
            assert a_fn[phi[x]] == phi[a[x]]
            assert b_fn[phi[x]] == phi[b[x]]
            assert c_fn[phi[x]] == phi[c[x]]

        # Lemma 1: ab' decomposition and g_A, g_B
        ab = comp(a, b)
        for i in range(m - 1):
            assert ab[i] == (i + 1) % (m - 1)
        for j in range(m):
            assert ab[(m - 1) + j] == (m - 1) + ((j + 1) % m)
        gA = pow_p(ab, m)
        gB = pow_p(ab, m - 1)
        for i in range(m - 1):
            assert gA[i] == (i + 1) % (m - 1)
            assert gB[i] == i
        for j in range(m):
            assert gA[(m - 1) + j] == (m - 1) + j
            assert gB[(m - 1) + j] == (m - 1) + ((j - 1) % m)

        # Lemma 2: explicit 3-cycle h3 = (A1, B2, B3)
        a2 = comp(a, a)
        h1 = comp(comp(a2, gB), comp(a2, inv(gB)))
        h2 = comp(comp(h1, gA), comp(inv(h1), inv(gA)))
        h3 = comp(comp(h2, gB), comp(inv(h2), inv(gB)))
        idxA1 = 1
        idxB2 = (m - 1) + 2
        idxB3 = (m - 1) + 3
        expected_h3 = list(range(n))
        expected_h3[idxA1] = idxB2
        expected_h3[idxB2] = idxB3
        expected_h3[idxB3] = idxA1
        assert h3 == expected_h3

        # Opposite parities of a and b'
        pa = perm_parity(a)
        pb = perm_parity(b)
        assert pa == m % 2 and pb == (m - 1) % 2 and (pa ^ pb) == 1
        # Rank of c is n - 1
        assert len(set(c)) == n - 1

    # Explicit full group order |<a, b'>| = 7! = 5040 at n=7 (m=4)
    a7, b7, _ = build_an_ab(4)
    G = {tuple(range(7))}
    q = deque([tuple(range(7))])
    while q:
        cur = q.popleft()
        for g in (a7, b7):
            nxt = tuple(g[cur[i]] for i in range(7))
            if nxt not in G:
                G.add(nxt)
                q.append(nxt)
    assert len(G) == 5040
    print("Suite 1 PASS: T_n isomorphism, Lemma 1, 3-cycle (A1,B2,B3), opposite parities (m=4..26), |G_7|=5040.")


def suite_2_potential_lemma3() -> None:
    for m in range(5, 31):
        n = 2 * m - 1
        a, b, c = build_an_ab(m)
        idxA1 = 1
        idxB1 = (m - 1) + 1
        assert N_potential(m, idxA1, idxB1) == 0

        for u in range(n):
            for v in range(u + 1, n):
                nuv = N_potential(m, u, v)
                assert nuv >= 0
                if u == idxA1 and v == idxB1:
                    continue
                for g in (a, b, c):
                    nu, nv = g[u], g[v]
                    assert nu != nv
                    assert N_potential(m, nu, nv) >= nuv - 1

        # Main Theorem witness pairs
        if m % 2 == 0:
            p1, p2 = (m - 1) + 1, (m - 1) + (1 + m // 2)
            assert N_potential(m, p1, p2) == (n * n + 3) // 4
        else:
            p1, p2 = 1, 1 + (m - 1) // 2
            assert N_potential(m, p1, p2) == (n * n - 1) // 4
        assert 1 + N_potential(m, p1, p2) >= (n * n + 3) // 4

    print("Suite 2 PASS: Potential Lemma 3 & witness pairs verified across all pairs for odd n=9..59 (m=5..30).")


def suite_3_exact_reset_thresholds() -> None:
    expected = {7: 27, 9: 44, 11: 65, 13: 90}
    for n, target_rt in expected.items():
        m = (n + 1) // 2
        assert target_rt == (n * n + n - 2) // 2
        a, b, c = build_an_ab(m)
        w = exact_reset_threshold_bfs(n, a, b, c)
        assert len(w) == target_rt
        # Simulate word on all states
        s = set(range(n))
        for ch in w:
            g = a if ch == "a" else (b if ch == "b" else c)
            s = {g[x] for x in s}
        assert len(s) == 1
        assert len(w) >= (n * n + 3) // 4
    print("Suite 3 PASS: Exact subset-BFS reset thresholds verified for n=7,9,11,13: 27, 44, 65, 90.")


def main() -> None:
    ast_purity_check(Path(__file__).resolve())
    print("Suite 0 PASS: verify.py AST purity check clean (no floats, true divisions, float(), or random).")
    suite_1_monoid_tn()
    suite_2_potential_lemma3()
    suite_3_exact_reset_thresholds()
    print("ALL VERIFICATION SUITES PASS")


if __name__ == "__main__":
    main()
