r"""Exact zero-float verifier for devries-fscd2016.18-strict-rootactive.

Implements a capture-free de Bruijn untyped lambda-calculus engine with exact
single-step beta-reduction and head reduction to verify:
1. Omega reduces exclusively to Omega and is a root beta-redex;
2. Closure of S_Omega = {Omega A_1 ... A_r : r >= 1} under all beta-reduction steps;
3. Footnote 7 witnesses (lam x. Omega, lam x. Omega x) are not rootactive;
4. Lemma 2 (closed substitution lifts head reduction step-by-step) across a suite of
   unary and binary candidate definitions F (including de Vries's strict encodings of
   Z, S^+, U_i^p, id, bottom, and non-trivial redex wrappers);
5. Every non-trivial candidate F maps Omega (or (0, Omega)) to an abstraction, a
   neutral term, or S_Omega, never a rootactive term.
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


# --- De Bruijn lambda terms ---
# ("V", idx)        0-based de Bruijn index
# ("F", name)       free named variable (cannot be captured!)
# ("L", body)       lambda abstraction
# ("A", fn, arg)    application
def V(i):
    return ("V", i)


def F(name):
    return ("F", name)


def L(body):
    return ("L", body)


def A(fn, arg):
    return ("A", fn, arg)


def apps(fn, args):
    res = fn
    for arg in args:
        res = A(res, arg)
    return res


def lams(n, body):
    res = body
    for _ in range(n):
        res = L(res)
    return res


def shift(t, d, cutoff=0):
    k = t[0]
    if k == "F":
        return t
    if k == "V":
        return V(t[1] + d) if t[1] >= cutoff else t
    if k == "L":
        return L(shift(t[1], d, cutoff + 1))
    return A(shift(t[1], d, cutoff), shift(t[2], d, cutoff))


def subst_idx(t, idx, val):
    k = t[0]
    if k == "F":
        return t
    if k == "V":
        return val if t[1] == idx else t
    if k == "L":
        return L(subst_idx(t[1], idx + 1, shift(val, 1)))
    return A(subst_idx(t[1], idx, val), subst_idx(t[2], idx, val))


def subst_free(t, mapping):
    # Simultaneous substitution for named free variables with CLOSED terms.
    k = t[0]
    if k == "F":
        return mapping[t[1]] if t[1] in mapping else t
    if k == "V":
        return t
    if k == "L":
        return L(subst_free(t[1], mapping))
    return A(subst_free(t[1], mapping), subst_free(t[2], mapping))


def is_root_redex(t):
    return t[0] == "A" and t[1][0] == "L"


def contract(redex):
    assert is_root_redex(redex)
    return shift(subst_idx(redex[1][1], 0, shift(redex[2], 1)), -1)


def all_one_step_beta(t):
    out = []
    if is_root_redex(t):
        out.append(contract(t))
    k = t[0]
    if k == "L":
        for b in all_one_step_beta(t[1]):
            out.append(L(b))
    elif k == "A":
        for f1 in all_one_step_beta(t[1]):
            out.append(A(f1, t[2]))
        for a1 in all_one_step_beta(t[2]):
            out.append(A(t[1], a1))
    return out


def head_step(t):
    # Returns one head-reduction step, or None if t is in head normal form.
    if t[0] == "L":
        nxt = head_step(t[1])
        return None if nxt is None else L(nxt)
    # Peel application spine: t = h a_1 ... a_r
    spine = []
    cur = t
    while cur[0] == "A":
        spine.append(cur[2])
        cur = cur[1]
    spine.reverse()
    if cur[0] == "L" and spine:
        red = contract(A(cur, spine[0]))
        return apps(red, spine[1:])
    return None


def head_reduce(t, max_steps=200):
    cur = t
    steps = 0
    while steps < max_steps:
        nxt = head_step(cur)
        if nxt is None:
            return cur, steps
        cur = nxt
        steps += 1
    return None, steps


def split_hnf(t):
    k = 0
    cur = t
    while cur[0] == "L":
        k += 1
        cur = cur[1]
    args = []
    while cur[0] == "A":
        args.append(cur[2])
        cur = cur[1]
    args.reverse()
    return k, cur, args


# --- Standard combinators from FSCD 2016 ---
I_TERM = L(V(0))
K_TERM = L(L(V(1)))
T_TERM = K_TERM
F_TERM = L(L(V(0)))
PAIR = L(L(L(apps(V(0), [V(2), V(1)]))))
ZERO_TEST = L(A(V(0), T_TERM))
SUCC = L(apps(PAIR, [T_TERM, V(0)]))
PRED = L(apps(PAIR, [F_TERM, V(0)]))
W_OMEGA = L(A(V(0), V(0)))
OMEGA = A(W_OMEGA, W_OMEGA)
THETA_HALF = L(L(A(V(0), apps(V(1), [V(1), V(0)]))))
THETA = A(THETA_HALF, THETA_HALF)
L_COMB = L(A(THETA, L(L(L(apps(A(ZERO_TEST, V(0)), [A(V(3), V(1)), apps(V(2), [A(PRED, V(0)), A(SUCC, V(1))])]))))))


def numeral(n):
    cur = I_TERM
    for _ in range(n):
        cur = L(apps(V(0), [F_TERM, shift(cur, 1)]))
    return cur


def is_in_S_omega(t):
    # Check whether t = Omega A_1 ... A_r with r >= 1.
    spine = []
    c = t
    while c[0] == "A":
        if c == OMEGA:
            return len(spine) >= 1
        spine.append(c[2])
        c = c[1]
    return False


def main():
    ast_self_audit(os.path.abspath(__file__))
    print("AST_SELF_AUDIT=PASS")

    # 1. Verify Omega has unique 1-step beta-reduct Omega itself and is a root redex.
    assert is_root_redex(OMEGA)
    reducts = all_one_step_beta(OMEGA)
    assert reducts == [OMEGA], "unexpected Omega reducts"
    print("OMEGA_UNIQUE_REDUCT=PASS")

    # 2. Verify S_Omega closure under 1-step beta-reduction and no root redexes.
    sample_args = [I_TERM, K_TERM, T_TERM, F_TERM, OMEGA, numeral(0), numeral(1), A(I_TERM, I_TERM)]
    checked_s_omega = 0
    for r in (1, 2, 3):
        for i in range(len(sample_args)):
            args = [sample_args[(i + j) % len(sample_args)] for j in range(r)]
            t = apps(OMEGA, args)
            assert is_in_S_omega(t)
            assert not is_root_redex(t)
            for nxt in all_one_step_beta(t):
                assert is_in_S_omega(nxt), "escaped S_Omega"
                assert not is_root_redex(nxt), "reached root redex from S_Omega"
                checked_s_omega += 1
    # Also verify Footnote 7 examples are not rootactive.
    assert L(OMEGA)[0] == "L"
    assert not any(is_root_redex(t) for t in all_one_step_beta(L(OMEGA)))
    assert L(A(OMEGA, V(0)))[0] == "L"
    assert not any(is_root_redex(t) for t in all_one_step_beta(L(A(OMEGA, V(0)))))
    # Verify THETA K weak-head-reduces to an abstraction (K (THETA K) -> lam y. THETA K).
    cur_tk = A(THETA, K_TERM)
    for _ in range(10):
        if cur_tk[0] == "L":
            break
        cur_tk = head_step(cur_tk)
        assert cur_tk is not None
    assert cur_tk[0] == "L"
    print("S_OMEGA_CLOSURE=PASS transitions=" + str(checked_s_omega))

    # 3. Verify numerals 0..5 are distinct normal abstractions (hence not in R).
    nums = [numeral(n) for n in range(6)]
    for i in range(len(nums)):
        assert nums[i][0] == "L"
        assert head_step(nums[i]) is None
        for j in range(i + 1, len(nums)):
            assert nums[i] != nums[j]
    # Note: numeral(0) is in NF; numeral(n+1) is a lam-abstraction (head normal form, not root redex).
    print("NUMERALS_CHECK=PASS count=" + str(len(nums)))

    # 4. Verify strict encodings of id and bottom behave as stated.
    # F_id = lam x. x
    f_id = I_TERM
    for n in range(6):
        h, _ = head_reduce(A(f_id, nums[n]))
        assert h == nums[n]
    assert head_step(A(f_id, OMEGA)) == OMEGA
    # F_bot_p = lam x_1..x_p. Omega
    for p in (1, 2, 3):
        fb = lams(p, OMEGA)
        cur_num = apps(fb, [nums[0]] * p)
        cur_om = apps(fb, [OMEGA] * p)
        for step_idx in range(p):
            if step_idx == p - 1:
                assert is_root_redex(cur_num)
                assert is_root_redex(cur_om)
            cur_num = head_step(cur_num)
            cur_om = head_step(cur_om)
        assert cur_num == OMEGA and cur_om == OMEGA and is_root_redex(OMEGA)
    print("SUFFICIENCY_ID_AND_BOT=PASS")

    # 5. Verify Lemma 2 (head-reduction lifting) + all 4 subcases on diverse candidate terms F.
    z_strict = L(apps(L_COMB, [L(numeral(0)), numeral(0), V(0)]))
    s_strict = L(apps(L_COMB, [SUCC, numeral(0), V(0)]))
    candidates = [
        ("id", 1, I_TERM, "id"),
        ("const_0_naive", 1, L(numeral(0)), "abs"),
        ("const_0_strict", 1, z_strict, "s_omega"),
        ("succ_strict", 1, s_strict, "s_omega"),
        ("zero_test", 1, ZERO_TEST, "s_omega"),
        ("if_zero_x", 1, L(apps(A(ZERO_TEST, V(0)), [numeral(0), numeral(1)])), "s_omega"),
        ("redex_wrap_abs", 1, L(A(L(L(V(1))), V(0))), "abs"),
        ("redex_wrap_s_omega", 1, L(A(L(A(V(0), I_TERM)), V(0))), "s_omega"),
        ("open_free_head", 1, L(A(F("g"), V(0))), "neutral"),
        ("proj_2_1", 2, L(L(V(1))), "proj_kill"),
        ("proj_2_2", 2, L(L(V(0))), "proj_kill"),
        ("wrap_proj_2_1", 2, L(L(A(L(V(0)), V(1)))), "proj_kill"),
        ("binary_apply", 2, L(L(A(V(1), V(0)))), "s_omega"),
        ("bot_1", 1, L(OMEGA), "diverges"),
        ("bot_2", 2, lams(2, OMEGA), "diverges"),
    ]

    lifted_checks = 0
    for name, p, F_term, expected in candidates:
        xs = ["x_" + str(i) for i in range(p)]
        M = apps(F_term, [F(x) for x in xs])
        H, steps = head_reduce(M, max_steps=100)
        if expected == "diverges":
            assert H is None, name + " unexpectedly reached hnf"
            continue
        assert H is not None, name + " failed to reach hnf"
        # Verify step-by-step lifting under sigma_Omega and under numeral substitutions (Lemma 2).
        subs = [{x: OMEGA for x in xs}, {x: nums[i % 3] for i, x in enumerate(xs)}]
        if p >= 2:
            for i in range(p):
                s = {x: OMEGA for x in xs}
                s[xs[i]] = nums[0]
                subs.append(s)
        for sub in subs:
            cur_m = M
            cur_sm = subst_free(M, sub)
            for _ in range(steps):
                nxt_m = head_step(cur_m)
                nxt_sm = head_step(cur_sm)
                assert nxt_m is not None and nxt_sm is not None
                assert nxt_sm == subst_free(nxt_m, sub), "Lemma 2 lift failed on " + name
                cur_m = nxt_m
                cur_sm = nxt_sm
                lifted_checks += 1
            assert cur_sm == subst_free(H, sub)

        k, head, args = split_hnf(H)
        sigma_om = {x: OMEGA for x in xs}
        h_om = subst_free(H, sigma_om)
        if expected == "abs":
            assert k >= 1 and h_om[0] == "L"
        elif expected == "neutral":
            assert k == 0 and head[0] == "F" and head[1] not in xs
        elif expected == "s_omega":
            assert k == 0 and head[0] == "F" and head[1] in xs and len(args) >= 1
            assert is_in_S_omega(h_om)
        elif expected == "id":
            assert p == 1 and k == 0 and head == F(xs[0]) and len(args) == 0
        elif expected == "proj_kill":
            assert p >= 2 and k == 0 and head[0] == "F" and head[1] in xs and len(args) == 0
            s_kill = {x: OMEGA for x in xs}
            s_kill[head[1]] = nums[0]
            assert subst_free(H, s_kill) == nums[0]
            assert nums[0][0] == "L"
        else:
            raise AssertionError("unknown expected kind")

    print("LEMMA2_AND_CLASSIFICATION=PASS candidates=" + str(len(candidates)) + " lifted_steps=" + str(lifted_checks))

    # 6. Double-check de Vries's strict Z and strict S^+ on Omega reach S_Omega in finitely many head steps.
    for label, fn_term in (("z_strict", z_strict), ("s_strict", s_strict)):
        cur = A(fn_term, OMEGA)
        hit = False
        for _ in range(30):
            if is_in_S_omega(cur):
                hit = True
                break
            nxt = head_step(cur)
            assert nxt is not None
            cur = nxt
        assert hit, label + " did not reach S_Omega"
        assert is_in_S_omega(head_step(cur))
    print("DEVRIES_STRICT_Z_S_ON_OMEGA_IN_S_OMEGA=PASS")
    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
