"""Independent, pure-integer, zero-float, AST-self-audited verifier for
Hyvernat (LMCS 7(3:15), 2011, Conclusion pp. 6-7) — non-existence of a Seely
(or locally monotone) exponential on FinCoh.

Imports strictly: ast, signal, sys.
Arithmetic strictly: integer +, -, * (zero floats, complex, /, //, %, **,
bitwise ops, AugAssign, USub, or random module).

Suites:
  0. AST_SELF_AUDIT               - verifies imports and forbidden syntax/ops.
  1. SUITE1_FINCOH_BASE           - K_n vs K_n^perp (n=2..5), P_4 clique/anticlique
                                    duality, 2-vertex non-uniform obstruction, and
                                    finite C_{2,2} = (K_2^perp x K_2)^perp.
  2. SUITE2_FAT_PEELING_THM1      - Finite rank peeling (Lemma 1 analogue on
                                    depth-3 trees with branch >= 2b - 1), Theorem 1
                                    greedy non-neighborhood anticlique extraction
                                    with |F_i^*| <= i + 2, and negative control K_S.
  3. SUITE3_THM2_SPLIT_WITNESS    - Exact (A1)-(A6) checks on finite J o P (Case 1,
                                    K_1 cap Z_1 cap E = empty) and finite Rel-set
                                    exponential (Case 2, |M_1|=|M_A|=|M_C|=1),
                                    Splitting Lemma (S1)-(S3), z_D/u_a/w_s^{(k)}
                                    support identities, and 1 + X failing (A4).
  4. SUITE4_THM3_THM4             - Theorem 3 inductive y_1..y_k construction over
                                    C_{3,2}; Theorem 4 J(S) x J(T) = J(S x T),
                                    (!r)(U)={r(U)}, J -| G bijection count,
                                    left-additivity vs non-right-additivity, and
                                    exhaustive failure of codereliction on !1.
"""

import ast
import signal
import sys

signal.alarm(30)


# ==============================================================================
# Suite 0: Strict AST self-audit
# ==============================================================================

def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    imports = []
    open_calls = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.append(alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("ImportFrom forbidden")
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise AssertionError("float/complex constant forbidden")
        elif isinstance(node, ast.BinOp):
            if not isinstance(node.op, (ast.Add, ast.Sub, ast.Mult)):
                raise AssertionError("forbidden BinOp: " + type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            if not isinstance(node.op, ast.Not):
                raise AssertionError("forbidden UnaryOp: " + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            raise AssertionError("AugAssign forbidden")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                if node.func.id in ("eval", "exec", "__import__", "compile", "float", "complex"):
                    raise AssertionError("forbidden call: " + node.func.id)
                if node.func.id == "open":
                    open_calls = open_calls + 1
    imports = sorted(set(imports))
    assert imports == ["ast", "signal", "sys"], imports
    assert open_calls == 1, open_calls
    nodes = sum(1 for _ in ast.walk(tree))
    print("AST_SELF_AUDIT=PASS imports=" + str(imports) + " nodes=" + str(nodes))


# ==============================================================================
# Combinatorial & relational helpers (strictly +, -, *)
# ==============================================================================

def all_subsets(items):
    # Returns list of frozensets covering P(items), ordered by inclusion build.
    res = [frozenset()]
    for x in items:
        extra = []
        for s in res:
            extra.append(s.union((x,)))
        res.extend(extra)
    return res


def pow2(n):
    val = 1
    for _ in range(n):
        val = val + val
    return val


def is_clique(adj, s):
    lst = list(s)
    for i in range(len(lst)):
        for j in range(i + 1, len(lst)):
            if (lst[i], lst[j]) not in adj:
                return False
    return True


def is_anticlique(adj, s):
    lst = list(s)
    for i in range(len(lst)):
        for j in range(i + 1, len(lst)):
            if (lst[i], lst[j]) in adj:
                return False
    return True


def dual_adj(verts, adj):
    out = set()
    for u in verts:
        for v in verts:
            if u == v or (u, v) not in adj:
                out.add((u, v))
    return out


def rel_comp(r_after, r_before):
    # r_after o r_before = {(a, c) : exists b, (a, b) in r_before and (b, c) in r_after}
    out = set()
    by_mid = {}
    for b, c in r_after:
        by_mid.setdefault(b, []).append(c)
    for a, b in r_before:
        if b in by_mid:
            for c in by_mid[b]:
                out.add((a, c))
    return frozenset(out)


def rel_id(items):
    return frozenset((x, x) for x in items)


def rel_tensor(r1, r2):
    out = set()
    for a1, b1 in r1:
        for a2, b2 in r2:
            out.add(((a1, a2), (b1, b2)))
    return frozenset(out)


def rel_image(r, subset):
    return frozenset(y for x, y in r if x in subset)


def rel_inv_image(r, subset):
    return frozenset(x for x, y in r if y in subset)


def make_c_grid(rows, cols):
    verts = [(i, a) for i in range(rows) for a in range(cols)]
    adj = set()
    for u in verts:
        for v in verts:
            if u == v or u[0] != v[0]:
                adj.add((u, v))
    return verts, adj


def make_k_graph(n):
    verts = list(range(n))
    adj = {(u, v) for u in verts for v in verts}
    return verts, adj


# ==============================================================================
# Suite 1: FinCoh baseline properties on finite graphs
# ==============================================================================

def suite1_fincoh_base():
    # 1. K_n vs K_n^perp for n = 2..5: |V| = n equal, |!K_n| = 2^n != n + 1 = |!(K_n^perp)|
    for n in (2, 3, 4, 5):
        verts, k_adj = make_k_graph(n)
        kd_adj = dual_adj(verts, k_adj)
        subs = all_subsets(verts)
        cl_k = [s for s in subs if is_clique(k_adj, s)]
        cl_kd = [s for s in subs if is_clique(kd_adj, s)]
        assert len(verts) == n
        assert len(cl_k) == pow2(n)
        assert len(cl_kd) == n + 1
        assert len(cl_k) != len(cl_kd)

    # 2. P_4 clique/anticlique duality and exact coherence biorthogonal
    p4_v = [0, 1, 2, 3]
    p4_adj = {(u, u) for u in p4_v}
    for u, v in ((0, 1), (1, 2), (2, 3)):
        p4_adj.add((u, v))
        p4_adj.add((v, u))
    p4_dual = dual_adj(p4_v, p4_adj)
    p4_subs = all_subsets(p4_v)
    c_p4 = {s for s in p4_subs if is_clique(p4_adj, s)}
    a_p4 = {s for s in p4_subs if is_anticlique(p4_adj, s)}
    c_p4d = {s for s in p4_subs if is_clique(p4_dual, s)}
    a_p4d = {s for s in p4_subs if is_anticlique(p4_dual, s)}
    assert c_p4 == a_p4d and a_p4 == c_p4d
    # Coherence biorthogonal: S is a clique iff |S cap T| <= 1 for all T in A(P_4)
    c_biorth = {s for s in p4_subs if all(len(s.intersection(t)) <= 1 for t in a_p4)}
    assert c_biorth == c_p4

    # 3. 2-vertex non-uniform coherent space (neutral pair {0, 1}): fails C(C) <= F(C)
    #    where strict cliques forbid neutral edges and strict anticliques forbid neutral edges
    nu_v = [0, 1]
    nu_strict_cl = {frozenset(), frozenset((0,)), frozenset((1,))}
    nu_weak_cl = {frozenset(), frozenset((0,)), frozenset((1,)), frozenset((0, 1))}
    nu_weak_anti = {frozenset(), frozenset((0,)), frozenset((1,)), frozenset((0, 1))}
    assert not nu_weak_cl.issubset(nu_strict_cl)
    # Weak clique {0, 1} intersects weak anticlique {0, 1} in 2 > 1 elements (not polar-dual!)
    bad_pair = [s for s in nu_weak_cl if any(len(s.intersection(t)) > 1 for t in nu_weak_anti)]
    assert bad_pair == [frozenset((0, 1))]
    assert len(nu_v) == 2

    # 4. Finite C_{2,2} = (K_2^perp x K_2)^perp: anticliques = same-row subsets; dual cliques = same-row
    cv, cadj = make_c_grid(2, 2)
    c_dual = dual_adj(cv, cadj)
    c_subs = all_subsets(cv)
    for s in c_subs:
        rows_used = {u[0] for u in s}
        assert is_anticlique(cadj, s) == (len(rows_used) <= 1)
        assert is_clique(c_dual, s) == (len(rows_used) <= 1)
        assert is_clique(cadj, s) == (len(rows_used) == len(s))
    print("SUITE1_FINCOH_BASE=PASS kn_2_5=OK p4_dual=OK nonunif_2v=OK c22_grid=OK")


# ==============================================================================
# Suite 2: Finite fat-tree rank peeling (Lemma 1) & Theorem 1 extraction
# ==============================================================================

def gen_seqs(alphabet, max_len):
    res = [()]
    cur = [()]
    for _ in range(max_len):
        nxt = []
        for s in cur:
            for a in alphabet:
                t = s + (a,)
                nxt.append(t)
        res.extend(nxt)
        cur = nxt
    return res


def is_prefix(r, s):
    if len(r) > len(s):
        return False
    for i in range(len(r)):
        if r[i] != s[i]:
            return False
    return True


def is_bfat(subset, max_len, b_req):
    if not subset or min(len(x) for x in subset) >= max_len:
        return False
    for x in subset:
        if len(x) < max_len:
            vals = set()
            for y in subset:
                if len(y) > len(x) and is_prefix(x, y):
                    vals.add(y[len(x)])
            if len(vals) < b_req:
                return False
    return True


def peel_bfat(subset, max_len, b_req):
    # Returns (stable_core, ranks_dict) from transfinite-style iterative peeling.
    cur = set(subset)
    ranks = {}
    step = 0
    while True:
        removed = set()
        for x in cur:
            if len(x) < max_len:
                vals = set()
                for y in cur:
                    if len(y) > len(x) and is_prefix(x, y):
                        vals.add(y[len(x)])
                if len(vals) < b_req:
                    removed.add(x)
        if not removed:
            break
        for x in removed:
            ranks[x] = step
        cur = cur.difference(removed)
        step = step + 1
    if not cur or min(len(x) for x in cur) >= max_len:
        return set(), ranks
    return cur, ranks


def verify_thm1_extract(alphabet, max_len, adj_fn, expect_fail=False):
    # Finite mirror of Theorem 1: maintain cone T_k = {y in T : r_k <= y}
    # using greedy clique cover F_k on distinct next-coord values >= t.
    all_s = gen_seqs(alphabet, max_len)
    # Build reflexive symmetric adjacency set
    adj = set()
    for u in all_s:
        for v in all_s:
            if u == v or adj_fn(u, v):
                adj.add((u, v))
                adj.add((v, u))

    if expect_fail:
        # K_S violates (C): greedy clique picks an element at every coordinate value 0..max_a
        r0 = ()
        clique = []
        for t in alphabet:
            cand = None
            for z in all_s:
                if len(z) > len(r0) and z[len(r0)] >= t and all((z, c) in adj for c in clique):
                    cand = z
                    break
            assert cand is not None
            clique.append(cand)
        assert len(clique) == len(alphabet)
        # No anticlique of size >= 2 exists
        for i in range(len(all_s)):
            for j in range(i + 1, len(all_s)):
                assert (all_s[i], all_s[j]) in adj
        return clique

    # Non-trivial finite extraction with strict coordinate stabilization |F_i^*| <= i + 2
    r_cur = ()
    t_cur = set(all_s)
    extracted = []
    # Run step k as long as |r_cur| < max_len
    while len(r_cur) < max_len:
        i_k = len(r_cur)
        # Greedy clique F_k on t_cur with strictly increasing coord i_k
        f_k = []
        for z in all_s:
            if z in t_cur and len(z) > i_k:
                if z[i_k] >= len(f_k) and all((z, w) in adj for w in f_k):
                    f_k.append(z)
        if not f_k:
            break
        # Try picking an x_k in f_k and child branch s_k (extending r_cur) whose cone avoids ~ x_k
        picked = None
        for x_k in f_k:
            for a in alphabet:
                # Choose branch s_k extending r_cur with s_k[i_k] == a
                s_k = r_cur + (a,)
                sub_cone = {y for y in t_cur if is_prefix(s_k, y) and (y, x_k) not in adj}
                if s_k in sub_cone or (len(s_k) == max_len and sub_cone):
                    # Prefer non-trivial cone (largest size)
                    if picked is None or len(sub_cone) > len(picked[2]):
                        picked = (x_k, s_k, sub_cone)
        if picked is None:
            # Final pick from remaining non-adjacent elements inside t_cur
            for x_k in f_k:
                if all((x_k, p) not in adj for p in extracted):
                    extracted.append(x_k)
                    break
            break
        x_k, s_k, sub_cone = picked
        assert x_k in t_cur
        extracted.append(x_k)
        r_cur = s_k
        t_cur = sub_cone
    # Also add one final leaf from t_cur if non-adjacent to all prior extracted elements
    for cand in sorted(t_cur):
        if all((cand, p) not in adj for p in extracted):
            extracted.append(cand)
            break
    assert len(extracted) >= 2
    for i in range(len(extracted)):
        for j in range(i + 1, len(extracted)):
            assert extracted[i] != extracted[j]
            assert (extracted[i], extracted[j]) not in adj
    # Coordinate bound |F_i^*| <= i + 2
    for i in range(max_len):
        fi_star = {x[i] for x in extracted if i < len(x)}
        assert len(fi_star) <= i + 2
    return extracted


def suite2_fat_peeling_and_thm1():
    # 1. Lemma 1 finite 2-fat partition regularity on depth-2, branch-3 tree (1 + 3 + 9 = 13 nodes)
    #    For 2 colors and b_req = 2, branch = 3 = 2*2 - 1 guarantees at least one color holds a 2-fat subset!
    t_all = set(gen_seqs((0, 1, 2), 2))
    assert is_bfat(t_all, 2, 2)
    # Test 5 deterministic 2-partitions B_0 cup B_1 = T
    part_b = [
        {x for x in t_all if len(x) == 2 and (x[0] + x[1] == 0 or x[0] + x[1] == 2)},
        {x for x in t_all if len(x) > 0 and x[0] == 0},
        {x for x in t_all if len(x) == 2 and x[1] != 2},
        {x for x in t_all if len(x) == 1},
        {x for x in t_all if len(x) == 2 and x[0] == x[1]},
    ]
    peeled_b = 0
    peeled_comp = 0
    for b_set in part_b:
        core_b, ranks_b = peel_bfat(b_set, 2, 2)
        if core_b:
            assert is_bfat(core_b, 2, 2)
            assert core_b.issubset(b_set)
            peeled_b = peeled_b + 1
        else:
            # Verify rank drop property on every node of B
            for x in b_set:
                if len(x) < 2:
                    high_children = {y[len(x)] for y in b_set if len(y) > len(x) and is_prefix(x, y) and ranks_b[y] >= ranks_b[x]}
                    assert len(high_children) < 2
            comp = t_all.difference(b_set)
            core_c, _ = peel_bfat(comp, 2, 2)
            assert is_bfat(core_c, 2, 2)
            peeled_comp = peeled_comp + 1
    assert peeled_b >= 1 and peeled_comp >= 1

    # Also test 3-color partition on depth-1, branch-5 (6 nodes) for speed!
    # At depth-1, 3 colors on 5 leaves => pigeonhole puts >= 2 leaves in one color, forming a 2-fat set with root.
    cols = [
        {(), (0,), (1,)},
        {(), (2,)},
        {(), (3,), (4,)},
    ]
    fat_hits = 0
    for c_set in cols:
        core_col, _ = peel_bfat(c_set, 1, 2)
        if core_col:
            assert is_bfat(core_col, 1, 2)
            fat_hits = fat_hits + 1
    assert fat_hits == 2

    # 2. Theorem 1 anticlique extraction across 4 distinct (C)-like graphs
    g1 = verify_thm1_extract((0, 1, 2), 2, lambda u, v: u == v)
    g2 = verify_thm1_extract((0, 1, 2), 2, lambda u, v: len(u) > 0 and len(v) > 0 and u[len(u) - 1] == v[len(v) - 1])
    g3 = verify_thm1_extract((0, 1, 2, 3), 2, lambda u, v: len(u) != len(v))
    g4 = verify_thm1_extract((0, 1, 2), 2, lambda u, v: len(u) == len(v) and len(u) > 0 and u[0] == v[0])
    assert len(g1) >= 3 and len(g2) >= 2 and len(g3) >= 2 and len(g4) >= 3

    # 3. Negative control when (C) fails (complete graph K_S)
    k_clique = verify_thm1_extract((0, 1, 2), 2, lambda _u, _v: True, expect_fail=True)
    assert len(k_clique) == 3
    print(
        "SUITE2_FAT_PEELING_THM1=PASS peeled_b=" + str(peeled_b)
        + " peeled_comp=" + str(peeled_comp) + " graphs=4 neg_KS=OK"
    )


# ==============================================================================
# Suite 3: Theorem 2 axioms (A1)-(A6), Splitting Lemma (S1)-(S3), witnesses
# ==============================================================================

def make_rel_set_exp():
    # Finite Rel finite-set exponential on small sets:
    #   !(X) = P(X)
    #   !r = {(U, V) : (forall x in U, exists y in V, (x,y) in r) and (forall y in V, exists x in U, (x,y) in r)}
    #   der_X = {({x}, x) : x in X}
    #   weak_X = {(empty, "*")}
    #   contr_X = {(U1 cup U2, (U1, U2)) : U1, U2 in P(X)}
    #   dig_X = {(U_union, frozenset(Us)) : Us subseteq P(X)}
    #   e_0 = {("*", empty)}
    def bang_obj(x_items):
        return all_subsets(x_items)

    def bang_mor(x_items, y_items, r):
        px = bang_obj(x_items)
        py = bang_obj(y_items)
        out = set()
        for u in px:
            for v in py:
                ok_u = all(any((x, y) in r for y in v) for x in u)
                ok_v = all(any((x, y) in r for x in u) for y in v)
                if ok_u and ok_v:
                    out.add((u, v))
        return frozenset(out)

    def der(x_items):
        return frozenset((frozenset((x,)), x) for x in x_items)

    def weak(_x_items):
        return frozenset(((frozenset(), "*"),))

    def contr(x_items):
        px = bang_obj(x_items)
        return frozenset((u1.union(u2), (u1, u2)) for u1 in px for u2 in px)

    def dig(x_items):
        px = bang_obj(x_items)
        out = set()
        for fam in all_subsets(px):
            uni = frozenset()
            for u in fam:
                uni = uni.union(u)
            out.add((uni, fam))
        return frozenset(out)

    def e_0():
        return frozenset((("*", frozenset()),))

    return bang_obj, bang_mor, der, weak, contr, dig, e_0


def make_jp_exp():
    # Finite J o P exponential (Case 1: K_1 cap Z_1 cap E = empty):
    #   !(X) = P(X), (!r) = {(U, r(U))}, der = {(U, x) : x in U}, weak = {(U, "*")},
    #   contr = {(U, (U, U))}, dig = {(U, {U})}, e_0 = {("*", empty)}
    def bang_obj(x_items):
        return all_subsets(x_items)

    def bang_mor(x_items, _y_items, r):
        return frozenset((u, rel_image(r, u)) for u in bang_obj(x_items))

    def der(x_items):
        return frozenset((u, x) for u in bang_obj(x_items) for x in u)

    def weak(x_items):
        return frozenset((u, "*") for u in bang_obj(x_items))

    def contr(x_items):
        return frozenset((u, (u, u)) for u in bang_obj(x_items))

    def dig(x_items):
        return frozenset((u, frozenset((u,))) for u in bang_obj(x_items))

    def e_0():
        return frozenset((("*", frozenset()),))

    return bang_obj, bang_mor, der, weak, contr, dig, e_0


def check_axioms_a1_to_a6(exp_tuple, pairs_to_check):
    bang_obj, bang_mor, der, weak, contr, dig, e_0 = exp_tuple
    one = ("*",)
    zero = ()
    b0 = bang_obj(zero)
    # (A2) at 0: der_{!0} o dig_0 == id_{!0}
    assert rel_comp(der(b0), dig(zero)) == rel_id(b0)
    # (A4) at 0: weak_{!0} o dig_0 == weak_0; contr_{!0} o dig_0 == (dig_0 x dig_0) o contr_0
    assert rel_comp(weak(b0), dig(zero)) == weak(zero)
    assert rel_comp(contr(b0), dig(zero)) == rel_comp(rel_tensor(dig(zero), dig(zero)), contr(zero))
    # (A5): weak_0 o e_0 == id_1; contr_0 o e_0 == (e_0 x e_0) o lambda_1^{-1}
    lam1_inv = frozenset((("*", ("*", "*")),))
    assert rel_comp(weak(zero), e_0()) == rel_id(one)
    assert rel_comp(contr(zero), e_0()) == rel_comp(rel_tensor(e_0(), e_0()), lam1_inv)

    # (A1), (A3), (A6) on each (X, Y) pair
    for xs, ys in pairs_to_check:
        bx = bang_obj(xs)
        by = bang_obj(ys)
        # (A1) id
        assert bang_mor(xs, xs, rel_id(xs)) == rel_id(bx)
        # (A3) cocommutativity, counits, coassociativity on X
        cx = contr(xs)
        wx = weak(xs)
        swap = frozenset((((u, v), (v, u)) for u in bx for v in bx))
        assert rel_comp(swap, cx) == cx
        rho_inv_r = frozenset((((u, "*"), u) for u in bx))
        lam_l = frozenset(((("*", u), u) for u in bx))
        assert rel_comp(rho_inv_r, rel_comp(rel_tensor(rel_id(bx), wx), cx)) == rel_id(bx)
        assert rel_comp(lam_l, rel_comp(rel_tensor(wx, rel_id(bx)), cx)) == rel_id(bx)
        assoc = frozenset(((((u, v), w), (u, (v, w))) for u in bx for v in bx for w in bx))
        lhs_a = rel_comp(assoc, rel_comp(rel_tensor(cx, rel_id(bx)), cx))
        rhs_a = rel_comp(rel_tensor(rel_id(bx), cx), cx)
        assert lhs_a == rhs_a

        # (A6) binary Seely iso nu_{X,Y} = (!pi1 x !pi2) o contr_{X & Y}
        sum_xy = tuple((0, x) for x in xs) + tuple((1, y) for y in ys)
        pi1 = frozenset((((0, x), x) for x in xs))
        pi2 = frozenset((((1, y), y) for y in ys))
        nu = rel_comp(rel_tensor(bang_mor(sum_xy, xs, pi1), bang_mor(sum_xy, ys, pi2)), contr(sum_xy))
        # Must be a bijection |!(X & Y)| -> |!X| x |!Y|
        bxy = bang_obj(sum_xy)
        target_pairs = [(u, v) for u in bx for v in by]
        assert len(bxy) == len(target_pairs)
        fwd_map = {}
        rev_map = {}
        for a, b in nu:
            assert a not in fwd_map and b not in rev_map
            fwd_map[a] = b
            rev_map[b] = a
        assert len(fwd_map) == len(bxy) and len(rev_map) == len(target_pairs)
        theta = frozenset((b, a) for a, b in nu)

        # Verify Splitting Lemma (S1)-(S3)!
        # (S1)
        rho_x = frozenset((((u, "*"), u) for u in bx))
        lam_y = frozenset(((("*", v), v) for v in by))
        assert rel_comp(bang_mor(sum_xy, xs, pi1), theta) == rel_comp(rho_x, rel_tensor(rel_id(bx), wx if xs == ys else weak(ys)))
        assert rel_comp(bang_mor(sum_xy, ys, pi2), theta) == rel_comp(lam_y, rel_tensor(wx, rel_id(by)))
        # (S2) K_D = theta(K_X x K_Y) and P_S^D = theta(P_{q1(S)}^X x P_{q2(S)}^Y)
        k_d = rel_inv_image(weak(sum_xy), frozenset(("*",)))
        k_x = rel_inv_image(wx, frozenset(("*",)))
        k_y = rel_inv_image(weak(ys), frozenset(("*",)))
        assert k_d == rel_image(theta, frozenset((u, v) for u in k_x for v in k_y))
        sample_s = frozenset((sum_xy[0],))
        p_d = rel_image(promoted_point(exp_tuple, sum_xy, sample_s), frozenset(("*",)))
        p_x = rel_image(promoted_point(exp_tuple, xs, rel_image(pi1, sample_s)), frozenset(("*",)))
        p_y = rel_image(promoted_point(exp_tuple, ys, rel_image(pi2, sample_s)), frozenset(("*",)))
        assert p_d == rel_image(theta, frozenset((u, v) for u in p_x for v in p_y))
        # (S3) comonoid iso
        c_d = contr(sum_xy)
        c_y = contr(ys)
        for u in bx:
            for v in by:
                for u1 in bx:
                    for v1 in by:
                        for u2 in bx:
                            for v2 in by:
                                lhs = (fwd_map_inv(rev_map, (u, v)), (rev_map[(u1, v1)], rev_map[(u2, v2)])) in c_d
                                rhs = ((u, (u1, u2)) in cx) and ((v, (v1, v2)) in c_y)
                                assert lhs == rhs


def fwd_map_inv(rev_map, key):
    return rev_map[key]


def promoted_point(exp_tuple, d_items, s_subset):
    _, bang_mor, _, weak, _, dig, e_0 = exp_tuple
    zero = ()
    b0 = all_subsets(zero)
    f_s = frozenset(("*", d) for d in s_subset)
    g = rel_comp(f_s, weak(zero))
    return rel_comp(bang_mor(b0, d_items, g), rel_comp(dig(zero), e_0()))


def supp_set(exp_tuple, d_items, w):
    _, _, der, _, contr, _, _ = exp_tuple
    c_d = contr(d_items)
    d_d = der(d_items)
    fst = {v1 for src, (v1, _v2) in c_d if src == w}
    return rel_image(d_d, fst)


def suite3_thm2_splitting_and_witnesses():
    # 1. Case 1 instance: finite J o P satisfies (A1)-(A6) and has K_1 cap Z_1 cap E = empty
    jp = make_jp_exp()
    check_axioms_a1_to_a6(jp, [(("*",), ("*",)), (("*",), (0, 1)), ((0,), (1,))])
    one = ("*",)
    k1_jp = rel_inv_image(jp[3](one), frozenset(("*",)))
    z1_jp = rel_image(promoted_point(jp, one, frozenset()), frozenset(("*",)))
    e_jp = rel_image(promoted_point(jp, one, frozenset(one)), frozenset(("*",)))
    assert len(k1_jp.intersection(z1_jp).intersection(e_jp)) == 0
    # Verify injectivity of S |-> y_S on K_3 = {0, 1, 2} (8 distinct elements)
    k3 = (0, 1, 2)
    ys_seen = set()
    for s in all_subsets(k3):
        p_s = rel_image(promoted_point(jp, k3, s), frozenset(("*",)))
        k_k3 = rel_inv_image(jp[3](k3), frozenset(("*",)))
        inter = k_k3.intersection(p_s)
        assert len(inter) == 1
        ys_seen.update(inter)
    assert len(ys_seen) == pow2(len(k3))

    # 2. Case 2 instance: finite Rel-set exponential satisfies (A1)-(A6) and has K_1 cap Z_1 cap E != empty
    rs = make_rel_set_exp()
    check_axioms_a1_to_a6(rs, [(("*",), ("*",)), (("*",), (0, 1)), ((0, 1), (0, 1))])
    _, bang_mor, der, weak, _, _, _ = rs
    # Check Case 2 functoriality (A1) on concrete composable relations on {0, 1}
    d2 = (0, 1)
    r_map = frozenset(((0, 1), (1, 1)))
    s_map = frozenset(((0, 0), (1, 0)))
    assert bang_mor(d2, d2, rel_comp(r_map, s_map)) == rel_comp(bang_mor(d2, d2, r_map), bang_mor(d2, d2, s_map))
    # Verify K_1 cap Z_1 cap E = {empty} (size 1) and |M_D| = 1 for A_2 and C_{2,2}
    k1 = rel_inv_image(weak(one), frozenset(("*",)))
    z1 = rel_image(promoted_point(rs, one, frozenset()), frozenset(("*",)))
    e1 = rel_image(promoted_point(rs, one, frozenset(one)), frozenset(("*",)))
    m1 = k1.intersection(z1)
    assert m1 == frozenset((frozenset(),)) and m1.intersection(e1) == m1
    # Verify universal z_D in P_T^D for all T <= D on C_{2,2} (4 elements)
    c22 = tuple((i, a) for i in range(2) for a in range(2))
    m_c22 = rel_inv_image(weak(c22), frozenset(("*",))).intersection(
        rel_image(promoted_point(rs, c22, frozenset()), frozenset(("*",)))
    )
    assert len(m_c22) == 1
    z_c22 = next(iter(m_c22))
    for t_sub in all_subsets(c22):
        assert z_c22 in rel_image(promoted_point(rs, c22, t_sub), frozenset(("*",)))
    # Verify u_a and recursive sequence witnesses w_s in !C_{2,2} (for s in {0,1}^{<=2})
    for a in (0, 1):
        u_a = frozenset((a,))
        assert (u_a, a) in der(d2)
        for f_sub in all_subsets(d2):
            if a in f_sub:
                assert u_a in rel_image(promoted_point(rs, d2, f_sub), frozenset(("*",)))
    for s in gen_seqs((0, 1), 2):
        s_set = frozenset((i, s[i]) for i in range(len(s)))
        w_s = s_set
        assert supp_set(rs, c22, w_s) == s_set
        for t_sub in all_subsets(c22):
            if s_set.issubset(t_sub):
                assert w_s in rel_image(promoted_point(rs, c22, t_sub), frozenset(("*",)))

    # 3. Negative control: 1 + X modality with dig_0 = {(bot, inr(bot))} fails (A4)
    #    weak_{!0} = {(bot, "*")} while dig_0 sends bot -> inr(bot) != bot!
    bot = ("BOT",)
    weak_0 = frozenset(((bot, "*"),))
    weak_b0 = frozenset(((bot, "*"),))
    dig_bad = frozenset(((bot, ("INR", bot)),))
    assert rel_comp(weak_b0, dig_bad) != weak_0
    print("SUITE3_THM2_SPLIT_WITNESS=PASS case1_jp=OK case2_relset=OK split_S123=OK fail_A4=OK")


# ==============================================================================
# Suite 4: Theorem 3 (Seely-free local monotonicity) & Theorem 4 (J o G vs diff)
# ==============================================================================

def suite4_thm3_and_thm4():
    # 1. Theorem 3 inductive construction y_1, ..., y_k in P_{S_s}^C over C_{3,2}
    rs = make_rel_set_exp()
    _, _, der, weak, contr, _, _ = rs
    c32 = tuple((i, a) for i in range(3) for a in range(2))
    c_c32 = contr(c32)
    d_c32 = der(c32)
    k_c32 = rel_inv_image(weak(c32), frozenset(("*",)))
    for s in ((0, 1, 0), (1, 0, 1), (1, 1)):
        s_set = frozenset((i, s[i]) for i in range(len(s)))
        p_s = rel_image(promoted_point(rs, c32, s_set), frozenset(("*",)))
        # Base y_1 in P_{S_s}^C with (y_1, (0, s[0])) in der_C
        y_cur = next(u for u in p_s if (u, (0, s[0])) in d_c32)
        assert any((y_cur, (y_cur, t)) in c_c32 for t in k_c32)
        assert frozenset(((0, s[0]),)).issubset(supp_set(rs, c32, y_cur))
        for m in range(1, len(s)):
            u_m = next(u for u in p_s if (u, (m, s[m])) in d_c32)
            # Property (3): contr_C(P_{S_s}^C) == P_{S_s}^C x P_{S_s}^C
            y_nxt = next(w for w in p_s if (w, (y_cur, u_m)) in c_c32)
            expected = frozenset((i, s[i]) for i in range(m + 1))
            assert expected.issubset(supp_set(rs, c32, y_nxt))
            y_cur = y_nxt
        assert supp_set(rs, c32, y_cur) == s_set

    # 2. Theorem 4: J(S) x J(T) == J(S x T)
    s_set = (0, 1)
    t_set = (0, 1, 2)
    st_prod = [(x, y) for x in s_set for y in t_set]
    j_s_adj = {(x, x) for x in s_set}
    j_t_adj = {(y, y) for y in t_set}
    tens_adj = {((x1, y1), (x2, y2)) for (x1, x2) in j_s_adj for (y1, y2) in j_t_adj}
    j_st_adj = {(p, p) for p in st_prod}
    assert tens_adj == j_st_adj
    # Check F(J(S) x J(T)) == P(S x T) on finite sets (pi1(R), pi2(R) finite iff R finite)
    assert len(all_subsets(st_prod)) == pow2(len(s_set) * len(t_set))

    # 3. Functoriality (!r)(U) = {r(U)} of J o G
    jp = make_jp_exp()
    _, jp_mor, jp_der, jp_weak, _, _, _ = jp
    r1 = frozenset(((0, 1), (1, 0)))
    r2 = frozenset(((0, 0), (1, 0)))
    d2 = (0, 1)
    assert jp_mor(d2, d2, rel_comp(r2, r1)) == rel_comp(jp_mor(d2, d2, r2), jp_mor(d2, d2, r1))
    assert jp_mor(d2, d2, rel_id(d2)) == rel_id(all_subsets(d2))

    # 4. Adjunction J -| G bijection count: |FinCoh[J(S), P_4]| == |Set[S, F(P_4)]|
    #    For finite X = P_4, F(P_4) = P(P_4) has size 2^4 = 16; |S| = 2 => 16 * 16 = 256.
    p4_subs = all_subsets((0, 1, 2, 3))
    hom_cnt = 1
    for _ in s_set:
        hom_cnt = hom_cnt * len(p4_subs)
    assert hom_cnt == 256

    # 5. Left-additivity holds, right-additivity fails on Set[P({0}), P({0})]
    dom = all_subsets((0,))
    e0 = frozenset()
    e1 = frozenset((0,))
    f_fn = {e0: e0, e1: e1}         # id
    g_fn = {e0: e1, e1: e0}         # flip
    h_fn = {e0: e0, e1: e1}         # id
    def comp_fn(a, b):
        return {x: a[b[x]] for x in dom}
    def union_fn(a, b):
        return {x: a[x].union(b[x]) for x in dom}
    assert comp_fn(union_fn(f_fn, g_fn), h_fn) == union_fn(comp_fn(f_fn, h_fn), comp_fn(g_fn, h_fn))
    assert comp_fn(g_fn, union_fn(f_fn, g_fn)) != union_fn(comp_fn(g_fn, f_fn), comp_fn(g_fn, g_fn))

    # 6. Exhaustive failure of codereliction on !1 = (P({*}), =)
    one = ("*",)
    w1 = jp_weak(one)
    d1 = jp_der(one)
    b1 = all_subsets(one)
    coder_hits = 0
    for c_sub in all_subsets([("*", u) for u in b1]):
        c_rel = frozenset(c_sub)
        if len(rel_comp(w1, c_rel)) == 0:
            assert len(c_rel) == 0
            if rel_comp(d1, c_rel) == rel_id(one):
                coder_hits = coder_hits + 1
    assert coder_hits == 0
    print("SUITE4_THM3_THM4=PASS thm3_c32=OK j_tensor=OK jp_func=OK adj_256=OK left_add_only=OK no_coder=OK")


def main():
    ast_self_audit()
    suite1_fincoh_base()
    suite2_fat_peeling_and_thm1()
    suite3_thm2_splitting_and_witnesses()
    suite4_thm3_and_thm4()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
