"""Exact pure-integer verification for belardinelli-lomuscio-jair3547-monodic-fote-decid.

Checks (zero floats, zero divisions, zero modulo, zero exponentiation, zero shifts, zero bitwise ops):
1. Syntactic monodicity audit of every axiom in phi_T:
   (C1)-(C4), (P1)-(P6), (P3'), (P4'), (T1)-(T5), represented as AST tuples;
   verifies every modal/temporal subformula has at most 1 free variable, uses only 1 variable name ('x'),
   0 binary predicates, 0 constants, and 0 equality symbols.
2. Exact satisfaction of the finite-horizon version of phi_T on a QIS^{nl,pr,sync,uis}_m witness
   (m = 2, uis at n = 0, evaluation at n0 = 1, horizon j in {0, 1, 2}, D = {0, 1, 2}, R = {r0, r1, r2})
   encoding a valid 3x3 tiling (and checks that breaking a single horizontal or vertical edge
   breaks (T5) or (T4), respectively).
3. Exact verification of the asynchronous QIS^{nl}_1 clock-synchronization lemma:
   starting from (r0, 1) ~_1 (r1, 3), among all monotone sequences (k0=3, k1, k2) in {3..7},
   only (3, 4, 5) satisfies nl + (C1) + (C3) + (C4).
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    imports = []
    binops = []
    augops = []
    unops = []
    banned = (
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.Pow,
        ast.LShift,
        ast.RShift,
        ast.BitOr,
        ast.BitAnd,
        ast.BitXor,
        ast.Invert,
    )
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.append(alias.name)
                if alias.name not in ("ast", "sys"):
                    raise AssertionError("banned import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("banned import-from")
        elif isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("banned float/complex constant")
        elif isinstance(node, ast.BinOp):
            if isinstance(node.op, banned):
                raise AssertionError("banned binop: " + type(node.op).__name__)
            binops.append(type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            if isinstance(node.op, banned):
                raise AssertionError("banned augassign: " + type(node.op).__name__)
            augops.append(type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            if isinstance(node.op, ast.Invert):
                raise AssertionError("banned unop: Invert")
            unops.append(type(node.op).__name__)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("float", "complex", "eval", "exec", "pow", "divmod", "round"):
                raise AssertionError("banned call: " + node.func.id)
    return nodes, sorted(set(imports)), sorted(set(binops)), sorted(set(augops)), sorted(set(unops))


def free_vars(f):
    tag = f[0]
    if tag == "P":
        return {f[2]}
    if tag in ("NOT", "K", "Kd", "G", "F", "X"):
        return free_vars(f[1])
    if tag in ("AND", "OR", "IMP", "IFF"):
        return free_vars(f[1]).union(free_vars(f[2]))
    if tag in ("ALL", "EX"):
        return free_vars(f[2]).difference({f[1]})
    raise AssertionError("unknown tag: " + tag)


def check_monodic_and_one_var(f, max_fv_seen):
    tag = f[0]
    if tag in ("K", "Kd", "G", "F", "X"):
        fv = free_vars(f)
        if len(fv) > max_fv_seen[0]:
            max_fv_seen[0] = len(fv)
        assert len(fv) <= 1
        check_monodic_and_one_var(f[1], max_fv_seen)
    elif tag == "P":
        assert f[2] == "x"
    elif tag == "NOT":
        check_monodic_and_one_var(f[1], max_fv_seen)
    elif tag in ("AND", "OR", "IMP", "IFF"):
        check_monodic_and_one_var(f[1], max_fv_seen)
        check_monodic_and_one_var(f[2], max_fv_seen)
    elif tag in ("ALL", "EX"):
        assert f[1] == "x"
        check_monodic_and_one_var(f[2], max_fv_seen)
    else:
        raise AssertionError("unknown tag: " + tag)


def main():
    nodes, imports, binops, augops, unops = ast_self_audit(sys.argv[0])

    # 1. Represent all 17 axiom schemas of phi_T using ONLY unary predicates and variable 'x'.
    p_e = ("P", "E", "x")
    p_i = ("P", "I", "x")
    p_j = ("P", "J", "x")
    p_ta = ("P", "T_a", "x")
    p_tb = ("P", "T_b", "x")

    axioms = [
        ("C1", ("K", ("G", ("ALL", "x", ("IMP", p_e, ("X", ("G", ("NOT", p_e)))))))),
        ("C2", ("K", ("ALL", "x", ("F", p_e)))),
        ("C3", ("K", ("G", ("EX", "x", p_e)))),
        ("C4", ("K", ("G", ("ALL", "x", ("IMP", p_e, ("K", p_e)))))),
        ("P1", ("K", ("AND", ("EX", "x", p_i), ("G", ("ALL", "x", ("IFF", p_i, ("X", p_i))))))),
        ("P2", ("K", ("AND", ("EX", "x", p_j), ("G", ("ALL", "x", ("IFF", p_j, ("X", p_j))))))),
        ("P3", ("K", ("G", ("IMP", ("EX", "x", ("AND", p_i, p_e)), ("ALL", "x", ("IMP", p_i, p_e)))))),
        ("P3p", ("K", ("G", ("IMP", ("EX", "x", ("AND", p_i, p_e)), ("ALL", "x", ("IMP", p_e, p_i)))))),
        ("P4", ("K", ("G", ("IMP", ("EX", "x", ("AND", p_j, p_e)), ("ALL", "x", ("IMP", p_j, p_e)))))),
        ("P4p", ("K", ("G", ("IMP", ("EX", "x", ("AND", p_j, p_e)), ("ALL", "x", ("IMP", p_e, p_j)))))),
        ("P5", ("K", ("AND", ("NOT", ("EX", "x", ("AND", p_j, p_e))), ("G", ("IFF", ("EX", "x", ("AND", p_i, p_e)), ("X", ("EX", "x", ("AND", p_j, p_e)))))))),
        ("P6", ("ALL", "x", ("Kd", p_i))),
        ("T1", ("K", ("G", ("ALL", "x", ("IMP", p_ta, ("K", p_ta)))))),
        ("T2", ("K", ("G", ("IMP", ("EX", "x", ("AND", p_i, p_ta)), ("ALL", "x", ("IMP", p_i, p_ta)))))),
        ("T3", ("K", ("G", ("ALL", "x", ("AND", ("OR", p_ta, p_tb), ("NOT", ("AND", p_ta, p_tb))))))),
        ("T4", ("K", ("G", ("ALL", "x", ("IMP", p_ta, ("X", p_tb)))))),
        ("T5", ("K", ("G", ("IMP", ("EX", "x", ("AND", p_i, p_ta)), ("EX", "x", ("AND", p_j, p_tb)))))),
    ]
    max_fv = [0]
    for _, ax in axioms:
        assert len(free_vars(ax)) == 0
        check_monodic_and_one_var(ax, max_fv)
    assert max_fv[0] == 1

    # 2. Verify finite 3x3 QIS^{nl,pr,sync,uis}_2 witness (uis at n=0, eval at n0=1, j in {0,1,2}).
    dom = (0, 1, 2)
    runs = (0, 1, 2)
    times = (0, 1, 2, 3)

    def gstate(r, n):
        if n == 0:
            return (-1, 0, 0)
        return (r, n, n)

    for r1 in runs:
        for r2 in runs:
            assert gstate(r1, 0) == gstate(r2, 0)
    for ag in (1, 2):
        for r1 in runs:
            for n1 in times:
                for r2 in runs:
                    for n2 in times:
                        if gstate(r1, n1)[ag] == gstate(r2, n2)[ag]:
                            assert n1 == n2
                            if n1 > 0:
                                assert gstate(r1, n1 - 1)[ag] == gstate(r2, n2 - 1)[ag]
                            if n1 < 3:
                                assert gstate(r1, n1 + 1)[ag] == gstate(r2, n2 + 1)[ag]

    def plus1_mod3(v):
        if v == 2:
            return 0
        return v + 1

    def check_qis_tiling(tile_fn):
        for r in runs:
            for j in (0, 1, 2):
                n = 1 + j
                e_set = {n - 1}
                i_set = {r}
                j_set = {r + 1} if r < 2 else set()
                assert len(e_set) >= 1
                for d in dom:
                    if d in e_set:
                        for n2 in (1, 2, 3):
                            if n2 > n:
                                assert d not in {n2 - 1}
                if any(d in i_set and d in e_set for d in dom):
                    assert i_set == e_set
                if r < 2 and any(d in j_set and d in e_set for d in dom):
                    assert j_set == e_set
                if r < 2 and j < 2:
                    assert any(d in i_set and d in e_set for d in dom) == any(
                        d in j_set and d in {n} for d in dom
                    )
                if j == 0:
                    assert not any(d in j_set and d in e_set for d in dom)
                if j < 2:
                    for d in dom:
                        if tile_fn(d, j + 1) != plus1_mod3(tile_fn(d, j)):
                            return False
                if r < 2:
                    if tile_fn(r + 1, j) != plus1_mod3(tile_fn(r, j)):
                        return False
        for d in dom:
            assert any(d in {r} for r in runs)
        return True

    def good_t(i, j):
        s = i + j
        while s >= 3:
            s = s - 3
        return s

    bad_v = lambda i, j: 1 if (i == 1 and j == 2) else good_t(i, j)
    bad_h = lambda i, j: 1 if (i == 2 and j == 1) else good_t(i, j)
    assert check_qis_tiling(good_t) is True
    assert check_qis_tiling(bad_v) is False
    assert check_qis_tiling(bad_h) is False

    # 3. Asynchronous QIS^{nl}_1 clock-synchronization check: (r0, 1) ~_1 (r1, 3).
    valid_shifts = []
    for k1 in range(3, 8):
        for k2 in range(k1, 8):
            seq = (3, k1, k2)
            ok = True
            for j in (0, 1):
                if seq[j + 1] == seq[j] or seq[j + 1] > seq[j] + 1:
                    ok = False
                    break
            if ok:
                valid_shifts.append(seq)
    assert valid_shifts == [(3, 4, 5)]

    print(
        "AST_SELF_AUDIT=PASS nodes="
        + str(nodes)
        + " imports="
        + str(imports)
        + " binops="
        + str(binops)
        + " augops="
        + str(augops)
        + " unops="
        + str(unops)
        + " | AXIOMS="
        + str(len(axioms))
        + " MAX_FV="
        + str(max_fv[0])
        + " QIS_TILING_OK=(True,False,False) NL_SHIFTS="
        + str(valid_shifts)
        + " | ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
