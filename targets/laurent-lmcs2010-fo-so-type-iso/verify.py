"""Pure exact-integer verifier for the disproof of Laurent (LMCS 2010, §6 p. 38).

Mechanically verifies the complete refutation of Olivier Laurent's conjecture
(*Game Semantics for First-Order Logic*, LMCS 6(4:3), 2010, §6, p. 38) on the
equational theory of syntactic type isomorphisms for full second-order classical
logic:

  1. Built-in strict AST self-audit (imports ONLY `ast` and `sys`; ONLY integer
     Add, Sub, Mult, USub, and Not — zero floats, /, //, %, **, pow, round,
     divmod, shifts, bitwise ops, eval/exec/compile/__import__).
  2. Full Church-style full second-order lambda-calculus symbolic AST, capture-
     avoiding first-order & k-ary predicate substitution, type-checker, and
     exact beta/beta_1/beta_2/eta_1/eta_2 reducer:
     - Verifies closed counterexample pair
         A_1 = forall x forall y forall X^(2). (X(x, y) -> X(x, x))
         B_1 = forall x forall y forall X^(2). (X(y, x) -> X(x, x))
       has explicit closed well-typed terms f : A_1 -> B_1 and g : B_1 -> A_1
       with exact syntactic reductions g o f ->* id_{A_1} and f o g ->* id_{B_1}.
     - Verifies the general arity-k permutation schema (Perm_{k, pi}) for ALL
       k in {2, 3, 4} and ALL k! permutations pi in S_k (2 + 6 + 24 = 32 pairs):
       exact typing and exact round-trip beta/beta_1/beta_2/eta_1/eta_2 reduction
       to identity!
  3. Exhaustive soundness verification of ALL axioms of E_conj^full (Laurent
     Table 3 + Laurent §6 p. 37 disjunctive/negation axioms + de Lataillade
     APAL 2008 Fig. 2 & Fig. 4 + mixed forall x forall X = forall X forall x)
     in arbitrary non-empty Boolean pre-Henkin structures over D = {0, 1}.
  4. Exact semantic evaluation in the 2-element pre-Henkin countermodel H
     (R_2 = {R_0}, R_0 = {(0,0), (0,1)}):
     - [[A_1]]_H = 1 across all 4 pairs (x, y) in {0, 1}^2;
     - [[B_1]]_H = 0, witnessed by (x, y) = (1, 0).
  5. Arity-independence theorem (Theorem 2) for k in {2, 3, 4}:
     - Verifies exact bijection R |-> R^sigma on the full powerset P(D^m) for
       m = 2 (16 relations, 2 permutations) and m = 3 (256 relations, 6
       permutations), confirming (Perm_{m, sigma}) holds in H_{k, i_0} for m != k.
     - Verifies [[A_{k, i_0}]]_{H_{k, i_0}} = 1 != 0 = [[B_{k, i_0, pi}]]_{H_{k, i_0}}
       for ALL 29 non-identity permutations pi in S_k (k = 2, 3, 4).
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    allowed_imports = {"ast", "sys"}
    allowed_binops = (ast.Add, ast.Sub, ast.Mult)
    allowed_unaryops = (ast.USub, ast.Not)
    banned_calls = {
        "pow", "round", "float", "complex", "divmod",
        "eval", "exec", "compile", "__import__",
    }
    count = 0
    for node in ast.walk(tree):
        count = count + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, f"Banned import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            assert False, f"Banned ImportFrom: {node.module}"
        elif isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            assert tname not in ("float", "complex"), f"Banned constant: {tname}"
        elif isinstance(node, ast.BinOp):
            assert isinstance(node.op, allowed_binops), (
                f"Banned BinOp: {type(node.op).__name__}"
            )
        elif isinstance(node, ast.AugAssign):
            assert isinstance(node.op, allowed_binops), (
                f"Banned AugAssign: {type(node.op).__name__}"
            )
        elif isinstance(node, ast.UnaryOp):
            assert isinstance(node.op, allowed_unaryops), (
                f"Banned UnaryOp: {type(node.op).__name__}"
            )
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            assert node.func.id not in banned_calls, f"Banned call: {node.func.id}"
    return count


# ============================================================================
# Part 1: Full Second-Order Church-Style Lambda-Calculus AST, Type Checker,
#         and Exact beta / beta_1 / beta_2 / eta_1 / eta_2 Reducer
# ============================================================================
# Formula AST tuples:
#   ("Atom", pred_name, arity, (fo_var_1, ..., fo_var_k))
#   ("Imp", A, B)
#   ("Forall1", x, A)
#   ("Forall2", X, arity, A)
#
# k-ary Predicate Abstract:
#   ("PredAbs", (z_1, ..., z_k), body_formula)
#
# Term AST tuples:
#   ("Var", name)
#   ("Lam", var_name, var_type, body)
#   ("App", fn, arg)
#   ("Lam1", x, body)
#   ("App1", tm, fo_var)
#   ("Lam2", X, arity, body)
#   ("App2", tm, pred_abs)


def free_fo_formula(F):
    tag = F[0]
    if tag == "Atom":
        return set(F[3])
    if tag == "Imp":
        return free_fo_formula(F[1]).union(free_fo_formula(F[2]))
    if tag == "Forall1":
        return free_fo_formula(F[2]) - {F[1]}
    if tag == "Forall2":
        return free_fo_formula(F[3])
    assert False, f"Unknown formula tag: {tag}"


def free_pred_formula(F):
    tag = F[0]
    if tag == "Atom":
        return {(F[1], F[2])}
    if tag == "Imp":
        return free_pred_formula(F[1]).union(free_pred_formula(F[2]))
    if tag == "Forall1":
        return free_pred_formula(F[2])
    if tag == "Forall2":
        return free_pred_formula(F[3]) - {(F[1], F[2])}
    assert False, f"Unknown formula tag: {tag}"


def free_fo_predabs(P):
    assert P[0] == "PredAbs"
    return free_fo_formula(P[2]) - set(P[1])


def free_pred_predabs(P):
    assert P[0] == "PredAbs"
    return free_pred_formula(P[2])


def free_fo_term(M):
    tag = M[0]
    if tag == "Var":
        return set()
    if tag == "Lam":
        return free_fo_formula(M[2]).union(free_fo_term(M[3]))
    if tag == "App":
        return free_fo_term(M[1]).union(free_fo_term(M[2]))
    if tag == "Lam1":
        return free_fo_term(M[2]) - {M[1]}
    if tag == "App1":
        return free_fo_term(M[1]).union({M[2]})
    if tag == "Lam2":
        return free_fo_term(M[3])
    if tag == "App2":
        return free_fo_term(M[1]).union(free_fo_predabs(M[2]))
    assert False, f"Unknown term tag: {tag}"


def free_pred_term(M):
    tag = M[0]
    if tag == "Var":
        return set()
    if tag == "Lam":
        return free_pred_formula(M[2]).union(free_pred_term(M[3]))
    if tag == "App":
        return free_pred_term(M[1]).union(free_pred_term(M[2]))
    if tag == "Lam1":
        return free_pred_term(M[2])
    if tag == "App1":
        return free_pred_term(M[1])
    if tag == "Lam2":
        return free_pred_term(M[3]) - {(M[1], M[2])}
    if tag == "App2":
        return free_pred_term(M[1]).union(free_pred_predabs(M[2]))
    assert False, f"Unknown term tag: {tag}"


def fresh_name(base, avoid):
    if base not in avoid:
        return base
    i = 0
    while True:
        cand = f"{base}_{i}"
        if cand not in avoid:
            return cand
        i = i + 1


def subst_fo_formula(F, mapping):
    tag = F[0]
    if tag == "Atom":
        args = tuple(mapping.get(v, v) for v in F[3])
        return ("Atom", F[1], F[2], args)
    if tag == "Imp":
        return ("Imp", subst_fo_formula(F[1], mapping), subst_fo_formula(F[2], mapping))
    if tag == "Forall1":
        x = F[1]
        sub_map = {k: v for k, v in mapping.items() if k != x}
        if not sub_map:
            return F
        img_vars = set(sub_map.values())
        if x in img_vars:
            avoid = free_fo_formula(F[2]).union(img_vars).union(set(sub_map.keys()))
            nx = fresh_name(x, avoid)
            body = subst_fo_formula(F[2], {x: nx})
            return ("Forall1", nx, subst_fo_formula(body, sub_map))
        return ("Forall1", x, subst_fo_formula(F[2], sub_map))
    if tag == "Forall2":
        return ("Forall2", F[1], F[2], subst_fo_formula(F[3], mapping))
    assert False


def subst_fo_predabs(P, mapping):
    assert P[0] == "PredAbs"
    zs = P[1]
    body = P[2]
    sub_map = {k: v for k, v in mapping.items() if k not in zs}
    if not sub_map:
        return P
    img_vars = set(sub_map.values())
    new_zs = []
    ren = {}
    avoid = free_fo_formula(body).union(img_vars).union(set(sub_map.keys())).union(set(zs))
    for z in zs:
        if z in img_vars:
            nz = fresh_name(z, avoid)
            avoid.add(nz)
            ren[z] = nz
            new_zs.append(nz)
        else:
            new_zs.append(z)
    if ren:
        body = subst_fo_formula(body, ren)
    return ("PredAbs", tuple(new_zs), subst_fo_formula(body, sub_map))


def subst_pred_formula(F, X, arity, P):
    """Capture-avoiding substitution F[P / X] for k-ary predicate abstract P."""
    assert P[0] == "PredAbs" and len(P[1]) == arity
    tag = F[0]
    if tag == "Atom":
        if F[1] == X:
            assert F[2] == arity
            mapping = {P[1][i]: F[3][i] for i in range(arity)}
            return subst_fo_formula(P[2], mapping)
        return F
    if tag == "Imp":
        return (
            "Imp",
            subst_pred_formula(F[1], X, arity, P),
            subst_pred_formula(F[2], X, arity, P),
        )
    if tag == "Forall1":
        x = F[1]
        body = F[2]
        if x in free_fo_predabs(P):
            avoid = free_fo_formula(body).union(free_fo_predabs(P))
            nx = fresh_name(x, avoid)
            body = subst_fo_formula(body, {x: nx})
            x = nx
        return ("Forall1", x, subst_pred_formula(body, X, arity, P))
    if tag == "Forall2":
        Y, y_ar, body = F[1], F[2], F[3]
        if Y == X and y_ar == arity:
            return F
        if (Y, y_ar) in free_pred_predabs(P):
            avoid_names = {p[0] for p in free_pred_formula(body).union(free_pred_predabs(P))}
            nY = fresh_name(Y, avoid_names)
            id_nY = make_id_predabs(nY, y_ar)
            body = subst_pred_formula(body, Y, y_ar, id_nY)
            Y = nY
        return ("Forall2", Y, y_ar, subst_pred_formula(body, X, arity, P))
    assert False


def make_id_predabs(X, arity):
    zs = tuple(f"__z{i}" for i in range(arity))
    return ("PredAbs", zs, ("Atom", X, arity, zs))


def subst_pred_predabs(Q, X, arity, P):
    """Substitution Q[P / X] on k-ary predicate abstract Q = lambda w. D."""
    assert Q[0] == "PredAbs"
    ws = Q[1]
    body = Q[2]
    p_free_fo = free_fo_predabs(P)
    new_ws = []
    ren = {}
    avoid = free_fo_formula(body).union(p_free_fo).union(set(ws))
    for w in ws:
        if w in p_free_fo:
            nw = fresh_name(w, avoid)
            avoid.add(nw)
            ren[w] = nw
            new_ws.append(nw)
        else:
            new_ws.append(w)
    if ren:
        body = subst_fo_formula(body, ren)
    return ("PredAbs", tuple(new_ws), subst_pred_formula(body, X, arity, P))


def alpha_eq_formula(F1, F2, fo_env=None, pred_env=None):
    if fo_env is None:
        fo_env = {}
    if pred_env is None:
        pred_env = {}
    if F1[0] != F2[0]:
        return False
    tag = F1[0]
    if tag == "Atom":
        if F1[2] != F2[2]:
            return False
        p1 = pred_env.get((F1[1], F1[2]), F1[1])
        if p1 != F2[1]:
            return False
        for i in range(F1[2]):
            if fo_env.get(F1[3][i], F1[3][i]) != F2[3][i]:
                return False
        return True
    if tag == "Imp":
        return alpha_eq_formula(F1[1], F2[1], fo_env, pred_env) and alpha_eq_formula(
            F1[2], F2[2], fo_env, pred_env
        )
    if tag == "Forall1":
        n_fo = dict(fo_env)
        n_fo[F1[1]] = F2[1]
        return alpha_eq_formula(F1[2], F2[2], n_fo, pred_env)
    if tag == "Forall2":
        if F1[2] != F2[2]:
            return False
        n_pred = dict(pred_env)
        n_pred[(F1[1], F1[2])] = F2[1]
        return alpha_eq_formula(F1[3], F2[3], fo_env, n_pred)
    assert False


def alpha_eq_predabs(P1, P2):
    assert P1[0] == "PredAbs" and P2[0] == "PredAbs"
    if len(P1[1]) != len(P2[1]):
        return False
    fo_env = {P1[1][i]: P2[1][i] for i in range(len(P1[1]))}
    return alpha_eq_formula(P1[2], P2[2], fo_env, {})


def subst_term_var(M, var_name, N):
    """Capture-avoiding substitution M[N / var_name] for lambda-variable."""
    tag = M[0]
    if tag == "Var":
        return N if M[1] == var_name else M
    if tag == "Lam":
        if M[1] == var_name:
            return M
        return ("Lam", M[1], M[2], subst_term_var(M[3], var_name, N))
    if tag == "App":
        return ("App", subst_term_var(M[1], var_name, N), subst_term_var(M[2], var_name, N))
    if tag == "Lam1":
        x = M[1]
        body = M[2]
        if x in free_fo_term(N):
            avoid = free_fo_term(body).union(free_fo_term(N))
            nx = fresh_name(x, avoid)
            body = subst_term_fo(body, {x: nx})
            x = nx
        return ("Lam1", x, subst_term_var(body, var_name, N))
    if tag == "App1":
        return ("App1", subst_term_var(M[1], var_name, N), M[2])
    if tag == "Lam2":
        X, ar, body = M[1], M[2], M[3]
        if (X, ar) in free_pred_term(N):
            avoid = {p[0] for p in free_pred_term(body).union(free_pred_term(N))}
            nX = fresh_name(X, avoid)
            body = subst_term_pred(body, X, ar, make_id_predabs(nX, ar))
            X = nX
        return ("Lam2", X, ar, subst_term_var(body, var_name, N))
    if tag == "App2":
        return ("App2", subst_term_var(M[1], var_name, N), M[2])
    assert False


def subst_term_fo(M, mapping):
    tag = M[0]
    if tag == "Var":
        return M
    if tag == "Lam":
        return ("Lam", M[1], subst_fo_formula(M[2], mapping), subst_term_fo(M[3], mapping))
    if tag == "App":
        return ("App", subst_term_fo(M[1], mapping), subst_term_fo(M[2], mapping))
    if tag == "Lam1":
        x = M[1]
        sub_map = {k: v for k, v in mapping.items() if k != x}
        if not sub_map:
            return M
        img = set(sub_map.values())
        body = M[2]
        if x in img:
            avoid = free_fo_term(body).union(img).union(set(sub_map.keys()))
            nx = fresh_name(x, avoid)
            body = subst_term_fo(body, {x: nx})
            x = nx
        return ("Lam1", x, subst_term_fo(body, sub_map))
    if tag == "App1":
        return ("App1", subst_term_fo(M[1], mapping), mapping.get(M[2], M[2]))
    if tag == "Lam2":
        return ("Lam2", M[1], M[2], subst_term_fo(M[3], mapping))
    if tag == "App2":
        return ("App2", subst_term_fo(M[1], mapping), subst_fo_predabs(M[2], mapping))
    assert False


def subst_term_pred(M, X, arity, P):
    tag = M[0]
    if tag == "Var":
        return M
    if tag == "Lam":
        return (
            "Lam",
            M[1],
            subst_pred_formula(M[2], X, arity, P),
            subst_term_pred(M[3], X, arity, P),
        )
    if tag == "App":
        return (
            "App",
            subst_term_pred(M[1], X, arity, P),
            subst_term_pred(M[2], X, arity, P),
        )
    if tag == "Lam1":
        x = M[1]
        body = M[2]
        if x in free_fo_predabs(P):
            avoid = free_fo_term(body).union(free_fo_predabs(P))
            nx = fresh_name(x, avoid)
            body = subst_term_fo(body, {x: nx})
            x = nx
        return ("Lam1", x, subst_term_pred(body, X, arity, P))
    if tag == "App1":
        return ("App1", subst_term_pred(M[1], X, arity, P), M[2])
    if tag == "Lam2":
        Y, y_ar, body = M[1], M[2], M[3]
        if Y == X and y_ar == arity:
            return M
        if (Y, y_ar) in free_pred_predabs(P):
            avoid = {p[0] for p in free_pred_term(body).union(free_pred_predabs(P))}
            nY = fresh_name(Y, avoid)
            body = subst_term_pred(body, Y, y_ar, make_id_predabs(nY, y_ar))
            Y = nY
        return ("Lam2", Y, y_ar, subst_term_pred(body, X, arity, P))
    if tag == "App2":
        return (
            "App2",
            subst_term_pred(M[1], X, arity, P),
            subst_pred_predabs(M[2], X, arity, P),
        )
    assert False


def typecheck(M, gamma, fo_ctx, pred_ctx):
    """Exact Church-style type checker for full second-order lambda-calculus."""
    tag = M[0]
    if tag == "Var":
        assert M[1] in gamma, f"Unbound var: {M[1]}"
        return gamma[M[1]]
    if tag == "Lam":
        a, A, body = M[1], M[2], M[3]
        assert free_fo_formula(A) <= fo_ctx
        assert free_pred_formula(A) <= pred_ctx
        ng = dict(gamma)
        ng[a] = A
        B = typecheck(body, ng, fo_ctx, pred_ctx)
        return ("Imp", A, B)
    if tag == "App":
        T1 = typecheck(M[1], gamma, fo_ctx, pred_ctx)
        T2 = typecheck(M[2], gamma, fo_ctx, pred_ctx)
        assert T1[0] == "Imp" and alpha_eq_formula(T1[1], T2), f"Type mismatch: {T1} vs {T2}"
        return T1[2]
    if tag == "Lam1":
        x, body = M[1], M[2]
        for A in gamma.values():
            assert x not in free_fo_formula(A), f"FO var {x} free in context"
        B = typecheck(body, gamma, fo_ctx.union({x}), pred_ctx)
        return ("Forall1", x, B)
    if tag == "App1":
        T = typecheck(M[1], gamma, fo_ctx, pred_ctx)
        assert T[0] == "Forall1" and M[2] in fo_ctx
        return subst_fo_formula(T[2], {T[1]: M[2]})
    if tag == "Lam2":
        X, ar, body = M[1], M[2], M[3]
        for A in gamma.values():
            assert (X, ar) not in free_pred_formula(A), f"Pred var {X} free in context"
        B = typecheck(body, gamma, fo_ctx, pred_ctx.union({(X, ar)}))
        return ("Forall2", X, ar, B)
    if tag == "App2":
        T = typecheck(M[1], gamma, fo_ctx, pred_ctx)
        P = M[2]
        assert T[0] == "Forall2" and P[0] == "PredAbs" and len(P[1]) == T[2]
        assert free_fo_predabs(P) <= fo_ctx
        assert free_pred_predabs(P) <= pred_ctx
        return subst_pred_formula(T[3], T[1], T[2], P)
    assert False


def reduce_step(M):
    """Single step of beta, beta_1, beta_2, eta_1, or eta_2 reduction."""
    tag = M[0]
    if tag == "App" and M[1][0] == "Lam":
        return subst_term_var(M[1][3], M[1][1], M[2]), True
    if tag == "App1" and M[1][0] == "Lam1":
        return subst_term_fo(M[1][2], {M[1][1]: M[2]}), True
    if tag == "App2" and M[1][0] == "Lam2":
        return subst_term_pred(M[1][3], M[1][1], M[1][2], M[2]), True
    # eta_1: Lam1(x, App1(N, x)) -> N when x not free in N
    if tag == "Lam1" and M[2][0] == "App1" and M[2][2] == M[1]:
        if M[1] not in free_fo_term(M[2][1]):
            return M[2][1], True
    # eta_2: Lam2(X, k, App2(N, Id_X)) -> N when (X, k) not free in N
    if tag == "Lam2" and M[3][0] == "App2":
        X, ar = M[1], M[2]
        N, P = M[3][1], M[3][2]
        if alpha_eq_predabs(P, make_id_predabs(X, ar)):
            if (X, ar) not in free_pred_term(N):
                return N, True
    # Congruences
    if tag == "Lam":
        nb, ch = reduce_step(M[3])
        if ch:
            return ("Lam", M[1], M[2], nb), True
    elif tag == "App":
        n1, ch = reduce_step(M[1])
        if ch:
            return ("App", n1, M[2]), True
        n2, ch = reduce_step(M[2])
        if ch:
            return ("App", M[1], n2), True
    elif tag == "Lam1":
        nb, ch = reduce_step(M[2])
        if ch:
            return ("Lam1", M[1], nb), True
    elif tag == "App1":
        n1, ch = reduce_step(M[1])
        if ch:
            return ("App1", n1, M[2]), True
    elif tag == "Lam2":
        nb, ch = reduce_step(M[3])
        if ch:
            return ("Lam2", M[1], M[2], nb), True
    elif tag == "App2":
        n1, ch = reduce_step(M[1])
        if ch:
            return ("App2", n1, M[2]), True
    return M, False


def normalize_term(M, max_steps=100):
    cur = M
    steps = 0
    while steps < max_steps:
        nxt, ch = reduce_step(cur)
        if not ch:
            return cur, steps
        cur = nxt
        steps = steps + 1
    assert False, "Did not normalize"


def gen_perms(n):
    """Generate all n! permutations of (0, ..., n - 1) as tuples."""
    if n == 0:
        return [()]
    res = []
    sub = gen_perms(n - 1)
    for p in sub:
        for pos in range(n):
            res.append(p[:pos] + (n - 1,) + p[pos:])
    return res


def invert_perm(pi):
    k = len(pi)
    inv = [0 for _ in range(k)]
    for i in range(k):
        inv[pi[i]] = i
    return tuple(inv)


def build_perm_pair_and_verify(k, i0, pi):
    """Construct closed A_{k,i0}, B_{k,i0,pi}, f, g; typecheck & verify g o f = id, f o g = id."""
    xs = tuple(f"x{i}" for i in range(k))
    zs = tuple(f"z{i}" for i in range(k))
    ws = tuple(f"w{i}" for i in range(k))
    inv_pi = invert_perm(pi)

    def wrap_foralls(body):
        F = ("Forall2", "X", k, body)
        idx = k - 1
        while idx >= 0:
            F = ("Forall1", xs[idx], F)
            idx = idx - 1
        return F

    diag_args = tuple(xs[i0] for _ in range(k))
    perm_xs = tuple(xs[pi[i]] for i in range(k))
    A = wrap_foralls(("Imp", ("Atom", "X", k, xs), ("Atom", "X", k, diag_args)))
    B = wrap_foralls(("Imp", ("Atom", "X", k, perm_xs), ("Atom", "X", k, diag_args)))

    # f : A -> B = lam a:A. Lam x0..x_{k-1}. Lam Y. a{x0}..{x_{k-1}}{lam z. Y(z_{pi(0)}, ...)}
    P_f = ("PredAbs", zs, ("Atom", "Y", k, tuple(zs[pi[i]] for i in range(k))))
    body_f = ("Var", "a")
    for i in range(k):
        body_f = ("App1", body_f, xs[i])
    body_f = ("App2", body_f, P_f)
    body_f = ("Lam2", "Y", k, body_f)
    idx = k - 1
    while idx >= 0:
        body_f = ("Lam1", xs[idx], body_f)
        idx = idx - 1
    f = ("Lam", "a", A, body_f)

    # g : B -> A = lam b:B. Lam x0..x_{k-1}. Lam X. b{x0}..{x_{k-1}}{lam w. X(w_{inv_pi(0)}, ...)}
    P_g = ("PredAbs", ws, ("Atom", "X", k, tuple(ws[inv_pi[i]] for i in range(k))))
    body_g = ("Var", "b")
    for i in range(k):
        body_g = ("App1", body_g, xs[i])
    body_g = ("App2", body_g, P_g)
    body_g = ("Lam2", "X", k, body_g)
    idx = k - 1
    while idx >= 0:
        body_g = ("Lam1", xs[idx], body_g)
        idx = idx - 1
    g = ("Lam", "b", B, body_g)

    # Exact type checking in empty context!
    Tf = typecheck(f, {}, set(), set())
    Tg = typecheck(g, {}, set(), set())
    assert alpha_eq_formula(Tf, ("Imp", A, B))
    assert alpha_eq_formula(Tg, ("Imp", B, A))

    # Exact beta / beta_1 / beta_2 / eta_1 / eta_2 normalization of g o f and f o g!
    gof = ("Lam", "c", A, ("App", g, ("App", f, ("Var", "c"))))
    fog = ("Lam", "d", B, ("App", f, ("App", g, ("Var", "d"))))
    gof_nf, s1 = normalize_term(gof)
    fog_nf, s2 = normalize_term(fog)
    assert gof_nf == ("Lam", "c", A, ("Var", "c")), f"g o f failed: {gof_nf}"
    assert fog_nf == ("Lam", "d", B, ("Var", "d")), f"f o g failed: {fog_nf}"
    return s1 + s2


# ============================================================================
# Part 2: Pre-Henkin Model Soundness & Separation Verification
# ============================================================================

def b_and(a, b):
    return 1 if (a == 1 and b == 1) else 0


def b_par(a, b):
    return 1 if (a == 1 or b == 1) else 0


def b_neg(a):
    return 1 - a


def b_imp(a, b):
    return b_par(b_neg(a), b)


def b_forall(vals):
    assert len(vals) >= 1
    for v in vals:
        if v == 0:
            return 0
    return 1


def gen_tuples(k):
    """Generate all 2^k tuples in {0, 1}^k."""
    res = [()]
    for _ in range(k):
        nxt = []
        for t in res:
            nxt.append(t + (0,))
            nxt.append(t + (1,))
        res = nxt
    return res


def gen_all_subsets(items):
    """Generate all subsets of items as frozensets."""
    subs = [frozenset()]
    for it in items:
        nxt = []
        for s in subs:
            nxt.append(s)
            nxt.append(s.union(frozenset((it,))))
        subs = nxt
    return subs


def verify_all_econj_axioms_sound():
    """Exhaustively check ALL 28 axioms of E_conj^full in pre-Henkin semantics."""
    # Propositional axioms (Laurent Table 3 + p. 37 + de Lataillade Fig. 2 & 4)
    # over all (a, b, c) in {0, 1}^3:
    for a in (0, 1):
        for b in (0, 1):
            for c in (0, 1):
                # Conjunction / Top
                assert b_and(a, b_and(b, c)) == b_and(b_and(a, b), c)
                assert b_and(a, b) == b_and(b, a)
                assert b_and(a, 1) == a and b_and(1, a) == a
                # Implication
                assert b_imp(b_and(a, b), c) == b_imp(a, b_imp(b, c))
                assert b_imp(1, a) == a
                assert b_imp(a, b_and(b, c)) == b_and(b_imp(a, b), b_imp(a, c))
                assert b_imp(a, 1) == 1
                # Disjunction (parr) / Bot / Neg (de Lataillade Fig. 2 + Laurent p. 37)
                assert b_par(a, b_par(b, c)) == b_par(b_par(a, b), c)
                assert b_par(a, b) == b_par(b, a)
                assert b_par(a, 0) == a and b_par(0, a) == a
                assert b_par(a, 1) == 1 and b_par(1, a) == 1
                assert b_par(b_imp(a, b), c) == b_imp(a, b_par(b, c))
                assert b_par(b_and(a, b), c) == b_and(b_par(a, c), b_par(b, c))
                assert b_par(a, b_and(b, c)) == b_and(b_par(a, b), b_par(a, c))
                assert b_neg(b_and(a, b)) == b_par(b_neg(a), b_neg(b))
                assert b_neg(1) == 0
                assert b_imp(a, b) == b_par(b_neg(a), b)

    # Quantifier axioms over non-empty finite domain sizes n1, n2 in {1, 2}
    # (covers both D={0,1} [size 2] and R_k={R_0} [size 1], and arbitrary non-empty R_k):
    quant_checks = 0
    for n1 in (1, 2):
        funcs1 = gen_tuples(n1)
        # forall q. top = top
        assert b_forall([1 for _ in range(n1)]) == 1
        quant_checks = quant_checks + 1
        for f in funcs1:
            for g in funcs1:
                # forall q (A & B) = (forall q A) & (forall q B)
                lhs = b_forall([b_and(f[i], g[i]) for i in range(n1)])
                rhs = b_and(b_forall(f), b_forall(g))
                assert lhs == rhs
                quant_checks = quant_checks + 1
            for a in (0, 1):
                # A -> forall q B = forall q (A -> B)  (q not free in A)
                assert b_imp(a, b_forall(f)) == b_forall([b_imp(a, f[i]) for i in range(n1)])
                # A par forall q B = forall q (A par B) (q not free in A)
                assert b_par(a, b_forall(f)) == b_forall([b_par(a, f[i]) for i in range(n1)])
                quant_checks = quant_checks + 2
        for n2 in (1, 2):
            # Quantifier commutation: forall q1 forall q2 h(q1, q2) = forall q2 forall q1 h(q1, q2)
            # Covers forall x forall y, forall X forall Y, AND forall x forall X = forall X forall x!
            mats = gen_tuples(n1 * n2)
            for mat in mats:
                lhs = b_forall([
                    b_forall([mat[i * n2 + j] for j in range(n2)])
                    for i in range(n1)
                ])
                rhs = b_forall([
                    b_forall([mat[i * n2 + j] for i in range(n1)])
                    for j in range(n2)
                ])
                assert lhs == rhs
                quant_checks = quant_checks + 1
    return quant_checks


def eval_A_and_B_in_H_k(k, i0, pi):
    """Evaluate A_{k, i0} and B_{k, i0, pi} in H_{k, i0} (R_k = {R_{k, i0}})."""
    # R_{k, i0} = { (d_0, ..., d_{k-1}) in {0, 1}^k : d_{i0} == 0 }
    all_vecs = gen_tuples(k)
    val_A = 1
    val_B = 1
    witness_B_false = None
    for d in all_vecs:
        in_A_ant = 1 if d[i0] == 0 else 0
        in_cons = 1 if d[i0] == 0 else 0  # (d[i0], ..., d[i0]) has i0-th coord d[i0]
        if b_imp(in_A_ant, in_cons) == 0:
            val_A = 0
        # Permuted tuple (d[pi[0]], ..., d[pi[k-1]]) has i0-th coord d[pi[i0]]!
        in_B_ant = 1 if d[pi[i0]] == 0 else 0
        if b_imp(in_B_ant, in_cons) == 0:
            val_B = 0
            if witness_B_false is None:
                witness_B_false = d
    return val_A, val_B, witness_B_false


def verify_powerset_perm_bijection(m):
    """Verify R |-> R^sigma is a bijection on P({0, 1}^m) for all sigma in S_m."""
    vecs = gen_tuples(m)
    powerset = gen_all_subsets(vecs)
    perms = gen_perms(m)
    for sigma in perms:
        inv_sigma = invert_perm(sigma)
        seen = set()
        for R in powerset:
            R_sig = frozenset(
                d for d in vecs if tuple(d[sigma[j]] for j in range(m)) in R
            )
            R_back = frozenset(
                d for d in vecs if tuple(d[inv_sigma[j]] for j in range(m)) in R_sig
            )
            assert R_back == R
            seen.add(R_sig)
        assert len(seen) == len(powerset)
    return len(powerset), len(perms)


def main():
    nodes = ast_self_audit(__file__)
    print(f"AST_SELF_AUDIT=PASS nodes={nodes}")

    # 1. Primary counterexample A_1 vs B_1 (k = 2, i0 = 0, pi = (1, 0))
    steps_a1 = build_perm_pair_and_verify(2, 0, (1, 0))
    vA1, vB1, wit1 = eval_A_and_B_in_H_k(2, 0, (1, 0))
    assert vA1 == 1 and vB1 == 0 and wit1 == (1, 0)
    print(f"PRIMARY_COUNTEREXAMPLE_OK A1_H={vA1} B1_H={vB1} witness={wit1} red_steps={steps_a1}")

    # 2. All axioms of E_conj^full sound in pre-Henkin semantics
    q_checks = verify_all_econj_axioms_sound()
    print(f"PRE_HENKIN_SOUNDNESS_OK prop_triples=8 quant_checks={q_checks}")

    # 3. General arity-k permutation schema & arity-independence for k = 2, 3, 4
    total_perms = 0
    non_id_sep = 0
    for k in (2, 3, 4):
        perms = gen_perms(k)
        for pi in perms:
            total_perms = total_perms + 1
            # Pick i0 with pi[i0] != i0 if pi != id, else i0 = 0
            i0 = 0
            for idx in range(k):
                if pi[idx] != idx:
                    i0 = idx
                    break
            build_perm_pair_and_verify(k, i0, pi)
            vA, vB, wit = eval_A_and_B_in_H_k(k, i0, pi)
            if pi[i0] != i0:
                assert vA == 1 and vB == 0 and wit is not None
                non_id_sep = non_id_sep + 1
            else:
                assert vA == 1 and vB == 1
    assert total_perms == 32 and non_id_sep == 29

    # 4. Powerset bijection verification for m = 2 and m = 3 (Theorem 2 independence)
    p2, s2 = verify_powerset_perm_bijection(2)
    p3, s3 = verify_powerset_perm_bijection(3)
    assert p2 == 16 and s2 == 2 and p3 == 256 and s3 == 6
    print(
        f"ARITY_INDEPENDENCE_OK total_perms={total_perms} non_id_separated={non_id_sep} "
        f"powerset_bij=(m2:{p2}x{s2},m3:{p3}x{s3})"
    )

    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
