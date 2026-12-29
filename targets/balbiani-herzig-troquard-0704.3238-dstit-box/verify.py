"""Pure-stdlib, division-free, zero-float verifier for PROOF.md.

Disproves the redundancy/definability of historic necessity (Box) in multi-agent
deliberative STIT (Balbiani, Herzig, and Troquard, arXiv:0704.3238v1, Conclusion):
for every nonempty agent set AGT (checked for n = 1, 2, 3, 4), the BT+AC models
M_1 and M_2 agree on all Box-free L_DSTIT formulas at w_0/h_0 while disagreeing
on Box p and on [i cstit] p for every i in AGT.
"""

import ast
import sys


def ast_self_audit(path):
    """Forbid floats, div, floordiv, mod, pow, shifts, bitwise ops, non-stdlib imports."""
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    allowed_imports = frozenset(("ast", "sys"))
    forbidden_ops = (
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.Pow,
        ast.LShift,
        ast.RShift,
        ast.BitOr,
        ast.BitXor,
        ast.BitAnd,
        ast.Invert,
    )
    node_count = 0
    for node in ast.walk(tree):
        node_count = node_count + 1
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("forbidden numeric constant: " + repr(node.value))
        if isinstance(node, forbidden_ops):
            raise AssertionError("forbidden operator: " + type(node).__name__)
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise AssertionError("forbidden import: " + alias.name)
        if isinstance(node, ast.ImportFrom):
            raise AssertionError("forbidden from-import: " + repr(node.module))
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("float", "complex", "pow", "divmod", "eval", "exec"):
                raise AssertionError("forbidden call: " + node.func.id)
    return node_count


def all_bit_tuples(n):
    """Generate all tuples in {0, 1}^n without bitops."""
    res = [()]
    t = 0
    while t < n:
        nxt = []
        for tup in res:
            nxt.append(tup + (0,))
            nxt.append(tup + (1,))
        res = nxt
        t = t + 1
    return res


def all_subsets(items):
    """Generate all subsets of items as frozensets."""
    subs = [frozenset()]
    for x in items:
        extra = []
        for s in subs:
            extra.append(s.union((x,)))
        subs = subs + extra
    return subs


def build_frame(n):
    """Build root-moment slice of BT+AC frame F_n for n >= 1 agents."""
    if n == 1:
        histories = ((0,), (1,))
        choices = {0: (frozenset(histories),)}
        return histories, choices
    histories = tuple(all_bit_tuples(n))
    choices = {}
    i = 0
    while i < n:
        c0 = frozenset(h for h in histories if h[i] == 0)
        c1 = frozenset(h for h in histories if h[i] == 1)
        choices[i] = (c0, c1)
        i = i + 1
    return histories, choices


def check_frame_axioms(n, histories, choices):
    """Verify partition, nonemptiness, non-triviality (n>=2), and superadditivity."""
    hset = frozenset(histories)
    assert len(hset) == len(histories) and len(hset) >= 1
    assert len(choices) == n
    i = 0
    while i < n:
        part = choices[i]
        assert len(part) >= 1
        if n >= 2:
            assert len(part) == 2
        covered = frozenset()
        for cell in part:
            assert len(cell) >= 1
            assert cell.issubset(hset)
            assert len(covered.intersection(cell)) == 0
            covered = covered.union(cell)
        assert covered == hset
        i = i + 1
    # Exhaustive superadditivity over all strategy profiles
    profiles = [()]
    i = 0
    while i < n:
        nxt = []
        for prof in profiles:
            idx = 0
            while idx < len(choices[i]):
                nxt.append(prof + (choices[i][idx],))
                idx = idx + 1
        profiles = nxt
        i = i + 1
    for prof in profiles:
        inter = hset
        for cell in prof:
            inter = inter.intersection(cell)
        assert len(inter) >= 1


def choice_cell(choices, agent, h):
    for cell in choices[agent]:
        if h in cell:
            return cell
    raise AssertionError("history missing from partition")


def op_box(hset, s):
    return hset if s == hset else frozenset()


def op_diamond(hset, s):
    return hset if len(s) >= 1 else frozenset()


def op_cstit(hset, choices, agent, s):
    return frozenset(h for h in hset if choice_cell(choices, agent, h).issubset(s))


def op_pos_cstit(hset, choices, agent, s):
    return frozenset(
        h for h in hset if len(choice_cell(choices, agent, h).intersection(s)) >= 1
    )


def op_dstit(hset, choices, agent, s):
    c = op_cstit(hset, choices, agent, s)
    nb = hset.difference(op_box(hset, s))
    return c.intersection(nb)


def check_reference_axioms_n2():
    """Sanity-check exact 0704.3238v1 axioms on F_2 over all 16 subsets of H_2."""
    histories, choices = build_frame(2)
    hset = frozenset(histories)
    subs = all_subsets(histories)
    assert len(subs) == 16

    # Non-vacuity: dstit_0 is nonempty on some subset (e.g. {(0,0),(0,1)})
    c00 = frozenset(((0, 0), (0, 1)))
    assert op_dstit(hset, choices, 0, c00) == c00

    for s in subs:
        # S5(Box)
        bs = op_box(hset, s)
        assert bs.issubset(s)  # T
        assert bs.issubset(op_box(hset, bs))  # 4
        ds = op_diamond(hset, s)
        assert ds.issubset(op_box(hset, ds))  # 5
        # Def(Box): Box s == [1][0] s
        assert bs == op_cstit(hset, choices, 1, op_cstit(hset, choices, 0, s))
        # dstit_i s == cstit_i s \ Box s
        for i in (0, 1):
            ci = op_cstit(hset, choices, i, s)
            assert ci.issubset(s)
            assert ci.issubset(op_cstit(hset, choices, i, ci))
            pi = op_pos_cstit(hset, choices, i, s)
            assert pi.issubset(op_cstit(hset, choices, i, pi))
            assert bs.issubset(ci)  # InclBox
            di = op_dstit(hset, choices, i, s)
            assert di == ci.difference(bs)
            # dstit_i dstit_j s == empty for i != j
            other = 1 - i
            assert op_dstit(hset, choices, other, di) == frozenset()
        # (AAIA_1): Diamond s <= pos_cstit_1 pos_cstit_0 s
        rhs_aaia = op_pos_cstit(hset, choices, 1, op_pos_cstit(hset, choices, 0, s))
        assert ds.issubset(rhs_aaia)
        # (GPerm_1): pos_cstit_0 pos_cstit_1 s <= pos_cstit_1 pos_cstit_0 s
        lhs_gp = op_pos_cstit(hset, choices, 0, op_pos_cstit(hset, choices, 1, s))
        assert lhs_gp.issubset(rhs_aaia)

    # (AIA_1): Diamond cstit_0 s0 & Diamond cstit_1 s1 <= Diamond (cstit_0 s0 & cstit_1 s1)
    for s0 in subs:
        c0 = op_cstit(hset, choices, 0, s0)
        d0 = op_diamond(hset, c0)
        for s1 in subs:
            c1 = op_cstit(hset, choices, 1, s1)
            d1 = op_diamond(hset, c1)
            assert d0.intersection(d1).issubset(op_diamond(hset, c0.intersection(c1)))


def partition_e1_e0(n, histories):
    if n == 1:
        return frozenset(((0,),)), frozenset(((1,),))
    e1 = frozenset(h for h in histories if h[0] == h[1])
    e0 = frozenset(h for h in histories if h[0] != h[1])
    return e1, e0


def check_closure_and_models(n):
    histories, choices = build_frame(n)
    check_frame_axioms(n, histories, choices)
    hset = frozenset(histories)
    e1, e0 = partition_e1_e0(n, histories)
    assert len(e1) >= 1 and len(e0) >= 1
    assert len(e1.intersection(e0)) == 0
    assert e1.union(e0) == hset
    h0 = tuple(0 for _ in range(n))
    assert h0 in e1

    # Closure of {empty, E0, E1, H} under neg, and, dstit_i
    inv = (frozenset(), e0, e1, hset)
    inv_set = frozenset(inv)
    for s in inv:
        assert hset.difference(s) in inv_set
        for t in inv:
            assert s.intersection(t) in inv_set
        i = 0
        while i < n:
            assert op_dstit(hset, choices, i, s) == frozenset()
            i = i + 1

    # Box p and [i cstit] p separate M_1 (V_1(p)=E1) and M_2 (V_2(p)=H) at h0
    assert h0 not in op_box(hset, e1)
    assert h0 in op_box(hset, hset)
    i = 0
    while i < n:
        assert h0 not in op_cstit(hset, choices, i, e1)
        assert h0 in op_cstit(hset, choices, i, hset)
        i = i + 1

    # S5-modality remark for Box' induced by partition {E1, E0}
    if n == 2:
        for s in inv:
            box_p = frozenset(
                h for h in hset if (e1 if h in e1 else e0).issubset(s)
            )
            for i in (0, 1):
                dp = op_cstit(hset, choices, i, s).intersection(hset.difference(box_p))
                assert dp == frozenset()
        box_p_e1 = frozenset(
            h for h in hset if (e1 if h in e1 else e0).issubset(e1)
        )
        assert h0 in box_p_e1 and h0 not in op_box(hset, e1)


def eval_formula_set(hset, choices, vp, f):
    tag = f[0]
    if tag == "p":
        return vp
    if tag == "q":
        return frozenset()
    if tag == "not":
        return hset.difference(eval_formula_set(hset, choices, vp, f[1]))
    if tag == "and":
        return eval_formula_set(hset, choices, vp, f[1]).intersection(
            eval_formula_set(hset, choices, vp, f[2])
        )
    if tag == "dstit":
        return op_dstit(hset, choices, f[1], eval_formula_set(hset, choices, vp, f[2]))
    raise AssertionError("unknown formula tag: " + repr(tag))


def eval_val(f):
    tag = f[0]
    if tag == "p":
        return 1
    if tag == "q":
        return 0
    if tag == "not":
        return 1 - eval_val(f[1])
    if tag == "and":
        a = eval_val(f[1])
        b = eval_val(f[2])
        return a if a <= b else b
    if tag == "dstit":
        return 0
    raise AssertionError("unknown formula tag: " + repr(tag))


def check_formulas(n, atoms, max_depth):
    """Exhaustively check all Box-free formulas up to max_depth."""
    histories, choices = build_frame(n)
    hset = frozenset(histories)
    e1, e0 = partition_e1_e0(n, histories)
    h0 = tuple(0 for _ in range(n))
    layers = [[(a,) for a in atoms]]
    checked = 0
    d = 0
    while d <= max_depth:
        for f in layers[d]:
            checked = checked + 1
            s1 = eval_formula_set(hset, choices, e1, f)
            s2 = eval_formula_set(hset, choices, hset, f)
            v = eval_val(f)
            assert s1 in (frozenset(), e0, e1, hset)
            if v == 1:
                assert s1 in (e1, hset)
                assert s2 == hset
                assert h0 in s1 and h0 in s2
            else:
                assert s1 in (frozenset(), e0)
                assert s2 == frozenset()
                assert h0 not in s1 and h0 not in s2
        if d < max_depth:
            prev = []
            k = 0
            while k <= d:
                prev = prev + layers[k]
                k = k + 1
            nxt = []
            for f in layers[d]:
                nxt.append(("not", f))
                i = 0
                while i < n:
                    nxt.append(("dstit", i, f))
                    i = i + 1
            for f in layers[d]:
                for g in prev:
                    nxt.append(("and", f, g))
            for f in prev:
                if f not in layers[d]:
                    for g in layers[d]:
                        nxt.append(("and", f, g))
            layers.append(nxt)
        d = d + 1
    return checked


def main():
    ast_nodes = ast_self_audit(__file__)
    check_reference_axioms_n2()
    for n in (1, 2, 3, 4):
        check_closure_and_models(n)
    c_n2_pq = check_formulas(2, ("p", "q"), 2)
    c_n3_pq = check_formulas(3, ("p", "q"), 2)
    c_n2_p3 = check_formulas(2, ("p",), 3)
    print(
        "ALL_CHECKS_PASSED"
        + " AST_NODES="
        + str(ast_nodes)
        + " AGENTS_TESTED=1,2,3,4"
        + " FORMULAS_N2_PQ="
        + str(c_n2_pq)
        + " FORMULAS_N3_PQ="
        + str(c_n3_pq)
        + " FORMULAS_N2_P3="
        + str(c_n2_p3)
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
