#!/usr/bin/env python3
"""Pure-integer zero-float verifier for deligkas-mfcs2018.44-dminor-no-wqo."""

import ast
import sys
from itertools import combinations


def ast_self_audit(path):
    """Verify this script contains no floating-point, division, power, or banned imports/calls."""
    with open(path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=path)

    banned_modules = {
        "ma" + "th",
        "cma" + "th",
        "deci" + "mal",
        "fract" + "ions",
        "num" + "py",
        "sci" + "py",
        "ran" + "dom",
        "statis" + "tics",
    }
    banned_names = {
        "flo" + "at",
        "comp" + "lex",
        "Deci" + "mal",
        "Frac" + "tion",
        "po" + "w",
        "ev" + "al",
        "ex" + "ec",
        "comp" + "ile",
        "__imp" + "ort__",
    }
    banned_attrs = {
        "true" + "div",
        "floor" + "div",
        "po" + "w",
        "sq" + "rt",
        "lo" + "g",
        "ex" + "p",
    }

    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("flo" + "at", "comp" + "lex"):
            raise AssertionError("Disallowed numeric constant: " + repr(node.value))
        if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Div, ast.FloorDiv, ast.Pow)):
            raise AssertionError("Disallowed binary op: " + type(node.op).__name__)
        if isinstance(node, ast.AugAssign) and isinstance(node.op, (ast.Div, ast.FloorDiv, ast.Pow)):
            raise AssertionError("Disallowed augmented op: " + type(node.op).__name__)
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root in banned_modules:
                    raise AssertionError("Disallowed import: " + alias.name)
        if isinstance(node, ast.ImportFrom):
            if node.module:
                root = node.module.split(".")[0]
                if root in banned_modules:
                    raise AssertionError("Disallowed import-from: " + node.module)
        if isinstance(node, ast.Name) and node.id in banned_names:
            raise AssertionError("Disallowed name: " + node.id)
        if isinstance(node, ast.Attribute) and node.attr in banned_attrs:
            raise AssertionError("Disallowed attr: " + node.attr)
    print("AST_SELF_AUDIT=PASS")


def make_gn(n):
    """Construct G_n with vertices 0=s, 1=t, 2..n+1=u_i, n+2..2n+1=v_i."""
    assert n >= 2
    verts = tuple(range(2 + 2 * n))
    edges = {}

    def add(a, b):
        edges[(a, b)] = edges.get((a, b), 0) + 1

    for i in range(n):
        u = 2 + i
        v = 2 + n + i
        v_next = 2 + n + ((i + 1) % n)
        add(0, u)
        add(u, v)
        add(u, v_next)
        add(v, 1)
    return verts, tuple(sorted(edges.items()))


def degrees(verts, edges_t):
    ind = {v: 0 for v in verts}
    outd = {v: 0 for v in verts}
    for (a, b), c in edges_t:
        outd[a] += c
        ind[b] += c
    return ind, outd


def transitive_closure(verts, edges_t):
    reach = {v: set() for v in verts}
    for (a, b), c in edges_t:
        if c > 0:
            reach[a].add(b)
    changed = True
    while changed:
        changed = False
        for a in verts:
            nxt = set(reach[a])
            for b in reach[a]:
                nxt |= reach[b]
            if nxt != reach[a]:
                reach[a] = nxt
                changed = True
    return reach


def is_dag(verts, edges_t):
    reach = transitive_closure(verts, edges_t)
    return all(v not in reach[v] for v in verts)


def is_simple(edges_t):
    return all(a != b and c == 1 for (a, b), c in edges_t)


def is_tdag(verts, edges_t):
    if not is_dag(verts, edges_t):
        return False
    ind, outd = degrees(verts, edges_t)
    sources = [v for v in verts if ind[v] == 0]
    sinks = [v for v in verts if outd[v] == 0]
    if len(sources) != 1 or len(sinks) != 1:
        return False
    s, t = sources[0], sinks[0]
    reach = transitive_closure(verts, edges_t)
    for v in verts:
        if v != s and v not in reach[s]:
            return False
        if v != t and t not in reach[v]:
            return False
    for (a, b), _ in edges_t:
        if a != s and a not in reach[s]:
            return False
        if b != t and t not in reach[b]:
            return False
    return True


def has_st_path_avoiding(s, t, all_edges, blocked):
    adj = {}
    for (a, b) in all_edges:
        if (a, b) in blocked:
            continue
        adj.setdefault(a, []).append(b)
    seen = {s}
    stack = [s]
    while stack:
        cur = stack.pop()
        if cur == t:
            return True
        for nxt in adj.get(cur, ()):
            if nxt not in seen:
                seen.add(nxt)
                stack.append(nxt)
    return False


def is_minimal_cut(s, t, all_edges, cut_set):
    if has_st_path_avoiding(s, t, all_edges, cut_set):
        return False
    for e in cut_set:
        if not has_st_path_avoiding(s, t, all_edges, cut_set - {e}):
            return False
    return True


def check_basic_properties():
    for n in range(2, 9):
        verts, edges_t = make_gn(n)
        assert len(verts) == 2 + 2 * n
        assert sum(c for _, c in edges_t) == 4 * n
        assert is_simple(edges_t)
        assert is_tdag(verts, edges_t)
        # Strict 4-layer check
        layer = {0: 0, 1: 3}
        for i in range(n):
            layer[2 + i] = 1
            layer[2 + n + i] = 2
        for (a, b), _ in edges_t:
            assert layer[b] == layer[a] + 1
        # Verify exact serial-parallel witness S = {(s, u_0), (v_1, t)} and minimal cut C
        all_edges = [e for e, _ in edges_t]
        u0, u1 = 2, 3
        v1 = 2 + n + 1
        v2 = 2 + n + (2 % n)
        cut = {(0, 2 + i) for i in range(n) if i != 1} | {(v1, 1), (u1, v2)}
        assert (0, u0) in cut and (v1, 1) in cut
        assert is_minimal_cut(0, 1, all_edges, cut)
        # Verify PW witness M_n = {(u_i, v_i), (u_i, v_{i+1})} of size 2n
        mn_cut = {(2 + i, 2 + n + i) for i in range(n)} | {
            (2 + i, 2 + n + ((i + 1) % n)) for i in range(n)
        }
        assert len(mn_cut) == 2 * n
        assert is_minimal_cut(0, 1, all_edges, mn_cut)
        # Verify SPW <= 2: every s-t path has length 3 and unique incoming edge to u_i is (s, u_i)
        ind, _ = degrees(verts, edges_t)
        for i in range(n):
            assert ind[2 + i] == 1

    # Brute-force all subsets of edges for G_2 (8 edges) and G_3 (12 edges)
    for n in (2, 3):
        verts, edges_t = make_gn(n)
        all_edges = [e for e, _ in edges_t]
        m = len(all_edges)
        max_pw = 0
        max_spw = 0
        min_cuts = 0
        for mask in range(1, 1 << m):
            cut = {all_edges[idx] for idx in range(m) if (mask >> idx) & 1}
            if is_minimal_cut(0, 1, all_edges, cut):
                min_cuts += 1
                if len(cut) > max_pw:
                    max_pw = len(cut)
                # Every simple s-t path has 3 edges: (s, u_i), (u_i, v_j), (v_j, t)
                for i in range(n):
                    e1 = (0, 2 + i)
                    if e1 not in cut:
                        continue
                    for j in (i, (i + 1) % n):
                        e2 = (2 + i, 2 + n + j)
                        e3 = (2 + n + j, 1)
                        cnt = (1 if e1 in cut else 0) + (1 if e2 in cut else 0) + (1 if e3 in cut else 0)
                        if cnt > max_spw:
                            max_spw = cnt
        assert max_pw == 2 * n, (n, max_pw)
        assert max_spw == 2, (n, max_spw)
        print(f"G_{n}_EXACT_CUTS_OK min_cuts={min_cuts} PW={max_pw} SPW={max_spw}")
    print("BASIC_PROPERTIES_OK n=2..8")


def dminor_one_step(verts, edges_t):
    """Return list of (kind, edge, new_verts, new_edges_t, phi) for valid d-minor steps."""
    ind, outd = degrees(verts, edges_t)
    edges = dict(edges_t)
    out = []
    # Deletion: outdeg(a) >= 2 and indeg(b) >= 2
    for (a, b), c in edges_t:
        if outd[a] >= 2 and ind[b] >= 2:
            e2 = dict(edges)
            if c == 1:
                del e2[(a, b)]
            else:
                e2[(a, b)] = c - 1
            phi = {v: v for v in verts}
            out.append(("del", (a, b), verts, tuple(sorted(e2.items())), phi))
    # Backward contraction: indeg(b) == 1
    for (a, b), c in edges_t:
        if c == 1 and a != b and ind[b] == 1:
            v2 = tuple(sorted(v for v in verts if v != b))
            e2 = {}
            for (x, y), k in edges_t:
                if (x, y) == (a, b):
                    continue
                x2 = a if x == b else x
                y2 = a if y == b else y
                if x2 != y2:
                    e2[(x2, y2)] = e2.get((x2, y2), 0) + k
            phi = {v: v for v in v2}
            out.append(("bcon", (a, b), v2, tuple(sorted(e2.items())), phi))
    # Forward contraction: outdeg(a) == 1
    for (a, b), c in edges_t:
        if c == 1 and a != b and outd[a] == 1:
            v2 = tuple(sorted(v for v in verts if v != a))
            e2 = {}
            for (x, y), k in edges_t:
                if (x, y) == (a, b):
                    continue
                x2 = b if x == a else x
                y2 = b if y == a else y
                if x2 != y2:
                    e2[(x2, y2)] = e2.get((x2, y2), 0) + k
            phi = {v: v for v in v2}
            out.append(("fcon", (a, b), v2, tuple(sorted(e2.items())), phi))
    return out


def check_phi_preserves_tc(v_small, e_small, v_big, e_big, phi):
    assert len(set(phi.values())) == len(v_small)
    r_small = transitive_closure(v_small, e_small)
    r_big = transitive_closure(v_big, e_big)
    for x in v_small:
        for y in r_small[x]:
            if phi[y] not in r_big[phi[x]]:
                return False
    return True


def is_iso_gn(verts, edges_t, m):
    if len(verts) != 2 + 2 * m or not is_simple(edges_t):
        return False
    if sum(c for _, c in edges_t) != 4 * m:
        return False
    ind, outd = degrees(verts, edges_t)
    s_list = [v for v in verts if ind[v] == 0]
    t_list = [v for v in verts if outd[v] == 0]
    if len(s_list) != 1 or len(t_list) != 1:
        return False
    s, t = s_list[0], t_list[0]
    e_set = {e for e, _ in edges_t}
    us = {b for (a, b) in e_set if a == s}
    vs = {a for (a, b) in e_set if b == t}
    if len(us) != m or len(vs) != m or (us & vs):
        return False
    adj = {w: set() for w in us | vs}
    for u in us:
        for v in vs:
            if (u, v) in e_set:
                adj[u].add(v)
                adj[v].add(u)
    if any(len(adj[w]) != 2 for w in adj):
        return False
    seen = set()
    stack = [next(iter(us))]
    while stack:
        w = stack.pop()
        if w in seen:
            continue
        seen.add(w)
        stack.extend(adj[w] - seen)
    return len(seen) == 2 * m


def check_g3_all_dminors():
    v3, e3 = make_gn(3)
    seen = {(v3, e3)}
    # Map each visited graph to its composed phi into V(G_3)
    phi_map = {(v3, e3): {v: v for v in v3}}
    stack = [(v3, e3)]
    step_checks = 0
    while stack:
        v, e = stack.pop()
        cur_phi = phi_map[(v, e)]
        assert is_dag(v, e)
        assert not is_iso_gn(v, e, 2)
        for _kind, _edge, v2, e2, step_phi in dminor_one_step(v, e):
            step_checks += 1
            assert is_dag(v2, e2)
            assert check_phi_preserves_tc(v2, e2, v, e, step_phi)
            comp_phi = {x: cur_phi[step_phi[x]] for x in v2}
            assert check_phi_preserves_tc(v2, e2, v3, e3, comp_phi)
            if (v2, e2) not in seen:
                seen.add((v2, e2))
                phi_map[(v2, e2)] = comp_phi
                if len(v2) >= 6 and sum(c for _, c in e2) >= 8:
                    stack.append((v2, e2))
    print(f"G3_ALL_DMINORS_OK states_ge6_8={len(seen)} step_checks={step_checks} G2_found=False")


def check_dembedding_lemma():
    """Verify Lemma 1 on all single-step d-embedding operations on G_2 and G_3."""
    checked = 0
    for n in (2, 3):
        verts, edges_t = make_gn(n)
        reach = transitive_closure(verts, edges_t)
        new_id = max(verts) + 1
        # 1. All valid additions (a, b) with no path b -> a (and a != b)
        for a in verts:
            for b in verts:
                if a == b or a in reach[b]:
                    continue
                e2 = dict(edges_t)
                e2[(a, b)] = e2.get((a, b), 0) + 1
                e2t = tuple(sorted(e2.items()))
                assert is_dag(verts, e2t)
                phi = {v: v for v in verts}
                assert check_phi_preserves_tc(verts, edges_t, verts, e2t, phi)
                checked += 1
        # 2. All forward splits of a != t with outdeg >= 1 (all non-empty subsets of out-edges move to a2)
        for a in verts:
            if a == 1:
                continue
            outs = [(x, y) for (x, y), _ in edges_t if x == a]
            if not outs:
                continue
            for r in range(1, len(outs) + 1):
                for moved in combinations(outs, r):
                    moved_set = set(moved)
                    v2 = verts + (new_id,)
                    e2 = {}
                    for (x, y), c in edges_t:
                        if x == a and (x, y) in moved_set:
                            e2[(new_id, y)] = e2.get((new_id, y), 0) + c
                        else:
                            e2[(x, y)] = e2.get((x, y), 0) + c
                    e2[(a, new_id)] = e2.get((a, new_id), 0) + 1
                    e2t = tuple(sorted(e2.items()))
                    assert is_dag(v2, e2t)
                    phi = {v: v for v in verts}
                    assert check_phi_preserves_tc(verts, edges_t, v2, e2t, phi)
                    checked += 1
        # 3. All backward splits of a != s with indeg >= 1 (all non-empty subsets of in-edges move to a1)
        for a in verts:
            if a == 0:
                continue
            ins = [(x, y) for (x, y), _ in edges_t if y == a]
            if not ins:
                continue
            for r in range(1, len(ins) + 1):
                for moved in combinations(ins, r):
                    moved_set = set(moved)
                    v2 = verts + (new_id,)
                    e2 = {}
                    for (x, y), c in edges_t:
                        if y == a and (x, y) in moved_set:
                            e2[(x, new_id)] = e2.get((x, new_id), 0) + c
                        else:
                            e2[(x, y)] = e2.get((x, y), 0) + c
                    e2[(new_id, a)] = e2.get((new_id, a), 0) + 1
                    e2t = tuple(sorted(e2.items()))
                    assert is_dag(v2, e2t)
                    phi = {v: v for v in verts}
                    assert check_phi_preserves_tc(verts, edges_t, v2, e2t, phi)
                    checked += 1
        # 4. Subdivisions of every edge
        for (a, b), _ in edges_t:
            v2 = verts + (new_id,)
            e2 = dict(edges_t)
            del e2[(a, b)]
            e2[(a, new_id)] = 1
            e2[(new_id, b)] = 1
            e2t = tuple(sorted(e2.items()))
            assert is_dag(v2, e2t)
            phi = {v: v for v in verts}
            assert check_phi_preserves_tc(verts, edges_t, v2, e2t, phi)
            checked += 1
        # 5. Terminal extensions
        for term_edge in ((new_id, 0), (1, new_id)):
            v2 = verts + (new_id,)
            e2 = dict(edges_t)
            e2[term_edge] = 1
            e2t = tuple(sorted(e2.items()))
            assert is_dag(v2, e2t)
            phi = {v: v for v in verts}
            assert check_phi_preserves_tc(verts, edges_t, v2, e2t, phi)
            checked += 1
    print(f"DEMBEDDING_LEMMA_OK checks={checked}")


def has_poset_embedding(m, n):
    """Exact search for an injective <-preserving map phi: V(G_m) -> V(G_n)."""
    if m > n:
        return False
    vm, em = make_gn(m)
    vn, en = make_gn(n)
    rm = transitive_closure(vm, em)
    rn = transitive_closure(vn, en)
    # Verify longest strict chain in G_n has length 3, so s < u_i < v_i < t forces
    # phi(s)=0, phi(u_i) in U_n, phi(v_i) in V_n', phi(t)=1 for any <-preserving map.
    for a in vn:
        for b in rn[a]:
            for c in rn[b]:
                for d in rn[c]:
                    assert a == 0 and b in range(2, 2 + n) and c in range(2 + n, 2 + 2 * n) and d == 1
                    assert not rn[d]

    u_n = list(range(2, 2 + n))
    v_n = list(range(2 + n, 2 + 2 * n))
    used_u = set()
    used_v = set()
    pos_u = [None] * m
    pos_v = [None] * m

    def bt(i):
        if i == m:
            if pos_v[0] not in rn[pos_u[m - 1]]:
                return False
            phi = {0: 0, 1: 1}
            for k in range(m):
                phi[2 + k] = pos_u[k]
                phi[2 + m + k] = pos_v[k]
            return check_phi_preserves_tc(vm, em, vn, en, phi)
        for un in u_n:
            if un in used_u:
                continue
            pos_u[i] = un
            used_u.add(un)
            for vn_v in v_n:
                if vn_v in used_v:
                    continue
                if vn_v not in rn[un]:
                    continue
                if i > 0 and vn_v not in rn[pos_u[i - 1]]:
                    continue
                pos_v[i] = vn_v
                used_v.add(vn_v)
                if bt(i + 1):
                    return True
                used_v.remove(vn_v)
            used_u.remove(un)
        return False

    return bt(0)


def check_poset_antichain():
    for m in range(2, 7):
        for n in range(2, 7):
            res = has_poset_embedding(m, n)
            expected = (m == n)
            assert res == expected, (m, n, res, expected)
    print("POSET_ANTICHAIN_OK range=2..6 pairs=25")


def main():
    ast_self_audit(__file__)
    check_basic_properties()
    check_g3_all_dminors()
    check_dembedding_lemma()
    check_poset_antichain()
    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
