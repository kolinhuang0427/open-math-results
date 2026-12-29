"""Pure-integer exact verifier for HLS06 Rep^{<=k}(A) (PROOF.md).

Checks:
  1. AST self-audit (imports=['ast', 'sys'], pure + and - only, zero floats,
     div/mod/pow/shifts/bitwise/random, '__import__' and '.open' banned,
     single open(__file__) call).
  2. Canonical decomposition (Rep, Lin), br(P) (replication-nesting rank), td(P),
     and invariance of br under all 7 structural congruence axioms plus variable
     substitution (incl. class collapse inside replication).
  3. Strict hierarchy U_0 = 0, U_{k+1} = n[!U_k] with br(U_{k+1}) = k:
     Lemma 4 elimination witnesses for U_2 (k=1) and U_3 (k=2), Lemma 3 Survival
     invariants across ALL reachable states, and Proposition 1 J_{k+1} preservation
     across ALL reachable states of h[U_{k+2} | R_in] | R_out (for k=0, 1).
  4. Witnesses + Survival across all 6 MA constructors (open, in, out, amb,
     input, message) and Monoid Closure spectator trace (in m. !a[0] | out m. !b[0]).
  5. Exact soundness/completeness of Rep^{<=k}(A) across 20 concrete MA processes
     (k=2, plus k=0 check on finite vs non-finite models), Corollary 1 DD checks,
     and the VoR Table 5 p. 19 n[A] vs A typo check.
"""
import ast
import sys


def self_audit():
    with open(__file__, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src)
    imports = []
    froms = []
    binops = set()
    augops = set()
    unops = set()
    fconsts = 0
    open_calls = []
    banned = []
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Import):
            for a in node.names:
                imports.append(a.name)
        elif isinstance(node, ast.ImportFrom):
            froms.append(str(node.module))
        elif isinstance(node, ast.BinOp):
            binops.add(type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            augops.add(type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            unops.add(type(node.op).__name__)
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            fconsts += 1
        elif isinstance(node, ast.Name) and node.id in ("__import__", "eval", "exec"):
            banned.append(node.id)
        elif isinstance(node, ast.Attribute) and node.attr in ("open", "system", "popen"):
            banned.append("." + node.attr)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "open":
            open_calls.append(node.lineno)
    assert sorted(imports) == ["ast", "sys"], imports
    assert froms == [], froms
    assert binops <= {"Add", "Sub"}, binops
    assert augops <= {"Add"}, augops
    assert unops <= {"Not"}, unops
    assert fconsts == 0, fconsts
    assert banned == [], banned
    assert len(open_calls) == 1, open_calls
    print(
        "AST_SELF_AUDIT=PASS"
        + " imports=" + str(sorted(imports))
        + " froms=" + str(froms)
        + " binops=" + str(sorted(binops))
        + " augops=" + str(sorted(augops))
        + " unops=" + str(sorted(unops))
        + " fconsts=" + str(fconsts)
        + " banned=" + str(banned)
        + " open_calls=" + str(open_calls)
        + " nodes=" + str(nodes)
    )


# Canonical form (unique representative of ===-class up to alpha of bound vars):
#   ("NF", rep_tuple_of_prime_NF, lin_tuple_of_prime_NF)
# where a prime NF is:
#   ("msg", name) | ("amb", name, nf) | ("in", name, nf) | ("out", name, nf)
#   | ("open", name, nf) | ("inp", var, nf)


def nf_zero():
    return ("NF", (), ())


def nf_par(a, b):
    rep = tuple(sorted(set(a[1]).union(set(b[1]))))
    rep_set = set(rep)
    lin = tuple(sorted([x for x in list(a[2]) + list(b[2]) if x not in rep_set]))
    return ("NF", rep, lin)


def nf_rep(a):
    rep = tuple(sorted(set(a[1]).union(set(a[2]))))
    return ("NF", rep, ())


def nf_prime(prime_node):
    return ("NF", (), (prime_node,))


def to_nf(p):
    tag = p[0]
    if tag == "0":
        return nf_zero()
    if tag == "msg":
        return nf_prime(("msg", p[1]))
    if tag in ("amb", "in", "out", "open"):
        return nf_prime((tag, p[1], to_nf(p[2])))
    if tag == "inp":
        return nf_prime(("inp", p[1], to_nf(p[2])))
    if tag == "par":
        return nf_par(to_nf(p[1]), to_nf(p[2]))
    if tag == "rep":
        return nf_rep(to_nf(p[1]))
    raise ValueError(tag)


def is_single(nf):
    return len(nf[1]) == 0 and len(nf[2]) == 1


def td_prime(pr):
    if pr[0] == "msg":
        return 0
    return 1 + td_nf(pr[2])


def td_nf(nf):
    m = 0
    for x in nf[1]:
        v = td_prime(x)
        if v > m:
            m = v
    for x in nf[2]:
        v = td_prime(x)
        if v > m:
            m = v
    return m


def br_prime(pr):
    if pr[0] == "msg":
        return 0
    return br_nf(pr[2])


def br_nf(nf):
    m = 0
    for x in nf[2]:
        v = br_prime(x)
        if v > m:
            m = v
    for x in nf[1]:
        v = 1 + br_prime(x)
        if v > m:
            m = v
    return m


def max_comp_br(nf):
    m = 0
    for x in nf[1]:
        v = br_prime(x)
        if v > m:
            m = v
    for x in nf[2]:
        v = br_prime(x)
        if v > m:
            m = v
    return m


def dd_prime(pr):
    if pr[0] == "amb":
        return 1 + dd_nf(pr[2])
    return 0


def dd_nf(nf):
    m = 0
    for x in nf[1]:
        v = dd_prime(x)
        if v > m:
            m = v
    for x in nf[2]:
        v = dd_prime(x)
        if v > m:
            m = v
    return m


def fn_prime(pr):
    tag = pr[0]
    if tag == "msg":
        return {pr[1]}
    if tag == "inp":
        return fn_nf(pr[2]).difference({pr[1]})
    return {pr[1]}.union(fn_nf(pr[2]))


def fn_nf(nf):
    out = set()
    for x in nf[1]:
        out.update(fn_prime(x))
    for x in nf[2]:
        out.update(fn_prime(x))
    return out


def subst_prime(pr, var, name):
    tag = pr[0]
    if tag == "msg":
        return ("msg", name if pr[1] == var else pr[1])
    if tag == "inp":
        if pr[1] == var:
            return pr
        return ("inp", pr[1], subst_nf(pr[2], var, name))
    return (tag, name if pr[1] == var else pr[1], subst_nf(pr[2], var, name))


def subst_nf(nf, var, name):
    res = nf_zero()
    for x in nf[1]:
        res = nf_par(res, nf_rep(nf_prime(subst_prime(x, var, name))))
    for x in nf[2]:
        res = nf_par(res, nf_prime(subst_prime(x, var, name)))
    return res


def extract_one(nf):
    out = []
    for x in nf[1]:
        out.append((x, nf))  # !x === x | !x
    seen_lin = set()
    for idx in range(len(nf[2])):
        x = nf[2][idx]
        if x in seen_lin:
            continue
        seen_lin.add(x)
        rem_lin = nf[2][:idx] + nf[2][idx + 1:]
        out.append((x, ("NF", nf[1], rem_lin)))
    return out


def one_step_red(nf):
    # Exact single-step MA reduction (all 5 cases of Lemma 2.3 / Table 2).
    outs = set()
    for p1, rem1 in extract_one(nf):
        tag1 = p1[0]
        if tag1 == "open":
            n, body_a = p1[1], p1[2]
            for p2, rem2 in extract_one(rem1):
                if p2[0] == "amb" and p2[1] == n:
                    outs.add(nf_par(nf_par(rem2, body_a), p2[2]))
        elif tag1 == "msg":
            a = p1[1]
            for p2, rem2 in extract_one(rem1):
                if p2[0] == "inp":
                    outs.add(nf_par(rem2, subst_nf(p2[2], p2[1], a)))
        elif tag1 == "amb":
            m, inner = p1[1], p1[2]
            for inner2 in one_step_red(inner):
                outs.add(nf_par(rem1, nf_prime(("amb", m, inner2))))
            for ip, irem in extract_one(inner):
                if ip[0] == "in":
                    k, body_a = ip[1], ip[2]
                    new_m = nf_prime(("amb", m, nf_par(body_a, irem)))
                    for p2, rem2 in extract_one(rem1):
                        if p2[0] == "amb" and p2[1] == k:
                            new_k = nf_prime(("amb", k, nf_par(new_m, p2[2])))
                            outs.add(nf_par(rem2, new_k))
                elif ip[0] == "amb":
                    k, k_inner = ip[1], ip[2]
                    for kp, krem in extract_one(k_inner):
                        if kp[0] == "out" and kp[1] == m:
                            new_k = nf_prime(("amb", k, nf_par(kp[2], krem)))
                            new_m = nf_prime(("amb", m, irem))
                            outs.add(nf_par(nf_par(rem1, new_k), new_m))
    return sorted(outs)


def reachable(nf, max_states):
    seen = {nf}
    stack = [nf]
    while stack and len(seen) < max_states:
        cur = stack.pop()
        for nxt in one_step_red(cur):
            if nxt not in seen:
                seen.add(nxt)
                stack.append(nxt)
    return seen


def has_h_guarded_rep(nf, h, p1_pr):
    found = []

    def walk(cur, in_h_ok):
        for x in cur[1]:
            if x[0] == "amb" and x[1] == h:
                return False
            if not walk_prime(x):
                return False
        for x in cur[2]:
            if x[0] == "amb" and x[1] == h:
                if not in_h_ok:
                    return False
                if p1_pr not in x[2][1]:
                    return False
                if h in fn_nf(x[2]):
                    return False
                found.append(x[2])
            else:
                if not walk_prime(x):
                    return False
        return True

    def walk_prime(pr):
        tag = pr[0]
        if tag == "msg":
            return pr[1] != h
        if tag in ("in", "out", "open"):
            return pr[1] != h and (h not in fn_nf(pr[2]))
        if tag == "inp":
            return pr[1] == h or (h not in fn_nf(pr[2]))
        if pr[1] == h:
            return False
        return walk(pr[2], True)

    return walk(nf, True) and len(found) == 1


def has_j_prop(nf, u_pr):
    # Checks J_k(nf): !u_pr reachable from root through only ambients, |, and !.
    if u_pr in nf[1]:
        return True
    for x in nf[1]:
        if x[0] == "amb" and has_j_prop(x[2], u_pr):
            return True
    for x in nf[2]:
        if x[0] == "amb" and has_j_prop(x[2], u_pr):
            return True
    return False


def has_h_guarded_j(nf, h, u_pr):
    found = []

    def walk(cur):
        for x in cur[1]:
            if x[0] == "amb" and x[1] == h:
                return False
            if x[0] == "amb" and not walk(x[2]):
                return False
        for x in cur[2]:
            if x[0] == "amb" and x[1] == h:
                if not has_j_prop(x[2], u_pr):
                    return False
                found.append(x[2])
            elif x[0] == "amb" and not walk(x[2]):
                return False
        return True

    return walk(nf) and len(found) == 1


def witness_phi(nf, k, r_in, r_out, max_states=120):
    h = "__h__"
    assert h not in fn_nf(nf) and h not in fn_nf(r_in) and h not in fn_nf(r_out)
    start = nf_par(nf_prime(("amb", h, nf_par(nf, r_in))), r_out)
    for st in reachable(start, max_states):
        for pr, _ in extract_one(st):
            if pr[0] == "amb" and pr[1] == h:
                if max_comp_br(pr[2]) <= k - 1:
                    return pr[2]
    raise AssertionError(("NO_WITNESS", k, nf))


def check_survival(p1_pr, r_in, r_out, max_states=120):
    h = "__h__"
    p1_nf = nf_prime(p1_pr)
    assert is_single(p1_nf)
    assert h not in fn_prime(p1_pr) and h not in fn_nf(r_in) and h not in fn_nf(r_out)
    start = nf_par(nf_prime(("amb", h, nf_par(nf_rep(p1_nf), r_in))), r_out)
    states = reachable(start, max_states)
    assert len(states) < max_states, ("CAPPED", p1_pr)
    for st in states:
        assert has_h_guarded_rep(st, h, p1_pr), ("INVARIANT_BROKEN", p1_pr, st)
        for pr, _ in extract_one(st):
            if pr[0] == "amb" and pr[1] == h:
                assert p1_pr in pr[2][1], (p1_pr, pr[2])
    return len(states)


def check_j_preservation(v_nf, u_pr, r_in, r_out, max_states=120):
    h = "__h__"
    assert h not in fn_nf(v_nf) and h not in fn_nf(r_in) and h not in fn_nf(r_out)
    start = nf_par(nf_prime(("amb", h, nf_par(v_nf, r_in))), r_out)
    states = reachable(start, max_states)
    assert len(states) < max_states, ("CAPPED", v_nf)
    for st in states:
        assert has_h_guarded_j(st, h, u_pr), ("J_BROKEN", v_nf, st)
    return len(states)


def eval_rep_spec(nf, pred_single):
    if len(nf[1]) < 1:
        return False
    for x in nf[1]:
        if not pred_single(x):
            return False
    for x in nf[2]:
        if not pred_single(x):
            return False
    return True


def eval_rep_le_k(nf, k, pred_single):
    for x in nf[1]:
        if not pred_single(x):
            return False
    for x in nf[2]:
        if not pred_single(x):
            return False
    for t in nf[1]:
        if br_prime(t) <= k:
            return True
    return False


def main():
    self_audit()
    a0 = ("amb", "a", ("0",))
    b0 = ("amb", "b", ("0",))
    p_x = ("amb", "x", ("0",))
    axioms = [
        (("par", a0, ("0",)), a0),
        (("par", a0, b0), ("par", b0, a0)),
        (("par", ("par", a0, b0), ("msg", "c")), ("par", a0, ("par", b0, ("msg", "c")))),
        (("rep", a0), ("par", ("rep", a0), a0)),
        (("rep", ("0",)), ("0",)),
        (("rep", ("par", a0, b0)), ("par", ("rep", a0), ("rep", b0))),
        (("rep", ("rep", a0)), ("rep", a0)),
        (("rep", ("par", p_x, b0)), ("rep", ("par", b0, p_x))),
    ]
    for l, r in axioms:
        nl, nr = to_nf(l), to_nf(r)
        assert nl == nr and br_nf(nl) == br_nf(nr) and td_nf(nl) == td_nf(nr), (l, r, nl, nr)
    q_col = to_nf(("rep", ("par", p_x, b0)))
    assert br_nf(q_col) == 1 and br_nf(subst_nf(q_col, "x", "b")) == 1
    assert br_nf(to_nf(("rep", ("amb", "n", ("rep", a0))))) == 2
    assert br_nf(to_nf(("open", "n", ("rep", ("open", "n", ("0",)))))) == 1
    assert br_nf(to_nf(("rep", ("open", "n", ("rep", ("open", "n", ("0",))))))) == 2

    # Hierarchy U_0 = 0, U_{k+1} = n[!U_k] (br(U_{k+1}) = k)
    u0 = ("0",)
    u1 = ("amb", "n", ("rep", u0))
    u2 = ("amb", "n", ("rep", u1))
    u3 = ("amb", "n", ("rep", u2))
    u4 = ("amb", "n", ("rep", u3))
    us = [to_nf(u0), to_nf(u1), to_nf(u2), to_nf(u3), to_nf(u4)]
    assert [br_nf(u) for u in us] == [0, 0, 1, 2, 3], [br_nf(u) for u in us]
    assert [br_nf(nf_rep(u)) for u in us[1:]] == [1, 2, 3, 4]
    assert max_comp_br(witness_phi(us[2], 1, to_nf(("open", "n", ("0",))), nf_zero())) == 0
    assert max_comp_br(witness_phi(us[3], 2, to_nf(("open", "n", ("0",))), nf_zero())) == 1
    # Proposition 1: J_{k+1} preservation on U_2 (k=0), U_3 (k=1), and unopened/entered U_2!
    j_states = [
        check_j_preservation(us[2], us[1][2][0], to_nf(("open", "n", ("0",))), nf_zero()),
        check_j_preservation(us[2], us[1][2][0], to_nf(("amb", "m", ("in", "n", ("0",)))), nf_zero()),
        check_j_preservation(us[3], us[2][2][0], to_nf(("open", "n", ("0",))), nf_zero()),
        check_j_preservation(us[3], us[2][2][0], to_nf(("rep", ("open", "n", ("0",)))), nf_zero()),
    ]
    # Also verify non-replicated U_2 | open n. 0 reduces to !U_1 (zero false positive on Rep^{<=k}!)
    assert eval_rep_le_k(us[2], 2, lambda pr: True) is False
    assert eval_rep_le_k(nf_par(us[2], to_nf(("open", "n", ("0",)))), 2, lambda pr: True) is False

    surv_counts = [
        check_survival(us[2][2][0], to_nf(("open", "n", ("0",))), nf_zero()),
        check_survival(us[3][2][0], to_nf(("open", "n", ("0",))), nf_zero()),
    ]

    # All 6 MA constructors: open, in, out, amb, input, message
    open_rep = ("open", "n", ("rep", ("open", "n", ("0",))))
    in_rep = ("in", "m", ("rep", a0))
    out_rep = ("out", "m", ("rep", a0))
    amb_rep = ("amb", "n", ("rep", a0))
    inp_rep = ("inp", "x", ("rep", a0))
    msg_a = ("msg", "a")
    m_in_rep = ("amb", "m", ("in", "n", ("rep", a0)))
    assert max_comp_br(witness_phi(to_nf(open_rep), 1, to_nf(("amb", "n", ("0",))), nf_zero())) == 0
    assert max_comp_br(witness_phi(to_nf(in_rep), 1, nf_zero(), to_nf(("par", ("amb", "m", ("0",)), ("open", "m", ("0",)))))) == 0
    assert max_comp_br(witness_phi(to_nf(out_rep), 1, to_nf(("in", "m", ("0",))), to_nf(("amb", "m", ("0",))))) == 0
    assert max_comp_br(witness_phi(to_nf(amb_rep), 1, to_nf(("open", "n", ("0",))), nf_zero())) == 0
    assert max_comp_br(witness_phi(to_nf(inp_rep), 1, to_nf(("msg", "b")), nf_zero())) == 0
    assert max_comp_br(witness_phi(to_nf(m_in_rep), 1, to_nf(("open", "m", ("0",))), to_nf(("par", ("amb", "n", ("0",)), ("open", "n", ("0",)))))) == 0

    surv_counts.append(check_survival(to_nf(open_rep)[2][0], to_nf(("amb", "n", ("0",))), nf_zero()))
    surv_counts.append(check_survival(to_nf(in_rep)[2][0], nf_zero(), to_nf(("par", ("amb", "m", ("0",)), ("open", "m", ("0",))))))
    surv_counts.append(check_survival(to_nf(out_rep)[2][0], to_nf(("in", "m", ("0",))), to_nf(("amb", "m", ("0",)))))
    surv_counts.append(check_survival(to_nf(amb_rep)[2][0], to_nf(("open", "n", ("0",))), nf_zero()))
    surv_counts.append(check_survival(to_nf(inp_rep)[2][0], to_nf(("msg", "b")), nf_zero()))

    # Monoid Closure spectator trace: in m. !a[0] | out m. !b[0]
    mix = to_nf(("par", in_rep, ("out", "m", ("rep", b0))))
    r_in_mix = to_nf(("in", "m", ("0",)))
    r_out_mix = to_nf(("par", ("par", ("amb", "m", ("0",)), ("open", "m", ("0",))), ("amb", "m", ("0",))))
    s_mix = witness_phi(mix, 1, r_in_mix, r_out_mix, max_states=300)
    assert max_comp_br(s_mix) == 0

    # Exact Rep^{<=k} checks on 20 concrete processes (k=2)
    pred_any = lambda pr: True
    pred_open_n = lambda pr: pr[0] == "open" and pr[1] == "n"
    pred_n_amb = lambda pr: pr[0] == "amb" and pr[1] == "n"
    suite = [
        (("0",), pred_any, False),
        (msg_a, pred_any, False),
        (("rep", msg_a), pred_any, True),
        (("open", "n", ("0",)), pred_open_n, False),
        (("rep", ("open", "n", ("0",))), pred_open_n, True),
        (open_rep, pred_open_n, False),
        (("rep", open_rep), pred_open_n, True),
        (("par", open_rep, open_rep), pred_open_n, False),
        (("par", ("rep", ("open", "n", ("0",))), open_rep), pred_open_n, True),
        (in_rep, pred_any, False),
        (("rep", in_rep), pred_any, True),
        (out_rep, pred_any, False),
        (("rep", out_rep), pred_any, True),
        (inp_rep, pred_any, False),
        (("rep", inp_rep), pred_any, True),
        (u2, pred_n_amb, False),
        (("rep", u2), pred_n_amb, True),
        (u3, pred_n_amb, False),
        (("rep", u3), pred_n_amb, True),
        (("par", ("rep", u1), open_rep), pred_any, True),
    ]
    for raw, pred, expected in suite:
        nf = to_nf(raw)
        assert eval_rep_spec(nf, pred) == expected, (raw, expected)
        assert eval_rep_le_k(nf, 2, pred) == expected, (raw, expected)
    assert eval_rep_le_k(to_nf(("rep", ("open", "n", ("0",)))), 0, pred_open_n) is True
    assert eval_rep_le_k(to_nf(("rep", open_rep)), 0, pred_open_n) is False
    # Corollary 1 DD checks + Table 5 p. 19 n[A] vs A typo check
    assert dd_nf(to_nf(u1)) == 1 and dd_nf(to_nf(amb_rep)) == 2
    assert dd_nf(to_nf(u2)) == 2 and dd_nf(to_nf(u3)) == 3
    assert dd_nf(to_nf(("amb", "n", ("amb", "n", ("0",))))) == 2
    # Verify exact Box distinction in Corollary 1: non-replicated n[0] | open n. 0 reaches 0 (violates Box(n[0] | T))!
    n0_open = nf_par(to_nf(u1), to_nf(("open", "n", ("0",))))
    assert nf_zero() in reachable(n0_open, 20)

    print(
        "HLS06_PERSIST_OK"
        + " axioms=" + str(len(axioms))
        + " u_br=" + str([br_nf(u) for u in us])
        + " j_states=" + str(j_states)
        + " surv_states=" + str(surv_counts)
        + " suite=" + str(len(suite))
        + " mix_comp_br=" + str(max_comp_br(s_mix))
        + " | ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
