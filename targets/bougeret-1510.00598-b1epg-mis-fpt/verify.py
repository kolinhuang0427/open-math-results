#!/usr/bin/env python3
"""Exact, stdlib-only, zero-float verifier for the FPT algorithm solving
Maximum Independent Set on general (4-shape + 0-bend) B_1-EPG graphs
(Bougeret, Bessy, Goncalves, Paul, arXiv:1510.00598v1 / DAM 2020).

Implements the exact algorithm from notes/n3-atk-2-proof.md (Steps 0-4 and
Block2SAT-CSP Steps A, B, B2.1-B2.5 with compressed intra-block constraints,
unit-clause implication edges, and witness reconstruction) and cross-checks
every component against independent brute-force oracles plus handcrafted
pathological instances and an AST zero-float / stdlib-only audit.
"""

import ast
import bisect
import random
import sys
from collections import deque
from itertools import combinations, combinations_with_replacement, permutations, product


# ===========================================================================
# Instrumentation counters (verify every branch of the proof is exercised)
# ===========================================================================
STATS = {
    "step_a_calls": 0,
    "step_a_gap_elims": 0,
    "step_a_unblocked_elims": 0,
    "intra_compress_calls": 0,
    "b_sep": 0,
    "b_a2b": 0,
    "b_b2a": 0,
    "b21_merges_noflip": 0,
    "b21_merges_flip": 0,
    "b22_multisink": 0,
    "b23_sep": 0,
    "b23_a2b": 0,
    "b23_b2a": 0,
    "b24_rec_calls": 0,
    "max_rec_depth": 0,
    "mirsky_pruned_paths": 0,
    "mirsky_max_height": 0,
    "mirsky_multi_chain_buckets": 0,
    "b1epg_shared_col_comps": 0,
    "b1epg_shared_row_comps": 0,
}
_CUR_DEPTH = 0


# ===========================================================================
# Monotonicity helpers
# ===========================================================================
def is_nondec(arr):
    for i in range(len(arr) - 1):
        if arr[i] > arr[i + 1]:
            return False
    return True


def is_noninc(arr):
    for i in range(len(arr) - 1):
        if arr[i] < arr[i + 1]:
            return False
    return True


def mono_sign(arr):
    """Return +1 if non-decreasing, -1 if non-increasing (constant -> +1)."""
    if is_nondec(arr):
        return 1
    if is_noninc(arr):
        return -1
    raise AssertionError(f"Expected monotone array, got {arr}")


def lower_bound_nondec(g, val):
    """Smallest s in [0, len(g)] with g[s] >= val (g non-decreasing)."""
    lo, hi = 0, len(g)
    while lo < hi:
        mid = (lo + hi) // 2
        if g[mid] >= val:
            hi = mid
        else:
            lo = mid + 1
    return lo


def upper_bound_ge_noninc(g, val):
    """Smallest s in [0, len(g)] with g[s] < val, so g[y] >= val <=> y <= s - 1 (g non-increasing)."""
    lo, hi = 0, len(g)
    while lo < hi:
        mid = (lo + hi) // 2
        if g[mid] >= val:
            lo = mid + 1
        else:
            hi = mid
    return lo


# ===========================================================================
# Iterative Tarjan 2-SAT solver
# Literals: 2*v (True), 2*v + 1 (False); negation is l ^ 1.
# Sentinel literals: None = constant True, -1 = constant False.
# ===========================================================================
def lit_ge(base, m, t):
    if t <= 0:
        return None
    if t >= m:
        return -1
    return 2 * (base + t - 1)


def lit_not(l):
    if l is None:
        return -1
    if l == -1:
        return None
    return l ^ 1


def add_clause(clauses, a, b):
    if a is None or b is None:
        return True
    if a == -1 and b == -1:
        return False
    if a == -1:
        clauses.append((b, b))
    elif b == -1:
        clauses.append((a, a))
    else:
        clauses.append((a, b))
    return True


def encode_mono_le(clauses, bi, mi, f, bj, mj, g):
    """Add <= mi 2-CNF clauses enforcing f[x] <= g[y] on [0..mi-1] x [0..mj-1]."""
    if mi == 0 or mj == 0:
        return False
    assert len(f) == mi and len(g) == mj
    sf = mono_sign(f)
    sg = mono_sign(g)
    for t in range(mi):
        val = f[t]
        if sf == 1:
            lx = lit_not(lit_ge(bi, mi, t))       # NOT (x >= t)
        else:
            lx = lit_ge(bi, mi, t + 1)            # (x >= t + 1) = NOT (x <= t)
        if sg == 1:
            s = lower_bound_nondec(g, val)
            ly = lit_ge(bj, mj, s)                # y >= s
        else:
            s = upper_bound_ge_noninc(g, val)
            ly = lit_not(lit_ge(bj, mj, s))       # y <= s - 1
        if not add_clause(clauses, lx, ly):
            return False
    return True


def encode_unary_mask(clauses, bi, mi, mask):
    """Add <= mi 2-CNF clauses enforcing mask[x] is True."""
    if mi == 0:
        return False
    assert len(mask) == mi
    for t in range(mi):
        if not mask[t]:
            # forbid x == t: NOT(x >= t) OR (x >= t + 1)
            if not add_clause(clauses, lit_not(lit_ge(bi, mi, t)), lit_ge(bi, mi, t + 1)):
                return False
    return True


def solve_2sat(nvars, clauses):
    if nvars == 0:
        return []
    n = 2 * nvars
    adj = [[] for _ in range(n)]
    for a, b in clauses:
        adj[a ^ 1].append(b)
        if a != b:
            adj[b ^ 1].append(a)
    index = [-1] * n
    low = [0] * n
    on_stack = [False] * n
    stack = []
    comp = [-1] * n
    cid = 0
    cur_idx = 0
    for start in range(n):
        if index[start] != -1:
            continue
        call = [(start, 0)]
        index[start] = low[start] = cur_idx
        cur_idx += 1
        stack.append(start)
        on_stack[start] = True
        while call:
            v, ei = call[-1]
            if ei < len(adj[v]):
                call[-1] = (v, ei + 1)
                w = adj[v][ei]
                if index[w] == -1:
                    index[w] = low[w] = cur_idx
                    cur_idx += 1
                    stack.append(w)
                    on_stack[w] = True
                    call.append((w, 0))
                elif on_stack[w] and index[w] < low[v]:
                    low[v] = index[w]
            else:
                if low[v] == index[v]:
                    while True:
                        w = stack.pop()
                        on_stack[w] = False
                        comp[w] = cid
                        if w == v:
                            break
                    cid += 1
                call.pop()
                if call:
                    p = call[-1][0]
                    if low[v] < low[p]:
                        low[p] = low[v]
    assign = [False] * nvars
    for v in range(nvars):
        if comp[2 * v] == comp[2 * v + 1]:
            return None
        assign[v] = comp[2 * v] < comp[2 * v + 1]
    return assign


def solve_mono_csp(sizes, constraints, unary_masks=None):
    k = len(sizes)
    if any(m == 0 for m in sizes):
        return None
    bases = []
    nvars = 0
    for m in sizes:
        bases.append(nvars)
        nvars += max(0, m - 1)
    clauses = []
    for i, m in enumerate(sizes):
        bi = bases[i]
        for t in range(1, m - 1):
            add_clause(clauses, lit_not(lit_ge(bi, m, t + 1)), lit_ge(bi, m, t))
    if unary_masks is not None:
        for i, mask in unary_masks.items():
            if not encode_unary_mask(clauses, bases[i], sizes[i], mask):
                return None
    for i, f, j, g in constraints:
        if not encode_mono_le(clauses, bases[i], sizes[i], f, bases[j], sizes[j], g):
            return None
    ans = solve_2sat(nvars, clauses)
    if ans is None:
        return None
    res = []
    for i, m in enumerate(sizes):
        bi = bases[i]
        val = 0
        for t in range(1, m):
            if ans[bi + t - 1]:
                val = t
        res.append(val)
    return res


def reach_from(n, adj, src):
    vis = [False] * n
    vis[src] = True
    st = [src]
    while st:
        v = st.pop()
        for w in adj[v]:
            if not vis[w]:
                vis[w] = True
                st.append(w)
    return vis


# ===========================================================================
# Intra-block constraint compression (Lemma: <= 4 monotone constraints per pair)
# Each intra[(a, c)] is (unary_dict, bin_list):
#   unary_dict: {v: list[bool] of len |B_v(c)|} (only present if any False)
#   bin_list: list of (i, f, j, g) with i < j, <= 4 per (i, j)
# ===========================================================================
def compress_intra(blk_sizes, unary_dict, raw_cons):
    STATS["intra_compress_calls"] += 1
    u_out = {v: list(mask) for v, mask in unary_dict.items()}
    # tables[(i, j)] = [h1, h2, h3, h4] for i < j:
    #   h1 (nondec): y >= h1[x]
    #   h2 (nondec): y <= h2[x]
    #   h3 (noninc): y <= h3[x]
    #   h4 (noninc): y >= h4[x]
    tables = {}
    for (i, f, j, g) in raw_cons:
        if i == j:
            mi = blk_sizes[i]
            assert len(f) == mi and len(g) == mi
            mask = u_out.get(i)
            if mask is None:
                mask = [True] * mi
            changed = False
            for x in range(mi):
                if mask[x] and f[x] > g[x]:
                    mask[x] = False
                    changed = True
            if changed:
                u_out[i] = mask
            continue
        if i > j:
            i, j = j, i
            f, g = [-z for z in g], [-z for z in f]
        mi, mj = blk_sizes[i], blk_sizes[j]
        assert len(f) == mi and len(g) == mj
        sf = mono_sign(f)
        sg = mono_sign(g)
        tab = tables.get((i, j))
        if tab is None:
            tab = [[0] * mi, [mj - 1] * mi, [mj - 1] * mi, [0] * mi]
            tables[(i, j)] = tab
        if sf == 1 and sg == 1:
            h1 = tab[0]
            for x in range(mi):
                s = lower_bound_nondec(g, f[x])
                if s > h1[x]:
                    h1[x] = s
        elif sf == -1 and sg == -1:
            h2 = tab[1]
            for x in range(mi):
                s = upper_bound_ge_noninc(g, f[x]) - 1
                if s < h2[x]:
                    h2[x] = s
        elif sf == 1 and sg == -1:
            h3 = tab[2]
            for x in range(mi):
                s = upper_bound_ge_noninc(g, f[x]) - 1
                if s < h3[x]:
                    h3[x] = s
        else:  # sf == -1 and sg == 1
            h4 = tab[3]
            for x in range(mi):
                s = lower_bound_nondec(g, f[x])
                if s > h4[x]:
                    h4[x] = s
    b_out = []
    for (i, j), (h1, h2, h3, h4) in sorted(tables.items()):
        mj = blk_sizes[j]
        idj = list(range(mj))
        if any(z > 0 for z in h1):
            b_out.append((i, h1, j, idj))
        if any(z < mj - 1 for z in h2):
            b_out.append((j, idj, i, h2))
        if any(z < mj - 1 for z in h3):
            b_out.append((j, idj, i, h3))
        if any(z > 0 for z in h4):
            b_out.append((i, h4, j, idj))
    # Prune all-True unary masks
    u_out = {v: m for v, m in u_out.items() if not all(m)}
    return (u_out, b_out)


# ===========================================================================
# Three-Way Lifting Lemma
# ===========================================================================
def three_way_lift(La, pa, f, Lb, pb, g):
    """Exact 3-way partition of block pairs (u, v) admitting x in pa^{-1}(u),
    y in pb^{-1}(v) with f[x] <= g[y], where pa, pb are surjective monotone and
    f, g are monotone.
    """
    assert La >= 1 and Lb >= 1
    assert len(pa) == len(f) and len(pb) == len(g)
    mono_sign(pa)
    mono_sign(pb)
    mono_sign(f)
    mono_sign(g)

    l1 = [None] * La
    h1 = [None] * La
    for x, u in enumerate(pa):
        fx = f[x]
        if l1[u] is None:
            l1[u] = h1[u] = fx
        else:
            if fx < l1[u]:
                l1[u] = fx
            if fx > h1[u]:
                h1[u] = fx
    l2 = [None] * Lb
    h2 = [None] * Lb
    for y, v in enumerate(pb):
        gy = g[y]
        if l2[v] is None:
            l2[v] = h2[v] = gy
        else:
            if gy < l2[v]:
                l2[v] = gy
            if gy > h2[v]:
                h2[v] = gy
    assert all(z is not None for z in l1) and all(z is not None for z in l2)
    mono_sign(l1)
    mono_sign(h1)
    mono_sign(l2)
    mono_sign(h2)

    out = [("sep", h1, l2)]

    # Branch 2: l2[v] < l1[u] <= h2[v]  (intervals (l2[v], h2[v]] pairwise disjoint)
    ivs2 = sorted((l2[v], h2[v], v) for v in range(Lb) if l2[v] < h2[v])
    for idx in range(len(ivs2) - 1):
        assert ivs2[idx][1] <= ivs2[idx + 1][0]
    starts2 = [z[0] for z in ivs2]
    D2 = []
    phi2 = {}
    for u in range(La):
        val = l1[u]
        idx = bisect.bisect_left(starts2, val) - 1
        if idx >= 0 and ivs2[idx][0] < val <= ivs2[idx][1]:
            D2.append(u)
            phi2[u] = ivs2[idx][2]
    if D2:
        mono_sign([phi2[u] for u in D2])
        out.append(("a2b", D2, phi2))

    # Branch 3: l1[u] <= l2[v] < h1[u]  (intervals [l1[u], h1[u]) pairwise disjoint)
    ivs1 = sorted((l1[u], h1[u], u) for u in range(La) if l1[u] < h1[u])
    for idx in range(len(ivs1) - 1):
        assert ivs1[idx][1] <= ivs1[idx + 1][0]
    starts1 = [z[0] for z in ivs1]
    D3 = []
    psi3 = {}
    for v in range(Lb):
        val = l2[v]
        idx = bisect.bisect_right(starts1, val) - 1
        if idx >= 0 and ivs1[idx][0] <= val < ivs1[idx][1]:
            D3.append(v)
            psi3[v] = ivs1[idx][2]
    if D3:
        mono_sign([psi3[v] for v in D3])
        out.append(("b2a", D3, psi3))

    return out


# ===========================================================================
# Block2SAT-CSP FPT solver (Steps A, B, B2.1-B2.5)
# ===========================================================================
def step_a_eliminate(sizes, comps, intra, glob, glob_unary=None):
    STATS["step_a_calls"] += 1
    k = len(sizes)
    if any(m == 0 for m in sizes):
        return None
    bases = []
    nvars = 0
    for m in sizes:
        bases.append(nvars)
        nvars += max(0, m - 1)
    clauses = []
    for i, m in enumerate(sizes):
        bi = bases[i]
        for t in range(1, m - 1):
            add_clause(clauses, lit_not(lit_ge(bi, m, t + 1)), lit_ge(bi, m, t))
    if glob_unary:
        for i, mask in glob_unary.items():
            if not encode_unary_mask(clauses, bases[i], sizes[i], mask):
                return None
    for i, f, j, g in glob:
        if not encode_mono_le(clauses, bases[i], sizes[i], f, bases[j], sizes[j], g):
            return None
    for a, (vlist, La, bmap) in enumerate(comps):
        v0 = vlist[0]
        for vj in vlist[1:]:
            if not encode_mono_le(clauses, bases[v0], sizes[v0], bmap[v0], bases[vj], sizes[vj], bmap[vj]):
                return None
            if not encode_mono_le(clauses, bases[vj], sizes[vj], bmap[vj], bases[v0], sizes[v0], bmap[v0]):
                return None

    ans = solve_2sat(nvars, clauses)
    if ans is None:
        return None

    if not comps:
        res = []
        for i, m in enumerate(sizes):
            bi = bases[i]
            val = 0
            for t in range(1, m):
                if ans[bi + t - 1]:
                    val = t
            res.append(val)
        return ([], [], {}, [], lambda _: res)

    # Full implication graph including unit-clause edges (~a -> a)
    nlit = 2 * nvars
    adj = [[] for _ in range(nlit)]
    for a, b in clauses:
        adj[a ^ 1].append(b)
        if a != b:
            adj[b ^ 1].append(a)
    reach = [reach_from(nlit, adj, u) for u in range(nlit)]
    forced_true = {w for w in range(nlit) if reach[w ^ 1][w]}
    for w in forced_true:
        if (w ^ 1) in forced_true:
            return None

    blocked = []
    var_to_comp = {}
    for a, (vlist, La, bmap) in enumerate(comps):
        for v in vlist:
            var_to_comp[v] = a
            blocked.append(v)
    blocked.sort()
    STATS["step_a_unblocked_elims"] += (k - len(blocked))
    old_to_new = {v: idx for idx, v in enumerate(blocked)}
    kb = len(blocked)

    # Surviving values per blocked variable
    pre_surv = []
    for v in blocked:
        m = sizes[v]
        bv = bases[v]
        kept_v = []
        for x in range(m):
            lx_ge = None if x == 0 else 2 * (bv + x - 1)
            lx_gt = -1 if x == m - 1 else 2 * (bv + x)
            if lx_ge is not None and (lx_ge ^ 1) in forced_true:
                continue
            if lx_gt != -1 and lx_gt in forced_true:
                continue
            if lx_ge is not None and lx_gt != -1 and reach[lx_ge][lx_gt]:
                continue
            kept_v.append(x)
        if not kept_v:
            return None
        if len(kept_v) < kept_v[-1] - kept_v[0] + 1:
            STATS["step_a_gap_elims"] += 1
        pre_surv.append(kept_v)

    def lit_for(old_v, t):
        m = sizes[old_v]
        if t <= 0:
            return None
        if t >= m:
            return -1
        return 2 * (bases[old_v] + t - 1)

    raw_proj = []
    intra_extra = {}
    for ni in range(kb):
        vi = blocked[ni]
        si = pre_surv[ni]
        mi = len(si)
        ai = var_to_comp[vi]
        for nj in range(ni + 1, kb):
            vj = blocked[nj]
            sj = pre_surv[nj]
            mj = len(sj)
            aj = var_to_comp[vj]
            f1 = [0] * mi
            f2 = [mj - 1] * mi
            f3 = [mj - 1] * mi
            f4 = [0] * mi
            for p in range(mi):
                lp_ge = lit_for(vi, si[p])
                lp_le = lit_not(lit_for(vi, si[p] + 1))
                if lp_ge is not None and lp_ge != -1:
                    r = reach[lp_ge]
                    for q in range(mj):
                        lq_ge = lit_for(vj, sj[q])
                        if lq_ge is not None and lq_ge != -1:
                            if r[lq_ge] and q > f1[p]:
                                f1[p] = q
                            if r[lq_ge ^ 1] and q - 1 < f3[p]:
                                f3[p] = q - 1
                if lp_le is not None and lp_le != -1:
                    r = reach[lp_le]
                    for q in range(mj):
                        lq_ge = lit_for(vj, sj[q])
                        if lq_ge is not None and lq_ge != -1:
                            if r[lq_ge] and q > f4[p]:
                                f4[p] = q
                            if r[lq_ge ^ 1] and q - 1 < f2[p]:
                                f2[p] = q - 1
            assert is_nondec(f1) and is_nondec(f2) and is_noninc(f3) and is_noninc(f4)
            idj = list(range(mj))
            cons = []
            if any(z > 0 for z in f1):
                cons.append((ni, f1, nj, idj))
            if any(z < mj - 1 for z in f2):
                cons.append((nj, idj, ni, f2))
            if any(z < mj - 1 for z in f3):
                cons.append((nj, idj, ni, f3))
            if any(z > 0 for z in f4):
                cons.append((ni, f4, nj, idj))
            if ai != aj:
                raw_proj.extend(cons)
            else:
                intra_extra.setdefault(ai, []).extend(cons)

    # Restrict to common surviving blocks within each component (and drop blocks with all-False unary)
    final_surv = [None] * kb
    sub_idx = [None] * kb
    common_blocks = []
    for a, (vlist, La, bmap) in enumerate(comps):
        old_off = {}
        for v in vlist:
            cnt = {}
            mp = {}
            for x in range(sizes[v]):
                c = bmap[v][x]
                mp[x] = cnt.get(c, 0)
                cnt[c] = mp[x] + 1
            old_off[v] = mp
        common = set(range(La))
        for v in vlist:
            nv = old_to_new[v]
            common &= {bmap[v][x] for x in pre_surv[nv]}
        # Also remove blocks whose unary mask kills all surviving elements of some v
        live = set()
        for c in common:
            ud, _ = intra[(a, c)]
            ok_c = True
            for v in vlist:
                if v in ud:
                    mask = ud[v]
                    nv = old_to_new[v]
                    if not any(mask[old_off[v][x]] for x in pre_surv[nv] if bmap[v][x] == c):
                        ok_c = False
                        break
            if ok_c:
                live.add(c)
        if not live:
            return None
        common_sorted = sorted(live)
        common_blocks.append((common_sorted, old_off))
        for v in vlist:
            nv = old_to_new[v]
            kept = []
            sidx = []
            for p, x in enumerate(pre_surv[nv]):
                if bmap[v][x] in live:
                    kept.append(x)
                    sidx.append(p)
            assert kept
            final_surv[nv] = kept
            sub_idx[nv] = sidx

    new_sizes = [len(s) for s in final_surv]
    new_glob = [
        (i, [f[p] for p in sub_idx[i]], j, [g[q] for q in sub_idx[j]])
        for (i, f, j, g) in raw_proj
    ]
    assert len(new_glob) <= 2 * kb * (kb - 1)

    new_comps = []
    new_intra = {}
    for a, (vlist, La, bmap) in enumerate(comps):
        common_sorted, old_off = common_blocks[a]
        c_remap = {c: idx for idx, c in enumerate(common_sorted)}
        nvlist = [old_to_new[v] for v in vlist]
        nbmap = {old_to_new[v]: [c_remap[bmap[v][x]] for x in final_surv[old_to_new[v]]] for v in vlist}
        for nv in nvlist:
            assert is_nondec(nbmap[nv])
        new_comps.append((nvlist, len(common_sorted), nbmap))

        blk_ox = {v: {} for v in vlist}
        blk_nx = {old_to_new[v]: {} for v in vlist}
        for v in vlist:
            nv = old_to_new[v]
            for nx, ox in enumerate(final_surv[nv]):
                c = bmap[v][ox]
                blk_ox[v].setdefault(c, []).append(ox)
                blk_nx[nv].setdefault(c, []).append(nx)
        for c in common_sorted:
            nc = c_remap[c]
            ud_old, bl_old = intra[(a, c)]
            ud_new = {}
            for ov, mask in ud_old.items():
                nv = old_to_new[ov]
                ud_new[nv] = [mask[old_off[ov][ox]] for ox in blk_ox[ov][c]]
            raw_c = []
            for (oi, f, oj, g) in bl_old:
                ni, nj = old_to_new[oi], old_to_new[oj]
                nf = [f[old_off[oi][ox]] for ox in blk_ox[oi][c]]
                ng = [g[old_off[oj][ox]] for ox in blk_ox[oj][c]]
                raw_c.append((ni, nf, nj, ng))
            for (ni, f, nj, g) in intra_extra.get(a, []):
                nf = [f[sub_idx[ni][nx]] for nx in blk_nx[ni][c]]
                ng = [g[sub_idx[nj][nx]] for nx in blk_nx[nj][c]]
                raw_c.append((ni, nf, nj, ng))
            bsz = {nv: len(blk_nx[nv][c]) for nv in nvlist}
            new_intra[(a, nc)] = compress_intra(bsz, ud_new, raw_c)

    def recon(sub_assign):
        c2 = list(clauses)
        for nv, nx in enumerate(sub_assign):
            ov = blocked[nv]
            ox = final_surv[nv][nx]
            m = sizes[ov]
            bo = bases[ov]
            for t in range(1, m):
                l = 2 * (bo + t - 1)
                c2.append((l, l) if ox >= t else (l ^ 1, l ^ 1))
        ans2 = solve_2sat(nvars, c2)
        assert ans2 is not None, "Step A projection extension failed!"
        res = []
        for i, m in enumerate(sizes):
            bi = bases[i]
            val = 0
            for t in range(1, m):
                if ans2[bi + t - 1]:
                    val = t
            res.append(val)
        return res

    return (new_sizes, new_comps, new_intra, new_glob, recon)


def restrict_blocks(state, restrictions):
    sizes, comps, intra, keep, sep, det, orig_dom = state
    q = len(comps)
    allowed = [set(range(comps[a][1])) for a in range(q)]
    for a, st in restrictions.items():
        allowed[a] &= set(st)
        if not allowed[a]:
            return None
    changed = True
    while changed:
        changed = False
        for (a, b), phi in det.items():
            na = {u for u in allowed[a] if phi[u] in allowed[b]}
            if len(na) < len(allowed[a]):
                if not na:
                    return None
                allowed[a] = na
                changed = True
            img = {phi[u] for u in allowed[a]}
            nb = allowed[b] & img
            if len(nb) < len(allowed[b]):
                if not nb:
                    return None
                allowed[b] = nb
                changed = True
    remaps = []
    sorted_all = []
    for a in range(q):
        sa = sorted(allowed[a])
        sorted_all.append(sa)
        remaps.append({c: idx for idx, c in enumerate(sa)})
    k = len(sizes)
    var_sub = [None] * k
    new_sizes = list(sizes)
    new_comps = []
    new_orig_dom = list(orig_dom)
    for a, (vlist, La, bmap) in enumerate(comps):
        rm = remaps[a]
        new_bmap = {}
        for v in vlist:
            sub = [x for x in range(sizes[v]) if bmap[v][x] in rm]
            assert sub
            var_sub[v] = sub
            new_sizes[v] = len(sub)
            new_bmap[v] = [rm[bmap[v][x]] for x in sub]
            new_orig_dom[v] = [orig_dom[v][x] for x in sub]
        new_comps.append((vlist, len(sorted_all[a]), new_bmap))
    new_intra = {}
    for a in range(q):
        rm = remaps[a]
        for c in sorted_all[a]:
            new_intra[(a, rm[c])] = intra[(a, c)]
    new_keep = [
        (i, [f[p] for p in var_sub[i]], j, [g[q2] for q2 in var_sub[j]])
        for (i, f, j, g) in keep
    ]
    new_sep = [
        (a, [f[c] for c in sorted_all[a]], b, [g[d] for d in sorted_all[b]])
        for (a, f, b, g) in sep
    ]
    new_det = {}
    for (a, b), phi in det.items():
        nphi = [remaps[b][phi[c]] for c in sorted_all[a]]
        mono_sign(nphi)
        new_det[(a, b)] = nphi
    return (new_sizes, new_comps, new_intra, new_keep, new_sep, new_det, new_orig_dom)


def add_det_edge(state, a, b, D_list, phi_dict):
    sizes, comps, intra, keep, sep, det, orig_dom = state
    D_set = set(D_list)
    if (a, b) in det:
        old_phi = det[(a, b)]
        D_set = {u for u in D_set if old_phi[u] == phi_dict[u]}
        if not D_set:
            return None
    else:
        det = dict(det)
        arr = [0] * comps[a][1]
        for u in D_set:
            arr[u] = phi_dict[u]
        det[(a, b)] = arr
    return restrict_blocks((sizes, comps, intra, keep, sep, det, orig_dom), {a: D_set})


def compose_path_phi(det, start, target):
    adj = {}
    for (a, b), phi in det.items():
        adj.setdefault(a, []).append((b, phi))
    prev = {start: None}
    dq = deque([start])
    while dq:
        u = dq.popleft()
        if u == target:
            break
        for v, phi in adj.get(u, []):
            if v not in prev:
                prev[v] = (u, phi)
                dq.append(v)
    if target not in prev:
        return None
    phis = []
    cur = target
    while cur != start:
        u, phi = prev[cur]
        phis.append(phi)
        cur = u
    phis.reverse()
    res = list(phis[0])
    for phi in phis[1:]:
        res = [phi[z] for z in res]
    mono_sign(res)
    return res


def find_sccs_small(q, det):
    adj = [[False] * q for _ in range(q)]
    for i in range(q):
        adj[i][i] = True
    for (a, b) in det:
        adj[a][b] = True
    for m in range(q):
        for i in range(q):
            if adj[i][m]:
                for j in range(q):
                    if adj[m][j]:
                        adj[i][j] = True
    seen = [False] * q
    sccs = []
    for i in range(q):
        if not seen[i]:
            cc = [j for j in range(q) if adj[i][j] and adj[j][i]]
            for j in cc:
                seen[j] = True
            sccs.append(cc)
    return sccs, adj


def merge_two_comps(state, a, b):
    assert a != b
    sizes, comps, intra, keep, sep, det, orig_dom = state
    phi_ab = compose_path_phi(det, a, b)
    phi_ba = compose_path_phi(det, b, a)
    assert phi_ab is not None and phi_ba is not None
    Fa = [c for c in range(comps[a][1]) if phi_ba[phi_ab[c]] == c]
    Fb = [phi_ab[c] for c in Fa]
    state = restrict_blocks(state, {a: Fa, b: Fb})
    if state is None:
        return None
    sizes, comps, intra, keep, sep, det, orig_dom = state
    phi_ab = compose_path_phi(det, a, b)
    phi_ba = compose_path_phi(det, b, a)
    La = comps[a][1]
    assert comps[b][1] == La
    for c in range(La):
        assert phi_ba[phi_ab[c]] == c

    va_list, _, bmap_a = comps[a]
    vb_list, _, bmap_b = comps[b]
    flip_b = (La >= 2 and phi_ba[0] > phi_ba[-1])
    if flip_b:
        STATS["b21_merges_flip"] += 1
    else:
        STATS["b21_merges_noflip"] += 1

    new_orig_dom = list(orig_dom)
    new_bmap = dict(bmap_a)
    for v in vb_list:
        if flip_b:
            new_orig_dom[v] = list(reversed(orig_dom[v]))
            new_bmap[v] = [phi_ba[bmap_b[v][x]] for x in range(sizes[v] - 1, -1, -1)]
        else:
            new_bmap[v] = [phi_ba[bmap_b[v][x]] for x in range(sizes[v])]
        assert is_nondec(new_bmap[v])

    va_set = set(va_list)
    vb_set = set(vb_list)
    new_keep = []
    cross_ab = []
    for (i, f, j, g) in keep:
        if flip_b and i in vb_set:
            f = list(reversed(f))
        if flip_b and j in vb_set:
            g = list(reversed(g))
        if (i in va_set or i in vb_set) and (j in va_set or j in vb_set):
            cross_ab.append((i, f, j, g))
        else:
            new_keep.append((i, f, j, g))

    merged_vars = sorted(va_list + vb_list)
    blk_idx = {v: {} for v in merged_vars}
    for v in merged_vars:
        for x, c in enumerate(new_bmap[v]):
            blk_idx[v].setdefault(c, []).append(x)

    q = len(comps)
    new_comps = []
    comp_remap = {}
    for idx in range(q):
        if idx == b:
            continue
        nidx = len(new_comps)
        comp_remap[idx] = nidx
        if idx == a:
            new_comps.append((merged_vars, La, new_bmap))
        else:
            new_comps.append(comps[idx])
    na = comp_remap[a]

    new_intra = {}
    for idx in range(q):
        if idx == b or idx == a:
            continue
        nidx = comp_remap[idx]
        for c in range(comps[idx][1]):
            new_intra[(nidx, c)] = intra[(idx, c)]
    for c in range(La):
        cb = phi_ab[c]
        uda, bla = intra[(a, c)]
        udb, blb = intra[(b, cb)]
        ud_m = {v: list(m) for v, m in uda.items()}
        for v, m in udb.items():
            ud_m[v] = list(reversed(m)) if flip_b else list(m)
        raw_c = list(bla)
        for (i, f, j, g) in blb:
            if flip_b:
                raw_c.append((i, list(reversed(f)), j, list(reversed(g))))
            else:
                raw_c.append((i, f, j, g))
        for (i, f, j, g) in cross_ab:
            raw_c.append((i, [f[x] for x in blk_idx[i][c]], j, [g[x] for x in blk_idx[j][c]]))
        bsz = {v: len(blk_idx[v][c]) for v in merged_vars}
        new_intra[(na, c)] = compress_intra(bsz, ud_m, raw_c)

    valid_ca = set(range(La))
    new_sep = []
    for (u, f, v, g) in sep:
        if u == b:
            u = a
            f = [f[phi_ab[c]] for c in range(La)]
        if v == b:
            v = a
            g = [g[phi_ab[c]] for c in range(La)]
        if u == a and v == a:
            valid_ca = {c for c in valid_ca if f[c] <= g[c]}
        else:
            mono_sign(f)
            mono_sign(g)
            new_sep.append((comp_remap[u], f, comp_remap[v], g))

    new_det = {}
    pending = []
    for (u, v), phi in det.items():
        if u == a and v == b:
            valid_ca = {c for c in valid_ca if phi[c] == phi_ab[c]}
        elif u == b and v == a:
            valid_ca = {c for c in valid_ca if phi[phi_ab[c]] == c}
        elif u == b and v == b:
            valid_ca = {c for c in valid_ca if phi[phi_ab[c]] == phi_ab[c]}
        elif u == a and v == a:
            valid_ca = {c for c in valid_ca if phi[c] == c}
        elif u == b:
            pending.append((na, comp_remap[v], [phi[phi_ab[c]] for c in range(La)]))
        elif v == b:
            pending.append((comp_remap[u], na, [phi_ba[phi[d]] for d in range(comps[u][1])]))
        else:
            pending.append((comp_remap[u], comp_remap[v], phi))

    restr = {na: valid_ca}
    for (u, v, phi) in pending:
        if (u, v) in new_det:
            old = new_det[(u, v)]
            ok = {c for c in range(len(old)) if old[c] == phi[c]}
            restr[u] = (restr[u] & ok) if u in restr else ok
        else:
            new_det[(u, v)] = phi

    return restrict_blocks((sizes, new_comps, new_intra, new_keep, new_sep, new_det, new_orig_dom), restr)


def solve_step_b2(state):
    if state is None:
        return None
    sizes, comps, intra, keep, sep, det, orig_dom = state
    q = len(comps)
    # Remove any self-loops in det
    self_restr = {}
    clean_det = {}
    for (a, b), phi in det.items():
        if a == b:
            ok = {c for c in range(len(phi)) if phi[c] == c}
            self_restr[a] = self_restr.get(a, set(range(len(phi)))) & ok
        else:
            clean_det[(a, b)] = phi
    if self_restr:
        return solve_step_b2(restrict_blocks((sizes, comps, intra, keep, sep, clean_det, orig_dom), self_restr))

    # Step B2.1: Contract SCCs
    sccs, reach = find_sccs_small(q, det)
    for cc in sccs:
        if len(cc) >= 2:
            return solve_step_b2(merge_two_comps(state, cc[0], cc[1]))

    # Step B2.2: Break multi-sink reachability
    sinks = [a for a in range(q) if not any(a != b and reach[a][b] for b in range(q))]
    for a in range(q):
        rs = [s for s in sinks if reach[a][s]]
        if len(rs) >= 2:
            STATS["b22_multisink"] += 1
            s1, s2 = rs[0], rs[1]
            phi1 = compose_path_phi(det, a, s1)
            phi2 = compose_path_phi(det, a, s2)
            L1, L2 = comps[s1][1], comps[s2][1]
            assert len(set(phi1)) == L1 and len(set(phi2)) == L2
            a1 = [None] * L1
            for c, u in enumerate(phi1):
                if a1[u] is None:
                    a1[u] = c
            a2 = [None] * L2
            for c, v in enumerate(phi2):
                if a2[v] is None:
                    a2[v] = c
            psi1 = {u: phi2[a1[u]] for u in range(L1)}
            r1 = solve_step_b2(add_det_edge(state, s1, s2, list(range(L1)), psi1))
            if r1 is not None:
                return r1
            psi2 = {v: phi1[a2[v]] for v in range(L2)}
            return solve_step_b2(add_det_edge(state, s2, s1, list(range(L2)), psi2))

    sink_of = [next(s for s in sinks if reach[a][s]) for a in range(q)]

    # Step B2.3: Lift cross-tree sep constraints to roots
    for idx, (a, f, b, g) in enumerate(sep):
        r1, r2 = sink_of[a], sink_of[b]
        if r1 != r2 and not (a == r1 and b == r2):
            pi_a = list(range(comps[a][1])) if a == r1 else compose_path_phi(det, a, r1)
            pi_b = list(range(comps[b][1])) if b == r2 else compose_path_phi(det, b, r2)
            assert len(set(pi_a)) == comps[r1][1] and len(set(pi_b)) == comps[r2][1]
            for out in three_way_lift(comps[r1][1], pi_a, f, comps[r2][1], pi_b, g):
                if out[0] == "sep":
                    STATS["b23_sep"] += 1
                    _, h1, l2 = out
                    new_sep = list(sep)
                    new_sep[idx] = (r1, h1, r2, l2)
                    res = solve_step_b2((sizes, comps, intra, keep, new_sep, det, orig_dom))
                    if res is not None:
                        return res
                elif out[0] == "a2b":
                    STATS["b23_a2b"] += 1
                    _, D2, phi2 = out
                    res = solve_step_b2(add_det_edge(state, r1, r2, D2, phi2))
                    if res is not None:
                        return res
                else:
                    STATS["b23_b2a"] += 1
                    _, D3, psi3 = out
                    res = solve_step_b2(add_det_edge(state, r2, r1, D3, psi3))
                    if res is not None:
                        return res
            return None

    # Step B2.4: Additive decomposition over trees T_s and root blocks cs
    total_N = sum(sizes)
    sum_child_N = 0
    cur_k = len(sizes)
    sink_feas_witness = {}
    root_valid = {}

    for s in sinks:
        tree_nodes = [a for a in range(q) if sink_of[a] == s]
        non_root = [a for a in tree_nodes if a != s]
        Ls = comps[s][1]
        pi = {a: (list(range(Ls)) if a == s else compose_path_phi(det, a, s)) for a in tree_nodes}
        buckets = {a: [[] for _ in range(Ls)] for a in tree_nodes}
        for a in tree_nodes:
            for c, cs in enumerate(pi[a]):
                buckets[a][cs].append(c)

        t_vars = []
        v_to_a = {}
        for a in tree_nodes:
            for v in comps[a][0]:
                t_vars.append(v)
                v_to_a[v] = a
        t_vmap = {v: i for i, v in enumerate(t_vars)}
        t_keep = [(t_vmap[i], f, t_vmap[j], g) for (i, f, j, g) in keep if i in v_to_a]
        t_sep = [(a, f, b, g) for (a, f, b, g) in sep if sink_of[a] == s and sink_of[b] == s]
        t_det = [(a, b, phi) for (a, b), phi in det.items() if sink_of[a] == s]

        v_blks = {}
        for a in tree_nodes:
            for v in comps[a][0]:
                d = [[] for _ in range(comps[a][1])]
                for x, c in enumerate(comps[a][2][v]):
                    d[c].append(x)
                v_blks[v] = d

        valid_cs = []
        for cs in range(Ls):
            if any(not buckets[a][cs] for a in non_root):
                continue
            c_remaps = {a: {c: idx for idx, c in enumerate(buckets[a][cs])} for a in tree_nodes}
            sub_sizes = []
            sub_to_cur_x = []
            for v in t_vars:
                a = v_to_a[v]
                xs = []
                for c in buckets[a][cs]:
                    xs.extend(v_blks[v][c])
                sub_sizes.append(len(xs))
                sub_to_cur_x.append(xs)
            sum_child_N += sum(sub_sizes)

            sub_comps = []
            sub_intra = {}
            sub_blocked_cnt = 0
            for na, a in enumerate(non_root):
                nvlist = [t_vmap[v] for v in comps[a][0]]
                sub_blocked_cnt += len(nvlist)
                rm = c_remaps[a]
                nbmap = {
                    t_vmap[v]: [rm[comps[a][2][v][x]] for x in sub_to_cur_x[t_vmap[v]]]
                    for v in comps[a][0]
                }
                sub_comps.append((nvlist, len(buckets[a][cs]), nbmap))
                for c in buckets[a][cs]:
                    ud, bl = intra[(a, c)]
                    sub_intra[(na, rm[c])] = (
                        {t_vmap[v]: m for v, m in ud.items()},
                        [(t_vmap[i], f, t_vmap[j], g) for (i, f, j, g) in bl],
                    )
            assert sub_blocked_cnt <= cur_k - 1

            root_ud, root_bl = intra[(s, cs)]
            sub_unary = {t_vmap[v]: m for v, m in root_ud.items()}
            sub_glob = [(t_vmap[i], f, t_vmap[j], g) for (i, f, j, g) in root_bl]
            for (ni, f, nj, g) in t_keep:
                sub_glob.append((ni, [f[x] for x in sub_to_cur_x[ni]], nj, [g[x] for x in sub_to_cur_x[nj]]))
            for (a, f, b, g) in t_sep:
                va, vb = comps[a][0][0], comps[b][0][0]
                nva, nvb = t_vmap[va], t_vmap[vb]
                nf = [f[comps[a][2][va][x]] for x in sub_to_cur_x[nva]]
                ng = [g[comps[b][2][vb][x]] for x in sub_to_cur_x[nvb]]
                sub_glob.append((nva, nf, nvb, ng))
            for (a, b, phi) in t_det:
                va, vb = comps[a][0][0], comps[b][0][0]
                nva, nvb = t_vmap[va], t_vmap[vb]
                nf = [phi[comps[a][2][va][x]] for x in sub_to_cur_x[nva]]
                ng = [comps[b][2][vb][x] for x in sub_to_cur_x[nvb]]
                sub_glob.append((nva, nf, nvb, ng))
                sub_glob.append((nvb, ng, nva, nf))
            assert len(sub_glob) <= 10 * cur_k * cur_k

            STATS["b24_rec_calls"] += 1
            w = solve_block2sat(sub_sizes, sub_comps, sub_intra, sub_glob, sub_unary)
            if w is not None:
                valid_cs.append(cs)
                sink_feas_witness[(s, cs)] = {
                    t_vars[nv]: orig_dom[t_vars[nv]][sub_to_cur_x[nv][sx]]
                    for nv, sx in enumerate(w)
                }
        if not valid_cs:
            return None
        root_valid[s] = valid_cs

    assert sum_child_N <= total_N

    # Step B2.5: Final pure monotone 2-SAT on root variables
    s_idx = {s: i for i, s in enumerate(sinks)}
    r_sizes = [len(root_valid[s]) for s in sinks]
    r_cons = []
    for (a, f, b, g) in sep:
        ra, rb = sink_of[a], sink_of[b]
        if ra != rb:
            assert a == ra and b == rb
            r_cons.append((s_idx[a], [f[c] for c in root_valid[a]], s_idx[b], [g[c] for c in root_valid[b]]))
    r_ans = solve_mono_csp(r_sizes, r_cons)
    if r_ans is None:
        return None
    full = [None] * len(sizes)
    for i, s in enumerate(sinks):
        cs = root_valid[s][r_ans[i]]
        for ov, val in sink_feas_witness[(s, cs)].items():
            full[ov] = val
    return full


def solve_block2sat(sizes, comps, intra, glob, glob_unary=None):
    global _CUR_DEPTH
    _CUR_DEPTH += 1
    if _CUR_DEPTH > STATS["max_rec_depth"]:
        STATS["max_rec_depth"] = _CUR_DEPTH
    try:
        step_a = step_a_eliminate(sizes, comps, intra, glob, glob_unary)
        if step_a is None:
            return None
        nsizes, ncomps, nintra, nglob, recon = step_a
        if not ncomps:
            return recon([])
        var_to_comp = {}
        for a, (vlist, La, bmap) in enumerate(ncomps):
            for v in vlist:
                var_to_comp[v] = a
        orig_dom = [list(range(m)) for m in nsizes]
        init_state = (nsizes, ncomps, nintra, [], [], {}, orig_dom)

        def branch_raw(idx, state):
            if state is None:
                return None
            if idx == len(nglob):
                return solve_step_b2(state)
            i, f_orig, j, g_orig = nglob[idx]
            sizes_s, comps_s, intra_s, keep_s, sep_s, det_s, od_s = state
            a, b = var_to_comp[i], var_to_comp[j]
            assert a != b
            f = [f_orig[x] for x in od_s[i]]
            g = [g_orig[x] for x in od_s[j]]
            for out in three_way_lift(comps_s[a][1], comps_s[a][2][i], f, comps_s[b][1], comps_s[b][2][j], g):
                if out[0] == "sep":
                    STATS["b_sep"] += 1
                    _, h1, l2 = out
                    res = branch_raw(idx + 1, (sizes_s, comps_s, intra_s, keep_s, sep_s + [(a, h1, b, l2)], det_s, od_s))
                    if res is not None:
                        return res
                elif out[0] == "a2b":
                    STATS["b_a2b"] += 1
                    _, D2, phi2 = out
                    st2 = add_det_edge((sizes_s, comps_s, intra_s, keep_s + [(i, f, j, g)], sep_s, det_s, od_s), a, b, D2, phi2)
                    res = branch_raw(idx + 1, st2)
                    if res is not None:
                        return res
                else:
                    STATS["b_b2a"] += 1
                    _, D3, psi3 = out
                    st2 = add_det_edge((sizes_s, comps_s, intra_s, keep_s + [(i, f, j, g)], sep_s, det_s, od_s), b, a, D3, psi3)
                    res = branch_raw(idx + 1, st2)
                    if res is not None:
                        return res
            return None

        sub_w = branch_raw(0, init_state)
        return None if sub_w is None else recon(sub_w)
    finally:
        _CUR_DEPTH -= 1


# ===========================================================================
# General 4-shape B_1-EPG MIS FPT solver (Steps 0-4)
# Raw path representation:
#   ("0", x, y)             -- degenerate 0-edge path at (x, y)
#   ("H", r, l, u)          -- horizontal segment [l, u] on row r, l < u
#   ("V", c, d, t)          -- vertical segment [d, t] on col c, d < t
#   ("BL", c, r, u, t)      -- corner (c, r), hor [c, u], ver [r, t], c < u, r < t
#   ("TL", c, r, u, d)      -- corner (c, r), hor [c, u], ver [d, r], c < u, d < r
#   ("BR", c, r, l, t)      -- corner (c, r), hor [l, c], ver [r, t], l < c, r < t
#   ("TR", c, r, l, d)      -- corner (c, r), hor [l, c], ver [d, r], l < c, d < r
# ===========================================================================
def normalize_path(raw):
    """Convert raw path to (tp, r, c, l, u, d, t) or None for 0-edge path."""
    tp = raw[0]
    if tp == "0":
        return None
    if tp == "H":
        _, r, l, u = raw
        assert l < u
        return ("H", r, None, l, u, None, None)
    if tp == "V":
        _, c, d, t = raw
        assert d < t
        return ("V", None, c, None, None, d, t)
    if tp == "BL":
        _, c, r, u, t = raw
        assert c < u and r < t
        return ("BL", r, c, c, u, r, t)
    if tp == "TL":
        _, c, r, u, d = raw
        assert c < u and d < r
        return ("TL", r, c, c, u, d, r)
    if tp == "BR":
        _, c, r, l, t = raw
        assert l < c and r < t
        return ("BR", r, c, l, c, r, t)
    if tp == "TR":
        _, c, r, l, d = raw
        assert l < c and d < r
        return ("TR", r, c, l, c, d, r)
    raise ValueError(f"Unknown path type {tp}")


def path_intersects(p, q):
    if p is None or q is None:
        return False
    tp, rp, cp, lp, up, dp, top = p
    tq, rq, cq, lq, uq, dq, toq = q
    if tp != "V" and tq != "V" and rp == rq and max(lp, lq) < min(up, uq):
        return True
    if tp != "H" and tq != "H" and cp == cq and max(dp, dq) < min(top, toq):
        return True
    return False


def path_contains(p, q):
    """True iff E(q) subseteq E(p) (both >= 1 edge)."""
    tp, rp, cp, lp, up, dp, top = p
    tq, rq, cq, lq, uq, dq, toq = q
    if tq != "V":
        if tp == "V" or rp != rq or not (lp <= lq and uq <= up):
            return False
    if tq != "H":
        if tp == "H" or cp != cq or not (dp <= dq and toq <= top):
            return False
    return True


def mirsky_partition(items, lt_fn, key_fn):
    arr = sorted(items, key=key_fn)
    n = len(arr)
    h = [0] * n
    for i in range(n):
        best = 0
        for j in range(i):
            if lt_fn(arr[j], arr[i]) and h[j] > best:
                best = h[j]
        h[i] = best + 1
    mx = max(h) if h else 0
    if mx > STATS["mirsky_max_height"]:
        STATS["mirsky_max_height"] = mx
    if mx >= 2:
        STATS["mirsky_multi_chain_buckets"] += 1
    buckets = [[] for _ in range(mx)]
    for i in range(n):
        buckets[h[i] - 1].append(arr[i])
    return buckets


def verify_chain_monotonicity(src, tp, lst):
    ps = [p for _, p in lst]
    if src == "HV":
        if tp in ("BL", "TL"):
            assert all(ps[i][3] == ps[0][3] for i in range(len(ps)))
            assert all(ps[i][4] < ps[i + 1][4] for i in range(len(ps) - 1))
        else:
            assert all(ps[i][4] == ps[0][4] for i in range(len(ps)))
            assert all(ps[i][3] > ps[i + 1][3] for i in range(len(ps) - 1))
        if tp in ("BL", "BR"):
            assert all(ps[i][6] > ps[i + 1][6] for i in range(len(ps) - 1))
        else:
            assert all(ps[i][5] < ps[i + 1][5] for i in range(len(ps) - 1))
    elif src == "H":
        assert all(ps[i][1] == ps[0][1] for i in range(len(ps)))
        assert is_nondec([p[3] for p in ps]) and is_nondec([p[4] for p in ps])
        if tp != "H":
            assert is_nondec([p[2] for p in ps])
            # Check strict vertical monotonicity within each constant-c block
            for i in range(len(ps) - 1):
                if ps[i][2] == ps[i + 1][2]:
                    if tp == "BL":
                        assert ps[i][6] > ps[i + 1][6]
                    elif tp == "TL":
                        assert ps[i][5] < ps[i + 1][5]
                    elif tp == "BR":
                        assert ps[i][6] < ps[i + 1][6]
                    elif tp == "TR":
                        assert ps[i][5] > ps[i + 1][5]
    else:  # V
        assert all(ps[i][2] == ps[0][2] for i in range(len(ps)))
        assert is_nondec([p[5] for p in ps]) and is_nondec([p[6] for p in ps])
        if tp != "V":
            assert is_nondec([p[1] for p in ps])
            for i in range(len(ps) - 1):
                if ps[i][1] == ps[i + 1][1]:
                    if tp == "BL":
                        assert ps[i][4] > ps[i + 1][4]
                    elif tp == "BR":
                        assert ps[i][3] < ps[i + 1][3]
                    elif tp == "TL":
                        assert ps[i][4] < ps[i + 1][4]
                    elif tp == "TR":
                        assert ps[i][3] > ps[i + 1][3]


def gen_ordered_partitions(elems):
    if not elems:
        yield []
        return
    first, rest = elems[0], elems[1:]
    for op in gen_ordered_partitions(rest):
        for pos in range(len(op) + 1):
            yield op[:pos] + [[first]] + op[pos:]
        for pos in range(len(op)):
            yield op[:pos] + [op[pos] + [first]] + op[pos + 1:]


def solve_b1epg_mis(raw_paths, k, force_greedy_order=None):
    """Return list of k pairwise edge-disjoint indices into raw_paths, or None."""
    if k <= 0:
        return []
    # Step 0a: extract 0-edge paths
    norm = [normalize_path(rp) for rp in raw_paths]
    zero_idxs = [i for i, p in enumerate(norm) if p is None]
    if len(zero_idxs) >= k:
        return zero_idxs[:k]
    k_rem = k - len(zero_idxs)
    pos_items = [(i, p) for i, p in enumerate(norm) if p is not None]
    if len(pos_items) < k_rem:
        return None
    if k_rem == 1:
        return zero_idxs + [pos_items[0][0]]

    # Step 0b: independent coordinate compression into [1..2n]
    xs_set, ys_set = set(), set()
    for _, p in pos_items:
        tp, r, c, l, u, d, t = p
        if tp != "V":
            xs_set.add(l)
            xs_set.add(u)
            ys_set.add(r)
        if tp != "H":
            xs_set.add(c)
            ys_set.add(d)
            ys_set.add(t)
    x_map = {v: i + 1 for i, v in enumerate(sorted(xs_set))}
    y_map = {v: i + 1 for i, v in enumerate(sorted(ys_set))}
    comp_items = []
    for oi, p in pos_items:
        tp, r, c, l, u, d, t = p
        np = (
            tp,
            None if r is None else y_map[r],
            None if c is None else x_map[c],
            None if l is None else x_map[l],
            None if u is None else x_map[u],
            None if d is None else y_map[d],
            None if t is None else y_map[t],
        )
        comp_items.append((oi, np))

    # Step 0c: remove duplicates and edge-containing paths
    def edge_len(p):
        tp, r, c, l, u, d, t = p
        return (0 if tp == "V" else u - l) + (0 if tp == "H" else t - d)

    comp_items.sort(key=lambda iv: (edge_len(iv[1]), iv[0]))
    kept = []
    for oi, p in comp_items:
        if any(path_contains(p, q) for _, q in kept):
            continue
        kept.append((oi, p))
    if len(kept) < k_rem:
        return None

    # Step 1: greedy maximal independent set A
    scan = kept if force_greedy_order is None else sorted(kept, key=lambda iv: force_greedy_order.index(iv[0]) if iv[0] in force_greedy_order else 10**9)
    A = []
    for item in scan:
        if all(not path_intersects(item[1], q[1]) for q in A):
            A.append(item)
    if len(A) >= k_rem:
        return zero_idxs + [oi for oi, _ in A[:k_rem]]

    RA = {p[1] for _, p in A if p[0] != "V"}
    CA = {p[2] for _, p in A if p[0] != "H"}

    P_HV, P_H, P_V = {}, {}, {}
    for item in kept:
        _, p = item
        tp, r, c = p[0], p[1], p[2]
        in_r = (tp != "V" and r in RA)
        in_c = (tp != "H" and c in CA)
        if in_r and in_c:
            P_HV.setdefault((r, c, tp), []).append(item)
        elif in_r:
            P_H.setdefault((r, tp), []).append(item)
        elif in_c:
            P_V.setdefault((c, tp), []).append(item)
        else:
            raise AssertionError("Path missed maximal IS A")

    # Step 2: pruning + Mirsky decomposition into <= 12 * k_rem^2 chains
    chains = []
    for (r, c, tp), lst in sorted(P_HV.items()):
        lst.sort(key=lambda iv: iv[1][4] - iv[1][3])
        verify_chain_monotonicity("HV", tp, lst)
        chains.append(("HV", tp, lst))

    for (r, tp), lst in sorted(P_H.items()):
        if tp == "H":
            lst.sort(key=lambda iv: iv[1][3])
            verify_chain_monotonicity("H", tp, lst)
            chains.append(("H", tp, lst))
        elif tp in ("BL", "TL"):
            umin = {}
            for _, p in lst:
                c, u = p[2], p[4]
                if c not in umin or u < umin[c]:
                    umin[c] = u
            cols = sorted(umin)
            pruned = [iv for iv in lst if sum(1 for cp in cols if cp > iv[1][2] and umin[cp] <= iv[1][4]) <= k_rem - 1]
            STATS["mirsky_pruned_paths"] += len(lst) - len(pruned)
            if pruned:
                parts = mirsky_partition(
                    pruned,
                    lt_fn=lambda a, b: a[1][2] < b[1][2] and a[1][4] >= b[1][4],
                    key_fn=lambda a: (a[1][2], a[1][4]),
                )
                assert len(parts) <= k_rem
                for pt in parts:
                    verify_chain_monotonicity("H", tp, pt)
                    chains.append(("H", tp, pt))
        else:  # BR, TR
            lmax = {}
            for _, p in lst:
                c, l = p[2], p[3]
                if c not in lmax or l > lmax[c]:
                    lmax[c] = l
            cols = sorted(lmax)
            pruned = [iv for iv in lst if sum(1 for cp in cols if cp < iv[1][2] and lmax[cp] >= iv[1][3]) <= k_rem - 1]
            STATS["mirsky_pruned_paths"] += len(lst) - len(pruned)
            if pruned:
                parts = mirsky_partition(
                    pruned,
                    lt_fn=lambda a, b: a[1][2] < b[1][2] and a[1][3] >= b[1][3],
                    key_fn=lambda a: (a[1][2], a[1][3]),
                )
                assert len(parts) <= k_rem
                for pt in parts:
                    verify_chain_monotonicity("H", tp, pt)
                    chains.append(("H", tp, pt))

    for (c, tp), lst in sorted(P_V.items()):
        if tp == "V":
            lst.sort(key=lambda iv: iv[1][5])
            verify_chain_monotonicity("V", tp, lst)
            chains.append(("V", tp, lst))
        elif tp in ("BL", "BR"):
            tmin = {}
            for _, p in lst:
                r, top = p[1], p[6]
                if r not in tmin or top < tmin[r]:
                    tmin[r] = top
            rows = sorted(tmin)
            pruned = [iv for iv in lst if sum(1 for rp in rows if rp > iv[1][1] and tmin[rp] <= iv[1][6]) <= k_rem - 1]
            STATS["mirsky_pruned_paths"] += len(lst) - len(pruned)
            if pruned:
                parts = mirsky_partition(
                    pruned,
                    lt_fn=lambda a, b: a[1][1] < b[1][1] and a[1][6] >= b[1][6],
                    key_fn=lambda a: (a[1][1], a[1][6]),
                )
                assert len(parts) <= k_rem
                for pt in parts:
                    verify_chain_monotonicity("V", tp, pt)
                    chains.append(("V", tp, pt))
        else:  # TL, TR
            dmax = {}
            for _, p in lst:
                r, d = p[1], p[5]
                if r not in dmax or d > dmax[r]:
                    dmax[r] = d
            rows = sorted(dmax)
            pruned = [iv for iv in lst if sum(1 for rp in rows if rp < iv[1][1] and dmax[rp] >= iv[1][5]) <= k_rem - 1]
            STATS["mirsky_pruned_paths"] += len(lst) - len(pruned)
            if pruned:
                parts = mirsky_partition(
                    pruned,
                    lt_fn=lambda a, b: a[1][1] < b[1][1] and a[1][5] >= b[1][5],
                    key_fn=lambda a: (a[1][1], a[1][5]),
                )
                assert len(parts) <= k_rem
                for pt in parts:
                    verify_chain_monotonicity("V", tp, pt)
                    chains.append(("V", tp, pt))

    assert len(chains) <= 12 * k_rem * k_rem

    # Steps 3-4: guess k_rem-multiset of chains and reduce to Block2SAT-CSP
    for tup in combinations_with_replacement(chains, k_rem):
        ans = _solve_chain_tuple(tup, k_rem)
        if ans is not None:
            return zero_idxs + ans
    return None


def _solve_chain_tuple(tup, k_rem):
    srcs = [c[0] for c in tup]
    typs = [c[1] for c in tup]
    lists = [c[2] for c in tup]
    # Fast exact check: for fixed HV corner (r, c), at most 2 and only {BL, TR} or {TL, BR}
    hv_corner = {}
    for i in range(k_rem):
        if srcs[i] == "HV":
            key = (lists[i][0][1][1], lists[i][0][1][2])
            hv_corner.setdefault(key, []).append(i)
    for vs in hv_corner.values():
        if len(vs) > 2:
            return None
        if len(vs) == 2 and {typs[vs[0]], typs[vs[1]]} not in ({"BL", "TR"}, {"TL", "BR"}):
            return None

    h_bent = [i for i in range(k_rem) if srcs[i] == "H" and typs[i] != "H"]
    v_bent = [i for i in range(k_rem) if srcs[i] == "V" and typs[i] != "V"]

    row_groups = {}
    for i in range(k_rem):
        if srcs[i] in ("HV", "H"):
            row_groups.setdefault(lists[i][0][1][1], []).append(i)
    col_groups = {}
    for i in range(k_rem):
        if srcs[i] in ("HV", "V"):
            col_groups.setdefault(lists[i][0][1][2], []).append(i)
    r_orders_list = [list(permutations(g)) for g in row_groups.values()]
    c_orders_list = [list(permutations(g)) for g in col_groups.values()]

    for h_op in gen_ordered_partitions(h_bent):
        bad = False
        dom_sub = [list(range(len(lists[i]))) for i in range(k_rem)]
        h_comps = []
        for cls in h_op:
            by_r = {}
            for i in cls:
                by_r.setdefault(lists[i][0][1][1], []).append(i)
            for vs in by_r.values():
                if len(vs) > 2 or (len(vs) == 2 and {typs[vs[0]], typs[vs[1]]} not in ({"BL", "TR"}, {"TL", "BR"})):
                    bad = True
                    break
            if bad:
                break
            if len(cls) >= 2:
                common = None
                for i in cls:
                    cs = {lists[i][x][1][2] for x in dom_sub[i]}
                    common = cs if common is None else (common & cs)
                if not common:
                    bad = True
                    break
                for i in cls:
                    dom_sub[i] = [x for x in dom_sub[i] if lists[i][x][1][2] in common]
                h_comps.append((cls, sorted(common)))
        if bad:
            continue

        for v_op in gen_ordered_partitions(v_bent):
            bad2 = False
            dom2 = [list(s) for s in dom_sub]
            v_comps = []
            for cls in v_op:
                by_c = {}
                for i in cls:
                    by_c.setdefault(lists[i][0][1][2], []).append(i)
                for vs in by_c.values():
                    if len(vs) > 2 or (len(vs) == 2 and {typs[vs[0]], typs[vs[1]]} not in ({"BL", "TR"}, {"TL", "BR"})):
                        bad2 = True
                        break
                if bad2:
                    break
                if len(cls) >= 2:
                    common = None
                    for i in cls:
                        rs = {lists[i][x][1][1] for x in dom2[i]}
                        common = rs if common is None else (common & rs)
                    if not common:
                        bad2 = True
                        break
                    for i in cls:
                        dom2[i] = [x for x in dom2[i] if lists[i][x][1][1] in common]
                    v_comps.append((cls, sorted(common)))
            if bad2:
                continue

            sizes = [len(dom2[i]) for i in range(k_rem)]
            cur_p = [[lists[i][x][1] for x in dom2[i]] for i in range(k_rem)]
            comps = []
            intra = {}

            for cls, cs_sorted in h_comps:
                STATS["b1epg_shared_col_comps"] += 1
                a = len(comps)
                rm = {c: idx for idx, c in enumerate(cs_sorted)}
                bmap = {i: [rm[p[2]] for p in cur_p[i]] for i in cls}
                comps.append((sorted(cls), len(cs_sorted), bmap))
                blk_p = {i: [[] for _ in range(len(cs_sorted))] for i in cls}
                for i in cls:
                    for p in cur_p[i]:
                        blk_p[i][rm[p[2]]].append(p)
                for ci in range(len(cs_sorted)):
                    raw_c = []
                    for i, j in combinations(cls, 2):
                        ri, rj = cur_p[i][0][1], cur_p[j][0][1]
                        if ri == rj:
                            continue
                        lo_i, hi_i = (i, j) if ri < rj else (j, i)
                        tlo, thi = typs[lo_i], typs[hi_i]
                        if tlo in ("BL", "BR") and thi in ("BL", "BR"):
                            rhi = cur_p[hi_i][0][1]
                            raw_c.append((lo_i, [p[6] for p in blk_p[lo_i][ci]], lo_i, [rhi] * len(blk_p[lo_i][ci])))
                        elif tlo in ("TL", "TR") and thi in ("TL", "TR"):
                            rlo = cur_p[lo_i][0][1]
                            raw_c.append((hi_i, [rlo] * len(blk_p[hi_i][ci]), hi_i, [p[5] for p in blk_p[hi_i][ci]]))
                        elif tlo in ("BL", "BR") and thi in ("TL", "TR"):
                            raw_c.append((lo_i, [p[6] for p in blk_p[lo_i][ci]], hi_i, [p[5] for p in blk_p[hi_i][ci]]))
                    bsz = {i: len(blk_p[i][ci]) for i in cls}
                    intra[(a, ci)] = compress_intra(bsz, {}, raw_c)

            for cls, rs_sorted in v_comps:
                STATS["b1epg_shared_row_comps"] += 1
                a = len(comps)
                rm = {r: idx for idx, r in enumerate(rs_sorted)}
                bmap = {i: [rm[p[1]] for p in cur_p[i]] for i in cls}
                comps.append((sorted(cls), len(rs_sorted), bmap))
                blk_p = {i: [[] for _ in range(len(rs_sorted))] for i in cls}
                for i in cls:
                    for p in cur_p[i]:
                        blk_p[i][rm[p[1]]].append(p)
                for ri_idx in range(len(rs_sorted)):
                    raw_c = []
                    for i, j in combinations(cls, 2):
                        ci, cj = cur_p[i][0][2], cur_p[j][0][2]
                        if ci == cj:
                            continue
                        lo_i, hi_i = (i, j) if ci < cj else (j, i)
                        tlo, thi = typs[lo_i], typs[hi_i]
                        if tlo in ("BL", "TL") and thi in ("BL", "TL"):
                            chi = cur_p[hi_i][0][2]
                            raw_c.append((lo_i, [p[4] for p in blk_p[lo_i][ri_idx]], lo_i, [chi] * len(blk_p[lo_i][ri_idx])))
                        elif tlo in ("BR", "TR") and thi in ("BR", "TR"):
                            clo = cur_p[lo_i][0][2]
                            raw_c.append((hi_i, [clo] * len(blk_p[hi_i][ri_idx]), hi_i, [p[3] for p in blk_p[hi_i][ri_idx]]))
                        elif tlo in ("BL", "TL") and thi in ("BR", "TR"):
                            raw_c.append((lo_i, [p[4] for p in blk_p[lo_i][ri_idx]], hi_i, [p[3] for p in blk_p[hi_i][ri_idx]]))
                    bsz = {i: len(blk_p[i][ri_idx]) for i in cls}
                    intra[(a, ri_idx)] = compress_intra(bsz, {}, raw_c)

            base_glob = []
            for pos in range(len(h_op) - 1):
                i, j = h_op[pos][0], h_op[pos + 1][0]
                base_glob.append((i, [p[2] + 1 for p in cur_p[i]], j, [p[2] for p in cur_p[j]]))
            for pos in range(len(v_op) - 1):
                i, j = v_op[pos][0], v_op[pos + 1][0]
                base_glob.append((i, [p[1] + 1 for p in cur_p[i]], j, [p[1] for p in cur_p[j]]))

            for r_ords in product(*r_orders_list):
                rg = list(base_glob)
                for ord_r in r_ords:
                    for pos in range(len(ord_r) - 1):
                        i, j = ord_r[pos], ord_r[pos + 1]
                        rg.append((i, [p[4] for p in cur_p[i]], j, [p[3] for p in cur_p[j]]))
                for c_ords in product(*c_orders_list):
                    cg = list(rg)
                    for ord_c in c_ords:
                        for pos in range(len(ord_c) - 1):
                            i, j = ord_c[pos], ord_c[pos + 1]
                            cg.append((i, [p[6] for p in cur_p[i]], j, [p[5] for p in cur_p[j]]))
                    w = solve_block2sat(sizes, comps, intra, cg)
                    if w is not None:
                        return [lists[i][dom2[i][w[i]]][0] for i in range(k_rem)]
    return None


# ===========================================================================
# Independent brute-force oracles (unit-grid-edge sets for small coords)
# ===========================================================================
def raw_path_unit_edges(rp):
    """Explicit set of undirected unit grid edges for small-coordinate raw path."""
    tp = rp[0]
    if tp == "0":
        return frozenset()
    edges = set()
    if tp == "H":
        _, r, l, u = rp
        for x in range(l, u):
            edges.add(("H", x, r))
    elif tp == "V":
        _, c, d, t = rp
        for y in range(d, t):
            edges.add(("V", c, y))
    elif tp == "BL":
        _, c, r, u, t = rp
        for x in range(c, u):
            edges.add(("H", x, r))
        for y in range(r, t):
            edges.add(("V", c, y))
    elif tp == "TL":
        _, c, r, u, d = rp
        for x in range(c, u):
            edges.add(("H", x, r))
        for y in range(d, r):
            edges.add(("V", c, y))
    elif tp == "BR":
        _, c, r, l, t = rp
        for x in range(l, c):
            edges.add(("H", x, r))
        for y in range(r, t):
            edges.add(("V", c, y))
    elif tp == "TR":
        _, c, r, l, d = rp
        for x in range(l, c):
            edges.add(("H", x, r))
        for y in range(d, r):
            edges.add(("V", c, y))
    return frozenset(edges)


def check_b1epg_witness(raw_paths, witness, k):
    assert witness is not None
    assert len(witness) == k and len(set(witness)) == k
    for idx in witness:
        assert 0 <= idx < len(raw_paths)
    norm = [normalize_path(raw_paths[i]) for i in witness]
    for a, b in combinations(norm, 2):
        assert not path_intersects(a, b)


def brute_b1epg_mis_edges(raw_paths, k):
    """Independent brute-force oracle using explicit unit-grid-edge sets."""
    if k == 0:
        return []
    esets = [raw_path_unit_edges(rp) for rp in raw_paths]
    for idxs in combinations(range(len(raw_paths)), k):
        if all(esets[a].isdisjoint(esets[b]) for a, b in combinations(idxs, 2)):
            return list(idxs)
    return None


def verify_b2s_witness(sizes, comps, intra, glob, x, glob_unary=None):
    for i, m in enumerate(sizes):
        if not (0 <= x[i] < m):
            return False
    if glob_unary:
        for i, mask in glob_unary.items():
            if not mask[x[i]]:
                return False
    for i, f, j, g in glob:
        if f[x[i]] > g[x[j]]:
            return False
    for a, (vlist, La, bmap) in enumerate(comps):
        c = bmap[vlist[0]][x[vlist[0]]]
        for v in vlist[1:]:
            if bmap[v][x[v]] != c:
                return False
        off = {v: sum(1 for z in range(x[v]) if bmap[v][z] == c) for v in vlist}
        ud, bl = intra[(a, c)]
        for v, mask in ud.items():
            if not mask[off[v]]:
                return False
        for i, f, j, g in bl:
            if f[off[i]] > g[off[j]]:
                return False
    return True


def brute_b2s(sizes, comps, intra, glob, glob_unary=None):
    for x in product(*[range(m) for m in sizes]):
        if verify_b2s_witness(sizes, comps, intra, glob, x, glob_unary):
            return list(x)
    return None


def gen_mono(rng, m, lo=0, hi=10):
    arr = [rng.randint(lo, hi) for _ in range(m)]
    arr.sort()
    if rng.randrange(2) == 1:
        arr.reverse()
    return arr


# ===========================================================================
# Test suites
# ===========================================================================
def test_ast_zero_float():
    with open(__file__, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=__file__)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex"):
            raise AssertionError(f"Non-exact constant found: {node.value!r}")
        if isinstance(node, ast.Div):
            raise AssertionError(f"True division `/` found at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id in ("float", "complex"):
            raise AssertionError(f"Non-exact type reference `{node.id}` at line {node.lineno}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in {"ast", "bisect", "collections", "itertools", "random", "sys"}, alias.name
        if isinstance(node, ast.ImportFrom):
            assert node.module in {"collections", "itertools"}, node.module
    return "PASS (0 float/complex literals or refs, 0 `/` ops, 100% stdlib)"


def test_encode_mono_le():
    rng = random.Random(101)
    for _ in range(2000):
        mi = rng.randint(1, 6)
        mj = rng.randint(1, 6)
        same = (rng.randrange(5) == 0)
        if same:
            mj = mi
        f = gen_mono(rng, mi, -3, 5)
        g = gen_mono(rng, mj, -3, 5)
        if same:
            for x in range(mi):
                mask = {0: [z == x for z in range(mi)]}
                got = solve_mono_csp([mi], [(0, f, 0, g)], mask) is not None
                exp = (f[x] <= g[x])
                assert got == exp
        else:
            for x in range(mi):
                for y in range(mj):
                    mask = {0: [z == x for z in range(mi)], 1: [z == y for z in range(mj)]}
                    got = solve_mono_csp([mi, mj], [(0, f, 1, g)], mask) is not None
                    exp = (f[x] <= g[y])
                    assert got == exp
    return "PASS (2000 random monotone pairs incl. self-constraints)"


def test_three_way_lift():
    rng = random.Random(202)
    for _ in range(3000):
        La = rng.randint(1, 5)
        Lb = rng.randint(1, 5)
        pa = []
        for u in range(La):
            pa.extend([u] * rng.randint(1, 3))
        if rng.randrange(2) == 1:
            pa.reverse()
        pb = []
        for v in range(Lb):
            pb.extend([v] * rng.randint(1, 3))
        if rng.randrange(2) == 1:
            pb.reverse()
        f = gen_mono(rng, len(pa), -2, rng.choice([0, 2, 6, 12]))
        g = gen_mono(rng, len(pb), -2, rng.choice([0, 2, 6, 12]))
        outs = three_way_lift(La, pa, f, Lb, pb, g)
        for u in range(La):
            xs = [x for x, c in enumerate(pa) if c == u]
            for v in range(Lb):
                ys = [y for y, c in enumerate(pb) if c == v]
                exists_ok = any(f[x] <= g[y] for x in xs for y in ys)
                all_ok = all(f[x] <= g[y] for x in xs for y in ys)
                covered = False
                for out in outs:
                    if out[0] == "sep":
                        _, h1, l2 = out
                        if h1[u] <= l2[v]:
                            assert all_ok, "sep branch unsound!"
                            covered = True
                    elif out[0] == "a2b":
                        _, D2, phi2 = out
                        if u in phi2 and phi2[u] == v:
                            covered = True
                    else:
                        _, D3, psi3 = out
                        if v in psi3 and psi3[v] == u:
                            covered = True
                if exists_ok:
                    assert covered, "three_way_lift missed a feasible (u, v)!"
    return "PASS (3000 random lifting instances, exact exhaustiveness + soundness)"


def test_pathological_b2s():
    # 1. Anti-monotone 2-cycle SCC merge (flip_b = True) with Pair 4 + Pair 3
    # Comp 0: vars [0, 1], L=4, each block size 2, Pair 4 (b0 + b1 >= 1)
    # Comp 1: vars [2, 3], L=4, each block size 2, Pair 3 (b2 + b3 <= 1)
    # Global: x0 + x2 == 7 (forces block c0 + c1 == 3, anti-monotone bijection!)
    sizes = [8, 8, 8, 8]
    bm = [0, 0, 1, 1, 2, 2, 3, 3]
    comps = [([0, 1], 4, {0: bm, 1: bm}), ([2, 3], 4, {2: bm, 3: bm})]
    intra = {}
    for c in range(4):
        intra[(0, c)] = ({}, [(0, [1, 0], 1, [0, 1])])   # 1-b0 <= b1 <=> b0+b1 >= 1
        intra[(1, c)] = ({}, [(2, [0, 1], 3, [1, 0])])   # b2 <= 1-b3 <=> b2+b3 <= 1
    # x0 + x2 == 7: x0 <= 7 - x2 and 7 - x2 <= x0
    glob_sat = [
        (0, list(range(8)), 2, [7 - z for z in range(8)]),
        (2, [7 - z for z in range(8)], 0, list(range(8))),
        # Force c0 == 1 via x1 in [2..3]
        (0, [2] * 8, 1, list(range(8))),
        (1, list(range(8)), 0, [3] * 8),
        # Also force x1 + x3 == 7 (consistent: x0=(1,0)=2, x1=(1,1)=3, x2=(2,1)=5, x3=(2,0)=4)
        (1, list(range(8)), 3, [7 - z for z in range(8)]),
        (3, [7 - z for z in range(8)], 1, list(range(8))),
    ]
    b0_flip = STATS["b21_merges_flip"]
    w = solve_block2sat(sizes, comps, intra, glob_sat)
    assert w is not None and verify_b2s_witness(sizes, comps, intra, glob_sat, w)
    # Now force x0 <= 2 and x1 <= 2 (so with c0 == 1, x0 = 2, x1 = 2 -> b0=b1=0, violates Pair 4!)
    glob_unsat = list(glob_sat) + [(0, list(range(8)), 0, [2] * 8), (1, list(range(8)), 1, [2] * 8)]
    assert solve_block2sat(sizes, comps, intra, glob_unsat) is None
    # Force x0, x1 even (b0=b1=0 for all c) -> UNSAT across all 4 blocks with anti-monotone SCC flip!
    glob_unsat2_u = {0: [z % 2 == 0 for z in range(8)], 1: [z % 2 == 0 for z in range(8)]}
    assert solve_block2sat(sizes, comps, intra, glob_sat[:2], glob_unsat2_u) is None
    # Force x2 even & x3 even (b2=b3=0 => x0=x1 odd => b0=b1=1, SAT!)
    glob_sat2_u = {2: [z % 2 == 0 for z in range(8)], 3: [z % 2 == 0 for z in range(8)]}
    w2 = solve_block2sat(sizes, comps, intra, glob_sat[:2] + glob_sat[4:], glob_sat2_u)
    assert w2 is not None and verify_b2s_witness(sizes, comps, intra, glob_sat[:2] + glob_sat[4:], w2, glob_sat2_u)
    # Also force an all-branches UNSAT anti-monotone 2-cycle across all 4 blocks (no single-block pin):
    # Both Comp 0 and Comp 1 have Pair 4 (b0+b1>=1 and b2+b3>=1), x0+x2==7, x1+x3==7, x0==x1 -> b0=1 and 1-b0=1 UNSAT!
    intra_both_p4 = {}
    for c in range(4):
        intra_both_p4[(0, c)] = ({}, [(0, [1, 0], 1, [0, 1])])
        intra_both_p4[(1, c)] = ({}, [(2, [1, 0], 3, [0, 1])])
    id8 = list(range(8))
    rev8 = [7 - z for z in range(8)]
    glob_cyc_unsat = [(0, id8, 2, rev8), (2, rev8, 0, id8), (1, id8, 3, rev8), (3, rev8, 1, id8), (0, id8, 1, id8), (1, id8, 0, id8)]
    assert solve_block2sat(sizes, comps, intra_both_p4, glob_cyc_unsat) is None
    assert STATS["b21_merges_flip"] > b0_flip, "Expected anti-monotone flip SCC merge!"

    # 2. Explicit multi-sink diamond (a -> s1, a -> s2) with staggered coarse blocks!
    # Comp 0 (fine): L=6, block size 1 (size 6)
    # Comp 1 (s1): blocks {0,1}, {2,3}, {4,5} (L=3, block size 2, size 6)
    # Comp 2 (s2): blocks {0}, {1,2}, {3,4}, {5} (L=4, sizes 1,2,2,1, size 6)
    # Wait: make a have L=6, size 6, equalities x0 == x1 and x0 == x2 via unblocked var? Direct x0==x1, x0==x2!
    # Plus Pair 4 on a second var in comp 1 and comp 2.
    s_d = [6, 6, 6, 6, 6]
    bm0 = [0, 1, 2, 3, 4, 5]
    bm1 = [0, 0, 1, 1, 2, 2]
    bm2 = [0, 1, 1, 2, 2, 3]
    c_d = [([0], 6, {0: bm0}), ([1, 3], 3, {1: bm1, 3: bm1}), ([2, 4], 4, {2: bm2, 4: bm2})]
    i_d = {}
    for c in range(6):
        i_d[(0, c)] = ({}, [])
    for c in range(3):
        i_d[(1, c)] = ({}, [(1, [1, 0], 3, [0, 1])])   # b1 + b3 >= 1
    i_d[(2, 0)] = ({}, [])
    i_d[(2, 1)] = ({}, [(2, [0, 1], 4, [1, 0])])       # b2 + b4 <= 1
    i_d[(2, 2)] = ({}, [(2, [0, 1], 4, [1, 0])])       # b2 + b4 <= 1
    i_d[(2, 3)] = ({}, [])
    # Force x0 == x1 == x2 (gives 0 -> 1 and 0 -> 2!) and x3 == x1, x4 == x2
    id6 = list(range(6))
    g_d = [
        (0, id6, 1, id6), (1, id6, 0, id6),
        (0, id6, 2, id6), (2, id6, 0, id6),
        (1, id6, 3, id6), (3, id6, 1, id6),
        (2, id6, 4, id6), (4, id6, 2, id6),
    ]
    # Restrict x0 to {1, 2, 3, 4}: x0=1 => bm1 offset 1 (1+1>=1 ok), bm2 block 1 offset 0 (0+0<=1 ok) -> SAT!
    # Restrict x0 to {2}: bm1 blk 1 off 0 (fails b1+b3>=1!) -> UNSAT!
    for x0_val, exp in [(1, True), (2, False), (3, True), (4, False)]:
        # forbid all except x0_val via x0 == x0_val
        gu = {0: [z == x0_val for z in range(6)]}
        got = solve_block2sat(s_d, c_d, i_d, g_d, gu)
        assert (got is not None) == exp
        if got is not None:
            assert verify_b2s_witness(s_d, c_d, i_d, g_d, got, gu)

    # 3. 3-level nested Pair 4 + Pair 3 with Step B2.3 lifting & large N = 160 (too huge for brute force, exact math!)
    # K0: L0=4, blk size 8 (N=32) — var 0, 1
    # K1: L1=16, blk size 2 (N=32) — var 2, 3 (each K0 block contains 4 K1 blocks!)
    # K2: L2=16, blk size 2 (N=32) — var 4, 5 (inside K0 block via var 1!)
    # Plus unblocked var 6 (size 32) connecting x0 == x6 == x2!
    # Plus independent K3: L3=4, blk size 8 (N=32) — var 7, 8, separated constraint x2 <= x7!
    M = 32
    s_n = [M] * 9
    bm_coarse = [z // 8 for z in range(M)]
    bm_fine = [z // 2 for z in range(M)]
    c_n = [
        ([0, 1], 4, {0: bm_coarse, 1: bm_coarse}),
        ([2, 3], 16, {2: bm_fine, 3: bm_fine}),
        ([4, 5], 16, {4: bm_fine, 5: bm_fine}),
        ([7, 8], 4, {7: bm_coarse, 8: bm_coarse}),
    ]
    i_n = {}
    for c in range(4):
        # K0: local offset of 0 + local offset of 1 >= 7
        i_n[(0, c)] = ({}, [(0, [7 - t for t in range(8)], 1, list(range(8)))])
        # K3: local offset of 7 + local offset of 8 <= 3
        i_n[(3, c)] = ({}, [(7, list(range(8)), 8, [3 - t for t in range(8)])])
    for c in range(16):
        # K1: b2 + b3 >= 1; K2: b4 + b5 <= 1
        i_n[(1, c)] = ({}, [(2, [1, 0], 3, [0, 1])])
        i_n[(2, c)] = ({}, [(4, [0, 1], 5, [1, 0])])
    idM = list(range(M))
    g_n = [
        (0, idM, 6, idM), (6, idM, 0, idM),
        (6, idM, 2, idM), (2, idM, 6, idM),
        (1, idM, 4, idM), (4, idM, 1, idM),
        (2, idM, 7, idM),  # K1 <= K3 (forces Step B2.3 lifting!)
        (3, idM, 2, idM),  # x3 <= x2 => if b2=0 then b3=0, so b2=1 (x2 odd)
        (4, idM, 5, idM),  # x4 <= x5 => if b4=1 then b5=1, so b4=0 (x4 even)
        # Pin x2 >= 24 (K0 block 3: [24..31]) and x7 <= 31
        (2, [24] * M, 2, idM),
        # Also pin x7 <= 25 (so x2 in {24, 25}; since x2 odd, x2 = 25, off0 = 1 => off1 >= 6 => x1 in {30, 31}; x4 even => x4 = 30!)
        (7, idM, 7, [25] * M),
    ]
    wn = solve_block2sat(s_n, c_n, i_n, g_n)
    assert wn is not None and verify_b2s_witness(s_n, c_n, i_n, g_n, wn)
    assert wn[2] == 25 and wn[4] == 30
    # Now pin x7 <= 24: x2 must be 24 (even), violating b2 = 1 -> UNSAT!
    g_n_bad = g_n[:-1] + [(7, idM, 7, [24] * M)]
    assert solve_block2sat(s_n, c_n, i_n, g_n_bad) is None
    # 4. Explicit Rule B2.3 a2b + b2a coverage test (cross-tree non-root lifting, both SAT and UNSAT, verified vs brute force!)
    # K0 (root 1): var 0, L0=2, bm=[0,0,1,1]; K1 (child 1): var 1, L1=4, bm=[0,1,2,3]
    # K2 (root 2): var 2, L2=2, bm=[0,0,1,1]; K3 (child 2): var 3, L3=4, bm=[0,1,2,3]
    # x0 == x1 (K1 -> K0), x2 == x3 (K3 -> K2), and f(x1) <= g(x3) with f=[1,4,7,10], g=[0,2,3,8]:
    # On K0: u=0 -> [1,4], u=1 -> [7,10]; on K2: v=0 -> [0,2], v=1 -> [3,8].
    # Thus (u=0,v=0): 0 < 1 <= 2 (a2b!); (u=0,v=1): 1 <= 3 < 4 (b2a!); (u=1,v=1): 3 < 7 <= 8 (a2b!).
    # Make UNSAT via 2-var intra-block XOR (b0 != b4) + global x0 == x4 (Step A keeps all 4 values alive!)
    id4 = [0, 1, 2, 3]
    s_b23 = [4, 4, 4, 4, 4]
    c_b23 = [
        ([0, 4], 2, {0: [0, 0, 1, 1], 4: [0, 0, 1, 1]}),
        ([1], 4, {1: [0, 1, 2, 3]}),
        ([2], 2, {2: [0, 0, 1, 1]}),
        ([3], 4, {3: [0, 1, 2, 3]}),
    ]
    g_b23 = [
        (0, id4, 1, id4), (1, id4, 0, id4),
        (2, id4, 3, id4), (3, id4, 2, id4),
        (1, [1, 4, 7, 10], 3, [0, 2, 3, 8]),
    ]
    i_b23_u = {
        (0, 0): ({}, [(0, [1, 0], 4, [0, 1]), (0, [0, 1], 4, [1, 0])]),  # b0 != b4
        (0, 1): ({}, [(0, [1, 0], 4, [0, 1]), (0, [0, 1], 4, [1, 0])]),
        (2, 0): ({}, []),
        (2, 1): ({}, []),
    }
    for c in range(4):
        i_b23_u[(1, c)] = ({}, [])
        i_b23_u[(3, c)] = ({}, [])
    g_b23_u = g_b23 + [(0, id4, 4, id4), (4, id4, 0, id4)]  # x0 == x4 contradicts b0 != b4
    assert solve_block2sat(s_b23, c_b23, i_b23_u, g_b23_u) is None
    assert brute_b2s(s_b23, c_b23, i_b23_u, g_b23_u) is None
    assert solve_block2sat(s_b23, c_b23, i_b23_u, g_b23) is not None
    wb = solve_block2sat(s_b23, c_b23, i_b23_u, g_b23, {1: [True, False, False, False], 3: [False, True, False, False]})
    assert wb is not None and verify_b2s_witness(s_b23, c_b23, i_b23_u, g_b23, wb)
    # Also directly invoke solve_step_b2 on a 4-comp state with sep=[(1, f, 3, g)] to exercise both a2b and b2a
    st_b23 = (
        s_b23, c_b23, i_b23_u, [],
        [(1, [1, 4, 7, 10], 3, [0, 2, 3, 8])],
        {(1, 0): [0, 0, 1, 1], (3, 2): [0, 0, 1, 1]},
        [list(range(4)) for _ in range(5)],
    )
    assert solve_step_b2(st_b23) is not None
    # Contradictory intra-block constraints on both blocks of K0 force all 3 branches of Rule B2.3 to execute
    xor_and_eq = [(0, [1, 0], 4, [0, 1]), (0, [0, 1], 4, [1, 0]), (0, [0, 1], 4, [0, 1]), (4, [0, 1], 0, [0, 1])]
    st_b23_u2 = (
        s_b23, c_b23,
        {**i_b23_u, (0, 0): ({}, xor_and_eq), (0, 1): ({}, xor_and_eq)},
        [], [(1, [1, 4, 7, 10], 3, [0, 2, 3, 8])],
        {(1, 0): [0, 0, 1, 1], (3, 2): [0, 0, 1, 1]},
        [list(range(4)) for _ in range(5)],
    )
    assert solve_step_b2(st_b23_u2) is None
    assert STATS["b23_a2b"] > 0 and STATS["b23_b2a"] > 0

    return "PASS (anti-monotone SCC flip, multi-sink diamond, Rule B2.3 a2b/b2a, 3-level nested N=288)"


def test_fuzz_b2s():
    rng = random.Random(20261229)
    sat = unsat = 0
    for _ in range(3500):
        k = rng.randint(1, 6)
        q = rng.randint(0, min(k, 4))
        perm = list(range(k))
        rng.shuffle(perm)
        cv = [[] for _ in range(q)]
        for idx, v in enumerate(perm):
            if idx < q:
                cv[idx].append(v)
            else:
                r = rng.randint(0, q)
                if r < q:
                    cv[r].append(v)
        sizes = [0] * k
        comps = []
        intra = {}
        for a in range(q):
            La = rng.randint(1, 4)
            bmap = {}
            bsz = {}
            for v in cv[a]:
                bs = [rng.randint(1, 2 if k >= 5 else 3) for _ in range(La)]
                bm = []
                for c, s in enumerate(bs):
                    bm.extend([c] * s)
                sizes[v] = len(bm)
                bmap[v] = bm
                bsz[v] = bs
            comps.append((sorted(cv[a]), La, bmap))
            for c in range(La):
                raw_c = []
                for _ in range(rng.randint(0, 3)):
                    vi = rng.choice(cv[a])
                    vj = rng.choice(cv[a])
                    raw_c.append((vi, gen_mono(rng, bsz[vi][c], 0, 3), vj, gen_mono(rng, bsz[vj][c], 0, 3)))
                ud = {}
                if rng.randrange(4) == 0:
                    vi = rng.choice(cv[a])
                    ud[vi] = [rng.randrange(3) != 0 for _ in range(bsz[vi][c])]
                intra[(a, c)] = compress_intra({v: bsz[v][c] for v in cv[a]}, ud, raw_c)
        for v in range(k):
            if sizes[v] == 0:
                sizes[v] = rng.randint(1, 5)
        ps = 1
        for m in sizes:
            ps *= m
        if ps > 10000:
            continue
        glob = []
        for _ in range(rng.randint(0, 7)):
            vi = rng.randrange(k)
            vj = rng.randrange(k)
            hi = rng.choice([2, 5, 10])
            f = gen_mono(rng, sizes[vi], 0, hi)
            g = gen_mono(rng, sizes[vj], 0, hi)
            glob.append((vi, f, vj, g))
            if vi != vj and rng.randrange(4) == 0:
                glob.append((vj, g, vi, f))
        gu = {}
        if rng.randrange(4) == 0:
            vi = rng.randrange(k)
            gu[vi] = [rng.randrange(4) != 0 for _ in range(sizes[vi])]
        got = solve_block2sat(sizes, comps, intra, glob, gu if gu else None)
        exp = brute_b2s(sizes, comps, intra, glob, gu if gu else None)
        assert (got is None) == (exp is None), f"Mismatch: got={got} exp={exp}"
        if got is not None:
            assert verify_b2s_witness(sizes, comps, intra, glob, got, gu if gu else None)
            sat += 1
        else:
            unsat += 1
    return f"PASS (sat={sat}, unsat={unsat}, total={sat + unsat})"


def make_eq_rect(cL, rB, M, vals_a=None, vals_b=None, vals_c=None, vals_d=None):
    cR = cL + M + 1
    rT = rB + M + 1
    va = range(1, M + 1) if vals_a is None else vals_a
    vb = range(1, M + 1) if vals_b is None else vals_b
    vc = range(1, M + 1) if vals_c is None else vals_c
    vd = range(1, M + 1) if vals_d is None else vals_d
    ps = []
    for x in va:
        ps.append(("BL", cL, rB, cL + x, rB + M + 1 - x))
    for x in vb:
        ps.append(("BR", cR, rB, cR - (M + 1 - x), rB + x))
    for x in vc:
        ps.append(("TR", cR, rT, cR - x, rT - (M + 1 - x)))
    for x in vd:
        ps.append(("TL", cL, rT, cL + M + 1 - x, rT - x))
    return ps


def test_pathological_b1epg():
    # 1. Empty, k=0, k=1, 0-edge paths, duplicates, containment, huge/negative coords
    assert solve_b1epg_mis([], 0) == []
    assert solve_b1epg_mis([], 1) is None
    zpaths = [("0", 5, 5), ("0", 5, 5), ("0", -10**18, 10**18)]
    w = solve_b1epg_mis(zpaths, 3)
    check_b1epg_witness(zpaths, w, 3)
    assert solve_b1epg_mis(zpaths, 4) is None

    big = 10**18
    huge = [
        ("H", -big, -big, big),
        ("BL", -big, -big, 0, 0),       # contains H? no, H goes to +big
        ("H", -big, -big, -big + 1),    # contained in both -> kills both!
        ("V", 0, -big, big),
        ("TR", big, big, 1, 0),
        ("TR", big, big, 1, 0),         # exact duplicate
        ("0", -big, -big),
    ]
    w = solve_b1epg_mis(huge, 4)
    check_b1epg_witness(huge, w, 4)
    assert solve_b1epg_mis(huge, 5) is None

    # 2. Same-corner all 4 shapes -> alpha = 2 (BL+TR or TL+BR), both in HV and in H/V
    corner4 = [("BL", 2, 2, 3, 3), ("TR", 2, 2, 1, 1), ("TL", 2, 2, 3, 1), ("BR", 2, 2, 1, 3)]
    w = solve_b1epg_mis(corner4, 2)
    check_b1epg_witness(corner4, w, 2)
    assert solve_b1epg_mis(corner4, 3) is None

    # 3. 4-shape equality rectangle (scout-2): disjoint subsets -> alpha=3, singleton overlap -> alpha=4!
    rect_yes = make_eq_rect(0, 0, 8, vals_a=[2, 4, 6, 8], vals_b=[1, 6, 7], vals_c=[3, 5, 6], vals_d=[6, 7, 8])
    w = solve_b1epg_mis(rect_yes, 4)
    check_b1epg_witness(rect_yes, w, 4)
    assert solve_b1epg_mis(rect_yes, 5) is None
    rect_no = make_eq_rect(0, 0, 8, vals_a=[2, 4, 8], vals_b=[1, 6, 7], vals_c=[3, 5, 6], vals_d=[6, 7, 8])
    assert solve_b1epg_mis(rect_no, 4) is None
    w3 = solve_b1epg_mis(rect_no, 3)
    check_b1epg_witness(rect_no, w3, 3)

    # 4. scout-2 P_i sandwich obstruction (overlapping TR clique sandwiched between fixed BL and TR groups on row r=10)
    r = 10
    sand = []
    # Left fixed-corner group at (0, r) (BL) and right fixed-corner group at (100, r) (TR)
    for t in range(1, 10):
        sand.append(("BL", 0, r, 40 + t, r + 20 - t))
    for t in range(1, 10):
        sand.append(("TR", 100, r, 55 + t, t))
    # Sandwiched TR paths P_i on row r with hor=[i, i+12], ver=[r-5, r] for i=45..55 (all share [55, 57]!)
    for i in range(45, 56):
        sand.append(("TR", i + 12, r, i, r - 5))
    # Best left is 41, best right is 64, gap [41, 64] = length 23 >= 12 -> YES (alpha = 3)!
    w = solve_b1epg_mis(sand, 3)
    check_b1epg_witness(sand, w, 3)
    assert solve_b1epg_mis(sand, 4) is None
    # Tighten left to 50 and right to 61: gap [50, 61] = length 11 < 12 -> NO (alpha = 2)!
    sand_no = [("BL", 0, r, 50, r + 5), ("TR", 100, r, 61, r - 5)] + [("TR", i + 12, r, i, r - 5) for i in range(45, 56)]
    assert solve_b1epg_mis(sand_no, 3) is None
    assert brute_b1epg_mis_edges(sand_no, 3) is None

    # 5. Explicit BL+TL Pair 4 shared-unknown-column gadget in B_1-EPG (k = 6!)
    # On same unknown col c, M1 (BL) and M2 (TL) are disjoint iff 2 - b1 <= 1 + b2 <=> b1 + b2 >= 1!
    # With c0 = 3, w1 = 6, w2 = 6: c >= 3 and 2c+b <= 6 forces c=3, b1=b2=0 -> UNSAT (alpha=5)!
    # With c0 = 3, w1 = 7, w2 = 6: c=3, b1=1, b2=0 -> SAT (alpha=6)!
    def make_pair4_epg_clean(c0, w1, w2):
        ps = [
            ("BL", -2, 0, c0, 5),       # L1
            ("TR", 102, 0, 40 + w1, -5),  # R1
            ("TL", -1, 10, c0, 5),      # L2
            ("BR", 101, 10, 40 + w2, 15),  # R2
        ]
        for c in range(1, 7):
            for b in (0, 1):
                ps.append(("BL", c, 0, 40 + 2 * c + b, 2 - b))
                ps.append(("TL", c, 10, 40 + 2 * c + b, 1 + b))
        return ps

    p4_sat = make_pair4_epg_clean(3, 7, 6)
    p4_unsat = make_pair4_epg_clean(3, 6, 6)
    # Wait: in make_pair4_epg_clean, greedy A picks L1, R1, L2, R2 (size 4), forcing k=6 > 4!
    w = solve_b1epg_mis(p4_sat, 6)
    check_b1epg_witness(p4_sat, w, 6)
    assert solve_b1epg_mis(p4_unsat, 6) is None

    # 6. Explicit Mirsky pruning + multi-height chain test (k=3, n=25, nested BL paths with blockers)
    mp = []
    # 20 BL paths on row 0: for c=1..20, hor=[c, 100 - c], ver=[0, 5] (strictly nested -> height = 20 before pruning, pruned to 3!)
    for c in range(1, 21):
        mp.append(("BL", c, 0, 100 - c, 5))
    # Plus 2 TR paths blocking columns 20 and 19 vertically, and left/right H segments on row 0!
    mp.append(("TR", 20, 10, 18, 2))
    mp.append(("TR", 19, 10, 15, 2))
    mp.append(("V", 18, 0, 5))
    mp.append(("V", 17, 0, 5))
    # Now columns 20, 19, 18, 17 can be blocked, check k=3 vs brute force!
    # Wait: for k=3, max independent set on row 0 is 1 (all share [20, 80]), plus TRs on row 10 and Vs on cols 17,18 -> k=5!
    # Restrict to 12 BL paths + 2 TL paths on row 2 sharing [0, 30] and blocking cols 12, 11!
    mp2 = [("BL", c, 0, 50 - c, 5) for c in range(1, 13)]
    mp2 += [("TL", 12, 5, 20, 1), ("TL", 11, 5, 20, 1), ("TR", 100, 0, 39, -2)]
    # Here: BL(12)=[12,38] avoids TR=[39,100], collides with TL(12) on col 12.
    # BL(11)=[11,39] avoids TR=[39,100], collides with TL(11) on col 11.
    # BL(10)=[10,40] hits TR=[39,100]!
    # So to get k=3: pick TL(12) + BL(11) + TR (all disjoint!) -> YES!
    # Now block BOTH col 12 and col 11 with a single path? No, replace TR with [38, 100] and keep only TL(12):
    # BL(12)=[12,38] avoids TR=[38,100], hits TL(12). BL(11)=[11,39] hits TR=[38,100]! So alpha=2!
    b0_pr = STATS["mirsky_pruned_paths"]
    w = solve_b1epg_mis(mp2, 3)
    check_b1epg_witness(mp2, w, 3)
    mp2_no = [("BL", c, 0, 50 - c, 5) for c in range(1, 13)] + [("TL", 12, 5, 20, 1), ("TR", 100, 0, 38, -2)]
    assert solve_b1epg_mis(mp2_no, 3) is None
    assert brute_b1epg_mis_edges(mp2_no, 3) is None
    assert brute_b1epg_mis_edges(mp2, 3) is not None
    assert STATS["mirsky_pruned_paths"] > b0_pr
    return "PASS (0-edge, huge 1e18, duplicates, containment, 4-corner, eq-rect, sandwich, Pair4 k=6, Mirsky k=3)"


def gen_raw_path(rng, W, H, rows_pool, cols_pool):
    tp = rng.choice(["BL", "TL", "BR", "TR", "BL", "TL", "BR", "TR", "H", "V"])
    if tp == "H":
        r = rng.choice(rows_pool)
        l = rng.randint(0, W - 1)
        u = rng.randint(l + 1, W)
        return ("H", r, l, u)
    if tp == "V":
        c = rng.choice(cols_pool)
        d = rng.randint(0, H - 1)
        t = rng.randint(d + 1, H)
        return ("V", c, d, t)
    if rng.randrange(10) < 7:
        r = rng.choice(rows_pool)
        c = rng.randint(0, W)
    else:
        r = rng.randint(0, H)
        c = rng.choice(cols_pool)
    if tp == "BL" and c < W and r < H:
        return ("BL", c, r, rng.randint(c + 1, W), rng.randint(r + 1, H))
    if tp == "TL" and c < W and r > 0:
        return ("TL", c, r, rng.randint(c + 1, W), rng.randint(0, r - 1))
    if tp == "BR" and c > 0 and r < H:
        return ("BR", c, r, rng.randint(0, c - 1), rng.randint(r + 1, H))
    if tp == "TR" and c > 0 and r > 0:
        return ("TR", c, r, rng.randint(0, c - 1), rng.randint(0, r - 1))
    return None


def test_fuzz_b1epg():
    rng = random.Random(314159)
    tested = yes_c = no_c = 0
    for _ in range(1800):
        W = rng.choice([2, 3, 4, 5, 6])
        H = rng.choice([2, 3, 4, 5])
        rows_pool = rng.sample(range(H + 1), min(H + 1, rng.choice([1, 2])))
        cols_pool = rng.sample(range(W + 1), min(W + 1, rng.choice([1, 2])))
        n = rng.randint(6, 13)
        paths = []
        for _ in range(n):
            p = gen_raw_path(rng, W, H, rows_pool, cols_pool)
            if p is not None:
                paths.append(p)
        if len(paths) < 5:
            continue
        alpha = 0
        for kk in range(1, 5):
            if brute_b1epg_mis_edges(paths, kk) is not None:
                alpha = kk
            else:
                break
        if alpha >= 4:
            continue
        for kk, exp_yes in [(alpha, True), (alpha + 1, False)]:
            if kk < 2 or kk > 4:
                continue
            # Only count hard instances where greedy |A| < kk (so algorithm cannot short-circuit)
            A = []
            for p in paths:
                if all(not path_intersects(normalize_path(p), normalize_path(q)) for q in A):
                    A.append(p)
            if len(A) >= kk:
                continue
            got = solve_b1epg_mis(paths, kk)
            assert (got is not None) == exp_yes, f"B1EPG mismatch k={kk} exp={exp_yes} got={got} paths={paths}"
            if got is not None:
                check_b1epg_witness(paths, got, kk)
                # Also cross-check with explicit unit-edge sets!
                es = [raw_path_unit_edges(paths[i]) for i in got]
                assert all(es[a].isdisjoint(es[b]) for a, b in combinations(range(kk), 2))
                yes_c += 1
            else:
                no_c += 1
            tested += 1
    return f"PASS (tested={tested}, ALL greedy |A|<k, yes={yes_c}, no={no_c})"


def main():
    r0 = test_ast_zero_float()
    print(f"[1/6] ast_zero_float:     {r0}")
    r1 = test_encode_mono_le()
    print(f"[2/6] encode_mono_le:     {r1}")
    r2 = test_three_way_lift()
    print(f"[3/6] three_way_lift:     {r2}")
    r3 = test_pathological_b2s()
    print(f"[4/6] pathological_b2s:   {r3}")
    r4 = test_fuzz_b2s()
    print(f"[5/6] fuzz_b2s:           {r4}")
    r5 = test_pathological_b1epg()
    print(f"[6a/6] pathological_b1epg: {r5}")
    r6 = test_fuzz_b1epg()
    print(f"[6b/6] fuzz_b1epg:        {r6}")

    # Assert every single proof branch was actively executed!
    required_pos = [
        "step_a_gap_elims",
        "step_a_unblocked_elims",
        "intra_compress_calls",
        "b_sep",
        "b_a2b",
        "b_b2a",
        "b21_merges_noflip",
        "b21_merges_flip",
        "b22_multisink",
        "b23_sep",
        "b23_a2b",
        "b23_b2a",
        "b24_rec_calls",
        "mirsky_pruned_paths",
        "mirsky_multi_chain_buckets",
        "b1epg_shared_col_comps",
        "b1epg_shared_row_comps",
    ]
    missing = [key for key in required_pos if STATS[key] <= 0]
    assert not missing, f"Uncovered proof branches: {missing}"
    assert STATS["max_rec_depth"] >= 4, f"Expected max_rec_depth >= 4, got {STATS['max_rec_depth']}"
    assert STATS["mirsky_max_height"] >= 3, f"Expected mirsky_max_height >= 3, got {STATS['mirsky_max_height']}"
    print("COVERAGE STATS:", STATS)
    print("ALL CHECKS PASSED: B1_EPG_MIS_FPT_VERIFY_PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
