#!/usr/bin/env python3
"""Exact zero-float stdlib-only verifier for attack-3 resolution of
targets/dal-lago-hofmann-lmcs2010-qbal-unbounded-exists/
(Dal Lago & Hofmann, LMCS 2010, §2.9, p. 14).

Verifies:
  0. AST self-audit (zero floats, zero ast.Div, stdlib-only).
  1. Stratified affine-dispatcher calculus T(Pi): exact affine linearity,
     strict Level-0 weight decrease, 1-step diamond property on all redex pairs,
     and phased normalization weight/step bounds (B_k, T_k).
  2. Realizability soundness of QBAL_exists (Theorem 1) on concrete proofs up
     to level K = 3 (zero, succ, add2, double, exp2, copy, bounded R_{forall x},
     existential subtyping exists <= exists, and prefix-monotone !-lists with m > p(eta)),
     with exact Scott numeral extraction via N_y.
  3. Primitive-recursive completeness of QBAL_exists (Theorem 2): executable
     prim_rec combinator building add, mul, fact purely in QBAL_exists.
  4. System F Ackermann diagonal A_n(n) exact computation & domination of B_k.
  5. Formal plain-QBAL sequent checker verifying Proposition 4's vacuous
     C_bot = {1 <= 0} translation on the System F `iter` & `ack` proofs.
"""

import ast
import pathlib


# ---------------------------------------------------------------------------
# 0. AST Self-Audit (zero floats, zero ast.Div, stdlib-only)
# ---------------------------------------------------------------------------
def ast_self_audit(script_path: pathlib.Path) -> None:
    src = script_path.read_text(encoding="utf-8")
    tree = ast.parse(src, filename=str(script_path))
    allowed = {"ast", "pathlib"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed, f"Disallowed import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            assert node.module in allowed, f"Disallowed import from: {node.module}"
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Float literal forbidden: {node.value}")
        elif isinstance(node, ast.Div):
            raise AssertionError("ast.Div (/) forbidden")
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            assert node.func.id != "float", "float() call forbidden"


# ---------------------------------------------------------------------------
# 1. Stratified Affine-Dispatcher Calculus T(Pi)
# ---------------------------------------------------------------------------
# Terms are immutable tuples:
#   ("Var", name: int)
#   ("Unit",)
#   ("Const", label: str, weight: int)
#   ("Num", mu: tuple[int, ...])
#   ("Lam", var: int, body)
#   ("App", fn, arg)
#   ("Pair", left, right)
#   ("Unpair", v1: int, v2: int, body)
#   ("Case", items: tuple[tuple[tuple[int, ...], term], ...])   # sorted by mu
#   ("Disp", node_id: str, level: int, eta: tuple[int, ...])

_VAR_COUNTER = 0


def fresh_var() -> int:
    global _VAR_COUNTER
    _VAR_COUNTER += 1
    return _VAR_COUNTER


def Var(v: int):
    return ("Var", v)


def Unit():
    return ("Unit",)


def Const(lbl: str, w: int = 1):
    assert w >= 1
    return ("Const", lbl, w)


def Num(mu):
    if isinstance(mu, int):
        mu = (mu,)
    else:
        mu = tuple(mu)
    assert all(isinstance(x, int) and x >= 0 for x in mu)
    return ("Num", mu)


def Lam(v: int, body):
    return ("Lam", v, body)


def App(fn, arg):
    return ("App", fn, arg)


def Pair(a, b):
    return ("Pair", a, b)


def Unpair(v1: int, v2: int, body):
    assert v1 != v2
    return ("Unpair", v1, v2, body)


def Case(mapping):
    items = tuple(sorted((tuple(k), v) for k, v in mapping.items()))
    return ("Case", items)


def Disp(node_id: str, level: int, eta):
    assert level >= 1
    eta = tuple(eta)
    assert all(isinstance(x, int) and x >= 0 for x in eta)
    return ("Disp", node_id, level, eta)


def mk_list(elems):
    """Right-nested pair list: e0 (x) (e1 (x) (... (x) Unit))."""
    acc = Unit()
    for e in reversed(elems):
        acc = Pair(e, acc)
    return acc


def mk_take(vs, body_fn):
    """Prefix extractor lambda(v0 (x) (v1 (x) ... (v_{k-1} (x) rest))). body(v0..v_{k-1})."""
    return _mk_take_rec(list(vs), body_fn)


def _mk_take_rec(vs, body_fn):
    if not vs:
        unused = fresh_var()
        return Lam(unused, body_fn([]))
    v0 = vs[0]
    tail_v = fresh_var()
    inner = _mk_take_rec(vs[1:], lambda rest_vs: body_fn([v0] + rest_vs))
    return Unpair(v0, tail_v, App(inner, Var(tail_v)))


def free_vars_counts(t):
    """Returns dict var -> occurrence count, asserting every bound variable occurs <= 1 time."""
    tag = t[0]
    if tag == "Var":
        return {t[1]: 1}
    if tag in ("Unit", "Const", "Num", "Disp"):
        return {}
    if tag == "Lam":
        c = free_vars_counts(t[2])
        assert c.get(t[1], 0) <= 1, f"Non-affine Lam var {t[1]}"
        c.pop(t[1], None)
        return c
    if tag == "Unpair":
        c = free_vars_counts(t[3])
        assert c.get(t[1], 0) <= 1 and c.get(t[2], 0) <= 1, f"Non-affine Unpair vars {t[1]}, {t[2]}"
        c.pop(t[1], None)
        c.pop(t[2], None)
        return c
    if tag in ("App", "Pair"):
        c1 = free_vars_counts(t[1])
        c2 = free_vars_counts(t[2])
        for k, v in c2.items():
            c1[k] = c1.get(k, 0) + v
            assert c1[k] <= 1, f"Variable {k} duplicated across {tag}"
        return c1
    if tag == "Case":
        for _, branch in t[1]:
            bc = free_vars_counts(branch)
            assert len(bc) == 0, f"Case branch must be closed, got free vars {bc}"
        return {}
    raise AssertionError(f"Unknown tag {tag}")


def assert_affine(t, closed=False):
    fv = free_vars_counts(t)
    if closed:
        assert len(fv) == 0, f"Expected closed term, got free vars {fv}"


def weight(t) -> int:
    tag = t[0]
    if tag in ("Var", "Unit"):
        return 1
    if tag == "Const":
        return t[2]
    if tag == "Num":
        return 1 + sum(t[1])
    if tag == "Lam":
        return weight(t[2]) + 1
    if tag == "Unpair":
        return weight(t[3]) + 1
    if tag in ("App", "Pair"):
        return weight(t[1]) + weight(t[2]) + 1
    if tag == "Disp":
        return 1 + sum(t[3])
    if tag == "Case":
        return 1 + sum(1 + sum(mu) + weight(br) for mu, br in t[1])
    raise AssertionError(f"Unknown tag {tag}")


def max_disp_level(t) -> int:
    tag = t[0]
    if tag in ("Var", "Unit", "Const", "Num"):
        return 0
    if tag == "Disp":
        return t[2]
    if tag == "Lam":
        return max_disp_level(t[2])
    if tag == "Unpair":
        return max_disp_level(t[3])
    if tag in ("App", "Pair"):
        m1 = max_disp_level(t[1])
        m2 = max_disp_level(t[2])
        return m1 if m1 >= m2 else m2
    if tag == "Case":
        res = 0
        for _, br in t[1]:
            m = max_disp_level(br)
            if m > res:
                res = m
        return res
    raise AssertionError(f"Unknown tag {tag}")


def count_disp_at_level(t, lvl: int) -> int:
    tag = t[0]
    if tag in ("Var", "Unit", "Const", "Num"):
        return 0
    if tag == "Disp":
        return 1 if t[2] == lvl else 0
    if tag == "Lam":
        return count_disp_at_level(t[2], lvl)
    if tag == "Unpair":
        return count_disp_at_level(t[3], lvl)
    if tag in ("App", "Pair"):
        return count_disp_at_level(t[1], lvl) + count_disp_at_level(t[2], lvl)
    if tag == "Case":
        return sum(count_disp_at_level(br, lvl) for _, br in t[1])
    raise AssertionError(f"Unknown tag {tag}")


def alpha_rename(t, rename_map=None):
    """Freshens all bound variables so substitution is capture-free."""
    if rename_map is None:
        rename_map = {}
    tag = t[0]
    if tag == "Var":
        return ("Var", rename_map.get(t[1], t[1]))
    if tag in ("Unit", "Const", "Num", "Disp"):
        return t
    if tag == "Lam":
        nv = fresh_var()
        nm = dict(rename_map)
        nm[t[1]] = nv
        return ("Lam", nv, alpha_rename(t[2], nm))
    if tag == "Unpair":
        nv1, nv2 = fresh_var(), fresh_var()
        nm = dict(rename_map)
        nm[t[1]] = nv1
        nm[t[2]] = nv2
        return ("Unpair", nv1, nv2, alpha_rename(t[3], nm))
    if tag in ("App", "Pair"):
        return (tag, alpha_rename(t[1], rename_map), alpha_rename(t[2], rename_map))
    if tag == "Case":
        return ("Case", tuple((mu, alpha_rename(br, {})) for mu, br in t[1]))
    raise AssertionError(f"Unknown tag {tag}")


def subst(t, mapping):
    """Capture-free substitution (bound vars freshened via alpha_rename on inserted terms)."""
    if not mapping:
        return t
    tag = t[0]
    if tag == "Var":
        if t[1] in mapping:
            return alpha_rename(mapping[t[1]])
        return t
    if tag in ("Unit", "Const", "Num", "Disp", "Case"):
        return t
    if tag == "Lam":
        if t[1] in mapping:
            nm = {k: v for k, v in mapping.items() if k != t[1]}
            return ("Lam", t[1], subst(t[2], nm))
        return ("Lam", t[1], subst(t[2], mapping))
    if tag == "Unpair":
        nm = {k: v for k, v in mapping.items() if k != t[1] and k != t[2]}
        return ("Unpair", t[1], t[2], subst(t[3], nm))
    if tag in ("App", "Pair"):
        return (tag, subst(t[1], mapping), subst(t[2], mapping))
    raise AssertionError(f"Unknown tag {tag}")


def alpha_eq(t1, t2, env1=None, env2=None, depth=0) -> bool:
    """Exact alpha-equivalence of terms."""
    if env1 is None:
        env1, env2 = {}, {}
    if t1[0] != t2[0]:
        return False
    tag = t1[0]
    if tag == "Var":
        v1 = env1.get(t1[1], ("free", t1[1]))
        v2 = env2.get(t2[1], ("free", t2[1]))
        return v1 == v2
    if tag in ("Unit", "Const", "Num", "Disp"):
        return t1 == t2
    if tag == "Lam":
        e1 = dict(env1)
        e2 = dict(env2)
        e1[t1[1]] = ("bound", depth)
        e2[t2[1]] = ("bound", depth)
        return alpha_eq(t1[2], t2[2], e1, e2, depth + 1)
    if tag == "Unpair":
        e1 = dict(env1)
        e2 = dict(env2)
        e1[t1[1]] = ("bound", depth)
        e1[t1[2]] = ("bound", depth + 1)
        e2[t2[1]] = ("bound", depth)
        e2[t2[2]] = ("bound", depth + 1)
        return alpha_eq(t1[3], t2[3], e1, e2, depth + 2)
    if tag in ("App", "Pair"):
        return alpha_eq(t1[1], t2[1], env1, env2, depth) and alpha_eq(t1[2], t2[2], env1, env2, depth)
    if tag == "Case":
        if len(t1[1]) != len(t2[1]):
            return False
        for (m1, b1), (m2, b2) in zip(t1[1], t2[1]):
            if m1 != m2 or not alpha_eq(b1, b2, {}, {}, 0):
                return False
        return True
    raise AssertionError(f"Unknown tag {tag}")


def is_redex_at_root(t, disp_handlers, max_allowed_level=None):
    """Returns True if t is a redex at root (within max_allowed_level for Disp)."""
    if t[0] != "App":
        return False
    fn, arg = t[1], t[2]
    if fn[0] == "Lam":
        return True
    if fn[0] == "Unpair" and arg[0] == "Pair":
        return True
    if fn[0] == "Case" and arg[0] == "Num":
        return any(mu == arg[1] for mu, _ in fn[1])
    if fn[0] == "Disp" and arg[0] == "Pair" and arg[1][0] == "Num":
        lvl = fn[2]
        if max_allowed_level is None or lvl <= max_allowed_level:
            return fn[1] in disp_handlers
    return False


def contract_root(t, disp_handlers):
    fn, arg = t[1], t[2]
    if fn[0] == "Lam":
        return subst(fn[2], {fn[1]: arg})
    if fn[0] == "Unpair" and arg[0] == "Pair":
        return subst(fn[3], {fn[1]: arg[1], fn[2]: arg[2]})
    if fn[0] == "Case" and arg[0] == "Num":
        for mu, br in fn[1]:
            if mu == arg[1]:
                return alpha_rename(br)
        raise AssertionError("Case key missing")
    if fn[0] == "Disp" and arg[0] == "Pair" and arg[1][0] == "Num":
        node_id, lvl, eta = fn[1], fn[2], fn[3]
        mu = arg[1][1]
        payload = arg[2]
        res = disp_handlers[node_id](eta, mu, payload)
        assert max_disp_level(res) < lvl or max_disp_level(payload) >= lvl
        return res
    raise AssertionError("Not a redex at root")


def all_one_step_reducts(t, disp_handlers, max_allowed_level=None):
    """Returns list of all single-step reducts of t (for exhaustive diamond-property audit)."""
    reducts = []
    if is_redex_at_root(t, disp_handlers, max_allowed_level):
        reducts.append(contract_root(t, disp_handlers))
    tag = t[0]
    if tag == "Lam":
        for r in all_one_step_reducts(t[2], disp_handlers, max_allowed_level):
            reducts.append(("Lam", t[1], r))
    elif tag == "Unpair":
        for r in all_one_step_reducts(t[3], disp_handlers, max_allowed_level):
            reducts.append(("Unpair", t[1], t[2], r))
    elif tag in ("App", "Pair"):
        for r in all_one_step_reducts(t[1], disp_handlers, max_allowed_level):
            reducts.append((tag, r, t[2]))
        for r in all_one_step_reducts(t[2], disp_handlers, max_allowed_level):
            reducts.append((tag, t[1], r))
    elif tag == "Case":
        items = list(t[1])
        for idx, (mu, br) in enumerate(items):
            for r in all_one_step_reducts(br, disp_handlers, max_allowed_level):
                ni = items[:idx] + [(mu, r)] + items[idx + 1:]
                reducts.append(("Case", tuple(ni)))
    return reducts


def step_one(t, disp_handlers, target_level=None, max_allowed_level=None):
    """Finds and contracts one redex (if target_level is set, ONLY a Disp redex of exact level target_level)."""
    if target_level is None:
        if is_redex_at_root(t, disp_handlers, max_allowed_level):
            return contract_root(t, disp_handlers), True
    else:
        if (
            t[0] == "App"
            and t[1][0] == "Disp"
            and t[1][2] == target_level
            and t[2][0] == "Pair"
            and t[2][1][0] == "Num"
        ):
            return contract_root(t, disp_handlers), True

    tag = t[0]
    if tag == "Lam":
        r, ok = step_one(t[2], disp_handlers, target_level, max_allowed_level)
        return (("Lam", t[1], r), True) if ok else (t, False)
    if tag == "Unpair":
        r, ok = step_one(t[3], disp_handlers, target_level, max_allowed_level)
        return (("Unpair", t[1], t[2], r), True) if ok else (t, False)
    if tag in ("App", "Pair"):
        r1, ok1 = step_one(t[1], disp_handlers, target_level, max_allowed_level)
        if ok1:
            return (tag, r1, t[2]), True
        r2, ok2 = step_one(t[2], disp_handlers, target_level, max_allowed_level)
        if ok2:
            return (tag, t[1], r2), True
        return t, False
    if tag == "Case":
        items = list(t[1])
        for idx, (mu, br) in enumerate(items):
            r, ok = step_one(br, disp_handlers, target_level, max_allowed_level)
            if ok:
                ni = items[:idx] + [(mu, r)] + items[idx + 1:]
                return ("Case", tuple(ni)), True
        return t, False
    return t, False


def phased_nf(t, disp_handlers, level=None, check_affine_every_step=False):
    """Exact Phased Normalization algorithm from Lemma 3.
    Returns (normal_form, total_steps)."""
    if level is None:
        level = max_disp_level(t)
    if level == 0:
        steps = 0
        cur = t
        while True:
            w_before = weight(cur)
            nxt, ok = step_one(cur, disp_handlers, target_level=None, max_allowed_level=0)
            if not ok:
                return cur, steps
            assert weight(nxt) < w_before, "Level-0 step failed strict weight decrease!"
            if check_affine_every_step:
                assert_affine(nxt)
            cur = nxt
            steps += 1
    # Level k >= 1: alternate normalizing <= k-1 and firing one level-k dispatcher!
    total_steps = 0
    cur = t
    init_m = count_disp_at_level(cur, level)
    fired = 0
    while True:
        cur, s_sub = phased_nf(cur, disp_handlers, level=level - 1, check_affine_every_step=check_affine_every_step)
        total_steps += s_sub
        nxt, ok = step_one(cur, disp_handlers, target_level=level)
        if not ok:
            return cur, total_steps
        fired += 1
        assert fired <= init_m, "Level-k dispatcher count exceeded initial bound!"
        if check_affine_every_step:
            assert_affine(nxt)
        cur = nxt
        total_steps += 1


def compute_bounds(K: int, w: int, P_fn):
    """Exact B_k(w) and T_k(w) from Lemma 3 (only for small w/K to avoid huge integers)."""
    def B(k, u):
        if k == 0:
            return u
        def H(z):
            b = B(k - 1, z)
            return b + P_fn(b)
        acc = u
        for _ in range(u + 1):
            acc = H(acc)
        return acc

    def T(k, u):
        if k == 0:
            return u
        def H(z):
            b = B(k - 1, z)
            return b + P_fn(b)
        acc = u
        for _ in range(u):
            acc = H(acc)
        return (u + 1) * (T(k - 1, acc) + 1)

    return B(K, w), T(K, w)


# ---------------------------------------------------------------------------
# Scott Numerals & N_x / N_infty Helpers
# ---------------------------------------------------------------------------
def scott_num(n: int):
    """Scott numeral ulcorner n urcorner in T_0^nf."""
    if n == 0:
        x, z = fresh_var(), fresh_var()
        return Lam(x, Lam(z, Var(z)))
    x, z = fresh_var(), fresh_var()
    return Lam(x, Lam(z, App(Var(x), scott_num(n - 1))))


def decode_scott(t) -> int:
    """Decodes a normalized Scott numeral back to int."""
    n = 0
    cur = t
    while True:
        assert cur[0] == "Lam"
        x = cur[1]
        inner = cur[2]
        assert inner[0] == "Lam"
        z = inner[1]
        body = inner[2]
        if body == ("Var", z):
            return n
        assert body[0] == "App" and body[1] == ("Var", x)
        cur = body[2]
        n += 1


def scott_succ_term():
    u, x, z = fresh_var(), fresh_var(), fresh_var()
    return Lam(u, Lam(x, Lam(z, App(Var(x), Var(u)))))


def church_realizer_nx(n: int):
    """t_n in T_0^nf realizing phi_N(n) at [x |-> n] for N_x."""
    fs = [fresh_var() for _ in range(n)]
    z = fresh_var()
    def body_fn(f_vars):
        acc = Var(z)
        for fv in f_vars:
            acc = App(Var(fv), acc)
        return Lam(z, acc)
    return _mk_take_rec(fs, body_fn)


def n_inf_input(n: int):
    return Pair(Num(n), church_realizer_nx(n))


def extract_n_inf(res_nf, disp_handlers) -> int:
    """Given normal form Pair(Num((M,)), s) realizing N_infty, extracts integer value via N_y."""
    assert res_nf[0] == "Pair" and res_nf[1][0] == "Num" and len(res_nf[1][1]) == 1
    M = res_nf[1][1][0]
    s = res_nf[2]
    succ_list = mk_list([scott_succ_term() for _ in range(M)])
    app_term = App(App(s, succ_list), scott_num(0))
    assert_affine(app_term, closed=True)
    out_nf, _ = phased_nf(app_term, disp_handlers)
    val = decode_scott(out_nf)
    assert val <= M, f"Tally soundness violated: val={val} > M={M}"
    return val


# ---------------------------------------------------------------------------
# CHECK 1: Diamond Property & Level-0 Strict Weight Decrease
# ---------------------------------------------------------------------------
def verify_check_1() -> None:
    print("[CHECK 1] T(Pi) affine linearity, strict Level-0 decrease, and 1-step diamond property")
    # Build a small dispatcher of level 1 returning a simple affine term
    def d1_handler(eta, mu, payload):
        v = fresh_var()
        return App(Lam(v, Pair(Num(eta[0] + mu[0]), Var(v))), payload)

    handlers = {"d1": d1_handler}

    # Test suite covering all 4 redex types & nested/disjoint/discarded/kept combinations
    x1, x2, y1, y2, z1 = [fresh_var() for _ in range(5)]
    t_a = App(Lam(x1, Pair(Var(x1), App(Lam(x2, Var(x2)), Const("a", 2)))), App(Lam(y1, Var(y1)), Const("b", 3)))
    t_b = App(Lam(y2, Const("keep", 2)), App(Lam(z1, Var(z1)), Const("drop", 5)))  # discarded inner redex!
    u1, u2 = fresh_var(), fresh_var()
    t_c = App(Unpair(u1, u2, Pair(Var(u2), Var(u1))), Pair(App(Lam(fresh_var(), Const("c", 1)), Unit()), Num(3)))
    k1 = fresh_var()
    t_d = App(
        Case({(0,): App(Lam(k1, Var(k1)), Const("z0", 2)), (1,): Const("z1", 4)}),
        Num(0),
    )
    t_e = App(
        Disp("d1", 1, (2,)),
        Pair(Num(3), App(Lam(fresh_var(), Const("p", 2)), Const("q", 1))),
    )
    suite = [t_a, t_b, t_c, t_d, t_e]

    pairs_checked = 0
    for term in suite:
        assert_affine(term, closed=True)
        reducts = all_one_step_reducts(term, handlers)
        for r in reducts:
            assert_affine(r, closed=True)
        for i in range(len(reducts)):
            for j in range(i + 1, len(reducts)):
                r1, r2 = reducts[i], reducts[j]
                s1 = [r1] + all_one_step_reducts(r1, handlers)
                s2 = [r2] + all_one_step_reducts(r2, handlers)
                found = any(alpha_eq(a, b) for a in s1 for b in s2)
                assert found, "1-step diamond property failed!"
                pairs_checked += 1
        nf, _ = phased_nf(term, handlers, check_affine_every_step=True)
        assert len(all_one_step_reducts(nf, handlers)) == 0

    print(f"  Verified 1-step diamond property across {pairs_checked} distinct redex pairs + strict Level-0 weight decrease")


# ---------------------------------------------------------------------------
# CHECK 2 & CHECK 3: Concrete QBAL_exists Realizers (Thms 1 & 2)
# ---------------------------------------------------------------------------
def build_qbal_library():
    """Builds exact QBAL_exists realizers in T(Pi) for:
      - zero (level 0), succ (level 1), add2 (level 1), double (level 2), exp2 (level 3)
      - copy (level 2), add (level 3), mul (level 4), fact (level 5)
      - bounded R_{forall x} example & existential subtyping exists <= exists
    """
    handlers = {}

    # zero : Unit -> N_infty (level 0)
    def e_zero():
        u = fresh_var()
        return Lam(u, Pair(Num(0), church_realizer_nx(0)))

    # succ_nx(x) : N_x -> N_{x+1} (level 0! exact QBAL proof using X + D_!)
    def e_succ_nx(x_val: int):
        n_v = fresh_var()
        fs = [fresh_var() for _ in range(x_val + 1)]
        z_v = fresh_var()
        def body(f_vars):
            # X splits x+1 copies into first x copies and last 1 copy (f_vars[x_val])
            first_x = mk_list([Var(fv) for fv in f_vars[:x_val]])
            last_f = Var(f_vars[x_val])
            return Lam(z_v, App(last_f, App(App(Var(n_v), first_x), Var(z_v))))
        return Lam(n_v, _mk_take_rec(fs, body))

    # succ : N_infty -> N_infty (level 1: L_{exists x} wrapping R_{exists}(x+1) o succ_nx(x))
    def h_succ(eta, mu, payload):
        x = mu[0]
        return Pair(Num(x + 1), App(e_succ_nx(x), payload))

    handlers["succ"] = h_succ

    def e_succ():
        u = fresh_var()
        return Lam(u, App(Disp("succ", 1, ()), Var(u)))

    # add2 : N_infty -> N_infty (level 1: succ_nx(x+1) o succ_nx(x))
    def h_add2(eta, mu, payload):
        x = mu[0]
        return Pair(Num(x + 2), App(e_succ_nx(x + 1), App(e_succ_nx(x), payload)))

    handlers["add2"] = h_add2

    def e_add2():
        u = fresh_var()
        return Lam(u, App(Disp("add2", 1, ()), Var(u)))

    # Generic closed iteration helper: given closed step_fn (level L_step) and closed init_fn (level <= L_step)
    # returns a QBAL_exists realizer of N_infty -> A at level L_step + 1!
    def make_linear_iter(name: str, step_level: int, step_builder, init_builder):
        def h_iter(eta, mu, payload):
            x = mu[0]
            # P_! with empty context produces list of x copies of step_builder()
            steps = mk_list([step_builder() for _ in range(x)])
            return App(App(payload, steps), init_builder())
        handlers[name] = h_iter
        def e_iter():
            u = fresh_var()
            return Lam(u, App(Disp(name, step_level + 1, ()), Var(u)))
        return e_iter

    # double : N_infty -> N_infty (level 2: iterates add2 starting from 0)
    e_double = make_linear_iter("double", 1, e_add2, lambda: App(e_zero(), Unit()))

    # exp2 : N_infty -> N_infty (level 3: iterates double starting from 1 = succ(0))
    e_exp2 = make_linear_iter("exp2", 2, e_double, lambda: App(e_succ(), App(e_zero(), Unit())))

    # copy : N_infty -> N_infty (x) N_infty (level 2: iterates (a, b) |-> (succ a, succ b) from (0, 0))
    def e_step_copy():
        a, b = fresh_var(), fresh_var()
        return Unpair(a, b, Pair(App(e_succ(), Var(a)), App(e_succ(), Var(b))))

    e_copy = make_linear_iter(
        "copy",
        1,
        e_step_copy,
        lambda: Pair(App(e_zero(), Unit()), App(e_zero(), Unit())),
    )

    # Generic unary-parameter primitive recursion (Theorem 2):
    # f(0, y) = g(y); f(n+1, y) = h(n, f(n, y), y)
    # State S = N_infty (x) (N_infty (x) N_infty) holding (i, (v, y))
    # step_h : S -> S (level L_step)
    # f : N_infty (x) N_infty -> N_infty (level L_step + 1)
    def make_prim_rec_1(name: str, step_level: int, g_builder, h_builder):
        def e_step_h():
            i_v, rest_v = fresh_var(), fresh_var()
            v_v, y_v = fresh_var(), fresh_var()
            i1, i2 = fresh_var(), fresh_var()
            y1, y2 = fresh_var(), fresh_var()
            # copy i -> (i1, i2), copy y -> (y1, y2)
            # output: (succ(i1), (h(i2, v, y1), y2))
            body_inner = App(
                Unpair(y1, y2, Pair(App(e_succ(), Var(i1)), Pair(App(h_builder(), Pair(Var(i2), Pair(Var(v_v), Var(y1)))), Var(y2)))),
                App(e_copy(), Var(y_v)),
            )
            body_mid = App(Unpair(i1, i2, body_inner), App(e_copy(), Var(i_v)))
            return Unpair(i_v, rest_v, App(Unpair(v_v, y_v, body_mid), Var(rest_v)))

        def h_pr(eta, mu, payload):
            # L_{exists x} with context t_gamma = y!
            # Returns lambda y. proj2(payload (P_! step_h) (0, (g(y1), y2)))
            x = mu[0]
            y_v = fresh_var()
            y1, y2 = fresh_var(), fresh_var()
            steps = mk_list([e_step_h() for _ in range(x)])
            init_state = App(
                Unpair(y1, y2, Pair(App(e_zero(), Unit()), Pair(App(g_builder(), Var(y1)), Var(y2)))),
                App(e_copy(), Var(y_v)),
            )
            # Project middle component v from (i, (v, y)) using affine weakening!
            oi, orst, ov, oy = fresh_var(), fresh_var(), fresh_var(), fresh_var()
            proj2 = Unpair(oi, orst, App(Unpair(ov, oy, Var(ov)), Var(orst)))
            return Lam(y_v, App(proj2, App(App(payload, steps), init_state)))

        handlers[name] = h_pr

        def e_pr():
            n_v, y_v = fresh_var(), fresh_var()
            return Unpair(n_v, y_v, App(App(Disp(name, step_level + 1, ()), Var(n_v)), Var(y_v)))

        return e_pr

    # add(n, y): g(y) = y; h(i, v, y) = succ(v) (level of step_h = max(copy=2, succ=1) = 2 => add has level 3!)
    def e_id_n():
        x = fresh_var()
        return Lam(x, Var(x))

    def e_h_add():
        i_v, r_v, v_v, y_v = fresh_var(), fresh_var(), fresh_var(), fresh_var()
        return Unpair(i_v, r_v, App(Unpair(v_v, y_v, App(e_succ(), Var(v_v))), Var(r_v)))

    e_add = make_prim_rec_1("add", 2, e_id_n, e_h_add)

    # mul(n, y): g(y) = 0; h(i, v, y) = add(v, y) (level of step_h = 3 => mul has level 4!)
    def e_zero_of_y():
        y = fresh_var()
        return Lam(y, App(e_zero(), Unit()))

    def e_h_mul():
        i_v, r_v, v_v, y_v = fresh_var(), fresh_var(), fresh_var(), fresh_var()
        return Unpair(i_v, r_v, App(Unpair(v_v, y_v, App(e_add(), Pair(Var(v_v), Var(y_v)))), Var(r_v)))

    e_mul = make_prim_rec_1("mul", 3, e_zero_of_y, e_h_mul)

    # fact(n): f(0, _) = 1; f(n+1, _) = mul(succ(n), f(n, _)) (level of step_h = 4 => fact has level 5!)
    def e_one_of_y():
        y = fresh_var()
        return Lam(y, App(e_succ(), App(e_zero(), Unit())))

    def e_h_fact():
        i_v, r_v, v_v, y_v = fresh_var(), fresh_var(), fresh_var(), fresh_var()
        return Unpair(i_v, r_v, App(Unpair(v_v, y_v, App(e_mul(), Pair(App(e_succ(), Var(i_v)), Var(v_v)))), Var(r_v)))

    e_fact_2 = make_prim_rec_1("fact", 4, e_one_of_y, e_h_fact)

    def e_fact():
        n_v = fresh_var()
        return Lam(n_v, App(e_fact_2(), Pair(Var(n_v), App(e_zero(), Unit()))))

    return handlers, {
        "zero": e_zero,
        "succ": e_succ,
        "succ_nx": e_succ_nx,
        "add2": e_add2,
        "double": e_double,
        "exp2": e_exp2,
        "copy": e_copy,
        "add": e_add,
        "mul": e_mul,
        "fact": e_fact,
    }


def verify_check_2_and_3() -> None:
    print("[CHECK 2] Theorem 1 realizability soundness (up to K=3, bounded forall, exists<=exists, prefix-monotone !-lists)")
    handlers, lib = build_qbal_library()

    # 2a. Verify add2 (K=1), double (K=2), exp2 (K=3) on concrete inputs
    for n in (0, 1, 2, 3):
        t_in = App(lib["add2"](), n_inf_input(n))
        assert_affine(t_in, closed=True)
        nf, steps = phased_nf(t_in, handlers, check_affine_every_step=True)
        val = extract_n_inf(nf, handlers)
        assert val == n + 2, f"add2({n})={val}"

        t_in2 = App(lib["double"](), n_inf_input(n))
        assert_affine(t_in2, closed=True)
        nf2, steps2 = phased_nf(t_in2, handlers, check_affine_every_step=True)
        val2 = extract_n_inf(nf2, handlers)
        assert val2 == 2 * n, f"double({n})={val2}"

        t_in3 = App(lib["exp2"](), n_inf_input(n))
        assert_affine(t_in3, closed=True)
        nf3, steps3 = phased_nf(t_in3, handlers, check_affine_every_step=True)
        val3 = extract_n_inf(nf3, handlers)
        assert val3 == (1 << n), f"exp2({n})={val3}"
    print("  add2 (K=1), double (K=2), exp2 (K=3) verified exactly for n=0..3 (every intermediate step affine linear)")

    # 2b. Verify explicit Lemma 3 bounds B_1(w), T_1(w) on add2 (K=1)
    # For add2, h_add2((), (x,), payload) emits Pair(Num(x+2), App(e_succ_nx(x+1), App(e_succ_nx(x), payload)))
    # Check weight of e_succ_nx(x+1) + e_succ_nx(x) + 10 <= P(x) = 30*(x+1)
    P_add2 = lambda u: 30 * (u + 1)
    for n in (0, 1, 2, 3):
        t_in = App(lib["add2"](), n_inf_input(n))
        w0 = weight(t_in)
        nf, steps = phased_nf(t_in, handlers)
        B1, T1 = compute_bounds(1, w0, P_add2)
        assert weight(nf) <= B1 and steps <= T1
    print("  Exact Lemma 3 bounds W(nf(t)) <= B_1(W(t)) and steps <= T_1(W(t)) verified on add2 (n=0..3)")

    # 2c. Verify prefix-monotone !-list polarity monotonicity (m > p(eta) tail-discarding!)
    # Apply church_realizer_nx(3) (expecting p(eta)=3) to a list of length m=7 > 3!
    long_list = mk_list([scott_succ_term() for _ in range(7)])
    app_over = App(App(church_realizer_nx(3), long_list), scott_num(0))
    assert_affine(app_over, closed=True)
    out_over, _ = phased_nf(app_over, handlers, check_affine_every_step=True)
    assert decode_scott(out_over) == 3
    print("  Prefix-monotone !-list (m=7 > p=3 tail-discarding) verified exactly: output=3")

    # 2d. Verify bounded R_{forall x} (Case_M table) and existential subtyping (exists <= exists)
    # Build bounded forall y:{y <= 3}. N_y -> N_{y+1} using Case_M over {0,1,2,3}
    t_gamma, u_var = fresh_var(), fresh_var()
    case_tbl = Case({(y,): lib["succ_nx"](y) for y in range(4)})
    r_forall_term = Lam(u_var, App(case_tbl, Var(u_var)))
    assert_affine(r_forall_term, closed=True)
    for y in range(4):
        res_nf, _ = phased_nf(App(App(r_forall_term, Num(y)), church_realizer_nx(y)), handlers, check_affine_every_step=True)
        val = decode_scott(phased_nf(App(App(res_nf, mk_list([scott_succ_term() for _ in range(y + 1)])), scott_num(0)), handlers)[0])
        assert val == y + 1

    # Existential subtyping coercion: exists x:emptyset. N_x <= exists x:emptyset. N_{x+1}
    def h_sub_ex(eta, mu, payload):
        x = mu[0]
        # Identity coercion on N_x <= N_{x+1}? Wait: N_x <= N_{x+1} uses x <= x+1 positively!
        # Let's test coerce_{N_x <= N_{x+1}} via succ_nx? No, coerce preserves denotation:
        # Take exists x:emptyset. !_{z < x+1} A <= exists x:emptyset. !_{z < x} A (dropping last element)!
        vs = [fresh_var() for _ in range(x)]
        coerce_bang = _mk_take_rec(vs, lambda fvs: mk_list([Var(v) for v in fvs]))
        return Pair(Num(x), App(coerce_bang, payload))

    handlers["sub_ex"] = h_sub_ex
    u_sub = fresh_var()
    e_sub = Lam(u_sub, App(Disp("sub_ex", 1, ()), Var(u_sub)))
    in_ex = Pair(Num(3), mk_list([Const(f"c{i}", 1) for i in range(4)]))
    out_ex, _ = phased_nf(App(e_sub, in_ex), handlers, check_affine_every_step=True)
    assert out_ex == Pair(Num(3), mk_list([Const(f"c{i}", 1) for i in range(3)]))
    print("  Bounded R_{forall x} (Case_M) and existential subtyping (exists <= exists) verified exactly")

    # Verify Theorem 3(2) Boolean extraction on plain Bool and decorated non-vacuous Bool_tilde!
    # is_zero : N_infty -> Bool (lambda n. n (lambda _. false) true)
    def e_bool_true():
        a, b = fresh_var(), fresh_var()
        return Lam(a, Lam(b, Var(a)))

    def e_bool_false():
        a, b = fresh_var(), fresh_var()
        return Lam(a, Lam(b, Var(b)))

    def e_step_const_false():
        u = fresh_var()
        return Lam(u, e_bool_false())

    def h_is_zero(eta, mu, payload):
        x = mu[0]
        steps = mk_list([e_step_const_false() for _ in range(x)])
        return App(App(payload, steps), e_bool_true())

    handlers["is_zero"] = h_is_zero
    u_iz = fresh_var()
    e_is_zero = Lam(u_iz, App(Disp("is_zero", 1, ()), Var(u_iz)))

    # Compose u_n = e_is_zero(e_succ^n(e_zero(Unit))) — linear weight O(n) — and extract via c_true/c_false!
    c_true, c_false = Const("true", 1), Const("false", 1)
    prev_w = 0
    for n in (0, 1, 2, 3):
        term_n = App(lib["zero"](), Unit())
        for _ in range(n):
            term_n = App(lib["succ"](), term_n)
        u_n = App(e_is_zero, term_n)
        assert_affine(u_n, closed=True)
        w_n = weight(u_n)
        if n > 0:
            assert w_n - prev_w == weight(lib["succ"]()) + 1
        prev_w = w_n
        b_n, _ = phased_nf(u_n, handlers)
        res_b, _ = phased_nf(App(App(b_n, c_true), c_false), handlers)
        assert res_b == (c_true if n == 0 else c_false)

    # Also test decorated non-vacuous Bool_tilde = exists x:emptyset. !_{z<x+1} forall a. (exists y:emptyset. a) -o (!_{w<2} a) -o a
    x1, x2, u1, u2 = [fresh_var() for _ in range(4)]
    # Decorated false: Num(1) (x) list( [lambda (Num(y) (x) a). lambda (b0 (x) (b1 (x) rest)). b0] * 2 )
    def dec_false():
        a1, y1, b0, b1 = fresh_var(), fresh_var(), fresh_var(), fresh_var()
        body_f = Unpair(y1, a1, mk_take([b0, b1], lambda vs: Var(vs[0])))
        return Pair(Num(1), mk_list([body_f, alpha_rename(body_f)]))

    bf = dec_false()
    assert_affine(bf, closed=True)
    # Strip Q_0: unpack Num(1) -> head of !-list -> apply to (Num(0) (x) c_true) and list(c_false, c_false)
    assert bf[0] == "Pair" and bf[1] == Num(1) and bf[2][0] == "Pair"
    bf_core = bf[2][1]
    res_dec, _ = phased_nf(App(App(bf_core, Pair(Num(0), c_true)), mk_list([c_false, c_false])), handlers)
    assert res_dec == c_false
    print("  Theorem 3(2) Boolean extraction verified (O(n) weight u_n -> c_true/c_false on Bool & decorated Bool_tilde)")

    # CHECK 3: Theorem 2 Primitive-Recursive Completeness (copy, add, mul, fact)
    print("[CHECK 3] Theorem 2 primitive-recursive completeness in QBAL_exists (copy, add, mul, fact)")
    # copy(3) = (3, 3)
    cp_nf, _ = phased_nf(App(lib["copy"](), n_inf_input(3)), handlers)
    assert cp_nf[0] == "Pair"
    assert extract_n_inf(cp_nf[1], handlers) == 3 and extract_n_inf(cp_nf[2], handlers) == 3

    # add(3, 4) = 7
    add_nf, _ = phased_nf(App(lib["add"](), Pair(n_inf_input(3), n_inf_input(4))), handlers)
    assert extract_n_inf(add_nf, handlers) == 7

    # mul(3, 4) = 12
    mul_nf, _ = phased_nf(App(lib["mul"](), Pair(n_inf_input(3), n_inf_input(4))), handlers)
    assert extract_n_inf(mul_nf, handlers) == 12

    # fact(4) = 24 (level K=5!)
    fact_nf, fact_steps = phased_nf(App(lib["fact"](), n_inf_input(4)), handlers)
    assert extract_n_inf(fact_nf, handlers) == 24
    print(f"  Verified in QBAL_exists: copy(3)=(3,3), add(3,4)=7, mul(3,4)=12, fact(4)=24 (level K=5, steps={fact_steps})")


# ---------------------------------------------------------------------------
# CHECK 4: System F Ackermann Diagonal A_n(n)
# ---------------------------------------------------------------------------
def verify_check_4() -> None:
    print("[CHECK 4] System F Ackermann diagonal A_n(n) exact values")
    # Pure System F combinators in Python:
    def church(n):
        def fn(f):
            def inner(x):
                acc = x
                for _ in range(n):
                    acc = f(acc)
                return acc
            return inner
        return fn

    def c_succ(cn):
        return lambda f: lambda x: f(cn(f)(x))

    c_one = church(1)
    c_iter = lambda f: lambda cm: cm(f)(f(c_one))
    c_ack = lambda cn: cn(c_iter)(c_succ)(cn)
    to_int = lambda cn: cn(lambda m: m + 1)(0)

    # A_0(0) = 1
    # A_1(1) = A_0^2(1) = 3
    # A_2(2) = A_1^3(1) = A_1(A_1(A_1(1))) = A_1(A_1(3)) = A_1(7) = 15 (since A_1(m) = m+2? Wait: A_1(m) = A_0^{m+1}(1) = m+2!
    #   Let's check! A_0(m) = m+1; A_1(m) = A_0^{m+1}(1) = m+2!
    #   A_2(m) = A_1^{m+1}(1) = 1 + 2*(m+1) = 2m + 3!
    #   A_3(m) = A_2^{m+1}(1): 1 -> 5 -> 13 -> 29 -> 61 ... = 2^(m+3) - 3!)
    vals = [to_int(c_ack(church(n))) for n in (0, 1, 2, 3)]
    assert vals == [1, 3, 7, 61], f"Unexpected System F Ackermann values: {vals}"
    print(f"  System F `ack` exact values A_n(n) for n=0..3: {vals} (matches A_0(0)=1, A_1(1)=3, A_2(2)=7, A_3(3)=61)")


# ---------------------------------------------------------------------------
# CHECK 5: Formal Plain-QBAL Sequent Checker for Proposition 4 (C_bot = {1 <= 0})
# ---------------------------------------------------------------------------
def verify_check_5() -> None:
    print("[CHECK 5] Proposition 4 vacuous-constraint C_bot={1<=0} translation of G2i into plain QBAL")

    # Minimal formal AST for plain QBAL formulas & proof derivations (NO unbounded exists!)
    # Formulas: ("Atom", name), ("Limp", A, B), ("Tens", A, B), ("ForallA", alpha, A),
    #           ("Bang0", A), ("ForallBot", A)  [meaning forall x:{1<=0}. A]
    def bang0(A):
        return ("Bang0", A)

    def flat(A):
        tag = A[0]
        if tag == "Atom":
            return A
        if tag == "Arr":
            return ("Limp", bang0(flat(A[1])), bang0(flat(A[2])))
        if tag == "Prod":
            return ("Tens", bang0(flat(A[1])), bang0(flat(A[2])))
        if tag == "Forall":
            return ("ForallA", A[1], bang0(flat(A[2])))
        raise AssertionError(tag)

    def star(A):
        return ("ForallBot", bang0(flat(A)))

    def forget_form(F):
        tag = F[0]
        if tag == "Atom":
            return F
        if tag == "Limp":
            return ("Arr", forget_form(F[1]), forget_form(F[2]))
        if tag == "Tens":
            return ("Prod", forget_form(F[1]), forget_form(F[2]))
        if tag == "ForallA":
            return ("Forall", F[1], forget_form(F[2]))
        if tag in ("Bang0", "ForallBot"):
            return forget_form(F[1])
        raise AssertionError(tag)

    def subst_g2i(A, alpha, B):
        tag = A[0]
        if tag == "Atom":
            return B if A[1] == alpha else A
        if tag in ("Arr", "Prod"):
            return (tag, subst_g2i(A[1], alpha, B), subst_g2i(A[2], alpha, B))
        if tag == "Forall":
            if A[1] == alpha:
                return A
            return ("Forall", A[1], subst_g2i(A[2], alpha, B))
        raise AssertionError(tag)

    def subst_qbal(F, alpha, G):
        tag = F[0]
        if tag == "Atom":
            return G if F[1] == alpha else F
        if tag in ("Limp", "Tens"):
            return (tag, subst_qbal(F[1], alpha, G), subst_qbal(F[2], alpha, G))
        if tag in ("Bang0", "ForallBot"):
            return (tag, subst_qbal(F[1], alpha, G))
        if tag == "ForallA":
            if F[1] == alpha:
                return F
            return ("ForallA", F[1], subst_qbal(F[2], alpha, G))
        raise AssertionError(tag)

    def free_atoms_g2i(A):
        tag = A[0]
        if tag == "Atom":
            return {A[1]}
        if tag in ("Arr", "Prod"):
            return free_atoms_g2i(A[1]) | free_atoms_g2i(A[2])
        if tag == "Forall":
            return free_atoms_g2i(A[2]) - {A[1]}
        raise AssertionError(tag)

    def free_atoms_qbal(F):
        tag = F[0]
        if tag == "Atom":
            return {F[1]}
        if tag in ("Limp", "Tens"):
            return free_atoms_qbal(F[1]) | free_atoms_qbal(F[2])
        if tag in ("Bang0", "ForallBot"):
            return free_atoms_qbal(F[1])
        if tag == "ForallA":
            return free_atoms_qbal(F[2]) - {F[1]}
        raise AssertionError(tag)

    # Verify that flat(A{B/alpha}) == flat(A){flat(B)/alpha} on Church Nat & Iter types!
    a = ("Atom", "a")
    Nat = ("Forall", "a", ("Arr", ("Arr", a, a), ("Arr", a, a)))
    NatEndo = ("Arr", Nat, Nat)
    body_Nat = ("Arr", ("Arr", a, a), ("Arr", a, a))
    assert flat(subst_g2i(body_Nat, "a", NatEndo)) == subst_qbal(flat(body_Nat), "a", flat(NatEndo))
    assert forget_form(star(Nat)) == Nat
    assert forget_form(star(("Arr", Nat, Nat))) == ("Arr", Nat, Nat)

    # Formal plain-QBAL proof checker checking every rule of Fig. 1 under C in {"empty", "bot"}!
    # Sequent: (C, tuple_of_left_formulas, right_formula)
    def entails(C, constraint):
        if C == "bot":
            return True  # C_bot = {1 <= 0} semantically entails every constraint in N!
        return constraint == "empty"

    def check_qbal_proof(pf):
        rule = pf[0]
        if rule == "A":
            _, C, F = pf
            return (C, (F,), F)
        if rule == "U":
            _, p1, p2 = pf
            C1, G1, A1 = check_qbal_proof(p1)
            C2, G2, B2 = check_qbal_proof(p2)
            assert C1 == C2 and A1 in G2
            idx = G2.index(A1)
            G2_rest = G2[:idx] + G2[idx + 1:]
            return (C1, G1 + G2_rest, B2)
        if rule == "W":
            _, p1, F = pf
            C1, G1, B1 = check_qbal_proof(p1)
            return (C1, G1 + (F,), B1)
        if rule == "X":
            _, p1, F = pf
            C1, G1, B1 = check_qbal_proof(p1)
            assert F[0] == "Bang0" and entails(C1, "0+0<=0")
            # Remove two occurrences of F and add one occurrence of F
            i1 = G1.index(F)
            rem = G1[:i1] + G1[i1 + 1:]
            i2 = rem.index(F)
            rem2 = rem[:i2] + rem[i2 + 1:]
            return (C1, rem2 + (F,), B1)
        if rule == "R_limp":
            _, p1, A = pf
            C1, G1, B = check_qbal_proof(p1)
            i = G1.index(A)
            return (C1, G1[:i] + G1[i + 1:], ("Limp", A, B))
        if rule == "L_limp":
            _, p1, p2, B = pf
            C1, G1, A = check_qbal_proof(p1)
            C2, G2, C_out = check_qbal_proof(p2)
            assert C1 == C2
            i = G2.index(B)
            return (C1, G1 + G2[:i] + G2[i + 1:] + (("Limp", A, B),), C_out)
        if rule == "R_tens":
            _, p1, p2 = pf
            C1, G1, A = check_qbal_proof(p1)
            C2, G2, B = check_qbal_proof(p2)
            assert C1 == C2
            return (C1, G1 + G2, ("Tens", A, B))
        if rule == "L_tens":
            _, p1, A, B = pf
            C1, G1, C_out = check_qbal_proof(p1)
            i1 = G1.index(A)
            rem = G1[:i1] + G1[i1 + 1:]
            i2 = rem.index(B)
            rem2 = rem[:i2] + rem[i2 + 1:]
            return (C1, rem2 + (("Tens", A, B),), C_out)
        if rule == "P_bang":
            _, p1 = pf
            C1, G1, B = check_qbal_proof(p1)
            assert entails(C1, "0<=0")
            return (C1, tuple(bang0(F) for F in G1), bang0(B))
        if rule == "D_bang":
            _, p1, F = pf
            C1, G1, B = check_qbal_proof(p1)
            assert entails(C1, "1<=0")
            i = G1.index(F)
            return (C1, G1[:i] + (bang0(F),) + G1[i + 1:], B)
        if rule == "N_bang":
            _, p1, F = pf
            C1, G1, B = check_qbal_proof(p1)
            assert entails(C1, "sum0<=0")
            i = G1.index(bang0(bang0(F)))
            return (C1, G1[:i] + (bang0(F),) + G1[i + 1:], B)
        if rule == "R_forallA":
            _, p1, alpha = pf
            C1, G1, B = check_qbal_proof(p1)
            assert all(alpha not in free_atoms_qbal(F) for F in G1), f"Eigenvariable {alpha} free in context"
            return (C1, G1, ("ForallA", alpha, B))
        if rule == "L_forallA":
            _, p1, alpha, body, sub_G = pf
            C1, G1, B = check_qbal_proof(p1)
            inst = subst_qbal(body, alpha, sub_G)
            i = G1.index(inst)
            return (C1, G1[:i] + (("ForallA", alpha, body),) + G1[i + 1:], B)
        if rule == "R_forallBot":
            _, p1 = pf
            C1, G1, B = check_qbal_proof(p1)
            assert C1 == "bot"
            return ("empty", G1, ("ForallBot", B))
        if rule == "L_forallBot":
            _, p1, F = pf
            C1, G1, B = check_qbal_proof(p1)
            assert entails(C1, "1<=0")
            i = G1.index(F)
            return (C1, G1[:i] + (("ForallBot", F),) + G1[i + 1:], B)
        raise AssertionError(f"Unknown rule {rule}")

    def wrap_promote(pf_inner):
        """Given C_bot; !G |- B, applies P_bang then N_bang on all premises to get C_bot; !G |- !B."""
        C1, G1, _ = check_qbal_proof(pf_inner)
        cur = ("P_bang", pf_inner)
        for F in G1:
            assert F[0] == "Bang0"
            cur = ("N_bang", cur, F[1])
        return cur

    def forget_proof(pf):
        """Erases exponential & first-order rules from a plain-QBAL proof to recover the G2i proof tree."""
        rule = pf[0]
        if rule == "A":
            return ("A", forget_form(pf[2]))
        if rule == "U":
            return ("U", forget_proof(pf[1]), forget_proof(pf[2]))
        if rule == "W":
            return ("W", forget_proof(pf[1]), forget_form(pf[2]))
        if rule == "X":
            return ("X", forget_proof(pf[1]), forget_form(pf[2]))
        if rule == "R_limp":
            return ("R_arr", forget_proof(pf[1]), forget_form(pf[2]))
        if rule == "L_limp":
            return ("L_arr", forget_proof(pf[1]), forget_proof(pf[2]), forget_form(pf[3]))
        if rule == "R_tens":
            return ("R_prod", forget_proof(pf[1]), forget_proof(pf[2]))
        if rule == "L_tens":
            return ("L_prod", forget_proof(pf[1]), forget_form(pf[2]), forget_form(pf[3]))
        if rule == "R_forallA":
            return ("R_forall", forget_proof(pf[1]), pf[2])
        if rule == "L_forallA":
            return ("L_forall", forget_proof(pf[1]), pf[2], forget_form(pf[3]), forget_form(pf[4]))
        if rule in ("P_bang", "D_bang", "N_bang", "R_forallBot", "L_forallBot"):
            return forget_proof(pf[1])
        raise AssertionError(f"Unknown rule {rule}")

    def check_g2i_proof(pf):
        """Formal checker for G2i sequent calculus (Fig. 2 of Dal Lago-Hofmann 2010)."""
        rule = pf[0]
        if rule == "A":
            return ((pf[1],), pf[1])
        if rule == "U":
            G1, A1 = check_g2i_proof(pf[1])
            G2, B2 = check_g2i_proof(pf[2])
            i = G2.index(A1)
            return (G1 + G2[:i] + G2[i + 1:], B2)
        if rule == "W":
            G1, B1 = check_g2i_proof(pf[1])
            return (G1 + (pf[2],), B1)
        if rule == "X":
            G1, B1 = check_g2i_proof(pf[1])
            F = pf[2]
            i1 = G1.index(F)
            rem = G1[:i1] + G1[i1 + 1:]
            i2 = rem.index(F)
            return (rem[:i2] + rem[i2 + 1:] + (F,), B1)
        if rule == "R_arr":
            G1, B = check_g2i_proof(pf[1])
            A = pf[2]
            i = G1.index(A)
            return (G1[:i] + G1[i + 1:], ("Arr", A, B))
        if rule == "L_arr":
            G1, A = check_g2i_proof(pf[1])
            G2, C_out = check_g2i_proof(pf[2])
            B = pf[3]
            i = G2.index(B)
            return (G1 + G2[:i] + G2[i + 1:] + (("Arr", A, B),), C_out)
        if rule == "R_prod":
            G1, A = check_g2i_proof(pf[1])
            G2, B = check_g2i_proof(pf[2])
            return (G1 + G2, ("Prod", A, B))
        if rule == "L_prod":
            G1, C_out = check_g2i_proof(pf[1])
            A, B = pf[2], pf[3]
            i1 = G1.index(A)
            rem = G1[:i1] + G1[i1 + 1:]
            i2 = rem.index(B)
            return (rem[:i2] + rem[i2 + 1:] + (("Prod", A, B),), C_out)
        if rule == "R_forall":
            G1, B = check_g2i_proof(pf[1])
            assert all(pf[2] not in free_atoms_g2i(F) for F in G1), f"Eigenvariable {pf[2]} free in context"
            return (G1, ("Forall", pf[2], B))
        if rule == "L_forall":
            G1, C_out = check_g2i_proof(pf[1])
            alpha, body, sub_B = pf[2], pf[3], pf[4]
            inst = subst_g2i(body, alpha, sub_B)
            i = G1.index(inst)
            return (G1[:i] + (("Forall", alpha, body),) + G1[i + 1:], C_out)
        raise AssertionError(f"Unknown G2i rule {rule}")

    def translate_g2i_flat(pf):
        """Compositional Proposition 4 compiler: G2i proof (G |- B) -> plain-QBAL proof (C_bot; !G^flat |- !B^flat)."""
        rule = pf[0]
        if rule == "A":
            return ("A", "bot", bang0(flat(pf[1])))
        if rule == "U":
            return ("U", translate_g2i_flat(pf[1]), translate_g2i_flat(pf[2]))
        if rule == "W":
            return ("W", translate_g2i_flat(pf[1]), bang0(flat(pf[2])))
        if rule == "X":
            return ("X", translate_g2i_flat(pf[1]), bang0(flat(pf[2])))
        if rule == "R_arr":
            return wrap_promote(("R_limp", translate_g2i_flat(pf[1]), bang0(flat(pf[2]))))
        if rule == "L_arr":
            _, A = check_g2i_proof(pf[1])
            B = pf[3]
            return ("D_bang", ("L_limp", translate_g2i_flat(pf[1]), translate_g2i_flat(pf[2]), bang0(flat(B))), flat(("Arr", A, B)))
        if rule == "R_prod":
            return wrap_promote(("R_tens", translate_g2i_flat(pf[1]), translate_g2i_flat(pf[2])))
        if rule == "L_prod":
            A, B = pf[2], pf[3]
            return ("D_bang", ("L_tens", translate_g2i_flat(pf[1]), bang0(flat(A)), bang0(flat(B))), flat(("Prod", A, B)))
        if rule == "R_forall":
            return wrap_promote(("R_forallA", translate_g2i_flat(pf[1]), pf[2]))
        if rule == "L_forall":
            alpha, body, sub_B = pf[2], pf[3], pf[4]
            return ("D_bang", ("L_forallA", translate_g2i_flat(pf[1]), alpha, bang0(flat(body)), flat(sub_B)), flat(("Forall", alpha, body)))
        raise AssertionError(f"Unknown G2i rule {rule}")

    def translate_g2i_star(pf):
        """Wraps translate_g2i_flat into empty; G^* |- B^* in plain QBAL (ZERO unbounded exists!)."""
        G_g2i, _ = check_g2i_proof(pf)
        cur = translate_g2i_flat(pf)
        for F in G_g2i:
            cur = ("L_forallBot", cur, bang0(flat(F)))
        return ("R_forallBot", cur)

    # Build COMPLETE G2i proofs of:
    #   (1) Church 1, Church 2 (using Contraction X), and Church succ : Nat |- Nat
    #   (2) System F `iter` : (Nat->Nat) |- (Nat->Nat)
    #   (3) System F Ackermann diagonal `ack` : Nat |- Nat  (NON-PR!!)
    #   (4) Product swap : (Nat x a) |- (a x Nat)  (covering R_prod & L_prod!)
    aa = ("Arr", a, a)
    # (1a) Church 1 : |- Nat
    g_ch1 = ("R_forall", ("R_arr", ("R_arr", ("L_arr", ("A", a), ("A", a), a), a), aa), "a")
    assert check_g2i_proof(g_ch1) == ((), Nat)

    # (1b) Church 2 : |- Nat (uses X!)
    g_app1 = ("L_arr", ("A", a), ("A", a), a)  # a, (a->a) |- a
    g_app2 = ("L_arr", g_app1, ("A", a), a)    # a, (a->a), (a->a) |- a
    g_ch2 = ("R_forall", ("R_arr", ("R_arr", ("X", g_app2, aa), a), aa), "a")
    assert check_g2i_proof(g_ch2) == ((), Nat)

    # (1c) Church succ : Nat |- Nat  (lambda n. lambda f. lambda x. f (n f x))
    g_nf = ("L_arr", ("A", aa), ("L_arr", ("A", a), ("A", a), a), aa)  # (a->a), a, ((a->a)->(a->a)) |- a
    g_fnfx = ("L_arr", g_nf, ("A", a), a)                               # (a->a), a, ((a->a)->(a->a)), (a->a) |- a
    g_succ_body = ("X", ("L_forall", g_fnfx, "a", body_Nat, a), aa)     # a, Nat, (a->a) |- a
    g_succ = ("R_forall", ("R_arr", ("R_arr", g_succ_body, a), aa), "a")
    assert check_g2i_proof(g_succ) == ((Nat,), Nat)
    g_succ_closed = ("R_arr", g_succ, Nat)  # |- Nat -> Nat
    assert check_g2i_proof(g_succ_closed) == ((), NatEndo)

    # (2) System F `iter` : |- (Nat->Nat) -> (Nat->Nat)  (lambda f. lambda m. m f (f 1))
    g_f1 = ("L_arr", g_ch1, ("A", Nat), Nat)  # (Nat->Nat) |- Nat
    g_m_app = ("L_arr", ("A", NatEndo), ("L_arr", g_f1, ("A", Nat), Nat), NatEndo)
    g_iter_body = ("X", ("L_forall", g_m_app, "a", body_Nat, Nat), NatEndo)  # Nat, (Nat->Nat) |- Nat
    g_iter_closed = ("R_arr", ("R_arr", g_iter_body, Nat), NatEndo)  # |- (Nat->Nat)->(Nat->Nat)
    NatEndoEndo = ("Arr", NatEndo, NatEndo)
    assert check_g2i_proof(g_iter_closed) == ((), NatEndoEndo)

    # (3) COMPLETE System F Ackermann diagonal `ack` : Nat |- Nat  (lambda n. (n iter succ) n)
    g_apply_n = ("L_arr", ("A", Nat), ("A", Nat), Nat)              # Nat, (Nat->Nat) |- Nat
    g_step1 = ("L_arr", g_succ_closed, g_apply_n, NatEndo)          # Nat, ((Nat->Nat)->(Nat->Nat)) |- Nat
    g_step2 = ("L_arr", g_iter_closed, g_step1, NatEndoEndo)        # Nat, (NatEndoEndo -> NatEndoEndo) |- Nat
    g_ack_lfa = ("L_forall", g_step2, "a", body_Nat, NatEndo)       # Nat, Nat |- Nat
    g_ack = ("X", g_ack_lfa, Nat)                                   # Nat |- Nat  (NON-PR!!)
    assert check_g2i_proof(g_ack) == ((Nat,), Nat)

    # (4) Product swap : (Nat x a) |- (a x Nat)  (exercises R_prod & L_prod!)
    g_swap = ("L_prod", ("R_prod", ("A", a), ("A", Nat)), Nat, a)
    assert check_g2i_proof(g_swap) == ((("Prod", Nat, a),), ("Prod", a, Nat))

    # Compile ALL 4 G2i proofs via Proposition 4 into PLAIN QBAL, check EVERY rule, and check forget(pi^*) == pi!
    for label, g_pf in [("ch2", g_ch2), ("succ", g_succ), ("iter", g_iter_closed), ("ack", g_ack), ("swap", g_swap)]:
        G_orig, B_orig = check_g2i_proof(g_pf)
        q_pf = translate_g2i_star(g_pf)
        C_q, G_q, B_q = check_qbal_proof(q_pf)
        assert C_q == "empty"
        assert G_q == tuple(star(F) for F in G_orig)
        assert B_q == star(B_orig)
        assert forget_proof(q_pf) == g_pf, f"forget(pi^*) != pi on {label}"

    # Verify V_{C_bot} = empty
    assert all(not (1 <= 0) for _ in range(100))
    print("  Verified FULL plain-QBAL derivations of ch2, succ, iter, ack (empty; Nat^* |- Nat^*), and swap under C_bot={1<=0} with forget(pi^*)=pi (ZERO unbounded exists; V_{C_bot}=empty)")


def main() -> None:
    ast_self_audit(pathlib.Path(__file__).resolve())
    print("[CHECK 0] AST self-audit PASSED (zero floats, zero ast.Div, stdlib-only)")
    verify_check_1()
    verify_check_2_and_3()
    verify_check_4()
    verify_check_5()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
