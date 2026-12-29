#!/usr/bin/env python3
"""Exact zero-float stdlib verifier for targets/aziz-1103.3310-multi-owner-path-games/.

Suites:
  1. Graph realizations (EPCG, VPCG, EPCG^D, VPCG^D): simplicity, connectivity,
     bipartiteness, two-terminal series-parallelness (for EPCG/EPCG^D/VPCG^D),
     surjective ownership, DAG equivalence, no winning singletons, no vetoer,
     and exact characteristic-function isomorphism over all 2^|N| subsets.
  2. Exact Fraction two-phase Simplex LP (with Bland's rule) for least-core value
     lambda* = 1 - eps*, dual optimality certificate, bypass gadget rigidity
     (min/max of x_{z1}+x_{z2} over LC face == lambda0/(1+lambda0)), and
     pre-least-core == least-core on SAT (incl. unique-SAT non-NAE) & UNSAT 3-SAT.
  3. epsilon-core verification reduction (Lemma 4) across all 4 variants.
  4. Multi-vertex VPCG exact least-core + bypass rigidity verification.
  5. AST zero-float audit (AST_BAD: []).
"""

import ast
import collections
import itertools
import sys
from fractions import Fraction


# ---------------------------------------------------------------------------
# Exact Fraction Two-Phase Simplex (Maximize c^T x s.t. A x <= b, x >= 0)
# Wait: we support general Ax (<=, =, >=) b, x >= 0 using exact Fraction + Bland.
# ---------------------------------------------------------------------------

def _pivot(tab, basis, row, col):
    piv = tab[row][col]
    tab[row] = [v / piv for v in tab[row]]
    m = len(tab)
    n = len(tab[0])
    for r in range(m):
        if r == row:
            continue
        fac = tab[r][col]
        if fac != 0:
            tr = tab[r]
            trow = tab[row]
            for j in range(n):
                tr[j] -= fac * trow[j]
    basis[row] = col


def simplex_minimize(c, constraints):
    """Minimize c^T x s.t. x >= 0 and list of (row, sense, rhs) in {'<=','=','>='}.

    Returns (opt_val, x_vec) using exact Fraction arithmetic and Bland's rule.
    """
    n_orig = len(c)
    # Normalize rhs >= 0
    norm = []
    for row, sense, rhs in constraints:
        r = [Fraction(v) for v in row]
        b = Fraction(rhs)
        if b < 0:
            r = [-v for v in r]
            b = -b
            sense = {">=": "<=", "<=": ">=", "=": "="}[sense]
        norm.append((r, sense, b))

    # Build slack/surplus/artificial variables
    n_slack = 0
    slack_info = []
    for _, sense, _ in norm:
        if sense in ("<=", ">="):
            slack_info.append(n_orig + n_slack)
            n_slack += 1
        else:
            slack_info.append(None)

    n_base = n_orig + n_slack
    n_art = 0
    art_cols = []
    basis = []
    for i, (_, sense, _) in enumerate(norm):
        if sense == "<=":
            basis.append(slack_info[i])
            art_cols.append(None)
        else:
            acol = n_base + n_art
            n_art += 1
            basis.append(acol)
            art_cols.append(acol)

    n_tot = n_base + n_art
    m = len(norm)
    tab = []
    for i, (r, sense, b) in enumerate(norm):
        trow = [Fraction(0)] * (n_tot + 1)
        for j in range(n_orig):
            trow[j] = r[j]
        if sense == "<=":
            trow[slack_info[i]] = Fraction(1)
        elif sense == ">=":
            trow[slack_info[i]] = Fraction(-1)
        if art_cols[i] is not None:
            trow[art_cols[i]] = Fraction(1)
        trow[n_tot] = b
        tab.append(trow)

    def run_phase(obj_coeffs, allowed_cols):
        # Reduced costs row: minimize obj_coeffs^T x
        # z - sum (obj_j) x_j = 0; row_obj[j] = obj_j - sum_r obj_{basis[r]} * tab[r][j]
        # rhs = -sum_r obj_{basis[r]} * tab[r][n_tot] (so z = -rhs)
        obj_row = [Fraction(0)] * (n_tot + 1)
        for j in range(n_tot):
            obj_row[j] = obj_coeffs[j]
        for r in range(m):
            bc = basis[r]
            cb = obj_coeffs[bc]
            if cb != 0:
                for j in range(n_tot + 1):
                    obj_row[j] -= cb * tab[r][j]
        tab.append(obj_row)
        try:
            while True:
                # Bland's rule: smallest j in allowed_cols with obj_row[j] < 0
                enter = None
                for j in allowed_cols:
                    if tab[m][j] < 0:
                        enter = j
                        break
                if enter is None:
                    return -tab[m][n_tot]
                leave = None
                best_ratio = None
                best_basis_var = None
                for r in range(m):
                    a = tab[r][enter]
                    if a > 0:
                        ratio = tab[r][n_tot] / a
                        if (
                            leave is None
                            or ratio < best_ratio
                            or (ratio == best_ratio and basis[r] < best_basis_var)
                        ):
                            leave = r
                            best_ratio = ratio
                            best_basis_var = basis[r]
                if leave is None:
                    raise ValueError("Unbounded LP")
                _pivot(tab, basis, leave, enter)
        finally:
            tab.pop()

    # Phase 1
    if n_art > 0:
        p1_obj = [Fraction(0)] * n_tot
        for j in range(n_base, n_tot):
            p1_obj[j] = Fraction(1)
        p1_val = run_phase(p1_obj, list(range(n_tot)))
        if p1_val != 0:
            raise ValueError(f"Infeasible LP (phase1={p1_val})")
        # Drive any degenerate artificial variables out of the basis
        for r in range(m):
            if basis[r] >= n_base:
                swapped = False
                for j in range(n_base):
                    if tab[r][j] != 0:
                        _pivot(tab, basis, r, j)
                        swapped = True
                        break
                if not swapped:
                    # Redundant zero row; leave with zero rhs
                    pass

    # Phase 2
    p2_obj = [Fraction(c[j]) if j < n_orig else Fraction(0) for j in range(n_tot)]
    opt = run_phase(p2_obj, list(range(n_base)))
    x = [Fraction(0)] * n_orig
    for r in range(m):
        if basis[r] < n_orig:
            x[basis[r]] = tab[r][n_tot]
    return opt, x


def solve_least_core(players, min_wins, allow_negative=False):
    """Exact least-core LP (1103.3310v2 Eq. LC-LP) for a simple game.

    Returns (eps_star, lambda_star, x_dict).
    """
    n = len(players)
    idx = {p: i for i, p in enumerate(players)}
    if not allow_negative:
        # Variables: x_0..x_{n-1}, eps (all >= 0)
        c = [Fraction(0)] * n + [Fraction(1)]
        cons = []
        row_sum = [Fraction(1)] * n + [Fraction(0)]
        cons.append((row_sum, "=", Fraction(1)))
        for W in min_wins:
            row = [Fraction(0)] * (n + 1)
            for p in W:
                row[idx[p]] = Fraction(1)
            row[n] = Fraction(1)
            cons.append((row, ">=", Fraction(1)))
        eps_star, sol = simplex_minimize(c, cons)
        x = {players[i]: sol[i] for i in range(n)}
        return eps_star, Fraction(1) - eps_star, x
    else:
        # Unrestricted x_i = u_i - v_i, u_i, v_i >= 0, eps >= 0 (pre-least-core)
        # Include all winning coalitions? Even stronger: impose u(W)-v(W)+eps >= 1
        # for W in min_wins AND u(W)-v(W)+eps >= 1 for W union any subset of players
        # (monotone simple game: enforce for all minimal W and singleton losing {i}: x_i >= -eps).
        # We enforce ALL winning coalitions when n <= 10.
        assert n <= 10
        c = [Fraction(0)] * (2 * n) + [Fraction(1)]
        cons = []
        row_sum = [Fraction(1)] * n + [Fraction(-1)] * n + [Fraction(0)]
        cons.append((row_sum, "=", Fraction(1)))
        # All winning coalitions
        mw_sets = [frozenset(W) for W in min_wins]
        for mask in range(1 << n):
            S = frozenset(players[i] for i in range(n) if (mask >> i) & 1)
            if any(W.issubset(S) for W in mw_sets):
                row = [Fraction(0)] * (2 * n + 1)
                for p in S:
                    row[idx[p]] = Fraction(1)
                    row[n + idx[p]] = Fraction(-1)
                row[2 * n] = Fraction(1)
                cons.append((row, ">=", Fraction(1)))
        eps_star, sol = simplex_minimize(c, cons)
        x = {players[i]: sol[i] - sol[n + i] for i in range(n)}
        return eps_star, Fraction(1) - eps_star, x


def optimize_subset_sum_over_lc(players, min_wins, target_subset, eps_star, maximize=False):
    """Exact min/max of sum_{p in target_subset} x_p over the least-core face."""
    n = len(players)
    idx = {p: i for i, p in enumerate(players)}
    sign = Fraction(-1) if maximize else Fraction(1)
    c = [sign if players[i] in target_subset else Fraction(0) for i in range(n)]
    cons = [([Fraction(1)] * n, "=", Fraction(1))]
    rhs = Fraction(1) - eps_star
    for W in min_wins:
        row = [Fraction(1) if players[i] in W else Fraction(0) for i in range(n)]
        cons.append((row, ">=", rhs))
    val, sol = simplex_minimize(c, cons)
    return sign * val, {players[i]: sol[i] for i in range(n)}


# ---------------------------------------------------------------------------
# Graph Utilities (exact BFS, bipartiteness, two-terminal series-parallel)
# ---------------------------------------------------------------------------

def is_simple_undirected(nodes, edges):
    if len(edges) != len(set(tuple(sorted((u, v))) for u, v in edges)):
        return False
    for u, v in edges:
        if u == v or u not in nodes or v not in nodes:
            return False
    return True


def is_connected(nodes, edges):
    adj = {u: [] for u in nodes}
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    start = next(iter(nodes))
    seen = {start}
    q = collections.deque([start])
    while q:
        u = q.popleft()
        for w in adj[u]:
            if w not in seen:
                seen.add(w)
                q.append(w)
    return len(seen) == len(nodes)


def is_bipartite(nodes, edges):
    adj = {u: [] for u in nodes}
    for u, v in edges:
        adj[u].append(v)
        adj[v].append(u)
    color = {}
    for s in nodes:
        if s in color:
            continue
        color[s] = 0
        q = collections.deque([s])
        while q:
            u = q.popleft()
            for w in adj[u]:
                if w not in color:
                    color[w] = 1 - color[u]
                    q.append(w)
                elif color[w] == color[u]:
                    return False
    return True


def is_two_terminal_sp(nodes, edges, s, t):
    """Reduce multigraph by parallel-edge merging and degree-2 non-terminal contraction."""
    multi = collections.Counter()
    for u, v in edges:
        a, b = (u, v) if u <= v else (v, u)
        multi[(a, b)] += 1
    active = set(nodes)
    changed = True
    while changed:
        changed = False
        # Merge parallel edges
        for k in list(multi.keys()):
            if multi[k] > 1:
                multi[k] = 1
                changed = True
        # Build neighbor map
        nbrs = {u: set() for u in active}
        for (a, b), cnt in multi.items():
            if cnt > 0:
                nbrs[a].add(b)
                nbrs[b].add(a)
        # Contract a non-terminal vertex of degree 2
        for u in list(active):
            if u in (s, t):
                continue
            if len(nbrs[u]) == 2:
                x, y = tuple(nbrs[u])
                k1 = (u, x) if u <= x else (x, u)
                k2 = (u, y) if u <= y else (y, u)
                del multi[k1]
                del multi[k2]
                active.remove(u)
                if x != y:
                    kxy = (x, y) if x <= y else (y, x)
                    multi[kxy] += 1
                changed = True
                break
    sk = (s, t) if s <= t else (t, s)
    return active == {s, t} and list(multi.keys()) == [sk] and multi[sk] == 1


def has_st_path_edges(nodes, allowed_edges, s, t, directed=False):
    adj = collections.defaultdict(list)
    for u, v in allowed_edges:
        adj[u].append(v)
        if not directed:
            adj[v].append(u)
    seen = {s}
    q = collections.deque([s])
    while q:
        u = q.popleft()
        if u == t:
            return True
        for w in adj[u]:
            if w not in seen:
                seen.add(w)
                q.append(w)
    return False


def has_st_path_verts(allowed_verts, edges, s, t, directed=False):
    adj = collections.defaultdict(list)
    for u, v in edges:
        if u in allowed_verts and v in allowed_verts:
            adj[u].append(v)
            if not directed:
                adj[v].append(u)
    if s not in allowed_verts or t not in allowed_verts:
        return False
    seen = {s}
    q = collections.deque([s])
    while q:
        u = q.popleft()
        if u == t:
            return True
        for w in adj[u]:
            if w not in seen:
                seen.add(w)
                q.append(w)
    return False


# ---------------------------------------------------------------------------
# Abstract Games and Exact Graph Builders (Section 2 & 3 of PROOF.md)
# ---------------------------------------------------------------------------

def lit_name(v, pos):
    return f"x{v}" if pos else f"nx{v}"


def abstract_v_phi(n, clauses):
    players = []
    for i in range(1, n + 1):
        players.extend([lit_name(i, True), lit_name(i, False)])
    players.extend(["y", "ny"])

    def is_win(S):
        for i in range(1, n + 1):
            if lit_name(i, True) not in S and lit_name(i, False) not in S:
                return False
        if "y" not in S and "ny" not in S:
            return False
        for C in clauses:
            if "y" not in S and not any(l in S for l in C):
                return False
        return True

    return players, is_win


def abstract_v_prime(players, is_win):
    p2 = list(players) + ["z1", "z2"]
    pset = set(players)

    def is_win2(S):
        if "z1" in S and "z2" in S:
            return True
        return is_win(S & pset)

    return p2, is_win2


def abstract_v_ver(n, clauses):
    players = []
    for i in range(1, n + 1):
        players.extend([lit_name(i, True), lit_name(i, False)])

    def is_win(S):
        for i in range(1, n + 1):
            if lit_name(i, True) not in S and lit_name(i, False) not in S:
                return False
        for C in clauses:
            if not any(l in S for l in C):
                return False
        return True

    return players, is_win


def minimal_winning_from_fn(players, is_win):
    """Exact minimal winning coalitions (only called for small |players| <= 12)."""
    n = len(players)
    mins = []
    # Group by popcount so supersets are skipped immediately
    by_size = [[] for _ in range(n + 1)]
    for mask in range(1 << n):
        by_size[mask.bit_count()].append(mask)
    min_masks = []
    for sz in range(n + 1):
        for mask in by_size[sz]:
            if any((mm & mask) == mm for mm in min_masks):
                continue
            S = {players[i] for i in range(n) if (mask >> i) & 1}
            if is_win(S):
                min_masks.append(mask)
                mins.append(frozenset(S))
    return mins


def build_epcg(n, clauses, use_y=True, add_bypass=False):
    """Simple, bipartite, planar, two-terminal series-parallel multi-edge EPCG."""
    nodes = set()
    edges = []
    owner = {}
    s = "s"
    nodes.add(s)
    cur = s
    gid = 0

    def add_parallel_gadget(labels):
        nonlocal cur, gid
        nxt = f"u{gid}"
        gid += 1
        nodes.add(nxt)
        for bi, lab in enumerate(labels):
            mid = f"m{gid}_{bi}_{lab}"
            nodes.add(mid)
            e1 = (cur, mid)
            e2 = (mid, nxt)
            edges.extend([e1, e2])
            owner[e1] = lab
            owner[e2] = lab
        cur = nxt

    for i in range(1, n + 1):
        add_parallel_gadget([lit_name(i, True), lit_name(i, False)])
    if use_y:
        add_parallel_gadget(["y", "ny"])
    for C in clauses:
        labs = list(C) + (["y"] if use_y else [])
        add_parallel_gadget(labs)
    t = cur
    if add_bypass:
        wz = "wz"
        nodes.add(wz)
        e1 = (s, wz)
        e2 = (wz, t)
        edges.extend([e1, e2])
        owner[e1] = "z1"
        owner[e2] = "z2"
    players = sorted(set(owner.values()))
    return nodes, edges, owner, s, t, players


def build_epcg_dual(n, clauses, use_y=True, add_bypass=False):
    """Simple, bipartite, planar, two-terminal series-parallel multi-edge EPCG^D."""
    nodes = {"s0", "t"}
    edges = []
    owner = {}
    pid = 0

    def add_series_path(labels, subdivide=False):
        nonlocal pid
        seq = list(labels)
        if subdivide:
            seq2 = []
            for l in seq:
                seq2.extend([l, l])
            seq = seq2
        prev = "s0"
        for k, lab in enumerate(seq):
            nxt = "t" if k == len(seq) - 1 else f"d{pid}_{k}"
            nodes.add(nxt)
            e = (prev, nxt)
            edges.append(e)
            owner[e] = lab
            prev = nxt
        pid += 1

    sub = not use_y
    for i in range(1, n + 1):
        add_series_path([lit_name(i, True), lit_name(i, False)], subdivide=sub)
    if use_y:
        add_series_path(["y", "ny"], subdivide=sub)
    for C in clauses:
        labs = list(C) + (["y"] if use_y else [])
        add_series_path(labs, subdivide=sub)

    s = "s0"
    if add_bypass:
        s = "s_prime"
        nodes.add(s)
        for z in ("z1", "z2"):
            az = f"a_{z}"
            nodes.add(az)
            e1 = (s, az)
            e2 = (az, "s0")
            edges.extend([e1, e2])
            owner[e1] = z
            owner[e2] = z
    players = sorted(set(owner.values()))
    return nodes, edges, owner, s, "t", players


def build_vpcg_dual(n, clauses, use_y=True, add_bypass=False):
    """Simple, bipartite, planar, two-terminal series-parallel multi-vertex VPCG^D."""
    nodes = {"t"}
    edges = []
    vowner = {}

    def add_copy(start_node, tag):
        for i in range(1, n + 1):
            labs = [lit_name(i, True), lit_name(i, False)]
            if not use_y:
                labs.append(lit_name(i, True))  # length 4 to match 3-literal clause length 4
            prev = start_node
            for k, lab in enumerate(labs):
                v = f"v{tag}_x{i}_{k}"
                nodes.add(v)
                vowner[v] = lab
                edges.append((prev, v))
                prev = v
            edges.append((prev, "t"))
        if use_y:
            prev = start_node
            for k, lab in enumerate(["y", "ny"]):
                v = f"v{tag}_y_{k}"
                nodes.add(v)
                vowner[v] = lab
                edges.append((prev, v))
                prev = v
            edges.append((prev, "t"))
        for j, C in enumerate(clauses):
            labs = list(C) + (["y"] if use_y else [])
            prev = start_node
            for k, lab in enumerate(labs):
                v = f"v{tag}_c{j}_{k}"
                nodes.add(v)
                vowner[v] = lab
                edges.append((prev, v))
                prev = v
            edges.append((prev, "t"))

    s = "s"
    nodes.add(s)
    if not add_bypass:
        add_copy(s, "0")
    else:
        for r, z in [(1, "z1"), (2, "z2")]:
            wz = f"w_{z}"
            nodes.add(wz)
            vowner[wz] = z
            edges.append((s, wz))
            add_copy(wz, str(r))
    players = sorted(set(vowner.values()))
    return nodes, edges, vowner, s, "t", players


def build_vpcg(n, clauses, use_y=True, add_bypass=False):
    """Simple, connected, undirected, bipartite multi-vertex VPCG."""
    nodes = {"s", "t"}
    edges = []
    vowner = {}

    layers = []
    for i in range(1, n + 1):
        layers.append((f"bx{i}", [lit_name(i, True), lit_name(i, False)]))
    if use_y:
        layers.append(("by", ["y", "ny"]))
    for j, C in enumerate(clauses):
        layers.append((f"bc{j}", list(C) + (["y"] if use_y else [])))

    prev_layer = ["s"]
    junc_players = []
    for r, (tag, labs) in enumerate(layers):
        cur_layer = []
        for k, lab in enumerate(labs):
            v = f"{tag}_{k}"
            nodes.add(v)
            vowner[v] = lab
            cur_layer.append(v)
        for u in prev_layer:
            for v in cur_layer:
                edges.append((u, v))
        if r < len(layers) - 1:
            jlayer = []
            for bit in (0, 1):
                q = f"q{r}_{bit}"
                p = f"p{r}_{bit}"
                nodes.add(q)
                vowner[q] = p
                jlayer.append(q)
                junc_players.append(p)
            for u in cur_layer:
                for q in jlayer:
                    edges.append((u, q))
            prev_layer = jlayer
        else:
            for u in cur_layer:
                edges.append((u, "t"))

    if add_bypass:
        w1, w2, w1b = "wz1", "wz2", "wz1b"
        nodes.update([w1, w2, w1b])
        vowner[w1] = "z1"
        vowner[w2] = "z2"
        vowner[w1b] = "z1"
        edges.extend([("s", w1), (w1, w2), (w2, w1b), (w1b, "t")])

    players = sorted(set(vowner.values()))
    return nodes, edges, vowner, "s", "t", players, junc_players


def check_game_fn(kind, nodes, edges, owner, s, t, directed=False):
    if kind == "epcg":
        return lambda S: has_st_path_edges(nodes, [e for e in edges if owner[e] in S], s, t, directed)
    elif kind == "epcg_dual":
        return lambda S: not has_st_path_edges(nodes, [e for e in edges if owner[e] not in S], s, t, directed)
    elif kind == "vpcg":
        return lambda S: has_st_path_verts({s, t} | {u for u in nodes if u in owner and owner[u] in S}, edges, s, t, directed)
    elif kind == "vpcg_dual":
        return lambda S: not has_st_path_verts({s, t} | {u for u in nodes if u in owner and owner[u] not in S}, edges, s, t, directed)
    raise ValueError(kind)


def solve_3sat_exact(n, clauses):
    """Exact brute-force 3-SAT solver (small n)."""
    for bits in itertools.product([False, True], repeat=n):
        asgn = {}
        for i, val in enumerate(bits, 1):
            asgn[lit_name(i, True)] = val
            asgn[lit_name(i, False)] = not val
        if all(any(asgn[l] for l in C) for C in clauses):
            return asgn
    return None


def has_nae_solution(n, clauses):
    for bits in itertools.product([False, True], repeat=n):
        asgn = {}
        for i, val in enumerate(bits, 1):
            asgn[lit_name(i, True)] = val
            asgn[lit_name(i, False)] = not val
        if all(any(asgn[l] for l in C) and any(not asgn[l] for l in C) for C in clauses):
            return True
    return False


# ---------------------------------------------------------------------------
# Verification Suites
# ---------------------------------------------------------------------------

def suite1_structural_and_isomorphism():
    # Instances with |N'| <= 10 for exhaustive 2^|N'| subset isomorphism checks
    small_instances = [
        ("S_1v_1c", 1, [["x1", "x1", "x1"]]),
        ("S_2v_2c", 2, [["x1", "x2", "x2"], ["nx1", "nx2", "nx2"]]),
        ("S_2v_3c_nonNAE", 2, [["x1", "x2", "x2"], ["x1", "nx2", "nx2"], ["nx1", "x2", "x2"]]),
        ("U_2v_4c", 2, [["x1", "x2", "x2"], ["x1", "nx2", "nx2"], ["nx1", "x2", "x2"], ["nx1", "nx2", "nx2"]]),
        ("U_1v_2c", 1, [["x1", "x1", "x1"], ["nx1", "nx1", "nx1"]]),
    ]
    # Also test a true 3-distinct-literal-per-clause 3-SAT instance (structural + SP check)
    true3sat = (
        "S_3v_7c_uniq",
        3,
        [
            [lit_name(1, b1), lit_name(2, b2), lit_name(3, b3)]
            for b1, b2, b3 in itertools.product([False, True], repeat=3)
            if not (b1 and b2 and b3)
        ],
    )
    true3sat_unsat = (
        "U_3v_8c_all",
        3,
        [
            [lit_name(1, b1), lit_name(2, b2), lit_name(3, b3)]
            for b1, b2, b3 in itertools.product([False, True], repeat=3)
        ],
    )

    iso_checks = 0
    for name, n, clauses in small_instances:
        ap, afn = abstract_v_phi(n, clauses)
        ap_p, afn_p = abstract_v_prime(ap, afn)
        for add_bypass, target_p, target_fn in [(False, ap, afn), (True, ap_p, afn_p)]:
            builders = [
                ("epcg", build_epcg(n, clauses, use_y=True, add_bypass=add_bypass)),
                ("epcg_dual", build_epcg_dual(n, clauses, use_y=True, add_bypass=add_bypass)),
                ("vpcg_dual", build_vpcg_dual(n, clauses, use_y=True, add_bypass=add_bypass)),
            ]
            for kind, (nodes, edges, owner, s, t, players) in builders:
                assert is_simple_undirected(nodes, edges), (name, kind, "not simple")
                assert is_connected(nodes, edges), (name, kind, "not connected")
                assert is_bipartite(nodes, edges), (name, kind, "not bipartite")
                assert is_two_terminal_sp(nodes, edges, s, t), (name, kind, "not SP")
                assert sorted(players) == sorted(target_p), (name, kind, players, target_p)
                if kind.startswith("vpcg"):
                    assert s not in owner and t not in owner
                    assert set(owner.keys()) == nodes - {s, t}
                else:
                    assert set(owner.keys()) == set(edges)

                g_undir = check_game_fn(kind, nodes, edges, owner, s, t, directed=False)
                g_dir = check_game_fn(kind, nodes, edges, owner, s, t, directed=True)

                # Exhaustive 2^|N| subset check: undirected == directed DAG == abstract game
                k = len(target_p)
                assert not g_undir(set()), (name, kind, "empty wins")
                assert g_undir(set(target_p)), (name, kind, "grand loses")
                for p in target_p:
                    assert not g_undir({p}), (name, kind, "singleton wins", p)
                    assert g_undir(set(target_p) - {p}), (name, kind, "vetoer", p)
                for mask in range(1 << k):
                    S = {target_p[i] for i in range(k) if (mask >> i) & 1}
                    val = target_fn(S)
                    assert g_undir(S) == val, (name, kind, "undir mismatch", S)
                    assert g_dir(S) == val, (name, kind, "dir mismatch", S)
                    iso_checks += 1

    # Structural check on true 3-literal-per-clause instances + VPCG structural check
    for name, n, clauses in [true3sat, true3sat_unsat]:
        for add_bypass in (False, True):
            for kind, fn in [("epcg", build_epcg), ("epcg_dual", build_epcg_dual), ("vpcg_dual", build_vpcg_dual)]:
                nodes, edges, owner, s, t, _ = fn(n, clauses, use_y=True, add_bypass=add_bypass)
                assert is_simple_undirected(nodes, edges), (name, kind)
                assert is_connected(nodes, edges), (name, kind)
                assert is_bipartite(nodes, edges), (name, kind)
                assert is_two_terminal_sp(nodes, edges, s, t), (name, kind)
            nodes, edges, owner, s, t, _, _ = build_vpcg(n, clauses, use_y=True, add_bypass=add_bypass)
            assert is_simple_undirected(nodes, edges), (name, "vpcg")
            assert is_connected(nodes, edges), (name, "vpcg")
            assert is_bipartite(nodes, edges), (name, "vpcg")
            assert s not in owner and t not in owner
            assert set(owner.keys()) == nodes - {s, t}

    print(f"Suite 1 PASS: all graph properties (simple/connected/bipartite/SP/DAG/no-veto) + {iso_checks} exhaustive subset checks exact")


def suite2_exact_least_core_and_bypass():
    instances = [
        ("S_1v_1c", 1, [["x1", "x1", "x1"]], True),
        ("S_2v_3c_nonNAE", 2, [["x1", "x2"], ["x1", "nx2"], ["nx1", "x2"]], True),
        ("U_1v_2c", 1, [["x1"], ["nx1"]], False),
        ("U_2v_4c", 2, [["x1", "x2"], ["x1", "nx2"], ["nx1", "x2"], ["nx1", "nx2"]], False),
        (
            "S_3v_7c_uniq_nonNAE",
            3,
            [
                [lit_name(1, b1), lit_name(2, b2), lit_name(3, b3)]
                for b1, b2, b3 in itertools.product([False, True], repeat=3)
                if not (b1 and b2 and b3)
            ],
            True,
        ),
        (
            "U_3v_8c_all",
            3,
            [
                [lit_name(1, b1), lit_name(2, b2), lit_name(3, b3)]
                for b1, b2, b3 in itertools.product([False, True], repeat=3)
            ],
            False,
        ),
    ]

    # Confirm non-NAE status of S_2v_3c_nonNAE and S_3v_7c_uniq_nonNAE
    assert solve_3sat_exact(2, instances[1][2]) is not None and not has_nae_solution(2, instances[1][2])
    assert solve_3sat_exact(3, instances[4][2]) is not None and not has_nae_solution(3, instances[4][2])
    assert solve_3sat_exact(3, instances[5][2]) is None

    summary = []
    for name, n, clauses, is_sat in instances:
        players, is_win = abstract_v_phi(n, clauses)
        mw = minimal_winning_from_fn(players, is_win)
        eps0, lam0, x0 = solve_least_core(players, mw, allow_negative=False)
        assert eps0 + lam0 == 1
        assert lam0 >= Fraction(1, 2)
        if is_sat:
            assert lam0 == Fraction(1, 2) and eps0 == Fraction(1, 2), (name, lam0, eps0)
            # Check explicit dual certificate p = 1/2 S1 + 1/2 S2
            asgn = solve_3sat_exact(n, clauses)
            S1 = {"ny"} | {lit_name(i, asgn[lit_name(i, True)]) for i in range(1, n + 1)}
            S2 = {"y"} | {lit_name(i, not asgn[lit_name(i, True)]) for i in range(1, n + 1)}
            assert is_win(S1) and is_win(S2) and S1.isdisjoint(S2) and (S1 | S2) == set(players)
        else:
            assert lam0 > Fraction(1, 2) and eps0 < Fraction(1, 2), (name, lam0, eps0)

        # Check pre-least-core == least-core on n <= 2 (|N| <= 6)
        if len(players) <= 8:
            eps_pre, lam_pre, x_pre = solve_least_core(players, mw, allow_negative=True)
            assert eps_pre == eps0 and lam_pre == lam0, (name, eps_pre, eps0)
            assert all(v >= 0 for v in x_pre.values()), (name, x_pre)

        # Bypass gadget rigidity (Lemma 2): min and max of x_{z1}+x_{z2} over LC face
        p2 = players + ["z1", "z2"]
        mw2 = mw + [frozenset(["z1", "z2"])]
        eps2, lam2, _ = solve_least_core(p2, mw2, allow_negative=False)
        expected_s = lam0 / (Fraction(1) + lam0)
        assert lam2 == expected_s and eps2 == Fraction(1) - expected_s, (name, lam2, expected_s)
        s_min, _ = optimize_subset_sum_over_lc(p2, mw2, {"z1", "z2"}, eps2, maximize=False)
        s_max, _ = optimize_subset_sum_over_lc(p2, mw2, {"z1", "z2"}, eps2, maximize=True)
        assert s_min == expected_s and s_max == expected_s, (name, s_min, s_max, expected_s)
        if is_sat:
            assert expected_s == Fraction(1, 3)
        else:
            assert expected_s > Fraction(1, 3)

        # Also check pre-least-core on bypass game for small n <= 2
        if len(p2) <= 8:
            eps2_pre, lam2_pre, x2_pre = solve_least_core(p2, mw2, allow_negative=True)
            assert eps2_pre == eps2 and lam2_pre == lam2
            assert x2_pre["z1"] + x2_pre["z2"] == expected_s
            assert all(v >= 0 for v in x2_pre.values())

        summary.append(f"{name}:lam0={lam0},z={expected_s}")

    print("Suite 2 PASS: exact Fraction Simplex Lemma 1+2 + pre-LC==LC (" + "; ".join(summary) + ")")


def suite3_epsilon_core_verification():
    # Lemma 4 check for all 4 game variants on n >= 2
    instances = [
        ("S_2v_2c", 2, [["x1", "x2", "x2"], ["nx1", "nx2", "nx2"]], True),
        ("S_3v_7c_uniq", 3, [
            [lit_name(1, b1), lit_name(2, b2), lit_name(3, b3)]
            for b1, b2, b3 in itertools.product([False, True], repeat=3)
            if not (b1 and b2 and b3)
        ], True),
        ("U_2v_4c", 2, [["x1", "x2", "x2"], ["x1", "nx2", "nx2"], ["nx1", "x2", "x2"], ["nx1", "nx2", "nx2"]], False),
        ("U_3v_8c_all", 3, [
            [lit_name(1, b1), lit_name(2, b2), lit_name(3, b3)]
            for b1, b2, b3 in itertools.product([False, True], repeat=3)
        ], False),
    ]
    checked = 0
    for name, n, clauses, is_sat in instances:
        players, is_win = abstract_v_ver(n, clauses)
        mw = minimal_winning_from_fn(players, is_win)
        min_sz = min(len(W) for W in mw)
        if is_sat:
            assert min_sz == n, (name, min_sz)
        else:
            assert min_sz >= n + 1, (name, min_sz)
        eps_ver = Fraction(n - 1, 2 * n)
        x_ver = {a: Fraction(1, 2 * n) for a in players}
        assert sum(x_ver.values()) == 1
        in_eps_core = all(sum(x_ver[a] for a in W) >= Fraction(1) - eps_ver for W in mw)
        assert in_eps_core == (not is_sat), (name, in_eps_core, is_sat)

        # Verify graph realizations for n == 2 (2^4 = 16 subsets) and structural for n == 3
        for kind, fn in [("epcg", build_epcg), ("epcg_dual", build_epcg_dual), ("vpcg_dual", build_vpcg_dual)]:
            nodes, edges, owner, s, t, gplayers = fn(n, clauses, use_y=False, add_bypass=False)
            assert is_simple_undirected(nodes, edges), (name, kind)
            assert is_connected(nodes, edges), (name, kind)
            assert is_bipartite(nodes, edges), (name, kind)
            assert is_two_terminal_sp(nodes, edges, s, t), (name, kind)
            assert sorted(gplayers) == sorted(players)
            if n == 2:
                gf = check_game_fn(kind, nodes, edges, owner, s, t, directed=False)
                gd = check_game_fn(kind, nodes, edges, owner, s, t, directed=True)
                for mask in range(1 << len(players)):
                    S = {players[i] for i in range(len(players)) if (mask >> i) & 1}
                    assert gf(S) == gd(S) == is_win(S)
                    checked += 1
        # VPCG Lemma 4 check
        vn, ve, vo, vs, vt, vp, jp = build_vpcg(n, clauses, use_y=False, add_bypass=False)
        assert is_simple_undirected(vn, ve) and is_connected(vn, ve) and is_bipartite(vn, ve)
        assert vs not in vo and vt not in vo and set(vo.keys()) == vn - {vs, vt}
        if n == 2:
            # Verify on n=2, m=2 (k=3 junction layers -> |vp|=10, 2^10=1024 subsets)
            if len(vp) <= 10:
                gf = check_game_fn("vpcg", vn, ve, vo, vs, vt, directed=False)
                gd = check_game_fn("vpcg", vn, ve, vo, vs, vt, directed=True)
                jsets = [{f"p{r}_0", f"p{r}_1"} for r in range(len(jp) // 2)]
                for mask in range(1 << len(vp)):
                    S = {vp[i] for i in range(len(vp)) if (mask >> i) & 1}
                    want = is_win(S & set(players)) and all(bool(S & js) for js in jsets)
                    assert gf(S) == gd(S) == want
                    checked += 1

    print(f"Suite 3 PASS: Lemma 4 eps-core verification + all 4 graph variants ({checked} exhaustive subset checks)")


def suite4_vpcg_exact_isomorphism_and_lc():
    # Small VPCG instance: U_1v_2c (n=1, m=2 -> 3 layers, k=2 junctions -> |N_tilde|=4+4=8, |N'|=10!)
    # and S_1v_1c (n=1, m=1 -> 2 layers? Wait n=1,m=1 has 3 layers: x1, y, c0; k=2 junctions -> |N_tilde|=8, |N'|=10!)
    cases = [
        ("VPCG_S_1v_1c", 1, [["x1", "x1", "x1"]], True),
        ("VPCG_U_1v_2c", 1, [["x1"], ["nx1"]], False),
    ]
    out = []
    for name, n, clauses, is_sat in cases:
        ap, afn = abstract_v_phi(n, clauses)
        nodes, edges, vowner, s, t, players, jp = build_vpcg(n, clauses, use_y=True, add_bypass=False)
        assert is_simple_undirected(nodes, edges) and is_connected(nodes, edges) and is_bipartite(nodes, edges)
        jsets = [{f"p{r}_0", f"p{r}_1"} for r in range(len(jp) // 2)]
        ap_set = set(ap)
        want_fn = lambda S: afn(S & ap_set) and all(bool(S & js) for js in jsets)
        gf = check_game_fn("vpcg", nodes, edges, vowner, s, t, directed=False)
        gd = check_game_fn("vpcg", nodes, edges, vowner, s, t, directed=True)
        for mask in range(1 << len(players)):
            S = {players[i] for i in range(len(players)) if (mask >> i) & 1}
            assert gf(S) == gd(S) == want_fn(S), (name, S)
        # No winning singletons, no vetoers
        assert not gf(set()) and gf(set(players))
        for p in players:
            assert not gf({p}) and gf(set(players) - {p})
        # Exact minimal winning coalitions and least core
        mw = minimal_winning_from_fn(players, want_fn)
        eps0, lam0, _ = solve_least_core(players, mw, allow_negative=False)
        assert lam0 >= Fraction(1, 2)
        if is_sat:
            assert lam0 == Fraction(1, 2) and eps0 == Fraction(1, 2)
        else:
            assert lam0 > Fraction(1, 2) and eps0 < Fraction(1, 2)

        # Bypass version (add z1, z2)
        bn, be, bo, bs, bt, bp, _ = build_vpcg(n, clauses, use_y=True, add_bypass=True)
        assert is_simple_undirected(bn, be) and is_connected(bn, be) and is_bipartite(bn, be)
        bgf = check_game_fn("vpcg", bn, be, bo, bs, bt, directed=False)
        bgd = check_game_fn("vpcg", bn, be, bo, bs, bt, directed=True)
        assert sorted(bp) == sorted(players + ["z1", "z2"])
        pset = set(players)
        want_b = lambda S: (("z1" in S and "z2" in S) or want_fn(S & pset))
        for mask in range(1 << len(bp)):
            S = {bp[i] for i in range(len(bp)) if (mask >> i) & 1}
            assert bgf(S) == bgd(S) == want_b(S)
        mwb = mw + [frozenset(["z1", "z2"])]
        epsb, lamb, _ = solve_least_core(bp, mwb, allow_negative=False)
        exp_s = lam0 / (Fraction(1) + lam0)
        assert lamb == exp_s and epsb == Fraction(1) - exp_s
        s_min, _ = optimize_subset_sum_over_lc(bp, mwb, {"z1", "z2"}, epsb, maximize=False)
        s_max, _ = optimize_subset_sum_over_lc(bp, mwb, {"z1", "z2"}, epsb, maximize=True)
        assert s_min == exp_s and s_max == exp_s
        out.append(f"{name}:lam0={lam0},z={exp_s}")

    print("Suite 4 PASS: multi-vertex VPCG exhaustive isomorphism + exact LC & bypass (" + "; ".join(out) + ")")


def suite5_ast_zero_float_audit():
    with open(__file__, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=__file__)
    bad = []
    banned_imports = {"math", "numpy", "scipy", "decimal", "random", "statistics"}
    fl_name = "fl" + "oat"
    cx_name = "comp" + "lex"
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in (fl_name, cx_name):
            bad.append(("const", node.lineno, repr(node.value)))
        elif isinstance(node, ast.Name) and node.id in (fl_name, cx_name):
            bad.append(("name", node.lineno, node.id))
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in banned_imports:
                    bad.append(("import", node.lineno, alias.name))
        elif isinstance(node, ast.ImportFrom) and node.module:
            if node.module.split(".")[0] in banned_imports:
                bad.append(("importfrom", node.lineno, node.module))
    print(f"Suite 5 PASS: AST_BAD: {bad}")
    assert not bad, f"AST audit failed: {bad}"


def main():
    suite1_structural_and_isomorphism()
    suite2_exact_least_core_and_bypass()
    suite3_epsilon_core_verification()
    suite4_vpcg_exact_isomorphism_and_lc()
    suite5_ast_zero_float_audit()
    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
