"""Independent zero-float verifier for Johnson (1985) Column 16 ChrInd on Split Graphs
in targets/johnson-1985-chrind-split/PROOF.md.

Written strictly from primary definitions and PROOF.md without reading the author's
verify.py or scratch notes. Uses pure integer arithmetic (zero floats, zero '/').
"""

from __future__ import annotations

import ast
from collections import deque
import random
import sys
from typing import Dict, List, Optional, Sequence, Set, Tuple


Edge = Tuple[int, int]


def norm_e(u: int, v: int) -> Edge:
    return (u, v) if u < v else (v, u)


def verify_proper_edge_coloring(
    num_v: int, edges: Sequence[Edge], col: Dict[Edge, int], num_colors: int
) -> None:
    seen_at: List[Set[int]] = [set() for _ in range(num_v)]
    assert len(col) == len(edges), f"colored {len(col)} != {len(edges)} edges"
    for u, v in edges:
        e = norm_e(u, v)
        assert u != v
        c = col[e]
        assert 0 <= c < num_colors, f"color {c} out of range [0, {num_colors})"
        assert c not in seen_at[u], f"color {c} repeated at vertex {u}"
        assert c not in seen_at[v], f"color {c} repeated at vertex {v}"
        seen_at[u].add(c)
        seen_at[v].add(c)


# ---------------------------------------------------------------------------
# Lemma 1(1): Monotonic Color Diagram algorithm (exact PROOF.md L41)
# ---------------------------------------------------------------------------

def color_from_monotonic_diagram(
    U_order: Sequence[int],
    adj_bip: Dict[int, List[int]],
    diagram: Sequence[Sequence[int]],
) -> Dict[Edge, int]:
    """Color simple bipartite graph (U, V, E) fulfilling monotonic diagram."""
    used_at_v: Dict[int, Set[int]] = {}
    coloring: Dict[Edge, int] = {}
    for u, colors in zip(U_order, diagram):
        nbrs = list(adj_bip[u])
        assert len(nbrs) == len(colors), f"deg mismatch at {u}: {len(nbrs)} != {len(colors)}"
        assert len(set(colors)) == len(colors), "non-distinct row in diagram"
        uncolored = set(nbrs)
        for c in colors:
            chosen = None
            for v in uncolored:
                if c not in used_at_v.get(v, set()):
                    chosen = v
                    break
            assert chosen is not None, f"monotonicity failed at u={u}, c={c}"
            uncolored.remove(chosen)
            used_at_v.setdefault(chosen, set()).add(c)
            coloring[norm_e(u, chosen)] = c
    return coloring


def check_diagram_monotonic(diagram: Sequence[Sequence[int]]) -> None:
    seen: Dict[int, int] = {}
    for row in diagram:
        d_i = len(row)
        for j, c in enumerate(row, start=1):
            assert seen.get(c, 0) <= d_i - j, f"diagram not monotonic at c={c}, seen={seen.get(c,0)} > {d_i - j}"
        for c in row:
            seen[c] = seen.get(c, 0) + 1


# ---------------------------------------------------------------------------
# Exact König bipartite edge coloring (augmenting alternating paths)
# ---------------------------------------------------------------------------

def konig_edge_color(left: Sequence[int], edges: Sequence[Edge], delta: int) -> Dict[Edge, int]:
    col: Dict[Edge, int] = {}
    inc: Dict[int, Dict[int, int]] = {}  # v -> {color: neighbor}

    def set_edge(u: int, v: int, c: int) -> None:
        e = norm_e(u, v)
        col[e] = c
        inc.setdefault(u, {})[c] = v
        inc.setdefault(v, {})[c] = u

    def unset_edge(u: int, v: int, c: int) -> None:
        del inc[u][c]
        del inc[v][c]

    for u, v in edges:
        used_u = inc.get(u, {})
        used_v = inc.get(v, {})
        c1 = next(c for c in range(delta) if c not in used_u)
        if c1 not in used_v:
            set_edge(u, v, c1)
            continue
        c2 = next(c for c in range(delta) if c not in used_v)
        # Alternating path from v using c1, c2, c1, ...
        path: List[Tuple[int, int, int]] = []
        cur = v
        cur_c = c1
        while cur_c in inc.get(cur, {}):
            nxt = inc[cur][cur_c]
            path.append((cur, nxt, cur_c))
            cur = nxt
            cur_c = c2 if cur_c == c1 else c1
        for a, b, old_c in path:
            unset_edge(a, b, old_c)
        for a, b, old_c in path:
            set_edge(a, b, c2 if old_c == c1 else c1)
        set_edge(u, v, c1)
    return col


# ---------------------------------------------------------------------------
# Split graph builders
# ---------------------------------------------------------------------------

def make_split_graph(
    omega: int, I_nbrs: Sequence[Sequence[int]]
) -> Tuple[int, List[Edge], int]:
    """K = {0..omega-1}, I = {omega..omega+len(I_nbrs)-1}. Returns (n, edges, Delta)."""
    n = omega + len(I_nbrs)
    edges: List[Edge] = [(i, j) for i in range(omega) for j in range(i + 1, omega)]
    deg = [omega - 1] * omega + [0] * len(I_nbrs)
    for idx, nbrs in enumerate(I_nbrs):
        x = omega + idx
        assert len(nbrs) == len(set(nbrs))
        for u in nbrs:
            assert 0 <= u < omega
            edges.append((u, x))
            deg[u] += 1
            deg[x] += 1
    return n, edges, max(deg) if deg else 0


# ---------------------------------------------------------------------------
# Check Lemma 1(2): odd-Delta split graphs
# ---------------------------------------------------------------------------

def color_odd_delta_split(omega: int, I_nbrs: List[List[int]], delta: int) -> Dict[Edge, int]:
    assert delta % 2 == 1 and omega <= delta + 1
    k = (delta + 1) // 2
    n = omega + len(I_nbrs)
    if omega == 2 * k:
        assert all(len(nb) == 0 for nb in I_nbrs)
        col: Dict[Edge, int] = {}
        for i in range(2 * k - 1):
            for j in range(i + 1, 2 * k - 1):
                col[norm_e(i, j)] = (i + j) % (2 * k - 1)
            col[norm_e(i, 2 * k - 1)] = (2 * i) % (2 * k - 1)
        return col

    d = delta - omega + 1
    assert d >= 1
    # Pad I with dummy pendants so every u in K has deg_B == d
    deg_k = [0] * omega
    for nb in I_nbrs:
        for u in nb:
            deg_k[u] += 1
    padded = [list(nb) for nb in I_nbrs]
    for u in range(omega):
        for _ in range(d - deg_k[u]):
            padded.append([u])

    # Minimal prefix J with |W| >= ceil(omega/2)
    need = (omega + 1) // 2
    W: Set[int] = set()
    h = 0
    while len(W) < need:
        W_prev = set(W)
        W |= set(padded[h])
        h += 1
    vh_idx = h - 1
    J_prev = padded[:vh_idx]
    I1 = padded[h:]
    vh_nbrs = set(padded[vh_idx])

    d1_map = {u: 0 for u in range(omega)}
    for nb in I1:
        for u in nb:
            d1_map[u] += 1

    # Order K: W_prev sorted by d1, then W \ W_prev, then K \ W
    order_K = (
        sorted(W_prev, key=lambda u: d1_map[u])
        + sorted(W - W_prev)
        + sorted(set(range(omega)) - W)
    )
    b = len(W)
    a = len(W_prev)
    pos = {u: i for i, u in enumerate(order_K)}

    def M(i: int, j: int) -> int:
        return ((i + j) * k) % (2 * k - 1)

    col = {}
    for i in range(omega):
        for j in range(i + 1, omega):
            col[norm_e(order_K[i], order_K[j])] = M(i, j)

    # H1 diagram C1 (order i = 0..omega-1)
    adj_H1: Dict[int, List[int]] = {i: [] for i in range(omega)}
    for idx_off, nb in enumerate(I1):
        xv = omega + h + idx_off
        for u in nb:
            adj_H1[pos[u]].append(xv)
    C1 = []
    for i in range(omega):
        di1 = len(adj_H1[i])
        if i < b:
            C1.append([M(i, j) for j in range(omega, omega + di1)])
        else:
            C1.append([M(i, i)] + [M(i, j) for j in range(omega, 2 * k - 1)])
    check_diagram_monotonic(C1)
    col_H1 = color_from_monotonic_diagram(list(range(omega)), adj_H1, C1)
    for (a_n, b_n), c in col_H1.items():
        # a_n is i < omega, b_n is xv >= omega
        u_orig = order_K[a_n] if a_n < omega else order_K[b_n]
        x_orig = b_n if a_n < omega else a_n
        col[norm_e(u_orig, x_orig)] = c

    # v_h edges
    for u in vh_nbrs:
        col[norm_e(u, omega + vh_idx)] = M(pos[u], pos[u])

    # H2' diagram C2 (reverse order i = b-1..0)
    adj_H2: Dict[int, List[int]] = {i: [] for i in range(b)}
    for idx_off, nb in enumerate(J_prev):
        xv = omega + idx_off
        for u in nb:
            adj_H2[pos[u]].append(xv)
    rev_order = list(range(b - 1, -1, -1))
    C2 = []
    for i in rev_order:
        u_orig = order_K[i]
        di1 = len(adj_H1[i])
        suf = [M(i, j) for j in range(2 * k - 2, omega + di1 - 1, -1)]
        if u_orig in vh_nbrs:
            C2.append(suf)
        else:
            assert i < a
            C2.append([M(i, i)] + suf)
    check_diagram_monotonic(C2)
    col_H2 = color_from_monotonic_diagram(rev_order, adj_H2, C2)
    for (a_n, b_n), c in col_H2.items():
        u_orig = order_K[a_n] if a_n < omega else order_K[b_n]
        x_orig = b_n if a_n < omega else a_n
        col[norm_e(u_orig, x_orig)] = c

    # Restrict to original edges
    orig_edges = make_split_graph(omega, I_nbrs)[1]
    return {norm_e(u, v): col[norm_e(u, v)] for u, v in orig_edges}


# ---------------------------------------------------------------------------
# Check Theorem 1: Subset-Union Two-Diagram Class-1 Theorem (even Delta = 2k)
# ---------------------------------------------------------------------------

def color_thm1_subset_union(
    omega: int, I_nbrs: List[List[int]], J_idxs: List[int], delta: int
) -> Dict[Edge, int]:
    assert delta % 2 == 0 and delta >= omega >= 1
    k = delta // 2
    d = delta - omega + 1
    need = (omega + 1) // 2
    union_J: Set[int] = set()
    for ji in J_idxs:
        union_J |= set(I_nbrs[ji])
    assert need <= len(union_J) <= k

    # Minimal prefix J0 of J_idxs
    W: Set[int] = set()
    h = 0
    while len(W) < need:
        W_prev = set(W)
        W |= set(I_nbrs[J_idxs[h]])
        h += 1
    J0 = J_idxs[:h]
    J0_set = set(J0)
    vh_idx = J0[-1]
    vh_nbrs = set(I_nbrs[vh_idx])

    # Build padded I1 = (I \ J0) + dummy pendants
    deg_k = [0] * omega
    for nb in I_nbrs:
        for u in nb:
            deg_k[u] += 1
    I1_lists: List[Tuple[int, List[int]]] = [(omega + idx, I_nbrs[idx]) for idx in range(len(I_nbrs)) if idx not in J0_set]
    nxt_dummy = omega + len(I_nbrs)
    for u in range(omega):
        for _ in range(d - deg_k[u]):
            I1_lists.append((nxt_dummy, [u]))
            nxt_dummy += 1

    d1_map = {u: 0 for u in range(omega)}
    for _, nb in I1_lists:
        for u in nb:
            d1_map[u] += 1

    order_K = (
        sorted(W_prev, key=lambda u: d1_map[u])
        + sorted(W - W_prev)
        + sorted(set(range(omega)) - W)
    )
    a, b = len(W_prev), len(W)
    pos = {u: i for i, u in enumerate(order_K)}

    def L(i: int, j: int) -> int:
        return (i + j) % (2 * k)

    col: Dict[Edge, int] = {}
    for i in range(omega):
        for j in range(i + 1, omega):
            col[norm_e(order_K[i], order_K[j])] = L(i, j)

    # H1 diagram C1
    adj_H1: Dict[int, List[int]] = {i: [] for i in range(omega)}
    for xv, nb in I1_lists:
        for u in nb:
            adj_H1[pos[u]].append(xv)
    C1 = []
    for i in range(omega):
        di1 = len(adj_H1[i])
        if i < b:
            C1.append([L(i, j) for j in range(omega, omega + di1)])
        else:
            C1.append([L(i, i)] + [L(i, j) for j in range(omega, 2 * k)])
    check_diagram_monotonic(C1)
    c1 = color_from_monotonic_diagram(list(range(omega)), adj_H1, C1)
    for (a_n, b_n), c in c1.items():
        u_orig = order_K[a_n] if a_n < omega else order_K[b_n]
        x_orig = b_n if a_n < omega else a_n
        col[norm_e(u_orig, x_orig)] = c

    # v_h edges
    for u in vh_nbrs:
        col[norm_e(u, omega + vh_idx)] = L(pos[u], pos[u])

    # H2' diagram C2 (decreasing i = b-1..0)
    adj_H2: Dict[int, List[int]] = {i: [] for i in range(b)}
    for ji in J0[:-1]:
        xv = omega + ji
        for u in I_nbrs[ji]:
            adj_H2[pos[u]].append(xv)
    rev_order = list(range(b - 1, -1, -1))
    C2 = []
    for i in rev_order:
        u_orig = order_K[i]
        di1 = len(adj_H1[i])
        suf = [L(i, j) for j in range(2 * k - 1, omega + di1 - 1, -1)]
        if u_orig in vh_nbrs:
            C2.append(suf)
        else:
            C2.append([L(i, i)] + suf)
    check_diagram_monotonic(C2)
    c2 = color_from_monotonic_diagram(rev_order, adj_H2, C2)
    for (a_n, b_n), c in c2.items():
        u_orig = order_K[a_n] if a_n < omega else order_K[b_n]
        x_orig = b_n if a_n < omega else a_n
        col[norm_e(u_orig, x_orig)] = c

    orig_edges = make_split_graph(omega, I_nbrs)[1]
    return {norm_e(u, v): col[norm_e(u, v)] for u, v in orig_edges}


# ---------------------------------------------------------------------------
# Check Theorem 2: Nested-Star List-Edge-Coloring via Galvin + Gale-Shapley
# ---------------------------------------------------------------------------

def gale_shapley_kernel(
    edges_sub: Set[Tuple[int, int]], chi: Dict[Tuple[int, int], int]
) -> Set[Tuple[int, int]]:
    """Stable matching on L' where u in W ranks by decreasing chi, c in C by increasing chi."""
    if not edges_sub:
        return set()
    w_prefs: Dict[int, List[int]] = {}
    for u, c in edges_sub:
        w_prefs.setdefault(u, []).append(c)
    for u in w_prefs:
        w_prefs[u].sort(key=lambda c: -chi[(u, c)])

    next_idx = {u: 0 for u in w_prefs}
    free_w = deque(w_prefs.keys())
    match_c: Dict[int, int] = {}  # c -> u

    while free_w:
        u = free_w.popleft()
        if next_idx[u] >= len(w_prefs[u]):
            continue
        c = w_prefs[u][next_idx[u]]
        next_idx[u] += 1
        if c not in match_c:
            match_c[c] = u
        else:
            u_cur = match_c[c]
            if chi[(u, c)] < chi[(u_cur, c)]:
                match_c[c] = u
                free_w.append(u_cur)
            else:
                free_w.append(u)

    K = {(u, c) for c, u in match_c.items()}
    # Verify kernel property explicitly!
    w_used = {u for u, _ in K}
    c_used = {c for _, c in K}
    assert len(w_used) == len(K) and len(c_used) == len(K)
    for e in edges_sub - K:
        u, c = e
        has_out = (
            any(u2 == u and chi[(u2, c2)] > chi[e] for u2, c2 in K)
            or any(c2 == c and chi[(u2, c2)] < chi[e] for u2, c2 in K)
        )
        assert has_out, f"Gale-Shapley output is not a kernel at {e}"
    return K


def lift_nested_star_coloring(
    W: Sequence[int],
    nbrs_I: Dict[int, List[int]],
    phi_nest: Dict[Tuple[int, int], int],
) -> Dict[Edge, int]:
    """Constructive Theorem 2 lift from H_nest proper edge-coloring to B = (W, I)."""
    chi: Dict[Tuple[int, int], int] = {}
    L_lists: Dict[int, List[int]] = {}
    E_L: Set[Tuple[int, int]] = set()
    for u in W:
        d_u = len(nbrs_I[u])
        assert d_u >= 1
        lu = []
        for q in range(1, d_u + 1):
            c = phi_nest[(u, q)]
            assert c not in lu
            lu.append(c)
            e = (u, c)
            chi[e] = q
            E_L.add(e)
        L_lists[u] = lu

    # Verify chi property (2): distinct at each c
    c_seen: Dict[int, Set[int]] = {}
    for (u, c), q in chi.items():
        assert q not in c_seen.get(c, set())
        c_seen.setdefault(c, set()).add(q)

    # Verify d^+(e) <= d(u) - 1
    rem_lists: Dict[Tuple[int, int], Set[int]] = {e: set(nbrs_I[e[0]]) for e in E_L}
    rem_E = set(E_L)
    psi_star: Dict[Tuple[int, int], int] = {}

    while rem_E:
        for e in rem_E:
            u, c = e
            d_out = sum(
                1 for e2 in rem_E
                if e2 != e and ((e2[0] == u and chi[e2] > chi[e]) or (e2[1] == c and chi[e2] < chi[e]))
            )
            assert len(rem_lists[e]) >= d_out + 1
        # Pick any x appearing in some rem_list
        any_e = next(iter(rem_E))
        x = next(iter(rem_lists[any_e]))
        S_x = {e for e in rem_E if x in rem_lists[e]}
        K_x = gale_shapley_kernel(S_x, chi)
        assert K_x
        for e in K_x:
            psi_star[e] = x
        rem_E -= K_x
        for e in S_x - K_x:
            rem_lists[e].remove(x)

    # Invert psi_star to psi : E(B) -> C
    psi: Dict[Edge, int] = {}
    for u in W:
        mapped_x = set()
        for c in L_lists[u]:
            x = psi_star[(u, c)]
            assert x not in mapped_x
            mapped_x.add(x)
            psi[norm_e(u, x)] = c
        assert mapped_x == set(nbrs_I[u])
    return psi


# ---------------------------------------------------------------------------
# Exact overfull checker (2^n) & small-graph edge-coloring SAT/backtrack
# ---------------------------------------------------------------------------

def has_delta_overfull_exhaustive(num_v: int, edges: Sequence[Edge], delta: int) -> List[int] | None:
    adj = [0] * num_v
    for u, v in edges:
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    for mask in range(1, 1 << num_v):
        sz = mask.bit_count()
        if sz < 3 or sz % 2 == 0:
            continue
        e2 = 0
        tmp = mask
        while tmp:
            lsb = tmp & -tmp
            v = lsb.bit_length() - 1
            e2 += (adj[v] & mask).bit_count()
            tmp ^= lsb
        if e2 > delta * (sz - 1):
            return [v for v in range(num_v) if (mask >> v) & 1]
    return None


def exact_edge_color_backtrack(num_v: int, edges: Sequence[Edge], delta: int) -> Optional[Dict[Edge, int]]:
    """Small-graph exact Delta-edge-coloring solver (MRV backtracking)."""
    m = len(edges)
    used = [0] * num_v
    assigned = [-1] * m
    all_mask = (1 << delta) - 1

    def bt(done: int) -> bool:
        if done == m:
            return True
        best_i = -1
        best_avail = 0
        best_cnt = delta + 1
        for i in range(m):
            if assigned[i] != -1:
                continue
            u, v = edges[i]
            avail = all_mask & ~(used[u] | used[v])
            cnt = avail.bit_count()
            if cnt == 0:
                return False
            if cnt < best_cnt:
                best_cnt = cnt
                best_i = i
                best_avail = avail
                if cnt == 1:
                    break
        u, v = edges[best_i]
        cand = best_avail
        while cand:
            bit = cand & -cand
            c = bit.bit_length() - 1
            cand ^= bit
            assigned[best_i] = c
            used[u] |= bit
            used[v] |= bit
            if bt(done + 1):
                return True
            used[u] ^= bit
            used[v] ^= bit
            assigned[best_i] = -1
        return False

    if bt(0):
        return {norm_e(edges[i][0], edges[i][1]): assigned[i] for i in range(m)}
    return None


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
    rng = random.Random(19852026)

    # 1. Lemma 1(2): odd-Delta split graphs (incl. omega=1, omega=2k, and b > k!)
    lem1_cnt = 0
    # omega = 1 star K_{1, 5}
    col = color_odd_delta_split(1, [[0] for _ in range(5)], 5)
    verify_proper_edge_coloring(6, make_split_graph(1, [[0] for _ in range(5)])[1], col, 5)
    lem1_cnt += 1
    # omega = 2k = 6, no I
    col = color_odd_delta_split(6, [], 5)
    verify_proper_edge_coloring(6, make_split_graph(6, [])[1], col, 5)
    lem1_cnt += 1
    # Explicit b > k case: omega = 9, Delta = 9 (k = 5), single vertex v_1 of deg 8 > k=5!
    I_bk = [[0, 1, 2, 3, 4, 5, 6, 7], [8]]
    n_bk, e_bk, d_bk = make_split_graph(9, I_bk)
    assert d_bk == 9
    col = color_odd_delta_split(9, I_bk, 9)
    verify_proper_edge_coloring(n_bk, e_bk, col, 9)
    lem1_cnt += 1

    for _ in range(120):
        omega = rng.randint(2, 12)
        delta = rng.randrange(max(omega, 3) | 1, 2 * omega + 5, 2)
        d = delta - omega + 1
        I_nbrs = []
        deg_k = [0] * omega
        for _x in range(rng.randint(1, 10)):
            sz = rng.randint(1, min(omega - 1, 6))
            cand = [u for u in range(omega) if deg_k[u] < d]
            if not cand:
                break
            nb = rng.sample(cand, min(sz, len(cand)))
            for u in nb:
                deg_k[u] += 1
            I_nbrs.append(nb)
        n_g, e_g, d_g = make_split_graph(omega, I_nbrs)
        if d_g % 2 == 0:
            # add one pendant on max-deg vertex to make odd
            u_top = max(range(omega), key=lambda u: deg_k[u])
            I_nbrs.append([u_top])
            n_g, e_g, d_g = make_split_graph(omega, I_nbrs)
        assert d_g % 2 == 1
        col = color_odd_delta_split(omega, I_nbrs, d_g)
        verify_proper_edge_coloring(n_g, e_g, col, d_g)
        lem1_cnt += 1

    # 2. Lemma 3: high-Delta König bound (odd and even omega)
    lem3_cnt = 0
    for _ in range(100):
        omega = rng.randint(2, 11)
        min_d = (2 * omega - 2) if (omega % 2 == 0) else (2 * omega - 1)
        delta = rng.randint(min_d, min_d + 4)
        d = delta - omega + 1
        I_nbrs = []
        deg_k = [0] * omega
        for _x in range(rng.randint(1, 12)):
            cand = [u for u in range(omega) if deg_k[u] < d]
            if not cand:
                break
            nb = rng.sample(cand, min(rng.randint(1, omega - 1), len(cand)))
            for u in nb:
                deg_k[u] += 1
            I_nbrs.append(nb)
        n_g, e_g, d_g = make_split_graph(omega, I_nbrs)
        if d_g < min_d:
            u_top = max(range(omega), key=lambda u: deg_k[u])
            I_nbrs.extend([[u_top] for _ in range(min_d - d_g)])
            n_g, e_g, d_g = make_split_graph(omega, I_nbrs)
        # Apply Lemma 3 coloring directly
        col = {}
        B_edges = [(u, omega + idx) for idx, nb in enumerate(I_nbrs) for u in nb]
        if omega % 2 == 0:
            for i in range(omega - 1):
                for j in range(i + 1, omega - 1):
                    col[norm_e(i, j)] = (i + j) % (omega - 1)
                col[norm_e(i, omega - 1)] = (2 * i) % (omega - 1)
            bcol = konig_edge_color(list(range(omega)), B_edges, d_g - (omega - 1))
            for e, c in bcol.items():
                col[e] = c + (omega - 1)
        else:
            for i in range(omega):
                for j in range(i + 1, omega):
                    col[norm_e(i, j)] = (i + j) % omega
            used_edge = set()
            rem_B = []
            deg_k_now = [0] * omega
            for u, x in B_edges:
                deg_k_now[u] += 1
            for u, x in B_edges:
                if deg_k_now[u] == d_g - omega + 1 and u not in used_edge:
                    col[norm_e(u, x)] = (2 * u) % omega
                    used_edge.add(u)
                else:
                    rem_B.append((u, x))
            bcol = konig_edge_color(list(range(omega)), rem_B, d_g - omega)
            for e, c in bcol.items():
                col[e] = c + omega
        verify_proper_edge_coloring(n_g, e_g, col, d_g)
        lem3_cnt += 1

    # 3. Lemma 4: exhaustive 2^n overfull <=> neighborhood-overfull (even Delta)
    lem4_cnt = 0
    lem4_ov = 0
    for _ in range(120):
        omega = rng.randint(3, 7)
        delta = rng.randrange(omega if omega % 2 == 0 else omega + 1, 2 * omega, 2)
        if _ < 5:
            # Test omega = Delta + 1 case too!
            delta = 2 * rng.randint(1, 3)
            omega = delta + 1
        d = delta - omega + 1
        I_nbrs = []
        deg_k = [0] * omega
        for _x in range(rng.randint(0, max(0, 12 - omega))):
            cand = [u for u in range(omega) if deg_k[u] < d]
            if not cand:
                break
            if omega <= 1:
                break
            nb = rng.sample(cand, min(rng.randint(1, omega - 1), len(cand)))
            for u in nb:
                deg_k[u] += 1
            I_nbrs.append(nb)
        n_g, e_g, d_g = make_split_graph(omega, I_nbrs)
        if d_g != delta:
            continue
        ov_set = has_delta_overfull_exhaustive(n_g, e_g, delta)
        # Check neighborhood-overfull formula from PROOF.md L85
        nb_ov = False
        for v in range(omega):
            if (omega - 1) + deg_k[v] == delta:
                e_nv = omega * (omega - 1) // 2 + sum(len(nb) for nb in I_nbrs if v in nb)
                if e_nv > delta * (delta // 2):
                    nb_ov = True
                    break
        assert (ov_set is not None) == nb_ov, f"Lemma 4 mismatch: ov_set={ov_set}, nb_ov={nb_ov}"
        if nb_ov:
            lem4_ov += 1
        lem4_cnt += 1

    # 4. Theorem 1: Subset-Union Two-Diagram Class-1 Theorem (even Delta = 2k >= omega)
    thm1_cnt = 0
    for _ in range(180):
        omega = rng.randint(2, 14)
        k = rng.randint((omega + 1) // 2, omega)
        delta = 2 * k
        d = delta - omega + 1
        need = (omega + 1) // 2
        # Build J with |union| in [need, k]
        target_union_sz = rng.randint(need, k)
        target_W = rng.sample(range(omega), target_union_sz)
        I_nbrs = []
        deg_k = [0] * omega
        # Partition target_W into 1..min(4, len) subsets (with possible overlaps)
        h_parts = rng.randint(1, min(4, target_union_sz))
        covered: Set[int] = set()
        J_idxs = []
        for idx in range(h_parts):
            if idx == h_parts - 1:
                rem = list(set(target_W) - covered)
                extra = rng.sample(target_W, rng.randint(0, min(2, target_union_sz)))
                nb = list(set(rem) | set(extra))
            else:
                nb = rng.sample(target_W, rng.randint(1, target_union_sz))
            nb = [u for u in nb if deg_k[u] < d]
            if nb:
                for u in nb:
                    deg_k[u] += 1
                covered |= set(nb)
                J_idxs.append(len(I_nbrs))
                I_nbrs.append(nb)
        if len(covered) < need:
            continue
        # Add random extra vertices in I \ J
        for _x in range(rng.randint(0, 8)):
            cand = [u for u in range(omega) if deg_k[u] < d]
            if not cand:
                break
            nb = rng.sample(cand, min(rng.randint(1, omega - 1), len(cand)))
            for u in nb:
                deg_k[u] += 1
            I_nbrs.append(nb)
        n_g, e_g, d_g = make_split_graph(omega, I_nbrs)
        assert d_g <= delta
        col = color_thm1_subset_union(omega, I_nbrs, J_idxs, delta)
        verify_proper_edge_coloring(n_g, e_g, col, delta)
        thm1_cnt += 1

    # 5. Theorem 2: Nested-Star List-Edge-Coloring (incl. d_max=1, unequal degrees, twins)
    thm2_cnt = 0
    for _ in range(120):
        w_sz = rng.randint(1, 8)
        i_sz = rng.randint(2, 10)
        W = list(range(w_sz))
        I_nodes = list(range(w_sz, w_sz + i_sz))
        nbrs_I: Dict[int, List[int]] = {}
        for u in W:
            deg_u = rng.randint(1, min(i_sz, 5))
            nbrs_I[u] = rng.sample(I_nodes, deg_u)
        d_max = max(len(nbrs_I[u]) for u in W)
        # Generate a proper edge-coloring phi_nest of H_nest using colors 0..num_c-1
        nest_edges = [(u, w_sz + i_sz + q) for u in W for q in range(1, len(nbrs_I[u]) + 1)]
        delta_nest = max(
            d_max,
            max(sum(1 for u in W if len(nbrs_I[u]) >= q) for q in range(1, d_max + 1)),
        )
        raw_phi = konig_edge_color(W, nest_edges, delta_nest)
        phi_nest = {(u, q): raw_phi[norm_e(u, w_sz + i_sz + q)] for u in W for q in range(1, len(nbrs_I[u]) + 1)}
        psi = lift_nested_star_coloring(W, nbrs_I, phi_nest)
        B_edges = [norm_e(u, x) for u in W for x in nbrs_I[u]]
        verify_proper_edge_coloring(w_sz + i_sz, B_edges, psi, delta_nest)
        for u in W:
            assert {psi[norm_e(u, x)] for x in nbrs_I[u]} == {phi_nest[(u, q)] for q in range(1, len(nbrs_I[u]) + 1)}
        thm2_cnt += 1

    # 6. Theorem 3(2) end-to-end compression (strictly 2|V(G0)| > 7*Delta!)
    #    Choose even Delta = 6 (k=3), omega = 4 (4 <= 6 <= 6!), d = 3, g = 3 - 2 + 1 = 2!
    #    W_small size <= ceil(4/2)-1 = 1? Wait: every x in I_small has deg >= 2, so |W_small| >= 2!
    #    Try even Delta = 8 (k=4), omega = 5 (5 <= 8 <= 8!), d = 4, g = 4 - 3 + 1 = 2!
    #    |W_small| <= ceil(5/2)-1 = 2! So W_small = {0, 1}, I_small = 14 copies of {0, 1}!
    #    Wait: deg(0) <= 8 = 4 + 4 => at most 4 copies of {0, 1} (d = 4!).
    #    For 2|V(G0)| > 7*Delta with deg <= d, |I_small| <= |W_small| * d / 2 <= (omega/2) * (Delta/2) / 2!
    #    So need Delta >= 12! Take Delta = 16 (k=8), omega = 9, d = 8, g = 8 - 5 + 1 = 4!
    #    W_small = {0,1,2,3} (size 4 = ceil(9/2)-1), each has 8 edges to I_small -> |I_small| = 16 pairs (deg 2)!
    #    I_big: vertices 4,5,6,7,8 (5 vertices, each deg <= 8) -> e.g. 8 copies of {4,5,6,7,8} (deg 5 > g=4)!
    #    Check |V(G0)| = 9 + 8 + 16 = 33 -> 2*33 = 66 <= 112 (need more I_small!).
    #    Take Delta = 20 (k=10), omega = 11, d = 10, g = 10 - 6 + 1 = 5.
    #    W_small = {0..4} (size 5), 25 pairs (each u in 0..4 in 10 pairs)!
    #    I_big = 10 copies of {5..10} (deg 6 > 5, each u in 5..10 has deg 10)!
    #    |V(G0)| = 11 + 10 + 25 = 46 -> 92 <= 140. Need Delta = 32 (k=16, omega=17, d=16, g=8)!
    #    With W_small size 8, d=16 => 64 pairs of deg 2! I_big = 16 copies of size 9 => |V(G0)| = 17+16+64 = 97 -> 194 <= 224.
    #    With Delta = 40 (k=20, omega=21, d=20, g=10): W_small=10, 100 pairs! I_big=20 copies of {10..20} -> |V|=21+20+100=141 -> 282 > 280!
    Delta = 40
    omega = 21
    d = Delta - omega + 1  # 20
    # W_small = {0..9}, 100 deg-2 pairs (10-regular simple? No, 100 pairs = 20-regular multigraph? Wait:
    # 10 vertices, each has deg 20 -> can't do simple with deg-2 pairs? YES: I_small is a set of vertices,
    # each connected to 2 vertices of W_small — multiple vertices in I_small CAN have the same neighborhood {a, b}! That's STILL a simple graph!)
    I_small_nb = [[j, (j + 1) % 10] for j in range(10) for _ in range(10)]  # 100 verts, each u in 0..9 has deg 20!
    # Wait: check K_free = empty! All u in 10..20 need deg 20 in I_big:
    # 20 vertices in I_big, each adjacent to all 11 vertices {10..20} (deg 11 > g=10)!
    I_big_nb = [list(range(10, 21)) for _ in range(20)]
    I_all = I_big_nb + I_small_nb
    n0, e0, d0 = make_split_graph(omega, I_all)
    assert n0 == 141 and d0 == 40 and 2 * n0 > 7 * Delta  # 282 > 280!
    # Compress G0 -> G*: W_small = {0..9}, d_s(u) = 20, d_max = 20!
    Z_nb = [list(range(10)) for _ in range(20)]  # H_nest = K_{10, 20}!
    n_star, e_star, d_star = make_split_graph(omega, I_big_nb + Z_nb)
    assert d_star == 40 and omega <= n_star == 61 <= 3 * Delta  # 61 <= 120!
    assert 3 * Delta >= n_star and 7 * d_star >= 2 * n_star  # 280 >= 122 => Delta > (1/4 + 1/28)|V(G*)|!
    # Verify NO Delta-overfull set in G* (via Lemma 4, since G* is even-Delta split with omega=21 <= 40!):
    for v in range(omega):
        e_nv = omega * (omega - 1) // 2 + sum(len(nb) for nb in (I_big_nb + Z_nb) if v in nb)
        assert e_nv <= d_star * (d_star // 2)

    # Also test FULL compress -> exact SAT/backtrack -> Theorem 2 lift on a small instance!
    # omega=5, Delta=6 (k=3, d=2, g=2): W_small={0,1}, I_small=[[0,1],[0,1]], I_big=[[2,3,4]]
    # (doesn't need 2|V|>7Delta for testing the lift itself!)
    om_s, del_s = 5, 6
    Ib_s = [[2, 3, 4], [2, 3, 4]]
    Is_s = [[0, 1], [0, 1]]
    n_s0, e_s0, d_s0 = make_split_graph(om_s, Ib_s + Is_s)
    assert d_s0 == del_s
    # H_nest has z1={0,1}, z2={0,1} (same as Is_s here); tweak Is_s to 3 vertices:
    # om_s=6, del_s=8 (d=3, g=3): W_small={0,1,2}, Is_s=[[0,1],[1,2],[0,2]] (d_s=2 each), plus [0,1,2] -> no, use pairs!
    Is_t = [[0, 1], [1, 2], [0, 2]]  # d_s = 2 each, NOT isomorphic to H_nest = [[0,1,2],[0,1,2]]!
    Ib_t = [[3, 4, 5], [3, 4, 5], [3, 4, 5]]  # wait: add [0,3,4], [1,4,5], [2,3,5] to reach deg 8!
    Ib_t = [[0, 3, 4, 5], [1, 3, 4, 5], [2, 3, 4, 5]]  # u=0..2: 1+2=3=d; u=3..5: 3=d!
    n_t0, e_t0, d_t0 = make_split_graph(6, Ib_t + Is_t)
    assert d_t0 == 8
    # Build G* = G_big U H_nest (d_max = 2)
    Z_t = [[0, 1, 2], [0, 1, 2]]
    n_ts, e_ts, d_ts = make_split_graph(6, Ib_t + Z_t)
    assert d_ts == 8
    # Color G* using exact backtracking (11 vertices, fast!)
    col_star = exact_edge_color_backtrack(n_ts, e_ts, d_ts)
    assert col_star is not None
    verify_proper_edge_coloring(n_ts, e_ts, col_star, d_ts)
    # Extract phi_nest and lift via Theorem 2!
    phi_t = {(u, q): col_star[norm_e(u, 6 + len(Ib_t) + q - 1)] for u in (0, 1, 2) for q in (1, 2)}
    nbrs_It = {u: [6 + len(Ib_t) + idx for idx, nb in enumerate(Is_t) if u in nb] for u in (0, 1, 2)}
    psi_t = lift_nested_star_coloring([0, 1, 2], nbrs_It, phi_t)
    # Assemble full coloring of G0!
    col_full = {norm_e(u, v): col_star[norm_e(u, v)] for u, v in make_split_graph(6, Ib_t)[1]}
    col_full.update(psi_t)
    verify_proper_edge_coloring(n_t0, e_t0, col_full, d_t0)

    print(
        f"PASS: zero-float/zero-Div check OK; "
        f"lem1_odd={lem1_cnt} (incl. omega=1,2k,b>k), "
        f"lem3_konig={lem3_cnt}, "
        f"lem4_exhaustive={lem4_cnt} (overfull={lem4_ov}), "
        f"thm1_subset_union={thm1_cnt}, "
        f"thm2_nested_star={thm2_cnt}, "
        f"thm3_strict_2n>7D=(141->61,Delta=40,0_ov)+lift_OK"
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
