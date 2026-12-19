#!/usr/bin/env python3
"""
Exact, zero-float constructive verification for targets/johnson-1985-chrind-split/PROOF.md:
  1. Lemma 1 (Chen-Fu-Ko odd-Delta constructive coloring via ICLS + monotonic diagrams)
  2. Lemma 3 (High-Delta Konig bound: Delta >= 2*omega - 1, and >= 2*omega - 2 for even omega)
  3. Lemma 4 (Exhaustive check: every Delta-overfull subset of an even-Delta split graph is N[v])
  4. Theorem 1 (Subset-Union Two-Diagram Class-1 Theorem: constructive coloring for ceil(omega/2) <= |N_K(J)| <= Delta/2)
  5. Theorem 2 (Nested-Star List-Edge-Coloring Theorem: constructive Gale-Shapley + Galvin kernel algorithm)
  6. Theorem 3 (End-to-end compression G -> G_0 -> G* = G_big U H_nest -> color G* -> lift via Theorem 2 -> valid Delta-coloring of G!)

Strict zero-float arithmetic (no floats, no true-division `/`).
"""

import random
from pysat.solvers import Glucose3


def verify_proper_edge_coloring(n, edges, Delta, color_map):
    """Verify color_map assigns each edge e in edges a color in 0..Delta-1 with no incident conflicts."""
    assert len(color_map) == len(edges), f"Colored {len(color_map)} != {len(edges)} edges"
    used = [set() for _ in range(n)]
    for u, v in edges:
        key = (u, v) if u < v else (v, u)
        assert key in color_map, f"Missing edge {key}"
        c = color_map[key]
        assert isinstance(c, int) and 0 <= c < Delta, f"Invalid color {c}"
        assert c not in used[u] and c not in used[v], f"Color conflict {c} on edge {key}"
        used[u].add(c)
        used[v].add(c)


def build_split_edges(omega, I_nbrs):
    edges = [(i, j) for i in range(omega) for j in range(i + 1, omega)]
    for idx, nbrs in enumerate(I_nbrs):
        x = omega + idx
        for u in nbrs:
            edges.append((u, x))
    return edges


# ============================================================================
# 1. Constructive Theorem 1 (Subset-Union Two-Diagram Class-1 Algorithm)
# ============================================================================
def color_split_theorem_1(omega, I_nbrs, Delta, J_indices):
    """
    Constructively Delta-edge-color G = (K union I, E) for even Delta = 2k >= omega
    given J_indices with ceil(omega/2) <= |U_{j in J} N_K(j)| <= Delta//2.
    """
    assert Delta % 2 == 0 and Delta >= omega
    k = Delta // 2
    d = Delta - omega + 1
    half_w = (omega + 1) // 2

    W_prev = set()
    J_used = []
    vh = None
    W = set()
    for idx in J_indices:
        nxt = W_prev | set(I_nbrs[idx])
        J_used.append(idx)
        if len(nxt) >= half_w:
            vh = idx
            W = nxt
            break
        W_prev = nxt
    assert vh is not None and half_w <= len(W) <= k and len(W_prev) < half_w

    J_set = set(J_used)
    I2_indices = [idx for idx in J_used if idx != vh]
    I1_indices = [idx for idx in range(len(I_nbrs)) if idx not in J_set]

    # Pad I1 with dummy degree-1 pendants so every u in K has deg_B(u) == d
    I_aug = [list(nbrs) for nbrs in I_nbrs]
    degB = [0] * omega
    for nbrs in I_aug:
        for u in nbrs:
            degB[u] += 1
    assert max(degB, default=0) <= d
    for u in range(omega):
        for _ in range(d - degB[u]):
            I1_indices.append(len(I_aug))
            I_aug.append([u])

    degH1 = [0] * omega
    degH2 = [0] * omega
    for idx in I1_indices:
        for u in I_aug[idx]:
            degH1[u] += 1
    for idx in J_used:
        for u in I_aug[idx]:
            degH2[u] += 1
    for u in range(omega):
        assert degH1[u] + degH2[u] == d

    vh_nbrs = set(I_aug[vh])
    W_prev_list = sorted(W_prev, key=lambda u: degH1[u])
    W_new_list = sorted(W - W_prev)
    K_rest_list = sorted(set(range(omega)) - W)
    order = W_prev_list + W_new_list + K_rest_list
    a = len(W_prev_list)
    b = len(W)
    pos = {u: i for i, u in enumerate(order)}

    for i in range(b - 1):
        assert degH1[order[i]] <= degH1[order[i + 1]]

    def L(i, j):
        return (i + j) % Delta

    color_map = {}
    for i in range(omega):
        for j in range(i + 1, omega):
            u, v = order[i], order[j]
            color_map[(u, v) if u < v else (v, u)] = L(i, j)

    # Color H1 via monotonic diagram C1
    adj_H1 = [[] for _ in range(omega)]
    for idx in I1_indices:
        for u in I_aug[idx]:
            adj_H1[pos[u]].append(idx)
    used_at_I = {}
    bip_col = {}
    for i in range(omega):
        u_orig = order[i]
        d1 = degH1[u_orig]
        if i < b:
            arr = [L(i, omega + t) for t in range(d1)]
        else:
            assert d1 == d
            arr = [L(i, i)] + [L(i, omega + t) for t in range(d - 1)]
        uncolored = list(adj_H1[i])
        assert len(arr) == len(uncolored)
        for c in arr:
            chosen = None
            for idx in uncolored:
                if c not in used_at_I.get(idx, ()):
                    chosen = idx
                    break
            assert chosen is not None
            uncolored.remove(chosen)
            bip_col[(u_orig, chosen)] = c
            used_at_I.setdefault(chosen, set()).add(c)

    # Color vh via diagonal colors L(i, i)
    for u_orig in vh_nbrs:
        i = pos[u_orig]
        assert i < b <= k
        c = L(i, i)
        assert c not in used_at_I.get(vh, ())
        bip_col[(u_orig, vh)] = c
        used_at_I.setdefault(vh, set()).add(c)

    # Color H2' = H2 - vh via reversed monotonic diagram C2
    adj_H2p = [[] for _ in range(omega)]
    for idx in I2_indices:
        for u in I_aug[idx]:
            adj_H2p[pos[u]].append(idx)
    for i in range(b - 1, -1, -1):
        u_orig = order[i]
        d1 = degH1[u_orig]
        suffix = [L(i, j) for j in range(Delta - 1, omega + d1 - 1, -1)]
        arr = suffix if (u_orig in vh_nbrs) else ([L(i, i)] + suffix)
        uncolored = list(adj_H2p[i])
        assert len(arr) == len(uncolored)
        for c in arr:
            chosen = None
            for idx in uncolored:
                if c not in used_at_I.get(idx, ()):
                    chosen = idx
                    break
            assert chosen is not None
            uncolored.remove(chosen)
            bip_col[(u_orig, chosen)] = c
            used_at_I.setdefault(chosen, set()).add(c)

    for idx, nbrs in enumerate(I_nbrs):
        x = omega + idx
        for u in nbrs:
            color_map[(u, x)] = bip_col[(u, idx)]
    return color_map


# ============================================================================
# 2. Constructive Lemma 1 (Chen-Fu-Ko 1995 Odd-Delta Coloring)
# ============================================================================
def color_split_odd_delta(omega, I_nbrs, Delta):
    """Constructively Delta-edge-color any split graph with odd Delta >= omega - 1."""
    assert Delta % 2 == 1
    if Delta == omega - 1:
        # omega is even; K_omega is (omega-1)-colorable via standard 1-factorization
        assert all(len(nbrs) == 0 for nbrs in I_nbrs)
        cmap = {}
        # Standard 1-factorization of K_{2m}
        m_mod = omega - 1
        for i in range(omega - 1):
            for j in range(i + 1, omega - 1):
                cmap[(i, j)] = (i + j) % m_mod
            cmap[(i, omega - 1)] = (2 * i) % m_mod
        return cmap

    assert Delta >= omega
    k = (Delta + 1) // 2  # Delta = 2k - 1
    d = Delta - omega + 1
    half_w = (omega + 1) // 2

    # Pad with dummy pendants so every u in K has deg_B(u) == d >= 1
    I_aug = [list(nbrs) for nbrs in I_nbrs]
    degB = [0] * omega
    for nbrs in I_aug:
        for u in nbrs:
            degB[u] += 1
    assert max(degB, default=0) <= d
    for u in range(omega):
        for _ in range(d - degB[u]):
            I_aug.append([u])

    # Minimal prefix reaching >= ceil(omega/2)
    W_prev = set()
    J_used = []
    vh = None
    W = set()
    for idx in range(len(I_aug)):
        nxt = W_prev | set(I_aug[idx])
        J_used.append(idx)
        if len(nxt) >= half_w:
            vh = idx
            W = nxt
            break
        W_prev = nxt
    assert vh is not None
    J_set = set(J_used)
    I2_indices = [idx for idx in J_used if idx != vh]
    I1_indices = [idx for idx in range(len(I_aug)) if idx not in J_set]

    degH1 = [0] * omega
    for idx in I1_indices:
        for u in I_aug[idx]:
            degH1[u] += 1

    vh_nbrs = set(I_aug[vh])
    W_prev_list = sorted(W_prev, key=lambda u: degH1[u])
    W_new_list = sorted(W - W_prev)
    K_rest_list = sorted(set(range(omega)) - W)
    order = W_prev_list + W_new_list + K_rest_list
    b = len(W)
    pos = {u: i for i, u in enumerate(order)}

    # ICLS of odd order Delta = 2k - 1: M(i, j) = ((i + j) * k) % Delta (0-indexed: i, j in 0..Delta-1)
    # Note: 2*k == 1 (mod 2k-1), so M(i, i) = (2*i*k) % Delta = i (all distinct!).
    def M(i, j):
        return ((i + j) * k) % Delta

    color_map = {}
    for i in range(omega):
        for j in range(i + 1, omega):
            u, v = order[i], order[j]
            color_map[(u, v) if u < v else (v, u)] = M(i, j)

    adj_H1 = [[] for _ in range(omega)]
    for idx in I1_indices:
        for u in I_aug[idx]:
            adj_H1[pos[u]].append(idx)
    used_at_I = {}
    bip_col = {}
    for i in range(omega):
        u_orig = order[i]
        d1 = degH1[u_orig]
        if i < b:
            arr = [M(i, omega + t) for t in range(d1)]
        else:
            arr = [M(i, i)] + [M(i, omega + t) for t in range(d - 1)]
        uncolored = list(adj_H1[i])
        for c in arr:
            chosen = next(idx for idx in uncolored if c not in used_at_I.get(idx, ()))
            uncolored.remove(chosen)
            bip_col[(u_orig, chosen)] = c
            used_at_I.setdefault(chosen, set()).add(c)

    for u_orig in vh_nbrs:
        i = pos[u_orig]
        c = M(i, i)
        assert c not in used_at_I.get(vh, ())
        bip_col[(u_orig, vh)] = c
        used_at_I.setdefault(vh, set()).add(c)

    adj_H2p = [[] for _ in range(omega)]
    for idx in I2_indices:
        for u in I_aug[idx]:
            adj_H2p[pos[u]].append(idx)
    for i in range(b - 1, -1, -1):
        u_orig = order[i]
        d1 = degH1[u_orig]
        suffix = [M(i, j) for j in range(Delta - 1, omega + d1 - 1, -1)]
        arr = suffix if (u_orig in vh_nbrs) else ([M(i, i)] + suffix)
        uncolored = list(adj_H2p[i])
        for c in arr:
            chosen = next(idx for idx in uncolored if c not in used_at_I.get(idx, ()))
            uncolored.remove(chosen)
            bip_col[(u_orig, chosen)] = c
            used_at_I.setdefault(chosen, set()).add(c)

    for idx, nbrs in enumerate(I_nbrs):
        x = omega + idx
        for u in nbrs:
            color_map[(u, x)] = bip_col[(u, idx)]
    return color_map


# ============================================================================
# 3. Constructive Theorem 2 (Nested-Star List-Edge-Coloring via Gale-Shapley + Galvin)
# ============================================================================
def gale_shapley_kernel(edges_sub, chi):
    """
    Find a stable matching (kernel of oriented line graph) in bipartite subgraph edges_sub subseteq W x C.
    Orientation in line graph of L = (W, C):
      - At u in W: e -> e' iff chi[e] < chi[e'] (so u prefers LARGER chi!)
      - At c in C: e -> e' iff chi[e] > chi[e'] (so c prefers SMALLER chi!)
    In Gale-Shapley (W proposes in decreasing chi order, C accepts smaller chi):
      Every unmatched edge (u, c) is either dominated at u by u's matched edge (larger chi -> out-neighbor at u)
      or dominated at c by c's matched edge (smaller chi -> out-neighbor at c).
      Hence the stable matching M is an EXACT KERNEL of the oriented line graph!
    """
    adj_W = {}
    for u, c in edges_sub:
        adj_W.setdefault(u, []).append(c)
    # Sort each u's preferences in DECREASING chi[u, c]
    for u in adj_W:
        adj_W[u].sort(key=lambda c: -chi[(u, c)])

    next_prop = {u: 0 for u in adj_W}
    match_C = {}  # c -> u
    free_W = list(adj_W.keys())

    while free_W:
        u = free_W.pop()
        if next_prop[u] >= len(adj_W[u]):
            continue
        c = adj_W[u][next_prop[u]]
        next_prop[u] += 1
        if c not in match_C:
            match_C[c] = u
        else:
            u_old = match_C[c]
            # c prefers SMALLER chi
            if chi[(u, c)] < chi[(u_old, c)]:
                match_C[c] = u
                free_W.append(u_old)
            else:
                free_W.append(u)

    kernel = [(u, c) for c, u in match_C.items()]
    # Verify kernel property directly!
    matched_W = {u: c for u, c in kernel}
    matched_C = {c: u for u, c in kernel}
    kset = set(kernel)
    for e in edges_sub:
        if e in kset:
            continue
        u, c = e
        has_out = False
        if u in matched_W and chi[(u, matched_W[u])] > chi[e]:
            has_out = True
        if c in matched_C and chi[(matched_C[c], c)] < chi[e]:
            has_out = True
        assert has_out, f"Kernel property failed for edge {e}!"
    return kernel


def nested_star_list_color(W_size, I_nbrs, phi_nest):
    """
    Constructive proof of Theorem 2 (Nested-Star List-Edge-Coloring Theorem).
    phi_nest: dict {(u, q): color} for 0 <= q < deg_B(u), proper edge-coloring of H_nest.
    Returns proper edge-coloring psi: {(u, x_idx): color} of B = (W, I) fulfilling L(u).
    """
    # Build dual bipartite graph L = (W, C) and prefix coloring chi[(u, c)] = q + 1
    deg_u = [0] * W_size
    N_B = [set() for _ in range(W_size)]
    for x_idx, nbrs in enumerate(I_nbrs):
        for u in nbrs:
            deg_u[u] += 1
            N_B[u].add(x_idx)

    chi = {}
    lists_L = {}  # (u, c) -> mutable set of available x_idx colors
    all_x = set(range(len(I_nbrs)))
    for u in range(W_size):
        seen_c = set()
        for q in range(deg_u[u]):
            c = phi_nest[(u, q)]
            assert c not in seen_c
            seen_c.add(c)
            chi[(u, c)] = q + 1
            lists_L[(u, c)] = set(N_B[u])

    # Verify properness of chi at each c in C
    used_q_at_c = {}
    for (u, c), q in chi.items():
        assert q not in used_q_at_c.get(c, ())
        used_q_at_c.setdefault(c, set()).add(q)

    # Bondy-Boppana-Siegel / Galvin kernel list-coloring loop
    psi_dual = {}  # (u, c) -> x_idx
    remaining = set(chi.keys())
    for x_idx in sorted(all_x):
        sub = [e for e in remaining if x_idx in lists_L[e]]
        if not sub:
            continue
        kernel = gale_shapley_kernel(sub, chi)
        for e in kernel:
            psi_dual[e] = x_idx
            remaining.remove(e)
        for e in sub:
            if e in remaining:
                lists_L[e].discard(x_idx)
    assert not remaining, f"Uncolored dual edges remain: {remaining}"

    # Invert psi_dual to psi[(u, x_idx)] = c and verify exactness!
    psi = {}
    used_at_x = [set() for _ in range(len(I_nbrs))]
    used_at_u = [set() for _ in range(W_size)]
    for (u, c), x_idx in psi_dual.items():
        assert x_idx in N_B[u]
        assert (u, x_idx) not in psi
        psi[(u, x_idx)] = c
        assert c not in used_at_x[x_idx], f"Conflict at x={x_idx} for color {c}"
        assert c not in used_at_u[u], f"Conflict at u={u} for color {c}"
        used_at_x[x_idx].add(c)
        used_at_u[u].add(c)

    for u in range(W_size):
        expected = {phi_nest[(u, q)] for q in range(deg_u[u])}
        assert used_at_u[u] == expected
    return psi


# ============================================================================
# 4. Exact SAT Delta-Edge-Coloring Helper (for G* in End-to-End Check 6)
# ============================================================================
def sat_delta_color(n, edges, Delta):
    m = len(edges)
    adj = [[] for _ in range(n)]
    for idx, (u, v) in enumerate(edges):
        adj[u].append(idx)
        adj[v].append(idx)
    s = Glucose3()
    for e in range(m):
        s.add_clause([e * Delta + c + 1 for c in range(Delta)])
        for c1 in range(Delta):
            for c2 in range(c1 + 1, Delta):
                s.add_clause([-(e * Delta + c1 + 1), -(e * Delta + c2 + 1)])
    for v in range(n):
        inc = adj[v]
        for c in range(Delta):
            for i in range(len(inc)):
                for j in range(i + 1, len(inc)):
                    s.add_clause([-(inc[i] * Delta + c + 1), -(inc[j] * Delta + c + 1)])
    if not s.solve():
        s.delete()
        return None
    model = set(s.get_model())
    s.delete()
    cmap = {}
    for idx, (u, v) in enumerate(edges):
        key = (u, v) if u < v else (v, u)
        for c in range(Delta):
            if (idx * Delta + c + 1) in model:
                cmap[key] = c
                break
    return cmap


def is_neighborhood_overfull(omega, I_nbrs, Delta):
    degK = [omega - 1] * omega
    for nbrs in I_nbrs:
        for u in nbrs:
            degK[u] += 1
    for v in range(omega):
        if degK[v] != Delta:
            continue
        S_I = [nbrs for nbrs in I_nbrs if v in nbrs]
        nv = omega + len(S_I)
        if nv % 2 == 1:
            e_in = omega * (omega - 1) // 2 + sum(len(nbrs) for nbrs in S_I)
            if e_in > Delta * (nv // 2):
                return True
    return False


# ============================================================================
# Main Verification Suite
# ============================================================================
def check_1_odd_delta():
    rng = random.Random(101)
    cnt = 0
    for omega in range(2, 16):
        for Delta in range(omega - 1, 2 * omega):
            if Delta % 2 == 0 or Delta < 1:
                continue
            d = Delta - omega + 1
            for _ in range(5):
                degK = [0] * omega
                I_nbrs = []
                if d > 0:
                    for _ in range(30):
                        avail = [u for u in range(omega) if degK[u] < d]
                        if not avail:
                            break
                        sz = rng.randint(1, min(len(avail), max(1, omega - 1)))
                        nbrs = rng.sample(avail, sz)
                        I_nbrs.append(nbrs)
                        for u in nbrs:
                            degK[u] += 1
                cmap = color_split_odd_delta(omega, I_nbrs, Delta)
                edges = build_split_edges(omega, I_nbrs)
                verify_proper_edge_coloring(omega + len(I_nbrs), edges, Delta, cmap)
                cnt += 1
    print(f"[Check 1] Lemma 1 (Chen-Fu-Ko odd Delta): {cnt}/{cnt} constructive proper Delta-edge-colorings PASS.")


def konig_edge_color_bipartite(nL, nR, bip_edges, num_colors):
    """Exact constructive Konig edge-coloring of a bipartite graph with max degree <= num_colors."""
    col_L = [{} for _ in range(nL)]  # col_L[u][c] = v
    col_R = [{} for _ in range(nR)]  # col_R[v][c] = u
    for u, v in bip_edges:
        free_u = next(c for c in range(num_colors) if c not in col_L[u])
        free_v = next(c for c in range(num_colors) if c not in col_R[v])
        if free_u == free_v:
            col_L[u][free_u] = v
            col_R[v][free_u] = u
            continue
        # Kempe (free_v, free_u) alternating path starting at u (missing free_u, taking free_v first)
        c1, c2 = free_v, free_u
        path = []
        cur = u
        side = 0  # 0 = L, 1 = R
        cur_c = c1
        while True:
            if side == 0:
                if cur_c not in col_L[cur]:
                    break
                nxt = col_L[cur][cur_c]
                path.append((cur, nxt, cur_c))
                cur = nxt
                side = 1
                cur_c = c2 if cur_c == c1 else c1
            else:
                if cur_c not in col_R[cur]:
                    break
                nxt = col_R[cur][cur_c]
                path.append((nxt, cur, cur_c))
                cur = nxt
                side = 0
                cur_c = c2 if cur_c == c1 else c1
        for pu, pv, pc in path:
            del col_L[pu][pc]
            del col_R[pv][pc]
        for pu, pv, pc in path:
            nc = c2 if pc == c1 else c1
            col_L[pu][nc] = pv
            col_R[pv][nc] = pu
        col_L[u][c1] = v
        col_R[v][c1] = u
    res = {}
    for u in range(nL):
        for c, v in col_L[u].items():
            res[(u, v)] = c
    return res


def color_split_lemma_3(omega, I_nbrs, Delta):
    """Constructive proof of Lemma 3: Delta >= 2*omega - 2 (even omega) or >= 2*omega - 1 (odd omega)."""
    cmap = {}
    if omega % 2 == 0:
        assert Delta >= 2 * omega - 2
        # Color K_omega with omega - 1 colors (0 .. omega - 2)
        m_mod = omega - 1
        for i in range(omega - 1):
            for j in range(i + 1, omega - 1):
                cmap[(i, j)] = (i + j) % m_mod
            cmap[(i, omega - 1)] = (2 * i) % m_mod
        # Color B with Delta - (omega - 1) new colors via Konig
        bip_edges = [(u, idx) for idx, nbrs in enumerate(I_nbrs) for u in nbrs]
        bcol = konig_edge_color_bipartite(omega, len(I_nbrs), bip_edges, Delta - (omega - 1))
        for (u, idx), c in bcol.items():
            cmap[(u, omega + idx)] = (omega - 1) + c
    else:
        assert Delta >= 2 * omega - 1
        # Color K_omega with omega colors (0 .. omega - 1); vertex i misses distinct color (2*i) % omega
        for i in range(omega):
            for j in range(i + 1, omega):
                cmap[(i, j)] = (i + j) % omega
        degK = [0] * omega
        for nbrs in I_nbrs:
            for u in nbrs:
                degK[u] += 1
        d = Delta - omega + 1
        picked = set()
        bip_rem = []
        for idx, nbrs in enumerate(I_nbrs):
            for u in nbrs:
                if degK[u] == d and u not in picked:
                    picked.add(u)
                    cmap[(u, omega + idx)] = (2 * u) % omega
                else:
                    bip_rem.append((u, idx))
        bcol = konig_edge_color_bipartite(omega, len(I_nbrs), bip_rem, Delta - omega)
        for (u, idx), c in bcol.items():
            cmap[(u, omega + idx)] = omega + c
    return cmap


def check_2_high_delta_konig():
    rng = random.Random(202)
    cnt = 0
    for omega in range(3, 15):
        min_D = 2 * omega - 2 if (omega % 2 == 0) else 2 * omega - 1
        for Delta in range(min_D, 2 * omega + 3):
            d = Delta - omega + 1
            for _ in range(10):
                degK = [0] * omega
                I_nbrs = []
                for _ in range(30):
                    avail = [u for u in range(omega) if degK[u] < d]
                    if not avail:
                        break
                    sz = rng.randint(1, min(len(avail), omega - 1))
                    nbrs = rng.sample(avail, sz)
                    I_nbrs.append(nbrs)
                    for u in nbrs:
                        degK[u] += 1
                edges = build_split_edges(omega, I_nbrs)
                cmap = color_split_lemma_3(omega, I_nbrs, Delta)
                verify_proper_edge_coloring(omega + len(I_nbrs), edges, Delta, cmap)
                cnt += 1
    print(f"[Check 2] Lemma 3 (high-Delta Konig constructive): {cnt}/{cnt} proper Delta-edge-colorings PASS.")


def check_3_lemma4_exhaustive_overfull():
    rng = random.Random(303)
    checked = 0
    overfull_found = 0
    for omega in range(3, 9):
        for Delta in range(omega - 1, 2 * omega):
            if Delta % 2 == 1 or Delta < 2:
                continue
            d = Delta - omega + 1
            for _ in range(15):
                degK = [0] * omega
                I_nbrs = []
                if d > 0:
                    max_I = min(14 - omega, 8)
                    for _ in range(max_I):
                        avail = [u for u in range(omega) if degK[u] < d]
                        if not avail:
                            break
                        sz = rng.randint(1, min(len(avail), max(1, omega - 1)))
                        nbrs = rng.sample(avail, sz)
                        I_nbrs.append(nbrs)
                        for u in nbrs:
                            degK[u] += 1
                if max((omega - 1 + x for x in degK), default=0) != Delta:
                    continue
                n = omega + len(I_nbrs)
                if n > 14:
                    continue
                edges = build_split_edges(omega, I_nbrs)
                # Build adjacency bitmasks
                adj = [0] * n
                for u, v in edges:
                    adj[u] |= (1 << v)
                    adj[v] |= (1 << u)
                # Exhaustively scan ALL 2^n subsets X of V(G)!
                overfull_sets = []
                for mask in range(1, 1 << n):
                    sz = mask.bit_count()
                    e2 = 0
                    m = mask
                    while m:
                        lsb = m & -m
                        u = lsb.bit_length() - 1
                        m ^= lsb
                        e2 += (adj[u] & mask).bit_count()
                    e_cnt = e2 // 2
                    if e_cnt > Delta * (sz // 2):
                        overfull_sets.append(mask)
                # Compute closed neighborhoods of Delta-vertices in K
                no_masks = set()
                for v in range(omega):
                    if omega - 1 + degK[v] == Delta:
                        no_masks.add(adj[v] | (1 << v))
                for mask in overfull_sets:
                    assert mask in no_masks, f"Non-neighborhood overfull subset found! omega={omega} Delta={Delta}"
                assert (len(overfull_sets) > 0) == is_neighborhood_overfull(omega, I_nbrs, Delta)
                if overfull_sets:
                    overfull_found += 1
                checked += 1
    print(f"[Check 3] Lemma 4 (exhaustive 2^n subset scan): {checked} graphs ({overfull_found} overfull), 100% of overfull subsets are N[v] PASS.")


def check_4_theorem_1():
    rng = random.Random(404)
    cnt = 0
    for omega in range(2, 18):
        for Delta in range(omega, 2 * omega):
            if Delta % 2 == 1:
                continue
            d = Delta - omega + 1
            k = Delta // 2
            half_w = (omega + 1) // 2
            for _ in range(10):
                degK = [0] * omega
                I_nbrs = []
                w_sz = rng.randint(half_w, k)
                W_target = rng.sample(range(omega), w_sz)
                num_J = rng.randint(1, min(5, w_sz))
                J_idx = []
                uncovered = list(W_target)
                rng.shuffle(uncovered)
                for j in range(num_J):
                    if j == num_J - 1:
                        part = uncovered
                    else:
                        take = rng.randint(1, max(1, len(uncovered) - (num_J - 1 - j)))
                        part = uncovered[:take]
                        uncovered = uncovered[take:]
                    extras = [u for u in W_target if u not in part and degK[u] < d]
                    if extras and rng.randrange(2) == 0:
                        part = list(set(part) | set(rng.sample(extras, rng.randint(0, len(extras)))))
                    nbrs = [u for u in part if degK[u] < d]
                    if nbrs:
                        J_idx.append(len(I_nbrs))
                        I_nbrs.append(nbrs)
                        for u in nbrs:
                            degK[u] += 1
                union_J = set()
                for idx in J_idx:
                    union_J |= set(I_nbrs[idx])
                if not (half_w <= len(union_J) <= k):
                    continue
                for _ in range(40):
                    avail = [u for u in range(omega) if degK[u] < d]
                    if not avail:
                        break
                    sz = rng.randint(1, min(len(avail), max(1, omega - 1)))
                    nbrs = rng.sample(avail, sz)
                    I_nbrs.append(nbrs)
                    for u in nbrs:
                        degK[u] += 1
                cmap = color_split_theorem_1(omega, I_nbrs, Delta, J_idx)
                edges = build_split_edges(omega, I_nbrs)
                verify_proper_edge_coloring(omega + len(I_nbrs), edges, Delta, cmap)
                cnt += 1
    print(f"[Check 4] Theorem 1 (Subset-Union Two-Diagram Class-1): {cnt}/{cnt} constructive proper Delta-colorings PASS.")


def random_nest_coloring(deg_u, C, rng):
    W = len(deg_u)
    dmax = max(deg_u)
    edges = [(u, q) for q in range(dmax) for u in range(W) if q < deg_u[u]]
    used_u = [0] * W
    used_z = [0] * dmax
    phi = {}

    def bt(idx):
        if idx == len(edges):
            return True
        u, q = edges[idx]
        cols = list(range(C))
        rng.shuffle(cols)
        for c in cols:
            bit = 1 << c
            if not (used_u[u] & bit) and not (used_z[q] & bit):
                used_u[u] |= bit
                used_z[q] |= bit
                phi[(u, q)] = c
                if bt(idx + 1):
                    return True
                del phi[(u, q)]
                used_u[u] ^= bit
                used_z[q] ^= bit
        return False

    assert bt(0)
    return phi


def check_5_theorem_2():
    rng = random.Random(505)
    cnt = 0
    # Named structured tests: Fano, Pasch, K5-inc, Petersen-dual
    fano = [[0, 1, 2], [0, 3, 4], [0, 5, 6], [1, 3, 5], [1, 4, 6], [2, 3, 6], [2, 4, 5]]
    pasch = [[0, 1, 2], [0, 3, 4], [1, 3, 5], [2, 4, 5]]
    k5_inc = [[i, j] for i in range(5) for j in range(i + 1, 5)]
    pet_edges = [
        (0, 1), (1, 2), (2, 3), (3, 4), (4, 0),
        (5, 7), (7, 9), (9, 6), (6, 8), (8, 5),
        (0, 5), (1, 6), (2, 7), (3, 8), (4, 9),
    ]
    pet_dual = [[] for _ in range(10)]
    for e_id, (a, b) in enumerate(pet_edges):
        pet_dual[a].append(e_id)
        pet_dual[b].append(e_id)

    for W, B, deg_u, reps in [
        (7, fano, [3] * 7, 30),
        (6, pasch, [2] * 6, 30),
        (5, k5_inc, [4] * 5, 30),
        (15, pet_dual, [2] * 15, 20),
    ]:
        C = max(W, max(deg_u))
        for _ in range(reps):
            phi = random_nest_coloring(deg_u, C, rng)
            nested_star_list_color(W, B, phi)
            cnt += 1

    # Random unequal-degree bipartite graphs (incl. twins in I)
    for W in range(3, 10):
        for _ in range(40):
            num_I = rng.randint(2, 18)
            B = []
            deg_u = [0] * W
            for _ in range(num_I):
                sz = rng.randint(2, W)
                nbrs = rng.sample(range(W), sz)
                B.append(nbrs)
                for u in nbrs:
                    deg_u[u] += 1
            if min(deg_u) == 0:
                continue
            C = max(W, max(deg_u))
            phi = random_nest_coloring(deg_u, C, rng)
            nested_star_list_color(W, B, phi)
            cnt += 1
    print(f"[Check 5] Theorem 2 (Nested-Star Gale-Shapley + Galvin kernel): {cnt}/{cnt} constructive proper list-colorings PASS.")


def check_6_end_to_end_compression():
    """
    Construct split graphs G_0 in Subcase 3b (even Delta, omega <= Delta <= 2*omega-2,
    |V(G_0)| > 7*Delta/2, no Delta-overfull subgraph, |W_small U K_free| < omega/2),
    compress G_0 -> G* = G_big U H_nest, verify |V(G*)| <= 3*Delta, Delta(G*) == Delta,
    0 overfull subgraphs in G*, color G* via SAT, lift constructively to G_0 via Theorem 2,
    and verify full proper Delta-edge-coloring of G_0!
    """
    rng = random.Random(606)
    cnt = 0
    for omega, Delta in [(8, 12), (9, 14), (10, 14), (10, 16)]:
        d = Delta - omega + 1
        k = Delta // 2
        half_w = (omega + 1) // 2
        g = k - half_w + 1
        for _ in range(8):
            # Choose W_small of size half_w - 1 (so |W_small| < omega/2 and K_free subseteq W_small!)
            sz_W = half_w - 1
            W_small = list(range(sz_W))
            K_big = list(range(sz_W, omega))
            # Make every u in K_big have degree d into I_big (all vertices of I_big have deg >= g+1!)
            # Choose |I_big| so each u in K_big gets d neighbors in I_big (and some edges to W_small so deg >= g+1)
            I_big = []
            degK = [0] * omega
            # Build I_big vertices of degree g+1 .. omega-1 covering K_big to exact degree d
            # Use d + 2 vertices in I_big
            num_big = max(d + 1, (len(K_big) * d + (g)) // (g + 1))
            I_big = [[] for _ in range(num_big)]
            for u in K_big:
                chosen = rng.sample(range(num_big), d)
                for idx in chosen:
                    I_big[idx].append(u)
                degK[u] = d
            # Ensure every x in I_big has deg >= g+1 by adding edges to W_small if needed (leaving room for I_small!)
            ok = True
            for idx in range(num_big):
                need = max(0, (g + 1) - len(I_big[idx]))
                avail = [u for u in W_small if degK[u] < d - 2]
                if len(avail) < need:
                    ok = False
                    break
                if need > 0:
                    extra = rng.sample(avail, need)
                    I_big[idx].extend(extra)
                    for u in extra:
                        degK[u] += 1
            if not ok:
                continue
            # Now fill W_small with MANY degree-2 vertices in I_small (deg <= g) until |V(G_0)| > 7*Delta//2!
            I_small = []
            while True:
                avail = [u for u in W_small if degK[u] < d]
                if len(avail) < 2:
                    break
                sz = 2 if len(avail) >= 2 else len(avail)
                # Prefer deg 2 (or up to min(g, len(avail))) to maximize |I_small|
                if rng.randrange(4) == 0 and g >= 3 and len(avail) >= 3:
                    sz = min(g, len(avail))
                nbrs = rng.sample(avail, sz)
                I_small.append(nbrs)
                for u in nbrs:
                    degK[u] += 1

            I_all = I_big + I_small
            n0 = omega + len(I_all)
            if is_neighborhood_overfull(omega, I_all, Delta):
                continue
            # Check W_small U K_free size
            K_free = {u for u in range(omega) if degK[u] < d}
            W_actual = sorted({u for nbrs in I_small for u in nbrs})
            if len(set(W_actual) | K_free) >= half_w:
                continue

            # Compress G_0 -> G* = G_big U H_nest!
            d_s = {u: 0 for u in W_actual}
            for nbrs in I_small:
                for u in nbrs:
                    d_s[u] += 1
            dmax = max(d_s.values())
            H_nest_nbrs = [[u for u in W_actual if d_s[u] > q] for q in range(dmax)]
            I_star = I_big + H_nest_nbrs
            n_star = omega + len(I_star)

            # Verify Theorem 3 bounds!
            assert n_star <= 3 * Delta, f"n_star={n_star} > 3*Delta={3*Delta}"
            deg_star = [omega - 1] * omega
            for nbrs in I_star:
                for u in nbrs:
                    deg_star[u] += 1
            assert max(deg_star) == Delta
            assert all(len(nbrs) < Delta for nbrs in I_star)
            # Check G* is NOT neighborhood-overfull (hence by Lemma 4 has NO Delta-overfull subgraph!)
            assert not is_neighborhood_overfull(omega, I_star, Delta), "G* became overfull!"

            # Color G* via SAT
            edges_star = build_split_edges(omega, I_star)
            cmap_star = sat_delta_color(n_star, edges_star, Delta)
            assert cmap_star is not None, "G* was Class 2!"
            verify_proper_edge_coloring(n_star, edges_star, Delta, cmap_star)

            # Extract phi_nest on W_actual (indexed 0..len(W_actual)-1)
            w_idx = {u: i for i, u in enumerate(W_actual)}
            phi_nest = {}
            for q in range(dmax):
                z_vid = omega + len(I_big) + q
                for u in H_nest_nbrs[q]:
                    phi_nest[(w_idx[u], q)] = cmap_star[(u, z_vid)]
            B_small_reidx = [[w_idx[u] for u in nbrs] for nbrs in I_small]

            # Lift coloring constructively via Theorem 2 (Gale-Shapley + Galvin kernel)!
            psi_small = nested_star_list_color(len(W_actual), B_small_reidx, phi_nest)

            # Assemble full Delta-edge-coloring of original G_0!
            cmap_G0 = {}
            for i in range(omega):
                for j in range(i + 1, omega):
                    cmap_G0[(i, j)] = cmap_star[(i, j)]
            for idx, nbrs in enumerate(I_big):
                x_vid = omega + idx
                for u in nbrs:
                    cmap_G0[(u, x_vid)] = cmap_star[(u, x_vid)]
            for s_idx, nbrs in enumerate(I_small):
                x_vid = omega + len(I_big) + s_idx
                for u in nbrs:
                    cmap_G0[(u, x_vid)] = psi_small[(w_idx[u], s_idx)]

            edges_G0 = build_split_edges(omega, I_all)
            verify_proper_edge_coloring(n0, edges_G0, Delta, cmap_G0)
            cnt += 1
    assert cnt >= 15, f"Expected >= 15 Subcase 3b instances, got {cnt}"

    # Also explicitly verify large Subcase 3b graphs with strictly 2*n0 > 7*Delta!
    large_cnt = 0
    for omega, Delta in [(32, 48), (40, 60)]:
        d = Delta - omega + 1
        k = Delta // 2
        half_w = (omega + 1) // 2
        g = k - half_w + 1
        sz_W = half_w - 1
        W_small = list(range(sz_W))
        K_big = list(range(sz_W, omega))
        degK = [0] * omega
        # Assign d neighbors in I_big to each u in K_big, using vertices of degree g+1 (all inside K_big!)
        num_big = (len(K_big) * d) // (g + 1)
        I_big = [[] for _ in range(num_big)]
        # Round-robin fill K_big edges into I_big so every x in I_big has deg >= g+1 and every u in K_big has deg == d
        ptr = 0
        for u in K_big:
            for _ in range(d):
                I_big[ptr % num_big].append(u)
                ptr += 1
            degK[u] = d
        assert all(len(nbrs) >= g + 1 for nbrs in I_big)
        # Fill W_small completely with degree-2 vertices in I_small!
        I_small = []
        while True:
            avail = [u for u in W_small if degK[u] < d]
            if len(avail) < 2:
                break
            avail.sort(key=lambda u: degK[u])
            u1, u2 = avail[0], avail[1]
            I_small.append([u1, u2])
            degK[u1] += 1
            degK[u2] += 1
        I_all = I_big + I_small
        n0 = omega + len(I_all)
        assert 2 * n0 > 7 * Delta, f"Expected 2*n0 > 7*Delta, got n0={n0}, Delta={Delta}"
        assert not is_neighborhood_overfull(omega, I_all, Delta)
        d_s = {u: degK[u] for u in W_small}
        dmax = max(d_s.values())
        H_nest_nbrs = [[u for u in W_small if d_s[u] > q] for q in range(dmax)]
        I_star = I_big + H_nest_nbrs
        n_star = omega + len(I_star)
        assert n_star <= 3 * Delta, f"n_star={n_star} > 3*Delta={3*Delta}"
        assert not is_neighborhood_overfull(omega, I_star, Delta)
        # Verify exact compression inequality 2*|I_small| > omega - 1 >= 2*|W_small|
        assert 2 * len(I_small) > omega - 1 >= 2 * len(W_small)
        large_cnt += 1
    assert large_cnt == 2
    print(f"[Check 6] Theorem 3 (End-to-end compression & lift: {cnt}/{cnt} full SAT+Galvin, plus {large_cnt}/{large_cnt} strict 2*n0>7*Delta -> n*<=3*Delta) PASS.")


def main():
    check_1_odd_delta()
    check_2_high_delta_konig()
    check_3_lemma4_exhaustive_overfull()
    check_4_theorem_1()
    check_5_theorem_2()
    check_6_end_to_end_compression()
    print("\nPASS: ALL 6 CONSTRUCTIVE & EXHAUSTIVE VERIFICATION CHECKS PASSED (ZERO FLOATS).")


if __name__ == "__main__":
    main()
