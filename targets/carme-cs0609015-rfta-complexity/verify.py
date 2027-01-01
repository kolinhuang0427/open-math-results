"""Exact zero-float pure-integer AST-audited verifier for ALL 6/6
EXPTIME-completeness reductions of targets/carme-cs0609015-rfta-complexity
(arXiv:cs/0609015v1, dlt03.tex L172-174, L505-555, L838-871, L893).

Cases verified (exact subset construction + exact pair-reachability / R_rev):
  Case 1: ↑-RFTA membership (A_6^- and A_6, binary & unary, m=2 & m=3).
  Case 2: ↑-prime / ↑-composite residual (binary & unary, univ & non-univ).
  Case 3: ↓-RFTA membership (fixed: NO qT(z) -> z rule! binary & unary, univ & non-univ).
  Case 4: ↓-prime / ↓-composite residual (binary & unary, univ & non-univ).
  Case 5: Canonical ↓-RFTA membership (exact R_rev checker! unary + binary + projection-rule binary,
          also verifying A is ALWAYS a valid ↓-RFTA even in NO-instances!).
  Case 6: Canonical ↑-RFTA membership (A_6^- and A_6, verifying ALL 5 conditions of Theorem theorem_can_asc).
"""
import ast
import signal
from collections import deque

signal.alarm(25)


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Float literal forbidden: {node.value}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Div, ast.FloorDiv)):
            raise AssertionError(f"Division operator forbidden: {type(node.op).__name__}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            raise AssertionError("float() call forbidden")


# ============================================================
# Bottom-up (↑-FTA) exact engine
# ============================================================
def bu_check(sig, Q, Q_f, rules, target_state_for_case2=None):
    """Exact analysis of a ↑-FTA A = (Q, sig, Q_f, rules).
    Tracks empty set in R iff some ground term has NO accepting run!
    Returns dict with R_list, is_rfta, distinct, prime, sat, is_can,
    is_trimmed, char_S, missing_q, sat_errs, comp_of_target.
    """
    Q = list(Q)
    Q_f = set(Q_f)
    rules = set(rules)
    rmap = {}
    unary_by_arg = {}
    binary_left = {}
    binary_right = {}
    by_ar = {0: [], 1: [], 2: []}
    for sym, ar in sig.items():
        by_ar[ar].append(sym)
    for sym, args, dst in rules:
        rmap.setdefault((sym, args), set()).add(dst)
        if len(args) == 1:
            unary_by_arg.setdefault((sym, args[0]), set()).add(dst)
        elif len(args) == 2:
            binary_left.setdefault((sym, args[0]), []).append((args[1], dst))
            binary_right.setdefault((sym, args[1]), []).append((args[0], dst))

    # Reachable subsets R (including frozenset() if any ground term reaches empty set!)
    R = set()
    R_list = []
    for sym in by_ar[0]:
        st = frozenset(rmap.get((sym, ()), ()))
        if st not in R:
            R.add(st)
            R_list.append(st)
    idx = 0
    while idx < len(R_list):
        S = R_list[idx]
        idx += 1
        for sym in by_ar[1]:
            ns = set()
            for x in S:
                ns.update(rmap.get((sym, (x,)), ()))
            fs = frozenset(ns)
            if fs not in R:
                R.add(fs)
                R_list.append(fs)
        for j in range(idx):
            T = R_list[j]
            pairs = [(S, T)] if j == idx - 1 else [(S, T), (T, S)]
            for A, B in pairs:
                for sym in by_ar[2]:
                    ns = set()
                    for x in A:
                        for y in B:
                            ns.update(rmap.get((sym, (x, y)), ()))
                    fs = frozenset(ns)
                    if fs not in R:
                        R.add(fs)
                        R_list.append(fs)

    # Trimmed check: reachable AND co-accessible
    reach = set().union(*R_list) if R_list else set()
    coacc = set(Q_f)
    changed = True
    while changed:
        changed = False
        for sym, args, dst in rules:
            if dst in coacc:
                for a in args:
                    if a not in coacc:
                        coacc.add(a)
                        changed = True
    is_trimmed = (reach == set(Q)) and (coacc == set(Q))

    # Exact context inclusion C_x <= C_{Y_fs}
    inc_cache = {}
    R_nonempty = [S for S in R_list if S]

    def ctx_subset(x, Y_fs):
        key = (x, Y_fs)
        if key in inc_cache:
            return inc_cache[key]
        if x in Y_fs:
            inc_cache[key] = True
            return True
        if x in Q_f and Y_fs.isdisjoint(Q_f):
            inc_cache[key] = False
            return False
        seen = {(x, Y_fs)}
        dq = deque([(x, Y_fs)])
        while dq:
            p, T = dq.popleft()
            for sym in by_ar[1]:
                p_outs = unary_by_arg.get((sym, p), ())
                if not p_outs:
                    continue
                t_outs = set()
                for t in T:
                    t_outs.update(unary_by_arg.get((sym, t), ()))
                t_fs = frozenset(t_outs)
                for p2 in p_outs:
                    if p2 in t_fs:
                        continue
                    if p2 in Q_f and t_fs.isdisjoint(Q_f):
                        inc_cache[key] = False
                        return False
                    st = (p2, t_fs)
                    if st not in seen:
                        seen.add(st)
                        dq.append(st)
            for sym in by_ar[2]:
                bl = binary_left.get((sym, p))
                if bl:
                    for A in R_nonempty:
                        p_outs = {dst for y, dst in bl if y in A}
                        if not p_outs:
                            continue
                        t_outs = set()
                        for t in T:
                            for y, dst in binary_left.get((sym, t), ()):
                                if y in A:
                                    t_outs.add(dst)
                        t_fs = frozenset(t_outs)
                        for p2 in p_outs:
                            if p2 in t_fs:
                                continue
                            if p2 in Q_f and t_fs.isdisjoint(Q_f):
                                inc_cache[key] = False
                                return False
                            st = (p2, t_fs)
                            if st not in seen:
                                seen.add(st)
                                dq.append(st)
                br = binary_right.get((sym, p))
                if br:
                    for A in R_nonempty:
                        p_outs = {dst for x2, dst in br if x2 in A}
                        if not p_outs:
                            continue
                        t_outs = set()
                        for t in T:
                            for x2, dst in binary_right.get((sym, t), ()):
                                if x2 in A:
                                    t_outs.add(dst)
                        t_fs = frozenset(t_outs)
                        for p2 in p_outs:
                            if p2 in t_fs:
                                continue
                            if p2 in Q_f and t_fs.isdisjoint(Q_f):
                                inc_cache[key] = False
                                return False
                            st = (p2, t_fs)
                            if st not in seen:
                                seen.add(st)
                                dq.append(st)
        inc_cache[key] = True
        return True

    def res_sub(X, Y):
        return all(ctx_subset(x, Y) for x in X)

    def res_eq(X, Y):
        return res_sub(X, Y) and res_sub(Y, X)

    char_S = {}
    missing_q = []
    for q in Q:
        fq = frozenset([q])
        found = next((S for S in R_list if res_eq(fq, S)), None)
        if found is None:
            missing_q.append(q)
        else:
            char_S[q] = found
    is_rfta = not missing_q

    distinct = all(
        not res_eq(frozenset([Q[i]]), frozenset([Q[j]]))
        for i in range(len(Q))
        for j in range(i + 1, len(Q))
    )

    def is_composite(S_fs):
        sm = set()
        for T in R_list:
            if res_sub(T, S_fs) and not res_sub(S_fs, T):
                sm.update(T)
        return res_sub(S_fs, frozenset(sm))

    prime = all(not is_composite(frozenset([q])) for q in Q)

    sat_errs = []
    if is_rfta:
        for sym in by_ar[0]:
            S = frozenset(rmap.get((sym, ()), ()))
            for q in Q:
                in_d = (sym, (), q) in rules
                should = ctx_subset(q, S)
                if in_d != should:
                    sat_errs.append((sym, (), q, in_d, should))
        for sym in by_ar[1]:
            for q1 in Q:
                S = frozenset(d for t in char_S[q1] for d in rmap.get((sym, (t,)), ()))
                for q in Q:
                    in_d = (sym, (q1,), q) in rules
                    should = ctx_subset(q, S)
                    if in_d != should:
                        sat_errs.append((sym, (q1,), q, in_d, should))
        for sym in by_ar[2]:
            for q1 in Q:
                for q2 in Q:
                    S = frozenset(
                        d
                        for t1 in char_S[q1]
                        for t2 in char_S[q2]
                        for d in rmap.get((sym, (t1, t2)), ())
                    )
                    for q in Q:
                        in_d = (sym, (q1, q2), q) in rules
                        should = ctx_subset(q, S)
                        if in_d != should:
                            sat_errs.append((sym, (q1, q2), q, in_d, should))
    sat = is_rfta and (not sat_errs)
    is_can = is_rfta and distinct and prime and sat
    comp_tgt = None
    if target_state_for_case2 is not None:
        sym_t = target_state_for_case2
        S_t = frozenset(rmap.get((sym_t, ()), ()))
        comp_tgt = is_composite(S_t)
    return {
        "nQ": len(Q),
        "nR": len(R_list),
        "trimmed": is_trimmed,
        "rfta": is_rfta,
        "distinct": distinct,
        "prime": prime,
        "sat": sat,
        "can": is_can,
        "missing": missing_q,
        "sat_errs": sat_errs,
        "comp_tgt": comp_tgt,
    }


# ============================================================
# Top-down (↓-FTA) exact engine via R_rev!
# ============================================================
def td_check(sig, Q, I, rules, target_ctx_sym=None):
    """Exact analysis of a ↓-FTA A = (Q, sig, I, rules) using reversed subset
    construction R_rev = { {q in Q : t in L_q} : t in T(sig) }!
    Handles arbitrary arities 0, 1, 2 with ZERO recursion!
    """
    Q = list(Q)
    I = set(I)
    rules = set(rules)
    rmap = {}
    rev_map = {}
    by_ar = {0: [], 1: [], 2: []}
    for sym, ar in sig.items():
        by_ar[ar].append(sym)
    for q, sym, args in rules:
        rmap.setdefault((q, sym), []).append(args)
        rev_map.setdefault((sym, args), set()).add(q)

    # 1. Exact R_rev (sets of states accepting a common ground tree t in T(sig))
    R_rev = set()
    R_rev_list = []
    for sym in by_ar[0]:
        st = frozenset(rev_map.get((sym, ()), ()))
        if st not in R_rev:
            R_rev.add(st)
            R_rev_list.append(st)
    idx = 0
    while idx < len(R_rev_list):
        U = R_rev_list[idx]
        idx += 1
        for sym in by_ar[1]:
            nu = set()
            for a in U:
                nu.update(rev_map.get((sym, (a,)), ()))
            fs = frozenset(nu)
            if fs not in R_rev:
                R_rev.add(fs)
                R_rev_list.append(fs)
        for j in range(idx):
            V = R_rev_list[j]
            pairs = [(U, V)] if j == idx - 1 else [(U, V), (V, U)]
            for A, B in pairs:
                for sym in by_ar[2]:
                    nu = set()
                    for a in A:
                        for b in B:
                            nu.update(rev_map.get((sym, (a, b)), ()))
                    fs = frozenset(nu)
                    if fs not in R_rev:
                        R_rev.add(fs)
                        R_rev_list.append(fs)

    live = set().union(*R_rev_list) if R_rev_list else set()

    # 2. Exact reachable top-down state-sets R_td (including frozenset() if reachable!)
    R_td = {frozenset(q for q in I if q in live)}
    R_td_list = list(R_td)
    idx = 0
    while idx < len(R_td_list):
        S = R_td_list[idx]
        idx += 1
        for sym in by_ar[1]:
            ns = set()
            for q in S:
                for (a1,) in rmap.get((q, sym), ()):
                    if a1 in live:
                        ns.add(a1)
            fs = frozenset(ns)
            if fs not in R_td:
                R_td.add(fs)
                R_td_list.append(fs)
        for sym in by_ar[2]:
            for U in R_rev_list:
                ns0 = set()
                ns1 = set()
                for q in S:
                    for a1, a2 in rmap.get((q, sym), ()):
                        if a1 in live and a2 in U:
                            ns0.add(a1)
                        if a2 in live and a1 in U:
                            ns1.add(a2)
                for ns in (ns0, ns1):
                    fs = frozenset(ns)
                    if fs not in R_td:
                        R_td.add(fs)
                        R_td_list.append(fs)

    reach = set().union(*R_td_list) if R_td_list else set()
    is_trimmed = (reach == set(Q)) and (live == set(Q))

    # Exact inclusion L_S <= L_T iff no U in R_rev hits S and misses T!
    def lang_sub(S, T):
        for U in R_rev_list:
            if not U.isdisjoint(S) and U.isdisjoint(T):
                return False
        return True

    def lang_eq(S, T):
        return lang_sub(S, T) and lang_sub(T, S)

    # Check I == {q : L_q <= L(A)}
    I_fs = frozenset(I)
    I_exact = all((q in I) == lang_sub(frozenset([q]), I_fs) for q in Q)

    missing_q = []
    for q in Q:
        fq = frozenset([q])
        if not any(lang_eq(fq, S) for S in R_td_list):
            missing_q.append(q)
    is_rfta = not missing_q

    distinct = all(
        not lang_eq(frozenset([Q[i]]), frozenset([Q[j]]))
        for i in range(len(Q))
        for j in range(i + 1, len(Q))
    )

    def is_composite(S_fs):
        sm = set()
        for T in R_td_list:
            if lang_sub(T, S_fs) and not lang_sub(S_fs, T):
                sm.update(T)
        return lang_sub(S_fs, frozenset(sm))

    prime = all(not is_composite(frozenset([q])) for q in Q)

    # Exact saturation (Theorem theorem_can_des):
    # q(f) -> f(r_1, ..., r_k) iff for ALL U_1, ..., U_k in R_rev with r_i in U_i,
    # q is in rev_image(f, U_1, ..., U_k)!
    by_state_rev = {q: [U for U in R_rev_list if q in U] for q in Q}
    sat_errs = []
    if is_rfta:
        # Arity 0 automatic by definition of L_q
        for sym in by_ar[1]:
            # Precompute rev_image(sym, U) for all U in R_rev_list
            img1 = {}
            for U in R_rev_list:
                nu = set()
                for a in U:
                    nu.update(rev_map.get((sym, (a,)), ()))
                img1[U] = nu
            for r1 in Q:
                common = set(Q)
                for U1 in by_state_rev[r1]:
                    common.intersection_update(img1[U1])
                for q in Q:
                    in_d = (q, sym, (r1,)) in rules
                    should = q in common
                    if in_d != should:
                        sat_errs.append((q, sym, (r1,), in_d, should))
        for sym in by_ar[2]:
            img2 = {}
            for U1 in R_rev_list:
                for U2 in R_rev_list:
                    nu = set()
                    for a in U1:
                        for b in U2:
                            nu.update(rev_map.get((sym, (a, b)), ()))
                    img2[(U1, U2)] = nu
            for r1 in Q:
                u1s = by_state_rev[r1]
                for r2 in Q:
                    u2s = by_state_rev[r2]
                    common = set(Q)
                    for U1 in u1s:
                        for U2 in u2s:
                            common.intersection_update(img2[(U1, U2)])
                            if not common:
                                break
                        if not common:
                            break
                    for q in Q:
                        in_d = (q, sym, (r1, r2)) in rules
                        should = q in common
                        if in_d != should:
                            sat_errs.append((q, sym, (r1, r2), in_d, should))
    sat = is_rfta and (not sat_errs)
    is_can = is_rfta and I_exact and distinct and prime and sat

    comp_tgt = None
    if target_ctx_sym is not None:
        # Context target_ctx_sym(diamond)
        S_t = frozenset(a1 for q in I for (a1,) in rmap.get((q, target_ctx_sym), ()) if a1 in live)
        comp_tgt = is_composite(S_t)
    return {
        "nQ": len(Q),
        "nR_rev": len(R_rev_list),
        "nR_td": len(R_td_list),
        "trimmed": is_trimmed,
        "I_exact": I_exact,
        "rfta": is_rfta,
        "distinct": distinct,
        "prime": prime,
        "sat": sat,
        "can": is_can,
        "missing": missing_q,
        "sat_errs": sat_errs,
        "comp_tgt": comp_tgt,
    }


# ============================================================
# Builders for Cases 1-6
# ============================================================
def build_a6_minimal(F_sig, DFTAs):
    """Streamlined A_6^- closing BOTH Case 1 (↑-RFTA) and Case 6 (Canonical ↑-RFTA)!"""
    Q_D = []
    F_bad = []
    delta_D = []
    for i, (Q_i, Qf_i, d_i) in enumerate(DFTAs):
        qf_set = set(Qf_i)
        for q in Q_i:
            Q_D.append(("D", i, q))
            if q not in qf_set:
                F_bad.append(("D", i, q))
        for (sym, args), dst in d_i.items():
            delta_D.append((sym, tuple(("D", i, a) for a in args), ("D", i, dst)))
    q_ok = ("ok",)
    q_T = ("T",)
    q_acc = ("acc",)
    Q_0 = Q_D + [q_ok]
    Q = Q_0 + [q_T, q_acc]
    Q_f = {q_acc}
    sig = dict(F_sig)
    sig["chk"] = 1
    sig["p_acc"] = 0
    for q in Q_0:
        sig[("d", q)] = 0
    for q in Q_0 + [q_T]:
        sig[("u", q)] = 1
    rules = set(delta_D)
    for q in F_bad:
        rules.add(("chk", (q,), q_ok))
    rules.add(("chk", (q_ok,), q_ok))
    for sym, ar in F_sig.items():
        if ar == 1:
            rules.add((sym, (q_ok,), q_ok))
        elif ar == 2:
            for q in Q_0:
                rules.add((sym, (q_ok, q), q_ok))
                rules.add((sym, (q, q_ok), q_ok))
    for sym, ar in F_sig.items():
        rules.add((sym, (q_T,) * ar, q_T))
    rules.add(("chk", (q_T,), q_T))
    for q in Q_0:
        rules.add((("d", q), (), q))
    rules.add(("p_acc", (), q_acc))
    for q in Q_0 + [q_T]:
        rules.add((("u", q), (q,), q_acc))
    return sig, Q, Q_f, rules


def build_case2(F_sig, B_Q, B_Qf, B_rules):
    """Case 2: ↑-prime / ↑-composite residual b^{-1} L(A)."""
    qT = ("T",)
    q1 = ("1",)
    q2 = ("2",)
    qB = ("B",)
    qacc = ("acc",)
    Q = [("B", q) for q in B_Q] + [qT, q1, q2, qB, qacc]
    Q_f = {qacc}
    sig = dict(F_sig)
    sig["a1"] = 0
    sig["a2"] = 0
    sig["b"] = 0
    sig["h1"] = 1
    sig["h2"] = 1
    sig["f"] = 2
    rules = set()
    for sym, args, dst in B_rules:
        rules.add((sym, tuple(("B", a) for a in args), ("B", dst)))
    for sym, ar in F_sig.items():
        rules.add((sym, (qT,) * ar, qT))
    rules.add(("a1", (), q1))
    rules.add(("a2", (), q2))
    rules.add(("b", (), qB))
    rules.add(("h1", (q1,), qacc))
    rules.add(("h2", (q2,), qacc))
    rules.add(("h1", (qB,), qacc))
    rules.add(("h2", (qB,), qacc))
    rules.add(("f", (qB, qT), qacc))
    for qf in B_Qf:
        rules.add(("f", (q1, ("B", qf)), qacc))
        rules.add(("f", (q2, ("B", qf)), qacc))
    return sig, Q, Q_f, rules


def build_case3(F_sig, B_Q, B_I, B_rules):
    """Case 3: ↓-RFTA membership (FIXED: NO qT(z) -> z!)."""
    q0 = ("0",)
    qT = ("T",)
    qB = ("B",)
    Q = [q0, qT, qB] + [("B", q) for q in B_Q]
    I = {q0}
    sig = dict(F_sig)
    sig["$"] = 1
    sig["$_top"] = 1
    sig["z"] = 0
    for q in B_Q:
        sig[("$", q)] = 1
    rules = set()
    for q, sym, args in B_rules:
        rules.add((("B", q), sym, tuple(("B", a) for a in args)))
        if q in B_I:
            rules.add((qB, sym, tuple(("B", a) for a in args)))
    for sym, ar in F_sig.items():
        rules.add((qT, sym, (qT,) * ar))
    rules.add((qB, "z", ()))  # ONLY qB has z!
    rules.add((q0, "$", (qT,)))
    rules.add((q0, "$", (qB,)))
    rules.add((q0, "$_top", (qT,)))
    for q in B_Q:
        rules.add((q0, ("$", q), (("B", q),)))
    return sig, Q, I, rules


def build_case4(F_sig, B_Q, B_I, B_rules):
    """Case 4: ↓-prime / ↓-composite residual $_B(diamond)^{-1} L(A)."""
    q0 = ("0",)
    qT = ("T",)
    q1 = ("1",)
    q2 = ("2",)
    qB = ("B",)
    Q = [q0, qT, q1, q2, qB] + [("B", q) for q in B_Q]
    I = {q0}
    sig = dict(F_sig)
    sig["$_1"] = 1
    sig["$_2"] = 1
    sig["$_B"] = 1
    sig["g0"] = 1
    sig["e1"] = 0
    sig["e2"] = 0
    rules = set()
    for q, sym, args in B_rules:
        rules.add((("B", q), sym, tuple(("B", a) for a in args)))
    for q in B_I:
        rules.add((q1, "g0", (("B", q),)))
        rules.add((q2, "g0", (("B", q),)))
    for sym, ar in F_sig.items():
        rules.add((qT, sym, (qT,) * ar))
    rules.add((q1, "e1", ()))
    rules.add((q2, "e2", ()))
    rules.add((qB, "e1", ()))
    rules.add((qB, "e2", ()))
    rules.add((qB, "g0", (qT,)))
    rules.add((q0, "$_1", (q1,)))
    rules.add((q0, "$_2", (q2,)))
    rules.add((q0, "$_B", (qB,)))
    return sig, Q, I, rules


def build_case5(F_sig, DFTAs):
    """Case 5: Canonical ↓-RFTA membership (ALL arities 0, 1, 2, including mixed
    saturated rules q(g) -> g(r_1, ..., r_k) for r_j in Q_i U {q_T}!)."""
    Q_D = []
    I_B = []
    rules_B = []
    qT = ("T",)
    for i, (Q_i, Qf_i, d_i) in enumerate(DFTAs):
        qf_set = set(Qf_i)
        for q in Q_i:
            Q_D.append(("D", i, q))
            if q not in qf_set:
                I_B.append(("D", i, q))
        for (sym, args), dst in d_i.items():
            rules_B.append((("D", i, dst), sym, tuple(("D", i, a) for a in args)))
        # Saturated mixed rules for all arity 1 & 2 symbols!
        for sym, ar in F_sig.items():
            if ar == 1:
                for q in Q_i:
                    if all(d_i[(sym, (s,))] == q for s in Q_i):
                        rules_B.append((("D", i, q), sym, (qT,)))
            elif ar == 2:
                opts = list(Q_i) + [None]  # None represents qT
                for r1 in opts:
                    for r2 in opts:
                        if r1 is not None and r2 is not None:
                            continue  # already added
                        s1s = Q_i if r1 is None else [r1]
                        s2s = Q_i if r2 is None else [r2]
                        vals = {d_i[(sym, (s1, s2))] for s1 in s1s for s2 in s2s}
                        if len(vals) == 1:
                            q = next(iter(vals))
                            t1 = qT if r1 is None else ("D", i, r1)
                            t2 = qT if r2 is None else ("D", i, r2)
                            rules_B.append((("D", i, q), sym, (t1, t2)))
    sig = dict(F_sig)
    sig["p0"] = 0
    sig["pB"] = 0
    sig["ptop"] = 0
    sig["w"] = 1
    sig["$"] = 1
    sig["$_T"] = 1
    sig["$_B"] = 1
    sig["$_top"] = 1
    for q in Q_D:
        sig[("p", q)] = 0
        sig[("$", q)] = 1
    q0 = ("0",)
    qB = ("B",)
    qtop = ("top",)
    Q = [q0, qT, qB, qtop] + Q_D
    I = {q0}
    rules = set(rules_B)
    for q in Q_D:
        rules.add((q, ("p", q), ()))
    for sym, ar in F_sig.items():
        rules.add((qT, sym, (qT,) * ar))
    rules.add((qB, "pB", ()))
    rules.add((qB, "ptop", ()))
    for qi in I_B:
        rules.add((qB, "w", (qi,)))
    rules.add((qtop, "ptop", ()))
    rules.add((qtop, "w", (qT,)))
    for qi in I_B:
        rules.add((qtop, "w", (qi,)))
    rules.add((q0, "p0", ()))
    rules.add((q0, "$_T", (qT,)))
    rules.add((q0, "$_B", (qB,)))
    rules.add((q0, "$_top", (qtop,)))
    rules.add((q0, "$", (qB,)))  # omits q0($) -> $(qtop)
    for q in Q_D:
        rules.add((q0, ("$", q), (q,)))
    return sig, Q, I, rules


def main():
    ast_self_audit(__file__)
    print("AST_SELF_AUDIT=PASS")

    # Alphabets
    F_un = {"c0": 0, "u": 1}
    F_bin = {"c0": 0, "c1": 0, "g": 2}

    # Unary DFTAs
    du_e = {("c0", ()): 0, ("u", (0,)): 1, ("u", (1,)): 0}
    du_3 = {("c0", ()): 0, ("u", (0,)): 1, ("u", (1,)): 2, ("u", (2,)): 0}
    du_ge1 = {("c0", ()): 0, ("u", (0,)): 1, ("u", (1,)): 1}
    du_only0 = {("c0", ()): 0, ("u", (0,)): 1, ("u", (1,)): 1}

    # Binary DFTAs
    d_even = {("c0", ()): 0, ("c1", ()): 1}
    d_mod3 = {("c0", ()): 0, ("c1", ()): 1}
    d_proj_r = {("c0", ()): 0, ("c1", ()): 1}  # right-projection: g(a,b) = b (triggers mixed q(g)->g(qT,r)!)
    for a in (0, 1):
        for b in (0, 1):
            d_even[("g", (a, b))] = a ^ b
            d_proj_r[("g", (a, b))] = b
    for a in (0, 1, 2):
        for b in (0, 1, 2):
            d_mod3[("g", (a, b))] = (a + b) % 3

    # --- Cases 1 & 6: A_6^- ---
    for name, F_sig, dftas, exp in [
        ("m2_bin_DISJ", F_bin, [([0, 1], [0], d_even), ([0, 1], [1], dict(d_even))], False),
        ("m2_bin_INT", F_bin, [([0, 1], [0], d_even), ([0, 1, 2], [0], d_mod3)], True),
        ("m2_un_DISJ", F_un, [([0, 1], [0], du_e), ([0, 1], [1], dict(du_e))], False),
        ("m2_un_INT", F_un, [([0, 1], [0], du_e), ([0, 1, 2], [0], du_3)], True),
        ("m3_un_DISJ", F_un, [([0, 1], [0], du_e), ([0, 1, 2], [1], dict(du_3)), ([0, 1, 2], [2], dict(du_3))], False),
        ("m3_un_INT", F_un, [([0, 1], [0], du_e), ([0, 1, 2], [0], du_3), ([0, 1], [1], du_ge1)], True),
    ]:
        r = bu_check(*build_a6_minimal(F_sig, dftas))
        assert r["trimmed"] and r["distinct"] and r["prime"]
        assert r["rfta"] == exp and r["can"] == exp
        print(f"[C1/C6 {name:12s}] |Q|={r['nQ']:2d} |R|={r['nR']:3d} trim={r['trimmed']} exp={exp!s:5s} rfta={r['rfta']!s:5s} can={r['can']!s:5s} sat={r['sat']!s:5s} miss={r['missing']}")

    # --- Regression tests for sibling-quantified td_check (arity 2) ---
    # 1. dlt03.tex L750 3-state canonical ↓-RFTA for {f(a,b), f(b,a)}
    r_ce1 = td_check(
        {"a": 0, "b": 0, "f": 2},
        ["q0", "qa", "qb"],
        ["q0"],
        [
            ("q0", "f", ("qa", "qb")),
            ("q0", "f", ("qb", "qa")),
            ("qa", "a", ()),
            ("qb", "b", ()),
        ],
    )
    assert r_ce1["trimmed"] and r_ce1["rfta"] and r_ce1["can"] and r_ce1["nR_td"] == 4, r_ce1
    print(f"[REG1  f(ab,ba)   ] |R_td|={r_ce1['nR_td']} rfta={r_ce1['rfta']} can={r_ce1['can']}")
    # 2. Trimmed 5-state binary ↓-FTA with non-residual state qab (L_qab = {a, b})
    r_ce2 = td_check(
        {"a": 0, "b": 0, "c": 0, "f": 2, "h": 2, "u1": 1, "u2": 1, "u3": 1},
        ["q0", "qa", "qb", "qc", "qab"],
        ["q0"],
        [
            ("q0", "f", ("qa", "qb")),
            ("q0", "f", ("qb", "qa")),
            ("q0", "h", ("qab", "qa")),
            ("q0", "h", ("qc", "qa")),
            ("q0", "u1", ("qa",)),
            ("q0", "u2", ("qb",)),
            ("q0", "u3", ("qc",)),
            ("qa", "a", ()),
            ("qb", "b", ()),
            ("qc", "c", ()),
            ("qab", "a", ()),
            ("qab", "b", ()),
        ],
    )
    assert r_ce2["trimmed"] and (not r_ce2["rfta"]) and r_ce2["missing"] == ["qab"], r_ce2
    print(f"[REG2  nonres_qab ] trimmed={r_ce2['trimmed']} rfta={r_ce2['rfta']} missing={r_ce2['missing']}")

    # --- Case 2: ↑-prime / ↑-composite (det, nondet universal, empty) ---
    bu_univ_un = ([0], {0}, {("c0", (), 0), ("u", (0,), 0)})
    bu_even_un = ([0, 1], {0}, {("c0", (), 0), ("u", (0,), 1), ("u", (1,), 0)})
    bu_univ_bin = ([0], {0}, {("c0", (), 0), ("c1", (), 0), ("g", (0, 0), 0)})
    bu_even_bin = ([0, 1], {0}, {(s, a, d) for (s, a), d in d_even.items()})
    bu_nondet_univ_bin = (
        [0, 1, 2, 3],
        {0, 3},
        {(s, a, d) for (s, a), d in d_even.items()}
        | {(s, tuple(x + 2 for x in a), d + 2) for (s, a), d in d_even.items()},
    )
    bu_empty_bin = ([0], set(), {("c0", (), 0)})
    for name, F_sig, (bQ, bQf, bR), exp, chk_trim in [
        ("un_univ", F_un, bu_univ_un, True, True),
        ("un_even", F_un, bu_even_un, False, True),
        ("bin_univ", F_bin, bu_univ_bin, True, True),
        ("bin_even", F_bin, bu_even_bin, False, True),
        ("bin_nd_univ", F_bin, bu_nondet_univ_bin, True, True),
        ("bin_empty", F_bin, bu_empty_bin, False, False),
    ]:
        r = bu_check(*build_case2(F_sig, bQ, bQf, bR), target_state_for_case2="b")
        if chk_trim:
            assert r["trimmed"], f"Case 2 {name} not trimmed"
        assert r["comp_tgt"] == exp
        print(f"[C2    {name:12s}] |Q|={r['nQ']:2d} |R|={r['nR']:3d} trim={r['trimmed']} exp_comp={exp!s:5s} comp={r['comp_tgt']!s:5s}")

    # --- Case 3 & Case 4: ↓-RFTA and ↓-composite (det, nondet universal, empty) ---
    td_univ_un = ([0], {0}, {(0, "c0", ()), (0, "u", (0,))})
    td_even_un = ([0, 1], {0}, {(0, "c0", ()), (0, "u", (1,)), (1, "u", (0,))})
    td_univ_bin = ([0], {0}, {(0, "c0", ()), (0, "c1", ()), (0, "g", (0, 0))})
    td_even_bin = ([0, 1], {0}, {(d, s, a) for (s, a), d in d_even.items()})
    td_nondet_univ_bin = (
        [0, 1, 2, 3],
        {0, 3},
        {(d, s, a) for (s, a), d in d_even.items()}
        | {(d + 2, s, tuple(x + 2 for x in a)) for (s, a), d in d_even.items()},
    )
    td_empty_bin = ([0], set(), {(0, "c0", ())})
    for name, F_sig, (bQ, bI, bR), exp, chk_trim in [
        ("un_univ", F_un, td_univ_un, True, True),
        ("un_even", F_un, td_even_un, False, True),
        ("bin_univ", F_bin, td_univ_bin, True, True),
        ("bin_even", F_bin, td_even_bin, False, True),
        ("bin_nd_univ", F_bin, td_nondet_univ_bin, True, True),
        ("bin_empty", F_bin, td_empty_bin, False, False),
    ]:
        r3 = td_check(*build_case3(F_sig, bQ, bI, bR))
        if chk_trim:
            assert r3["trimmed"], f"Case 3 {name} not trimmed"
        assert r3["rfta"] == exp
        print(f"[C3    {name:12s}] |Q|={r3['nQ']:2d} |R_rev|={r3['nR_rev']:2d} |R_td|={r3['nR_td']:2d} trim={r3['trimmed']} exp_rfta={exp!s:5s} rfta={r3['rfta']!s:5s} miss={r3['missing']}")
        r4 = td_check(*build_case4(F_sig, bQ, bI, bR), target_ctx_sym="$_B")
        if chk_trim:
            assert r4["trimmed"], f"Case 4 {name} not trimmed"
        assert r4["comp_tgt"] == exp
        print(f"[C4    {name:12s}] |Q|={r4['nQ']:2d} |R_rev|={r4['nR_rev']:2d} |R_td|={r4['nR_td']:2d} trim={r4['trimmed']} exp_comp={exp!s:5s} comp={r4['comp_tgt']!s:5s}")

    # --- Case 5: Canonical ↓-RFTA (unary + binary + mixed projection rule!) ---
    for name, F_sig, dftas, exp in [
        ("m2_un_DISJ", F_un, [([0, 1], [0], du_e), ([0, 1], [1], dict(du_e))], False),
        ("m2_un_INT", F_un, [([0, 1], [0], du_e), ([0, 1, 2], [0], du_3)], True),
        ("m3_un_DISJ", F_un, [([0, 1], [0], du_e), ([0, 1, 2], [1], dict(du_3)), ([0, 1, 2], [2], dict(du_3))], False),
        ("m3_un_INT", F_un, [([0, 1], [0], du_e), ([0, 1, 2], [0], du_3), ([0, 1], [1], du_ge1)], True),
        ("m2_un_only0_D", F_un, [([0, 1], [0], du_only0), ([0, 1], [1], du_e)], False),
        ("m2_bin_DISJ", F_bin, [([0, 1], [0], d_even), ([0, 1], [1], dict(d_even))], False),
        ("m2_bin_INT", F_bin, [([0, 1], [0], d_even), ([0, 1], [0], d_proj_r)], True),
        ("m2_proj_DISJ", F_bin, [([0, 1], [0], d_proj_r), ([0, 1], [1], dict(d_proj_r))], False),
    ]:
        r5 = td_check(*build_case5(F_sig, dftas))
        assert r5["trimmed"] and r5["I_exact"] and r5["rfta"] and r5["distinct"] and r5["prime"]
        assert r5["can"] == exp, f"Case 5 {name} mismatch: sat_errs={r5['sat_errs']}"
        print(f"[C5    {name:14s}] |Q|={r5['nQ']:2d} |R_rev|={r5['nR_rev']:2d} |R_td|={r5['nR_td']:2d} trim={r5['trimmed']} rfta={r5['rfta']} I_ok={r5['I_exact']} prime={r5['prime']} exp={exp!s:5s} sat={r5['sat']!s:5s} can={r5['can']!s:5s} n_errs={len(r5['sat_errs'])}")

    print("ALL_6_OF_6_EXACT_CHECKS_PASS!!")


if __name__ == "__main__":
    main()
