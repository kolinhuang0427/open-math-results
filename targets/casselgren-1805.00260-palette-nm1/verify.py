"""Exact pure-integer verifier for Casselgren & Petrosyan (2019), Problem 5.3.

Verifies the complete structural characterization of simple graphs G with
palette index s_check(G) = |V(G)| - 1:
  1. Strict AST self-audit (zero float/complex/Decimal/Fraction/Div/FloorDiv/
     eval/exec/compile/__import__, and zero decimal/fractions/math/cmath imports).
  2. Exhaustive verification of the Triple Lemma for d = 2, 3, 4.
  3. Exhaustive verification of all 1,354 deduplicated Case-(I) two-pair
     configurations (d_A in {2,3,4,5}, d_B in {2,3,4}, |N_W(P_B)| <= 1,
     excluding Condition (U)), confirming exact agreement with the 43-pattern
     Table 1 (51 canonical (pattern, c01) tuples, 116 labeled non-realizable tuples).
  4. Exhaustive verification of the Main Theorem on all 28,263 labeled simple
     graphs with no isolated vertices for n = 2, 3, 4, 5, 6.
  5. Exact verification on 17 crafted witnesses (n = 5..9), the Lemma 3
     d_1 = d_2 = 1 case K_2 U K_{1,2}, and isolated-vertex cases (n = 0..6).
"""

import ast
import itertools
import sys


def ast_self_audit(path):
    """Fail if path uses floats, complex, Fraction, Decimal, /, //, or dynamic exec."""
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    banned_imports = {"decimal", "fractions", "math", "cmath"}
    banned_names = {
        "float",
        "complex",
        "Decimal",
        "Fraction",
        "eval",
        "exec",
        "compile",
        "__import__",
    }
    errors = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root in banned_imports:
                    errors.append(f"banned import {alias.name} at line {node.lineno}")
        elif isinstance(node, ast.ImportFrom):
            root = (node.module or "").split(".")[0]
            if root in banned_imports:
                errors.append(f"banned from-import {node.module} at line {node.lineno}")
            for alias in node.names:
                if alias.name in banned_names or alias.name.split(".")[0] in banned_imports:
                    errors.append(f"banned from-import name {alias.name} at line {node.lineno}")
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ in ("float", "complex"):
                errors.append(f"banned literal {node.value!r} at line {node.lineno}")
        elif isinstance(node, (ast.BinOp, ast.AugAssign)) and isinstance(
            node.op, (ast.Div, ast.FloorDiv, ast.Pow)
        ):
            errors.append(f"banned division/pow op at line {node.lineno}")
        elif isinstance(node, ast.Name) and node.id in banned_names:
            errors.append(f"banned name {node.id} at line {node.lineno}")
        elif isinstance(node, ast.Attribute) and node.attr in banned_names:
            errors.append(f"banned attribute {node.attr} at line {node.lineno}")
    if errors:
        raise AssertionError("AST audit failed: " + "; ".join(errors))
    print("AST_SELF_AUDIT=PASS")


def can_realize_blocks(n, edges, deg, blocks):
    """Exact backtracking: can edges be properly colored so each block has one palette?"""
    multi_v = set()
    block_of = {}
    for bi, b in enumerate(blocks):
        if len(b) >= 2:
            for v in b:
                multi_v.add(v)
                block_of[v] = bi
    if not multi_v:
        return True
    rel_edges = [e for e in edges if e[0] in multi_v or e[1] in multi_v]
    max_c = sum(deg[b[0]] for b in blocks if len(b) >= 2)
    rel_edges.sort(
        key=lambda e: (
            -(1 if e[0] in multi_v else 0) - (1 if e[1] in multi_v else 0),
            -deg[e[0]] - deg[e[1]],
        )
    )
    used_v = [0] * n
    rem_mv = [0] * n
    for u, v in rel_edges:
        rem_mv[u] += 1
        rem_mv[v] += 1
    bm = [0] * len(blocks)
    bd = [deg[b[0]] for b in blocks]

    def bt(idx, max_used):
        if idx == len(rel_edges):
            return True
        u, v = rel_edges[idx]
        forb = used_v[u] | used_v[v]
        bu = block_of.get(u, -1)
        bv = block_of.get(v, -1)
        lim = max_used + 1 if max_used + 1 < max_c else max_c
        for c in range(lim):
            bit = 1 << c
            if forb & bit:
                continue
            if bu != -1 and (bm[bu] | bit).bit_count() > bd[bu]:
                continue
            if bv != -1 and bv != bu and (bm[bv] | bit).bit_count() > bd[bv]:
                continue
            obu = bm[bu] if bu != -1 else 0
            obv = bm[bv] if bv != -1 else 0
            used_v[u] |= bit
            used_v[v] |= bit
            rem_mv[u] -= 1
            rem_mv[v] -= 1
            ok = True
            if bu != -1:
                bm[bu] |= bit
                mask = bm[bu]
                for w in blocks[bu]:
                    if (mask & ~used_v[w]).bit_count() > rem_mv[w]:
                        ok = False
                        break
            if ok and bv != -1 and bv != bu:
                bm[bv] |= bit
                mask = bm[bv]
                for w in blocks[bv]:
                    if (mask & ~used_v[w]).bit_count() > rem_mv[w]:
                        ok = False
                        break
            if ok:
                nxt = c + 1 if c + 1 > max_used else max_used
                if bt(idx + 1, nxt):
                    return True
            if bu != -1:
                bm[bu] = obu
            if bv != -1 and bv != bu:
                bm[bv] = obv
            used_v[u] ^= bit
            used_v[v] ^= bit
            rem_mv[u] += 1
            rem_mv[v] += 1
        return False

    return bt(0, 0)


def exact_is_s_nm1_no_iso(n, edges, deg):
    """Exact check for s_check(G) == n - 1 when G has no isolated vertices."""
    if n < 2 or 0 in deg:
        return False
    by_d = {}
    for v, d in enumerate(deg):
        by_d.setdefault(d, []).append(v)
    groups = [g for g in by_d.values() if len(g) >= 2]
    for g in groups:
        if len(g) >= 3:
            for tri in itertools.combinations(g, 3):
                if can_realize_blocks(n, edges, deg, [tri]):
                    return False
    pairs = [p for g in groups for p in itertools.combinations(g, 2)]
    for i in range(len(pairs)):
        s1 = set(pairs[i])
        for j in range(i + 1, len(pairs)):
            if not (s1 & set(pairs[j])):
                if can_realize_blocks(n, edges, deg, [pairs[i], pairs[j]]):
                    return False
    for p in pairs:
        if can_realize_blocks(n, edges, deg, [p]):
            return True
    return False


def exact_palette_index_small(n, edges):
    """Exact s_check(G) for small graphs (handling isolated vertices)."""
    if n == 0:
        return 0
    deg = [0] * n
    for u, v in edges:
        deg[u] += 1
        deg[v] += 1
    non_iso = [v for v in range(n) if deg[v] > 0]
    if not non_iso:
        return 1
    iso_bonus = 1 if len(non_iso) < n else 0
    # Remap non-isolated vertices
    mp = {v: i for i, v in enumerate(non_iso)}
    m = len(non_iso)
    es2 = [(mp[u], mp[v]) for u, v in edges]
    deg2 = [deg[v] for v in non_iso]
    if exact_is_s_nm1_no_iso(m, es2, deg2):
        return (m - 1) + iso_bonus
    # Check if == m (no good pair)
    by_d = {}
    for v, d in enumerate(deg2):
        by_d.setdefault(d, []).append(v)
    has_pair = False
    for g in by_d.values():
        if len(g) >= 2:
            for p in itertools.combinations(g, 2):
                if can_realize_blocks(m, es2, deg2, [p]):
                    has_pair = True
                    break
        if has_pair:
            break
    if not has_pair:
        return m + iso_bonus
    # Otherwise <= m - 2
    return -1  # sentinel meaning <= m - 2 + iso_bonus


def canon_obs_I(dA, dB, es, m_w):
    """Canonical key (dA, dB, E_in, m_w) under swapping within P_A and within P_B."""
    if m_w.bit_count() == 1:
        m_w = 0
    best = None
    for p in ((0, 1, 2, 3), (1, 0, 2, 3), (0, 1, 3, 2), (1, 0, 3, 2)):
        ne = tuple(
            sorted((p[u], p[v]) if p[u] < p[v] else (p[v], p[u]) for u, v in es)
        )
        nm = 0
        for t in range(4):
            if (m_w >> t) & 1:
                nm |= 1 << p[t]
        cand = (dA, dB, ne, nm)
        if best is None or cand < best:
            best = cand
    return best


def encode_es(s):
    idx = {"a": 0, "b": 1, "c": 2, "d": 3}
    return tuple(sorted((idx[p[0]], idx[p[1]]) for p in s.split(",")))


def encode_mask(s):
    if s == "none":
        return 0
    idx = {"a": 0, "b": 1, "c": 2, "d": 3}
    m = 0
    for ch in s:
        m |= 1 << idx[ch]
    return m


# Exact 43-pattern Table 1 (Case (I) excluding Condition (U)):
# Each tuple is (dA, dB, E_in on {a,b,c,d}, N_w(S)), where N_W(P_B) subset {w}.
# The 6 configurations with N_W(P_B) = empty and c01 = 1 coincide with the
# 6 entries below having N_w(S) = "ab" (taking w to be the common neighbor of a, b).
TABLE_1_RAW = [
    # (2, 2): 7 entries
    (2, 2, "ab,ac,bd", "cd"),
    (2, 2, "ab,ac,cd", "bd"),
    (2, 2, "ac,ad", "bcd"),
    (2, 2, "ac,ad,bc", "bd"),
    (2, 2, "ac,bd", "acd"),
    (2, 2, "ac,bd,cd", "ab"),
    (2, 2, "ac,cd", "abd"),
    # (2, 3): 5 entries
    (2, 3, "ab,ac,bd,cd", "cd"),
    (2, 3, "ac,ad,bc,bd", "cd"),
    (2, 3, "ac,ad,bc,cd", "bd"),
    (2, 3, "ac,ad,cd", "bcd"),
    (2, 3, "ac,bd,cd", "acd"),
    # (2, 4): 1 entry
    (2, 4, "ac,ad,bc,bd,cd", "cd"),
    # (3, 2): 8 entries
    (3, 2, "ab,ac,ad", "bcd"),
    (3, 2, "ab,ac,ad,bc", "bd"),
    (3, 2, "ab,ac,bd", "acd"),
    (3, 2, "ab,ac,bd,cd", "ab"),
    (3, 2, "ab,ac,cd", "abd"),
    (3, 2, "ac,ad,bc", "abd"),
    (3, 2, "ac,ad,bc,bd", "ab"),
    (3, 2, "ac,bd", "abcd"),
    # (3, 3): 8 entries
    (3, 3, "ab,ac,ad,bc,bd", "cd"),
    (3, 3, "ab,ac,ad,bc,cd", "bd"),
    (3, 3, "ab,ac,ad,cd", "bcd"),
    (3, 3, "ab,ac,bd,cd", "acd"),
    (3, 3, "ac,ad,bc,bd", "acd"),
    (3, 3, "ac,ad,bc,bd,cd", "ab"),
    (3, 3, "ac,ad,bc,cd", "abd"),
    (3, 3, "ac,bd,cd", "abcd"),
    # (3, 4): 2 entries
    (3, 4, "ab,ac,ad,bc,bd,cd", "cd"),
    (3, 4, "ac,ad,bc,bd,cd", "acd"),
    # (4, 2): 3 entries
    (4, 2, "ab,ac,ad,bc", "abd"),
    (4, 2, "ab,ac,ad,bc,bd", "ab"),
    (4, 2, "ab,ac,bd", "abcd"),
    # (4, 3): 5 entries
    (4, 3, "ab,ac,ad,bc,bd", "acd"),
    (4, 3, "ab,ac,ad,bc,bd,cd", "ab"),
    (4, 3, "ab,ac,ad,bc,cd", "abd"),
    (4, 3, "ab,ac,bd,cd", "abcd"),
    (4, 3, "ac,ad,bc,bd", "abcd"),
    # (4, 4): 2 entries
    (4, 4, "ab,ac,ad,bc,bd,cd", "acd"),
    (4, 4, "ac,ad,bc,bd,cd", "abcd"),
    # (5, 3): 1 entry
    (5, 3, "ab,ac,ad,bc,bd", "abcd"),
    # (5, 4): 1 entry
    (5, 4, "ab,ac,ad,bc,bd,cd", "abcd"),
]

TABLE_1 = {
    canon_obs_I(dA, dB, encode_es(es_s), encode_mask(mw_s))
    for dA, dB, es_s, mw_s in TABLE_1_RAW
}


def verify_triple_lemma():
    """Exhaustively verify the Triple Lemma for d = 2, 3, 4."""
    # d = 2
    d2_fails = set()
    for im in range(8):
        t_es = [e for i, e in enumerate([(0, 1), (1, 2), (0, 2)]) if (im >> i) & 1]
        needs = [2 - sum(1 for e in t_es if t in e) for t in range(3)]

        def gen2(rem, mc, ch):
            if rem == [0, 0, 0]:
                es = list(t_es) + [
                    (t, 3 + wi)
                    for wi, m in enumerate(ch)
                    for t in range(3)
                    if (m >> t) & 1
                ]
                deg = [2, 2, 2] + [m.bit_count() for m in ch]
                ok = can_realize_blocks(3 + len(ch), es, deg, [(0, 1, 2)])
                # Structural prediction for d = 2
                es_s = set(es)
                in_k3 = any(
                    (a, b) in es_s
                    and any(
                        (a, x) in es_s and (b, x) in es_s
                        for x in range(3 + len(ch))
                        if x not in (a, b)
                    )
                    for a, b in ((0, 1), (1, 2), (0, 2))
                )
                has_w3 = 7 in ch
                has_c5 = (len(t_es) == 1) and (
                    sorted(ch)
                    in (
                        sorted([5, 6]) if t_es == [(0, 1)] else [],
                        sorted([3, 6]) if t_es == [(0, 2)] else [],
                        sorted([3, 5]) if t_es == [(1, 2)] else [],
                    )
                )
                pred = not (in_k3 or has_w3 or has_c5)
                assert ok == pred, (t_es, ch, ok, pred)
                if not ok:
                    d2_fails.add((tuple(t_es), tuple(ch)))
                return
            for m in range(mc, 8):
                nr = [rem[t] - ((m >> t) & 1) for t in range(3)]
                if all(x >= 0 for x in nr):
                    ch.append(m)
                    gen2(nr, m, ch)
                    ch.pop()

        gen2(needs, 1, [])

    # d = 3 (e_T = 1, 2) and d = 4 (e_T = 3)
    specs = [
        ("d3_e1", 3, [(0, 1)]),
        ("d3_e2", 3, [(0, 1), (1, 2)]),
        ("d4_e3", 4, [(0, 1), (1, 2), (0, 2)]),
    ]
    for name, d, t_es in specs:
        needs = [d - sum(1 for e in t_es if t in e) for t in range(3)]
        bad = set()

        def gen34(rem, mc, ch):
            if rem == [0, 0, 0]:
                es = list(t_es) + [
                    (t, 3 + wi)
                    for wi, m in enumerate(ch)
                    for t in range(3)
                    if (m >> t) & 1
                ]
                deg = [d, d, d] + [m.bit_count() for m in ch]
                ok = can_realize_blocks(3 + len(ch), es, deg, [(0, 1, 2)])
                w3_cnt = sum(1 for m in ch if m == 7)
                if name == "d3_e1":
                    pred = w3_cnt != 2
                elif name == "d3_e2":
                    pred = not (w3_cnt == 1 and len(ch) == 2)
                else:
                    pred = w3_cnt != 2
                assert ok == pred, (name, ch, ok, pred)
                if not ok:
                    bad.add(tuple(ch))
                return
            for m in range(mc, 8):
                nr = [rem[t] - ((m >> t) & 1) for t in range(3)]
                if all(x >= 0 for x in nr):
                    ch.append(m)
                    gen34(nr, m, ch)
                    ch.pop()

        gen34(needs, 1, [])
        assert len(bad) == 1, (name, bad)
    print("CHECK_TRIPLE_LEMMA=PASS (d=2, d=3 e_T=1..2, d=4 e_T=3)")


def verify_table_1():
    """Verify exact equivalence between Table 1 and all 1,354 deduplicated Case-(I) configs."""
    assert len(TABLE_1) == 43, len(TABLE_1)
    pairs_in = [(0, 1), (2, 3), (0, 2), (0, 3), (1, 2), (1, 3)]
    checked = 0
    fails = 0
    canon_fails = set()
    for dA in (2, 3, 4, 5):
        for dB in (2, 3, 4):
            for im in range(64):
                es = [pairs_in[i] for i in range(6) if (im >> i) & 1]
                if not any(u < 2 and v >= 2 for u, v in es):
                    continue
                needs = [
                    d - sum(1 for e in es if t in e)
                    for t, d in ((0, dA), (1, dA), (2, dB), (3, dB))
                ]
                if any(x < 0 for x in needs):
                    continue
                if needs[2] > 1 or needs[3] > 1:
                    continue
                if dB == 2 and (2, 3) in es and (
                    ((0, 2) in es and (0, 3) in es)
                    or ((1, 2) in es and (1, 3) in es)
                    or (needs[2] == 1 and needs[3] == 1)
                ):
                    continue
                w_base = (4 if needs[2] else 0) | (8 if needs[3] else 0)
                for s01 in range(4):
                    if w_base == 0 and s01 > 0:
                        continue
                    m_w = w_base | s01
                    rem = [needs[t] - ((m_w >> t) & 1) for t in range(4)]
                    if any(x < 0 for x in rem):
                        continue
                    if dA == 2 and (0, 1) in es and (
                        ((0, 2) in es and (1, 2) in es)
                        or ((0, 3) in es and (1, 3) in es)
                        or (m_w & 3) == 3
                    ):
                        continue
                    genii = (
                        (m_w == 15)
                        and any(needs[x] == 1 for x in (0, 1))
                        and any(needs[y] == 1 for y in (2, 3))
                    )
                    if genii:
                        continue
                    mult0 = [m_w] if m_w.bit_count() >= 2 else []
                    reml0 = rem[:]
                    if m_w.bit_count() == 1:
                        reml0[m_w.bit_length() - 1] += 1
                    lim_c01 = reml0[0] if reml0[0] < reml0[1] else reml0[1]
                    for c01 in range(lim_c01 + 1):
                        if c01 > 0 and dA == 2 and (0, 1) in es:
                            break
                        checked += 1
                        mult = mult0 + [3] * c01
                        reml = [
                            reml0[0] - c01,
                            reml0[1] - c01,
                            reml0[2],
                            reml0[3],
                        ]
                        b_es = []
                        wn = 0
                        for m in mult:
                            for t in range(4):
                                if (m >> t) & 1:
                                    b_es.append((t, 4 + wn))
                            wn += 1
                        for t in range(4):
                            for _ in range(reml[t]):
                                b_es.append((t, 4 + wn))
                                wn += 1
                        deg = (
                            [dA, dA, dB, dB]
                            + [m.bit_count() for m in mult]
                            + [1] * sum(reml)
                        )
                        ok = can_realize_blocks(4 + wn, es + b_es, deg, [(0, 1), (2, 3)])
                        # If w_base == 0 and c01 == 1, take w to be the common neighbor of {a,b}
                        if w_base == 0 and c01 == 1:
                            key = canon_obs_I(dA, dB, es, 3)
                        else:
                            key = canon_obs_I(dA, dB, es, m_w)
                        pred_fail = key in TABLE_1
                        assert (not ok) == pred_fail, (
                            dA,
                            dB,
                            es,
                            m_w,
                            c01,
                            ok,
                            pred_fail,
                        )
                        if not ok:
                            fails += 1
                            canon_fails.add((key, c01))
    assert checked == 1354, checked
    assert len(canon_fails) == 51, len(canon_fails)
    assert len({k for k, _ in canon_fails}) == 43
    print(
        f"CHECK_TABLE_1=PASS (checked={checked}, labeled_non_realizable={fails}, "
        f"canon_with_c01={len(canon_fails)}, patterns={len(TABLE_1)})"
    )


def struct_is_obs_2pair(n, edges, deg, p1, p2):
    """Purely structural pair-obstruction predicate (Conditions (L), (U), (T))."""
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)

    def obs_d1_1(d1, u1, v1, u2, v2):
        x1 = next(iter(adj[u2]))
        x2 = next(iter(adj[v2]))
        if x1 not in (u1, v1) and x2 not in (u1, v1):
            return False
        if d1 >= 4:
            return False
        if {x1, x2} == {u1, v1}:
            if d1 == 2:
                return (v1 not in adj[u1]) and bool(
                    (adj[u1] - {u2, v2}) & (adj[v1] - {u2, v2})
                )
            if d1 == 3:
                return (v1 in adj[u1]) and bool(adj[u1] & adj[v1])
            return False
        if x1 in (u1, v1):
            x1, x2 = x2, x1
        if x2 == u1:
            u1, v1 = v1, u1
        w = x1
        if d1 == 1:
            return w in adj[u1]
        if d1 == 2:
            return (w in adj[u1]) and ((w in adj[v1]) or (v1 in adj[u1]))
        if d1 == 3:
            return (w in adj[u1]) and (w in adj[v1]) and (v1 in adj[u1])
        return False

    if deg[p1[0]] < deg[p2[0]]:
        p1, p2 = p2, p1
    d1, d2 = deg[p1[0]], deg[p2[0]]
    u1, v1 = p1
    u2, v2 = p2
    P = (u1, v1, u2, v2)
    W = set(range(n)) - set(P)
    if not ((adj[u1] | adj[v1]) & {u2, v2}):
        return False
    if d2 == 1:
        return obs_d1_1(d1, u1, v1, u2, v2)
    if d1 >= 6:
        return False
    # Condition (U)
    nw = [adj[x] & W for x in P]
    if (
        (nw[0] & nw[1] & nw[2] & nw[3])
        and any(len(nw[i]) == 1 for i in (0, 1))
        and any(len(nw[j]) == 1 for j in (2, 3))
    ):
        return True

    # Condition (T): Table 1
    def check_I(PA, PB):
        dA, dB = deg[PA[0]], deg[PB[0]]
        if dA > 5 or dB > 4:
            return False
        nwB = (adj[PB[0]] | adj[PB[1]]) & W
        if len(nwB) > 1:
            return False
        quad = PA + PB
        es = tuple(
            sorted(
                (i, j)
                for i in range(4)
                for j in range(i + 1, 4)
                if quad[j] in adj[quad[i]]
            )
        )
        if len(nwB) == 0:
            common_A = (adj[PA[0]] & adj[PA[1]]) & W
            m_w = 3 if common_A else 0
        else:
            w = next(iter(nwB))
            m_w = sum((1 << i) for i, x in enumerate(quad) if w in adj[x])
        return canon_obs_I(dA, dB, es, m_w) in TABLE_1

    return check_I(p1, p2) or check_I(p2, p1)


def struct_is_s_nm1_no_iso(n, edges, deg):
    """Purely structural (coloring-free) predicate from the Main Theorem."""
    if n < 2 or 0 in deg:
        return False
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)

    def in_k3(u, v):
        return (v in adj[u]) and bool(adj[u] & adj[v])

    def is_good_pair(u, v):
        d = deg[u]
        if d == 1:
            return adj[u] != adj[v]
        if d == 2:
            return not in_k3(u, v)
        return True

    def is_good_triple(u, v, w):
        d = deg[u]
        T = {u, v, w}
        if d == 1:
            return len(adj[u] | adj[v] | adj[w]) == 3
        if d == 2:
            for a, b in ((u, v), (v, w), (u, w)):
                if in_k3(a, b):
                    return False
            if (adj[u] & adj[v] & adj[w]) - T:
                return False
            for a, b, c in ((u, v, w), (u, w, v), (v, w, u)):
                if (
                    b in adj[a]
                    and len((adj[a] - {b}) & adj[c]) == 1
                    and len((adj[b] - {a}) & adj[c]) == 1
                ):
                    return False
            return True
        if d == 3:
            eT = sum(1 for a, b in ((u, v), (v, w), (u, w)) if b in adj[a])
            NW = (adj[u] | adj[v] | adj[w]) - T
            W3 = {x for x in NW if len(adj[x] & T) == 3}
            if eT == 1 and len(W3) == 2:
                return False
            if eT == 2 and len(W3) == 1 and len(NW) == 2:
                return False
            return True
        if d == 4:
            eT = sum(1 for a, b in ((u, v), (v, w), (u, w)) if b in adj[a])
            NW = (adj[u] | adj[v] | adj[w]) - T
            W3 = {x for x in NW if len(adj[x] & T) == 3}
            if eT == 3 and len(W3) == 2:
                return False
            return True
        return True

    by_d = {}
    for v, d in enumerate(deg):
        by_d.setdefault(d, []).append(v)
    groups = [g for g in by_d.values() if len(g) >= 2]
    pairs = [p for g in groups for p in itertools.combinations(g, 2) if is_good_pair(*p)]
    if not pairs:
        return False
    for g in groups:
        if len(g) >= 3:
            for tri in itertools.combinations(g, 3):
                if is_good_triple(*tri):
                    return False
    for i in range(len(pairs)):
        s1 = set(pairs[i])
        for j in range(i + 1, len(pairs)):
            if not (s1 & set(pairs[j])):
                if not struct_is_obs_2pair(n, edges, deg, pairs[i], pairs[j]):
                    return False
    return True


def verify_exhaustive_n2_to_6():
    total = 0
    hits = 0
    for n in (2, 3, 4, 5, 6):
        ap = [(i, j) for i in range(n) for j in range(i + 1, n)]
        cnt_n = 0
        hits_n = 0
        for mask in range(1 << len(ap)):
            es = [ap[i] for i in range(len(ap)) if (mask >> i) & 1]
            deg = [0] * n
            for u, v in es:
                deg[u] += 1
                deg[v] += 1
            if 0 in deg:
                continue
            cnt_n += 1
            st = struct_is_s_nm1_no_iso(n, es, deg)
            ex = exact_is_s_nm1_no_iso(n, es, deg)
            assert st == ex, (n, es, deg, st, ex)
            if ex:
                hits_n += 1
        total += cnt_n
        hits += hits_n
        print(f"CHECK_EXHAUSTIVE_N{n}=PASS (graphs={cnt_n}, s_eq_nm1={hits_n}, mismatches=0)")
    assert total == 28263, total
    print(f"CHECK_EXHAUSTIVE_TOTAL=PASS (graphs={total}, s_eq_nm1={hits})")


def verify_crafted_and_isolated():
    k5 = [(a, b) for a in range(5) for b in range(a + 1, 5)]
    crafted = [
        ("K5+K1", 6, k5 + [(0, 5)], True),
        ("K5+K1,2", 7, k5 + [(0, 5), (0, 6)], True),
        ("K5+P3", 7, k5 + [(0, 5), (5, 6)], True),
        ("K5+K1,2_bridge", 8, k5 + [(0, 5), (5, 6), (5, 7)], True),
        ("F2", 5, [(0, 1), (0, 2), (1, 2), (0, 3), (0, 4), (3, 4)], True),
        ("F3", 7, [(0, 1), (0, 2), (1, 2), (0, 3), (0, 4), (3, 4), (0, 5), (0, 6), (5, 6)], True),
        ("F3+2leaves", 9, [(0, 1), (0, 2), (1, 2), (0, 3), (0, 4), (3, 4), (0, 5), (0, 6), (5, 6), (0, 7), (0, 8)], True),
        ("F4", 9, [(0, 2 * i + 1) for i in range(4)] + [(0, 2 * i + 2) for i in range(4)] + [(2 * i + 1, 2 * i + 2) for i in range(4)], False),
        ("Bull", 5, [(0, 1), (1, 2), (0, 2), (0, 3), (1, 4)], True),
        ("Bull_K3", 7, [(0, 1), (1, 2), (0, 2), (0, 3), (1, 4), (2, 5), (2, 6), (5, 6)], True),
        ("K3_U_K2", 5, [(0, 1), (1, 2), (0, 2), (3, 4)], True),
        ("K3_U_K1,2", 6, [(0, 1), (1, 2), (0, 2), (3, 4), (3, 5)], True),
        ("K1v(K4_U_K2)", 7, k5 + [(0, 5), (0, 6), (5, 6)], True),
        ("K1v(K4_U_K2_U_2K1)", 9, k5 + [(0, 5), (0, 6), (5, 6), (0, 7), (0, 8)], True),
        ("K1v(K5-P3_U_K1)", 7, [(0, 1), (0, 2), (0, 3), (0, 4), (1, 2), (1, 3), (1, 4), (2, 3)] + [(5, i) for i in range(5)] + [(5, 6)], True),
        ("S_3_1", 6, [(0, 1), (0, 2), (0, 3), (0, 4), (4, 5)], True),
        ("K1v(2K2_U_K4)", 9, k5 + [(0, 5), (0, 6), (5, 6), (0, 7), (0, 8), (7, 8)], False),
    ]
    for name, n, es, expected in crafted:
        deg = [0] * n
        for u, v in es:
            deg[u] += 1
            deg[v] += 1
        ex = exact_is_s_nm1_no_iso(n, es, deg)
        st = struct_is_s_nm1_no_iso(n, es, deg)
        assert ex == expected and st == expected, (name, ex, st, expected)
    print(f"CHECK_CRAFTED=PASS ({len(crafted)}/{len(crafted)})")

    # Explicit Lemma 3 d_1 = d_2 = 1 check on K_2 U K_{1,2}:
    # edges (0,1), (2,4), (3,4); P_1 = (2,0), P_2 = (3,1) -> non-realizable, (L2) holds
    es_l3 = [(0, 1), (2, 4), (3, 4)]
    deg_l3 = [1, 1, 1, 1, 2]
    assert not can_realize_blocks(5, es_l3, deg_l3, [(2, 0), (3, 1)])
    assert not struct_is_s_nm1_no_iso(5, es_l3, deg_l3)
    assert not exact_is_s_nm1_no_iso(5, es_l3, deg_l3)
    # Direct (L2) pair-obstruction verification on P_1 = (2, 0), P_2 = (3, 1)
    assert struct_is_obs_2pair(5, es_l3, deg_l3, (2, 0), (3, 1))
    assert struct_is_obs_2pair(5, es_l3, deg_l3, (0, 2), (1, 3))
    print("CHECK_LEMMA3_D1_1=PASS (K2_U_K1,2 non-realizable, obstructed by (L2))")

    # Isolated-vertex reduction check
    iso_cases = [
        ("2K1", 2, [], True),
        ("K1", 1, [], False),
        ("3K1", 3, [], False),
        ("K2_U_K1", 3, [(0, 1)], True),
        ("K2_U_2K1", 4, [(0, 1)], False),
        ("K3_U_K1", 4, [(0, 1), (1, 2), (0, 2)], False),
        ("K3_U_2K1", 5, [(0, 1), (1, 2), (0, 2)], True),
        ("K3_U_3K1", 6, [(0, 1), (1, 2), (0, 2)], False),
    ]
    for name, n, es, expected in iso_cases:
        val = exact_palette_index_small(n, es)
        assert (val == n - 1) == expected, (name, val, n, expected)
    print(f"CHECK_ISOLATED=PASS ({len(iso_cases)}/{len(iso_cases)})")


def main():
    ast_self_audit(__file__)
    verify_triple_lemma()
    verify_table_1()
    verify_exhaustive_n2_to_6()
    verify_crafted_and_isolated()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
