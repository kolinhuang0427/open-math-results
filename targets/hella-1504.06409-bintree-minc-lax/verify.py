"""Exact zero-float verifier for scout-3's NEXPTIME-completeness proof of
BinTreeMincLaxSAT and FinBinTreeMincLaxSAT (arXiv:1504.06409v3 / ACM TOCL 2020).

Checks:
1. Strict NNF Minc grammar AST audit (only var, neg, and, or, inc, box, diam;
   NO top/bot/imp; pairwise distinct propositions inside every inclusion atom;
   exactly 1 inclusion atom; exact modal depth n).
2. Exact lax team semantics evaluator & NEXPTIME certificate checker on finite
   binary trees (out-degree 0 or 2) for three n=2 SUCCINCT-3SAT instances:
     - SAT+rep (with repeated-literal clause (x0 v x0 v ~x1))
     - UNSAT (exhaustive over ALL 2^4 = 16 assignments AND all 3^4 = 81 literal picks)
     - UNIQUE (only alpha=(1,0,1,0) works; non-sat alphas tested on 3 picks each)
3. Key Structural Lemma checks (out-degree 2 accepted; out-degree 1 rejected;
   out-degree 4 (>2) duplicate-child tree counterexample breaks uniqueness).
4. Mutation tests (6 mutants):
     - M1: wrong NOT gate in psi_C
     - M2: missing (a v b) in psi_pick (allows (0,0) = skip clause on UNSAT!)
     - M3: drop propagation (x_j -> Box x_j) in gamma_n (allows x0 forgotten at depth 2!)
     - M4: drop inclusion atom (allows false positive on UNSAT!)
     - M5: Box^{n-1} instead of Box^n (depth mismatch)
     - M6: wrong eqClause sign on m=3 (breaks UNIQUE instance)
"""

import ast
import itertools

# ---------------------------------------------------------------------------
# Strict Minc NNF AST (minc.tex L180-196)
# ---------------------------------------------------------------------------

def Var(p):
    return ("var", p)

def Neg(p):
    return ("neg", p)

def And(*fs):
    assert len(fs) >= 1
    res = fs[0]
    for g in fs[1:]:
        res = ("and", res, g)
    return res

def Or(*fs):
    assert len(fs) >= 1
    res = fs[0]
    for g in fs[1:]:
        res = ("or", res, g)
    return res

def Inc(ps, qs):
    assert len(ps) == len(qs) and len(ps) >= 1
    return ("inc", tuple(ps), tuple(qs))

def Box(f):
    return ("box", f)

def Diam(f):
    return ("diam", f)

def BoxN(k, f):
    for _ in range(k):
        f = Box(f)
    return f

def audit_minc_grammar(f):
    """Return (modal_depth, inc_count, prop_set) after checking strict grammar."""
    tag = f[0]
    if tag in ("var", "neg"):
        assert isinstance(f[1], str)
        return 0, 0, {f[1]}
    if tag in ("and", "or"):
        d1, c1, p1 = audit_minc_grammar(f[1])
        d2, c2, p2 = audit_minc_grammar(f[2])
        return max(d1, d2), c1 + c2, p1 | p2
    if tag in ("box", "diam"):
        d, c, p = audit_minc_grammar(f[1])
        return d + 1, c, p
    if tag == "inc":
        ps, qs = f[1], f[2]
        assert len(ps) == len(qs) and len(ps) >= 1
        assert len(set(ps) | set(qs)) == len(ps) + len(qs), "props in inc atom not pairwise distinct"
        return 0, 1, set(ps) | set(qs)
    raise AssertionError(f"forbidden Minc construct: {tag}")

def is_flat(f):
    _, inc_cnt, _ = audit_minc_grammar(f)
    return inc_cnt == 0

def eval_kripke(model, w, f):
    """Exact standard Kripke semantics M, w ||- f (valid for flat formulas)."""
    W, R_adj, V = model
    tag = f[0]
    if tag == "var":
        return w in V.get(f[1], ())
    if tag == "neg":
        return w not in V.get(f[1], ())
    if tag == "and":
        return eval_kripke(model, w, f[1]) and eval_kripke(model, w, f[2])
    if tag == "or":
        return eval_kripke(model, w, f[1]) or eval_kripke(model, w, f[2])
    if tag == "box":
        return all(eval_kripke(model, u, f[1]) for u in R_adj[w])
    if tag == "diam":
        return any(eval_kripke(model, u, f[1]) for u in R_adj[w])
    raise ValueError("eval_kripke called on non-flat formula")

def eval_lax_inc(model, T, f):
    """Exact lax team semantics for an inclusion atom."""
    _, _, V = model
    assert f[0] == "inc"
    ps, qs = f[1], f[2]
    rhs_tuples = {tuple(1 if v in V.get(q, ()) else 0 for q in qs) for v in T}
    for u in T:
        lhs_t = tuple(1 if u in V.get(p, ()) else 0 for p in ps)
        if lhs_t not in rhs_tuples:
            return False
    return True

def verify_lax_certificate(model, root, f, teams_by_path, path=()):
    """Verify the exact self-contained NEXPTIME certificate on binary tree model."""
    W, R_adj, V = model
    T = teams_by_path[path]
    if path == ():
        assert T == {root}
    tag = f[0]
    if tag == "var":
        return all(w in V.get(f[1], ()) for w in T)
    if tag == "neg":
        return all(w not in V.get(f[1], ()) for w in T)
    if tag == "and":
        return (teams_by_path[path + (0,)] == T and teams_by_path[path + (1,)] == T
                and verify_lax_certificate(model, root, f[1], teams_by_path, path + (0,))
                and verify_lax_certificate(model, root, f[2], teams_by_path, path + (1,)))
    if tag == "or":
        T1, T2 = teams_by_path[path + (0,)], teams_by_path[path + (1,)]
        return (T1 | T2 == T
                and verify_lax_certificate(model, root, f[1], teams_by_path, path + (0,))
                and verify_lax_certificate(model, root, f[2], teams_by_path, path + (1,)))
    if tag == "box":
        RT = set()
        for u in T:
            RT.update(R_adj[u])
        return (teams_by_path[path + (0,)] == RT
                and verify_lax_certificate(model, root, f[1], teams_by_path, path + (0,)))
    if tag == "diam":
        Tp = teams_by_path[path + (0,)]
        ok1 = all(any(v in Tp for v in R_adj[u]) for u in T)
        ok2 = all(any(v in R_adj[u] and u in T for u in W) for v in Tp)
        return ok1 and ok2 and verify_lax_certificate(model, root, f[1], teams_by_path, path + (0,))
    if tag == "inc":
        return eval_lax_inc(model, T, f)
    raise ValueError(tag)

def build_auto_cert(model, T, f, out, path=()):
    """Populate exact teams for flat formulas, Box^n, and inc atoms (deterministic)."""
    _, R_adj, _ = model
    out[path] = set(T)
    tag = f[0]
    if tag == "and":
        build_auto_cert(model, T, f[1], out, path + (0,))
        build_auto_cert(model, T, f[2], out, path + (1,))
    elif tag == "or":
        assert is_flat(f)
        T1 = {w for w in T if eval_kripke(model, w, f[1])}
        T2 = {w for w in T if eval_kripke(model, w, f[2])}
        build_auto_cert(model, T1, f[1], out, path + (0,))
        build_auto_cert(model, T2, f[2], out, path + (1,))
    elif tag == "box":
        RT = set()
        for u in T:
            RT.update(R_adj[u])
        build_auto_cert(model, RT, f[1], out, path + (0,))
    elif tag == "diam":
        assert is_flat(f)
        Tp = set()
        for u in T:
            for v in R_adj[u]:
                if eval_kripke(model, v, f[1]):
                    Tp.add(v)
        build_auto_cert(model, Tp, f[1], out, path + (0,))

def check_is_binary_tree(model, root):
    W, R_adj, _ = model
    for w in W:
        assert len(R_adj[w]) in (0, 2), f"node {w} has out-degree {len(R_adj[w])}"
    seen = {root}
    stack = [root]
    while stack:
        u = stack.pop()
        for v in R_adj[u]:
            assert v not in seen, "cycle or shared child"
            seen.add(v)
            stack.append(v)
    assert seen == set(W), "disconnected nodes"
    return True

# ---------------------------------------------------------------------------
# SUCCINCT-3SAT circuit & reduction to theta_C
# ---------------------------------------------------------------------------

def build_clause_circuit(n, clauses):
    gates = []
    def add(g):
        gates.append(g)
        return len(gates) - 1
    in_g = [add(("input", r)) for r in range(n)]
    not_in = [add(("not", in_g[r])) for r in range(n)]
    c0 = add(("const", 0))
    c1 = add(("const", 1))
    minterms = []
    for j in range(1 << n):
        bits = [(j >> r) & 1 for r in range(n)]
        cur = in_g[0] if bits[0] == 1 else not_in[0]
        for r in range(1, n):
            lit = in_g[r] if bits[r] == 1 else not_in[r]
            cur = add(("and", cur, lit))
        minterms.append(cur)
    def make_table(bit_fn):
        ones = [minterms[j] for j in range(1 << n) if bit_fn(clauses[j]) == 1]
        if not ones:
            return c0
        if len(ones) == (1 << n):
            return c1
        cur = ones[0]
        for g in ones[1:]:
            cur = add(("or", cur, g))
        return cur
    out_lits = []
    for m in range(3):
        p_g = make_table(lambda cl, m=m: cl[m][0])
        u_gs = [make_table(lambda cl, m=m, r=r: (cl[m][1] >> r) & 1) for r in range(n)]
        out_lits.append((p_g, u_gs))
    return gates, out_lits

def eval_circuit(gates, out_lits, j_bits):
    vals = []
    for g in gates:
        op = g[0]
        if op == "input":
            vals.append(j_bits[g[1]])
        elif op == "const":
            vals.append(g[1])
        elif op == "not":
            vals.append(1 - vals[g[1]])
        elif op == "and":
            vals.append(1 if vals[g[1]] and vals[g[2]] else 0)
        elif op == "or":
            vals.append(1 if vals[g[1]] or vals[g[2]] else 0)
    lits = [(vals[p], tuple(vals[u] for u in us)) for p, us in out_lits]
    return vals, lits

def build_theta(n, gates, out_lits, *,
                mutate_not=False, drop_ab=False, drop_prop=False,
                drop_inc=False, box_depth=None, mutate_m3_eq=False):
    if box_depth is None:
        box_depth = n
    xs = [f"x{r}" for r in range(n)]
    # 1. gamma_n
    g_parts = []
    for i in range(n):
        inner = [Diam(Var(xs[i])), Diam(Neg(xs[i]))]
        if not drop_prop:
            for j in range(i):
                inner.append(Or(Neg(xs[j]), Box(Var(xs[j]))))
                inner.append(Or(Var(xs[j]), Box(Neg(xs[j]))))
        g_parts.append(BoxN(i, And(*inner)))
    gamma_n = And(*g_parts)

    # 2. psi_C (pure CNF in NNF)
    c_parts = []
    for idx, g in enumerate(gates):
        w = f"w{idx}"
        op = g[0]
        if op == "input":
            x = xs[g[1]]
            c_parts.append(And(Or(Neg(w), Var(x)), Or(Neg(x), Var(w))))
        elif op == "const":
            c_parts.append(Var(w) if g[1] == 1 else Neg(w))
        elif op == "not":
            a = f"w{g[1]}"
            if mutate_not:
                c_parts.append(And(Or(Neg(a), Var(w)), Or(Var(a), Neg(w))))
            else:
                c_parts.append(And(Or(Neg(a), Neg(w)), Or(Var(a), Var(w))))
        elif op == "and":
            a, b = f"w{g[1]}", f"w{g[2]}"
            c_parts.append(And(Or(Neg(w), Var(a)), Or(Neg(w), Var(b)), Or(Neg(a), Neg(b), Var(w))))
        elif op == "or":
            a, b = f"w{g[1]}", f"w{g[2]}"
            c_parts.append(And(Or(Neg(a), Var(w)), Or(Neg(b), Var(w)), Or(Var(a), Var(b), Neg(w))))
    psi_c = And(*c_parts)

    # 3. psi_pick
    us = [f"u*{r}" for r in range(n)]
    pstar = "p*"
    p_parts = [] if drop_ab else [Or(Var("a"), Var("b"))]
    selectors = [
        (Var("a"), Neg("b")),       # active on (0,1)
        (Neg("a"), Var("b")),       # active on (1,0)
        (Neg("a"), Neg("b")),       # active on (1,1)
    ]
    for m, (ca, cb) in enumerate(selectors):
        p_idx, u_idxs = out_lits[m]
        pairs = [(pstar, f"w{p_idx}")] + [(us[r], f"w{u_idxs[r]}") for r in range(n)]
        for y, z in pairs:
            if mutate_m3_eq and m == 2 and y == pstar:
                p_parts.append(And(Or(ca, cb, Neg(y), Neg(z)), Or(ca, cb, Var(y), Var(z))))
            else:
                p_parts.append(And(Or(ca, cb, Neg(y), Var(z)), Or(ca, cb, Neg(z), Var(y))))
    psi_pick = And(*p_parts)

    # 4. theta_C
    leaf_body = And(psi_c, psi_pick) if drop_inc else And(psi_c, psi_pick, Inc(us + [pstar], xs + ["v"]))
    return And(gamma_n, BoxN(box_depth, leaf_body))

def build_complete_binary_tree(n, gates, out_lits, alpha, pick_fn, *, prop_ok=True):
    """Construct complete finite binary tree of depth n labeled by (alpha, pick_fn)."""
    W = []
    R_adj = {}
    V = {}
    def add_v(p, w):
        V.setdefault(p, set()).add(w)
    # Nodes are bit-tuples of length 0..n
    for depth in range(n + 1):
        for b in itertools.product((0, 1), repeat=depth):
            W.append(b)
            R_adj[b] = [b + (0,), b + (1,)] if depth < n else []
            for j, bit in enumerate(b):
                if bit == 1 and (prop_ok or j == depth - 1):
                    add_v(f"x{j}", b)
            if depth == n:
                j_bits = list(b)
                if alpha[b] == 1:
                    add_v("v", b)
                w_vals, lits = eval_circuit(gates, out_lits, j_bits)
                for idx, wv in enumerate(w_vals):
                    if wv == 1:
                        add_v(f"w{idx}", b)
                m = pick_fn(b, lits, alpha)
                # m in {0, 1, 2} -> (a,b) = (0,1), (1,0), (1,1); m = -1 -> (0,0) (mutant M2)
                if m == -1:
                    pass
                else:
                    ab = [(0, 1), (1, 0), (1, 1)][m]
                    if ab[0] == 1:
                        add_v("a", b)
                    if ab[1] == 1:
                        add_v("b", b)
                    pm, um = lits[m]
                    if pm == 1:
                        add_v("p*", b)
                    for r, bit in enumerate(um):
                        if bit == 1:
                            add_v(f"u*{r}", b)
    return (W, R_adj, V), ()

def check_3sat_direct(clauses, alpha):
    for cl in clauses:
        if not any(alpha[tuple((u >> r) & 1 for r in range(2))] == p for (p, u) in cl):
            return False
    return True

def test_lax_exact(model, root, theta):
    cert = {}
    build_auto_cert(model, {root}, theta, cert)
    return verify_lax_certificate(model, root, theta, cert)

def main():
    # AST zero-float audit
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read())
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            bad.append(("float", node.lineno))
        if isinstance(node, (ast.Div, ast.FloorDiv, ast.Pow)):
            bad.append((type(node).__name__, getattr(node, "lineno", -1)))
    assert not bad, f"AST_BAD: {bad}"
    print("AST_BAD: []")

    n = 2
    c_sat = [
        ((1, 0), (1, 0), (0, 1)),  # x0 v x0 v ~x1 (repeated literal)
        ((1, 1), (1, 2), (0, 3)),
        ((0, 0), (1, 2), (1, 3)),
        ((1, 0), (0, 2), (1, 3)),
    ]
    c_unsat = [
        ((1, 0), (1, 0), (1, 0)),
        ((0, 0), (0, 0), (0, 0)),
        ((1, 1), (1, 1), (1, 1)),
        ((0, 1), (0, 1), (0, 1)),
    ]
    c_uniq = [
        ((1, 0), (1, 0), (1, 0)),  # x0=1
        ((0, 1), (0, 1), (0, 1)),  # x1=0
        ((1, 2), (1, 2), (1, 2)),  # x2=1
        ((0, 3), (0, 3), (0, 3)),  # x3=0
    ]

    all_keys = [(u & 1, (u >> 1) & 1) for u in range(4)]
    for label, cls, want_sat in [("SAT+rep", c_sat, True), ("UNSAT", c_unsat, False), ("UNIQUE", c_uniq, True)]:
        gates, out_lits = build_clause_circuit(n, cls)
        theta = build_theta(n, gates, out_lits)
        md, inc_cnt, props = audit_minc_grammar(theta)
        assert md == n and inc_cnt == 1, f"bad md={md} inc={inc_cnt}"
        sat_alphas = []
        for a_bits in itertools.product((0, 1), repeat=4):
            alpha = {all_keys[i]: a_bits[i] for i in range(4)}
            is_sat = check_3sat_direct(cls, alpha)
            if is_sat:
                def pick_sat(b, lits, al=alpha):
                    for m, (pm, um) in enumerate(lits):
                        if al[um] == pm:
                            return m
                    raise AssertionError("unreachable")
                model, root = build_complete_binary_tree(n, gates, out_lits, alpha, pick_sat)
                assert check_is_binary_tree(model, root)
                assert test_lax_exact(model, root, theta), f"{label}: valid witness rejected!"
                sat_alphas.append(a_bits)
            else:
                # Test ALL 3^4 = 81 literal picks for UNSAT; sample 3 picks for others
                picks = itertools.product((0, 1, 2), repeat=4) if label == "UNSAT" else ((0, 0, 0, 0), (1, 1, 1, 1), (2, 2, 2, 2))
                for pvec in picks:
                    pmap = {all_keys[i]: pvec[i] for i in range(4)}
                    model, root = build_complete_binary_tree(n, gates, out_lits, alpha, lambda b, _l, _a, pm=pmap: pm[b])
                    assert not test_lax_exact(model, root, theta), f"{label}: false positive on {a_bits}, {pvec}!"
        assert bool(sat_alphas) == want_sat
        if label == "UNIQUE":
            assert sat_alphas == [(1, 0, 1, 0)]
        print(f"SUITE 1 PASS [{label}]: md={md} inc={inc_cnt} props={len(props)} sat_alphas={len(sat_alphas)}")

    # Suite 2: Key Structural Lemma boundary checks (out-deg 1, out-deg 4 > 2)
    gates_s, out_s = build_clause_circuit(n, c_sat)
    theta_s = build_theta(n, gates_s, out_s)
    gamma_n = theta_s[1]
    assert is_flat(gamma_n)
    # Out-degree 1 tree fails gamma_n
    m_deg1 = ([(), (0,), (0, 0)], {(): [(0,)], (0,): [(0, 0)], (0, 0): []}, {"x0": {(0,)}, "x1": {(0, 0)}})
    assert not eval_kripke(m_deg1, (), gamma_n)
    # Check baseline c_sat fails on alpha_bad in a true binary tree
    alpha_bad = {(0, 0): 0, (1, 0): 0, (0, 1): 0, (1, 1): 0}
    m_ok, r_ok = build_complete_binary_tree(n, gates_s, out_s, alpha_bad, lambda b, _l, _a: 0)
    assert not test_lax_exact(m_ok, r_ok, theta_s)
    # Add duplicate children with opposite v on (0,) and (1,) -> out-degree 4 (>2) breaks uniqueness & fools theta_u!
    gates_u, out_u = build_clause_circuit(n, c_uniq)
    theta_u = build_theta(n, gates_u, out_u)
    alpha_flip = {(0, 0): 0, (1, 0): 1, (0, 1): 0, (1, 1): 1}
    m_deg4, r_deg4 = build_complete_binary_tree(n, gates_u, out_u, alpha_flip, lambda b, _l, _a: 0)
    W4, R4, V4 = m_deg4
    for j_key in all_keys:
        dup = ("dup", j_key)
        W4.append(dup)
        R4[(j_key[0],)].append(dup)  # parents (0,) and (1,) each get out-degree 4 (>2)
        R4[dup] = []
        for p, sset in list(V4.items()):
            if j_key in sset and p != "v":
                sset.add(dup)
        if alpha_flip[j_key] == 0:
            V4.setdefault("v", set()).add(dup)  # opposite v from original leaf!
    assert eval_kripke(m_deg4, r_deg4, theta_u[1])  # gamma_n still holds without out-deg<=2!
    assert test_lax_exact(m_deg4, r_deg4, theta_u)  # UNSAT alpha_flip now fools theta_u!
    print("SUITE 2 PASS: Key Structural Lemma exact (deg-1 fails gamma_n; deg-4 breaks uniqueness as expected)")

    # Suite 3: 6 Mutation tests
    caught = []
    alpha_uniq = {(0, 0): 1, (1, 0): 0, (0, 1): 1, (1, 1): 0}
    m_uniq, r_uniq = build_complete_binary_tree(n, gates_u, out_u, alpha_uniq, lambda b, _l, _a: 0)

    # M1: wrong NOT gate rejects valid UNIQUE witness
    th_m1 = build_theta(n, gates_u, out_u, mutate_not=True)
    assert not test_lax_exact(m_uniq, r_uniq, th_m1)
    caught.append("M1_wrong_not")

    # M2: drop (a v b) accepts UNSAT c_unsat with (a,b)=(0,0)!
    gates_un, out_un = build_clause_circuit(n, c_unsat)
    th_m2 = build_theta(n, gates_un, out_un, drop_ab=True)
    m_m2, r_m2 = build_complete_binary_tree(n, gates_un, out_un, alpha_bad, lambda b, _l, _a: -1)
    assert test_lax_exact(m_m2, r_m2, th_m2)
    caught.append("M2_drop_ab")

    # M3: drop propagation in gamma_n accepts tree where depth-2 leaves forget x0
    th_m3 = build_theta(n, gates_un, out_un, drop_prop=True)
    m_m3, r_m3 = build_complete_binary_tree(n, gates_un, out_un, alpha_bad, lambda b, _l, _a: 0, prop_ok=False)
    assert eval_kripke(m_m3, r_m3, th_m3[1])
    assert not eval_kripke(m_m3, r_m3, theta_u[1])
    caught.append("M3_drop_prop")

    # M4: drop inclusion atom accepts UNSAT c_unsat!
    th_m4 = build_theta(n, gates_un, out_un, drop_inc=True)
    m_m4, r_m4 = build_complete_binary_tree(n, gates_un, out_un, alpha_bad, lambda b, _l, _a: 0)
    assert test_lax_exact(m_m4, r_m4, th_m4)
    caught.append("M4_drop_inc")

    # M5: Box^{n-1} evaluates leaf body at depth 1 (rejects valid UNIQUE witness!)
    th_m5 = build_theta(n, gates_u, out_u, box_depth=n - 1)
    assert not test_lax_exact(m_uniq, r_uniq, th_m5)
    caught.append("M5_box_depth")

    # M6: wrong eqClause sign on m=2 rejects valid SAT witness using literal 3
    m_sat3, r_sat3 = build_complete_binary_tree(n, gates_u, out_u, alpha_uniq, lambda b, _l, _a: 2)
    th_m6 = build_theta(n, gates_u, out_u, mutate_m3_eq=True)
    assert test_lax_exact(m_sat3, r_sat3, theta_u)
    assert not test_lax_exact(m_sat3, r_sat3, th_m6)
    caught.append("M6_wrong_m3_eq")

    print(f"SUITE 3 PASS: {len(caught)}/6 mutants caught {caught}")
    print("PASS")

if __name__ == "__main__":
    main()
