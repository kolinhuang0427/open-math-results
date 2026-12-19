"""Independent zero-float verifier for Groshaus-Soulignac-Terlisky
(arXiv:1210.7269v2, Problem 1) — star k-coloring and star k-choosability on
chordal and chordal K_{k+2}-free graphs — in
targets/gst-1210.7269-star-chordal/PROOF.md.

Written strictly from arXiv:1210.7269v2 and PROOF.md without reading the
author's verify.py or scratch notes. Pure int arithmetic (zero floats, zero ast.Div).
"""

from __future__ import annotations

import ast
from collections import deque
from itertools import combinations, product
import random
import sys
from typing import Dict, FrozenSet, List, Set, Tuple


def make_random_chordal(rng: random.Random, n: int, max_clique_cap: int | None = None) -> List[int]:
    """Generate chordal graph adjacency bitmasks via PEO addition (clique <= max_clique_cap)."""
    adj = [0] * n
    for v in range(1, n):
        # Find all cliques in 0..v-1 of size <= (max_clique_cap - 1) if capped,
        # or pick a random clique starting from a random vertex u < v
        u = rng.randrange(v)
        cl = [u]
        cands = [w for w in range(v) if w != u and ((adj[u] >> w) & 1)]
        rng.shuffle(cands)
        target_sz = rng.randint(0, len(cands) + 1)
        if max_clique_cap is not None:
            target_sz = min(target_sz, max_clique_cap - 1)
        if target_sz == 0:
            continue
        for w in cands:
            if len(cl) >= target_sz:
                break
            if all((adj[x] >> w) & 1 for x in cl):
                cl.append(w)
        for x in cl:
            adj[v] |= 1 << x
            adj[x] |= 1 << v
    return adj


def is_star_coloring_direct(n: int, adj: List[int], col: Tuple[int, ...]) -> bool:
    """Direct check against maximal stars: no monochromatic K_{1,r} (r >= 1) maximal."""
    # Check size-2 maximal stars (true-twin edges)
    for u in range(n):
        nu = adj[u] | (1 << u)
        for v in range(u + 1, n):
            if ((adj[u] >> v) & 1) and col[u] == col[v]:
                nv = adj[v] | (1 << v)
                if nu == nv:
                    return False
    # Check size >= 3 maximal stars centered at v: maximal independent set in H_v = N(v)
    for v in range(n):
        nb_mask = adj[v]
        if nb_mask == 0:
            continue
        cv = col[v]
        same_nbs = [u for u in range(n) if ((nb_mask >> u) & 1) and col[u] == cv]
        if len(same_nbs) < 2:
            continue
        # Search for an independent set I subseteq same_nbs dominating all of nb_mask
        def dfs(idx: int, chosen: int, dom: int) -> bool:
            if (dom & nb_mask) == nb_mask:
                # Independent set of size >= 2 (since if size 1 {u}, u dominates N(v), check)
                return chosen.bit_count() >= 2
            if idx == len(same_nbs):
                return False
            # Prune if remaining cannot cover uncovered vertices of nb_mask
            rem = 0
            for j in range(idx, len(same_nbs)):
                u = same_nbs[j]
                if not (adj[u] & chosen):
                    rem |= adj[u] | (1 << u)
            if ((dom | rem) & nb_mask) != nb_mask:
                return False
            u = same_nbs[idx]
            if not (adj[u] & chosen):
                if dfs(idx + 1, chosen | (1 << u), dom | adj[u] | (1 << u)):
                    return True
            return dfs(idx + 1, chosen, dom)

        if dfs(0, 0, 0):
            return False
    return True


def is_star_coloring_lemma1(n: int, adj: List[int], col: Tuple[int, ...]) -> bool:
    """Exact Lemma 1 check (with N_G(v) != empty explicit)."""
    for u in range(n):
        nu = adj[u] | (1 << u)
        for v in range(u + 1, n):
            if ((adj[u] >> v) & 1) and col[u] == col[v] and nu == (adj[v] | (1 << v)):
                return False
    for v in range(n):
        nb_mask = adj[v]
        if nb_mask == 0:
            continue
        nv_closed = nb_mask | (1 << v)
        av = [
            u for u in range(n)
            if ((nb_mask >> u) & 1) and col[u] == col[v] and (nv_closed & ~(adj[u] | (1 << u))) != 0
        ]
        if not av:
            continue
        # Search for any IDS I subseteq av of G[nb_mask]
        def dfs(idx: int, chosen: int, dom: int) -> bool:
            if (dom & nb_mask) == nb_mask:
                return chosen != 0
            if idx == len(av):
                return False
            u = av[idx]
            if not (adj[u] & chosen):
                if dfs(idx + 1, chosen | (1 << u), dom | adj[u] | (1 << u)):
                    return True
            return dfs(idx + 1, chosen, dom)

        if dfs(0, 0, 0):
            return False
    return True


# ---------------------------------------------------------------------------
# Nice Clique-Tree Decomposition & Lemma 3 DP (Parts 3 & 4)
# ---------------------------------------------------------------------------

def build_nice_clique_tree(n: int, adj: List[int]):
    """Build maximal cliques via Bron-Kerbosch, MST clique tree (max overlap), then nice binary TD."""
    cliques: List[FrozenSet[int]] = []

    def bk(R: int, P: int, X: int) -> None:
        if P == 0 and X == 0:
            c = frozenset(i for i in range(n) if (R >> i) & 1)
            cliques.append(c)
            return
        ux = P | X
        u = (ux & -ux).bit_length() - 1
        cands = P & ~adj[u]
        while cands:
            lsb = cands & -cands
            v = lsb.bit_length() - 1
            cands ^= lsb
            bk(R | lsb, P & adj[v], X & adj[v])
            P ^= lsb
            X |= lsb

    if n == 0:
        return [("leaf", (), (), ())]
    bk(0, (1 << n) - 1, 0)
    assert cliques
    m = len(cliques)
    # Prim's maximum-weight spanning tree by |C_i & C_j|
    in_tree = [False] * m
    in_tree[0] = True
    children: List[List[int]] = [[] for _ in range(m)]
    for _ in range(m - 1):
        best_w = -1
        best_p, best_c = -1, -1
        for i in range(m):
            if not in_tree[i]:
                continue
            for j in range(m):
                if in_tree[j]:
                    continue
                w = len(cliques[i] & cliques[j])
                if w > best_w:
                    best_w = w
                    best_p, best_c = i, j
        in_tree[best_c] = True
        children[best_p].append(best_c)

    # Convert to nice TD nodes: list of (kind, bag_tuple, child_idxs, extra_v)
    nodes: List[Tuple[str, Tuple[int, ...], Tuple[int, ...], int]] = []

    def add_node(kind: str, bag: Tuple[int, ...], ch: Tuple[int, ...], xv: int = -1) -> int:
        idx = len(nodes)
        nodes.append((kind, bag, ch, xv))
        return idx

    def transition_chain(cur_id: int, cur_bag: Set[int], tgt_bag: Set[int]) -> int:
        # Forget cur_bag \ tgt_bag, then Introduce tgt_bag \ cur_bag
        for v in sorted(cur_bag - tgt_bag):
            cur_bag = set(cur_bag)
            cur_bag.remove(v)
            cur_id = add_node("forget", tuple(sorted(cur_bag)), (cur_id,), v)
        for v in sorted(tgt_bag - cur_bag):
            cur_bag = set(cur_bag)
            cur_bag.add(v)
            cur_id = add_node("intro", tuple(sorted(cur_bag)), (cur_id,), v)
        return cur_id

    def convert(ci: int) -> int:
        bag_set = set(cliques[ci])
        bag_tup = tuple(sorted(bag_set))
        if not children[ci]:
            nid = add_node("leaf", (), ())
            return transition_chain(nid, set(), bag_set)
        sub_ids = []
        for ch_i in children[ci]:
            sub = convert(ch_i)
            sub_ids.append(transition_chain(sub, set(cliques[ch_i]), bag_set))
        cur = sub_ids[0]
        for nxt in sub_ids[1:]:
            cur = add_node("join", bag_tup, (cur, nxt))
        return cur

    top = convert(0)
    root = transition_chain(top, set(cliques[0]), set())
    assert nodes[root][1] == ()
    return nodes, root


def compute_static_bits(nodes):
    """Bottom-up e^t(v) and r^t(v, w) per PROOF.md L116-120."""
    e_bits: List[Dict[int, int]] = [{} for _ in nodes]
    r_bits: List[Dict[Tuple[int, int], int]] = [{} for _ in nodes]
    for tid, (kind, bag, ch, xv) in enumerate(nodes):
        if kind == "leaf":
            continue
        if kind == "intro":
            cid = ch[0]
            e_bits[tid][xv] = 1
            for w in bag:
                if w != xv:
                    r_bits[tid][(xv, w)] = 1
                    e_bits[tid][w] = e_bits[cid][w]
                    r_bits[tid][(w, xv)] = e_bits[cid][w]
                    for u in bag:
                        if u != w and u != xv:
                            r_bits[tid][(w, u)] = r_bits[cid][(w, u)]
        elif kind == "forget":
            cid = ch[0]
            for v in bag:
                e_bits[tid][v] = 0
                for w in bag:
                    if w != v:
                        r_bits[tid][(v, w)] = r_bits[cid][(v, w)]
        else:
            c1, c2 = ch
            for v in bag:
                e_bits[tid][v] = e_bits[c1][v] & e_bits[c2][v]
                for w in bag:
                    if w != v:
                        r_bits[tid][(v, w)] = r_bits[c1][(v, w)] & r_bits[c2][(v, w)]
    return e_bits, r_bits


def true_twins_set(n: int, adj: List[int]) -> Set[Tuple[int, int]]:
    tw = set()
    for u in range(n):
        nu = adj[u] | (1 << u)
        for v in range(u + 1, n):
            if ((adj[u] >> v) & 1) and nu == (adj[v] | (1 << v)):
                tw.add((u, v))
                tw.add((v, u))
    return tw


# Signature representation:
# (cols_tuple, tuple_over_bag_of_(d1_frozenset_of_frozensets, d2_frozenset_of_frozensets, h_tuple_of_pairs))

def op_intro(F_c, bag_c, xv, Lx, tw, e_c):
    bag_t = tuple(sorted(bag_c + (xv,)))
    pos_c = {v: i for i, v in enumerate(bag_c)}
    out = set()
    for cols_c, data_c in F_c:
        for gamma in Lx:
            if any((xv, u) in tw and cols_c[pos_c[u]] == gamma for u in bag_c):
                continue
            cols_t = tuple(gamma if v == xv else cols_c[pos_c[v]] for v in bag_t)
            data_t = []
            for v in bag_t:
                if v == xv:
                    hv = tuple((w, 1) for w in bag_t if w != xv)
                    data_t.append((frozenset(), frozenset(), hv))
                else:
                    d1, d2, hc = data_c[pos_c[v]]
                    hdict = dict(hc)
                    hdict[xv] = 1 if (e_c[v] == 1 or len(d1) > 0 or len(d2) > 0) else 0
                    hv = tuple((w, hdict[w]) for w in bag_t if w != v)
                    data_t.append((d1, d2, hv))
            out.add((cols_t, tuple(data_t)))
    return frozenset(out)


def op_forget(F_c, bag_c, xv, r_c):
    bag_t = tuple(v for v in bag_c if v != xv)
    pos_c = {v: i for i, v in enumerate(bag_c)}
    ix = pos_c[xv]
    bt_set = frozenset(bag_t)
    out = set()
    for cols_c, data_c in F_c:
        cx = cols_c[ix]
        d1x, d2x, hx_t = data_c[ix]
        hx = dict(hx_t)
        # (F1)
        ok = True
        for w in bag_t:
            if cols_c[pos_c[w]] == cx and r_c[(xv, w)] == 0 and hx[w] == 1:
                ok = False
                break
        if not ok:
            continue
        # (F2)
        if bt_set in d2x:
            continue
        cols_t = tuple(cols_c[pos_c[v]] for v in bag_t)
        data_t = []
        for v in bag_t:
            d1c, d2c, hc_t = data_c[pos_c[v]]
            hc = dict(hc_t)
            hv = tuple((w, hc[w]) for w in bag_t if w != v)
            d1n = {D - {xv} for D in d1c if xv in D}
            d2n = {D - {xv} for D in d2c if xv in D}
            if cols_c[pos_c[v]] == cx and hc[xv] == 1:
                rest = frozenset(w for w in bag_t if w != v)
                if r_c[(v, xv)] == 1:
                    d1n.add(rest)
                else:
                    d2n.add(rest)
            data_t.append((frozenset(d1n), frozenset(d2n), hv))
        out.add((cols_t, tuple(data_t)))
    return frozenset(out)


def op_join(F1, F2, bag_t, e1, e2):
    by_col2: Dict[Tuple[int, ...], List] = {}
    for cols2, data2 in F2:
        by_col2.setdefault(cols2, []).append(data2)
    out = set()
    for cols, data1 in F1:
        if cols not in by_col2:
            continue
        for data2 in by_col2[cols]:
            data_t = []
            for idx, v in enumerate(bag_t):
                d1a, d2a, ha_t = data1[idx]
                d1b, d2b, hb_t = data2[idx]
                ha, hb = dict(ha_t), dict(hb_t)
                hv = tuple((w, ha[w] & hb[w]) for w in bag_t if w != v)
                d1t = (set(d1a) if e2[v] else set()) | (set(d1b) if e1[v] else set())
                d2t = (set(d2a) if e2[v] else set()) | (set(d2b) if e1[v] else set())
                all_a = d1a | d2a
                all_b = d1b | d2b
                for D1 in all_a:
                    for D2 in all_b:
                        d2t.add(D1 | D2)
                data_t.append((frozenset(d1t), frozenset(d2t), hv))
            out.add((cols, tuple(data_t)))
    return frozenset(out)


def dp_list_star(nodes, root, e_bits, r_bits, tw, lists: List[Tuple[int, ...]]) -> bool:
    dp = [frozenset()] * len(nodes)
    for tid, (kind, bag, ch, xv) in enumerate(nodes):
        if kind == "leaf":
            dp[tid] = frozenset({((), ())})
        elif kind == "intro":
            cid = ch[0]
            dp[tid] = op_intro(dp[cid], nodes[cid][1], xv, lists[xv], tw, e_bits[cid])
        elif kind == "forget":
            cid = ch[0]
            dp[tid] = op_forget(dp[cid], nodes[cid][1], xv, r_bits[cid])
        else:
            c1, c2 = ch
            dp[tid] = op_join(dp[c1], dp[c2], bag, e_bits[c1], e_bits[c2])
    return len(dp[root]) > 0


# ---------------------------------------------------------------------------
# Part 4: Lifted Canonical-List DP for Star k-Choosability
# ---------------------------------------------------------------------------

def canon_lists(bag_lists: Tuple[Tuple[int, ...], ...]):
    """Return (canon_bag_lists, inv_map_dict) where canon uses 0..m-1 in first appearance."""
    fwd: Dict[int, int] = {}
    inv: Dict[int, int] = {}
    out = []
    for lst in bag_lists:
        clst = []
        for c in sorted(lst):
            if c not in fwd:
                nc = len(fwd)
                fwd[c] = nc
                inv[nc] = c
            clst.append(fwd[c])
        out.append(tuple(sorted(clst)))
    return tuple(out), inv


def relabel_F(F, mapping: Dict[int, int]):
    return frozenset((tuple(mapping[c] for c in cols), data) for cols, data in F)


def dp_choosable_part4(nodes, root, e_bits, r_bits, tw, k: int) -> bool:
    T: List[Dict[Tuple[Tuple[int, ...], ...], Set[FrozenSet]]] = [{} for _ in nodes]
    for tid, (kind, bag, ch, xv) in enumerate(nodes):
        if kind == "leaf":
            T[tid][()] = {frozenset({((), ())})}
        elif kind == "intro":
            cid = ch[0]
            bag_c = nodes[cid][1]
            pos_t = {v: i for i, v in enumerate(bag)}
            ix = pos_t[xv]
            # Iterate all canonical L_B for bag_t from T[cid] keys + E(L_c)!
            for Lc_can, fams_c in T[cid].items():
                u = len({c for lst in Lc_can for c in lst})
                for a in range(k + 1):
                    fresh = tuple(range(u, u + a))
                    for old_pick in combinations(range(u), k - a):
                        Lx = tuple(sorted(old_pick + fresh))
                        raw_LB = tuple(Lx if v == xv else Lc_can[bag_c.index(v)] for v in bag)
                        LB_can, inv_lb = canon_lists(raw_LB)
                        fwd_lb = {orig: nc for nc, orig in inv_lb.items()}
                        if LB_can not in T[tid]:
                            T[tid][LB_can] = set()
                        Lx_mapped = LB_can[ix]
                        # Map Lc_can to LB_can
                        map_c_to_t = {c: fwd_lb[c] for lst in Lc_can for c in lst}
                        for Fc in fams_c:
                            Ft = op_intro(relabel_F(Fc, map_c_to_t), bag_c, xv, Lx_mapped, tw, e_bits[cid])
                            T[tid][LB_can].add(Ft)
        elif kind == "forget":
            cid = ch[0]
            bag_c = nodes[cid][1]
            pos_c = {v: i for i, v in enumerate(bag_c)}
            for Lc_can, fams_c in T[cid].items():
                raw_Lt = tuple(Lc_can[pos_c[v]] for v in bag)
                Lt_can, inv_lt = canon_lists(raw_Lt)
                fwd_lt = {orig: nc for nc, orig in inv_lt.items()}
                # Map colors in bag_t to Lt_can (keep colors outside bag_t distinct)
                map_c_to_t = {c: fwd_lt[c] for lst in raw_Lt for c in lst}
                # Only colors in bag_t appear in cols_t after forget!
                if Lt_can not in T[tid]:
                    T[tid][Lt_can] = set()
                for Fc in fams_c:
                    Ft_raw = op_forget(Fc, bag_c, xv, r_bits[cid])
                    Ft = relabel_F(Ft_raw, map_c_to_t)
                    T[tid][Lt_can].add(Ft)
        else:
            c1, c2 = ch
            for LB in T[c1]:
                if LB not in T[c2]:
                    continue
                res = set()
                for F1 in T[c1][LB]:
                    for F2 in T[c2][LB]:
                        res.add(op_join(F1, F2, bag, e_bits[c1], e_bits[c2]))
                T[tid][LB] = res
    return frozenset() not in T[root][()]


def brute_star_2_choosable(n: int, adj: List[int]) -> bool:
    """Exact brute force over all canonical 2-list assignments using <= n colors."""
    # Any color occurring in only 1 list never conflicts, so WLOG colors in {0..n-1}
    # Actually at most n colors suffice for 2-lists on n vertices? Wait: 2n/2 = n colors!
    # Check: if a color appears once, replace by a unique unused color (cannot conflict).
    # For n <= 5, generate all canonical 2-list assignments (first-appearance order)
    def gen(idx: int, next_c: int, cur: List[Tuple[int, int]]):
        if idx == n:
            # Test if any star coloring exists from cur
            for col in product(*cur):
                if is_star_coloring_direct(n, adj, col):
                    return True
            return False
        # Pick 2 colors from 0..next_c+1 with canonical new-color rule
        for a in range(next_c + 1):
            na = max(next_c, a + 1)
            for b in range(a + 1, na + 1):
                nb = max(na, b + 1)
                cur.append((a, b))
                if not gen(idx + 1, nb, cur):
                    cur.pop()
                    return False
                cur.pop()
        return True

    return gen(0, 0, [])


def check_no_floats_or_div(path: str) -> None:
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"float literal at line {node.lineno}")
        if isinstance(node, ast.Div):
            raise AssertionError(f"true division '/' at line {node.lineno}")


def main() -> int:
    check_no_floats_or_div(__file__)
    rng = random.Random(12107269)

    # 1. Lemma 1 vs direct maximal-star check on 100 random chordal graphs (n = 3..7)
    for _ in range(100):
        n = rng.randint(3, 7)
        adj = make_random_chordal(rng, n)
        for _c in range(8):
            col = tuple(rng.randrange(2) for _ in range(n))
            assert is_star_coloring_direct(n, adj, col) == is_star_coloring_lemma1(n, adj, col)

    # 2. Lemma 3 DP for star k-list-coloring (k=2 K4-free: 60 graphs; k=3 K5-free: 20 graphs)
    for k, cap, cnt in ((2, 3, 60), (3, 4, 20)):
        for _ in range(cnt):
            n = rng.randint(3, 6)
            adj = make_random_chordal(rng, n, max_clique_cap=cap)
            nodes, root = build_nice_clique_tree(n, adj)
            eb, rb = compute_static_bits(nodes)
            tw = true_twins_set(n, adj)
            lists = [tuple(sorted(rng.sample(range(5), k))) for _ in range(n)]
            dp_ans = dp_list_star(nodes, root, eb, rb, tw, lists)
            bf_ans = any(is_star_coloring_direct(n, adj, col) for col in product(*lists))
            assert dp_ans == bf_ans, f"DP mismatch k={k} n={n}"

    # 3. Part 4 lifted canonical-list DP for star 2-choosability on 20 random chordal K4-free graphs (n=4,5)
    yes_ch = 0
    no_ch = 0
    for _ in range(20):
        n = rng.choice((4, 5))
        adj = make_random_chordal(rng, n, max_clique_cap=3)
        nodes, root = build_nice_clique_tree(n, adj)
        eb, rb = compute_static_bits(nodes)
        tw = true_twins_set(n, adj)
        dp_c = dp_choosable_part4(nodes, root, eb, rb, tw, 2)
        bf_c = brute_star_2_choosable(n, adj)
        assert dp_c == bf_c, f"Part 4 mismatch n={n} adj={adj}: dp={dp_c}, bf={bf_c}"
        if dp_c:
            yes_ch += 1
        else:
            no_ch += 1

    # 4. Named chordal K4-free graphs (incl. star-2-choosable NO cases & 3-child join!)
    named = [
        ("K3", 3, [(0, 1), (1, 2), (0, 2)]),
        ("diamond", 4, [(0, 1), (0, 2), (1, 2), (1, 3), (2, 3)]),
        ("K3+leaves", 5, [(0, 1), (1, 2), (0, 2), (0, 3), (1, 4)]),
        ("butterfly", 5, [(0, 1), (0, 2), (1, 2), (0, 3), (0, 4), (3, 4)]),
        ("3-tri-fan", 5, [(0, 1), (0, 2), (1, 2), (0, 3), (2, 3), (0, 4), (3, 4)]),
        ("K3+3leaves", 6, [(0, 1), (1, 2), (0, 2), (0, 3), (0, 4), (0, 5)]),
    ]
    named_res = {}
    for name, n, edges in named:
        adj = [0] * n
        for u, v in edges:
            adj[u] |= 1 << v
            adj[v] |= 1 << u
        nodes, root = build_nice_clique_tree(n, adj)
        eb, rb = compute_static_bits(nodes)
        tw = true_twins_set(n, adj)
        dp_c = dp_choosable_part4(nodes, root, eb, rb, tw, 2)
        if n <= 5:
            bf_c = brute_star_2_choosable(n, adj)
            assert dp_c == bf_c, f"Named mismatch {name}: dp={dp_c}, bf={bf_c}"
        # Also test star 2-coloring
        dp_col = dp_list_star(nodes, root, eb, rb, tw, [(0, 1)] * n)
        bf_col = any(is_star_coloring_direct(n, adj, col) for col in product((0, 1), repeat=n))
        assert dp_col == bf_col, f"Named 2-col mismatch {name}"
        named_res[name] = (dp_col, dp_c)

    print(
        f"PASS: zero-float/zero-Div check OK; "
        f"lem1_100x8=OK, lem3_dp=(k2:60, k3:20)=OK, part4_2ch_20=({yes_ch}Y,{no_ch}N)=OK, named={named_res}"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
