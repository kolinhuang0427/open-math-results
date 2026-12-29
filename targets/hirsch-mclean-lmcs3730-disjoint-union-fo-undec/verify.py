"""Finite pure-integer sanity verifier for hirsch-mclean-lmcs3730-disjoint-union-fo-undec.

Checks:
1. AST self-audit (pure integers, zero floats, zero complex, zero division, minimal imports).
2. Lemma 1 ((W, R) -> G_(W, R)): all 2 + 16 + 512 = 530 directed graphs on n = 1, 2, 3.
   Verifies simplicity, exact vertex count, exact recovery of dom == W and rel == R.
3. Lemma 2 (G -> A_G): representative simple graphs (K_1, K_2-bar, K_2, K_3-bar, P_3,
   K_3, C_4, P_4, K_{1,3}, K_4, C_5, and 6 encoded graphs G_(W, R)).
   Verifies 0 in A_G uniqueness, closure under disjoint union, injectivity of I -> A_I,
   exact atom == {S_v} recovery purely from J, exact graph isomorphism
   (V, E) ~= (Atom(A_G), E_tilde) purely from J, and agreement of sample FO sentences.
4. Lemma 2 converse: all disjoint-union partial algebras of sets on a 3-element base
   set (both with and without requiring 0 in A). Verifies E_tilde on Atom(A) is always
   irreflexive and symmetric, and phi* filtering enforces nonempty zero + nonempty atoms.
5. Proposition 2.9(1) correspondence on K_3 and C_4.
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    imports = set()
    binops = set()
    augops = set()
    unops = set()
    fconsts = 0
    cconsts = 0
    open_calls = 0
    bad_names = 0
    bad_attrs = 0
    banned_names = {"float", "complex", "eval", "exec", "compile", "__import__", "Fraction", "Decimal"}
    banned_attrs = {"__subclasses__", "__globals__", "__builtins__"}
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            imports.add(node.module or "")
        elif isinstance(node, ast.BinOp):
            binops.add(type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            augops.add(type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            unops.add(type(node.op).__name__)
        elif isinstance(node, ast.Constant):
            tn = type(node.value).__name__
            if tn == "float":
                fconsts += 1
            elif tn == "complex":
                cconsts += 1
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "open":
            open_calls += 1
        elif isinstance(node, ast.Name) and node.id in banned_names:
            bad_names += 1
        elif isinstance(node, ast.Attribute) and node.attr in banned_attrs:
            bad_attrs += 1
    assert imports == {"ast", "sys"}, imports
    assert "Div" not in binops and "TrueDiv" not in binops and "FloorDiv" not in binops, binops
    assert "Pow" not in binops, binops
    assert fconsts == 0 and cconsts == 0 and bad_names == 0 and bad_attrs == 0
    assert open_calls == 1, open_calls
    print(
        f"AST_SELF_AUDIT=PASS imports={sorted(imports)} binops={sorted(binops)} "
        f"augops={sorted(augops)} unops={sorted(unops)} fconsts={fconsts} "
        f"cconsts={cconsts} open_calls={open_calls} bad_names={bad_names} "
        f"bad_attrs={bad_attrs} nodes={nodes}"
    )


def add_edge(adj, u, v):
    assert u != v
    adj[u] |= 1 << v
    adj[v] |= 1 << u


def encode_digraph_to_graph(n, rel_mask):
    loops = 0
    nonloops = 0
    for u in range(n):
        for v in range(n):
            if (rel_mask >> (u * n + v)) & 1:
                if u == v:
                    loops += 1
                else:
                    nonloops += 1
    total_v = 3 * n + 2 * loops + 4 * nonloops
    adj = [0] * total_v
    nxt = n
    for w in range(n):
        a = nxt
        ap = nxt + 1
        nxt += 2
        add_edge(adj, w, a)
        add_edge(adj, w, ap)
    for u in range(n):
        if (rel_mask >> (u * n + u)) & 1:
            l1 = nxt
            l2 = nxt + 1
            nxt += 2
            add_edge(adj, u, l1)
            add_edge(adj, u, l2)
            add_edge(adj, l1, l2)
    for u in range(n):
        for v in range(n):
            if u != v and ((rel_mask >> (u * n + v)) & 1):
                x = nxt
                y = nxt + 1
                z = nxt + 2
                t = nxt + 3
                nxt += 4
                add_edge(adj, u, x)
                add_edge(adj, x, y)
                add_edge(adj, x, z)
                add_edge(adj, y, z)
                add_edge(adj, x, t)
                add_edge(adj, t, v)
    assert nxt == total_v
    return total_v, adj, loops, nonloops


def check_simple(adj):
    m = len(adj)
    for u in range(m):
        if (adj[u] >> u) & 1:
            return False
        mask = adj[u]
        while mask:
            lsb = mask & -mask
            v = lsb.bit_length() - 1
            if not ((adj[v] >> u) & 1):
                return False
            mask ^= lsb
    return True


def iter_bits(mask):
    while mask:
        lsb = mask & -mask
        yield lsb.bit_length() - 1
        mask ^= lsb


def eval_dom_mask(adj):
    m = len(adj)
    is_deg1 = [adj[q] != 0 and (adj[q] & (adj[q] - 1)) == 0 for q in range(m)]
    dom_mask = 0
    for p in range(m):
        for q in iter_bits(adj[p]):
            if is_deg1[q]:
                dom_mask |= 1 << p
                break
    return dom_mask


def eval_rel_mask(n, adj, dom_mask):
    m = len(adj)
    all_v = (1 << m) - 1
    non_dom = all_v ^ dom_mask
    out = 0
    for p1 in iter_bits(dom_mask):
        nd1 = adj[p1] & non_dom
        loop_ok = False
        for r1 in iter_bits(nd1):
            if adj[r1] & nd1:
                loop_ok = True
                break
        if loop_ok:
            out |= 1 << (p1 * n + p1)
        for p2 in iter_bits(dom_mask):
            if p1 == p2:
                continue
            ok = False
            for r1 in iter_bits(nd1):
                nr1 = adj[r1] & non_dom
                tri = False
                for r3 in iter_bits(nr1):
                    if adj[r3] & nr1:
                        tri = True
                        break
                if not tri:
                    continue
                if nr1 & adj[p2]:
                    ok = True
                    break
            if ok:
                out |= 1 << (p1 * n + p2)
    return out


def check_lemma1():
    total = 0
    for n in (1, 2, 3):
        count_n = 1 << (n * n)
        for rel_mask in range(count_n):
            total_v, adj, loops, nonloops = encode_digraph_to_graph(n, rel_mask)
            assert total_v == 3 * n + 2 * loops + 4 * nonloops
            assert check_simple(adj)
            dom_mask = eval_dom_mask(adj)
            expected_dom = (1 << n) - 1
            assert dom_mask == expected_dom, (n, rel_mask, dom_mask, expected_dom)
            recovered = eval_rel_mask(n, adj, dom_mask)
            assert recovered == rel_mask, (n, rel_mask, recovered)
            total += 1
    print(f"LEMMA1_DIGRAPH_TO_GRAPH_OK n=1..3 total={total}")


def build_algebra_from_graph(n, adj):
    edges = []
    for u in range(n):
        for v in range(u + 1, n):
            if (adj[u] >> v) & 1:
                edges.append((u, v))
    s_sets = [1 << v for v in range(n)]
    for e_idx, (u, v) in enumerate(edges):
        bit = 1 << (n + e_idx)
        s_sets[u] |= bit
        s_sets[v] |= bit
    ind_sets = []

    def backtrack(idx, ind_mask, union_bits):
        if idx == n:
            ind_sets.append((ind_mask, union_bits))
            return
        backtrack(idx + 1, ind_mask, union_bits)
        if (adj[idx] & ind_mask) == 0:
            backtrack(idx + 1, ind_mask | (1 << idx), union_bits | s_sets[idx])

    backtrack(0, 0, 0)
    elems = [ub for _, ub in ind_sets]
    assert len(elems) == len(set(elems))
    elem_set = set(elems)
    assert 0 in elem_set
    for a in elems:
        for b in elems:
            if (a & b) == 0:
                assert (a | b) in elem_set
    return elems, elem_set, s_sets, len(edges)


def j_relation_from_sets(elems):
    k = len(elems)
    idx_of = {val: i for i, val in enumerate(elems)}
    zeros = set()
    j_by_c = [[] for _ in range(k)]
    has_j_pair = [[False] * k for _ in range(k)]
    for i in range(k):
        ai = elems[i]
        for j in range(k):
            aj = elems[j]
            if (ai & aj) == 0:
                c = idx_of[ai | aj]
                has_j_pair[i][j] = True
                j_by_c[c].append((i, j))
                if i == j and j == c:
                    zeros.add(i)
    for i in range(k):
        for j in range(k):
            assert has_j_pair[i][j] == has_j_pair[j][i]
    return zeros, j_by_c, has_j_pair


def extract_graph_from_j(k, zeros, j_by_c, has_j_pair):
    atoms = []
    for x in range(k):
        if x in zeros:
            continue
        ok = True
        for b, c in j_by_c[x]:
            if b not in zeros and c not in zeros:
                ok = False
                break
        if ok:
            atoms.append(x)
    na = len(atoms)
    g_adj = [0] * na
    for i in range(na):
        ai = atoms[i]
        for j in range(na):
            aj = atoms[j]
            if ai != aj and not has_j_pair[ai][aj]:
                g_adj[i] |= 1 << j
    assert check_simple(g_adj)
    return atoms, g_adj


def has_triangle(n, adj):
    for u in range(n):
        for v in iter_bits(adj[u]):
            if adj[u] & adj[v]:
                return True
    return False


def has_edge(n, adj):
    return any(x != 0 for x in adj)


def has_deg_ge2(n, adj):
    for u in range(n):
        m = adj[u]
        if m != 0 and (m & (m - 1)) != 0:
            return True
    return False


def check_graph_pair_fo(n, adj, g_adj):
    assert has_edge(n, adj) == has_edge(len(g_adj), g_adj)
    assert has_triangle(n, adj) == has_triangle(len(g_adj), g_adj)
    assert has_deg_ge2(n, adj) == has_deg_ge2(len(g_adj), g_adj)


def make_graph(n, edge_list):
    adj = [0] * n
    for u, v in edge_list:
        add_edge(adj, u, v)
    return n, adj


def check_lemma2():
    cases = [
        ("K1", *make_graph(1, [])),
        ("K2bar", *make_graph(2, [])),
        ("K2", *make_graph(2, [(0, 1)])),
        ("K3bar", *make_graph(3, [])),
        ("P3", *make_graph(3, [(0, 1), (1, 2)])),
        ("K3", *make_graph(3, [(0, 1), (1, 2), (0, 2)])),
        ("C4", *make_graph(4, [(0, 1), (1, 2), (2, 3), (3, 0)])),
        ("P4", *make_graph(4, [(0, 1), (1, 2), (2, 3)])),
        ("K13", *make_graph(4, [(0, 1), (0, 2), (0, 3)])),
        ("K4", *make_graph(4, [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)])),
        ("C5", *make_graph(5, [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)])),
    ]
    for label, n_d, rmask in [
        ("enc_1_empty", 1, 0),
        ("enc_1_loop", 1, 1),
        ("enc_2_empty", 2, 0),
        ("enc_2_arc", 2, 1 << 1),
        ("enc_2_2cyc", 2, (1 << 1) | (1 << 2)),
        ("enc_2_loop_arc", 2, 1 | (1 << 1)),
    ]:
        tv, g_adj, _, _ = encode_digraph_to_graph(n_d, rmask)
        cases.append((label, tv, g_adj))

    total_elems = 0
    for name, n, adj in cases:
        elems, _, s_sets, _ = build_algebra_from_graph(n, adj)
        total_elems += len(elems)
        zeros, j_by_c, has_j_pair = j_relation_from_sets(elems)
        assert len(zeros) == 1 and elems[next(iter(zeros))] == 0
        atoms, g_adj = extract_graph_from_j(len(elems), zeros, j_by_c, has_j_pair)
        assert len(atoms) == n, (name, len(atoms), n)
        idx_of = {val: i for i, val in enumerate(elems)}
        s_indices = [idx_of[s] for s in s_sets]
        assert set(atoms) == set(s_indices), name
        for u in range(n):
            au = s_indices[u]
            for v in range(n):
                av = s_indices[v]
                e_tilde = au != av and not has_j_pair[au][av]
                e_orig = bool((adj[u] >> v) & 1)
                assert e_tilde == e_orig, (name, u, v, e_tilde, e_orig)
        check_graph_pair_fo(n, adj, g_adj)
    print(f"LEMMA2_GRAPH_TO_ALGEBRA_OK graphs={len(cases)} total_alg_elems={total_elems}")


def check_lemma2_converse():
    closed_with_zero = 0
    closed_no_zero = 0
    phi_star_prefix_ok = 0
    for mask in range(256):
        elems = [s for s in range(8) if (mask >> s) & 1]
        is_closed = True
        for a in elems:
            for b in elems:
                if (a & b) == 0 and not ((mask >> (a | b)) & 1):
                    is_closed = False
                    break
            if not is_closed:
                break
        if not is_closed:
            continue
        has_zero = (mask & 1) == 1
        if has_zero:
            closed_with_zero += 1
        else:
            closed_no_zero += 1
        zeros, j_by_c, has_j_pair = j_relation_from_sets(elems)
        assert (len(zeros) == 1) == has_zero
        atoms, g_adj = extract_graph_from_j(len(elems), zeros, j_by_c, has_j_pair)
        assert check_simple(g_adj)
        if len(zeros) == 1 and len(atoms) >= 1:
            phi_star_prefix_ok += 1
            for a_idx in atoms:
                assert elems[a_idx] != 0
    assert closed_with_zero == 68, closed_with_zero
    print(
        f"LEMMA2_CONVERSE_BASE3_OK with_zero={closed_with_zero} "
        f"no_zero={closed_no_zero} phi_star_prefix={phi_star_prefix_ok}"
    )


def check_prop29_partial_functions():
    count = 0
    for name, n, adj in [
        ("K3", *make_graph(3, [(0, 1), (1, 2), (0, 2)])),
        ("C4", *make_graph(4, [(0, 1), (1, 2), (2, 3), (3, 0)])),
    ]:
        elems, _, _, _ = build_algebra_from_graph(n, adj)
        pfs = [frozenset((x, x) for x in iter_bits(s)) for s in elems]
        pf_idx = {f: i for i, f in enumerate(pfs)}
        k = len(elems)
        zeros, j_by_c, has_j_pair = j_relation_from_sets(elems)
        j_set = {(i, j, c) for c in range(k) for (i, j) in j_by_c[c]}
        j_pf = set()
        for i in range(k):
            di = {x for x, _ in pfs[i]}
            for j in range(k):
                dj = {x for x, _ in pfs[j]}
                if di.isdisjoint(dj):
                    c = pf_idx[pfs[i] | pfs[j]]
                    j_pf.add((i, j, c))
        assert j_set == j_pf, name
        count += 1
    print(f"PROP29_PARTIAL_FUNCTIONS_OK cases={count}")


def main():
    ast_self_audit(sys.argv[0])
    check_lemma1()
    check_lemma2()
    check_lemma2_converse()
    check_prop29_partial_functions()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
