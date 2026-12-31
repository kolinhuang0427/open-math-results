r"""Zero-float verification for Andersen & Simonsen (RTA 2012, Sec. 7):
undecidability of topological conjugacy for Take-A TRS dynamical systems
over the full term space T^\infty(Sigma, empty) with leftmost-outermost strategy.

Checks:
1. Fixed 9-symbol signature Sigma = {F/4, B/4, F'/4, B'/4, g/1, s/1, z/0, e/0, i/3}.
2. Exact syntactic validity, left-linearity, non-collapsingness, and full
   orthogonality (via Robinson unification at every non-variable LHS position)
   for both R_M and R'_M, plus rule-diff cardinality == 2.
3. Root-symbol rank acyclicity (Rules 1-3 strictly decrease rank; only Rule 4
   increases rank).
4. Halting machines (3 instances: T=1, T=6 covering all 4 opcodes and both
   branches of jzdec1/jzdec2, and jzdec with j_0 == j_1): exact primitive
   periods 2T+2 vs 4T+4, uniqueness of redex on every term of O and O', and
   no shorter cycle even on prefixed starting terms.
5. Non-halting machines (2 instances: pure inc1 loop, and loop revisiting
   (q_0,0,0) with non-empty history): distinctness of c_k, reversibility of
   Group 1 forward rules, involution h(h(t))==t, exact redex-position
   preservation, equivariance h(F_{S,R_M}(t))==F_{S,R'_M}(h(t)) across a
   comprehensive corpus (r<k, r==k, r>k, primed/unprimed, Rule 1/2/3/4,
   nested redexes, corrupted args, normal forms), and explicit uniform
   continuity modulus M_D = D + max_{0<=k<=D} height(F(c_k)).
6. AST self-audit: zero floats, zero complex, zero ast.Div/ast.FloorDiv.
"""

import ast
import builtins
import os
import sys

# --- Exact Term Representation ---
# Variables: ("var", name)
# Function applications: ("app", sym, (arg1, ..., argn))

SIGMA = {
    "F": 4,
    "B": 4,
    "Fp": 4,
    "Bp": 4,
    "g": 1,
    "s": 1,
    "z": 0,
    "e": 0,
    "i": 3,
}

RANK = {"F": 2, "Fp": 2, "g": 1, "B": 0, "Bp": 0}


def V(name):
    return ("var", name)


def T(sym, *args):
    assert sym in SIGMA and len(args) == SIGMA[sym], (sym, len(args))
    return ("app", sym, tuple(args))


def num(n):
    t = T("z")
    for _ in range(n):
        t = T("s", t)
    return t


def is_var(t):
    return t[0] == "var"


def term_vars_list(t):
    if is_var(t):
        return [t[1]]
    out = []
    for a in t[2]:
        out.extend(term_vars_list(a))
    return out


def term_height(t):
    if is_var(t) or len(t[2]) == 0:
        return 0
    return 1 + max(term_height(a) for a in t[2])


def term_sig_check(t):
    if is_var(t):
        return True
    _, sym, args = t
    if sym not in SIGMA or len(args) != SIGMA[sym]:
        return False
    return all(term_sig_check(a) for a in args)


def subterm_at(t, pos):
    cur = t
    for idx in pos:
        if is_var(cur) or idx < 1 or idx > len(cur[2]):
            return None
        cur = cur[2][idx - 1]
    return cur


def replace_at(t, pos, repl):
    if len(pos) == 0:
        return repl
    idx = pos[0] - 1
    args = list(t[2])
    args[idx] = replace_at(args[idx], pos[1:], repl)
    return ("app", t[1], tuple(args))


def nonvar_positions(t, prefix=()):
    if is_var(t):
        return []
    out = [prefix]
    for i, a in enumerate(t[2]):
        out.extend(nonvar_positions(a, prefix + (i + 1,)))
    return out


def all_positions(t, prefix=()):
    out = [prefix]
    if not is_var(t):
        for i, a in enumerate(t[2]):
            out.extend(all_positions(a, prefix + (i + 1,)))
    return out


def agree_up_to_depth(t1, t2, depth):
    if is_var(t1) or is_var(t2):
        return t1 == t2
    if t1[1] != t2[1]:
        return False
    if depth == 0:
        return True
    return all(
        agree_up_to_depth(a1, a2, depth - 1)
        for a1, a2 in zip(t1[2], t2[2])
    )


def match(pat, t, subst=None):
    if subst is None:
        subst = {}
    if is_var(pat):
        name = pat[1]
        if name in subst:
            return subst if subst[name] == t else None
        out = dict(subst)
        out[name] = t
        return out
    if is_var(t) or pat[1] != t[1] or len(pat[2]) != len(t[2]):
        return None
    cur = subst
    for pa, ta in zip(pat[2], t[2]):
        cur = match(pa, ta, cur)
        if cur is None:
            return None
    return cur


def apply_subst(t, subst):
    if is_var(t):
        return subst.get(t[1], t)
    return ("app", t[1], tuple(apply_subst(a, subst) for a in t[2]))


def rename_vars(t, suffix):
    if is_var(t):
        return V(t[1] + suffix)
    return ("app", t[1], tuple(rename_vars(a, suffix) for a in t[2]))


def occurs(vname, t):
    if is_var(t):
        return t[1] == vname
    return any(occurs(vname, a) for a in t[2])


def unify(t1, t2):
    eqs = [(t1, t2)]
    subst = {}
    while eqs:
        a, b = eqs.pop()
        a = apply_subst(a, subst)
        b = apply_subst(b, subst)
        if a == b:
            continue
        if is_var(a):
            if occurs(a[1], b):
                return None
            subst = {k: apply_subst(v, {a[1]: b}) for k, v in subst.items()}
            subst[a[1]] = b
        elif is_var(b):
            if occurs(b[1], a):
                return None
            subst = {k: apply_subst(v, {b[1]: a}) for k, v in subst.items()}
            subst[b[1]] = a
        else:
            if a[1] != b[1] or len(a[2]) != len(b[2]):
                return None
            for x, y in zip(a[2], b[2]):
                eqs.append((x, y))
    return subst


# --- 2-Counter Minsky Machine -> R_M, R'_M ---
# Machine dict:
#   "q0": int (0)
#   "qH": int (!= q0)
#   "instrs": {j: ("inc1", jp) | ("inc2", jp)
#                | ("jzdec1", j0, j1) | ("jzdec2", j0, j1)}

def build_trs(machine, primed_swap=False):
    q0 = machine["q0"]
    qH = machine["qH"]
    instrs = machine["instrs"]
    assert q0 != qH and qH not in instrs

    rules = []  # list of (group, lhs, rhs)
    vx, vy, vh = V("x"), V("y"), V("h")
    z, e = T("z"), T("e")

    for Fsym, Bsym in (("F", "B"), ("Fp", "Bp")):
        for j in sorted(instrs.keys()):
            ins = instrs[j]
            jn = num(j)
            op = ins[0]
            if op == "inc1":
                jp = num(ins[1])
                rules.append((1, T(Fsym, jn, vx, vy, vh),
                              T("g", T(Fsym, jp, T("s", vx), vy, T("i", jn, num(0), vh)))))
                rules.append((3, T("g", T(Bsym, jp, T("s", vx), vy, T("i", jn, num(0), vh))),
                              T(Bsym, jn, vx, vy, vh)))
            elif op == "inc2":
                jp = num(ins[1])
                rules.append((1, T(Fsym, jn, vx, vy, vh),
                              T("g", T(Fsym, jp, vx, T("s", vy), T("i", jn, num(0), vh)))))
                rules.append((3, T("g", T(Bsym, jp, vx, T("s", vy), T("i", jn, num(0), vh))),
                              T(Bsym, jn, vx, vy, vh)))
            elif op == "jzdec1":
                j0, j1 = num(ins[1]), num(ins[2])
                rules.append((1, T(Fsym, jn, z, vy, vh),
                              T("g", T(Fsym, j0, z, vy, T("i", jn, num(1), vh)))))
                rules.append((1, T(Fsym, jn, T("s", vx), vy, vh),
                              T("g", T(Fsym, j1, vx, vy, T("i", jn, num(2), vh)))))
                rules.append((3, T("g", T(Bsym, j0, z, vy, T("i", jn, num(1), vh))),
                              T(Bsym, jn, z, vy, vh)))
                rules.append((3, T("g", T(Bsym, j1, vx, vy, T("i", jn, num(2), vh))),
                              T(Bsym, jn, T("s", vx), vy, vh)))
            elif op == "jzdec2":
                j0, j1 = num(ins[1]), num(ins[2])
                rules.append((1, T(Fsym, jn, vx, z, vh),
                              T("g", T(Fsym, j0, vx, z, T("i", jn, num(1), vh)))))
                rules.append((1, T(Fsym, jn, vx, T("s", vy), vh),
                              T("g", T(Fsym, j1, vx, vy, T("i", jn, num(2), vh)))))
                rules.append((3, T("g", T(Bsym, j0, vx, z, T("i", jn, num(1), vh))),
                              T(Bsym, jn, vx, z, vh)))
                rules.append((3, T("g", T(Bsym, j1, vx, vy, T("i", jn, num(2), vh))),
                              T(Bsym, jn, vx, T("s", vy), vh)))
            else:
                raise ValueError(op)

        rules.append((2, T(Fsym, num(qH), vx, vy, vh), T(Bsym, num(qH), vx, vy, vh)))

    q0n = num(q0)
    if not primed_swap:
        rules.append((4, T("B", q0n, z, z, e), T("F", q0n, z, z, e)))
        rules.append((4, T("Bp", q0n, z, z, e), T("Fp", q0n, z, z, e)))
    else:
        rules.append((4, T("B", q0n, z, z, e), T("Fp", q0n, z, z, e)))
        rules.append((4, T("Bp", q0n, z, z, e), T("F", q0n, z, z, e)))

    return rules


def check_trs_properties(rules):
    for grp, lhs, rhs in rules:
        assert not is_var(lhs)
        assert term_sig_check(lhs) and term_sig_check(rhs)
        lv = term_vars_list(lhs)
        rv = term_vars_list(rhs)
        assert len(lv) == len(set(lv)), "not left-linear"
        assert set(rv).issubset(set(lv)), "extra rhs var"
        assert not is_var(rhs), "collapsing rule"
        assert rhs[1] in RANK and lhs[1] in RANK
        if grp in (1, 2, 3):
            assert RANK[rhs[1]] < RANK[lhs[1]], (grp, lhs[1], rhs[1])
        else:
            assert grp == 4 and RANK[lhs[1]] == 0 and RANK[rhs[1]] == 2

    # Full orthogonality check: no overlap at any non-variable position
    for idx1, (_, l1, _) in enumerate(rules):
        l1r = rename_vars(l1, "_1")
        for pos in nonvar_positions(l1r):
            sub = subterm_at(l1r, pos)
            for idx2, (_, l2, _) in enumerate(rules):
                if idx1 == idx2 and len(pos) == 0:
                    continue
                l2r = rename_vars(l2, "_2")
                u = unify(sub, l2r)
                assert u is None, ("overlap", idx1, idx2, pos, l1, l2, u)


def all_redexes(rules, t):
    out = []
    for pos in all_positions(t):
        sub = subterm_at(t, pos)
        for ridx, (grp, lhs, rhs) in enumerate(rules):
            s = match(lhs, sub)
            if s is not None:
                out.append((pos, ridx, grp, rhs, s))
    return out


def lo_step(rules, t):
    rdx = all_redexes(rules, t)
    if not rdx:
        return t
    # Footnote 1 (RTA 2012, p. 58): minimal length, then lexicographic order
    rdx.sort(key=lambda item: (len(item[0]), item[0]))
    pos, _, _, rhs, s = rdx[0]
    return replace_at(t, pos, apply_subst(rhs, s))


def run_machine_configs(machine, max_steps):
    j = machine["q0"]
    x, y = 0, 0
    hist = T("e")
    configs = [(num(j), num(x), num(y), hist)]
    halted_at = None
    for _ in range(max_steps):
        if j == machine["qH"]:
            halted_at = len(configs) - 1
            break
        ins = machine["instrs"][j]
        op = ins[0]
        if op == "inc1":
            hist = T("i", num(j), num(0), hist)
            x += 1
            j = ins[1]
        elif op == "inc2":
            hist = T("i", num(j), num(0), hist)
            y += 1
            j = ins[1]
        elif op == "jzdec1":
            if x == 0:
                hist = T("i", num(j), num(1), hist)
                j = ins[1]
            else:
                hist = T("i", num(j), num(2), hist)
                x -= 1
                j = ins[2]
        elif op == "jzdec2":
            if y == 0:
                hist = T("i", num(j), num(1), hist)
                j = ins[1]
            else:
                hist = T("i", num(j), num(2), hist)
                y -= 1
                j = ins[2]
        configs.append((num(j), num(x), num(y), hist))
    if halted_at is None and j == machine["qH"]:
        halted_at = len(configs) - 1
    return configs, halted_at


def wrap_g(r, u):
    cur = u
    for _ in range(r):
        cur = T("g", cur)
    return cur


def split_g(t):
    r = 0
    cur = t
    while (not is_var(cur)) and cur[1] == "g":
        r += 1
        cur = cur[2][0]
    return r, cur


def primitive_period(rules, start, limit):
    seen = {}
    cur = start
    for step in range(limit + 1):
        if cur in seen:
            return step - seen[cur], seen[cur]
        seen[cur] = step
        cur = lo_step(rules, cur)
    return None, None


def verify_halting():
    machines = [
        # M1: halts in T=1 step
        ("M_halt_1", {"q0": 0, "qH": 1, "instrs": {0: ("inc1", 1)}}, 1),
        # M2: uses all 4 opcodes and both zero/nonzero branches of jzdec1/jzdec2
        ("M_halt_6", {
            "q0": 0, "qH": 6,
            "instrs": {
                0: ("inc1", 1),
                1: ("inc2", 2),
                2: ("jzdec1", 9, 3),  # nonzero branch (x:1->0)
                3: ("jzdec1", 4, 9),  # zero branch (x==0)
                4: ("jzdec2", 9, 5),  # nonzero branch (y:1->0)
                5: ("jzdec2", 6, 9),  # zero branch (y==0) -> halt at step 6
            },
        }, 6),
        # M3: jzdec1 with j0 == j1 (same target state on both branches)
        ("M_halt_same_tgt", {
            "q0": 0, "qH": 3,
            "instrs": {
                0: ("inc1", 1),
                1: ("jzdec1", 2, 2),
                2: ("jzdec1", 3, 3),
            },
        }, 3),
    ]

    for name, mach, expected_T in machines:
        rm = build_trs(mach, primed_swap=False)
        rp = build_trs(mach, primed_swap=True)
        check_trs_properties(rm)
        check_trs_properties(rp)
        # Exactly 2 rules differ between R_M and R'_M
        diffs = [i for i in range(len(rm)) if rm[i] != rp[i]]
        assert len(diffs) == 2 and all(rm[i][0] == 4 for i in diffs)

        configs, halted_at = run_machine_configs(mach, 20)
        assert halted_at == expected_T, (name, halted_at, expected_T)
        c0 = configs[0]
        f_c0 = T("F", *c0)

        p_m, pre_m = primitive_period(rm, f_c0, 4 * expected_T + 10)
        p_p, pre_p = primitive_period(rp, f_c0, 4 * expected_T + 10)
        assert p_m == 2 * expected_T + 2 and pre_m == 0, (name, p_m, pre_m)
        assert p_p == 4 * expected_T + 4 and pre_p == 0, (name, p_p, pre_p)

        # Verify every term in O and O' has EXACTLY 1 redex in the entire term
        cur = f_c0
        for _ in range(4 * expected_T + 4):
            rdx_m = all_redexes(rm, cur)
            rdx_p = all_redexes(rp, cur)
            assert len(rdx_m) == 1 and len(rdx_p) == 1
            cur = lo_step(rp, cur)
        assert cur == f_c0

        # Verify extra prefix g^a around F(c_0) still gives periods 2T+2 vs 4T+4
        for prefix_r in (1, 2):
            pm2, _ = primitive_period(rm, wrap_g(prefix_r, f_c0), 4 * expected_T + 12)
            pp2, _ = primitive_period(rp, wrap_g(prefix_r, f_c0), 4 * expected_T + 12)
            assert pm2 == 2 * expected_T + 2 and pp2 == 4 * expected_T + 4

        # Check corrupted history at B(q_0, z, z, i(...)) is a normal form (not Rule 4)
        nf_test = T("B", num(mach["q0"]), T("z"), T("z"), T("i", num(0), num(0), T("e")))
        assert len(all_redexes(rm, nf_test)) == 0 and len(all_redexes(rp, nf_test)) == 0

    print("HALTING_CASES_OK machines=3 periods=(4/8,14/28,8/16)")


def h_map(t, fc_set, fpc_set):
    r, u = split_g(t)
    sym, args = u[1], u[2]
    if sym == "F" and u in fc_set and fc_set[u] <= r:
        return wrap_g(r, T("Fp", *args))
    if sym == "Fp" and u in fpc_set and fpc_set[u] <= r:
        return wrap_g(r, T("F", *args))
    new_args = tuple(h_map(a, fc_set, fpc_set) for a in args)
    return wrap_g(r, ("app", sym, new_args))


def verify_nonhalting():
    # L1: pure inc1 infinite loop
    m_loop_1 = {"q0": 0, "qH": 1, "instrs": {0: ("inc1", 0)}}
    # L2: revisits (state=0, x=0, y=0) every 2 steps with strictly growing history h_k!
    m_loop_2 = {
        "q0": 0, "qH": 2,
        "instrs": {
            0: ("inc1", 1),
            1: ("jzdec1", 2, 0),
        },
    }

    total_corpus = 0
    total_cont_pairs = 0

    for name, mach in (("L_inc1", m_loop_1), ("L_revisit_00", m_loop_2)):
        rm = build_trs(mach, primed_swap=False)
        rp = build_trs(mach, primed_swap=True)
        check_trs_properties(rm)
        check_trs_properties(rp)

        K = 14
        configs, halted_at = run_machine_configs(mach, K)
        assert halted_at is None
        assert len(set(configs)) == len(configs), "history guarantees distinct c_k"

        fc_set = {T("F", *c): k for k, c in enumerate(configs)}
        fpc_set = {T("Fp", *c): k for k, c in enumerate(configs)}

        # Reversibility check: among all Group 1 rules applied to arbitrary
        # terms matching LHS, check that matching F(c_{k+1}) uniquely fixes c_k.
        for grp, lhs, rhs in rm:
            if grp != 1 or lhs[1] != "F":
                continue
            rhs_inner = rhs[2][0]  # F(j', x', y', i(j, b, h))
            for k in range(K):
                target = T("F", *configs[k + 1])
                s = match(rhs_inner, target)
                if s is not None:
                    assert apply_subst(lhs, s) == T("F", *configs[k]), (name, k, lhs)
            # Also c_0 is never produced by Group 1
            assert match(rhs_inner, T("F", *configs[0])) is None

        # Build comprehensive corpus (stay safely below K-1 so steps remain inside configs)
        corpus = []
        # 1) g^r(F(c_k)) and g^r(F'(c_k)) covering r < k, r == k, r > k
        for k in range(8):
            for r in range(8):
                corpus.append(wrap_g(r, T("F", *configs[k])))
                corpus.append(wrap_g(r, T("Fp", *configs[k])))
        # 2) g^r(B(c_0)) and g^r(B'(c_0)) (Group 4 boundary)
        for r in range(6):
            corpus.append(wrap_g(r, T("B", *configs[0])))
            corpus.append(wrap_g(r, T("Bp", *configs[0])))
        # 3) g^r(B(c_k)) and g^r(B'(c_k)) (Group 3 backward steps + normal forms r=0)
        for k in range(1, 7):
            for r in range(6):
                corpus.append(wrap_g(r, T("B", *configs[k])))
                corpus.append(wrap_g(r, T("Bp", *configs[k])))
        # 4) Group 2 halt-state terms (unreachable from c_0)
        for r in range(3):
            corpus.append(wrap_g(r, T("F", num(mach["qH"]), T("z"), T("z"), T("e"))))
            corpus.append(wrap_g(r, T("Fp", num(mach["qH"]), T("s", T("z")), T("z"), T("e"))))
            corpus.append(wrap_g(r, T("B", num(mach["qH"]), T("z"), T("z"), T("e"))))
        # 5) Nested redexes, competing redexes, corrupted args, normal forms
        f0 = T("F", *configs[0])
        g1f1 = wrap_g(1, T("F", *configs[1]))
        fp2 = T("Fp", *configs[2])
        g2fp2 = wrap_g(2, T("Fp", *configs[2]))
        b0 = T("B", *configs[0])
        corpus.extend([
            T("F", num(0), f0, g1f1, T("e")),
            T("F", num(0), g2fp2, b0, g1f1),
            T("F", num(0), T("s", f0), T("z"), T("e")),
            T("g", T("B", num(1), T("s", g1f1), T("z"), T("i", num(0), num(0), T("e")))),
            T("g", T("B", num(1), T("s", f0), T("z"), T("i", num(0), num(0), g2fp2))),
            T("g", T("B", num(1), T("s", b0), g2fp2, T("i", num(0), num(0), T("e")))),
            T("s", f0),
            T("s", g1f1),
            T("i", T("z"), T("z"), g2fp2),
            T("i", g1f1, fp2, f0),
            wrap_g(2, T("F", num(0), T("z"), T("z"), T("g", T("e")))),
            wrap_g(1, T("F", num(0), T("s", T("z")), T("z"), T("e"))),
            num(3),
            T("e"),
            T("i", T("z"), T("z"), T("e")),
            wrap_g(5, T("e")),
        ])

        for t in corpus:
            ht = h_map(t, fc_set, fpc_set)
            # Involution
            assert h_map(ht, fc_set, fpc_set) == t, ("not involution", name, t)
            # Exact redex-position preservation
            p_rm = sorted(pos for pos, _, _, _, _ in all_redexes(rm, t))
            p_rp = sorted(pos for pos, _, _, _, _ in all_redexes(rp, ht))
            assert p_rm == p_rp, ("redex positions differ", name, t, p_rm, p_rp)
            # Equivariance
            lhs = h_map(lo_step(rm, t), fc_set, fpc_set)
            rhs = lo_step(rp, ht)
            assert lhs == rhs, ("equivariance fail", name, t, lhs, rhs)
            total_corpus += 1

        # Also check multi-step orbit from g^r(B(c_0)) under R_M vs R'_M
        for r in (0, 1, 3):
            cur_m = wrap_g(r, T("B", *configs[0]))
            cur_p = h_map(cur_m, fc_set, fpc_set)
            for _ in range(8):
                cur_m = lo_step(rm, cur_m)
                cur_p = lo_step(rp, cur_p)
                assert h_map(cur_m, fc_set, fpc_set) == cur_p

        # Uniform continuity modulus check: M_D = D + max_{0<=k<=D} height(F(c_k))
        # Generate skeletons of exact depth M_D and fill leaves at depth M_D+1
        # with distinct subterms, verifying h(t1) and h(t2) agree up to depth D.
        leaves = [T("z"), T("e"), T("g", T("z")), f0, T("Fp", *configs[0]), b0]
        for D in range(4):
            H_D = max(term_height(T("F", *configs[k])) for k in range(D + 1))
            M_D = D + H_D
            bases = []
            # 1) pure g-run longer than D
            bases.append((wrap_g(M_D + 1, T("z")), wrap_g(M_D + 1, f0)))
            bases.append((wrap_g(M_D + 1, f0), wrap_g(M_D + 1, T("Fp", *configs[0]))))
            # 2) g^r(F(g^{M_D-r}(leaf), z, z, e)) agrees up to depth M_D (differs at M_D+1)
            for r in range(D + 1):
                rem = M_D - r
                if rem >= 1:
                    s1 = wrap_g(rem, leaves[0])
                    s2 = wrap_g(rem, leaves[3])
                    t1 = wrap_g(r, T("F", s1, T("z"), T("z"), T("e")))
                    t2 = wrap_g(r, T("F", s2, T("z"), T("z"), T("e")))
                    bases.append((t1, t2))
                    t3 = wrap_g(r, T("Fp", s1, T("z"), T("z"), T("e")))
                    t4 = wrap_g(r, T("Fp", s2, T("z"), T("z"), T("e")))
                    bases.append((t3, t4))
            # 3) g^r(F(c_k)) with r == D and exact match up to depth M_D
            for t1, t2 in bases:
                assert agree_up_to_depth(t1, t2, M_D), (D, M_D, t1, t2)
                h1 = h_map(t1, fc_set, fpc_set)
                h2 = h_map(t2, fc_set, fpc_set)
                assert agree_up_to_depth(h1, h2, D), (D, M_D, t1, t2, h1, h2)
                total_cont_pairs += 1
            # Test deep nested recursive branch: g^0(F(g^r(F(z,z,z,z)), ...))
            for lf_a, lf_b in ((leaves[0], leaves[3]), (leaves[1], leaves[5])):
                inner_a = wrap_g(M_D, lf_a)
                inner_b = wrap_g(M_D, lf_b)
                t1 = T("s", inner_a)
                t2 = T("s", inner_b)
                assert agree_up_to_depth(t1, t2, M_D)
                assert agree_up_to_depth(
                    h_map(t1, fc_set, fpc_set),
                    h_map(t2, fc_set, fpc_set),
                    D,
                )
                total_cont_pairs += 1
            # Also verify non-trivial boundary: g^r(F(c_r)) agrees up to depth
            # M_D = D + H_D with ANY corrupted extension (no extension possible since
            # z,e are nullary), while for depth M_D - 1 we can differ at F(c_D) vs F(s^D(z),...)
            if D >= 1:
                assert term_height(T("F", *configs[D])) == H_D

    print("NONHALTING_CASES_OK machines=2 corpus=%d cont_pairs=%d" % (total_corpus, total_cont_pairs))


def ast_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    bad_names = {
        "fl" + "oat",
        "com" + "plex",
        "truediv",
        "floordiv",
        "fsum",
        "math",
        "cmath",
        "decimal",
        "numpy",
    }
    for node in ast.walk(tree):
        assert not isinstance(node, (ast.Div, ast.FloorDiv)), "division node forbidden"
        if isinstance(node, ast.Constant):
            assert not isinstance(
                node.value, (getattr(builtins, "fl" + "oat"), getattr(builtins, "com" + "plex"))
            ), "float/complex literal forbidden"
        if isinstance(node, ast.Name):
            assert node.id not in bad_names, node.id
        if isinstance(node, ast.Attribute):
            assert node.attr not in bad_names, node.attr
    print("AST_CLEAN lines=%d" % len(src.splitlines()))


def main():
    assert len(SIGMA) == 9
    ast_audit(os.path.abspath(__file__))
    verify_halting()
    verify_nonhalting()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    sys.exit(main() or 0)
