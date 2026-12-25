from __future__ import annotations

import ast
import itertools
from pathlib import Path

# Sentinel for +infinity in pure-integer VCSP arithmetic.
INF: int | None = None

# ---------------------------------------------------------------------------
# Pure-integer helpers (zero float / / // ** % pow round divmod)
# ---------------------------------------------------------------------------


def add_ext(a: int | None, b: int | None) -> int | None:
    if a is None or b is None:
        return None
    return a + b


def min_ext(a: int | None, b: int | None) -> int | None:
    if a is None:
        return b
    if b is None:
        return a
    return a if a <= b else b


def next_u32(state: list[int]) -> int:
    x = state[0]
    x = (x ^ (x << 13)) & 0xFFFFFFFF
    x = (x ^ (x >> 17)) & 0xFFFFFFFF
    x = (x ^ (x << 5)) & 0xFFFFFFFF
    state[0] = x
    return x


def rand_below(state: list[int], bound: int) -> int:
    assert bound >= 1
    if bound == 1:
        return 0
    mask = (1 << (bound - 1).bit_length()) - 1
    while True:
        val = next_u32(state) & mask
        if val < bound:
            return val


def rand_int(state: list[int], lo: int, hi: int) -> int:
    return lo + rand_below(state, hi - lo + 1)


# ---------------------------------------------------------------------------
# VCSP representation, cross-free validator, and exact brute-force evaluator
# ---------------------------------------------------------------------------
# An instance is (domains, constraints):
#   domains: list[int] of domain sizes d_0, ..., d_{n-1} (values 0..d_u-1)
#   constraints: list of (aset, g) where
#     aset is a tuple of distinct (u, a) pairs with |aset| <= 2
#     g is a tuple of length s_i + 1 of (int | None), where s_i is the number
#     of distinct variables occurring in aset (matching Definition 4.1, p. 475).


def is_cross_free(
    domains: list[int],
    constraints: list[tuple[tuple[tuple[int, int], ...], tuple[int | None, ...]]],
) -> bool:
    universe: set[tuple[int, int]] = set()
    for u, d in enumerate(domains):
        for a in range(d):
            universe.add((u, a))
    sets: list[frozenset[tuple[int, int]]] = []
    for aset, g in constraints:
        fs = frozenset(aset)
        if len(fs) != len(aset) or len(fs) > 2:
            return False
        if not fs.issubset(universe):
            return False
        distinct_vars = {u for u, _ in fs}
        if len(g) != len(distinct_vars) + 1:
            return False
        sets.append(fs)
    m = len(sets)
    for i in range(m):
        ai = sets[i]
        for j in range(i + 1, m):
            aj = sets[j]
            if not (ai <= aj or aj <= ai or ai.isdisjoint(aj) or (ai | aj) == universe):
                return False
    return True


def eval_vcsp_assignment(
    constraints: list[tuple[tuple[tuple[int, int], ...], tuple[int | None, ...]]],
    x: tuple[int, ...],
) -> int | None:
    total: int = 0
    for aset, g in constraints:
        cnt = 0
        for u, a in aset:
            if x[u] == a:
                cnt += 1
        c = g[cnt]
        if c is None:
            return None
        total += c
    return total


def brute_force_vcsp(
    domains: list[int],
    constraints: list[tuple[tuple[tuple[int, int], ...], tuple[int | None, ...]]],
) -> tuple[int | None, tuple[int, ...] | None, int]:
    for d in domains:
        if d == 0:
            return None, None, 0
    best_cost: int | None = None
    best_x: tuple[int, ...] | None = None
    feas_count = 0
    ranges = [range(d) for d in domains]
    for x in itertools.product(*ranges):
        c = eval_vcsp_assignment(constraints, x)
        if c is not None:
            feas_count += 1
            if best_cost is None or c < best_cost:
                best_cost = c
                best_x = x
    return best_cost, best_x, feas_count


# ---------------------------------------------------------------------------
# Lemmas 1-4: Normalization, H = (U, O, E, w), and doubled graph H_tilde
# ---------------------------------------------------------------------------


def build_gadget_edges(
    u: int,
    v: int,
    hu: int,
    hv: int,
    c0: int | None,
    c1: int | None,
    c2: int | None,
    next_vid: int,
    *,
    force_convex_bug: bool = False,
    or_optional_w_bug: bool = False,
    eq_optional_pq_bug: bool = False,
) -> tuple[int, list[int], list[int], list[tuple[int, int, int]], int]:
    """Return (new_next_vid, added_U, added_O, added_edges, added_K) for pair e."""
    if c0 is None and c1 is not None and c2 is None:
        # Case 4: NEQ (inf, c1, inf)
        w = next_vid
        return w + 1, [w], [], [(u, w, hu), (v, w, hv)], c1

    if c0 is not None and c1 is not None and c2 is None:
        # Case 5: NAND (c0, c1, inf)
        w = next_vid
        d10 = c1 - c0
        return w + 1, [], [w], [(u, w, d10 + hu), (v, w, d10 + hv)], c0

    if c0 is None and c1 is not None and c2 is not None:
        # Case 6: OR (inf, c1, c2) -- works for all c1, c2 including c2 < c1
        w, ue, ve = next_vid, next_vid + 1, next_vid + 2
        d21 = c2 - c1
        edges = [
            (u, w, hu),
            (v, w, hv),
            (u, ue, d21 + hu),
            (v, ve, d21 + hv),
        ]
        if or_optional_w_bug:
            return next_vid + 3, [], [w, ue, ve], edges, c1
        return next_vid + 3, [w], [ue, ve], edges, c1

    if c0 is not None and c1 is None and c2 is not None:
        # Case 7: EQ (c0, inf, c2)
        p, q = next_vid, next_vid + 1
        edges = [(u, p, hu), (v, q, c2 + hv), (p, q, c0)]
        if eq_optional_pq_bug:
            return next_vid + 2, [], [p, q], edges, 0
        return next_vid + 2, [p, q], [], edges, 0

    # Case 8: finite (c0, c1, c2)
    assert c0 is not None and c1 is not None and c2 is not None
    delta = c0 + c2 - c1 - c1
    if delta >= 0 or force_convex_bug:
        # Case 8a: Convex (delta >= 0)
        w, ue, ve = next_vid, next_vid + 1, next_vid + 2
        d10 = c1 - c0
        d21 = c2 - c1
        edges = [
            (u, w, d10 + hu),
            (v, w, d10 + hv),
            (u, ue, d21 + hu),
            (v, ve, d21 + hv),
        ]
        return next_vid + 3, [], [w, ue, ve], edges, c0

    # Case 8b: Strictly concave (delta < 0)
    p, q = next_vid, next_vid + 1
    d21 = c2 - c1
    k_add = c1 + c1 - c2
    edges = [(u, p, d21 + hu), (v, q, d21 + hv), (p, q, delta)]
    return next_vid + 2, [], [p, q], edges, k_add


def normalize_and_build_H(
    domains: list[int],
    constraints: list[tuple[tuple[tuple[int, int], ...], tuple[int | None, ...]]],
) -> dict[str, object]:
    """Implement Lemmas 1-3 cleanly in pure integers.

    Returns a dict with:
      mode: 'small_direct' | 'infeasible' | 'matching'
      If 'small_direct': direct_opt, direct_x
      If 'infeasible': (OPT = INF)
      If 'matching': n_vars, nH, U, O, edges_H, K, port_edge_map
        where port_edge_map[(u, nbr)] = a decodes the matched edge incident to u
        directly into the domain value a in D_u.
    """
    n = len(domains)
    for d in domains:
        if d == 0:
            return {"mode": "infeasible"}
    N = sum(domains)
    if N <= 3:
        assert is_cross_free(domains, constraints)
        opt, best_x, _ = brute_force_vcsp(domains, constraints)
        return {"mode": "small_direct", "direct_opt": opt, "direct_x": best_x}

    # Lemma 1: For N >= 4, check cross-free disjointness of all distinct size-2 sets
    # while merging duplicates in O(r + N) via port ownership table.
    active: list[set[int]] = [set(range(d)) for d in domains]
    h: list[list[int]] = [[0] * d for d in domains]
    K = 0

    # Canonical size-2 sets (both same-variable and distinct-variable)
    port_owner: dict[tuple[int, int], int] = {}
    pair_sets: list[tuple[tuple[int, int], tuple[int, int]]] = []
    pair_costs: list[list[int | None]] = []

    for aset, g in constraints:
        ln = len(aset)
        if ln == 0:
            if g[0] is None:
                return {"mode": "infeasible"}
            K += g[0]
        elif ln == 1:
            u, a = aset[0]
            c0, c1 = g[0], g[1]
            if c0 is None and c1 is None:
                return {"mode": "infeasible"}
            if c0 is None:
                assert c1 is not None
                if a not in active[u]:
                    return {"mode": "infeasible"}
                active[u] = {a}
                K += c1
            elif c1 is None:
                active[u].discard(a)
                if not active[u]:
                    return {"mode": "infeasible"}
                K += c0
            else:
                K += c0
                h[u][a] += c1 - c0
        elif ln == 2:
            p, q = aset[0], aset[1]
            if q < p:
                p, q = q, p
            op = port_owner.get(p)
            oq = port_owner.get(q)
            if op is None and oq is None:
                idx = len(pair_sets)
                port_owner[p] = idx
                port_owner[q] = idx
                pair_sets.append((p, q))
                pair_costs.append(list(g))
            elif op is not None and op == oq:
                prev = pair_costs[op]
                assert len(prev) == len(g)
                for k in range(len(prev)):
                    prev[k] = add_ext(prev[k], g[k])
            else:
                raise ValueError("Input size-2 assignment-sets overlap when N >= 4 (not cross-free)")
        else:
            raise ValueError("Assignment-set size exceeds 2")

    # Separate same-variable pairs (collapse directly into h and active)
    # from distinct-variable pairs (kept in surviving dict for propagation).
    surviving: dict[int, tuple[tuple[int, int], tuple[int, int], tuple[int | None, int | None, int | None]]] = {}
    port_to_pair: dict[tuple[int, int], int] = {}

    for idx, (p, q) in enumerate(pair_sets):
        (u, a), (v, b) = p, q
        g = pair_costs[idx]
        if u == v:
            # Same-variable pair: s_i = 1, |x cap {p, q}| in {0, 1}
            assert len(g) == 2
            c0, c1 = g[0], g[1]
            if c0 is None and c1 is None:
                return {"mode": "infeasible"}
            if c0 is None:
                assert c1 is not None
                active[u].intersection_update({a, b})
                if not active[u]:
                    return {"mode": "infeasible"}
                K += c1
            elif c1 is None:
                active[u].discard(a)
                active[u].discard(b)
                if not active[u]:
                    return {"mode": "infeasible"}
                K += c0
            else:
                K += c0
                h[u][a] += c1 - c0
                h[u][b] += c1 - c0
        else:
            assert len(g) == 3
            surviving[idx] = (p, q, (g[0], g[1], g[2]))
            port_to_pair[p] = idx
            port_to_pair[q] = idx

    # Lemma 2: Iterative propagation to fixed point (worklist over pair indices)
    worklist: list[int] = list(surviving.keys())
    in_queue: set[int] = set(worklist)

    def remove_port(var: int, val: int) -> bool:
        if val not in active[var]:
            return True
        active[var].remove(val)
        if not active[var]:
            return False
        pid = port_to_pair.get((var, val))
        if pid is not None and pid in surviving and pid not in in_queue:
            worklist.append(pid)
            in_queue.add(pid)
        return True

    def force_port(var: int, val: int) -> bool:
        if val not in active[var]:
            return False
        to_drop = [other for other in active[var] if other != val]
        for other in to_drop:
            if not remove_port(var, other):
                return False
        return True

    while worklist:
        idx = worklist.pop()
        in_queue.discard(idx)
        if idx not in surviving:
            continue
        (u, a), (v, b), (c0, c1, c2) = surviving[idx]
        a_in = a in active[u]
        b_in = b in active[v]

        if not a_in and not b_in:
            del surviving[idx]
            if c0 is None:
                return {"mode": "infeasible"}
            K += c0
            continue

        if a_in and not b_in:
            del surviving[idx]
            if c0 is None and c1 is None:
                return {"mode": "infeasible"}
            if c0 is None:
                assert c1 is not None
                if not force_port(u, a):
                    return {"mode": "infeasible"}
                K += c1
            elif c1 is None:
                if not remove_port(u, a):
                    return {"mode": "infeasible"}
                K += c0
            else:
                K += c0
                h[u][a] += c1 - c0
            continue

        if not a_in and b_in:
            del surviving[idx]
            if c0 is None and c1 is None:
                return {"mode": "infeasible"}
            if c0 is None:
                assert c1 is not None
                if not force_port(v, b):
                    return {"mode": "infeasible"}
                K += c1
            elif c1 is None:
                if not remove_port(v, b):
                    return {"mode": "infeasible"}
                K += c0
            else:
                K += c0
                h[v][b] += c1 - c0
            continue

        # Both ports active: check trivial infinity patterns (Cases 1, 2, 3)
        if c0 is None and c1 is None and c2 is None:
            return {"mode": "infeasible"}
        if c0 is not None and c1 is None and c2 is None:
            del surviving[idx]
            if not remove_port(u, a) or not remove_port(v, b):
                return {"mode": "infeasible"}
            K += c0
            continue
        if c0 is None and c1 is None and c2 is not None:
            del surviving[idx]
            if not force_port(u, a) or not force_port(v, b):
                return {"mode": "infeasible"}
            K += c2
            continue

    # Lemma 3: Construct simple graph H = (U disjoint-union O, E, w)
    U: set[int] = set(range(n))
    O: set[int] = set()
    edges_H: list[tuple[int, int, int]] = []
    port_edge_map: dict[tuple[int, int], int] = {}
    covered_ports: set[tuple[int, int]] = set()
    next_vid = n

    for idx in sorted(surviving.keys()):
        (u, a), (v, b), (c0, c1, c2) = surviving[idx]
        covered_ports.add((u, a))
        covered_ports.add((v, b))
        hu = h[u][a]
        hv = h[v][b]
        next_vid, add_u, add_o, add_edges, add_k = build_gadget_edges(
            u, v, hu, hv, c0, c1, c2, next_vid
        )
        U.update(add_u)
        O.update(add_o)
        K += add_k
        for eu, ev, ew in add_edges:
            edges_H.append((eu, ev, ew))
            if eu == u:
                port_edge_map[(u, ev)] = a
            elif ev == u:
                port_edge_map[(u, eu)] = a
            if eu == v:
                port_edge_map[(v, ev)] = b
            elif ev == v:
                port_edge_map[(v, eu)] = b

    # Uncovered active ports receive optional degree-1 leaves
    for u in range(n):
        for a in sorted(active[u]):
            if (u, a) not in covered_ports:
                leaf = next_vid
                next_vid += 1
                O.add(leaf)
                edges_H.append((u, leaf, h[u][a]))
                port_edge_map[(u, leaf)] = a

    return {
        "mode": "matching",
        "n_vars": n,
        "N": N,
        "nH": next_vid,
        "U": U,
        "O": O,
        "edges_H": edges_H,
        "K": K,
        "port_edge_map": port_edge_map,
    }


def build_doubled_H(
    nH: int,
    O: set[int],
    edges_H: list[tuple[int, int, int]],
) -> tuple[int, list[tuple[int, int, int]]]:
    """Lemma 4: Build H_tilde = H^(1) + H^(2) + 0-weight cross-edges on O."""
    edges_T: list[tuple[int, int, int]] = []
    for u, v, w in edges_H:
        edges_T.append((u, v, w))
        edges_T.append((u + nH, v + nH, w))
    for o in sorted(O):
        edges_T.append((o, o + nH, 0))
    return nH + nH, edges_T


def assert_simple_graph(nV: int, edges: list[tuple[int, int, int]]) -> None:
    seen: set[tuple[int, int]] = set()
    for u, v, _ in edges:
        assert 0 <= u < nV and 0 <= v < nV, f"vertex out of range: {u}, {v}"
        assert u != v, f"self-loop on {u}"
        key = (u, v) if u < v else (v, u)
        assert key not in seen, f"parallel edge {key}"
        seen.add(key)


# ---------------------------------------------------------------------------
# Exact pure-integer bitmask DP solvers for U-covering matching and MWPM
# ---------------------------------------------------------------------------


def exact_u_covering_matching(
    nV: int,
    U: set[int],
    edges: list[tuple[int, int, int]],
) -> tuple[int | None, list[tuple[int, int]] | None]:
    """Exact minimum-weight U-covering matching in H via top-down memoized bitmask DP."""
    adj: list[list[tuple[int, int]]] = [[] for _ in range(nV)]
    for u, v, w in edges:
        adj[u].append((v, w))
        adj[v].append((u, w))
    u_mask = 0
    for u in U:
        u_mask |= 1 << u

    memo: dict[int, tuple[int | None, tuple[int, int] | None, int]] = {}

    def solve(avail: int) -> tuple[int | None, tuple[int, int] | None, int]:
        if avail in memo:
            return memo[avail]
        req = avail & u_mask
        if req != 0:
            # Must match the lowest-index remaining mandatory vertex
            lsb = req & -req
            v = lsb.bit_length() - 1
            best: int | None = None
            best_edge: tuple[int, int] | None = None
            best_next = 0
            rem_v = avail ^ lsb
            for nb, w in adj[v]:
                nb_bit = 1 << nb
                if rem_v & nb_bit:
                    sub_cost, _, _ = solve(rem_v ^ nb_bit)
                    if sub_cost is not None:
                        cand = w + sub_cost
                        if best is None or cand < best:
                            best = cand
                            best_edge = (v, nb)
                            best_next = rem_v ^ nb_bit
            res = (best, best_edge, best_next)
            memo[avail] = res
            return res

        # All mandatory vertices are covered; remaining vertices are optional.
        if avail == 0:
            res = (0, None, 0)
            memo[avail] = res
            return res
        lsb = avail & -avail
        v = lsb.bit_length() - 1
        rem_v = avail ^ lsb
        # Option 1: leave optional vertex v unmatched
        best, _, _ = solve(rem_v)
        best_edge = None
        best_next = rem_v
        # Option 2: match v with an available optional neighbor
        for nb, w in adj[v]:
            nb_bit = 1 << nb
            if rem_v & nb_bit:
                sub_cost, _, _ = solve(rem_v ^ nb_bit)
                if sub_cost is not None:
                    cand = w + sub_cost
                    if best is None or cand < best:
                        best = cand
                        best_edge = (v, nb)
                        best_next = rem_v ^ nb_bit
        res = (best, best_edge, best_next)
        memo[avail] = res
        return res

    full = (1 << nV) - 1
    opt, _, _ = solve(full)
    if opt is None:
        return None, None
    matching: list[tuple[int, int]] = []
    cur = full
    while cur != 0:
        _, edge, nxt = memo[cur]
        if edge is not None:
            matching.append(edge)
        cur = nxt
    return opt, matching


def exact_mwpm(
    nV: int,
    edges: list[tuple[int, int, int]],
) -> tuple[int | None, list[tuple[int, int]] | None]:
    """Exact minimum-weight perfect matching via bitmask DP (all vertices mandatory)."""
    return exact_u_covering_matching(nV, set(range(nV)), edges)


def decode_vcsp_from_matching(
    n_vars: int,
    matching: list[tuple[int, int]],
    port_edge_map: dict[tuple[int, int], int],
    *,
    copy_limit: int | None = None,
) -> tuple[int, ...]:
    """Recover VCSP assignment x* from a U-covering matching M (or M_tilde|_{H^(1)})."""
    assigned: list[int | None] = [None] * n_vars
    for u, v in matching:
        if copy_limit is not None and (u >= copy_limit or v >= copy_limit):
            continue
        if u < n_vars:
            assert assigned[u] is None, f"variable {u} matched twice"
            assigned[u] = port_edge_map[(u, v)]
        if v < n_vars:
            assert assigned[v] is None, f"variable {v} matched twice"
            assigned[v] = port_edge_map[(v, u)]
    result: list[int] = []
    for u, val in enumerate(assigned):
        assert val is not None, f"variable {u} uncovered"
        result.append(val)
    return tuple(result)


# ---------------------------------------------------------------------------
# Suite 0: AST self-audit (pure-integer arithmetic + strict import allowlist)
# ---------------------------------------------------------------------------


def run_suite_0_ast_audit() -> None:
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=__file__)
    allowed_imports = {"__future__", "ast", "itertools", "pathlib"}
    banned_calls = {
        "float",
        "complex",
        "Decimal",
        "Fraction",
        "pow",
        "round",
        "divmod",
        "eval",
        "exec",
        "compile",
        "__import__",
    }
    banned_binops = (ast.Div, ast.FloorDiv, ast.Pow, ast.Mod)

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, f"Disallowed import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            assert node.module in allowed_imports, f"Disallowed from-import: {node.module}"
        elif isinstance(node, ast.Constant):
            assert type(node.value).__name__ not in {"float", "complex"}, (
                f"Float/complex literal: {node.value}"
            )
        elif isinstance(node, ast.Name):
            assert node.id not in banned_calls, f"Banned name: {node.id}"
        elif isinstance(node, ast.BinOp):
            assert not isinstance(node.op, banned_binops), f"Banned operator: {type(node.op).__name__}"
        elif isinstance(node, ast.AugAssign):
            assert not isinstance(node.op, banned_binops), f"Banned aug-operator: {type(node.op).__name__}"
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name):
                assert node.func.id not in banned_calls, f"Banned call: {node.func.id}"
            elif isinstance(node.func, ast.Attribute):
                assert node.func.attr not in banned_calls, f"Banned attr call: {node.func.attr}"
    print("SUITE0 PASS: AST audit clean (imports allowlisted, zero float/div/mod/pow/eval)")


# ---------------------------------------------------------------------------
# Suite 1: Exhaustive truth-table verification of all 6 gadgets (Lemma 3)
# ---------------------------------------------------------------------------


def eval_gadget_truth_table(
    hu: int,
    hv: int,
    c0: int | None,
    c1: int | None,
    c2: int | None,
    *,
    force_convex_bug: bool = False,
    or_optional_w_bug: bool = False,
    eq_optional_pq_bug: bool = False,
) -> tuple[dict[tuple[int, int], int | None], int, int]:
    """Compute exact W_e(yu, yv) for all (yu, yv) in {0,1}^2 by brute-force subsets."""
    u, v = 0, 1
    nV, add_u, add_o, edges, k_add = build_gadget_edges(
        u,
        v,
        hu,
        hv,
        c0,
        c1,
        c2,
        2,
        force_convex_bug=force_convex_bug,
        or_optional_w_bug=or_optional_w_bug,
        eq_optional_pq_bug=eq_optional_pq_bug,
    )
    assert_simple_graph(nV, edges)
    assert set(add_u).isdisjoint(set(add_o))
    assert set(add_u) | set(add_o) == set(range(2, nV))
    # Verify internal vertex/edge counts match Lemma 3 bounds (<=3 verts, <=4 edges)
    n_int = nV - 2
    assert 1 <= n_int <= 3 and 2 <= len(edges) <= 4

    table: dict[tuple[int, int], int | None] = {}
    for yu in (0, 1):
        for yv in (0, 1):
            req = set(add_u)
            if yu == 1:
                req.add(u)
            if yv == 1:
                req.add(v)
            # Restrict edges so u (resp. v) can only be touched if yu==1 (resp. yv==1)
            allowed_edges = [
                (a, b, w)
                for a, b, w in edges
                if (yu == 1 or (a != u and b != u)) and (yv == 1 or (a != v and b != v))
            ]
            # Exhaustively iterate over all edge subsets
            best: int | None = None
            m = len(allowed_edges)
            for mask in range(1 << m):
                used: set[int] = set()
                valid = True
                cost = k_add
                for i in range(m):
                    if mask & (1 << i):
                        a, b, w = allowed_edges[i]
                        if a in used or b in used:
                            valid = False
                            break
                        used.add(a)
                        used.add(b)
                        cost += w
                if valid and req.issubset(used):
                    best = min_ext(best, cost)
            table[(yu, yv)] = best
    return table, n_int, len(edges)


def run_suite_1_gadgets() -> None:
    triples: list[tuple[str, tuple[int | None, int | None, int | None], int, int]] = [
        ("NEQ", (INF, 0, INF), 1, 2),
        ("NEQ", (INF, 7, INF), 1, 2),
        ("NEQ", (INF, -4, INF), 1, 2),
        ("NAND", (0, 5, INF), 1, 2),
        ("NAND", (6, 1, INF), 1, 2),
        ("NAND", (-3, -3, INF), 1, 2),
        ("OR_inc", (INF, 2, 9), 3, 4),
        ("OR_eq", (INF, 4, 4), 3, 4),
        ("OR_dec", (INF, 8, 1), 3, 4),  # non-monotone c2 < c1
        ("OR_neg", (INF, 3, -5), 3, 4),
        ("EQ", (0, INF, 0), 2, 3),
        ("EQ", (5, INF, 2), 2, 3),
        ("EQ", (1, INF, 9), 2, 3),
        ("EQ", (-2, INF, 4), 2, 3),
        ("Convex_strict", (5, 1, 4), 3, 4),  # delta = +7 > 0
        ("Convex_flat", (3, 3, 3), 3, 4),  # delta = 0
        ("Convex_lin_inc", (1, 4, 7), 3, 4),  # delta = 0
        ("Convex_lin_dec", (9, 5, 1), 3, 4),  # delta = 0
        ("Concave_sym", (0, 5, 0), 2, 3),  # delta = -10 < 0
        ("Concave_asym1", (4, 6, 0), 2, 3),  # delta = -8 < 0
        ("Concave_asym2", (1, 7, 5), 2, 3),  # delta = -8 < 0
        ("Concave_neg", (-3, 2, -1), 2, 3),  # delta = -8 < 0
    ]
    unary_pairs = [(0, 0), (3, 0), (0, 5), (4, 7), (-6, 2), (9, -4), (-3, -8)]
    checks = 0
    for label, (c0, c1, c2), exp_v, exp_e in triples:
        g = (c0, c1, c2)
        for hu, hv in unary_pairs:
            table, n_int, n_edges = eval_gadget_truth_table(hu, hv, c0, c1, c2)
            assert n_int == exp_v and n_edges == exp_e, f"{label}: size mismatch"
            for yu in (0, 1):
                for yv in (0, 1):
                    target = add_ext(g[yu + yv], yu * hu + yv * hv)
                    assert table[(yu, yv)] == target, (
                        f"Gadget {label} mismatch at ({yu},{yv}) hu={hu} hv={hv}: "
                        f"got {table[(yu, yv)]}, expected {target}"
                    )
                    checks += 1
    print(
        f"SUITE1 PASS: all 6 gadget families verified across {len(triples)} cost triples "
        f"x {len(unary_pairs)} unary pairs ({checks} truth-table states exact)"
    )


# ---------------------------------------------------------------------------
# Suite 2: Cooper-Zivny Example 4.22 + 12 explicit boundary/edge cases
# ---------------------------------------------------------------------------


def verify_instance_exact(
    label: str,
    domains: list[int],
    constraints: list[tuple[tuple[tuple[int, int], ...], tuple[int | None, ...]]],
    *,
    check_doubled: bool = True,
) -> tuple[int | None, int, int]:
    assert is_cross_free(domains, constraints), f"{label}: not cross-free"
    opt_bf, _, _ = brute_force_vcsp(domains, constraints)
    built = normalize_and_build_H(domains, constraints)
    mode = built["mode"]

    if mode == "small_direct":
        assert built["direct_opt"] == opt_bf, f"{label}: small_direct mismatch"
        if opt_bf is not None:
            dx = built["direct_x"]
            assert isinstance(dx, tuple)
            assert eval_vcsp_assignment(constraints, dx) == opt_bf
        return opt_bf, 0, 0

    if mode == "infeasible":
        assert opt_bf is None, f"{label}: reported infeasible but bf={opt_bf}"
        return None, 0, 0

    assert mode == "matching"
    n_vars = int(built["n_vars"])  # type: ignore[arg-type]
    N = int(built["N"])  # type: ignore[arg-type]
    nH = int(built["nH"])  # type: ignore[arg-type]
    U: set[int] = built["U"]  # type: ignore[assignment]
    O: set[int] = built["O"]  # type: ignore[assignment]
    edges_H: list[tuple[int, int, int]] = built["edges_H"]  # type: ignore[assignment]
    K = int(built["K"])  # type: ignore[arg-type]
    port_edge_map: dict[tuple[int, int], int] = built["port_edge_map"]  # type: ignore[assignment]

    # Simplicity & size bounds of H
    assert_simple_graph(nH, edges_H)
    assert U.isdisjoint(O) and len(U) + len(O) == nH
    assert nH + nH <= n_vars + n_vars + N + N + N, f"{label}: |V(H)| bound violated"
    assert len(edges_H) <= N + N, f"{label}: |E(H)| bound violated"

    opt_H, match_H = exact_u_covering_matching(nH, U, edges_H)
    pred_opt = add_ext(K, opt_H)
    assert pred_opt == opt_bf, f"{label}: OPT_VCSP={opt_bf} != K+OPT_U(H)={pred_opt}"

    if opt_bf is not None:
        assert match_H is not None
        x_rec = decode_vcsp_from_matching(n_vars, match_H, port_edge_map)
        assert eval_vcsp_assignment(constraints, x_rec) == opt_bf, f"{label}: decoded x* suboptimal"

    nT, edges_T = build_doubled_H(nH, O, edges_H)
    assert_simple_graph(nT, edges_T)
    assert nT == nH + nH and nT <= 5 * N
    assert len(edges_T) + len(edges_T) <= 11 * N

    if check_doubled:
        opt_T, match_T = exact_mwpm(nT, edges_T)
        if opt_bf is None:
            assert opt_T is None, f"{label}: H_tilde feasible when VCSP infeasible"
        else:
            assert opt_T is not None and match_T is not None
            assert K + K + opt_T == opt_bf + opt_bf, (
                f"{label}: 2K+OPT_PM={K+K+opt_T} != 2*OPT_VCSP={opt_bf+opt_bf}"
            )
            x_rec_T = decode_vcsp_from_matching(
                n_vars, match_T, port_edge_map, copy_limit=nH
            )
            assert eval_vcsp_assignment(constraints, x_rec_T) == opt_bf, (
                f"{label}: decoded x* from H_tilde suboptimal"
            )
    return opt_bf, nH, nT


def run_suite_2_ex422_and_edges() -> None:
    # Cooper & Zivny (2012) Example 4.22 (p. 485):
    # Variables x=0, y=1, z=2, w=3; domains {0, 1, 2};
    # A1={(x,0),(y,0)}, A2={(y,1),(z,0)}, A3={(x,1),(z,1)}, A4={(y,2),(w,0)}.
    ex_domains = [3, 3, 3, 3]
    a1 = ((0, 0), (1, 0))
    a2 = ((1, 1), (2, 0))
    a3 = ((0, 1), (2, 1))
    a4 = ((1, 2), (3, 0))

    ex_profiles: list[tuple[str, list[tuple[tuple[tuple[int, int], ...], tuple[int | None, ...]]]]] = [
        ("ex422_all_concave", [(a1, (0, 5, 1)), (a2, (2, 6, 0)), (a3, (1, 7, 2)), (a4, (0, 4, 0))]),
        ("ex422_all_EQ", [(a1, (0, INF, 2)), (a2, (3, INF, 0)), (a3, (1, INF, 1)), (a4, (2, INF, 0))]),
        ("ex422_nonmon_OR", [(a1, (INF, 5, 1)), (a2, (INF, 4, 0)), (a3, (0, 6, 1)), (a4, (2, INF, 0))]),
        (
            "ex422_mixed_all6",
            [
                (a1, (INF, 3, INF)),
                (a2, (1, 4, INF)),
                (a3, (INF, 6, 1)),
                (a4, (0, 5, 2)),
                (((0, 2),), (1, 4)),
                (((3, 1),), (2, 0)),
            ],
        ),
        (
            "ex422_with_unary_and_dup",
            [
                (a1, (2, 6, 1)),
                (a1, (1, 3, 0)),
                (a2, (0, INF, 2)),
                (a3, (4, 1, 5)),
                (a4, (INF, 5, 2)),
                (((2, 2),), (0, 3)),
                (((3, 2),), (5, 1)),
            ],
        ),
        ("ex422_infeasible", [(a1, (INF, 1, INF)), (a2, (INF, 1, INF)), (a3, (0, INF, 0)), (a4, (INF, INF, 0))]),
    ]

    for name, cons in ex_profiles:
        # Note: for ex422, |V(H)| <= 20, so check_doubled only when nT <= 24?
        # Wait: ex422 has N=12, 4 pairs + 4 uncovered leaves -> nH <= 4 + 4 + 12 = 20 -> nT <= 40.
        # Exact bitmask DP on H runs on nH <= 20 instantly; for doubled H_tilde check,
        # also run a small trimmed profile with nT <= 22 below!
        verify_instance_exact(name, ex_domains, cons, check_doubled=False)

    # Also verify exact doubled MWPM on Example 4.22 when forcing uncovered ports inactive
    # (so |V(H)| <= 11, |V(H_tilde)| <= 22 -> full exact bitmask DP on H_tilde!).
    ex422_small_T_cons: list[tuple[tuple[tuple[int, int], ...], tuple[int | None, ...]]] = [
        (a1, (0, 5, 1)),
        (a2, (2, INF, 0)),
        (a3, (INF, 4, INF)),
        (a4, (1, 3, INF)),
        (((0, 2),), (0, INF)),
        (((2, 2),), (0, INF)),
        (((3, 1),), (0, INF)),
        (((3, 2),), (0, INF)),
    ]
    opt_ex_t, nH_ex, nT_ex = verify_instance_exact(
        "ex422_full_H_tilde_dp", ex_domains, ex422_small_T_cons, check_doubled=True
    )
    assert opt_ex_t == 7 and nT_ex == nH_ex + nH_ex and nH_ex > 0

    # 12 explicit boundary and edge-case tests
    edge_cases: list[tuple[str, list[int], list[tuple[tuple[tuple[int, int], ...], tuple[int | None, ...]]], bool]] = [
        ("edge01_zero_vars", [], [((), (7,)), ((), (3,))], True),
        ("edge02_empty_domain", [2, 0, 2], [], True),
        (
            "edge03_small_N3_overlap_1var",
            [3],
            [(((0, 0), (0, 1)), (5, 1)), (((0, 1), (0, 2)), (4, 0))],
            True,
        ),
        (
            "edge04_small_N3_overlap_2var",
            [2, 1],
            [(((0, 0), (1, 0)), (1, 6, 0)), (((0, 1), (1, 0)), (2, 7, 1))],
            True,
        ),
        (
            "edge05_small_N3_overlap_3var",
            [1, 1, 1],
            [(((0, 0), (1, 0)), (0, 5, 2)), (((1, 0), (2, 0)), (1, 6, 3))],
            True,
        ),
        (
            "edge06_dup_merge_to_EQ",
            [2, 2],
            [(((0, 0), (1, 0)), (1, 5, 2)), (((1, 0), (0, 0)), (3, INF, 1))],
            True,
        ),
        (
            "edge07_dup_merge_to_inf",
            [2, 2],
            [(((0, 0), (1, 0)), (1, INF, INF)), (((0, 0), (1, 0)), (INF, INF, 2))],
            True,
        ),
        (
            "edge08_same_var_pairs_all4",
            [4, 2],
            [
                (((0, 0), (0, 1)), (4, 1)),
                (((0, 2), (0, 3)), (2, INF)),
                (((1, 0), (1, 1)), (INF, 3)),
            ],
            True,
        ),
        (
            "edge09_empty_set_fin_and_inf",
            [2, 2],
            [((), (5,)), (((0, 0), (1, 0)), (0, 4, 1))],
            True,
        ),
        (
            "edge10_empty_set_inf",
            [2, 2],
            [((), (INF,)), (((0, 0), (1, 0)), (0, 4, 1))],
            True,
        ),
        (
            "edge11_domain4_and_parallel_var_pairs",
            [4, 4],
            [
                (((0, 0), (1, 0)), (0, 5, 1)),
                (((0, 1), (1, 1)), (2, INF, 0)),
                (((0, 2), (1, 2)), (INF, 4, INF)),
                (((0, 3), (1, 3)), (1, 3, INF)),
            ],
            False,  # nH=14, nT=28 -> check H DP exact; simplicity checks parallel edges on (0,1)!
        ),
        (
            "edge12_cascading_propagation",
            [2, 2, 2],
            [
                (((0, 0), (1, 0)), (2, INF, INF)),  # forbids (0,0) and (1,0) -> forces (0,1),(1,1)
                (((1, 1), (2, 0)), (0, INF, 3)),  # since (1,1) forced, forces (2,0)
                (((0, 1), (2, 1)), (1, 5, 0)),  # (0,1) active, (2,1) inactive -> singleton
                (((2, 0),), (0, 4)),
            ],
            True,
        ),
    ]
    for name, doms, cons, chk_T in edge_cases:
        verify_instance_exact(name, doms, cons, check_doubled=chk_T)

    print(
        f"SUITE2 PASS: Cooper-Zivny Example 4.22 ({len(ex_profiles)} profiles + full H_tilde DP) "
        f"and {len(edge_cases)} boundary/edge cases verified exactly"
    )


# ---------------------------------------------------------------------------
# Suite 3: Deterministic 300-instance random stress test (Lemmas 1-4)
# ---------------------------------------------------------------------------


def gen_random_triple(state: list[int]) -> tuple[int | None, int | None, int | None]:
    kind = rand_below(state, 10)
    if kind in (0, 1, 2):
        # Strictly concave (heavy weight to stress non-convex Case 8b)
        c0 = rand_int(state, 0, 8)
        c2 = rand_int(state, 0, 8)
        # Ensure 2*c1 > c0 + c2
        c1 = ((c0 + c2) >> 1) + rand_int(state, 1, 6)
        return (c0, c1, c2)
    if kind == 3:
        # Convex (including delta == 0)
        c1 = rand_int(state, 0, 6)
        d_left = rand_int(state, -3, 4)
        d_right = d_left + rand_int(state, 0, 5)
        return (c1 - d_left, c1, c1 + d_right)
    if kind == 4:
        return (rand_int(state, 0, 7), INF, rand_int(state, 0, 7))  # EQ
    if kind == 5:
        return (INF, rand_int(state, 0, 7), rand_int(state, 0, 7))  # OR (incl c2 < c1)
    if kind == 6:
        return (INF, rand_int(state, 0, 7), INF)  # NEQ
    if kind == 7:
        return (rand_int(state, 0, 7), rand_int(state, 0, 7), INF)  # NAND
    if kind == 8:
        return (rand_int(state, 0, 7), INF, INF)  # force 0
    return (INF, INF, rand_int(state, 0, 7))  # force 2


def run_suite_3_stress() -> None:
    state = [0xC00E2012]
    n_trials = 300
    finite_cnt = 0
    infeas_cnt = 0
    doubled_dp_cnt = 0
    concave_pairs_seen = 0

    for t in range(n_trials):
        n = rand_int(state, 2, 5)
        domains = [rand_int(state, 1, 3) for _ in range(n)]
        # Keep N <= 10 so exact bitmask DP on H (nH <= 18) is instantaneous
        while sum(domains) > 10:
            u = rand_below(state, n)
            if domains[u] > 1:
                domains[u] -= 1
        N = sum(domains)
        if N < 4:
            domains[0] += 4 - N
            N = sum(domains)

        # Build pairwise-disjoint size-2 sets by shuffling all ports
        ports = [(u, a) for u, d in enumerate(domains) for a in range(d)]
        for i in range(len(ports) - 1, 0, -1):
            j = rand_below(state, i + 1)
            ports[i], ports[j] = ports[j], ports[i]

        constraints: list[tuple[tuple[tuple[int, int], ...], tuple[int | None, ...]]] = []
        idx = 0
        while idx + 1 < len(ports):
            if rand_below(state, 5) < 4:
                p, q = ports[idx], ports[idx + 1]
                if p[0] == q[0]:
                    # Same-variable pair (s_i = 1)
                    g2: tuple[int | None, int | None] = (
                        rand_int(state, 0, 6) if rand_below(state, 6) > 0 else INF,
                        rand_int(state, 0, 6) if rand_below(state, 6) > 0 else INF,
                    )
                    constraints.append(((p, q), g2))
                else:
                    g3 = gen_random_triple(state)
                    if g3[0] is not None and g3[1] is not None and g3[2] is not None:
                        if g3[0] + g3[2] - g3[1] - g3[1] < 0:
                            concave_pairs_seen += 1
                    constraints.append(((p, q), g3))
                    # Occasionally add a duplicate of the exact same size-2 set
                    if rand_below(state, 7) == 0:
                        constraints.append(((q, p), gen_random_triple(state)))
                idx += 2
            else:
                idx += 1

        # Add 0..4 random singleton unary constraints and occasional empty set
        for _ in range(rand_below(state, 5)):
            p = ports[rand_below(state, len(ports))]
            c0 = rand_int(state, 0, 5) if rand_below(state, 12) > 0 else INF
            c1 = rand_int(state, 0, 5) if rand_below(state, 10) > 0 else INF
            constraints.append(((p,), (c0, c1)))
        if rand_below(state, 6) == 0:
            constraints.append(((), (rand_int(state, 0, 5),)))

        # Decide whether H_tilde is small enough for exact doubled bitmask DP (nT <= 20)
        built_preview = normalize_and_build_H(domains, constraints)
        do_doubled = built_preview["mode"] == "matching" and int(built_preview["nH"]) <= 10  # type: ignore[arg-type]
        opt, _, _ = verify_instance_exact(
            f"stress_{t}", domains, constraints, check_doubled=do_doubled
        )
        if opt is None:
            infeas_cnt += 1
        else:
            finite_cnt += 1
        if do_doubled:
            doubled_dp_cnt += 1

    assert finite_cnt > 100 and infeas_cnt > 20 and doubled_dp_cnt > 40 and concave_pairs_seen > 150
    print(
        f"SUITE3 PASS: {n_trials}/{n_trials} random cross-free non-convex instances exact "
        f"(finite={finite_cnt}, inf={infeas_cnt}, full_H_tilde_DP={doubled_dp_cnt}, "
        f"strictly_concave_pairs={concave_pairs_seen})"
    )


# ---------------------------------------------------------------------------
# Suite 4: Non-planar 3-regular Petersen graph (domain 3, ALL 6 gadgets)
#   - Exhaustive 3^10 = 59,049 VCSP brute force
#   - Pure-integer Edmonds primal-dual blossom optimality certificate on H_tilde
#   - Pure-integer half-integral 2-matching certifying strict LP integrality gap
# ---------------------------------------------------------------------------


def run_suite_4_petersen_blossom() -> None:
    domains = [3] * 10
    outer_costs: list[tuple[int | None, int | None, int | None]] = [
        (4, 6, 0),  # strictly concave (delta = -8)
        (4, INF, 0),  # EQ
        (4, 6, 0),  # strictly concave
        (4, 6, 0),  # strictly concave
        (4, INF, 0),  # EQ
    ]
    spoke_costs: list[tuple[int | None, int | None, int | None]] = [
        (0, 2, INF),  # NAND
        (0, 5, 2),  # strictly concave (delta = -8)
        (0, 1, 6),  # convex (delta = +4)
        (INF, 8, INF),  # NEQ
        (0, INF, 4),  # EQ
    ]
    inner_costs: list[tuple[int | None, int | None, int | None]] = [
        (4, 6, 0),  # strictly concave
        (4, INF, 0),  # EQ
        (INF, 7, 0),  # OR with c2 < c1
        (4, 6, 0),  # strictly concave
        (4, INF, 0),  # EQ
    ]
    unary = [
        (12, 0, 0),
        (12, 0, 0),
        (12, 0, 0),
        (12, 0, 0),
        (12, 0, 0),
        (12, 0, 0),
        (12, 0, 0),
        (12, 0, 0),
        (1, 0, 0),
        (12, 0, 0),
    ]

    constraints: list[tuple[tuple[tuple[int, int], ...], tuple[int | None, ...]]] = []
    # Outer 5-cycle: (i, 1) -- ((i+1) mod 5, 2)
    outer_next = (1, 2, 3, 4, 0)
    for i in range(5):
        constraints.append((((i, 1), (outer_next[i], 2)), outer_costs[i]))
    # Spokes: (i, 0) -- (5+i, 0)
    for i in range(5):
        constraints.append((((i, 0), (5 + i, 0)), spoke_costs[i]))
    # Inner 5-star: (5+i, 1) -- (5+(i+2) mod 5, 2)
    star_next = (7, 8, 9, 5, 6)
    for i in range(5):
        constraints.append((((5 + i, 1), (star_next[i], 2)), inner_costs[i]))
    # Port unary costs
    for u in range(10):
        for a in range(3):
            if unary[u][a] != 0:
                constraints.append((((u, a),), (0, unary[u][a])))

    assert is_cross_free(domains, constraints)

    # 1. Exhaustive brute force over all 3^10 = 59,049 assignments
    opt_bf, best_x, feas_cnt = brute_force_vcsp(domains, constraints)
    assert opt_bf == 44 and feas_cnt == 700 and best_x is not None

    # 2. Build H and H_tilde via our reduction
    built = normalize_and_build_H(domains, constraints)
    assert built["mode"] == "matching"
    nH = int(built["nH"])  # type: ignore[arg-type]
    U: set[int] = built["U"]  # type: ignore[assignment]
    O: set[int] = built["O"]  # type: ignore[assignment]
    edges_H: list[tuple[int, int, int]] = built["edges_H"]  # type: ignore[assignment]
    K = int(built["K"])  # type: ignore[arg-type]
    port_edge_map: dict[tuple[int, int], int] = built["port_edge_map"]  # type: ignore[assignment]
    assert nH == 40 and len(U) == 22 and len(O) == 18 and len(edges_H) == 45 and K == 83
    assert_simple_graph(nH, edges_H)

    nT, edges_T = build_doubled_H(nH, O, edges_H)
    assert nT == 80 and len(edges_T) == 108
    assert_simple_graph(nT, edges_T)
    edge_weight: dict[tuple[int, int], int] = {}
    for u, v, w in edges_T:
        key = (u, v) if u < v else (v, u)
        edge_weight[key] = w

    # 3. Verify embedded optimal perfect matching M* of H_tilde
    m_star: list[tuple[int, int]] = [
        (0, 18), (1, 12), (2, 13), (3, 16), (4, 19),
        (5, 29), (6, 38), (7, 33), (8, 26), (9, 39),
        (10, 11), (14, 15), (17, 57), (20, 60), (21, 22),
        (23, 63), (24, 64), (25, 65), (27, 28), (30, 70),
        (31, 32), (34, 74), (35, 75), (36, 37), (40, 58),
        (41, 52), (42, 53), (43, 56), (44, 59), (45, 69),
        (46, 78), (47, 73), (48, 66), (49, 79), (50, 51),
        (54, 55), (61, 62), (67, 68), (71, 72), (76, 77),
    ]
    assert len(m_star) == nH
    covered: set[int] = set()
    w_m_star = 0
    for u, v in m_star:
        key = (u, v) if u < v else (v, u)
        assert key in edge_weight, f"Matching edge {key} not in E(H_tilde)"
        assert u not in covered and v not in covered, f"Vertex covered twice in M*"
        covered.add(u)
        covered.add(v)
        w_m_star += edge_weight[key]
    assert len(covered) == nT
    assert w_m_star == -78
    assert K + K + w_m_star == opt_bf + opt_bf

    # Decode VCSP assignment directly from M* restricted to copy 1 (H^(1))
    x_rec = decode_vcsp_from_matching(10, m_star, port_edge_map, copy_limit=nH)
    assert eval_vcsp_assignment(constraints, x_rec) == opt_bf

    # 4. Pure-integer Edmonds primal-dual blossom optimality certificate (scale = 1):
    #    For every perfect matching M of H_tilde:
    #      w(M) >= sum_v y[v] + sum_{B in blossoms} z[B]
    #    provided every |B| is odd, z[B] >= 0, and every edge e={u,v} satisfies
    #      y[u] + y[v] + sum_{B: |e cap B|=1} z[B] <= w(e).
    y_half = [
        -2, -2, -2, -2, -2, 2, 3, -7, -9, -7,
        -4, -4, 2, 2, -4, -4, -4, -4, 2, 2,
        0, -8, 0, 0, 0, 0, 10, -23, 23, -8,
        0, -5, 9, 7, 0, 0, -8, 0, -3, 7,
    ]
    y_dual = y_half + y_half
    b1 = frozenset((0, 1, 2, 3, 4, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19))
    b2 = frozenset(v + nH for v in b1)
    blossoms = [(b1, 4), (b2, 4)]

    for B, zB in blossoms:
        assert (len(B) & 1) == 1 and len(B) >= 3, "Blossom must have odd size >= 3"
        assert zB > 0
    for u, v, w in edges_T:
        lhs = y_dual[u] + y_dual[v]
        for B, zB in blossoms:
            if (u in B) != (v in B):
                lhs += zB
        assert lhs <= w, f"Dual infeasibility on edge ({u},{v}): {lhs} > {w}"
    dual_obj = sum(y_dual) + sum(zB for _, zB in blossoms)
    assert dual_obj == w_m_star == -78

    # 5. Pure-integer half-integral 2-matching certifying strict LP integrality gap = 8
    #    (scaled by 2: every vertex has sum_{e in delta(v)} x2[e] == 2, x2[e] in {0,1,2})
    x2_support: list[tuple[int, int, int]] = [
        (0, 10, 1), (40, 50, 1), (1, 11, 1), (41, 51, 1), (10, 11, 1), (50, 51, 1),
        (1, 12, 1), (41, 52, 1), (2, 13, 1), (42, 53, 1), (12, 13, 1), (52, 53, 1),
        (2, 14, 1), (42, 54, 1), (3, 15, 1), (43, 55, 1), (14, 15, 1), (54, 55, 1),
        (3, 16, 1), (43, 56, 1), (4, 17, 1), (44, 57, 1), (16, 17, 1), (56, 57, 1),
        (0, 18, 1), (40, 58, 1), (4, 19, 1), (44, 59, 1), (18, 19, 1), (58, 59, 1),
        (21, 22, 2), (61, 62, 2), (8, 26, 2), (48, 66, 2), (27, 28, 2), (67, 68, 2),
        (5, 29, 2), (45, 69, 2), (31, 32, 2), (71, 72, 2), (7, 33, 2), (47, 73, 2),
        (36, 37, 2), (76, 77, 2), (6, 38, 2), (46, 78, 2), (9, 39, 2), (49, 79, 2),
        (20, 60, 2), (23, 63, 2), (24, 64, 2), (25, 65, 2), (30, 70, 2), (34, 74, 2),
        (35, 75, 2),
    ]
    deg2 = [0] * nT
    frac_obj_x2 = 0
    for u, v, mult in x2_support:
        key = (u, v) if u < v else (v, u)
        assert key in edge_weight and mult in (1, 2)
        deg2[u] += mult
        deg2[v] += mult
        frac_obj_x2 += mult * edge_weight[key]
    assert all(d == 2 for d in deg2)
    assert frac_obj_x2 == -172 and (w_m_star + w_m_star) - frac_obj_x2 == 16

    print(
        "SUITE4 PASS: Petersen 3-regular domain-3 ALL-6 instance exact "
        f"(bf=44 across 59049 assignments [feas=700], H_tilde MWPM=-78 == blossom dual=-78 "
        f"with 2 odd-15 blossoms z=4, strict 2-matching LP gap=8)"
    )


# ---------------------------------------------------------------------------
# Suite 5: Negative & mutation controls (must catch broken gadgets/inputs)
# ---------------------------------------------------------------------------


def run_suite_5_negative_controls() -> None:
    # 1. Routing strictly concave (4, 6, 0) through convex Case 8a gadget must fail
    bad_concave, _, _ = eval_gadget_truth_table(0, 0, 4, 6, 0, force_convex_bug=True)
    # Convex gadget picks cheaper edge (c2-c1 = -6) at state (1,0), yielding 4 + (-6) = -2 != 6
    assert bad_concave[(1, 0)] == -2 and bad_concave[(1, 0)] != 6

    # 2. Making w_e optional in non-monotone OR (inf, 7, 0) must fail at (0,0) and (1,0)
    bad_or, _, _ = eval_gadget_truth_table(0, 0, INF, 7, 0, or_optional_w_bug=True)
    assert bad_or[(0, 0)] == 7 and bad_or[(1, 0)] == 0  # expected INF and 7

    # 3. Making p_e, q_e optional in EQ (4, inf, 0) must fail at (1,0)
    bad_eq, _, _ = eval_gadget_truth_table(0, 0, 4, INF, 0, eq_optional_pq_bug=True)
    assert bad_eq[(1, 0)] == 0  # expected INF

    # 4. Overlapping size-2 sets when N >= 4 must be rejected as non-cross-free
    non_cf_domains = [2, 2]
    non_cf_cons: list[tuple[tuple[tuple[int, int], ...], tuple[int | None, ...]]] = [
        (((0, 0), (1, 0)), (0, 5, 1)),
        (((0, 0), (1, 1)), (0, 5, 1)),
    ]
    assert not is_cross_free(non_cf_domains, non_cf_cons)
    caught = False
    try:
        normalize_and_build_H(non_cf_domains, non_cf_cons)
    except ValueError:
        caught = True
    assert caught

    print("SUITE5 PASS: all 4 negative/mutation controls caught expected failures")


def main() -> None:
    run_suite_0_ast_audit()
    run_suite_1_gadgets()
    run_suite_2_ex422_and_edges()
    run_suite_3_stress()
    run_suite_4_petersen_blossom()
    run_suite_5_negative_controls()
    print("ALL VERIFICATION SUITES PASSED")


if __name__ == "__main__":
    main()
