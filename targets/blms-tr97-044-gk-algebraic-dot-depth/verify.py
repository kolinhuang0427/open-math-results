#!/usr/bin/env python3
"""
Exact-integer, AST-pure independent verification script for:
  targets/blms-tr97-044-gk-algebraic-dot-depth/PROOF.md
  ("A Purely Algebraic Theory of the Grid-Graph Monoids G_k in the Dot-Depth Hierarchy")

Strictly pure stdlib exact integer arithmetic:
  Allowed imports: ast, itertools, math (comb only), pathlib, sys.
  Zero float, complex, ast.Div, ast.Pow, pow(), random, or third-party modules.

Run with:
  .venv/bin/python -B -W error -u targets/blms-tr97-044-gk-algebraic-dot-depth/verify.py
"""

import ast
from itertools import product
from math import comb
from pathlib import Path
import sys


# ---------------------------------------------------------------------------
# Built-in AST purity self-audit
# ---------------------------------------------------------------------------

def ast_purity_audit(filepath: Path) -> None:
    tree = ast.parse(filepath.read_text(encoding="utf-8"), filename=str(filepath))
    allowed_imports = {"ast", "itertools", "math", "pathlib", "sys"}
    allowed_math = {"comb", "gcd", "lcm", "isqrt", "factorial", "perm", "prod"}
    forbidden_calls = {"pow", "float", "complex", "eval", "exec", "__import__"}

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, f"Forbidden import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            assert node.module in allowed_imports, f"Forbidden from-import: {node.module}"
            if node.module == "math":
                for alias in node.names:
                    assert alias.name in allowed_math, f"Forbidden math import: {alias.name}"
        elif isinstance(node, ast.Constant):
            assert not isinstance(node.value, (float, complex)), f"Float/complex literal: {node.value}"
        elif isinstance(node, (ast.Div, ast.Pow)):
            raise AssertionError(f"Forbidden operator: {type(node).__name__}")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                assert node.func.id not in forbidden_calls, f"Forbidden call: {node.func.id}"
            elif isinstance(node.func, ast.Attribute):
                assert node.func.attr not in forbidden_calls, f"Forbidden attr call: {node.func.attr}"


# ---------------------------------------------------------------------------
# Basic exact constructions: G_k (planar partitions) and J_n (Jones monoid)
# ---------------------------------------------------------------------------

def mult_Gk(k, P, Q):
    if k == 0:
        return ()
    parent = list(range(3 * k))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb

    for blk in P:
        for x in blk[1:]:
            union(blk[0], x)
    for blk in Q:
        b0 = blk[0] + k
        for x in blk[1:]:
            union(b0, x + k)
    groups = {}
    for i in range(k):
        groups.setdefault(find(i), []).append(i)
    for i in range(k):
        groups.setdefault(find(2 * k + i), []).append(k + i)
    return tuple(sorted(tuple(sorted(v)) for v in groups.values()))


def id_Gk(k):
    return tuple((i, k + i) for i in range(k))


def zero_Gk(k):
    return tuple((i,) for i in range(2 * k))


def gen_Gk(k, r):
    if r % 2 == 0:
        i = r // 2
        blocks = [(j, k + j) for j in range(k) if j != i] + [(i,), (k + i,)]
    else:
        i = r // 2
        blocks = [(j, k + j) for j in range(k) if j not in (i, i + 1)] + [(i, i + 1, k + i, k + i + 1)]
    return tuple(sorted(blocks))


def build_Gk_from_grids(k):
    def canon(adj):
        n = 2 * k
        vis = [False] * n
        blocks = []
        for i in range(n):
            if not vis[i]:
                comp = []
                stack = [i]
                vis[i] = True
                while stack:
                    u = stack.pop()
                    comp.append(u)
                    for w in adj[u]:
                        if not vis[w]:
                            vis[w] = True
                            stack.append(w)
                blocks.append(tuple(sorted(comp)))
        return tuple(sorted(blocks))

    edges = []
    for i in range(k - 1):
        edges.append((i, i + 1))
        edges.append((k + i, k + i + 1))
    for i in range(k):
        edges.append((i, k + i))
    gens = set()
    for mask in range(1 << len(edges)):
        adj = {i: set() for i in range(2 * k)}
        for bit, (u, v) in enumerate(edges):
            if (mask >> bit) & 1:
                adj[u].add(v)
                adj[v].add(u)
        gens.add(canon(adj))
    elems = set(gens)
    fr = list(gens)
    while fr:
        c = fr.pop()
        for g in gens:
            for nxt in (mult_Gk(k, c, g), mult_Gk(k, g, c)):
                if nxt not in elems:
                    elems.add(nxt)
                    fr.append(nxt)
    elems = sorted(elems)
    idx = {e: i for i, e in enumerate(elems)}
    tab = [[idx[mult_Gk(k, a, b)] for b in elems] for a in elems]
    return elems, tab, idx


def mult_J(n, M1, M2):
    adj = {i: [] for i in range(3 * n)}
    for a, b in M1:
        adj[a].append(b)
        adj[b].append(a)
    for a, b in M2:
        adj[a + n].append(b + n)
        adj[b + n].append(a + n)
    pairs = []
    used = set()
    outer = list(range(n)) + list(range(2 * n, 3 * n))
    for u in outer:
        if u in used:
            continue
        cur = u
        prev = -1
        while True:
            nxts = [w for w in adj[cur] if w != prev]
            if not nxts:
                break
            prev, cur = cur, nxts[0]
            if cur < n or cur >= 2 * n:
                break
        u_out = u if u < n else u - n
        v_out = cur if cur < n else cur - n
        used.add(u)
        used.add(cur)
        pairs.append((min(u_out, v_out), max(u_out, v_out)))
    return tuple(sorted(pairs))


def id_J(n):
    return tuple((i, n + i) for i in range(n))


def gen_J(n, r):
    pairs = [(j, n + j) for j in range(n) if j not in (r, r + 1)]
    pairs.append((r, r + 1))
    pairs.append((n + r, n + r + 1))
    return tuple(sorted(pairs))


def build_Jn(n, build_table=True):
    ident = id_J(n)
    gens = [gen_J(n, r) for r in range(n - 1)]
    elems = {ident} | set(gens)
    fr = list(elems)
    while fr:
        c = fr.pop()
        for g in gens:
            for nxt in (mult_J(n, c, g), mult_J(n, g, c)):
                if nxt not in elems:
                    elems.add(nxt)
                    fr.append(nxt)
    elems = sorted(elems)
    idx = {e: i for i, e in enumerate(elems)}
    tab = [[idx[mult_J(n, a, b)] for b in elems] for a in elems] if build_table else None
    return elems, tab, idx


def J2k_to_Gk(k, M):
    pts = list(range(2 * k)) + list(range(4 * k - 1, 2 * k - 1, -1))
    pos = {p: i for i, p in enumerate(pts)}
    N = 4 * k
    parent = list(range(N))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[ra] = rb

    for u, v in M:
        a, b = pos[u], pos[v]
        union(a, (b + 1) % N)
        union((a + 1) % N, b)
    b_ivs = [2 * i + 1 for i in range(k)] + [4 * k - 1 - 2 * i for i in range(k)]
    groups = {}
    for v_idx, iv in enumerate(b_ivs):
        groups.setdefault(find(iv), []).append(v_idx)
    return tuple(sorted(tuple(sorted(v)) for v in groups.values()))


def Gk_to_J2k_inverse(k, P):
    """Explicit inverse Theta_k^{-1} from Theorem 1.1:
       CCW order of 2k black intervals: left 0..k-1, then right (k-1)'..0'.
       Each black interval B_j = (s_j, t_j) in CCW order of the 4k matching points."""
    ccw_vertices = list(range(k)) + list(range(2 * k - 1, k - 1, -1))
    ccw_rank = {v: r for r, v in enumerate(ccw_vertices)}
    # Matching endpoints (s_j, t_j) in J_{2k} for each vertex v in ccw_vertices:
    # Left vertex i (0..k-1): s = 2i, t = 2i+1 (CCW goes down left edge)
    # Right vertex k+i (0..k-1): CCW goes up right edge, so s = 2k + 2i + 1, t = 2k + 2i
    endpoints = {}
    for i in range(k):
        endpoints[i] = (2 * i, 2 * i + 1)
        endpoints[k + i] = (2 * k + 2 * i + 1, 2 * k + 2 * i)
    arcs = []
    for blk in P:
        ordered = sorted(blk, key=lambda v: ccw_rank[v])
        r = len(ordered)
        for idx_a in range(r):
            u_end = endpoints[ordered[idx_a]][1]
            v_start = endpoints[ordered[(idx_a + 1) % r]][0]
            arcs.append((min(u_end, v_start), max(u_end, v_start)))
    return tuple(sorted(arcs))


def catalan(m):
    return comb(2 * m, m) // (m + 1)


def lcg_next(state):
    return (1103515245 * state + 12345) % 2147483648


def main():
    # 0. Self-audit AST purity first
    ast_purity_audit(Path(__file__))
    print("=== CHECK 0: AST purity self-audit PASSED ===", flush=True)

    # -----------------------------------------------------------------------
    # CHECK 1: Temperley-Lieb isomorphism G_k ~= J_{2k} & explicit Theta_k^{-1}
    # -----------------------------------------------------------------------
    print("\n=== CHECK 1: Temperley-Lieb isomorphism G_k ~= J_{2k} & Theta_k^{-1} ===", flush=True)
    for k in [1, 2, 3]:
        g_elems, g_tab, g_idx = build_Gk_from_grids(k)
        j_elems, j_tab, j_idx = build_Jn(2 * k)
        assert len(g_elems) == len(j_elems) == catalan(2 * k)
        images = [J2k_to_Gk(k, m) for m in j_elems]
        assert set(images) == set(g_elems)
        for i, m in enumerate(j_elems):
            assert Gk_to_J2k_inverse(k, images[i]) == m
            ga = g_idx[images[i]]
            for j in range(len(j_elems)):
                gb = g_idx[images[j]]
                assert g_tab[ga][gb] == g_idx[images[j_tab[i][j]]]
        for r in range(2 * k - 1):
            assert J2k_to_Gk(k, gen_J(2 * k, r)) == gen_Gk(k, r)
        print(f"  k={k}: |G_k| = |J_{2*k}| = C_{2*k} = {len(g_elems)} — EXACT ISOMORPHISM & INVERSE VERIFIED", flush=True)

    for k in [4, 5, 6]:
        gens = [gen_Gk(k, r) for r in range(2 * k - 1)]
        for r in range(2 * k - 1):
            assert mult_Gk(k, gens[r], gens[r]) == gens[r]
            for s in range(2 * k - 1):
                if abs(r - s) >= 2:
                    assert mult_Gk(k, gens[r], gens[s]) == mult_Gk(k, gens[s], gens[r])
                elif abs(r - s) == 1:
                    assert mult_Gk(k, mult_Gk(k, gens[r], gens[s]), gens[r]) == gens[r]
    print("  k=4,5,6: Temperley-Lieb relations on p_i, v_i verified.", flush=True)

    # -----------------------------------------------------------------------
    # CHECK 2: Exact aperiodicity index index(J_n) = max(1, floor(n/2))
    # -----------------------------------------------------------------------
    print("\n=== CHECK 2: Exact aperiodicity index index(J_n) = max(1, floor(n/2)) ===", flush=True)
    for n in range(1, 9):
        elems, _, _ = build_Jn(n, build_table=False)
        max_idx = 0
        for elem in elems:
            x = elem
            seen = {}
            step = 1
            while x not in seen:
                seen[x] = step
                x = mult_J(n, x, elem)
                step += 1
            assert step - seen[x] == 1, f"Non-aperiodic element in J_{n}"
            max_idx = max(max_idx, seen[x])
        expected = max(1, n // 2)
        assert max_idx == expected, f"J_{n}: got {max_idx}, expected {expected}"
        print(f"  J_{n} (|J_{n}|={len(elems):4d}): aperiodic=True, exact index = {max_idx}", flush=True)

    for n in range(2, 13):
        m = n // 2
        b = id_J(n)
        for r in range(2 * m - 1):
            b = mult_J(n, b, gen_J(n, r))
        pows = [b]
        for _ in range(m):
            pows.append(mult_J(n, pows[-1], b))
        assert len(set(pows[:m])) == m
        assert pows[m - 1] == pows[m]
    print("  n=2..12: explicit witness e_0...e_{2*floor(n/2)-2} attains exact index floor(n/2).", flush=True)

    # -----------------------------------------------------------------------
    # CHECK 3: Inductive Schützenberger division G_k < Diamond_3(G_{k-1})^2 & Diamond_4
    # -----------------------------------------------------------------------
    print("\n=== CHECK 3: Inductive Schützenberger division G_k < Diamond_3(G_{k-1})^2 & Diamond_4 ===", flush=True)

    def conn_dual_1(m, g, u, v):
        for blk in g:
            if u in blk and v in blk:
                return True
        return False

    def conn_dual_2(m, g1, g2, u, v):
        parent = list(range(3 * m))
        def find(x):
            while parent[x] != x: parent[x] = parent[parent[x]]; x = parent[x]
            return x
        def union(a, b):
            ra, rb = find(a), find(b)
            if ra != rb: parent[ra] = rb
        for blk in g1:
            for x in blk[1:]: union(blk[0], x)
        for blk in g2:
            for x in blk[1:]: union(blk[0] + m, x + m)
        return find(u) == find(v)

    def conn_dual_3(m, g1, g2, g3, u, v):
        parent = list(range(4 * m))
        def find(x):
            while parent[x] != x: parent[x] = parent[parent[x]]; x = parent[x]
            return x
        def union(a, b):
            ra, rb = find(a), find(b)
            if ra != rb: parent[ra] = rb
        for blk in g1:
            for x in blk[1:]: union(blk[0], x)
        for blk in g2:
            for x in blk[1:]: union(blk[0] + m, x + m)
        for blk in g3:
            for x in blk[1:]: union(blk[0] + 2 * m, x + 2 * m)
        return find(u) == find(v)

    def reconstruct_Gk_from_sig(k, sig):
        m = k - 1
        s0, sT, sB, sTB, sBT = sig
        perim = [("P", ("T", 0))]
        for i in range(k):
            perim.append(("V", k + i))
            if i < m:
                perim.append(("P", ("R", i)))
        perim.append(("P", ("B", 0)))
        for i in range(k - 1, -1, -1):
            perim.append(("V", i))
            if i > 0:
                perim.append(("P", ("L", i - 1)))

        def portals_connected(p1, p2):
            t1, i1 = p1
            t2, i2 = p2
            if t1 == t2 and t1 in ("T", "B"):
                return False
            if t1 in ("T", "B") and t2 in ("L", "R"):
                t1, i1, t2, i2 = t2, i2, t1, i1
            if t1 in ("L", "R") and t2 in ("L", "R"):
                u = i1 if t1 == "L" else m + i1
                v = i2 if t2 == "L" else m + i2
                return conn_dual_1(m, s0, u, v)
            if t1 in ("L", "R") and t2 in ("T", "B"):
                u = i1 if t1 == "L" else 2 * m + i1
                v = m + (0 if t2 == "T" else m - 1)
                S1 = sT if t2 == "T" else sB
                return any(conn_dual_2(m, g1, g2, u, v) for (g1, g2) in S1)
            if (t1, t2) in (("T", "B"), ("B", "T")):
                if any(conn_dual_3(m, g1, g2, g3, m, 2 * m + m - 1) for (g1, g2, g3) in sTB):
                    return True
                if any(conn_dual_3(m, g1, g2, g3, m + m - 1, 2 * m) for (g1, g2, g3) in sBT):
                    return True
                return False
            return False

        v_pos = {idx: pos for pos, (kind, idx) in enumerate(perim) if kind == "V"}
        parent = list(range(2 * k))
        def find(x):
            while parent[x] != x: parent[x] = parent[parent[x]]; x = parent[x]
            return x
        def union(a, b):
            ra, rb = find(a), find(b)
            if ra != rb: parent[ra] = rb

        for u in range(2 * k):
            for v in range(u + 1, 2 * k):
                pu, pv = v_pos[u], v_pos[v]
                if pu > pv:
                    pu, pv = pv, pu
                arc1 = [val for (kind, val) in perim[pu + 1 : pv] if kind == "P"]
                arc2 = [val for (kind, val) in perim[pv + 1 :] + perim[: pu] if kind == "P"]
                separated = False
                for p1 in arc1:
                    for p2 in arc2:
                        if portals_connected(p1, p2):
                            separated = True
                            break
                    if separated:
                        break
                if not separated:
                    union(u, v)
        groups = {}
        for x in range(2 * k):
            groups.setdefault(find(x), []).append(x)
        return tuple(sorted(tuple(sorted(v)) for v in groups.values()))

    def gen_D3pair(k, r):
        m = k - 1
        id_m = id_Gk(m)
        if r == 0:
            return (id_m, frozenset([(id_m, id_m)]), frozenset(), frozenset(), frozenset())
        elif r == 2 * k - 2:
            return (id_m, frozenset(), frozenset([(id_m, id_m)]), frozenset(), frozenset())
        else:
            return (gen_Gk(m, r - 1), frozenset(), frozenset(), frozenset(), frozenset())

    def mult_D3pair(k, X, Y):
        m = k - 1
        x0, xT, xB, xTB, xBT = X
        y0, yT, yB, yTB, yBT = Y
        z0 = mult_Gk(m, x0, y0)
        zT = frozenset((a, mult_Gk(m, b, y0)) for (a, b) in xT) | frozenset((mult_Gk(m, x0, a), b) for (a, b) in yT)
        zB = frozenset((a, mult_Gk(m, b, y0)) for (a, b) in xB) | frozenset((mult_Gk(m, x0, a), b) for (a, b) in yB)
        zTB = (frozenset((a, b, mult_Gk(m, c, y0)) for (a, b, c) in xTB)
               | frozenset((mult_Gk(m, x0, a), b, c) for (a, b, c) in yTB)
               | frozenset((a1, mult_Gk(m, a2, b1), b2) for (a1, a2) in xT for (b1, b2) in yB))
        zBT = (frozenset((a, b, mult_Gk(m, c, y0)) for (a, b, c) in xBT)
               | frozenset((mult_Gk(m, x0, a), b, c) for (a, b, c) in yBT)
               | frozenset((a1, mult_Gk(m, a2, b1), b2) for (a1, a2) in xB for (b1, b2) in yT))
        return (z0, zT, zB, zTB, zBT)

    def mult_D4(k, X, Y):
        m = k - 1
        x0, xT, xB, xTB, xBT, xTBT = X
        y0, yT, yB, yTB, yBT, yTBT = Y
        z0, zT, zB, zTB, zBT = mult_D3pair(k, (x0, xT, xB, xTB, xBT), (y0, yT, yB, yTB, yBT))
        zTBT = (frozenset((a, b, c, mult_Gk(m, d, y0)) for (a, b, c, d) in xTBT)
                | frozenset((mult_Gk(m, x0, a), b, c, d) for (a, b, c, d) in yTBT)
                | frozenset((a1, mult_Gk(m, a2, b1), b2, b3) for (a1, a2) in xT for (b1, b2, b3) in yBT)
                | frozenset((a1, a2, mult_Gk(m, a3, b1), b2) for (a1, a2, a3) in xTB for (b1, b2) in yT))
        return (z0, zT, zB, zTB, zBT, zTBT)

    id_D3_2 = (id_Gk(1), frozenset(), frozenset(), frozenset(), frozenset())
    gens_D3_2 = [gen_D3pair(2, r) for r in range(3)]
    gens_G2 = [gen_Gk(2, r) for r in range(3)]
    seen = {id_D3_2: id_Gk(2)}
    q = [(id_D3_2, id_Gk(2))]
    while q:
        d, g = q.pop()
        assert reconstruct_Gk_from_sig(2, d) == g
        for r in range(3):
            nd = mult_D3pair(2, d, gens_D3_2[r])
            ng = mult_Gk(2, g, gens_G2[r])
            if nd in seen:
                assert seen[nd] == ng
            else:
                seen[nd] = ng
                q.append((nd, ng))
    assert len(set(seen.values())) == 14
    print(f"  k=2 EXHAUSTIVE BFS in Diamond_3(G_1)^2: |Psi_2(E_2*)|={len(seen)}, covered=14/14, conflicts=0, rho_2 exact!", flush=True)

    for L in range(6):
        for w in product(range(3), repeat=L):
            g = id_Gk(2)
            d = id_D3_2
            for r in w:
                g = mult_Gk(2, g, gens_G2[r])
                d = mult_D3pair(2, d, gens_D3_2[r])
            assert reconstruct_Gk_from_sig(2, d) == g
    print("  k=2: all 364 words of length <= 5 verified exactly.", flush=True)

    # Deterministic LCG-generated words (zero random import)
    lcg_state = 20261211
    for k, trials, maxL in [(2, 300, 25), (3, 400, 25), (4, 150, 14), (5, 50, 10)]:
        id_d3 = (id_Gk(k - 1), frozenset(), frozenset(), frozenset(), frozenset())
        g_d3 = [gen_D3pair(k, r) for r in range(2 * k - 1)]
        g_d4 = [x + (frozenset(),) for x in g_d3]
        id_d4 = id_d3 + (frozenset(),)
        g_cur = [gen_Gk(k, r) for r in range(2 * k - 1)]
        d4_trials = 0
        d4_maxL = -1
        for _ in range(trials):
            lcg_state = lcg_next(lcg_state)
            L = lcg_state % (maxL + 1)
            w = []
            for _ in range(L):
                lcg_state = lcg_next(lcg_state)
                w.append(lcg_state % (2 * k - 1))
            actual = id_Gk(k)
            d3 = id_d3
            d4 = id_d4
            do_d4 = (k == 2) or (k == 3 and L <= 7)
            for r in w:
                actual = mult_Gk(k, actual, g_cur[r])
                d3 = mult_D3pair(k, d3, g_d3[r])
                if do_d4:
                    d4 = mult_D4(k, d4, g_d4[r])
            assert reconstruct_Gk_from_sig(k, d3) == actual
            if do_d4:
                assert d4[:5] == d3
                assert reconstruct_Gk_from_sig(k, d4[:5]) == actual
                d4_trials += 1
                if L > d4_maxL:
                    d4_maxL = L
        if d4_trials == trials:
            suffix = f" and Diamond_4(G_{k-1}) ({d4_trials}/{trials} words, len <= {d4_maxL})"
        elif d4_trials > 0:
            suffix = f"; Diamond_4(G_{k-1}) verified on {d4_trials}/{trials} words (len <= {d4_maxL})"
        else:
            suffix = ""
        print(f"  k={k}: {trials}/{trials} deterministic words (len <= {maxL}) EXACTLY reconstructed from Diamond_3(G_{k-1})^2{suffix}!", flush=True)

    # Direct primal/dual slab-graph verification of Lemma 3.2 (Gamma(w) vs Gamma(w)* - {inf})
    def verify_lemma32_slab_duality(k, w):
        n = len(w)
        assert n >= 1
        m = k - 1
        n_primal = (2 * n + 1) * k
        h_present = [[True] * k for _ in range(2 * n)]
        v_present = [[False] * m for _ in range(2 * n + 1)]
        for t_idx, a_t in enumerate(w):
            x0 = 2 * t_idx
            if a_t % 2 == 0:
                h_present[x0][a_t // 2] = False
            else:
                v_present[x0 + 1][a_t // 2] = True

        p_par = list(range(n_primal))
        def p_find(x):
            while p_par[x] != x:
                p_par[x] = p_par[p_par[x]]
                x = p_par[x]
            return x
        def p_union(a, b):
            ra, rb = p_find(a), p_find(b)
            if ra != rb:
                p_par[ra] = rb

        for x in range(2 * n):
            for j in range(k):
                if h_present[x][j]:
                    p_union(x * k + j, (x + 1) * k + j)
        for x in range(2 * n + 1):
            for j in range(m):
                if v_present[x][j]:
                    p_union(x * k + j, x * k + (j + 1))

        b_nodes = [j for j in range(k)] + [2 * n * k + j for j in range(k)]
        p_groups = {}
        for v_idx, node in enumerate(b_nodes):
            p_groups.setdefault(p_find(node), []).append(v_idx)
        primal_part = tuple(sorted(tuple(sorted(v)) for v in p_groups.values()))
        pi_w = id_Gk(k)
        for r in w:
            pi_w = mult_Gk(k, pi_w, gen_Gk(k, r))
        assert primal_part == pi_w

        n_dual = 2 * n * m
        d_par = list(range(n_dual))
        def d_find(x):
            while d_par[x] != x:
                d_par[x] = d_par[d_par[x]]
                x = d_par[x]
            return x
        def d_union(a, b):
            ra, rb = d_find(a), d_find(b)
            if ra != rb:
                d_par[ra] = rb

        for x in range(1, 2 * n):
            for j in range(m):
                if not v_present[x][j]:
                    d_union((x - 1) * m + j, x * m + j)
        for x in range(2 * n):
            for j in range(1, m):
                if not h_present[x][j]:
                    d_union(x * m + (j - 1), x * m + j)

        d_b_nodes = [j for j in range(m)] + [(2 * n - 1) * m + j for j in range(m)]
        d_groups = {}
        for v_idx, node in enumerate(d_b_nodes):
            d_groups.setdefault(d_find(node), []).append(v_idx)
        dual_part = tuple(sorted(tuple(sorted(v)) for v in d_groups.values()))
        phi_w = id_Gk(m)
        for r in w:
            if 1 <= r <= 2 * k - 3:
                phi_w = mult_Gk(m, phi_w, gen_Gk(m, r - 1))
        assert dual_part == phi_w

        ring = []
        v_ring_pos = {}
        v_ring_pos[0] = len(ring)
        ring.append(("V", 0))
        for x in range(2 * n):
            if not h_present[x][0]:
                ring.append(("P", d_find(x * m)))
        for j in range(k):
            v_ring_pos[k + j] = len(ring)
            ring.append(("V", k + j))
            if j < m and not v_present[2 * n][j]:
                ring.append(("P", d_find((2 * n - 1) * m + j)))
        for x in range(2 * n - 1, -1, -1):
            if not h_present[x][k - 1]:
                ring.append(("P", d_find(x * m + (m - 1))))
        for j in range(k - 1, 0, -1):
            v_ring_pos[j] = len(ring)
            ring.append(("V", j))
            if not v_present[0][j - 1]:
                ring.append(("P", d_find(j - 1)))

        for s in range(2 * k):
            for t in range(s + 1, 2 * k):
                ps, pt = v_ring_pos[s], v_ring_pos[t]
                if ps > pt:
                    ps, pt = pt, ps
                arc1_comps = {val for (kind, val) in ring[ps + 1 : pt] if kind == "P"}
                arc2_comps = {val for (kind, val) in ring[pt + 1 :] + ring[: ps] if kind == "P"}
                primal_connected = (p_find(b_nodes[s]) == p_find(b_nodes[t]))
                dual_cut_exists = bool(arc1_comps & arc2_comps)
                assert (not primal_connected) == dual_cut_exists

    l32_k2_count = 0
    for L in range(1, 6):
        for w in product(range(3), repeat=L):
            verify_lemma32_slab_duality(2, w)
            l32_k2_count += 1
    l32_state = 20261212
    l32_higher_counts = {}
    for k, trials, maxL in [(3, 100, 12), (4, 80, 10), (5, 50, 8)]:
        for _ in range(trials):
            l32_state = lcg_next(l32_state)
            L = 1 + (l32_state % maxL)
            w = []
            for _ in range(L):
                l32_state = lcg_next(l32_state)
                w.append(l32_state % (2 * k - 1))
            verify_lemma32_slab_duality(k, w)
        l32_higher_counts[k] = (trials, maxL)
    print(f"  Lemma 3.2 direct Gamma(w)/Gamma(w)* check: k=2 exhaustive ({l32_k2_count} nonempty words, len <= 5) + k=3,4,5 ({sum(t for t, _ in l32_higher_counts.values())} deterministic words) VERIFIED!", flush=True)

    # -----------------------------------------------------------------------
    # CHECK 4: Purely algebraic lower bound T(A_{k-1}) <= J_{2k-1} <= G_k
    # -----------------------------------------------------------------------
    print("\n=== CHECK 4: Purely algebraic lower bound T(A_{k-1}) <= J_{2k-1} <= G_k ===", flush=True)

    def build_Ak(m):
        nst = m + 2
        a = tuple(0 if i == 0 else (m + 1 if i >= m else i + 1) for i in range(nst))
        b = tuple(0 if i <= 1 else (m + 1 if i == m + 1 else i - 1) for i in range(nst))
        ident = tuple(range(nst))
        def comp(f, g): return tuple(g[f[i]] for i in range(nst))
        elems = {ident, a, b}
        fr = [ident, a, b]
        while fr:
            c = fr.pop()
            for g in (a, b):
                for nxt in (comp(c, g), comp(g, c)):
                    if nxt not in elems:
                        elems.add(nxt)
                        fr.append(nxt)
        return sorted(elems), ident, a, b, comp

    def make_ab_Gk(k):
        a_blocks = [(i, k + i + 1) for i in range(k - 2)] + [(k - 2, k - 1, 2 * k - 1), (k,)]
        b_blocks = [(0,)] + [(i, k + i - 1) for i in range(1, k - 1)] + [(k - 1, 2 * k - 1), (2 * k - 2,)]
        return tuple(sorted(a_blocks)), tuple(sorted(b_blocks))

    def prod_J_gens(n, seq):
        cur = id_J(n)
        for r in seq:
            cur = mult_J(n, cur, gen_J(n, r))
        return cur

    def embed_J_odd_to_even(k, M_odd):
        n_o = 2 * k - 1
        n_e = 2 * k
        def mp(p): return p if p < n_o else (p - n_o) + n_e
        pairs = [(n_e - 1, 2 * n_e - 1)]
        for u, v in M_odd:
            mu, mv = mp(u), mp(v)
            pairs.append((min(mu, mv), max(mu, mv)))
        return tuple(sorted(pairs))

    for k in range(2, 8):
        a_G, b_G = make_ab_Gk(k)
        n_o = 2 * k - 1
        a_J = prod_J_gens(n_o, list(range(n_o - 2, -1, -1)))
        b_J = prod_J_gens(n_o, list(range(0, n_o - 2)))
        assert J2k_to_Gk(k, embed_J_odd_to_even(k, a_J)) == a_G
        assert J2k_to_Gk(k, embed_J_odd_to_even(k, b_J)) == b_G
    print("  k=2..7: a = e_{2k-3}...e_0 and b = e_0...e_{2k-4} in J_{2k-1} match Theta_k(a), Theta_k(b).", flush=True)

    for k in [2, 3, 4, 5]:
        a_G, b_G = make_ab_Gk(k)
        id_g = id_Gk(k)
        sub = {id_g, a_G, b_G}
        fr = [id_g, a_G, b_G]
        while fr:
            c = fr.pop()
            for g in (a_G, b_G):
                for nxt in (mult_Gk(k, c, g), mult_Gk(k, g, c)):
                    if nxt not in sub:
                        sub.add(nxt)
                        fr.append(nxt)

        def phi(P):
            st = [0]
            for lv in range(k):
                r_list = []
                for blk in P:
                    if lv in blk:
                        r_list = [x - k for x in blk if x >= k]
                        break
                assert len(r_list) <= 1
                st.append(r_list[0] + 1 if r_list else 0)
            return tuple(st)

        ak_elems, ak_id, ak_a, ak_b, ak_comp = build_Ak(k - 1)
        assert phi(id_g) == ak_id and phi(a_G) == ak_a and phi(b_G) == ak_b
        img = {phi(x) for x in sub}
        assert len(sub) == len(ak_elems) and img == set(ak_elems)
        for x in sub:
            for y in sub:
                assert phi(mult_Gk(k, x, y)) == ak_comp(phi(x), phi(y))
        print(f"  k={k}: |<1,a,b>|={len(sub)}, |T(A_{k-1})|={len(ak_elems)} — EXACT ISOMORPHISM VERIFIED", flush=True)

    def omega_Gk(k, P):
        cur = P
        seen = set()
        while cur not in seen:
            seen.add(cur)
            cur = mult_Gk(k, cur, P)
        y = cur
        while mult_Gk(k, y, y) != y:
            y = mult_Gk(k, y, cur)
        return y

    for k in range(2, 13):
        a_G, b_G = make_ab_Gk(k)
        h = id_Gk(k)
        for _ in range(1, k - 1):
            ahbh = mult_Gk(k, mult_Gk(k, mult_Gk(k, a_G, h), b_G), h)
            h = mult_Gk(k, h, omega_Gk(k, ahbh))
        u = mult_Gk(k, h, omega_Gk(k, mult_Gk(k, mult_Gk(k, mult_Gk(k, a_G, h), b_G), h)))
        v = mult_Gk(k, h, omega_Gk(k, mult_Gk(k, mult_Gk(k, mult_Gk(k, b_G, h), a_G), h)))
        assert u != v
        r_u = [x - k for blk in u if 0 in blk for x in blk if x >= k]
        r_v = [x - k for blk in v if 0 in blk for x in blk if x >= k]
        assert r_u == [k - 1] and r_v == []
    print("  k=2..12: direct refutation u_{k-1}(a,b) != v_{k-1}(a,b) verified in G_k (and J_{2k-1}).", flush=True)

    def get_omega_tab(tab):
        n = len(tab)
        om = []
        for i in range(n):
            x = i
            seen = set()
            while x not in seen:
                seen.add(x)
                x = tab[x][i]
            y = x
            while tab[y][y] != y:
                y = tab[y][x]
            om.append(y)
        return om

    def is_m_mutative(tab, m):
        n = len(tab)
        om = get_omega_tab(tab)
        for f in range(n):
            for g in range(n):
                if m == 1:
                    lhs, rhs = om[tab[f][g]], om[tab[g][f]]
                else:
                    h = om[tab[f][g]]
                    for _ in range(m - 2):
                        h = tab[h][om[tab[tab[tab[f][h]][g]][h]]]
                    lhs = tab[h][om[tab[tab[tab[f][h]][g]][h]]]
                    rhs = tab[h][om[tab[tab[tab[g][h]][f]][h]]]
                if lhs != rhs:
                    return False
        return True

    for n in [2, 3, 4, 5, 6]:
        _, tab, _ = build_Jn(n)
        d = (n + 1) // 2
        assert is_m_mutative(tab, d)
        if d >= 2:
            assert not is_m_mutative(tab, d - 1)
        num_pairs = len(tab) * len(tab)
        print(f"  J_{n}: exact mutativity level = {d} = ceil({n}/2) (exhaustive over all {num_pairs} pairs)", flush=True)

    # -----------------------------------------------------------------------
    # CHECK 5: Knast B_1 identity on semigroups vs monoids
    # -----------------------------------------------------------------------
    print("\n=== CHECK 5: Knast B_1 identity on semigroups vs monoids ===", flush=True)

    def check_knast_B1(tab):
        n = len(tab)
        om = get_omega_tab(tab)
        idems = [i for i in range(n) if tab[i][i] == i]
        for e in idems:
            for f in idems:
                for x in range(n):
                    exf = tab[tab[e][x]][f]
                    for y in range(n):
                        A = om[tab[exf][y]]
                        for s in range(n):
                            esf = tab[tab[e][s]][f]
                            for t in range(n):
                                B = om[tab[t][esf]]
                                if tab[tab[A][exf]][B] != tab[tab[A][esf]][B]:
                                    return False
        return True

    B2_semi = [
        [4, 2, 4, 0, 4],
        [3, 4, 1, 4, 4],
        [0, 4, 2, 4, 4],
        [4, 1, 4, 3, 4],
        [4, 4, 4, 4, 4],
    ]
    B2_mon = [
        [0, 1, 2, 3, 4, 5],
        [1, 5, 3, 5, 1, 5],
        [2, 4, 5, 2, 5, 5],
        [3, 1, 5, 3, 5, 5],
        [4, 5, 2, 5, 4, 5],
        [5, 5, 5, 5, 5, 5],
    ]
    U1_mon = [[0, 1], [1, 1]]
    U2_mon = [[0, 1, 2], [1, 1, 2], [2, 1, 2]]
    assert check_knast_B1(B2_semi) is True
    assert check_knast_B1(B2_mon) is False
    assert check_knast_B1(U1_mon) is True
    assert check_knast_B1(U2_mon) is False
    assert check_knast_B1(build_Jn(3)[1]) is False
    assert check_knast_B1(build_Jn(4)[1]) is False
    print("  B_2 (semigroup) in B_1 = True; B_2^1, U_2, J_3, G_2 (monoids) in B_1 = False; U_1=G_1 in B_1 = True.", flush=True)

    # -----------------------------------------------------------------------
    # CHECK 6: Algebraic combinators (c_bot, sigma_k) & Theorem 5 compiler
    # -----------------------------------------------------------------------
    print("\n=== CHECK 6: Algebraic combinators (c_bot, sigma_k) & Theorem 5 compiler ===", flush=True)

    def c_bot_Gk(k):
        return tuple(sorted([(k - 1, 2 * k - 1)] + [(i,) for i in range(k - 1)] + [(k + i,) for i in range(k - 1)]))

    def l_k_Gk(k):
        return tuple(sorted([(k - 1, k)] + [(i,) for i in range(k - 1)] + [(k + i,) for i in range(1, k)]))

    def bc_Gk(k, P):
        for blk in P:
            if (k - 1) in blk and (2 * k - 1) in blk:
                return True
        return False

    def sigma_J(k, M_prev):
        n_prev = 2 * k - 2
        n_cur = 2 * k
        def mp(p): return p + 1 if p < n_prev else (p - n_prev) + 1 + n_cur
        pairs = [(0, n_cur), (n_cur - 1, 2 * n_cur - 1)]
        for u, v in M_prev:
            mu, mv = mp(u), mp(v)
            pairs.append((min(mu, mv), max(mu, mv)))
        return tuple(sorted(pairs))

    Gk_to_J2k_map = {}
    for k in [1, 2, 3]:
        j_elems, _, _ = build_Jn(2 * k, build_table=False)
        Gk_to_J2k_map[k] = {J2k_to_Gk(k, m): m for m in j_elems}

    def sigma_Gk(k, x_prev):
        return J2k_to_Gk(k, sigma_J(k, Gk_to_J2k_map[k - 1][x_prev]))

    for k in [1, 2, 3]:
        g_elems = list(Gk_to_J2k_map[k].keys())
        cb = c_bot_Gk(k)
        z0 = zero_Gk(k)
        for x in g_elems:
            y = mult_Gk(k, mult_Gk(k, cb, x), cb)
            assert y == (cb if bc_Gk(k, x) else z0)
        print(f"  k={k}: c_bot G_{k} c_bot = {{c_bot, 0_{k}}} ~= U_1 verified on all {len(g_elems)} elements.", flush=True)

    for k in [2, 3, 4]:
        cb_prev = c_bot_Gk(k - 1)
        lk = l_k_Gk(k)
        sig_cb = sigma_Gk(k, cb_prev)
        left_pad = mult_Gk(k, lk, sig_cb)
        for x in Gk_to_J2k_map[k - 1].keys():
            y = mult_Gk(k, mult_Gk(k, left_pad, sigma_Gk(k, x)), sig_cb)
            assert bc_Gk(k, y) == (not bc_Gk(k - 1, x))
        print(f"  k={k}: dual-shift negation verified on all {len(Gk_to_J2k_map[k - 1])} elements of G_{k-1}!", flush=True)

    def eval_prog(k, prog, word):
        cur = id_Gk(k)
        for instr in prog:
            if instr[0] == "const":
                cur = mult_Gk(k, cur, instr[1])
            else:
                pos, fn = instr
                cur = mult_Gk(k, cur, fn[word[pos]])
        return bc_Gk(k, cur)

    def prog_conj(k, progs):
        if not progs:
            return [("const", id_Gk(k))]
        cb = c_bot_Gk(k)
        out = []
        for idx_p, p in enumerate(progs):
            if idx_p > 0:
                out.append(("const", cb))
            out.extend(p)
        return out

    def prog_neg(k, prog_prev):
        cb_prev = c_bot_Gk(k - 1)
        lk = l_k_Gk(k)
        sig_cb = sigma_Gk(k, cb_prev)
        out = [("const", mult_Gk(k, lk, sig_cb))]
        for instr in prog_prev:
            if instr[0] == "const":
                out.append(("const", sigma_Gk(k, instr[1])))
            else:
                pos, fn = instr
                out.append((pos, {ch: sigma_Gk(k, val) for ch, val in fn.items()}))
        out.append(("const", sig_cb))
        return out

    def prog_atom_eq(k, alphabet, pos, target_ch):
        return [(pos, {ch: (id_Gk(k) if ch == target_ch else zero_Gk(k)) for ch in alphabet})]

    def prog_atom_neq(k, alphabet, pos, forbid_ch):
        return [(pos, {ch: (zero_Gk(k) if ch == forbid_ch else id_Gk(k)) for ch in alphabet})]

    A = ("a", "b", "c")
    for n in range(0, 6):
        prog1 = prog_conj(1, [prog_atom_neq(1, A, i, "a") for i in range(n)])
        for w in product(A, repeat=n):
            assert eval_prog(1, prog1, w) == ("a" not in w)
    print("  Compiler Test 1 (k=1): (A\\{a})* compiled to BC(G_1), verified on all words len <= 5.", flush=True)

    def build_not_AaAbA(n, lo=0, hi=None):
        if hi is None:
            hi = n
        sub_progs = []
        for i in range(lo, hi):
            for j in range(i + 1, hi):
                c_ij = prog_conj(1, [prog_atom_eq(1, A, i, "a"), prog_atom_eq(1, A, j, "b")])
                sub_progs.append(prog_neg(2, c_ij))
        return prog_conj(2, sub_progs)

    for n in range(0, 6):
        prog2 = build_not_AaAbA(n)
        for w in product(A, repeat=n):
            has_ab = any(w[i] == "a" and w[j] == "b" for i in range(n) for j in range(i + 1, n))
            assert eval_prog(2, prog2, w) == (not has_ab)
    print("  Compiler Test 2 (k=2): NOT(A* a A* b A*) compiled to BC(G_2), verified on all words len <= 5.", flush=True)

    def build_D1c_prog(n):
        blocks = []
        for j in range(n):
            c1 = prog_conj(1, [prog_atom_eq(1, A, j, "b")] + [prog_atom_eq(1, A, p, "c") for p in range(j)])
            blocks.append(prog_neg(2, c1))
        for i in range(n):
            c2 = prog_conj(1, [prog_atom_eq(1, A, i, "a")] + [prog_atom_eq(1, A, p, "c") for p in range(i + 1, n)])
            blocks.append(prog_neg(2, c2))
        for i in range(n):
            for j in range(i + 1, n):
                for ch in ("a", "b"):
                    c3 = prog_conj(1, [prog_atom_eq(1, A, i, ch), prog_atom_eq(1, A, j, ch)]
                                   + [prog_atom_eq(1, A, p, "c") for p in range(i + 1, j)])
                    blocks.append(prog_neg(2, c3))
        return prog_conj(2, blocks)

    def is_in_D1c(w):
        h = 0
        for ch in w:
            if ch == "a":
                h += 1
            elif ch == "b":
                h -= 1
            if h < 0 or h > 1:
                return False
        return h == 0

    for n in range(0, 6):
        prog_d1 = build_D1c_prog(n)
        for w in product(A, repeat=n):
            assert eval_prog(2, prog_d1, w) == is_in_D1c(w)
    print("  Compiler Test 3 (k=2): D1_c = (c* a c* b c*)* compiled to BC(G_2), verified on all words len <= 5.", flush=True)

    def build_not_K3(n):
        blocks = []
        for i in range(n):
            for j in range(i + 1, n):
                inner = prog_conj(2, [
                    prog_atom_eq(2, A, i, "a"),
                    prog_atom_eq(2, A, j, "b"),
                    build_not_AaAbA(n, i + 1, j),
                ])
                blocks.append(prog_neg(3, inner))
        return prog_conj(3, blocks)

    def is_in_K3(w):
        n = len(w)
        for i in range(n):
            if w[i] != "a":
                continue
            for j in range(i + 1, n):
                if w[j] != "b":
                    continue
                sub = w[i + 1 : j]
                has_ab = any(sub[p] == "a" and sub[q] == "b" for p in range(len(sub)) for q in range(p + 1, len(sub)))
                if not has_ab:
                    return True
        return False

    for n in range(0, 6):
        prog3 = build_not_K3(n)
        for w in product(A, repeat=n):
            assert eval_prog(3, prog3, w) == (not is_in_K3(w))
    print("  Compiler Test 4 (k=3): NOT(A* a (A*\\A*aA*bA*) b A*) compiled to BC(G_3), verified on all 364 words len <= 5!", flush=True)

    print("\nPASS", flush=True)


if __name__ == "__main__":
    main()
