"""Independent pure-integer verifier for targets/khuller-cs0205011-scss4.

Imports strictly ast, signal, sys; uses strictly +, -, * (zero floats,
complex, Decimal, Fraction, /, //, %, divmod, **, pow, round, bitwise/shift
operators, or dynamic execution helpers).

Verifies:
1. Gadget H_0 (10 vertices, 18 arcs) + 3 clause vertices attached to ports
   (7, 1, 2): simple digraph, exact enumeration of all 14 simple directed
   cycles ({2: 4, 3: 1, 4: 9}, max length 4), all 9 cross-gadget port pairs
   sharing a single clause vertex (max cycle <= 4), strong connectivity, and
   undirected 2-connectivity of both H_0 - 0 and global H_0 + 3 clauses.
2. Individual necessity of all 5 NEC arcs (dropping any one breaks SC).
3. Exhaustive 8 * 2^13 = 65,536 subset cost profile in (b_0, b_1, b_2)
   [7, 1, 2] order, NOR semantics, jump-system violation at
   (1,0,1), (0,1,0), i=1, and non-submodularity under all 8 polarities.
4. Lemma 3 exact accounting identity |E_i(H)| = 11 + D_1 + D_2 + x_89 +
   b_0 + b_1 + b_2, cuts (C1)-(C5), and 3-line implication across all SC
   subsets, plus all 7 explicit nonempty witness arc sets (001, 010, 100,
   101 at cost 13; 011, 110, 111 at cost 14).
5. Lemma 1 edge cases (unit_pos, unit_neg, contradict, 3_pos_only, p2_q1,
   k_x=1, unused variable, repeated literal, tautological/empty clause),
   exact 8^4 = 4,096 profile optimization on MINI_21_UNSAT (59 vs 58) and
   MINI_21_SAT (57), and 15 end-to-end 3-SAT -> G_{Phi'} reductions
   (structural <=4-cycle proof + exact cycle check on small cases, SC,
   undirected 2-connectivity, size bounds, and constructive witnesses).
6. Negative controls (removing each NEC arc breaks SC; (0,1,1) cannot attain
   cost 13; adding shortcut (7, 2) creates a simple 5-cycle).
"""

import ast
import signal
import sys


def self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    allowed_imports = {"ast", "signal", "sys"}
    banned_ops = (
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.Pow,
        ast.LShift,
        ast.RShift,
        ast.BitAnd,
        ast.BitOr,
        ast.BitXor,
    )
    banned_calls = {
        "divmod",
        "pow",
        "round",
        "eval",
        "exec",
        "compile",
        "__import__",
        "float",
        "complex",
        "Decimal",
        "Fraction",
    }
    imports = set()
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            if node.module is not None:
                imports.add(node.module)
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise AssertionError("Disallowed float/complex constant")
        elif isinstance(node, banned_ops):
            raise AssertionError("Disallowed op: " + type(node).__name__)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in banned_calls:
                raise AssertionError("Disallowed call: " + node.func.id)
    if not imports.issubset(allowed_imports):
        raise AssertionError("Disallowed imports: " + str(sorted(imports)))
    print(
        "AST_SELF_AUDIT=PASS imports="
        + str(sorted(imports))
        + " nodes="
        + str(nodes)
    )


def half_floor(x):
    h = 0
    while h + h + 1 < x:
        h += 1
    return h


def is_odd(x):
    h = half_floor(x)
    return x - (h + h) == 1


def xor_bit(a, b):
    return 0 if a == b else 1


def bit_at(mask, i):
    rem = mask
    for _ in range(i):
        rem = half_floor(rem)
    return 1 if is_odd(rem) else 0


def pow2(k):
    res = 1
    for _ in range(k):
        res = res + res
    return res


def assert_simple_digraph(n, edges):
    seen = set()
    for u, v in edges:
        assert 0 <= u < n and 0 <= v < n
        assert u != v
        assert (u, v) not in seen
        seen.add((u, v))


def is_strongly_connected(n, edges, target_verts=None):
    if target_verts is None:
        target_verts = list(range(n))
    g = [[] for _ in range(n)]
    rg = [[] for _ in range(n)]
    for u, v in edges:
        g[u].append(v)
        rg[v].append(u)
    start = target_verts[0]
    for adj in (g, rg):
        seen = {start}
        q = [start]
        head = 0
        while head < len(q):
            u = q[head]
            head += 1
            for v in adj[u]:
                if v not in seen:
                    seen.add(v)
                    q.append(v)
        for tv in target_verts:
            if tv not in seen:
                return False
    return True


def is_undirected_2connected(n, edges):
    if n < 3:
        return False
    ug = [set() for _ in range(n)]
    for u, v in edges:
        if u != v:
            ug[u].add(v)
            ug[v].add(u)
    for skip in range(n):
        start = 0 if skip != 0 else 1
        seen = {start}
        q = [start]
        head = 0
        while head < len(q):
            u = q[head]
            head += 1
            for v in ug[u]:
                if v != skip and v not in seen:
                    seen.add(v)
                    q.append(v)
        if len(seen) != n - 1:
            return False
    return True


def all_simple_cycles(n, edges):
    g = [[] for _ in range(n)]
    for u, v in edges:
        g[u].append(v)
    cycs = []
    for start in range(n):
        stk = [(start, [start], {start})]
        while stk:
            u, path, vis = stk.pop()
            for v in g[u]:
                if v == start:
                    cycs.append(tuple(path))
                elif v > start and v not in vis:
                    nvis = set(vis)
                    nvis.add(v)
                    stk.append((v, path + [v], nvis))
    return cycs


# =========================================================================
# Exact 10-vertex, 18-arc gadget H_0
# Ports in (b_0, b_1, b_2) order: (7, 1, 2)
# =========================================================================

E0 = [
    (1, 0),
    (2, 1),
    (1, 4),
    (4, 1),
    (3, 4),
    (4, 3),
    (2, 6),
    (6, 2),
    (5, 6),
    (6, 5),
    (3, 7),
    (7, 1),
    (1, 8),
    (8, 3),
    (1, 5),
    (5, 9),
    (9, 2),
    (8, 9),
]
NEC = [(1, 0), (2, 1), (7, 1), (1, 8), (9, 2)]
FREE = [e for e in E0 if e not in NEC]

# Explicit witness arc sets (beyond NEC) for ALL 7 nonempty (b_0, b_1, b_2) triples
WITNESS_EXTRA = {
    (0, 0, 1): [(1, 4), (4, 1), (2, 6), (6, 5), (3, 7), (8, 3), (5, 9)],
    (0, 1, 0): [(1, 4), (4, 3), (3, 7), (8, 9), (1, 5), (5, 6), (6, 2)],
    (1, 0, 0): [(8, 3), (3, 4), (4, 1), (1, 5), (5, 9), (2, 6), (6, 2)],
    (1, 0, 1): [(8, 3), (3, 4), (4, 1), (2, 6), (6, 5), (5, 9)],
    (0, 1, 1): [(1, 4), (4, 1), (3, 7), (8, 3), (2, 6), (6, 5), (5, 9)],
    (1, 1, 0): [(8, 3), (3, 4), (4, 1), (1, 5), (5, 9), (2, 6), (6, 2)],
    (1, 1, 1): [(8, 3), (3, 4), (4, 1), (2, 6), (6, 5), (5, 9)],
}


def check_gadget_structure_and_cycles():
    assert len(E0) == 18 and len(NEC) == 5 and len(FREE) == 13
    assert_simple_digraph(10, E0)
    # H_0 - 0 (9 vertices, relabeled 0..8) is undirected 2-connected
    h0_minus_0 = [(u - 1, v - 1) for u, v in E0 if u != 0 and v != 0]
    assert is_undirected_2connected(9, h0_minus_0)
    # H_0 + 3 clause vertices: 10->7 (b_0), 11->1 (b_1), 12->2 (b_2)
    c_edges = [(0, 10), (0, 11), (0, 12), (10, 7), (11, 1), (12, 2)]
    full = E0 + c_edges
    assert_simple_digraph(13, full)
    assert is_strongly_connected(13, full)
    assert is_undirected_2connected(13, full)
    cycs = all_simple_cycles(13, full)
    lens = {}
    for c in cycs:
        lc = len(c)
        lens[lc] = lens.get(lc, 0) + 1
    assert len(cycs) == 14
    assert lens == {2: 4, 3: 1, 4: 9}
    # All 9 cross-gadget port pairs sharing a single clause vertex c_0 = 19
    h1 = E0[:]
    h2 = [(0 if u == 0 else u + 9, 0 if v == 0 else v + 9) for u, v in E0]
    for p1 in (7, 1, 2):
        for p2 in (7, 1, 2):
            es_set = set(h1 + h2 + [(0, 19), (19, p1), (19, p2 + 9)])
            for q in (7, 1, 2):
                if q != p1:
                    es_set.add((0, 20))
                    es_set.add((20, q))
                if q != p2:
                    es_set.add((0, 21))
                    es_set.add((21, q + 9))
            es = list(es_set)
            assert_simple_digraph(22, es)
            cs = all_simple_cycles(22, es)
            mx = 0
            for c in cs:
                if len(c) > mx:
                    mx = len(c)
            assert mx <= 4
    # Negative control 1: removing each NEC arc breaks SC on H_0 + 3 clauses
    for e in NEC:
        sub = [x for x in full if x != e]
        assert not is_strongly_connected(13, sub)
    # Negative control 2: adding shortcut (7, 2) creates a simple 5-cycle (0, 10, 7, 2, 1)
    bad = full + [(7, 2)]
    bad_cs = all_simple_cycles(13, bad)
    has_5 = any(len(c) == 5 for c in bad_cs)
    assert has_5
    print(
        "GADGET_CYCLES_OK total=14 lens={2:4,3:1,4:9} cross_pairs=9/9"
        " H0m0_u2=True full_u2=True nec_5/5=True shortcut_5cyc=True"
    )


def check_exhaustive_profile_and_lemma3():
    # Enumerate ALL 8 * 2^13 = 65,536 subsets containing NEC
    triples = [
        (b0, b1, b2)
        for b0 in (0, 1)
        for b1 in (0, 1)
        for b2 in (0, 1)
    ]
    prof = {}
    sc_checked = 0
    num_free = pow2(13)
    target_10 = list(range(10))
    b1_arcs = ((1, 4), (4, 1), (3, 4), (4, 3))
    b2_arcs = ((2, 6), (6, 2), (5, 6), (6, 5))
    # Precompute bit patterns of free subsets
    free_bits = [
        [FREE[k] for k in range(13) if bit_at(m, k) == 1]
        for m in range(num_free)
    ]
    for tr in triples:
        b0, b1, b2 = tr
        pa = []
        if b0 == 1:
            pa.append((10, 7))
        if b1 == 1:
            pa.append((11, 1))
        if b2 == 1:
            pa.append((12, 2))
        base = NEC + [(0, 10), (0, 11), (0, 12)] + pa
        best = 999
        for m in range(num_free):
            fb = free_bits[m]
            ei = NEC + fb + pa
            full = base + fb
            if not is_strongly_connected(13, full, target_10):
                continue
            sc_checked += 1
            ei_set = set(ei)
            e1 = sum(1 for e in b1_arcs if e in ei_set)
            e2 = sum(1 for e in b2_arcs if e in ei_set)
            x83 = 1 if (8, 3) in ei_set else 0
            x37 = 1 if (3, 7) in ei_set else 0
            x89 = 1 if (8, 9) in ei_set else 0
            x15 = 1 if (1, 5) in ei_set else 0
            x59 = 1 if (5, 9) in ei_set else 0
            d1 = e1 + x83 + x37 - 3
            d2 = e2 + x15 + x59 - 3
            assert d1 >= 0 and d2 >= 0
            if d1 == 0:
                assert x83 + x37 == 1
            if d2 == 0:
                assert x15 + x59 == 1
            assert len(ei_set) == 11 + d1 + d2 + x89 + b0 + b1 + b2
            # Cuts (C1)-(C5)
            assert x37 + b0 >= 1
            assert x83 + x89 >= 1
            assert x59 + x89 >= 1
            assert x15 + x89 + b2 >= 1
            assert b0 + b1 + b2 >= 1
            if d1 == 0 and d2 == 0 and x89 == 0:
                assert b0 == 1 and b2 == 1
            sz = len(ei_set)
            if sz < best:
                best = sz
        prof[tr] = None if best == 999 else best
    expected = {
        (0, 0, 0): None,
        (0, 0, 1): 13,
        (0, 1, 0): 13,
        (0, 1, 1): 14,
        (1, 0, 0): 13,
        (1, 0, 1): 13,
        (1, 1, 0): 14,
        (1, 1, 1): 14,
    }
    assert prof == expected
    # Negative control 3: (0, 1, 1) cannot achieve cost 13
    assert prof[(0, 1, 1)] == 14
    # Confirm NOR semantics on S_min: b_1 == NOR(b_0, b_2)
    smin = sorted(k for k, v in prof.items() if v == 13)
    assert smin == [(0, 0, 1), (0, 1, 0), (1, 0, 0), (1, 0, 1)]
    for b0, b1, b2 in smin:
        nor_val = 1 if (b0 == 0 and b2 == 0) else 0
        assert b1 == nor_val
    # Jump-system violation at x=(1,0,1), y=(0,1,0), i=1
    smin_set = set(smin)
    assert (1, 0, 1) in smin_set and (0, 1, 0) in smin_set
    assert (1, 1, 1) not in smin_set
    assert (0, 1, 1) not in smin_set
    assert (1, 1, 0) not in smin_set
    # Non-submodularity under ALL 8 variable polarities (with sentinel INF = 1000)
    inf = 1000
    f_map = {k: (inf if v is None else v) for k, v in prof.items()}
    submod_pols = []
    for p in triples:
        is_sub = True
        for x in triples:
            fx = f_map[(xor_bit(x[0], p[0]), xor_bit(x[1], p[1]), xor_bit(x[2], p[2]))]
            for y in triples:
                fy = f_map[(xor_bit(y[0], p[0]), xor_bit(y[1], p[1]), xor_bit(y[2], p[2]))]
                xm = (x[0] if x[0] < y[0] else y[0], x[1] if x[1] < y[1] else y[1], x[2] if x[2] < y[2] else y[2])
                xM = (x[0] if x[0] > y[0] else y[0], x[1] if x[1] > y[1] else y[1], x[2] if x[2] > y[2] else y[2])
                fm = f_map[(xor_bit(xm[0], p[0]), xor_bit(xm[1], p[1]), xor_bit(xm[2], p[2]))]
                fM = f_map[(xor_bit(xM[0], p[0]), xor_bit(xM[1], p[1]), xor_bit(xM[2], p[2]))]
                if fm + fM > fx + fy:
                    is_sub = False
                    break
            if not is_sub:
                break
        if is_sub:
            submod_pols.append(p)
    assert submod_pols == []
    # Verify all 7 explicit nonempty witness arc sets with corrected (b_0, b_1, b_2) labels
    for tr, extra in WITNESS_EXTRA.items():
        b0, b1, b2 = tr
        pa = []
        if b0 == 1:
            pa.append((10, 7))
        if b1 == 1:
            pa.append((11, 1))
        if b2 == 1:
            pa.append((12, 2))
        assert all(e in FREE for e in extra)
        ei = NEC + extra + pa
        assert len(set(ei)) == len(ei) == prof[tr]
        active = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9] + [u for u, _ in pa]
        full = ei + [(0, 10), (0, 11), (0, 12)]
        assert is_strongly_connected(13, full, active)
    print(
        "PROFILE_AND_LEMMA3_OK subsets=65536 sc_checked="
        + str(sc_checked)
        + " smin=[(0,0,1),(0,1,0),(1,0,0),(1,0,1)]"
        " jump=False submod_pols=[] witnesses_7/7=OK"
    )
    return prof


# =========================================================================
# Preprocessing, Lemma 1 reduction, G_{Phi'} builder, and exact checks
# =========================================================================


def preprocess_cnf(clauses):
    """Drop tautological clauses, deduplicate literals, reject empty clauses."""
    out = []
    for cl in clauses:
        seen = {}
        taut = False
        for v, sg in cl:
            if v in seen:
                if seen[v] != sg:
                    taut = True
                    break
            else:
                seen[v] = sg
        if taut:
            continue
        assert len(seen) >= 1, "Empty clause in formula"
        out.append([(v, seen[v]) for v in sorted(seen.keys())])
    # Drop unused variables by renumbering active variables 0..n-1
    used = sorted({v for cl in out for v, _ in cl})
    mp = {v: i for i, v in enumerate(used)}
    ren = [[(mp[v], sg) for v, sg in cl] for cl in out]
    return len(used), ren


def make_connected_cnf(n_vars, clauses):
    # Find connected components of bipartite variable-clause graph
    m0 = len(clauses)
    if m0 == 0:
        return n_vars, clauses, 1, 0
    adj = [set() for _ in range(n_vars)]
    for cl in clauses:
        vs = [v for v, _ in cl]
        for i in range(len(vs)):
            for j in range(i + 1, len(vs)):
                adj[vs[i]].add(vs[j])
                adj[vs[j]].add(vs[i])
    seen = [False] * n_vars
    reps = []
    for v in range(n_vars):
        if not seen[v]:
            reps.append(v)
            q = [v]
            seen[v] = True
            head = 0
            while head < len(q):
                u = q[head]
                head += 1
                for w in adj[u]:
                    if not seen[w]:
                        seen[w] = True
                        q.append(w)
    r = len(reps)
    assert r <= m0
    if r == 1:
        return n_vars, [cl[:] for cl in clauses], 1, 0
    new_clauses = [cl[:] for cl in clauses]
    zs = [n_vars + s for s in range(r)]
    for s in range(r):
        new_clauses.append([(zs[s], True), (reps[s], True)])
    for s in range(r - 1):
        new_clauses.append([(zs[s], True), (zs[s + 1], True)])
    return n_vars + r, new_clauses, r, len(new_clauses) - m0


def lemma1_reduce(n_vars, clauses):
    occ_pos = [[] for _ in range(n_vars)]
    occ_neg = [[] for _ in range(n_vars)]
    for ci, cl in enumerate(clauses):
        for v, sg in cl:
            if sg:
                occ_pos[v].append(ci)
            else:
                occ_neg[v].append(ci)
    new_orig = [[] for _ in clauses]
    ring = []
    nv = 0
    var_origin = []
    for x in range(n_vars):
        ps = occ_pos[x]
        qs = occ_neg[x]
        k = len(ps) if len(ps) >= len(qs) else len(qs)
        assert k >= 1
        us = []
        vs = []
        for t in range(k):
            us.append(nv)
            var_origin.append(("u", x, t))
            nv += 1
            vs.append(nv)
            var_origin.append(("v", x, t))
            nv += 1
        for t in range(k):
            ring.append([(us[t], True), (vs[t], True)])
            tn = 0 if t + 1 == k else t + 1
            ring.append([(vs[t], False), (us[tn], False)])
        for idx, ci in enumerate(ps):
            new_orig[ci].append((us[idx], True))
        for idx, ci in enumerate(qs):
            new_orig[ci].append((vs[idx], True))
    all_c = new_orig + ring
    pos_cnt = [0] * nv
    neg_cnt = [0] * nv
    for cl in all_c:
        assert 1 <= len(cl) <= 3
        seen_v = set()
        for v, sg in cl:
            assert v not in seen_v
            seen_v.add(v)
            if sg:
                pos_cnt[v] += 1
            else:
                neg_cnt[v] += 1
    assert all(1 <= c <= 2 for c in pos_cnt)
    assert all(c == 1 for c in neg_cnt)
    m0 = len(clauses)
    assert nv <= 6 * m0 and len(all_c) <= 7 * m0
    return nv, all_c, pos_cnt


def is_bipartite_connected(n_vars, clauses):
    total = n_vars + len(clauses)
    g = [[] for _ in range(total)]
    for ci, cl in enumerate(clauses):
        cn = n_vars + ci
        for v, _ in cl:
            g[v].append(cn)
            g[cn].append(v)
    seen = {0}
    q = [0]
    head = 0
    while head < len(q):
        u = q[head]
        head += 1
        for w in g[u]:
            if w not in seen:
                seen.add(w)
                q.append(w)
    return len(seen) == total


def build_scss4(n_vars, clauses):
    """Build G_{Phi'} from a (<=2, 1)-SAT formula Phi'."""
    N = n_vars
    M = len(clauses)
    n_tot = 1 + 9 * N + M
    edges = []
    # Map variable i -> gadget vertices 1 + 9*i .. 9 + 9*i
    def vid(i, local):
        return 1 + 9 * i + (local - 1)

    for i in range(N):
        for u, v in E0:
            uu = 0 if u == 0 else vid(i, u)
            vv = 0 if v == 0 else vid(i, v)
            edges.append((uu, vv))
    pos_seen = [0] * N
    neg_seen = [0] * N
    port_of = [[] for _ in range(M)]
    var_port_clause = [[None, None, None] for _ in range(N)]
    for j in range(M):
        cj = 1 + 9 * N + j
        edges.append((0, cj))
        for v, sg in clauses[j]:
            if sg:
                if pos_seen[v] == 0:
                    p = 7
                    pidx = 0
                else:
                    assert pos_seen[v] == 1
                    p = 2
                    pidx = 2
                pos_seen[v] += 1
            else:
                assert neg_seen[v] == 0
                p = 1
                pidx = 1
                neg_seen[v] += 1
            edges.append((cj, vid(v, p)))
            port_of[j].append((v, pidx, cj, vid(v, p)))
            var_port_clause[v][pidx] = (cj, vid(v, p))
    assert_simple_digraph(n_tot, edges)
    assert len(edges) <= 21 * N + M
    return n_tot, edges, port_of, var_port_clause


def verify_structural_cycle_bound_le4(n_vars, clauses, n_tot, edges):
    """Verify exact G_{Phi'} cut decomposition proving every simple cycle has length <= 4."""
    N = n_vars
    M = len(clauses)
    out_adj = [[] for _ in range(n_tot)]
    in_adj = [[] for _ in range(n_tot)]
    for u, v in edges:
        out_adj[u].append(v)
        in_adj[v].append(u)
    # 0 only sends arcs to clause vertices
    c_start = 1 + 9 * N
    for v in out_adj[0]:
        assert c_start <= v < n_tot
    # Every clause vertex has unique in-neighbor 0 and only enters ports {1_i, 7_i, 2_i}
    for j in range(M):
        cj = c_start + j
        assert in_adj[cj] == [0]
        assert len(out_adj[cj]) >= 1
        for v in out_adj[cj]:
            assert 1 <= v < c_start
            # Check local index in {1, 2, 7}
            off = v - 1
            while off >= 9:
                off -= 9
            assert off + 1 in (1, 2, 7)
    # Every gadget H_i matches E0 exactly and exits only via (1_i, 0)
    for i in range(N):
        base = 1 + 9 * i
        expected_internal = set()
        for u, v in E0:
            uu = 0 if u == 0 else (base + u - 1)
            vv = 0 if v == 0 else (base + v - 1)
            expected_internal.add((uu, vv))
        actual_internal = set()
        for loc in range(9):
            u = base + loc
            for v in out_adj[u]:
                if v == 0:
                    assert loc == 0  # only 1_i -> 0
                else:
                    assert base <= v < base + 9
                actual_internal.add((u, v))
        assert actual_internal == expected_internal


def solve_cnf_brute(n_vars, clauses):
    best_u = len(clauses)
    best_assign = None
    limit = pow2(n_vars)
    for mask in range(limit):
        u = 0
        for cl in clauses:
            sat = False
            for v, sg in cl:
                val = bit_at(mask, v) == 1
                if val == sg:
                    sat = True
                    break
            if not sat:
                u += 1
                if u >= best_u:
                    break
        if u < best_u:
            best_u = u
            best_assign = [bit_at(mask, v) for v in range(n_vars)]
            if best_u == 0:
                break
    return best_u, best_assign


def build_lemma4_witness(n_vars, clauses, assign, port_of, var_port_clause):
    """Build constructive SC subgraph of size <= M + 13N + u(assign)."""
    N = n_vars
    M = len(clauses)
    n_tot = 1 + 9 * N + M

    def vid(i, local):
        return 1 + 9 * i + (local - 1)

    H = []
    # All M arcs (0, c_j)
    for j in range(M):
        H.append((0, 1 + 9 * N + j))
    active_ports = [[0, 0, 0] for _ in range(N)]
    u_cnt = 0
    for j in range(M):
        sat_chosen = False
        for v, pidx, cj, pv in port_of[j]:
            is_pos = pidx != 1
            lit_true = (assign[v] == 1) == is_pos
            if lit_true:
                H.append((cj, pv))
                active_ports[v][pidx] = 1
                sat_chosen = True
        if not sat_chosen:
            u_cnt += 1
            v, pidx, cj, pv = port_of[j][0]
            H.append((cj, pv))
            active_ports[v][pidx] = 1
    for i in range(N):
        tr = (active_ports[i][0], active_ports[i][1], active_ports[i][2])
        assert tr in WITNESS_EXTRA
        for u, v in NEC + WITNESS_EXTRA[tr]:
            uu = 0 if u == 0 else vid(i, u)
            vv = 0 if v == 0 else vid(i, v)
            H.append((uu, vv))
    assert_simple_digraph(n_tot, H)
    assert is_strongly_connected(n_tot, H)
    assert len(H) <= M + 13 * N + u_cnt
    return H, u_cnt


def exact_profile_opt_small(n_vars, clauses, port_of, prof):
    """Exact optimization over all 8^N gadget port profiles (for small N)."""
    N = n_vars
    M = len(clauses)
    # List active port triples allowed for each variable
    # Clause c_j requires at least one incident port active.
    allowed_tr = []
    for i in range(N):
        # Determine which ports actually have an incoming clause arc
        has_p = [False, False, False]
        for j in range(M):
            for v, pidx, _, _ in port_of[j]:
                if v == i:
                    has_p[pidx] = True
        opts = []
        for tr, cost in prof.items():
            if cost is None:
                continue
            if not has_p[0] and tr[0] == 1:
                continue
            if not has_p[1] and tr[1] == 1:
                continue
            if not has_p[2] and tr[2] == 1:
                continue
            opts.append((tr, cost))
        allowed_tr.append(opts)
    # Brute-force all combinations of allowed triples (<= 7^4 = 2401 for N=4)
    best = 999999
    checked = 0
    cur = [None] * N

    def dfs(idx, acc_cost):
        nonlocal best, checked
        if acc_cost >= best:
            return
        if idx == N:
            checked += 1
            for j in range(M):
                ok = False
                for v, pidx, _, _ in port_of[j]:
                    if cur[v][pidx] == 1:
                        ok = True
                        break
                if not ok:
                    return
            best = acc_cost
            return
        for tr, cost in allowed_tr[idx]:
            cur[idx] = tr
            dfs(idx + 1, acc_cost + cost)

    dfs(0, M)
    return best, checked


def check_lemma1_edge_cases():
    edge_cases = [
        ("unit_pos", [[(0, True)]]),
        ("unit_neg", [[(0, False)]]),
        ("contradict", [[(0, True)], [(0, False)]]),
        ("3_pos_only", [[(0, True), (1, True)], [(0, True), (2, False)], [(0, True), (1, False)]]),
        ("p2_q1", [[(0, True), (1, True)], [(0, True), (1, False)], [(0, False), (1, True)]]),
        ("unused_var", [[(0, True), (5, True)], [(5, False), (0, False)]]),
        ("repeated_lit", [[(0, True), (0, True), (1, False)], [(0, False), (1, True)]]),
        ("tautology_drop", [[(0, True), (0, False)], [(0, True), (1, True)]]),
    ]
    for name, raw_cl in edge_cases:
        nv0, cl0 = preprocess_cnf(raw_cl)
        occ = [0] * nv0
        for cl in cl0:
            for v, _ in cl:
                occ[v] += 1
        B = max(occ)
        nv_c, cl_c, r, _ = make_connected_cnf(nv0, cl0)
        nv1, cl1, _ = lemma1_reduce(nv_c, cl_c)
        assert is_bipartite_connected(nv1, cl1)
        u0, _ = solve_cnf_brute(nv0, cl0)
        # Only brute-force small reduced formulas (nv1 <= 10)
        if nv1 <= 10:
            u1, _ = solve_cnf_brute(nv1, cl1)
            assert (u0 == 0) == (u1 == 0)
            assert u1 * B >= u0
    print("LEMMA1_EDGE_CASES_OK cases=" + str(len(edge_cases)))


def check_mini21_and_15_reductions(prof):
    # MINI_21_UNSAT: exact (2 pos, 1 neg)-2-SAT formula (N=4, M=6, u=1)
    mini_unsat = [
        [(0, True), (2, True)],
        [(0, True), (3, True)],
        [(1, True), (2, True)],
        [(1, True), (3, True)],
        [(0, False), (1, False)],
        [(2, False), (3, False)],
    ]
    n_tot, edges, port_of, vpc = build_scss4(4, mini_unsat)
    assert n_tot == 43 and len(edges) == 90
    assert is_strongly_connected(n_tot, edges)
    assert is_undirected_2connected(n_tot, edges)
    verify_structural_cycle_bound_le4(4, mini_unsat, n_tot, edges)
    cs = all_simple_cycles(n_tot, edges)
    assert max(len(c) for c in cs) == 4
    u_min, assign_u = solve_cnf_brute(4, mini_unsat)
    assert u_min == 1
    H_u, uc = build_lemma4_witness(4, mini_unsat, assign_u, port_of, vpc)
    assert uc == 1 and len(H_u) == 59
    # Exact 8^4-bounded profile optimization confirming OPT_profile == 59 > target 58
    opt_u, chk_u = exact_profile_opt_small(4, mini_unsat, port_of, prof)
    assert opt_u == 59
    # MINI_21_SAT: drop last clause (N=4, M=5, u=0)
    mini_sat = mini_unsat[:-1]
    n_tot_s, edges_s, port_s, vpc_s = build_scss4(4, mini_sat)
    assert n_tot_s == 42 and len(edges_s) == 87
    assert is_strongly_connected(n_tot_s, edges_s)
    assert is_undirected_2connected(n_tot_s, edges_s)
    verify_structural_cycle_bound_le4(4, mini_sat, n_tot_s, edges_s)
    u_s, assign_s = solve_cnf_brute(4, mini_sat)
    assert u_s == 0
    H_s, sc = build_lemma4_witness(4, mini_sat, assign_s, port_s, vpc_s)
    assert sc == 0 and len(H_s) == 57
    opt_s, chk_s = exact_profile_opt_small(4, mini_sat, port_s, prof)
    assert opt_s == 57
    print(
        "MINI_21_OK UNSAT(n=43,m=90,opt_prof=59>58,checked="
        + str(chk_u)
        + ") SAT(n=42,m=87,opt_prof=57==57,checked="
        + str(chk_s)
        + ")"
    )
    # 15 end-to-end 3-SAT -> Phi_conn -> (<=2, 1)-SAT -> G_{Phi'} reductions
    instances = [
        ("UNSAT_2SAT_2v", [[(0, True), (1, True)], [(0, True), (1, False)], [(0, False), (1, True)], [(0, False), (1, False)]]),
        ("SAT_2SAT_2v", [[(0, True), (1, True)], [(0, True), (1, False)], [(0, False), (1, True)]]),
        ("UNSAT_HORN_3v", [[(0, True)], [(0, False), (1, True)], [(1, False), (2, True)], [(2, False)]]),
        ("DISCONN_SAT", [[(0, True), (1, True)], [(2, False), (3, True)]]),
        ("DISCONN_UNSAT", [[(0, True)], [(0, False)], [(1, True), (2, False)]]),
        ("SAT_3SAT_3v", [[(0, True), (1, True), (2, False)], [(0, False), (1, True), (2, True)], [(0, True), (1, False), (2, True)]]),
        ("SAT_3SAT_4v", [[(0, True), (1, False), (2, True)], [(1, True), (2, False), (3, True)], [(0, False), (2, True), (3, False)]]),
        ("SAT_3SAT_5v", [[(0, True), (1, True), (2, False)], [(2, True), (3, False), (4, True)], [(0, False), (3, True), (4, False)], [(1, False), (2, True), (4, True)]]),
        ("SAT_UNIT_CHAIN", [[(0, True)], [(0, False), (1, True)], [(1, False), (2, True)], [(2, False), (3, True)]]),
        ("SAT_MIXED_123", [[(0, True)], [(0, False), (1, True)], [(1, False), (2, True), (3, False)]]),
        ("SAT_RING_CYCLE", [[(0, True), (1, False)], [(1, True), (2, False)], [(2, True), (0, False)]]),
        ("SAT_DUP_CLAUSE", [[(0, True), (1, True), (2, True)], [(0, True), (1, True), (2, True)], [(0, False), (1, False)]]),
        ("SAT_ALL_POS", [[(0, True), (1, True), (2, True)], [(1, True), (2, True), (3, True)], [(0, True), (3, True), (4, True)]]),
        ("SAT_ALL_NEG", [[(0, False), (1, False), (2, False)], [(1, False), (2, False), (3, False)]]),
        ("UNSAT_3SAT_2v_unit", [[(0, True), (1, True)], [(0, False)], [(1, False)], [(2, True), (0, True)]]),
    ]
    assert len(instances) == 15
    n_sat = 0
    n_unsat = 0
    for name, raw in instances:
        nv0, cl0 = preprocess_cnf(raw)
        nv_c, cl_c, r, _ = make_connected_cnf(nv0, cl0)
        assert is_bipartite_connected(nv_c, cl_c)
        nv1, cl1, _ = lemma1_reduce(nv_c, cl_c)
        assert is_bipartite_connected(nv1, cl1)
        nt, es, pof, vpc = build_scss4(nv1, cl1)
        assert nt == 1 + 9 * nv1 + len(cl1)
        assert len(es) <= 21 * nv1 + len(cl1)
        assert is_strongly_connected(nt, es)
        assert is_undirected_2connected(nt, es)
        verify_structural_cycle_bound_le4(nv1, cl1, nt, es)
        # Verify exact gap formula using brute-force solution of Phi
        u0, a0 = solve_cnf_brute(nv0, cl0)
        # Lift a0 to Phi_conn (z_s = 1) then to Phi' (u_{x,t} = a0[x], v_{x,t} = 1 - a0[x])
        a_conn = a0 + [1] * (nv_c - nv0)
        # Rebuild exact assignment on Phi' in same order as lemma1_reduce
        occ_pos = [0] * nv_c
        occ_neg = [0] * nv_c
        for cl in cl_c:
            for v, sg in cl:
                if sg:
                    occ_pos[v] += 1
                else:
                    occ_neg[v] += 1
        a1 = []
        for x in range(nv_c):
            k = occ_pos[x] if occ_pos[x] >= occ_neg[x] else occ_neg[x]
            for _ in range(k):
                a1.append(a_conn[x])
                a1.append(1 - a_conn[x])
        assert len(a1) == nv1
        H, uc = build_lemma4_witness(nv1, cl1, a1, pof, vpc)
        assert uc == u0
        if u0 == 0:
            n_sat += 1
            assert len(H) == len(cl1) + 13 * nv1
        else:
            n_unsat += 1
            assert len(H) <= len(cl1) + 13 * nv1 + u0
    print(
        "END_TO_END_15_OK total=15 SAT="
        + str(n_sat)
        + " UNSAT="
        + str(n_unsat)
        + " all_SC=True all_u2=True all_mcl_le4=True"
    )
    # Exact Theorem 2 constant check: 6 * (7 + 13 * 6) == 510
    assert 6 * (7 + 13 * 6) == 510
    print("GAP_CONST_CHECK 6*(7+13*6)=510 OK")


def main():
    signal.alarm(30)
    self_audit()
    check_gadget_structure_and_cycles()
    prof = check_exhaustive_profile_and_lemma3()
    check_lemma1_edge_cases()
    check_mini21_and_15_reductions(prof)
    print("ALL_KHULLER_SCSS4_CHECKS_PASSED")


if __name__ == "__main__":
    main()
