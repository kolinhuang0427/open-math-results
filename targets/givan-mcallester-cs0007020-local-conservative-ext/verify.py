#!/usr/bin/env python3
"""
Independent pure-integer, zero-float, zero-bitwise verification script for:
targets/givan-mcallester-cs0007020-local-conservative-ext

Disproof of the Givan-McAllester (arXiv:cs/0007020v2, Sec. 8, p. 20)
conjecture that every rule set R with polynomial-time decidable inference
relation admits a local conservative extension.
"""

import ast
import sys


# ---------------------------------------------------------------------------
# AST self-audit: enforce imports == {'ast', 'sys'}, no floats, no division/
# mod/bitwise operators, only Add/Sub/Mult in ast.BinOp.
# ---------------------------------------------------------------------------
def ast_audit_self():
    path = __file__
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    imports = set()
    allowed_binops = (ast.Add, ast.Sub, ast.Mult)
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            imports.add(node.module)
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise AssertionError(f"Disallowed constant type: {type(node.value)}")
        elif isinstance(node, ast.BinOp):
            if not isinstance(node.op, allowed_binops):
                raise AssertionError(f"Disallowed BinOp: {type(node.op).__name__}")
        elif isinstance(node, ast.AugAssign):
            if not isinstance(node.op, allowed_binops):
                raise AssertionError(f"Disallowed AugAssign: {type(node.op).__name__}")
        elif isinstance(node, ast.UnaryOp):
            if isinstance(node.op, ast.Invert):
                raise AssertionError(f"Disallowed UnaryOp: {type(node.op).__name__}")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in ("float", "eval", "exec", "complex"):
                raise AssertionError(f"Disallowed call: {node.func.id}")
    if imports != {"ast", "sys"}:
        raise AssertionError(f"Unexpected imports: {sorted(imports)}")
    return len(list(ast.walk(tree)))


# ---------------------------------------------------------------------------
# Pure-integer F2 linear algebra (no %, no bitwise ^ / & / |)
# ---------------------------------------------------------------------------
def f2_add_scalar(a, b):
    if a == 0:
        return b
    if b == 0:
        return 1
    return 0


def f2_add_vec(u, v):
    return tuple(f2_add_scalar(a, b) for a, b in zip(u, v))


def f2_is_zero(u):
    for x in u:
        if x != 0:
            return False
    return True


def f2_rref_basis(rows, dim):
    """Return list of (pivot_col, row_tuple) in row-echelon form over F2."""
    basis = []
    for raw in rows:
        vec = list(raw)
        for pcol, brow in basis:
            if vec[pcol] == 1:
                vec = [f2_add_scalar(vec[i], brow[i]) for i in range(dim)]
        pcol = -1
        for i in range(dim):
            if vec[i] == 1:
                pcol = i
                break
        if pcol != -1:
            tvec = tuple(vec)
            # Reduce existing basis rows for uniqueness (not strictly needed)
            new_basis = []
            for epcol, ebrow in basis:
                if ebrow[pcol] == 1:
                    ebrow = tuple(f2_add_scalar(ebrow[i], tvec[i]) for i in range(dim))
                new_basis.append((epcol, ebrow))
            new_basis.append((pcol, tvec))
            new_basis.sort(key=lambda pair: pair[0])
            basis = new_basis
    return basis


def f2_in_span(target, basis, dim):
    vec = list(target)
    for pcol, brow in basis:
        if vec[pcol] == 1:
            vec = [f2_add_scalar(vec[i], brow[i]) for i in range(dim)]
    return f2_is_zero(vec)


# ---------------------------------------------------------------------------
# Terms, ground Horn atoms, literal Definition-2 derivation checker for R
# ---------------------------------------------------------------------------
ZERO = ("0",)
ONE = ("1",)


def plus(a, b):
    return ("+", a, b)


def collect_generators(term, out):
    tag = term[0]
    if tag == "0":
        return
    if tag == "+":
        collect_generators(term[1], out)
        collect_generators(term[2], out)
        return
    out.add(term)


def term_vec(term, gen_index, dim):
    tag = term[0]
    if tag == "0":
        return (0,) * dim
    if tag == "+":
        return f2_add_vec(term_vec(term[1], gen_index, dim), term_vec(term[2], gen_index, dim))
    idx = gen_index[term]
    return tuple(1 if i == idx else 0 for i in range(dim))


def decide_R(sigma, phi):
    """Exact polynomial-time decision procedure from Claim 1.1."""
    pred = phi[0]
    if pred not in ("eq", "BAD"):
        return phi in sigma
    if pred == "BAD" and phi in sigma:
        return True
    gens = {ONE}
    for atom in sigma:
        if atom[0] == "eq":
            collect_generators(atom[1], gens)
            collect_generators(atom[2], gens)
        elif atom[0] in ("E0", "E1"):
            collect_generators(atom[1], gens)
            collect_generators(atom[2], gens)
            collect_generators(atom[3], gens)
    if pred == "eq":
        collect_generators(phi[1], gens)
        collect_generators(phi[2], gens)
    gen_list = sorted(gens)
    gen_index = {g: i for i, g in enumerate(gen_list)}
    dim = len(gen_list)
    e1 = term_vec(ONE, gen_index, dim)
    rows = []
    for atom in sigma:
        if atom[0] == "eq":
            rows.append(f2_add_vec(term_vec(atom[1], gen_index, dim), term_vec(atom[2], gen_index, dim)))
        elif atom[0] == "E0":
            s12 = f2_add_vec(term_vec(atom[1], gen_index, dim), term_vec(atom[2], gen_index, dim))
            rows.append(f2_add_vec(s12, term_vec(atom[3], gen_index, dim)))
        elif atom[0] == "E1":
            s12 = f2_add_vec(term_vec(atom[1], gen_index, dim), term_vec(atom[2], gen_index, dim))
            s123 = f2_add_vec(s12, term_vec(atom[3], gen_index, dim))
            rows.append(f2_add_vec(s123, e1))
    basis = f2_rref_basis(rows, dim)
    if pred == "BAD":
        return f2_in_span(e1, basis, dim)
    target = f2_add_vec(term_vec(phi[1], gen_index, dim), term_vec(phi[2], gen_index, dim))
    return f2_in_span(target, basis, dim)


def subst_term(t, env):
    if t[0] == "var":
        return env[t[1]]
    if t[0] == "+":
        return plus(subst_term(t[1], env), subst_term(t[2], env))
    return t


def subst_atom(atom, env):
    return (atom[0],) + tuple(subst_term(arg, env) for arg in atom[1:])


def var(name):
    return ("var", name)


RULES_R = {
    1: ([], ("eq", var("x"), var("x"))),
    2: ([("eq", var("x"), var("y"))], ("eq", var("y"), var("x"))),
    3: ([("eq", var("x"), var("y")), ("eq", var("y"), var("z"))], ("eq", var("x"), var("z"))),
    4: ([("eq", var("x"), var("xp")), ("eq", var("y"), var("yp"))],
        ("eq", plus(var("x"), var("y")), plus(var("xp"), var("yp")))),
    5: ([], ("eq", plus(plus(var("x"), var("y")), var("z")), plus(var("x"), plus(var("y"), var("z"))))),
    6: ([], ("eq", plus(var("x"), var("y")), plus(var("y"), var("x")))),
    7: ([], ("eq", plus(var("x"), ZERO), var("x"))),
    8: ([], ("eq", plus(var("x"), var("x")), ZERO)),
    9: ([("E0", var("x"), var("y"), var("z"))], ("eq", plus(plus(var("x"), var("y")), var("z")), ZERO)),
    10: ([("E1", var("x"), var("y"), var("z"))], ("eq", plus(plus(var("x"), var("y")), var("z")), ONE)),
    11: ([("eq", ZERO, ONE)], ("BAD",)),
}


def check_derivation(sigma, rules, steps, goal):
    """Literal Definition-2 verifier: each step is (rule_id, env)."""
    known = set(sigma)
    last = None
    for rule_id, env in steps:
        ants, head = rules[rule_id]
        for a in ants:
            ga = subst_atom(a, env)
            if ga not in known:
                raise AssertionError(f"Antecedent not yet derived for rule {rule_id}: {ga}")
        gh = subst_atom(head, env)
        known.add(gh)
        last = gh
    if last != goal:
        raise AssertionError(f"Goal mismatch: last={last}, expected={goal}")
    return True


def build_R_derivation_helpers():
    """Construct exact Horn derivations for L1, L2, L3, L4, L5."""
    def d_l1(t):
        # eq(0 + t, t)
        return [
            (6, {"x": ZERO, "y": t}),
            (7, {"x": t}),
            (3, {"x": plus(ZERO, t), "y": plus(t, ZERO), "z": t}),
        ]

    def d_l2(s, t, u):
        # eq(s + (t + u), t + (s + u))
        st_u = plus(plus(s, t), u)
        ts_u = plus(plus(t, s), u)
        s_tu = plus(s, plus(t, u))
        t_su = plus(t, plus(s, u))
        return [
            (5, {"x": s, "y": t, "z": u}),
            (2, {"x": st_u, "y": s_tu}),
            (6, {"x": s, "y": t}),
            (1, {"x": u}),
            (4, {"x": plus(s, t), "xp": plus(t, s), "y": u, "yp": u}),
            (5, {"x": t, "y": s, "z": u}),
            (3, {"x": s_tu, "y": st_u, "z": ts_u}),
            (3, {"x": s_tu, "y": ts_u, "z": t_su}),
        ]

    def d_l3(s, t):
        # eq(s + (s + t), t)
        ss_t = plus(plus(s, s), t)
        s_st = plus(s, plus(s, t))
        z_t = plus(ZERO, t)
        steps = [
            (5, {"x": s, "y": s, "z": t}),
            (2, {"x": ss_t, "y": s_st}),
            (8, {"x": s}),
            (1, {"x": t}),
            (4, {"x": plus(s, s), "xp": ZERO, "y": t, "yp": t}),
        ]
        steps.extend(d_l1(t))
        steps.append((3, {"x": s_st, "y": ss_t, "z": z_t}))
        steps.append((3, {"x": s_st, "y": z_t, "z": t}))
        return steps

    def norm_f(fs):
        if not fs:
            return ZERO
        s = sorted(fs)
        res = ZERO
        i = len(s) - 1
        while i >= 0:
            res = plus(s[i], res)
            i = i - 1
        return res

    def symdiff(a, b):
        return a.symmetric_difference(b)

    def d_l4(u, fs):
        # eq(u + norm(fs), norm(fs triangle {u}))
        if not fs:
            return [(1, {"x": plus(u, ZERO)})]
        s = sorted(fs)
        u1 = s[0]
        f1 = frozenset(s[1:])
        nf = norm_f(fs)
        nf1 = norm_f(f1)
        if u < u1:
            return [(1, {"x": plus(u, nf)})]
        if u == u1:
            return d_l3(u1, nf1)
        steps = d_l2(u, u1, nf1)
        steps.extend(d_l4(u, f1))
        n_target1 = norm_f(symdiff(f1, frozenset([u])))
        n_target = norm_f(symdiff(fs, frozenset([u])))
        steps.append((1, {"x": u1}))
        steps.append((4, {"x": u1, "xp": u1, "y": plus(u, nf1), "yp": n_target1}))
        steps.append((3, {"x": plus(u, nf), "y": plus(u1, plus(u, nf1)), "z": n_target}))
        return steps

    def d_l5(fa, fb):
        # eq(norm(fa) + norm(fb), norm(fa triangle fb))
        if not fa:
            return d_l1(norm_f(fb))
        s = sorted(fa)
        u1 = s[0]
        f1 = frozenset(s[1:])
        nfa = norm_f(fa)
        nf1 = norm_f(f1)
        nfb = norm_f(fb)
        n1b = norm_f(symdiff(f1, fb))
        nab = norm_f(symdiff(fa, fb))
        steps = [(5, {"x": u1, "y": nf1, "z": nfb})]
        steps.extend(d_l5(f1, fb))
        steps.append((1, {"x": u1}))
        steps.append((4, {"x": u1, "xp": u1, "y": plus(nf1, nfb), "yp": n1b}))
        steps.extend(d_l4(u1, symdiff(f1, fb)))
        steps.append((3, {"x": plus(nfa, nfb), "y": plus(u1, plus(nf1, nfb)), "z": plus(u1, n1b)}))
        steps.append((3, {"x": plus(nfa, nfb), "y": plus(u1, n1b), "z": nab}))
        return steps

    return d_l1, d_l2, d_l3, d_l4, d_l5, norm_f, symdiff


# ---------------------------------------------------------------------------
# Step 1: Verify soundness of RULES_R on quotient F2 model + explicit L1-L5
# ---------------------------------------------------------------------------
def verify_rules_and_normalization():
    # All 8 vectors of F2^3
    vecs = [(a, b, c) for a in (0, 1) for b in (0, 1) for c in (0, 1)]
    # Check rules 1-8 on F2^3 modulo span({(1, 0, 1)}) (a non-trivial quotient)
    w_basis = f2_rref_basis([(1, 0, 1)], 3)

    def eq_m(u, v):
        return f2_in_span(f2_add_vec(u, v), w_basis, 3)

    # Rule 1
    for x in vecs:
        assert eq_m(x, x)
    # Rule 2
    for x in vecs:
        for y in vecs:
            if eq_m(x, y):
                assert eq_m(y, x)
    # Rule 3
    for x in vecs:
        for y in vecs:
            for z in vecs:
                if eq_m(x, y) and eq_m(y, z):
                    assert eq_m(x, z)
    # Rule 4
    for x in vecs:
        for xp in vecs:
            if not eq_m(x, xp):
                continue
            for y in vecs:
                for yp in vecs:
                    if eq_m(y, yp):
                        assert eq_m(f2_add_vec(x, y), f2_add_vec(xp, yp))
    # Rule 5 (all 512 triples)
    for x in vecs:
        for y in vecs:
            for z in vecs:
                assert eq_m(f2_add_vec(f2_add_vec(x, y), z), f2_add_vec(x, f2_add_vec(y, z)))
    # Rule 6, 7, 8
    zvec = (0, 0, 0)
    for x in vecs:
        assert eq_m(f2_add_vec(x, zvec), x)
        assert eq_m(f2_add_vec(x, x), zvec)
        for y in vecs:
            assert eq_m(f2_add_vec(x, y), f2_add_vec(y, x))

    # Literal Definition-2 verification of L1-L5 on concrete generators
    d_l1, d_l2, d_l3, d_l4, d_l5, norm_f, symdiff = build_R_derivation_helpers()
    ga, gb, gc = ("a",), ("b",), ("c",)
    check_derivation(set(), RULES_R, d_l1(ga), ("eq", plus(ZERO, ga), ga))
    check_derivation(set(), RULES_R, d_l2(ga, gb, gc),
                     ("eq", plus(ga, plus(gb, gc)), plus(gb, plus(ga, gc))))
    check_derivation(set(), RULES_R, d_l3(ga, gb), ("eq", plus(ga, plus(ga, gb)), gb))
    # Check L5 on all pairs of subsets of {a, b, c} (64 pairs)
    elems = [ga, gb, gc]
    subsets = []
    for mask in range(8):
        fs = set()
        if mask == 1 or mask == 3 or mask == 5 or mask == 7:
            fs.add(ga)
        if mask == 2 or mask == 3 or mask == 6 or mask == 7:
            fs.add(gb)
        if mask == 4 or mask == 5 or mask == 6 or mask == 7:
            fs.add(gc)
        subsets.append(frozenset(fs))
    l5_count = 0
    for fa in subsets:
        for fb in subsets:
            steps = d_l5(fa, fb)
            goal = ("eq", plus(norm_f(fa), norm_f(fb)), norm_f(symdiff(fa, fb)))
            check_derivation(set(), RULES_R, steps, goal)
            l5_count = l5_count + 1
    assert l5_count == 64

    # Test mixed (eq, E0, E1, +) instances of decide_R
    sig_mix = {
        ("eq", ga, plus(gb, gc)),
        ("E0", ga, gb, ("d",)),
        ("E1", gc, ("d",), ZERO),
    }
    # ga=gb+gc and ga+gb+d=0 => gc+d=0; combined with gc+d+0=1 => 0=1 => BAD!
    assert decide_R(sig_mix, ("BAD",)) is True
    assert decide_R(sig_mix, ("eq", ZERO, ONE)) is True

    # Non-derivable case: extra variable f, plus uncoupled E0/E1, plus extra predicate Q
    sig_ok = {
        ("eq", ga, plus(gb, gc)),
        ("E0", ga, gb, ("d",)),
        ("E1", gc, ("d",), ("f",)),
        ("Q", ga),
    }
    assert decide_R(sig_ok, ("BAD",)) is False
    assert decide_R(sig_ok, ("eq", ("f",), ONE)) is True  # ga+gb+d=0 and ga=gb+gc => gc+d=0 => f=1
    assert decide_R(sig_ok, ("eq", ga, gb)) is False
    assert decide_R(sig_ok, ("E0", gb, ga, ("d",))) is False  # E0 not in sigma
    assert decide_R(sig_ok, ("Q", ga)) is True
    assert decide_R(sig_ok, ("Q", gb)) is False
    # Check extra non-congruent function symbol g: eq(a, b) does NOT imply eq(g(a), g(b))
    sig_g = {("eq", ga, gb)}
    assert decide_R(sig_g, ("eq", ("g", ga), ("g", gb))) is False
    assert decide_R(sig_g, ("eq", ("g", ga), ("g", ga))) is True
    # BAD directly in sigma
    assert decide_R({("BAD",)}, ("BAD",)) is True
    # eq(0, 1) does NOT explode to arbitrary eq(a, b)
    assert decide_R({("eq", ZERO, ONE)}, ("BAD",)) is True
    assert decide_R({("eq", ZERO, ONE)}, ("eq", ga, gb)) is False
    return l5_count


# ---------------------------------------------------------------------------
# Step 2: Construct G_n and verify Lemma 2.1 & Lemma 2.2
# ---------------------------------------------------------------------------
def build_Gn(n):
    """Build simple 3-regular connected graph G_n on n*(n-1) vertices."""
    if n < 4:
        raise AssertionError("n must be >= 4")
    verts = [(u, j) for u in range(n) for j in range(n - 1)]
    edges = []
    edge_set = set()
    adj = {v: [] for v in verts}

    def add_edge(v1, v2, is_cycle, cluster):
        if v1 == v2:
            raise AssertionError(f"Self-loop at {v1}")
        key = (v1, v2) if v1 < v2 else (v2, v1)
        if key in edge_set:
            raise AssertionError(f"Parallel edge {key}")
        eid = len(edges)
        edges.append((key[0], key[1], is_cycle, cluster))
        edge_set.add(key)
        adj[v1].append((v2, eid))
        adj[v2].append((v1, eid))

    # Cycle edges
    for u in range(n):
        for j in range(n - 1):
            nxt = j + 1
            if nxt == n - 1:
                nxt = 0
            add_edge((u, j), (u, nxt), True, u)

    # Inter-cycle edges: for u < w, connect (u, w - 1) to (w, u)
    for u in range(n):
        for w in range(u + 1, n):
            add_edge((u, w - 1), (w, u), False, -1)

    expected_v = n * (n - 1)
    assert len(verts) == expected_v
    assert 2 * len(edges) == 3 * len(verts)
    for v in verts:
        assert len(adj[v]) == 3
    return verts, edges, adj


def components_without(verts, adj, deleted_set):
    """Return list of connected components (as sets of vertices) of G_n - deleted_set."""
    seen = set()
    comps = []
    for v in verts:
        if v in seen:
            continue
        stack = [v]
        seen.add(v)
        comp = {v}
        while stack:
            cur = stack.pop()
            for nb, eid in adj[cur]:
                if eid not in deleted_set and nb not in seen:
                    seen.add(nb)
                    comp.add(nb)
                    stack.append(nb)
        comps.append(comp)
    return comps


def giant_component(verts, adj, deleted_set):
    comps = components_without(verts, adj, deleted_set)
    big = [c for c in comps if 2 * len(c) > len(verts)]
    if len(big) != 1:
        raise AssertionError(f"Expected unique giant component, got {[len(c) for c in comps]}")
    return big[0]


def find_path(adj, start, goal, forbidden_edges):
    """BFS path (list of edge ids) from start to goal avoiding forbidden_edges."""
    if start == goal:
        return []
    parent = {start: None}
    queue = [start]
    head = 0
    while head < len(queue):
        cur = queue[head]
        head = head + 1
        for nb, eid in adj[cur]:
            if eid in forbidden_edges or nb in parent:
                continue
            parent[nb] = (cur, eid)
            if nb == goal:
                path = []
                x = goal
                while parent[x] is not None:
                    prev, peid = parent[x]
                    path.append(peid)
                    x = prev
                path.reverse()
                return path
            queue.append(nb)
    raise AssertionError(f"No path from {start} to {goal}")


def check_defect_witness(verts, edges, adj, s_edges, alpha, v0, vstar, beta):
    giant = giant_component(verts, adj, s_edges)
    assert vstar in giant and vstar != v0
    for eid in s_edges:
        assert beta[eid] == alpha[eid]
    for v in verts:
        parity = 0
        for _, eid in adj[v]:
            parity = f2_add_scalar(parity, beta[eid])
        expected = 1 if (v == v0 or v == vstar) else 0
        assert parity == expected, f"Parity mismatch at {v}: got {parity}, expected {expected}"


def make_initial_witness(verts, edges, adj, v0):
    vstar = verts[1]
    assert vstar != v0
    path = find_path(adj, v0, vstar, set())
    beta = [0] * len(edges)
    for eid in path:
        beta[eid] = 1
    check_defect_witness(verts, edges, adj, set(), {}, v0, vstar, beta)
    return vstar, beta


def extend_witness(verts, edges, adj, s_edges, alpha, v0, vstar, beta, new_eid):
    assert new_eid not in s_edges
    t_edges = s_edges.union({new_eid})
    c_s = giant_component(verts, adj, s_edges)
    c_t = giant_component(verts, adj, t_edges)
    assert c_t.issubset(c_s)
    if vstar in c_t:
        beta_new = list(beta)
        vstar_new = vstar
    else:
        vstar_new = None
        for v in sorted(c_t):
            if v != v0:
                vstar_new = v
                break
        assert vstar_new is not None
        path = find_path(adj, vstar, vstar_new, s_edges)
        beta_new = list(beta)
        for eid in path:
            assert eid not in s_edges
            beta_new[eid] = 1 - beta_new[eid]
    alpha_new = dict(alpha)
    alpha_new[new_eid] = beta_new[new_eid]
    check_defect_witness(verts, edges, adj, t_edges, alpha_new, v0, vstar_new, beta_new)
    return t_edges, alpha_new, vstar_new, beta_new


def build_sigma_G(verts, adj, v0):
    sigma = {("eq", ZERO, ZERO), ("eq", ONE, ONE), ("eq", plus(ZERO, ZERO), ZERO)}
    for v in verts:
        eids = sorted(eid for _, eid in adj[v])
        assert len(eids) == 3
        ec = tuple(("e" + str(e),) for e in eids)
        pred = "E1" if v == v0 else "E0"
        sigma.add((pred, ec[0], ec[1], ec[2]))
    return sigma


def build_sigma_B():
    sigma = {("eq", ZERO, ZERO), ("eq", ONE, ONE), ("eq", plus(ZERO, ZERO), ZERO)}
    bits = [ZERO, ONE]
    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1):
                s = f2_add_scalar(f2_add_scalar(a, b), c)
                pred = "E0" if s == 0 else "E1"
                sigma.add((pred, bits[a], bits[b], bits[c]))
    return sigma


def verify_sigma_G_derivation_explicit():
    """Verify literal Definition-2 derivation of Sigma_{G_4} |-_R BAD."""
    verts, edges, adj = build_Gn(4)
    v0 = (0, 0)
    sigma_g = build_sigma_G(verts, adj, v0)
    d_l1, d_l2, d_l3, d_l4, d_l5, norm_f, symdiff = build_R_derivation_helpers()

    steps = []
    acc_fs = frozenset()
    for v in verts:
        eids = sorted(eid for _, eid in adj[v])
        e1, e2, e3 = ("e" + str(eids[0]),), ("e" + str(eids[1]),), ("e" + str(eids[2]),)
        raw_sum = plus(plus(e1, e2), e3)
        v_fs = frozenset([e1, e2, e3])
        if v == v0:
            steps.append((10, {"x": e1, "y": e2, "z": e3}))
            # Convert eq(raw_sum, 1) to eq(raw_sum + 1, 0)
            steps.append((1, {"x": ONE}))
            steps.append((4, {"x": raw_sum, "xp": ONE, "y": ONE, "yp": ONE}))
            steps.append((8, {"x": ONE}))
            steps.append((3, {"x": plus(raw_sum, ONE), "y": plus(ONE, ONE), "z": ZERO}))
            term_v = plus(raw_sum, ONE)
            v_fs = v_fs.union({ONE})
        else:
            steps.append((9, {"x": e1, "y": e2, "z": e3}))
            term_v = raw_sum
        # Normalize term_v to norm_f(v_fs) using L5
        # Each single generator u satisfies eq(u, u + 0) by Rule 7 + Rule 2.
        steps.append((7, {"x": e1}))
        steps.append((2, {"x": plus(e1, ZERO), "y": e1}))
        steps.append((7, {"x": e2}))
        steps.append((2, {"x": plus(e2, ZERO), "y": e2}))
        steps.append((7, {"x": e3}))
        steps.append((2, {"x": plus(e3, ZERO), "y": e3}))
        steps.append((4, {"x": e1, "xp": norm_f(frozenset([e1])), "y": e2, "yp": norm_f(frozenset([e2]))}))
        steps.extend(d_l5(frozenset([e1]), frozenset([e2])))
        steps.append((3, {"x": plus(e1, e2), "y": plus(norm_f(frozenset([e1])), norm_f(frozenset([e2]))), "z": norm_f(frozenset([e1, e2]))}))
        steps.append((4, {"x": plus(e1, e2), "xp": norm_f(frozenset([e1, e2])), "y": e3, "yp": norm_f(frozenset([e3]))}))
        steps.extend(d_l5(frozenset([e1, e2]), frozenset([e3])))
        steps.append((3, {"x": raw_sum, "y": plus(norm_f(frozenset([e1, e2])), norm_f(frozenset([e3]))), "z": norm_f(frozenset([e1, e2, e3]))}))
        if v == v0:
            steps.append((7, {"x": ONE}))
            steps.append((2, {"x": plus(ONE, ZERO), "y": ONE}))
            steps.append((4, {"x": raw_sum, "xp": norm_f(frozenset([e1, e2, e3])), "y": ONE, "yp": norm_f(frozenset([ONE]))}))
            steps.extend(d_l5(frozenset([e1, e2, e3]), frozenset([ONE])))
            steps.append((3, {"x": term_v, "y": plus(norm_f(frozenset([e1, e2, e3])), norm_f(frozenset([ONE]))), "z": norm_f(v_fs)}))
        steps.append((2, {"x": term_v, "y": norm_f(v_fs)}))
        steps.append((3, {"x": norm_f(v_fs), "y": term_v, "z": ZERO}))

        # Accumulate into acc_fs
        if not acc_fs:
            acc_fs = v_fs
        else:
            new_fs = symdiff(acc_fs, v_fs)
            steps.append((4, {"x": norm_f(acc_fs), "xp": ZERO, "y": norm_f(v_fs), "yp": ZERO}))
            steps.append((7, {"x": ZERO}))
            steps.append((3, {"x": plus(norm_f(acc_fs), norm_f(v_fs)), "y": plus(ZERO, ZERO), "z": ZERO}))
            steps.extend(d_l5(acc_fs, v_fs))
            steps.append((2, {"x": plus(norm_f(acc_fs), norm_f(v_fs)), "y": norm_f(new_fs)}))
            steps.append((3, {"x": norm_f(new_fs), "y": plus(norm_f(acc_fs), norm_f(v_fs)), "z": ZERO}))
            acc_fs = new_fs

    assert acc_fs == frozenset([ONE]), f"Expected only ONE left, got {acc_fs}"
    # acc_fs == {1}, so we have derived eq(1 + 0, 0)
    steps.append((7, {"x": ONE}))
    steps.append((2, {"x": plus(ONE, ZERO), "y": ONE}))
    steps.append((3, {"x": ONE, "y": plus(ONE, ZERO), "z": ZERO}))
    steps.append((2, {"x": ONE, "y": ZERO}))
    steps.append((11, {}))
    check_derivation(sigma_g, RULES_R, steps, ("BAD",))
    return len(steps)


def verify_graphs_and_game():
    total_subsets_checked = 0
    for k_val in (0, 1, 2):
        n = 2 * k_val + 4
        verts, edges, adj = build_Gn(n)
        v0 = (0, 0)
        # Check Lemma 2.1(2) exhaustively for all |S| <= k_val
        m = len(edges)
        min_giant = len(verts)
        if k_val == 0:
            g = giant_component(verts, adj, set())
            assert len(g) == len(verts)
            min_giant = len(g)
            total_subsets_checked = total_subsets_checked + 1
        elif k_val == 1:
            g0 = giant_component(verts, adj, set())
            assert len(g0) == len(verts)
            total_subsets_checked = total_subsets_checked + 1
            for e1 in range(m):
                g1 = giant_component(verts, adj, {e1})
                assert g1.issubset(g0) and len(g1) >= (k_val + 4) * (n - 1)
                if len(g1) < min_giant:
                    min_giant = len(g1)
                total_subsets_checked = total_subsets_checked + 1
        elif k_val == 2:
            g0 = giant_component(verts, adj, set())
            assert len(g0) == len(verts)
            total_subsets_checked = total_subsets_checked + 1
            g1_list = []
            for e1 in range(m):
                g1 = giant_component(verts, adj, {e1})
                assert g1.issubset(g0) and len(g1) >= (k_val + 4) * (n - 1)
                if len(g1) < min_giant:
                    min_giant = len(g1)
                g1_list.append(g1)
                total_subsets_checked = total_subsets_checked + 1
            for e1 in range(m):
                for e2 in range(e1 + 1, m):
                    g2 = giant_component(verts, adj, {e1, e2})
                    assert g2.issubset(g1_list[e1]) and g2.issubset(g1_list[e2]) and len(g2) >= (k_val + 4) * (n - 1)
                    if len(g2) < min_giant:
                        min_giant = len(g2)
                    total_subsets_checked = total_subsets_checked + 1
        assert min_giant >= (k_val + 4) * (n - 1)
        # Check decide_R on Sigma_{G_n}
        sig_g = build_sigma_G(verts, adj, v0)
        assert decide_R(sig_g, ("BAD",)) is True

    # Also verify G_10 (K=3, n=10: |V|=90, |E|=135) structural + defect-flipping game
    verts10, edges10, adj10 = build_Gn(10)
    assert len(verts10) == 90 and len(edges10) == 135
    assert len(giant_component(verts10, adj10, set())) == len(verts10)
    v0 = (0, 0)
    assert decide_R(build_sigma_G(verts10, adj10, v0), ("BAD",)) is True

    # Force the defect-flipping branch explicitly on G_10:
    # start with vstar = verts10[1] = (0, 1); delete all 3 edges incident to vstar so vstar leaves giant!
    vstar, beta = make_initial_witness(verts10, edges10, adj10, v0)
    inc = sorted(eid for _, eid in adj10[vstar])
    assert len(inc) == 3
    s_cur = set()
    a_cur = {}
    forced_flips = 0
    for eid in inc:
        g_before = giant_component(verts10, adj10, s_cur)
        g_after = giant_component(verts10, adj10, s_cur.union({eid}))
        if vstar in g_before and vstar not in g_after:
            forced_flips = forced_flips + 1
        s_cur, a_cur, vstar, beta = extend_witness(verts10, edges10, adj10, s_cur, a_cur, v0, vstar, beta, eid)
    assert forced_flips >= 1
    # Verify (P4) at isolated vertex (0, 1) (not v0, so sum mod 2 == 0)
    p_iso = f2_add_scalar(f2_add_scalar(a_cur[inc[0]], a_cur[inc[1]]), a_cur[inc[2]])
    assert p_iso == 0
    # And isolate v0 = (0, 0) from scratch to verify (P4) at v0 (sum mod 2 == 1)
    vstar0, beta0 = make_initial_witness(verts10, edges10, adj10, v0)
    inc0 = sorted(eid for _, eid in adj10[v0])
    s0, a0 = set(), {}
    for eid in inc0:
        s0, a0, vstar0, beta0 = extend_witness(verts10, edges10, adj10, s0, a0, v0, vstar0, beta0, eid)
    p_v0 = f2_add_scalar(f2_add_scalar(a0[inc0[0]], a0[inc0[1]]), a0[inc0[2]])
    assert p_v0 == 1

    # Verify Sigma_B
    sig_b = build_sigma_B()
    assert len(sig_b) == 11  # 3 in Sigma_0 + 4 in E0 + 4 in E1
    assert decide_R(sig_b, ("BAD",)) is False
    assert decide_R(sig_b, ("eq", ZERO, ONE)) is False
    return total_subsets_checked, forced_flips


# ---------------------------------------------------------------------------
# Step 3: End-to-end check of Claim 2.3 transport on a width-3 toy local rule set
# ---------------------------------------------------------------------------
def verify_claim_2_3_transport():
    # Toy constant-free rule set R_toy (using '+' in rule 5, max 3 vars per clause,
    # not conservative over R) deriving binary/nullary properties of E0/E1/eq facts.
    r_toy = {
        1: ([("E0", var("x"), var("y"), var("z"))], ("P", var("x"), var("y"))),
        2: ([("E1", var("x"), var("y"), var("z"))], ("Q", var("x"), var("y"))),
        3: ([("P", var("x"), var("y")), ("P", var("y"), var("z"))], ("R", var("x"), var("z"))),
        4: ([("eq", var("x"), var("y"))], ("S", var("x"), var("y"))),
        5: ([("S", plus(var("x"), var("y")), var("z"))], ("T", var("x"), var("z"))),
        6: ([("R", var("x"), var("y")), ("Q", var("y"), var("x"))], ("BAD",)),
    }
    # Check max distinct variables in R_toy is 3, so K = 3, n = 10
    verts, edges, adj = build_Gn(10)
    v0 = (0, 0)
    sig_g = build_sigma_G(verts, adj, v0)
    sig_b = build_sigma_B()

    # Build a small local derivation in R_toy over Y = {0, 1, 0+0} U E
    e_v0 = sorted(eid for _, eid in adj[v0])
    # Pick a neighbor w of v0 sharing e_v0[0]
    w = None
    for nb, eid in adj[v0]:
        if eid == e_v0[0]:
            w = nb
            break
    e_w = sorted(eid for _, eid in adj[w])
    c_e0 = ("e" + str(e_v0[0]),)
    c_e1 = ("e" + str(e_v0[1]),)
    c_e2 = ("e" + str(e_v0[2]),)
    c_w0 = ("e" + str(e_w[0]),)
    c_w1 = ("e" + str(e_w[1]),)
    c_w2 = ("e" + str(e_w[2]),)

    toy_steps = [
        (4, {"x": plus(ZERO, ZERO), "y": ZERO}),      # S(0+0, 0)
        (5, {"x": ZERO, "y": ZERO, "z": ZERO}),       # T(0, 0)
        (2, {"x": c_e0, "y": c_e1, "z": c_e2}),       # Q(e0, e1) from E1 at v0
        (1, {"x": c_w0, "y": c_w1, "z": c_w2}),       # P(w0, w1) from E0 at w
    ]
    # Check toy_steps is a valid local derivation from sig_g
    check_derivation(sig_g, r_toy, toy_steps, ("P", c_w0, c_w1))
    # Verify Claim 2.3 transport: every derived atom maps under any good (S, alpha)
    # to a derivable atom from sig_b in r_toy!
    vstar, beta = make_initial_witness(verts, edges, adj, v0)
    # Extend over union of v0 and w edges (5 distinct edges -> do two separate extensions of size 3 <= K)
    def eval_env_hat(env, alpha_map):
        out = {}
        for k, val in env.items():
            if val in (ZERO, ONE, plus(ZERO, ZERO)):
                out[k] = val
            else:
                out[k] = ONE if alpha_map[int(val[0][1:])] == 1 else ZERO
        return out

    # Step 1 & 2: edges = empty
    check_derivation(sig_b, r_toy, [
        (4, eval_env_hat(toy_steps[0][1], {})),
        (5, eval_env_hat(toy_steps[1][1], {})),
    ], ("T", ZERO, ZERO))

    # Step 3: extend over v0's 3 edges
    s1, a1, vs1, b1 = set(), {}, vstar, beta
    for eid in e_v0:
        s1, a1, vs1, b1 = extend_witness(verts, edges, adj, s1, a1, v0, vs1, b1, eid)
    check_derivation(sig_b, r_toy, [(2, eval_env_hat(toy_steps[2][1], a1))],
                     ("Q", ONE if a1[e_v0[0]] == 1 else ZERO, ONE if a1[e_v0[1]] == 1 else ZERO))

    # Step 4: extend over w's 3 edges
    s2, a2, vs2, b2 = set(), {}, vstar, beta
    for eid in e_w:
        s2, a2, vs2, b2 = extend_witness(verts, edges, adj, s2, a2, v0, vs2, b2, eid)
    check_derivation(sig_b, r_toy, [(1, eval_env_hat(toy_steps[3][1], a2))],
                     ("P", ONE if a2[e_w[0]] == 1 else ZERO, ONE if a2[e_w[1]] == 1 else ZERO))
    return 4


def main():
    ast_nodes = ast_audit_self()
    l5_count = verify_rules_and_normalization()
    deriv_len = verify_sigma_G_derivation_explicit()
    subsets_checked, forced_flips = verify_graphs_and_game()
    toy_steps = verify_claim_2_3_transport()
    print(f"AST_AUDIT_OK nodes={ast_nodes}")
    print(f"RULES_AND_L5_OK l5_pairs={l5_count}")
    print(f"SIGMA_G4_DERIVATION_OK steps={deriv_len}")
    print(f"GRAPHS_AND_GAME_OK subsets_checked={subsets_checked} forced_flips={forced_flips}")
    print(f"CLAIM_2_3_TRANSPORT_OK toy_steps={toy_steps}")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
