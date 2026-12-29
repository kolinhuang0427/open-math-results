"""Pure-integer verification script for the disproof of
Gao & Culberson (2007, JAIR 28:517-557, doi:10.1613/jair.2155,
arXiv:1110.2204v1, Zbl 1182.68239) §3.4 (p. 529).

Verifies:
1. H_5 = {(0,1),(0,2),(1,2),(2,0),(2,1)} has |H_5|=5, zero self-loops, is smooth,
   is a core (all 27 endomorphisms checked), and has no 2-WNU polymorphism.
2. Lemma 1: ALL 16/16 orientations of a 4-edge path map surjectively onto {0,1,2}^2;
   explicit L=2 cycle check ((0,2),(2,0) in H_5 and all 4 two-edge orientations);
   ALL 8/8 orientations of a 3-cycle, 16/16 of a 4-cycle, 32/32 of a 5-cycle,
   and 64/64 of a 6-cycle admit homomorphisms into H_5.
3. H_4 = K_3 \\ {(1,2),(2,0)} = {(0,1),(0,2),(1,0),(2,1)} caveat check:
   irreflexive and smooth, yet all 16/16 orientations of a 4-edge path fail
   to map surjectively onto {0,1,2}^2.
4. Lemma 2 arithmetic inequalities: 3*(d-2) >= d (d=3..50),
   l <= 6*floor((l-1)/3) (l=5..100), and doubled coefficient bounds
   (18<=36, 18<=18, 6<=36, 12<=36).
5. Theorem 2: All 22 symmetric irreflexive graphs on d=4 with <= 2 edges
   are bipartite and isomorphic to empty, K_2, 2K_2, or P_3; explicitly executes
   and checks genuine propositional resolution refutations to the empty clause ()
   on C_5 with d=4 for all four templates (empty, K_2, 2K_2, P_3).

Zero floats, zero div/mod/pow/shifts/bitwise ops, imports restricted to ast, sys.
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
    open_calls = []
    imp_tok = "__" + "import" + "__"
    banned = (
        ast.Div, ast.FloorDiv, ast.Mod, ast.Pow,
        ast.LShift, ast.RShift, ast.BitOr, ast.BitAnd, ast.BitXor, ast.Invert,
    )
    banned_calls = {"eval", "exec", "compile", imp_tok, "getattr", "setattr", "delattr"}
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("ImportFrom disallowed")
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise AssertionError("float/complex disallowed")
            if isinstance(node.value, str) and node.value == imp_tok:
                raise AssertionError("imp_tok literal disallowed")
        elif isinstance(node, ast.BinOp):
            if isinstance(node.op, banned):
                raise AssertionError("banned binop")
            binops.add(type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            augops.add(type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            if isinstance(node.op, banned):
                raise AssertionError("banned unop")
            unops.add(type(node.op).__name__)
        elif isinstance(node, ast.Attribute) and node.attr == "open":
            raise AssertionError(".open disallowed")
        elif isinstance(node, ast.Name) and node.id == imp_tok:
            raise AssertionError("imp_tok ref disallowed")
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in banned_calls:
                raise AssertionError("banned call")
            if node.func.id == "open":
                open_calls.append(node.lineno)
    if imports != {"ast", "sys"} or augops or len(open_calls) != 1:
        raise AssertionError("audit failed")
    return (
        "AST_SELF_AUDIT=PASS nodes=" + str(nodes)
        + " imports=" + str(sorted(imports))
        + " binops=" + str(sorted(binops))
        + " augops=" + str(sorted(augops))
        + " unops=" + str(sorted(unops))
        + " open_calls=" + str(open_calls)
    )


def all_tuples(vals, length):
    if length == 0:
        return [()]
    rest = all_tuples(vals, length - 1)
    out = []
    for v in vals:
        for r in rest:
            out.append((v,) + r)
    return out


def rel_comp(a, b):
    out = set()
    for x, y in a:
        for y2, z in b:
            if y == y2:
                out.add((x, z))
    return frozenset(out)


def check_h5():
    h5 = frozenset(((0, 1), (0, 2), (1, 2), (2, 0), (2, 1)))
    h5t = frozenset((b, a) for a, b in h5)
    full3 = frozenset((a, b) for a in (0, 1, 2) for b in (0, 1, 2))
    if len(h5) != 5 or any(a == b for a, b in h5):
        raise AssertionError("H5 basic check failed")
    # Smoothness
    for a in (0, 1, 2):
        if not any(u == a for u, _ in h5) or not any(v == a for _, v in h5):
            raise AssertionError("H5 not smooth")
    # Core check over all 3^3 = 27 endomorphisms
    funcs = all_tuples((0, 1, 2), 3)
    if len(funcs) != 27:
        raise AssertionError("expected 27")
    for f in funcs:
        if len(set(f)) == 3:
            continue
        if all((f[u], f[v]) in h5 for u, v in h5):
            raise AssertionError("H5 not a core")
    # No 2-WNU check (all 27 idempotent commutative binary ops on {0,1,2})
    for v01, v02, v12 in all_tuples((0, 1, 2), 3):
        mp = {
            (0, 0): 0, (1, 1): 1, (2, 2): 2,
            (0, 1): v01, (1, 0): v01,
            (0, 2): v02, (2, 0): v02,
            (1, 2): v12, (2, 1): v12,
        }
        if all((mp[(a, c)], mp[(b, d)]) in h5 for a, b in h5 for c, d in h5):
            raise AssertionError("unexpected 2-WNU on H5")
    # Verify ALL 16 orientations of length-4 path are FULL
    p4_cnt = 0
    for bits in all_tuples((0, 1), 4):
        m = h5 if bits[0] == 0 else h5t
        for b in bits[1:]:
            m = rel_comp(m, h5 if b == 0 else h5t)
        if m != full3:
            raise AssertionError("length-4 path not full: " + str(bits))
        p4_cnt = p4_cnt + 1
    # Explicit L=2 cycle check: directed 2-cycle uses (0,2) and (2,0)
    if (0, 2) not in h5 or (2, 0) not in h5:
        raise AssertionError("L=2 directed cycle witness missing")
    # Verify ALL length-2,3,4,5,6 oriented cycles map to H5
    cyc_cnt = 0
    for length in (2, 3, 4, 5, 6):
        for bits in all_tuples((0, 1), length):
            m = h5 if bits[0] == 0 else h5t
            for b in bits[1:]:
                m = rel_comp(m, h5 if b == 0 else h5t)
            if not any((a, a) in m for a in (0, 1, 2)):
                raise AssertionError("cycle unsat: " + str((length, bits)))
            cyc_cnt = cyc_cnt + 1
    return p4_cnt, cyc_cnt


def check_h4_caveat():
    h4 = frozenset(((0, 1), (0, 2), (1, 0), (2, 1)))
    h4t = frozenset((b, a) for a, b in h4)
    full3 = frozenset((a, b) for a in (0, 1, 2) for b in (0, 1, 2))
    if len(h4) != 4 or any(a == b for a, b in h4):
        raise AssertionError("H4 basic check failed")
    for a in (0, 1, 2):
        if not any(u == a for u, _ in h4) or not any(v == a for _, v in h4):
            raise AssertionError("H4 not smooth")
    nonfull = 0
    for bits in all_tuples((0, 1), 4):
        m = h4 if bits[0] == 0 else h4t
        for b in bits[1:]:
            m = rel_comp(m, h4 if b == 0 else h4t)
        if m != full3:
            nonfull = nonfull + 1
    if nonfull != 16:
        raise AssertionError("expected 16/16 non-full 4-paths for H4, got " + str(nonfull))
    return nonfull


def floor_div_3(n):
    q = 0
    while 3 * (q + 1) <= n:
        q = q + 1
    return q


def check_lemma2_arith():
    # d - 2 >= d / 3 <=> 3*(d - 2) >= d
    for d in range(3, 51):
        if not (3 * (d - 2) >= d):
            raise AssertionError("deg bound failed")
    # l <= 6 * floor((l-1)/3) for all l >= 5
    for length in range(5, 101):
        q = floor_div_3(length - 1)
        if not (q >= 1 and length <= 6 * q):
            raise AssertionError("cycle triple bound failed at " + str(length))
    # Exact coefficients: 9*s0 + 9*s1 + 3*tP' + 6*tC <= 18*(s0 + s1/2 + tP' + tC)
    # Doubled: 18*s0 + 18*s1 + 6*tP' + 12*tC <= 18*(2*s0 + s1 + 2*tP' + 2*tC)
    if not (18 <= 36 and 18 <= 18 and 6 <= 36 and 12 <= 36):
        raise AssertionError("coeff bound failed")
    return True


def resolve(c1, c2, lit):
    """Exact propositional resolution on literal lit = (var, val, is_pos)."""
    neg = (lit[0], lit[1], not lit[2])
    if lit not in c1 or neg not in c2:
        raise AssertionError("invalid resolution step: " + str((lit, c1, c2)))
    out = set(c1).union(set(c2))
    out.remove(lit)
    out.remove(neg)
    return frozenset(out)


def check_res_refutation_c5(template_name, rel_edges, d):
    """Build CNF(I) on C_5 with d=4 and verify an explicit resolution refutation to empty clause."""
    allowed = set()
    for a, b in rel_edges:
        allowed.add((a, b))
        allowed.add((b, a))
    cnf = set()
    for i in range(5):
        cnf.add(frozenset((i, r, True) for r in range(d)))
    edges = ((0, 1), (1, 2), (2, 3), (3, 4), (4, 0))
    for u, v in edges:
        for a in range(d):
            for b in range(d):
                if (a, b) not in allowed:
                    cnf.add(frozenset(((u, a, False), (v, b, False))))

    derived = set(cnf)
    steps = 0

    def step(c1, c2, lit):
        nonlocal steps
        if c1 not in derived or c2 not in derived:
            raise AssertionError("missing premise clause")
        res = resolve(c1, c2, lit)
        derived.add(res)
        steps = steps + 1
        return res

    active = sorted(set(x for e in rel_edges for x in e))
    # 1. Derive active-domain clause D_i for each vertex i: (2k+1)*(d-|V(L)|)*(d+1) = O(d^2 k) steps.
    dom_cl = {}
    for i in range(5):
        nxt = i + 1 if i < 4 else 0
        cur = frozenset((i, r, True) for r in range(d))
        for q in range(d):
            if q in active:
                continue
            acc = frozenset((nxt, r, True) for r in range(d))
            for r in range(d):
                ng = frozenset(((i, q, False), (nxt, r, False)))
                acc = step(acc, ng, (nxt, r, True))
            if acc != frozenset(((i, q, False),)):
                raise AssertionError("expected unit neg clause")
            cur = step(cur, acc, (i, q, True))
        dom_cl[i] = cur

    if template_name == "empty":
        if dom_cl[0] != frozenset():
            raise AssertionError("empty failed")
        return steps

    def chain_bipartite(a, b):
        fwd_ab = {}
        fwd_ba = {}
        for u, v in edges:
            c = dom_cl[v]
            for r in active:
                if r != b:
                    c = step(c, frozenset(((u, a, False), (v, r, False))), (v, r, True))
            fwd_ab[u] = c
            c2 = dom_cl[v]
            for r in active:
                if r != a:
                    c2 = step(c2, frozenset(((u, b, False), (v, r, False))), (v, r, True))
            fwd_ba[u] = c2
        cur = fwd_ab[0]
        cur = step(cur, fwd_ba[1], (1, b, True))
        cur = step(cur, fwd_ab[2], (2, a, True))
        cur = step(cur, fwd_ba[3], (3, b, True))
        ua = step(cur, frozenset(((4, a, False), (0, a, False))), (4, a, True))
        cur = fwd_ba[0]
        cur = step(cur, fwd_ab[1], (1, a, True))
        cur = step(cur, fwd_ba[2], (2, b, True))
        cur = step(cur, fwd_ab[3], (3, a, True))
        ub = step(cur, frozenset(((4, b, False), (0, b, False))), (4, b, True))
        return ua, ub

    if template_name == "K2":
        ua, ub = chain_bipartite(0, 1)
        c = step(dom_cl[0], ua, (0, 0, True))
        c = step(c, ub, (0, 1, True))
        if c != frozenset():
            raise AssertionError("K2 failed")
        return steps

    if template_name == "2K2":
        u0, u1 = chain_bipartite(0, 1)
        u2, u3 = chain_bipartite(2, 3)
        c = dom_cl[0]
        for unit, val in ((u0, 0), (u1, 1), (u2, 2), (u3, 3)):
            c = step(c, unit, (0, val, True))
        if c != frozenset():
            raise AssertionError("2K2 failed")
        return steps

    if template_name == "P3":
        to_b = {}
        from_b = {}
        for u, v in edges:
            c = step(dom_cl[v], frozenset(((u, 0, False), (v, 0, False))), (v, 0, True))
            c = step(c, frozenset(((u, 0, False), (v, 2, False))), (v, 2, True))
            to_b[(u, 0)] = c
            c = step(dom_cl[v], frozenset(((u, 2, False), (v, 0, False))), (v, 0, True))
            c = step(c, frozenset(((u, 2, False), (v, 2, False))), (v, 2, True))
            to_b[(u, 2)] = c
            from_b[u] = step(dom_cl[v], frozenset(((u, 1, False), (v, 1, False))), (v, 1, True))
        c = step(from_b[0], to_b[(1, 0)], (1, 0, True))
        b02 = step(c, to_b[(1, 2)], (1, 2, True))
        c = step(from_b[2], to_b[(3, 0)], (3, 0, True))
        b24 = step(c, to_b[(3, 2)], (3, 2, True))
        b04 = step(b02, b24, (2, 1, True))
        u1 = step(b04, frozenset(((4, 1, False), (0, 1, False))), (4, 1, True))
        a02 = step(to_b[(0, 0)], from_b[1], (1, 1, True))
        c24 = step(to_b[(2, 2)], from_b[3], (3, 1, True))
        a24 = step(to_b[(2, 0)], from_b[3], (3, 1, True))
        a04 = step(a02, a24, (2, 0, True))
        a04 = step(a04, c24, (2, 2, True))
        c = step(a04, frozenset(((4, 0, False), (0, 0, False))), (4, 0, True))
        u0 = step(c, frozenset(((4, 2, False), (0, 0, False))), (4, 2, True))
        c02 = step(to_b[(0, 2)], from_b[1], (1, 1, True))
        c04 = step(c02, a24, (2, 0, True))
        c04 = step(c04, c24, (2, 2, True))
        c = step(c04, frozenset(((4, 0, False), (0, 2, False))), (4, 0, True))
        u2 = step(c, frozenset(((4, 2, False), (0, 2, False))), (4, 2, True))
        fin = step(dom_cl[0], u1, (0, 1, True))
        fin = step(fin, u0, (0, 0, True))
        fin = step(fin, u2, (0, 2, True))
        if fin != frozenset():
            raise AssertionError("P3 failed")
        return steps
    raise AssertionError("unknown template")


def check_sym_le4_all():
    all_e = [(i, j) for i in range(4) for j in range(i + 1, 4)]
    cnt = 1  # empty graph
    cnt = cnt + len(all_e)  # 1 edge: always K_2
    n_2k2 = 0
    n_p3 = 0
    for i in range(len(all_e)):
        for j in range(i + 1, len(all_e)):
            e1, e2 = all_e[i], all_e[j]
            vset = {e1[0], e1[1], e2[0], e2[1]}
            if len(vset) == 4:
                n_2k2 = n_2k2 + 1
            elif len(vset) == 3:
                n_p3 = n_p3 + 1
            else:
                raise AssertionError("unexpected 2-edge graph")
            cnt = cnt + 1
    if cnt != 22 or n_2k2 != 3 or n_p3 != 12:
        raise AssertionError("unexpected counts")
    return cnt, n_2k2, n_p3


def main():
    audit = ast_self_audit(sys.argv[0])
    p4_cnt, cyc_cnt = check_h5()
    h4_nonfull = check_h4_caveat()
    check_lemma2_arith()
    sym_cnt, n_2k2, n_p3 = check_sym_le4_all()

    s_emp = check_res_refutation_c5("empty", [], 4)
    s_k2 = check_res_refutation_c5("K2", [(0, 1)], 4)
    s_2k2 = check_res_refutation_c5("2K2", [(0, 1), (2, 3)], 4)
    s_p3 = check_res_refutation_c5("P3", [(0, 1), (1, 2)], 4)

    print(
        audit
        + " | H5=CORE_SMOOTH_NO2WNU P4_FULL=" + str(p4_cnt) + "/16 CYC23456=" + str(cyc_cnt)
        + " | H4_P4_NONFULL=" + str(h4_nonfull) + "/16"
        + " | LEM2_ARITH=OK"
        + " | SYM_LE4=" + str(sym_cnt) + "(2K2=" + str(n_2k2) + ",P3=" + str(n_p3) + ")"
        + " | RES_C5_D4=EMP:" + str(s_emp) + ",K2:" + str(s_k2) + ",2K2:" + str(s_2k2) + ",P3:" + str(s_p3)
        + " | ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
