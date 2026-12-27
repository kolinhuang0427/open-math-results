"""Pure-integer verifier for Rintanen (1998, JAIR 9:423-461, jair.554) Pi_3^p-completeness.

Verifies the 3-layer QBF_{3,forall} -> Delta |=_P^L a reduction directly against
Reiter's fixed-point operator Gamma_Delta(S), Definition 5.1 (appl),
Definition 5.2 (P-preferred^L), Definition 5.3 (|=^L), and Lemma 5.4.

Covers:
1. All 256 Boolean formulas C(z0, x0, y0) at (m=1, n=1, r=1), including full
   5! = 120 permutation-filter verification that linear_extensions_of_3layer
   enumerates every strict total order T extending P.
2. Targeted (m=2, n=1, r=1), (m=1, n=2, r=1), (m=2, n=1, r=2), and (m=2, n=2, r=1)
   instances (including 3-DNF, XOR, C == True, C == False, unused/repeated vars).
3. Boundary cases: m=0, n=0, r=0, and m=n=r=0.

Zero floats, zero div/mod/pow/shifts/bitwise ops, imports restricted to ast, sys.
Single open() call restricted to ast_self_audit.
"""

import ast
import sys


def ast_self_audit(path):
    """Audit this file's AST for strict pure-integer arithmetic and imports."""
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    imports = set()
    binops = set()
    augops = set()
    unops = set()
    open_calls = []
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
    imp_tok = "__" + "import" + "__"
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
                raise AssertionError("float/complex constant disallowed")
            if isinstance(node.value, str) and node.value == imp_tok:
                raise AssertionError("string literal imp_tok disallowed")
        elif isinstance(node, ast.BinOp):
            if isinstance(node.op, banned):
                raise AssertionError("banned binop: " + type(node.op).__name__)
            binops.add(type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            augops.add(type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            if isinstance(node.op, banned):
                raise AssertionError("banned unop: " + type(node.op).__name__)
            unops.add(type(node.op).__name__)
        elif isinstance(node, ast.Attribute):
            if node.attr == "open":
                raise AssertionError(".open attribute access disallowed")
        elif isinstance(node, ast.Name):
            if node.id == imp_tok:
                raise AssertionError("imp_tok reference disallowed")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                if node.func.id in banned_calls:
                    raise AssertionError("banned call: " + node.func.id)
                if node.func.id == "open":
                    open_calls.append(node.lineno)
    if imports != {"ast", "sys"}:
        raise AssertionError("unexpected imports: " + str(sorted(imports)))
    if augops:
        raise AssertionError("augassign disallowed: " + str(sorted(augops)))
    if len(open_calls) != 1:
        raise AssertionError("expected exactly 1 open() call in ast_self_audit: " + str(open_calls))
    return (
        "AST_SELF_AUDIT=PASS nodes="
        + str(nodes)
        + " imports="
        + str(sorted(imports))
        + " binops="
        + str(sorted(binops))
        + " augops="
        + str(sorted(augops))
        + " unops="
        + str(sorted(unops))
        + " open_calls="
        + str(open_calls)
    )


def all_tuples(length):
    """Return all Boolean 0/1 tuples of the given length."""
    if length == 0:
        return [()]
    rest = all_tuples(length - 1)
    out = []
    for t in rest:
        out.append((0,) + t)
    for t in rest:
        out.append((1,) + t)
    return out


def all_subsets(items):
    """Return all subsets of a list as lists preserving order."""
    if not items:
        return [[]]
    first = items[0]
    rest = all_subsets(items[1:])
    out = []
    for s in rest:
        out.append(s)
    for s in rest:
        out.append([first] + s)
    return out


def all_perms(items):
    """Return all permutations of a list as tuples."""
    if len(items) <= 1:
        return [tuple(items)]
    out = []
    for idx in range(len(items)):
        head = items[idx]
        rem = items[:idx] + items[idx + 1 :]
        for p in all_perms(rem):
            out.append((head,) + p)
    return out


def build_instance(m, n, r, c_fn):
    """Build (worlds, defaults, P_edges, a_models) for QBF_{3,forall} instance."""
    total_vars = m + n + r + 1
    worlds = all_tuples(total_vars)
    # Variable indices: Z = [0..m-1], X = [m..m+n-1], Y = [m+n..m+n+r-1], a = m+n+r.
    a_idx = m + n + r

    c_models = frozenset(w for w in worlds if c_fn(w[:m], w[m : m + n], w[m + n : m + n + r]))
    a_models = frozenset(w for w in worlds if w[a_idx] == 1)
    neg_a_models = frozenset(w for w in worlds if w[a_idx] == 0)
    top_models = frozenset(worlds)

    defaults = []
    # Each default is (name, layer, prereq_models, just_neg_models, concl_models).
    # layer: 0 = D_Z, 1 = {delta_a}, 2 = D_X.
    for i in range(m):
        pos = frozenset(w for w in worlds if w[i] == 1)
        neg = frozenset(w for w in worlds if w[i] == 0)
        defaults.append(("z" + str(i) + "+", 0, top_models, neg, pos))
        defaults.append(("z" + str(i) + "-", 0, top_models, pos, neg))
    defaults.append(("da", 1, c_models, neg_a_models, a_models))
    for j in range(n):
        idx = m + j
        pos = frozenset(w for w in worlds if w[idx] == 1)
        neg = frozenset(w for w in worlds if w[idx] == 0)
        defaults.append(("x" + str(j) + "+", 2, top_models, neg, pos))
        defaults.append(("x" + str(j) + "-", 2, top_models, pos, neg))

    p_edges = set()
    for i in range(len(defaults)):
        for j in range(len(defaults)):
            if defaults[i][1] < defaults[j][1]:
                p_edges.add((i, j))
    return worlds, defaults, p_edges, a_models


def entails(theory_models, phi_models):
    """Cn(theory_models) |= phi iff every model of theory satisfies phi."""
    return theory_models.issubset(phi_models)


def appl(default, theory_models):
    """Definition 5.1: E |= alpha and neg(beta) not in Cn(E)."""
    prereq = default[2]
    neg_just = default[3]
    return entails(theory_models, prereq) and (not entails(theory_models, neg_just))


def gamma_operator(worlds, defaults, s_models):
    """Compute Reiter's Gamma_Delta(S) as least fixed point starting from W = empty."""
    cur = frozenset(worlds)
    changed = True
    while changed:
        changed = False
        for d in defaults:
            prereq = d[2]
            neg_just = d[3]
            concl = d[4]
            if entails(cur, prereq) and (not entails(s_models, neg_just)):
                nxt = cur.intersection(concl)
                if nxt != cur:
                    cur = nxt
                    changed = True
    return cur


def reiter_extensions(worlds, defaults):
    """Find all Reiter extensions via Theorem 3.4 generating-default subsets."""
    indices = list(range(len(defaults)))
    exts = []
    seen = set()
    for sub in all_subsets(indices):
        cand = frozenset(worlds)
        for idx in sub:
            cand = cand.intersection(defaults[idx][4])
        if cand in seen:
            continue
        if gamma_operator(worlds, defaults, cand) == cand:
            seen.add(cand)
            exts.append(cand)
    # Also verify inconsistent theory (empty model set) is not an extension.
    empty = frozenset()
    if gamma_operator(worlds, defaults, empty) == empty:
        raise AssertionError("unexpected inconsistent extension")
    return exts


def linear_extensions_of_3layer(defaults):
    """Generate all strict total orders T extending the 3-layer partial order P."""
    dz = [i for i in range(len(defaults)) if defaults[i][1] == 0]
    da = [i for i in range(len(defaults)) if defaults[i][1] == 1]
    dx = [i for i in range(len(defaults)) if defaults[i][1] == 2]
    out = []
    for pz in all_perms(dz):
        for px in all_perms(dx):
            out.append(pz + tuple(da) + px)
    return out


def check_perm_filter_exact(defaults, p_edges):
    """Verify via all |D|! permutations that linear_extensions_of_3layer is exact."""
    perms = all_perms(list(range(len(defaults))))
    filtered = set()
    for perm in perms:
        pos = {}
        for rank in range(len(perm)):
            pos[perm[rank]] = rank
        ok = True
        for i, j in p_edges:
            if not (pos[i] < pos[j]):
                ok = False
                break
        if ok:
            filtered.add(perm)
    fast = set(linear_extensions_of_3layer(defaults))
    if filtered != fast:
        raise AssertionError("linear extension filter mismatch")
    return len(perms), len(filtered)


def pref_by_def52(exts, defaults, order_t):
    """Return all extensions that are T-preferred^L directly by Definition 5.2."""
    pos = {}
    for rank in range(len(order_t)):
        pos[order_t[rank]] = rank
    winners = []
    for e in exts:
        ok = True
        for ep in exts:
            for d_idx in order_t:
                if appl(defaults[d_idx], ep) and (not appl(defaults[d_idx], e)):
                    found = False
                    for eps_idx in order_t:
                        if pos[eps_idx] < pos[d_idx]:
                            if appl(defaults[eps_idx], e) and (not appl(defaults[eps_idx], ep)):
                                found = True
                                break
                    if not found:
                        ok = False
                        break
            if not ok:
                break
        if ok:
            winners.append(e)
    return winners


def pref_by_lemma54(exts, defaults, order_t):
    """Return final surviving set X_{|D|} from Lemma 5.4 greedy intersection."""
    cur = list(exts)
    for d_idx in order_t:
        nxt = [e for e in cur if appl(defaults[d_idx], e)]
        if nxt:
            cur = nxt
    return cur


def eval_qbf(m, n, r, c_fn):
    """Directly evaluate forall Z exists X forall Y C(Z, X, Y)."""
    for z in all_tuples(m):
        exists_x = False
        for x in all_tuples(n):
            forall_y = True
            for y in all_tuples(r):
                if not c_fn(z, x, y):
                    forall_y = False
                    break
            if forall_y:
                exists_x = True
                break
        if not exists_x:
            return False
    return True


def check_partial_order(num_defaults, p_edges):
    """Check P is irreflexive, asymmetric, and transitive."""
    for i in range(num_defaults):
        if (i, i) in p_edges:
            raise AssertionError("P not irreflexive")
    for i, j in p_edges:
        if (j, i) in p_edges:
            raise AssertionError("P not asymmetric")
        for k in range(num_defaults):
            if (j, k) in p_edges and (i, k) not in p_edges:
                raise AssertionError("P not transitive")


def check_instance(m, n, r, c_fn):
    """Check Step 1 formula, Def 5.2 == Lemma 5.4, and Delta |=_P^L a == QBF."""
    worlds, defaults, p_edges, a_models = build_instance(m, n, r, c_fn)
    check_partial_order(len(defaults), p_edges)

    exts = reiter_extensions(worlds, defaults)
    expected_ext_count = len(all_tuples(m + n))
    if len(exts) != expected_ext_count:
        raise AssertionError("extension count mismatch")

    # Verify Step 1: appl(delta_a, E) iff a in E for every extension E.
    da = [d for d in defaults if d[1] == 1][0]
    for e in exts:
        if appl(da, e) != entails(e, a_models):
            raise AssertionError("appl(da, E) != (a in E)")

    orders = linear_extensions_of_3layer(defaults)
    pref_set = set()
    for order_t in orders:
        w52 = pref_by_def52(exts, defaults, order_t)
        w54 = pref_by_lemma54(exts, defaults, order_t)
        if len(w52) != 1 or w52 != w54:
            raise AssertionError("Def 5.2 vs Lemma 5.4 mismatch")
        pref_set.add(w52[0])

    sceptical_a = all(entails(e, a_models) for e in pref_set)
    qbf_val = eval_qbf(m, n, r, c_fn)
    if sceptical_a != qbf_val:
        raise AssertionError("QBF mismatch")
    return qbf_val, len(orders), len(exts)


def main():
    audit = ast_self_audit(sys.argv[0])

    # 0. Exact 5! = 120 permutation filter check at (1, 1, 1).
    _, d111, p111, _ = build_instance(1, 1, 1, lambda z, x, y: z[0] == x[0])
    total_p, filt_p = check_perm_filter_exact(d111, p111)
    if total_p != 120 or filt_p != 4:
        raise AssertionError("unexpected permutation filter counts")

    # 1. Exhaustive check over all 256 Boolean formulas C(z0, x0, y0).
    triples = all_tuples(3)
    tt_subsets = all_subsets(list(range(len(triples))))
    if len(tt_subsets) != 256:
        raise AssertionError("expected 256 truth tables")
    qbf_true_256 = 0
    qbf_false_256 = 0
    for tt in tt_subsets:
        true_set = frozenset(triples[idx] for idx in tt)

        def make_fn(ts):
            def fn(z, x, y):
                return (z + x + y) in ts

            return fn

        val, n_ord, n_ext = check_instance(1, 1, 1, make_fn(true_set))
        if n_ord != 4 or n_ext != 4:
            raise AssertionError("unexpected counts for (1,1,1)")
        if val:
            qbf_true_256 = qbf_true_256 + 1
        else:
            qbf_false_256 = qbf_false_256 + 1

    # 2. Targeted (m=2, n=1, r=1) formulas (48 linear extensions, 8 extensions each).
    formulas_211 = [
        lambda z, x, y: (z[0] == x[0]) and ((z[1] == 1) or (y[0] == 1)),
        lambda z, x, y: (z[0] == x[0]) and ((z[1] == 1) or (y[0] == 0) or (y[0] == 1)),
        lambda z, x, y: (z[0] == 0) or (x[0] == y[0]),
        lambda z, x, y: (z[0] == 1) or (z[1] == 1) or (x[0] == 1),
        lambda z, x, y: (z[0] != z[1]) or (x[0] == 0),
        lambda z, x, y: ((z[0] == 1) and (x[0] == 1)) or ((z[0] == 0) and (x[0] == 0)),
        lambda z, x, y: (z[0] != x[0]) and ((z[1] == y[0]) or (z[1] == 1)),
        lambda z, x, y: (z[0] != x[0]) and (z[1] == x[0]),
    ]
    t211 = 0
    f211 = 0
    for fn in formulas_211:
        val, n_ord, n_ext = check_instance(2, 1, 1, fn)
        if n_ord != 48 or n_ext != 8:
            raise AssertionError("unexpected counts for (2,1,1)")
        if val:
            t211 = t211 + 1
        else:
            f211 = f211 + 1

    # 3. Targeted (m=1, n=2, r=1) formulas (48 linear extensions, 8 extensions each).
    formulas_121 = [
        lambda z, x, y: (z[0] == x[0]) or (x[1] == 1),
        lambda z, x, y: (x[0] != x[1]) and ((z[0] == 1) or (y[0] == 1)),
        lambda z, x, y: (z[0] == 0) or ((x[0] == 1) and (x[1] == y[0])),
        lambda z, x, y: (x[0] == y[0]) and (x[1] == z[0]),
    ]
    t121 = 0
    f121 = 0
    for fn in formulas_121:
        val, n_ord, n_ext = check_instance(1, 2, 1, fn)
        if n_ord != 48 or n_ext != 8:
            raise AssertionError("unexpected counts for (1,2,1)")
        if val:
            t121 = t121 + 1
        else:
            f121 = f121 + 1

    # 4. Targeted (m=2, n=1, r=2) formulas incl. 3-DNF (48 linear extensions, 8 extensions each).
    formulas_212 = [
        lambda z, x, y: ((z[0] == x[0]) and (y[0] == 0)) or ((z[0] == x[0]) and (y[0] == 1)),
        lambda z, x, y: ((z[0] == 1) and (x[0] == 1) and (y[1] == 0))
        or ((z[0] == 0) and (x[0] == 0))
        or ((z[1] == 1) and (y[0] == 1)),
        lambda z, x, y: ((z[0] == z[1]) and (x[0] == 1)) or ((z[0] != z[1]) and (x[0] == 0)),
        lambda z, x, y: (z[0] == 0) or ((x[0] == y[0]) and (y[1] == 1)),
    ]
    t212 = 0
    f212 = 0
    for fn in formulas_212:
        val, n_ord, n_ext = check_instance(2, 1, 2, fn)
        if n_ord != 48 or n_ext != 8:
            raise AssertionError("unexpected counts for (2,1,2)")
        if val:
            t212 = t212 + 1
        else:
            f212 = f212 + 1

    # 5. Adversarial (m=2, n=2, r=1) formulas (576 linear extensions, 16 extensions each).
    formulas_221 = [
        # 3-DNF (TRUE): forall z exists x such that one disjunct holds for all y.
        lambda z, x, y: ((z[0] == x[0]) and (z[1] == x[1]) and (y[0] == 0))
        or ((z[0] == x[0]) and (z[1] == x[1]) and (y[0] == 1)),
        # 3-DNF (FALSE): y=0 blocks when z0=z1=1.
        lambda z, x, y: ((z[0] == 0) and (x[0] == 1))
        or ((z[1] == 0) and (x[1] == 1))
        or ((z[0] == 1) and (z[1] == 1) and (y[0] == 1)),
        # XOR coordinate matching (TRUE).
        lambda z, x, y: (z[0] != x[0]) and (z[1] != x[1]),
        # y kills all x on z0=1,z1=0 (FALSE).
        lambda z, x, y: (z[0] == 0) or (z[1] == 1) or (x[0] == y[0]),
        # Constant True.
        lambda z, x, y: True,
        # Constant False.
        lambda z, x, y: False,
        # Unused z1, x1 and repeated clause (TRUE).
        lambda z, x, y: ((z[0] == x[0]) or (z[0] == x[0])),
        # Unused z1, x1 and y-dependent (FALSE).
        lambda z, x, y: (z[0] == x[0]) and (y[0] == 1),
    ]
    t221 = 0
    f221 = 0
    for fn in formulas_221:
        val, n_ord, n_ext = check_instance(2, 2, 1, fn)
        if n_ord != 576 or n_ext != 16:
            raise AssertionError("unexpected counts for (2,2,1)")
        if val:
            t221 = t221 + 1
        else:
            f221 = f221 + 1

    # 6. Boundary cases: m=0, n=0, r=0, and m=n=r=0.
    edges = [
        (0, 1, 1, lambda z, x, y: x[0] == 1),
        (0, 1, 1, lambda z, x, y: x[0] == y[0]),
        (1, 0, 1, lambda z, x, y: (z[0] == 1) or (y[0] == 0) or (y[0] == 1)),
        (1, 0, 1, lambda z, x, y: z[0] == 1),
        (1, 1, 0, lambda z, x, y: z[0] == x[0]),
        (1, 1, 0, lambda z, x, y: (z[0] == 1) and (x[0] == 1)),
        (0, 0, 0, lambda z, x, y: True),
        (0, 0, 0, lambda z, x, y: False),
    ]
    edge_ok = 0
    for m, n, r, fn in edges:
        check_instance(m, n, r, fn)
        edge_ok = edge_ok + 1

    print(
        audit
        + " | PERM_FILT="
        + str(filt_p)
        + "/"
        + str(total_p)
        + " | QBF111_ALL="
        + str(len(tt_subsets))
        + " TRUE="
        + str(qbf_true_256)
        + " FALSE="
        + str(qbf_false_256)
        + " | QBF211="
        + str(len(formulas_211))
        + " T="
        + str(t211)
        + " F="
        + str(f211)
        + " | QBF121="
        + str(len(formulas_121))
        + " T="
        + str(t121)
        + " F="
        + str(f121)
        + " | QBF212="
        + str(len(formulas_212))
        + " T="
        + str(t212)
        + " F="
        + str(f212)
        + " | QBF221="
        + str(len(formulas_221))
        + " T="
        + str(t221)
        + " F="
        + str(f221)
        + " | EDGES="
        + str(edge_ok)
        + " | ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
