#!/usr/bin/env python3
"""Exact pure-stdlib verification for Woeginger Open Problem 4.6 (SCSE is Delta_2^p-complete).

Zero floats, zero complex, zero ast.Div, zero ast.Pow, zero pow() calls.
Suites:
  1. Brute-force SCSE vs Canonical Clique-Number Peeling Theorem (Theorem 1)
     on 2,000 pseudorandom graphs (n=4..7), plus P_2..P_6, C_4..C_7, and
     Unique Size Vector verification.
  2. Exact Garey-Johnson OR-triangle (Lemma 3) and 4-literal / k-literal
     clause gadget (Corollary 1) verification over all colorings/assignments.
  3. End-to-end exact peeling verification of the ACTUAL 3-CNF SNSAT -> SCSE
     reduction (using real Garey-Johnson OR-triangle clause gadgets, NOT a
     truth-table shortcut) on L=1 (6 instances), L=2 (8 instances), and
     L=3 (6 instances), checking exact omega, exact U_q size = 3*omega,
     exact K_1 polynomial size bound, and FULL global cross-layer soundness
     using true-twin-collapsed exact branch-and-bound with admissible
     independent-set-coloring upper bound.
  4. Leftover component cleanup verification (K_3 -> K_2 -> K_1 on YES,
     isolated P_3 component of odd size 3 at omega=2 on NO) plus AST self-audit.
"""

import ast
import inspect
import sys


# ---------------------------------------------------------------------------
# Basic undirected graph
# ---------------------------------------------------------------------------

class Graph:
    def __init__(self):
        self.v2i = {}
        self.i2v = []
        self.adj = []

    def add_v(self, name):
        idx = self.v2i.get(name)
        if idx is None:
            idx = len(self.i2v)
            self.v2i[name] = idx
            self.i2v.append(name)
            self.adj.append(set())
        return idx

    def add_e(self, u, v):
        if u == v:
            return
        i = self.add_v(u)
        j = self.add_v(v)
        self.adj[i].add(j)
        self.adj[j].add(i)

    def n(self):
        return len(self.i2v)


# ---------------------------------------------------------------------------
# Suite 1: Brute-force SCSE vs Canonical Peeling (Theorem 1)
# ---------------------------------------------------------------------------

def is_clique_mask(adj_masks, mask):
    m = mask
    while m:
        lb = m & -m
        u = lb.bit_length() - 1
        if (adj_masks[u] & (mask ^ lb)) != (mask ^ lb):
            return False
        m ^= lb
    return True


def all_clique_masks(adj_masks, n):
    res = []

    def rec(cur, cand):
        if cur:
            res.append(cur)
        m = cand
        while m:
            lb = m & -m
            u = lb.bit_length() - 1
            m ^= lb
            rec(cur | lb, m & adj_masks[u])

    rec(0, (1 << n) - 1)
    return res


def brute_force_scse(adj_masks, n):
    """Return (has_scs, set_of_size_vectors_of_all_scs_partitions)."""
    if n == 0:
        return True, {()}
    cliques = all_clique_masks(adj_masks, n)
    clique_sizes = [(c, c.bit_count()) for c in cliques]
    full = (1 << n) - 1
    size_vectors = set()
    found = [False]

    def check_scs(parts):
        # part_size[v]
        ps = [0] * n
        for p in parts:
            sz = p.bit_count()
            m = p
            while m:
                lb = m & -m
                ps[lb.bit_length() - 1] = sz
                m ^= lb
        for c, csz in clique_sizes:
            strict = False
            ok = True
            m = c
            while m:
                lb = m & -m
                u = lb.bit_length() - 1
                if csz < ps[u]:
                    ok = False
                    break
                if csz > ps[u]:
                    strict = True
                m ^= lb
            if ok and strict:
                return False
        size_vectors.add(tuple(ps))
        return True

    def gen_parts(rem, parts):
        if rem == 0:
            if check_scs(parts):
                found[0] = True
            return
        lb = rem & -rem
        first = lb.bit_length() - 1
        rest = rem ^ lb
        # Choose subset of rest adjacent to first forming a clique
        cand = rest & adj_masks[first]

        def pick(cur, c_rem):
            parts.append(cur)
            gen_parts(rem ^ cur, parts)
            parts.pop()
            m = c_rem
            while m:
                b = m & -m
                u = b.bit_length() - 1
                m ^= b
                pick(cur | b, m & adj_masks[u])

        pick(lb, cand)

    gen_parts(full, [])
    return found[0], size_vectors


def exact_peel_scse_small(adj_masks, n):
    """Canonical clique-number peeling on small bitmask graph."""
    alive = (1 << n) - 1
    size_vec = [0] * n
    layers = 0
    while alive:
        layers += 1
        # Find omega(G[alive]) and U = {v in alive : omega(v) = k}
        best_k = 0
        u_mask = 0
        verts = []
        m = alive
        while m:
            lb = m & -m
            verts.append(lb.bit_length() - 1)
            m ^= lb

        def bb(cur, sz, cand):
            nonlocal best_k, u_mask
            if sz + cand.bit_count() < best_k:
                return
            if cand == 0:
                if sz > best_k:
                    best_k = sz
                    u_mask = cur
                elif sz == best_k:
                    u_mask |= cur
                return
            lb = cand & -cand
            u = lb.bit_length() - 1
            bb(cur | lb, sz + 1, cand & adj_masks[u])
            bb(cur, sz, cand ^ lb)

        bb(0, 0, alive)
        u_sz = u_mask.bit_count()
        if u_sz % best_k != 0:
            return False, None, layers
        # Check partitionability of G[u_mask] into disjoint best_k-cliques
        def can_part(rem):
            if rem == 0:
                return True
            lb = rem & -rem
            first = lb.bit_length() - 1
            cand = (rem ^ lb) & adj_masks[first]
            need = best_k - 1
            if cand.bit_count() < need:
                return False

            def pick_k(cur, c_rem, left):
                if left == 0:
                    return can_part(rem ^ cur)
                if c_rem.bit_count() < left:
                    return False
                mm = c_rem
                while mm:
                    b = mm & -mm
                    u = b.bit_length() - 1
                    mm ^= b
                    if pick_k(cur | b, mm & adj_masks[u], left - 1):
                        return True
                return False

            return pick_k(lb, cand, need)

        if not can_part(u_mask):
            return False, None, layers
        mm = u_mask
        while mm:
            lb = mm & -mm
            size_vec[lb.bit_length() - 1] = best_k
            mm ^= lb
        alive ^= u_mask
    return True, tuple(size_vec), layers


def lcg_next(state):
    return (1103515245 * state + 12345) & 0x7FFFFFFF


def run_suite_1():
    # Paths P_2..P_6 and Cycles C_4..C_7
    for n in range(2, 7):
        am = [0] * n
        for i in range(n - 1):
            am[i] |= 1 << (i + 1)
            am[i + 1] |= 1 << i
        bf, svs = brute_force_scse(am, n)
        pl, sv, _ = exact_peel_scse_small(am, n)
        assert bf == (n % 2 == 0) and pl == bf, ("P", n, bf, pl)
        if bf:
            assert svs == {sv}, ("P sv", n, svs, sv)
    for n in range(4, 8):
        am = [0] * n
        for i in range(n):
            j = (i + 1) % n
            am[i] |= 1 << j
            am[j] |= 1 << i
        bf, svs = brute_force_scse(am, n)
        pl, sv, _ = exact_peel_scse_small(am, n)
        assert bf == (n % 2 == 0) and pl == bf, ("C", n, bf, pl)
        if bf:
            assert svs == {sv}, ("C sv", n, svs, sv)

    state = 12122236
    yes_cnt = 0
    no_cnt = 0
    multi_layer_yes = 0
    total = 2000
    for trial in range(total):
        state = lcg_next(state)
        n = 4 + (state % 4)  # 4, 5, 6, 7
        state = lcg_next(state)
        # Vary density across 20%..80%
        thresh = 20 + (state % 61)
        am = [0] * n
        for i in range(n):
            for j in range(i + 1, n):
                state = lcg_next(state)
                if (state % 100) < thresh:
                    am[i] |= 1 << j
                    am[j] |= 1 << i
        bf, svs = brute_force_scse(am, n)
        pl, sv, layers = exact_peel_scse_small(am, n)
        assert bf == pl, (trial, n, am, bf, pl)
        if bf:
            yes_cnt += 1
            if layers >= 2:
                multi_layer_yes += 1
            assert len(svs) == 1 and svs == {sv}, (trial, n, svs, sv)
        else:
            no_cnt += 1
    print(
        f"SUITE 1 PASS: {total}/{total} random graphs (n=4..7) + P_2..P_6 + C_4..C_7 "
        f"match (yes={yes_cnt}, multi_layer_yes={multi_layer_yes}, no={no_cnt}); "
        f"unique size vector holds on 100% of YES graphs"
    )


# ---------------------------------------------------------------------------
# Suite 2: Garey-Johnson OR-triangle (Lemma 3) and Clause Gadget (Corollary 1)
# ---------------------------------------------------------------------------

def is_proper_3col(verts, edges, col):
    for u, v in edges:
        if col[u] == col[v]:
            return False
    return True


def run_suite_2():
    # 1. Single OR-triangle (a,b,d) with T=0, F=1, B=2
    verts = ["T", "F", "B", "x", "y", "a", "b", "d"]
    edges = [
        ("T", "F"), ("T", "B"), ("F", "B"),
        ("x", "B"), ("y", "B"),
        ("a", "b"), ("a", "d"), ("b", "d"),
        ("a", "x"), ("b", "y"), ("d", "B"),
    ]
    for cx in (0, 1):
        for cy in (0, 1):
            d_vals = set()
            for ca in range(3):
                for cb in range(3):
                    for cd in range(3):
                        col = {"T": 0, "F": 1, "B": 2, "x": cx, "y": cy, "a": ca, "b": cb, "d": cd}
                        if is_proper_3col(verts, edges, col):
                            d_vals.add(cd)
            if cx == 1 and cy == 1:
                assert d_vals == {1}, (cx, cy, d_vals)
            else:
                assert 0 in d_vals and 2 not in d_vals, (cx, cy, d_vals)

    # 2. Clause gadgets for k = 0, 1, 2, 3 literals + bypass s
    for k in range(4):
        lits = [f"l{i}" for i in range(k)]
        cverts = ["T", "F", "B", "s"] + lits
        cedges = [("T", "F"), ("T", "B"), ("F", "B"), ("s", "B")]
        for lv in lits:
            cedges.append((lv, "B"))
        aux = []
        if k == 0:
            cedges.append(("s", "F"))
        else:
            cur = lits[0]
            for idx in range(1, k):
                nxt = lits[idx]
                a, b, d = f"a{idx}", f"b{idx}", f"d{idx}"
                aux.extend([a, b, d])
                cedges.extend([(a, b), (a, d), (b, d), (a, cur), (b, nxt), (d, "B")])
                cur = d
            a, b, d = "as", "bs", "ds"
            aux.extend([a, b, d])
            cedges.extend([(a, b), (a, d), (b, d), (a, cur), (b, "s"), (d, "B"), (d, "F")])
        cverts.extend(aux)

        def can_extend(fixed):
            def dfs(pos, col):
                if pos == len(aux):
                    return is_proper_3col(cverts, cedges, col)
                v = aux[pos]
                for c in (0, 1, 2):
                    ok = True
                    for u, w in cedges:
                        if u == v and w in col and col[w] == c:
                            ok = False
                            break
                        if w == v and u in col and col[u] == c:
                            ok = False
                            break
                    if ok:
                        col[v] = c
                        if dfs(pos + 1, col):
                            return True
                        del col[v]
                return False

            return dfs(0, dict(fixed))

        for mask in range(1 << k):
            for cs in (0, 1):
                fixed = {"T": 0, "F": 1, "B": 2, "s": cs}
                any_true = False
                for i in range(k):
                    c = (mask >> i) & 1
                    fixed[lits[i]] = c
                    if c == 0:
                        any_true = True
                got = can_extend(fixed)
                if cs == 1:
                    expected = (k >= 1 and any_true)
                else:
                    expected = True
                assert got == expected, (k, mask, cs, got, expected)
    print("SUITE 2 PASS: OR-triangle (4/4 inputs) + Clause gadgets k=0..3 (30/30 (lits,s) pairs) exact")


# ---------------------------------------------------------------------------
# Suite 3 & 4: Actual 3-CNF SNSAT -> SCSE Reduction & Exact Global Peeling
# ---------------------------------------------------------------------------

def preprocess_cnf(clauses):
    """Drop tautologies, deduplicate literals inside each clause."""
    out = []
    for cl in clauses:
        seen = {}
        taut = False
        dedup = []
        for kind, idx, neg in cl:
            key = (kind, idx)
            if key in seen:
                if seen[key] != neg:
                    taut = True
                    break
                continue
            seen[key] = neg
            dedup.append((kind, idx, neg))
        if not taut:
            out.append(dedup)
    return out


def eval_snsat(inst):
    """inst = list of (num_z_vars, raw_clauses). Literal = ('x'|'z', idx, is_neg)."""
    xs = []
    for t, (nz, raw_cls) in enumerate(inst):
        cls = preprocess_cnf(raw_cls)
        sat = False
        for mask in range(1 << nz):
            ok = True
            for cl in cls:
                cl_sat = False
                for kind, idx, neg in cl:
                    if kind == "x":
                        assert 0 <= idx < t
                        val = xs[idx]
                    else:
                        assert 0 <= idx < nz
                        val = (mask >> idx) & 1
                    if neg:
                        val = 1 - val
                    if val == 1:
                        cl_sat = True
                        break
                if not cl_sat:
                    ok = False
                    break
            if ok:
                sat = True
                break
        xs.append(1 if sat else 0)
    return xs


def add_weighted_h3(G, prefix, verts, edges_g0, weights, ext_verts, no_edges):
    reps = {}
    for v in verts:
        if v in ext_verts:
            reps[v] = ext_verts[v]
        else:
            w = weights[v]
            reps[v] = [[f"{prefix}:{v}:{c}:{k}" for k in range(w)] for c in range(3)]
            for c in range(3):
                for nm in reps[v][c]:
                    G.add_v(nm)
    # Clique inside each block
    for v in verts:
        for c in range(3):
            lst = reps[v][c]
            for i in range(len(lst)):
                for j in range(i + 1, len(lst)):
                    G.add_e(lst[i], lst[j])
    es = {frozenset(e) for e in edges_g0}
    ne = {frozenset(e) for e in no_edges}
    for i in range(len(verts)):
        u = verts[i]
        for j in range(i + 1, len(verts)):
            v = verts[j]
            pair = frozenset((u, v))
            if pair in ne:
                continue
            conf = pair in es
            for c1 in range(3):
                for c2 in range(3):
                    if (not conf) or (c1 != c2):
                        for a in reps[u][c1]:
                            for b in reps[v][c2]:
                                G.add_e(a, b)
    return reps


def add_relay(G, prefix, w_in, u_in, w_b, is_first):
    z = [[f"{prefix}:z:{c}:{k}" for k in range(4)] for c in range(3)]
    w_out = [[f"{prefix}:wo:{c}:{k}" for k in range(2)] for c in range(3)]
    y = [[f"{prefix}:y:{c}:{k}" for k in range(4)] for c in range(3)]
    u_out = [[f"{prefix}:uo:{c}:{k}" for k in range(2)] for c in range(3)]
    if is_first:
        d_in = [[f"{prefix}:d:{c}:0"] for c in range(3)]
        u_in_use = d_in
    else:
        d_in = None
        u_in_use = u_in
    for c in range(3):
        pal = [f"{prefix}:P:{c}:{k}" for k in range(w_b)]
        s_side = pal + list(w_in[c]) + y[c] + u_out[c]
        sp_side = pal + list(u_in_use[c]) + z[c] + w_out[c]
        for grp in (s_side, sp_side):
            for i in range(len(grp)):
                for j in range(i + 1, len(grp)):
                    G.add_e(grp[i], grp[j])
    return z, w_out, y, u_out, d_in


def build_snsat_scse_3cnf(inst):
    """Exact reduction from PROOF.md §5 (Garey-Johnson OR-triangles, real 3-CNF)."""
    L = len(inst)
    assert L >= 1
    G = Graph()

    layers = []
    for t in range(L):
        for j in range(t):
            layers.append(("relay", j, t))
        nz, raw_cls = inst[t]
        cls = preprocess_cnf(raw_cls)
        T, F, B, s, vt = f"T_{t}", f"F_{t}", f"B_{t}", f"s_{t}", f"v_{t}"
        gv = [T, F, B, s, vt]
        ge = [(T, F), (T, B), (F, B), (s, B), (vt, F), (vt, B), (vt, s)]
        no_e = []
        ext_names = set()
        for j in range(t):
            aj, naj = f"a_{t}_{j}", f"na_{t}_{j}"
            zj, yj = f"z_in_{j}_{t}", f"y_in_{j}_{t}"
            gv.extend([aj, naj, zj, yj])
            ext_names.add(zj)
            ext_names.add(yj)
            ge.extend([
                (aj, B), (naj, B), (aj, naj),
                (zj, F), (zj, B), (zj, aj),
                (yj, F), (yj, B), (yj, naj),
            ])
            no_e.append((zj, yj))
        for zi in range(nz):
            lz, nlz = f"lz_{t}_{zi}", f"nlz_{t}_{zi}"
            gv.extend([lz, nlz])
            ge.extend([(lz, B), (nlz, B), (lz, nlz)])
        for cidx, cl in enumerate(cls):
            assert len(cl) <= 3
            if len(cl) == 0:
                ge.append((s, F))
                continue
            lits = []
            for kind, idx, neg in cl:
                if kind == "x":
                    lits.append(f"na_{t}_{idx}" if neg else f"a_{t}_{idx}")
                else:
                    lits.append(f"nlz_{t}_{idx}" if neg else f"lz_{t}_{idx}")
            cur = lits[0]
            for i in range(1, len(lits)):
                nxt = lits[i]
                a, b, d = f"cl_{t}_{cidx}_a{i}", f"cl_{t}_{cidx}_b{i}", f"cl_{t}_{cidx}_d{i}"
                gv.extend([a, b, d])
                ge.extend([(a, b), (a, d), (b, d), (a, cur), (b, nxt), (d, B)])
                cur = d
            a, b, d = f"cl_{t}_{cidx}_as", f"cl_{t}_{cidx}_bs", f"cl_{t}_{cidx}_ds"
            gv.extend([a, b, d])
            ge.extend([(a, b), (a, d), (b, d), (a, cur), (b, s), (d, B), (d, F)])
        layers.append(("main", t, t, gv, ge, ext_names, no_e))

    # Backward additive weight assignment (PROOF.md §5.2)
    k_next = 10
    final_layers = []
    sum_bound_terms = 0
    for item in reversed(layers):
        if item[0] == "relay":
            _, j, t = item
            w_b = k_next + 1
            kp = w_b + 8
            km = w_b + (7 if t == j + 1 else 8)
            k_next = kp
            final_layers.append(("relay", j, t, w_b, kp, km))
        else:
            _, t, _, gv, ge, ext_names, no_e = item
            vt = f"v_{t}"
            nn = sum(1 for v in gv if v not in ext_names and v != vt)
            assert nn >= 4
            w_m = max(3, (k_next - 4 * t) // nn + 2)
            ws = {}
            for v in gv:
                if v == vt:
                    ws[v] = 2
                elif v in ext_names:
                    ws[v] = 4
                else:
                    ws[v] = w_m
            kp = nn * w_m + 4 * t + 2
            km = nn * w_m + 4 * t
            assert km > k_next and km > 4 * t
            k_next = kp
            sum_bound_terms += 3 * nn + 4 * t + 2
            final_layers.append(("main", t, t, gv, ge, ws, ext_names, no_e, kp, km))
    final_layers.reverse()

    # Check exact closed-form bound on K_1 from PROOF.md §5.2
    k1_bound = 10 + 9 * (L * (L - 1) // 2) + sum_bound_terms
    assert k_next <= k1_bound, (k_next, k1_bound)

    saved = {}
    for item in final_layers:
        if item[0] == "relay":
            _, j, t, w_b, kp, km = item
            w_in = saved[("v", j)] if t == j + 1 else saved[("w", j, t - 1)]
            u_in = None if t == j + 1 else saved[("u", j, t - 1)]
            z, wo, y, uo, d_in = add_relay(G, f"R_{j}_{t}", w_in, u_in, w_b, t == j + 1)
            saved[("z", j, t)] = z
            saved[("w", j, t)] = wo
            saved[("y", j, t)] = y
            saved[("u", j, t)] = uo
            if d_in is not None:
                saved[("d", j)] = d_in
        else:
            _, t, _, gv, ge, ws, ext_names, no_e, kp, km = item
            ext = {}
            for jj in range(t):
                ext[f"z_in_{jj}_{t}"] = saved[("z", jj, t)]
                ext[f"y_in_{jj}_{t}"] = saved[("y", jj, t)]
            reps = add_weighted_h3(G, f"M_{t}", gv, ge, ws, ext, no_e)
            saved[("v", t)] = reps[f"v_{t}"]

    G.add_e(saved[("v", L - 1)][0][0], "p_final")
    return G, final_layers, k_next, k1_bound


def connected_components(G, alive):
    seen = set()
    comps = []
    for v in alive:
        if v in seen:
            continue
        comp = set()
        stack = [v]
        seen.add(v)
        while stack:
            u = stack.pop()
            comp.add(u)
            for nb in G.adj[u]:
                if nb in alive and nb not in seen:
                    seen.add(nb)
                    stack.append(nb)
        comps.append(comp)
    return comps


def exact_max_weight_clique_union(G, verts):
    """Exact max clique size and union of all max cliques on G[verts].

    Uses lossless true-twin collapsing and exact branch-and-bound with
    an admissible greedy independent-set-coloring upper bound.
    """
    sig = {}
    for v in verts:
        s = frozenset((G.adj[v] | {v}) & verts)
        bucket = sig.get(s)
        if bucket is None:
            sig[s] = [v]
        else:
            bucket.append(v)
    groups = list(sig.values())
    ng = len(groups)
    gwts = [len(g) for g in groups]
    gadj = [0] * ng
    for a in range(ng):
        ra = groups[a][0]
        ra_adj = G.adj[ra]
        for b in range(a + 1, ng):
            if groups[b][0] in ra_adj:
                gadj[a] |= 1 << b
                gadj[b] |= 1 << a

    # Order vertices by decreasing weight (tie-break by increasing degree)
    order = sorted(
        range(ng),
        key=lambda i: (-gwts[i], gadj[i].bit_count(), i),
    )
    inv_map = [groups[i] for i in order]
    wts = [gwts[i] for i in order]
    adj = [0] * ng
    for na in range(ng):
        oa = order[na]
        for nb in range(na + 1, ng):
            ob = order[nb]
            if (gadj[oa] >> ob) & 1:
                adj[na] |= 1 << nb
                adj[nb] |= 1 << na

    best_w = [0]
    best_u = [0]

    def color_ub(cand):
        """Admissible upper bound: sum of max weights over greedy indep sets."""
        ub = 0
        rem = cand
        while rem:
            ind_mask = rem
            col_max = 0
            while ind_mask:
                lb = ind_mask & -ind_mask
                u = lb.bit_length() - 1
                if wts[u] > col_max:
                    col_max = wts[u]
                rem ^= lb
                ind_mask ^= lb
                ind_mask &= ~adj[u]
            ub += col_max
        return ub

    # Quick greedy lower bound (doesn't miss optimal union because we keep >=)
    def bb(cur, cw, cand):
        if cand == 0:
            if cw > best_w[0]:
                best_w[0] = cw
                best_u[0] = cur
            elif cw == best_w[0]:
                best_u[0] |= cur
            return
        if cw + color_ub(cand) < best_w[0]:
            return
        # Branch on first bit in cand (highest weight)
        lb = cand & -cand
        u = lb.bit_length() - 1
        bb(cur | lb, cw + wts[u], cand & adj[u])
        bb(cur, cw, cand ^ lb)

    bb(0, 0, (1 << ng) - 1)
    u_verts = set()
    m = best_u[0]
    while m:
        lb = m & -m
        u_verts.update(inv_map[lb.bit_length() - 1])
        m ^= lb
    return best_w[0], u_verts


def verify_k_clique_partition_of_layer(G, u_verts, k, kp_layer, prefix, kind, j, t):
    """Independently certify U partitions into 3 disjoint k-cliques via color class check.

    Checks directly on G that U decomposes into 3 pairwise disjoint k-cliques
    using exact 3-coloring of the complement graph G_bar[U]!
    (Two vertices in U can share a clique iff they are adjacent in G.)
    """
    assert len(u_verts) == 3 * k, (prefix, len(u_verts), 3 * k)
    u_list = sorted(u_verts)
    idx_map = {v: i for i, v in enumerate(u_list)}
    m = len(u_list)
    # Build complement adjacency among true-twin classes of G[u_verts]
    sig = {}
    for v in u_list:
        s = frozenset((G.adj[v] | {v}) & u_verts)
        sig.setdefault(s, []).append(v)
    groups = list(sig.values())
    ng = len(groups)
    gwts = [len(g) for g in groups]
    non_adj = [0] * ng
    for a in range(ng):
        ra = groups[a][0]
        for b in range(a + 1, ng):
            if groups[b][0] not in G.adj[ra]:
                non_adj[a] |= 1 << b
                non_adj[b] |= 1 << a
    # Check that non_adj is 3-colorable with each color class having weight == k
    # (For Relay, non_adj has 3 identical isolated classes; for Main, each class is one shift.)
    col = [-1] * ng
    c_wt = [0, 0, 0]
    order = sorted(range(ng), key=lambda i: (-non_adj[i].bit_count(), -gwts[i], i))

    def dfs(pos):
        if pos == ng:
            return c_wt[0] == k and c_wt[1] == k and c_wt[2] == k
        u = order[pos]
        w = gwts[u]
        na = non_adj[u]
        for c in range(3):
            if c_wt[c] + w > k:
                continue
            ok = True
            mm = na
            while mm:
                lb = mm & -mm
                v = lb.bit_length() - 1
                mm ^= lb
                if col[v] == c:
                    ok = False
                    break
            if not ok:
                continue
            col[u] = c
            c_wt[c] += w
            # Symmetry breaking on first vertex
            if dfs(pos + 1):
                return True
            col[u] = -1
            c_wt[c] -= w
            if pos == 0:
                break
        return False

    assert dfs(0), (prefix, "U is not partitionable into 3 disjoint k-cliques!")


def verify_global_snsat_instance(inst, label):
    xs = eval_snsat(inst)
    expected = (xs[-1] == 1)
    G, flayers, k1, k1_bound = build_snsat_scse_3cnf(inst)
    alive = set(range(G.n()))

    # Run EXACT global canonical clique-number peeling across ALL alive vertices!
    for item in flayers:
        kind, j, t = item[0], item[1], item[2]
        kp, km = item[-2], item[-1]
        pref = f"R_{j}_{t}:" if kind == "relay" else f"M_{t}:"
        comps = connected_components(G, alive)
        global_bw = 0
        global_u = set()
        for comp in comps:
            # Quick exact skip only if |comp| < global_bw
            if len(comp) < global_bw:
                continue
            bw, u_comp = exact_max_weight_clique_union(G, comp)
            if bw > global_bw:
                global_bw = bw
                global_u = set(u_comp)
            elif bw == global_bw:
                global_u |= u_comp
        if kind == "relay":
            exp_k = kp if (xs[j] == 0 or t > j + 1) else km
        else:
            exp_k = kp if xs[t] == 1 else km
        assert global_bw == exp_k, (label, pref, global_bw, exp_k, kp, km)
        assert all(G.i2v[v].startswith(pref) or (kind == "relay" and (
            G.i2v[v].startswith(f"M_{j}:v_{j}:") if t == j + 1
            else (G.i2v[v].startswith(f"R_{j}_{t-1}:wo:") or G.i2v[v].startswith(f"R_{j}_{t-1}:uo:"))
        )) or (kind == "main" and (
            G.i2v[v].endswith(f":z:{G.i2v[v].split(':')[2]}:{G.i2v[v].split(':')[3]}")
            or G.i2v[v].endswith(f":y:{G.i2v[v].split(':')[2]}:{G.i2v[v].split(':')[3]}")
        )) for v in global_u), (label, pref, [G.i2v[v] for v in list(global_u)[:10]])
        verify_k_clique_partition_of_layer(G, global_u, global_bw, kp, pref, kind, j, t)
        alive -= global_u

    # Suite 4 check: inspect exact leftover components (PROOF.md §6.3)
    comps = connected_components(G, alive)
    comp_sigs = []
    p3_count = 0
    for c in comps:
        ec = 0
        for u in c:
            ec += len(G.adj[u] & c)
        ec //= 2
        vc = len(c)
        if vc == 1 and ec == 0:
            comp_sigs.append("K1")
        elif vc == 2 and ec == 1:
            comp_sigs.append("K2")
        elif vc == 3 and ec == 3:
            comp_sigs.append("K3")
        elif vc == 3 and ec == 2:
            comp_sigs.append("P3")
            p3_count += 1
        else:
            raise AssertionError((label, "Unexpected leftover component", vc, ec, [G.i2v[v] for v in c]))
    if expected:
        assert p3_count == 0, (label, comp_sigs)
        assert "K1" in comp_sigs, (label, comp_sigs)
    else:
        assert p3_count == 1, (label, comp_sigs)

    # Now finish exact peeling on the small leftover graph (every comp has size <= 3)
    rem = set(alive)
    while rem:
        rc = connected_components(G, rem)
        best_k = 0
        u_all = set()
        u_comps = []
        for c in rc:
            bw, u_c = exact_max_weight_clique_union(G, c)
            if bw > best_k:
                best_k = bw
                u_all = set(u_c)
                u_comps = [u_c]
            elif bw == best_k:
                u_all |= u_c
                u_comps.append(u_c)
        # Since every component has size <= 3, G[u_all] partitions into k-cliques iff every u_c is a k-clique
        can_part = True
        for u_c in u_comps:
            if len(u_c) != best_k:
                can_part = False
                break
            for v in u_c:
                if len(G.adj[v] & u_c) != best_k - 1:
                    can_part = False
                    break
        if not can_part:
            got = False
            break
        rem -= u_all
    else:
        got = True

    assert got == expected, (label, xs, expected, got)
    return G.n(), xs, got, sorted(comp_sigs), k1, k1_bound


def run_suite_3_and_4():
    cases = [
        # --- L = 1 (6 cases: empty cls, empty clause, 1-lit, 2-lit, 3-CNF SAT, 3-CNF UNSAT) ---
        ("L1_empty_formula", [(0, [])]),
        ("L1_empty_clause", [(0, [[]])]),
        ("L1_1lit_sat", [(1, [[("z", 0, False)], [("z", 0, False), ("z", 0, False)]])]),
        ("L1_taut_dropped", [(1, [[("z", 0, False), ("z", 0, True)]])]),
        ("L1_3cnf_sat", [(2, [[("z", 0, False), ("z", 1, False)], [("z", 0, True), ("z", 1, False)], [("z", 0, False), ("z", 1, True)]])]),
        ("L1_2cnf_unsat", [(1, [[("z", 0, False)], [("z", 0, True)]])]),

        # --- L = 2 (8 cases covering all (x0, x1) in {0,1}^2 using real 3-CNF + cross-level refs!) ---
        ("L2_00_a", [(0, [[]]), (1, [[("x", 0, False)], [("z", 0, False)]])]),
        ("L2_00_b", [(1, [[("z", 0, False)], [("z", 0, True)]]), (0, [[("x", 0, False)]])]),
        ("L2_01_a", [(0, [[]]), (1, [[("x", 0, True)], [("z", 0, False)]])]),
        ("L2_01_b", [(1, [[("z", 0, False)], [("z", 0, True)]]), (1, [[("x", 0, False), ("z", 0, False)]])]),
        ("L2_10_a", [(0, []), (0, [[("x", 0, True)]])]),
        ("L2_10_b", [(1, [[("z", 0, False)]]), (1, [[("x", 0, True), ("z", 0, False)], [("z", 0, True)]])]),
        ("L2_11_a", [(0, []), (0, [[("x", 0, False)]])]),
        ("L2_11_b", [(1, [[("z", 0, True)]]), (1, [[("x", 0, True), ("z", 0, False)], [("x", 0, False), ("z", 0, True)]])]),

        # --- L = 3 (6 cases exercising Relay(0,1) -> Relay(0,2) chaining + 3-literal clauses!) ---
        ("L3_000", [
            (0, [[]]),
            (0, [[("x", 0, False)]]),
            (0, [[("x", 0, False), ("x", 1, False)]]),
        ]),
        ("L3_001", [
            (0, [[]]),
            (0, [[("x", 0, False)]]),
            (1, [[("x", 0, True), ("x", 1, False), ("z", 0, False)]]),
        ]),
        ("L3_010", [
            (0, [[]]),
            (0, [[("x", 0, True)]]),
            (0, [[("x", 0, False), ("x", 1, True)]]),
        ]),
        ("L3_011", [
            (0, [[]]),
            (1, [[("x", 0, True), ("z", 0, False)]]),
            (1, [[("x", 0, True), ("x", 1, True), ("z", 0, False)]]),
        ]),
        ("L3_101", [
            (1, [[("z", 0, False)]]),
            (0, [[("x", 0, True)]]),
            (1, [[("x", 0, False), ("x", 1, True), ("z", 0, False)], [("z", 0, True)]]),
        ]),
        ("L3_110", [
            (1, [[("z", 0, False)]]),
            (0, [[("x", 0, False)]]),
            (0, [[("x", 0, True), ("x", 1, True)]]),
        ]),
    ]

    for label, inst in cases:
        nv, xs, got, sigs, k1, k1b = verify_global_snsat_instance(inst, label)
        # Compact summary line per instance
        cnts = {}
        for s in sigs:
            cnts[s] = cnts.get(s, 0) + 1
        print(
            f"  PASS {label:16s} xs={xs} SCSE={str(got):5s} "
            f"|V|={nv:4d} K1={k1:3d}<={k1b:3d} leftover={cnts}"
        )
    print(f"SUITE 3 & 4 PASS: {len(cases)}/{len(cases)} exact global 3-CNF SNSAT->SCSE instances verified")


# ---------------------------------------------------------------------------
# AST self-audit (pure stdlib, zero float/complex/Div/Pow/pow)
# ---------------------------------------------------------------------------

def run_ast_audit():
    src = inspect.getsource(sys.modules[__name__])
    tree = ast.parse(src)
    allowed_imports = {"ast", "inspect", "sys"}
    violations = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    violations.append(f"Disallowed import: {alias.name}")
        elif isinstance(node, ast.ImportFrom):
            if node.module not in allowed_imports:
                violations.append(f"Disallowed from-import: {node.module}")
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                violations.append(f"Float/complex literal at line {node.lineno}: {node.value!r}")
        elif isinstance(node, ast.Div):
            violations.append(f"ast.Div at line {node.lineno}")
        elif isinstance(node, ast.Pow):
            violations.append(f"ast.Pow at line {node.lineno}")
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in ("pow", "float", "complex"):
                violations.append(f"Disallowed call {node.func.id}() at line {node.lineno}")
    assert not violations, violations
    print("AST AUDIT PASS: 0 violations (pure stdlib, zero float/complex/Div/Pow/pow)")


if __name__ == "__main__":
    run_suite_1()
    run_suite_2()
    run_suite_3_and_4()
    run_ast_audit()
    print("ALL SUITES PASSED")
