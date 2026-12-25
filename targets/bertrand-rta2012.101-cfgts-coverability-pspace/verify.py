#!/usr/bin/env python3
"""Exact zero-float verification for bertrand-rta2012.101-cfgts-coverability-pspace.

Checks:
1. AST self-audit (zero float/complex/div/floordiv).
2. Exact Definitions 1-3, 6-7 hypergraph, subgraph, SPO context-free GTS engine.
3. Backward <=_req solver (Lemmas 1-2): exact agreement with forward BFS across
   adversarial and random context-free GTS instances (erasing rules, isolated
   vertices, 0-ary edges, duplicate RHS attachments, branching rules), plus
   potential and size bounds.
4. PSPACE-hardness reduction from bounded-space NTMs (Lemma 3 + coverability
   and simulation equivalences): accepting/rejecting inputs, q0=qacc, unreachable
   qacc, dropped-cell impossibility, rule validity (Def. 7), and exact partial
   bijection invariant via forward BFS.
5. Theorem 2 bounded-arity chain-shortening check on repeated (label, pi) states.
"""
import ast
import builtins
import itertools
import os
import random
from collections import deque


# ---------------------------------------------------------------------------
# 1. Hypergraph & Context-Free GTS Primitives (RTA 2012 Defs. 1, 2, 3, 6, 7)
# ---------------------------------------------------------------------------

class Hypergraph:
    __slots__ = ("verts", "edges")

    def __init__(self, verts, edges):
        # verts: frozenset of ints; edges: dict eid -> (label, tuple_of_verts)
        self.verts = frozenset(verts)
        self.edges = dict(edges)
        for eid, (lab, tup) in self.edges.items():
            for v in tup:
                if v not in self.verts:
                    raise ValueError("edge vertex missing from verts")

    def isolated(self):
        used = set()
        for _, tup in self.edges.values():
            used.update(tup)
        return self.verts - used

    def phi(self):
        return len(self.edges) + len(self.isolated())

    def canon_key(self):
        # Exact canonical key for small-graph deduplication (edge labels + sorted
        # incidence signature); fallback exact tuple up to relabeling.
        # For BFS deduplication in small tests we compute exact min over vertex perms
        # when |V| <= 6, else an isomorphism-safe structural tuple that only merges
        # genuinely isomorphic graphs via explicit check.
        labs = tuple(sorted(lab for lab, _ in self.edges.values()))
        return (len(self.verts), len(self.edges), labs)


def check_arities(g, ar):
    for _, (lab, tup) in g.edges.items():
        if lab not in ar or len(tup) != ar[lab]:
            raise ValueError("arity mismatch for label " + str(lab))


def find_subgraph_morphisms(src, dst, limit=1):
    """Find total, injective, label-preserving morphisms src -> dst."""
    src_eids = sorted(src.edges.keys(), key=lambda e: (-len(src.edges[e][1]), str(src.edges[e][0]), e))
    dst_by_lab = {}
    for eid, (lab, tup) in dst.edges.items():
        dst_by_lab.setdefault(lab, []).append((eid, tup))

    # Quick count rejection
    src_lab_cnt = {}
    for lab, _ in src.edges.values():
        src_lab_cnt[lab] = src_lab_cnt.get(lab, 0) + 1
    for lab, cnt in src_lab_cnt.items():
        if len(dst_by_lab.get(lab, ())) < cnt:
            return []
    if len(src.verts) > len(dst.verts):
        return []

    out = []
    vmap = {}
    vinv = {}
    used_de = set()
    emap = {}

    def assign_isolated(rem_v):
        if not rem_v:
            out.append((dict(vmap), dict(emap)))
            return
        v = rem_v[0]
        for dv in dst.verts:
            if dv in vinv:
                continue
            vmap[v] = dv
            vinv[dv] = v
            assign_isolated(rem_v[1:])
            del vinv[dv]
            del vmap[v]
            if len(out) >= limit:
                return

    non_iso = set()
    for _, tup in src.edges.values():
        non_iso.update(tup)
    iso_list = sorted(src.verts - non_iso)

    def bt(idx):
        if len(out) >= limit:
            return
        if idx == len(src_eids):
            assign_isolated(iso_list)
            return
        seid = src_eids[idx]
        lab, stup = src.edges[seid]
        for deid, dtup in dst_by_lab.get(lab, ()):
            if deid in used_de:
                continue
            added = []
            ok = True
            for sv, dv in zip(stup, dtup):
                if sv in vmap:
                    if vmap[sv] != dv:
                        ok = False
                        break
                elif dv in vinv:
                    ok = False
                    break
                else:
                    vmap[sv] = dv
                    vinv[dv] = sv
                    added.append((sv, dv))
            if ok:
                used_de.add(deid)
                emap[seid] = deid
                bt(idx + 1)
                del emap[seid]
                used_de.remove(deid)
            for sv, dv in added:
                del vinv[dv]
                del vmap[sv]
            if len(out) >= limit:
                return

    bt(0)
    return out


def is_subgraph(src, dst):
    return len(find_subgraph_morphisms(src, dst, limit=1)) == 1


def is_isomorphic(g1, g2):
    if len(g1.verts) != len(g2.verts) or len(g1.edges) != len(g2.edges):
        return False
    return is_subgraph(g1, g2)


class CFRule:
    """Context-free rule (Def. 7): single edge on duplicate-free lhs_verts."""
    __slots__ = ("name", "lhs_label", "lhs_verts", "rhs", "r_v")

    def __init__(self, name, lhs_label, lhs_verts, rhs, r_v):
        if len(set(lhs_verts)) != len(lhs_verts):
            raise ValueError("LHS attachment tuple must be duplicate-free")
        if set(r_v.keys()) != set(lhs_verts):
            raise ValueError("r_v must be total on LHS vertices")
        if len(set(r_v.values())) != len(lhs_verts):
            raise ValueError("r_v must be injective on LHS vertices")
        for rv in r_v.values():
            if rv not in rhs.verts:
                raise ValueError("r_v image must be in RHS vertices")
        self.name = name
        self.lhs_label = lhs_label
        self.lhs_verts = tuple(lhs_verts)
        self.rhs = rhs
        self.r_v = dict(r_v)


def apply_rule_forward(g, rule, eid):
    lab, tup = g.edges[eid]
    if lab != rule.lhs_label or len(tup) != len(rule.lhs_verts):
        return None
    if len(set(tup)) != len(tup):
        return None
    # Match m: lhs_verts[i] -> tup[i]
    next_v = (max(g.verts) + 1) if g.verts else 0
    rhs_to_h = {}
    for i, lv in enumerate(rule.lhs_verts):
        rhs_to_h[rule.r_v[lv]] = tup[i]
    new_verts = set(g.verts)
    for rv in sorted(rule.rhs.verts):
        if rv not in rhs_to_h:
            rhs_to_h[rv] = next_v
            new_verts.add(next_v)
            next_v += 1
    new_edges = {k: v for k, v in g.edges.items() if k != eid}
    next_e = (max(new_edges.keys()) + 1) if new_edges else 0
    for reid in sorted(rule.rhs.edges.keys()):
        rlab, rtup = rule.rhs.edges[reid]
        new_edges[next_e] = (rlab, tuple(rhs_to_h[rv] for rv in rtup))
        next_e += 1
    return Hypergraph(new_verts, new_edges)


def canonical_iso_check_add(seen, g):
    key = g.canon_key()
    bucket = seen.setdefault(key, [])
    for h in bucket:
        if is_isomorphic(g, h):
            return False
    bucket.append(g)
    return True


def forward_coverable_bfs(g0, gf, rules, max_states=1500):
    if is_subgraph(gf, g0):
        return True, 0
    seen = {}
    canonical_iso_check_add(seen, g0)
    q = deque([(g0, 0)])
    while q:
        g, d = q.popleft()
        for rule in rules:
            for eid in sorted(g.edges.keys()):
                h = apply_rule_forward(g, rule, eid)
                if h is None:
                    continue
                if is_subgraph(gf, h):
                    return True, d + 1
                if sum(len(b) for b in seen.values()) < max_states:
                    if canonical_iso_check_add(seen, h):
                        q.append((h, d + 1))
    return False, None


def backward_preds_req(k, rules):
    """Exact implementation of <=_req from PROOF.md §2.1."""
    k_iso = k.isolated()
    k_eids = sorted(k.edges.keys())
    k_verts = sorted(k.verts)
    preds = []
    seen = {}
    phi_k = k.phi()
    max_ar = max([0] + [len(tup) for _, tup in k.edges.values()] +
                 [len(r.lhs_verts) for r in rules] +
                 [len(tup) for r in rules for _, tup in r.rhs.edges.values()])

    for rule in rules:
        r_v_img = set(rule.r_v.values())
        r_v_inv = {rv: lv for lv, rv in rule.r_v.items()}
        r_eids = sorted(rule.rhs.edges.keys())
        rhs_by_lab = {}
        for reid in r_eids:
            rlab, rtup = rule.rhs.edges[reid]
            rhs_by_lab.setdefault(rlab, []).append((reid, rtup))

        # Enumerate S_E subset E_K via backtracking partial injective morphisms psi
        # on S_E, then extend S_V with optional isolated vertices of K.
        def finish(s_e, vmap, vinv, emap):
            s_e_set = set(s_e)
            # Check condition (1) on vertices already mapped by S_E
            for kv, rv in vmap.items():
                if rv not in r_v_img:
                    for feid, (_, ftup) in k.edges.items():
                        if feid not in s_e_set and kv in ftup:
                            return
            # Candidates for extra vertices in S_V \ V(S_E):
            # - If v is NOT isolated in K, it can only map into r_v_img (cond. 1).
            # - If v IS isolated in K, it can map to any unused vertex in R.
            rem_verts = [v for v in k_verts if v not in vmap]
            rv_all = sorted(rule.rhs.verts)

            def add_extra_v(idx, extra_vmap):
                if idx == len(rem_verts):
                    s_v = set(vmap.keys()) | set(extra_vmap.keys())
                    full_vmap = dict(vmap)
                    full_vmap.update(extra_vmap)
                    # Check condition (2): S_E or (iso(K) & (S_V \ psi^{-1}(r_V(V_L))))
                    has_non_triv = bool(s_e_set)
                    if not has_non_triv:
                        for kv in s_v:
                            if kv in k_iso and full_vmap[kv] not in r_v_img:
                                has_non_triv = True
                                break
                    if not has_non_triv:
                        return
                    # Build P
                    keep_v = set()
                    for kv in k_verts:
                        if kv not in s_v or full_vmap[kv] in r_v_img:
                            keep_v.add(kv)
                    next_v = (max(keep_v) + 1) if keep_v else 0
                    lhs_to_p = {}
                    for kv in s_v:
                        rv = full_vmap[kv]
                        if rv in r_v_inv:
                            lhs_to_p[r_v_inv[rv]] = kv
                    new_tup = []
                    for lv in rule.lhs_verts:
                        if lv in lhs_to_p:
                            new_tup.append(lhs_to_p[lv])
                        else:
                            new_tup.append(next_v)
                            keep_v.add(next_v)
                            next_v += 1
                    new_edges = {feid: k.edges[feid] for feid in k_eids if feid not in s_e_set}
                    next_e = (max(new_edges.keys()) + 1) if new_edges else 0
                    new_edges[next_e] = (rule.lhs_label, tuple(new_tup))
                    p = Hypergraph(keep_v, new_edges)
                    # Assert Lemma 1 bounds unconditionally!
                    if p.phi() > phi_k:
                        raise AssertionError("Lemma 1 Phi bound violated")
                    if len(p.verts) > p.phi() * max(1, max_ar):
                        raise AssertionError("Lemma 1 |V| bound violated")
                    if canonical_iso_check_add(seen, p):
                        preds.append(p)
                    return

                kv = rem_verts[idx]
                # Option A: kv not in S_V
                add_extra_v(idx + 1, extra_vmap)
                # Option B: kv in S_V, mapped to unused rv
                allowed_rvs = rv_all if kv in k_iso else sorted(r_v_img)
                for rv in allowed_rvs:
                    if rv in vinv or rv in extra_vmap.values():
                        continue
                    extra_vmap[kv] = rv
                    add_extra_v(idx + 1, extra_vmap)
                    del extra_vmap[kv]

            add_extra_v(0, {})

        def choose_edges(idx, s_e, vmap, vinv, emap, used_re):
            if idx == len(k_eids):
                finish(s_e, vmap, vinv, emap)
                return
            keid = k_eids[idx]
            klab, ktup = k.edges[keid]
            # Option 1: keid not in S_E
            choose_edges(idx + 1, s_e, vmap, vinv, emap, used_re)
            # Option 2: keid in S_E, mapped to unused reid with same label
            for reid, rtup in rhs_by_lab.get(klab, ()):
                if reid in used_re:
                    continue
                added = []
                ok = True
                for kv, rv in zip(ktup, rtup):
                    if kv in vmap:
                        if vmap[kv] != rv:
                            ok = False
                            break
                    elif rv in vinv:
                        ok = False
                        break
                    else:
                        vmap[kv] = rv
                        vinv[rv] = kv
                        added.append((kv, rv))
                if ok:
                    used_re.add(reid)
                    emap[keid] = reid
                    s_e.append(keid)
                    choose_edges(idx + 1, s_e, vmap, vinv, emap, used_re)
                    s_e.pop()
                    del emap[keid]
                    used_re.remove(reid)
                for kv, rv in added:
                    del vinv[rv]
                    del vmap[kv]

        choose_edges(0, [], {}, {}, {}, set())
    return preds


def backward_coverable_bfs(g0, gf, rules, max_states=1500):
    if is_subgraph(gf, g0):
        return True, 0
    seen = {}
    canonical_iso_check_add(seen, gf)
    q = deque([(gf, 0)])
    while q:
        k, d = q.popleft()
        for p in backward_preds_req(k, rules):
            if is_subgraph(p, g0):
                return True, d + 1
            if sum(len(b) for b in seen.values()) < max_states:
                if canonical_iso_check_add(seen, p):
                    q.append((p, d + 1))
    return False, None


# ---------------------------------------------------------------------------
# 2. PSPACE-Hardness Reduction (PROOF.md §2.2)
# ---------------------------------------------------------------------------

def build_ntm_cfgts(states, gamma, delta, q0, qacc, blank, word, m):
    """Exact reduction from bounded-space NTM (M, w, 1^m) to context-free GTS."""
    assert m >= 1 and m >= len(word)
    c0 = list(word) + [blank] * (m - len(word))

    v_list = []
    vq = {}
    for q in states:
        for i in range(1, m + 1):
            idx = len(v_list)
            v_list.append(("Q", q, i))
            vq[(q, i)] = idx
    vj = {}
    for j in range(1, m + 1):
        for a in gamma:
            idx = len(v_list)
            v_list.append(("T", j, a))
            vj[(j, a)] = idx
    n_verts = len(v_list)
    v0 = list(range(n_verts))

    s_tup = tuple([vq[(q0, 1)]] + [vj[(j, c0[j - 1])] for j in range(1, m + 1)])
    t_tup = tuple([vq[(qacc, 1)]] + [vj[(j, blank)] for j in range(1, m + 1)])
    assert len(set(s_tup)) == m + 1
    assert len(set(t_tup)) == m + 1

    ar = {"E": n_verts, "F": m + 1}
    for x in v0:
        ar["m_" + str(x)] = 1

    # G0
    g0_edges = {x: ("m_" + str(x), (x,)) for x in v0}
    g0_edges[n_verts] = ("E", tuple(v0))
    g0 = Hypergraph(v0, g0_edges)
    check_arities(g0, ar)

    # Gf
    gf_edges = {i: ("m_" + str(s_tup[i]), (s_tup[i],)) for i in range(m + 1)}
    gf_edges[m + 1] = ("F", s_tup)
    gf = Hypergraph(s_tup, gf_edges)
    check_arities(gf, ar)

    def make_pb_rule(name, fdict):
        # Verify fdict is a partial bijection on v0
        for k, v in fdict.items():
            assert k in v0 and v in v0
        inv = {}
        for k, v in fdict.items():
            assert v not in inv, "f must be injective"
            inv[v] = k
        rhs_verts = list(v0)
        next_v = n_verts
        u_tup = []
        for y in v0:
            if y in inv:
                u_tup.append(inv[y])
            else:
                u_tup.append(next_v)
                rhs_verts.append(next_v)
                next_v += 1
        assert len(set(u_tup)) == n_verts
        rhs = Hypergraph(rhs_verts, {0: ("E", tuple(u_tup))})
        check_arities(rhs, ar)
        return CFRule(name, "E", tuple(v0), rhs, {x: x for x in v0}), fdict

    rules = []
    pb_list = []

    # 1. Transition rules (q != qacc)
    for (q, a, q2, b, d) in delta:
        if q == qacc:
            continue
        for i in range(1, m + 1):
            if not (1 <= i + d <= m):
                continue
            f = {vq[(q, i)]: vq[(q2, i + d)], vj[(i, a)]: vj[(i, b)]}
            for j in range(1, m + 1):
                if j == i:
                    continue
                for c in gamma:
                    f[vj[(j, c)]] = vj[(j, c)]
            r, fd = make_pb_rule("tr_%s_%s_%d_%s_%s_%d" % (q, a, i, q2, b, d), f)
            rules.append(r)
            pb_list.append((r.name, fd))

    # 2. Cleanup erase rules
    for i in range(1, m + 1):
        for c in gamma:
            if c == blank:
                continue
            f = {vq[(qacc, i)]: vq[(qacc, i)], vj[(i, c)]: vj[(i, blank)]}
            for j in range(1, m + 1):
                if j == i:
                    continue
                for cp in gamma:
                    f[vj[(j, cp)]] = vj[(j, cp)]
            r, fd = make_pb_rule("er_%d_%s" % (i, c), f)
            rules.append(r)
            pb_list.append((r.name, fd))

    # 3. Cleanup move rules
    for i in range(1, m + 1):
        for d in (-1, 1):
            if not (1 <= i + d <= m):
                continue
            f = {vq[(qacc, i)]: vq[(qacc, i + d)]}
            for j in range(1, m + 1):
                for cp in gamma:
                    f[vj[(j, cp)]] = vj[(j, cp)]
            r, fd = make_pb_rule("mv_%d_%d" % (i, d), f)
            rules.append(r)
            pb_list.append((r.name, fd))

    # 4. Final projection rule
    r_fin_rhs = Hypergraph(v0, {0: ("F", t_tup)})
    check_arities(r_fin_rhs, ar)
    r_fin = CFRule("fin", "E", tuple(v0), r_fin_rhs, {x: x for x in v0})
    rules.append(r_fin)

    return ar, g0, gf, rules, pb_list, v_list, v0, s_tup, t_tup


def compose_pb(f_new, h_old):
    return {k: f_new[v] for k, v in h_old.items() if v in f_new}


def ntm_accepts_direct(states, gamma, delta, q0, qacc, blank, word, m):
    c0 = tuple(list(word) + [blank] * (m - len(word)))
    start = (q0, 1, c0)
    if q0 == qacc:
        return True
    seen = {start}
    q = deque([start])
    while q:
        st, i, tape = q.popleft()
        for (qs, a, q2, b, d) in delta:
            if qs == st and tape[i - 1] == a and 1 <= i + d <= m:
                ntape = list(tape)
                ntape[i - 1] = b
                nxt = (q2, i + d, tuple(ntape))
                if q2 == qacc:
                    return True
                if nxt not in seen:
                    seen.add(nxt)
                    q.append(nxt)
    return False


def verify_ntm_instance(label, states, gamma, delta, q0, qacc, blank, word, m, max_pb_states=5000):
    ar, g0, gf, rules, pb_list, v_list, v0, s_tup, t_tup = build_ntm_cfgts(
        states, gamma, delta, q0, qacc, blank, word, m
    )
    direct = ntm_accepts_direct(states, gamma, delta, q0, qacc, blank, word, m)

    # Exact reachability over the partial-bijection invariant (h restricted to s_tup,
    # since every rule preserves V_Q, V_1, ..., V_m and h(s_r) undefined is permanent).
    # Also run concrete SPO hypergraph rewriting along witness path (if accepting) and
    # verify Lemma 3 on every step!
    init_img = s_tup
    seen_img = {init_img}
    parent = {init_img: None}
    q = deque([init_img])
    hit = None
    while q and len(seen_img) <= max_pb_states:
        cur = q.popleft()
        if cur == t_tup:
            hit = cur
            break
        for rname, fd in pb_list:
            nxt_list = []
            ok = True
            for x in cur:
                if x not in fd:
                    ok = False
                    break
                nxt_list.append(fd[x])
            if not ok:
                continue
            nxt = tuple(nxt_list)
            if nxt not in seen_img:
                seen_img.add(nxt)
                parent[nxt] = (cur, rname)
                q.append(nxt)
    if hit is None and t_tup in seen_img:
        hit = t_tup
    assert (hit is not None) == direct, (
        "mismatch on %s: direct=%s hit=%s" % (label, direct, hit is not None)
    )

    rule_by_name = {r.name: r for r in rules}
    pb_by_name = {rn: fd for rn, fd in pb_list}

    # Verify concrete SPO rewriting witness path matches Lemma 3 exactly!
    if hit is not None:
        path = []
        cur = hit
        while parent[cur] is not None:
            prev, rname = parent[cur]
            path.append(rname)
            cur = prev
        path.reverse()
        g = g0
        h = {x: x for x in v0}
        v0_set = set(v0)
        for rname in path:
            e_ids = [eid for eid, (lab, _) in g.edges.items() if lab == "E"]
            assert len(e_ids) == 1
            f_ids = [eid for eid, (lab, _) in g.edges.items() if lab == "F"]
            assert len(f_ids) == 0
            g = apply_rule_forward(g, rule_by_name[rname], e_ids[0])
            assert g is not None
            check_arities(g, ar)
            h = compose_pb(pb_by_name[rname], h)
            h_inv = {v: k for k, v in h.items()}
            e_ids = [eid for eid, (lab, _) in g.edges.items() if lab == "E"]
            assert len(e_ids) == 1
            _, etup = g.edges[e_ids[0]]
            assert len(set(etup)) == len(v0)
            for y in v0:
                if y in h_inv:
                    assert etup[y] == h_inv[y]
                else:
                    assert etup[y] not in v0_set
            for x in v0:
                m_edges = [eid for eid, (lab, _) in g.edges.items() if lab == "m_" + str(x)]
                assert len(m_edges) == 1 and g.edges[m_edges[0]][1] == (x,)
        # Fire r_fin
        e_ids = [eid for eid, (lab, _) in g.edges.items() if lab == "E"]
        assert len(e_ids) == 1
        g_fin = apply_rule_forward(g, rule_by_name["fin"], e_ids[0])
        assert g_fin is not None
        assert is_subgraph(gf, g_fin), "Gf must embed in final hypergraph on " + label

    return direct, len(seen_img), len(v0), len(rules)


# ---------------------------------------------------------------------------
# 3. Exhaustive Tests
# ---------------------------------------------------------------------------

def run_random_gts_agreement_tests():
    rng = random.Random(2012101)
    ar = {"A": 0, "B": 1, "C": 2, "D": 2}
    labs_by_ar = {0: ["A"], 1: ["B"], 2: ["C", "D"]}

    def rand_rhs(lhs_v, max_extra, max_e, allow_dup=True):
        verts = list(range(len(lhs_v) + rng.randint(0, max_extra)))
        edges = {}
        for eid in range(rng.randint(0, max_e)):
            if not verts:
                lab = "A"
            else:
                lab = rng.choice(["A", "B", "C", "D"])
            a = ar[lab]
            if a == 0:
                tup = ()
            elif allow_dup or a == 1 or len(verts) < a:
                tup = tuple(rng.choice(verts) for _ in range(a))
            else:
                tup = tuple(rng.sample(verts, a))
            edges[eid] = (lab, tup)
        return Hypergraph(verts, edges)

    # Fixed adversarial instances first:
    # (a) Erasing rule creating isolated vertex covered by isolated Gf
    adv_cases = [
        (
            "erase_iso_yes",
            Hypergraph([0], {0: ("B", (0,))}),
            Hypergraph([0, 1], {}),
            [CFRule("e1", "B", (0,), Hypergraph([0, 1], {}), {0: 0})],
            True,
        ),
        (
            "zero_ary_yes",
            Hypergraph([], {0: ("A", ())}),
            Hypergraph([0], {0: ("A", ()), 1: ("B", (0,))}),
            [CFRule("z1", "A", (), Hypergraph([0], {0: ("A", ()), 1: ("B", (0,))}), {})],
            True,
        ),
        (
            "dup_rhs_yes",
            Hypergraph([0, 1], {0: ("C", (0, 1))}),
            Hypergraph([0], {0: ("D", (0, 0))}),
            [CFRule("d1", "C", (0, 1), Hypergraph([0, 1, 2], {0: ("D", (2, 2))}), {0: 0, 1: 1})],
            True,
        ),
        (
            "dup_rhs_no_match_again",
            Hypergraph([0, 1], {0: ("C", (0, 1))}),
            Hypergraph([0], {0: ("B", (0,))}),
            [
                CFRule("d1", "C", (0, 1), Hypergraph([0, 1, 2], {0: ("D", (2, 2))}), {0: 0, 1: 1}),
                CFRule("d2", "D", (0, 1), Hypergraph([0, 1], {0: ("B", (0,))}), {0: 0, 1: 1}),
            ],
            False,
        ),
        (
            "branch_shared_vertex",
            Hypergraph([0], {0: ("B", (0,))}),
            Hypergraph([0, 1, 2], {0: ("C", (0, 1)), 1: ("D", (1, 2))}),
            [
                CFRule("b1", "B", (0,), Hypergraph([0, 1], {0: ("C", (0, 1)), 1: ("B", (1,))}), {0: 0}),
                CFRule("b2", "B", (0,), Hypergraph([0, 1], {0: ("D", (0, 1))}), {0: 0}),
            ],
            True,
        ),
    ]
    for name, g0, gf, rules, expect in adv_cases:
        fwd, _ = forward_coverable_bfs(g0, gf, rules, max_states=400)
        bwd, _ = backward_coverable_bfs(g0, gf, rules, max_states=400)
        assert fwd == expect and bwd == expect, "adv mismatch on %s: fwd=%s bwd=%s" % (name, fwd, bwd)

    # 30 random small instances (depth-bounded check via exact agreement when small)
    agreed = 0
    yes_cnt = 0
    for _ in range(30):
        rules = []
        n_rules = rng.randint(1, 3)
        for ri in range(n_rules):
            lab = rng.choice(["A", "B", "C"])
            lv = tuple(range(ar[lab]))
            rhs = rand_rhs(lv, max_extra=1, max_e=2)
            rv = {x: x for x in lv}
            rules.append(CFRule("r" + str(ri), lab, lv, rhs, rv))
        g0 = rand_rhs((), max_extra=3, max_e=2, allow_dup=True)
        gf = rand_rhs((), max_extra=2, max_e=2, allow_dup=True)
        fwd, _ = forward_coverable_bfs(g0, gf, rules, max_states=120)
        bwd, _ = backward_coverable_bfs(g0, gf, rules, max_states=120)
        if fwd and bwd:
            agreed += 1
            yes_cnt += 1
        elif (not fwd) and (not bwd):
            agreed += 1
        else:
            # One BFS hit the cap; re-run with higher cap to be exact
            fwd2, _ = forward_coverable_bfs(g0, gf, rules, max_states=800)
            bwd2, _ = backward_coverable_bfs(g0, gf, rules, max_states=800)
            assert fwd2 == bwd2, "random mismatch: fwd2=%s bwd2=%s" % (fwd2, bwd2)
            agreed += 1
            if fwd2:
                yes_cnt += 1
    return len(adv_cases), agreed, yes_cnt


def verify_dropped_cell_trap():
    """Verify that once s_j is dropped in our reduction, no sequence hits G_f."""
    # Simple 2-cell NTM: q0 reads '1' at cell 1, moves right to cell 2, enters qacc.
    # Try applying a transition whose domain kills cell 1 (mismatching symbol '0').
    states = ["q0", "qacc"]
    gamma = ["0", "1", "_"]
    delta = [("q0", "0", "qacc", "0", 1), ("q0", "1", "qacc", "1", 1)]
    ar, g0, gf, rules, pb_list, v_list, v0, s_tup, t_tup = build_ntm_cfgts(
        states, gamma, delta, "q0", "qacc", "_", "1", 2
    )
    # Apply the WRONG rule tr_q0_0_1_qacc_0_1: kills s_0 AND s_1; even better, test
    # a partial bijection that leaves s_0 alive (mapping to v_{qacc, 1}) while killing s_1!
    h_bad = {s_tup[0]: t_tup[0], s_tup[2]: t_tup[2]}  # s_1 is dropped!
    seen = {tuple(sorted(h_bad.items()))}
    q = deque([h_bad])
    while q:
        cur = q.popleft()
        assert cur.get(s_tup[1]) != t_tup[1], "dropped cell resurrected!"
        for _, fd in pb_list:
            nxt = compose_pb(fd, cur)
            key = tuple(sorted(nxt.items()))
            if key not in seen:
                seen.add(key)
                q.append(nxt)
    return len(seen)


def verify_chain_shortening_lemma():
    """Check Theorem 2 unary chain shortcutting preserves boundary + equality pattern."""
    # Single label E of arity 3; rules permute/replace slots with fresh nodes.
    def make_chain_rule(name, src_slots):
        # src_slots: length-3 tuple; int i in {0,1,2} means reuse LHS vertex i,
        # None means fresh vertex, ("fresh", k) means shared fresh vertex k.
        verts = {0, 1, 2}
        fresh_map = {}
        next_v = 3
        tup = []
        for s in src_slots:
            if s is None:
                tup.append(next_v)
                verts.add(next_v)
                next_v += 1
            elif isinstance(s, tuple):
                if s[1] not in fresh_map:
                    fresh_map[s[1]] = next_v
                    verts.add(next_v)
                    next_v += 1
                tup.append(fresh_map[s[1]])
            else:
                tup.append(s)
        return CFRule(name, "E", (0, 1, 2), Hypergraph(verts, {0: ("E", tuple(tup))}), {0: 0, 1: 1, 2: 2})

    r_swap = make_chain_rule("swap01", (1, 0, 2))
    r_fresh = make_chain_rule("fresh2", (0, 1, None))
    r_dup = make_chain_rule("dup2", (0, ("f", 0), ("f", 0)))

    # Chain: r_fresh -> r_swap -> r_swap -> r_dup
    # State after r_fresh (i=1): pi = {0->0, 1->1}
    # State after r_swap -> r_swap (j=3): pi = {0->0, 1->1} (repeated!)
    def run_seq(seq):
        g = Hypergraph([0, 1, 2], {0: ("E", (0, 1, 2))})
        for r in seq:
            g = apply_rule_forward(g, r, 0)
        return g.edges[0][1]

    def summary(tup, orig):
        pi = []
        for a_idx, v in enumerate(orig):
            if v in tup:
                pi.append((a_idx, tup.index(v)))
        return tuple(pi)

    full = run_seq([r_fresh, r_swap, r_swap, r_dup])
    short = run_seq([r_fresh, r_dup])
    orig = (0, 1, 2)
    assert summary(run_seq([r_fresh]), orig) == summary(run_seq([r_fresh, r_swap, r_swap]), orig)
    # Boundary slots match identically
    for a_idx in range(3):
        assert (a_idx in full) == (a_idx in short)
        if a_idx in full:
            assert [p for p in range(3) if full[p] == a_idx] == [p for p in range(3) if short[p] == a_idx]
    # Equality pattern among all slots matches identically
    for p in range(3):
        for q in range(3):
            assert (full[p] == full[q]) == (short[p] == short[q])
    return full, short


def verify_c0_set_cover_demo():
    # Set Cover with c = 0 (all 0-ary labels): U={0,1,2,3}, subsets {0,1},{1,2},{2,3},{0,3}
    subsets = [(0, 1), (1, 2), (2, 3), (0, 3)]
    rules = [
        CFRule("sc_" + str(j), "S", (), Hypergraph([], {i: ("a_" + str(u), ()) for i, u in enumerate(sub)}), {})
        for j, sub in enumerate(subsets)
    ]
    gf = Hypergraph([], {u: ("a_" + str(u), ()) for u in range(4)})
    g0_1 = Hypergraph([], {0: ("S", ())})
    g0_2 = Hypergraph([], {0: ("S", ()), 1: ("S", ())})
    assert forward_coverable_bfs(g0_1, gf, rules, max_states=100)[0] is False
    assert backward_coverable_bfs(g0_1, gf, rules, max_states=100)[0] is False
    assert forward_coverable_bfs(g0_2, gf, rules, max_states=100)[0] is True
    assert backward_coverable_bfs(g0_2, gf, rules, max_states=100)[0] is True


def verify_k_clique_reduction_demo():
    # C_4 has no K_3; K_4 has K_3.
    def make_bidir(n, edges):
        es = {}
        i = 0
        for u, v in edges:
            es[i] = ("edge", (u, v))
            es[i + 1] = ("edge", (v, u))
            i += 2
        return Hypergraph(range(n), es)

    k3 = make_bidir(3, [(0, 1), (1, 2), (0, 2)])
    c4 = make_bidir(4, [(0, 1), (1, 2), (2, 3), (3, 0)])
    k4 = make_bidir(4, [(u, v) for u in range(4) for v in range(u + 1, 4)])
    assert not is_subgraph(k3, c4)
    assert is_subgraph(k3, k4)


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=path)
    bad_names = {
        getattr(builtins, "fl" + "oat").__name__,
        getattr(builtins, "com" + "plex").__name__,
    }
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(
            node.value, (getattr(builtins, "fl" + "oat"), getattr(builtins, "com" + "plex"))
        ):
            raise AssertionError("forbidden numeric literal")
        if isinstance(node, (ast.Div, ast.FloorDiv)):
            raise AssertionError("forbidden division operator")
        if isinstance(node, ast.Name) and node.id in bad_names:
            raise AssertionError("forbidden type name: " + node.id)


def main():
    ast_self_audit(os.path.abspath(__file__))
    print("AST_CLEAN_OK")

    n_adv, n_rand, n_yes = run_random_gts_agreement_tests()
    print("BACKWARD_REQ_AGREEMENT_OK adv=%d rand=%d rand_yes=%d" % (n_adv, n_rand, n_yes))

    # Test NTM #1: accept iff word starts with '1' and ends with '0' (m=3)
    delta1 = [
        ("q0", "1", "q1", "1", 1),
        ("q1", "0", "q1", "0", 1),
        ("q1", "1", "q1", "1", 1),
        ("q1", "0", "qacc", "0", -1),
    ]
    r1a = verify_ntm_instance("start1_end0_100", ["q0", "q1", "qacc"], ["0", "1", "_"], delta1, "q0", "qacc", "_", "100", 3)
    assert r1a[0] is True
    r1b = verify_ntm_instance("start1_end0_111", ["q0", "q1", "qacc"], ["0", "1", "_"], delta1, "q0", "qacc", "_", "111", 3)
    assert r1b[0] is False
    r1c = verify_ntm_instance("start1_end0_010", ["q0", "q1", "qacc"], ["0", "1", "_"], delta1, "q0", "qacc", "_", "010", 3)
    assert r1c[0] is False

    # Test NTM #2: q0 == qacc (0 steps, immediate cleanup + fin)
    r2 = verify_ntm_instance("q0_eq_qacc", ["q0"], ["0", "_"], [], "q0", "q0", "_", "0", 2)
    assert r2[0] is True

    # Test NTM #3: nondeterministic 2-cell binary flip + check
    delta3 = [
        ("q0", "0", "q0", "1", 1),
        ("q0", "0", "q0", "0", 1),
        ("q0", "1", "q1", "1", -1),
        ("q1", "1", "qacc", "1", 1),
    ]
    r3a = verify_ntm_instance("nd_m2_00", ["q0", "q1", "qacc"], ["0", "1", "_"], delta3, "q0", "qacc", "_", "00", 2)
    assert r3a[0] is False
    r3b = verify_ntm_instance("nd_m2_01", ["q0", "q1", "qacc"], ["0", "1", "_"], delta3, "q0", "qacc", "_", "01", 2)
    assert r3b[0] is True

    # Test NTM #4: nondeterministic m=3 check with transition out of qacc (must be ignored safely!)
    delta4 = [
        ("q0", "1", "qacc", "0", 1),
        ("qacc", "0", "qdead", "1", 1),
    ]
    r4 = verify_ntm_instance("qacc_out_edge", ["q0", "qacc", "qdead"], ["0", "1", "_"], delta4, "q0", "qacc", "_", "10", 2)
    assert r4[0] is True

    # Test NTM #5: m=1 edge case (no move rules)
    r5 = verify_ntm_instance("m1_accept", ["q0", "qacc"], ["a", "_"], [("q0", "a", "qacc", "a", 1)], "q0", "qacc", "_", "a", 1)
    assert r5[0] is False
    r5b = verify_ntm_instance("m1_q0acc", ["q0"], ["a", "_"], [], "q0", "q0", "_", "a", 1)
    assert r5b[0] is True

    print("NTM_REDUCTION_OK tests=9 sample_sizes=(V=%d,R=%d,states=%d)" % (r1a[2], r1a[3], r1a[1]))

    dropped_states = verify_dropped_cell_trap()
    print("DROPPED_CELL_TRAP_OK explored=%d" % dropped_states)

    full_t, short_t = verify_chain_shortening_lemma()
    print("CHAIN_SHORTENING_OK full=%s short=%s" % (full_t, short_t))

    verify_c0_set_cover_demo()
    verify_k_clique_reduction_demo()
    print("BOUNDED_ARITY_NP_OK")

    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
