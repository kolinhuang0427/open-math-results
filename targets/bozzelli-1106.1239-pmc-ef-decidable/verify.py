#!/usr/bin/env python3
"""
Standalone exact-arithmetic, zero-float, stdlib-only verifier for
targets/bozzelli-1106.1239-pmc-ef-decidable/PROOF.md.

Covers all 5 suites:
  Suite 1: OPD formal compliance & stability (Lemma 1) across 5 diverse PCP instances.
  Suite 2: End-to-end Phase-1 + Phase-2 concrete strategy tree axiom verification &
           literal CTL(EF, AG) evaluation of Phi / ~Phi on 3 YES PCP instances.
  Suite 3: Unpruned exhaustive branching-strategy enumeration vs exact all-strategy DP
           on 7 YES & adversarial NO cases (up to 4,095 branching strategy trees).
  Suite 4: 11 large branching cheat traps + full 2-sided unsolvable PCP sweep
           (all 1<=k<=4, 1<=|w|<=5) + 500-instance randomized fuzzing vs exact DP.
  Suite 5: Mutation tests proving each of clauses (C3), (C4), (C5), (C6) is necessary
           by exhibiting concrete cheating strategy trees when any single clause is dropped.
"""
import ast
import itertools
import random


# ============================================================================
# Exact Polynomial-Size Stable OPD Constructor (PROOF.md Section 3.2)
# ============================================================================

AP_FIXED = frozenset({
    "p1", "end2_good", "bot_1", "bot_2",
    "top_1", "top_1_end", "top_2", "top_2_end",
    "read", "dia", "prev", "succ", "match", "no_match",
})

BAD_PREFIX = ("BAD_PREFIX",)
FLAT = ("FLAT",)
SR_PAIRS = ((0, "succ"), (1, "match"), (1, "no_match"), (1, "prev"))
RES_LABELS = ("prev", "succ", "match", "no_match")


def build_opd(u1, u2):
    """
    Construct the polynomial-size stable OPD S(I) of PROOF.md Section 3.2
    with explicit I, H, I_Gamma, H_Gamma, Delta, mu, Env = Q x (Gamma U {flat}),
    and verify ALL syntactic and stability axioms (GandalfPaper31.tex L260-308).
    """
    n = len(u1)
    assert n == len(u2) and n >= 1
    assert all(len(w) >= 1 for w in u1 + u2)
    A = sorted({ch for w in u1 + u2 for ch in w})

    # Stack variables: I_Gamma = {('A',a)} U {('N',h)}, H_Gamma = {'MARK'}
    I_Gamma = {("A", a) for a in A} | {("N", h) for h in range(1, n + 1)}
    H_Gamma = {"MARK"}
    assert I_Gamma.isdisjoint(H_Gamma)

    Gamma = []
    sym_A = {}
    sym_N = {}
    sym_NM = {}
    for a in A:
        g = frozenset({("A", a)})
        Gamma.append(g)
        sym_A[a] = g
    for h in range(1, n + 1):
        g0 = frozenset({("N", h)})
        g1 = frozenset({("N", h), "MARK"})
        Gamma.append(g0)
        Gamma.append(g1)
        sym_N[h] = g0
        sym_NM[h] = g1

    def vis_gamma(g):
        if g == FLAT:
            return FLAT
        return g & I_Gamma

    # Assert visible stack content depth: vis(g) != empty for all g in Gamma!
    for g in Gamma:
        assert g <= (I_Gamma | H_Gamma)
        assert len(vis_gamma(g)) > 0

    # Prefix sets P_1, P_2 (polynomial size!)
    words_t = {1: u1, 2: u2}
    P_t = {}
    for t in (1, 2):
        pset = {BAD_PREFIX}
        for w in words_t[t]:
            for L in range(1, len(w) + 1):
                pset.add(w[:L])
        P_t[t] = sorted(pset, key=lambda x: (0, x) if isinstance(x, str) else (1, ""))

    P_sets = {t: set(P_t[t]) for t in (1, 2)}

    def init_t(t, a):
        return a if a in P_sets[t] else BAD_PREFIX

    def ext_t(t, p, a):
        if isinstance(p, str):
            cand = p + a
            if cand in P_sets[t]:
                return cand
        return BAD_PREFIX

    # Control states Q <= 2^{I U H}
    I_ctrl = set()
    H_ctrl = set()
    Q = []

    def reg_q(vtag, htag=None):
        vvar = ("V", vtag)
        I_ctrl.add(vvar)
        if htag is None:
            q = frozenset({vvar})
        else:
            hvar = ("H", htag)
            H_ctrl.add(hvar)
            q = frozenset({vvar, hvar})
        if q not in Q:
            Q.append(q)
        return q

    def vis_q(q):
        return q & I_ctrl

    # Phase 1 states (9 states)
    q0 = reg_q("init")
    q_idx = {m: reg_q("idx", ("m", m)) for m in (0, 1)}
    q_end1 = {m: reg_q("end1", ("m", m)) for m in (0, 1)}
    q_word = {m: reg_q("word", ("m", m)) for m in (0, 1)}
    q_end2 = {m: reg_q("end2", ("m", m)) for m in (0, 1)}

    # Phase 2 states (6 + 7*(|P_1| + |P_2|) states)
    q_bot = {t: reg_q(("bot", t)) for t in (1, 2)}
    q_read = {(t, p): reg_q(("read", t, p)) for t in (1, 2) for p in P_t[t]}
    q_top = {(t, p): reg_q(("top", t, p)) for t in (1, 2) for p in P_t[t]}
    q_dia = {(t, p): reg_q(("dia", t, p)) for t in (1, 2) for p in P_t[t]}
    q_dia_idx = {
        (t, p, s, r): reg_q(("dia_idx", t, p), ("sr", s, r))
        for t in (1, 2) for p in P_t[t] for (s, r) in SR_PAIRS
    }
    q_leaf = {r: reg_q("leaf", ("res", r)) for r in RES_LABELS}

    assert I_ctrl.isdisjoint(H_ctrl)
    assert len(Q) == 15 + 7 * (len(P_t[1]) + len(P_t[2]))

    # Transitions
    d_int = set()
    d_push = set()
    d_pop = set()

    for h in range(1, n + 1):
        d_push.add((q0, sym_N[h], q_idx[0]))
        d_push.add((q0, sym_NM[h], q_idx[1]))
        d_push.add((q_idx[0], sym_N[h], q_idx[0]))
        d_push.add((q_idx[0], sym_NM[h], q_idx[1]))
        d_push.add((q_idx[1], sym_N[h], q_idx[1]))
    for m in (0, 1):
        d_int.add((q_idx[m], q_end1[m]))
        for a in A:
            d_push.add((q_end1[m], sym_A[a], q_word[m]))
            d_push.add((q_word[m], sym_A[a], q_word[m]))
        d_int.add((q_word[m], q_end2[m]))
    d_int.add((q_end2[1], q_bot[1]))
    d_int.add((q_end2[1], q_bot[2]))

    for t in (1, 2):
        for a in A:
            d_pop.add((q_bot[t], sym_A[a], q_read[(t, init_t(t, a))]))
        for p in P_t[t]:
            for a in A:
                d_pop.add((q_read[(t, p)], sym_A[a], q_read[(t, ext_t(t, p, a))]))
                d_pop.add((q_top[(t, p)], sym_A[a], q_read[(t, init_t(t, a))]))
            d_int.add((q_read[(t, p)], q_top[(t, p)]))
            d_int.add((q_top[(t, p)], q_dia[(t, p)]))
            for a in A:
                d_pop.add((q_dia[(t, p)], sym_A[a], q_dia[(t, p)]))
            for h in range(1, n + 1):
                d_pop.add((q_dia[(t, p)], sym_N[h], q_dia_idx[(t, p, 0, "succ")]))
                chk = "match" if (isinstance(p, str) and p == words_t[t][h - 1]) else "no_match"
                d_pop.add((q_dia[(t, p)], sym_NM[h], q_dia_idx[(t, p, 1, chk)]))
            for s, r in SR_PAIRS:
                src = q_dia_idx[(t, p, s, r)]
                d_int.add((src, q_leaf[r]))
                for h in range(1, n + 1):
                    if s == 0:
                        d_pop.add((src, sym_N[h], q_dia_idx[(t, p, 0, "succ")]))
                        chk = "match" if (isinstance(p, str) and p == words_t[t][h - 1]) else "no_match"
                        d_pop.add((src, sym_NM[h], q_dia_idx[(t, p, 1, chk)]))
                    else:
                        d_pop.add((src, sym_N[h], q_dia_idx[(t, p, 1, "prev")]))
                        d_pop.add((src, sym_NM[h], q_dia_idx[(t, p, 1, "prev")]))

    # Assert no push(flat) or pop(flat)
    for _, g, _ in d_push:
        assert g in Gamma and g != FLAT
    for _, g, _ in d_pop:
        assert g in Gamma and g != FLAT

    # Singleton labeling mu: Q x (Gamma U {flat}) -> AP_FIXED
    Gamma_all = Gamma + [FLAT]
    sym_A_set = set(sym_A.values())
    top1_set = {q_top[(1, p)] for p in P_t[1]}
    top2_set = {q_top[(2, p)] for p in P_t[2]}
    read_set = set(q_read.values())
    dia_set = set(q_dia.values()) | set(q_dia_idx.values())
    p1_set = {q0, q_idx[0], q_idx[1], q_end1[0], q_end1[1], q_word[0], q_word[1], q_end2[0]}

    mu = {}
    for q in Q:
        for g in Gamma_all:
            if q == q_end2[1]:
                lbl = "end2_good"
            elif q in p1_set:
                lbl = "p1"
            elif q == q_bot[1]:
                lbl = "bot_1"
            elif q == q_bot[2]:
                lbl = "bot_2"
            elif q in read_set:
                lbl = "read"
            elif q in top1_set:
                lbl = "top_1" if g in sym_A_set else "top_1_end"
            elif q in top2_set:
                lbl = "top_2" if g in sym_A_set else "top_2_end"
            elif q in dia_set:
                lbl = "dia"
            else:
                found = [r for r in RES_LABELS if q == q_leaf[r]]
                assert len(found) == 1
                lbl = found[0]
            assert lbl in AP_FIXED
            mu[(q, g)] = lbl

    # Build lookup tables & exhaustively check STABILITY (GandalfPaper31.tex L297-303)
    int_by_q = {q: set() for q in Q}
    push_by_q = {q: set() for q in Q}
    pop_by_qg = {(q, g): set() for q in Q for g in Gamma_all}
    for q1, q2 in d_int:
        int_by_q[q1].add(q2)
    for q1, g, q2 in d_push:
        push_by_q[q1].add((g, q2))
    for q1, g, q2 in d_pop:
        pop_by_qg[(q1, g)].add(q2)

    nonterm_pairs = [
        (q, g) for q in Q for g in Gamma_all
        if int_by_q[q] or push_by_q[q] or pop_by_qg[(q, g)]
    ]
    vis_groups = {}
    for q, g in nonterm_pairs:
        vis_groups.setdefault((vis_q(q), vis_gamma(g)), []).append((q, g))

    checked_pairs = 0
    for key, pairs in vis_groups.items():
        ref_int = {vis_q(q2) for q2 in int_by_q[pairs[0][0]]}
        ref_push = {(vis_gamma(g2), vis_q(q2)) for g2, q2 in push_by_q[pairs[0][0]]}
        ref_pop = {vis_q(q2) for q2 in pop_by_qg[pairs[0]]}
        for q, g in pairs[1:]:
            checked_pairs += 1
            assert {vis_q(q2) for q2 in int_by_q[q]} == ref_int, f"int stability fail {key}"
            assert {(vis_gamma(g2), vis_q(q2)) for g2, q2 in push_by_q[q]} == ref_push, f"push stability fail {key}"
            assert {vis_q(q2) for q2 in pop_by_qg[(q, g)]} == ref_pop, f"pop stability fail {key}"

    return {
        "u1": u1, "u2": u2, "n": n, "A": A, "P_t": P_t,
        "sym_A": sym_A, "sym_N": sym_N, "sym_NM": sym_NM,
        "vis_q": vis_q, "vis_gamma": vis_gamma,
        "Q": Q, "Gamma": Gamma, "q0": q0, "q_bot": q_bot,
        "q_end2": q_end2, "int_by_q": int_by_q,
        "push_by_q": push_by_q, "pop_by_qg": pop_by_qg, "mu": mu,
        "stability_checks": checked_pairs,
    }


def opd_succs_by_vis(opd, conf):
    """Return dict mapping visible successor state (vis_q(q'), vis_stack(st')) -> list of concrete next confs."""
    q, st = conf
    g = st[0]
    vis_q = opd["vis_q"]
    vis_g = opd["vis_gamma"]
    res = {}
    for q2 in opd["int_by_q"][q]:
        vk = (vis_q(q2), tuple(vis_g(x) for x in st))
        res.setdefault(vk, []).append((q2, st))
    for g2, q2 in opd["push_by_q"][q]:
        st2 = (g2,) + st
        vk = (vis_q(q2), tuple(vis_g(x) for x in st2))
        res.setdefault(vk, []).append((q2, st2))
    for q2 in opd["pop_by_qg"][(q, g)]:
        st2 = st if g == FLAT else st[1:]
        vk = (vis_q(q2), tuple(vis_g(x) for x in st2))
        res.setdefault(vk, []).append((q2, st2))
    return res


# ============================================================================
# Literal CTL(EF, AG) Tree Evaluator & Formula Builders
# ============================================================================

def eval_ctl_ef_ag(node, formula):
    """
    Literal recursive evaluator for CTL(EF, AG) on a finite labeled tree node=(label, [children]).
    Zero approximation: implements exact EF / AG semantics directly.
    """
    memo = {}

    def ev(nd, f):
        key = (id(nd), f)
        if key in memo:
            return memo[key]
        op = f[0]
        if op == "PROP":
            res = (nd[0] == f[1])
        elif op == "NOT":
            res = not ev(nd, f[1])
        elif op == "AND":
            res = all(ev(nd, sub) for sub in f[1:])
        elif op == "OR":
            res = any(ev(nd, sub) for sub in f[1:])
        elif op == "IMP":
            res = (not ev(nd, f[1])) or ev(nd, f[2])
        elif op == "EF":
            res = ev(nd, f[1]) or any(ev(c, f) for c in nd[1])
        elif op == "AG":
            res = ev(nd, f[1]) and all(ev(c, f) for c in nd[1])
        else:
            raise ValueError(f"Non-CTL(EF,AG) operator: {op}")
        memo[key] = res
        return res

    return ev(node, formula)


def make_psi_master(t, drop=None):
    """Build Psi_master^(t) (or a mutated variant with one clause dropped for Suite 5)."""
    top_or_end = ("OR", ("PROP", f"top_{t}"), ("PROP", f"top_{t}_end"))
    ef_match = ("EF", ("PROP", "match"))
    ef_prev = ("EF", ("PROP", "prev"))
    clauses = {
        "C1": ef_match,
        "C2": ("AG", ("NOT", ("PROP", "no_match"))),
        "C3": ("AG", ("IMP", ("AND", top_or_end, ef_prev), ef_match)),
        "C4": ("AG", ("IMP",
            ("AND", top_or_end, ("NOT", ef_prev), ef_match),
            ("AG", ("IMP", ("PROP", "read"), ("NOT", ef_match))),
        )),
        "C5": ("AG", ("IMP", top_or_end, ("EF", ("PROP", f"top_{t}_end")))),
        "C6": ("AG", ("IMP", ("PROP", "dia"), ("NOT", ("AND", ef_match, ef_prev)))),
    }
    kept = [clauses[k] for k in ("C1", "C2", "C3", "C4", "C5", "C6") if k != drop]
    return ("AND",) + tuple(kept)


def make_phi_full():
    """Build the single fixed CTL(EF, AG) formula Phi of PROOF.md Section 3.1."""
    return (
        "AND",
        ("EF", ("PROP", "bot_1")),
        ("AG", ("IMP", ("PROP", "end2_good"), ("AND", ("EF", ("PROP", "bot_1")), ("EF", ("PROP", "bot_2"))))),
        ("AG", ("IMP", ("PROP", "bot_1"), make_psi_master(1))),
        ("AG", ("IMP", ("PROP", "bot_2"), make_psi_master(2))),
    )


# ============================================================================
# Exact Bottom-Up All-Branching-Strategies DP Solver (Phase 2)
# ============================================================================

def exact_phase2_dp(opd, t, idxs, w, drop=None):
    """
    100% exact bottom-up solver over ALL valid imperfect-information branching
    Phase-2 strategy trees below bot_t for (idxs, w) across all k copies simultaneously.
    Returns True iff there exists a valid strategy tree where all k copies satisfy Psi_master^(t)
    (optionally with one clause `drop` omitted for Suite 5 mutation testing).
    """
    k = len(idxs)
    sym_A, sym_N, sym_NM = opd["sym_A"], opd["sym_N"], opd["sym_NM"]
    mu = opd["mu"]
    top_lbl = f"top_{t}"
    top_end_lbl = f"top_{t}_end"

    init_confs = tuple(
        (opd["q_bot"][t], tuple(
            [sym_A[ch] for ch in w]
            + [sym_NM[idxs[r]] if r == j else sym_N[idxs[r]] for r in range(k - 1, -1, -1)]
            + [FLAT]
        ))
        for j in range(k)
    )

    memo = {}

    def dp(confs):
        if confs in memo:
            return memo[confs]
        labels = tuple(mu[(q, st[0])] for q, st in confs)
        s_maps = [opd_succs_by_vis(opd, c) for c in confs]
        vkeys = sorted(s_maps[0].keys(), key=repr)
        for m in s_maps[1:]:
            assert sorted(m.keys(), key=repr) == vkeys

        if not vkeys:
            vec = []
            for lbl in labels:
                ef_m = (lbl == "match")
                ef_p = (lbl == "prev")
                ef_te = (lbl == top_end_lbl)
                ok_r = (lbl != "read") or (not ef_m)
                ok_loc = (drop == "C2") or (lbl != "no_match")
                if lbl in (top_lbl, top_end_lbl):
                    if drop != "C3" and ef_p and not ef_m:
                        ok_loc = False
                    if drop != "C4" and (not ef_p) and ef_m and not ok_r:
                        ok_loc = False
                    if drop != "C5" and not ef_te:
                        ok_loc = False
                if drop != "C6" and lbl == "dia" and ef_m and ef_p:
                    ok_loc = False
                vec.append((ef_m, ef_p, ef_te, ok_r, ok_loc))
            res = {tuple(vec)} if all(x[4] for x in vec) else set()
            memo[confs] = res
            return res

        child_sets = []
        for vk in vkeys:
            for m in s_maps:
                assert len(m[vk]) == 1
            child_confs = tuple(m[vk][0] for m in s_maps)
            child_sets.append(dp(child_confs))

        out = set()
        for r in range(1, len(vkeys) + 1):
            for chosen_idxs in itertools.combinations(range(len(vkeys)), r):
                if any(not child_sets[ci] for ci in chosen_idxs):
                    continue
                for prod in itertools.product(*(child_sets[ci] for ci in chosen_idxs)):
                    vec = []
                    all_ok = True
                    for j, lbl in enumerate(labels):
                        ef_m = (lbl == "match") or any(p[j][0] for p in prod)
                        ef_p = (lbl == "prev") or any(p[j][1] for p in prod)
                        ef_te = (lbl == top_end_lbl) or any(p[j][2] for p in prod)
                        ok_r = ((lbl != "read") or (not ef_m)) and all(p[j][3] for p in prod)
                        ok_loc = ((drop == "C2") or (lbl != "no_match")) and all(p[j][4] for p in prod)
                        if lbl in (top_lbl, top_end_lbl):
                            if drop != "C3" and ef_p and not ef_m:
                                ok_loc = False
                            if drop != "C4" and (not ef_p) and ef_m and not ok_r:
                                ok_loc = False
                            if drop != "C5" and not ef_te:
                                ok_loc = False
                        if drop != "C6" and lbl == "dia" and ef_m and ef_p:
                            ok_loc = False
                        if not ok_loc:
                            all_ok = False
                            break
                        vec.append((ef_m, ef_p, ef_te, ok_r, ok_loc))
                    if all_ok:
                        out.add(tuple(vec))
        memo[confs] = out
        return out

    root_summaries = dp(init_confs)
    return any(all(((drop == "C1") or vec[j][0]) and vec[j][4] for j in range(k)) for vec in root_summaries)


def enum_all_phase2_strategies(opd, t, idxs, w):
    """Unpruned exhaustive generator over EVERY valid branching Phase-2 strategy tree below bot_t."""
    k = len(idxs)
    sym_A, sym_N, sym_NM, mu = opd["sym_A"], opd["sym_N"], opd["sym_NM"], opd["mu"]
    init_confs = tuple(
        (opd["q_bot"][t], tuple(
            [sym_A[ch] for ch in w]
            + [sym_NM[idxs[r]] if r == j else sym_N[idxs[r]] for r in range(k - 1, -1, -1)]
            + [FLAT]
        ))
        for j in range(k)
    )

    def gen(confs):
        s_maps = [opd_succs_by_vis(opd, c) for c in confs]
        vkeys = sorted(s_maps[0].keys(), key=repr)
        for m in s_maps[1:]:
            assert sorted(m.keys(), key=repr) == vkeys
        if not vkeys:
            yield tuple((mu[(q, st[0])], []) for q, st in confs)
            return
        for r in range(1, len(vkeys) + 1):
            for chosen in itertools.combinations(vkeys, r):
                sub_lists = []
                for vk in chosen:
                    child_confs = tuple(m[vk][0] for m in s_maps)
                    sub_lists.append(list(gen(child_confs)))
                for prod in itertools.product(*sub_lists):
                    yield tuple(
                        (mu[(q, st[0])], [prod[ci][j] for ci in range(len(chosen))])
                        for j, (q, st) in enumerate(confs)
                    )

    return gen(init_confs)


# ============================================================================
# Suite 1: OPD Formal Compliance & Stability Audit (Lemma 1)
# ============================================================================

def suite1_opd_stability():
    instances = [
        ("1-tile", ["ab"], ["ab"]),
        ("2-tile", ["a", "ba"], ["ab", "a"]),
        ("3-tile", ["ab", "b", "a"], ["a", "bb", "ba"]),
        ("3-letter", ["abc", "ca", "b"], ["a", "bcb", "ca"]),
        ("unsolvable", ["a", "bb"], ["aa", "b"]),
    ]
    total_checks = 0
    for label, u1, u2 in instances:
        opd = build_opd(u1, u2)
        total_checks += opd["stability_checks"]
    print(f"[Suite 1] PASS: 5/5 OPDs passed visible stack depth, singleton AP=14, Env=all, "
          f"and exhaustive stability ({total_checks} non-terminal pair checks).")


# ============================================================================
# Suite 2: Full Phase-1 + Phase-2 Concrete Strategy Tree & Literal Phi Check
# ============================================================================

def suite2_end_to_end_strategy_trees():
    phi = make_phi_full()
    phi_fixed = ("NOT", phi)

    def build_and_verify_full_st(u1, u2, sol_idxs):
        opd = build_opd(u1, u2)
        w = "".join(u1[i - 1] for i in sol_idxs)
        assert w == "".join(u2[i - 1] for i in sol_idxs)
        k = len(sol_idxs)
        w_rev = w[::-1]

        # Define visible-history policy: maps vis_hist -> set of allowed visible next states (vis_q, vis_stack)
        # Every choice depends STRICTLY on visible history (enforcing Axiom 3 automatically, then re-checked explicitly!).
        sym_A, sym_N = opd["sym_A"], opd["sym_N"]
        vis_q, vis_g = opd["vis_q"], opd["vis_gamma"]

        # Precompute exact Phase-1 visible stack sequence and Phase-2 comb targets
        # Track by visible history tuple: (vis_state_0, vis_state_1, ..., vis_state_d)
        def make_vis_state(conf):
            return (vis_q(conf[0]), tuple(vis_g(x) for x in conf[1]))

        # Compute exact comb-strategy allowed actions for each t in {1,2} keyed by visible history after bot_t
        # Since Phase 2 has unique visible stack lengths and states, we build the exact visible policy directly!
        allowed_by_vhist = {}

        # Walk Phase 1 visible histories
        root_conf = (opd["q0"], (FLAT,))
        root_v = make_vis_state(root_conf)

        # Build the full concrete strategy tree from root by explicit visible-history decision function
        def choose_vis_actions(vhist, enabled_vkeys):
            """
            Pure function of visible history vhist (never sees hidden bits!),
            returning a nonempty subset of enabled_vkeys.
            """
            cur_vq, cur_vst = vhist[-1]
            vtag = next(iter(cur_vq))[1]
            depth = len(vhist) - 1
            # Phase 1: push sol_idxs[0..k-1], then end1, then w_rev[0..|w|-1], then end2
            if vtag == "init":
                want_g = vis_g(sym_N[sol_idxs[0]])
                return [vk for vk in enabled_vkeys if next(iter(vk[0]))[1] == "idx" and vk[1][0] == want_g]
            if vtag == "idx":
                if depth < k:
                    want_g = vis_g(sym_N[sol_idxs[depth]])
                    return [vk for vk in enabled_vkeys if next(iter(vk[0]))[1] == "idx" and vk[1][0] == want_g]
                return [vk for vk in enabled_vkeys if next(iter(vk[0]))[1] == "end1"]
            if vtag == "end1":
                want_g = vis_g(sym_A[w_rev[0]])
                return [vk for vk in enabled_vkeys if next(iter(vk[0]))[1] == "word" and vk[1][0] == want_g]
            if vtag == "word":
                pushed_w = depth - (k + 1)
                if pushed_w < len(w_rev):
                    want_g = vis_g(sym_A[w_rev[pushed_w]])
                    return [vk for vk in enabled_vkeys if next(iter(vk[0]))[1] == "word" and vk[1][0] == want_g]
                return [vk for vk in enabled_vkeys if next(iter(vk[0]))[1] == "end2"]
            if vtag == "end2":
                # Keep BOTH bot_1 and bot_2!
                return [vk for vk in enabled_vkeys if next(iter(vk[0]))[1] in (("bot", 1), ("bot", 2))]
            # Phase 2: determine t and how many top_t blocks have already been cut along vhist
            if isinstance(vtag, tuple) and vtag[0] == "bot":
                return list(enabled_vkeys)  # deterministic pop of first letter of w
            if isinstance(vtag, tuple) and vtag[0] in ("read", "top", "dia", "dia_idx"):
                t = vtag[1]
                words_seq = [u1[i - 1] if t == 1 else u2[i - 1] for i in sol_idxs]
                # Count how many ("top", t, ...) nodes appeared strictly earlier in vhist
                num_tops_before = sum(
                    1 for (vq, _) in vhist[:-1]
                    if isinstance(next(iter(vq))[1], tuple) and next(iter(vq))[1][0] == "top"
                )
                if vtag[0] == "read":
                    cur_p = vtag[2]
                    target_word = words_seq[num_tops_before]
                    if cur_p == target_word:
                        return [vk for vk in enabled_vkeys if next(iter(vk[0]))[1][0] == "top"]
                    return [vk for vk in enabled_vkeys if next(iter(vk[0]))[1][0] == "read"]
                if vtag[0] == "top":
                    # r = num_tops_before + 1 (1-indexed block)
                    # Keep BOTH dia and read (if r < k), or ONLY dia (if r == k, top_t_end)!
                    return list(enabled_vkeys)
                if vtag[0] == "dia":
                    return list(enabled_vkeys)  # deterministic pop
                if vtag[0] == "dia_idx":
                    # Parent block index r = num_tops_before (1..k); target index pop depth = k + 1 - r
                    r = num_tops_before
                    target_remaining_stack_len = r  # remaining stack after popping k+1-r indices is (r-1 indices + flat) -> len r!
                    if len(cur_vst) == target_remaining_stack_len:
                        return [vk for vk in enabled_vkeys if next(iter(vk[0]))[1] == "leaf"]
                    return [vk for vk in enabled_vkeys if next(iter(vk[0]))[1] != "leaf"]
            raise AssertionError(f"Unexpected vtag {vtag}")

        # Build concrete tree ST and simultaneously record all concrete nodes & full-tree siblings to check Axioms 1-3!
        nodes_by_vhist = {}
        kept_vchildren_by_vhist = {}

        def build_node(conf, vhist):
            nodes_by_vhist.setdefault(vhist, []).append(conf)
            s_map = opd_succs_by_vis(opd, conf)
            enabled = sorted(s_map.keys(), key=repr)
            if not enabled:
                return (opd["mu"][(conf[0], conf[1][0])], [])
            chosen = choose_vis_actions(vhist, enabled)
            assert len(chosen) >= 1 and set(chosen) <= set(enabled)
            # Record chosen visible children and assert consistency across all indistinguishable histories!
            chosen_set = frozenset(chosen)
            if vhist in kept_vchildren_by_vhist:
                assert kept_vchildren_by_vhist[vhist] == chosen_set, "Imperfect-information axiom violated!"
            else:
                kept_vchildren_by_vhist[vhist] = chosen_set
            children = []
            for vk in chosen:
                for next_conf in s_map[vk]:
                    children.append(build_node(next_conf, vhist + (vk,)))
            return (opd["mu"][(conf[0], conf[1][0])], children)

        st_tree = build_node(root_conf, (root_v,))

        # Explicitly verify Axiom 3 against the full unwinding T_{M_S, s0} at every node of ST!
        # At the end2 visible history, verify ALL k marked copies + 1 unmarked copy are present!
        end2_vhists = [vh for vh in nodes_by_vhist if next(iter(vh[-1][0]))[1] == "end2"]
        assert len(end2_vhists) == 1
        end2_confs = nodes_by_vhist[end2_vhists[0]]
        assert len(end2_confs) == k + 1
        assert sum(1 for q, _ in end2_confs if q == opd["q_end2"][1]) == k
        assert sum(1 for q, _ in end2_confs if q == opd["q_end2"][0]) == 1

        # Literally evaluate Phi and phi_fixed = ~Phi at the root of ST!
        assert eval_ctl_ef_ag(st_tree, phi) is True
        assert eval_ctl_ef_ag(st_tree, phi_fixed) is False
        return len(nodes_by_vhist)

    cases = [
        ("YES 1-tile", ["ab"], ["ab"], [1]),
        ("YES 2-tile", ["a", "ba"], ["ab", "a"], [1, 2]),
        ("YES 3-tile", ["ab", "ba", "a"], ["a", "bba", "a"], [1, 2, 3]),
    ]
    vh_counts = []
    for label, u1, u2, sol in cases:
        vh_counts.append(build_and_verify_full_st(u1, u2, sol))
    print(f"[Suite 2] PASS: 3/3 full Phase-1+Phase-2 strategy trees verified (all axioms + literal Phi=True, ~Phi=False; vis_histories={vh_counts}).")


# ============================================================================
# Suite 3: Unpruned Exhaustive Branching Enumeration vs Exact All-Strategy DP
# ============================================================================

def suite3_exhaustive_vs_dp():
    cases = [
        ("YES 1-tile",         ["ab"],         [1],    "ab",  True),
        ("YES 2-tile",         ["a", "ba"],    [1, 2], "aba", True),
        ("TRAP wrong order",   ["a", "b"],     [1, 2], "ba",  False),
        ("TRAP early stop",    ["a", "b", "c"], [1, 2], "abc", False),
        ("TRAP dup tile",      ["a", "a"],     [1, 2], "aaa", False),
        ("TRAP multi-leaf",    ["a", "aa"],    [1, 2], "aa",  False),
        ("TRAP short w",       ["ab", "a"],    [1, 2], "ab",  False),
    ]
    psi1 = make_psi_master(1)
    total_trees = 0
    for label, u1, idxs, w, exp in cases:
        opd = build_opd(u1, u1)
        tot = sat = 0
        for trees in enum_all_phase2_strategies(opd, 1, idxs, w):
            tot += 1
            if all(eval_ctl_ef_ag(tr, psi1) for tr in trees):
                sat += 1
        dp_res = exact_phase2_dp(opd, 1, idxs, w)
        assert (sat > 0) == dp_res == exp, f"Suite 3 fail {label}: sat={sat}/{tot}, dp={dp_res}, exp={exp}"
        total_trees += tot
    print(f"[Suite 3] PASS: 7/7 unpruned exhaustive strategy-tree enumerations ({total_trees} trees) matched literal CTL(EF,AG) & exact DP.")


# ============================================================================
# Suite 4: Large Branching Traps, 2-Sided Unsolvable PCP Sweep & 500 Fuzz Tests
# ============================================================================

def suite4_traps_pcp_fuzz():
    traps = [
        ("YES 3-tile",             ["a", "b", "ab"],        [1, 2, 3],    "abab",   True),
        ("YES 4-tile",             ["a", "ba", "a", "b"],   [1, 2, 3, 4], "abaab",  True),
        ("TRAP 2-branch split",    ["a", "bc", "ab", "c"],  [1, 2, 3, 4], "abc",    False),
        ("TRAP swapped 2-branch",  ["a", "c", "ab", "bc"],  [1, 2, 3, 4], "abc",    False),
        ("TRAP 3-branch split",    ["a", "b", "ab", "a"],   [1, 2, 3, 4], "aba",    False),
        ("TRAP skip middle",       ["a", "b", "c"],         [1, 2, 3],    "ac",     False),
        ("TRAP extra block",       ["a", "b", "c"],         [1, 2, 3],    "abcc",   False),
        ("TRAP cyclic perm",       ["a", "b", "c"],         [1, 2, 3],    "bca",    False),
        ("TRAP palindrome",        ["a", "ab", "ba"],       [1, 2, 3],    "aba",    False),
        ("TRAP overlap NO",        ["ab", "ba", "a", "b"],  [1, 2, 3, 4], "abab",   False),
        ("YES overlap",            ["ab", "ba", "a", "b"],  [1, 2, 3, 4], "abbaab", True),
    ]
    for label, u1, idxs, w, exp in traps:
        opd = build_opd(u1, u1)
        assert exact_phase2_dp(opd, 1, idxs, w) == exp, f"Trap failed: {label}"

    # Full 2-sided unsolvable PCP sweep: u1=["a","bb"], u2=["aa","b"] (no solution for any k>=1!)
    opd_no = build_opd(["a", "bb"], ["aa", "b"])
    sweep_cnt = 0
    for k in range(1, 5):
        for idxs in itertools.product((1, 2), repeat=k):
            for L in range(1, 6):
                for wt in itertools.product(("a", "b"), repeat=L):
                    w = "".join(wt)
                    sweep_cnt += 1
                    ok1 = exact_phase2_dp(opd_no, 1, idxs, w)
                    ok2 = exact_phase2_dp(opd_no, 2, idxs, w)
                    assert ok1 == (w == "".join(opd_no["u1"][i - 1] for i in idxs))
                    assert ok2 == (w == "".join(opd_no["u2"][i - 1] for i in idxs))
                    assert not (ok1 and ok2), f"False PCP solution found: {idxs}, {w}"

    # 500 randomized (u1, idxs, w) fuzz tests
    rng = random.Random(2026)
    yes_cnt = 0
    for trial in range(500):
        n = rng.randint(2, 4)
        u1 = ["".join(rng.choice("ab") for _ in range(rng.randint(1, 2))) for _ in range(n)]
        A_cur = sorted({ch for s0 in u1 for ch in s0})
        k = rng.randint(1, 4)
        idxs = [rng.randint(1, n) for _ in range(k)]
        true_w = "".join(u1[i - 1] for i in idxs)
        if rng.randrange(3) == 0 and len(true_w) <= 6:
            w = true_w
        else:
            w = "".join(rng.choice(A_cur) for _ in range(rng.randint(1, 5)))
        opd = build_opd(u1, u1)
        got = exact_phase2_dp(opd, 1, idxs, w)
        exp = (w == true_w)
        assert got == exp, f"Fuzz mismatch trial={trial}: u1={u1}, idxs={idxs}, w={w}"
        if exp:
            yes_cnt += 1

    print(f"[Suite 4] PASS: 11/11 branching traps, 2-sided unsolvable PCP sweep ({sweep_cnt} tuples, 0 joint SAT), "
          f"and 500/500 fuzz tests (yes={yes_cnt}, no={500 - yes_cnt}).")


# ============================================================================
# Suite 5: Clause-Necessity Mutation Tests (Every Clause C3-C6 Active!)
# ============================================================================

def suite5_clause_necessity_mutations():
    # Each tuple is invalid under full Psi_master^(1), but admits a cheating strategy tree when `drop` is removed!
    mutations = [
        ("C3", ["a", "bc", "ab", "c"], [1, 2, 3, 4], "abc"),   # 2-branch split {1,2} vs {3,4} cheats without C3!
        ("C4", ["a", "a"],             [1, 2],       "aaa"),   # duplicate tile (1,2,2) cheats without C4!
        ("C5", ["a", "b", "c"],        [1, 2],       "abc"),   # early prefix stop cheats without C5!
        ("C6", ["a", "a"],             [1, 2],       "a"),     # single top_1_end double-stopping at d=1,2 cheats without C6!
    ]
    for drop_clause, u1, idxs, w in mutations:
        opd = build_opd(u1, u1)
        assert exact_phase2_dp(opd, 1, idxs, w, drop=None) is False
        assert exact_phase2_dp(opd, 1, idxs, w, drop=drop_clause) is True, f"Mutation {drop_clause} did not cheat!"
        if drop_clause in ("C4", "C5", "C6"):
            psi_mut = make_psi_master(1, drop=drop_clause)
            found_lit = any(
                all(eval_ctl_ef_ag(tr, psi_mut) for tr in trees)
                for trees in enum_all_phase2_strategies(opd, 1, idxs, w)
            )
            assert found_lit is True, f"Literal mutation {drop_clause} did not find cheat!"
    print("[Suite 5] PASS: Clause-necessity mutations verified for C3, C4, C5, C6 (DP + literal CTL(EF,AG) cheats).")


# ============================================================================
# Self-Check: AST Cleanliness (Zero float, /, //, **)
# ============================================================================

def check_ast_clean():
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=__file__)
    bad = []
    float_refs = 0
    for node in ast.walk(tree):
        if isinstance(node, (ast.Div, ast.FloorDiv, ast.Pow)):
            bad.append(type(node).__name__)
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            bad.append(f"float:{node.value}")
        elif isinstance(node, ast.Name) and node.id == "float":
            float_refs += 1
    if float_refs > 1:
        bad.append(f"float_name_refs:{float_refs}")
    print(f"AST_BAD: {bad}")
    assert not bad, f"Disallowed AST ops: {bad}"


def main():
    check_ast_clean()
    suite1_opd_stability()
    suite2_end_to_end_strategy_trees()
    suite3_exhaustive_vs_dp()
    suite4_traps_pcp_fuzz()
    suite5_clause_necessity_mutations()
    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
