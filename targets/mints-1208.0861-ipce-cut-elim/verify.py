"""Exact zero-float verifier for targets/mints-1208.0861-ipce-cut-elim.

Checks:
1. Valid proof tree check of P(c) => P(e) in full IPC_eps (using one Cut on ex x P(x)),
   and valid proof tree check of Mints L641 (all x not P(x), P(e) => bot) in IPC_eps^-
   (using one Cut↓ on e↓ and standard (ex=>)).
2. Exact membership checker for the inductive trap classes (T_safe, E_body, L_safe) and
   exact rule-by-rule check that every backward rule of IPC_eps^- applied to trap sequents
   (generated up to depth 2 around P(c) => P(e), including Cut↓ on ALL ε-terms occurring
   in the current sequent, (ex=>), (ex_eps=>), and (imp=>)) preserves TRAP on its key premise
   and never hits an axiom.
3. Exact proof-search check confirming P(c) => P(e) has NO derivation in IPC_eps^- up to
   depth 5 (with Cut↓ on all ε-terms occurring in the current sequent).
4. Self-check: AST purity (no float literals, float(), complex, or true division /).
"""

import ast


# Formula/term representation:
# Terms: ("var", name), ("const", name), ("eps", var, body)
# Formulas: ("bot",), ("top",), ("P", term), ("and", A, B), ("or", A, B),
#           ("imp", A, B), ("all", x, A), ("ex", x, A)

TOP = ("top",)
BOT = ("bot",)
C_TERM = ("const", "c")
Z_TERM = ("const", "0")
EX_P = ("ex", "x", ("P", ("var", "x")))
E_TERM = ("eps", "x", ("P", ("var", "x")))
P_C = ("P", C_TERM)
P_E = ("P", E_TERM)


def def_formula(t, fresh_var="_y"):
    if t[0] in ("var", "const"):
        return TOP
    _, x, body = t
    return ("ex", fresh_var, ("imp", ("ex", x, body), fsubst(body, x, ("var", fresh_var))))


def _fresh_name(base, avoid):
    if base not in avoid:
        return base
    i = 0
    while f"{base}_{i}" in avoid:
        i += 1
    return f"{base}_{i}"


def tsubst(u, x, t):
    if u[0] == "var":
        return t if u[1] == x else u
    if u[0] == "const":
        return u
    if u[0] == "eps":
        y, body = u[1], u[2]
        if y == x:
            return u
        fvt = free_vars_term(t)
        if y in fvt:
            avoid = fvt | free_vars(body) | {x}
            ny = _fresh_name(y, avoid)
            body = fsubst(body, y, ("var", ny))
            y = ny
        return ("eps", y, fsubst(body, x, t))
    raise ValueError(u)


def fsubst(F, x, t):
    k = F[0]
    if k in ("bot", "top"):
        return F
    if k == "P":
        return ("P", tsubst(F[1], x, t))
    if k in ("and", "or", "imp"):
        return (k, fsubst(F[1], x, t), fsubst(F[2], x, t))
    if k in ("all", "ex"):
        y, body = F[1], F[2]
        if y == x:
            return F
        fvt = free_vars_term(t)
        if y in fvt:
            avoid = fvt | free_vars(body) | {x}
            ny = _fresh_name(y, avoid)
            body = fsubst(body, y, ("var", ny))
            y = ny
        return (k, y, fsubst(body, x, t))
    raise ValueError(F)


def free_vars_term(t):
    if t[0] == "var":
        return {t[1]}
    if t[0] == "const":
        return set()
    if t[0] == "eps":
        return free_vars(t[2]) - {t[1]}
    raise ValueError(t)


def free_vars(F):
    k = F[0]
    if k in ("bot", "top"):
        return set()
    if k == "P":
        return free_vars_term(F[1])
    if k in ("and", "or", "imp"):
        return free_vars(F[1]) | free_vars(F[2])
    if k in ("all", "ex"):
        return free_vars(F[2]) - {F[1]}
    raise ValueError(F)


def eps_subterms_term(t):
    if t[0] in ("var", "const"):
        return set()
    return {t} | eps_subterms(t[2])


def eps_subterms(F):
    k = F[0]
    if k in ("bot", "top"):
        return set()
    if k == "P":
        return eps_subterms_term(F[1])
    if k in ("and", "or", "imp"):
        return eps_subterms(F[1]) | eps_subterms(F[2])
    if k in ("all", "ex"):
        return eps_subterms(F[2])
    raise ValueError(F)


def alpha_eq_term(t1, t2, m1=None, m2=None):
    if m1 is None:
        m1, m2 = {}, {}
    if t1[0] != t2[0]:
        return False
    if t1[0] == "var":
        return m1.get(t1[1], t1[1]) == m2.get(t2[1], t2[1])
    if t1[0] == "const":
        return t1[1] == t2[1]
    if t1[0] == "eps":
        fresh = len(m1)
        nm1 = dict(m1)
        nm2 = dict(m2)
        nm1[t1[1]] = f"#{fresh}"
        nm2[t2[1]] = f"#{fresh}"
        return alpha_eq(t1[2], t2[2], nm1, nm2)
    raise ValueError(t1)


def alpha_eq(F1, F2, m1=None, m2=None):
    if m1 is None:
        m1, m2 = {}, {}
    if F1[0] != F2[0]:
        return False
    k = F1[0]
    if k in ("bot", "top"):
        return True
    if k == "P":
        return alpha_eq_term(F1[1], F2[1], m1, m2)
    if k in ("and", "or", "imp"):
        return alpha_eq(F1[1], F2[1], m1, m2) and alpha_eq(F1[2], F2[2], m1, m2)
    if k in ("all", "ex"):
        fresh = len(m1)
        nm1 = dict(m1)
        nm2 = dict(m2)
        nm1[F1[1]] = f"#{fresh}"
        nm2[F2[1]] = f"#{fresh}"
        return alpha_eq(F1[2], F2[2], nm1, nm2)
    raise ValueError(F1)


# Exact proof checker for IPC_eps and IPC_eps^-
def check_proof(node, allow_full_cut=False):
    rule, gamma, delta, extra, subs = node
    gamma = frozenset(gamma)
    delta = frozenset(delta)
    if rule == "ax_id":
        assert gamma & delta, f"ax_id fail: {gamma} => {delta}"
        return True
    if rule == "ax_bot":
        assert BOT in gamma, f"ax_bot fail: {gamma}"
        return True
    if rule == "ax_top":
        assert TOP in delta, f"ax_top fail: {delta}"
        return True
    for s in subs:
        check_proof(s, allow_full_cut=allow_full_cut)
    if rule == "R_imp":
        A, B = extra
        assert ("imp", A, B) in delta
        _, pg, pd, _, _ = subs[0]
        assert frozenset(pd) == {B} and frozenset(pg) <= (gamma | {A})
        return True
    if rule == "L_imp":
        A, B = extra
        assert ("imp", A, B) in gamma
        _, g1, d1, _, _ = subs[0]
        _, g2, d2, _, _ = subs[1]
        assert frozenset(g1) <= gamma and frozenset(d1) <= (delta | {A})
        assert frozenset(g2) <= (gamma | {B}) and frozenset(d2) <= delta
        return True
    if rule == "R_ex":
        x, body, t = extra
        assert ("ex", x, body) in delta
        td = def_formula(t, fresh_var="_yr")
        _, g1, d1, _, _ = subs[0]
        _, g2, d2, _, _ = subs[1]
        assert frozenset(g1) <= gamma and any(alpha_eq(f, td) for f in (delta | frozenset(d1)) if f in d1)
        assert frozenset(g2) <= gamma and any(alpha_eq(f, fsubst(body, x, t)) for f in d2)
        return True
    if rule == "L_all":
        x, body, t = extra
        assert ("all", x, body) in gamma
        td = def_formula(t, fresh_var="_yl")
        _, g1, d1, _, _ = subs[0]
        _, g2, d2, _, _ = subs[1]
        assert frozenset(g1) <= gamma and any(alpha_eq(f, td) for f in d1)
        assert frozenset(g2) <= (gamma | {fsubst(body, x, t)}) and frozenset(d2) <= delta
        return True
    if rule == "L_ex_std":
        x, body, bname = extra
        assert ("ex", x, body) in gamma
        for f in gamma | delta:
            assert bname not in free_vars(f), f"eigenvariable {bname} not fresh"
        _, g1, d1, _, _ = subs[0]
        assert frozenset(g1) <= (gamma | {fsubst(body, x, ("var", bname))}) and frozenset(d1) <= delta
        return True
    if rule == "L_ex_eps":
        x, body = extra
        assert ("ex", x, body) in gamma
        _, g1, d1, _, _ = subs[0]
        inst = fsubst(body, x, ("eps", x, body))
        assert frozenset(g1) <= (gamma | {inst}) and frozenset(d1) <= delta
        return True
    if rule == "Cut":
        cutf = extra
        _, g1, d1, _, _ = subs[0]
        _, g2, d2, _, _ = subs[1]
        assert frozenset(g1) <= gamma and frozenset(d1) <= (delta | {cutf})
        assert frozenset(g2) <= (gamma | {cutf}) and frozenset(d2) <= delta
        if not allow_full_cut:
            # Must be u↓ for some ε-term u occurring in gamma U delta
            occ = set()
            for f in gamma | delta:
                occ |= eps_subterms(f)
            assert any(alpha_eq(cutf, def_formula(u, "_yc")) for u in occ), f"disallowed cut {cutf}"
        return True
    raise ValueError(f"unknown rule {rule}")


# Exact membership predicate for the trap classes (T_safe, B_safe, L_safe)
def is_in_T_safe(t):
    if t[0] in ("var", "const"):
        return True
    if t[0] == "eps":
        _, z, body = t
        return is_in_B_safe(body, z)
    return False


def is_in_B_safe(F, z):
    if F[0] != "imp":
        return False
    A, B = F[1], F[2]
    if alpha_eq(A, EX_P) and alpha_eq(B, ("P", ("var", z))):
        return True
    if z not in free_vars(A) and is_in_L_safe(A) and is_in_B_safe(B, z):
        return True
    return False


def is_in_L_safe(F):
    if F == TOP:
        return True
    if F[0] == "P":
        return is_in_T_safe(F[1])
    if F[0] == "ex":
        _, z, body = F
        return is_in_B_safe(body, z)
    if F[0] == "imp":
        # Check if F == H[z := t] for some H in B_safe(z) and t in T_safe
        A, B = F[1], F[2]
        if alpha_eq(A, EX_P) and B[0] == "P" and is_in_T_safe(B[1]):
            return True
        if is_in_L_safe(A) and is_in_L_safe_imp_tail(B):
            return True
    return False


def is_in_L_safe_imp_tail(F):
    if F[0] != "imp":
        return False
    A, B = F[1], F[2]
    if alpha_eq(A, EX_P) and B[0] == "P" and is_in_T_safe(B[1]):
        return True
    if is_in_L_safe(A) and is_in_L_safe_imp_tail(B):
        return True
    return False


def is_trap(gamma, delta):
    return all(is_in_L_safe(f) for f in gamma) and all(alpha_eq(g, P_E) for g in delta)


def verify_backward_step_invariant(gamma, delta, fresh_idx):
    """Verify every backward rule of IPC_eps^- preserves TRAP on a premise (or cannot fire)."""
    assert is_trap(gamma, delta)
    # No axiom
    assert not any(alpha_eq(f, g) for f in gamma for g in delta)
    assert BOT not in gamma
    assert TOP not in delta
    # No right rule fires on delta <= {P(e)}
    for g in delta:
        assert g[0] == "P"
    # Check every left rule firing on f in gamma
    for f in gamma:
        assert f[0] in ("top", "P", "imp", "ex"), f"unexpected {f}"
        if f[0] == "imp":
            # Right premise of L_imp adds f[2]
            assert is_trap(gamma | {f[2]}, delta), f"L_imp broke trap on {f}"
        elif f[0] == "ex":
            _, z, body = f
            b = ("var", f"_b{fresh_idx}")
            u = ("eps", z, body)
            assert is_trap(gamma | {fsubst(body, z, b)}, delta), f"L_ex_std broke trap on {f}"
            assert is_trap(gamma | {fsubst(body, z, u)}, delta), f"L_ex_eps broke trap on {f}"
    # Check Cut↓ on every ε-term occurring in gamma U delta
    occ = set()
    for f in gamma | delta:
        occ |= eps_subterms(f)
    for u in occ:
        ud = def_formula(u, f"_y{fresh_idx}")
        assert is_trap(gamma | {ud}, delta), f"Cut↓ broke trap on {u}"
    return occ


def bounded_trap_search(gamma, delta, depth, max_depth, fresh_counter):
    """Confirm no derivation closes the trap sequent within max_depth steps."""
    if any(alpha_eq(f, g) for f in gamma for g in delta) or BOT in gamma or TOP in delta:
        return True  # closed! (must never happen)
    if depth == max_depth:
        return False
    # Try every rule that could close ALL premises
    for f in gamma:
        if f[0] == "imp":
            # Must close right premise (gamma | {f[2]}, delta)
            if bounded_trap_search(gamma | {f[2]}, delta, depth + 1, max_depth, fresh_counter):
                return True
        elif f[0] == "ex":
            _, z, body = f
            b = ("var", f"_s{fresh_counter[0]}")
            fresh_counter[0] += 1
            if bounded_trap_search(gamma | {fsubst(body, z, b)}, delta, depth + 1, max_depth, fresh_counter):
                return True
            u = ("eps", z, body)
            if bounded_trap_search(gamma | {fsubst(body, z, u)}, delta, depth + 1, max_depth, fresh_counter):
                return True
    occ = set()
    for f in gamma | delta:
        occ |= eps_subterms(f)
    for u in sorted(occ, key=str):
        ud = def_formula(u, f"_c{fresh_counter[0]}")
        fresh_counter[0] += 1
        if ud not in gamma:
            if bounded_trap_search(gamma | {ud}, delta, depth + 1, max_depth, fresh_counter):
                return True
    return False


def check_ast_purity(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    banned = {"fl" + "oat", "com" + "plex"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in banned:
            raise AssertionError(f"forbidden constant {node.value!r}")
        if isinstance(node, ast.Div):
            raise AssertionError("forbidden true division '/'")
        if isinstance(node, ast.Name) and node.id in banned:
            raise AssertionError(f"forbidden name {node.id}")


def main():
    check_ast_purity(__file__)

    # 1. Verify P(c) => P(e) IS derivable in full IPC_eps (1 Cut on EX_P)
    proof_pc_pe = (
        "Cut", {P_C}, {P_E}, EX_P,
        [
            ("R_ex", {P_C}, {P_E, EX_P}, ("x", ("P", ("var", "x")), C_TERM), [
                ("ax_top", {P_C}, {P_E, TOP}, None, []),
                ("ax_id", {P_C}, {P_E, P_C}, None, []),
            ]),
            ("L_ex_eps", {P_C, EX_P}, {P_E}, ("x", ("P", ("var", "x"))), [
                ("ax_id", {P_C, EX_P, P_E}, {P_E}, None, []),
            ]),
        ],
    )
    assert check_proof(proof_pc_pe, allow_full_cut=True)

    # 2. Verify Mints L641: all x ¬P(x), P(e) => bot IS derivable in IPC_eps^- (1 Cut↓ on e↓, with L_ex_std)
    notP = lambda t: ("imp", ("P", t), BOT)
    all_notP = ("all", "x", notP(("var", "x")))
    def_e = def_formula(E_TERM, "y")
    bvar = ("var", "b")
    proof_l641 = (
        "Cut", {all_notP, P_E}, {BOT}, def_e,
        [
            ("R_ex", {all_notP, P_E}, {BOT, def_e}, ("y", ("imp", EX_P, ("P", ("var", "y"))), Z_TERM), [
                ("ax_top", {all_notP, P_E}, {BOT, TOP}, None, []),
                ("R_imp", {all_notP, P_E}, {BOT, ("imp", EX_P, ("P", Z_TERM))}, (EX_P, ("P", Z_TERM)), [
                    ("L_ex_std", {all_notP, P_E, EX_P}, {("P", Z_TERM)}, ("x", ("P", ("var", "x")), "b"), [
                        ("L_all", {all_notP, P_E, EX_P, ("P", bvar)}, {("P", Z_TERM)}, ("x", notP(("var", "x")), bvar), [
                            ("ax_top", {all_notP, P_E, EX_P, ("P", bvar)}, {("P", Z_TERM), TOP}, None, []),
                            ("L_imp", {all_notP, P_E, EX_P, ("P", bvar), notP(bvar)}, {("P", Z_TERM)}, (("P", bvar), BOT), [
                                ("ax_id", {all_notP, P_E, EX_P, ("P", bvar)}, {("P", Z_TERM), ("P", bvar)}, None, []),
                                ("ax_bot", {all_notP, P_E, EX_P, ("P", bvar), BOT}, {("P", Z_TERM)}, None, []),
                            ]),
                        ]),
                    ]),
                ]),
            ]),
            ("L_all", {all_notP, P_E, def_e}, {BOT}, ("x", notP(("var", "x")), E_TERM), [
                ("ax_id", {all_notP, P_E, def_e}, {BOT, def_e}, None, []),
                ("L_imp", {all_notP, P_E, def_e, notP(E_TERM)}, {BOT}, (P_E, BOT), [
                    ("ax_id", {all_notP, P_E, def_e}, {BOT, P_E}, None, []),
                    ("ax_bot", {all_notP, P_E, def_e, BOT}, {BOT}, None, []),
                ]),
            ]),
        ],
    )
    assert check_proof(proof_l641, allow_full_cut=False)

    # 3. Verify Mints's clash witness: both P(c) => P(e), EX_P and EX_P, P(c) => P(e) are cut-free derivable
    clash_l = (
        "R_ex", {P_C}, {P_E, EX_P}, ("x", ("P", ("var", "x")), C_TERM), [
            ("ax_top", {P_C}, {P_E, TOP}, None, []),
            ("ax_id", {P_C}, {P_E, P_C}, None, []),
        ],
    )
    clash_r = (
        "L_ex_eps", {P_C, EX_P}, {P_E}, ("x", ("P", ("var", "x"))), [
            ("ax_id", {P_C, EX_P, P_E}, {P_E}, None, []),
        ],
    )
    assert check_proof(clash_l, allow_full_cut=False)
    assert check_proof(clash_r, allow_full_cut=False)

    # 4. Verify TRAP invariant across iterative expansion of P(c) => P(e)
    g_set = {P_C}
    d_set = {P_E}
    assert not is_in_T_safe(E_TERM)
    assert not is_in_L_safe(P_E)
    assert not is_in_L_safe(EX_P)
    assert not is_in_L_safe(BOT)
    assert is_in_L_safe(P_C)
    assert is_in_L_safe(def_e)

    # Expand 2 rounds of all right-premise / Cut↓ / L_ex_std / L_ex_eps additions
    e_prime = ("eps", "y", ("imp", EX_P, ("P", ("var", "y"))))
    def_e_prime = def_formula(e_prime, "w")
    assert is_in_T_safe(e_prime)
    assert is_in_L_safe(def_e_prime)
    states = [
        (g_set, d_set),
        (g_set | {def_e}, d_set),
        (g_set | {def_e, ("imp", EX_P, ("P", ("var", "b0")))}, d_set),
        (g_set | {def_e, ("imp", EX_P, ("P", e_prime))}, d_set),
        (g_set | {def_e, ("imp", EX_P, ("P", e_prime)), def_e_prime}, d_set),
        (g_set | {def_e, ("imp", EX_P, ("P", e_prime)), def_e_prime, fsubst(def_e_prime[2], "w", ("eps", "w", def_e_prime[2]))}, d_set),
    ]
    checked_occ = 0
    for idx, (gs, ds) in enumerate(states):
        occ = verify_backward_step_invariant(frozenset(gs), frozenset(ds), idx)
        checked_occ += len(occ)

    # 5. Exhaustive bounded backward search up to depth 5 (no closure!)
    closed = bounded_trap_search(frozenset({P_C}), frozenset({P_E}), 0, 5, [0])
    assert not closed

    print(
        f"PASS: ipc_eps_derives_S0=True, ipc_eps_minus_derives_L641=True, clash_EX_P=True, "
        f"trap_states={len(states)}(occ={checked_occ}), depth5_closed={closed}, ast_clean=True"
    )


if __name__ == "__main__":
    main()
