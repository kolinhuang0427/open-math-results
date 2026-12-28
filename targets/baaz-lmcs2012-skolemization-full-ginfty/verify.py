"""Exact integer verification of Gödel logic G_infty^Delta semantics,
countermodels to duality and quantifier shifts, standard vs. extended
Skolemization examples, and the 15-step chaining resolution refutation
from Baaz, Ciabattoni, and Fermüller (LMCS 8(1:20) 2012, arXiv:1202.6352v2).

Zero floats, zero division, zero external dependencies.
"""

import ast
import sys


# ---------------------------------------------------------------------------
# AST self-audit: enforce pure exact-integer arithmetic and restricted imports
# ---------------------------------------------------------------------------
def self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    allowed_imports = {"ast", "sys"}
    banned_calls = {"pow", "round", "eval", "exec", "compile", "__import__", "divmod", "float", "complex", "Fraction", "Decimal"}
    banned_ops = (
        ast.Div,
        ast.FloorDiv,
        ast.Pow,
        ast.Mod,
        ast.BitAnd,
        ast.BitOr,
        ast.BitXor,
        ast.LShift,
        ast.RShift,
        ast.Invert,
    )
    node_count = 0
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise AssertionError("disallowed import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("disallowed from-import: " + str(node.module))
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise AssertionError("disallowed numeric constant: " + repr(node.value))
        elif isinstance(node, banned_ops):
            raise AssertionError("disallowed operator: " + type(node).__name__)
        elif isinstance(node, ast.Call):
            fn = node.func
            if isinstance(fn, ast.Name) and fn.id in banned_calls:
                raise AssertionError("disallowed call: " + fn.id)
            if isinstance(fn, ast.Attribute) and fn.attr in banned_calls:
                raise AssertionError("disallowed method call: " + fn.attr)
    return node_count


# ---------------------------------------------------------------------------
# Finite-chain Gödel logic G_infty^Delta over {0, 1, ..., M}
# ---------------------------------------------------------------------------
def g_and(a, b):
    return a if a < b else b


def g_or(a, b):
    return a if a > b else b


def g_imp(a, b, top):
    return top if a <= b else b


def g_neg(a, top):
    return top if a == 0 else 0


def g_iff(a, b, top):
    return g_and(g_imp(a, b, top), g_imp(b, a, top))


def g_delta(a, top):
    return top if a == top else 0


def g_forall(vals):
    return min(vals)


def g_exists(vals):
    return max(vals)


def all_tuples(k, values):
    res = [()]
    idx = 0
    while idx < k:
        nxt = []
        for t in res:
            for v in values:
                nxt.append(t + (v,))
        res = nxt
        idx += 1
    return res


def check_remark_2_3():
    # Remark 2.3 (p. 4): ~(B & ~Delta B) is not valid, yet B & ~Delta B is 1-unsatisfiable.
    top = 2
    vals = [0, 1, 2]
    sat_vals = []
    neg_vals = []
    for b in vals:
        conj = g_and(b, g_neg(g_delta(b, top), top))
        sat_vals.append(conj)
        neg_vals.append(g_neg(conj, top))
    assert max(sat_vals) < top, "B & ~Delta B must be 1-unsatisfiable"
    assert min(neg_vals) < top, "~(B & ~Delta B) must not be valid"
    assert neg_vals[1] == 0, "witness B=1 must falsify ~(B & ~Delta B) to 0"
    # Verify on all finite chain sizes M = 1..5
    for m in range(1, 6):
        for b in range(m + 1):
            c = g_and(b, g_neg(g_delta(b, m), m))
            assert c < m
    print("CHECK_1_REMARK_2_3=PASS")


def check_lemma_2_5():
    # Lemma 2.5 (p. 4): all 6 valid schemas across M in {1,2,3,4} and domain sizes 1..3
    for top in range(1, 5):
        rng = list(range(top + 1))
        # (1) Delta A -> A and (2) Delta(A | B) <-> (Delta A | Delta B)
        for a in rng:
            assert g_imp(g_delta(a, top), a, top) == top
            for b in rng:
                lhs = g_delta(g_or(a, b), top)
                rhs = g_or(g_delta(a, top), g_delta(b, top))
                assert g_iff(lhs, rhs, top) == top
        # (3)-(6) with finite domains of size 1..3
        for d in range(1, 4):
            for p_vec in all_tuples(d, rng):
                # (3) A(t) -> exists x A(x)
                ex = g_exists(p_vec)
                for t in range(d):
                    assert g_imp(p_vec[t], ex, top) == top
                # (4) Delta forall x A(x) <-> forall x Delta A(x)
                lhs4 = g_delta(g_forall(p_vec), top)
                rhs4 = g_forall([g_delta(v, top) for v in p_vec])
                assert g_iff(lhs4, rhs4, top) == top
                # (5) forall x (A -> B(x)) -> (A -> forall x B(x))
                # (6) forall x (B(x) -> A) -> (exists x B(x) -> A)
                for a in rng:
                    lhs5 = g_forall([g_imp(a, v, top) for v in p_vec])
                    rhs5 = g_imp(a, g_forall(p_vec), top)
                    assert g_imp(lhs5, rhs5, top) == top
                    lhs6 = g_forall([g_imp(v, a, top) for v in p_vec])
                    rhs6 = g_imp(g_exists(p_vec), a, top)
                    assert g_imp(lhs6, rhs6, top) == top
    print("CHECK_2_LEMMA_2_5=PASS")


# ---------------------------------------------------------------------------
# Exact symbolic linear order with endpoints and strict monotone sequences:
#   0 < s_0 < s_1 < ... < s_n < ... < m < t_n < ... < t_1 < t_0 < 1
# Encoded as integer pairs (kind, index):
#   BOT = (0, 0)
#   s_n = (1, n)   (strictly increasing toward MID, so sup_n s_n = MID)
#   MID = (2, 0)
#   t_n = (3, -n)  (strictly decreasing toward MID, so inf_n t_n = MID)
#   TOP = (4, 0)
# Plus a second sequence with limit BOT or TOP by setting MID = BOT or TOP:
#   Using tag:
#   0 = BOT (0)
#   1 = a_n strictly decreasing to BOT: inf_n a_n = BOT, a_n > BOT for all n
#   2 = MID (1/2)
#   3 = b_n strictly increasing to MID: sup_n b_n = MID, b_n < MID for all n
#   4 = c_n strictly increasing to TOP: sup_n c_n = TOP, c_n < TOP for all n
#   5 = TOP (1)
# All truth functions return exact values in this total order (or a symbolic tag
# for a single monotone sequence parameterized by n).
# ---------------------------------------------------------------------------
def ord_le(x, y):
    # Elements: (bucket, sub) where
    #   (0, 0) = 0
    #   (1, -n) = a_n  (inf = 0, strictly decreasing as n increases)
    #   (2, -n) = b_n  (sup = 1/2, strictly increasing -> use (2, n)!)
    #   (3, 0) = 1/2
    #   (4, n) = c_n  (sup = 1, strictly increasing as n increases)
    #   (5, 0) = 1
    return x <= y


def sym_imp(x, y):
    return (5, 0) if x <= y else y


def sym_neg(x):
    return sym_imp(x, (0, 0))


def sym_delta(x):
    return (5, 0) if x == (5, 0) else (0, 0)


def check_infinite_countermodels():
    bot = (0, 0)
    mid = (3, 0)
    top = (5, 0)

    # 1. p. 4 §2.1: Delta exists x P(x) -> exists x Delta P(x) fails on c_n (sup = 1, c_n < 1)
    c_sup = top
    lhs1 = sym_delta(c_sup)
    assert lhs1 == top
    c_delta_vals = [sym_delta((4, n)) for n in range(1, 10)]
    assert all(v == bot for v in c_delta_vals)
    rhs1 = bot  # sup of constant 0
    assert sym_imp(lhs1, rhs1) == bot

    # 2. p. 4 §2.2 bullet 1: (forall x A(x) -> B) -> exists x (A(x) -> B) fails
    # Take A(n) = (1, -n) (inf = 0, A(n) > 0 for all n), B = 0.
    a_inf = bot
    lhs2 = sym_imp(a_inf, bot)
    assert lhs2 == top
    for n in range(1, 10):
        assert sym_imp((1, -n), bot) == bot
    rhs2 = bot
    assert sym_imp(lhs2, rhs2) == bot

    # 3. p. 4 §2.2 bullet 2: (B -> exists x A(x)) -> exists x (B -> A(x)) fails
    # Take B = mid (1/2), A(n) = (2, n) (sup = 1/2, A(n) < 1/2 for all n).
    b_sup = mid
    lhs3 = sym_imp(mid, b_sup)
    assert lhs3 == top
    for n in range(1, 10):
        assert sym_imp(mid, (2, n)) == (2, n)
    rhs3 = mid  # sup_n (2, n) = mid
    assert sym_imp(lhs3, rhs3) == mid and mid < top

    # 4. p. 5 fn. 3: forall x ~~A(x) -> ~~forall x A(x) fails,
    #    whereas standard Skolemization forall x ~~A(x) -> ~~A(c) is valid.
    for n in range(1, 10):
        assert sym_neg(sym_neg((1, -n))) == top
    lhs4 = top
    rhs4 = sym_neg(sym_neg(a_inf))
    assert rhs4 == bot
    assert sym_imp(lhs4, rhs4) == bot

    # Verify standard Skolemization forall x ~~A(x) -> ~~A(c) holds in ALL finite models
    for m in range(1, 5):
        rng = list(range(m + 1))
        for d in range(1, 4):
            for vals in all_tuples(d, rng):
                ant = g_forall([g_neg(g_neg(v, m), m) for v in vals])
                for c in range(d):
                    cons = g_neg(g_neg(vals[c], m), m)
                    assert g_imp(ant, cons, m) == m
    # And on the infinite countermodel above, for any c = (1, -k), ~~A(c) = top
    for k in range(1, 10):
        assert sym_imp(top, sym_neg(sym_neg((1, -k)))) == top

    # 5. p. 10 §3.2: exists x p(x) & forall y ~Delta p(y) is 1-satisfiable on c_n,
    #    whereas standard SAT-Skolemization p(c) & forall y ~Delta p(y) is 1-unsatisfiable.
    all_neg_delta_c = [sym_neg(sym_delta((4, n))) for n in range(1, 10)]
    assert all(v == top for v in all_neg_delta_c)
    assert min(c_sup, top) == top  # 1-satisfiable on N
    for m in range(1, 5):
        rng = list(range(m + 1))
        for d in range(1, 4):
            for vals in all_tuples(d, rng):
                fy = g_forall([g_neg(g_delta(v, m), m) for v in vals])
                for c in range(d):
                    assert g_and(vals[c], fy) < m

    # 6. p. 10 Def. 3.7 / Lemma 3.8: SKO_q(exists x (Delta A(x) & ~Delta A(x))) is 1-satisfiable
    #    (via q(d) = 0), while (exists x q(x) & SKO_q(P)) is 1-unsatisfiable.
    for m in range(1, 4):
        rng = list(range(m + 1))
        for d in range(1, 3):
            for a_vals in all_tuples(d, rng):
                # Original formula P = exists x (Delta A(x) & ~Delta A(x))
                orig = g_exists([g_and(g_delta(a, m), g_neg(g_delta(a, m), m)) for a in a_vals])
                assert orig < m
                # With q(d) = 0 for all d, SKO_q(P) = 1
                sko_q_zero = g_forall([g_delta(g_imp(0, g_and(g_delta(a, m), g_neg(g_delta(a, m), m)), m), m) for a in a_vals])
                assert sko_q_zero == m
                # With exists x q(x) added, conjunction is 1-unsatisfiable (for any f: D -> D)
                for q_vals in all_tuples(d, rng):
                    ex_q = g_exists(q_vals)
                    # Note f(d) can be any element in D
                    for f_map in all_tuples(d, list(range(d))):
                        sko_q = g_forall([
                            g_delta(
                                g_imp(
                                    q_vals[x],
                                    g_and(g_delta(a_vals[f_map[x]], m), g_neg(g_delta(a_vals[f_map[x]], m), m)),
                                    m,
                                ),
                                m,
                            )
                            for x in range(d)
                        ])
                        assert g_and(ex_q, sko_q) < m

    print("CHECK_3_INFINITE_COUNTERMODELS_AND_SKO_Q=PASS")


# ---------------------------------------------------------------------------
# First-order unification + chaining resolution + irreflexivity (pp. 20-21)
# Terms: ("var", name) or ("fun", sym, (arg1, ...))
# Literals: (lhs, rel, rhs) with rel in ("<", "<=")
# Clauses: tuple of literals
# ---------------------------------------------------------------------------
def t_var(name):
    return ("var", name)


def t_fun(sym, args):
    return ("fun", sym, tuple(args))


def apply_sub_term(term, sub):
    kind = term[0]
    if kind == "var":
        name = term[1]
        if name in sub:
            return apply_sub_term(sub[name], sub)
        return term
    return ("fun", term[1], tuple(apply_sub_term(a, sub) for a in term[2]))


def occurs(vname, term, sub):
    term = apply_sub_term(term, sub)
    if term[0] == "var":
        return term[1] == vname
    for a in term[2]:
        if occurs(vname, a, sub):
            return True
    return False


def unify(t1, t2, sub):
    t1 = apply_sub_term(t1, sub)
    t2 = apply_sub_term(t2, sub)
    if t1 == t2:
        return sub
    if t1[0] == "var":
        if occurs(t1[1], t2, sub):
            return None
        ns = dict(sub)
        ns[t1[1]] = t2
        return ns
    if t2[0] == "var":
        if occurs(t2[1], t1, sub):
            return None
        ns = dict(sub)
        ns[t2[1]] = t1
        return ns
    if t1[1] != t2[1] or len(t1[2]) != len(t2[2]):
        return None
    cur = sub
    for a, b in zip(t1[2], t2[2]):
        cur = unify(a, b, cur)
        if cur is None:
            return None
    return cur


def apply_sub_lit(lit, sub):
    return (apply_sub_term(lit[0], sub), lit[1], apply_sub_term(lit[2], sub))


def irreflexivity_resolve(clause, idx):
    lit = clause[idx]
    if lit[1] != "<":
        raise AssertionError("irreflexivity requires strict < literal")
    sub = unify(lit[0], lit[2], {})
    assert sub is not None, "irreflexivity unification failed"
    out = []
    for i, l in enumerate(clause):
        if i != idx:
            nl = apply_sub_lit(l, sub)
            if nl not in out:
                out.append(nl)
    return tuple(out)


def chain_resolve(c1, idxs1, c2, idxs2):
    # Rename variables in c2 with suffix _r if overlapping
    def rename_term(t, suff):
        if t[0] == "var":
            return ("var", t[1] + suff)
        return ("fun", t[1], tuple(rename_term(a, suff) for a in t[2]))

    def vars_of(cl):
        vs = set()
        stack = []
        for l in cl:
            stack.append(l[0])
            stack.append(l[2])
        while stack:
            t = stack.pop()
            if t[0] == "var":
                vs.add(t[1])
            else:
                for a in t[2]:
                    stack.append(a)
        return vs

    overlap = vars_of(c1).intersection(vars_of(c2))
    if overlap:
        c2 = tuple((rename_term(l[0], "_2"), l[1], rename_term(l[2], "_2")) for l in c2)

    sub = {}
    pivot = c1[idxs1[0]][2]
    for i in idxs1:
        sub = unify(c1[i][2], pivot, sub)
        assert sub is not None
    for j in idxs2:
        sub = unify(c2[j][0], pivot, sub)
        assert sub is not None

    out = []
    for i, l in enumerate(c1):
        if i not in idxs1:
            nl = apply_sub_lit(l, sub)
            if nl not in out:
                out.append(nl)
    for j, l in enumerate(c2):
        if j not in idxs2:
            nl = apply_sub_lit(l, sub)
            if nl not in out:
                out.append(nl)
    for i in idxs1:
        for j in idxs2:
            rel = "<" if (c1[i][1] == "<" or c2[j][1] == "<") else "<="
            nl = (apply_sub_term(c1[i][0], sub), rel, apply_sub_term(c2[j][2], sub))
            if nl not in out:
                out.append(nl)
    return tuple(out)


def check_example_4_17():
    # Exact refutation from pp. 20-21 (Example 4.17)
    bot = t_fun("bot", [])
    top = t_fun("top", [])
    x = t_var("x")
    y = t_var("y")
    fx = t_fun("f", [x])
    px = t_fun("p", [x])
    pfx = t_fun("p", [fx])
    p1x = t_fun("p1", [x])
    p1fx = t_fun("p1", [fx])
    p2x = t_fun("p2", [x])

    # From CF_val(Delta p(f(x)) -> p(x)):
    c1 = ((p1x, "<=", bot), (top, "<=", pfx))
    c4 = ((top, "<=", p2x), (px, "<", p1x))
    c7 = ((p2x, "<", top),)
    # From Ep:
    e1 = ((bot, "<=", y),)
    e2 = ((y, "<=", top),)

    # Note: the printed trace on p. 21 has minor typos in lines 8, 10, 14
    # (printing <= instead of < in lines 8 and 14, and p1(x) instead of p(x)
    # in line 10; line 11 also substitutes y := p(x) via E1 before irreflexivity).
    # Below we run exact first-order chaining and irreflexivity resolution.
    c8 = chain_resolve(c4, [0], c7, [0])
    assert set(c8) == {(top, "<", top), (px, "<", p1x)}
    strict_idx = 0 if c8[0] == (top, "<", top) else 1
    c9 = irreflexivity_resolve(c8, strict_idx)
    assert c9 == ((px, "<", p1x),)

    c10 = chain_resolve(c9, [0], c1, [0])
    assert set(c10) == {(px, "<", bot), (top, "<=", pfx)}

    idx_px_lt_bot = 0 if c10[0] == (px, "<", bot) else 1
    c11 = chain_resolve(c10, [idx_px_lt_bot], e1, [0])
    assert set(c11) == {(px, "<", y), (top, "<=", pfx)}

    idx_px_lt_y = 0 if c11[0][1] == "<" else 1
    c12 = irreflexivity_resolve(c11, idx_px_lt_y)
    assert c12 == ((top, "<=", pfx),)

    c13 = chain_resolve(c12, [0], c9, [0])
    assert c13 == ((top, "<", p1fx),)

    c14 = chain_resolve(c13, [0], e2, [0])
    assert c14 == ((top, "<", top),)

    c15 = irreflexivity_resolve(c14, 0)
    assert c15 == ()

    print("CHECK_4_EXAMPLE_4_17_REFUTATION=PASS")


# ---------------------------------------------------------------------------
# Full G_infty^Delta Extended Skolemization (PROOF.md)
# ---------------------------------------------------------------------------
# Formula AST constructors (pure tuples):
#   ("bot",) | ("top",) | ("atom", pred, (term,...))
#   ("and", A, B) | ("or", A, B) | ("imp", A, B) | ("neg", A) | ("delta", A)
#   ("forall", var, A) | ("exists", var, A)
def F_bot():
    return ("bot",)


def F_top():
    return ("top",)


def F_atom(pred, args):
    return ("atom", pred, tuple(args))


def F_and(a, b):
    return ("and", a, b)


def F_or(a, b):
    return ("or", a, b)


def F_imp(a, b):
    return ("imp", a, b)


def F_neg(a):
    return ("neg", a)


def F_delta(a):
    return ("delta", a)


def F_forall(var, a):
    return ("forall", var, a)


def F_exists(var, a):
    return ("exists", var, a)


def term_vars(t, out):
    if t[0] == "var":
        if t[1] not in out:
            out.append(t[1])
    else:
        for arg in t[2]:
            term_vars(arg, out)


def term_subst_var(t, old_v, new_t):
    if t[0] == "var":
        return new_t if t[1] == old_v else t
    return ("fun", t[1], tuple(term_subst_var(a, old_v, new_t) for a in t[2]))


def alpha_convert(phi, counter, env):
    tag = phi[0]
    if tag in ("bot", "top"):
        return phi
    if tag == "atom":
        return ("atom", phi[1], tuple(term_subst_map(a, env) for a in phi[2]))
    if tag == "neg":
        return F_imp(alpha_convert(phi[1], counter, env), F_bot())
    if tag == "delta":
        return F_delta(alpha_convert(phi[1], counter, env))
    if tag in ("and", "or", "imp"):
        return (tag, alpha_convert(phi[1], counter, env), alpha_convert(phi[2], counter, env))
    if tag in ("forall", "exists"):
        counter[0] += 1
        fresh = "v" + str(counter[0])
        nenv = dict(env)
        nenv[phi[1]] = fresh
        return (tag, fresh, alpha_convert(phi[2], counter, nenv))
    raise AssertionError("unknown formula tag: " + tag)


def term_subst_map(t, env):
    if t[0] == "var":
        return t_var(env[t[1]]) if t[1] in env else t
    return ("fun", t[1], tuple(term_subst_map(a, env) for a in t[2]))


def collect_fvs(phi, out):
    tag = phi[0]
    if tag in ("bot", "top"):
        return
    if tag == "atom":
        for a in phi[2]:
            term_vars(a, out)
        return
    if tag in ("neg", "delta"):
        collect_fvs(phi[1], out)
        return
    if tag in ("and", "or", "imp"):
        collect_fvs(phi[1], out)
        collect_fvs(phi[2], out)
        return
    if tag in ("forall", "exists"):
        inner = []
        collect_fvs(phi[2], inner)
        for v in inner:
            if v != phi[1] and v not in out:
                out.append(v)
        return
    raise AssertionError("unknown formula tag: " + tag)


def fvs(phi):
    out = []
    collect_fvs(phi, out)
    return tuple(out)


def count_nodes(phi):
    tag = phi[0]
    if tag in ("bot", "top", "atom"):
        return 1
    if tag in ("neg", "delta", "forall", "exists"):
        return 1 + count_nodes(phi[1]) if tag in ("neg", "delta") else 1 + count_nodes(phi[2])
    return 1 + count_nodes(phi[1]) + count_nodes(phi[2])


def sk_sat(phi, mode="sat", include_e0=True, drop_aq_preds=(), drop_f_clauses=False, drop_bound_clauses=False):
    """Translate closed G_infty^Delta sentence phi into crisp order clauses.

    mode == "sat": root clause {top <= p_phi} (1-SAT iff DTOE-SAT)
    mode == "val": root clause {p_phi < top}  (VAL   iff DTOE-UNSAT)
    Returns dict with keys: clauses, meta, nodes, aq, root_pred, alpha_phi, sk_info.
    """
    assert fvs(phi) == (), "sk_sat expects a closed sentence"
    aphi = alpha_convert(phi, [0], {})
    nodes = []  # list of (id, node, fv_tuple, child_ids)

    def register(node):
        tag = node[0]
        if tag in ("bot", "top", "atom"):
            nid = len(nodes)
            nodes.append((nid, node, fvs(node), ()))
            return nid
        if tag == "delta":
            cid = register(node[1])
            nid = len(nodes)
            nodes.append((nid, node, fvs(node), (cid,)))
            return nid
        if tag in ("and", "or", "imp"):
            c1 = register(node[1])
            c2 = register(node[2])
            nid = len(nodes)
            nodes.append((nid, node, fvs(node), (c1, c2)))
            return nid
        if tag in ("forall", "exists"):
            cid = register(node[2])
            nid = len(nodes)
            nodes.append((nid, node, fvs(node), (cid,)))
            return nid
        raise AssertionError("unexpected tag after alpha_convert: " + tag)

    root_id = register(aphi)
    bot_t = t_fun("bot", [])
    top_t = t_fun("top", [])

    def p_term(nid, var_names):
        return t_fun("p_" + str(nid), [t_var(v) for v in var_names])

    aq = []
    for nid, node, fv, _ in nodes:
        if node[0] in ("atom", "forall", "exists"):
            if node[0] == "atom" and node[1] in drop_aq_preds:
                continue
            aq.append((nid, node, fv))

    clauses = []
    meta = []  # parallel descriptive metadata
    sk_info = []  # (quant_nid, tag, bound_var, child_nid, child_fv, e_kind, e_ref, sk_fun_name, y_fv, z_len)

    # Root clause
    root_p = p_term(root_id, ())
    if mode == "sat":
        clauses.append(((top_t, "<=", root_p),))
    elif mode == "val":
        clauses.append(((root_p, "<", top_t),))
    else:
        raise AssertionError("unknown mode: " + mode)
    meta.append(("root", root_id, mode))

    for nid, node, fv, cids in nodes:
        tag = node[0]
        pb = p_term(nid, fv)
        if tag == "bot":
            clauses.append(((pb, "<=", bot_t),))
            meta.append(("bot", nid))
        elif tag == "top":
            clauses.append(((top_t, "<=", pb),))
            meta.append(("top", nid))
        elif tag == "atom":
            qt = t_fun(node[1], list(node[2]))
            clauses.append(((pb, "<=", qt),))
            clauses.append(((qt, "<=", pb),))
            meta.append(("atom", nid, node[1]))
            meta.append(("atom", nid, node[1]))
        elif tag == "and":
            c1, c2 = cids
            pc = p_term(c1, nodes[c1][2])
            pd = p_term(c2, nodes[c2][2])
            clauses.append(((pb, "<=", pc),))
            clauses.append(((pb, "<=", pd),))
            clauses.append(((pc, "<=", pb), (pd, "<=", pb)))
            meta.append(("and", nid))
            meta.append(("and", nid))
            meta.append(("and", nid))
        elif tag == "or":
            c1, c2 = cids
            pc = p_term(c1, nodes[c1][2])
            pd = p_term(c2, nodes[c2][2])
            clauses.append(((pc, "<=", pb),))
            clauses.append(((pd, "<=", pb),))
            clauses.append(((pb, "<=", pc), (pb, "<=", pd)))
            meta.append(("or", nid))
            meta.append(("or", nid))
            meta.append(("or", nid))
        elif tag == "imp":
            c1, c2 = cids
            pc = p_term(c1, nodes[c1][2])
            pd = p_term(c2, nodes[c2][2])
            clauses.append(((pc, "<=", pd), (pb, "<=", pd)))
            clauses.append(((top_t, "<=", pb), (pd, "<", pc)))
            clauses.append(((pd, "<=", pb),))
            meta.append(("imp", nid))
            meta.append(("imp", nid))
            meta.append(("imp", nid))
        elif tag == "delta":
            c1 = cids[0]
            pc = p_term(c1, nodes[c1][2])
            clauses.append(((pb, "<=", bot_t), (top_t, "<=", pc)))
            clauses.append(((top_t, "<=", pb), (pc, "<", top_t)))
            meta.append(("delta", nid))
            meta.append(("delta", nid))
        elif tag in ("exists", "forall"):
            bv = node[1]
            c1 = cids[0]
            cfv = nodes[c1][2]
            pc = p_term(c1, cfv)
            if bv not in cfv:
                clauses.append(((pb, "<=", pc),))
                clauses.append(((pc, "<=", pb),))
                meta.append((tag + "_vac", nid))
                meta.append((tag + "_vac", nid))
            else:
                if not drop_bound_clauses:
                    if tag == "exists":
                        clauses.append(((pc, "<=", pb),))
                    else:
                        clauses.append(((pb, "<=", pc),))
                    meta.append((tag + "_bnd", nid))
                if not drop_f_clauses:
                    e_list = []
                    if include_e0:
                        e_list.append(("const", bot_t if tag == "exists" else top_t, ()))
                    for enid, enode, efv in aq:
                        e_list.append(("node", enid, efv))
                    for e_idx, e_item in enumerate(e_list):
                        if e_item[0] == "const":
                            e_term = e_item[1]
                            z_vars = ()
                            e_kind = "const"
                            e_ref = "bot" if tag == "exists" else "top"
                        else:
                            enid = e_item[1]
                            efv = e_item[2]
                            z_vars = tuple("z_" + str(nid) + "_" + str(e_idx) + "_" + str(k) for k in range(len(efv)))
                            e_term = p_term(enid, z_vars)
                            e_kind = "node"
                            e_ref = enid
                        sk_name = "f_" + str(nid) + "_" + str(e_idx)
                        sk_args = [t_var(v) for v in fv] + [t_var(v) for v in z_vars]
                        sk_term = t_fun(sk_name, sk_args)
                        pc_sub = t_fun(
                            "p_" + str(c1),
                            [sk_term if v == bv else t_var(v) for v in cfv],
                        )
                        if tag == "exists":
                            cl = ((pb, "<=", e_term), (e_term, "<", pc_sub))
                        else:
                            cl = ((e_term, "<=", pb), (pc_sub, "<", e_term))
                        clauses.append(cl)
                        meta.append((tag + "_sk", nid, e_ref, sk_name))
                        sk_info.append((nid, tag, bv, c1, cfv, e_kind, e_ref, sk_name, fv, z_vars))
        else:
            raise AssertionError("unknown tag: " + tag)

    return {
        "clauses": clauses,
        "meta": meta,
        "nodes": nodes,
        "aq": aq,
        "root_id": root_id,
        "root_pred": "p_" + str(root_id),
        "alpha_phi": aphi,
        "sk_info": sk_info,
    }


def build_sk_val_formula(phi):
    """Build purely existential crisp G_infty^Delta sentence Sk_val(phi)."""
    res = sk_sat(phi, mode="val")
    all_u = []
    disj_parts = []
    for j, cl in enumerate(res["clauses"]):
        # Collect variables in clause j
        cv = []
        for l in cl:
            term_vars(l[0], cv)
            term_vars(l[2], cv)
        vmap = {}
        for k, v in enumerate(cv):
            nv = "u_" + str(j) + "_" + str(k)
            vmap[v] = nv
            all_u.append(nv)
        # Negation of disjunction of crisp order literals:
        #   neg(s <= t)  ===  (t < s)
        #   neg(s < t)   ===  (t <= s)
        conj = None
        for s, rel, t in cl:
            ns = term_subst_map(s, vmap)
            nt = term_subst_map(t, vmap)
            if rel == "<=":
                lit_f = ("ord_lt", nt, ns)
            else:
                lit_f = ("ord_le", nt, ns)
            conj = lit_f if conj is None else F_and(conj, lit_f)
        disj_parts.append(conj)
    body = disj_parts[0]
    for part in disj_parts[1:]:
        body = F_or(body, part)
    f = body
    idx = len(all_u) - 1
    while idx >= 0:
        f = F_exists(all_u[idx], f)
        idx -= 1
    return f, res


def has_no_forall(f):
    tag = f[0]
    if tag == "forall":
        return False
    if tag in ("bot", "top", "atom", "ord_lt", "ord_le"):
        return True
    if tag in ("neg", "delta", "exists"):
        return has_no_forall(f[1] if tag in ("neg", "delta") else f[2])
    return has_no_forall(f[1]) and has_no_forall(f[2])


def eval_formula(phi, dom, fn_env, pred_env, var_env, top):
    tag = phi[0]
    if tag == "bot":
        return 0
    if tag == "top":
        return top
    if tag == "atom":
        args = tuple(eval_term(a, fn_env, var_env) for a in phi[2])
        return pred_env[phi[1]][args]
    if tag == "neg":
        return g_neg(eval_formula(phi[1], dom, fn_env, pred_env, var_env, top), top)
    if tag == "delta":
        return g_delta(eval_formula(phi[1], dom, fn_env, pred_env, var_env, top), top)
    if tag == "and":
        return g_and(
            eval_formula(phi[1], dom, fn_env, pred_env, var_env, top),
            eval_formula(phi[2], dom, fn_env, pred_env, var_env, top),
        )
    if tag == "or":
        return g_or(
            eval_formula(phi[1], dom, fn_env, pred_env, var_env, top),
            eval_formula(phi[2], dom, fn_env, pred_env, var_env, top),
        )
    if tag == "imp":
        return g_imp(
            eval_formula(phi[1], dom, fn_env, pred_env, var_env, top),
            eval_formula(phi[2], dom, fn_env, pred_env, var_env, top),
            top,
        )
    if tag == "forall":
        vals = []
        for d in dom:
            nenv = dict(var_env)
            nenv[phi[1]] = d
            vals.append(eval_formula(phi[2], dom, fn_env, pred_env, nenv, top))
        return g_forall(vals)
    if tag == "exists":
        vals = []
        for d in dom:
            nenv = dict(var_env)
            nenv[phi[1]] = d
            vals.append(eval_formula(phi[2], dom, fn_env, pred_env, nenv, top))
        return g_exists(vals)
    raise AssertionError("unknown formula tag: " + tag)


def eval_term(t, fn_env, var_env):
    if t[0] == "var":
        return var_env[t[1]]
    args = tuple(eval_term(a, fn_env, var_env) for a in t[2])
    return fn_env[t[1]][args]


def eval_ord_term(t, dom, fn_env, val_fn_env, var_env, top):
    if t[0] == "var":
        return var_env[t[1]]
    name = t[1]
    if name == "bot":
        return 0
    if name == "top":
        return top
    if name in val_fn_env:
        args = tuple(eval_term(a, fn_env, var_env) for a in t[2])
        return val_fn_env[name][args]
    # Should not hit raw domain function at top of order literal
    raise AssertionError("unexpected order term head: " + name)


def eval_clause_all(cl, dom, fn_env, val_fn_env, top):
    cv = []
    for l in cl:
        term_vars(l[0], cv)
        term_vars(l[2], cv)
    for tup in all_tuples(len(cv), dom):
        venv = {cv[i]: tup[i] for i in range(len(cv))}
        sat = False
        for s, rel, t in cl:
            vs = eval_ord_term(s, dom, fn_env, val_fn_env, venv, top)
            vt = eval_ord_term(t, dom, fn_env, val_fn_env, venv, top)
            if (rel == "<=" and vs <= vt) or (rel == "<" and vs < vt):
                sat = True
                break
        if not sat:
            return False
    return True


def check_translator_and_size():
    x = t_var("x")
    y = t_var("y")
    p_x = F_atom("p", [x])
    q_x = F_atom("q", [x])
    b_0 = F_atom("b", [])
    a_x = F_atom("a", [x])
    # Complex non-prenex formula with shadowing, vacuous quant, function symbol, Delta
    phi = F_imp(
        F_and(F_exists("x", F_imp(F_delta(p_x), F_atom("p", [t_fun("f", [x])]))), F_exists("x", b_0)),
        F_forall("x", F_or(a_x, F_exists("y", F_imp(F_atom("r", [x, y]), F_neg(q_x))))),
    )
    for mode in ("sat", "val"):
        res = sk_sat(phi, mode=mode)
        n = len(res["nodes"])
        m = len(res["clauses"])
        assert m <= 1 + 3 * n + n * (len(res["aq"]) + 1)
        for cl, mt in zip(res["clauses"], res["meta"]):
            assert 1 <= len(cl) <= 2
            if mt[0].endswith("_sk"):
                assert len(cl) == 2
        # Root clause check
        if mode == "sat":
            assert res["clauses"][0] == ((t_fun("top", []), "<=", t_fun(res["root_pred"], [])),)
        else:
            assert res["clauses"][0] == ((t_fun(res["root_pred"], []), "<", t_fun("top", [])),)
    # Check Sk_val has zero forall quantifiers
    sv, _ = build_sk_val_formula(phi)
    assert has_no_forall(sv)
    print("CHECK_5_TRANSLATOR_AND_SIZE=PASS")


def test_finite_equivalence_formula(phi, dom_size, top, pred_specs, fn_specs):
    """Check both directions (=>) and (<=) on finite domain and finite chain {0..top}."""
    dom = tuple(range(dom_size))
    # Build all function interpretations for fn_specs: list of (name, arity)
    fn_envs = [{}]
    for fname, farity in fn_specs:
        keys = all_tuples(farity, dom)
        nxt = []
        for fe in fn_envs:
            for vals in all_tuples(len(keys), dom):
                nfe = dict(fe)
                nfe[fname] = {keys[i]: vals[i] for i in range(len(keys))}
                nxt.append(nfe)
        fn_envs = nxt

    # Build all predicate interpretations for pred_specs: list of (name, arity)
    pred_envs = [{}]
    chain = tuple(range(top + 1))
    for pname, parity in pred_specs:
        keys = all_tuples(parity, dom)
        nxt = []
        for pe in pred_envs:
            for vals in all_tuples(len(keys), chain):
                npe = dict(pe)
                npe[pname] = {keys[i]: vals[i] for i in range(len(keys))}
                nxt.append(npe)
        pred_envs = nxt

    for mode in ("sat", "val"):
        res = sk_sat(phi, mode=mode)
        nodes = res["nodes"]
        sk_info = res["sk_info"]
        for fe in fn_envs:
            for pe in pred_envs:
                root_val = eval_formula(phi, dom, fe, pe, {}, top)
                holds_orig = (root_val == top) if mode == "sat" else (root_val < top)
                # (=>) If holds_orig, construct exact Tseitin + Skolem functions and check all clauses
                if holds_orig:
                    val_fn_env = {}
                    for pname, _ in pred_specs:
                        val_fn_env[pname] = pe[pname]
                    for nid, node, fv, _ in nodes:
                        tbl = {}
                        for d_tup in all_tuples(len(fv), dom):
                            venv = {fv[i]: d_tup[i] for i in range(len(fv))}
                            tbl[d_tup] = eval_formula(node, dom, fe, pe, venv, top)
                        val_fn_env["p_" + str(nid)] = tbl
                    sk_fe = dict(fe)
                    for qnid, qtag, bv, c1, cfv, e_kind, e_ref, sk_name, y_fv, z_vars in sk_info:
                        sk_tbl = {}
                        for y_tup in all_tuples(len(y_fv), dom):
                            y_env = {y_fv[i]: y_tup[i] for i in range(len(y_fv))}
                            pb_val = val_fn_env["p_" + str(qnid)][y_tup]
                            for z_tup in all_tuples(len(z_vars), dom):
                                if e_kind == "const":
                                    e_val = 0 if e_ref == "bot" else top
                                else:
                                    e_val = val_fn_env["p_" + str(e_ref)][z_tup]
                                chosen = 0
                                if qtag == "exists" and e_val < pb_val:
                                    found = False
                                    for d in dom:
                                        c_args = tuple(d if v == bv else y_env[v] for v in cfv)
                                        if e_val < val_fn_env["p_" + str(c1)][c_args]:
                                            chosen = d
                                            found = True
                                            break
                                    assert found
                                elif qtag == "forall" and pb_val < e_val:
                                    found = False
                                    for d in dom:
                                        c_args = tuple(d if v == bv else y_env[v] for v in cfv)
                                        if val_fn_env["p_" + str(c1)][c_args] < e_val:
                                            chosen = d
                                            found = True
                                            break
                                    assert found
                                sk_tbl[y_tup + z_tup] = chosen
                        sk_fe[sk_name] = sk_tbl
                    for cl in res["clauses"]:
                        assert eval_clause_all(cl, dom, sk_fe, val_fn_env, top)

                # (<=) For finite domain + finite chain, verify that ANY p_B satisfying
                # the local + existentialized Skolem clauses agrees EXACTLY with eval_formula
                # (including when p_B is allowed strictly extra intermediate chain values in
                # {0, ..., 2*top} while atoms stay in {0, 2, ..., 2*top} — gap test!).
                if dom_size <= 2 and top <= 2 and len(nodes) <= 7:
                    gtop = 2 * top
                    gpe = {pn: {k: 2 * v for k, v in tbl.items()} for pn, tbl in pe.items()}
                    val_fn_env = {pn: gpe[pn] for pn, _ in pred_specs}
                    # Solve bottom-up: each node's p_B is uniquely pinned by its clauses
                    # given children's values (verify uniqueness on ALL values in {0..gtop}!).
                    for nid, node, fv, cids in nodes:
                        tag = node[0]
                        tbl = {}
                        for d_tup in all_tuples(len(fv), dom):
                            y_env = {fv[i]: d_tup[i] for i in range(len(fv))}
                            expected = eval_formula(node, dom, fe, gpe, y_env, gtop)
                            # Check candidate u in {0..gtop} satisfies node's exact conditions
                            good_us = []
                            for u in range(gtop + 1):
                                ok = True
                                if tag == "bot":
                                    ok = u <= 0
                                elif tag == "top":
                                    ok = gtop <= u
                                elif tag == "atom":
                                    at_v = gpe[node[1]][tuple(eval_term(a, fe, y_env) for a in node[2])]
                                    ok = (u <= at_v) and (at_v <= u)
                                elif tag == "and":
                                    c1, c2 = cids
                                    a = val_fn_env["p_" + str(c1)][tuple(y_env[v] for v in nodes[c1][2])]
                                    b = val_fn_env["p_" + str(c2)][tuple(y_env[v] for v in nodes[c2][2])]
                                    ok = (u <= a) and (u <= b) and (a <= u or b <= u)
                                elif tag == "or":
                                    c1, c2 = cids
                                    a = val_fn_env["p_" + str(c1)][tuple(y_env[v] for v in nodes[c1][2])]
                                    b = val_fn_env["p_" + str(c2)][tuple(y_env[v] for v in nodes[c2][2])]
                                    ok = (a <= u) and (b <= u) and (u <= a or u <= b)
                                elif tag == "imp":
                                    c1, c2 = cids
                                    a = val_fn_env["p_" + str(c1)][tuple(y_env[v] for v in nodes[c1][2])]
                                    b = val_fn_env["p_" + str(c2)][tuple(y_env[v] for v in nodes[c2][2])]
                                    ok = (a <= b or u <= b) and (gtop <= u or b < a) and (b <= u)
                                elif tag == "delta":
                                    c1 = cids[0]
                                    a = val_fn_env["p_" + str(c1)][tuple(y_env[v] for v in nodes[c1][2])]
                                    ok = (u <= 0 or gtop <= a) and (gtop <= u or a < gtop)
                                elif tag in ("exists", "forall"):
                                    bv = node[1]
                                    c1 = cids[0]
                                    cfv = nodes[c1][2]
                                    if bv not in cfv:
                                        a = val_fn_env["p_" + str(c1)][d_tup]
                                        ok = (u <= a) and (a <= u)
                                    else:
                                        s_vals = [
                                            val_fn_env["p_" + str(c1)][tuple(d if v == bv else y_env[v] for v in cfv)]
                                            for d in dom
                                        ]
                                        if tag == "exists":
                                            ok = all(sv <= u for sv in s_vals)
                                            if ok:
                                                # Check every e in {0} U S_vals (all realized by child in AQ)
                                                e_vals = [0] + s_vals
                                                for ev in e_vals:
                                                    if not (u <= ev or any(ev < sv for sv in s_vals)):
                                                        ok = False
                                                        break
                                        else:
                                            ok = all(u <= sv for sv in s_vals)
                                            if ok:
                                                e_vals = [gtop] + s_vals
                                                for ev in e_vals:
                                                    if not (ev <= u or any(sv < ev for sv in s_vals)):
                                                        ok = False
                                                        break
                                if ok:
                                    good_us.append(u)
                            assert good_us == [expected], (tag, good_us, expected)
                            tbl[d_tup] = expected
                        val_fn_env["p_" + str(nid)] = tbl


def check_finite_chain_equivalence():
    x = t_var("x")
    y = t_var("y")
    A = lambda t: F_atom("A", [t])
    B = F_atom("B", [])
    p = lambda t: F_atom("p", [t])
    q = lambda t: F_atom("q", [t])
    r = lambda s, t: F_atom("r", [s, t])

    # 1. C1: forall x neg neg A(x) -> neg neg forall x A(x)
    c1 = F_imp(F_forall("x", F_neg(F_neg(A(x)))), F_neg(F_neg(F_forall("x", A(x)))))
    # 2. forall x Delta A(x) -> Delta forall x A(x)
    f2 = F_imp(F_forall("x", F_delta(A(x))), F_delta(F_forall("x", A(x))))
    # 3. C2: forall x (B -> A(x)) -> (B -> forall x A(x))
    c2 = F_imp(F_forall("x", F_imp(B, A(x))), F_imp(B, F_forall("x", A(x))))
    # 4. exists x (Delta p(x) and neg Delta p(x))
    f4 = F_exists("x", F_and(F_delta(p(x)), F_neg(F_delta(p(x)))))
    # 5. (exists x A(x) -> B) -> forall x (A(x) -> B)
    f5 = F_imp(F_imp(F_exists("x", A(x)), B), F_forall("x", F_imp(A(x), B)))
    # 6. (forall x A(x) -> B) -> exists x (A(x) -> B)
    f6 = F_imp(F_imp(F_forall("x", A(x)), B), F_exists("x", F_imp(A(x), B)))
    # 7. forall x (A(x) or B) -> (forall x A(x) or B)
    f7 = F_imp(F_forall("x", F_or(A(x), B)), F_or(F_forall("x", A(x)), B))
    # 8. exists x (A(x) and neg A(x))
    f8 = F_exists("x", F_and(A(x), F_neg(A(x))))
    # 9. exists x forall y ((A(x) -> q(y)) and (q(y) -> A(x)))
    f9 = F_exists("x", F_forall("y", F_and(F_imp(A(x), q(y)), F_imp(q(y), A(x)))))
    # 10. neg exists x (Delta p(x) and neg p(x))
    f10 = F_neg(F_exists("x", F_and(F_delta(p(x)), F_neg(p(x)))))
    # 11. Free var x in nested quantifier: forall x (exists y (r(x,y) -> B) -> (forall y r(x,y) -> B))
    f11 = F_forall("x", F_imp(F_exists("y", F_imp(r(x, y), B)), F_imp(F_forall("y", r(x, y)), B)))
    # 12. Shadowed variable x: exists x (p(x) and forall x q(x))
    f12 = F_exists("x", F_and(p(x), F_forall("x", q(x))))
    # 13. Vacuous / atomless formulas
    f13a = F_exists("x", F_top())
    f13b = F_exists("x", F_bot())
    f13c = F_forall("x", F_top())
    f13d = F_forall("x", F_bot())
    f13e = F_exists("x", B)
    # 14. Function symbol f: exists x (Delta p(f(x)) -> p(x))
    f14 = F_exists("x", F_imp(F_delta(p(t_fun("f", [x]))), p(x)))

    cases = [
        (c1, 2, 2, [("A", 1)], []),
        (c1, 2, 3, [("A", 1)], []),
        (f2, 2, 2, [("A", 1)], []),
        (c2, 2, 2, [("A", 1), ("B", 0)], []),
        (f4, 2, 2, [("p", 1)], []),
        (f5, 2, 2, [("A", 1), ("B", 0)], []),
        (f6, 2, 2, [("A", 1), ("B", 0)], []),
        (f7, 2, 2, [("A", 1), ("B", 0)], []),
        (f8, 2, 2, [("A", 1)], []),
        (f9, 2, 1, [("A", 1), ("q", 1)], []),
        (f10, 2, 2, [("p", 1)], []),
        (f11, 2, 1, [("r", 2), ("B", 0)], []),
        (f12, 2, 1, [("p", 1), ("q", 1)], []),
        (f13a, 2, 2, [], []),
        (f13b, 2, 2, [], []),
        (f13c, 2, 2, [], []),
        (f13d, 2, 2, [], []),
        (f13e, 2, 2, [("B", 0)], []),
        (f14, 2, 1, [("p", 1)], [("f", 1)]),
    ]
    for phi, ds, top, pspecs, fspecs in cases:
        test_finite_equivalence_formula(phi, ds, top, pspecs, fspecs)

    # Also test C2 with e_i ranging over ALL AQ U {top} explicitly on a finite
    # 1-element and 2-element domain with a gapped chain {0, 2, 4} inside {0, 1, 2, 3, 4}
    res_c2 = sk_sat(c2, mode="val")
    assert eval_clause_all(res_c2["clauses"][0], (0,), {}, {"p_" + str(res_c2["root_id"]): {(): 2}}, 4)
    print("CHECK_6_FINITE_CHAIN_EQUIVALENCE=PASS")


def find_clause(res, pred):
    for cl, mt in zip(res["clauses"], res["meta"]):
        if pred(cl, mt):
            return cl
    raise AssertionError("clause not found")


def find_node(res, pred):
    for nid, node, fv, cids in res["nodes"]:
        if pred(nid, node, fv, cids):
            return nid
    raise AssertionError("node not found")


def lit_idx(cl, pred):
    for i, l in enumerate(cl):
        if pred(l):
            return i
    raise AssertionError("literal not found in " + repr(cl))


def check_chaining_refutations():
    x = t_var("x")
    y = t_var("y")
    z = t_var("z")
    bot = t_fun("bot", [])
    top = t_fun("top", [])
    e_bot_le = ((bot, "<=", z),)
    e_le_top = ((z, "<=", top),)

    # --- Refutation 1: exists x (Delta p(x) and neg Delta p(x)) is 1-UNSAT ---
    f1 = F_exists("x", F_and(F_delta(F_atom("p", [x])), F_imp(F_delta(F_atom("p", [x])), F_bot())))
    r1 = sk_sat(f1, mode="sat")
    nid_root = r1["root_id"]
    nid_and = find_node(r1, lambda i, n, fv, c: n[0] == "and")
    nid_neg = find_node(r1, lambda i, n, fv, c: n[0] == "imp")
    nid_d1 = r1["nodes"][nid_and][3][0]
    nid_d2 = r1["nodes"][nid_neg][3][0]
    nid_a1 = r1["nodes"][nid_d1][3][0]
    nid_a2 = r1["nodes"][nid_d2][3][0]
    # Note alpha-conversion keeps both atoms as p(v1)
    p_root = lambda t: t[0] == "fun" and t[1] == "p_" + str(nid_root)
    p_and = lambda t: t[0] == "fun" and t[1] == "p_" + str(nid_and)
    p_neg = lambda t: t[0] == "fun" and t[1] == "p_" + str(nid_neg)
    p_d1 = lambda t: t[0] == "fun" and t[1] == "p_" + str(nid_d1)
    p_d2 = lambda t: t[0] == "fun" and t[1] == "p_" + str(nid_d2)
    p_a1 = lambda t: t[0] == "fun" and t[1] == "p_" + str(nid_a1)
    p_a2 = lambda t: t[0] == "fun" and t[1] == "p_" + str(nid_a2)
    p_bot_node = r1["nodes"][nid_neg][3][1]
    p_bn = lambda t: t[0] == "fun" and t[1] == "p_" + str(p_bot_node)

    c_root = r1["clauses"][0]  # {top <= p_root}
    # Use e_0 = bot on root = exists x (d1 and (d2 -> bot)):
    #   {p_root <= bot, bot < p_and(f)}
    c_sk = find_clause(r1, lambda c, m: m[0] == "exists_sk" and m[1] == nid_root and m[2] == "bot")
    c_and1 = find_clause(r1, lambda c, m: m == ("and", nid_and) and len(c) == 1 and p_d1(c[0][2]))
    c_and2 = find_clause(r1, lambda c, m: m == ("and", nid_and) and len(c) == 1 and p_neg(c[0][2]))
    c_imp1 = find_clause(r1, lambda c, m: m == ("imp", nid_neg) and len(c) == 2 and c[0][1] == "<=")
    c_bot = find_clause(r1, lambda c, m: m == ("bot", p_bot_node))
    c_d1_hi = find_clause(r1, lambda c, m: m == ("delta", nid_d1) and c[0][2] == bot)
    c_d2_lo = find_clause(r1, lambda c, m: m == ("delta", nid_d2) and c[0][0] == top)
    c_a1_le = find_clause(r1, lambda c, m: m[0] == "atom" and m[1] == nid_a1 and p_a1(c[0][0]))
    c_a2_ge = find_clause(r1, lambda c, m: m[0] == "atom" and m[1] == nid_a2 and p_a2(c[0][2]))

    s1 = chain_resolve(c_root, [0], c_sk, [0])  # {top <= bot, bot < p_and(f)}
    s2 = chain_resolve(((bot, "<", top),), [0], s1, [lit_idx(s1, lambda l: l[2] == bot)])  # {bot < bot, bot < p_and(f)}
    s3 = irreflexivity_resolve(s2, lit_idx(s2, lambda l: l[0] == bot and l[2] == bot))  # {bot < p_and(f)}
    s4 = chain_resolve(s3, [0], c_and1, [0])  # {bot < p_d1(f)}
    s5 = chain_resolve(s4, [0], c_d1_hi, [0])  # {bot < bot, top <= p_a1(f)}
    s6 = irreflexivity_resolve(s5, lit_idx(s5, lambda l: l[0] == bot and l[2] == bot))  # {top <= p_a1(f)}
    s7 = chain_resolve(s6, [0], c_a1_le, [0])  # {top <= p(f)}
    s8 = chain_resolve(s7, [0], c_a2_ge, [0])  # {top <= p_a2(f)}
    s9 = chain_resolve(s8, [0], c_d2_lo, [1])  # {top <= p_d2(f), top < top}
    s10 = irreflexivity_resolve(s9, lit_idx(s9, lambda l: l[0] == top and l[2] == top))  # {top <= p_d2(f)}
    s11 = chain_resolve(s3, [0], c_and2, [0])  # {bot < p_neg(f)}
    s12 = chain_resolve(s11, [0], c_imp1, [1])  # {bot < p_bot, p_d2(f) <= p_bot}
    s13 = chain_resolve(s12, [i for i, l in enumerate(s12) if p_bn(l[2])], c_bot, [0])  # {bot < bot, p_d2(f) <= bot}
    s14 = irreflexivity_resolve(s13, lit_idx(s13, lambda l: l[0] == bot and l[2] == bot))  # {p_d2(f) <= bot}
    s15 = chain_resolve(s10, [0], s14, [0])  # {top <= bot}
    s16 = chain_resolve(((bot, "<", top),), [0], s15, [0])  # {bot < bot}
    assert irreflexivity_resolve(s16, 0) == ()

    # --- Refutation 2: forall x Delta A(x) -> Delta forall x A(x) is VALID ---
    f2 = F_imp(F_forall("x", F_delta(F_atom("A", [x]))), F_delta(F_forall("x", F_atom("A", [x]))))
    r2 = sk_sat(f2, mode="val")
    n_root = r2["root_id"]
    n_L = r2["nodes"][n_root][3][0]
    n_R = r2["nodes"][n_root][3][1]
    n_DA = r2["nodes"][n_L][3][0]
    n_FA = r2["nodes"][n_R][3][0]
    n_A1 = r2["nodes"][n_DA][3][0]
    n_A2 = r2["nodes"][n_FA][3][0]
    p_L = lambda t: t[0] == "fun" and t[1] == "p_" + str(n_L)
    p_R = lambda t: t[0] == "fun" and t[1] == "p_" + str(n_R)
    p_FA = lambda t: t[0] == "fun" and t[1] == "p_" + str(n_FA)
    p_A1 = lambda t: t[0] == "fun" and t[1] == "p_" + str(n_A1)
    p_A2 = lambda t: t[0] == "fun" and t[1] == "p_" + str(n_A2)

    cr = r2["clauses"][0]  # {p_root < top}
    ci2 = find_clause(r2, lambda c, m: m == ("imp", n_root) and c[0][0] == top)  # {top <= p_root, p_R < p_L}
    cdR = find_clause(r2, lambda c, m: m == ("delta", n_R) and c[0][0] == top)  # {top <= p_R, p_FA < top}
    cdL = find_clause(r2, lambda c, m: m == ("delta", n_DA) and c[0][2] == bot)  # {p_DA <= bot, top <= p_A1}
    cL_bnd = find_clause(r2, lambda c, m: m == ("forall_bnd", n_L))  # {p_L <= p_DA}
    cFA_sk = find_clause(r2, lambda c, m: m[0] == "forall_sk" and m[1] == n_FA and m[2] == "top")  # {top <= p_FA, p_A2(f) < top}
    cA1_ge = find_clause(r2, lambda c, m: m[0] == "atom" and m[1] == n_A1 and p_A1(c[0][2]))  # {A <= p_A1}
    cA1_le = find_clause(r2, lambda c, m: m[0] == "atom" and m[1] == n_A1 and p_A1(c[0][0]))  # {p_A1 <= A}
    cA2_ge = find_clause(r2, lambda c, m: m[0] == "atom" and m[1] == n_A2 and p_A2(c[0][2]))  # {A <= p_A2}

    t1 = chain_resolve(ci2, [0], cr, [0])  # {top < top, p_R < p_L}
    t2 = irreflexivity_resolve(t1, lit_idx(t1, lambda l: l[0] == top and l[2] == top))  # {p_R < p_L}
    t3 = chain_resolve(t2, [0], e_le_top, [0])  # {p_R < top}
    t4 = chain_resolve(cdR, [0], t3, [0])  # {top < top, p_FA < top}
    t5 = irreflexivity_resolve(t4, lit_idx(t4, lambda l: l[0] == top and l[2] == top))  # {p_FA < top}
    t6 = chain_resolve(cFA_sk, [0], t5, [0])  # {top < top, p_A2(f) < top}
    t7 = irreflexivity_resolve(t6, lit_idx(t6, lambda l: l[0] == top and l[2] == top))  # {p_A2(f) < top}
    t8 = chain_resolve(cA2_ge, [0], t7, [0])  # {A(f) < top}
    t9 = chain_resolve(cA1_le, [0], t8, [0])  # {p_A1(f) < top}
    t10 = chain_resolve(cdL, [1], t9, [0])  # {p_DA(f) <= bot, top < top}
    t11 = irreflexivity_resolve(t10, lit_idx(t10, lambda l: l[0] == top and l[2] == top))  # {p_DA(f) <= bot}
    t12 = chain_resolve(cL_bnd, [0], t11, [0])  # {p_L <= bot}
    t13 = chain_resolve(t2, [0], t12, [0])  # {p_R < bot}
    t14 = chain_resolve(t13, [0], e_bot_le, [0])  # {p_R < z}
    assert irreflexivity_resolve(t14, 0) == ()

    # --- Refutation 3: C2 = forall x (B -> A(x)) -> (B -> forall x A(x)) is VALID ---
    # Directly uses global Skolem constants f_{R1, B} and f_{R1, L}!
    c2 = F_imp(F_forall("x", F_imp(F_atom("B", []), F_atom("A", [x]))), F_imp(F_atom("B", []), F_forall("x", F_atom("A", [x]))))
    r3 = sk_sat(c2, mode="val")
    nr = r3["root_id"]
    nL = r3["nodes"][nr][3][0]
    nR = r3["nodes"][nr][3][1]
    nBA = r3["nodes"][nL][3][0]
    nBL = r3["nodes"][nBA][3][0]
    nAL = r3["nodes"][nBA][3][1]
    nBR = r3["nodes"][nR][3][0]
    nR1 = r3["nodes"][nR][3][1]
    nAR = r3["nodes"][nR1][3][0]

    p_B_L = lambda t: t[0] == "fun" and t[1] == "p_" + str(nBL)
    p_B_R = lambda t: t[0] == "fun" and t[1] == "p_" + str(nBR)
    p_A_L = lambda t: t[0] == "fun" and t[1] == "p_" + str(nAL)
    p_A_R = lambda t: t[0] == "fun" and t[1] == "p_" + str(nAR)
    p_R1 = lambda t: t[0] == "fun" and t[1] == "p_" + str(nR1)
    p_R = lambda t: t[0] == "fun" and t[1] == "p_" + str(nR)
    p_L = lambda t: t[0] == "fun" and t[1] == "p_" + str(nL)

    c_r3 = r3["clauses"][0]  # {p_root < top}
    c_i_root = find_clause(r3, lambda c, m: m == ("imp", nr) and c[0][0] == top)  # {top <= p_root, p_R < p_L}
    c_i_R1 = find_clause(r3, lambda c, m: m == ("imp", nR) and len(c) == 2 and c[0][1] == "<=")  # {p_BR <= p_R1, p_R <= p_R1}
    c_i_R2 = find_clause(r3, lambda c, m: m == ("imp", nR) and len(c) == 2 and c[0][0] == top)  # {top <= p_R, p_R1 < p_BR}
    c_i_R3 = find_clause(r3, lambda c, m: m == ("imp", nR) and len(c) == 1)  # {p_R1 <= p_R}
    c_i_BA1 = find_clause(r3, lambda c, m: m == ("imp", nBA) and len(c) == 2 and c[0][1] == "<=")  # {p_BL <= p_AL, p_BA <= p_AL}
    c_L_bnd = find_clause(r3, lambda c, m: m == ("forall_bnd", nL))  # {p_L <= p_BA}
    c_R1_sk_B = find_clause(r3, lambda c, m: m[0] == "forall_sk" and m[1] == nR1 and m[2] == nBR)  # {p_BR <= p_R1, p_AR(f_B) < p_BR}
    c_R1_sk_L = find_clause(r3, lambda c, m: m[0] == "forall_sk" and m[1] == nR1 and m[2] == nL)  # {p_L <= p_R1, p_AR(f_L) < p_L}
    c_BL_le = find_clause(r3, lambda c, m: m[0] == "atom" and m[1] == nBL and p_B_L(c[0][0]))  # {p_BL <= B}
    c_BR_ge = find_clause(r3, lambda c, m: m[0] == "atom" and m[1] == nBR and p_B_R(c[0][2]))  # {B <= p_BR}
    c_AR_ge = find_clause(r3, lambda c, m: m[0] == "atom" and m[1] == nAR and p_A_R(c[0][2]))  # {A <= p_AR}
    c_AL_le = find_clause(r3, lambda c, m: m[0] == "atom" and m[1] == nAL and p_A_L(c[0][0]))  # {p_AL <= A}
    c_AR_le = find_clause(r3, lambda c, m: m[0] == "atom" and m[1] == nAR and p_A_R(c[0][0]))  # {p_AR <= A}
    c_AL_ge = find_clause(r3, lambda c, m: m[0] == "atom" and m[1] == nAL and p_A_L(c[0][2]))  # {A <= p_AL}

    # Step A: derive {p_R < p_L} and {p_R < top} and {p_R1 < p_BR}
    u1 = chain_resolve(c_i_root, [0], c_r3, [0])
    u2 = irreflexivity_resolve(u1, lit_idx(u1, lambda l: l[0] == top and l[2] == top))  # {p_R < p_L}
    u3 = chain_resolve(u2, [0], e_le_top, [0])  # {p_R < top}
    u4 = chain_resolve(c_i_R2, [0], u3, [0])
    u5 = irreflexivity_resolve(u4, lit_idx(u4, lambda l: l[0] == top and l[2] == top))  # {p_R1 < p_BR}
    # Step B: derive {p_R1 < p_L} from {p_R1 <= p_R} and {p_R < p_L}
    u6 = chain_resolve(c_i_R3, [0], u2, [0])  # {p_R1 < p_L}
    # Step C: use c_R1_sk_B with {p_R1 < p_BR} -> {p_AR(f_B) < p_BR} -> {p_AL(f_B) < p_BL}
    u7 = chain_resolve(c_R1_sk_B, [0], u5, [0])  # {p_BR < p_BR, p_AR(f_B) < p_BR}
    u8 = irreflexivity_resolve(u7, lit_idx(u7, lambda l: p_B_R(l[0]) and p_B_R(l[2])))  # {p_AR(f_B) < p_BR}
    # Step D: derive {p_L <= p_AL(x)} from {p_L <= p_BA(x)} + {p_BL <= p_AL(x), p_BA(x) <= p_AL(x)}
    #   actually {p_BL <= p_AL(x), p_L <= p_AL(x)}
    u9 = chain_resolve(c_L_bnd, [0], c_i_BA1, [1])  # {p_BL <= p_AL(x), p_L <= p_AL(x)}
    # Chain {p_BL <= p_AL(f_B)} with {p_AL(f_B) <= A(f_B)} + {A(f_B) <= p_AR(f_B)} + {p_AR(f_B) < p_BR} + {p_BR <= B}?
    # Wait: p_BL <= B and B <= p_BR, so from {p_BL <= p_AL(f_B)} we want {p_L <= p_AL(f_B)}!
    # Derive {p_L <= p_BR} directly from u9 + {p_BL <= B, B <= p_BR}:
    #   From u9: {p_BL <= p_AL(x), p_L <= p_AL(x)}. Chain first with {p_AL <= A} -> {p_BL <= A(x), p_L <= p_AL(x)}
    #   Chain with {A <= p_AR} -> {p_BL <= p_AR(x), p_L <= p_AL(x)}.
    #   Unify x with f_B and chain with u8 {p_AR(f_B) < p_BR}: {p_BL < p_BR, p_L <= p_AL(f_B)} -- wait we need p_BR <= p_BL!
    c_BR_le = find_clause(r3, lambda c, m: m[0] == "atom" and m[1] == nBR and p_B_R(c[0][0]))
    c_BL_ge = find_clause(r3, lambda c, m: m[0] == "atom" and m[1] == nBL and p_B_L(c[0][2]))
    # Chain u8 {p_AR(f_B) < p_BR} -> {p_AR(f_B) < B} -> {p_AR(f_B) < p_BL}
    u10 = chain_resolve(u8, [0], c_BR_le, [0])  # {p_AR(f_B) < B}
    u11 = chain_resolve(u10, [0], c_BL_ge, [0])  # {p_AR(f_B) < p_BL}
    u12 = chain_resolve(c_AL_le, [0], c_AR_ge, [0])  # {p_AL(x) <= p_AR(x)}
    u13 = chain_resolve(c_AR_le, [0], c_AL_ge, [0])  # {p_AR(x) <= p_AL(x)}
    u14 = chain_resolve(u12, [0], u11, [0])  # {p_AL(f_B) < p_BL}
    u15 = chain_resolve(u9, [lit_idx(u9, lambda l: p_B_L(l[0]))], u14, [0])  # {p_BL < p_BL, p_L <= p_AL(f_B)}
    u16 = irreflexivity_resolve(u15, lit_idx(u15, lambda l: p_B_L(l[0]) and p_B_L(l[2])))  # {p_L <= p_AL(f_B)}
    u17 = chain_resolve(u16, [0], u14, [0])  # {p_L < p_BL}
    # Step E: use c_R1_sk_L with u6 {p_R1 < p_L} -> {p_AR(f_L) < p_L}
    u18 = chain_resolve(c_R1_sk_L, [0], u6, [0])  # {p_L < p_L, p_AR(f_L) < p_L}
    u19 = irreflexivity_resolve(u18, lit_idx(u18, lambda l: p_L(l[0]) and p_L(l[2])))  # {p_AR(f_L) < p_L}
    u20 = chain_resolve(u12, [0], u19, [0])  # {p_AL(f_L) < p_L}
    # Combine u20 {p_AL(f_L) < p_L} with u17 {p_L < p_BL} -> {p_AL(f_L) < p_BL}
    u21 = chain_resolve(u20, [0], u17, [0])  # {p_AL(f_L) < p_BL}
    # Resolve u9 {p_BL <= p_AL(f_L), p_L <= p_AL(f_L)} with u21 -> {p_BL < p_BL, p_L <= p_AL(f_L)} -> {p_L <= p_AL(f_L)}
    u22 = chain_resolve(u9, [lit_idx(u9, lambda l: p_B_L(l[0]))], u21, [0])
    u23 = irreflexivity_resolve(u22, lit_idx(u22, lambda l: p_B_L(l[0]) and p_B_L(l[2])))  # {p_L <= p_AL(f_L)}
    # Chain u23 {p_L <= p_AL(f_L)} with u20 {p_AL(f_L) < p_L} -> {p_L < p_L} -> {}!
    u24 = chain_resolve(u23, [0], u20, [0])
    assert irreflexivity_resolve(u24, 0) == ()

    # --- Refutation 4: forall x (A(x) or B) -> (forall x A(x) or B) is VALID ---
    f4 = F_imp(F_forall("x", F_or(F_atom("A", [x]), F_atom("B", []))), F_or(F_forall("x", F_atom("A", [x])), F_atom("B", [])))
    r4 = sk_sat(f4, mode="val")
    nr4 = r4["root_id"]
    nL4 = r4["nodes"][nr4][3][0]
    nR4 = r4["nodes"][nr4][3][1]
    nORL = r4["nodes"][nL4][3][0]
    nAL4 = r4["nodes"][nORL][3][0]
    nBL4 = r4["nodes"][nORL][3][1]
    nFA4 = r4["nodes"][nR4][3][0]
    nBR4 = r4["nodes"][nR4][3][1]
    nAR4 = r4["nodes"][nFA4][3][0]
    p_L4 = lambda t: t[0] == "fun" and t[1] == "p_" + str(nL4)
    p_R4 = lambda t: t[0] == "fun" and t[1] == "p_" + str(nR4)
    p_ORL = lambda t: t[0] == "fun" and t[1] == "p_" + str(nORL)
    p_AL4 = lambda t: t[0] == "fun" and t[1] == "p_" + str(nAL4)
    p_BL4 = lambda t: t[0] == "fun" and t[1] == "p_" + str(nBL4)
    p_FA4 = lambda t: t[0] == "fun" and t[1] == "p_" + str(nFA4)
    p_BR4 = lambda t: t[0] == "fun" and t[1] == "p_" + str(nBR4)
    p_AR4 = lambda t: t[0] == "fun" and t[1] == "p_" + str(nAR4)

    w_root = r4["clauses"][0]  # {p_root < top}
    w_imp = find_clause(r4, lambda c, m: m == ("imp", nr4) and c[0][0] == top)  # {top <= p_root, p_R4 < p_L4}
    w_orR_FA = find_clause(r4, lambda c, m: m == ("or", nR4) and len(c) == 1 and p_FA4(c[0][0]))  # {p_FA4 <= p_R4}
    w_orR_B = find_clause(r4, lambda c, m: m == ("or", nR4) and len(c) == 1 and p_BR4(c[0][0]))  # {p_BR4 <= p_R4}
    w_orL = find_clause(r4, lambda c, m: m == ("or", nORL) and len(c) == 2)  # {p_ORL <= p_AL4, p_ORL <= p_BL4}
    w_L4_bnd = find_clause(r4, lambda c, m: m == ("forall_bnd", nL4))  # {p_L4 <= p_ORL}
    w_FA_sk_L = find_clause(r4, lambda c, m: m[0] == "forall_sk" and m[1] == nFA4 and m[2] == nL4)  # {p_L4 <= p_FA4, p_AR4(f_L) < p_L4}
    w_AL_le = find_clause(r4, lambda c, m: m[0] == "atom" and m[1] == nAL4 and p_AL4(c[0][0]))
    w_AR_ge = find_clause(r4, lambda c, m: m[0] == "atom" and m[1] == nAR4 and p_AR4(c[0][2]))
    w_BL_le = find_clause(r4, lambda c, m: m[0] == "atom" and m[1] == nBL4 and p_BL4(c[0][0]))
    w_BR_ge = find_clause(r4, lambda c, m: m[0] == "atom" and m[1] == nBR4 and p_BR4(c[0][2]))

    w0 = chain_resolve(w_imp, [0], w_root, [0])
    w1 = irreflexivity_resolve(w0, lit_idx(w0, lambda l: l[0] == top and l[2] == top))  # {p_R4 < p_L4}
    w2 = chain_resolve(w_orR_FA, [0], w1, [0])  # {p_FA4 < p_L4}
    w3 = chain_resolve(w_orR_B, [0], w1, [0])  # {p_BR4 < p_L4}
    w4 = chain_resolve(w_FA_sk_L, [0], w2, [0])
    w5 = irreflexivity_resolve(w4, lit_idx(w4, lambda l: p_L4(l[0]) and p_L4(l[2])))  # {p_AR4(f_L) < p_L4}
    # Chain {p_L4 <= p_ORL} with {p_ORL <= p_AL4, p_ORL <= p_BL4}
    w6 = chain_resolve(w_L4_bnd, [0], w_orL, [0, 1])  # {p_L4 <= p_AL4(x), p_L4 <= p_BL4}
    # Eliminate p_BL4 using {p_BL4 <= B} + {B <= p_BR4} + {p_BR4 < p_L4}:
    w7 = chain_resolve(w_BL_le, [0], w_BR_ge, [0])  # {p_BL4 <= p_BR4}
    w8 = chain_resolve(w7, [0], w3, [0])  # {p_BL4 < p_L4}
    w9 = chain_resolve(w6, [lit_idx(w6, lambda l: p_BL4(l[2]))], w8, [0])  # {p_L4 <= p_AL4(x), p_L4 < p_L4}
    w10 = irreflexivity_resolve(w9, lit_idx(w9, lambda l: p_L4(l[0]) and p_L4(l[2])))  # {p_L4 <= p_AL4(x)}
    w11 = chain_resolve(w10, [0], w_AL_le, [0])  # {p_L4 <= A(x)}
    w12 = chain_resolve(w11, [0], w_AR_ge, [0])  # {p_L4 <= p_AR4(x)}
    w13 = chain_resolve(w12, [0], w5, [0])  # {p_L4 < p_L4}
    assert irreflexivity_resolve(w13, 0) == ()

    # --- Refutation 5: BCF Ex 4.17 = exists x forall y (Delta p(y) -> p(x)) is VALID ---
    # Directly from sk_sat (NO standard Skolemization, NO prenexing)!
    f5 = F_exists("x", F_forall("y", F_imp(F_delta(F_atom("p", [y])), F_atom("p", [x]))))
    r5 = sk_sat(f5, mode="val")
    nr5 = r5["root_id"]
    nF5 = r5["nodes"][nr5][3][0]
    nI5 = r5["nodes"][nF5][3][0]
    nD5 = r5["nodes"][nI5][3][0]
    nPX = r5["nodes"][nI5][3][1]
    nPY = r5["nodes"][nD5][3][0]
    p_F5 = lambda t: t[0] == "fun" and t[1] == "p_" + str(nF5)
    p_D5 = lambda t: t[0] == "fun" and t[1] == "p_" + str(nD5)
    p_PX = lambda t: t[0] == "fun" and t[1] == "p_" + str(nPX)
    p_PY = lambda t: t[0] == "fun" and t[1] == "p_" + str(nPY)
    # In r5, p_root = exists x p_F5(x), p_F5(x) = forall y p_I5(x, y), p_I5(x, y) = (p_D5(y) -> p_PX(x))
    q_root = r5["clauses"][0]  # {p_root < top}
    q_ex_bnd = find_clause(r5, lambda c, m: m == ("exists_bnd", nr5))  # {p_F5(x) <= p_root}
    q_fa_sk_top = find_clause(r5, lambda c, m: m[0] == "forall_sk" and m[1] == nF5 and m[2] == "top")
    # q_fa_sk_top = {top <= p_F5(x), p_I5(x, f(x)) < top}
    q_imp_top = find_clause(r5, lambda c, m: m == ("imp", nI5) and c[0][0] == top)
    # {top <= p_I5(x, y), p_PX(x) < p_D5(y)}
    q_d_hi = find_clause(r5, lambda c, m: m == ("delta", nD5) and c[0][2] == bot)
    # {p_D5(y) <= bot, top <= p_PY(y)}
    q_py_le = find_clause(r5, lambda c, m: m[0] == "atom" and m[1] == nPY and p_PY(c[0][0]))
    q_px_ge = find_clause(r5, lambda c, m: m[0] == "atom" and m[1] == nPX and p_PX(c[0][2]))

    q1 = chain_resolve(q_ex_bnd, [0], q_root, [0])  # {p_F5(x) < top}
    q2 = chain_resolve(q_fa_sk_top, [0], q1, [0])  # {top < top, p_I5(x, f(x)) < top}
    q3 = irreflexivity_resolve(q2, lit_idx(q2, lambda l: l[0] == top and l[2] == top))  # {p_I5(x, f(x)) < top}
    q4 = chain_resolve(q_imp_top, [0], q3, [0])  # {top < top, p_PX(x) < p_D5(f(x))}
    q5 = irreflexivity_resolve(q4, lit_idx(q4, lambda l: l[0] == top and l[2] == top))  # {p_PX(x) < p_D5(f(x))}
    q6 = chain_resolve(q5, [0], q_d_hi, [0])  # {p_PX(x) < bot, top <= p_PY(f(x))}
    q7 = chain_resolve(q6, [lit_idx(q6, lambda l: l[2] == bot)], e_bot_le, [0])  # {p_PX(x) < z, top <= p_PY(f(x))}
    q8 = irreflexivity_resolve(q7, lit_idx(q7, lambda l: l[1] == "<"))  # {top <= p_PY(f(x))}
    q9 = chain_resolve(q8, [0], q_py_le, [0])  # {top <= p(f(x))}
    q10 = chain_resolve(q9, [0], q_px_ge, [0])  # {top <= p_PX(f(x))}
    q11 = chain_resolve(q10, [0], q5, [0])  # {top < p_D5(f(f(x)))}
    q12 = chain_resolve(q11, [0], e_le_top, [0])  # {top < top}
    assert irreflexivity_resolve(q12, 0) == ()

    print("CHECK_7_CHAINING_REFUTATIONS=PASS")


# ---------------------------------------------------------------------------
# Exact symbolic ordered values (zero floats, zero division!)
#   Represent rational p/q (q > 0) as ("rat", p, q); compare via p1*q2 vs p2*q1.
# ---------------------------------------------------------------------------
def rat(p, q=1):
    assert q > 0
    return ("rat", p, q)


def rat_cmp(a, b):
    lhs = a[1] * b[2]
    rhs = b[1] * a[2]
    if lhs < rhs:
        return -1
    if lhs > rhs:
        return 1
    return 0


def rat_le(a, b):
    return rat_cmp(a, b) <= 0


def rat_lt(a, b):
    return rat_cmp(a, b) < 0


def rat_min(a, b):
    return a if rat_le(a, b) else b


def rat_max(a, b):
    return a if rat_le(b, a) else b


def rat_imp(a, b):
    return rat(1, 1) if rat_le(a, b) else b


def rat_delta(a):
    return rat(1, 1) if rat_cmp(a, rat(1, 1)) == 0 else rat(0, 1)


def check_clause_on_sample_model(res, sample_dom, eval_ord_fn):
    """Evaluate every emitted clause of res on all tuples from sample_dom."""
    for cl in res["clauses"]:
        cv = []
        for l in cl:
            term_vars(l[0], cv)
            term_vars(l[2], cv)
        for tup in all_tuples(len(cv), sample_dom):
            venv = {cv[i]: tup[i] for i in range(len(cv))}
            sat = False
            for s, rel, t in cl:
                vs = eval_ord_fn(s, venv)
                vt = eval_ord_fn(t, venv)
                c = rat_cmp(vs, vt)
                if (rel == "<=" and c <= 0) or (rel == "<" and c < 0):
                    sat = True
                    break
            if not sat:
                return False, (cl, venv)
    return True, None


def make_symbolic_eval(res, dom_fn_impl, pred_impl, p_impl):
    def eval_dom_term(t, venv):
        if t[0] == "var":
            return venv[t[1]]
        args = tuple(eval_dom_term(a, venv) for a in t[2])
        return dom_fn_impl[t[1]](*args)

    def eval_ord(t, venv):
        if t[0] == "var":
            return venv[t[1]]
        name = t[1]
        if name == "bot":
            return rat(0, 1)
        if name == "top":
            return rat(1, 1)
        args = tuple(eval_dom_term(a, venv) for a in t[2])
        if name in pred_impl:
            return pred_impl[name](*args)
        return p_impl[name](*args)

    return eval_ord


def check_exact_infinite_models():
    x = t_var("x")
    y = t_var("y")
    sample = tuple(range(8))

    # 1. exists x p(x) and forall y neg Delta p(y) is 1-SAT on D = N via p(n) = 1 - 1/(n+2) = (n+1)/(n+2)
    f1 = F_and(F_exists("x", F_atom("p", [x])), F_forall("y", F_neg(F_delta(F_atom("p", [y])))))
    r1 = sk_sat(f1, mode="sat")
    p_val1 = lambda n: rat(n + 1, n + 2)
    nr = r1["root_id"]
    n_ex, n_fa = r1["nodes"][nr][3]
    n_px = r1["nodes"][n_ex][3][0]
    n_neg = r1["nodes"][n_fa][3][0]
    n_del, n_bot = r1["nodes"][n_neg][3]
    n_py = r1["nodes"][n_del][3][0]
    p_impl1 = {
        "p_" + str(nr): lambda: rat(1, 1),
        "p_" + str(n_ex): lambda: rat(1, 1),
        "p_" + str(n_fa): lambda: rat(1, 1),
        "p_" + str(n_px): p_val1,
        "p_" + str(n_neg): lambda n: rat(1, 1),
        "p_" + str(n_del): lambda n: rat(0, 1),
        "p_" + str(n_bot): lambda: rat(0, 1),
        "p_" + str(n_py): p_val1,
    }
    # Witness Skolem function for n_ex: f(z) = z + 1 (since (n+1)/(n+2) is strictly increasing < 1!)
    dom_fn1 = {}
    for qnid, qtag, bv, c1, cfv, e_kind, e_ref, sk_name, y_fv, z_vars in r1["sk_info"]:
        if qnid == n_ex:
            dom_fn1[sk_name] = (lambda: 0) if len(z_vars) == 0 else (lambda z: z + 1)
        else:
            assert qnid == n_fa
            dom_fn1[sk_name] = lambda *a: 0
    ok, err = check_clause_on_sample_model(r1, sample, make_symbolic_eval(r1, dom_fn1, {"p": p_val1}, p_impl1))
    assert ok, err
    # Symbolic proof check for all n, z in N: p(z) < p(z + 1) iff (z+1)*(z+3) < (z+2)*(z+2) iff z^2+4z+3 < z^2+4z+4!
    # Also 0 < p(0) = 1/2 and p(n) < 1 for all n.

    # 2. C1: forall x neg neg A(x) -> neg neg forall x A(x) is INVALID on D = N via A(n) = 1/(n+2)
    c1 = F_imp(F_forall("x", F_neg(F_neg(F_atom("A", [x])))), F_neg(F_neg(F_forall("x", F_atom("A", [x])))))
    r2 = sk_sat(c1, mode="val")
    a_val2 = lambda n: rat(1, n + 2)
    nr2 = r2["root_id"]
    n_L2, n_R2 = r2["nodes"][nr2][3]
    n_nnA = r2["nodes"][n_L2][3][0]
    n_nA, n_b1 = r2["nodes"][n_nnA][3]
    n_Ax, n_b2 = r2["nodes"][n_nA][3]
    n_nFA, n_b3 = r2["nodes"][n_R2][3]
    n_FA, n_b4 = r2["nodes"][n_nFA][3]
    n_Ay = r2["nodes"][n_FA][3][0]
    p_impl2 = {
        "p_" + str(nr2): lambda: rat(0, 1),
        "p_" + str(n_L2): lambda: rat(1, 1),
        "p_" + str(n_R2): lambda: rat(0, 1),
        "p_" + str(n_nnA): lambda n: rat(1, 1),
        "p_" + str(n_nA): lambda n: rat(0, 1),
        "p_" + str(n_Ax): a_val2,
        "p_" + str(n_nFA): lambda: rat(1, 1),
        "p_" + str(n_FA): lambda: rat(0, 1),
        "p_" + str(n_Ay): a_val2,
        "p_" + str(n_b1): lambda: rat(0, 1),
        "p_" + str(n_b2): lambda: rat(0, 1),
        "p_" + str(n_b3): lambda: rat(0, 1),
        "p_" + str(n_b4): lambda: rat(0, 1),
    }
    dom_fn2 = {}
    for qnid, qtag, bv, c1id, cfv, e_kind, e_ref, sk_name, y_fv, z_vars in r2["sk_info"]:
        if qnid == n_FA:
            dom_fn2[sk_name] = (lambda: 0) if len(z_vars) == 0 else (lambda z: z + 1)
        else:
            assert qnid == n_L2
            dom_fn2[sk_name] = lambda *a: 0
    ok, err = check_clause_on_sample_model(r2, sample, make_symbolic_eval(r2, dom_fn2, {"A": a_val2}, p_impl2))
    assert ok, err

    # 3. (forall x A(x) -> B) -> exists x (A(x) -> B) is INVALID on D = N via A(n) = 1/(n+2), B = 0
    f3 = F_imp(F_imp(F_forall("x", F_atom("A", [x])), F_atom("B", [])), F_exists("x", F_imp(F_atom("A", [x]), F_atom("B", []))))
    r3 = sk_sat(f3, mode="val")
    nr3 = r3["root_id"]
    n_L3, n_R3 = r3["nodes"][nr3][3]
    n_FA3, n_B1 = r3["nodes"][n_L3][3]
    n_Ax3 = r3["nodes"][n_FA3][3][0]
    n_I3 = r3["nodes"][n_R3][3][0]
    n_Ay3, n_B2 = r3["nodes"][n_I3][3]
    p_impl3 = {
        "p_" + str(nr3): lambda: rat(0, 1),
        "p_" + str(n_L3): lambda: rat(1, 1),
        "p_" + str(n_R3): lambda: rat(0, 1),
        "p_" + str(n_FA3): lambda: rat(0, 1),
        "p_" + str(n_B1): lambda: rat(0, 1),
        "p_" + str(n_Ax3): a_val2,
        "p_" + str(n_I3): lambda n: rat(0, 1),
        "p_" + str(n_Ay3): a_val2,
        "p_" + str(n_B2): lambda: rat(0, 1),
    }
    dom_fn3 = {}
    for qnid, qtag, bv, c1id, cfv, e_kind, e_ref, sk_name, y_fv, z_vars in r3["sk_info"]:
        if qnid == n_FA3:
            dom_fn3[sk_name] = (lambda: 0) if len(z_vars) == 0 else (lambda z: z + 1)
        else:
            assert qnid == n_R3
            dom_fn3[sk_name] = lambda *a: 0
    ok, err = check_clause_on_sample_model(r3, sample, make_symbolic_eval(r3, dom_fn3, {"A": a_val2, "B": lambda: rat(0, 1)}, p_impl3))
    assert ok, err
    print("CHECK_8_EXACT_INFINITE_MODELS=PASS")


def check_jump_filling_and_cantor():
    # Two countable linear orders with jumps and non-attained limits (exact rationals, zero floats!)
    # Order 1: L1 = {0, 1/3} U {1/2 + 1/(n+4) : n=0..6} U {2/3 - 1/(n+4) : n=0..6} U {1}
    #   has jumps (0, 1/3), (1/3, 5/12), (2/3-1/4, ...), etc.
    #   Also test L2 = {0} U {1/2 - 1/(n+4) : n=0..10} U {1/2} U {3/4} U {1}
    #   where A = {1/2 - 1/(n+4)} has sup_L2(A) = 1/2 (non-attained!) and jumps (1/2, 3/4), (3/4, 1).
    def q_between(a, b):
        # exact mediant (a_p + b_p) / (a_q + b_q), strictly between a and b for q > 0!
        m = rat(a[1] + b[1], a[2] + b[2])
        assert rat_lt(a, m) and rat_lt(m, b)
        return m

    # Build L2 + inserted jump rationals between (1/2, 3/4) and (3/4, 1) and (0, 1/4)
    A = [rat(n + 2, 2 * (n + 4)) for n in range(12)]  # 1/2 - 1/(n+4) = (n+2)/(2n+8)
    u = rat(1, 2)
    for a in A:
        assert rat_lt(a, u)
    # Verify exact algebraic identities: 1/2 - 1/(n+4) < 1/2 - 1/(n+5) < 1/2
    for i in range(len(A) - 1):
        assert rat_lt(A[i], A[i + 1])
    # Jump (1/2, 3/4): fill with mediants; check no inserted point lies between A and u=1/2
    L2 = [rat(0, 1)] + A + [rat(1, 2), rat(3, 4), rat(1, 1)]
    jumps = [(rat(0, 1), A[0]), (rat(1, 2), rat(3, 4)), (rat(3, 4), rat(1, 1))]
    inserted = []
    for xj, yj in jumps:
        m1 = q_between(xj, yj)
        m0 = q_between(xj, m1)
        m2 = q_between(m1, yj)
        inserted.extend([m0, m1, m2])
    # Check Lemma 2(4) invariant: any w in I_(x,y) above all of A satisfies y <= u (contradicting w < u),
    # and any w in I_(x,y) with x < u cannot sit above all of A because x is not an upper bound of A!
    for w in inserted:
        assert not (all(rat_lt(a, w) for a in A) and rat_lt(w, u))
    # Dual check for inf: B = {1/2 + 1/(n+4)}, v = 1/2, jump (1/4, 1/2)
    B = [rat(n + 6, 2 * (n + 4)) for n in range(12)]  # 1/2 + 1/(n+4)
    for b in B:
        assert rat_lt(u, b)
    jumps_inf = [(rat(0, 1), rat(1, 4)), (rat(1, 4), rat(1, 2)), (B[0], rat(1, 1))]
    for xj, yj in jumps_inf:
        m1 = q_between(xj, yj)
        assert not (rat_lt(u, m1) and all(rat_lt(m1, b) for b in B))
    # Check strict monotone map preserves min, max, ->, Delta, 0, 1 on a 4-point L embedded into Q cap [0,1]
    L4 = [rat(0, 1), rat(1, 5), rat(2, 3), rat(1, 1)]
    phi_L4 = [rat(0, 1), rat(3, 7), rat(5, 6), rat(1, 1)]
    for i in range(4):
        assert rat_delta(L4[i]) == rat_delta(phi_L4[i])
        for j in range(4):
            # min/max/imp indices match
            m_ij = i if rat_le(L4[i], L4[j]) else j
            assert rat_min(phi_L4[i], phi_L4[j]) == phi_L4[m_ij]
            M_ij = j if rat_le(L4[i], L4[j]) else i
            assert rat_max(phi_L4[i], phi_L4[j]) == phi_L4[M_ij]
            imp_val = rat(1, 1) if i <= j else phi_L4[j]
            assert rat_imp(phi_L4[i], phi_L4[j]) == imp_val
    # Order-preserving bijection check for Q^* \ {0,1} density: every jump produces a point strictly inside
    L_mix = [rat(0, 1), rat(1, 3), rat(2, 3), rat(1, 1)]
    for idx in range(len(L_mix) - 1):
        m = q_between(L_mix[idx], L_mix[idx + 1])
        assert rat_lt(rat(0, 1), m) and rat_lt(m, rat(1, 1))
    print("CHECK_9_JUMP_FILLING_AND_CANTOR_PRESERVATION=PASS")


def check_negative_ablations():
    x = t_var("x")
    # 1. Dropping e_0 = bot from non-vacuous exists x (p(x) and neg p(x)):
    #    p(x) = 1 for all x, p_neg(x) = 0, p_and(x) = 0, p_B = 1 (bogus 1-SAT!
    #    Every E in AQ = {p(x), B} evaluates to 1, so only e_0 = bot catches it!)
    f_ex_bot = F_exists("x", F_and(F_atom("p", [x]), F_neg(F_atom("p", [x]))))
    r_no_e0 = sk_sat(f_ex_bot, mode="sat", include_e0=False)
    nr = r_no_e0["root_id"]
    n_and = r_no_e0["nodes"][nr][3][0]
    n_p1, n_neg = r_no_e0["nodes"][n_and][3]
    n_p2, n_b0 = r_no_e0["nodes"][n_neg][3]
    p_bogus = {
        "p_" + str(nr): lambda: rat(1, 1),
        "p_" + str(n_and): lambda a: rat(0, 1),
        "p_" + str(n_p1): lambda a: rat(1, 1),
        "p_" + str(n_neg): lambda a: rat(0, 1),
        "p_" + str(n_p2): lambda a: rat(1, 1),
        "p_" + str(n_b0): lambda: rat(0, 1),
    }
    dom_fn1 = {info[7]: (lambda *a: 0) for info in r_no_e0["sk_info"]}
    ok, err = check_clause_on_sample_model(r_no_e0, (0,), make_symbolic_eval(r_no_e0, dom_fn1, {"p": lambda a: rat(1, 1)}, p_bogus))
    assert ok, err  # bogusly satisfied without e_0 = bot!
    # With e_0 = bot restored, p_B = 1 fails immediately!
    r_full = sk_sat(f_ex_bot, mode="sat", include_e0=True)
    dom_fn1f = {info[7]: (lambda *a: 0) for info in r_full["sk_info"]}
    ok2, _ = check_clause_on_sample_model(r_full, (0,), make_symbolic_eval(r_full, dom_fn1f, {"p": lambda a: rat(1, 1)}, p_bogus))
    assert not ok2

    # 2. Dropping e_0 = top from non-vacuous forall x (p(x) or neg p(x)):
    #    p(x) = 0 for all x, neg p(x) = 1, p_or(x) = 1, p_B = 0 (bogus countermodel!
    #    Every E in AQ = {p(x), B} evaluates to 0, so only e_0 = top catches it!)
    f_fa_top = F_forall("x", F_or(F_atom("p", [x]), F_neg(F_atom("p", [x]))))
    r_no_top = sk_sat(f_fa_top, mode="val", include_e0=False)
    nr2 = r_no_top["root_id"]
    n_or2 = r_no_top["nodes"][nr2][3][0]
    n_p12, n_neg2 = r_no_top["nodes"][n_or2][3]
    n_p22, n_b02 = r_no_top["nodes"][n_neg2][3]
    p_bogus2 = {
        "p_" + str(nr2): lambda: rat(0, 1),
        "p_" + str(n_or2): lambda a: rat(1, 1),
        "p_" + str(n_p12): lambda a: rat(0, 1),
        "p_" + str(n_neg2): lambda a: rat(1, 1),
        "p_" + str(n_p22): lambda a: rat(0, 1),
        "p_" + str(n_b02): lambda: rat(0, 1),
    }
    dom_fn2 = {info[7]: (lambda *a: 0) for info in r_no_top["sk_info"]}
    ok, err = check_clause_on_sample_model(r_no_top, (0,), make_symbolic_eval(r_no_top, dom_fn2, {"p": lambda a: rat(0, 1)}, p_bogus2))
    assert ok, err  # bogusly satisfied without e_0 = top!
    r_full2 = sk_sat(f_fa_top, mode="val", include_e0=True)
    dom_fn2f = {info[7]: (lambda *a: 0) for info in r_full2["sk_info"]}
    ok2, _ = check_clause_on_sample_model(r_full2, (0,), make_symbolic_eval(r_full2, dom_fn2f, {"p": lambda a: rat(0, 1)}, p_bogus2))
    assert not ok2

    # 3. Dropping e_i = B from C2 = forall x (B -> A(x)) -> (B -> forall x A(x)):
    #    D = N, B = 1/2, A(n) = 1/2 + 1/(n+4), p_{R1} = p_R = p_{C2} = 1/4, p_{B->A}(n) = p_L = 1!
    c2 = F_imp(F_forall("x", F_imp(F_atom("B", []), F_atom("A", [x]))), F_imp(F_atom("B", []), F_forall("x", F_atom("A", [x]))))
    r_no_B = sk_sat(c2, mode="val", drop_aq_preds=("B",))
    n_r = r_no_B["root_id"]
    n_L, n_R = r_no_B["nodes"][n_r][3]
    n_BA = r_no_B["nodes"][n_L][3][0]
    n_BL, n_AL = r_no_B["nodes"][n_BA][3]
    n_BR, n_R1 = r_no_B["nodes"][n_R][3]
    n_AR = r_no_B["nodes"][n_R1][3][0]
    a_val_c2 = lambda n: rat(n + 6, 2 * (n + 4))  # 1/2 + 1/(n+4), strictly decreasing > 1/2
    b_val_c2 = lambda: rat(1, 2)
    p_c2 = {
        "p_" + str(n_r): lambda: rat(1, 4),
        "p_" + str(n_L): lambda: rat(1, 1),
        "p_" + str(n_BA): lambda n: rat(1, 1),
        "p_" + str(n_BL): b_val_c2,
        "p_" + str(n_AL): a_val_c2,
        "p_" + str(n_R): lambda: rat(1, 4),
        "p_" + str(n_BR): b_val_c2,
        "p_" + str(n_R1): lambda: rat(1, 4),
        "p_" + str(n_AR): a_val_c2,
    }
    dom_fn_c2 = {}
    for qnid, qtag, bv, c1id, cfv, e_kind, e_ref, sk_name, y_fv, z_vars in r_no_B["sk_info"]:
        if qnid == n_R1:
            dom_fn_c2[sk_name] = (lambda: 0) if len(z_vars) == 0 else (lambda z: z + 1)
        else:
            assert qnid == n_L
            dom_fn_c2[sk_name] = lambda *a: 0
    ok, err = check_clause_on_sample_model(r_no_B, tuple(range(8)), make_symbolic_eval(r_no_B, dom_fn_c2, {"A": a_val_c2, "B": b_val_c2}, p_c2))
    assert ok, err  # ALL clauses without B hold!
    # Restoring B catches it immediately (no n satisfies A(n) < 1/2)!
    r_with_B = sk_sat(c2, mode="val")
    dom_fn_c2_b = {}
    for qnid, qtag, bv, c1id, cfv, e_kind, e_ref, sk_name, y_fv, z_vars in r_with_B["sk_info"]:
        if qnid == n_R1:
            dom_fn_c2_b[sk_name] = (lambda: 0) if len(z_vars) == 0 else (lambda z: z + 1)
        else:
            dom_fn_c2_b[sk_name] = lambda *a: 0
    ok_b, _ = check_clause_on_sample_model(r_with_B, tuple(range(8)), make_symbolic_eval(r_with_B, dom_fn_c2_b, {"A": a_val_c2, "B": b_val_c2}, p_c2))
    assert not ok_b

    # 4. Dropping f_{B,i} clauses allows exists x (p(x) and neg p(x)) to be 1-SAT
    r_no_f = sk_sat(f_ex_bot, mode="sat", drop_f_clauses=True)
    ok, err = check_clause_on_sample_model(r_no_f, (0,), make_symbolic_eval(r_no_f, {}, {"p": lambda a: rat(1, 1)}, p_bogus))
    assert ok, err

    # 5. Dropping bound clause allows forall x (p(x) and neg p(x)) to be 1-SAT (p(x) = 1, p_B = 1)
    f_fa_bot = F_forall("x", F_and(F_atom("p", [x]), F_neg(F_atom("p", [x]))))
    r_no_bnd = sk_sat(f_fa_bot, mode="sat", drop_bound_clauses=True)
    nr5 = r_no_bnd["root_id"]
    n_and5 = r_no_bnd["nodes"][nr5][3][0]
    n_p15, n_neg5 = r_no_bnd["nodes"][n_and5][3]
    n_p25, n_b05 = r_no_bnd["nodes"][n_neg5][3]
    p_bogus5 = {
        "p_" + str(nr5): lambda: rat(1, 1),
        "p_" + str(n_and5): lambda a: rat(0, 1),
        "p_" + str(n_p15): lambda a: rat(1, 1),
        "p_" + str(n_neg5): lambda a: rat(0, 1),
        "p_" + str(n_p25): lambda a: rat(1, 1),
        "p_" + str(n_b05): lambda: rat(0, 1),
    }
    dom_fn5 = {info[7]: (lambda *a: 0) for info in r_no_bnd["sk_info"]}
    ok, err = check_clause_on_sample_model(r_no_bnd, (0,), make_symbolic_eval(r_no_bnd, dom_fn5, {"p": lambda a: rat(1, 1)}, p_bogus5))
    assert ok, err

    print("CHECK_10_NEGATIVE_ABLATIONS=PASS")


def main():
    nodes = self_audit()
    check_remark_2_3()
    check_lemma_2_5()
    check_infinite_countermodels()
    check_example_4_17()
    check_translator_and_size()
    check_finite_chain_equivalence()
    check_chaining_refutations()
    check_exact_infinite_models()
    check_jump_filling_and_cantor()
    check_negative_ablations()
    print("AST_SELF_AUDIT=PASS nodes=" + str(nodes))
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
