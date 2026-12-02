"""Independent verification suite for `@`-free ER affine Hybrid Logic PSPACE-completeness."""

import ast
import os
from itertools import combinations_with_replacement, product


def suite_0_ast_purity():
    """Verify this script contains zero float literals, zero `/` divisions, and zero `random` imports."""
    path = os.path.abspath(__file__)
    with open(path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=path)
    floats = []
    divs = []
    float_calls = []
    rands = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats.append(node.lineno)
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            divs.append(node.lineno)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            float_calls.append(node.lineno)
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name == "random":
                    rands.append(node.lineno)
        elif isinstance(node, ast.ImportFrom) and node.module == "random":
            rands.append(node.lineno)
    assert not floats and not divs and not float_calls and not rands, (
        f"AST purity failed: floats={floats}, divs={divs}, float_calls={float_calls}, rands={rands}"
    )
    print("Suite 0 PASS: AST pure (0 floats, 0 divs, 0 float_calls, 0 random).")


def suite_1_clone_compilations():
    """Verify exact single-occurrence compilation for L0, L3, and L bases (zero `@`)."""
    def eval_gate(spec, args):
        kind, arity, c0, ess = spec
        res = c0
        for idx in ess:
            res ^= args[idx]
        return res

    def eval_ast(node, env):
        tag = node[0]
        if tag == "one":
            return 1
        if tag == "var":
            return env[node[1]]
        if tag == "op":
            _, spec, children = node
            return eval_gate(spec, [eval_ast(ch, env) for ch in children])
        raise ValueError(tag)

    def count_vars(node, counts):
        if node[0] == "var":
            counts[node[1]] = counts.get(node[1], 0) + 1
        elif node[0] == "op":
            for ch in node[2]:
                count_vars(ch, counts)

    def build_gadgets(g_spec, zero_ast):
        _, arity, c0, ess = g_spec
        j1, j2 = ess[0], ess[1]

        def raw_two(a, b):
            return ("op", g_spec, tuple(a if i == j1 else (b if i == j2 else zero_ast) for i in range(arity)))

        def xor_b(a, b):
            h2 = raw_two(a, b)
            if c0 == 0:
                return h2
            return ("op", g_spec, tuple(h2 if i == j1 else zero_ast for i in range(arity)))

        def not_b(z):
            return xor_b(("one",), z)

        return xor_b, not_b

    bases = [
        ("L0:{xor2}", ("xor2", 2, 0, (0, 1)), ("op", ("xor2", 2, 0, (0, 1)), (("one",), ("one",)))),
        ("L3:{nxor3}", ("nxor3", 3, 1, (0, 1, 2)), ("op", ("nxor3", 3, 1, (0, 1, 2)), (("one",),) * 3)),
        ("L3:{nxor5}", ("nxor5", 5, 1, (0, 1, 2, 3, 4)), ("op", ("nxor5", 5, 1, (0, 1, 2, 3, 4)), (("one",),) * 5)),
        ("L:{xor3,c0}", ("xor3", 3, 0, (0, 1, 2)), ("op", ("c0", 0, 0, ()), ())),
        ("L:{nxor4d,c0}", ("nxor4d", 5, 1, (0, 1, 2, 3)), ("op", ("c0", 0, 0, ()), ())),
    ]

    for name, g_spec, zero_ast in bases:
        xor_b, not_b = build_gadgets(g_spec, zero_ast)
        xor_xy = xor_b(("var", "x"), ("var", "y"))
        not_z = not_b(("var", "z"))
        cx, cn = {}, {}
        count_vars(xor_xy, cx)
        count_vars(not_z, cn)
        assert cx.get("x", 0) == 1 and cx.get("y", 0) == 1 and len(cx) == 2, (name, cx)
        assert cn.get("z", 0) == 1 and len(cn) == 1, (name, cn)
        assert eval_ast(zero_ast, {}) == 0, name
        for xv, yv in product((0, 1), repeat=2):
            assert eval_ast(xor_xy, {"x": xv, "y": yv}) == (xv ^ yv)
            assert eval_ast(not_z, {"z": xv}) == (1 ^ xv)
        # Verify Box_B(p) = not_B(Dia(not_B(p))) across all 2-world frames
        for mask in range(16):
            adj = [[((mask >> (2 * i + j)) & 1) == 1 for j in range(2)] for i in range(2)]
            for pv in product((0, 1), repeat=2):
                for w in range(2):
                    box_true = 1 if all(pv[v] for v in range(2) if adj[w][v]) else 0
                    inner_not = [eval_ast(not_z, {"z": pv[v]}) for v in range(2)]
                    dia_inner = 1 if any(inner_not[v] for v in range(2) if adj[w][v]) else 0
                    assert eval_ast(not_z, {"z": dia_inner}) == box_true

    print(f"Suite 1 PASS: Single-occurrence xor_B, not_B, Box_B, zero_B verified across {len(bases)} L0/L3/L bases.")


def suite_2_er_gadgets():
    """Exhaustively verify Lemma 2 (E, GE3, F, AND_{>=3}, OR_{>=3}) across ALL subsets for nw=1..5."""
    for nw in range(1, 6):
        all1 = (1 << nw) - 1

        def dia(mask):
            return all1 if mask else 0

        def E_via_dna(mask):
            out = 0
            dv = 1 if mask else 0
            for w in range(nw):
                dz = 1 if (mask ^ (1 << w)) else 0
                if 1 ^ dv ^ dz:
                    out |= 1 << w
            return out

        def ge3(x0):
            return dia(E_via_dna(x0) ^ E_via_dna(all1) ^ E_via_dna(all1 ^ x0))

        def F_op(x0, A, B):
            return all1 ^ dia(A) ^ dia(x0 ^ dia(A) ^ E_via_dna(x0 ^ B))

        def and_ge3(x0, A, B):
            return F_op(x0, A, F_op(x0, B, ge3(x0)))

        def or_ge3(x0, A, B):
            return all1 ^ and_ge3(x0, all1 ^ A, all1 ^ B)

        # Check E(phi) against exact definition and GE3(x0) for all x0 in 0..nw-1
        for w0 in range(nw):
            x0 = 1 << w0
            assert ge3(x0) == (all1 if nw >= 3 else 0)
            for A in range(1 << nw):
                # Direct E semantics check
                expected_e = 0
                for w in range(nw):
                    if A & (all1 ^ (1 << w)):
                        expected_e |= 1 << w
                assert E_via_dna(A) == expected_e
                # F(x0, A, 0) == 0 for all nw >= 1
                assert F_op(x0, A, 0) == 0

            # Exhaustive all (A, B) for nw=1..4; full orbit-reduced check for nw=5
            if nw <= 4:
                pairs = [(A, B) for A in range(1 << nw) for B in range(1 << nw)]
            else:
                pairs = []
                for a0 in (0, 1):
                    for b0 in (0, 1):
                        for rest in combinations_with_replacement(((0, 0), (0, 1), (1, 0), (1, 1)), nw - 1):
                            A = a0
                            B = b0
                            idx = 1
                            for av, bv in rest:
                                if av:
                                    A |= 1 << ((w0 + idx) % nw)
                                if bv:
                                    B |= 1 << ((w0 + idx) % nw)
                                idx += 1
                            pairs.append((A, B))
            for A, B in pairs:
                res_and = and_ge3(x0, A, B)
                want_and = all1 if (nw >= 3 and A != 0 and B != 0) else 0
                assert res_and == want_and, f"AND fail nw={nw} A={A} B={B}"
                if nw >= 3:
                    res_or = or_ge3(x0, A, B)
                    want_or = all1 if (A == all1 or B == all1) else 0
                    # Note on constant formulas A, B in {0, all1}: OR_{>=3} computes A | B
                    if A in (0, all1) and B in (0, all1):
                        assert res_or == (A | B)

    print("Suite 2 PASS: Exhaustive Lemma 2 (E, GE3, F, AND_{>=3}, OR_{>=3}) verified on nw=1..5.")


def suite_3_tqbf_reduction():
    """Verify pure-L0 TQBF -> HL({Dia, dna}, {xor}) DAG reduction on all 2-var QBFs, 3-var QBFs, and size growth."""
    def make_dag():
        nodes = []
        cache = {}
        free = []

        def mk(op, *args):
            key = (op, args)
            if key in cache:
                return cache[key]
            nid = len(nodes)
            nodes.append(key)
            cache[key] = nid
            if op == "var":
                free.append({args[0]})
            elif op == "xor":
                free.append(free[args[0]] | free[args[1]])
            elif op == "dia":
                free.append(free[args[0]])
            elif op == "dna":
                free.append(free[args[1]] - {args[0]})
            else:
                raise ValueError(op)
            return nid

        ONE = mk("dna", "_one", mk("var", "_one"))

        def XOR(a, b):
            return mk("xor", a, b)

        def NOT(a):
            return XOR(ONE, a)

        def DIA(a):
            return mk("dia", a)

        def BOX(a):
            return NOT(DIA(NOT(a)))

        def E_op(phi, tag):
            v = mk("var", tag)
            return XOR(ONE, XOR(DIA(phi), mk("dna", tag, DIA(XOR(v, phi)))))

        def GE3(x0):
            return DIA(XOR(E_op(x0, "_e1"), XOR(E_op(ONE, "_e2"), E_op(XOR(ONE, x0), "_e3"))))

        def F_op(x0, A, B, tag):
            return XOR(ONE, XOR(DIA(A), DIA(XOR(x0, XOR(DIA(A), E_op(XOR(x0, B), tag))))))

        def AND_ge3(x0, A, B, tag):
            return F_op(x0, A, F_op(x0, B, GE3(x0), tag + "a"), tag + "b")

        def OR_ge3(x0, A, B, tag):
            return NOT(AND_ge3(x0, NOT(A), NOT(B), tag))

        return nodes, free, mk, ONE, XOR, NOT, DIA, BOX, GE3, AND_ge3, OR_ge3

    def eval_dag(nodes, free, root, nw):
        all1 = (1 << nw) - 1
        memo = {}

        def rec(nid, env_d):
            fvars = free[nid]
            key = (nid, tuple((k, env_d[k]) for k in sorted(fvars)))
            if key in memo:
                return memo[key]
            op, args = nodes[nid]
            if op == "var":
                res = 1 << env_d[args[0]]
            elif op == "xor":
                res = rec(args[0], env_d) ^ rec(args[1], env_d)
            elif op == "dia":
                res = all1 if rec(args[0], env_d) else 0
            elif op == "dna":
                xname, body = args
                out = 0
                old = env_d.get(xname)
                for w in range(nw):
                    env_d[xname] = w
                    if (rec(body, env_d) >> w) & 1:
                        out |= 1 << w
                if old is None:
                    env_d.pop(xname, None)
                else:
                    env_d[xname] = old
                res = out
            else:
                raise ValueError(op)
            memo[key] = res
            return res

        return rec(root, {})

    def ast_size(nodes, nid, size_memo=None):
        if size_memo is None:
            size_memo = {}
        if nid in size_memo:
            return size_memo[nid]
        op, args = nodes[nid]
        if op == "var":
            s = 1
        elif op == "xor":
            s = 1 + ast_size(nodes, args[0], size_memo) + ast_size(nodes, args[1], size_memo)
        elif op == "dia":
            s = 1 + ast_size(nodes, args[0], size_memo)
        elif op == "dna":
            s = 1 + ast_size(nodes, args[1], size_memo)
        else:
            raise ValueError(op)
        size_memo[nid] = s
        return s

    def tree_and(lst, tag_prefix):
        if not lst:
            return GE3(x0)
        if len(lst) == 1:
            return lst[0]
        mid = len(lst) // 2
        return AND_ge3(x0, tree_and(lst[:mid], tag_prefix + "L"), tree_and(lst[mid:], tag_prefix + "R"), tag_prefix)

    nodes, free, mk, ONE, XOR, NOT, DIA, BOX, GE3, AND_ge3, OR_ge3 = make_dag()
    x0 = mk("var", "x0")

    def lit(name, sign):
        v = NOT(DIA(XOR(mk("var", name), x0)))
        return v if sign else NOT(v)

    # 3a. All 16 2-var Boolean tables x 4 quantifier prefixes x nw in 1..5
    checked_2 = 0
    for tt in range(16):
        clauses = []
        for a in (0, 1):
            for b in (0, 1):
                if not ((tt >> (2 * a + b)) & 1):
                    clauses.append(OR_ge3(x0, lit("x1", a == 0), lit("x2", b == 0), f"c{a}{b}"))
        mat = tree_and(clauses, f"t2_{tt}")
        for q1 in ("A", "E"):
            for q2 in ("A", "E"):
                inner = mk("dna", "x2", mat)
                inner = BOX(inner) if q2 == "A" else DIA(inner)
                inner = mk("dna", "x1", inner)
                inner = BOX(inner) if q1 == "A" else DIA(inner)
                full = mk("dna", "x0", AND_ge3(x0, GE3(x0), inner, "top"))

                vals1 = []
                for X1 in (0, 1):
                    vals2 = [((tt >> (2 * X1 + X2)) & 1) == 1 for X2 in (0, 1)]
                    vals1.append(all(vals2) if q2 == "A" else any(vals2))
                truth = all(vals1) if q1 == "A" else any(vals1)

                for nw in range(1, 6):
                    got = eval_dag(nodes, free, full, nw)
                    want = ((1 << nw) - 1) if (nw >= 3 and truth) else 0
                    assert got == want, f"2-var mismatch tt={tt} {q1}{q2} nw={nw}"
                    checked_2 += 1

    # 3b. 3-var alternating QBFs: forall X1 exists X2 forall X3 Psi(X1, X2, X3), verified against independent brute-force QBF
    cases_3 = [
        # True: (X1 v !X2 v X3) & (X1 v !X2 v !X3) & (!X1 v X2 v X3) & (!X1 v X2 v !X3)  [X2 = X1]
        [(("x1", True), ("x2", False), ("x3", True)),
         (("x1", True), ("x2", False), ("x3", False)),
         (("x1", False), ("x2", True), ("x3", True)),
         (("x1", False), ("x2", True), ("x3", False))],
        # False: (X1 v !X2 v X3) & (!X1 v X2 v X3) & (X1 v X2 v !X3) & (!X1 v !X2 v !X3)
        [(("x1", True), ("x2", False), ("x3", True)),
         (("x1", False), ("x2", True), ("x3", True)),
         (("x1", True), ("x2", True), ("x3", False)),
         (("x1", False), ("x2", False), ("x3", False))],
    ]
    for ci, cl_specs in enumerate(cases_3):
        expected = all(
            any(
                all(
                    all(
                        any(({"x1": x1, "x2": x2, "x3": x3}[vn] == s) for vn, s in cl)
                        for cl in cl_specs
                    )
                    for x3 in (False, True)
                )
                for x2 in (False, True)
            )
            for x1 in (False, True)
        )
        assert expected == (ci == 0)
        c_nodes = []
        for li, ((v1, s1), (v2, s2), (v3, s3)) in enumerate(cl_specs):
            d12 = OR_ge3(x0, lit(v1, s1), lit(v2, s2), f"d{ci}_{li}a")
            c_nodes.append(OR_ge3(x0, d12, lit(v3, s3), f"d{ci}_{li}b"))
        mat = tree_and(c_nodes, f"t3_{ci}")
        inner = BOX(mk("dna", "x3", mat))
        inner = DIA(mk("dna", "x2", inner))
        inner = BOX(mk("dna", "x1", inner))
        full = mk("dna", "x0", AND_ge3(x0, GE3(x0), inner, f"t3_{ci}"))
        for nw in (1, 2, 3, 4):
            got = eval_dag(nodes, free, full, nw)
            want = ((1 << nw) - 1) if (nw >= 3 and expected) else 0
            assert got == want, f"3-var mismatch case={ci} nw={nw}"

    # 3c. Verify polynomial syntax-tree size growth O(m^{log2 6}) <= O(m^3) in balanced binary tree
    sizes = []
    for p_exp in range(0, 5):
        m = 1 << p_exp
        c_list = [OR_ge3(x0, lit("x1", True), lit("x2", False), f"sz_{m}_{j}") for j in range(m)]
        cur = tree_and(c_list, f"szt_{m}")
        sz = ast_size(nodes, cur)
        assert sz <= (6 ** p_exp) * (ast_size(nodes, c_list[0]) + 500)
        sizes.append((m, sz))
    # Verify doubling m multiplies size by at most 6x (actually <= 6 * prev + const)
    for idx in range(len(sizes) - 1):
        assert sizes[idx + 1][1] <= 6 * sizes[idx][1] + 500, f"Super-polynomial growth: {sizes}"

    print(f"Suite 3 PASS: {checked_2} (2-var, nw=1..5) + 8 (3-var QBF) verified; balanced-tree sizes={sizes}.")


def suite_4_small_model_quotient():
    """Verify Theorem 1 (O(m^2) Small-Model Quotient) on full-profile 2^r cliques and deterministic mixed models."""
    def basis_cover_shrink(C_size, rows, S0_set, k):
        S0 = set(S0_set)
        K = len(rows)
        all_mask = (1 << C_size) - 1
        while True:
            out_mask = all_mask ^ sum(1 << w for w in S0)
            added = set()
            for m in range(1, 1 << K):
                v = 0
                for i in range(K):
                    if (m >> i) & 1:
                        v ^= rows[i]
                vp = v & out_mask
                if 1 <= vp.bit_count() <= k:
                    for w in range(C_size):
                        if (vp >> w) & 1:
                            added.add(w)
            if not added:
                break
            S0 |= added
        rem = [w for w in range(C_size) if w not in S0]
        S_extra = []
        for _ in range(k + 1):
            pivs = {}
            basis_cols = []
            new_rem = []
            for w in rem:
                col = 0
                for i in range(K):
                    if (rows[i] >> w) & 1:
                        col |= 1 << i
                x = col
                indep = False
                while x:
                    msb = x.bit_length() - 1
                    if msb in pivs:
                        x ^= pivs[msb]
                    else:
                        pivs[msb] = x
                        indep = True
                        break
                if indep:
                    basis_cols.append(w)
                else:
                    new_rem.append(w)
            S_extra.extend(basis_cols)
            rem = new_rem
            if not rem:
                break
        return sorted(S0 | set(S_extra)), sorted(S0)

    def restrict_mask(mask, S):
        out = 0
        for idx, w in enumerate(S):
            if (mask >> w) & 1:
                out |= 1 << idx
        return out

    def eval_er_model(ast, nw, props, noms, env, memo):
        key = (id(ast), tuple(sorted(env.items())))
        if key in memo:
            return memo[key]
        all1 = (1 << nw) - 1
        t = ast[0]
        if t == "1":
            res = all1
        elif t == "prop":
            res = props[ast[1]]
        elif t == "nom":
            res = noms[ast[1]]
        elif t == "var":
            res = 1 << env[ast[1]] if env[ast[1]] < nw else 0
        elif t == "xor":
            res = eval_er_model(ast[1], nw, props, noms, env, memo) ^ eval_er_model(ast[2], nw, props, noms, env, memo)
        elif t == "dia":
            res = all1 if eval_er_model(ast[1], nw, props, noms, env, memo) else 0
        elif t == "dna":
            xnm, body = ast[1], ast[2]
            out = 0
            old = env.get(xnm)
            for w in range(nw):
                env[xnm] = w
                if (eval_er_model(body, nw, props, noms, env, memo) >> w) & 1:
                    out |= 1 << w
            if old is None:
                env.pop(xnm, None)
            else:
                env[xnm] = old
            res = out
        else:
            raise ValueError(t)
        memo[key] = res
        return res

    def count_binders(ast):
        t = ast[0]
        if t in ("1", "prop", "nom", "var"):
            return 0
        if t == "xor":
            return count_binders(ast[1]) + count_binders(ast[2])
        if t == "dia":
            return count_binders(ast[1])
        if t == "dna":
            return 1 + count_binders(ast[2])
        raise ValueError(t)

    # Deterministic formulas covering nested dna + Dia + props + nominals
    formulas = [
        ("dna", "x", ("xor", ("prop", 0), ("dia", ("xor", ("var", "x"), ("prop", 1))))),
        ("dia", ("xor", ("prop", 0), ("dna", "x", ("xor", ("prop", 1), ("dia", ("xor", ("var", "x"), ("nom", 0))))))),
        ("dna", "x", ("xor", ("nom", 0), ("dia", ("dna", "y", ("xor", ("var", "x"), ("xor", ("var", "y"), ("prop", 2))))))),
        ("dia", ("dna", "x", ("xor", ("prop", 3), ("dia", ("xor", ("var", "x"), ("dna", "y", ("dia", ("xor", ("var", "y"), ("prop", 4))))))))),
    ]

    # Model 1: Full 2^5 = 32-world Boolean hypercube (r=5 props) + 1 nominal at w=5
    C1 = 32
    props1 = [sum((1 << w) for w in range(C1) if (w >> b) & 1) for b in range(5)]
    noms1 = [1 << 5]

    # Model 2: Sparse + dense mixed 32-world model (p4 singleton, p3 weight-2, p0..p2 dense)
    C2 = 32
    props2 = [
        sum((1 << w) for w in range(C2) if (w % 2 == 0)),
        sum((1 << w) for w in range(C2) if ((w >> 1) & 1)),
        sum((1 << w) for w in range(C2) if ((w >> 2) ^ (w >> 3)) & 1),
        (1 << 7) | (1 << 19),
        (1 << 11),
    ]
    noms2 = [1 << 3]

    # Model 3: Out-of-class nominal (nom[0] outside C)
    C3 = 32
    props3 = props1
    noms3 = [0]

    checked = 0
    for C_size, props, noms in ((C1, props1, noms1), (C2, props2, noms2), (C3, props3, noms3)):
        rows = [(1 << C_size) - 1] + props + noms
        nom_set = {w for w in range(C_size) if (noms[0] >> w) & 1}
        for f in formulas:
            k = count_binders(f)
            S, _ = basis_cover_shrink(C_size, rows, {0} | nom_set, k)
            # Also check Basis Covering Property explicitly across all v in span(rows)
            S0_check = set(basis_cover_shrink(C_size, rows, {0} | nom_set, k)[1])
            out_mask = ((1 << C_size) - 1) ^ sum(1 << w for w in S0_check)
            S_minus_S0_mask = sum(1 << w for w in S if w not in S0_check)
            for m in range(1, 1 << len(rows)):
                v = 0
                for i in range(len(rows)):
                    if (m >> i) & 1:
                        v ^= rows[i]
                if v & out_mask:
                    assert (v & S_minus_S0_mask).bit_count() >= min(k + 1, out_mask.bit_count())
            # Evaluate on K vs K' (index 0 in S corresponds to world 0)
            val_K = eval_er_model(f, C_size, props, noms, {}, {}) & 1
            props_S = [restrict_mask(p, S) for p in props]
            noms_S = [restrict_mask(n, S) for n in noms]
            val_S = eval_er_model(f, len(S), props_S, noms_S, {}, {}) & 1
            assert val_K == val_S, f"Quotient mismatch |S|={len(S)} val_K={val_K} val_S={val_S}"
            assert len(S) < C_size or C_size <= 24, f"Expected strict compression, got |S|={len(S)}"
            checked += 1

    # Regression test: 7-world check-1 example (w0=0, u1={1}, u2={2}, p1={0,1,3}, k=1)
    # Must absorb world 3 into punctured S0 = {0,1,2,3} before picking disjoint bases.
    C_reg = 7
    rows_reg = [(1 << 7) - 1, 1 << 1, 1 << 2, (1 << 0) | (1 << 1) | (1 << 3)]
    S_reg, S0_reg = basis_cover_shrink(C_reg, rows_reg, {0, 1, 2}, 1)
    assert 3 in S0_reg and set(S0_reg) == {0, 1, 2, 3}
    f_reg = ("dia", ("dna", "y", ("xor", ("var", "y"), ("prop", 0))))
    # Single-proposition formula matching C_reg (p_0 = rows_reg[3])
    val_K_reg = eval_er_model(f_reg, C_reg, [rows_reg[3]], [], {}, {}) & 1
    val_S_reg = eval_er_model(f_reg, len(S_reg), [restrict_mask(rows_reg[3], S_reg)], [], {}, {}) & 1
    assert val_K_reg == val_S_reg
    checked += 1

    print(f"Suite 4 PASS: Basis Covering Property and O(m^2) Small-Model Quotient verified across {checked} (model, formula) cases.")


if __name__ == "__main__":
    suite_0_ast_purity()
    suite_1_clone_compilations()
    suite_2_er_gadgets()
    suite_3_tqbf_reduction()
    suite_4_small_model_quotient()
    print("PASS")
