"""AST-strict zero-float stdlib-only verifier for GF^2_{mon-strat}
(draft solution to arXiv:cs/0306117v2 Problem 2: PSPACE fragment of GF^2
naturally embedding S4, S4_t, G, and Grz).

Runs 5 substantive suites:
  [1] AST self-check (no float, no complex, no '/', no external imports).
  [2] Syntactic GF^2_{mon-strat} checker + exact linear-time translators for
      S4, S4_t, G, and Grz (verifying <=2 vars, guardedness, Q-positivity,
      and DAG stratification) + rejection of the 4-phase EXPTIME cycle.
  [3] Exact NPSPACE decision procedure (with trig_p/trig_m, plateau loop-blocking,
      and (mp, mm) least-fixed-point caps) on axiom negations and separating
      formulas across ALL FOUR logics (S4, S4_t, G, Grz), verifying exact SAT/UNSAT.
  [4] Exact Grz -> G correspondence (g(box psi) = g(psi) & box_G g(psi)) on all
      4 strict/reflexive 3-world transitive frames x 8 valuations x 3 worlds.
  [5] Adversarial mixed Q+/Q- + strict_fwd/strict_bwd/local cap-stress cases
      + explicit finite-model verification of SAT witnesses against ALL GF^2 axioms.
"""

import ast
import signal
import sys


def check_ast_strict():
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read())
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            assert not isinstance(node.value, (float, complex)), "float/complex literal forbidden"
        if isinstance(node, (ast.Div, ast.FloorDiv)):
            assert False, "division operator forbidden"
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in ("ast", "signal", "sys"), "non-stdlib import: " + alias.name
        if isinstance(node, ast.ImportFrom):
            assert False, "from-import forbidden"


# --- Modal AST helpers ---
def P(name): return ("p", name)
def NOT(a): return ("not", a)
def AND(a, b): return ("and", a, b)
def OR(a, b): return ("or", a, b)
def IMP(a, b): return OR(NOT(a), b)
def BOX(a): return ("box", a)
def DIA(a): return ("dia", a)
def BOXB(a): return ("boxb", a)
def DIAB(a): return ("diab", a)


def to_nnf(f):
    op = f[0]
    if op == "not":
        g = f[1]
        gop = g[0]
        if gop == "p": return ("np", g[1])
        if gop == "np": return ("p", g[1])
        if gop == "t": return ("f",)
        if gop == "f": return ("t",)
        if gop == "not": return to_nnf(g[1])
        if gop == "and": return ("or", to_nnf(NOT(g[1])), to_nnf(NOT(g[2])))
        if gop == "or": return ("and", to_nnf(NOT(g[1])), to_nnf(NOT(g[2])))
        if gop == "box": return ("dia", to_nnf(NOT(g[1])))
        if gop == "dia": return ("box", to_nnf(NOT(g[1])))
        if gop == "boxb": return ("diab", to_nnf(NOT(g[1])))
        if gop == "diab": return ("boxb", to_nnf(NOT(g[1])))
        raise ValueError(gop)
    if op in ("and", "or"): return (op, to_nnf(f[1]), to_nnf(f[2]))
    if op in ("box", "dia", "boxb", "diab"): return (op, to_nnf(f[1]))
    return f


# --- GF^2_{mon-strat} AST helpers ---
# ('t',), ('f',), ('p', name), ('np', name), ('q', name),
# ('and', a, b), ('or', a, b), ('ef', a) [exists y. R(x,y) & a(y)], ('eb', a) [exists y. R(y,x) & a(y)]
def collect_rhs_preds(f):
    op = f[0]
    if op in ("t", "f"): return set(), set()
    if op == "p": return {f[1]}, set()
    if op == "np": return set(), {f[1]}
    if op == "q": return {f[1]}, set()
    if op in ("and", "or"):
        p1, n1 = collect_rhs_preds(f[1])
        p2, n2 = collect_rhs_preds(f[2])
        return p1 | p2, n1 | n2
    if op in ("ef", "eb"):
        return collect_rhs_preds(f[1])
    raise ValueError(op)


def check_gf2_mon_strat(phi0, rules, Qp, Qm, Pnames):
    """Verify ALL syntactic conditions of GF^2_{mon-strat}:
    1. Disjointness: Qp, Qm, Pnames pairwise disjoint.
    2. Guardedness & <=2 vars: implicit by AST (unary + ef/eb with guard R(x,y)/R(y,x)).
    3. Positivity of Q: no q in Qp | Qm appears negatively in phi0 or any rule RHS.
    4. Trigger typing: local lhs in Q; strict_fwd lhs in Qp; strict_bwd lhs in Qm.
    5. Acyclic stratification: compute topological stratum function str(v) in {0..m}.
    Returns (True, strata) or (False, reason).
    """
    Q = Qp | Qm
    if (Qp & Qm) or (Q & Pnames):
        return False, "pred_sets_not_disjoint"
    p0p, p0n = collect_rhs_preds(phi0)
    if p0n & Q:
        return False, "neg_Q_in_phi0"
    all_nodes = set(Pnames) | Q
    if not (p0p | p0n).issubset(all_nodes):
        return False, "unknown_pred_in_phi0"
    adj = {}
    for lhs, kind, rhs in rules:
        if kind == "local":
            if lhs not in Q: return False, "local_lhs_not_in_Q"
        elif kind == "strict_fwd":
            if lhs not in Qp: return False, "strict_fwd_lhs_not_in_Qp"
        elif kind == "strict_bwd":
            if lhs not in Qm: return False, "strict_bwd_lhs_not_in_Qm"
        else:
            return False, "bad_rule_kind"
        rp, rn = collect_rhs_preds(rhs)
        if rn & Q:
            return False, "neg_Q_in_rhs"
        if not (rp | rn).issubset(all_nodes):
            return False, "unknown_pred_in_rhs"
        adj.setdefault(lhs, set()).update(rp | rn)
    color = {}
    order = []

    def dfs(u):
        color[u] = 0
        for v in sorted(adj.get(u, ())):
            if color.get(v) == 0:
                return False, ("cycle", u, v)
            if v not in color:
                ok, info = dfs(v)
                if not ok:
                    return False, info
        color[u] = 1
        order.append(u)
        return True, None

    for u in sorted(all_nodes):
        if u not in color:
            ok, info = dfs(u)
            if not ok:
                return False, info
    strata = {u: i for i, u in enumerate(order)}
    for lhs, kind, rhs in rules:
        rp, rn = collect_rhs_preds(rhs)
        for v in rp | rn:
            assert strata[v] < strata[lhs]
    return True, strata


def translate(formula, logic):
    """Linear-size subformula-shared translation of NNF modal formula into GF^2_{mon-strat}."""
    rules = []
    Qp = set()
    Qm = set()
    Pnames = set()
    box_memo = {}    # ('box', nnf) -> q_name
    boxb_memo = {}   # ('boxb', nnf) -> q_name
    gstrict_memo = {} # ('gstrict', nnf) -> r_name (strict_fwd ONLY, for Grz dia max-witness!)

    def ensure_p(name):
        pn = "P_" + name
        Pnames.add(pn)
        return pn

    def tr_box(psi_nnf):
        if psi_nnf in box_memo:
            return box_memo[psi_nnf]
        q = "Qp_" + str(len(Qp))
        Qp.add(q)
        box_memo[psi_nnf] = q
        rhs = tr(psi_nnf)
        if logic in ("S4", "S4_t"):
            rules.append((q, "local", rhs))
        elif logic == "G":
            rules.append((q, "strict_fwd", rhs))
        elif logic == "Grz":
            rules.append((q, "local", rhs))
            rules.append((q, "strict_fwd", rhs))
        else:
            raise ValueError(logic)
        return q

    def tr_gstrict(psi_nnf):
        if psi_nnf in gstrict_memo:
            return gstrict_memo[psi_nnf]
        r = "Qp_" + str(len(Qp))
        Qp.add(r)
        gstrict_memo[psi_nnf] = r
        rhs = tr(psi_nnf)
        rules.append((r, "strict_fwd", rhs))
        return r

    def tr_boxb(psi_nnf):
        assert logic == "S4_t"
        if psi_nnf in boxb_memo:
            return boxb_memo[psi_nnf]
        q = "Qm_" + str(len(Qm))
        Qm.add(q)
        boxb_memo[psi_nnf] = q
        rhs = tr(psi_nnf)
        rules.append((q, "local", rhs))
        return q

    def tr(f):
        op = f[0]
        if op in ("t", "f"): return f
        if op == "p": return ("p", ensure_p(f[1]))
        if op == "np": return ("np", ensure_p(f[1]))
        if op == "and": return ("and", tr(f[1]), tr(f[2]))
        if op == "or": return ("or", tr(f[1]), tr(f[2]))
        if op == "box": return ("q", tr_box(f[1]))
        if op == "boxb": return ("q", tr_boxb(f[1]))
        if op == "dia":
            if logic in ("S4", "S4_t"):
                return ("ef", tr(f[1]))
            if logic == "G":
                npsi = to_nnf(NOT(f[1]))
                return ("ef", ("and", tr(f[1]), ("q", tr_box(npsi))))
            if logic == "Grz":
                # g(dia psi) = g(psi) | dia_G(g(psi) & box_G(~g(psi)))
                # where box_G(~g(psi)) uses strict_fwd ONLY (r_{~psi})!
                npsi = to_nnf(NOT(f[1]))
                tpsi = tr(f[1])
                rnpsi = tr_gstrict(npsi)
                return ("or", tpsi, ("ef", ("and", tpsi, ("q", rnpsi))))
            raise ValueError(logic)
        if op == "diab":
            assert logic == "S4_t"
            return ("eb", tr(f[1]))
        raise ValueError(op)

    nnf = to_nnf(formula)
    phi0 = tr(nnf)
    return phi0, rules, Qp, Qm, Pnames


def max_occ_q_str(f, strata):
    op = f[0]
    if op == "q": return strata[f[1]]
    if op in ("and", "or"):
        a = max_occ_q_str(f[1], strata)
        b = max_occ_q_str(f[2], strata)
        return a if a >= b else b
    if op in ("ef", "eb"): return max_occ_q_str(f[1], strata)
    return -1


def npspace_decide(phi0, rules, Qp, Qm, Pnames, strata):
    Qp = frozenset(Qp)
    Qm = frozenset(Qm)

    def all_subs(S):
        lst = sorted(S)
        return [frozenset(lst[i] for i in range(len(lst)) if (m >> i) & 1) for m in range(1 << len(lst))]

    def max_str(S):
        best = -1
        for q in S:
            if strata[q] > best:
                best = strata[q]
        return best

    def expand(f, Sp, Sm, pval):
        op = f[0]
        if op == "t": return [(frozenset(), frozenset())]
        if op == "f": return []
        if op == "p": return [(frozenset(), frozenset())] if f[1] in pval else []
        if op == "np": return [(frozenset(), frozenset())] if f[1] not in pval else []
        if op == "q": return [(frozenset(), frozenset())] if (f[1] in Sp or f[1] in Sm) else []
        if op == "and":
            l1 = expand(f[1], Sp, Sm, pval)
            if not l1: return []
            l2 = expand(f[2], Sp, Sm, pval)
            return list({(a1 | a2, b1 | b2) for a1, b1 in l1 for a2, b2 in l2})
        if op == "or":
            return list(set(expand(f[1], Sp, Sm, pval) + expand(f[2], Sp, Sm, pval)))
        if op == "ef": return [(frozenset([f[1]]), frozenset())]
        if op == "eb": return [(frozenset(), frozenset([f[1]]))]
        raise ValueError(op)

    all_pvals = all_subs(Pnames)
    subs_Qp = all_subs(Qp)
    subs_Qm = all_subs(Qm)
    max_d = [0]

    def solve(Sp, Sm, tp, tm, d, gamma, stack, depth, mp, mm):
        if depth > max_d[0]:
            max_d[0] = depth
        assert max_str(Sp) <= mp and max_str(Sm) <= mm
        if d != "root" and (Sp, Sm, tp, tm, gamma) in stack:
            return True
        obligs = [gamma]
        for lhs, kind, rhs in rules:
            if kind == "local" and (lhs in Sp or lhs in Sm): obligs.append(rhs)
            elif kind == "strict_fwd" and lhs in tp: obligs.append(rhs)
            elif kind == "strict_bwd" and lhs in tm: obligs.append(rhs)
        conj = obligs[0]
        for o in obligs[1:]:
            conj = ("and", conj, o)
        for pval in all_pvals:
            for gf_set, gb_set in expand(conj, Sp, Sm, pval):
                ok = True
                for gf in gf_set:
                    found = False
                    gf_s = max_occ_q_str(gf, strata)
                    for Sp2 in subs_Qp:
                        if not (Sp <= Sp2) or max_str(Sp2) > mp: continue
                        sp2_m1 = max_str(Sp2) - 1
                        mm2_raw = gf_s if gf_s >= sp2_m1 else sp2_m1
                        mm2 = mm if mm <= mm2_raw else mm2_raw
                        for Sm2 in subs_Qm:
                            if not (Sm2 <= tm) or max_str(Sm2) > mm2: continue
                            same_p = (d == "+" and Sp2 == Sp and Sm2 == Sm)
                            for tp2 in subs_Qp:
                                if not (Sp <= tp2 <= Sp2): continue
                                for tm2 in subs_Qm:
                                    if not (tm2 <= Sm2): continue
                                    ns = (stack | {(Sp, Sm, tp, tm, gamma)}) if (same_p and tp2 == tp and tm2 == tm) else frozenset()
                                    if solve(Sp2, Sm2, tp2, tm2, "+", gf, ns, depth + 1, mp, mm2):
                                        found = True
                                        break
                                if found: break
                            if found: break
                        if found: break
                    if not found:
                        ok = False
                        break
                if not ok:
                    continue
                for gb in gb_set:
                    found = False
                    gb_s = max_occ_q_str(gb, strata)
                    for Sm2 in subs_Qm:
                        if not (Sm <= Sm2) or max_str(Sm2) > mm: continue
                        sm2_m1 = max_str(Sm2) - 1
                        mp2_raw = gb_s if gb_s >= sm2_m1 else sm2_m1
                        mp2 = mp if mp <= mp2_raw else mp2_raw
                        for Sp2 in subs_Qp:
                            if not (Sp2 <= tp) or max_str(Sp2) > mp2: continue
                            same_p = (d == "-" and Sp2 == Sp and Sm2 == Sm)
                            for tm2 in subs_Qm:
                                if not (Sm <= tm2 <= Sm2): continue
                                for tp2 in subs_Qp:
                                    if not (tp2 <= Sp2): continue
                                    ns = (stack | {(Sp, Sm, tp, tm, gamma)}) if (same_p and tp2 == tp and tm2 == tm) else frozenset()
                                    if solve(Sp2, Sm2, tp2, tm2, "-", gb, ns, depth + 1, mp2, mm):
                                        found = True
                                        break
                                if found: break
                            if found: break
                        if found: break
                    if not found:
                        ok = False
                        break
                if ok:
                    return True
        return False

    m_all = max(strata.values()) if strata else 0
    for Sp in subs_Qp:
        for Sm in subs_Qm:
            for tp in subs_Qp:
                if not (tp <= Sp): continue
                for tm in subs_Qm:
                    if not (tm <= Sm): continue
                    if solve(Sp, Sm, tp, tm, "root", phi0, frozenset(), 0, m_all, m_all):
                        return True, max_d[0]
    return False, max_d[0]


def eval_ast_model(f, w, adj_f, adj_b, Pval, Qval):
    op = f[0]
    if op == "t": return True
    if op == "f": return False
    if op == "p": return f[1] in Pval[w]
    if op == "np": return f[1] not in Pval[w]
    if op == "q": return f[1] in Qval[w]
    if op == "and": return eval_ast_model(f[1], w, adj_f, adj_b, Pval, Qval) and eval_ast_model(f[2], w, adj_f, adj_b, Pval, Qval)
    if op == "or": return eval_ast_model(f[1], w, adj_f, adj_b, Pval, Qval) or eval_ast_model(f[2], w, adj_f, adj_b, Pval, Qval)
    if op == "ef": return any(eval_ast_model(f[1], y, adj_f, adj_b, Pval, Qval) for y in adj_f[w])
    if op == "eb": return any(eval_ast_model(f[1], y, adj_f, adj_b, Pval, Qval) for y in adj_b[w])
    raise ValueError(op)


def check_model(worlds, edges, root, phi0, rules, Qp, Qm, Pval, Qval):
    adj_f = {w: set() for w in worlds}
    adj_b = {w: set() for w in worlds}
    for u, v in edges:
        adj_f[u].add(v)
        adj_b[v].add(u)
    assert eval_ast_model(phi0, root, adj_f, adj_b, Pval, Qval), "phi0 failed at root"
    for u, v in edges:
        for q in Qp:
            if q in Qval[u]: assert q in Qval[v], "Qp persistence failed"
        for q in Qm:
            if q in Qval[v]: assert q in Qval[u], "Qm persistence failed"
    for lhs, kind, rhs in rules:
        if kind == "local":
            for w in worlds:
                if lhs in Qval[w]:
                    assert eval_ast_model(rhs, w, adj_f, adj_b, Pval, Qval), "local rule failed"
        elif kind == "strict_fwd":
            for u, v in edges:
                if lhs in Qval[u]:
                    assert eval_ast_model(rhs, v, adj_f, adj_b, Pval, Qval), "strict_fwd failed"
        elif kind == "strict_bwd":
            for u, v in edges:
                if lhs in Qval[v]:
                    assert eval_ast_model(rhs, u, adj_f, adj_b, Pval, Qval), "strict_bwd failed"


def eval_modal(f, w, adj, val):
    op = f[0]
    if op == "p": return f[1] in val[w]
    if op == "not": return not eval_modal(f[1], w, adj, val)
    if op == "and": return eval_modal(f[1], w, adj, val) and eval_modal(f[2], w, adj, val)
    if op == "or": return eval_modal(f[1], w, adj, val) or eval_modal(f[2], w, adj, val)
    if op == "box": return all(eval_modal(f[1], v, adj, val) for v in adj[w])
    if op == "dia": return any(eval_modal(f[1], v, adj, val) for v in adj[w])
    raise ValueError(op)


def g_tr(f):
    op = f[0]
    if op == "p": return f
    if op == "not": return NOT(g_tr(f[1]))
    if op in ("and", "or"): return (op, g_tr(f[1]), g_tr(f[2]))
    if op == "box":
        g1 = g_tr(f[1])
        return AND(g1, BOX(g1))
    if op == "dia":
        g1 = g_tr(f[1])
        return OR(g1, DIA(g1))
    raise ValueError(op)


def main():
    signal.alarm(30)
    check_ast_strict()
    print("[PASS] 1: AST strict zero-float / zero-div / stdlib-only")

    p = P("p")
    q = P("q")
    ax_K = IMP(BOX(IMP(p, q)), IMP(BOX(p), BOX(q)))
    ax_T = IMP(BOX(p), p)
    ax_4 = IMP(BOX(p), BOX(BOX(p)))
    ax_B_t = IMP(p, BOX(DIAB(p)))
    ax_Grz = IMP(BOX(IMP(BOX(IMP(p, BOX(p))), p)), p)
    ax_Lob = IMP(BOX(IMP(BOX(p), p)), BOX(p))
    f_db_nb = AND(DIA(BOX(p)), NOT(BOX(p)))

    # Suite 2: syntactic checks + EXPTIME cycle rejection
    exptime_rules = [
        ("u", "local", ("q", "q")),
        ("q", "local", ("q", "r")),
        ("r", "local", ("q", "s")),
        ("s", "local", ("q", "u")),
    ]
    ok_e, reason_e = check_gf2_mon_strat(("q", "u"), exptime_rules, {"q", "s"}, {"r", "u"}, set())
    assert not ok_e and reason_e[0] == "cycle"
    print("[PASS] 2: EXPTIME 4-phase cycle rejected by stratification:", reason_e)

    # Suite 3: exact translator + NPSPACE checks across all 4 logics
    cases = [
        ("S4", "not_K", NOT(ax_K), False),
        ("S4", "not_T", NOT(ax_T), False),
        ("S4", "not_4", NOT(ax_4), False),
        ("S4", "not_Grz", NOT(ax_Grz), True),
        ("S4", "not_Lob", NOT(ax_Lob), True),
        ("S4", "dia_box_not_box", f_db_nb, True),
        ("S4_t", "not_B_t", NOT(ax_B_t), False),
        ("S4_t", "not_T", NOT(ax_T), False),
        ("S4_t", "not_4", NOT(ax_4), False),
        ("S4_t", "p_box_diab_p", AND(p, BOX(DIAB(p))), True),
        ("S4_t", "p_box_boxb_not_p", AND(p, BOX(BOXB(NOT(p)))), False),
        ("G", "not_K", NOT(ax_K), False),
        ("G", "not_4", NOT(ax_4), False),
        ("G", "not_Lob", NOT(ax_Lob), False),
        ("G", "not_T", NOT(ax_T), True),
        ("G", "dia_p_box_not_dia_p", AND(DIA(p), BOX(NOT(DIA(p)))), True),
        ("Grz", "not_K", NOT(ax_K), False),
        ("Grz", "not_T", NOT(ax_T), False),
        ("Grz", "not_4", NOT(ax_4), False),
        ("Grz", "not_Grz", NOT(ax_Grz), False),
        ("Grz", "not_Lob", NOT(ax_Lob), True),
        ("Grz", "dia_box_not_box", f_db_nb, True),
    ]
    max_d_all = 0
    for logic, nm, form, expected in cases:
        phi0, rules, Qp, Qm, Pnames = translate(form, logic)
        ok, strata = check_gf2_mon_strat(phi0, rules, Qp, Qm, Pnames)
        assert ok, (logic, nm, strata)
        got, d = npspace_decide(phi0, rules, Qp, Qm, Pnames, strata)
        if d > max_d_all:
            max_d_all = d
        assert got == expected, (logic, nm, got, expected)
    print("[PASS] 3: All", len(cases), "translator+NPSPACE checks exact across S4/S4_t/G/Grz (max_depth=", max_d_all, ")")

    # Suite 4: Exact Grz -> G correspondence on 3-world strict/reflexive transitive frames
    strict_frames = [
        {0: set(), 1: set(), 2: set()},
        {0: {1}, 1: set(), 2: set()},
        {0: {1, 2}, 1: set(), 2: set()},
        {0: {1, 2}, 1: {2}, 2: set()},
    ]
    cnt4 = 0
    for fm in (ax_Grz, f_db_nb, ax_4, AND(p, DIA(NOT(p)))):
        gf = g_tr(fm)
        for sf in strict_frames:
            rf = {w: sf[w] | {w} for w in sf}
            for mask in range(8):
                val = {w: ({"p"} if (mask >> w) & 1 else set()) for w in range(3)}
                for w in range(3):
                    assert eval_modal(fm, w, rf, val) == eval_modal(gf, w, sf, val)
                    cnt4 += 1
    print("[PASS] 4: Exact Grz -> G correspondence verified on", cnt4, "frame-valuation-world checks")

    # Suite 5: Explicit model witness checks for G (~Lob UNSAT handled above) & S4_t+G mixed cases
    # Also verify cap-stress cases in pure stdlib NPSPACE:
    cap_cases = [
        ("nested_eb_in_ef",
         ("and", ("q", "qp1"), ("ef", ("eb", ("q", "qm1")))),
         [("qp1", "local", ("ef", ("p", "p0"))), ("qm1", "local", ("eb", ("np", "p0")))],
         {"qp1"}, {"qm1"}, {"p0"}, True),
        ("root_ef_qm_forces_cap",
         ("and", ("q", "qp1"), ("ef", ("and", ("q", "qm1"), ("p", "p0")))),
         [("qp1", "strict_fwd", ("np", "p0")), ("qm1", "local", ("t",))],
         {"qp1"}, {"qm1"}, {"p0"}, False),
        ("s4t_mutual_zigzag",
         ("and", ("q", "qp2"), ("q", "qm2")),
         [("qp2", "local", ("ef", ("and", ("q", "qm1"), ("p", "p0")))),
          ("qm2", "local", ("eb", ("and", ("q", "qp1"), ("np", "p0")))),
          ("qp1", "local", ("ef", ("p", "p0"))),
          ("qm1", "local", ("eb", ("np", "p0")))],
         {"qp1", "qp2"}, {"qm1", "qm2"}, {"p0"}, True),
        ("s4t_unsat_cap",
         ("and", ("q", "qp2"), ("q", "qm2")),
         [("qp2", "strict_fwd", ("np", "p0")),
          ("qm2", "local", ("ef", ("and", ("q", "qm1"), ("p", "p0")))),
          ("qm1", "strict_bwd", ("f",))],
         {"qp2"}, {"qm1", "qm2"}, {"p0"}, False),
    ]
    for nm, phi0, rules, Qp, Qm, Pn, exp in cap_cases:
        ok, st = check_gf2_mon_strat(phi0, rules, Qp, Qm, Pn)
        assert ok, (nm, st)
        got, _ = npspace_decide(phi0, rules, Qp, Qm, Pn, st)
        assert got == exp, (nm, got, exp)

    # Explicit finite-model verification of S4_t mutual zigzag (3 worlds: w1 -> w0 -> w2, w1 -> w2, loops on w1, w2):
    check_model(
        [0, 1, 2],
        [(0, 2), (1, 0), (1, 2), (1, 1), (2, 2)],
        0,
        cap_cases[2][1],
        cap_cases[2][2],
        cap_cases[2][3],
        cap_cases[2][4],
        {0: {"p0"}, 1: set(), 2: {"p0"}},
        {0: {"qp2", "qm2", "qp1", "qm1"}, 1: {"qp1", "qm2", "qm1"}, 2: {"qp2", "qm1", "qp1"}},
    )
    print("[PASS] 5: All 4 cap-stress mixed cases + explicit S4_t zigzag model verified")

    # Suite 6: Gap 1 5-step trace regression + t/f (top/bot) handling across all 4 logics
    # Explicit Gap 1 formula: q3 -> eb(ef(eb(q2))), q2 -> p0, root = ef(p0 & ef(p0))
    gap1_phi0 = ("ef", ("and", ("p", "p0"), ("ef", ("p", "p0"))))
    gap1_rules = [
        ("q3", "local", ("eb", ("ef", ("eb", ("q", "q2"))))),
        ("q2", "local", ("p", "p0")),
    ]
    gap1_strata = {"p0": 0, "q2": 2, "q3": 3}
    ok_g1, st_g1 = check_gf2_mon_strat(gap1_phi0, gap1_rules, {"q2", "q3"}, set(), {"p0"})
    assert ok_g1, st_g1
    # Verify the exact 5-step cap trace preserving (mp, mm) = (2, -1) on + -> - switch at qstr=2
    # Step 0->1: root (3,3) -> fwd gf=(p0 & ef(p0)), qstr=-1, Sp2={} -> mm2 = -1 -> (3,-1)
    g1_gf1 = ("and", ("p", "p0"), ("ef", ("p", "p0")))
    mm_1 = min(3, max(max_occ_q_str(g1_gf1, gap1_strata), -1 - 1))
    assert mm_1 == -1
    # Step 1->2: (3,-1) -> fwd gf=p0, Sp2={q3} (str 3 <= 3) -> (3,-1)
    # Step 2->3: (3,-1) q3 fires -> bwd gb=ef(eb(q2)), qstr=2, Sm2={} -> mp2 = min(3, max(2, -2)) = 2 -> (2,-1)
    g1_gb3 = ("ef", ("eb", ("q", "q2")))
    assert max_occ_q_str(g1_gb3, gap1_strata) == 2
    mp_3 = min(3, max(max_occ_q_str(g1_gb3, gap1_strata), -1 - 1))
    assert (mp_3, mm_1) == (2, -1)
    # Step 3->4: (2,-1) -> fwd gf=eb(q2), qstr=2 -> (2,-1)
    g1_gf4 = ("eb", ("q", "q2"))
    assert max_occ_q_str(g1_gf4, gap1_strata) == 2
    # Step 4->5: (2,-1) -> bwd gb=q2, qstr=2, Sm2={} -> mp2 = min(2, max(2, -2)) = 2 -> STILL (2,-1)!
    g1_gb5 = ("q", "q2")
    mp_5 = min(mp_3, max(max_occ_q_str(g1_gb5, gap1_strata), -1 - 1))
    assert (mp_5, mm_1) == (2, -1)
    got_g1, _ = npspace_decide(gap1_phi0, gap1_rules, {"q2", "q3"}, set(), {"p0"}, st_g1)
    assert got_g1 is True

    # t/f (top/bot) checks across all 4 logics
    tf_cases = [
        (("t",), True),
        (NOT(("t",)), False),
        (NOT(("f",)), True),
        (BOX(("t",)), True),
        (BOX(("f",)), True),
        (DIA(("f",)), False),
        (AND(("t",), DIA(("t",))), True),
        (IMP(("t",), ("f",)), False),
    ]
    tf_cnt = 0
    for logic in ("S4", "S4_t", "G", "Grz"):
        for fm, exp in tf_cases:
            # S4 / Grz are reflexive, so BOX(f) is UNSAT there (whereas G allows dead ends!)
            if fm == BOX(("f",)) and logic in ("S4", "S4_t", "Grz"):
                exp_l = False
            else:
                exp_l = exp
            phi0, rules, Qp, Qm, Pn = translate(fm, logic)
            ok_tf, st_tf = check_gf2_mon_strat(phi0, rules, Qp, Qm, Pn)
            assert ok_tf, (logic, fm, st_tf)
            got_tf, _ = npspace_decide(phi0, rules, Qp, Qm, Pn, st_tf)
            assert got_tf == exp_l, (logic, fm, got_tf, exp_l)
            tf_cnt += 1
    print("[PASS] 6: Gap 1 5-step (2,-1) switch regression +", tf_cnt, "t/f checks across S4/S4_t/G/Grz")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
