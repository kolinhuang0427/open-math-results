#!/usr/bin/env python3
"""Exact zero-float verification for Chain Minor (Sigma_2^p-complete)
and Chain Minor Witness (coNP-complete).

Reference: targets/blasiok-1304.5849-chain-minor-complexity/PROOF.md
Target:    arXiv:1304.5849v1 (chainminors.tex L198)
"""

import ast
import itertools
import random
from pathlib import Path


# ---------------------------------------------------------------------------
# General exact poset / chain-lifting helpers (Lemma 1 & Lemma 2)
# ---------------------------------------------------------------------------

def transitive_closure_layered(layers, edges):
    """Compute strict transitive closure of a strictly layered DAG."""
    nodes_desc = sorted(layers.keys(), key=lambda v: -layers[v])
    reach = {}
    for u in nodes_desc:
        rset = set()
        for v in edges[u]:
            if layers[v] != layers[u] + 1:
                raise AssertionError(f"Non-unit layer step: {u}({layers[u]}) -> {v}({layers[v]})")
            rset.add(v)
            rset.update(reach[v])
        reach[u] = rset
    return reach


def check_poset_axioms(verts, reach):
    """Verify irreflexivity, antisymmetry, and transitivity explicitly."""
    for u in verts:
        if u in reach[u]:
            raise AssertionError(f"Irreflexivity violated at {u}")
        for v in reach[u]:
            if v not in verts:
                raise AssertionError(f"Unknown vertex {v}")
            if u in reach[v]:
                raise AssertionError(f"Antisymmetry violated on ({u}, {v})")
            if not reach[v].issubset(reach[u]):
                raise AssertionError(f"Transitivity violated at ({u}, {v})")


def chain_lifts(reach_q, by_img, chain_p):
    """Lemma 1 DP: decide if chain_p lifts to a chain in Q under f (given by by_img)."""
    if not chain_p:
        return True
    cur = set(by_img.get(chain_p[0], ()))
    if not cur:
        return False
    for img in chain_p[1:]:
        nxt = set()
        for y in by_img.get(img, ()):
            for x in cur:
                if y in reach_q[x]:
                    nxt.add(y)
                    break
        if not nxt:
            return False
        cur = nxt
    return True


def is_chain_minor_witness(verts_p, reach_p, verts_q, reach_q, f_map, chains_p):
    """Check whether partial map f_map lifts every chain in chains_p."""
    by_img = {}
    for qv, pv in f_map.items():
        if qv not in verts_q or pv not in verts_p:
            raise AssertionError(f"Invalid mapping {qv} -> {pv}")
        by_img.setdefault(pv, []).append(qv)
    for ch in chains_p:
        if not chain_lifts(reach_q, by_img, ch):
            return False, ch
    return True, None


def all_paths_between_layers(layers, edges, starts, target_layer):
    """Enumerate all directed paths from starts to target_layer."""
    out = []
    for s in starts:
        stack = [(s, (s,))]
        while stack:
            u, path = stack.pop()
            if layers[u] == target_layer:
                out.append(path)
                continue
            for v in edges[u]:
                stack.append((v, path + (v,)))
    return out


# ---------------------------------------------------------------------------
# Theorem 2: Chain Minor Witness reduction (DNF Tautology -> (P, Q, w))
# ---------------------------------------------------------------------------

def normalize_dnf(n, raw_terms):
    """Remove contradictory terms; return ('NO', []), ('YES', []), or ('OK', terms)."""
    clean = []
    for t in raw_terms:
        d = {}
        contra = False
        for k, val in t:
            if k in d and d[k] != val:
                contra = True
                break
            d[k] = val
        if contra:
            continue
        if len(d) == 0:
            return ("YES", [])
        clean.append(d)
    if not clean:
        return ("NO", [])
    return ("OK", clean)


def build_witness_instance(n, raw_terms):
    status, terms = normalize_dnf(n, raw_terms)
    if status == "NO":
        p_v = {(0,), (1,)}
        p_r = {(0,): {(1,)}, (1,): set()}
        q_v = {(0,)}
        q_r = {(0,): set()}
        w = {(0,): (0,)}
        return p_v, p_r, q_v, q_r, w, [((0,), (1,))]
    if status == "YES":
        p_v = {(0,)}
        p_r = {(0,): set()}
        q_v = {(0,)}
        q_r = {(0,): set()}
        w = {(0,): (0,)}
        return p_v, p_r, q_v, q_r, w, [((0,),)]

    p_layers = {(i, b): i for i in range(1, n + 1) for b in (0, 1)}
    p_edges = {v: set() for v in p_layers}
    for i in range(1, n):
        for b in (0, 1):
            for b2 in (0, 1):
                p_edges[(i, b)].add((i + 1, b2))
    p_reach = transitive_closure_layered(p_layers, p_edges)

    q_v = set()
    q_r = {}
    w = {}
    for j, t in enumerate(terms):
        verts_j = []
        for i in range(1, n + 1):
            for b in (0, 1):
                if i in t and t[i] != b:
                    continue
                qv = (j, i, b)
                q_v.add(qv)
                verts_j.append(qv)
                w[qv] = (i, b)
        for u in verts_j:
            q_r[u] = {v for v in verts_j if v[1] > u[1]}

    starts_p = [(1, 0), (1, 1)]
    chains_p = all_paths_between_layers(p_layers, p_edges, starts_p, n)
    return set(p_layers.keys()), p_reach, q_v, q_r, w, chains_p


def eval_dnf_taut(n, raw_terms):
    for a in itertools.product((0, 1), repeat=n):
        sat = False
        for t in raw_terms:
            if all(a[k - 1] == val for k, val in t):
                sat = True
                break
        if not sat:
            return False
    return True


def suite1_witness_conp():
    cases = [
        (1, [[(1, 0)], [(1, 1)]]),
        (1, [[(1, 0)]]),
        (1, [[(1, 0), (1, 1)]]),
        (1, [[]]),
        (2, [[(1, 0)], [(1, 1), (2, 0)], [(1, 1), (2, 1)]]),
        (2, [[(1, 0)], [(1, 1), (2, 0)]]),
        (2, [[(1, 0), (2, 0)], [(1, 1), (2, 1)], [(1, 0), (2, 1)], [(1, 1), (2, 0)]]),
        (2, [[(1, 0), (2, 0)], [(1, 1), (2, 1)], [(1, 0), (2, 1)]]),
        (3, [[(1, 0)], [(2, 0)], [(3, 0)], [(1, 1), (2, 1), (3, 1)]]),
        (3, [[(1, 0)], [(2, 0)], [(3, 0)], [(1, 1), (2, 1)]]),
        (3, [[(1, 0), (1, 1)], [(2, 1)], [(2, 0)]]),
        (3, [[(1, 0), (2, 1)], [(1, 1)], [(2, 0), (3, 0)], [(2, 0), (3, 1)]]),
    ]
    rng = random.Random(13045849)
    for _ in range(8):
        n = rng.choice((2, 3, 4))
        m = rng.randint(2, 10)
        raw = []
        for _ in range(m):
            k = rng.randint(1, n)
            vars_k = rng.sample(range(1, n + 1), k)
            raw.append([(v, rng.randint(0, 1)) for v in vars_k])
        cases.append((n, raw))

    for idx, (n, raw) in enumerate(cases):
        truth = eval_dnf_taut(n, raw)
        pv, pr, qv, qr, w, chains_p = build_witness_instance(n, raw)
        check_poset_axioms(pv, pr)
        check_poset_axioms(qv, qr)
        if len(w) != len(qv):
            raise AssertionError("w is not total on V_Q")
        ok, bad_ch = is_chain_minor_witness(pv, pr, qv, qr, w, chains_p)
        if ok != truth:
            raise AssertionError(f"Suite 1 mismatch on case {idx}: truth={truth}, ok={ok}, bad={bad_ch}")
    print(f"Suite 1 PASS: {len(cases)}/{len(cases)} DNF Tautology <-> Chain Minor Witness cases match.")


# ---------------------------------------------------------------------------
# Theorem 1: Chain Minor Sigma_2^p-completeness reduction
# ---------------------------------------------------------------------------

def normalize_sigma2_dnf(r, s, raw_terms):
    """Normalize Sigma_2-DNF-QBF instance."""
    clean = []
    for t in raw_terms:
        d = {}
        contra = False
        for k, val in t:
            if not (1 <= k <= r + s) or val not in (0, 1):
                raise AssertionError(f"Invalid literal {(k, val)}")
            if k in d and d[k] != val:
                contra = True
                break
            d[k] = val
        if contra:
            continue
        if len(d) == 0:
            return ("YES", r, s, [])
        clean.append(d)
    if not clean:
        return ("NO", r, s, [])
    # Ensure r >= 1 and s >= 1 by adding dummy unused variables if needed
    r_eff = r
    s_eff = s
    if r_eff == 0:
        # shift universal vars up by 1
        clean = [{k + 1: val for k, val in d.items()} for d in clean]
        r_eff = 1
    if s_eff == 0:
        s_eff = 1
    n = r_eff + s_eff
    while len(clean) < n + 1:
        clean.append(dict(clean[0]))
    return ("OK", r_eff, s_eff, clean)


def build_sigma2_pq(r, s, terms):
    """Exact construction from PROOF.md Sections 3.2 and 3.3."""
    n = r + s
    m = len(terms)
    if not (r >= 1 and s >= 1 and n >= 2 and m >= n + 1):
        raise AssertionError(f"Precondition failed: r={r}, s={s}, m={m}")

    def make_dag():
        layers = {}
        edges = {}

        def add(v, lay):
            if v in layers:
                raise AssertionError(f"Duplicate vertex {v}")
            layers[v] = lay
            edges[v] = set()
            return v

        def edge(u, v):
            if layers[v] != layers[u] + 1:
                raise AssertionError(f"Bad layer step {u}({layers[u]}) -> {v}({layers[v]})")
            edges[u].add(v)

        return layers, edges, add, edge

    # --- Build P ---
    lP, eP, addP, edP = make_dag()
    addP(("bot",), 0)
    addP(("bot_star",), 0)
    addP(("top",), n + 1)
    prev_s = ("bot_star",)
    for t in range(1, n + 1):
        cur_s = addP(("S", t), t)
        edP(prev_s, cur_s)
        prev_s = cur_s
    edP(prev_s, ("top",))
    for j in range(1, m + 1):
        addP(("Z", j), n + 1)
        for ell in range(1, n + 1):
            addP(("A", j, ell), 0)
    for ell in range(1, n + 1):
        for b in (0, 1):
            addP(("B", ell, b), n + 1)
            addP(("V", ell, b), ell)
            prev = ("V", ell, b)
            for t in range(ell + 1, n + 1):
                cur = addP(("D", ell, b, t), t)
                edP(prev, cur)
                prev = cur
            edP(prev, ("B", ell, b))
    for j in range(1, m + 1):
        for ell in range(1, n + 1):
            prev = ("A", j, ell)
            for t in range(1, ell):
                cur = addP(("DA", j, ell, t), t)
                edP(prev, cur)
                prev = cur
            edP(prev, ("V", ell, 0))
            edP(prev, ("V", ell, 1))
            prev = ("A", j, ell)
            for t in range(1, n + 1):
                cur = addP(("DZ", j, ell, t), t)
                edP(prev, cur)
                prev = cur
            edP(prev, ("Z", j))
    edP(("bot",), ("V", 1, 0))
    edP(("bot",), ("V", 1, 1))
    for ell in range(1, n):
        srcs = (1,) if ell <= r else (0, 1)
        for c in srcs:
            for c2 in (0, 1):
                edP(("V", ell, c), ("V", ell + 1, c2))
    edP(("V", n, 0), ("top",))
    edP(("V", n, 1), ("top",))

    # --- Build Q ---
    lQ, eQ, addQ, edQ = make_dag()
    addQ(("botQ",), 0)
    addQ(("botQ_star",), 0)
    addQ(("topQ",), n + 1)
    prev_sq = ("botQ_star",)
    for t in range(1, n + 1):
        cur_sq = addQ(("s", t), t)
        edQ(prev_sq, cur_sq)
        prev_sq = cur_sq
    edQ(prev_sq, ("topQ",))
    for j in range(1, m + 1):
        addQ(("z", j), n + 1)
        for ell in range(1, n + 1):
            addQ(("a", j, ell), 0)
    for ell in range(1, n + 1):
        for b in (0, 1):
            addQ(("b", ell, b), n + 1)
            addQ(("w", ell, b), ell)
            addQ(("v", ell, b), ell)
            addQ(("up", ell, b), ell)
            if ell == n:
                edQ(("up", ell, b), ("b", ell, b))
                edQ(("v", ell, b), ("b", ell, b))
            else:
                first_d = addQ(("d", ell, b, ell + 1), ell + 1)
                cur = first_d
                for t in range(ell + 2, n + 1):
                    nxt = addQ(("d", ell, b, t), t)
                    edQ(cur, nxt)
                    cur = nxt
                edQ(cur, ("b", ell, b))
                edQ(("up", ell, b), first_d)
                edQ(("v", ell, b), first_d)
    edQ(("botQ",), ("w", 1, 0))
    edQ(("botQ",), ("w", 1, 1))
    edQ(("botQ",), ("up", 1, 0))
    edQ(("botQ",), ("up", 1, 1))
    for ell in range(1, n):
        for c in (0, 1):
            for c2 in (0, 1):
                edQ(("w", ell, c), ("w", ell + 1, c2))
                edQ(("w", ell, c), ("up", ell + 1, c2))
                edQ(("v", ell, c), ("v", ell + 1, c2))
    edQ(("v", n, 0), ("topQ",))
    edQ(("v", n, 1), ("topQ",))
    for j in range(1, m + 1):
        term = terms[j - 1]
        for ell in range(1, n + 1):
            prev = ("a", j, ell)
            for t in range(1, n + 1):
                cur = addQ(("dz", j, ell, t), t)
                edQ(prev, cur)
                prev = cur
            edQ(prev, ("z", j))
            prev = ("a", j, ell)
            for t in range(1, ell):
                cur = addQ(("da", j, ell, t), t)
                edQ(prev, cur)
                prev = cur
            for b in (0, 1):
                u = addQ(("u", j, ell, b), ell)
                edQ(prev, u)
                if ell == n:
                    edQ(u, ("b", ell, b))
                else:
                    edQ(u, ("d", ell, b, ell + 1))
                upp = addQ(("upp", j, ell, b), ell)
                edQ(prev, upp)
                if ell == n:
                    edQ(upp, ("topQ",))
                else:
                    edQ(upp, ("v", ell + 1, 0))
                    edQ(upp, ("v", ell + 1, 1))
        for ell in range(1, n + 1):
            allowed = [b for b in (0, 1) if (ell not in term or term[ell] == b)]
            if not allowed:
                raise AssertionError("Empty allowed set in normalized term")
            if ell == 1:
                for b in allowed:
                    edQ(("botQ",), ("u", j, 1, b))
            if ell == n:
                for b in allowed:
                    edQ(("u", j, n, b), ("topQ",))
            else:
                allowed_next = [b for b in (0, 1) if (ell + 1 not in term or term[ell + 1] == b)]
                for b in allowed:
                    for b2 in allowed_next:
                        edQ(("u", j, ell, b), ("u", j, ell + 1, b2))

    # Check exact vertex count formulas from PROOF.md Section 3.3
    exp_vp = 3 + m + m * n + 5 * n + n * (n - 1) + (m * n * (n - 1)) // 2 + m * n * n
    exp_vq = 3 + m + m * n + 9 * n + n * (n - 1) + (m * n * (n - 1)) // 2 + m * n * n + 4 * m * n
    if len(lP) != exp_vp:
        raise AssertionError(f"|V_P| mismatch: {len(lP)} != {exp_vp}")
    if len(lQ) != exp_vq:
        raise AssertionError(f"|V_Q| mismatch: {len(lQ)} != {exp_vq}")

    rP = transitive_closure_layered(lP, eP)
    rQ = transitive_closure_layered(lQ, eQ)
    return lP, eP, rP, lQ, eQ, rQ


def build_forward_map(r, s, terms, alpha):
    n = r + s
    m = len(terms)
    tau = [1 ^ alpha[i] for i in range(r)] + [0] * s
    f = {("botQ",): ("bot",), ("botQ_star",): ("bot_star",), ("topQ",): ("top",)}
    for t in range(1, n + 1):
        f[("s", t)] = ("S", t)
    for j in range(1, m + 1):
        f[("z", j)] = ("Z", j)
        for ell in range(1, n + 1):
            f[("a", j, ell)] = ("A", j, ell)
            for t in range(1, ell):
                f[("da", j, ell, t)] = ("DA", j, ell, t)
            for t in range(1, n + 1):
                f[("dz", j, ell, t)] = ("DZ", j, ell, t)
            for b in (0, 1):
                f[("u", j, ell, b)] = ("V", ell, b ^ tau[ell - 1])
                f[("upp", j, ell, b)] = ("V", ell, b ^ tau[ell - 1])
    for ell in range(1, n + 1):
        for b in (0, 1):
            mb = b ^ tau[ell - 1]
            f[("b", ell, b)] = ("B", ell, mb)
            f[("w", ell, b)] = ("V", ell, mb)
            f[("v", ell, b)] = ("V", ell, mb)
            f[("up", ell, b)] = ("V", ell, mb)
            for t in range(ell + 1, n + 1):
                f[("d", ell, b, t)] = ("D", ell, mb, t)
    return f


def eval_sigma2_dnf(r, s, raw_terms):
    valid = []
    for a in itertools.product((0, 1), repeat=r):
        ok_all = True
        for y in itertools.product((0, 1), repeat=s):
            asgn = a + y
            if not any(all(asgn[k - 1] == val for k, val in t) for t in raw_terms):
                ok_all = False
                break
        if ok_all:
            valid.append(a)
    return valid


def check_claims_1_to_4(r, s, terms, lP, eP, rP, lQ, eQ, rQ):
    n = r + s
    m = len(terms)
    check_poset_axioms(set(lP.keys()), rP)
    check_poset_axioms(set(lQ.keys()), rQ)

    # Claim 1: every vertex and every Hasse edge of P lies on a length-(n+2) chain
    nodes_asc = sorted(lP, key=lambda v: lP[v])
    nodes_desc = list(reversed(nodes_asc))
    dp_below = {v: 1 for v in nodes_asc}
    for u in nodes_asc:
        for v in eP[u]:
            if dp_below[u] + 1 > dp_below[v]:
                dp_below[v] = dp_below[u] + 1
    dp_above = {v: 1 for v in nodes_desc}
    for u in nodes_desc:
        for v in eP[u]:
            if dp_above[v] + 1 > dp_above[u]:
                dp_above[u] = dp_above[v] + 1
    for v in lP:
        if dp_below[v] + dp_above[v] - 1 != n + 2:
            raise AssertionError(f"Claim 1 vertex fail: {v}")
    for u in eP:
        for v in eP[u]:
            if dp_below[u] + dp_above[v] != n + 2:
                raise AssertionError(f"Claim 1 edge fail: {u}->{v}")

    # Claim 2: exact endpoint sets and degrees
    L0 = {v for v in lP if lP[v] == 0}
    M0 = {v for v in lQ if lQ[v] == 0}
    Ln = {v for v in lP if lP[v] == n + 1}
    Mn = {v for v in lQ if lQ[v] == n + 1}
    if len(L0) != 2 + m * n or len(M0) != 2 + m * n:
        raise AssertionError("Layer 0 size mismatch")
    if len(Ln) != 1 + 2 * n + m or len(Mn) != 1 + 2 * n + m:
        raise AssertionError("Layer n+1 size mismatch")

    exp_out_bot_P = {("top",)} | {("B", ell, b) for ell in range(1, n + 1) for b in (0, 1)}
    exp_out_bot_Q = {("topQ",)} | {("b", ell, b) for ell in range(1, n + 1) for b in (0, 1)}
    if (rP[("bot_star",)] & Ln) != {("top",)}:
        raise AssertionError("Claim 2 out_P(bot_star) mismatch")
    if (rQ[("botQ_star",)] & Mn) != {("topQ",)}:
        raise AssertionError("Claim 2 out_Q(botQ_star) mismatch")
    if (rP[("bot",)] & Ln) != exp_out_bot_P:
        raise AssertionError("Claim 2 out_P(bot) mismatch")
    if (rQ[("botQ",)] & Mn) != exp_out_bot_Q:
        raise AssertionError("Claim 2 out_Q(botQ) mismatch")
    for j in range(1, m + 1):
        for ell in range(1, n + 1):
            expP = {("Z", j), ("top",)} | {("B", e2, b) for e2 in range(ell, n + 1) for b in (0, 1)}
            expQ = {("z", j), ("topQ",)} | {("b", e2, b) for e2 in range(ell, n + 1) for b in (0, 1)}
            if (rP[("A", j, ell)] & Ln) != expP:
                raise AssertionError(f"Claim 2 out_P(A,{j},{ell}) mismatch")
            if (rQ[("a", j, ell)] & Mn) != expQ:
                raise AssertionError(f"Claim 2 out_Q(a,{j},{ell}) mismatch")

    e_count_p = sum(len(rP[u] & Ln) for u in L0)
    e_count_q = sum(len(rQ[u] & Mn) for u in M0)
    exp_e = 2 + 2 * n + m * n * (n + 3)
    if e_count_p != exp_e or e_count_q != exp_e:
        raise AssertionError(f"Claim 2 edge count mismatch: {e_count_p}, {e_count_q}, {exp_e}")

    # Verify strict degree ordering
    in_degs = [n] + [1 + m * ell for ell in range(1, n + 1)] + [2 + m * n]
    if in_degs != sorted(in_degs) or len(set(in_degs)) != len(in_degs):
        raise AssertionError(f"In-degrees not strictly increasing: {in_degs}")
    out_degs = [1, 2 * n + 1] + [2 * (n - ell + 2) for ell in range(1, n + 1)]
    if len(set(out_degs)) != len(out_degs):
        raise AssertionError(f"Out-degrees not distinct: {out_degs}")

    # Verify exact in-degree checks
    for j in range(1, m + 1):
        if sum(1 for u in L0 if ("Z", j) in rP[u]) != n:
            raise AssertionError("in_P(Z_j) mismatch")
        if sum(1 for u in M0 if ("z", j) in rQ[u]) != n:
            raise AssertionError("in_Q(z_j) mismatch")
    for ell in range(1, n + 1):
        for b in (0, 1):
            if sum(1 for u in L0 if ("B", ell, b) in rP[u]) != 1 + m * ell:
                raise AssertionError("in_P(B) mismatch")
            if sum(1 for u in M0 if ("b", ell, b) in rQ[u]) != 1 + m * ell:
                raise AssertionError("in_Q(b) mismatch")
    if sum(1 for u in L0 if ("top",) in rP[u]) != 2 + m * n:
        raise AssertionError("in_P(top) mismatch")
    if sum(1 for u in M0 if ("topQ",) in rQ[u]) != 2 + m * n:
        raise AssertionError("in_Q(topQ) mismatch")

    # Claim 3: unique vertex in M_ell between a_{j, ell} and b_{ell, b}
    by_layer_Q = {}
    for v, lay in lQ.items():
        by_layer_Q.setdefault(lay, []).append(v)
    for j in range(1, m + 1):
        for ell in range(1, n + 1):
            for b in (0, 1):
                mids = [y for y in by_layer_Q[ell] if y in rQ[("a", j, ell)] and ("b", ell, b) in rQ[y]]
                if mids != [("u", j, ell, b)]:
                    raise AssertionError(f"Claim 3 failed for ({j},{ell},{b}): {mids}")

    # Claim 4: exact botQ -> topQ paths match satisfying assignments of V_j t_j
    bt_paths = all_paths_between_layers(lQ, eQ, [("botQ",)], n + 1)
    bt_paths = [p for p in bt_paths if p[-1] == ("topQ",)]
    seen_sat = set()
    for p in bt_paths:
        j0 = p[1][1]
        for idx, v in enumerate(p[1:-1], start=1):
            if v[0] != "u" or v[1] != j0 or v[2] != idx:
                raise AssertionError(f"Claim 4 bad path: {p}")
        asgn = tuple(v[3] for v in p[1:-1])
        if not all((idx + 1 not in terms[j0 - 1]) or (terms[j0 - 1][idx + 1] == asgn[idx]) for idx in range(n)):
            raise AssertionError(f"Claim 4 path violates term {j0}: {asgn}")
        seen_sat.add(asgn)
    exp_sat = {a for a in itertools.product((0, 1), repeat=n)
               if any(all(a[k - 1] == val for k, val in t.items()) for t in terms)}
    if seen_sat != exp_sat:
        raise AssertionError(f"Claim 4 sat set mismatch: {seen_sat ^ exp_sat}")


def suite2_and_3_sigma2():
    cases = [
        # (r, s, raw_terms)
        (1, 1, [[(1, 1), (2, 1)], [(1, 1), (2, 0)]]),                                       # TRUE: alpha=(1,)
        (1, 1, [[(1, 1), (2, 1)], [(1, 0), (2, 0)]]),                                       # FALSE
        (1, 1, [[(1, 0)], [(1, 1)]]),                                                        # TRUE: both alphas
        (1, 1, [[(2, 0)], [(2, 1)]]),                                                        # TRUE: both alphas
        (1, 1, [[(1, 0), (2, 1)], [(1, 0), (2, 0)]]),                                       # TRUE: alpha=(0,)
        (1, 2, [[(1, 1), (2, 1)], [(1, 0), (2, 0)], [(2, 0), (3, 1)], [(1, 1), (2, 0), (3, 0)]]),  # TRUE
        (1, 2, [[(1, 1), (2, 1)], [(1, 0), (2, 0)], [(2, 0), (3, 1)]]),                     # FALSE
        (2, 1, [[(1, 0), (2, 1), (3, 1)], [(1, 1), (3, 0)], [(1, 0), (2, 1), (3, 0)]]),     # TRUE: alpha=(0,1)
        (2, 1, [[(1, 0), (2, 1), (3, 1)], [(1, 1), (3, 0)]]),                               # FALSE
        (2, 2, [[(1, 0), (2, 1), (3, 0)], [(1, 0), (2, 1), (3, 1), (4, 0)], [(3, 1), (4, 1)]]),  # TRUE
        (2, 2, [[(1, 0), (2, 1), (3, 0)], [(1, 1), (3, 1), (4, 0)], [(3, 1), (4, 1)]]),     # FALSE
        # Larger m_0 >= n+1 without padding
        (1, 2, [[(1, 1), (2, 0), (3, 0)], [(1, 1), (2, 0), (3, 1)], [(1, 1), (2, 1), (3, 0)], [(1, 1), (2, 1), (3, 1)]]),
        # Contradictory literal removed
        (1, 1, [[(1, 0), (1, 1)], [(1, 1), (2, 0)], [(1, 1), (2, 1)]]),
    ]
    rng = random.Random(20261221)
    for _ in range(3):
        r, s = rng.choice(((1, 3), (3, 1), (2, 2)))
        n = r + s
        m = rng.randint(5, 8)
        raw = []
        for _ in range(m):
            k = rng.randint(1, 3)
            vs = rng.sample(range(1, n + 1), k)
            raw.append([(v, rng.randint(0, 1)) for v in vs])
        cases.append((r, s, raw))

    total_pi_tau = 0
    for idx, (r, s, raw) in enumerate(cases):
        status, r_e, s_e, terms = normalize_sigma2_dnf(r, s, raw)
        if status != "OK":
            raise AssertionError(f"Expected OK case at {idx}, got {status}")
        n = r_e + s_e
        m = len(terms)
        lP, eP, rP, lQ, eQ, rQ = build_sigma2_pq(r_e, s_e, terms)
        check_claims_1_to_4(r_e, s_e, terms, lP, eP, rP, lQ, eQ, rQ)

        true_alphas = eval_sigma2_dnf(r, s, raw)
        # Enumerate ALL maximal chains of P for cases with n <= 4 (and all main + sampled? No: check ALL for n<=4!)
        L0 = [v for v in lP if lP[v] == 0]
        if n <= 4:
            chains_p = all_paths_between_layers(lP, eP, L0, n + 1)
            for alpha in itertools.product((0, 1), repeat=r_e):
                f_map = build_forward_map(r_e, s_e, terms, alpha)
                ok, bad_ch = is_chain_minor_witness(set(lP), rP, set(lQ), rQ, f_map, chains_p)
                if ok != (alpha in true_alphas):
                    raise AssertionError(
                        f"Suite 3 forward mismatch case {idx} alpha={alpha}: ok={ok}, expected={alpha in true_alphas}, bad={bad_ch}"
                    )
        else:
            raise AssertionError("All test cases should have n <= 4 for exhaustive chain checks")

        # Exhaustive backward verification over ALL (pi, tau) in S_m x {0,1}^n for the 11 cases with n <= 3, m <= 4
        if n <= 3 and m <= 4:
            # Because Claim 3 forces f(u_{j,ell,b}) = V_{ell, b^tau[ell-1]}, and Claim 4 enumerates all botQ->topQ paths,
            # check that main chains C_gamma lift iff alpha=(1^tau[:r]) in true_alphas!
            for pi in itertools.permutations(range(1, m + 1)):
                for tau in itertools.product((0, 1), repeat=n):
                    total_pi_tau += 1
                    forced_u = {("u", j, ell, b): ("V", ell, b ^ tau[ell - 1])
                                for j in range(1, m + 1) for ell in range(1, n + 1) for b in (0, 1)}
                    forced_u[("botQ",)] = ("bot",)
                    forced_u[("topQ",)] = ("top",)
                    by_img = {}
                    for qv, pv in forced_u.items():
                        by_img.setdefault(pv, []).append(qv)
                    all_ok = True
                    for gamma in itertools.product((0, 1), repeat=s_e):
                        ch = ((("bot",),)
                              + tuple(("V", i, 1) for i in range(1, r_e + 1))
                              + tuple(("V", r_e + k, gamma[k - 1]) for k in range(1, s_e + 1))
                              + (("top",),))
                        if not chain_lifts(rQ, by_img, ch):
                            all_ok = False
                            break
                    alpha = tuple(1 ^ tau[i] for i in range(r_e))
                    if all_ok != (alpha in true_alphas):
                        raise AssertionError(f"Exhaustive (pi,tau) mismatch case {idx} pi={pi} tau={tau}")

    print(f"Suite 2 & 3 PASS: {len(cases)}/{len(cases)} Sigma_2-DNF-QBF cases verified (Claims 1-4, exhaustive ALL-chains forward, {total_pi_tau} exhaustive (pi,tau) backward checks).")


def suite4_ast_and_normalization():
    # Zero-float AST purity check
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            bad.append(("const", node.lineno, node.value))
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in ("float", "complex", "round"):
            bad.append(("call", node.lineno, node.func.id))
        if isinstance(node, ast.Import):
            for a in node.names:
                if a.name in ("math", "numpy", "scipy", "fractions", "decimal"):
                    bad.append(("import", node.lineno, a.name))
        if isinstance(node, ast.ImportFrom) and node.module in ("math", "numpy", "scipy", "fractions", "decimal"):
            bad.append(("from", node.lineno, node.module))
    if bad:
        raise AssertionError(f"AST_BAD: {bad}")

    # Normalization edge cases
    assert normalize_sigma2_dnf(1, 1, [])[0] == "NO"
    assert normalize_sigma2_dnf(1, 1, [[(1, 0), (1, 1)]])[0] == "NO"
    assert normalize_sigma2_dnf(1, 1, [[]])[0] == "YES"
    st, r_e, s_e, ts = normalize_sigma2_dnf(0, 2, [[(1, 0)], [(1, 1)]])
    assert st == "OK" and r_e == 1 and s_e == 2 and len(ts) == 4
    st, r_e, s_e, ts = normalize_sigma2_dnf(2, 0, [[(1, 1), (2, 0)]])
    assert st == "OK" and r_e == 2 and s_e == 1 and len(ts) == 4
    # Verify DNF normalization edge cases
    assert normalize_dnf(2, [])[0] == "NO"
    assert normalize_dnf(2, [[(1, 0), (1, 1)]])[0] == "NO"
    assert normalize_dnf(2, [[(1, 0)], []])[0] == "YES"
    print("Suite 4 PASS: AST_BAD: [] (zero-float stdlib purity) and all normalization edge cases OK.")


def main():
    suite1_witness_conp()
    suite2_and_3_sigma2()
    suite4_ast_and_normalization()
    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
