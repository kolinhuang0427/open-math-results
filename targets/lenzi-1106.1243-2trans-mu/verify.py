r"""Exact zero-float verifier for targets/lenzi-1106.1243-2trans-mu.

Verifies:
1. Theorem 1: For d = 2..12, M_d (3d+1 vertices) is acyclic (wellfounded),
   2-transitive (every reachable pair at exact BFS distance <= 2), separates
   u_d (models E(P U Q)) from v_d (does not), and satisfies u_k ~_{k-1} v_k.
2. Theorem 3 (hub construction G' = G U {h}): 2-transitivity and exact
   preservation of mu-calculus formulas (Sigma_1, Pi_1, Sigma_2, Pi_2, Sigma_3)
   on 8 diverse finite directed graphs.
3. Theorem 2 helpers: dependency-DAG priority assignment prio(X) and +2-shifted
   prio'(X) = prio(X) + 2 bounds, injectivity and lower bound n(v) >= |v| + 2
   for all v in {0,1}^{<=8}, exact finite-depth contraction
   G_phi(T) =_{K+1} G_phi(T') for T =_K T' (including depth 0 via
   phi_0 = phi /\ (P \/ ~P)) on a Sigma_2 formula, and exact Zielonka parity-game
   semantic regression tests confirming G_phi(T) agrees with T', eps |= phi
   under shift=2 (including regression confirming shift=0 fails on
   phi = nu X. <>(~P /\ <> X), while shift=2 passes on it, on dual
   mu X. [](~P \/ [] X), on mu X. <>(~P /\ <> X), on nu X. [](~P \/ [] X),
   and on a Pi_2 formula forced through the hub spine).
"""

from __future__ import annotations

from collections import deque
from typing import Any


# ---------------------------------------------------------------------------
# Graph helpers
# ---------------------------------------------------------------------------

def bfs_distances(nodes: list[Any], edges: dict[Any, set[Any]], src: Any) -> dict[Any, int]:
    """Exact shortest positive-length path distances from src (allows self-reach)."""
    dist: dict[Any, int] = {}
    q: deque[tuple[Any, int]] = deque()
    for nxt in sorted(edges[src], key=str):
        if nxt not in dist:
            dist[nxt] = 1
            q.append((nxt, 1))
    while q:
        cur, d = q.popleft()
        for nxt in sorted(edges[cur], key=str):
            if nxt not in dist:
                dist[nxt] = d + 1
                q.append((nxt, d + 1))
    return dist


def check_2_transitive(nodes: list[Any], edges: dict[Any, set[Any]]) -> None:
    """Assert every pair (x, y) with a positive path has a path of length <= 2."""
    for x in nodes:
        dmap = bfs_distances(nodes, edges, x)
        for y, dist in dmap.items():
            assert dist <= 2, f"Not 2-transitive: {x} -> {y} has shortest distance {dist}"


def check_acyclic(nodes: list[Any], edges: dict[Any, set[Any]]) -> None:
    """Assert the directed graph has no cycle (equivalent to wellfounded if finite)."""
    indeg = {x: 0 for x in nodes}
    for x in nodes:
        for y in edges[x]:
            indeg[y] += 1
    q = deque(x for x in nodes if indeg[x] == 0)
    seen = 0
    while q:
        cur = q.popleft()
        seen += 1
        for nxt in edges[cur]:
            indeg[nxt] -= 1
            if indeg[nxt] == 0:
                q.append(nxt)
    assert seen == len(nodes), "Graph contains a cycle"


# ---------------------------------------------------------------------------
# Theorem 1: M_d models and m-bisimilarity
# ---------------------------------------------------------------------------

def build_md(d: int) -> tuple[list[str], dict[str, set[str]], dict[str, set[str]]]:
    nodes = (
        [f"u{i}" for i in range(d + 1)]
        + [f"v{i}" for i in range(d + 1)]
        + [f"h{i}" for i in range(2, d + 1)]
    )
    edges: dict[str, set[str]] = {x: set() for x in nodes}
    val: dict[str, set[str]] = {
        "P": {f"u{i}" for i in range(1, d + 1)} | {f"v{i}" for i in range(1, d + 1)},
        "Q": {"u0"},
    }
    for i in range(1, d + 1):
        edges[f"u{i}"].add(f"u{i - 1}")
        edges[f"v{i}"].add(f"v{i - 1}")
    for i in range(2, d + 1):
        edges[f"u{i}"].add(f"h{i}")
        edges[f"v{i}"].add(f"h{i}")
        for j in range(i - 1):  # 0 <= j <= i - 2
            edges[f"h{i}"].add(f"u{j}")
            edges[f"h{i}"].add(f"v{j}")
        for j in range(2, i):  # 2 <= j <= i - 1
            edges[f"h{i}"].add(f"h{j}")
    return nodes, edges, val


def compute_bisim_layers(
    nodes: list[str],
    edges: dict[str, set[str]],
    val: dict[str, set[str]],
    max_m: int,
) -> list[set[tuple[str, str]]]:
    """Return bisim[m] = {(x, y) : x <-> _m y} for m = 0..max_m."""
    atoms = sorted(val.keys())
    sig = {x: tuple(x in val[a] for a in atoms) for x in nodes}
    b0 = {(x, y) for x in nodes for y in nodes if sig[x] == sig[y]}
    layers = [b0]
    for _ in range(max_m):
        prev = layers[-1]
        cur = set()
        for x in nodes:
            for y in nodes:
                if sig[x] != sig[y]:
                    continue
                ok1 = all(any((sx, sy) in prev for sy in edges[y]) for sx in edges[x])
                ok2 = all(any((sx, sy) in prev for sx in edges[x]) for sy in edges[y])
                if ok1 and ok2:
                    cur.add((x, y))
        layers.append(cur)
    return layers


# ---------------------------------------------------------------------------
# Mu-calculus AST, evaluator, relativizer, priority assignment
# ---------------------------------------------------------------------------
# Node forms:
#   ("atom", name)
#   ("neg_atom", name)
#   ("var", name)
#   ("or", f1, f2)
#   ("and", f1, f2)
#   ("dia", f)
#   ("box", f)
#   ("mu", var, body)
#   ("nu", var, body)

def eval_mu(
    f: tuple[Any, ...],
    nodes: list[Any],
    edges: dict[Any, set[Any]],
    val: dict[str, set[Any]],
    env: dict[str, set[Any]],
) -> set[Any]:
    tag = f[0]
    all_nodes = set(nodes)
    if tag == "atom":
        return set(val.get(f[1], set()))
    if tag == "neg_atom":
        return all_nodes - val.get(f[1], set())
    if tag == "var":
        return set(env[f[1]])
    if tag == "or":
        return eval_mu(f[1], nodes, edges, val, env) | eval_mu(f[2], nodes, edges, val, env)
    if tag == "and":
        return eval_mu(f[1], nodes, edges, val, env) & eval_mu(f[2], nodes, edges, val, env)
    if tag == "dia":
        sub = eval_mu(f[1], nodes, edges, val, env)
        return {x for x in nodes if edges[x] & sub}
    if tag == "box":
        sub = eval_mu(f[1], nodes, edges, val, env)
        return {x for x in nodes if edges[x] <= sub}
    if tag == "mu":
        xvar, body = f[1], f[2]
        cur: set[Any] = set()
        while True:
            nxt = eval_mu(body, nodes, edges, val, {**env, xvar: cur})
            if nxt == cur:
                return cur
            cur = nxt
    if tag == "nu":
        xvar, body = f[1], f[2]
        cur = set(all_nodes)
        while True:
            nxt = eval_mu(body, nodes, edges, val, {**env, xvar: cur})
            if nxt == cur:
                return cur
            cur = nxt
    raise ValueError(f"Unknown tag: {tag}")


def relativize(f: tuple[Any, ...], p_atom: str = "P") -> tuple[Any, ...]:
    tag = f[0]
    if tag in ("atom", "neg_atom", "var"):
        return f
    if tag in ("or", "and"):
        return (tag, relativize(f[1], p_atom), relativize(f[2], p_atom))
    if tag == "dia":
        return ("dia", ("and", ("atom", p_atom), relativize(f[1], p_atom)))
    if tag == "box":
        return ("box", ("or", ("neg_atom", p_atom), relativize(f[1], p_atom)))
    if tag in ("mu", "nu"):
        return (tag, f[1], relativize(f[2], p_atom))
    raise ValueError(f"Unknown tag: {tag}")


def free_vars(f: tuple[Any, ...]) -> set[str]:
    tag = f[0]
    if tag in ("atom", "neg_atom"):
        return set()
    if tag == "var":
        return {f[1]}
    if tag in ("or", "and"):
        return free_vars(f[1]) | free_vars(f[2])
    if tag in ("dia", "box"):
        return free_vars(f[1])
    if tag in ("mu", "nu"):
        return free_vars(f[2]) - {f[1]}
    raise ValueError(f"Unknown tag: {tag}")


def compute_priorities(f: tuple[Any, ...], shift: int = 0) -> dict[str, int]:
    """Compute dependency-DAG prio(X) + shift assuming unique variable bindings."""
    binders: dict[str, tuple[str, tuple[Any, ...]]] = {}

    def collect(node: tuple[Any, ...]) -> None:
        tag = node[0]
        if tag in ("or", "and"):
            collect(node[1])
            collect(node[2])
        elif tag in ("dia", "box"):
            collect(node[1])
        elif tag in ("mu", "nu"):
            v, body = node[1], node[2]
            assert v not in binders, f"Duplicate binder {v}"
            binders[v] = (tag, body)
            collect(body)

    collect(f)
    fvs = {v: free_vars(body) for v, (_, body) in binders.items()}
    inner_vars: dict[str, list[str]] = {}
    for v, (_, body) in binders.items():
        found: list[str] = []

        def find_inner(node: tuple[Any, ...]) -> None:
            t = node[0]
            if t in ("or", "and"):
                find_inner(node[1])
                find_inner(node[2])
            elif t in ("dia", "box"):
                find_inner(node[1])
            elif t in ("mu", "nu"):
                found.append(node[1])
                find_inner(node[2])

        find_inner(body)
        inner_vars[v] = found

    memo: dict[str, int] = {}

    def prio(v: str) -> int:
        if v in memo:
            return memo[v]
        sv, _ = binders[v]
        best = 0 if sv == "nu" else 1
        for z in inner_vars[v]:
            if v in fvs[z]:
                sz, _ = binders[z]
                cand = prio(z) + (1 if sz != sv else 0)
                if cand > best:
                    best = cand
        memo[v] = best
        return best

    for v in binders:
        prio(v)
    return {v: p + shift for v, p in memo.items()}


def verify_theorem_1() -> None:
    phi = ("mu", "X", ("or", ("atom", "Q"), ("and", ("atom", "P"), ("dia", ("var", "X")))))
    for d in range(2, 13):
        nodes, edges, val = build_md(d)
        assert len(nodes) == 3 * d + 1
        check_acyclic(nodes, edges)
        check_2_transitive(nodes, edges)
        sat = eval_mu(phi, nodes, edges, val, {})
        expected = {f"u{i}" for i in range(d + 1)}
        assert sat == expected, (d, sat, expected)
        layers = compute_bisim_layers(nodes, edges, val, d - 1)
        for k in range(1, d + 1):
            assert (f"u{k}", f"v{k}") in layers[k - 1], (d, k)
        # Also confirm separation happens at depth d.
        layers_d = compute_bisim_layers(nodes, edges, val, d)
        assert (f"u{d}", f"v{d}") not in layers_d[d], d


def verify_hub_reduction() -> None:
    graphs = [
        # (nodes, edge_list, val_a, val_b)
        ([0, 1, 2, 3], [(0, 1), (1, 2), (2, 3)], {3}, {1, 2}),
        ([0, 1, 2], [(0, 1), (1, 2), (2, 0)], {0}, {1}),
        ([0, 1], [(0, 0), (0, 1), (1, 1)], {1}, {0}),
        ([0, 1, 2, 3], [(0, 1), (2, 3)], {1, 3}, {0, 2}),
        ([0, 1, 2, 3, 4], [(0, 1), (0, 2), (1, 3), (2, 3), (3, 4)], {4}, {1, 3}),
        ([0, 1, 2], [], {0}, {1}),
        ([0, 1, 2, 3], [(0, 1), (1, 2), (2, 1), (2, 3), (3, 0)], {0, 2}, {1, 3}),
        ([0, 1, 2], [(i, j) for i in range(3) for j in range(3) if i != j], {0}, {0, 1}),
    ]
    formulas = [
        # Sigma_1: EF a
        ("mu", "X", ("or", ("atom", "a"), ("dia", ("var", "X")))),
        # Pi_1: AG b
        ("nu", "X", ("and", ("atom", "b"), ("box", ("var", "X")))),
        # Sigma_2: GF a (via mu-nu: eventually always b or a)
        ("mu", "X", ("or", ("nu", "Y", ("and", ("atom", "b"), ("box", ("var", "Y")))), ("dia", ("var", "X")))),
        # Pi_2: infinitely often a on some path (nu X. mu Y. (a /\ <> X) \/ <> Y)
        ("nu", "X", ("mu", "Y", ("or", ("and", ("atom", "a"), ("dia", ("var", "X"))), ("dia", ("var", "Y"))))),
        # Sigma_3: mu Z. nu X. mu Y. (a /\ <> X) \/ (b /\ <> Y) \/ [] Z
        (
            "mu",
            "Z",
            (
                "nu",
                "X",
                (
                    "mu",
                    "Y",
                    (
                        "or",
                        ("or", ("and", ("atom", "a"), ("dia", ("var", "X"))), ("and", ("atom", "b"), ("dia", ("var", "Y")))),
                        ("box", ("var", "Z")),
                    ),
                ),
            ),
        ),
    ]
    for gi, (nodes, elist, va, vb) in enumerate(graphs):
        edges: dict[Any, set[Any]] = {v: set() for v in nodes}
        for u, v in elist:
            edges[u].add(v)
        val = {"a": set(va), "b": set(vb)}
        hub = "HUB"
        nodes_p = list(nodes) + [hub]
        edges_p: dict[Any, set[Any]] = {v: set(edges[v]) | {hub} for v in nodes}
        edges_p[hub] = set(nodes)
        val_p = {"a": set(va), "b": set(vb), "P": set(nodes)}
        check_2_transitive(nodes_p, edges_p)
        for fi, f in enumerate(formulas):
            r_orig = eval_mu(f, nodes, edges, val, {})
            r_hub = eval_mu(relativize(f, "P"), nodes_p, edges_p, val_p, {}) & set(nodes)
            assert r_orig == r_hub, (gi, fi, r_orig, r_hub)


# ---------------------------------------------------------------------------
# Theorem 2: prio, n(v), and contraction verification
# ---------------------------------------------------------------------------

def n_map(v: str) -> int:
    """Explicit injective map {0,1}* -> N with n(v) >= |v| + 2."""
    b = 1
    for ch in v:
        b = 2 * b + (1 if ch == "1" else 0)
    return b + 1


def verify_n_map() -> None:
    seen: set[int] = set()
    queue = [""]
    count = 0
    while queue:
        v = queue.pop(0)
        nv = n_map(v)
        assert nv >= len(v) + 2, (v, nv)
        assert nv not in seen, (v, nv)
        seen.add(nv)
        count += 1
        if len(v) < 8:
            queue.append(v + "0")
            queue.append(v + "1")
    assert count == 511


def verify_priorities() -> None:
    # (formula, class_label, max_allowed_prio)
    cases = [
        (("mu", "X", ("or", ("atom", "a"), ("dia", ("var", "X")))), "Sigma1", 1),
        (("nu", "X", ("and", ("atom", "a"), ("box", ("var", "X")))), "Pi1", 0),
        (
            ("mu", "X", ("nu", "Y", ("or", ("and", ("atom", "a"), ("dia", ("var", "X"))), ("dia", ("var", "Y"))))),
            "Sigma2",
            1,
        ),
        (
            ("nu", "X", ("mu", "Y", ("or", ("and", ("atom", "a"), ("dia", ("var", "X"))), ("dia", ("var", "Y"))))),
            "Pi2",
            2,
        ),
        (
            ("mu", "X", ("or", ("nu", "Y", ("and", ("atom", "a"), ("var", "Y"))), ("mu", "Z", ("or", ("var", "X"), ("var", "Z"))))),
            "Sigma2_comp",
            1,
        ),
        (
            ("nu", "X", ("mu", "Y", ("nu", "Z", ("or", ("var", "X"), ("or", ("var", "Y"), ("var", "Z")))))),
            "Pi3",
            2,
        ),
        (
            ("mu", "X", ("nu", "Y", ("mu", "Z", ("nu", "W", ("or", ("var", "X"), ("or", ("var", "Y"), ("or", ("var", "Z"), ("var", "W")))))))),
            "Sigma4",
            3,
        ),
    ]
    for f, label, max_p in cases:
        pm = compute_priorities(f, shift=0)
        pm_shifted = compute_priorities(f, shift=2)
        for v, p in pm.items():
            assert p <= max_p, (label, v, p, max_p)
            assert pm_shifted[v] == p + 2, (label, v, p, pm_shifted[v])
            assert pm_shifted[v] >= 2, (label, v, pm_shifted[v])
        # Also verify parity matches binder sign.
        def check_signs(node: tuple[Any, ...]) -> None:
            t = node[0]
            if t in ("or", "and"):
                check_signs(node[1])
                check_signs(node[2])
            elif t in ("dia", "box"):
                check_signs(node[1])
            elif t in ("mu", "nu"):
                want = 1 if t == "mu" else 0
                assert pm[node[1]] % 2 == want, (label, node[1], pm[node[1]], t)
                assert pm_shifted[node[1]] % 2 == want, (label, node[1], pm_shifted[node[1]], t)
                check_signs(node[2])
        check_signs(f)


def build_contraction_trunc(
    tree_fn: Any,
    phi0: tuple[Any, ...],
    binders: dict[str, tuple[str, tuple[Any, ...]]],
    pmap: dict[str, int],
    max_depth: int,
) -> dict[str, tuple[str, int]]:
    """Compute exact labels of G_phi(T) = I(T, '', phi0) on all positions of length <= max_depth."""
    out: dict[str, tuple[str, int]] = {}
    # Precompute inverse map depth -> v for hub spine.
    inv_n: dict[int, str] = {}
    q = [""]
    while q:
        v = q.pop(0)
        nv = n_map(v)
        if nv <= max_depth:
            inv_n[nv] = v
        if len(v) + 2 <= max_depth:
            q.append(v + "0")
            q.append(v + "1")

    def fill_const(pos: str, lbl: tuple[str, int]) -> None:
        if len(pos) > max_depth:
            return
        out[pos] = lbl
        if len(pos) < max_depth:
            fill_const(pos + "0", lbl)
            fill_const(pos + "1", lbl)

    def fill_spine(pos: str, cur_d: int, spine_lbl: tuple[str, int], sink_lbl: tuple[str, int], chi: tuple[Any, ...]) -> None:
        # pos is spine node z_s at local depth cur_d = s >= 1.
        if len(pos) > max_depth:
            return
        out[pos] = spine_lbl
        if len(pos) == max_depth:
            return
        next_d = cur_d + 1
        if next_d in inv_n:
            fill_I(pos + "0", inv_n[next_d], chi)
        else:
            fill_const(pos + "0", sink_lbl)
        fill_spine(pos + "1", next_d, spine_lbl, sink_lbl, chi)

    def fill_I(pos: str, w: str, psi: tuple[Any, ...]) -> None:
        if len(pos) > max_depth:
            return
        tag = psi[0]
        if tag == "atom":
            a = psi[1]
            if w == "HUB":
                sat = False
            elif a == "P":
                sat = True
            else:
                sat = (tree_fn(w) == a)
            fill_const(pos, ("d", 0) if sat else ("c", 1))
        elif tag == "neg_atom":
            a = psi[1]
            if w == "HUB":
                sat = True
            elif a == "P":
                sat = False
            else:
                sat = (tree_fn(w) != a)
            fill_const(pos, ("d", 0) if sat else ("c", 1))
        elif tag == "var":
            v = psi[1]
            sv, body = binders[v]
            out[pos] = ("c", 0)
            if len(pos) < max_depth:
                fill_I(pos + "0", w, (sv, v, body))
                fill_const(pos + "1", ("c", 0))
        elif tag in ("mu", "nu"):
            v, body = psi[1], psi[2]
            out[pos] = ("c", pmap[v])
            if len(pos) < max_depth:
                fill_I(pos + "0", w, body)
                fill_const(pos + "1", ("c", 0))
        elif tag == "or":
            out[pos] = ("d", 0)
            if len(pos) < max_depth:
                fill_I(pos + "0", w, psi[1])
                fill_I(pos + "1", w, psi[2])
        elif tag == "and":
            out[pos] = ("c", 0)
            if len(pos) < max_depth:
                fill_I(pos + "0", w, psi[1])
                fill_I(pos + "1", w, psi[2])
        elif tag in ("dia", "box"):
            owner = "d" if tag == "dia" else "c"
            sink = ("d", 1) if tag == "dia" else ("c", 0)
            chi = psi[1]
            out[pos] = (owner, 0)
            if len(pos) == max_depth:
                return
            if w != "HUB":
                out[pos + "0"] = (owner, 0)
                out[pos + "1"] = (owner, 0)
                if len(pos) + 1 < max_depth:
                    fill_I(pos + "00", w + "0", chi)
                    fill_I(pos + "01", w + "1", chi)
                    fill_I(pos + "10", "HUB", chi)
                    fill_const(pos + "11", sink)
            else:
                fill_const(pos + "0", sink)
                fill_spine(pos + "1", 1, sink, sink, chi)
        else:
            raise ValueError(tag)

    fill_I("", "", phi0)
    return out


def verify_contraction() -> None:
    # A Sigma_2 formula using mu, nu, dia, box, P, ~P, and atoms (d,0), (c,1).
    phi = (
        "mu",
        "X",
        (
            "nu",
            "Y",
            (
                "or",
                ("and", ("atom", ("d", 0)), ("dia", ("and", ("atom", "P"), ("var", "X")))),
                ("and", ("atom", ("c", 1)), ("box", ("or", ("neg_atom", "P"), ("var", "Y")))),
            ),
        ),
    )
    phi0 = ("and", phi, ("or", ("atom", "P"), ("neg_atom", "P")))
    binders: dict[str, tuple[str, tuple[Any, ...]]] = {}

    def collect(node: tuple[Any, ...]) -> None:
        t = node[0]
        if t in ("or", "and"):
            collect(node[1])
            collect(node[2])
        elif t in ("dia", "box"):
            collect(node[1])
        elif t in ("mu", "nu"):
            binders[node[1]] = (t, node[2])
            collect(node[2])

    collect(phi0)
    pmap = compute_priorities(phi0, shift=2)
    assert pmap == {"X": 3, "Y": 2}, pmap

    # Pairs (T, T') differing first at exact depth j = 0, 1, 2, 3, 4.
    for j in range(5):
        diff_pos = "0" * j

        def t1(u: str) -> tuple[str, int]:
            return ("d", 0) if (len(u) % 2 == 0) else ("c", 1)

        def t2(u: str, dp: str = diff_pos) -> tuple[str, int]:
            if u == dp:
                return ("c", 1) if (len(u) % 2 == 0) else ("d", 0)
            # Also perturb deeper nodes arbitrarily.
            if len(u) > len(dp):
                return ("d", 0) if (u.count("1") % 2 == 0) else ("c", 1)
            return ("d", 0) if (len(u) % 2 == 0) else ("c", 1)

        assert t1(diff_pos) != t2(diff_pos)
        g1 = build_contraction_trunc(t1, phi0, binders, pmap, j)
        g2 = build_contraction_trunc(t2, phi0, binders, pmap, j)
        assert g1 == g2, (j, "Contraction failed at depth <= j")


def _attractor(
    verts: set[Any],
    edges: dict[Any, list[Any]],
    owner: dict[Any, str],
    player: str,
    target: set[Any],
) -> set[Any]:
    attr = set(target)
    changed = True
    while changed:
        changed = False
        for v in verts:
            if v in attr:
                continue
            succs = [u for u in edges[v] if u in verts]
            if owner[v] == player:
                if any(u in attr for u in succs):
                    attr.add(v)
                    changed = True
            else:
                if succs and all(u in attr for u in succs):
                    attr.add(v)
                    changed = True
    return attr


def solve_parity_zielonka(
    verts: set[Any],
    edges: dict[Any, list[Any]],
    owner: dict[Any, str],
    prio: dict[Any, int],
) -> tuple[set[Any], set[Any]]:
    """Exact Zielonka parity-game solver: returns (W_d, W_c); d wins iff max i.o. is even."""
    if not verts:
        return set(), set()
    p_max = max(prio[v] for v in verts)
    pl = "d" if (p_max % 2 == 0) else "c"
    opp = "c" if pl == "d" else "d"
    u_set = {v for v in verts if prio[v] == p_max}
    a_set = _attractor(verts, edges, owner, pl, u_set)
    w_d1, w_c1 = solve_parity_zielonka(verts - a_set, edges, owner, prio)
    w_opp1 = w_c1 if pl == "d" else w_d1
    if not w_opp1:
        return (verts, set()) if pl == "d" else (set(), verts)
    b_set = _attractor(verts, edges, owner, opp, w_opp1)
    w_d2, w_c2 = solve_parity_zielonka(verts - b_set, edges, owner, prio)
    if pl == "d":
        return w_d2, w_c2 | b_set
    return w_d2 | b_set, w_c2


def build_const_tree_game_quotient(
    phi: tuple[Any, ...],
    const_atom: tuple[str, int],
    shift: int,
) -> tuple[set[Any], dict[Any, list[Any]], dict[Any, str], dict[Any, int], Any]:
    """Build exact finite parity-game quotient of G_phi(T) for constant tree T(u) = const_atom."""
    phi0 = ("and", phi, ("or", ("atom", "P"), ("neg_atom", "P")))
    binders: dict[str, tuple[str, tuple[Any, ...]]] = {}

    def collect(node: tuple[Any, ...]) -> None:
        t = node[0]
        if t in ("or", "and"):
            collect(node[1])
            collect(node[2])
        elif t in ("dia", "box"):
            collect(node[1])
        elif t in ("mu", "nu"):
            binders[node[1]] = (t, node[2])
            collect(node[2])

    collect(phi0)
    pmap = compute_priorities(phi0, shift=shift)

    verts: set[Any] = set()
    edges: dict[Any, list[Any]] = {}
    owner: dict[Any, str] = {}
    prio: dict[Any, int] = {}

    def ensure(v: Any, own: str, pr: int) -> None:
        if v not in verts:
            verts.add(v)
            owner[v] = own
            prio[v] = pr
            edges[v] = []

    sink_d0 = ("SINK", "d", 0)
    sink_c1 = ("SINK", "c", 1)
    sink_c0 = ("SINK", "c", 0)
    sink_d1 = ("SINK", "d", 1)
    for sk, own, pr in (
        (sink_d0, "d", 0),
        (sink_c1, "c", 1),
        (sink_c0, "c", 0),
        (sink_d1, "d", 1),
    ):
        ensure(sk, own, pr)
        edges[sk] = [sk]

    queue: deque[tuple[str, tuple[Any, ...]]] = deque([("U", phi0)])
    visited: set[tuple[str, tuple[Any, ...]]] = set()

    while queue:
        w, psi = queue.popleft()
        st = (w, psi)
        if st in visited:
            continue
        visited.add(st)
        tag = psi[0]
        if tag == "atom":
            a = psi[1]
            sat = False if w == "HUB" else (True if a == "P" else (const_atom == a))
            ensure(st, "d", 0)
            edges[st] = [sink_d0 if sat else sink_c1]
        elif tag == "neg_atom":
            a = psi[1]
            sat = True if w == "HUB" else (False if a == "P" else (const_atom != a))
            ensure(st, "d", 0)
            edges[st] = [sink_d0 if sat else sink_c1]
        elif tag == "var":
            v = psi[1]
            sv, body = binders[v]
            target = (w, (sv, v, body))
            ensure(st, "c", 0)
            edges[st] = [target, sink_c0]
            queue.append(target)
        elif tag in ("mu", "nu"):
            v, body = psi[1], psi[2]
            target = (w, body)
            ensure(st, "c", pmap[v])
            edges[st] = [target, sink_c0]
            queue.append(target)
        elif tag == "or":
            t1, t2 = (w, psi[1]), (w, psi[2])
            ensure(st, "d", 0)
            edges[st] = [t1, t2]
            queue.append(t1)
            queue.append(t2)
        elif tag == "and":
            t1, t2 = (w, psi[1]), (w, psi[2])
            ensure(st, "c", 0)
            edges[st] = [t1, t2]
            queue.append(t1)
            queue.append(t2)
        elif tag in ("dia", "box"):
            own = "d" if tag == "dia" else "c"
            sk = sink_d1 if tag == "dia" else sink_c0
            chi = psi[1]
            ensure(st, own, 0)
            if w != "HUB":
                # Depth-2 gadget: both u0 and u1 collapse to ("U", chi) for constant T.
                t_u, t_h = ("U", chi), ("HUB", chi)
                edges[st] = [t_u, t_h, sk]
                queue.append(t_u)
                queue.append(t_h)
            else:
                # Hub spine: every exit to any I(T, v, chi) passes through z_1 (label (own, 1 if dia else 0));
                # remaining on the spine forever matches a self-loop on z_1.
                z1 = ("SPINE_Z1", psi)
                z_pr = 1 if tag == "dia" else 0
                ensure(z1, own, z_pr)
                t_u = ("U", chi)
                edges[st] = [z1, sk]
                edges[z1] = [t_u, z1]
                queue.append(t_u)
        else:
            raise ValueError(tag)

    return verts, edges, owner, prio, ("U", phi0)


def verify_parity_semantics() -> None:
    """Regression test for Claim D: shift=0 clobbers prio(X)=0 at hub spine z_1; shift=2 fixes all."""
    const_atom = ("d", 0)
    # 2-state exact quotient of T' for constant tree T(u) = (d, 0).
    t_nodes = ["U", "HUB"]
    t_edges = {"U": {"U", "HUB"}, "HUB": {"U"}}
    t_val = {"P": {"U"}, const_atom: {"U"}}

    # 1. Counterexample from AUDIT.md: phi1 = nu X. <>(~P /\ <> X) (TRUE at eps in T').
    phi1 = ("nu", "X", ("dia", ("and", ("neg_atom", "P"), ("dia", ("var", "X")))))
    # 2. Dual: phi2 = mu X. [](~P \/ [] X) (FALSE at eps in T').
    phi2 = ("mu", "X", ("box", ("or", ("neg_atom", "P"), ("box", ("var", "X")))))
    # 3. phi3 = mu X. <>(~P /\ <> X) (FALSE at eps in T').
    phi3 = ("mu", "X", ("dia", ("and", ("neg_atom", "P"), ("dia", ("var", "X")))))
    # 4. phi4 = nu X. [](~P \/ [] X) (TRUE at eps in T').
    phi4 = ("nu", "X", ("box", ("or", ("neg_atom", "P"), ("box", ("var", "X")))))
    # 5. Pi_2 formula forced through hub spine inside nu X loop (TRUE at eps in T').
    phi5 = (
        "nu",
        "X",
        (
            "mu",
            "Y",
            (
                "or",
                ("and", ("atom", "P"), ("dia", ("and", ("neg_atom", "P"), ("dia", ("var", "X"))))),
                ("and", ("neg_atom", "P"), ("dia", ("var", "Y"))),
            ),
        ),
    )
    # 6. Confirm on actual build_contraction_trunc tree that nu X is at '0' and z_1 sits at '001011' for phi1.
    phi1_0 = ("and", phi1, ("or", ("atom", "P"), ("neg_atom", "P")))
    b1: dict[str, tuple[str, tuple[Any, ...]]] = {"X": (phi1[0], phi1[2])}
    g_unshifted = build_contraction_trunc(lambda _u: const_atom, phi1_0, b1, compute_priorities(phi1_0, shift=0), 6)
    g_shifted = build_contraction_trunc(lambda _u: const_atom, phi1_0, b1, compute_priorities(phi1_0, shift=2), 6)
    assert g_unshifted["001011"] == ("d", 1) and g_unshifted["0"] == ("c", 0)
    assert g_shifted["001011"] == ("d", 1) and g_shifted["0"] == ("c", 2)

    tests = [
        ("phi1_nu_dia_hub", phi1, True, True),     # shift=0 BUG (must disagree)
        ("phi2_mu_box_hub", phi2, False, False),
        ("phi3_mu_dia_hub", phi3, False, False),
        ("phi4_nu_box_hub", phi4, True, False),
        ("phi5_pi2_hub", phi5, True, False),
    ]
    for name, f, want_truth, expect_shift0_fail in tests:
        truth = "U" in eval_mu(f, t_nodes, t_edges, t_val, {})
        assert truth == want_truth, (name, truth, want_truth)
        v0, e0, o0, p0, root0 = build_const_tree_game_quotient(f, const_atom, shift=0)
        wd0, _ = solve_parity_zielonka(v0, e0, o0, p0)
        if expect_shift0_fail:
            assert (root0 in wd0) != truth, (name, "expected shift=0 bug")
        v2, e2, o2, p2, root2 = build_const_tree_game_quotient(f, const_atom, shift=2)
        wd2, _ = solve_parity_zielonka(v2, e2, o2, p2)
        assert (root2 in wd2) == truth, (name, "shift=2 failed", root2 in wd2, truth)


def main() -> None:
    verify_theorem_1()
    verify_hub_reduction()
    verify_n_map()
    verify_priorities()
    verify_contraction()
    verify_parity_semantics()
    print("OK: lenzi-1106.1243-2trans-mu verified (zero floats, zero divisions)")
    print("  Theorem 1: M_d checked for d=2..12 (acyclic, 2-transitive, sat={u0..ud}, u_k ~_{k-1} v_k)")
    print("  Theorem 3: hub G' checked on 8 diverse graphs x 5 mu-formulas (Sigma_1..Sigma_3)")
    print("  Theorem 2: prio(X)/prio'(X)=prio(X)+2 on 7 cases, n(v) on 511 nodes, contraction j=0..4, Zielonka parity semantics (5 formulas, shift=0 bug caught & shift=2 fixed)")


if __name__ == "__main__":
    main()
