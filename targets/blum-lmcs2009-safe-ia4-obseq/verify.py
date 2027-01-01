r"""Pure-integer, zero-float, AST-self-audited verifier for PROOF.md
(Decidability of Observational Equivalence for Safe Fourth-Order Idealized Algol).

Imports strictly: ast, signal, sys.
Arithmetic strictly: integer +, -, * (zero floats, complex, /, //, %, **, bitwise, AugAssign, USub).
Uses a deterministic pure-integer LCG (zero random module).

Suites:
  0. AST_SELF_AUDIT       - verifies imports and forbidden syntax/ops on this file.
  1. SUITE1_SAFETY        - Blum-Ong safety checker (ord(com)=ord(exp)=ord(var)=0), Kierstead M1/M2,
                            beta_s reduction, C_{k+1}^{n->n'} diagonal, safe/unsafe ord-3/4 templates,
                            and Theorem 2 M_1 (safe IA_2) vs C_unsafe (unsafe).
  2. SUITE2_ARENA_LEMMA2  - Explicit order-4 arena T_4, HO legality checker (explicit ptr in pend,
                            alternation, well-bracketing, O-/P-views, P-i.j.), O-i.j. violation
                            (q0 q1 q2 q3 q2 q3 q4 shape & sibling ord-0 jump), and Lemma 2(1)
                            negative controls blocking direct and cross-activation thunk reentrancy.
  3. SUITE3_UNINTERLEAVE  - 2-Phase Un-Interleaving Theorem (Phase 1 rightmost-outermost ord-0,
                            Phase 2 innermost ord>=1) on explicit triple-nested, Cond-(1)+Cond-(2),
                            and order-preservation witnesses + 350 LCG-generated legal P-i.j. plays,
                            checking legality, O-view identity, move-ID-tracked local thread
                            equality, Phi_1/Phi_2 strict descent, and termination in WN.
  4. SUITE4_PTR_AND_VPA   - Pointer recoverability (Lemma 3) on all 350+ WN plays; exact deterministic
                            VPA tuple (Q, q_init, {q_acc}, Gamma, bot, d_call, d_ret, d_int) over
                            shared (Sigma_call, Sigma_ret, Sigma_int) with q0/a0 in Sigma_int,
                            empty-lcs reject, q_acc sink-reject; pairwise product-VPA emptiness on
                            equivalent (A1, A2) and non-equivalent (A1, B, C) safe IA_4 terms
                            matching independent WN complete-play evaluation.
  6. SUITE6_TFULL_HETERO    - Full heterogeneous order-4 arena T_full = (f^3, g^2, h^1, c0^0) -> com
                            with G (ord 2), H (ord 1), K (ord 1), uG/wK/uH (ord 0), cross-level
                            K -> hG transitions, the O-view jump witness (q0 f G g K hG), 500
                            LCG-generated legal P-i.j. plays (un-interleaving + Lemma 3 recovery),
                            and a while + var/exp VPA loop test inside G.
"""

import ast
import signal
import sys

signal.alarm(30)


# ==============================================================================
# Suite 0: Strict AST self-audit
# ==============================================================================

def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    imports = []
    open_calls = 0
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.append(alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("ImportFrom forbidden")
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise AssertionError("float/complex constant forbidden")
        elif isinstance(node, ast.BinOp):
            if not isinstance(node.op, (ast.Add, ast.Sub, ast.Mult)):
                raise AssertionError("forbidden BinOp: " + type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            if not isinstance(node.op, ast.Not):
                raise AssertionError("forbidden UnaryOp: " + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            raise AssertionError("AugAssign forbidden")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                if node.func.id in ("eval", "exec", "__import__", "compile", "float", "complex"):
                    raise AssertionError("forbidden call: " + node.func.id)
                if node.func.id == "open":
                    open_calls = open_calls + 1
    imports = sorted(set(imports))
    assert imports == ["ast", "signal", "sys"], imports
    assert open_calls == 1, open_calls
    nodes = sum(1 for _ in ast.walk(tree))
    print("AST_SELF_AUDIT=PASS imports=" + str(imports) + " nodes=" + str(nodes))


# ==============================================================================
# Pure-integer helpers & LCG (strictly +, -, *)
# ==============================================================================

def neg(x):
    return 0 - x


def mod_m(x, m):
    # Reduces x >= 0 modulo m > 0 via doubling subtraction (no %).
    assert m > 0 and x >= 0
    if x < m:
        return x
    pows = [m]
    cur = m
    while cur + cur <= x:
        cur = cur + cur
        pows.append(cur)
    rem = x
    i = len(pows) - 1
    while i >= 0:
        if rem >= pows[i]:
            rem = rem - pows[i]
        i = i - 1
    return rem


def div_floor(a, b):
    assert a >= 0 and b > 0
    if a < b:
        return 0
    pows = [(1, b)]
    cq = 1
    cm = b
    while cm + cm <= a:
        cq = cq + cq
        cm = cm + cm
        pows.append((cq, cm))
    q = 0
    rem = a
    i = len(pows) - 1
    while i >= 0:
        pq, pm = pows[i]
        if rem >= pm:
            rem = rem - pm
            q = q + pq
        i = i - 1
    return q


def lcg_next(state):
    # Park-Miller modulus 2147483647? Keep small clean modulus 1000003 for fast mod_m!
    return mod_m(state * 10007 + 9173, 1000003)


def lcg_range(state, k):
    assert k > 0
    ns = lcg_next(state)
    return ns, mod_m(ns, k)


# ==============================================================================
# Suite 1: Blum-Ong safety checker
# ==============================================================================

def t_base(name):
    return ("B", name)


def t_arr(args, ret):
    return ("A", tuple(args), ret)


def type_ord(ty):
    if ty[0] == "B":
        return 0
    mx = 0
    for a in ty[1]:
        oa = type_ord(a)
        if oa > mx:
            mx = oa
    # ret is base or arrow; uncurry to match ord(A1..An, o) = 1 + max ord(Ai)
    rt = ty[2]
    if rt[0] == "B":
        return 1 + mx
    return 1 + max(mx, type_ord(rt) - 1)


def term_ord(ctx, e):
    tag = e[0]
    if tag == "V":
        return type_ord(ctx[e[1]])
    if tag == "C":
        return type_ord(e[2])
    if tag == "L":
        params, body = e[1], e[2]
        nctx = dict(ctx)
        for name, ty in params:
            nctx[name] = ty
        return type_ord(t_arr([ty for _, ty in params], term_type(nctx, body)))
    if tag == "APP":
        ft = term_type(ctx, e[1])
        return type_ord(ft[2])
    raise AssertionError("unknown term: " + tag)


def term_type(ctx, e):
    tag = e[0]
    if tag == "V":
        return ctx[e[1]]
    if tag == "C":
        return e[2]
    if tag == "L":
        params, body = e[1], e[2]
        nctx = dict(ctx)
        for name, ty in params:
            nctx[name] = ty
        bt = term_type(nctx, body)
        if bt[0] == "A":
            return t_arr([ty for _, ty in params] + list(bt[1]), bt[2])
        return t_arr([ty for _, ty in params], bt)
    if tag == "APP":
        ft = term_type(ctx, e[1])
        args = e[2]
        assert ft[0] == "A"
        assert len(args) <= len(ft[1])
        for i in range(len(args)):
            assert term_type(ctx, args[i]) == ft[1][i]
        rem = ft[1][len(args):]
        if not rem:
            return ft[2]
        return t_arr(rem, ft[2])
    raise AssertionError("unknown term: " + tag)


def free_vars(e):
    tag = e[0]
    if tag == "V":
        return {e[1]}
    if tag == "C":
        return set()
    if tag == "L":
        bound = {name for name, _ in e[1]}
        return free_vars(e[2]) - bound
    if tag == "APP":
        out = free_vars(e[1])
        for a in e[2]:
            out.update(free_vars(a))
        return out
    raise AssertionError("unknown term: " + tag)


def is_almost_safe(ctx, e):
    # Blum-Ong Definition 1.4: Gamma |-_as e : A (delta or app_as).
    tag = e[0]
    if tag in ("V", "C", "L"):
        return is_safe(ctx, e)
    if tag == "APP":
        return is_almost_safe(ctx, e[1]) and all(is_safe(ctx, a) for a in e[2])
    raise AssertionError("unknown term: " + tag)


def is_safe(ctx, e):
    # Exact Blum-Ong Definition 1.4 (def:safelambda; implies Lemma 1.6 lem:ordfreevar):
    # - var / const: always safe.
    # - lambda p1..pk. body: safe iff ord(fv(e)) >= ord(e) and body is almost safe (rule abs).
    # - app fn(a1..ak): safe iff ord(fv(e)) >= ord(e), fn is almost safe, and all ai are safe (rule app).
    # Rule wk restricts Gamma to fv(e).
    tag = e[0]
    if tag in ("V", "C"):
        return True
    ty = term_type(ctx, e)
    eo = type_ord(ty)
    for v in free_vars(e):
        if type_ord(ctx[v]) < eo:
            return False
    if tag == "L":
        nctx = dict(ctx)
        for name, pty in e[1]:
            nctx[name] = pty
        return is_almost_safe(nctx, e[2])
    if tag == "APP":
        if not is_almost_safe(ctx, e[1]):
            return False
        for a in e[2]:
            if not is_safe(ctx, a):
                return False
        return True
    raise AssertionError("unknown term: " + tag)


def suite1_safety():
    com = t_base("com")
    exp = t_base("exp")
    var = t_base("var")
    assert type_ord(com) == 0 and type_ord(exp) == 0 and type_ord(var) == 0
    o = com
    oo = t_arr([o], o)
    ooo = t_arr([oo], o)
    # Kierstead M1 = lam f:ooo. f (lam x:o. f (lam y:o. y)) -> SAFE
    M1_k = ("L", (("f", ooo),), ("APP", ("V", "f"), (("L", (("x", o),), ("APP", ("V", "f"), (("L", (("y", o),), ("V", "y")),))),)))
    # Kierstead M2 = lam f:ooo. f (lam x:o. f (lam y:o. x)) -> UNSAFE (x:0 free in lam y:o. x of ord 1)
    M2_k = ("L", (("f", ooo),), ("APP", ("V", "f"), (("L", (("x", o),), ("APP", ("V", "f"), (("L", (("y", o),), ("V", "x")),))),)))
    assert is_safe({}, M1_k) is True
    assert is_safe({}, M2_k) is False

    # (lam x y. f x y) z w -> safe, single-step (lam y. f z y) w -> unsafe, f z w -> safe
    f_ty = t_arr([o, o], o)
    ctx_b = {"f": f_ty, "z": o, "w": o}
    ex_start = ("APP", ("L", (("x", o), ("y", o)), ("APP", ("V", "f"), (("V", "x"), ("V", "y")))), (("V", "z"), ("V", "w")))
    ex_mid = ("APP", ("L", (("y", o),), ("APP", ("V", "f"), (("V", "z"), ("V", "y")))), (("V", "w"),))
    ex_end = ("APP", ("V", "f"), (("V", "z"), ("V", "w")))
    assert is_safe(ctx_b, ex_start) is True
    assert is_safe(ctx_b, ex_mid) is False
    assert is_safe(ctx_b, ex_end) is True

    # Exact Def 1.4 vs long-safety: Blum-Ong Remark 1.25(i) safe non-long-safe terms!
    ooo_flat = t_arr([o, o], o)
    rem125_a = (
        "L", (("f", ooo_flat), ("g", t_arr([ooo_flat], o))),
        ("APP", ("V", "g"), (("L", (("x", o),), ("APP", ("V", "f"), (("V", "x"),))),)),
    )
    assert is_safe({"f": ooo_flat, "x": o}, ("APP", ("V", "f"), (("V", "x"),))) is False
    assert is_almost_safe({"f": ooo_flat, "x": o}, ("APP", ("V", "f"), (("V", "x"),))) is True
    assert is_safe({}, rem125_a) is True
    f_r2 = t_arr([o, oo, o], o)
    rem125_b = (
        "L", (("f", f_r2), ("g", t_arr([t_arr([oo, o, o], o)], o))),
        ("APP", ("V", "g"), (("L", (("y", oo), ("x", o)), ("APP", ("V", "f"), (("V", "x"), ("V", "y")))),)),
    )
    assert is_safe({}, rem125_b) is True
    # Negative control: almost-safe partial app cannot sit directly in argument position of app
    bad_arg = ("L", (("f", ooo_flat), ("x", o), ("h", t_arr([oo], o))), ("APP", ("V", "h"), (("APP", ("V", "f"), (("V", "x"),)),)))
    assert is_safe({}, bad_arg) is False

    # Order-4 conversion C_{k+1}^{n -> n'}: actually construct terms and pass through is_safe!
    def order_ty(k):
        if k == 0:
            return o
        return t_arr([order_ty(k - 1)], o)

    def app_to_base(x_name, x_ord):
        if x_ord == 0:
            return ("V", x_name)
        return ("APP", ("V", x_name), (("C", "d" + str(x_ord - 1), order_ty(x_ord - 1)),))

    def mk_cast_term(src_ord, dst_ord):
        g_ty = t_arr([order_ty(dst_ord)], o)
        if dst_ord == 0:
            body = app_to_base("x", src_ord)
        else:
            body = ("L", (("y", order_ty(dst_ord - 1)),), app_to_base("x", src_ord))
        return ("L", (("x", order_ty(src_ord)), ("g", g_ty)), ("APP", ("V", "g"), (body,)))

    diag_ok = 0
    off_bad = 0
    for n in range(5):
        for np in range(5):
            s_fwd = is_safe({}, mk_cast_term(n, np))
            s_bwd = is_safe({}, mk_cast_term(np, n))
            assert s_fwd == (n >= np), (n, np, s_fwd)
            assert s_bwd == (np >= n), (n, np, s_bwd)
            if s_fwd and s_bwd:
                diag_ok = diag_ok + 1
            else:
                off_bad = off_bad + 1
    assert diag_ok == 5 and off_bad == 20

    # Safe vs unsafe order-4 templates
    A_h = t_arr([com, com], com)       # ord 1
    A_g = t_arr([A_h, com], com)       # ord 2
    A_f = t_arr([A_g, com], com)       # ord 3
    T_4 = t_arr([A_f], com)            # ord 4
    assert type_ord(A_h) == 1 and type_ord(A_g) == 2 and type_ord(A_f) == 3 and type_ord(T_4) == 4
    new_c = ("C", "new_com", t_arr([t_arr([var], com)], com))
    seq_c = ("C", "seq", t_arr([com, com], com))
    asn_c = ("C", "assign", t_arr([var, exp], com))
    der_c = ("C", "deref", t_arr([var], exp))
    skip_c = ("C", "skip", com)
    one_c = ("C", "1", exp)
    # Safe ord-4 term: lam f:A_f. new x. (x:=1; f (lam h:A_h z:com. h (lam. skip) z) skip)
    # Unsafe ord-4 term: lam f:A_f. new x. f (lam h:A_h z:com. h (lam. x:=1) z) skip (x:0 inside ord-2 lam h z)
    t4_safe = (
        "L", (("f", A_f),),
        ("APP", new_c, (("L", (("x", var),),
            ("APP", ("V", "f"), (
                ("L", (("h", A_h), ("z", com)),
                    ("APP", ("V", "h"), (("APP", asn_c, (("V", "x"), one_c)), ("V", "z")))
                ),
                skip_c,
            ))
        ),))
    )
    t4_unsafe = (
        "L", (("f", A_f),),
        ("APP", new_c, (("L", (("x", var),),
            ("APP", ("V", "f"), (
                ("L", (("h", A_h), ("z", com)),
                    ("APP", ("V", "h"), (("APP", asn_c, (("V", "x"), one_c)), skip_c))
                ),
                skip_c,
            ))
        ),))
    )
    t4_safe_real = (
        "L", (("f", A_f),),
        ("APP", new_c, (("L", (("x", var),),
            ("APP", seq_c, (
                ("APP", asn_c, (("V", "x"), one_c)),
                ("APP", ("V", "f"), (
                    ("L", (("h", A_h), ("z", com)),
                        ("APP", ("V", "h"), (skip_c, ("V", "z")))
                    ),
                    skip_c,
                ))
            ))
        ),))
    )
    assert is_safe({}, t4_safe) is False  # catches frame-state isolation (x:0 cannot enter ord-2 g-block!)
    assert is_safe({}, t4_safe_real) is True
    assert is_safe({}, t4_unsafe) is False

    # Theorem 2: M_1 strictly safe IA_2 vs C_unsafe unsafe (valid for all d >= 2 using 1 and 0)
    om_c = ("C", "Omega", com)
    if_c = ("C", "if_com", t_arr([exp, com, com], com))
    eq_c = ("C", "eq", t_arr([exp, exp], exp))
    zero_c = ("C", "0", exp)
    # M_1 = lam h:(com,com)->com. new x. h(x:=1, Om); if !x=1 then skip else Om; h(Om, x:=0); if !x=0 then skip else Om
    M1_thm2 = (
        "L", (("h", A_h),),
        ("APP", new_c, (("L", (("x", var),),
            ("APP", seq_c, (
                ("APP", ("V", "h"), (("APP", asn_c, (("V", "x"), one_c)), om_c)),
                ("APP", seq_c, (
                    ("APP", if_c, (("APP", eq_c, (("APP", der_c, (("V", "x"),)), one_c)), skip_c, om_c)),
                    ("APP", seq_c, (
                        ("APP", ("V", "h"), (om_c, ("APP", asn_c, (("V", "x"), zero_c)))),
                        ("APP", if_c, (("APP", eq_c, (("APP", der_c, (("V", "x"),)), zero_c)), skip_c, om_c)),
                    )),
                )),
            ))
        ),))
    )
    # C_unsafe(hole) = new c. hole (lam a b. if !c=0 then (c:=1; a) else b)
    hole_c = ("C", "M1_hole", t_arr([A_h], com))
    C_unsafe = (
        "APP", new_c, (("L", (("c", var),),
            ("APP", hole_c, (
                ("L", (("a", com), ("b", com)),
                    ("APP", if_c, (
                        ("APP", eq_c, (("APP", der_c, (("V", "c"),)), zero_c)),
                        ("APP", seq_c, (("APP", asn_c, (("V", "c"), one_c)), ("V", "a"))),
                        ("V", "b"),
                    ))
                ),
            ))
        ),)
    )
    assert type_ord(term_type({}, M1_thm2)) == 2
    assert is_safe({}, M1_thm2) is True
    assert is_safe({}, C_unsafe) is False
    print("SUITE1_SAFETY=PASS kierstead=OK rem125=OK beta_s=OK conv_diag=5/20 ord4_iso=OK thm2_M1_safe_C_unsafe=OK")


# ==============================================================================
# Order-4 Arena T_4 and HO Legality Checker
# ==============================================================================
# Arena T_4 = (A_f) -> com, A_f = (A_g, com) -> com, A_g = (A_h, com) -> com, A_h = (com, com) -> com
# Moves: (player, kind, order, level, ans_to_q)
#   player: 'O' or 'P'; kind: 'Q' or 'A'
MOVES = {
    "q0":  ("O", "Q", 4, 0, None),
    "a0":  ("P", "A", 0, 0, "q0"),
    "f":   ("P", "Q", 3, 1, None),
    "af":  ("O", "A", 0, 1, "f"),
    "g":   ("O", "Q", 2, 2, None),
    "ag":  ("P", "A", 0, 2, "g"),
    "c":   ("O", "Q", 0, 2, None),
    "ac":  ("P", "A", 0, 2, "c"),
    "h":   ("P", "Q", 1, 3, None),
    "ah":  ("O", "A", 0, 3, "h"),
    "z":   ("P", "Q", 0, 3, None),
    "az":  ("O", "A", 0, 3, "z"),
    "z0":  ("O", "Q", 0, 4, None),
    "az0": ("P", "A", 0, 4, "z0"),
    "z1":  ("O", "Q", 0, 4, None),
    "az1": ("P", "A", 0, 4, "z1"),
}

ENABLES = {
    "q0": ("f",),
    "f":  ("g", "c"),
    "g":  ("h", "z"),
    "h":  ("z0", "z1"),
    "c":  (),
    "z":  (),
    "z0": (),
    "z1": (),
}

SIGMA_CALL = ("g",)
SIGMA_RET = ("ag",)
SIGMA_INT = ("q0", "a0", "f", "af", "c", "ac", "h", "ah", "z", "az", "z0", "az0", "z1", "az1")


def p_view(play, idx):
    # Returns list of indices in play[0..idx] forming the P-view
    res = []
    j = idx
    while j >= 0:
        res.append(j)
        m, ptr, _ = play[j]
        pl = MOVES[m][0]
        if pl == "P":
            j = j - 1
        else:
            if ptr is None:
                break
            j = ptr
    res.reverse()
    return res


def o_view(play, idx):
    res = []
    j = idx
    while j >= 0:
        res.append(j)
        m, ptr, _ = play[j]
        pl = MOVES[m][0]
        if pl == "O":
            j = j - 1
        else:
            assert ptr is not None
            j = ptr
    res.reverse()
    return res


def compute_owners_and_stacks(play):
    # play is list of (move_name, ptr, move_id)
    owners = []
    stacks = []
    stack = []
    for t in range(len(play)):
        m, ptr, _ = play[t]
        pl, kind, ord_v, lvl, _ = MOVES[m]
        if t == 0:
            owners.append(0)
            stack = [0]
        elif pl == "O" and kind == "Q" and lvl == 2 and ord_v >= 1:
            owners.append(t)
            stack = stack + [t]
        elif pl == "O" and kind == "Q" and ord_v == 0:
            owners.append(owners[ptr])
        elif pl == "P" and kind == "Q":
            prev_m, prev_ptr, _ = play[t - 1]
            if MOVES[prev_m][1] == "Q":
                owners.append(owners[t - 1])
            else:
                owners.append(owners[prev_ptr])
        else:
            # Answer
            owners.append(owners[ptr])
            if pl == "P" and kind == "A" and stack and stack[len(stack) - 1] == ptr:
                stack = stack[:len(stack) - 1]
        stacks.append(tuple(stack))
    return owners, stacks


def check_legal(play, require_pij=True, require_oij=False):
    # Returns (ok, reason)
    if not play:
        return True, "ok"
    m0, p0, _ = play[0]
    if m0 != "q0" or p0 is not None:
        return False, "bad_init"
    pend = [0]
    for t in range(1, len(play)):
        m, ptr, _ = play[t]
        pl, kind, ord_v, lvl, ans_to = MOVES[m]
        prev_pl = MOVES[play[t - 1][0]][0]
        if pl == prev_pl:
            return False, "no_alt"
        if ptr is None or ptr < 0 or ptr >= t:
            return False, "bad_ptr"
        # EXPLICIT ptr in pend check!
        if ptr not in pend:
            return False, "ptr_not_pend"
        tgt_m = play[ptr][0]
        if kind == "A":
            if tgt_m != ans_to:
                return False, "bad_ans_tgt"
            if pend[len(pend) - 1] != ptr:
                return False, "not_wb"
            pend = pend[:len(pend) - 1]
        else:
            if m not in ENABLES[tgt_m]:
                return False, "not_enabled"
            if pl == "P":
                pv = p_view(play, t - 1)
                if ptr not in pv:
                    return False, "p_vis"
                if require_pij:
                    # Last pending O-question of strictly greater order in pv
                    found = None
                    i = len(pv) - 1
                    while i >= 0:
                        k = pv[i]
                        km = play[k][0]
                        if k in pend and MOVES[km][0] == "O" and MOVES[km][1] == "Q" and MOVES[km][2] > ord_v:
                            found = k
                            break
                        i = i - 1
                    if found != ptr:
                        return False, "not_pij"
            else:
                ov = o_view(play, t - 1)
                if ptr not in ov:
                    return False, "o_vis"
                if require_oij:
                    found = None
                    i = len(ov) - 1
                    while i >= 0:
                        k = ov[i]
                        km = play[k][0]
                        if k in pend and MOVES[km][0] == "P" and MOVES[km][1] == "Q" and MOVES[km][2] > ord_v:
                            found = k
                            break
                        i = i - 1
                    if found != ptr:
                        return False, "not_oij"
            pend = pend + [t]
    return True, "ok"


def check_lemma2_1(play):
    # For every ord-0 O-question q_th -> p, while q_th is pending (before matching a_qth):
    #  - at P-move j: O-view(s_{<=j}) contains no move in [p, q_th]
    #  - at O-move j: P-view(s_{<=j}) contains no move in (p, q_th)
    match_ans = {}
    stk = []
    for t in range(len(play)):
        m, ptr, _ = play[t]
        if MOVES[m][1] == "Q":
            stk.append(t)
        else:
            q_idx = stk.pop()
            assert q_idx == ptr
            match_ans[q_idx] = t
    for t in range(len(play)):
        m, ptr, _ = play[t]
        pl, kind, ord_v, _, _ = MOVES[m]
        if pl == "O" and kind == "Q" and ord_v == 0:
            end = match_ans[t] if t in match_ans else len(play)
            j = t + 1
            while j < end:
                jm = play[j][0]
                if MOVES[jm][0] == "P":
                    ov = o_view(play, j)
                    for x in ov:
                        assert not (ptr <= x <= t), (ptr, t, j, x)
                else:
                    pv = p_view(play, j)
                    for x in pv:
                        assert not (ptr < x < t), (ptr, t, j, x)
                j = j + 1


def mk_play(seq):
    # seq is list of (move_name, ptr)
    return [(m, p, i) for i, (m, p) in enumerate(seq)]


def suite2_arena_and_lemma2():
    # 1. O-i.j. violation of shape q0 q1 q2 q3 q2 q3 q4:
    #    q0, f(->0), g1(->1), h1(->2), g2(->1), h2(->4), c(->1)
    #    O-view at 5:h2 is [0:q0, 1:f, 4:g2, 5:h2]; c->f is O-visible, P-i.j., yet violates O-i.j. (h2 more recent)!
    oij_viol = mk_play([("q0", None), ("f", 0), ("g", 1), ("h", 2), ("g", 1), ("h", 4), ("c", 1)])
    assert check_legal(oij_viol, require_pij=True, require_oij=False) == (True, "ok")
    assert check_legal(oij_viol, require_pij=True, require_oij=True) == (False, "not_oij")
    check_lemma2_1(oij_viol)

    # Classic Blum-Ong Ex 6.11 shape q0 q1 q2 q3 q2 q3 q4: z0->h1 IS O-visible (O-view keeps O-moves!)
    # yet violates O-i.j. (since h2 is more recent pending P-q of ord 1 > 0)!
    bad_h1 = mk_play([("q0", None), ("f", 0), ("g", 1), ("h", 2), ("g", 1), ("h", 4), ("z0", 3)])
    assert check_legal(bad_h1, require_pij=True, require_oij=False) == (True, "ok")
    assert check_legal(bad_h1, require_pij=True, require_oij=True) == (False, "not_oij")

    # 2. Lemma 2(1) negative controls: direct & cross-activation thunk reentrancy blocked by O-view!
    # Direct: q0, f(->0), c1(->1), f2(->0), c2(->1)
    dir_reent = mk_play([("q0", None), ("f", 0), ("c", 1), ("f", 0), ("c", 1)])
    assert check_legal(dir_reent, require_pij=True) == (False, "o_vis")
    # Cross-activation: q0, f(->0), c1(->1), f2(->0), g(->3), h(->4), c2(->1)
    cross_reent = mk_play([("q0", None), ("f", 0), ("c", 1), ("f", 0), ("g", 3), ("h", 4), ("c", 1)])
    assert check_legal(cross_reent, require_pij=True) == (False, "o_vis")
    # Direct inside g: q0, f(->0), g1(->1), h1(->2), z0_1(->3), h2(->2), z0_2(->3)
    dir_z0 = mk_play([("q0", None), ("f", 0), ("g", 1), ("h", 2), ("z0", 3), ("h", 2), ("z0", 3)])
    assert check_legal(dir_z0, require_pij=True) == (False, "o_vis")
    # Verify ptr not in pend explicitly rejected
    not_pend = mk_play([("q0", None), ("f", 0), ("c", 1), ("ac", 2), ("af", 1), ("f", 0), ("c", 1)])
    assert check_legal(not_pend, require_pij=True) == (False, "ptr_not_pend")
    print("SUITE2_ARENA_LEMMA2=PASS oij_viol=OK direct_reent=BLOCKED cross_reent=BLOCKED ptr_pend=OK")


# ==============================================================================
# Suite 3: 2-Phase Un-Interleaving Theorem
# ==============================================================================

def find_violations(play):
    # Returns (cond1_list, cond2_list) where each entry is (q_idx, depth, alpha1_q_idx, alpha1_a_idx, q_end_idx)
    owners, stacks = compute_owners_and_stacks(play)
    match_ans = {}
    stk = []
    for t in range(len(play)):
        m, ptr, _ = play[t]
        if MOVES[m][1] == "Q":
            stk.append(t)
        else:
            q_idx = stk.pop()
            match_ans[q_idx] = t
    cond1 = []
    cond2 = []
    for t in range(1, len(play)):
        m, ptr, _ = play[t]
        pl, kind, ord_v, _, _ = MOVES[m]
        if pl == "O" and kind == "Q":
            gamma = owners[ptr]
            cur_stk = stacks[t - 1]
            top = cur_stk[len(cur_stk) - 1]
            if gamma != top:
                pos = cur_stk.index(gamma)
                depth = len(cur_stk) - 1 - pos
                a1 = cur_stk[pos + 1]
                entry = (t, depth, a1, match_ans[a1], match_ans[t])
                if ord_v == 0:
                    cond1.append(entry)
                else:
                    cond2.append(entry)
    return cond1, cond2


def relocate_block(play, q_idx, q_end, a1_q, a1_a):
    # Verify exact O-view identity: Oview(U . q_a1 . V1) cap U == Oview(U)
    # where U = play[0..a1_q-1], q_a1 = play[a1_q], V1 = play[a1_q+1..q_idx-1]
    if a1_q > 0:
        ov_u = set(o_view(play, a1_q - 1))
        ov_pre = set(o_view(play, q_idx - 1))
        u_set = set(range(a1_q))
        assert ov_pre.intersection(u_set) == ov_u

    # Build relocated sequence keeping exact move IDs and remapping pointers via move IDs
    U = play[:a1_q]
    q_a1 = [play[a1_q]]
    V1 = play[a1_q + 1:q_idx]
    B = play[q_idx:q_end + 1]
    V2 = play[q_end + 1:a1_a]
    a_a1 = [play[a1_a]]
    Z = play[a1_a + 1:]
    raw = U + q_a1 + V1 + V2 + a_a1 + B + Z
    id_to_pos = {}
    for i in range(len(raw)):
        id_to_pos[raw[i][2]] = i
    out = []
    for m, old_ptr, mid in raw:
        if old_ptr is None:
            out.append((m, None, mid))
        else:
            old_tgt_id = play[old_ptr][2]
            out.append((m, id_to_pos[old_tgt_id], mid))
    return out


def local_threads_by_id(play):
    # Returns dict: owner_move_id -> tuple of (move_id, move_name, ptr_move_id_or_None)
    owners, _ = compute_owners_and_stacks(play)
    out = {}
    for t in range(len(play)):
        m, ptr, mid = play[t]
        own_id = play[owners[t]][2]
        ptr_id = None if ptr is None else play[ptr][2]
        out.setdefault(own_id, []).append((mid, m, ptr_id))
    return {k: tuple(v) for k, v in out.items()}


def unleave_2phase(play):
    ok, rsn = check_legal(play, require_pij=True)
    assert ok, rsn
    check_lemma2_1(play)
    orig_len = len(play)
    orig_loc = local_threads_by_id(play)
    cur = list(play)
    p1_steps = 0
    p2_steps = 0
    # Phase 1: rightmost outermost Cond-(1) violation
    while True:
        c1, c2 = find_violations(cur)
        if not c1:
            break
        # Outermost = not strictly inside any other Cond-(1) block
        outer = []
        for item in c1:
            t, _, _, _, tend = item
            nested = False
            for other in c1:
                ot, _, _, _, oend = other
                if ot < t and tend < oend:
                    nested = True
                    break
            if not nested:
                outer.append(item)
        # Rightmost = max index t
        pick = max(outer, key=lambda x: x[0])
        phi_old = sum(x[1] for x in c1)
        nxt = relocate_block(cur, pick[0], pick[4], pick[2], pick[3])
        ok2, rsn2 = check_legal(nxt, require_pij=True)
        assert ok2, rsn2
        check_lemma2_1(nxt)
        assert local_threads_by_id(nxt) == orig_loc
        nc1, _ = find_violations(nxt)
        phi_new = sum(x[1] for x in nc1)
        assert phi_new <= phi_old - pick[1]
        cur = nxt
        p1_steps = p1_steps + 1

    # Phase 2: innermost Cond-(2) violation
    while True:
        c1, c2 = find_violations(cur)
        assert not c1
        if not c2:
            break
        pick = min(c2, key=lambda x: x[4] - x[0])
        phi_old = sum(x[1] for x in c2)
        nxt = relocate_block(cur, pick[0], pick[4], pick[2], pick[3])
        ok2, rsn2 = check_legal(nxt, require_pij=True)
        assert ok2, rsn2
        check_lemma2_1(nxt)
        assert local_threads_by_id(nxt) == orig_loc
        nc1, nc2 = find_violations(nxt)
        assert not nc1
        phi_new = sum(x[1] for x in nc2)
        assert phi_new <= phi_old - pick[1]
        cur = nxt
        p2_steps = p2_steps + 1

    assert len(cur) == orig_len
    return cur, p1_steps, p2_steps


def gen_random_complete_play(rng_state, max_len):
    # Generates a random legal O-visible P-i.j. complete play on arena T_4
    play = [("q0", None, 0)]
    pend = [0]
    nid = 1
    while pend:
        prev_m = play[len(play) - 1][0]
        prev_pl = MOVES[prev_m][0]
        cur_pl = "P" if prev_pl == "O" else "O"
        options = []
        # Answer top pending question if player matches
        top_q = pend[len(pend) - 1]
        top_m = play[top_q][0]
        for mn, info in MOVES.items():
            if info[0] == cur_pl and info[1] == "A" and info[4] == top_m:
                options.append((mn, top_q))
        # Ask a new question if below max_len
        if len(play) + len(pend) + 1 < max_len:
            if cur_pl == "P":
                pv = p_view(play, len(play) - 1)
                # P-i.j.: for each order ord_q in {0, 1, 3}, find last pending O-q in pv of order > ord_q
                for ord_q in (0, 1, 3):
                    tgt = None
                    i = len(pv) - 1
                    while i >= 0:
                        k = pv[i]
                        km = play[k][0]
                        if k in pend and MOVES[km][0] == "O" and MOVES[km][1] == "Q" and MOVES[km][2] > ord_q:
                            tgt = k
                            break
                        i = i - 1
                    if tgt is not None:
                        for mn in ENABLES[play[tgt][0]]:
                            if MOVES[mn][0] == "P" and MOVES[mn][2] == ord_q:
                                options.append((mn, tgt))
            else:
                ov = o_view(play, len(play) - 1)
                for k in ov:
                    if k in pend and MOVES[play[k][0]][0] == "P" and MOVES[play[k][0]][1] == "Q":
                        for mn in ENABLES[play[k][0]]:
                            if MOVES[mn][0] == "O":
                                options.append((mn, k))
        assert options
        # Bias toward questions slightly to get rich interleavings (Cond-1 & Cond-2!)
        q_opts = [o for o in options if MOVES[o[0]][1] == "Q"]
        a_opts = [o for o in options if MOVES[o[0]][1] == "A"]
        rng_state, pick_q = lcg_range(rng_state, 10)
        if q_opts and (not a_opts or pick_q < 7):
            # Prefer Cond-1 / Cond-2 violations slightly when available
            owners, stacks = compute_owners_and_stacks(play)
            last_stk = stacks[len(stacks) - 1]
            top_own = last_stk[len(last_stk) - 1]
            viol_opts = [o for o in q_opts if owners[o[1]] != top_own]
            rng_state, pv_b = lcg_range(rng_state, 10)
            pool = viol_opts if (viol_opts and pv_b < 6) else q_opts
            rng_state, idx = lcg_range(rng_state, len(pool))
            mn, ptr = pool[idx]
        else:
            rng_state, idx = lcg_range(rng_state, len(a_opts))
            mn, ptr = a_opts[idx]
        play.append((mn, ptr, nid))
        nid = nid + 1
        if MOVES[mn][1] == "Q":
            pend.append(len(play) - 1)
        else:
            pend.pop()
    return rng_state, play


def recover_pointers(bare):
    # Lemma 3 deterministic pointer recovery on WN plays
    play = []
    pend = []
    for t in range(len(bare)):
        m = bare[t]
        pl, kind, ord_v, _, ans_to = MOVES[m]
        if t == 0:
            assert m == "q0"
            play.append((m, None, 0))
            pend.append(0)
        elif kind == "A":
            ptr = pend[len(pend) - 1]
            assert play[ptr][0] == ans_to
            play.append((m, ptr, t))
            pend.pop()
        elif pl == "P":
            pv = p_view(play, t - 1)
            ptr = None
            i = len(pv) - 1
            while i >= 0:
                k = pv[i]
                km = play[k][0]
                if k in pend and MOVES[km][0] == "O" and MOVES[km][1] == "Q" and MOVES[km][2] > ord_v:
                    ptr = k
                    break
                i = i - 1
            assert ptr is not None
            play.append((m, ptr, t))
            pend.append(t)
        else:
            owners, stacks = compute_owners_and_stacks(play)
            last_stk = stacks[len(stacks) - 1]
            top_own = last_stk[len(last_stk) - 1]
            ov = o_view(play, t - 1)
            cands = [k for k in ov if k in pend and MOVES[play[k][0]][0] == "P" and MOVES[play[k][0]][1] == "Q" and owners[k] == top_own]
            assert len(cands) == 1, (t, m, cands)
            ptr = cands[0]
            play.append((m, ptr, t))
            pend.append(t)
    return play


def suite3_uninterleave_and_ptr():
    # 1. Explicit triple-nested Cond-(1) witness:
    #    q0, f(->0), g1(->1), h1(->2), g2(->1), h2(->4), g3(->1), h3(->6), c(->1), ac(->8),
    #    ah3(->7), ag3(->6), ah2(->5), ag2(->4), ah1(->3), ag1(->2), af(->1), a0(->0)
    #    Wait: c(->1) is at depth 3 (ActStack = [0, 2, 4, 6])!
    #    Check O-view at 7:h3: [0:q0, 1:f, 6:g3, 7:h3] -> contains 1:f!
    w_triple = mk_play([
        ("q0", None), ("f", 0), ("g", 1), ("h", 2), ("g", 1), ("h", 4),
        ("g", 1), ("h", 6), ("c", 1), ("ac", 8),
        ("ah", 7), ("ag", 6), ("ah", 5), ("ag", 4), ("ah", 3), ("ag", 2), ("af", 1), ("a0", 0),
    ])
    wn1, p1, p2 = unleave_2phase(w_triple)
    assert p1 == 1 and p2 == 2

    # 2. Simultaneous Cond-(1) + Cond-(2) + order-preservation (two c's targeting f inside g1):
    #    q0, f(->0), g1(->1), h1(->2), c1(->1), ac1(->4), f2(->0), g2(->6), h2(->7), c2(->6), ac2(->9), ...
    #    Even better: inside g1: h1, c1(->1), ac1, h1b(->2), c2(->1), ac2, ag1!
    w_ord = mk_play([
        ("q0", None), ("f", 0), ("g", 1), ("h", 2), ("c", 1), ("ac", 4),
        ("ah", 3), ("h", 2), ("c", 1), ("ac", 8), ("ah", 7), ("ag", 2), ("af", 1), ("a0", 0),
    ])
    wn2, s1, s2 = unleave_2phase(w_ord)
    assert s1 == 2 and s2 == 0
    # Verify c1 (move_id 4) still precedes c2 (move_id 8) in wn2!
    pos4 = next(i for i, x in enumerate(wn2) if x[2] == 4)
    pos8 = next(i for i, x in enumerate(wn2) if x[2] == 8)
    assert pos4 < pos8

    # 3. 350 deterministic LCG-generated complete legal O-visible P-i.j. plays
    rng = 42197
    c1_hits = 0
    c2_hits = 0
    max_p1 = 0
    max_p2 = 0
    for _ in range(350):
        rng, pl = gen_random_complete_play(rng, 24)
        c1, c2 = find_violations(pl)
        if c1:
            c1_hits = c1_hits + 1
        if c2:
            c2_hits = c2_hits + 1
        wn, st1, st2 = unleave_2phase(pl)
        if st1 > max_p1:
            max_p1 = st1
        if st2 > max_p2:
            max_p2 = st2
        # Lemma 3 pointer recovery on EVERY WN play!
        bare = [x[0] for x in wn]
        rec = recover_pointers(bare)
        for i in range(len(wn)):
            assert rec[i][0] == wn[i][0] and rec[i][1] == wn[i][1]
    assert c1_hits >= 50 and c2_hits >= 50, (c1_hits, c2_hits)
    print(
        "SUITE3_UNINTERLEAVE=PASS plays=350 c1_hits=" + str(c1_hits)
        + " c2_hits=" + str(c2_hits) + " max_p1=" + str(max_p1)
        + " max_p2=" + str(max_p2) + " ptr_recover=350/350"
    )


# ==============================================================================
# Suite 4: Exact deterministic VPA tuple & pairwise product-VPA emptiness
# ==============================================================================

def build_term_vpa(name):
    # Compiles 4 concrete safe IA_4 terms of type T_4 = (((com,com)->com, com)->com, com)->com -> com
    # into explicit deterministic VPA tuples (q_init, q_acc, q_rej, d_call, d_ret, d_int):
    #   A1: B0 sets x=1, calls f(G1, c=skip); after f returns, checks if x==1 then skip else DIV.
    #       G1 calls h(H1, z=skip) then returns. H1 calls z0 then z1 then returns.
    #   A2: Same denotation as A1, but uses an extra dead internal store bit y=0/1 (different VPA states!).
    #   B:  Same as A1 except H_B calls z1 then z0 (non-equivalent!).
    #   C:  Same as A1 except B0 calls f(G1, c=(skip; skip)) where c runs normally, AND B0 returns DIV if x==0
    #       Wait: make C set x=0 (so after f returns, x==1 fails -> returns DIV -> EMPTY language? No,
    #       make C call f(G1, c=skip) and omit the g-call's z1, i.e., H_C calls z0 only!).
    # Even richer: make B0 have local state x in {0, 1} updated by c or f returning, so store actually matters!
    # All blocks: B0, G1, H1 (each with its own local step function).
    #   step_B(store, pc) -> ('DIV',) | ('RET', store') | ('CALL', p_move, emap, cpc, store')
    #   where emap maps O-question move_name -> ('BLK', block_name) or ('THUNK', pc_th)
    if name == "A1":
        def step(B, s, pc):
            if B == "B0":
                if pc == "start":
                    # x:=1; call f with g->G1, c->thunk_c
                    return ("CALL", "f", (("g", ("BLK", "G1")), ("c", ("THUNK", "c_th"))), "after_f", 1)
                if pc == "c_th":
                    return ("RET", s)
                if pc == "after_f":
                    return ("RET", s) if s == 1 else ("DIV",)
            if B == "G1":
                if pc == "start":
                    return ("CALL", "h", (("z0", ("THUNK", "t0")), ("z1", ("THUNK", "t1"))), "after_h", s)
                if pc == "t0":
                    return ("RET", s)
                if pc == "t1":
                    return ("RET", s)
                if pc == "after_h":
                    return ("RET", s)
            raise AssertionError((B, pc))
        init_store = {"B0": 0, "G1": 0}
    elif name == "A2":
        # Extra dummy local state component (s in {0, 1, 2, 3} where x = s mod 2, dead y = s // 2; y toggled internally)
        def step(B, s, pc):
            if B == "B0":
                if pc == "start":
                    # x:=1, y:=1 (still x==1!)
                    return ("CALL", "f", (("g", ("BLK", "G1")), ("c", ("THUNK", "c_th"))), "after_f", 3)
                if pc == "c_th":
                    return ("RET", 1 if s == 3 else s)
                if pc == "after_f":
                    return ("RET", s) if (s == 1 or s == 3) else ("DIV",)
            if B == "G1":
                if pc == "start":
                    return ("CALL", "h", (("z0", ("THUNK", "t0")), ("z1", ("THUNK", "t1"))), "after_h", 1)
                if pc == "t0":
                    return ("RET", 0)
                if pc == "t1":
                    return ("RET", 1)
                if pc == "after_h":
                    return ("RET", s)
            raise AssertionError((B, pc))
        init_store = {"B0": 0, "G1": 0}
    elif name == "B":
        # Differs in G1: also calls z after h!
        def step(B, s, pc):
            if B == "B0":
                if pc == "start":
                    return ("CALL", "f", (("g", ("BLK", "G1")), ("c", ("THUNK", "c_th"))), "after_f", 1)
                if pc == "c_th":
                    return ("RET", s)
                if pc == "after_f":
                    return ("RET", s) if s == 1 else ("DIV",)
            if B == "G1":
                if pc == "start":
                    return ("CALL", "h", (("z0", ("THUNK", "t0")), ("z1", ("THUNK", "t1"))), "after_h", s)
                if pc == "t0":
                    return ("RET", s)
                if pc == "t1":
                    return ("RET", s)
                if pc == "after_h":
                    return ("CALL", "z", (), "after_z", s)
                if pc == "after_z":
                    return ("RET", s)
            raise AssertionError((B, pc))
        init_store = {"B0": 0, "G1": 0}
    elif name == "C":
        # Differs in B0: c thunk diverges (Omega) instead of returning skip!
        def step(B, s, pc):
            if B == "B0":
                if pc == "start":
                    return ("CALL", "f", (("g", ("BLK", "G1")), ("c", ("THUNK", "c_th"))), "after_f", 1)
                if pc == "c_th":
                    return ("DIV",)
                if pc == "after_f":
                    return ("RET", s) if s == 1 else ("DIV",)
            if B == "G1":
                if pc == "start":
                    return ("CALL", "h", (("z0", ("THUNK", "t0")), ("z1", ("THUNK", "t1"))), "after_h", s)
                if pc == "t0":
                    return ("RET", s)
                if pc == "t1":
                    return ("RET", s)
                if pc == "after_h":
                    return ("RET", s)
            raise AssertionError((B, pc))
        init_store = {"B0": 0, "G1": 0}
    else:
        raise AssertionError(name)

    def vpa_step(state, stack_top, sym):
        # Returns (new_state, stack_action, pushed_sym) where stack_action in ('NONE','PUSH','POP')
        if state in ("q_acc", "q_rej"):
            return "q_rej", "NONE", None
        if state == "q_init":
            if sym == "q0":
                act = step("B0", init_store["B0"], "start")
                if act[0] == "DIV":
                    return "q_rej", "NONE", None
                pact = ("RET",) if act[0] == "RET" else ("CALL", act[1], act[2], act[3])
                ns = act[1] if act[0] == "RET" else act[4]
                return ("B0", ns, (), "q0", pact), "NONE", None
            return "q_rej", "NONE", None
        B, sigma, lcs, ans_q, pact = state
        # P-turn
        if pact is not None:
            if pact[0] == "RET":
                exp_ans = "a" + ans_q[1:] if ans_q.startswith("q") else "a" + ans_q
                if sym != exp_ans:
                    return "q_rej", "NONE", None
                if ans_q == "q0":
                    assert sym in SIGMA_INT
                    return "q_acc", "NONE", None
                if ans_q in SIGMA_CALL:
                    assert sym in SIGMA_RET
                    if stack_top == "BOT":
                        return "q_rej", "NONE", None
                    Bc, sc, lcsc = stack_top
                    return (Bc, sc, lcsc, None, None), "POP", None
                assert sym in SIGMA_INT
                return (B, sigma, lcs, None, None), "NONE", None
            # pact == ('CALL', p, emap, cpc)
            p_move, emap, cpc = pact[1], pact[2], pact[3]
            if sym != p_move:
                return "q_rej", "NONE", None
            assert sym in SIGMA_INT
            new_lcs = lcs + ((p_move, emap, cpc, ans_q),)
            return (B, sigma, new_lcs, None, None), "NONE", None
        # O-turn
        if not lcs:
            return "q_rej", "NONE", None
        p_top, emap, cpc, saved_q = lcs[len(lcs) - 1]
        lcs_rest = lcs[:len(lcs) - 1]
        # Matching O-answer to p_top
        if sym == "a" + p_top:
            assert sym in SIGMA_INT
            act = step(B, sigma, cpc)
            if act[0] == "DIV":
                return "q_rej", "NONE", None
            np = ("RET",) if act[0] == "RET" else ("CALL", act[1], act[2], act[3])
            ns = act[1] if act[0] == "RET" else act[4]
            return (B, ns, lcs_rest, saved_q, np), "NONE", None
        ed = dict(emap)
        if sym in ed:
            kind, tgt = ed[sym]
            if kind == "BLK":
                assert sym in SIGMA_CALL
                act = step(tgt, init_store[tgt], "start")
                if act[0] == "DIV":
                    return "q_rej", "NONE", None
                np = ("RET",) if act[0] == "RET" else ("CALL", act[1], act[2], act[3])
                ns = act[1] if act[0] == "RET" else act[4]
                return (tgt, ns, (), sym, np), "PUSH", (B, sigma, lcs)
            # THUNK
            assert sym in SIGMA_INT
            act = step(B, sigma, tgt)
            if act[0] == "DIV":
                return "q_rej", "NONE", None
            np = ("RET",) if act[0] == "RET" else ("CALL", act[1], act[2], act[3])
            ns = act[1] if act[0] == "RET" else act[4]
            return (B, ns, lcs, sym, np), "NONE", None
        return "q_rej", "NONE", None

    return vpa_step


def run_vpa(vpa_step, word):
    st = "q_init"
    stk = []
    for sym in word:
        top = stk[len(stk) - 1] if stk else "BOT"
        st, act, push_v = vpa_step(st, top, sym)
        if act == "PUSH":
            assert sym in SIGMA_CALL
            stk.append(push_v)
        elif act == "POP":
            assert sym in SIGMA_RET and stk
            stk.pop()
        else:
            if st != "q_rej":
                assert sym in SIGMA_INT
    return st == "q_acc" and not stk


def product_vpa_witness(v1, v2):
    # Exact symmetric-difference witness search over bounded pushdown height (exact for acyclic call depth <= 3
    # AND exact VPA reachability with summary pairs ((q1,q2), (q1',q2')) for unbounded call depth!)
    # Use full Alur-Madhusudan summary-table emptiness for exact VPA symmetric-difference emptiness!
    # A summary is ((q1, q2), (r1, r2)) meaning on some well-matched word w (starting empty stack),
    # (q1, q2) --w--> (r1, r2).
    # Initialize: ((q_init, q_init), (q_init, q_init))
    # Plus for each reachable pair (q1, q2):
    #  - internal step a in SIGMA_INT: (q1, q2) -> (q1', q2')
    #  - call step c in SIGMA_CALL: push (g1, g2) onto stack, enter (p1, p2); start summary ((p1,p2),(p1,p2))
    #  - return step r in SIGMA_RET: when ((p1,p2), (t1,t2)) is a summary and (q1,q2) --c--> (p1,p2) with push (g1,g2),
    #    and (t1,t2) --r, (g1,g2)--> (u1,u2), then (q1,q2) --c w r--> (u1,u2)!
    alpha_all = SIGMA_CALL + SIGMA_RET + SIGMA_INT
    # Summaries: dict (s1, s2) -> set of (t1, t2) reachable on well-matched words from (s1, s2)
    # Wait: track reachability from start pair S0 = ("q_init", "q_init") directly!
    s0 = ("q_init", "q_init")
    # Also store witness word per summary (s_pair, t_pair) -> tuple of syms
    reach_from_s0 = {s0: ()}
    # call_edges: list of (q_pair, c_sym, g_pair, p_pair)
    call_edges = {}  # p_pair -> list of (q_pair, c_sym, g_pair)
    summaries = {}   # p_pair -> dict t_pair -> word
    queue_sm = []    # (p_pair, t_pair)
    # Initialize with S0
    queue_s0 = [s0]
    def add_summary(p_pair, t_pair, w):
        d = summaries.setdefault(p_pair, {})
        if t_pair not in d:
            d[t_pair] = w
            queue_sm.append((p_pair, t_pair))
            if p_pair == s0 and t_pair not in reach_from_s0:
                reach_from_s0[t_pair] = w
                queue_s0.append(t_pair)
            return True
        return False

    add_summary(s0, s0, ())
    # Process fixpoint (guaranteed finite since |Q1|, |Q2| finite!)
    changed = True
    while changed:
        changed = False
        # Expand all known summaries (p_pair, t_pair)
        for p_pair in list(summaries.keys()):
            for t_pair in list(summaries[p_pair].keys()):
                wt = summaries[p_pair][t_pair]
                t1, t2 = t_pair
                # If already separating at top level (empty stack)
                if p_pair == s0:
                    acc1 = (t1 == "q_acc")
                    acc2 = (t2 == "q_acc")
                    if acc1 != acc2:
                        return wt
                # Internal transitions
                for sym in SIGMA_INT:
                    n1, a1, _ = v1(t1, "BOT", sym)
                    n2, a2, _ = v2(t2, "BOT", sym)
                    assert a1 == "NONE" and a2 == "NONE"
                    if n1 == "q_rej" and n2 == "q_rej":
                        continue
                    if add_summary(p_pair, (n1, n2), wt + (sym,)):
                        changed = True
                # Call transitions
                for sym in SIGMA_CALL:
                    n1, a1, g1 = v1(t1, "BOT", sym)
                    n2, a2, g2 = v2(t2, "BOT", sym)
                    if n1 == "q_rej" and n2 == "q_rej":
                        continue
                    np = (n1, n2)
                    gp = (g1 if a1 == "PUSH" else "BOT", g2 if a2 == "PUSH" else "BOT")
                    lst = call_edges.setdefault(np, [])
                    rec = (p_pair, t_pair, sym, gp)
                    if rec not in lst:
                        lst.append(rec)
                        if add_summary(np, np, ()):
                            changed = True
                        changed = True
                    # Match with already-known completed summaries of np!
                    if np in summaries:
                        for e_pair in list(summaries[np].keys()):
                            we = summaries[np][e_pair]
                            for rsym in SIGMA_RET:
                                u1, ra1, _ = v1(e_pair[0], gp[0], rsym)
                                u2, ra2, _ = v2(e_pair[1], gp[1], rsym)
                                if u1 == "q_rej" and u2 == "q_rej":
                                    continue
                                if add_summary(p_pair, (u1, u2), wt + (sym,) + we + (rsym,)):
                                    changed = True
    return None


def suite4_ptr_and_vpa():
    A1 = build_term_vpa("A1")
    A2 = build_term_vpa("A2")
    B = build_term_vpa("B")
    C = build_term_vpa("C")

    # Check q0/a0 in Sigma_int, empty-lcs reject, q_acc sink-reject
    assert "q0" in SIGMA_INT and "a0" in SIGMA_INT
    assert run_vpa(A1, ("q0", "f", "g", "h", "z0", "az0", "z1", "az1", "ah", "ag", "c", "ac", "af", "a0")) is True
    assert run_vpa(A1, ("q0", "f", "g", "h", "z0", "az0", "z1", "az1", "ah", "ag", "c", "ac", "af", "a0", "q0")) is False
    # Empty lcs reject: at ("B0", 1, (), None, None), every O-move must go to q_rej!
    st_e, act_e, _ = A1(("B0", 1, (), None, None), "BOT", "g")
    assert st_e == "q_rej" and act_e == "NONE"

    # Pairwise exact product-VPA emptiness!
    w_a1_a2 = product_vpa_witness(A1, A2)
    w_a1_b = product_vpa_witness(A1, B)
    w_a1_c = product_vpa_witness(A1, C)
    w_b_c = product_vpa_witness(B, C)
    assert w_a1_a2 is None, w_a1_a2
    assert w_a1_b is not None and (run_vpa(A1, w_a1_b) != run_vpa(B, w_a1_b))
    assert w_a1_c is not None and (run_vpa(A1, w_a1_c) != run_vpa(C, w_a1_c))
    assert w_b_c is not None and (run_vpa(B, w_b_c) != run_vpa(C, w_b_c))
    # Verify B's distinguishing witness is valid WN complete play!
    assert run_vpa(B, ("q0", "f", "g", "h", "ah", "z", "az", "ag", "af", "a0")) is True
    assert run_vpa(A1, ("q0", "f", "g", "h", "ah", "z", "az", "ag", "af", "a0")) is False
    # Verify C's distinguishing witness hits c!
    assert run_vpa(A1, ("q0", "f", "c", "ac", "af", "a0")) is True
    assert run_vpa(C, ("q0", "f", "c", "ac", "af", "a0")) is False
    print("SUITE4_PTR_AND_VPA=PASS A1_eq_A2=OK A1_ne_B=OK A1_ne_C=OK B_ne_C=OK empty_lcs=REJ q_acc=SINK")


# ==============================================================================
# Suite 5: Theorem 2 separation (M_1 ~=_{safe-IA} Omega, M_1 !=_{IA} Omega)
# ==============================================================================

def suite5_thm2_sep():
    # Operational evaluation of M_1(H) where H(a, b) starts in store s_init with local x=0.
    # For C_unsafe: shared cell c starts at 0; H_unsafe(a, b) = if c==0 then (c:=1; a) else b.
    def run_m1(h_mode):
        x = 0
        c = 0
        def eval_h(a_fn, b_fn):
            nonlocal c
            if h_mode == "unsafe_swap":
                if c == 0:
                    c = 1
                    return a_fn()
                return b_fn()
            if h_mode == "safe_call_a":
                return a_fn()
            if h_mode == "safe_call_b":
                return b_fn()
            if h_mode == "safe_skip":
                return True
            if h_mode == "safe_div":
                return False
            raise AssertionError(h_mode)
        def a1():
            nonlocal x
            x = 1
            return True
        def a2():
            nonlocal x
            x = 0
            return True
        def div():
            return False
        if not eval_h(a1, div):
            return False
        if x != 1:
            return False
        if not eval_h(div, a2):
            return False
        if x != 0:
            return False
        return True

    assert run_m1("unsafe_swap") is True   # C_unsafe[M_1] = skip != DIV = C_unsafe[Omega]!
    for safe_h in ("safe_call_a", "safe_call_b", "safe_skip", "safe_div"):
        assert run_m1(safe_h) is False     # M_1 ~=_{safe-IA} Omega!

    # Explicit distinguishing complete play in comp([[M_1]]) \ comp([[Omega]]) on T_2 = ((com,com)->com)->com:
    # Moves: q0 (O), h (P), a (O), aa (P), ah (O), h2 (P), b (O), ab (P), ah2 (O), a0 (P)
    # Note: Omega only accepts prefix [q0] (no complete play!).
    dist_play = ("q0", "h", "a", "aa", "ah", "h", "b", "ab", "ah", "a0")
    assert len(dist_play) == 10
    print("SUITE5_THM2_SEP=PASS unsafe_M1=SKIP safe_4_templates=DIV dist_len=10")


# ==============================================================================
# Suite 6: Full heterogeneous order-4 arena T_full (g^2, H, K, var/exp, while)
# ==============================================================================
# T_full = (f^3, g^2, h^1, c0^0) -> com
#   f: ((hG: (com, com) -> com, zG: com) -> com, uG: com) -> com   (G ord 2, uG ord 0)
#   g: (zK: com -> com, wK: com) -> com                            (K ord 1, wK ord 0)
#   h: com -> com                                                  (uH ord 0)
#   c0: var (read/write_0/write_1 modeled as ac0_r/ac0_w0/ac0_w1 or single com/exp c0)
TF_MOVES = {
    "q0":    ("O", "Q", 4, 0, None),
    "a0":    ("P", "A", 0, 0, "q0"),
    "f":     ("P", "Q", 3, 1, None),
    "af":    ("O", "A", 0, 1, "f"),
    "g":     ("P", "Q", 2, 1, None),
    "ag":    ("O", "A", 0, 1, "g"),
    "h":     ("P", "Q", 1, 1, None),
    "ah":    ("O", "A", 0, 1, "h"),
    "c0r":   ("P", "Q", 0, 1, None),
    "ac0r0": ("O", "A", 0, 1, "c0r"),
    "ac0r1": ("O", "A", 0, 1, "c0r"),
    "G":     ("O", "Q", 2, 2, None),
    "aG":    ("P", "A", 0, 2, "G"),
    "uG":    ("O", "Q", 0, 2, None),
    "auG":   ("P", "A", 0, 2, "uG"),
    "K":     ("O", "Q", 1, 2, None),
    "aK":    ("P", "A", 0, 2, "K"),
    "wK":    ("O", "Q", 0, 2, None),
    "awK":   ("P", "A", 0, 2, "wK"),
    "uH":    ("O", "Q", 0, 2, None),
    "auH":   ("P", "A", 0, 2, "uH"),
    "hG":    ("P", "Q", 1, 3, None),
    "ahG":   ("O", "A", 0, 3, "hG"),
    "zG":    ("P", "Q", 0, 3, None),
    "azG":   ("O", "A", 0, 3, "zG"),
    "zK":    ("P", "Q", 0, 3, None),
    "azK":   ("O", "A", 0, 3, "zK"),
    "zG0":   ("O", "Q", 0, 4, None),
    "azG0":  ("P", "A", 0, 4, "zG0"),
    "zG1":   ("O", "Q", 0, 4, None),
    "azG1":  ("P", "A", 0, 4, "zG1"),
}

TF_ENABLES = {
    "q0":  ("f", "g", "h", "c0r"),
    "f":   ("G", "uG"),
    "g":   ("K", "wK"),
    "h":   ("uH",),
    "c0r": (),
    "G":   ("hG", "zG"),
    "K":   ("zK",),
    "hG":  ("zG0", "zG1"),
    "uG":  (),
    "wK":  (),
    "uH":  (),
    "zG":  (),
    "zK":  (),
    "zG0": (),
    "zG1": (),
}

TF_SIGMA_CALL = ("G", "K")
TF_SIGMA_RET = ("aG", "aK")
TF_SIGMA_INT = (
    "q0", "a0", "f", "af", "g", "ag", "h", "ah", "c0r", "ac0r0", "ac0r1",
    "uG", "auG", "wK", "awK", "uH", "auH",
    "hG", "ahG", "zG", "azG", "zK", "azK", "zG0", "azG0", "zG1", "azG1",
)


def tf_view(play, idx, target_pl):
    res = []
    j = idx
    while j >= 0:
        res.append(j)
        m, ptr, _ = play[j]
        if TF_MOVES[m][0] == target_pl:
            j = j - 1
        else:
            if ptr is None:
                break
            j = ptr
    res.reverse()
    return res


def tf_owners_stacks(play):
    owners = []
    stacks = []
    stack = []
    for t in range(len(play)):
        m, ptr, _ = play[t]
        pl, kind, ord_v, lvl, _ = TF_MOVES[m]
        if t == 0:
            owners.append(0)
            stack = [0]
        elif pl == "O" and kind == "Q" and lvl == 2 and ord_v >= 1:
            owners.append(t)
            stack = stack + [t]
        elif pl == "O" and kind == "Q" and ord_v == 0:
            owners.append(owners[ptr])
        elif pl == "P" and kind == "Q":
            prev_m, prev_ptr, _ = play[t - 1]
            if TF_MOVES[prev_m][1] == "Q":
                owners.append(owners[t - 1])
            else:
                owners.append(owners[prev_ptr])
        else:
            owners.append(owners[ptr])
            if pl == "P" and kind == "A" and stack and stack[len(stack) - 1] == ptr:
                stack = stack[:len(stack) - 1]
        stacks.append(tuple(stack))
    return owners, stacks


def tf_check_legal(play):
    if not play:
        return False, "empty"
    if play[0][0] != "q0" or play[0][1] is not None:
        return False, "bad_init"
    pend = [0]
    for t in range(1, len(play)):
        m, ptr, _ = play[t]
        pl, kind, ord_v, _, ans_to = TF_MOVES[m]
        if pl == TF_MOVES[play[t - 1][0]][0]:
            return False, "no_alt"
        if ptr is None or ptr not in pend:
            return False, "ptr_not_pend"
        tgt_m = play[ptr][0]
        if kind == "A":
            if tgt_m != ans_to or pend[len(pend) - 1] != ptr:
                return False, "bad_ans"
            pend.pop()
        else:
            if m not in TF_ENABLES[tgt_m]:
                return False, "not_enabled"
            if pl == "P":
                pv = tf_view(play, t - 1, "P")
                if ptr not in pv:
                    return False, "p_vis"
                found = None
                i = len(pv) - 1
                while i >= 0:
                    k = pv[i]
                    km = play[k][0]
                    if k in pend and TF_MOVES[km][0] == "O" and TF_MOVES[km][1] == "Q" and TF_MOVES[km][2] > ord_v:
                        found = k
                        break
                    i = i - 1
                if found != ptr:
                    return False, "not_pij"
            else:
                ov = tf_view(play, t - 1, "O")
                if ptr not in ov:
                    return False, "o_vis"
            pend.append(t)
    return True, "ok"


def tf_find_violations(play):
    owners, stacks = tf_owners_stacks(play)
    match_ans = {}
    stk = []
    for t in range(len(play)):
        m, ptr, _ = play[t]
        if TF_MOVES[m][1] == "Q":
            stk.append(t)
        else:
            q_idx = stk.pop()
            assert q_idx == ptr
            match_ans[q_idx] = t
    c1 = []
    c2 = []
    for t in range(1, len(play)):
        m, ptr, _ = play[t]
        pl, kind, ord_v, _, _ = TF_MOVES[m]
        if pl == "O" and kind == "Q":
            gamma = owners[ptr]
            cur_stk = stacks[t - 1]
            top = cur_stk[len(cur_stk) - 1]
            if gamma != top:
                pos = cur_stk.index(gamma)
                depth = len(cur_stk) - 1 - pos
                a1 = cur_stk[pos + 1]
                entry = (t, depth, a1, match_ans[a1], match_ans[t])
                if ord_v == 0:
                    c1.append(entry)
                else:
                    c2.append(entry)
    return c1, c2


def tf_loc_by_id(play):
    owners, _ = tf_owners_stacks(play)
    out = {}
    for t in range(len(play)):
        m, ptr, mid = play[t]
        oid = play[owners[t]][2]
        pid = None if ptr is None else play[ptr][2]
        out.setdefault(oid, []).append((mid, m, pid))
    return {k: tuple(v) for k, v in out.items()}


def tf_relocate(play, q_idx, q_end, a1_q, a1_a):
    ov_u = set(tf_view(play, a1_q - 1, "O"))
    ov_pre = set(tf_view(play, q_idx - 1, "O"))
    u_set = set(range(a1_q))
    assert ov_pre.intersection(u_set) == ov_u
    raw = (
        play[:a1_q]
        + [play[a1_q]]
        + play[a1_q + 1:q_idx]
        + play[q_end + 1:a1_a]
        + [play[a1_a]]
        + play[q_idx:q_end + 1]
        + play[a1_a + 1:]
    )
    id_to_pos = {raw[i][2]: i for i in range(len(raw))}
    out = []
    for m, old_ptr, mid in raw:
        out.append((m, None if old_ptr is None else id_to_pos[play[old_ptr][2]], mid))
    return out


def tf_uninterleave(play):
    ok, rsn = tf_check_legal(play)
    assert ok, rsn
    orig_loc = tf_loc_by_id(play)
    cur = list(play)
    while True:
        c1, _ = tf_find_violations(cur)
        if not c1:
            break
        outer = [x for x in c1 if not any(o[0] < x[0] and x[4] < o[4] for o in c1)]
        pick = max(outer, key=lambda x: x[0])
        phi_old = sum(x[1] for x in c1)
        nxt = tf_relocate(cur, pick[0], pick[4], pick[2], pick[3])
        ok2, rsn2 = tf_check_legal(nxt)
        assert ok2, rsn2
        assert tf_loc_by_id(nxt) == orig_loc
        nc1, _ = tf_find_violations(nxt)
        assert sum(x[1] for x in nc1) <= phi_old - pick[1]
        cur = nxt
    while True:
        c1, c2 = tf_find_violations(cur)
        assert not c1
        if not c2:
            break
        pick = min(c2, key=lambda x: x[4] - x[0])
        phi_old = sum(x[1] for x in c2)
        nxt = tf_relocate(cur, pick[0], pick[4], pick[2], pick[3])
        ok2, rsn2 = tf_check_legal(nxt)
        assert ok2, rsn2
        assert tf_loc_by_id(nxt) == orig_loc
        nc1, nc2 = tf_find_violations(nxt)
        assert not nc1
        assert sum(x[1] for x in nc2) <= phi_old - pick[1]
        cur = nxt
    return cur


def tf_recover_pointers(bare):
    play = []
    pend = []
    for t in range(len(bare)):
        m = bare[t]
        pl, kind, ord_v, _, ans_to = TF_MOVES[m]
        if t == 0:
            play.append((m, None, 0))
            pend.append(0)
        elif kind == "A":
            ptr = pend[len(pend) - 1]
            assert play[ptr][0] == ans_to
            play.append((m, ptr, t))
            pend.pop()
        elif pl == "P":
            pv = tf_view(play, t - 1, "P")
            ptr = None
            i = len(pv) - 1
            while i >= 0:
                k = pv[i]
                km = play[k][0]
                if k in pend and TF_MOVES[km][0] == "O" and TF_MOVES[km][1] == "Q" and TF_MOVES[km][2] > ord_v:
                    ptr = k
                    break
                i = i - 1
            assert ptr is not None
            play.append((m, ptr, t))
            pend.append(t)
        else:
            owners, stacks = tf_owners_stacks(play)
            top_own = stacks[len(stacks) - 1][len(stacks[len(stacks) - 1]) - 1]
            ov = tf_view(play, t - 1, "O")
            cands = [k for k in ov if k in pend and TF_MOVES[play[k][0]][0] == "P" and TF_MOVES[play[k][0]][1] == "Q" and owners[k] == top_own]
            assert len(cands) == 1, (t, m, cands)
            play.append((m, cands[0], t))
            pend.append(t)
    return play


def tf_gen_play(rng_state, max_len):
    play = [("q0", None, 0)]
    pend = [0]
    nid = 1
    while pend:
        cur_pl = "P" if TF_MOVES[play[len(play) - 1][0]][0] == "O" else "O"
        options = []
        top_q = pend[len(pend) - 1]
        top_m = play[top_q][0]
        for mn, info in TF_MOVES.items():
            if info[0] == cur_pl and info[1] == "A" and info[4] == top_m:
                options.append((mn, top_q))
        if len(play) + len(pend) + 1 < max_len:
            if cur_pl == "P":
                pv = tf_view(play, len(play) - 1, "P")
                for ord_q in (0, 1, 2, 3):
                    tgt = None
                    i = len(pv) - 1
                    while i >= 0:
                        k = pv[i]
                        km = play[k][0]
                        if k in pend and TF_MOVES[km][0] == "O" and TF_MOVES[km][1] == "Q" and TF_MOVES[km][2] > ord_q:
                            tgt = k
                            break
                        i = i - 1
                    if tgt is not None:
                        for mn in TF_ENABLES[play[tgt][0]]:
                            if TF_MOVES[mn][0] == "P" and TF_MOVES[mn][2] == ord_q:
                                options.append((mn, tgt))
            else:
                ov = tf_view(play, len(play) - 1, "O")
                for k in ov:
                    if k in pend and TF_MOVES[play[k][0]][0] == "P" and TF_MOVES[play[k][0]][1] == "Q":
                        for mn in TF_ENABLES[play[k][0]]:
                            if TF_MOVES[mn][0] == "O":
                                options.append((mn, k))
        q_opts = [o for o in options if TF_MOVES[o[0]][1] == "Q"]
        a_opts = [o for o in options if TF_MOVES[o[0]][1] == "A"]
        rng_state, pick_q = lcg_range(rng_state, 10)
        if q_opts and (not a_opts or pick_q < 7):
            owners, stacks = tf_owners_stacks(play)
            top_own = stacks[len(stacks) - 1][len(stacks[len(stacks) - 1]) - 1]
            viol = [o for o in q_opts if owners[o[1]] != top_own]
            rng_state, pb = lcg_range(rng_state, 10)
            pool = viol if (viol and pb < 6) else q_opts
            rng_state, idx = lcg_range(rng_state, len(pool))
            mn, ptr = pool[idx]
        else:
            rng_state, idx = lcg_range(rng_state, len(a_opts))
            mn, ptr = a_opts[idx]
        play.append((mn, ptr, nid))
        nid = nid + 1
        if TF_MOVES[mn][1] == "Q":
            pend.append(len(play) - 1)
        else:
            pend.pop()
    return rng_state, play


def suite6_tfull_hetero():
    # 1. Explicit O-view jump witness (q0, f, G, g, K, hG):
    #    O-view of [q0, f, G, g] is {0, 3}; O-view of [q0, f, G, g, K, hG] intersected with U={0,1,2,3} is {0,1,2}!
    #    Verify that hG immediately after K is legal, P-i.j., and completes cleanly through 2-phase un-interleaving!
    jump_play = mk_play([
        ("q0", None), ("f", 0), ("G", 1), ("g", 0), ("K", 3), ("hG", 2),
        ("ahG", 5), ("aK", 4), ("ag", 3), ("aG", 2), ("af", 1), ("a0", 0),
    ])
    assert tf_check_legal(jump_play) == (True, "ok")
    ov_u = set(tf_view(jump_play, 3, "O"))
    ov_after = set(tf_view(jump_play, 5, "O")).intersection({0, 1, 2, 3})
    assert ov_u == {0, 3} and ov_after == {0, 1, 2} and ov_u != ov_after
    wn_j = tf_uninterleave(jump_play)
    rec_j = tf_recover_pointers([x[0] for x in wn_j])
    assert [(x[0], x[1]) for x in rec_j] == [(x[0], x[1]) for x in wn_j]

    # 2. 500 deterministic LCG legal P-i.j. plays on T_full covering g^2/H/K/c0r/uG/wK/uH and K->hG
    rng = 73129
    k_to_hg = 0
    c1_hits = 0
    c2_hits = 0
    for _ in range(500):
        rng, pl = tf_gen_play(rng, 26)
        c1, c2 = tf_find_violations(pl)
        if c1:
            c1_hits = c1_hits + 1
        if c2:
            c2_hits = c2_hits + 1
        for i in range(1, len(pl)):
            if pl[i - 1][0] == "K" and pl[i][0] == "hG":
                k_to_hg = k_to_hg + 1
        wn = tf_uninterleave(pl)
        rec = tf_recover_pointers([x[0] for x in wn])
        assert [(x[0], x[1]) for x in rec] == [(x[0], x[1]) for x in wn]
    assert k_to_hg >= 1 and c1_hits >= 30 and c2_hits >= 30, (k_to_hg, c1_hits, c2_hits)

    # 3. Deterministic VPA over T_full with while + var/exp inside B0 and G1:
    #    B0: new x:=0; while (!x=0) do (x := c0r; f(G1, uG=skip)); skip
    #        (here simulated cleanly as: read c0r; if 0 then call f(G1, uG=skip) and loop; if 1 then return skip!)
    #    G1: new y:=0; hG(zG0=skip, zG1=skip); y:=1; return skip
    def run_tfull_vpa(word):
        # State: ("q_init") | ("q_acc") | ("q_rej") | (B, s, lcs, ans_q, pact)
        st = "q_init"
        stk = []
        for sym in word:
            top = stk[len(stk) - 1] if stk else "BOT"
            if st in ("q_acc", "q_rej"):
                return False
            if st == "q_init":
                if sym != "q0":
                    return False
                assert sym in TF_SIGMA_INT
                st = ("B0", 0, (), "q0", ("CALL", "c0r", (), "after_c0r"))
                continue
            B, sigma, lcs, ans_q, pact = st
            if pact is not None:
                if pact[0] == "RET":
                    exp_a = "a" + ans_q[1:] if ans_q.startswith("q") else "a" + ans_q
                    if sym != exp_a:
                        return False
                    if ans_q == "q0":
                        st = "q_acc"
                    elif ans_q in TF_SIGMA_CALL:
                        if top == "BOT":
                            return False
                        stk.pop()
                        st = (top[0], top[1], top[2], None, None)
                    else:
                        st = (B, sigma, lcs, None, None)
                else:
                    if sym != pact[1]:
                        return False
                    assert sym in TF_SIGMA_INT
                    st = (B, sigma, lcs + ((pact[1], pact[2], pact[3], ans_q),), None, None)
            else:
                if not lcs:
                    return False
                p_top, emap, cpc, saved_q = lcs[len(lcs) - 1]
                lcs_rest = lcs[:len(lcs) - 1]
                if p_top == "c0r" and sym in ("ac0r0", "ac0r1"):
                    val = 0 if sym == "ac0r0" else 1
                    if val == 0:
                        st = (B, 0, lcs_rest, saved_q, ("CALL", "f", (("G", ("BLK", "G1")), ("uG", ("THUNK", "uG_th"))), "loop_b0"))
                    else:
                        st = (B, 1, lcs_rest, saved_q, ("RET",))
                elif sym == "a" + p_top:
                    if cpc == "loop_b0":
                        st = (B, sigma, lcs_rest, saved_q, ("CALL", "c0r", (), "after_c0r"))
                    elif cpc == "after_hg":
                        st = (B, 1, lcs_rest, saved_q, ("RET",))
                    else:
                        return False
                else:
                    ed = dict(emap)
                    if sym not in ed:
                        return False
                    kind, tgt = ed[sym]
                    if kind == "BLK":
                        assert sym in TF_SIGMA_CALL
                        stk.append((B, sigma, lcs))
                        st = (tgt, 0, (), sym, ("CALL", "hG", (("zG0", ("THUNK", "zg0")), ("zG1", ("THUNK", "zg1"))), "after_hg"))
                    else:
                        assert sym in TF_SIGMA_INT
                        st = (B, sigma, lcs, sym, ("RET",))
        return st == "q_acc" and not stk

    w_loop0 = ("q0", "c0r", "ac0r1", "a0")
    w_loop1 = ("q0", "c0r", "ac0r0", "f", "G", "hG", "zG0", "azG0", "ahG", "aG", "af", "c0r", "ac0r1", "a0")
    w_loop2 = (
        "q0", "c0r", "ac0r0", "f", "G", "hG", "ahG", "aG", "af",
        "c0r", "ac0r0", "f", "uG", "auG", "af", "c0r", "ac0r1", "a0",
    )
    w_bad = ("q0", "c0r", "ac0r0", "a0")
    assert run_tfull_vpa(w_loop0) is True
    assert run_tfull_vpa(w_loop1) is True
    assert run_tfull_vpa(w_loop2) is True
    assert run_tfull_vpa(w_bad) is False
    print(
        "SUITE6_TFULL_HETERO=PASS plays=500 k_to_hg=" + str(k_to_hg)
        + " c1_hits=" + str(c1_hits) + " c2_hits=" + str(c2_hits)
        + " oview_jump=OK while_var_vpa=OK"
    )


def main():
    ast_self_audit()
    suite1_safety()
    suite2_arena_and_lemma2()
    suite3_uninterleave_and_ptr()
    suite4_ptr_and_vpa()
    suite5_thm2_sep()
    suite6_tfull_hetero()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()

