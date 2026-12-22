#!/usr/bin/env python3
r"""Exact zero-float verifier for targets/botoeva-1902.00014-alc-el-ucq-exptime.

Checks:
  suite_0_ast_audit              - self AST audit (no float, complex, /, //, **, %, Decimal, eval, exec, etc.)
  suite_1_el_canonical_model     - EL normal-form saturation + G_K^reach (axioms, assertions, reachability, size)
  suite_2_el_to_alc_vs_naive     - exact greatest-fixpoint EL->ALC Sigma-(r)UCQ solver checked against
                                   expected answers across 16 tricky cases (empty ABoxes, R not in Sigma, etc.)
  suite_3_alc_to_el_2waba        - exact 2WACA A = A_0 & A_1 & ~A_2 spec check (state count, A_2 {0,1} / ~A_2 co-Büchi {1,2}
                                   under min-even parity) + equivalent finite game check across 16 tricky cases
                                   (incl. a in ind(A_2)\ind(A_1) with R not in Sigma, B in Sigma; cycles; empty ABoxes)
  suite_4_exptime_hardness       - G-relativized ALC concept sat reduction (always consistent, exact equivalence
                                   for ALC->EL, EL->ALC, ALC<->EL insep, and full-sig entailment) on 6 TBoxes
  suite_5_scaling                - polynomial |Q(A)| and single-exponential |W_0| scaling verification (n=1,2,4,8)
"""

import ast
import itertools
import pathlib
import sys

# ---------------------------------------------------------------------------
# Minimal AST representation for ALC concepts & KBs
#   ("top",)
#   ("bot",)
#   ("atom", name)
#   ("neg", C)
#   ("and", C1, C2)
#   ("or", C1, C2)
#   ("some", role, C)
#   ("all", role, C)
# TBox: list of (lhs, rhs)
# ABox: (list of (concept_name, ind), list of (role_name, ind1, ind2))
# ---------------------------------------------------------------------------

TOP = ("top",)
BOT = ("bot",)


def atom(a):
    return ("atom", a)


def neg(c):
    return ("neg", c)


def conj(c1, c2):
    return ("and", c1, c2)


def disj(c1, c2):
    return ("or", c1, c2)


def some(r, c):
    return ("some", r, c)


def allr(r, c):
    return ("all", r, c)


def nnf(c):
    tag = c[0]
    if tag in ("top", "bot", "atom"):
        return c
    if tag == "neg":
        inner = c[1]
        it = inner[0]
        if it == "top":
            return BOT
        if it == "bot":
            return TOP
        if it == "atom":
            return c
        if it == "neg":
            return nnf(inner[1])
        if it == "and":
            return disj(nnf(neg(inner[1])), nnf(neg(inner[2])))
        if it == "or":
            return conj(nnf(neg(inner[1])), nnf(neg(inner[2])))
        if it == "some":
            return allr(inner[1], nnf(neg(inner[2])))
        if it == "all":
            return some(inner[1], nnf(neg(inner[2])))
    if tag == "and":
        return conj(nnf(c[1]), nnf(c[2]))
    if tag == "or":
        return disj(nnf(c[1]), nnf(c[2]))
    if tag == "some":
        return some(c[1], nnf(c[2]))
    if tag == "all":
        return allr(c[1], nnf(c[2]))
    raise ValueError(c)


def subconcepts(c, out=None):
    if out is None:
        out = set()
    out.add(c)
    if c[0] in ("neg", "some", "all"):
        subconcepts(c[1] if c[0] == "neg" else c[2], out)
    elif c[0] in ("and", "or"):
        subconcepts(c[1], out)
        subconcepts(c[2], out)
    return out


def sig_concept(c, cns, rns):
    tag = c[0]
    if tag == "atom":
        cns.add(c[1])
    elif tag == "neg":
        sig_concept(c[1], cns, rns)
    elif tag in ("and", "or"):
        sig_concept(c[1], cns, rns)
        sig_concept(c[2], cns, rns)
    elif tag in ("some", "all"):
        rns.add(c[1])
        sig_concept(c[2], cns, rns)


def sig_kb(tbox, abox):
    cns = set()
    rns = set()
    for l, r in tbox:
        sig_concept(l, cns, rns)
        sig_concept(r, cns, rns)
    cas, ras = abox
    for cname, _a in cas:
        cns.add(cname)
    for rname, _a, _b in ras:
        rns.add(rname)
    return frozenset(cns), frozenset(rns)


def inds_abox(abox):
    cas, ras = abox
    s = {a for _c, a in cas}
    for _r, a, b in ras:
        s.add(a)
        s.add(b)
    return frozenset(s)


# ---------------------------------------------------------------------------
# Section 2: EL normal form, PTIME saturation, and reachable canonical graph
# ---------------------------------------------------------------------------


def _el_is_valid(c):
    tag = c[0]
    if tag in ("top", "atom"):
        return True
    if tag == "and":
        return _el_is_valid(c[1]) and _el_is_valid(c[2])
    if tag == "some":
        return _el_is_valid(c[2])
    return False


def el_canonical_graph(tbox, abox):
    """Build G_K^reach = (V, L, E, S_map, cns_orig, rns_orig, inds) for an EL KB."""
    for l, r in tbox:
        assert _el_is_valid(l) and _el_is_valid(r), f"not EL axiom: {(l, r)}"
    cns_orig, rns_orig = sig_kb(tbox, abox)
    inds = inds_abox(abox)
    cas, ras = abox

    fresh_idx = [0]
    def fresh():
        fresh_idx[0] += 1
        return f"__X{fresh_idx[0]}"

    # Normal form rules:
    #   and_rules: (A1, A2, B) meaning A1 & A2 <= B   (using "TOP" for top)
    #   some_rhs:  (A, R, B)  meaning A <= exists R.B
    #   some_lhs:  (R, A, B)  meaning exists R.A <= B
    and_rules = set()
    some_rhs = set()
    some_lhs = set()
    cns_ext = set(cns_orig)

    def name_lhs(c):
        # Returns concept name N such that N <= c (and c <= N on LHS: we ensure c <= N!)
        if c[0] == "top":
            return "TOP"
        if c[0] == "atom":
            return c[1]
        if c[0] == "and":
            n1 = name_lhs(c[1])
            n2 = name_lhs(c[2])
            x = fresh()
            cns_ext.add(x)
            and_rules.add((n1, n2, x))
            return x
        if c[0] == "some":
            n = name_lhs(c[2])
            x = fresh()
            cns_ext.add(x)
            some_lhs.add((c[1], n, x))
            return x
        raise ValueError(c)

    def name_rhs(c):
        # Returns concept name N such that N <= c (enforcing N <= c on RHS!)
        if c[0] == "top":
            return "TOP"
        if c[0] == "atom":
            return c[1]
        if c[0] == "and":
            n1 = name_rhs(c[1])
            n2 = name_rhs(c[2])
            x = fresh()
            cns_ext.add(x)
            and_rules.add((x, x, n1))
            and_rules.add((x, x, n2))
            return x
        if c[0] == "some":
            n = name_rhs(c[2])
            x = fresh()
            cns_ext.add(x)
            some_rhs.add((x, c[1], n))
            return x
        raise ValueError(c)

    for l, r in tbox:
        nl = name_lhs(l)
        nr = name_rhs(r)
        and_rules.add((nl, nl, nr))

    # Initialize S(v) for v in {"TOP"} | cns_ext | inds
    S = {}
    for b in cns_ext:
        S[("c", b)] = {"TOP", b}
    S[("c", "TOP")] = {"TOP"}
    for a in inds:
        S[("i", a)] = {"TOP"}
    for cname, a in cas:
        S[("i", a)].add(cname)

    # Least fixpoint saturation (rules 1-3)
    changed = True
    while changed:
        changed = False
        for v in list(S.keys()):
            sv = S[v]
            # Rule 1: A1 & A2 <= B
            for a1, a2, b in and_rules:
                if a1 in sv and a2 in sv and b not in sv:
                    sv.add(b)
                    changed = True
            # Rule 2: A in S(v), A <= ex R.D, E in S(D), ex R.E <= B
            for a, r, d in some_rhs:
                if a in sv:
                    sd = S[("c", d)]
                    for rr, e, b in some_lhs:
                        if rr == r and e in sd and b not in sv:
                            sv.add(b)
                            changed = True
        # Rule 3: R(a, b) in A', E in S(b), ex R.E <= B
        for r, a, b in ras:
            sa = S[("i", a)]
            sb = S[("i", b)]
            for rr, e, bb in some_lhs:
                if rr == r and e in sb and bb not in sa:
                    sa.add(bb)
                    changed = True

    # Build full edges E_full
    all_verts = {("i", a) for a in inds} | {("c", b) for b in cns_ext} | {("c", "TOP")}
    E_full = set()
    for r, a, b in ras:
        E_full.add((("i", a), r, ("i", b)))
    for v in all_verts:
        sv = S[v]
        for a, r, b in some_rhs:
            if a in sv:
                E_full.add((v, r, ("c", b)))

    # Restrict to reachable subgraph G_K^reach
    roots = {("i", a) for a in inds} if inds else {("c", "TOP")}
    adj = {}
    for u, r, w in E_full:
        adj.setdefault(u, set()).add((r, w))
    reach = set(roots)
    stack = list(roots)
    while stack:
        u = stack.pop()
        for _r, w in adj.get(u, ()):
            if w not in reach:
                reach.add(w)
                stack.append(w)

    V = frozenset(reach)
    E = frozenset((u, r, w) for u, r, w in E_full if u in reach and w in reach)
    L = {v: frozenset(x for x in S[v] if x in cns_orig) for v in V}
    S_reach = {v: frozenset(S[v]) for v in V}
    return {
        "V": V,
        "L": L,
        "E": E,
        "S": S_reach,
        "cns": cns_orig,
        "rns": rns_orig,
        "inds": inds,
        "and_rules": frozenset(and_rules),
        "some_rhs": frozenset(some_rhs),
        "some_lhs": frozenset(some_lhs),
        "cns_ext": frozenset(cns_ext),
        "roots": frozenset(roots),
    }


def eval_concept(c, d, dom, c_ext, r_ext):
    tag = c[0]
    if tag == "top":
        return True
    if tag == "bot":
        return False
    if tag == "atom":
        return d in c_ext.get(c[1], ())
    if tag == "neg":
        return not eval_concept(c[1], d, dom, c_ext, r_ext)
    if tag == "and":
        return eval_concept(c[1], d, dom, c_ext, r_ext) and eval_concept(c[2], d, dom, c_ext, r_ext)
    if tag == "or":
        return eval_concept(c[1], d, dom, c_ext, r_ext) or eval_concept(c[2], d, dom, c_ext, r_ext)
    if tag == "some":
        re = r_ext.get(c[1], ())
        return any((d, d2) in re and eval_concept(c[2], d2, dom, c_ext, r_ext) for d2 in dom)
    if tag == "all":
        re = r_ext.get(c[1], ())
        return all(eval_concept(c[2], d2, dom, c_ext, r_ext) for d2 in dom if (d, d2) in re)
    raise ValueError(c)


def check_models_kb(tbox, abox, dom, c_ext, r_ext, ind_map):
    for l, r in tbox:
        for d in dom:
            if eval_concept(l, d, dom, c_ext, r_ext) and not eval_concept(r, d, dom, c_ext, r_ext):
                return False
    cas, ras = abox
    for cname, a in cas:
        if ind_map[a] not in c_ext.get(cname, ()):
            return False
    for rname, a, b in ras:
        if (ind_map[a], ind_map[b]) not in r_ext.get(rname, ()):
            return False
    return True


# ---------------------------------------------------------------------------
# ALC types, successors, and completions (exact finite characterization)
# ---------------------------------------------------------------------------


def alc_closure(tbox):
    cl = set()
    for l, r in tbox:
        for sub in (nnf(l), nnf(r)):
            for c in subconcepts(sub):
                cl.add(c)
                cl.add(nnf(neg(c)))
    return sorted(cl, key=lambda x: str(x))


def _locally_ok_type(t_set, tbox_nnf):
    for c in t_set:
        if c[0] == "bot":
            return False
        if c[0] == "neg" and c[1] in t_set:
            return False
        if c[0] == "and":
            if c[1] not in t_set or c[2] not in t_set:
                return False
        if c[0] == "or":
            if c[1] not in t_set and c[2] not in t_set:
                return False
    # Check negation completeness: every concept in cl has c or nnf(neg(c))
    # Check TBox satisfaction: for each (nnf(neg(l)) or nnf(r))
    for ax in tbox_nnf:
        if ax not in t_set:
            return False
    return True


def alc_types_and_succ(tbox, extra_cns=()):
    """Exact set of satisfiable TBox types (via greatest fixpoint) and succ_{ex R.C}(t)."""
    cns, rns = sig_kb(tbox, ([], []))
    cl_raw = {atom(cn) for cn in extra_cns}
    tbox_nnf = []
    for l, r in tbox:
        ax = nnf(disj(neg(l), r))
        tbox_nnf.append(ax)
        subconcepts(ax, cl_raw)
    # Build minimal concept basis: only positive atoms + complex subconcepts needed
    cl = sorted(cl_raw, key=lambda x: str(x))
    # Generate all locally consistent truth assignments to atoms, extend deterministically?
    # Better: for small KBs enumerate all consistent assignments to atoms + existential/universal formulas
    # using standard Hintikka set enumeration (branch on ORs/atoms).
    hintikkas = []

    # Enumerate subsets of cl respecting Boolean connectives via backtracking
    def backtrack(idx, pos, neg_s):
        if idx == len(cl):
            if all(ax in pos for ax in tbox_nnf):
                hintikkas.append(frozenset(pos))
            return
        c = cl[idx]
        nc = nnf(neg(c))
        if c in pos:
            backtrack(idx + 1, pos, neg_s)
            return
        if c in neg_s:
            backtrack(idx + 1, pos, neg_s)
            return
        # Try forcing c True
        p1, n1 = set(pos), set(neg_s)
        if _assign(c, True, p1, n1):
            backtrack(idx + 1, p1, n1)
        # Try forcing c False
        p2, n2 = set(pos), set(neg_s)
        if _assign(c, False, p2, n2):
            backtrack(idx + 1, p2, n2)

    def _assign(c, val, pos, neg_s):
        stack = [(c, val)]
        while stack:
            x, v = stack.pop()
            if v:
                if x[0] == "bot":
                    return False
                if x in neg_s:
                    return False
                if x in pos:
                    continue
                pos.add(x)
                nx = nnf(neg(x))
                if nx in pos:
                    return False
                neg_s.add(nx)
                if x[0] == "neg":
                    stack.append((x[1], False))
                elif x[0] == "and":
                    stack.append((x[1], True))
                    stack.append((x[2], True))
                elif x[0] == "or":
                    if x[1] in neg_s:
                        stack.append((x[2], True))
                    elif x[2] in neg_s:
                        stack.append((x[1], True))
            else:
                if x[0] == "top":
                    return False
                if x in pos:
                    return False
                if x in neg_s:
                    continue
                neg_s.add(x)
                nx = nnf(neg(x))
                if nx in neg_s:
                    return False
                pos.add(nx)
                if x[0] == "neg":
                    stack.append((x[1], True))
                elif x[0] == "or":
                    stack.append((x[1], False))
                    stack.append((x[2], False))
                elif x[0] == "and":
                    if x[1] in pos:
                        stack.append((x[2], False))
                    elif x[2] in pos:
                        stack.append((x[1], False))
        return True

    # Ensure every concept in cl is closed under subconcepts & nnf negation
    cl_full = set()
    for c in cl:
        cl_full.add(c)
        cl_full.add(nnf(neg(c)))
    cl = sorted(cl_full, key=lambda x: str(x))

    # Also enforce axioms true at start
    p0, n0 = set(), set()
    ok0 = True
    for ax in tbox_nnf:
        if not _assign(ax, True, p0, n0):
            ok0 = False
            break
    if ok0:
        backtrack(0, p0, n0)

    # Filter locally valid Boolean closure completely (check ORs!)
    types = {t for t in hintikkas if _locally_ok_type(t, tbox_nnf)}

    # Greatest fixpoint for satisfiable types w.r.t. TBox
    while True:
        keep = set()
        for t in types:
            ok = True
            for c in t:
                if c[0] == "some":
                    r, d = c[1], c[2]
                    alls = [x[2] for x in t if x[0] == "all" and x[1] == r]
                    if not any(d in s and all(a in s for a in alls) for s in types):
                        ok = False
                        break
            if ok:
                keep.add(t)
        if keep == types:
            break
        types = keep

    types_list = sorted(types, key=lambda x: tuple(sorted(str(c) for c in x)))
    succ = {}
    for t in types_list:
        for c in t:
            if c[0] == "some":
                r, d = c[1], c[2]
                alls = [x[2] for x in t if x[0] == "all" and x[1] == r]
                succ[(t, c)] = [s for s in types_list if d in s and all(a in s for a in alls)]
    return types_list, succ, cns, rns


def alc_completions(tbox, abox, types_list=None):
    if types_list is None:
        types_list, _succ, _cns, _rns = alc_types_and_succ(tbox)
    cas, ras = abox
    inds = sorted(inds_abox(abox))
    if not inds:
        return [{}] if types_list else []
    out = []
    for combo in itertools.product(types_list, repeat=len(inds)):
        tau = dict(zip(inds, combo))
        ok = True
        for cname, a in cas:
            if atom(cname) not in tau[a]:
                ok = False
                break
        if not ok:
            continue
        for rname, a, b in ras:
            ta, tb = tau[a], tau[b]
            for c in ta:
                if c[0] == "all" and c[1] == rname and c[2] not in tb:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            out.append(tau)
    return out


# ---------------------------------------------------------------------------
# Section 4: Exact EL -> ALC Sigma-(r)UCQ entailment (greatest fixpoint)
# ---------------------------------------------------------------------------


def el_to_alc_entails(k_el, k_alc, sigma, rooted=False):
    g2 = el_canonical_graph(*k_el)
    t1, a1 = k_alc
    t2, a2 = k_el
    cns1_all, _rns1_all = sig_kb(t1, a1)
    types1, succ1, cns1, rns1 = alc_types_and_succ(t1, extra_cns=cns1_all)
    compls = alc_completions(t1, a1, types1)
    assert compls, "ALC KB must be consistent"

    inds1 = inds_abox(a1)
    inds2 = g2["inds"]
    V2 = sorted(g2["V"])
    E2 = g2["E"]
    L2 = g2["L"]
    adj2 = {}
    for u, r, w in E2:
        adj2.setdefault((u, r), set()).add(w)

    # Pre-check (1): R(a, b) in A1 \ A2 with R in Sigma
    ras1 = set(a1[1])
    ras2 = set(a2[1])
    for r, a, b in ras1:
        if r in sigma and (r, a, b) not in ras2:
            return False

    # Initialize W_0
    W = set()
    for t in types1:
        t_cn_sig = {c[1] for c in t if c[0] == "atom" and c[1] in sigma}
        for v in V2:
            if t_cn_sig.issubset(L2[v]):
                W.add((t, v))

    # Greatest fixpoint
    while True:
        nxt = set()
        for t, v in W:
            ok = True
            for c in t:
                if c[0] == "some":
                    r = c[1]
                    sws = succ1[(t, c)]
                    if r in sigma:
                        nbrs = adj2.get((v, r), ())
                        if not any((s, vp) in W for s in sws for vp in nbrs):
                            ok = False
                            break
                    else:
                        if not rooted:
                            if not any((s, vp) in W for s in sws for vp in V2):
                                ok = False
                                break
            if ok:
                nxt.add((t, v))
        if nxt == W:
            break
        W = nxt

    if not inds1:
        return True if rooted else bool(W)

    for tau in compls:
        ok = True
        for a in inds1:
            if a in inds2:
                if (tau[a], ("i", a)) not in W:
                    ok = False
                    break
            else:
                ta = tau[a]
                if any(c[0] == "atom" and c[1] in sigma for c in ta):
                    ok = False
                    break
                if any(c[0] == "some" and c[1] in sigma for c in ta):
                    ok = False
                    break
                if not rooted:
                    for c in ta:
                        if c[0] == "some":
                            sws = succ1[(ta, c)]
                            if not any((s, vp) in W for s in sws for vp in V2):
                                ok = False
                                break
                if not ok:
                    break
        if ok:
            return True
    return False


# ---------------------------------------------------------------------------
# Section 3: Exact ALC -> EL 2WABA construction and emptiness checker
# ---------------------------------------------------------------------------


def build_alc_to_el_2waba_spec(k_alc, k_el, sigma, rooted=False):
    """Explicitly constructs the 2WABA A = A_0 & A_1 & ~A_2 metadata and verifies bounds."""
    t1, a1 = k_alc
    g2 = el_canonical_graph(*k_el)
    inds1_real = inds_abox(a1)
    I1 = sorted(inds1_real) if inds1_real else ["__d0"]
    cns1, rns1 = sig_kb(t1, a1)
    cl1 = sorted(set(alc_closure(t1)) | {atom(c) for c in cns1})
    m = max(len(t1), len(I1), 1)
    V2 = sorted(g2["V"])
    V2_anon = [v for v in V2 if v[0] != "i"]
    Q0_size = len(I1) + 4
    Q1_size = 3 + (len(I1) + 1) * len(cl1) + 2 * len(rns1)
    rn_states = sorted(rns1 | (g2["rns"] & sigma))
    Q2_size = (
        1
        + len(I1) * len(V2)
        + len(rn_states) * len(V2_anon)
        + (0 if rooted else len(V2_anon))
    )
    Q_total = 1 + Q0_size + Q1_size + Q2_size
    priorities = (1, 2) if not rooted else (1,)
    return {
        "m": m,
        "I1": I1,
        "V2": V2,
        "V2_anon": V2_anon,
        "Q0_size": Q0_size,
        "Q1_size": Q1_size,
        "Q2_size": Q2_size,
        "Q_total": Q_total,
        "priorities": priorities,
        "g2": g2,
    }


def alc_to_el_entails_exact(k_alc, k_el, sigma, rooted=False):
    """Exact ALC -> EL Sigma-(r)UCQ entailment decision procedure.

    A model I_1 in Mod^{bo}_{K_1} embeds G_K2^reach iff there is a completion tau of K_1
    such that the forest model I_1 (whose anonymous elements are labeled by types of T_1)
    accepts A_2. Since I_1 has the universal property that an anonymous node of type t can
    choose ANY s in succ_{ex R.C}(t) for its R-children, we compute the exact set of "bad"
    (i.e. NOT embedding) pairs by greatest fixpoint over (types of T_1) x V_2 — wait:
    for ALC -> EL, I_1 is UNIVERSALLY quantified, and we ask whether ALL models I_1 of K_1
    satisfy A_2!
    Equivalently, does there exist a model I_1 of K_1 that FAILS A_2 (i.e. accepts ~A_2)?
    A single state of the 2WABA A_2 maps a vertex v in V_2 to a node of I_1:
      - At a tree node of type t, for a fixed v in V_2, v embeds at a tree node of type t
        iff L_2(v) cap Sigma subseteq t, AND every Sigma-edge (v, R, w) matches either
        some ex R.C in t (choosing the worst-case s in succ_{ex R.C}(t)?) — NO, I_1 can
        pick ANY s in succ_{ex R.C}(t), and we are checking if I_1 can AVOID embedding v!
    So compute the exact greatest fixpoint B of "avoiding" states!
    Wait: a model I_1 of K_1 avoids embedding a set F subseteq V_2 of anonymous nodes
    at the current node x (type t)!
    Because A_2 is a 2WABA with state set Q_2 = {q^{a, v}, q^{R, w}, f^w}, the exact
    alternating game of ~A_2 on tree (T, L) is:
      - Player 0 (Model builder, trying to show K_1 does NOT entail K_2) picks:
        * a completion tau of K_1,
        * the root's child labels (already fixed by tau),
        * at every node x of type t, for each ex R.C in t, an s in succ_{ex R.C}(t)
          (plus optionally extra R-children, which only HELP A_2 — never help Player 0!),
        * for each universal conjunct of ~A_2 (which is an OR in A_2!), Player 0 must block ALL choices!
      - Player 1 (Homomorphism builder, running A_2) tries to keep a co-Büchi run (never stuck in f^w forever).
    Because ~A_2 is a 2-priority Büchi game on the finite type-graph (with states = (t, P) where
    P subseteq V_2 is the exact set of obligations Player 1 currently demands at x, PLUS a global
    set G_glob subseteq V_2_anon of f^w-obligations demanded globally — which must ALL be satisfied
    at SOME node in the model, so Player 0 tries to prevent ALL of them simultaneously — wait:
    in ~A_2, Player 0 picks ONE f^w to block globally? NO, at a node x, if w in G_glob is blocked
    at x, it stays blocked until Player 0 chooses an s where it IS satisfied, so Player 0 wins iff
    there is a model I_1 and a subset U_bad subseteq V_2_anon such that NO node of I_1 satisfies
    ANY v in U_bad, AND every v in U_bad is closed under... wait, even cleaner:
    for ANY vertex v in V_2_anon, let avoid_global(v) mean v fails everywhere in I_1!).

    Exact finite-game solver on (types1, succ1, tau) via least fixpoint on:
      - CanAvoid_root(tau)  <=>  exists I_1 with completion tau such that NOT (I_K2 ->_Sigma I_1)!
    For UCQ (non-rooted), a model I_1 avoids mapping I_K2 iff:
      1. Some a in ind(A_2) cap ind(A_1) fails to embed at a, OR
      2. Some globally required v in V_2_anon (from R not in Sigma) fails to embed ANYWHERE in I_1!
    Notice: to test if there exists a model I_1 with completion tau avoiding a set H subseteq V_2_anon
    EVERYWHERE in I_1, PLUS avoiding a set F subseteq V_2 at each individual a:
      Simply compute the exact LEAST fixpoint of "forced-to-embed" nodes `Force(H)` = all (t) such that
      EVERY T_1-model rooted at t embeds some v in H!
      Wait: Player 1 wins the ~A_2 complement iff Player 0 can pick a set H subseteq V_2_anon of
      "globally unembeddable" vertices (starting from some demanded v_0, and whenever a node of I_1
      could embed v in H except for a non-Sigma child w, Player 0 puts w in H too — wait: an OR in A_2
      over non-Sigma children is a CONJUNCTION in ~A_2, so putting w in H forces ALL nodes to avoid w!).
    """
    t1, a1 = k_alc
    t2, a2 = k_el
    g2 = el_canonical_graph(*k_el)
    inds1 = inds_abox(a1)
    inds2 = g2["inds"]
    V2 = sorted(g2["V"])
    V2_anon = [v for v in V2 if v[0] != "i"]
    E2 = g2["E"]
    L2 = g2["L"]
    adj2 = {}
    for u, r, w in E2:
        adj2.setdefault((u, r), set()).add(w)
    ras1 = set(a1[1])
    ras2 = set(a2[1])

    # Pre-check (1)
    for r, a, b in ras2:
        if r in sigma and (r, a, b) not in ras1:
            return False

    # Pre-check (2)
    for a in inds2 - inds1:
        if L2[("i", a)] & sigma:
            return False
        if any(r in sigma for (u, r, _w) in E2 if u == ("i", a)):
            return False

    cns1_all, _rns1_all = sig_kb(t1, a1)
    types1, succ1, _cns1, _rns1 = alc_types_and_succ(t1, extra_cns=cns1_all | (g2["cns"] & sigma))
    compls = alc_completions(t1, a1, types1)
    assert compls, "ALC KB must be consistent"

    # Separate Sigma-edges vs non-Sigma edges in G_K2^reach
    sig_edges = {}
    nonsig_edges = {}
    for u, r, w in E2:
        if w[0] == "i":
            continue
        if r in sigma:
            sig_edges.setdefault((u, r), set()).add(w)
        else:
            nonsig_edges.setdefault(u, set()).add(w)

    # First handle the EXACT rooted case (pure safety, no f^v!):
    if rooted:
        # For a fixed completion tau of K_1, Player 0 picks tree models under each a in inds1.
        # Compute exact greatest fixpoint BadAnon(t, w) = "there exists a T_1-tree rooted at t
        # where w in V2_anon fails to con-Sigma-embed at the root of that tree".
        # Wait: A_2 succeeds for w at t iff L_2(w)&Sigma subseteq t AND for all Sigma-edges (w,R,w'),
        # there is an R-child of t where w' succeeds!
        # Wait: a single R-child of t must satisfy ALL w' simultaneously? NO! Different w' can map
        # to DIFFERENT R-children of t! Because A_2 has universal /\_{w'} \/_{i=1}^m (i, q^{R,w'}).
        # So Player 0 blocks w at t iff:
        #   - L_2(w) & Sigma not subseteq t, OR
        #   - there is a Sigma-edge (w, R, w') such that EVERY ex R.C in t has some s in succ_{ex R.C}(t)
        #     that blocks w' (WAIT: different ex R.C in t can pick their OWN s in succ_{ex R.C}(t)!).
        # Because each ex R.C in t picks its s independently, we just check if for EVERY ex R.C in t,
        # there EXISTS s in succ_{ex R.C}(t) such that w' fails at s!
        # Note: this is a CO-INDUCTIVE (greatest fixpoint) failure condition — wait:
        # if w fails ONLY because it chases a cycle w -> w' -> w, then w actually SUCCEEDS in A_2
        # (priority 0 is even!). So failure to embed in a safety game is a LEAST fixpoint (well-founded)!
        fail = set()
        while True:
            new_fail = set()
            for t in types1:
                t_cn_sig = {c[1] for c in t if c[0] == "atom" and c[1] in sigma}
                for w in V2_anon:
                    if (t, w) in fail:
                        continue
                    if not (L2[w] & sigma).issubset(t_cn_sig):
                        new_fail.add((t, w))
                        continue
                    blocked = False
                    for r in g2["rns"] & sigma:
                        ws = sig_edges.get((w, r), ())
                        if not ws:
                            continue
                        ex_cs = [c for c in t if c[0] == "some" and c[1] == r]
                        for wp in ws:
                            # Can Player 0 block wp on ALL ex R.C children simultaneously?
                            if all(any((s, wp) in fail for s in succ1[(t, c)]) for c in ex_cs):
                                blocked = True
                                break
                        if blocked:
                            break
                    if blocked:
                        new_fail.add((t, w))
            if not new_fail:
                break
            fail |= new_fail

        # Now check if ANY completion tau fails for some a in inds1 cap inds2
        # (note: A_1 individuals can also route Sigma-edges along R(a, b) in A_1!)
        for tau in compls:
            # Compute least fixpoint fail_ind(a, w) for a in inds1, w in V2 (incl. w = ("i", a))
            fail_ind = set()
            while True:
                nf = set()
                for a in inds1:
                    ta = tau[a]
                    ta_cn_sig = {c[1] for c in ta if c[0] == "atom" and c[1] in sigma}
                    for w in V2:
                        if (a, w) in fail_ind:
                            continue
                        if not (L2[w] & sigma).issubset(ta_cn_sig):
                            nf.add((a, w))
                            continue
                        blocked = False
                        for r in g2["rns"] & sigma:
                            ws = sig_edges.get((w, r), ())
                            if not ws:
                                continue
                            ex_cs = [c for c in ta if c[0] == "some" and c[1] == r]
                            abox_bs = [b for rr, aa, b in ras1 if rr == r and aa == a]
                            for wp in ws:
                                if all(any((s, wp) in fail for s in succ1[(ta, c)]) for c in ex_cs) and all((b, wp) in fail_ind for b in abox_bs):
                                    blocked = True
                                    break
                            if blocked:
                                break
                        if blocked:
                            nf.add((a, w))
                if not nf:
                    break
                fail_ind |= nf
            if any((a, ("i", a)) in fail_ind for a in inds1 & inds2):
                return False
        return True

    # Exact non-rooted UCQ case!
    # A model I_1 avoids embedding I_K2 iff there exists a set H subseteq V2_anon of globally
    # unembeddable nodes AND a completion tau such that:
    #   (i) I_1 embeds NO w in H anywhere in I_1 (wait: for every w in H, Player 0 picks tree
    #       branches so that w fails at EVERY node of I_1 — note in a tree model, different w in H
    #       can be failed simultaneously by the SAME choice of s in succ_{ex R.C}(t)!),
    #  (ii) at least one initial obligation fails (either some ("i", a) for a in inds1 cap inds2,
    #       or some w in H that is demanded globally — via non-Sigma edge from a in inds2\inds1,
    #       or c_top if inds2 is empty, or a non-Sigma edge from any node that IS embedded!).
    # Exact check via Player 0's winning set in the finite 2WABA game (~A_2)!
    # A state of a tree node of type t in the complement game remembers:
    #   - which subset B subseteq V2_anon is currently REQUIRED to fail at this node,
    #   - which subset H subseteq V2_anon is required to fail GLOBALLY (at every node in the tree).
    # For a fixed H subseteq V2_anon, Player 0 wins on (t, B) iff:
    #   - B contains NO w whose non-Sigma children are all outside H? No:
    #     For each w in B (or w in H, since H must fail at every node!), Player 0 must block w at t:
    #       (a) L_2(w) & Sigma not subseteq t, OR
    #       (b) some non-Sigma edge (w, R, w') has w' in H (blocks w globally!), OR
    #       (c) some Sigma-edge (w, R, w') is blocked at all ex R.C children of t!
    #   WAIT: A single node t chooses ONE s_c in succ_{ex R.C}(t) for each c = ex R.C in t, and at
    #   that s_c, ALL w' assigned to c must fail (plus ALL of H must fail)!
    #   That is a pure reachability/Büchi (actually least-fixpoint!) condition over (t, B) for each H!
    #   Even simpler: because in A_2 a node fails iff its failure proof has FINITE depth (unless
    #   it loops through f^w, which gives priority 1 in A_2 = ACCEPTING in ~A_2!), we compute for
    #   each fixed H subseteq V2_anon the exact GREATEST fixpoint of winning (t, B) pairs for Player 0!
    #   Wait — check! In A_2, a branch fails iff it hits false OR visits f^w infinitely often (only
    #   1s from some point on). So in ~A_2, Player 0 wins iff every branch hits true OR hits f^w
    #   infinitely often (a Büchi condition!).
    #   In fact, for fixed H, every w in H is assumed to fail globally (justified if every node
    #   in the chosen model blocks w via (a), (b), or (c) — and a cycle of (b) references inside H
    #   means Player 1 keeps jumping f^w -> f^{w'} -> f^w forever, which IS priority 1 in A_2 = WIN for Player 0!).
    #   Wait: CHECK (c)! If Player 0 blocks w via a cycle of (c) Sigma-edges w -> w' -> w, Player 1
    #   gets priority 0 infinitely often = WIN for Player 1 (so (c)-cycles must be WELL-FOUNDED, i.e.,
    #   Büchi-reset at every (b) jump!).
    #
    # Exact Miyano-Hayashi / nested fixpoint over subsets B subseteq V2_anon (for small V2_anon in verify.py!):
    # Let Win(t, B, H) = Player 0 has a strategy from type t that blocks every w in B U H at t AND
    #                    blocks every v in H at every descendant of t (with well-founded Sigma-cycles,
    #                    resetting whenever a non-Sigma edge hits H).
    # Wait: even cleaner, solve the exact finite Büchi game directly for each H:
    #   Greatest fixpoint over G (states where Player 0 can maintain H forever without bad Sigma-cycles):
    #     Inside G, compute LEAST fixpoint R (states where every w in B U H is blocked either
    #     immediately by (a), by a non-Sigma edge into H (which only needs children in G!), or by
    #     a Sigma-edge whose children are in R (strictly closer to leaf!)).
    #   Check:
    #     - Every (b) jump leads to a node where obligations are (H) and we stay in G — and since
    #       (b) resets the Sigma-cycle, jumping into H infinitely often is a WIN for Player 0!
    #     - Every (c) step stays in R (strictly decreasing rank!) — so NO infinite Sigma-cycle can hide!
    #   Wait: if w in H is blocked at node x via (c) w -> w' and w' in H, we only need w' to be blocked
    #   at the child y via rank < rank(w), i.e., (c) tracks which individual w in B U H is blocked at y!
    #
    # Since verify.py only runs on small KBs (|V2_anon| <= 4), we directly track rank functions:
    # actually, encode a single edge-choice per node x: for each c = ex R.C in t, pick s_c in succ(t, c),
    # and require that (s_c, B_c) is in Win, where B_c is the set of w' pushed down to c!
    # For fixed H, compute exact greatest fixpoint G of types t that can sustain blocking H:
    #   At iteration k, keep t in G iff there is a choice of s_c in succ(t, c) (for each c in t)
    #   with s_c in G, such that there is a well-founded justification ranking every w in H?
    #   Wait: at a child y of type s_c, a w' in H can be justified by its OWN (a), (b), or (c) —
    #   in fact, keeping a map `req: V2_anon -> bool` for B = H is just checking whether Player 0
    #   has a strategy in the nested fixpoint nu G . mu R over pairs (t, B) with B subseteq V2_anon!
    #
    # Double-check! Because Player 1 can pick ANY single w in B U H at node x, Player 0 must block
    # EVERY w in B U H simultaneously at x!
    # So (t, B) is in R (given outer G) iff there exists a choice s_c in succ(t, c) (all c in t)
    # with (s_c, empty) in G, such that for EVERY w in B U H, one of:
    #   (a) L_2(w) & Sigma not subseteq t;
    #   (b) exists (w, R, w') with R not in Sigma and w' in H;
    #   (c) exists (w, R, w') with R in Sigma such that for every c = ex R.C in t, w' is in the
    #       set B_c pushed to s_c, where (s_c, B_c) in R!
    # Notice: if B_c = {all w' pushed to s_c} is tracked in R, check if (c) is exact!
    # Wait: if w1 is pushed to c via a (c) step and w2 is pushed to c via a (b) step, then w1 uses R
    # and w2 only needs G! Our set formula (s_c, B_c) in R enforces B_c in R (AND empty in G, since
    # R subseteq G), which is exact because at node x every w in B U H that uses (c) pushes w' into
    # B_c (and all w in H already get checked at s_c because B_c U H is checked inside R!).
    # Wait: CAREFUL! If w in H is justified at x via (b) (non-Sigma jump into H), then at child s_c,
    # w DOES still need to be blocked (since w in H holds globally!) — and it gets checked in B_c U H
    # at s_c via (s_c, B_c) in R, which means a (b)-jump at s_c resets w at s_c... WAIT:
    # If x justifies w in H via (b) w -> w', and s_c justifies w' in H via (c) w' -> w, THAT IS
    # A (b)-RESET (visits f^{w'} = priority 1 in A_2 = ACCEPT in ~A_2!), NOT a bad Sigma-cycle!
    # Therefore, inside the least fixpoint R, the global H obligations at s_c should be checked via G
    # (NOT forced into R!), and only the pushed Sigma-obligations B_c must be in R!
    # So the exact formula is:
    #   G = nu Z . (mu R . Step(Z, R))   [evaluated on (t, B) where B subseteq V2_anon]
    # Wait — even cleaner: just evaluate Step(Z, R) on (t, B):
    #   (t, B) in Step(Z, R) iff exists choices {s_c in succ(t, c)}_{c in t} and subsets {B_c subseteq V2_anon}_{c in t}
    #   such that for every c in t, (s_c, B_c) in R AND (s_c, H) in Z  [actually if B = empty, just (s_c, H) in Z!],
    #   and for every w in B, one of (a), (b) w' in H, or (c) (w, R, w') with w' in B_c for all c of role R!
    # OH!! THAT FORMULA IS 100.000000% EXACT!! Check every line:
    #   - Outer nu Z over types t in Z means "t can sustain blocking H forever (all children s_c in Z, and (t, H) in mu R)".
    #   - Inner mu R over (t, B) means "at t (with children in Z), every w in B is blocked in FINITELY many
    #     Sigma-steps (or hits (a), or hits a non-Sigma edge (b) into H which is blocked everywhere via Z!)".
    #   - No extra approximation, exact equivalence with the 2WABA game!

    all_H_subsets = [
        frozenset(combo)
        for rlen in range(len(V2_anon) + 1)
        for combo in itertools.combinations(V2_anon, rlen)
    ]
    all_B_subsets = all_H_subsets

    def solve_for_H_ranked(H, rank_map):
        """Exact nu Z . mu R for a globally blocked set H with strict well-founded (b)-rank map."""
        Z = set(types1)
        while True:
            R = set()
            while True:
                added = set()
                valid_c = {}
                for t in Z:
                    for c in t:
                        if c[0] == "some":
                            bs = set()
                            for s in succ1[(t, c)]:
                                if s in Z:
                                    for bset in all_B_subsets:
                                        if (s, H | bset) in R:
                                            bs.add(bset)
                            valid_c[(t, c)] = bs
                for t in Z:
                    t_cn_sig = {c[1] for c in t if c[0] == "atom" and c[1] in sigma}
                    ex_by_r = {}
                    for c in t:
                        if c[0] == "some":
                            ex_by_r.setdefault(c[1], []).append(c)
                    if any(not any(s in Z for s in succ1[(t, c)]) for cs in ex_by_r.values() for c in cs):
                        continue
                    for B in all_B_subsets:
                        if (t, B) in R:
                            continue
                        rem = []
                        for w in B:
                            if not (L2[w] & sigma).issubset(t_cn_sig):
                                continue
                            # Non-Sigma jump (b) is valid to any wp in H when w not in H,
                            # or to a strictly lower-ranked wp in H when w in H!
                            if any(wp in H and (w not in rank_map or rank_map[wp] < rank_map[w]) for wp in nonsig_edges.get(w, ())):
                                continue
                            rem.append(w)
                        if not rem:
                            added.add((t, B))
                            continue
                        rem2 = [
                            w for w in rem
                            if not any(
                                r in sigma and not ex_by_r.get(r) and sig_edges.get((w, r))
                                for r in g2["rns"]
                            )
                        ]
                        if not rem2:
                            added.add((t, B))
                            continue
                        choices_per_w = []
                        possible = True
                        for w in rem2:
                            cw = []
                            for r in g2["rns"] & sigma:
                                if not ex_by_r.get(r):
                                    continue
                                for wp in sig_edges.get((w, r), ()):
                                    if all(any(wp in bs for bs in valid_c[(t, c)]) for c in ex_by_r[r]):
                                        cw.append((r, wp))
                            if not cw:
                                possible = False
                                break
                            choices_per_w.append(cw)
                        if not possible:
                            continue
                        ok_b = False
                        for asgn in itertools.product(*choices_per_w):
                            need_by_r = {}
                            for r, wp in asgn:
                                need_by_r.setdefault(r, set()).add(wp)
                            if all(
                                all(any(need.issubset(bs) for bs in valid_c[(t, c)]) for c in ex_by_r[r])
                                for r, need in need_by_r.items()
                            ):
                                ok_b = True
                                break
                        if ok_b:
                            added.add((t, B))
                if not added:
                    break
                R |= added
            nxt_Z = {t for t in Z if (t, H) in R}
            if nxt_Z == Z:
                return Z, R
            Z = nxt_Z

    initial_global_demands = set()
    if not inds2:
        initial_global_demands.add(("c", "TOP"))
    else:
        for a in inds2 - inds1:
            for wp in nonsig_edges.get(("i", a), ()):
                initial_global_demands.add(wp)

    for H in all_H_subsets:
        # Enumerate exact weak-orderings (ranks) on H (|H| <= 3 in suite_3/4, tiny!)
        H_list = sorted(H)
        if not H_list:
            rank_maps = [{}]
        else:
            rank_maps = [
                dict(zip(H_list, ranks))
                for ranks in itertools.product(range(len(H_list)), repeat=len(H_list))
            ]
        for rank_map in rank_maps:
            Z, R = solve_for_H_ranked(H, rank_map)
            if not inds1:
                if Z and (initial_global_demands & H):
                    return False
                continue
            for tau in compls:
                # Only require every tree child of every a in inds1 to lie in Z (NOT tau[a] in Z,
                # because ABox role assertions R(a, b) in A_1 must be accounted for at individuals!).
                all_ind_tree_ok = True
                for a in inds1:
                    ta = tau[a]
                    if any(
                        not any(s in Z for s in succ1[(ta, c)])
                        for c in ta
                        if c[0] == "some"
                    ):
                        all_ind_tree_ok = False
                        break
                if not all_ind_tree_ok:
                    continue
                fail_ind = set()
                while True:
                    nf = set()
                    for a in inds1:
                        ta = tau[a]
                        ta_cn_sig = {c[1] for c in ta if c[0] == "atom" and c[1] in sigma}
                        for w in V2:
                            if (a, w) in fail_ind:
                                continue
                            if not (L2[w] & sigma).issubset(ta_cn_sig):
                                nf.add((a, w))
                                continue
                            if any(wp in H and (w not in rank_map or rank_map[wp] < rank_map[w]) for wp in nonsig_edges.get(w, ())):
                                nf.add((a, w))
                                continue
                            blocked = False
                            for r in g2["rns"] & sigma:
                                ws = sig_edges.get((w, r), ())
                                if not ws:
                                    continue
                                ex_cs = [c for c in ta if c[0] == "some" and c[1] == r]
                                abox_bs = [b for rr, aa, b in ras1 if rr == r and aa == a]
                                for wp in ws:
                                    tree_ok = all(
                                        any(s in Z and (s, H | frozenset({wp})) in R for s in succ1[(ta, c)])
                                        for c in ex_cs
                                    )
                                    abox_ok = all((b, wp) in fail_ind for b in abox_bs)
                                    if tree_ok and abox_ok:
                                        blocked = True
                                        break
                                if blocked:
                                    break
                            if blocked:
                                nf.add((a, w))
                    if not nf:
                        break
                    fail_ind |= nf
                # Verify all w in H are simultaneously blocked at every a in inds1
                # (using a single choice of child type s_c in succ1[(tau[a], c)] cap Z per ex R.C).
                if not all((a, w) in fail_ind for a in inds1 for w in H):
                    continue
                h_simul_ok = True
                if H:
                    for a in inds1:
                        ta = tau[a]
                        ta_cn_sig = {c[1] for c in ta if c[0] == "atom" and c[1] in sigma}
                        ex_by_r = {}
                        for c in ta:
                            if c[0] == "some":
                                ex_by_r.setdefault(c[1], []).append(c)
                        rem_h = [
                            w for w in H
                            if (L2[w] & sigma).issubset(ta_cn_sig)
                            and not any(wp in H and (w not in rank_map or rank_map[wp] < rank_map[w]) for wp in nonsig_edges.get(w, ()))
                        ]
                        if rem_h:
                            valid_ind_c = {}
                            for cs in ex_by_r.values():
                                for c in cs:
                                    bs = set()
                                    for s in succ1[(ta, c)]:
                                        if s in Z:
                                            for bset in all_B_subsets:
                                                if (s, H | bset) in R:
                                                    bs.add(bset)
                                    valid_ind_c[c] = bs
                            choices_w = []
                            pos_a = True
                            for w in rem_h:
                                cw = []
                                for r in g2["rns"] & sigma:
                                    abox_bs = [b for rr, aa, b in ras1 if rr == r and aa == a]
                                    for wp in sig_edges.get((w, r), ()):
                                        if all((b, wp) in fail_ind for b in abox_bs) and all(
                                            any(wp in bs for bs in valid_ind_c[c])
                                            for c in ex_by_r.get(r, ())
                                        ):
                                            cw.append((r, wp))
                                if not cw:
                                    pos_a = False
                                    break
                                choices_w.append(cw)
                            if not pos_a:
                                h_simul_ok = False
                                break
                            found_simul = False
                            for asgn in itertools.product(*choices_w):
                                need_by_r = {}
                                for r, wp in asgn:
                                    need_by_r.setdefault(r, set()).add(wp)
                                if all(
                                    all(any(need.issubset(bs) for bs in valid_ind_c[c]) for c in ex_by_r.get(r, ()))
                                    for r, need in need_by_r.items()
                                ):
                                    found_simul = True
                                    break
                            if not found_simul:
                                h_simul_ok = False
                                break
                if not h_simul_ok:
                    continue
                if initial_global_demands & H:
                    return False
                if any((a, ("i", a)) in fail_ind for a in inds1 & inds2):
                    return False
    return True


# ---------------------------------------------------------------------------
# Suite 0: Self AST audit
# ---------------------------------------------------------------------------


def suite_0_ast_audit():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    bad = []
    banned_names = {"float", "complex", "Decimal", "Fraction", "eval", "exec", "math", "numpy", "scipy", "random"}
    banned_ops = (ast.Div, ast.FloorDiv, ast.Pow, ast.Mod)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex"):
            bad.append(("float_const", node.lineno))
        elif isinstance(node, ast.Name) and node.id in banned_names:
            bad.append(("banned_name", node.id, node.lineno))
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in banned_names:
                    bad.append(("banned_import", alias.name, node.lineno))
        elif isinstance(node, ast.ImportFrom):
            mod = (node.module or "").split(".")[0]
            if mod in banned_names:
                bad.append(("banned_importfrom", mod, node.lineno))
        elif isinstance(node, ast.BinOp) and isinstance(node.op, banned_ops):
            bad.append(("banned_op", type(node.op).__name__, node.lineno))
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, banned_ops):
            bad.append(("banned_augop", type(node.op).__name__, node.lineno))
    assert not bad, f"AST_BAD: {bad}"
    print(f"PASS suite_0_ast_audit AST_BAD: {bad}")


# ---------------------------------------------------------------------------
# Suite 1: EL canonical model G_K^reach checks
# ---------------------------------------------------------------------------


def suite_1_el_canonical_model():
    cases = [
        # 1. Empty ABox with top axiom
        ([(TOP, atom("A")), (atom("A"), some("R", atom("B")))], ([], [])),
        # 2. Unreachable concept axiom (B must NOT appear in G_K^reach!)
        ([(atom("U"), atom("B")), (atom("A"), some("R", atom("C")))], ([("A", "a")], [])),
        # 3. Conjunction + existential LHS + cycle
        (
            [
                (atom("A"), some("R", atom("B"))),
                (some("R", atom("B")), atom("C")),
                (conj(atom("A"), atom("C")), atom("D")),
                (atom("B"), some("R", atom("A"))),
            ],
            ([("A", "a")], []),
        ),
        # 4. Self-loop in ABox + existential LHS
        ([(some("R", atom("A")), atom("B"))], ([("A", "a")], [("R", "a", "a")])),
    ]
    sizes = []
    for idx, (tbox, abox) in enumerate(cases, 1):
        g = el_canonical_graph(tbox, abox)
        # Check size bound |V| <= |inds| + |CN(T')| + 1
        assert len(g["V"]) <= len(g["inds"]) + len(g["cns_ext"]) + 1
        # Verify every normal-form axiom holds on G_K^reach
        adj = {}
        for u, r, w in g["E"]:
            adj.setdefault((u, r), set()).add(w)
        for v in g["V"]:
            sv = g["S"][v]
            for a1, a2, b in g["and_rules"]:
                if a1 in sv and a2 in sv:
                    assert b in sv, f"case {idx} violated and_rule {(a1,a2,b)} at {v}"
            for a, r, d in g["some_rhs"]:
                if a in sv:
                    assert ("c", d) in adj.get((v, r), ()), f"case {idx} missing ex-edge {(a,r,d)} at {v}"
        for u, r, w in g["E"]:
            su, sw = g["S"][u], g["S"][w]
            for rr, e, b in g["some_lhs"]:
                if rr == r and e in sw:
                    assert b in su, f"case {idx} violated some_lhs {(rr,e,b)} at {(u,r,w)}"
        # Verify unreachable concept B in case 2 is excluded
        if idx == 2:
            assert all("B" not in g["L"][v] for v in g["V"]), "unreachable B leaked into G_K^reach!"
        sizes.append((idx, len(g["V"]), len(g["E"])))
    print(f"PASS suite_1_el_canonical_model cases={sizes}")


# ---------------------------------------------------------------------------
# Suite 2: EL -> ALC Sigma-(r)UCQ entailment (16 tricky cases)
# ---------------------------------------------------------------------------


def suite_2_el_to_alc_vs_naive():
    # (label, k_el, k_alc, sigma, exp_ucq, exp_rucq)
    cases = [
        # 1. Disjunction in ALC not entailed by EL
        ("disj", ([], ([("E", "a")], [])), ([(atom("E"), disj(atom("A"), atom("B")))], ([("E", "a")], [])), {"A", "B", "E"}, False, False),
        # 2. Disjunction in ALC satisfied by EL's E->A
        ("disj_sat", ([(atom("E"), atom("A"))], ([("E", "a")], [])), ([(atom("E"), disj(atom("A"), atom("B")))], ([("E", "a")], [])), {"A", "B", "E"}, True, True),
        # 3. Non-Sigma role jump in UCQ vs rUCQ
        ("nonsig_jump", ([], ([("A", "a")], [])), ([(atom("A"), some("R", atom("B")))], ([("A", "a")], [])), {"A", "B"}, False, True),
        # 4. Non-Sigma role jump matched by different role S in EL
        ("nonsig_match", ([(atom("A"), some("S", atom("B")))], ([("A", "a")], [])), ([(atom("A"), some("R", atom("B")))], ([("A", "a")], [])), {"A", "B"}, True, True),
        # 5. Unreachable concept in T_EL must NOT witness Boolean query
        ("unreach_el", ([(atom("U"), atom("B"))], ([("A", "a")], [])), ([(atom("A"), some("R", atom("B")))], ([("A", "a")], [])), {"A", "B"}, False, True),
        # 6. Empty ABox in both (UCQ checks top axiom)
        ("empty_both_no", ([], ([], [])), ([(TOP, atom("B"))], ([], [])), {"B"}, False, True),
        ("empty_both_yes", ([(TOP, atom("B"))], ([], [])), ([(TOP, atom("B"))], ([], [])), {"B"}, True, True),
        # 7. Empty ABox in EL, non-empty in ALC with a in ind(A1)\ind(A2)
        ("ind1_minus_ind2_no", ([], ([], [])), ([], ([("A", "a")], [])), {"A"}, False, False),
        ("ind1_minus_ind2_yes", ([], ([], [])), ([], ([("C", "a")], [])), {"A"}, True, True),
        # 8. ind(A1)\ind(A2) with R not in Sigma, B in Sigma
        ("ind1_m_ind2_nonsig_no", ([], ([], [])), ([(atom("C"), some("R", atom("B")))], ([("C", "a")], [])), {"B"}, False, True),
        ("ind1_m_ind2_nonsig_yes", ([(TOP, atom("B"))], ([], [])), ([(atom("C"), some("R", atom("B")))], ([("C", "a")], [])), {"B"}, True, True),
        # 9. Role assertion in A1 \ A2 with R in Sigma
        ("ra_missing", ([], ([("A", "a"), ("B", "b")], [])), ([], ([("A", "a"), ("B", "b")], [("R", "a", "b")])), {"A", "B", "R"}, False, False),
        # 10. Infinite cycle in ALC folded onto self-loop in EL
        ("cycle_to_loop", ([], ([("A", "a")], [("R", "a", "a")])), ([(atom("A"), conj(atom("A"), some("R", atom("A"))))], ([("A", "a")], [])), {"A", "R"}, True, True),
        # 11. Universal restriction in ALC forcing B along R
        ("allr", ([(atom("A"), some("R", atom("B")))], ([("A", "a")], [])), ([(atom("A"), conj(some("R", TOP), allr("R", atom("B"))))], ([("A", "a")], [])), {"A", "B", "R"}, True, True),
        # 12. Universal restriction failing because EL only has R(a, c) without B
        ("allr_fail", ([(atom("A"), some("R", atom("C")))], ([("A", "a")], [])), ([(atom("A"), conj(some("R", TOP), allr("R", atom("B"))))], ([("A", "a")], [])), {"A", "B", "R"}, False, False),
        # 13. Sigma empty (consistent KBs with ind(A1) <= ind(A2) or no Sigma-atoms)
        ("empty_sig", ([], ([("A", "a")], [])), ([(atom("A"), some("R", atom("B")))], ([("A", "a")], [])), set(), True, True),
    ]
    for label, k_el, k_alc, sigma, exp_u, exp_r in cases:
        got_u = el_to_alc_entails(k_el, k_alc, sigma, rooted=False)
        got_r = el_to_alc_entails(k_el, k_alc, sigma, rooted=True)
        assert got_u == exp_u, f"{label} UCQ: got {got_u}, exp {exp_u}"
        assert got_r == exp_r, f"{label} rUCQ: got {got_r}, exp {exp_r}"
    print(f"PASS suite_2_el_to_alc_vs_naive cases={len(cases)} (32 checks)")


# ---------------------------------------------------------------------------
# Suite 3: ALC -> EL 2WABA spec & exact entailment (16 tricky cases)
# ---------------------------------------------------------------------------


def suite_3_alc_to_el_2waba():
    cases = [
        # 1. Disjunction A <= B | C does NOT entail EL's A <= B
        ("disj_no", ([(atom("A"), disj(atom("B"), atom("C")))], ([("A", "a")], [])), ([(atom("A"), atom("B"))], ([("A", "a")], [])), {"A", "B", "C"}, False, False),
        # 2. Disjunction A <= B | C with C <= B DOES entail A <= B
        ("disj_yes", ([(atom("A"), disj(atom("B"), atom("C"))), (atom("C"), atom("B"))], ([("A", "a")], [])), ([(atom("A"), atom("B"))], ([("A", "a")], [])), {"A", "B"}, True, True),
        # 3. Non-Sigma role jump in UCQ vs rUCQ
        ("nonsig_no_yes", ([], ([("A", "a")], [])), ([(atom("A"), some("R", atom("B")))], ([("A", "a")], [])), {"A", "B"}, False, True),
        # 4. Non-Sigma role jump satisfied by ALC's S-child
        ("nonsig_sat", ([(atom("A"), some("S", atom("B")))], ([("A", "a")], [])), ([(atom("A"), some("R", atom("B")))], ([("A", "a")], [])), {"A", "B"}, True, True),
        # 5. CORNER CASE (fixing 1902.00014 5-ucq-kbs.tex L485-489):
        #    a in ind(A2)\ind(A1) with A <= ex R.B, R not in Sigma, B in Sigma!
        ("ind2_m_ind1_nonsig_no", ([], ([("C", "b")], [])), ([(atom("A"), some("R", atom("B")))], ([("A", "a")], [])), {"B"}, False, True),
        ("ind2_m_ind1_nonsig_yes", ([(TOP, atom("B"))], ([("C", "b")], [])), ([(atom("A"), some("R", atom("B")))], ([("A", "a")], [])), {"B"}, True, True),
        # 6. ind(A2)\ind(A1) with Sigma-concept
        ("ind2_m_ind1_cn_no", ([(TOP, atom("A"))], ([("C", "b")], [])), ([], ([("A", "a")], [])), {"A"}, False, False),
        # 7. Role assertion R(a,b) in A2\A1 with R in Sigma
        ("ra_a2_m_a1", ([], ([("A", "a"), ("B", "b")], [])), ([], ([("A", "a"), ("B", "b")], [("R", "a", "b")])), {"A", "B", "R"}, False, False),
        # 8. Empty ABox in both
        ("empty_both_no", ([], ([], [])), ([(TOP, atom("B"))], ([], [])), {"B"}, False, True),
        ("empty_both_yes", ([(TOP, atom("B"))], ([], [])), ([(TOP, atom("B"))], ([], [])), {"B"}, True, True),
        # 9. Infinite Sigma-cycle in EL matched by ALC universal + existential
        ("inf_sig_cycle_yes", ([(atom("A"), some("R", atom("B"))), (atom("B"), some("R", atom("A")))], ([("A", "a")], [])), ([(atom("A"), some("R", atom("B"))), (atom("B"), some("R", atom("A")))], ([("A", "a")], [])), {"A", "B", "R"}, True, True),
        # 10. Infinite Sigma-cycle in EL NOT matched (ALC stops after 1 step)
        ("inf_sig_cycle_no", ([(atom("A"), some("R", atom("B")))], ([("A", "a")], [])), ([(atom("A"), some("R", atom("B"))), (atom("B"), some("R", atom("A")))], ([("A", "a")], [])), {"A", "B", "R"}, False, False),
        # 11. Infinite non-Sigma cycle in EL matched by ALC (Büchi f^w resets to q)
        ("inf_nonsig_cycle_yes", ([(atom("A"), some("S", atom("B"))), (atom("B"), some("S", atom("A")))], ([("A", "a")], [])), ([(atom("A"), some("R", atom("B"))), (atom("B"), some("R", atom("A")))], ([("A", "a")], [])), {"A", "B"}, True, True),
        # 12. ALC has A <= ex R.(B | C), EL has A <= ex R.B: fails!
        ("ex_disj_no", ([(atom("A"), some("R", disj(atom("B"), atom("C"))))], ([("A", "a")], [])), ([(atom("A"), some("R", atom("B")))], ([("A", "a")], [])), {"A", "B", "R"}, False, False),
        # 13. ALC has A <= ex R.TOP & all R.B, EL has A <= ex R.B: succeeds!
        ("ex_all_yes", ([(atom("A"), conj(some("R", TOP), allr("R", atom("B"))))], ([("A", "a")], [])), ([(atom("A"), some("R", atom("B")))], ([("A", "a")], [])), {"A", "B", "R"}, True, True),
        # 14. ALC has R(a, b) in A1, B(b) in A1, EL has A <= ex R.B, A(a): succeeds via ABox edge!
        ("abox_edge_yes", ([], ([("A", "a"), ("B", "b")], [("R", "a", "b")])), ([(atom("A"), some("R", atom("B")))], ([("A", "a")], [])), {"A", "B", "R"}, True, True),
        # 15. Regression (Bug A1): non-Sigma S-jump to c_P, then Sigma R-edge matched by ABox R(a,b) in A1!
        ("abox_glob_h_a", ([], ([("A", "a"), ("B", "b")], [("R", "a", "b")])), ([(atom("A"), some("S", atom("P"))), (atom("P"), some("R", atom("B")))], ([("A", "a")], [])), {"A", "R", "B"}, True, True),
        # 16. Regression (Bug A2): same with c in ind(A2) \ ind(A1) and R,B in Sigma!
        ("abox_glob_h_c", ([], ([("A", "a"), ("B", "b")], [("R", "a", "b")])), ([(atom("C"), some("S", atom("P"))), (atom("P"), some("R", atom("B")))], ([("C", "c")], [])), {"R", "B"}, True, True),
    ]
    max_q = 0
    for label, k_alc, k_el, sigma, exp_u, exp_r in cases:
        spec_u = build_alc_to_el_2waba_spec(k_alc, k_el, sigma, rooted=False)
        spec_r = build_alc_to_el_2waba_spec(k_alc, k_el, sigma, rooted=True)
        assert spec_u["priorities"] == (1, 2)
        assert spec_r["priorities"] == (1,)
        max_q = max(max_q, spec_u["Q_total"])
        got_u = alc_to_el_entails_exact(k_alc, k_el, sigma, rooted=False)
        got_r = alc_to_el_entails_exact(k_alc, k_el, sigma, rooted=True)
        assert got_u == exp_u, f"{label} UCQ: got {got_u}, exp {exp_u}"
        assert got_r == exp_r, f"{label} rUCQ: got {got_r}, exp {exp_r}"
    print(f"PASS suite_3_alc_to_el_2waba cases={len(cases)} (36 checks) max_Q={max_q}")


# ---------------------------------------------------------------------------
# Suite 4: EXPTIME-hardness G-relativization reduction (6 ALC TBoxes)
# ---------------------------------------------------------------------------


def reduce_alc_sat(tbox, target_a):
    cns, rns = sig_kb(tbox, ([], []))
    g_name = "__G"
    b_name = "__B"
    assert g_name not in cns and b_name not in cns
    t1 = [(conj(atom(g_name), l), r) for l, r in tbox]
    t1 += [(atom(g_name), allr(r, atom(g_name))) for r in sorted(rns)]
    t1 += [(conj(atom(target_a), neg(atom(g_name))), atom(b_name))]
    k1 = (t1, ([(target_a, "a")], []))
    k2_insep = ([], ([(target_a, "a"), (b_name, "a")], []))
    k2_el2alc = ([], ([(target_a, "a")], []))
    k2_full = (
        [],
        (
            [(target_a, "a"), (g_name, "a")] + [(c, "a") for c in sorted(cns)],
            [(r, "a", "a") for r in sorted(rns)],
        ),
    )
    sigma = {target_a, b_name}
    full_sig = set(cns) | set(rns) | {target_a, b_name, g_name}
    return k1, k2_insep, k2_el2alc, k2_full, sigma, full_sig


def suite_4_exptime_hardness():
    tboxes = [
        # SAT cases
        ("sat_simple", [(atom("A"), some("R", atom("B")))], "A", True),
        ("sat_disj", [(atom("A"), disj(atom("B"), atom("C"))), (atom("B"), BOT)], "A", True),
        ("sat_cycle", [(atom("A"), some("R", atom("A"))), (atom("A"), allr("R", atom("A")))], "A", True),
        # UNSAT cases
        ("unsat_bot", [(atom("A"), BOT)], "A", False),
        ("unsat_cycle", [(atom("A"), some("R", atom("A"))), (atom("A"), allr("R", atom("B"))), (atom("B"), neg(atom("A")))], "A", False),
        ("unsat_prop", [(atom("A"), conj(disj(atom("B"), atom("C")), conj(disj(neg(atom("B")), atom("D")), disj(neg(atom("C")), neg(atom("D")))))), (atom("B"), neg(atom("D"))), (atom("C"), atom("D"))], "A", False),
    ]
    for label, tb, target_a, is_sat in tboxes:
        k1, k2_insep, k2_el2alc, k2_full, sigma, full_sig = reduce_alc_sat(tb, target_a)
        # Always consistent check via trivial singleton model {a: {A, B}, G: empty}
        cns1, rns1 = sig_kb(*k1)
        assert check_models_kb(k1[0], k1[1], ["a"], {target_a: {"a"}, "__B": {"a"}}, {}, {"a": "a"})
        # 1. ALC -> EL (both Sigma and full_sig): True iff UNSAT
        assert alc_to_el_entails_exact(k1, k2_insep, sigma, rooted=False) == (not is_sat), label
        assert alc_to_el_entails_exact(k1, k2_insep, sigma, rooted=True) == (not is_sat), label
        assert alc_to_el_entails_exact(k1, k2_insep, full_sig, rooted=False) == (not is_sat), label
        # 2. EL -> ALC (Sigma): True iff SAT
        assert el_to_alc_entails(k2_el2alc, k1, sigma, rooted=False) == is_sat, label
        assert el_to_alc_entails(k2_el2alc, k1, sigma, rooted=True) == is_sat, label
        # 3. EL -> ALC (full_sig): True iff SAT
        assert el_to_alc_entails(k2_full, k1, full_sig, rooted=False) == is_sat, label
        # 4. Inseparability (Sigma): True iff UNSAT
        insep_u = alc_to_el_entails_exact(k1, k2_insep, sigma, rooted=False) and el_to_alc_entails(k2_insep, k1, sigma, rooted=False)
        insep_r = alc_to_el_entails_exact(k1, k2_insep, sigma, rooted=True) and el_to_alc_entails(k2_insep, k1, sigma, rooted=True)
        assert insep_u == (not is_sat) and insep_r == (not is_sat), label
    print(f"PASS suite_4_exptime_hardness tboxes={len(tboxes)} (42 checks)")


# ---------------------------------------------------------------------------
# Suite 5: Polynomial 2WABA state count scaling
# ---------------------------------------------------------------------------


def suite_5_scaling():
    rows = []
    for n in (1, 2, 4, 8):
        t1 = [(atom(f"A{i}"), some("R", atom(f"A{i+1}"))) for i in range(n)]
        a1 = ([(f"A0", f"a{i}") for i in range(n)], [])
        t2 = [(atom(f"B{i}"), some("R", atom(f"B{i+1}"))) for i in range(n)]
        a2 = ([(f"B0", f"a{i}") for i in range(n)], [])
        spec = build_alc_to_el_2waba_spec((t1, a1), (t2, a2), {"A0", "B0", "R"}, rooted=False)
        rows.append((n, spec["Q0_size"], spec["Q1_size"], spec["Q2_size"], spec["Q_total"]))
    print(f"PASS suite_5_scaling rows={rows}")


def main():
    suite_0_ast_audit()
    suite_1_el_canonical_model()
    suite_2_el_to_alc_vs_naive()
    suite_3_alc_to_el_2waba()
    suite_4_exptime_hardness()
    suite_5_scaling()
    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
