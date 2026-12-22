#!/usr/bin/env python3
"""Exact zero-float verifier for the gbts recognizability proof (Lemmas 1-4).

Implements exact oblivious existential-rule derivations, derivation trees DT(S),
Lemma 1 critical-instance projection, Lemma 2 maximal-depth rooted-subtree disjointness,
Lemma 3 3-copy canonical greedy chase K*_t + (g, gamma) folding map (plus 1-copy vs
3-copy oblivious separator check), and Lemma 4 Creates/SlotEq/SameBag_2 equivalence.

  suite_0_ast_audit             : zero float/complex/div/pow/mod/eval/exec
  suite_1_lemmas_1_2_3_curated  : 6 canonical rule sets (ex-non-greedy, ex-gbts-not-wfg,
                                  oblivious 2-copy separator, sibling B1/B2/B3 branching,
                                  Datalog non-greedy, constants + arity-0)
  suite_2_random_folding_stress : random non-greedy derivations from non-critical facts F_0
                                  with constants and extra predicates outside Sigma
  suite_3_converse_extraction   : (<=) direction of Lemma 3 extracting finite non-greedy
                                  derivations from K*_t
"""

import ast
import itertools
import os
import random

# Representation:
#   term: ("c", name) for constant, ("v", name) for variable / null
#   atom: (pred_name, (term_1, ..., term_r))
#   rule: (name, body_tuple_of_atoms, head_tuple_of_atoms)


def C(name):
    return ("c", name)


def V(name):
    return ("v", name)


def A(pred, *terms):
    return (pred, tuple(terms))


def rule_info(rule):
    _name, body, head = rule
    bvars = set()
    hvars = set()
    consts = set()
    preds = {}
    for pred, args in body:
        preds[pred] = len(args)
        for t in args:
            if t[0] == "v":
                bvars.add(t)
            else:
                consts.add(t)
    for pred, args in head:
        preds[pred] = len(args)
        for t in args:
            if t[0] == "v":
                hvars.add(t)
            else:
                consts.add(t)
    fr = tuple(sorted(bvars & hvars))
    ex = tuple(sorted(hvars - bvars))
    non_fr = tuple(sorted(bvars - hvars))
    return fr, ex, non_fr, consts, preds


def sig_info(rules):
    preds = {}
    consts = set()
    w_max = 0
    for r in rules:
        fr, ex, _nf, rc, rp = rule_info(r)
        for p, ar in rp.items():
            preds[p] = ar
        consts |= rc
        w = len(fr) + len(ex)
        if w > w_max:
            w_max = w
    return preds, tuple(sorted(consts)), w_max


def apply_sub_atom(atom, sub):
    pred, args = atom
    return (pred, tuple(sub[t] if t[0] == "v" else t for t in args))


def apply_sub_atoms(atoms, sub):
    return tuple(apply_sub_atom(a, sub) for a in atoms)


def find_homs(body, fact_set, fixed=None, limit=None):
    """Exact backtracking homomorphism finder from body to fact_set."""
    by_pred = {}
    for pred, args in fact_set:
        by_pred.setdefault(pred, []).append(args)
    base = dict(fixed) if fixed else {}
    results = []

    def rec(idx, cur):
        if limit is not None and len(results) >= limit:
            return
        if idx == len(body):
            results.append(dict(cur))
            return
        pred, args = body[idx]
        cands = by_pred.get(pred, [])
        for cand in cands:
            added = []
            ok = True
            for t, val in zip(args, cand):
                if t[0] == "c":
                    if t != val:
                        ok = False
                        break
                else:
                    if t in cur:
                        if cur[t] != val:
                            ok = False
                            break
                    else:
                        cur[t] = val
                        added.append(t)
            if ok:
                rec(idx + 1, cur)
            for t in added:
                del cur[t]
            if limit is not None and len(results) >= limit:
                return

    rec(0, base)
    return results


def build_f_crit(rules):
    preds, consts, _w = sig_info(rules)
    a_var = V("__crit_a__")
    # Ensure a_var distinct from any variable name used in rules
    d0 = (a_var,) + consts
    f_crit = set()
    for p, ar in sorted(preds.items()):
        for tup in itertools.product(d0, repeat=ar):
            f_crit.add((p, tup))
    return a_var, d0, f_crit


def build_dt_and_check_greedy(f0, rules, steps):
    """steps = list of (rule, pi_dict, fresh_map_dict) where fresh_map maps ex(rule) -> fresh V(...).
    Returns (is_greedy, first_bad_idx, bag_terms, parent_map, A_list, F_list).
    """
    _preds, r_consts, _w = sig_info(rules)
    t0 = set(r_consts)
    for _p, args in f0:
        for t in args:
            t0.add(t)
    F_cur = set(f0)
    F_list = [set(F_cur)]
    A_list = []
    bag_terms = [set(t0)]
    parent_map = {}

    for i, (r, pi, fmap) in enumerate(steps):
        fr, ex, _nf, _rc, _rp = rule_info(r)
        # Validate pi is a homomorphism into F_cur
        for at in r[1]:
            assert apply_sub_atom(at, pi) in F_cur, f"Invalid hom at step {i}: {at}"
        # Check greediness against prior bags (0..i)
        fr_img = {pi[y] for y in fr}
        parent = None
        for j in range(i + 1):
            if fr_img.issubset(bag_terms[j]):
                parent = j
                break
        if parent is None:
            return False, i, bag_terms, parent_map, A_list, F_list
        # Safe head application
        safe = {y: pi[y] for y in fr}
        for e in ex:
            nv = fmap[e]
            assert nv not in t0
            for prev in A_list:
                for _p, args in prev:
                    assert nv not in args
            safe[e] = nv
        ai = set(apply_sub_atoms(r[2], safe))
        A_list.append(ai)
        F_cur |= ai
        F_list.append(set(F_cur))
        new_terms = set(t0)
        for _p, args in ai:
            for t in args:
                new_terms.add(t)
        bag_terms.append(new_terms)
        parent_map[i + 1] = parent

    return True, None, bag_terms, parent_map, A_list, F_list


def lemma1_project(f0, rules, steps):
    """Apply Lemma 1 projection from arbitrary F_0 to F_crit."""
    preds, r_consts, _w = sig_info(rules)
    a_var, d0, f_crit = build_f_crit(rules)
    r_const_set = set(r_consts)
    t0 = set(r_const_set)
    for _p, args in f0:
        for t in args:
            t0.add(t)
    # Nulls introduced in steps
    nulls = set()
    for r, _pi, fmap in steps:
        _fr, ex, _nf, _rc, _rp = rule_info(r)
        for e in ex:
            nulls.add(fmap[e])
    assert not (nulls & t0)
    assert not (nulls & set(d0))

    def h(t):
        if t in r_const_set:
            return t
        if t in t0:
            return a_var
        return t

    proj_steps = []
    for r, pi, fmap in steps:
        pi_p = {k: h(v) for k, v in pi.items()}
        proj_steps.append((r, pi_p, dict(fmap)))
    # Verify inductive invariant h(F_i|_Sigma) <= F'_i
    ok, bad_i, bag_terms, parent_map, A_list, F_list = build_dt_and_check_greedy(
        f_crit, rules, proj_steps
    )
    assert not ok, "Lemma 1 failed: projected derivation became greedy!"
    return a_var, d0, f_crit, proj_steps, bad_i, bag_terms, parent_map, A_list, F_list


def lemma2_find_separated_pair(bag_terms, parent_map, d0, r_bad, pi_bad, A_list):
    """Exact Lemma 2 maximal-depth proof producing (y1, y2, w1, w2, r1, r2)."""
    d0_set = set(d0)
    fr, _ex, _nf, _rc, _rp = rule_info(r_bad)
    z_map = {}
    for y in fr:
        w = pi_bad[y]
        if w not in d0_set:
            z_map.setdefault(w, []).append(y)
    assert len(z_map) >= 2

    # Compute creator bag m(z) and depth of every bag in DT(S_{<=k})
    creator = {}
    for j, aj in enumerate(A_list):
        for _p, args in aj:
            for t in args:
                if t not in d0_set and t not in creator:
                    creator[t] = j + 1

    depth = {0: 0}
    for m in range(1, len(bag_terms)):
        depth[m] = depth[parent_map[m]] + 1

    # Verify T_z is a connected rooted subtree for every z in creator
    for z, mz in creator.items():
        tz = {m for m in range(len(bag_terms)) if z in bag_terms[m]}
        assert mz in tz
        for m in tz:
            cur = m
            while cur != mz:
                assert cur != 0
                cur = parent_map[cur]
                assert cur in tz

    # Pick w1 with maximal depth(creator[w1])
    w1 = max(z_map.keys(), key=lambda z: (depth[creator[z]], z))
    r1 = creator[w1]
    w2 = None
    for z in sorted(z_map.keys()):
        if z not in bag_terms[r1]:
            w2 = z
            break
    assert w2 is not None, "Lemma 2 contradiction: r1 contains all of Z!"
    r2 = creator[w2]
    # Verify T_{w1} & T_{w2} == empty
    t1 = {m for m in range(len(bag_terms)) if w1 in bag_terms[m]}
    t2 = {m for m in range(len(bag_terms)) if w2 in bag_terms[m]}
    assert not (t1 & t2)
    return z_map[w1][0], z_map[w2][0], w1, w2, r1, r2


class ChaseTree:
    """Finite stage-bounded truncation K*_t of the c-copy canonical greedy chase P*."""

    def __init__(self, rules, copies=3):
        self.rules = rules
        self.copies = copies
        self.a_var, self.d0, self.f_crit = build_f_crit(rules)
        self.d0_set = set(self.d0)
        _preds, _rc, self.w_max = sig_info(rules)
        # Node id: tuple of edge indices from root; root = ()
        # Each edge index: (rule_idx, mu_tuple, c) where mu_tuple = tuple((y, val) for y in fr)
        # val is either a D0 term or ("slot", slot_idx) with 1 <= slot_idx <= w_max
        self.nodes = {(): {"parent": None, "stage": 0, "edge": None, "slots": {}, "gen": set(self.f_crit)}}
        self.node_order = [()]
        self.stage = 0
        self.facts = set(self.f_crit)
        self.null_creator = {}  # null_term -> (node_id, slot_idx)

    def slot_to_null(self, node_id, slot_idx):
        return self.nodes[node_id]["slots"][slot_idx][1]

    def creates(self, z, t, w, r):
        """MSO Creates(z, t; w, r) check by walking reuse pointers upward."""
        cur = w
        slot = r
        while True:
            info = self.nodes[cur]["slots"][slot]
            kind = info[0]
            if kind == "fresh":
                return cur == z and slot == t
            # reuse: info = ("reuse", null_term, parent_slot)
            cur = self.nodes[cur]["parent"]
            slot = info[2]

    def creator_of_slot(self, w, r):
        cur = w
        slot = r
        while True:
            info = self.nodes[cur]["slots"][slot]
            if info[0] == "fresh":
                return (cur, slot)
            cur = self.nodes[cur]["parent"]
            slot = info[2]

    def terms_of(self, node_id):
        res = set(self.d0)
        for _s, info in self.nodes[node_id]["slots"].items():
            res.add(info[1])
        return res

    def active_slot_map(self, node_id):
        """Map null_term -> unique active slot index at node_id."""
        res = {}
        for s, info in self.nodes[node_id]["slots"].items():
            res[info[1]] = s
        return res

    def valid_child(self, u, r_idx, mu_dict):
        r = self.rules[r_idx]
        fr, _ex, _nf, _rc, _rp = rule_info(r)
        if u == ():
            return all(mu_dict[y] in self.d0_set for y in fr)
        uslots = self.nodes[u]["slots"]
        uses_fresh = False
        for y in fr:
            v = mu_dict[y]
            if v[0] == "slot":
                s = v[1]
                if s not in uslots:
                    return False
                if uslots[s][0] == "fresh":
                    uses_fresh = True
        return uses_fresh

    def add_child(self, u, r_idx, mu_dict, c, stage):
        r = self.rules[r_idx]
        fr, ex, _nf, _rc, _rp = rule_info(r)
        mu_tuple = tuple((y, mu_dict[y]) for y in fr)
        edge = (r_idx, mu_tuple, c)
        vid = u + (edge,)
        if vid in self.nodes:
            return vid
        reused = sorted({mu_dict[y][1] for y in fr if mu_dict[y][0] == "slot"})
        slots = {}
        idx = 1
        for t in reused:
            nt = self.nodes[u]["slots"][t][1]
            slots[idx] = ("reuse", nt, t)
            idx += 1
        safe = {}
        for y in fr:
            v = mu_dict[y]
            safe[y] = v if v[0] != "slot" else self.nodes[u]["slots"][v[1]][1]
        for e in ex:
            nt = ("n", vid, idx)
            slots[idx] = ("fresh", nt, e)
            self.null_creator[nt] = (vid, idx)
            safe[e] = nt
            idx += 1
        gen = set(apply_sub_atoms(r[2], safe))
        self.nodes[vid] = {
            "parent": u,
            "stage": stage,
            "edge": edge,
            "slots": slots,
            "gen": gen,
        }
        self.node_order.append(vid)
        self.facts |= gen
        return vid

    def expand_one_stage(self):
        self.stage += 1
        snap_nodes = list(self.node_order)
        snap_facts = set(self.facts)
        to_add = []
        for r_idx, r in enumerate(self.rules):
            fr, _ex, _nf, _rc, _rp = rule_info(r)
            homs = find_homs(r[1], snap_facts)
            # Group unique frontier images
            seen_fr = set()
            for pi in homs:
                fr_tup = tuple((y, pi[y]) for y in fr)
                if fr_tup in seen_fr:
                    continue
                seen_fr.add(fr_tup)
                # Find unique shallowest node u containing all nulls in fr_tup
                nulls_fr = {val for _y, val in fr_tup if val not in self.d0_set}
                if not nulls_fr:
                    u = ()
                else:
                    # Pick creator of maximal depth
                    creators = [self.null_creator[nt][0] for nt in nulls_fr]
                    u = max(creators, key=lambda nid: len(nid))
                    # Verify all nulls_fr are in u's slots
                    if not nulls_fr.issubset(self.terms_of(u)):
                        continue
                smap = self.active_slot_map(u)
                mu_dict = {}
                for y, val in fr_tup:
                    mu_dict[y] = val if val in self.d0_set else ("slot", smap[val])
                assert self.valid_child(u, r_idx, mu_dict)
                for c in range(1, self.copies + 1):
                    edge = (r_idx, tuple((y, mu_dict[y]) for y in fr), c)
                    if u + (edge,) not in self.nodes:
                        to_add.append((u, r_idx, mu_dict, c))
        for u, r_idx, mu_dict, c in to_add:
            self.add_child(u, r_idx, mu_dict, c, self.stage)
        return len(to_add)

    def samebag2(self, n1, n2):
        for nid in self.node_order:
            ts = self.terms_of(nid)
            if n1 in ts and n2 in ts:
                return True
        return False

    def samebag2_mso(self, u1, s1, u2, s2):
        """Exact MSO SameBag_2(P; u1, s1; u2, s2) using Creates/SlotEq."""
        c1 = self.creator_of_slot(u1, s1)
        c2 = self.creator_of_slot(u2, s2)
        for v in self.node_order:
            vslots = self.nodes[v]["slots"]
            has1 = False
            has2 = False
            for a in vslots:
                ca = self.creator_of_slot(v, a)
                if ca == c1:
                    has1 = True
                if ca == c2:
                    has2 = True
            if has1 and has2:
                return True
        return False

    def check_psi_neg_gbts(self):
        """Return (found, witness_tuple_or_None) for Psi_{neg gbts} on current K*_t."""
        for r_idx, r in enumerate(self.rules):
            fr, _ex, _nf, _rc, _rp = rule_info(r)
            if len(fr) < 2:
                continue
            for pi in find_homs(r[1], self.facts):
                for y1, y2 in itertools.combinations(fr, 2):
                    w1, w2 = pi[y1], pi[y2]
                    if w1 not in self.d0_set and w2 not in self.d0_set:
                        if not self.samebag2(w1, w2):
                            # Double check MSO SameBag_2 matches exactly!
                            u1, s1 = self.null_creator[w1]
                            u2, s2 = self.null_creator[w2]
                            assert not self.samebag2_mso(u1, s1, u2, s2)
                            return True, (r_idx, y1, y2, w1, w2, pi)
        return False, None


def verify_folding(rules, f0, bad_steps):
    """Run Lemmas 1, 2, and exact Lemma 3 (g, gamma) folding map into 3-copy ChaseTree."""
    a_var, d0, f_crit, proj_steps, bad_i, bag_terms, parent_map, A_list, F_list = lemma1_project(
        f0, rules, bad_steps
    )
    # Trim to shortest non-greedy prefix (so S_{<=k} is greedy and step k is non-greedy)
    greedy_steps = proj_steps[:bad_i]
    r_bad, pi_bad, _fmap_bad = proj_steps[bad_i]
    ok_pre, _, bt, pmap, al, fl = build_dt_and_check_greedy(f_crit, rules, greedy_steps)
    assert ok_pre
    y1, y2, w1, w2, r1, r2 = lemma2_find_separated_pair(bt, pmap, d0, r_bad, pi_bad, al)

    # Build 3-copy ChaseTree up to enough stages (len(greedy_steps) is always enough!)
    ct = ChaseTree(rules, copies=3)
    rule_to_idx = {r: idx for idx, r in enumerate(rules)}
    # Construct (g, gamma) directly following Lemma 3's inductive proof, inserting each node on demand
    g = {0: ()}
    gamma = {t: t for t in d0}
    d0_set = set(d0)
    for step_i, (r, pi, fmap) in enumerate(greedy_steps):
        bi = step_i + 1
        fr, ex, _nf, _rc, _rp = rule_info(r)
        bp = pmap[bi]
        # Verify gamma(pi(body(r))) <= ct.facts
        for at in r[1]:
            assert apply_sub_atom(at, {k: gamma[v] for k, v in pi.items()}) in ct.facts
        z_i = {gamma[pi[y]] for y in fr if gamma[pi[y]] not in d0_set}
        if not z_i:
            u_star = ()
        else:
            creators = [ct.null_creator[z][0] for z in z_i]
            u_star = max(creators, key=lambda nid: len(nid))
            assert z_i.issubset(ct.terms_of(u_star))
        smap = ct.active_slot_map(u_star)
        mu_dict = {}
        for y in fr:
            gv = gamma[pi[y]]
            mu_dict[y] = gv if gv in d0_set else ("slot", smap[gv])
        c = 1 if bi == r1 else (2 if bi == r2 else 3)
        r_idx = rule_to_idx[r]
        assert ct.valid_child(u_star, r_idx, mu_dict)
        v = ct.add_child(u_star, r_idx, mu_dict, c, bi)
        g[bi] = v
        # Map fresh nulls of bi to fresh slots of v
        reused = sorted({mu_dict[y][1] for y in fr if mu_dict[y][0] == "slot"})
        for m, e in enumerate(ex):
            f_slot = len(reused) + 1 + m
            assert ct.nodes[v]["slots"][f_slot][0] == "fresh"
            gamma[fmap[e]] = ct.slot_to_null(v, f_slot)
        # Check invariant (2): gamma(terms(bi)) == terms(g(bi))
        assert {gamma[x] for x in bt[bi]} == ct.terms_of(v)

    # Check Lemma 3 properties:
    assert gamma[w1] not in d0_set and gamma[w2] not in d0_set
    assert g[r1] != g[r2]
    assert g[r1][-1][2] == 1 and g[r2][-1][2] == 2
    for bi in range(len(bt)):
        if bi != r1:
            assert g[bi] != g[r1]
        if bi != r2:
            assert g[bi] != g[r2]
    # Check preimage singletons on all terms of F_k
    all_terms = set()
    for _p, args in fl[-1]:
        all_terms.update(args)
    for x in all_terms:
        if x in gamma:
            if gamma[x] == gamma[w1]:
                assert x == w1
            if gamma[x] == gamma[w2]:
                assert x == w2
    # Check no node in ct contains both gamma(w1) and gamma(w2)
    assert not ct.samebag2(gamma[w1], gamma[w2])
    u1, s1 = ct.null_creator[gamma[w1]]
    u2, s2 = ct.null_creator[gamma[w2]]
    assert not ct.samebag2_mso(u1, s1, u2, s2)
    # Verify pi* = gamma o pi_bad maps body(r_bad) into ct.facts
    pi_star = {k: gamma[v] for k, v in pi_bad.items()}
    for at in r_bad[1]:
        assert apply_sub_atom(at, pi_star) in ct.facts
    return True


def suite_0_ast_audit():
    here = os.path.abspath(__file__)
    with open(here, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=here)
    bad = []
    banned_ops = (ast.Div, ast.FloorDiv, ast.Pow, ast.Mod)
    banned_names = {"Decimal", "Fraction", "eval", "exec", "compile", "round"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in {"float", "complex"}:
            bad.append(("const", node.lineno, type(node.value).__name__))
        elif isinstance(node, banned_ops):
            bad.append(("op", node.lineno, type(node).__name__))
        elif isinstance(node, ast.Name) and node.id in banned_names:
            bad.append(("name", node.lineno, node.id))
        elif isinstance(node, ast.ImportFrom) and node.module in {"decimal", "fractions", "math"}:
            bad.append(("import", node.lineno, node.module))
    print(f"AST_BAD: {bad}")
    assert bad == []
    print("PASS suite_0_ast_audit")


def suite_1_lemmas_1_2_3_curated():
    x, y, z, t, z1, z2 = V("x"), V("y"), V("z"), V("t"), V("z1"), V("z2")
    a, b, c = V("a"), V("b"), V("c")

    # 1. ex-non-greedy (sec-gbts.tex L27-40)
    r0 = ("R0", (A("r1", x, y),), (A("r2", y, z),))
    r1 = ("R1", (A("r1", x, y), A("r2", x, z), A("r2", y, t)), (A("r2", z, t),))
    f0 = {A("r1", a, b), A("r1", b, c)}
    steps = [
        (r0, {x: a, y: b}, {z: V("x1")}),
        (r0, {x: b, y: c}, {z: V("x2")}),
        (r1, {x: a, y: b, z: V("x1"), t: V("x2")}, {}),
    ]
    verify_folding([r0, r1], f0, steps)
    ct1 = ChaseTree([r0, r1], copies=3)
    ct1.expand_one_stage()
    found, _ = ct1.check_psi_neg_gbts()
    assert found is True

    # 2. ex-gbts-not-wfg (sec-gbts.tex L154-157): remains False in 3-copy chase!
    xp, yp, zp = V("xp"), V("yp"), V("zp")
    rwfg = (
        "Rwfg",
        (A("r1", x, y), A("r2", y, z)),
        (A("r", x, xp), A("r", y, yp), A("r", z, zp), A("r1", xp, yp), A("r2", yp, zp)),
    )
    ct2 = ChaseTree([rwfg], copies=3)
    ct2.expand_one_stage()
    found2, _ = ct2.check_psi_neg_gbts()
    assert found2 is False

    # 3. Oblivious vs semi-oblivious 2-copy separator!
    #    R0 = p(x) -> exists z q(x, z)
    #    R1 = q(x, z1) & q(x, z2) -> r(z1, z2)
    ro0 = ("RO0", (A("p", x),), (A("q", x, z),))
    ro1 = ("RO1", (A("q", x, z1), A("q", x, z2)), (A("r", z1, z2),))
    steps_ob = [
        (ro0, {x: a}, {z: V("n1")}),
        (ro0, {x: a}, {z: V("n2")}),
        (ro1, {x: a, z1: V("n1"), z2: V("n2")}, {}),
    ]
    verify_folding([ro0, ro1], {A("p", a)}, steps_ob)
    # 1-copy (no duplicate oblivious firing) MUST miss it!
    ct_1copy = ChaseTree([ro0, ro1], copies=1)
    ct_1copy.expand_one_stage()
    ct_1copy.expand_one_stage()
    assert ct_1copy.check_psi_neg_gbts()[0] is False
    # 3-copy (oblivious) MUST catch it at stage 1!
    ct_3copy = ChaseTree([ro0, ro1], copies=3)
    ct_3copy.expand_one_stage()
    assert ct_3copy.check_psi_neg_gbts()[0] is True

    # 4. Sibling branching B1={a}, B2={a,u}, B3={a,z} (catches diff-propagation bug!)
    rb0 = ("RB0", (A("p", x),), (A("q", y),))
    rb1 = ("RB1", (A("q", x),), (A("e", x, z),))
    rb2 = ("RB2", (A("e", x, z1), A("e", x, z2)), (A("s", z1, z2),))
    steps_br = [
        (rb0, {x: a}, {y: V("n0")}),
        (rb1, {x: V("n0")}, {z: V("nu")}),
        (rb1, {x: V("n0")}, {z: V("nz")}),
        (rb2, {x: V("n0"), z1: V("nu"), z2: V("nz")}, {}),
    ]
    verify_folding([rb0, rb1, rb2], {A("p", a)}, steps_br)

    # 5. Datalog non-greedy rule (ex(R) == empty, |fr(R)| == 2)
    rd0 = ("RD0", (A("p", x),), (A("r", x, z),))
    rd1 = ("RD1", (A("r", x, y), A("r", y, z)), (A("t", x, z),))
    steps_dl = [
        (rd0, {x: a}, {z: V("u1")}),
        (rd0, {x: b}, {z: V("u2")}),
        (rd1, {x: V("u1"), y: a, z: V("u2")}, {}),
    ]
    # Note: rd1 needs r(u1, a) and r(a, u2); use symmetric rule r(y, x) -> t
    rd1b = ("RD1b", (A("r", x, y), A("r", x, z)), (A("t", y, z),))
    steps_dl = [
        (rd0, {x: a}, {z: V("u1")}),
        (rd0, {x: a}, {z: V("u2")}),
        (rd1b, {x: a, y: V("u1"), z: V("u2")}, {}),
    ]
    verify_folding([rd0, rd1b], {A("p", a)}, steps_dl)

    # 6. Rule set with constants in heads + arity-0 predicates + extra pred outside Sigma
    rc0 = ("RC0", (A("p", x, C("k")),), (A("q", C("k"), z), A("flag")))
    rc1 = ("RC1", (A("q", C("k"), z1), A("q", C("k"), z2), A("flag")), (A("w", z1, z2),))
    f0_extra = {A("p", a, C("k")), A("noise", V("ext1"), V("ext2"))}
    steps_c = [
        (rc0, {x: a}, {z: V("m1")}),
        (rc0, {x: a}, {z: V("m2")}),
        (rc1, {z1: V("m1"), z2: V("m2")}, {}),
    ]
    verify_folding([rc0, rc1], f0_extra, steps_c)

    print("STATS suite_1: curated=6 sep_1vs3=PASS")
    print("PASS suite_1_lemmas_1_2_3_curated")


def suite_2_random_folding_stress():
    rng = random.Random(14124485)
    x, y, z, z1, z2 = V("x"), V("y"), V("z"), V("z1"), V("z2")
    # Build rule families covering unary/binary, constants, chaining, and multi-way joins
    r_chain = ("Rch", (A("e", x, y),), (A("e", y, z),))
    r_fork = ("Rfk", (A("e", x, y),), (A("f", y, z), A("e", y, z)))
    r_join = ("Rjn", (A("e", x, y), A("e", y, z)), (A("g", x, z),))
    r_join2 = ("Rj2", (A("f", x, z1), A("f", y, z2)), (A("g", z1, z2),))
    r_const = ("Rcn", (A("e", x, C("c0")),), (A("f", C("c0"), z),))
    rules = [r_chain, r_fork, r_join, r_join2, r_const]

    checked = 0
    for trial in range(600):
        # Random non-critical initial fact F_0 with random vars, constants, and extra noise pred
        nv = rng.randint(2, 4)
        vs = [V(f"v{i}") for i in range(nv)] + [C("c0"), C("c_extra")]
        f0 = set()
        for _ in range(rng.randint(2, 5)):
            f0.add(A("e", rng.choice(vs), rng.choice(vs)))
        f0.add(A("unused_pred", V("v0")))
        # Run random oblivious derivation until non-greedy or step limit
        f_cur = set(f0)
        steps = []
        fresh_cnt = 0
        for _step in range(6):
            r = rng.choice(rules)
            homs = find_homs(r[1], f_cur, limit=20)
            if not homs:
                continue
            pi = rng.choice(homs)
            _fr, ex, _nf, _rc, _rp = rule_info(r)
            fmap = {}
            for e in ex:
                fresh_cnt += 1
                fmap[e] = V(f"null_{trial}_{fresh_cnt}")
            steps.append((r, pi, fmap))
            ok, _bi, _bt, _pm, _al, fl = build_dt_and_check_greedy(f0, rules, steps)
            f_cur = fl[-1]
            if not ok:
                verify_folding(rules, f0, steps)
                checked += 1
                break
    print(f"STATS suite_2: non_greedy_folded={checked}")
    assert checked >= 30
    print("PASS suite_2_random_folding_stress")


def suite_3_converse_extraction():
    # Verify (<=) of Lemma 3: whenever K*_t satisfies Psi_{neg gbts}, extracting nodes of K*_t
    # in stage order yields a genuine finite non-greedy derivation from F_crit!
    x, y, z, t, z1, z2 = V("x"), V("y"), V("z"), V("t"), V("z1"), V("z2")
    rule_sets = [
        [
            ("R0", (A("r1", x, y),), (A("r2", y, z),)),
            ("R1", (A("r1", x, y), A("r2", x, z), A("r2", y, t)), (A("r2", z, t),)),
        ],
        [
            ("RO0", (A("p", x),), (A("q", x, z),)),
            ("RO1", (A("q", x, z1), A("q", x, z2)), (A("r", z1, z2),)),
        ],
        [
            ("RC0", (A("p", x, C("k")),), (A("q", C("k"), z), A("flag"))),
            ("RC1", (A("q", C("k"), z1), A("q", C("k"), z2), A("flag")), (A("w", z1, z2),)),
        ],
    ]
    extracted = 0
    for rs in rule_sets:
        ct = ChaseTree(rs, copies=3)
        ct.expand_one_stage()
        found, wit = ct.check_psi_neg_gbts()
        assert found is True
        r_idx, _y1, _y2, _w1, _w2, pi_star = wit
        # Convert all non-root nodes of ct in stage order into an R-derivation from F_crit
        steps = []
        for nid in ct.node_order:
            if nid == ():
                continue
            info = ct.nodes[nid]
            edge_r_idx, mu_tuple, _c = info["edge"]
            r = rs[edge_r_idx]
            fr, ex, _nf, _rc, _rp = rule_info(r)
            parent = info["parent"]
            pi_fr = {}
            for fy, val in mu_tuple:
                pi_fr[fy] = val if val[0] != "slot" else ct.nodes[parent]["slots"][val[1]][1]
            # Extend pi_fr to a full homomorphism on earlier-stage facts
            prior_facts = set(ct.f_crit)
            for oid in ct.node_order:
                if ct.nodes[oid]["stage"] < info["stage"]:
                    prior_facts |= ct.nodes[oid]["gen"]
            homs = find_homs(r[1], prior_facts, fixed=pi_fr, limit=1)
            assert len(homs) == 1
            fmap = {}
            for s, sinfo in info["slots"].items():
                if sinfo[0] == "fresh":
                    fmap[sinfo[2]] = sinfo[1]
            steps.append((r, homs[0], fmap))
        # Prefix MUST be greedy!
        ok_pre, _, _, _, _, _ = build_dt_and_check_greedy(ct.f_crit, rs, steps)
        assert ok_pre is True
        # Appending (rs[r_idx], pi_star) MUST be non-greedy!
        steps.append((rs[r_idx], pi_star, {}))
        ok_full, bad_i, _, _, _, _ = build_dt_and_check_greedy(ct.f_crit, rs, steps)
        assert ok_full is False and bad_i == len(steps) - 1
        extracted += 1
    print(f"STATS suite_3: extracted_non_greedy={extracted}")
    assert extracted == len(rule_sets)
    print("PASS suite_3_converse_extraction")


def main():
    suite_0_ast_audit()
    suite_1_lemmas_1_2_3_curated()
    suite_2_random_folding_stress()
    suite_3_converse_extraction()
    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
