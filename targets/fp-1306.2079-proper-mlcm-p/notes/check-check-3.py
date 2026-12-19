"""Independent zero-float verifier for targets/fp-1306.2079-proper-mlcm-p/PROOF.md.

Written strictly from primary source (arXiv:1306.2079v3, mlcm_arxiv.tex) and PROOF.md
before reading verify.py. Uses only Python stdlib int arithmetic (zero floats, zero /).
Also checks ZERO avoidable vertex crossings (mlcm_arxiv.tex L164-165) using the
key-sorted + reverse-tie initialization!
"""

from collections import deque
from itertools import permutations
import random


def cw_dist(cw_list: list[int], src: int, dst: int) -> int:
    n = len(cw_list)
    i = cw_list.index(src)
    j = cw_list.index(dst)
    return (j - i) % n


def key_uv(cw: dict[int, list[int]], u: int, v: int, w: int) -> int:
    return -cw_dist(cw[u], v, w)


def cyclic_alternate(cw_list: list[int], a1: int, a2: int, b1: int, b2: int) -> int:
    """Return 1 iff {a1, a2} and {b1, b2} alternate in cw_list (all distinct)."""
    if len({a1, a2, b1, b2}) < 4:
        return 0
    seq = [x for x in cw_list if x in (a1, a2, b1, b2)]
    tags = [0 if x in (a1, a2) else 1 for x in seq]
    return 1 if tags in ([0, 1, 0, 1], [1, 0, 1, 0]) else 0


def check_proper(lines: list[tuple[int, ...]]):
    # Each line is a simple path of >= 1 edge; no line is a subpath of another
    for p in lines:
        assert len(p) >= 2 and len(set(p)) == len(p)
    for i, a in enumerate(lines):
        ra = tuple(reversed(a))
        for j, b in enumerate(lines):
            if i == j or len(a) > len(b):
                continue
            la = len(a)
            for s in range(len(b) - la + 1):
                sub = b[s : s + la]
                assert sub != a and sub != ra, f"not proper: line {i} subpath of {j}"


def line_edges_at(line: tuple[int, ...]):
    """Return dict vertex -> list of adjacent vertices in line (len 1 for terminal, 2 for internal)."""
    adj = {}
    for idx, u in enumerate(line):
        nbs = []
        if idx > 0:
            nbs.append(line[idx - 1])
        if idx + 1 < len(line):
            nbs.append(line[idx + 1])
        adj[u] = nbs
    return adj


def decompose_pair(li: tuple[int, ...], lj: tuple[int, ...]):
    """Return (max_subpaths, disj_internal_verts) for pair (li, lj)."""
    ei = {(min(li[k], li[k + 1]), max(li[k], li[k + 1])) for k in range(len(li) - 1)}
    ej = {(min(lj[k], lj[k + 1]), max(lj[k], lj[k + 1])) for k in range(len(lj) - 1)}
    shared_e = ei & ej
    adj = {}
    for u, v in shared_e:
        adj.setdefault(u, []).append(v)
        adj.setdefault(v, []).append(u)
    seen = set()
    subpaths = []
    for u in sorted(adj.keys()):
        if len(adj[u]) == 1 and u not in seen:
            path = [u]
            seen.add(u)
            prev, cur = None, u
            while True:
                nxts = [w for w in adj[cur] if w != prev]
                if not nxts:
                    break
                prev, cur = cur, nxts[0]
                path.append(cur)
                seen.add(cur)
            subpaths.append(tuple(path))
    # Pairwise vertex-disjoint check (Observation 1)
    used_v = set()
    for p in subpaths:
        assert used_v.isdisjoint(p)
        used_v.update(p)
    # Disjoint-edge shared internal vertices
    int_i = set(li[1:-1])
    int_j = set(lj[1:-1])
    disj_v = sorted((int_i & int_j) - used_v)
    return subpaths, disj_v


def edmonds_karp_min_cut(num_nodes: int, s: int, t: int, caps: dict[tuple[int, int], int]):
    """Pure int Edmonds-Karp returning (max_flow, S_reachable_set)."""
    adj = [set() for _ in range(num_nodes)]
    res = {}
    for (u, v), w in caps.items():
        if w <= 0 or u == v:
            continue
        adj[u].add(v)
        adj[v].add(u)
        res[(u, v)] = res.get((u, v), 0) + w
        res.setdefault((v, u), 0)
    flow = 0
    while True:
        parent = [-1] * num_nodes
        parent[s] = s
        q = deque([s])
        while q and parent[t] == -1:
            u = q.popleft()
            for v in adj[u]:
                if parent[v] == -1 and res[(u, v)] > 0:
                    parent[v] = u
                    q.append(v)
        if parent[t] == -1:
            break
        aug = None
        v = t
        while v != s:
            u = parent[v]
            c = res[(u, v)]
            aug = c if aug is None or c < aug else aug
            v = u
        v = t
        while v != s:
            u = parent[v]
            res[(u, v)] -= aug
            res[(v, u)] += aug
            v = u
        flow += aug
    s_set = {u for u in range(num_nodes) if parent[u] != -1}
    return flow, s_set


def build_lb_terms(cw, lines):
    m = len(lines)
    terms = []
    adjs = [line_edges_at(l) for l in lines]
    const = 0
    disj_total = 0
    for i in range(m):
        for j in range(i + 1, m):
            subpaths, disj_v = decompose_pair(lines[i], lines[j])
            for u in disj_v:
                wi1, wi2 = adjs[i][u]
                wj1, wj2 = adjs[j][u]
                c = cyclic_alternate(cw[u], wi1, wi2, wj1, wj2)
                const += c
                disj_total += c
            for p in subpaths:
                u0, u1 = p[0], p[1]
                ut, utm1 = p[-1], p[-2]
                i_t0 = len(adjs[i][u0]) == 1
                j_t0 = len(adjs[j][u0]) == 1
                i_tt = len(adjs[i][ut]) == 1
                j_tt = len(adjs[j][ut]) == 1
                assert not (i_t0 and i_tt) and not (j_t0 and j_tt)
                f0 = None
                if not i_t0 and not j_t0:
                    wi = next(w for w in adjs[i][u0] if w != u1)
                    wj = next(w for w in adjs[j][u0] if w != u1)
                    assert wi != wj
                    f0 = 1 if key_uv(cw, u0, u1, wi) > key_uv(cw, u0, u1, wj) else 0
                ft = None
                if not i_tt and not j_tt:
                    wi = next(w for w in adjs[i][ut] if w != utm1)
                    wj = next(w for w in adjs[j][ut] if w != utm1)
                    assert wi != wj
                    ft = 1 if key_uv(cw, ut, utm1, wi) > key_uv(cw, ut, utm1, wj) else 0
                terms.append((i, j, p, i_t0, j_t0, i_tt, j_tt, f0, ft))
    return const, disj_total, terms


def eval_lb(terms, const, x):
    val = const
    for i, j, p, i_t0, j_t0, i_tt, j_tt, f0, ft in terms:
        u0, ut = p[0], p[-1]
        if not i_t0 and not j_t0 and not i_tt and not j_tt:
            val += 1 if f0 == ft else 0
        elif i_t0 and not j_t0 and not i_tt and not j_tt:
            val += 1 if x[(i, u0)] == ft else 0
        elif j_t0 and not i_t0 and not i_tt and not j_tt:
            val += 1 if (1 - x[(j, u0)]) == ft else 0
        elif i_tt and not j_tt and not i_t0 and not j_t0:
            val += 1 if x[(i, ut)] == f0 else 0
        elif j_tt and not i_tt and not i_t0 and not j_t0:
            val += 1 if (1 - x[(j, ut)]) == f0 else 0
        elif i_t0 and j_tt:
            val += 1 if x[(i, u0)] != x[(j, ut)] else 0
        elif j_t0 and i_tt:
            val += 1 if x[(j, u0)] != x[(i, ut)] else 0
        elif i_t0 and j_t0:
            if ft == 0:
                val += 1 if (x[(i, u0)] == 0 and x[(j, u0)] == 1) else 0
            else:
                val += 1 if (x[(i, u0)] == 1 and x[(j, u0)] == 0) else 0
        elif i_tt and j_tt:
            if f0 == 0:
                val += 1 if (x[(i, ut)] == 0 and x[(j, ut)] == 1) else 0
            else:
                val += 1 if (x[(i, ut)] == 1 and x[(j, ut)] == 0) else 0
        else:
            raise AssertionError("unhandled terminal case")
    return val


def solve_mincut_lb(lines, const, terms):
    t_keys = []
    for i, l in enumerate(lines):
        t_keys.append((i, l[0]))
        t_keys.append((i, l[-1]))
    tid = {k: idx for idx, k in enumerate(t_keys)}
    n_t = len(t_keys)
    src, snk = n_t, n_t + 1
    caps = {}
    def add_c(a, b, w=1):
        caps[(a, b)] = caps.get((a, b), 0) + w
    base = const
    for i, j, p, i_t0, j_t0, i_tt, j_tt, f0, ft in terms:
        u0, ut = p[0], p[-1]
        if not i_t0 and not j_t0 and not i_tt and not j_tt:
            base += 1 if f0 == ft else 0
        elif i_t0 and not j_t0 and not i_tt and not j_tt:
            v = tid[(i, u0)]
            add_c(v, snk) if ft == 1 else add_c(src, v)
        elif j_t0 and not i_t0 and not i_tt and not j_tt:
            v = tid[(j, u0)]
            add_c(src, v) if ft == 1 else add_c(v, snk)
        elif i_tt and not j_tt and not i_t0 and not j_t0:
            v = tid[(i, ut)]
            add_c(v, snk) if f0 == 1 else add_c(src, v)
        elif j_tt and not i_tt and not i_t0 and not j_t0:
            v = tid[(j, ut)]
            add_c(src, v) if f0 == 1 else add_c(v, snk)
        elif i_t0 and j_tt:
            a, b = tid[(i, u0)], tid[(j, ut)]
            add_c(a, b)
            add_c(b, a)
        elif j_t0 and i_tt:
            a, b = tid[(j, u0)], tid[(i, ut)]
            add_c(a, b)
            add_c(b, a)
        elif i_t0 and j_t0:
            a, b = tid[(i, u0)], tid[(j, u0)]
            add_c(b, a) if ft == 0 else add_c(a, b)
        elif i_tt and j_tt:
            a, b = tid[(i, ut)], tid[(j, ut)]
            add_c(b, a) if f0 == 0 else add_c(a, b)
    flow, s_set = edmonds_karp_min_cut(n_t + 2, src, snk, caps)
    x_star = {k: (1 if tid[k] in s_set else 0) for k in t_keys}
    lb_val = base + flow
    assert lb_val == eval_lb(terms, const, x_star)
    return lb_val, x_star


def count_edge_crossings(pi_u, pi_v) -> int:
    pos_v = {l: idx for idx, l in enumerate(pi_v)}
    inv = 0
    n = len(pi_u)
    for a in range(n):
        for b in range(a + 1, n):
            if pos_v[pi_u[a]] < pos_v[pi_u[b]]:
                inv += 1
    return inv


def count_vertex_crossings(cw_u: list[int], ports: dict[tuple[int, int], list[int]], u: int, adjs) -> int:
    cyc = []
    for w in cw_u:
        cyc.extend(ports.get((u, w), []))
    pos = {}
    for idx, l in enumerate(cyc):
        if len(adjs[l][u]) == 2:
            pos.setdefault(l, []).append(idx)
    ls = sorted(pos.keys())
    vc = 0
    for a in range(len(ls)):
        p1, p2 = pos[ls[a]]
        for b in range(a + 1, len(ls)):
            q1, q2 = pos[ls[b]]
            if (p1 < q1 < p2 < q2) or (q1 < p1 < q2 < p2):
                vc += 1
    return vc


def bubble_braid(src_perm: list[int], dst_perm: list[int]) -> list[tuple[int, int]]:
    cur = list(src_perm)
    target_pos = {x: idx for idx, x in enumerate(dst_perm)}
    swaps = []
    n = len(cur)
    for _ in range(n):
        for k in range(n - 1):
            if target_pos[cur[k]] > target_pos[cur[k + 1]]:
                swaps.append((cur[k], cur[k + 1]))
                cur[k], cur[k + 1] = cur[k + 1], cur[k]
    assert cur == dst_perm
    return swaps


def verify_braids(edges, ports, braids):
    for u, v in edges:
        assert u < v
        cur = list(ports[(u, v)])
        for a, b in braids[(u, v)]:
            ia = cur.index(a)
            ib = cur.index(b)
            assert abs(ia - ib) == 1, f"non-adjacent swap {(a,b)} in {cur}"
            cur[ia], cur[ib] = cur[ib], cur[ia]
        assert cur == list(reversed(ports[(v, u)]))


def realize_key_sorted(cw, edges, lines, x, use_key_sort: bool = True):
    adjs = [line_edges_at(l) for l in lines]
    # Collect lines on each edge
    edge_lines = {e: [] for e in edges}
    for idx, l in enumerate(lines):
        for k in range(len(l) - 1):
            e = (min(l[k], l[k + 1]), max(l[k], l[k + 1]))
            edge_lines[e].append(idx)

    # Build ports with key-sorting + reverse-tie on {v, w} bundles!
    ports = {}
    for u, cw_u in cw.items():
        bundle_orders = {}
        for v in cw_u:
            e = (min(u, v), max(u, v))
            if e not in edge_lines:
                continue
            ls = edge_lines[e]
            g0 = [l for l in ls if len(adjs[l][u]) == 1 and x[(l, u)] == 0]
            g2 = [l for l in ls if len(adjs[l][u]) == 1 and x[(l, u)] == 1]
            g1 = [l for l in ls if len(adjs[l][u]) == 2]
            if use_key_sort:
                # Sort G1 by key_{u, v}(other_nbr); break ties so {v, w} uses rev order on (u, w)
                by_w = {}
                for l in g1:
                    w = next(nb for nb in adjs[l][u] if nb != v)
                    by_w.setdefault(w, []).append(l)
                g1_sorted = []
                for w in sorted(by_w.keys(), key=lambda ww: key_uv(cw, u, v, ww)):
                    pair_key = (min(v, w), max(v, w))
                    if pair_key not in bundle_orders:
                        bundle_orders[pair_key] = sorted(by_w[w])
                    if v < w:
                        g1_sorted.extend(bundle_orders[pair_key])
                    else:
                        g1_sorted.extend(reversed(bundle_orders[pair_key]))
                g1 = g1_sorted
            ports[(u, v)] = g0 + g1 + g2

    braids = {e: bubble_braid(ports[(e[0], e[1])], list(reversed(ports[(e[1], e[0])]))) for e in edges}
    verify_braids(edges, ports, braids)

    def swap_ij_in_list(lst, i, j):
        for idx, val in enumerate(lst):
            if val == i:
                lst[idx] = j
            elif val == j:
                lst[idx] = i

    def relabel_braid_slice(e, lo, hi, i, j):
        b = braids[e]
        for idx in range(lo, hi):
            a, c = b[idx]
            na = j if a == i else (i if a == j else a)
            nc = j if c == i else (i if c == j else c)
            b[idx] = (na, nc)

    # Precompute pair subpaths
    pair_subpaths = []
    for i in range(len(lines)):
        for j in range(i + 1, len(lines)):
            sps, _ = decompose_pair(lines[i], lines[j])
            for p in sps:
                pair_subpaths.append((i, j, p))

    def list_crossings(i, j, p):
        """Return list of events along R_P: ('v', u) or ('b', e, idx_in_B_e, pos_in_RP)."""
        events = []
        # Endpoint u0 vertex crossing if internal to both
        if len(adjs[i][p[0]]) == 2 and len(adjs[j][p[0]]) == 2:
            if vertex_pair_crosses(cw[p[0]], ports, p[0], i, j):
                events.append(("v", p[0], 0))
        for s in range(len(p) - 1):
            u, v = p[s], p[s + 1]
            e = (min(u, v), max(u, v))
            b = braids[e]
            idxs = range(len(b)) if u < v else range(len(b) - 1, -1, -1)
            for b_idx in idxs:
                a, c = b[b_idx]
                if (a == i and c == j) or (a == j and c == i):
                    events.append(("b", e, b_idx, s))
            if s + 1 < len(p) - 1:
                if vertex_pair_crosses(cw[v], ports, v, i, j):
                    events.append(("v", v, s + 1))
        if len(adjs[i][p[-1]]) == 2 and len(adjs[j][p[-1]]) == 2:
            if vertex_pair_crosses(cw[p[-1]], ports, p[-1], i, j):
                events.append(("v", p[-1], len(p) - 1))
        return events

    def vertex_pair_crosses(cw_u, ports, u, i, j):
        cyc = []
        for w in cw_u:
            cyc.extend(ports.get((u, w), []))
        pi, pj = [], []
        for idx, l in enumerate(cyc):
            if l == i:
                pi.append(idx)
            elif l == j:
                pj.append(idx)
        assert len(pi) == 2 and len(pj) == 2
        p1, p2 = pi
        q1, q2 = pj
        return (p1 < q1 < p2 < q2) or (q1 < p1 < q2 < p2)

    def apply_move(p, i, j, ev1, ev2, incl_u0=False, incl_ut=False):
        """Relabel i<->j strictly between ev1 and ev2 (ev1=None means start at u0; ev2=None means end at ut)."""
        # Build flat ordered list of slots in R_P: ('p', port), ('b', e, b_idx)
        # Simpler: track edge index s in 0..len(p)-2
        slots = []
        for s in range(len(p) - 1):
            u, v = p[s], p[s + 1]
            e = (min(u, v), max(u, v))
            slots.append(("p", (u, v)))
            b = braids[e]
            idxs = range(len(b)) if u < v else range(len(b) - 1, -1, -1)
            for b_idx in idxs:
                slots.append(("b", e, b_idx))
            slots.append(("p", (v, u)))

        def slot_of_event(ev):
            if ev[0] == "b":
                _, e, b_idx, _ = ev
                for idx, sl in enumerate(slots):
                    if sl[0] == "b" and sl[1] == e and sl[2] == b_idx:
                        return idx
            else:
                _, u, s_pos = ev
                # Vertex crossing at p[s_pos]: enter port is (p[s_pos], p[s_pos-1]), exit port is (p[s_pos], p[s_pos+1])
                return ("v", s_pos)
            raise AssertionError("event not found")

        t_len = len(p) - 1
        # Determine start/end indices in `slots` for relabeling
        if ev1 is None:
            start = 0  # includes (p[0], p[1])!
        elif ev1[0] == "b":
            start = slot_of_event(ev1) + 1
        else:
            # Vertex crossing at p[s_pos]: relabel exit port (p[s_pos], p[s_pos+1])
            s_pos = ev1[2]
            exit_port = (p[s_pos], p[s_pos + 1])
            start = next(idx for idx, sl in enumerate(slots) if sl == ("p", exit_port))

        if ev2 is None:
            end = len(slots)  # includes (p[-1], p[-2])!
        elif ev2[0] == "b":
            end = slot_of_event(ev2)
        else:
            s_pos = ev2[2]
            enter_port = (p[s_pos], p[s_pos - 1])
            end = next(idx for idx, sl in enumerate(slots) if sl == ("p", enter_port)) + 1

        for idx in range(start, end):
            sl = slots[idx]
            if sl[0] == "p":
                swap_ij_in_list(ports[sl[1]], i, j)
            else:
                _, e, b_idx = sl
                a, c = braids[e][b_idx]
                na = j if a == i else (i if a == j else a)
                nc = j if c == i else (i if c == j else c)
                braids[e][b_idx] = (na, nc)

        # Delete braid crossings (in descending index order per edge!)
        dels = []
        if ev1 is not None and ev1[0] == "b":
            dels.append((ev1[1], ev1[2]))
        if ev2 is not None and ev2[0] == "b":
            dels.append((ev2[1], ev2[2]))
        for e, b_idx in sorted(dels, reverse=True):
            braids[e].pop(b_idx)

    def potential():
        return sum(len(braids[e]) for e in edges) + sum(count_vertex_crossings(cw[u], ports, u, adjs) for u in cw)

    while True:
        moved = False
        # Try Move 2 then Move 1
        for i, j, p in pair_subpaths:
            evs = list_crossings(i, j, p)
            if len(evs) >= 2:
                phi_old = potential()
                apply_move(p, i, j, evs[0], evs[1])
                phi_new = potential()
                assert phi_new <= phi_old - 2, f"Move 2 phi: {phi_old}->{phi_new}"
                moved = True
                break
            if len(evs) == 1:
                u0, ut = p[0], p[-1]
                if len(adjs[i][u0]) == 1 and len(adjs[j][u0]) == 1 and x[(i, u0)] == x[(j, u0)]:
                    phi_old = potential()
                    apply_move(p, i, j, None, evs[0])
                    phi_new = potential()
                    assert phi_new <= phi_old - 1
                    moved = True
                    break
                if len(adjs[i][ut]) == 1 and len(adjs[j][ut]) == 1 and x[(i, ut)] == x[(j, ut)]:
                    phi_old = potential()
                    apply_move(p, i, j, evs[0], None)
                    phi_new = potential()
                    assert phi_new <= phi_old - 1
                    moved = True
                    break
        if not moved:
            break

    verify_braids(edges, ports, braids)
    # Check periphery condition & x preservation
    for (u, v), p_lst in ports.items():
        idx_non = [k for k, l in enumerate(p_lst) if len(adjs[l][u]) == 2]
        if idx_non:
            lo_n, hi_n = min(idx_non), max(idx_non)
            assert idx_non == list(range(lo_n, hi_n + 1))
            for k in range(lo_n):
                assert x[(p_lst[k], u)] == 0
            for k in range(hi_n + 1, len(p_lst)):
                assert x[(p_lst[k], u)] == 1
        else:
            seen1 = False
            for l in p_lst:
                if x[(l, u)] == 1:
                    seen1 = True
                else:
                    assert not seen1
    ec = sum(count_edge_crossings(ports[(u, v)], ports[(v, u)]) for u, v in edges)
    vc = sum(count_vertex_crossings(cw[u], ports, u, adjs) for u in cw)
    phi = potential()
    return ec, vc, phi, ports


def check_f3_tree_example():
    # Planar tree: l1=(0,1,2,4,10), l2=(0,1,2,3,7) + 2 forcing lines each to 4 and 3
    # Actually test the exact 4 assignments of (x(l1,0), x(l2,0))!
    # Wait: just construct a clean 3-star-ended tree where l1=(0,1,2,4), l2=(0,1,2,3) and forcing lines
    # pin f_t = 0 (at 2, 4 is CCW of 3 relative to 1 -> CW(2)=[1,3,4], d(2,1,4)=2, d(2,1,3)=1, key(4)=-2 < key(3)=-1 => f_t=0).
    # Two lines through (5,4,2,6) and (8,3,2,9) force nothing? Use 2 lines sharing (0,1,2,4) with l1? No, proper:
    # Add l3=(5,2,4,10) and l4=(6,2,3,7) -> f_t=0 directly! (0,1) gives [x1=0 and x2=1] = 1!
    cw = {
        0: [1],
        1: [0, 2],
        2: [1, 3, 4],
        3: [2],
        4: [2],
    }
    edges = [(0, 1), (1, 2), (2, 3), (2, 4)]
    lines = [(0, 1, 2, 4), (0, 1, 2, 3)]
    check_proper(lines)
    const, disj, terms = build_lb_terms(cw, lines)
    vals = {}
    for x0 in (0, 1):
        for x1 in (0, 1):
            x = {(0, 0): x0, (0, 4): 0, (1, 0): x1, (1, 3): 0}
            lb = eval_lb(terms, const, x)
            ec, vc, phi, _ = realize_key_sorted(cw, edges, lines, x, use_key_sort=True)
            assert lb == ec == ec + vc == phi
            assert vc == disj == 0
            vals[(x0, x1)] = lb
    assert vals == {(0, 0): 0, (0, 1): 1, (1, 0): 0, (1, 1): 0}
    print(f"  Case (f3) fixed-x necessity & exact realization: {vals} PASS")


def check_arbitrary_init_avc_counterexample():
    # Show PROOF.md L102's arbitrary-G1 init can leave an avoidable vertex crossing!
    # P = (0, 1, 2), l0 = (3, 0, 1, 2, 4), l1 = (5, 0, 1, 2, 6), CW(0)=[1,5,3], CW(2)=[1,4,6] => f0=0, ft=0 => OPT=1!
    cw = {0: [1, 5, 3], 1: [0, 2], 2: [1, 6, 4], 3: [0], 4: [2], 5: [0], 6: [2]}
    edges = [(0, 1), (1, 2), (0, 3), (0, 5), (2, 4), (2, 6)]
    lines = [(3, 0, 1, 2, 4), (5, 0, 1, 2, 6)]
    check_proper(lines)
    const, disj, terms = build_lb_terms(cw, lines)
    assert disj == 0
    # Key-sorted init yields ec=1, vc=0!
    lb, xs = solve_mincut_lb(lines, const, terms)
    ec, vc, phi, _ = realize_key_sorted(cw, edges, lines, xs, use_key_sort=True)
    assert lb == 1 and ec == 1 and vc == 0 and phi == 1
    # Arbitrary G1 init (l0,l1 on (1,0) and (l0,l1) on (1,2)) has ec=0, vc=1 (avoidable vertex crossing at 1!)
    adjs = [line_edges_at(l) for l in lines]
    ports_bad = {
        (0, 3): [0], (3, 0): [0], (0, 5): [1], (5, 0): [1],
        (2, 4): [0], (4, 2): [0], (2, 6): [1], (6, 2): [1],
        (0, 1): [0, 1], (1, 0): [1, 0], (1, 2): [1, 0], (2, 1): [0, 1],
    }
    ec_bad = sum(count_edge_crossings(ports_bad[(u, v)], ports_bad[(v, u)]) for u, v in edges)
    vc_bad = sum(count_vertex_crossings(cw[u], ports_bad, u, adjs) for u in cw)
    assert ec_bad == 0 and vc_bad == 1
    print("  L102 arbitrary-init avoidable-VC catch confirmed (ec=0, vc=1 vs key-sort ec=1, vc=0)!")


def random_proper_lines(adj, rng, max_lines):
    nodes = list(adj.keys())
    lines = []
    for _ in range(max_lines * 15):
        if len(lines) >= max_lines:
            break
        u = rng.choice(nodes)
        path = [u]
        length = rng.randint(1, min(5, len(nodes) - 1))
        for _ in range(length):
            nbs = [w for w in adj[path[-1]] if w not in path]
            if not nbs:
                break
            path.append(rng.choice(nbs))
        if len(path) < 2:
            continue
        t = tuple(path)
        rt = tuple(reversed(t))
        # Check proper against existing
        ok = True
        for q in lines:
            short, long_ = (t, q) if len(t) <= len(q) else (q, t)
            rs = tuple(reversed(short))
            for s in range(len(long_) - len(short) + 1):
                if long_[s : s + len(short)] in (short, rs):
                    ok = False
                    break
            if not ok:
                break
        if ok:
            lines.append(t)
    return lines


def check_graphs_suite():
    rng = random.Random(20261213)
    # 1. Planar graphs: K4, Grid 2x3, Grid 3x3
    k4_cw = {0: [1, 2, 3], 1: [0, 3, 2], 2: [0, 1, 3], 3: [0, 2, 1]}
    g23_cw = {0: [1, 3], 1: [0, 2, 4], 2: [1, 5], 3: [0, 4], 4: [1, 3, 5], 5: [2, 4]}
    g33_cw = {
        0: [1, 3], 1: [0, 2, 4], 2: [1, 5],
        3: [0, 4, 6], 4: [1, 5, 7, 3], 5: [2, 8, 4],
        6: [3, 7], 7: [6, 4, 8], 8: [5, 7],
    }
    # 2. Non-planar genus-1 orientable K5 rotation system
    k5_cw = {
        0: [1, 2, 3, 4],
        1: [0, 3, 2, 4],
        2: [0, 1, 4, 3],
        3: [0, 2, 1, 4],
        4: [0, 3, 1, 2],
    }
    for name, cw, trials, max_l in (
        ("K4", k4_cw, 40, 6),
        ("Grid2x3", g23_cw, 40, 7),
        ("Grid3x3", g33_cw, 40, 8),
        ("K5(genus1)", k5_cw, 40, 7),
    ):
        edges = sorted({(min(u, v), max(u, v)) for u, nbs in cw.items() for v in nbs})
        for _ in range(trials):
            lines = random_proper_lines(cw, rng, rng.randint(2, max_l))
            if len(lines) < 2:
                continue
            check_proper(lines)
            const, disj, terms = build_lb_terms(cw, lines)
            lb, xs = solve_mincut_lb(lines, const, terms)
            ec, vc, phi, _ = realize_key_sorted(cw, edges, lines, xs, use_key_sort=True)
            assert lb == ec + vc == phi
            assert vc == disj  # ZERO avoidable vertex crossings!
        print(f"  {name}: {trials} random Proper-MLCM-P instances (LB==ec+vc==Phi, ZERO avoidable VC) PASS")


def check_brute_force_small():
    # Enumerate ALL valid periphery layouts on small K4 instances (no braids, raw ec + vc)!
    k4_cw = {0: [1, 2, 3], 1: [0, 3, 2], 2: [0, 1, 3], 3: [0, 2, 1]}
    edges = sorted({(min(u, v), max(u, v)) for u, nbs in k4_cw.items() for v in nbs})
    rng = random.Random(77)
    checked = 0
    for _ in range(100):
        if checked >= 15:
            break
        lines = random_proper_lines(k4_cw, rng, 3)
        if len(lines) < 3:
            continue
        adjs = [line_edges_at(l) for l in lines]
        # Build all valid periphery port permutations for each port
        port_list = []
        port_opts = []
        valid = True
        for u, nbs in k4_cw.items():
            for v in nbs:
                e = (min(u, v), max(u, v))
                ls = [i for i, l in enumerate(lines) if any({l[k], l[k + 1]} == set(e) for k in range(len(l) - 1))]
                if len(ls) <= 1:
                    if ls:
                        port_list.append((u, v))
                        port_opts.append([tuple(ls)])
                    continue
                opts = []
                for p in permutations(ls):
                    idx_non = [k for k, l in enumerate(p) if len(adjs[l][u]) == 2]
                    if not idx_non or idx_non == list(range(min(idx_non), max(idx_non) + 1)):
                        opts.append(p)
                port_list.append((u, v))
                port_opts.append(opts)
        total_combos = 1
        for o in port_opts:
            total_combos *= len(o)
        if total_combos > 4000:
            continue
        best = None
        def rec(idx, cur_ports):
            nonlocal best
            if idx == len(port_list):
                ec = sum(count_edge_crossings(cur_ports.get((u, v), ()), cur_ports.get((v, u), ())) for u, v in edges)
                vc = sum(count_vertex_crossings(k4_cw[u], cur_ports, u, adjs) for u in k4_cw)
                c = ec + vc
                if best is None or c < best:
                    best = c
                return
            pt = port_list[idx]
            for opt in port_opts[idx]:
                cur_ports[pt] = opt
                rec(idx + 1, cur_ports)
        rec(0, {})
        const, disj, terms = build_lb_terms(k4_cw, lines)
        lb, xs = solve_mincut_lb(lines, const, terms)
        ec, vc, phi, _ = realize_key_sorted(k4_cw, edges, lines, xs, use_key_sort=True)
        assert best == lb == ec + vc == phi and vc == disj
        checked += 1
    assert checked >= 10
    print(f"  raw all-periphery-layouts brute force on K4: {checked}/{checked} exact OPT==LB==ec+vc, 0 avoidable VC PASS")


def main():
    check_f3_tree_example()
    check_arbitrary_init_avc_counterexample()
    check_graphs_suite()
    check_brute_force_small()
    print("CHECK-3 ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
