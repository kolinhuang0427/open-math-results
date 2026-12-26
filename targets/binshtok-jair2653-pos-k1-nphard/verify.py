"""Exact zero-float, pure-integer (+, -, *) verifier for binshtok-jair2653-pos-k1-nphard."""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "sys"}
    banned_calls = {"pow", "round", "eval", "exec", "compile", "__import__", "divmod", "float", "complex", "Decimal", "Fraction"}
    banned_ops = (ast.Div, ast.FloorDiv, ast.Mod, ast.Pow, ast.LShift, ast.RShift, ast.BitOr, ast.BitAnd, ast.BitXor)
    banned_aug = (ast.Div, ast.FloorDiv, ast.Mod, ast.Pow, ast.LShift, ast.RShift, ast.BitOr, ast.BitAnd, ast.BitXor)
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise AssertionError(f"disallowed import: {alias.name}")
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError(f"disallowed from-import: {node.module}")
        elif isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError(f"float/complex literal: {node.value!r}")
        elif isinstance(node, ast.BinOp) and isinstance(node.op, banned_ops):
            raise AssertionError(f"banned binop: {type(node.op).__name__}")
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, banned_aug):
            raise AssertionError(f"banned augassign: {type(node.op).__name__}")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in banned_calls:
                raise AssertionError(f"banned call: {node.func.id}")
            if isinstance(node.func, ast.Attribute) and node.func.attr in banned_calls:
                raise AssertionError(f"banned attr call: {node.func.attr}")
    return nodes


def check_rel(lhs, rel, rhs):
    if rel == "=":
        return lhs == rhs
    if rel == "!=":
        return lhs != rhs
    if rel == ">=":
        return lhs >= rhs
    if rel == "<=":
        return lhs <= rhs
    if rel == ">":
        return lhs > rhs
    if rel == "<":
        return lhs < rhs
    raise AssertionError(f"unknown rel: {rel}")


def eval_item_formula(val, formula):
    kind = formula[0]
    if kind == "true":
        return True
    if kind == "eq":
        return val == formula[1]
    if kind == "not_eq":
        return val != formula[1]
    if kind == "or_eq":
        return (val == formula[1]) or (val == formula[2])
    raise AssertionError(f"unknown formula: {formula}")


def formula_stats(formula):
    kind = formula[0]
    if kind == "true":
        return 0, False, False, True
    if kind == "eq":
        return 0, False, False, False
    if kind == "not_eq":
        return 1, True, False, False
    if kind == "or_eq":
        return 1, False, False, False
    raise AssertionError(f"unknown formula: {formula}")


def eval_prop_on_subset(items, mask_list, prop):
    _, formula, rel, rhs, _ = prop
    cnt = 0
    idx = 0
    while idx < len(items):
        if mask_list[idx]:
            if eval_item_formula(items[idx], formula):
                cnt += 1
        idx += 1
    return check_rel(cnt, rel, rhs)


def eval_prop_on_counts(counts, prop):
    _, formula, rel, rhs, _ = prop
    kind = formula[0]
    if kind == "or_eq":
        a, b = formula[1], formula[2]
        assert a != b
        cnt = counts[a] + counts[b]
    elif kind == "eq":
        cnt = counts[formula[1]]
    else:
        raise AssertionError(f"unsupported count formula: {formula}")
    return check_rel(cnt, rel, rhs)


def check_instance_params(items, props, max_mu, allowed_rels, allow_neg, allow_empty, require_all_true):
    # Single attribute X: items is a list of attribute values.
    mult = {}
    for v in items:
        mult[v] = mult.get(v, 0) + 1
        assert mult[v] <= max_mu, (v, mult[v], max_mu)
    names = set()
    for name, formula, rel, rhs, pref_true in props:
        assert name not in names
        names.add(name)
        assert rhs >= 0
        assert rel in allowed_rels, rel
        k, has_neg, has_and, is_empty = formula_stats(formula)
        assert k <= 1
        assert not has_and
        if not allow_neg:
            assert not has_neg
        if not allow_empty:
            assert not is_empty
        if require_all_true:
            assert pref_true is True


def strictly_dominates(vec_a, vec_b, prefs):
    # Empty TCP-net: vec_a dominates vec_b iff vec_a != vec_b and every prop
    # already at its preferred value in vec_b stays at its preferred value in vec_a.
    diff = False
    idx = 0
    while idx < len(prefs):
        pa = vec_a[idx]
        pb = vec_b[idx]
        star = prefs[idx]
        if pb == star and pa != star:
            return False
        if pa != pb:
            diff = True
        idx += 1
    return diff


def all_subsets(n):
    out = [[]]
    idx = 0
    while idx < n:
        nxt = []
        for s in out:
            nxt.append(s + [False])
            nxt.append(s + [True])
        out = nxt
        idx += 1
    return out


def all_tuples(k, vals):
    out = [[]]
    idx = 0
    while idx < k:
        nxt = []
        for t in out:
            for v in vals:
                nxt.append(t + [v])
        out = nxt
        idx += 1
    return out


def dedup_edges(edges):
    seen = set()
    res = []
    for u, v in edges:
        key = (u, v) if u <= v else (v, u)
        if key not in seen:
            seen.add(key)
            res.append(key)
    return res


def has_self_loop(edges):
    for u, v in edges:
        if u == v:
            return True
    return False


def is_3_colorable_exact(verts, edges):
    if has_self_loop(edges):
        return False, set()
    sols = set()
    for cols in all_tuples(len(verts), [0, 1, 2]):
        cmap = {}
        idx = 0
        while idx < len(verts):
            cmap[verts[idx]] = cols[idx]
            idx += 1
        ok = True
        for u, v in edges:
            if cmap[u] == cmap[v]:
                ok = False
                break
        if ok:
            sols.add(tuple(cols))
    return len(sols) > 0, sols


def reduce_thm1(verts, edges, use_neq):
    edges = dedup_edges(edges)
    if has_self_loop(edges):
        items = []
        props = [("P_unsat", ("eq", "a"), "=", 1, True)]
        return items, props, ["a"], []
    dom = []
    items = []
    for v in verts:
        dom.append(("v", v))
        items.append(("v", v))
        items.append(("v", v))
    for v in verts:
        dom.append(("bar", v))
        items.append(("bar", v))
        items.append(("bar", v))
    props = []
    for v in verts:
        props.append((("Pv", v), ("or_eq", ("v", v), ("bar", v)), "=", 2, True))
    for u, v in edges:
        if use_neq:
            props.append((("Pe", u, v), ("or_eq", ("v", u), ("bar", v)), "!=", 2, True))
        else:
            props.append((("Pe", u, v), ("or_eq", ("v", u), ("bar", v)), "=", 2, False))
    return items, props, dom, edges


def verify_thm1(use_neq):
    graphs = [
        ([], []),
        ([0], []),
        ([0, 1], []),
        ([0, 1], [(0, 1)]),
        ([0, 1], [(0, 0)]),
        ([0, 1, 2], [(0, 1), (1, 2)]),
        ([0, 1, 2], [(0, 1), (1, 2), (2, 0)]),
        ([0, 1, 2], [(0, 1), (1, 2), (2, 0), (1, 0)]),
        ([0, 1, 2, 3], [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]),
        ([0, 1, 2, 3, 4], [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0)]),
    ]
    allowed_rels = {"=", "!="} if use_neq else {"="}
    checked_subsets = 0
    checked_counts = 0
    for verts, edges in graphs:
        items, props, dom, ded = reduce_thm1(verts, edges, use_neq)
        check_instance_params(items, props, 2, allowed_rels, False, False, use_neq)
        prefs = [p[4] for p in props]
        ideal = tuple(prefs)
        col_ok, sols = is_3_colorable_exact(verts, edges)

        # Count-vector exhaustive check for all graphs (3^{2|V|} up to 59049 for C5).
        if not has_self_loop(edges):
            seen_ideal_cols = set()
            for tup in all_tuples(len(dom), [0, 1, 2]):
                checked_counts += 1
                counts = {}
                idx = 0
                while idx < len(dom):
                    counts[dom[idx]] = tup[idx]
                    idx += 1
                vec = tuple(eval_prop_on_counts(counts, p) for p in props)
                if vec == ideal:
                    col = tuple(counts[("v", v)] for v in verts)
                    assert col in sols
                    seen_ideal_cols.add(col)
            assert seen_ideal_cols == sols
        else:
            assert len(props) == 1 and len(items) == 0
            assert eval_prop_on_subset([], [], props[0]) is False
            assert col_ok is False

        # Full subset-space (2^{4|V|}) check including undominatedness when |V| <= 3.
        if len(items) <= 12:
            subs = all_subsets(len(items))
            vecs = []
            for mask in subs:
                checked_subsets += 1
                vecs.append(tuple(eval_prop_on_subset(items, mask, p) for p in props))
            unique_vecs = set(vecs)
            assert (ideal in unique_vecs) == col_ok
            if col_ok:
                for v in unique_vecs:
                    if v != ideal:
                        assert strictly_dominates(ideal, v, prefs)
                        assert not strictly_dominates(v, ideal, prefs)
                # Every undominated subset achieves ideal and yields a proper 3-coloring.
                for idx, v in enumerate(vecs):
                    dom_by_other = False
                    for u in unique_vecs:
                        if strictly_dominates(u, v, prefs):
                            dom_by_other = True
                            break
                    if not dom_by_other:
                        assert v == ideal
                        mask = subs[idx]
                        col = []
                        for vert in verts:
                            cnt = 0
                            j = 0
                            while j < len(items):
                                if mask[j] and items[j] == ("v", vert):
                                    cnt += 1
                                j += 1
                            col.append(cnt)
                        assert tuple(col) in sols
    return len(graphs), checked_subsets, checked_counts


def has_vc_exact(verts, edges, k):
    if k < 0:
        return False
    for mask in all_subsets(len(verts)):
        chosen = set()
        sz = 0
        idx = 0
        while idx < len(verts):
            if mask[idx]:
                chosen.add(verts[idx])
                sz += 1
            idx += 1
        if sz <= k:
            ok = True
            for u, v in edges:
                if (u not in chosen) and (v not in chosen):
                    ok = False
                    break
            if ok:
                return True
    return False


def reduce_vc(verts, edges, k, use_empty, for_undom):
    edges = dedup_edges(edges)
    if k < 0:
        if for_undom:
            return [], [], []
        return [], [("P_unsat", ("eq", "d"), "=", 1, True)], []
    if k > len(verts) or (for_undom and k == len(verts)):
        if for_undom:
            return ["d"], [("P_sat", ("eq", "d"), "=", 1, True)], [False]
        return [], [], []
    if use_empty:
        items = [("v", v) for v in verts]
        props = [("P_K", ("true",), "=", k, True)]
        s0 = [True for _ in verts]
    else:
        items = [("v", v) for v in verts] + [("d",)]
        props = [
            ("P_d", ("eq", ("d",)), "=", 0, True),
            ("P_K", ("not_eq", ("d",)), "=", k, True),
        ]
        s0 = [True for _ in verts] + [False]
    for u, v in edges:
        if u == v:
            props.append((("Pe", u, v), ("eq", ("v", u)), ">=", 1, True))
        else:
            props.append((("Pe", u, v), ("or_eq", ("v", u), ("v", v)), ">=", 1, True))
    return items, props, s0


def verify_vc_theorem(use_empty):
    cases = [
        ([], [], -1),
        ([], [], 0),
        ([], [], 1),
        ([0], [], 0),
        ([0], [], 1),
        ([0], [(0, 0)], 0),
        ([0], [(0, 0)], 1),
        ([0, 1, 2], [(0, 1), (1, 2)], 0),
        ([0, 1, 2], [(0, 1), (1, 2)], 1),
        ([0, 1, 2], [(0, 1), (1, 2)], 2),
        ([0, 1, 2], [(0, 1), (1, 2)], 3),
        ([0, 1, 2], [(0, 1), (1, 2), (2, 0)], 1),
        ([0, 1, 2], [(0, 1), (1, 2), (2, 0)], 2),
        ([0, 1, 2, 3], [(0, 1), (1, 2), (2, 3), (3, 0)], 1),
        ([0, 1, 2, 3], [(0, 1), (1, 2), (2, 3), (3, 0)], 2),
        ([0, 1, 2, 3], [(0, 1), (1, 2), (2, 3), (3, 0)], 3),
        ([0, 1, 2, 3], [(0, 1), (1, 2), (2, 3), (3, 0)], 4),
        ([0, 1, 2, 3], [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)], 2),
        ([0, 1, 2, 3], [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)], 3),
        ([0, 1, 2, 3], [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)], 4),
        ([0, 1, 2, 3], [(0, 1), (1, 2), (2, 3), (3, 0), (1, 0)], 1),
        ([0, 1, 2, 3], [(0, 1), (1, 2), (2, 3), (3, 0), (1, 0)], 2),
    ]
    checked_subsets = 0
    for verts, edges, k in cases:
        vc_ok = has_vc_exact(verts, edges, k)

        # IDEAL-POS + Search POS check.
        items, props, _ = reduce_vc(verts, edges, k, use_empty, False)
        check_instance_params(items, props, 1, {"=", ">="}, not use_empty, use_empty, True)
        prefs = [p[4] for p in props]
        ideal = tuple(prefs)
        subs = all_subsets(len(items))
        vecs = []
        for mask in subs:
            checked_subsets += 1
            vecs.append(tuple(eval_prop_on_subset(items, mask, p) for p in props))
        unique_vecs = set(vecs)
        assert (ideal in unique_vecs) == vc_ok
        if vc_ok:
            for idx, v in enumerate(vecs):
                dom_by_other = False
                for u in unique_vecs:
                    if strictly_dominates(u, v, prefs):
                        dom_by_other = True
                        break
                if not dom_by_other:
                    assert v == ideal
                    if 0 <= k <= len(verts):
                        mask = subs[idx]
                        chosen = set()
                        j = 0
                        while j < len(items):
                            if mask[j]:
                                assert items[j][0] == "v"
                                chosen.add(items[j][1])
                            j += 1
                        assert len(chosen) == k
                        for u, w in edges:
                            assert (u in chosen) or (w in chosen)

        # IS-UNDOMINATED check.
        items_u, props_u, s0 = reduce_vc(verts, edges, k, use_empty, True)
        check_instance_params(items_u, props_u, 1, {"=", ">="}, not use_empty, use_empty, True)
        prefs_u = [p[4] for p in props_u]
        v0 = tuple(eval_prop_on_subset(items_u, s0, p) for p in props_u)
        undom = True
        for mask in all_subsets(len(items_u)):
            vm = tuple(eval_prop_on_subset(items_u, mask, p) for p in props_u)
            if strictly_dominates(vm, v0, prefs_u):
                undom = False
                break
        assert undom == (not vc_ok), (verts, edges, k, use_empty, undom, vc_ok)
    return len(cases), checked_subsets


def main():
    nodes = ast_self_audit(__file__)
    print(f"AST_SELF_AUDIT=PASS nodes={nodes}")

    g1, s1, c1 = verify_thm1(False)
    print(f"THM1_OK graphs={g1} checked_subsets={s1} checked_counts={c1}")

    g1a, s1a, c1a = verify_thm1(True)
    print(f"COR1A_OK graphs={g1a} checked_subsets={s1a} checked_counts={c1a}")

    n2, s2 = verify_vc_theorem(False)
    print(f"THM2_OK instances={n2} checked_subsets={s2}")

    n3, s3 = verify_vc_theorem(True)
    print(f"THM3_OK instances={n3} checked_subsets={s3}")

    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
