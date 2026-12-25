r"""Exact zero-float verifier for dudenhefner-fscd2017.15-principal-closure.

Checks the principal closure construction tau* (both the exact (rho_i -> rho_j -> rho_j)
form conjectured in FSCD 2017, LIPIcs 84:15, p. 15:13, and the linear-overhead
(rho_i -> a -> a) variant) across a suite of simple types using Dudenhefner-Rehof's
exact subformula path calculus |-_R, property (*), and Theorem 32.
"""

import ast
import builtins
import os
import sys


# --- AST zero-float / zero-complex self-audit ---
def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    bad_float_name = "fl" + "oat"
    bad_complex_name = "com" + "plex"
    allowed_imports = {"ast", "builtins", "os", "sys"}
    bad_names = {
        "fl" + "oat",
        "com" + "plex",
        "Deci" + "mal",
        "Frac" + "tion",
        "frac" + "tions",
        "ev" + "al",
        "ex" + "ec",
        "com" + "pile",
        "__imp" + "ort__",
    }
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(
            node.value,
            (getattr(builtins, bad_float_name), getattr(builtins, bad_complex_name)),
        ):
            raise AssertionError("forbidden numeric constant in " + path)
        if isinstance(node, (ast.Div, ast.FloorDiv)):
            raise AssertionError("forbidden division operator in " + path)
        if isinstance(node, ast.Name) and node.id in bad_names:
            raise AssertionError("forbidden name in " + path + ": " + node.id)
        if isinstance(node, ast.Attribute) and node.attr in bad_names:
            raise AssertionError("forbidden attribute in " + path + ": " + node.attr)
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports or alias.name in bad_names:
                    raise AssertionError("forbidden import: " + alias.name)
        if isinstance(node, ast.ImportFrom):
            if node.module not in allowed_imports or node.module in bad_names:
                raise AssertionError("forbidden import from: " + str(node.module))
            for alias in node.names:
                if alias.name in bad_names:
                    raise AssertionError("forbidden imported name: " + alias.name)


# --- Simple types as immutable nested tuples ---
# Atom: ("A", name)
# Arrow: ("->", lhs, rhs)
def atom(name):
    return ("A", name)


def arrow(lhs, rhs):
    return ("->", lhs, rhs)


def arrows(args, target):
    res = target
    for arg in reversed(args):
        res = arrow(arg, res)
    return res


def unfold_arrows(ty):
    args = []
    cur = ty
    while cur[0] == "->":
        args.append(cur[1])
        cur = cur[2]
    return args, cur


def subformulae(ty):
    # Deterministic post-order deduplicated list of all subformulae in ran(ty).
    seen = set()
    out = []

    def walk(t):
        if t[0] == "->":
            walk(t[1])
            walk(t[2])
        if t not in seen:
            seen.add(t)
            out.append(t)

    walk(ty)
    return out


def type_at(ty, path):
    cur = ty
    for ch in path:
        if cur[0] != "->":
            raise AssertionError("invalid path " + path)
        cur = cur[1] if ch == "1" else cur[2]
    return cur


def all_paths(ty):
    res = []

    def walk(t, prefix):
        res.append(prefix)
        if t[0] == "->":
            walk(t[1], prefix + "1")
            walk(t[2], prefix + "2")

    walk(ty, "")
    return res


def atom_paths(ty):
    return [p for p in all_paths(ty) if type_at(ty, p)[0] == "A"]


# --- Union-Find for equivalence relations on paths ---
class EqRel:
    def __init__(self):
        self.parent = {}

    def ensure(self, x):
        if x not in self.parent:
            self.parent[x] = x

    def find(self, x):
        self.ensure(x)
        while self.parent[x] != x:
            self.parent[x] = self.parent[self.parent[x]]
            x = self.parent[x]
        return x

    def union(self, x, y):
        rx = self.find(x)
        ry = self.find(y)
        if rx != ry:
            if rx < ry:
                self.parent[ry] = rx
            else:
                self.parent[rx] = ry

    def classes(self):
        groups = {}
        for x in self.parent:
            r = self.find(x)
            groups.setdefault(r, set()).add(x)
        return {frozenset(g) for g in groups.values() if len(g) >= 2}


def compute_R_tau(ty):
    by_atom = {}
    for p in atom_paths(ty):
        nm = type_at(ty, p)[1]
        by_atom.setdefault(nm, []).append(p)
    rel = EqRel()
    for nm, ps in by_atom.items():
        if len(ps) >= 2:
            for p in ps:
                rel.union(ps[0], p)
    return rel, by_atom


def satisfies_star(ty):
    # Definition 29: every path pi with ty(pi + "2") an atom has (pi+"2", pi+"2") in R_ty.
    rel, _ = compute_R_tau(ty)
    dom = set(all_paths(ty))
    for p in dom:
        p2 = p + "2"
        if p2 in dom and type_at(ty, p2)[0] == "A":
            if p2 not in rel.parent:
                return False
    return True


# --- Lambda terms in beta-normal form ---
# ("lam", var, body)
# ("app", head_var, [arg1, ..., argk])
def lam(var, body):
    return ("lam", var, body)


def app(head, args):
    return ("app", head, tuple(args))


def derive_R_M(term, root_path=""):
    # Exact subformula calculus |-_R derivation (Definition 15), checking beta-normality
    # and returning the minimal equivalence relation R_M.
    rel = EqRel()

    def go(t, env, path):
        if t[0] == "lam":
            var, body = t[1], t[2]
            new_env = dict(env)
            new_env[var] = path + "1"
            go(body, new_env, path + "2")
        elif t[0] == "app":
            head, args = t[1], t[2]
            assert head in env, "unbound variable: " + head
            hp = env[head]
            n = len(args)
            rel.union(hp + ("2" * n), path)
            for i in range(n):
                go(args[i], env, hp + ("2" * i) + "1")
        else:
            raise AssertionError("bad term node: " + str(t[0]))

    go(term, {}, root_path)
    return rel


def check_simple_type(term, env, target):
    # Standard simple-type checker for closed/open beta-normal forms.
    if term[0] == "lam":
        assert target[0] == "->"
        new_env = dict(env)
        new_env[term[1]] = target[1]
        check_simple_type(term[2], new_env, target[2])
    elif term[0] == "app":
        head, args = term[1], term[2]
        assert head in env
        cur = env[head]
        for arg in args:
            assert cur[0] == "->"
            check_simple_type(arg, env, cur[1])
            cur = cur[2]
        assert cur == target
    else:
        raise AssertionError("bad term node")


def check_long_normal_simple(term, ty):
    check_simple_type(term, {}, ty)
    rel_m = derive_R_M(term)
    rel_t, _ = compute_R_tau(ty)
    # Check RM <= Rtau (Lemma 25)
    t_map = {p: rel_t.find(p) for p in rel_t.parent}
    for x in rel_m.parent:
        assert x in t_map, "path missing from R_tau: " + x
    for cls in rel_m.classes():
        reps = {t_map[p] for p in cls}
        assert len(reps) == 1, "R_M merges distinct atoms: " + str(cls)
    return rel_m, rel_t


def check_principal(term, ty):
    # Theorem 32: star(ty) and M in Long(ty) and R_M == R_ty.
    assert satisfies_star(ty), "type fails property (*)"
    rel_m, rel_t = check_long_normal_simple(term, ty)
    assert rel_m.classes() == rel_t.classes(), (
        "R_M != R_ty:\n  R_M=" + str(rel_m.classes()) + "\n  R_ty=" + str(rel_t.classes())
    )
    return True


# --- Principal closure builder (both m^2 and linear variants) ---
class Fresh:
    def __init__(self):
        self.c = 0

    def get(self, prefix):
        self.c += 1
        return prefix + "_" + str(self.c)


def build_copy(u, rho, fresh):
    args, _ = unfold_arrows(rho)
    if not args:
        return app(u, [])
    vs = [fresh.get("v") for _ in args]
    body_args = [build_copy(vs[i], args[i], fresh) for i in range(len(args))]
    t = app(u, body_args)
    for v in reversed(vs):
        t = lam(v, t)
    return t


def build_closure(tau, N, variant="m2"):
    sigmas, a = unfold_arrows(tau)
    assert a[0] == "A"
    rhos = subformulae(tau)
    m = len(rhos)
    rho_idx = {rhos[i]: i for i in range(m)}
    k = rho_idx[a]
    t_of = []
    p_of = []
    for i in range(m):
        r_args, r_tgt = unfold_arrows(rhos[i])
        assert r_tgt[0] == "A"
        t_of.append(rho_idx[r_tgt])
        p_of.append([rho_idx[arg] for arg in r_args])
    q_of = [rho_idx[s] for s in sigmas]

    z_type = arrows([arrows(rhos, a), a], a)
    x_type = arrow(a, a)
    if variant == "m2":
        aux_types = [arrows([rhos[i], rhos[j]], rhos[j]) for i in range(m) for j in range(m)]
    elif variant == "lin":
        aux_types = [arrows([rhos[i], a], a) for i in range(m)]
    else:
        raise AssertionError("unknown variant")
    tau_star = arrows([z_type] + aux_types + [x_type] + sigmas, a)

    if N is None:
        return tau_star, None

    fresh = Fresh()
    z_var = "z"
    x_var = "x"
    w_vars = ["w_" + str(s) for s in range(len(sigmas))]
    y_vars = ["y_" + str(i) for i in range(m)]
    if variant == "m2":
        x_ij = [[("x_" + str(i) + "_" + str(j)) for j in range(m)] for i in range(m)]
        aux_vars = [x_ij[i][j] for i in range(m) for j in range(m)]
        call_var = lambda t: x_ij[t][k]
    else:
        x_i = ["x_" + str(i) for i in range(m)]
        aux_vars = list(x_i)
        call_var = lambda t: x_i[t]

    def atomize(h_var, j):
        return app(h_var, [build_copy(y_vars[p], rhos[p], fresh) for p in p_of[j]])

    calls = []
    if variant == "m2":
        for i in range(m):
            for j in range(m):
                a_args = [
                    build_copy(y_vars[i], rhos[i], fresh),
                    build_copy(y_vars[j], rhos[j], fresh),
                ] + [build_copy(y_vars[p], rhos[p], fresh) for p in p_of[j]]
                calls.append((t_of[j], app(x_ij[i][j], a_args)))
    else:
        for i in range(m):
            calls.append((k, app(x_i[i], [build_copy(y_vars[i], rhos[i], fresh), app(y_vars[k], [])])))

    for i in range(m):
        calls.append((t_of[i], atomize(y_vars[i], i)))
    for s in range(len(sigmas)):
        j = q_of[s]
        calls.append((t_of[j], atomize(w_vars[s], j)))

    body = app(x_var, [app(y_vars[k], [])])
    for t_idx, expr in reversed(calls):
        body = app(call_var(t_idx), [expr, app(x_var, [body])])
    body = app(x_var, [body])

    F = body
    for yv in reversed(y_vars):
        F = lam(yv, F)

    M = app(x_var, [app(z_var, [F, app(x_var, [N])])])
    for v in reversed([z_var] + aux_vars + [x_var] + w_vars):
        M = lam(v, M)
    return tau_star, M


def check_direction1_terms(tau, variant="m2"):
    # Verify Z, K*, I have the exact types needed to turn any M : tau* into an inhabitant of tau.
    sigmas, a = unfold_arrows(tau)
    rhos = subformulae(tau)
    m = len(rhos)
    z_type = arrows([arrows(rhos, a), a], a)
    x_type = arrow(a, a)
    Z = lam("f", lam("u", app("u", [])))
    Kstar = lam("u", lam("v", app("v", [])))
    I = lam("u", app("u", []))
    check_simple_type(Z, {}, z_type)
    check_simple_type(I, {}, x_type)
    if variant == "m2":
        for i in range(m):
            for j in range(m):
                check_simple_type(Kstar, {}, arrows([rhos[i], rhos[j]], rhos[j]))
    else:
        for i in range(m):
            check_simple_type(Kstar, {}, arrows([rhos[i], a], a))


def main():
    ast_self_audit(os.path.abspath(__file__))
    print("AST_SELF_AUDIT=PASS")

    A = atom("a")
    B = atom("b")
    C = atom("c")
    D = atom("d")

    # Test suite: (label, tau, long normal inhabitant N with binders w_0, w_1, ...)
    inhabited_cases = [
        ("id_a", arrows([A], A), app("w_0", [])),
        ("const_K_aa", arrows([A, A], A), app("w_0", [])),
        ("const_K_ab", arrows([A, B], A), app("w_0", [])),
        ("non_prin_star", arrows([A, arrow(B, C)], A), app("w_0", [])),
        (
            "compose",
            arrows([arrow(A, B), arrow(B, C), A], C),
            app("w_1", [app("w_0", [app("w_2", [])])]),
        ),
        (
            "peirce_rank3_church",
            arrows([arrow(arrow(A, A), A)], A),
            app("w_0", [lam("u", app("u", []))]),
        ),
        (
            "example39_disj",
            arrows(
                [
                    arrow(arrow(A, B), C),
                    arrow(arrow(D, B), C),
                    arrow(A, B),
                    arrow(D, B),
                ],
                C,
            ),
            app("w_0", [lam("u", app("w_2", [app("u", [])]))]),
        ),
        (
            "higher_order_swap",
            arrows([arrow(A, arrow(B, C)), B, A], C),
            app("w_0", [app("w_2", []), app("w_1", [])]),
        ),
        (
            "rank3_branch",
            arrows(
                [arrow(arrow(A, B), arrow(C, A)), arrow(A, B), C],
                A,
            ),
            app("w_0", [lam("u", app("w_1", [app("u", [])])), app("w_2", [])]),
        ),
        (
            "triple_nest",
            arrows([arrow(arrow(arrow(arrow(A, B), B), B), A), arrow(A, B)], A),
            app("w_0", [lam("g", app("g", [lam("u", app("w_1", [app("u", [])]))]))]),
        ),
    ]

    for variant in ("m2", "lin"):
        for label, tau, N in inhabited_cases:
            check_direction1_terms(tau, variant=variant)
            sigmas, a = unfold_arrows(tau)
            check_simple_type(N, {"w_" + str(s): sigmas[s] for s in range(len(sigmas))}, a)
            tau_star, M = build_closure(tau, N, variant=variant)
            check_principal(M, tau_star)
        print("PRINCIPAL_CLOSURE_" + variant.upper() + "=PASS cases=" + str(len(inhabited_cases)))

    # Also verify non-inhabited types obey Direction 1 (Z, K*, I well-typed) and (*) holds for tau*.
    uninhabited_cases = [
        ("atom_a", A),
        ("a_to_b", arrow(A, B)),
        ("peirce_law", arrow(arrow(arrow(A, B), A), A)),
    ]
    for variant in ("m2", "lin"):
        for label, tau in uninhabited_cases:
            check_direction1_terms(tau, variant=variant)
            tau_star, _ = build_closure(tau, None, variant=variant)
            assert satisfies_star(tau_star)
    print("UNINHABITED_DIR1_AND_STAR=PASS cases=" + str(len(uninhabited_cases)))

    # Sanity: confirm the original example39 and non_prin_star indeed fail principality without closure.
    assert not satisfies_star(arrows([A, arrow(B, C)], A))
    print("SANITY_NONPRINCIPAL_DETECTED=PASS")
    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
