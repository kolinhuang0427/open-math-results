"""Independent pure-integer verifier for the disproof of Conjecture 2 of
Burger, de Villiers, and van Vuuren (DMTCS 17:1, 2015, pp. 103-122):
    G = K_{1,3,3,3,3} lies in S_{13}^{11} \\ Lambda_{13}.

Imports strictly: ast, signal, sys.
Zero float/complex literals or calls, zero '/', '//', '**', 'pow', 'random',
'ImportFrom', 'asname', 'eval', 'exec', 'input', 'bytes', 'bytearray', 'chr',
'ord', or 'sys.argv'; open() is called exactly once on __file__.

Note on division: no '/' or '//' is used anywhere; if integer division were
needed, divmod would be used instead.

Suites:
  0. AST_SELF_AUDIT     - hardened AST inspection of this file.
  1. BASE_AND_NEG_CTRL  - verifies |V|=13, |E|=66, gamma_s(G)=3 (0 of 78 pairs
                          secure-dominate G; {1,4,7} does), G not in Lambda_13,
                          and non-tautological negative controls:
                            * G - 12 edges incident to 0 has 0 of 286 3-SDS,
                            * G - 12 edges (10 isolating vertex 1 + {02, 03})
                              has 0 of 286 3-SDS,
                            * K_{13} - e has gamma_s = 2 (0 of 13 singletons;
                              {0,1} succeeds), while removing the 11 remaining
                              edges of the 4 triangles yields G = K_{1,3,3,3,3}
                              with 0 of 78 2-SDS (confirming K_{13}-e not in
                              S_{13}^{11}),
                            * direct rejection of a triple {1,4,7} with a
                              fourth-part dead vertex 10 (and with undominated
                              vertex 0),
                            * d_0=1, r=7 exact exhaustive check (10,836 cases),
                            * d_0=1, r=8 exact witness check (72 cases),
                            * cross-check disabling core-D1 symmetry breaking on
                              d_0=4 dirty=2 (1,2,4,5) yields 10 certified graphs
                              and 0 failures.
  2. D0_4_EXHAUSTIVE    - exact degree-sequence & graph enumeration of ALL
                          residual canonical cases for d_0 = 4 (k' = 7) after
                          Lemmas 3, 4, 5, and pure-human dirty=4:
                            * dirty in {0,1}, {c1,c2,c3} subset M_0 (2 profiles),
                            * dirty = 2, {c1,c2} subset M_0 (5 profiles),
                            * dirty = 3, clean outside M_0 (8 profiles),
                            * dirty = 3, clean only in M_0 (6 profiles),
                            * dirty = 4 cross-check (4 profiles).
  3. D0_3_EXHAUSTIVE    - exact enumeration of ALL residual canonical cases for
                          d_0 = 3 (k' = 8) after Lemmas 3, 4, 5:
                            * dirty = 1, M_0 = {c1,c2,c3} (1 profile),
                            * dirty = 2, {c1,c2} subset M_0 (2 profiles),
                            * dirty = 3, clean outside M_0 (6 profiles),
                            * dirty = 3, clean only in M_0 (4 profiles),
                            * dirty = 4 (3 profiles).
  4. D0_2_EXHAUSTIVE    - exact enumeration of ALL residual canonical cases for
                          d_0 = 2 (k' = 9), profile (1,1,0,0), M_0 = {1,4},
                          after Lemmas 1, 3, 4, 5 ((2,0,0,0) is proved directly
                          without search):
                            * dirty = 3, c1 in M_0 (1 profile),
                            * dirty = 3, c1 outside M_0 (2 profiles),
                            * dirty = 4 (1 profile, with exact D1 Type-I & 1-epn
                              pruning including 4th-part dead-vertex checks).
  5. D0_5_CROSSCHECK    - exact enumeration of the residual dirty=3,4 cases for
                          d_0 = 5 (k' = 6) after Lemmas 2 and 3, plus 5b-4hit
                          and 5b-3hit exhaustive witness checks.
"""

import ast
import signal
import sys

signal.alarm(30)


def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    forbidden_names = {
        "float", "complex", "pow", "random", "eval", "exec", "input",
        "bytes", "bytearray", "chr", "ord", "compile", "__import__",
        "globals", "locals", "vars", "getattr", "setattr", "delattr",
        "breakpoint",
    }
    forbidden_binops = (ast.Div, ast.FloorDiv, ast.Pow)
    imports = []
    open_calls = 0
    alarm_30 = False
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.asname is not None:
                    raise AssertionError("asname forbidden: " + str(alias.asname))
                imports.append(alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("ImportFrom forbidden")
        elif isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            if tname == "fl" + "oat" or tname == "comp" + "lex" or tname == "by" + "tes":
                raise AssertionError("forbidden constant type: " + tname)
        elif isinstance(node, ast.JoinedStr):
            raise AssertionError("f-string forbidden")
        elif isinstance(node, ast.BinOp) and isinstance(node.op, forbidden_binops):
            raise AssertionError("forbidden BinOp: " + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, forbidden_binops):
            raise AssertionError("forbidden AugAssign: " + type(node.op).__name__)
        elif isinstance(node, ast.Name):
            if node.id in forbidden_names:
                raise AssertionError("forbidden Name: " + node.id)
        elif isinstance(node, ast.Attribute):
            if isinstance(node.value, ast.Name) and node.value.id == "sys" and node.attr == "argv":
                raise AssertionError("sys.argv forbidden")
            if node.attr in ("__subclasses__", "__builtins__", "__globals__", "__import__"):
                raise AssertionError("forbidden attr: " + node.attr)
        elif isinstance(node, ast.Call):
            if (
                isinstance(node.func, ast.Attribute)
                and isinstance(node.func.value, ast.Name)
                and node.func.value.id == "signal"
                and node.func.attr == "alarm"
                and len(node.args) == 1
                and isinstance(node.args[0], ast.Constant)
                and type(node.args[0].value) is int
                and node.args[0].value == 30
                and not node.keywords
            ):
                alarm_30 = True
            if isinstance(node.func, ast.Name) and node.func.id == "open":
                open_calls = open_calls + 1
                if not node.args or not isinstance(node.args[0], ast.Name) or node.args[0].id != "__file__":
                    raise AssertionError("open() must read __file__ only")
    imports = sorted(set(imports))
    assert imports == ["ast", "signal", "sys"], imports
    assert open_calls == 1, open_calls
    assert alarm_30, "signal.alarm(30) required"
    nodes = 0
    for _ in ast.walk(tree):
        nodes = nodes + 1
    assert sys.version_info[0] >= 3
    print("AST_SELF_AUDIT=PASS imports=" + str(imports) + " nodes=" + str(nodes))


# ==============================================================================
# Graph constants for G = K_{1,3,3,3,3}
# Vertices: 0 (universal), P1={1,2,3}, P2={4,5,6}, P3={7,8,9}, P4={10,11,12}.
# ==============================================================================

PARTS = ((), (1, 2, 3), (4, 5, 6), (7, 8, 9), (10, 11, 12))
PART = (0, 1, 1, 1, 2, 2, 2, 3, 3, 3, 4, 4, 4)
BIT = tuple(1 << i for i in range(13))
PART_MASK = (0, BIT[1] | BIT[2] | BIT[3], BIT[4] | BIT[5] | BIT[6],
             BIT[7] | BIT[8] | BIT[9], BIT[10] | BIT[11] | BIT[12])
FULL13 = (1 << 13) - 1

BASE_ADJ = []
for _u in range(13):
    _m = 0
    for _v in range(13):
        if _u != _v and PART[_u] != PART[_v]:
            _m = _m | BIT[_v]
    BASE_ADJ.append(_m)
BASE_ADJ = tuple(BASE_ADJ)

# Precompute all 4 * 27 = 108 triples from 3 distinct parts of {P1, P2, P3, P4}.
TRIPLES_3P = []
for _i in range(1, 5):
    for _j in range(_i + 1, 5):
        for _k in range(_j + 1, 5):
            _l = 10 - _i - _j - _k
            for _x in PARTS[_i]:
                for _y in PARTS[_j]:
                    for _z in PARTS[_k]:
                        TRIPLES_3P.append((
                            _x, _y, _z,
                            PART_MASK[_i] ^ BIT[_x],
                            PART_MASK[_j] ^ BIT[_y],
                            PART_MASK[_k] ^ BIT[_z],
                            PART_MASK[_l],
                        ))
TRIPLES_3P = tuple(TRIPLES_3P)

EDGES_12 = []
for _u in range(1, 13):
    for _v in range(_u + 1, 13):
        if PART[_u] != PART[_v]:
            EDGES_12.append((_u, _v))
EDGES_12 = tuple(EDGES_12)


def is_sds_exact(n, adj, full_mask, s_tuple):
    """Direct definition check of secure dominating set on a graph of order n."""
    sm = 0
    dom = 0
    for v in s_tuple:
        sm = sm | (1 << v)
        dom = dom | (1 << v) | adj[v]
    if dom != full_mask:
        return False
    out = full_mask ^ sm
    while out:
        lsb = out & (0 - out)
        u = lsb.bit_length() - 1
        out = out ^ lsb
        au = adj[u]
        defended = False
        for v in s_tuple:
            if (au >> v) & 1:
                new_dom = (sm ^ (1 << v)) | lsb | au
                for w in s_tuple:
                    if w != v:
                        new_dom = new_dom | adj[w]
                if new_dom == full_mask:
                    defended = True
                    break
        if not defended:
            return False
    return True


def is_3sds_exact_13(adj, a, b, c):
    sm = BIT[a] | BIT[b] | BIT[c]
    if (sm | adj[a] | adj[b] | adj[c]) != FULL13:
        return False
    out = FULL13 ^ sm
    while out:
        lsb = out & (0 - out)
        u = lsb.bit_length() - 1
        out = out ^ lsb
        au = adj[u]
        if ((au >> a) & 1) and (((sm ^ BIT[a]) | lsb) | adj[b] | adj[c] | au) == FULL13:
            continue
        if ((au >> b) & 1) and (((sm ^ BIT[b]) | lsb) | adj[a] | adj[c] | au) == FULL13:
            continue
        if ((au >> c) & 1) and (((sm ^ BIT[c]) | lsb) | adj[a] | adj[b] | au) == FULL13:
            continue
        return False
    return True


def build_h_adj(m0_mask, fp_adj):
    adj = [BASE_ADJ[u] ^ fp_adj[u] for u in range(13)]
    adj[0] = adj[0] & (~m0_mask)
    mm = m0_mask
    while mm:
        lsb = mm & (0 - mm)
        v = lsb.bit_length() - 1
        mm = mm ^ lsb
        adj[v] = adj[v] & (~1)
    return adj


def find_3sds_certified(m0_mask, fp_adj):
    """Find a 3-SDS (a, b, c) of H and CERTIFY it via is_3sds_exact_13."""
    adj = build_h_adj(m0_mask, fp_adj)
    # 1. Fast heuristic: Lemma 2(b) 1-epn triple from 3 distinct parts
    for x, y, z, mi, mj, mk, ml in TRIPLES_3P:
        if ((m0_mask >> x) & 1) + ((m0_mask >> y) & 1) + ((m0_mask >> z) & 1) > 1:
            continue
        fx = fp_adj[x]
        fy = fp_adj[y]
        fz = fp_adj[z]
        # Dead-vertex check across all 4 parts (including 4th part ml!)
        if (mi & fy & fz) or (mj & fx & fz) or (mk & fx & fy) or (ml & fx & fy & fz):
            continue
        bad = (
            (mi & (fy | fz))
            | (mj & (fx | fz))
            | (mk & (fx | fy))
            | (ml & ((fx & fy) | (fx & fz) | (fy & fz)))
        )
        if (bad & (bad - 1)) == 0:
            assert is_3sds_exact_13(adj, x, y, z)
            return (x, y, z)
    # 2. Type I triples {0, a, b}
    for a in range(1, 13):
        for b in range(a + 1, 13):
            if is_3sds_exact_13(adj, 0, a, b):
                return (0, a, b)
    # 3. Exhaustive fallback over all remaining 3-subsets of {1..12}
    for a in range(1, 13):
        for b in range(a + 1, 13):
            for c in range(b + 1, 13):
                if is_3sds_exact_13(adj, a, b, c):
                    return (a, b, c)
    return None


def make_fp_adj(edges):
    fp = [0] * 13
    for u, v in edges:
        assert 1 <= u <= 12 and 1 <= v <= 12 and PART[u] != PART[v]
        fp[u] = fp[u] | BIT[v]
        fp[v] = fp[v] | BIT[u]
    return fp


# ==============================================================================
# Suite 1: Baseline properties, negative controls, and d_0 = 1 (r = 7, 8) checks
# ==============================================================================

def suite1_base_and_neg_ctrl():
    # Verify |E(G)| = 66, delta(G) = 10, 13 = 4*3 + 1
    deg_sum = 0
    min_deg = 13
    for u in range(13):
        du = BASE_ADJ[u].bit_count()
        deg_sum = deg_sum + du
        if du < min_deg:
            min_deg = du
    q, rem = divmod(deg_sum, 2)
    assert rem == 0 and q == 66 and min_deg == 10
    assert divmod(13, 3) == (4, 1)
    assert len(EDGES_12) == 54

    # All 78 pairs fail to secure-dominate G; {1, 4, 7} succeeds -> gamma_s(G) = 3
    pair_cnt = 0
    pair_ok = 0
    for a in range(13):
        for b in range(a + 1, 13):
            pair_cnt = pair_cnt + 1
            if is_sds_exact(13, BASE_ADJ, FULL13, (a, b)):
                pair_ok = pair_ok + 1
    assert pair_cnt == 78 and pair_ok == 0
    assert is_sds_exact(13, BASE_ADJ, FULL13, (1, 4, 7))

    # Negative control 1: delete all 12 edges incident to 0 -> 0 of 286 3-SDS, {0,1,4,7} is 4-SDS
    m0_all = FULL13 ^ 1
    adj_iso0 = build_h_adj(m0_all, [0] * 13)
    t_cnt = 0
    for a in range(13):
        for b in range(a + 1, 13):
            for c in range(b + 1, 13):
                t_cnt = t_cnt + 1
                assert not is_sds_exact(13, adj_iso0, FULL13, (a, b, c))
    assert t_cnt == 286
    assert find_3sds_certified(m0_all, [0] * 13) is None
    assert is_sds_exact(13, adj_iso0, FULL13, (0, 1, 4, 7))

    # Negative control 2: delete 10 edges isolating vertex 1 + {02, 03} (12 edges total)
    # -> 0 of 286 3-SDS; restoring (0, 3) leaves 11 edges and admits a certified 3-SDS.
    fp_iso1 = make_fp_adj([(1, v) for v in range(4, 13)])
    m0_123 = BIT[1] | BIT[2] | BIT[3]
    adj_iso1_12 = build_h_adj(m0_123, fp_iso1)
    t_cnt2 = 0
    for a in range(13):
        for b in range(a + 1, 13):
            for c in range(b + 1, 13):
                t_cnt2 = t_cnt2 + 1
                assert not is_sds_exact(13, adj_iso1_12, FULL13, (a, b, c))
    assert t_cnt2 == 286
    assert find_3sds_certified(m0_123, fp_iso1) is None
    assert find_3sds_certified(BIT[1] | BIT[2], fp_iso1) is not None

    # Negative control 3: K_{13} - e (e = (1, 2)) has gamma_s = 2 (0 of 13 singletons;
    # {0, 1} succeeds), and deleting the 11 remaining edges of 4K_3 produces G = BASE_ADJ,
    # which has 0 of 78 2-SDS -> C_{11}(K_{13} - e) >= 1, so K_{13} - e not in S_{13}^{11}.
    adj_k13e = [FULL13 ^ BIT[u] for u in range(13)]
    adj_k13e[1] = adj_k13e[1] ^ BIT[2]
    adj_k13e[2] = adj_k13e[2] ^ BIT[1]
    for u in range(13):
        assert not is_sds_exact(13, adj_k13e, FULL13, (u,))
    assert is_sds_exact(13, adj_k13e, FULL13, (0, 1))
    rem11 = (
        (1, 3), (2, 3),
        (4, 5), (4, 6), (5, 6),
        (7, 8), (7, 9), (8, 9),
        (10, 11), (10, 12), (11, 12),
    )
    assert len(rem11) == 11
    for u, v in rem11:
        assert (adj_k13e[u] >> v) & 1
        adj_k13e[u] = adj_k13e[u] ^ BIT[v]
        adj_k13e[v] = adj_k13e[v] ^ BIT[u]
    assert tuple(adj_k13e) == BASE_ADJ

    # Negative control 4: dead-vertex rejection (fourth-part dead vertex 10 for {1,4,7},
    # and undominated vertex 0 for {1,4,7}), plus d_0=2 star K_{1,9}(1) still admits a 3-SDS.
    adj_dead4 = build_h_adj(BIT[1], make_fp_adj([(1, 10), (4, 10), (7, 10)]))
    assert not is_3sds_exact_13(adj_dead4, 1, 4, 7)
    adj_undom0 = build_h_adj(BIT[1] | BIT[4] | BIT[7], [0] * 13)
    assert not is_3sds_exact_13(adj_undom0, 1, 4, 7)
    w_star = find_3sds_certified(BIT[1] | BIT[4], fp_iso1)
    assert w_star is not None

    # d_0 = 1, r = 8: a = 1, F'' = {(2, x), (3, x)}, z unique in {4..12}\N1 -> {0, x, z} is 3-SDS
    r8_cnt = 0
    for z in range(4, 13):
        n1 = [v for v in range(4, 13) if v != z]
        for x in n1:
            r8_cnt = r8_cnt + 1
            fp = make_fp_adj([(1, v) for v in n1] + [(2, x), (3, x)])
            assert is_3sds_exact_13(build_h_adj(BIT[1], fp), 0, x, z)
    assert r8_cnt == 72

    # d_0 = 1, r = 7: a = 1, Y = {y1, y2} = {4..12}\N1, F'' = {(2, x), (3, x), e3}
    # Verify exact pure-human witness rule in PROOF.md!
    r7_cnt = 0
    for yi in range(4, 13):
        for yj in range(yi + 1, 13):
            n1 = [v for v in range(4, 13) if v != yi and v != yj]
            for x in n1:
                base = [(1, v) for v in n1] + [(2, x), (3, x)]
                base_set = set(base)
                for e3 in EDGES_12:
                    if e3[0] == 1 or e3 in base_set:
                        continue
                    r7_cnt = r7_cnt + 1
                    fp = make_fp_adj(base + [e3])
                    adj = build_h_adj(BIT[1], fp)
                    # Explicit small witness list matching PROOF.md:
                    # {0,x,yi}, {0,x,yj}, {0,1,yi}, {0,1,yj}, {0,1,2}, {0,1,3}, {2,yi,yj}, {3,yi,yj}
                    cands = (
                        (0, x, yi), (0, x, yj), (0, 1, yi), (0, 1, yj),
                        (0, 1, 2), (0, 1, 3), (2, yi, yj), (3, yi, yj),
                    )
                    assert any(is_3sds_exact_13(adj, s[0], s[1], s[2]) for s in cands)
    assert r7_cnt == 10836
    print(
        "SUITE1_BASE_AND_NEG_CTRL=PASS m=66 pairs=78/0 neg_iso0=286/0 "
        "neg_iso1_12=286/0 neg_k13e_11=OK neg_dead4=OK r8=" + str(r8_cnt) + " r7=" + str(r7_cnt)
    )


# ==============================================================================
# Core exact degree-sequence & graph enumerator (for d_0 in {2, 3, 4, 5})
# ==============================================================================

def make_leaf_pair_filter(m0_set, clean_tuple):
    """Lemma 5(b): forbid d'(v)=1 edge (v, u) when clean c in P_i (i not in {P(v), P(u)})
    and some y in P_k (k = 10-i-P(v)-P(u)) satisfies d'(y)=1 and |{c,v,y}\\M_0| >= 2."""
    def allow(v, u, d):
        if d[v] != 1:
            return True
        pv = PART[v]
        pu = PART[u]
        vo = 0 if v in m0_set else 1
        for c in clean_tuple:
            pc = PART[c]
            if pc == pv or pc == pu:
                continue
            co = 0 if c in m0_set else 1
            pk = 10 - pc - pv - pu
            for y in PARTS[pk]:
                if d[y] == 1 and co + vo + (0 if y in m0_set else 1) >= 2:
                    return False
        return True
    return allow


def enum_profile(
    m0_tuple, kp, clean_tuple, dirty_parts, z_dirty_parts,
    extra_d_ok=None, use_sym_core=True, use_d1_prune=False, use_q34_t1_prune=False,
):
    """Exhaustively enumerate all simple graphs F' subseteq E(K_{3,3,3,3}) of size kp
    satisfying the profile's degree lower bounds and NOT killed by Lemma 5(a)-(c),
    and certify an explicit 3-SDS of H = G - (({0} x M_0) u F') for every surviving F'.

    Symmetry breaking (strictly sound):
      1. Vertices outside clean_tuple are partitioned into equivalence classes by
         (part, in_M0); within each class, degrees d'[v] are sorted non-increasing.
      2. If use_sym_core is True, for consecutive degree-1 vertices v_prev < v in
         the SAME (part, in_M0) class, if v_prev is matched to a vertex pn of
         degree >= 2, then v may only match degree->=2 vertices u >= pn (swapping
         v_prev <-> v fixes all vertices of degree >= 2 and all other degree-1
         vertices pointwise, preserving (part, in_M0, cleans, d')).
      3. Optional part-swap symmetry in extra_d_ok (only when M_0 is invariant).
    Returns (deg_vec_count, leaf_graph_count, pruned_d1_count).
    """
    m0_set = set(m0_tuple)
    clean_set = set(clean_tuple)
    dp_set = set(dirty_parts)
    zdp_set = set(z_dirty_parts)
    m0_mask = 0
    for v in m0_tuple:
        m0_mask = m0_mask | BIT[v]
    verts = tuple(v for v in range(1, 13) if v not in clean_set)

    # Equivalence classes in deterministic sorted order (no hash-order dependence)
    gmap = {}
    for v in verts:
        key = (PART[v], 1 if v in m0_set else 0)
        gmap.setdefault(key, []).append(v)
    glist = tuple(tuple(gmap[k]) for k in sorted(gmap.keys()))

    clean_parts = tuple(sorted(set(PART[c] for c in clean_tuple)))
    clean_out_parts = tuple(sorted(set(PART[c] for c in clean_tuple if c not in m0_set)))

    def edge_s1_active(u, v):
        pu = PART[u]
        pv = PART[v]
        if pu == pv:
            return False
        co = (0 if u in m0_set else 1) + (0 if v in m0_set else 1)
        if co == 2:
            for cp in clean_parts:
                if cp != pu and cp != pv:
                    return True
            return False
        if co == 1:
            for cp in clean_out_parts:
                if cp != pu and cp != pv:
                    return True
            return False
        return False

    lp_allow = make_leaf_pair_filter(m0_set, clean_tuple) if clean_tuple else None

    deg_vecs = []
    cur = [0] * 13
    g_len = len(glist)

    def rec_d(gi, rem_sum):
        if gi == g_len:
            if rem_sum == 0:
                dt = tuple(cur)
                if extra_d_ok is None or extra_d_ok(dt):
                    deg_vecs.append(dt)
            return
        gv = glist[gi]
        v0 = gv[0]
        lo = 1 if (PART[v0] in dp_set or (PART[v0] in zdp_set and v0 not in m0_set)) else 0
        gl = len(gv)

        def fill(idx, pmax, r):
            if idx == gl:
                rec_d(gi + 1, r)
                return
            left = gl - idx
            hi = pmax
            cap = r - lo * (left - 1)
            if cap < hi:
                hi = cap
            if kp < hi:
                hi = kp
            val = hi
            while val >= lo:
                cur[gv[idx]] = val
                fill(idx + 1, val, r - val)
                val = val - 1

        fill(0, kp, rem_sum)

    rec_d(0, 2 * kp)

    tot_leaves = 0
    pruned_d1 = 0
    for d in deg_vecs:
        active = tuple(v for v in verts if d[v] >= 1)
        nbrs = {}
        ok = True
        for v in active:
            pv = PART[v]
            dv = d[v]
            vo = 0 if v in m0_set else 1
            ns = []
            for u in active:
                pu = PART[u]
                if pu == pv:
                    continue
                du = d[u]
                # Lemma 5(a): low-degree-sum edge kill
                if dv + du <= 3 and edge_s1_active(v, u):
                    continue
                # Lemma 5(c): isolated P_2-edge kill
                if dv == 1 and du == 1:
                    co = vo + (0 if u in m0_set else 1)
                    if co == 2:
                        killed = False
                        for w in range(1, 13):
                            if PART[w] != pv and PART[w] != pu and d[w] <= 1:
                                killed = True
                                break
                        if killed:
                            continue
                    elif co == 1:
                        killed = False
                        for w in range(1, 13):
                            if PART[w] != pv and PART[w] != pu and d[w] <= 1 and w not in m0_set:
                                killed = True
                                break
                        if killed:
                            continue
                # Lemma 5(b): leaf-pair kill (check both directions for symmetry of edge)
                if lp_allow is not None:
                    if not lp_allow(v, u, d) or not lp_allow(u, v, d):
                        continue
                ns.append(u)
            if len(ns) < dv:
                ok = False
                break
            nbrs[v] = tuple(ns)
        if not ok:
            continue

        d1_list = tuple(sorted(
            (v for v in active if d[v] == 1),
            key=lambda v: (PART[v], 1 if v in m0_set else 0, v),
        ))
        d1_n = len(d1_list)
        core = tuple(v for v in active if d[v] >= 2)
        nbr_mask = [0] * 13
        for v in active:
            nm = 0
            for u in nbrs[v]:
                nm = nm | BIT[u]
            nbr_mask[v] = nm
        core_edges = []
        cn = len(core)
        for i in range(cn):
            u = core[i]
            for j in range(i + 1, cn):
                v = core[j]
                if (nbr_mask[u] >> v) & 1:
                    core_edges.append((u, v))
        core_edges = tuple(core_edges)
        ce_n = len(core_edges)
        suf = [[0] * 13 for _ in range(ce_n + 1)]
        ei = ce_n - 1
        while ei >= 0:
            u, v = core_edges[ei]
            nxt_s = suf[ei + 1]
            cur_s = suf[ei]
            for x in range(13):
                cur_s[x] = nxt_s[x]
            cur_s[u] = cur_s[u] + 1
            cur_s[v] = cur_s[v] + 1
            ei = ei - 1

        rem = list(d)
        fp_adj = [0] * 13

        def d1_stage_wins():
            # Optional Cor 1a prune on M_0 = {1, 4} (Q34 subseteq P3 u P4)
            if use_q34_t1_prune:
                q3 = []
                for v in (7, 8, 9):
                    if d[v] == 1 and (fp_adj[v] & m0_mask) == 0:
                        q3.append(v)
                q4 = []
                for v in (10, 11, 12):
                    if d[v] == 1 and (fp_adj[v] & m0_mask) == 0:
                        q4.append(v)
                for u in q3:
                    x = fp_adj[u].bit_length() - 1
                    px = PART[x]
                    for v in q4:
                        y = fp_adj[v].bit_length() - 1
                        py = PART[y]
                        if not (px == 4 and py == 3 and x != v and y != u and d[x] >= 2 and d[y] >= 2):
                            return True
                for qpart in (q3, q4):
                    ql = len(qpart)
                    for i in range(ql):
                        u = qpart[i]
                        x = fp_adj[u].bit_length() - 1
                        for j in range(i + 1, ql):
                            v = qpart[j]
                            y = fp_adj[v].bit_length() - 1
                            if x != y or d[x] < 3:
                                return True
            # Optional Lemma 5(d) prune on triples of degree-1 vertices (all 3 incident edges fixed!)
            if use_d1_prune and d1_n >= 3:
                for i in range(d1_n):
                    x = d1_list[i]
                    px = PART[x]
                    fx = fp_adj[x]
                    mx = 1 if (m0_mask >> x) & 1 else 0
                    for j in range(i + 1, d1_n):
                        y = d1_list[j]
                        py = PART[y]
                        if py == px:
                            continue
                        fy = fp_adj[y]
                        mxy = mx + (1 if (m0_mask >> y) & 1 else 0)
                        for k in range(j + 1, d1_n):
                            z = d1_list[k]
                            pz = PART[z]
                            if pz == px or pz == py:
                                continue
                            if mxy + (1 if (m0_mask >> z) & 1 else 0) > 1:
                                continue
                            fz = fp_adj[z]
                            pl = 10 - px - py - pz
                            mi = PART_MASK[px] ^ BIT[x]
                            mj = PART_MASK[py] ^ BIT[y]
                            mk = PART_MASK[pz] ^ BIT[z]
                            ml = PART_MASK[pl]
                            if (mi & fy & fz) or (mj & fx & fz) or (mk & fx & fy) or (ml & fx & fy & fz):
                                continue
                            bad_m = (
                                (mi & (fy | fz))
                                | (mj & (fx | fz))
                                | (mk & (fx | fy))
                                | (ml & ((fx & fy) | (fx & fz) | (fy & fz)))
                            )
                            if (bad_m & (bad_m - 1)) == 0:
                                return True
            return False

        def assign_core(e_idx, need):
            nonlocal tot_leaves
            if need == 0:
                tot_leaves = tot_leaves + 1
                w = find_3sds_certified(m0_mask, fp_adj)
                assert w is not None, (m0_tuple, fp_adj)
                return
            if e_idx + need > ce_n:
                return
            sf = suf[e_idx]
            for x in core:
                if rem[x] > sf[x]:
                    return
            u, v = core_edges[e_idx]
            if rem[u] > 0 and rem[v] > 0:
                rem[u] = rem[u] - 1
                rem[v] = rem[v] - 1
                fp_adj[u] = fp_adj[u] | BIT[v]
                fp_adj[v] = fp_adj[v] | BIT[u]
                assign_core(e_idx + 1, need - 1)
                fp_adj[u] = fp_adj[u] ^ BIT[v]
                fp_adj[v] = fp_adj[v] ^ BIT[u]
                rem[u] = rem[u] + 1
                rem[v] = rem[v] + 1
            assign_core(e_idx + 1, need)

        def assign_d1(di, used_e):
            nonlocal pruned_d1
            if di == d1_n:
                if (use_q34_t1_prune or use_d1_prune) and d1_stage_wins():
                    pruned_d1 = pruned_d1 + 1
                    return
                need = kp - used_e
                if need >= 0:
                    assign_core(0, need)
                return
            v = d1_list[di]
            if rem[v] == 0:
                assign_d1(di + 1, used_e)
                return
            min_core = 0
            if use_sym_core and di > 0:
                prev = d1_list[di - 1]
                if PART[prev] == PART[v] and ((prev in m0_set) == (v in m0_set)):
                    pn = fp_adj[prev].bit_length() - 1
                    if d[pn] >= 2:
                        min_core = pn
            for u in nbrs[v]:
                if rem[u] == 0:
                    continue
                if d[u] == 1:
                    if u < v:
                        continue
                else:
                    if u < min_core:
                        continue
                rem[v] = 0
                rem[u] = rem[u] - 1
                fp_adj[v] = fp_adj[v] | BIT[u]
                fp_adj[u] = fp_adj[u] | BIT[v]
                assign_d1(di + 1, used_e + 1)
                fp_adj[v] = fp_adj[v] ^ BIT[u]
                fp_adj[u] = fp_adj[u] ^ BIT[v]
                rem[u] = rem[u] + 1
                rem[v] = 1

        assign_d1(0, 0)

    return len(deg_vecs), tot_leaves, pruned_d1


def suite2_d0_4():
    cases = [
        # dirty in {0, 1} with {1, 4, 7} subset M_0 (2 profiles)
        ((1, 4, 7, 2), (1, 4, 7), (), (1, 2, 3, 4)),
        ((1, 4, 7, 10), (1, 4, 7), (), (1, 2, 3, 4)),
        # dirty = 2 with {1, 4} subset M_0 (5 profiles)
        ((1, 4, 7, 8), (1, 4), (3, 4), (1, 2, 3, 4)),
        ((1, 4, 7, 10), (1, 4), (3, 4), (1, 2, 3, 4)),
        ((1, 2, 4, 7), (1, 4), (3, 4), (1, 2, 3, 4)),
        ((1, 2, 3, 4), (1, 4), (3, 4), (1, 2, 3, 4)),
        ((1, 2, 4, 5), (1, 4), (3, 4), (1, 2, 3, 4)),
        # dirty = 3, clean outside M_0: WLOG 1 clean not in M_0 (8 profiles)
        ((2, 3, 4, 5), (1,), (2, 3, 4), (2, 3, 4)),
        ((2, 3, 4, 7), (1,), (2, 3, 4), (2, 3, 4)),
        ((2, 4, 5, 6), (1,), (2, 3, 4), (2, 3, 4)),
        ((2, 4, 5, 7), (1,), (2, 3, 4), (2, 3, 4)),
        ((2, 4, 7, 10), (1,), (2, 3, 4), (2, 3, 4)),
        ((4, 5, 6, 7), (1,), (2, 3, 4), (2, 3, 4)),
        ((4, 5, 7, 8), (1,), (2, 3, 4), (2, 3, 4)),
        ((4, 5, 7, 10), (1,), (2, 3, 4), (2, 3, 4)),
        # dirty = 3, no clean outside M_0: WLOG 1 in M_0 clean (6 profiles)
        ((1, 2, 3, 4), (1,), (2, 3, 4), (1, 2, 3, 4)),
        ((1, 2, 4, 5), (1,), (2, 3, 4), (1, 2, 3, 4)),
        ((1, 2, 4, 7), (1,), (2, 3, 4), (1, 2, 3, 4)),
        ((1, 4, 5, 6), (1,), (2, 3, 4), (1, 2, 3, 4)),
        ((1, 4, 5, 7), (1,), (2, 3, 4), (1, 2, 3, 4)),
        ((1, 4, 7, 10), (1,), (2, 3, 4), (1, 2, 3, 4)),
        # dirty = 4 cross-check (4 profiles)
        ((1, 2, 3, 4), (), (1, 2, 3, 4), (1, 2, 3, 4)),
        ((1, 2, 4, 5), (), (1, 2, 3, 4), (1, 2, 3, 4)),
        ((1, 2, 4, 7), (), (1, 2, 3, 4), (1, 2, 3, 4)),
        ((1, 4, 7, 10), (), (1, 2, 3, 4), (1, 2, 3, 4)),
    ]
    assert len(cases) == 25
    tot_dv = 0
    tot_g = 0
    for m0, cl, dp, zdp in cases:
        ndv, ng, _ = enum_profile(m0, 7, cl, dp, zdp)
        tot_dv = tot_dv + ndv
        tot_g = tot_g + ng
    # Symmetry-breaking cross-check: compare use_sym_core=False on (1,2,4,5) dirty=2
    ndv_u, ng_u, _ = enum_profile((1, 2, 4, 5), 7, (1, 4), (3, 4), (1, 2, 3, 4), use_sym_core=False)
    assert ndv_u == 920 and ng_u == 10
    print(
        "SUITE2_D0_4_EXHAUSTIVE=PASS profiles=25 deg_vecs=" + str(tot_dv)
        + " certified_graphs=" + str(tot_g) + " nosym_chk=" + str(ng_u)
    )


def suite3_d0_3():
    cases = [
        # dirty = 1, M_0 = {1, 4, 7} (1 profile)
        ((1, 4, 7), (1, 4, 7), (4,), (1, 2, 3, 4)),
        # dirty = 2, {1, 4} subset M_0 (2 profiles)
        ((1, 2, 4), (1, 4), (3, 4), (1, 2, 3, 4)),
        ((1, 4, 7), (1, 4), (3, 4), (1, 2, 3, 4)),
        # dirty = 3, clean outside M_0: WLOG 1 clean (6 profiles)
        ((2, 3, 4), (1,), (2, 3, 4), (2, 3, 4)),
        ((2, 4, 5), (1,), (2, 3, 4), (2, 3, 4)),
        ((2, 4, 7), (1,), (2, 3, 4), (2, 3, 4)),
        ((4, 5, 6), (1,), (2, 3, 4), (2, 3, 4)),
        ((4, 5, 7), (1,), (2, 3, 4), (2, 3, 4)),
        ((4, 7, 10), (1,), (2, 3, 4), (2, 3, 4)),
        # dirty = 3, no clean outside M_0: WLOG 1 in M_0 clean (4 profiles)
        ((1, 2, 3), (1,), (2, 3, 4), (1, 2, 3, 4)),
        ((1, 2, 4), (1,), (2, 3, 4), (1, 2, 3, 4)),
        ((1, 4, 5), (1,), (2, 3, 4), (1, 2, 3, 4)),
        ((1, 4, 7), (1,), (2, 3, 4), (1, 2, 3, 4)),
        # dirty = 4 (3 profiles)
        ((1, 2, 3), (), (1, 2, 3, 4), (1, 2, 3, 4)),
        ((1, 2, 4), (), (1, 2, 3, 4), (1, 2, 3, 4)),
        ((1, 4, 7), (), (1, 2, 3, 4), (1, 2, 3, 4)),
    ]
    assert len(cases) == 16
    tot_dv = 0
    tot_g = 0
    tot_p = 0
    for m0, cl, dp, zdp in cases:
        use_p = len(cl) == 0
        ndv, ng, np = enum_profile(m0, 8, cl, dp, zdp, use_d1_prune=use_p)
        tot_dv = tot_dv + ndv
        tot_g = tot_g + ng
        tot_p = tot_p + np
    print(
        "SUITE3_D0_3_EXHAUSTIVE=PASS profiles=16 deg_vecs=" + str(tot_dv)
        + " certified_graphs=" + str(tot_g) + " pruned_d1=" + str(tot_p)
    )


def suite4_d0_2():
    # Profile (1, 1, 0, 0), M_0 = {1, 4}, k' = 9.
    # Lemma 1 on {0, 1, 4} forces |U_{1,4}| >= 2, hence d'(1) + d'(4) >= 2.
    def d4_sym_and_lb(d):
        if d[1] + d[4] < 2:
            return False
        if (d[1], d[2], d[3]) < (d[4], d[5], d[6]):
            return False
        if (d[7], d[8], d[9]) < (d[10], d[11], d[12]):
            return False
        return True

    def c1_lb(d):
        return d[4] >= 2 and (d[7], d[8], d[9]) >= (d[10], d[11], d[12])

    def c2_lb(d):
        return d[1] + d[4] >= 2 and (d[7], d[8], d[9]) >= (d[10], d[11], d[12])

    def c7_lb(d):
        return d[1] + d[4] >= 2 and (d[1], d[2], d[3]) >= (d[4], d[5], d[6])

    cases = [
        # dirty = 3, c1 = 1 in M_0 clean (1 profile)
        ((1, 4), (1,), (2, 3, 4), (1, 2, 3, 4), c1_lb, True, True),
        # dirty = 3, c1 = 2 in P1\M_0 clean (1 profile)
        ((1, 4), (2,), (2, 3, 4), (2, 3, 4), c2_lb, True, True),
        # dirty = 3, c1 = 7 in P3\M_0 clean (1 profile)
        ((1, 4), (7,), (1, 2, 4), (1, 2, 4), c7_lb, True, True),
        # dirty = 4, all 12 dirty (1 profile)
        ((1, 4), (), (1, 2, 3, 4), (1, 2, 3, 4), d4_sym_and_lb, True, True),
    ]
    tot_dv = 0
    tot_g = 0
    tot_p = 0
    for m0, cl, dp, zdp, flt, ud1, uq34 in cases:
        ndv, ng, np = enum_profile(
            m0, 9, cl, dp, zdp, extra_d_ok=flt, use_d1_prune=ud1, use_q34_t1_prune=uq34
        )
        tot_dv = tot_dv + ndv
        tot_g = tot_g + ng
        tot_p = tot_p + np
    print(
        "SUITE4_D0_2_EXHAUSTIVE=PASS profiles=4 deg_vecs=" + str(tot_dv)
        + " certified_graphs=" + str(tot_g) + " pruned_d1=" + str(tot_p)
    )


def suite5_d0_5_crosscheck():
    # Exact check of d_0 = 5, Subcase 5a (3P_3) and Subcase 5b (5b-4hit, 5b-3hit)
    # 5b-4hit: 1 not in M_0, (1, 4) in F', 4 edges hit P3={7,8,9} with degs (2,1,1) at (7,8,9), f*=(4, u).
    others_p3 = (2, 3, 4, 5, 6, 10, 11, 12)
    c_4hit = 0
    for u in (10, 2):
        # 2 distinct neighbors for 7 in others_p3, 1 for 8, 1 for 9
        for i in range(8):
            for j in range(i + 1, 8):
                n7a = others_p3[i]
                n7b = others_p3[j]
                for n8 in others_p3:
                    for n9 in others_p3:
                        c_4hit = c_4hit + 1
                        fp = make_fp_adj([(1, 4), (4, u), (7, n7a), (7, n7b), (8, n8), (9, n9)])
                        if u == 10:
                            # Verify union of 2-dom triples in {2,3}x{5,6}x{11,12} equals all 6 vertices
                            cov = 0
                            for x in (2, 3):
                                for y in (5, 6):
                                    for z in (11, 12):
                                        fx = fp[x]
                                        fy = fp[y]
                                        fz = fp[z]
                                        if not (
                                            ((PART_MASK[1] ^ BIT[x]) & (fy | fz))
                                            or ((PART_MASK[2] ^ BIT[y]) & (fx | fz))
                                            or ((PART_MASK[4] ^ BIT[z]) & (fx | fy))
                                            or (PART_MASK[3] & ((fx & fy) | (fx & fz) | (fy & fz)))
                                        ):
                                            cov = cov | BIT[x] | BIT[y] | BIT[z]
                            assert cov.bit_count() == 6
                        else:
                            # u == 2
                            if (n7a == 2 and n7b == 4) or (n7a == 4 and n7b == 2):
                                cov = 0
                                for y in (5, 6):
                                    for z in (10, 11, 12):
                                        fx = fp[3]
                                        fy = fp[y]
                                        fz = fp[z]
                                        if not (
                                            ((PART_MASK[1] ^ BIT[3]) & (fy | fz))
                                            or ((PART_MASK[2] ^ BIT[y]) & (fx | fz))
                                            or ((PART_MASK[4] ^ BIT[z]) & (fx | fy))
                                            or (PART_MASK[3] & ((fx & fy) | (fx & fz) | (fy & fz)))
                                        ):
                                            cov = cov | BIT[3] | BIT[y] | BIT[z]
                                assert cov.bit_count() == 6
                            else:
                                # Pick z in {10,11,12} not in N(N(4) n P3); verify {1,4,z} is 3-SDS for ALL M0 avoiding 1!
                                bad4 = 0
                                for p3v, nb in ((7, (n7a, n7b)), (8, (n8,)), (9, (n9,))):
                                    if 4 in nb:
                                        for q in nb:
                                            if q != 4:
                                                bad4 = bad4 | BIT[q]
                                z_pick = 0
                                for z in (10, 11, 12):
                                    if not ((bad4 >> z) & 1):
                                        z_pick = z
                                        break
                                assert z_pick != 0
                                # Worst case: all 11 vertices other than 0, 1 in M0!
                                assert is_3sds_exact_13(build_h_adj(FULL13 ^ 1 ^ BIT[1], fp), 1, 4, z_pick)
    assert c_4hit == 3584

    # 5b-3hit: all 14 symmetric f2 types x 512 (t7, t8, t9) triples = 7168
    c_3hit = 0
    f2_cases = [
        # Case I (10 types, unconditional 3-SDS even with ALL 11 vertices != 1 in M0!)
        (10, (5, 11), (1, 4, 10)),
        (10, (2, 5), (1, 4, 10)),
        (10, (2, 11), (1, 4, 10)),
        (10, (2, 4), (1, 4, 10)),
        (10, (2, 10), (1, 4, 10)),
        (2, (4, 10), (1, 4, 10)),
        (2, (3, 5), (1, 4, 12)),
        (2, (5, 10), (1, 4, 12)),
        (2, (2, 10), (1, 4, 12)),
        (2, (3, 10), (1, 4, 12)),
        # Case II (4 types)
        (10, (4, 11), "IIa"),
        (10, (5, 10), "IIb"),
        (2, (2, 5), "IIc"),
        (2, (3, 4), "IId"),
    ]
    all_but_1 = FULL13 ^ 1 ^ BIT[1]
    for u, f2, mode in f2_cases:
        for t7 in others_p3:
            for t8 in others_p3:
                for t9 in others_p3:
                    c_3hit = c_3hit + 1
                    fp = make_fp_adj([(1, 4), (4, u), f2, (7, t7), (8, t8), (9, t9)])
                    ts = (t7, t8, t9)
                    if mode == "IIa":
                        # Verify {2,3}x{5,6}x{12} all 2-dom (any single member outside M0 suffices),
                        # forcing M0 = {2,3,5,6,12}
                        for x in (2, 3):
                            for y in (5, 6):
                                for out_v in (x, y, 12):
                                    assert is_3sds_exact_13(build_h_adj(FULL13 ^ 1 ^ BIT[out_v], fp), x, y, 12)
                        m0 = BIT[2] | BIT[3] | BIT[5] | BIT[6] | BIT[12]
                        if ts == (4, 4, 4):
                            s = (1, 4, 10)
                        else:
                            m5 = (1 if t7 == 5 else 0) + (1 if t8 == 5 else 0) + (1 if t9 == 5 else 0)
                            b = 5 if m5 <= 1 else 6
                            mb = m5 if b == 5 else (1 if t7 == 6 else 0) + (1 if t8 == 6 else 0) + (1 if t9 == 6 else 0)
                            if mb == 1:
                                p = 7 if t7 == b else (8 if t8 == b else 9)
                            else:
                                p = 7 if t7 != 4 else (8 if t8 != 4 else 9)
                            s = (1, b, p)
                        assert is_3sds_exact_13(build_h_adj(m0, fp), s[0], s[1], s[2])
                    elif mode == "IIb":
                        for x in (2, 3):
                            for z in (11, 12):
                                for out_v in (x, 6, z):
                                    assert is_3sds_exact_13(build_h_adj(FULL13 ^ 1 ^ BIT[out_v], fp), x, 6, z)
                        m0 = BIT[2] | BIT[3] | BIT[6] | BIT[11] | BIT[12]
                        if ts == (4, 4, 4):
                            s = (1, 4, 10)
                        else:
                            m4 = (1 if t7 == 4 else 0) + (1 if t8 == 4 else 0) + (1 if t9 == 4 else 0)
                            b = 4 if m4 <= 1 else 5
                            mb = m4 if b == 4 else (1 if t7 == 5 else 0) + (1 if t8 == 5 else 0) + (1 if t9 == 5 else 0)
                            if mb == 1:
                                p = 7 if t7 == b else (8 if t8 == b else 9)
                            else:
                                p = 7 if t7 != 4 else (8 if t8 != 4 else 9)
                            s = (1, b, p)
                        assert is_3sds_exact_13(build_h_adj(m0, fp), s[0], s[1], s[2])
                    elif mode == "IIc":
                        for z in (10, 11, 12):
                            for out_v in (3, 6, z):
                                assert is_3sds_exact_13(build_h_adj(FULL13 ^ 1 ^ BIT[out_v], fp), 3, 6, z)
                        m0 = BIT[3] | BIT[6] | BIT[10] | BIT[11] | BIT[12]
                        c6 = (1 if t7 == 6 else 0) + (1 if t8 == 6 else 0) + (1 if t9 == 6 else 0)
                        if c6 >= 2 or (t7 in (3, 4) and t8 in (3, 4) and t9 in (3, 4)):
                            s = (1, 4, 10)
                        elif c6 == 1:
                            p = 7 if t7 == 6 else (8 if t8 == 6 else 9)
                            s = (1, 6, p)
                        else:
                            p = 7 if t7 not in (3, 4) else (8 if t8 not in (3, 4) else 9)
                            s = (1, 6, p)
                        assert is_3sds_exact_13(build_h_adj(m0, fp), s[0], s[1], s[2])
                    elif mode == "IId":
                        for b in (10, 11, 12):
                            # Check {1, 5, b} is 3-SDS unless {5, 6, b} subset M0 (i.e. 1 not in M0, 6 not in M0 ok; etc.)
                            assert is_3sds_exact_13(build_h_adj(FULL13 ^ 1 ^ BIT[1] ^ BIT[6], fp), 1, 5, b)
                            assert is_3sds_exact_13(build_h_adj(FULL13 ^ 1 ^ BIT[1] ^ BIT[5], fp), 1, 5, b)
                            assert is_3sds_exact_13(build_h_adj(FULL13 ^ 1 ^ BIT[1] ^ BIT[b], fp), 1, 5, b)
                        m0 = BIT[5] | BIT[6] | BIT[10] | BIT[11] | BIT[12]
                        if t7 in (2, 3, 4) and t8 in (2, 3, 4) and t9 in (2, 3, 4):
                            s = (1, 7, 10)
                        elif ts == (5, 5, 5):
                            s = (1, 6, 7)
                        elif ts == (6, 6, 6):
                            s = (1, 5, 7)
                        else:
                            p = 7 if t7 not in (2, 3, 4) else (8 if t8 not in (2, 3, 4) else 9)
                            tp = ts[p - 7]
                            others = set(ts[idx] for idx in (0, 1, 2) if idx != p - 7)
                            if tp in (5, 6):
                                b = tp
                            elif others != {5, 6}:
                                b = 5 if 5 not in others else 6
                            else:
                                b = 5
                                p = 7 if t7 == 5 else (8 if t8 == 5 else 9)
                            s = (1, b, p)
                        assert is_3sds_exact_13(build_h_adj(m0, fp), s[0], s[1], s[2])
                    else:
                        assert is_3sds_exact_13(build_h_adj(all_but_1, fp), mode[0], mode[1], mode[2])
    assert c_3hit == 7168
    print("SUITE5_D0_5_CROSSCHECK=PASS f4hit=" + str(c_4hit) + " f3hit=" + str(c_3hit))


def main():
    ast_self_audit()
    suite1_base_and_neg_ctrl()
    suite2_d0_4()
    suite3_d0_3()
    suite4_d0_2()
    suite5_d0_5_crosscheck()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
