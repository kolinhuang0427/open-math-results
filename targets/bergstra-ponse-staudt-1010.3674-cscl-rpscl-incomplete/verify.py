"""Pure-integer, zero-float verification for:
- Bergstra-Ponse-Staudt (arXiv:1010.3674v4) Section 4.4 / Section 5 p. 44:
    EqFSCL + Table 4 is incomplete for CSCL;
    EqFSCL + Table 5 is incomplete for RPSCL.
- Wortel (arXiv:1109.2222v1) Section 5.3 p. 33:
    EqFSCL + RP1-RP12 is incomplete for RPSCL.

Self-AST-audited: imports == {'ast', 'sys'}, zero floats, zero bitwise ops, pure int +, -, *.
"""

import ast
import sys

# 6-element benzene ortholattice O_6:
#   0 = T (top), 1 = F (bottom), 2 = a, 3 = b, 4 = ~a, 5 = ~b
#   Chains: 1 < 3 < 2 < 0 and 1 < 4 < 5 < 0
T_EL = 0
F_EL = 1
A_EL = 2
B_EL = 3

NEG = (1, 0, 4, 5, 2, 3)
LAND = (
    (0, 1, 2, 3, 4, 5),
    (1, 1, 1, 1, 1, 1),
    (2, 1, 2, 3, 1, 1),
    (3, 1, 3, 3, 1, 1),
    (4, 1, 1, 1, 4, 4),
    (5, 1, 1, 1, 4, 5),
)


def o_neg(x):
    return NEG[x]


def o_land(x, y):
    return LAND[x][y]


def o_lor(x, y):
    return NEG[LAND[NEG[x]][NEG[y]]]


def check_o6_ortholattice_and_order():
    dom = (0, 1, 2, 3, 4, 5)
    # Check partial order x <= y iff x land y == x matches chains 1 < 3 < 2 < 0 and 1 < 4 < 5 < 0
    expected_le = set()
    for x in dom:
        expected_le.add((x, x))
        expected_le.add((1, x))
        expected_le.add((x, 0))
    for p in ((3, 2), (4, 5)):
        expected_le.add(p)
    actual_le = set()
    for x in dom:
        for y in dom:
            if o_land(x, y) == x:
                actual_le.add((x, y))
    assert actual_le == expected_le, (actual_le, expected_le)

    # Check glb / lub match LAND / o_lor
    for x in dom:
        for y in dom:
            lbs = [z for z in dom if (z, x) in actual_le and (z, y) in actual_le]
            ubs = [z for z in dom if (x, z) in actual_le and (y, z) in actual_le]
            glbs = [z for z in lbs if all((w, z) in actual_le for w in lbs)]
            lubs = [z for z in ubs if all((z, w) in actual_le for w in ubs)]
            assert glbs == [o_land(x, y)]
            assert lubs == [o_lor(x, y)]

    # Check involution, order-reversal, complementation, commutativity, idempotence, absorption
    for x in dom:
        assert o_neg(o_neg(x)) == x
        assert o_land(x, x) == x
        assert o_lor(x, x) == x
        assert o_land(x, o_neg(x)) == F_EL
        assert o_lor(x, o_neg(x)) == T_EL
        assert o_land(x, F_EL) == F_EL
        assert o_lor(x, T_EL) == T_EL
        for y in dom:
            assert o_land(x, y) == o_land(y, x)
            assert o_lor(x, y) == o_lor(y, x)
            assert o_land(x, o_lor(x, y)) == x
            assert o_lor(x, o_land(x, y)) == x
            if (x, y) in actual_le:
                assert (o_neg(y), o_neg(x)) in actual_le
            for z in dom:
                assert o_land(o_land(x, y), z) == o_land(x, o_land(y, z))
                assert o_lor(o_lor(x, y), z) == o_lor(x, o_lor(y, z))
    return len(actual_le)


def check_eqfscl():
    dom = (0, 1, 2, 3, 4, 5)
    # SCL1
    assert F_EL == o_neg(T_EL)
    checked = 1
    for x in dom:
        # SCL3
        assert o_neg(o_neg(x)) == x
        # SCL4, SCL5, SCL6, SCL8
        assert o_land(T_EL, x) == x
        assert o_land(x, T_EL) == x
        assert o_land(F_EL, x) == F_EL
        assert o_land(x, F_EL) == o_land(o_neg(x), F_EL)
        checked = checked + 5
        for y in dom:
            # SCL2
            assert o_lor(x, y) == o_neg(o_land(o_neg(x), o_neg(y)))
            # SCL9
            assert o_lor(o_land(x, F_EL), y) == o_land(o_lor(x, T_EL), y)
            checked = checked + 2
            for z in dom:
                # SCL7
                assert o_land(o_land(x, y), z) == o_land(x, o_land(y, z))
                # SCL10
                assert o_lor(o_land(x, y), o_land(z, F_EL)) == o_land(
                    o_lor(x, o_land(z, F_EL)),
                    o_lor(y, o_land(z, F_EL)),
                )
                # SCL8+10 (p. 14)
                assert o_lor(o_land(x, y), o_land(z, F_EL)) == o_land(
                    o_lor(x, o_land(z, F_EL)),
                    o_lor(y, o_land(o_neg(z), F_EL)),
                )
                # Lemma 1 (p. 14)
                assert o_land(o_lor(x, y), o_land(z, F_EL)) == o_land(
                    o_lor(o_neg(x), o_land(z, F_EL)),
                    o_land(y, o_land(z, F_EL)),
                )
                checked = checked + 4
    return checked


def check_table4_table5_rp1_12():
    dom = (0, 1, 2, 3, 4, 5)
    t4_cnt = 0
    t5_cnt = 0
    rp_cnt = 0
    for c in dom:
        nc = o_neg(c)
        # Table 4 (62), (63)
        assert o_lor(c, nc) == o_lor(c, T_EL)
        assert o_land(c, nc) == o_land(c, F_EL)
        t4_cnt = t4_cnt + 2
        for x in dom:
            # Table 4 (60), (61)
            assert o_land(c, o_lor(c, x)) == c
            assert o_lor(c, o_land(c, x)) == c
            t4_cnt = t4_cnt + 2
            # Table 5 (64)-(69)
            assert o_land(c, o_lor(c, x)) == o_land(c, c)
            assert o_lor(c, o_land(c, x)) == o_lor(c, c)
            assert o_land(o_lor(c, nc), x) == o_lor(o_land(nc, c), x)
            assert o_land(o_lor(nc, c), x) == o_lor(o_land(c, nc), x)
            assert o_land(o_land(c, nc), x) == o_land(c, nc)
            assert o_land(o_land(nc, c), x) == o_land(nc, c)
            t5_cnt = t5_cnt + 6
            # RP3-RP6
            assert o_land(o_lor(c, nc), x) == o_lor(o_land(nc, c), x)
            assert o_land(o_lor(nc, c), x) == o_lor(o_land(c, nc), x)
            assert o_land(o_land(c, nc), x) == o_land(c, nc)
            assert o_land(o_land(nc, c), x) == o_land(nc, c)
            rp_cnt = rp_cnt + 4
            for y in dom:
                # Table 5 (70)-(71)
                cn = o_land(c, nc)
                ncc = o_land(nc, c)
                assert o_lor(o_land(x, y), cn) == o_land(o_lor(x, cn), o_lor(y, cn))
                assert o_lor(o_land(x, y), ncc) == o_land(o_lor(x, ncc), o_lor(y, ncc))
                t5_cnt = t5_cnt + 2
                # RP1, RP2
                assert o_land(c, o_lor(c, x)) == o_land(c, o_lor(c, y))
                assert o_lor(c, o_land(c, x)) == o_lor(c, o_land(c, y))
                # RP7, RP8
                assert o_land(o_lor(x, y), cn) == o_land(o_lor(o_neg(x), cn), o_land(y, cn))
                assert o_land(o_lor(x, y), ncc) == o_land(o_lor(o_neg(x), ncc), o_land(y, ncc))
                # RP9, RP10
                cor = o_lor(c, nc)
                ncor = o_lor(nc, c)
                assert o_land(o_lor(x, y), cor) == o_lor(o_land(x, cor), o_land(y, cor))
                assert o_land(o_lor(x, y), ncor) == o_lor(o_land(x, ncor), o_land(y, ncor))
                # RP11, RP12
                assert o_land(o_lor(cn, x), y) == o_lor(cn, o_land(x, y))
                assert o_land(o_lor(ncc, x), y) == o_lor(ncc, o_land(x, y))
                rp_cnt = rp_cnt + 8
    return (t4_cnt, t5_cnt, rp_cnt)


def check_counterexamples_in_o6():
    # a = 2, b = 3
    lhs = o_land(A_EL, o_lor(o_neg(A_EL), B_EL))
    rhs_cscl = o_land(A_EL, B_EL)
    rhs_rpscl = o_land(o_land(A_EL, A_EL), B_EL)
    assert lhs == 2
    assert rhs_cscl == 3
    assert rhs_rpscl == 3
    assert lhs != rhs_cscl
    assert lhs != rhs_rpscl
    # Confirm non-atom elements aren't needed: generated from {T, a, b}
    gen = {T_EL, A_EL, B_EL}
    changed = True
    while changed:
        changed = False
        cur = list(gen)
        for x in cur:
            nx = o_neg(x)
            if nx not in gen:
                gen.add(nx)
                changed = True
            for y in cur:
                xy = o_land(x, y)
                if xy not in gen:
                    gen.add(xy)
                    changed = True
    assert gen == {0, 1, 2, 3, 4, 5}
    return (lhs, rhs_cscl, rhs_rpscl)


# Evaluation trees (se) and cr/rp normalizers to verify Lemma 1 step by step
TT = 'T'
FF = 'F'


def se_replace(tree, t_tree, f_tree):
    if tree == TT:
        return t_tree
    if tree == FF:
        return f_tree
    a, left, right = tree
    return (a, se_replace(left, t_tree, f_tree), se_replace(right, t_tree, f_tree))


def se_cond(x, y, z):
    return se_replace(y, x, z)


def se_neg(x):
    return se_cond(FF, x, TT)


def se_land(x, y):
    return se_cond(y, x, FF)


def se_lor(x, y):
    return se_neg(se_land(se_neg(x), se_neg(y)))


def se_atom(name):
    return (name, TT, FF)


def cr_norm(tree, last=None):
    # Contractive normalization (CPcr1, CPcr2): while child has same root as parent, contract
    if tree == TT or tree == FF:
        return tree
    a, left, right = tree
    while left != TT and left != FF and left[0] == a:
        left = left[1]
    while right != TT and right != FF and right[0] == a:
        right = right[2]
    return (a, cr_norm(left, (a, TT)), cr_norm(right, (a, FF)))


def rp_norm(tree):
    # Repetition-proof normalization (CPrp1, CPrp2):
    # (x <| a |> y) <| a |> z -> (x <| a |> x) <| a |> z
    # x <| a |> (y <| a |> z) -> x <| a |> (z <| a |> z)
    if tree == TT or tree == FF:
        return tree
    a, left, right = tree
    left = rp_norm(left)
    right = rp_norm(right)
    if left != TT and left != FF and left[0] == a:
        left = (a, left[1], left[1])
    if right != TT and right != FF and right[0] == a:
        right = (a, right[2], right[2])
    return (a, left, right)


def check_lemma1_derivations():
    a = se_atom('a')
    b = se_atom('b')
    # Check x lor y == T <| x |> y on a, b
    assert se_lor(a, b) == se_cond(TT, a, b)
    # Check exact intermediate steps of Lemma 1
    lhs = se_land(a, se_lor(se_neg(a), b))
    s1 = se_cond(se_cond(TT, se_cond(FF, a, TT), b), a, FF)
    s2 = se_cond(se_cond(se_cond(TT, FF, b), a, se_cond(TT, TT, b)), a, FF)
    s3 = se_cond(se_cond(b, a, TT), a, FF)
    assert lhs == s1 == s2 == s3

    # CSCL: (b <| a |> T) <| a |> F =_cr b <| a |> F = a land b
    rhs_cscl = se_land(a, b)
    assert rhs_cscl == se_cond(b, a, FF)
    assert lhs != rhs_cscl  # distinct in FSCL
    assert cr_norm(lhs) == cr_norm(rhs_cscl)

    # RPSCL: (b <| a |> T) <| a |> F =_rp (b <| a |> b) <| a |> F =_rp (b <| a |> F) <| a |> F = (a land a) land b
    mid_rp = se_cond(se_cond(b, a, b), a, FF)
    rhs_rpscl = se_land(se_land(a, a), b)
    r1 = se_cond(b, se_cond(a, a, FF), FF)
    r2 = se_cond(se_cond(b, a, FF), a, se_cond(b, FF, FF))
    r3 = se_cond(se_cond(b, a, FF), a, FF)
    assert rhs_rpscl == r1 == r2 == r3
    assert lhs != rhs_rpscl  # distinct in FSCL
    assert rp_norm(lhs) == rp_norm(mid_rp) == rp_norm(rhs_rpscl)
    assert cr_norm(rhs_rpscl) == cr_norm(rhs_cscl)
    return (lhs, rhs_cscl, rhs_rpscl)


def ast_audit_self():
    with open(sys.argv[0], 'r', encoding='utf-8') as fh:
        src = fh.read()
    tree = ast.parse(src, filename=sys.argv[0])
    imports = set()
    forbidden_ops = (
        ast.Div, ast.FloorDiv, ast.Mod, ast.Pow,
        ast.LShift, ast.RShift, ast.BitOr, ast.BitXor, ast.BitAnd, ast.Invert,
    )
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            if node.module is not None:
                imports.add(node.module)
        elif isinstance(node, ast.Constant):
            assert not isinstance(node.value, float), 'float literal forbidden'
            assert not isinstance(node.value, complex), 'complex literal forbidden'
        elif isinstance(node, ast.BinOp):
            assert not isinstance(node.op, forbidden_ops), 'forbidden op: ' + repr(node.op)
        elif isinstance(node, ast.UnaryOp):
            assert not isinstance(node.op, ast.Invert), 'forbidden unary op'
    assert imports == {'ast', 'sys'}, 'unexpected imports: ' + repr(imports)


def main():
    ast_audit_self()
    le_sz = check_o6_ortholattice_and_order()
    eqfscl_cnt = check_eqfscl()
    t4_t5_rp = check_table4_table5_rp1_12()
    vals = check_counterexamples_in_o6()
    check_lemma1_derivations()
    print('O6_LE_SIZE=' + repr(le_sz))
    print('EQFSCL_CHECKS=' + repr(eqfscl_cnt))
    print('TABLE4_TABLE5_RP1_12_CHECKS=' + repr(t4_t5_rp))
    print('O6_EVALS=' + repr(vals))
    print('ALL_CHECKS_PASSED')


if __name__ == '__main__':
    main()
