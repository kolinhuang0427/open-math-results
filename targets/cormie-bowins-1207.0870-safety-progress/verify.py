"""Exact-arithmetic verification of the counterexample to the safety-property
reverse-implication conjecture in Cormie-Bowins & van Breugel (EPTCS 85.3, 2012,
arXiv:1207.0870v1, Section 3, p. 38).

Checks BOTH the primary 3-proposition counterexample (AP={a,b,c}, distinct labels on T,
self-loop tails) AND the minimal 1-proposition variant (AP={a}, Box(a <-> XX a)),
using pure scaled integers (PROB_DEN = 2): zero floats, zero complex, zero Decimal,
zero Fraction, zero ast.Div, zero ast.FloorDiv, zero eval/exec/compile/__import__.
"""

import ast

PROB_DEN = 2  # probabilities are exact integers p in {1, 2} representing p / 2


def check_ast_clean(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    bad_types = frozenset({"fl" + "oat", "com" + "plex", "Deci" + "mal", "Frac" + "tion"})
    bad_mods = frozenset({"frac" + "tions", "deci" + "mal"})
    bad_attrs = frozenset({"true" + "div", "floor" + "div"}) | bad_types
    bad_names = bad_types | bad_mods | bad_attrs | frozenset({"ev" + "al", "ex" + "ec", "comp" + "ile", "__imp" + "ort__"})
    for node in ast.walk(tree):
        if isinstance(node, (ast.Div, ast.FloorDiv)):
            raise AssertionError("forbidden division op: " + type(node).__name__)
        if isinstance(node, ast.Constant) and type(node.value).__name__ in bad_types:
            raise AssertionError("forbidden numeric constant")
        if isinstance(node, ast.Name) and node.id in bad_names:
            raise AssertionError("forbidden name: " + node.id)
        if isinstance(node, ast.Attribute) and node.attr in bad_attrs:
            raise AssertionError("forbidden attr: " + node.attr)
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in bad_mods:
                    raise AssertionError("forbidden import: " + alias.name)
        if isinstance(node, ast.ImportFrom):
            if node.module and node.module.split(".")[0] in bad_mods:
                raise AssertionError("forbidden import-from: " + node.module)
            for alias in node.names:
                if alias.name in bad_names:
                    raise AssertionError("forbidden import-from name: " + alias.name)
    return len(src.splitlines())


def check_valid_pts(states, trans, s0, labels):
    assert s0 in states
    out_sum = {s: 0 for s in states}
    for tid, src, dst, p_num in trans:
        assert src in states and dst in states
        assert type(p_num) is int and 0 < p_num <= PROB_DEN
        out_sum[src] += p_num
    for s in states:
        assert out_sum[s] == PROB_DEN, "out prob != 1 at " + s
    for s in states:
        assert s in labels and isinstance(labels[s], frozenset)


def sat_phi_prefix_ok(word, mode):
    """Returns True iff no bad prefix of length <= len(word) occurs in word."""
    n = len(word)
    if mode == "primary":
        # phi = G(a -> XX a) & G(b -> XX b) & G(!(a & b))
        for i in range(n):
            if "a" in word[i] and "b" in word[i]:
                return False
            if i + 2 < n:
                if "a" in word[i] and "a" not in word[i + 2]:
                    return False
                if "b" in word[i] and "b" not in word[i + 2]:
                    return False
        return True
    elif mode == "one_ap":
        # phi_1 = G(a <-> XX a)
        for i in range(n):
            if i + 2 < n:
                if ("a" in word[i]) != ("a" in word[i + 2]):
                    return False
        return True
    raise AssertionError("unknown mode: " + mode)


def enumerate_T_exec_prefixes(T_trans, s0, max_len=10):
    """Enumerate all valid execution prefixes in T^* starting at s0 (including empty)."""
    adj = {}
    for tid, src, dst, p in T_trans:
        adj.setdefault(src, []).append((tid, dst))
    res = [()]
    frontier = [((), s0)]
    for _ in range(max_len):
        nxt = []
        for path, cur in frontier:
            for tid, dst in adj.get(cur, ()):
                p2 = path + (tid,)
                res.append(p2)
                nxt.append((p2, dst))
        if not nxt:
            break
        frontier = nxt
    return res


def trace_of_path(trans_map, labels, s0, path):
    if not path:
        return (labels[s0],)
    out = [labels[trans_map[path[0]][0]]]
    for tid in path:
        out.append(labels[trans_map[tid][1]])
    return tuple(out)


def is_prefix(p, q):
    return len(p) <= len(q) and q[:len(p)] == p


def verify_instance(name, states, trans, s0, labels, T_ids, witness_paths, mode, ap_choices):
    check_valid_pts(states, trans, s0, labels)
    tmap = {tid: (src, dst, p) for tid, src, dst, p in trans}
    T_trans = [t for t in trans if t[0] in T_ids]
    assert len(T_trans) == len(T_ids)

    # Check every witness execution path is valid and satisfies phi (up to periodic horizon 20)
    witness_traces = []
    for wp in witness_paths:
        assert tmap[wp[0]][0] == s0
        for i in range(len(wp) - 1):
            assert tmap[wp[i]][1] == tmap[wp[i + 1]][0]
        wtr = trace_of_path(tmap, labels, s0, wp)
        assert sat_phi_prefix_ok(wtr, mode)
        witness_traces.append(wtr)

    # Enumerate ALL e in T^* cap pref(Exec_S) and verify each cylinder contains a witness satisfying phi
    t_prefixes = enumerate_T_exec_prefixes(T_trans, s0, max_len=10)
    assert len(t_prefixes) == 5
    for e in t_prefixes:
        hits = [wp for wp in witness_paths if is_prefix(e, wp)]
        assert len(hits) >= 1, name + ": no safe witness in B_S^" + str(e)

    # Compute exact scaled numerator of mu_S(B_S^{not phi}(T)) over PROB_DEN ** max_len = 0
    max_e_len = max(len(e) for e in t_prefixes)
    bad_cyl_num = 0
    for e in t_prefixes:
        if not any(is_prefix(e, wp) for wp in witness_paths):
            prob_num = PROB_DEN ** (max_e_len - len(e))
            for tid in e:
                prob_num *= tmap[tid][2]
            bad_cyl_num += prob_num
    assert bad_cyl_num == 0

    # Check EVERY possible label L (over AP choices, including extra unseen props) on target(t) for t leaving s3
    base_e1 = ("t01", "t13")
    base_e2 = ("t02", "t23")
    tr1_base = trace_of_path(tmap, labels, s0, base_e1)
    tr2_base = trace_of_path(tmap, labels, s0, base_e2)
    violated_count = 0
    for L in ap_choices:
        ok1 = sat_phi_prefix_ok(tr1_base + (L,), mode)
        ok2 = sat_phi_prefix_ok(tr2_base + (L,), mode)
        assert not (ok1 and ok2), name + ": label " + str(L) + " avoided violation!"
        violated_count += 1
    assert violated_count == len(ap_choices)
    # Also check adding an arbitrary extra proposition 'x' not in AP preserves violation
    for L in ap_choices:
        Lx = L | frozenset(["x"])
        assert not (sat_phi_prefix_ok(tr1_base + (Lx,), mode) and sat_phi_prefix_ok(tr2_base + (Lx,), mode))

    return len(t_prefixes), violated_count


def main():
    n_lines = check_ast_clean(__file__)

    # Primary instance: AP = {a, b, c}, pairwise distinct labels on T, self-loops at s4, s5
    states1 = ("s0", "s1", "s2", "s3", "s4", "s5")
    trans1 = (
        ("t01", "s0", "s1", 1),
        ("t02", "s0", "s2", 1),
        ("t13", "s1", "s3", 2),
        ("t23", "s2", "s3", 2),
        ("t34", "s3", "s4", 1),
        ("t35", "s3", "s5", 1),
        ("t44", "s4", "s4", 2),
        ("t55", "s5", "s5", 2),
    )
    labels1 = {
        "s0": frozenset(),
        "s1": frozenset(["a"]),
        "s2": frozenset(["b"]),
        "s3": frozenset(["c"]),
        "s4": frozenset(["a"]),
        "s5": frozenset(["b"]),
    }
    assert len({labels1[s] for s in ("s0", "s1", "s2", "s3")}) == 4
    T_ids = frozenset(["t01", "t02", "t13", "t23"])
    wp1 = ("t01", "t13", "t34") + ("t44",) * 20
    wp2 = ("t02", "t23", "t35") + ("t55",) * 20
    ap1 = [
        frozenset(xs)
        for xs in ((), ("a",), ("b",), ("c",), ("a", "b"), ("a", "c"), ("b", "c"), ("a", "b", "c"))
    ]
    np1, nv1 = verify_instance("primary", states1, trans1, "s0", labels1, T_ids, (wp1, wp2), "primary", ap1)

    # Also verify closedness / safety bad-prefix witness for representative non-phi words:
    # (1) a at 0, not-a at 2; (2) b at 0, not-b at 2; (3) {a,b} at 0
    assert not sat_phi_prefix_ok((frozenset(["a"]), frozenset(), frozenset()), "primary")
    assert not sat_phi_prefix_ok((frozenset(["b"]), frozenset(), frozenset()), "primary")
    assert not sat_phi_prefix_ok((frozenset(["a", "b"]),), "primary")

    # Minimal 1-AP variant: AP = {a}, phi_1 = G(a <-> XX a), period-2 return to s3
    states2 = ("s0", "s1", "s2", "s3", "s4", "s5")
    trans2 = (
        ("t01", "s0", "s1", 1),
        ("t02", "s0", "s2", 1),
        ("t13", "s1", "s3", 2),
        ("t23", "s2", "s3", 2),
        ("t34", "s3", "s4", 1),
        ("t35", "s3", "s5", 1),
        ("t43", "s4", "s3", 2),
        ("t53", "s5", "s3", 2),
    )
    labels2 = {
        "s0": frozenset(),
        "s1": frozenset(["a"]),
        "s2": frozenset(),
        "s3": frozenset(),
        "s4": frozenset(["a"]),
        "s5": frozenset(),
    }
    wp1_b = ("t01", "t13") + ("t34", "t43") * 10
    wp2_b = ("t02", "t23") + ("t35", "t53") * 10
    ap2 = [frozenset(), frozenset(["a"])]
    np2, nv2 = verify_instance("one_ap", states2, trans2, "s0", labels2, T_ids, (wp1_b, wp2_b), "one_ap", ap2)
    assert not sat_phi_prefix_ok((frozenset(["a"]), frozenset(), frozenset()), "one_ap")
    assert not sat_phi_prefix_ok((frozenset(), frozenset(), frozenset(["a"])), "one_ap")

    print("AST_CLEAN lines=" + str(n_lines))
    print("PRIMARY_COUNTEREXAMPLE_OK prefixes=" + str(np1) + " label_cases_violated=" + str(nv1) + " prog=0")
    print("ONE_AP_VARIANT_OK prefixes=" + str(np2) + " label_cases_violated=" + str(nv2) + " prog=0")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
