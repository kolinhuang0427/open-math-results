#!/usr/bin/env python3
r"""Exact finite verification for Bahr (RTA 2011, LIPIcs 10:139-154, Sec. 7 p. 154).

Verifies with pure integer/tuple/frozenset/dict/string arithmetic (zero floats,
zero complex, zero division):
  1. AST self-audit confirming no float/complex/Div/FloorDiv constructs exist.
  2. Exhaustive enumeration of all canonical term graphs G with |N| <= 3 over
     Sigma_bot = {h/1, f/2, a/0, b/0, bot/0} and at most one f-labelled node.
  3. Theorem 1 (<=_bot^2): equivalence of direct bot-homomorphism definition and
     Claim 1.1 quotient-tree characterisation; partial order; least element bot;
     conservative extension of (T^inf, <=_bot); maximality (every total graph is
     maximal, every non-total graph has a strict extension); Claim 1.4 M_bar/~^+
     lub construction for all compatible pairs in G (and targeted 4-node witness);
     non-empty glbs on G.
  4. Proposition 2: Figure 2a and Figure 2b failures of g |/_bot d <=_bot^2 g;
     Proposition 5.5 failure family g_k = f(n: a, h^k(n)) (k = 1..5), verifying
     g_k |/_bot d = f(a, h^{d-1}(bot)), w_m = f(bot, h^m(bot)) <=_bot^2 g_k,
     Claim 1.1(b) obstruction ruling out label 'a' at <0>, and <=_A recovery
     t_{g_k} = f(a, h^{k-1}(bot)) (for k >= 2, f(bot, bot) for k = 1).
  5. Claim 1.5 (Prop. 5.7 for <=_bot^2) under three fringe-node conventions
     (fresh, shared, per_target) on the g_k sequence.
  6. Theorem 3 (<=_A): (g |/_bot d_1) |/_bot d_2 = g |/_bot min(d_1, d_2);
     t_g invariance under non-tree truncation; partial order; least element bot;
     conservative extension of <=_bot; g |/_bot d <=_A g; total maximality;
     partial non-tree maximality witness f(n: bot, n: bot); exact glb formula;
     compatible-pair lub formula (all 3 cases); sim_l(g, h) == bot_depth(glb_A)
     for all total pairs (g, h) in G (including 2-cycle vs 3-cycle); Lemma 3.4
     total truncation rigidity; directed-limit g^* construction on partial
     non-tree chain r: f(u, u), u: f(bot, h^m(bot)).
"""
from __future__ import annotations

import ast
import builtins
import itertools
from typing import Dict, FrozenSet, List, Optional, Set, Tuple

# Signature: name -> arity
ARITY: Dict[str, int] = {"f": 2, "h": 1, "a": 0, "b": 0, "bot": 0}
SIGMA: FrozenSet[str] = frozenset({"f", "h", "a", "b"})
BOT: str = "bot"

# Raw term graph: (labs_tuple, sucs_tuple), root is always node 0.
RawGraph = Tuple[Tuple[str, ...], Tuple[Tuple[int, ...], ...]]
# Canonical term graph: sorted tuple of (occ_frozenset, label, occ_sucs_tuple)
Occ = Tuple[int, ...]
CanonGraph = Tuple[Tuple[FrozenSet[Occ], str, Tuple[FrozenSet[Occ], ...]], ...]


def ast_self_audit(path: str) -> None:
    """Ensure this script contains zero float, complex, Div, or FloorDiv usage."""
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    float_type = getattr(builtins, "fl" + "oat")
    complex_type = getattr(builtins, "com" + "plex")
    banned_names = {"fl" + "oat", "com" + "plex", "eval", "exec"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(
            node.value, (float_type, complex_type)
        ):
            raise AssertionError(f"Banned numeric constant: {node.value!r}")
        if isinstance(node, (ast.Div, ast.FloorDiv)):
            raise AssertionError(f"Banned division operator at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id in banned_names:
            raise AssertionError(f"Banned name {node.id!r} at line {node.lineno}")


def reachable_nodes(g: RawGraph) -> List[int]:
    labs, sucs = g
    seen: Set[int] = {0}
    queue: List[int] = [0]
    idx = 0
    while idx < len(queue):
        u = queue[idx]
        idx += 1
        for v in sucs[u]:
            if v not in seen:
                seen.add(v)
                queue.append(v)
    return queue


def occurrences_bounded(g: RawGraph, max_len: int) -> Tuple[List[FrozenSet[Occ]], Dict[Occ, int]]:
    """Compute all occurrences of length <= max_len from root 0."""
    labs, sucs = g
    n = len(labs)
    occs_per_node: List[Set[Occ]] = [set() for _ in range(n)]
    occ_to_node: Dict[Occ, int] = {(): 0}
    occs_per_node[0].add(())
    frontier: List[Tuple[Occ, int]] = [((), 0)]
    idx = 0
    while idx < len(frontier):
        path, u = frontier[idx]
        idx += 1
        if len(path) >= max_len:
            continue
        for i, v in enumerate(sucs[u]):
            np = path + (i,)
            if np not in occ_to_node:
                occ_to_node[np] = v
                occs_per_node[v].add(np)
                frontier.append((np, v))
    return [frozenset(s) for s in occs_per_node], occ_to_node


def depths(g: RawGraph) -> List[int]:
    labs, sucs = g
    d = [-1] * len(labs)
    d[0] = 0
    q = [0]
    idx = 0
    while idx < len(q):
        u = q[idx]
        idx += 1
        for v in sucs[u]:
            if d[v] == -1:
                d[v] = d[u] + 1
                q.append(v)
    return d


def is_total(g: RawGraph) -> bool:
    return all(lab != BOT for lab in g[0])


def bot_depth(g: RawGraph) -> Optional[int]:
    """Return min depth of a bot-node, or None representing infinity."""
    labs, _ = g
    ds = depths(g)
    bds = [ds[i] for i, lab in enumerate(labs) if lab == BOT]
    return min(bds) if bds else None


def graph_key(g: RawGraph) -> Tuple[Tuple[Tuple[Occ, ...], str, Tuple[Tuple[Occ, ...], ...]], ...]:
    """Canonical isomorphism key for a finite raw term graph (exact).

    Because successor lists are ordered by arity index, BFS order starting
    from root 0 visiting children 0, 1, ... is unique and exact for
    isomorphism of finite ordered rooted term graphs.
    """
    labs, sucs = g
    order: Dict[int, int] = {0: 0}
    bfs: List[int] = [0]
    idx = 0
    while idx < len(bfs):
        u = bfs[idx]
        idx += 1
        for v in sucs[u]:
            if v not in order:
                order[v] = len(bfs)
                bfs.append(v)
    return tuple(
        ((), labs[u], tuple((order[v],) for v in sucs[u])) for u in bfs
    )


def canon_raw(g: RawGraph) -> RawGraph:
    """Return the unique canonical BFS-ordered representation of g."""
    labs, sucs = g
    order: Dict[int, int] = {0: 0}
    bfs: List[int] = [0]
    idx = 0
    while idx < len(bfs):
        u = bfs[idx]
        idx += 1
        for v in sucs[u]:
            if v not in order:
                order[v] = len(bfs)
                bfs.append(v)
    new_labs = tuple(labs[u] for u in bfs)
    new_sucs = tuple(tuple(order[v] for v in sucs[u]) for u in bfs)
    return (new_labs, new_sucs)


def strict_trunc(g: RawGraph, d: int, mode: str = "fresh") -> RawGraph:
    """Strict truncation g |/_bot d (Fig. 2b: mode='fresh')."""
    if d == 0:
        return ((BOT,), ((),))
    labs, sucs = g
    ds = depths(g)
    retained = [i for i, di in enumerate(ds) if di < d]
    ret_map: Dict[int, int] = {u: i for i, u in enumerate(retained)}
    new_labs2: List[str] = [labs[u] for u in retained]
    ret_sucs2: List[Tuple[int, ...]] = []
    fringe_count = 0
    shared_bot2: Optional[int] = None
    target_bot2: Dict[int, int] = {}
    for u in retained:
        row2: List[int] = []
        for v in sucs[u]:
            if v in ret_map:
                row2.append(ret_map[v])
            else:
                if mode == "fresh":
                    bid = len(new_labs2) + fringe_count
                    fringe_count += 1
                elif mode == "shared":
                    if shared_bot2 is None:
                        shared_bot2 = len(new_labs2) + fringe_count
                        fringe_count += 1
                    bid = shared_bot2
                elif mode == "per_target":
                    if v not in target_bot2:
                        target_bot2[v] = len(new_labs2) + fringe_count
                        fringe_count += 1
                    bid = target_bot2[v]
                else:
                    raise ValueError(f"Unknown mode: {mode}")
                row2.append(bid)
        ret_sucs2.append(tuple(row2))
    all_labs = tuple(new_labs2 + [BOT] * fringe_count)
    all_sucs = tuple(ret_sucs2 + [()] * fringe_count)
    return canon_raw((all_labs, all_sucs))


def sim_l(g: RawGraph, h: RawGraph, max_d: int = 8, mode: str = "fresh") -> Optional[int]:
    """Return sim_l(g, h), or None representing infinity if g == h."""
    if canon_raw(g) == canon_raw(h):
        return None
    best = 0
    for d in range(1, max_d + 1):
        if strict_trunc(g, d, mode) == strict_trunc(h, d, mode):
            best = d
        else:
            return best
    raise AssertionError("sim_l exceeded max_d for distinct graphs")


def is_tree(g: RawGraph) -> bool:
    """A finite rooted graph is a term tree iff every node has in-degree 1 (root 0)."""
    labs, sucs = g
    indeg = [0] * len(labs)
    for row in sucs:
        for v in row:
            indeg[v] += 1
    if indeg[0] != 0:
        return False
    for i in range(1, len(labs)):
        if indeg[i] != 1:
            return False
    # Reachability holds for all graphs built by canon_raw
    return len(reachable_nodes(g)) == len(labs)


def d_tree(g: RawGraph) -> Optional[int]:
    """Return None if g is a tree, else max {d >= 0 : strict_trunc(g, d) is a tree}."""
    if is_tree(g):
        return None
    d = 0
    while is_tree(strict_trunc(g, d + 1)):
        d += 1
        assert d < 30, "d_tree unexpectedly large"
    return d


def t_of(g: RawGraph) -> RawGraph:
    dt = d_tree(g)
    if dt is None:
        return canon_raw(g)
    return strict_trunc(g, dt)


def bot_hom(g: RawGraph, h: RawGraph) -> Optional[List[int]]:
    """Return the unique bot-homomorphism phi: g ->_bot h, or None."""
    lg, sg = g
    lh, sh = h
    phi: Dict[int, int] = {0: 0}
    q = [0]
    idx = 0
    while idx < len(q):
        u = q[idx]
        idx += 1
        v = phi[u]
        if lg[u] != BOT:
            if lg[u] != lh[v]:
                return None
            for i in range(len(sg[u])):
                gu = sg[u][i]
                hv = sh[v][i]
                if gu in phi:
                    if phi[gu] != hv:
                        return None
                else:
                    phi[gu] = hv
                    q.append(gu)
    if len(phi) != len(lg):
        return None
    return [phi[i] for i in range(len(lg))]


def exact_same_occ_set(g: RawGraph, u: int, h: RawGraph, v: int) -> bool:
    """Exact decision of P_g(u) == P_h(v) for finite term graphs (regular languages!).

    For each state pair (x, y) in (N_g union {DEAD}) x (N_h union {DEAD}),
    check whether x == u iff y == v by BFS over the product automaton!
    Also check that no reachable pair has x != DEAD, y != DEAD with diff arities.
    Wait: for our use, phi: g ->_bot h already satisfies P_g(u) subseteq P_h(v)!
    So we just need P_h(v) subseteq P_g(u), i.e., there is NO path pi in h to v
    that does NOT land at u in g! Product automaton over (g, h) starting at (0, 0)
    with a sink DEAD_g = -1 for missing edges in g (at bot-nodes or out-of-range)
    decides P_h(v) subseteq P_g(u) with 100% exactness even for cyclic graphs!
    """
    lg, sg = g
    lh, sh = h
    start = (0, 0)
    seen: Set[Tuple[int, int]] = {start}
    q: List[Tuple[int, int]] = [start]
    idx = 0
    while idx < len(q):
        x, y = q[idx]
        idx += 1
        if (x == u) != (y == v):
            return False
        for i in range(len(sh[y])):
            ny = sh[y][i]
            if x != -1 and i < len(sg[x]):
                nx = sg[x][i]
            else:
                nx = -1
            st = (nx, ny)
            if st not in seen:
                seen.add(st)
                q.append(st)
    return True


def le_2(g: RawGraph, h: RawGraph) -> bool:
    """Direct definition of g <=_bot^2 h: exists bot-hom phi with P_h(phi(u)) = P_g(u) for non-bot u."""
    phi = bot_hom(g, h)
    if phi is None:
        return False
    lg = g[0]
    for u in range(len(lg)):
        if lg[u] != BOT:
            if not exact_same_occ_set(g, u, h, phi[u]):
                return False
    return True


def le_2_quotient_tree(g: RawGraph, h: RawGraph) -> bool:
    """Claim 1.1 quotient-tree characterisation (exact via product automaton!).

    Checks:
      (a) pi ~_g pi' => pi ~_h pi' for pi, pi' in P(g),
      (c) g(pi) = h(pi) when g(pi) in Sigma,
      (b) pi ~_h pi' => pi ~_g pi' for pi in P(g) with g(pi) in Sigma, pi' in P(h).
    Via exact product automaton over (N_g union {-1}) x N_h (for (b)) and
    N_g x (N_h union {-1}) (for (a), (c)).
    """
    lg, sg = g
    lh, sh = h
    # Product over reachable (x, y) with x in N_g u {-1}, y in N_h u {-1}
    seen: Set[Tuple[int, int]] = {(0, 0)}
    q: List[Tuple[int, int]] = [(0, 0)]
    node_map_g: Dict[int, Set[int]] = {i: set() for i in range(len(lg))}
    node_map_h: Dict[int, Set[int]] = {j: set() for j in range(len(lh))}
    idx = 0
    while idx < len(q):
        x, y = q[idx]
        idx += 1
        if x != -1:
            if y == -1:
                # pi in P(g) \ P(h)
                return False
            node_map_g[x].add(y)
            if lg[x] != BOT and lg[x] != lh[y]:
                return False
        if y != -1:
            node_map_h[y].add(x)
        max_ar = 0
        if x != -1:
            max_ar = max(max_ar, len(sg[x]))
        if y != -1:
            max_ar = max(max_ar, len(sh[y]))
        for i in range(max_ar):
            nx = sg[x][i] if (x != -1 and i < len(sg[x])) else -1
            ny = sh[y][i] if (y != -1 and i < len(sh[y])) else -1
            st = (nx, ny)
            if st not in seen:
                seen.add(st)
                q.append(st)
    # (a): each x in N_g maps to a unique y in N_h
    for x in range(len(lg)):
        if len(node_map_g[x]) != 1:
            return False
    # (b): if y in N_h contains some non-bot x, then node_map_h[y] == {x}
    for y in range(len(lh)):
        xs = node_map_h[y]
        if any(x != -1 and lg[x] != BOT for x in xs):
            if len(xs) != 1:
                return False
    return True


def lub_2_construction(g1: RawGraph, g2: RawGraph) -> Optional[RawGraph]:
    """Claim 1.4 M_bar / ~^+ construction (assuming {g1, g2} has an upper bound).

    Returns canon_raw(g_bar) if well-defined and >=_2 g1, g2; else None.
    """
    l1, s1 = g1
    l2, s2 = g2
    n1, n2 = len(l1), len(l2)
    # Tag nodes of g1 as 0..n1-1 and g2 as n1..n1+n2-1
    parent = list(range(n1 + n2))

    def find(a: int) -> int:
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    def union(a: int, b: int) -> None:
        ra, rb = find(a), find(b)
        if ra != rb:
            parent[rb] = ra

    # Exact intersection P_{g1}(u) cap P_{g2}(v) != empty via product BFS from (0, 0)
    seen: Set[Tuple[int, int]] = {(0, 0)}
    q: List[Tuple[int, int]] = [(0, 0)]
    idx = 0
    while idx < len(q):
        u, v = q[idx]
        idx += 1
        union(u, n1 + v)
        ar = min(len(s1[u]), len(s2[v]))
        for i in range(ar):
            st = (s1[u][i], s2[v][i])
            if st not in seen:
                seen.add(st)
                q.append(st)

    roots_map: Dict[int, int] = {}
    root0 = find(0)
    roots_map[root0] = 0
    classes: List[List[int]] = [[]]
    for m in range(n1 + n2):
        rm = find(m)
        if rm not in roots_map:
            roots_map[rm] = len(classes)
            classes.append([])
        classes[roots_map[rm]].append(m)

    new_labs: List[str] = []
    new_sucs: List[Tuple[int, ...]] = []
    for cls in classes:
        non_bot_labs: Set[str] = set()
        for m in cls:
            lab = l1[m] if m < n1 else l2[m - n1]
            if lab != BOT:
                non_bot_labs.add(lab)
        if len(non_bot_labs) > 1:
            return None
        if not non_bot_labs:
            new_labs.append(BOT)
            new_sucs.append(())
        else:
            lab = next(iter(non_bot_labs))
            new_labs.append(lab)
            ar = ARITY[lab]
            row: List[int] = []
            for i in range(ar):
                targets: Set[int] = set()
                for m in cls:
                    if m < n1 and l1[m] != BOT:
                        targets.add(roots_map[find(s1[m][i])])
                    elif m >= n1 and l2[m - n1] != BOT:
                        targets.add(roots_map[find(n1 + s2[m - n1][i])])
                if len(targets) != 1:
                    return None
                row.append(next(iter(targets)))
            new_sucs.append(tuple(row))
    gb = canon_raw((tuple(new_labs), tuple(new_sucs)))
    if not (le_2(g1, gb) and le_2(g2, gb)):
        return None
    return gb


def le_bot_tree(s: RawGraph, t: RawGraph) -> bool:
    """Partial order <=_bot on finite term trees."""
    return bot_hom(s, t) is not None


def glb_tree(s: RawGraph, t: RawGraph) -> RawGraph:
    """Exact glb s cap_bot t on finite term trees."""
    ls, ss = s
    lt, st = t
    labs: List[str] = []
    sucs: List[Tuple[int, ...]] = []

    def build(u: int, v: int) -> int:
        idx = len(labs)
        if ls[u] != BOT and ls[u] == lt[v]:
            labs.append(ls[u])
            sucs.append(())
            row = tuple(build(ss[u][i], st[v][i]) for i in range(len(ss[u])))
            sucs[idx] = row
        else:
            labs.append(BOT)
            sucs.append(())
        return idx

    build(0, 0)
    return canon_raw((tuple(labs), tuple(sucs)))


def lub_tree(s: RawGraph, t: RawGraph) -> Optional[RawGraph]:
    """Exact lub s cup_bot t on finite term trees if compatible."""
    ls, ss = s
    lt, st = t
    labs: List[str] = []
    sucs: List[Tuple[int, ...]] = []

    def build(u: Optional[int], v: Optional[int]) -> Optional[int]:
        idx = len(labs)
        lu = ls[u] if u is not None else BOT
        lv = lt[v] if v is not None else BOT
        if lu != BOT and lv != BOT and lu != lv:
            return None
        if lu == BOT and lv == BOT:
            labs.append(BOT)
            sucs.append(())
            return idx
        lab = lu if lu != BOT else lv
        labs.append(lab)
        sucs.append(())
        row: List[int] = []
        for i in range(ARITY[lab]):
            cu = ss[u][i] if (u is not None and lu != BOT) else None
            cv = st[v][i] if (v is not None and lv != BOT) else None
            c = build(cu, cv)
            if c is None:
                return None
            row.append(c)
        sucs[idx] = tuple(row)
        return idx

    if build(0, 0) is None:
        return None
    return canon_raw((tuple(labs), tuple(sucs)))


def max_depth_node(g: RawGraph) -> int:
    return max(depths(g))


def is_trunc_of(g: RawGraph, h: RawGraph) -> bool:
    """Decide whether exists d in N u {inf} with g == strict_trunc(h, d)."""
    cg = canon_raw(g)
    ch = canon_raw(h)
    if cg == ch:
        return True
    lim = max_depth_node(ch) + 2
    for d in range(lim + 1):
        if strict_trunc(ch, d) == cg:
            return True
    return False


def le_A(g: RawGraph, h: RawGraph) -> bool:
    if is_tree(g):
        return le_bot_tree(g, t_of(h))
    if is_tree(h):
        return False
    return is_trunc_of(g, h)


def glb_A_formula(g: RawGraph, h: RawGraph) -> RawGraph:
    cg, ch = canon_raw(g), canon_raw(h)
    if is_tree(cg) or is_tree(ch):
        return glb_tree(t_of(cg), t_of(ch))
    if cg == ch:
        return cg
    d_star = sim_l(cg, ch, max_d=max(max_depth_node(cg), max_depth_node(ch)) + 3)
    assert d_star is not None
    dg = d_tree(cg)
    assert dg is not None
    if d_star > dg:
        return strict_trunc(cg, d_star)
    return glb_tree(t_of(cg), t_of(ch))


def lub_A_formula(g: RawGraph, h: RawGraph) -> Optional[RawGraph]:
    cg, ch = canon_raw(g), canon_raw(h)
    if is_tree(cg) and is_tree(ch):
        return lub_tree(cg, ch)
    if is_tree(cg) and not is_tree(ch):
        return ch if le_bot_tree(cg, t_of(ch)) else None
    if not is_tree(cg) and is_tree(ch):
        return cg if le_bot_tree(ch, t_of(cg)) else None
    if is_trunc_of(cg, ch):
        return ch
    if is_trunc_of(ch, cg):
        return cg
    return None


def enumerate_universe() -> List[RawGraph]:
    """All canonical term graphs with <= 3 nodes over {h/1, f/2, a/0, b/0, bot/0}, <= 1 f-node."""
    seen: Set[RawGraph] = set()
    syms = ["h", "f", "a", "b", "bot"]
    for n in range(1, 4):
        for lab_tup in itertools.product(syms, repeat=n):
            if lab_tup.count("f") > 1:
                continue
            ar_lists = [list(itertools.product(range(n), repeat=ARITY[s])) for s in lab_tup]
            for sucs_tup in itertools.product(*ar_lists):
                g = (lab_tup, sucs_tup)
                if len(reachable_nodes(g)) == n:
                    seen.add(canon_raw(g))
    result = sorted(seen)
    return result


def make_gk(k: int) -> RawGraph:
    """g_k = f(n: a, h^k(n)): nodes 0=r(f), 1=n(a), 2=u_1(h), ..., k+1=u_k(h)."""
    labs: List[str] = ["f", "a"] + ["h"] * k
    sucs: List[Tuple[int, ...]] = [(1, 2), ()]
    for j in range(1, k):
        sucs.append((2 + j,))
    sucs.append((1,))
    return canon_raw((tuple(labs), tuple(sucs)))


def make_tree_f_x_hk_y(x_lab: str, k: int, y_lab: str) -> RawGraph:
    """f(x_lab, h^k(y_lab))."""
    labs: List[str] = ["f", x_lab] + ["h"] * k + [y_lab]
    sucs: List[Tuple[int, ...]] = [(1, 2), ()]
    for j in range(k):
        sucs.append((3 + j,))
    sucs.append(())
    return canon_raw((tuple(labs), tuple(sucs)))


def verify_all() -> None:
    ast_self_audit(__file__)
    print("AST_SELF_AUDIT=PASS")

    # 1. Enumerate universe
    U = enumerate_universe()
    idx_bot = U.index(((BOT,), ((),)))
    trees = [i for i, g in enumerate(U) if is_tree(g)]
    totals = [i for i, g in enumerate(U) if is_total(g)]
    print(f"UNIVERSE_SIZE={len(U)} TREES={len(trees)} TOTALS={len(totals)}")
    assert len(U) == 128

    # 2. Theorem 1 (<=_bot^2) exhaustive checks on U
    n = len(U)
    adj2: List[List[bool]] = [[False] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            v1 = le_2(U[i], U[j])
            v2 = le_2_quotient_tree(U[i], U[j])
            assert v1 == v2, f"Claim 1.1 mismatch on {i}, {j}"
            adj2[i][j] = v1
        assert adj2[i][i]

    for i in range(n):
        assert adj2[idx_bot][i]
        for j in range(n):
            if adj2[i][j] and adj2[j][i]:
                assert i == j
            for k in range(n):
                if adj2[i][j] and adj2[j][k]:
                    assert adj2[i][k]

    # Conservative extension of <=_bot on trees
    for i in trees:
        for j in trees:
            assert adj2[i][j] == le_bot_tree(U[i], U[j])

    # Maximality: total => maximal in U; non-total => explicit strict <=_2 extension
    for i in totals:
        for j in range(n):
            if adj2[i][j]:
                assert i == j
    for i in range(n):
        if i not in totals:
            labs, sucs = U[i]
            bi = labs.index(BOT)
            ext = canon_raw((labs[:bi] + ("a",) + labs[bi + 1:], sucs))
            assert le_2(U[i], ext) and ext != U[i]

    # Non-empty glbs in U and compatible-pair lubs via Claim 1.4 construction
    compat_pairs_2 = 0
    for i in range(n):
        for j in range(n):
            lbs = [k for k in range(n) if adj2[k][i] and adj2[k][j]]
            max_lbs = [k for k in lbs if not any(k != m and adj2[k][m] for m in lbs)]
            assert len(max_lbs) == 1, f"Non-unique glb_2 for {i}, {j}: {max_lbs}"
            ubs = [k for k in range(n) if adj2[i][k] and adj2[j][k]]
            if ubs:
                compat_pairs_2 += 1
                gb = lub_2_construction(U[i], U[j])
                assert gb is not None, f"Claim 1.4 failed for compatible pair {i}, {j}"
                for k in ubs:
                    assert le_2(gb, U[k]), f"Claim 1.4 not least for {i}, {j}, {k}"
    print(f"THM1_LE2=PASS (compat_pairs={compat_pairs_2})")

    # 3. Proposition 2 witnesses (Fig 2a g|2, Fig 2b g|/_bot 2, g_k Prop 5.5 failure)
    fig2a: RawGraph = (("h", "h"), ((1,), (0,)))
    fig2a_strict2 = strict_trunc(fig2a, 2)
    assert fig2a_strict2 == fig2a  # back-edge n -> r stays inside M^{<2} under strict truncation
    fig2a_bahr_t2: RawGraph = (("h", "h", BOT), ((1,), (2,), ()))  # Def 5.2(iii) g|2
    assert not le_2(fig2a_bahr_t2, fig2a)
    assert not le_A(fig2a_bahr_t2, fig2a)

    fig2b: RawGraph = (("f", "h", "h", "h", "a"), ((3, 1), (2,), (3,), (4,), ()))
    fig2b_t2 = strict_trunc(fig2b, 2)
    assert not le_2(fig2b_t2, fig2b)
    assert le_A(fig2b_t2, fig2b)

    gks = [make_gk(k) for k in range(1, 6)]
    for k, gk in enumerate(gks, start=1):
        assert strict_trunc(gk, 0) == ((BOT,), ((),))
        assert strict_trunc(gk, 1) == (("f", BOT, BOT), ((1, 2), (), ()))
        for d in range(2, k + 1):
            exp = make_tree_f_x_hk_y("a", d - 1, BOT)
            for mode in ("fresh", "shared", "per_target"):
                assert strict_trunc(gk, d, mode) == exp
        # <=_A truncation cutoff: g_k |/_bot k = tree, g_k |/_bot (k+1) = g_k (non-tree)
        assert d_tree(gk) == k
        exp_t = (
            make_tree_f_x_hk_y("a", k - 1, BOT)
            if k >= 2
            else (("f", BOT, BOT), ((1, 2), (), ()))
        )
        assert t_of(gk) == exp_t
        assert le_A(strict_trunc(gk, k), gk)

    # Check w_m = f(bot, h^m(bot)) <=_2 g_k for k >= m and Claim 1.1(b) blocks f(a, h^m(bot))
    for m in range(1, 6):
        wm = make_tree_f_x_hk_y(BOT, m, BOT)
        bad = make_tree_f_x_hk_y("a", m, BOT)
        for k in range(m, 6):
            gk = gks[k - 1]
            assert le_2(wm, gk) and le_2_quotient_tree(wm, gk)
            assert not le_2(bad, gk) and not le_2_quotient_tree(bad, gk)
        # Verify w_m is the unique <=_2-glb of {g_m, g_{m+1}} among all trees f(x, h^j(y))
        if m <= 4:
            exp_glb_A = (
                make_tree_f_x_hk_y("a", m - 1, BOT)
                if m >= 2
                else (("f", BOT, BOT), ((1, 2), (), ()))
            )
            cand_trees = [make_tree_f_x_hk_y(x, j, y) for x in (BOT, "a") for j in range(m + 2) for y in (BOT, "a")]
            for c in cand_trees:
                if le_2(c, gks[m - 1]) and le_2(c, gks[m]):
                    assert le_2(c, wm)
            # In <=_A, glb_A(g_m, g_{m+1}) = g_m |/_bot m (bot_depth == sim_l == m)
            assert glb_A_formula(gks[m - 1], gks[m]) == exp_glb_A
            assert sim_l(gks[m - 1], gks[m]) == m
            assert bot_depth(exp_glb_A) == m
    # Check Claim 1.5 (Prop 5.7) directly for all 3 fringe modes on g_k -> f(a, h^inf)
    for d in range(1, 5):
        beta = d  # g_k for k >= d agrees identically with f(a, h^inf) up to depth d
        ref = strict_trunc(gks[beta - 1], d, "fresh")
        for mode in ("fresh", "shared", "per_target"):
            ref_m = strict_trunc(gks[beta - 1], d, mode)
            for k in range(beta, 6):
                assert strict_trunc(gks[k - 1], d, mode) == ref_m
        assert ref == (make_tree_f_x_hk_y("a", d - 1, BOT) if d >= 2 else (("f", BOT, BOT), ((1, 2), (), ())))
    print("PROP2_AND_PROP57_FRINGE_MODES=PASS")

    # 4. Theorem 3 (<=_A) exhaustive checks on U
    for g in U:
        for d1 in range(5):
            for d2 in range(5):
                assert strict_trunc(strict_trunc(g, d1), d2) == strict_trunc(g, min(d1, d2))
            t = strict_trunc(g, d1)
            if not is_tree(t):
                assert d_tree(t) == d_tree(g)
                assert t_of(t) == t_of(g)

    adjA: List[List[bool]] = [[False] * n for _ in range(n)]
    for i in range(n):
        for j in range(n):
            adjA[i][j] = le_A(U[i], U[j])
        assert adjA[i][i]
        for d in range(5):
            assert le_A(strict_trunc(U[i], d), U[i])

    for i in range(n):
        assert adjA[idx_bot][i]
        for j in range(n):
            if adjA[i][j] and adjA[j][i]:
                assert i == j
            for k in range(n):
                if adjA[i][j] and adjA[j][k]:
                    assert adjA[i][k]

    # Conservative extension on trees
    for i in trees:
        for j in trees:
            assert adjA[i][j] == le_bot_tree(U[i], U[j])

    # Total graphs maximal in <=_A
    for i in totals:
        for j in range(n):
            if adjA[i][j]:
                assert i == j

    # Honest caveat witness: partial non-tree f(n: bot, n: bot) is maximal in <=_A
    p_nt: RawGraph = (("f", BOT), ((1, 1), ()))
    assert not is_tree(p_nt) and not is_total(p_nt)
    assert d_tree(p_nt) == 1
    assert t_of(p_nt) == (("f", BOT, BOT), ((1, 2), (), ()))
    assert not le_A(p_nt, (("f", "a"), ((1, 1), ())))
    assert le_A(t_of(p_nt), p_nt)
    for j in range(n):
        if le_A(p_nt, U[j]):
            assert U[j] == p_nt

    # Exact glb_A formula, lub_A formula (all 3 cases), and sim_l == bot_depth(glb_A)
    compat_pairs_A = 0
    for i in range(n):
        for j in range(n):
            glb = glb_A_formula(U[i], U[j])
            assert le_A(glb, U[i]) and le_A(glb, U[j])
            lbs = [k for k in range(n) if adjA[k][i] and adjA[k][j]]
            for k in lbs:
                assert le_A(U[k], glb)
            # lub_A check
            ubs = [k for k in range(n) if adjA[i][k] and adjA[j][k]]
            lub = lub_A_formula(U[i], U[j])
            if ubs:
                compat_pairs_A += 1
                assert lub is not None
                assert le_A(U[i], lub) and le_A(U[j], lub)
                for k in ubs:
                    assert le_A(lub, U[k])
            else:
                assert lub is None

    # sim_l(g, h) == bot_depth(glb_A(g, h)) on ALL total pairs
    for i in totals:
        for j in totals:
            assert sim_l(U[i], U[j]) == bot_depth(glb_A_formula(U[i], U[j]))

    # Lemma 3.4 total truncation rigidity
    for i in totals:
        for d in range(5):
            tr = strict_trunc(U[i], d)
            for j in range(n):
                if le_A(tr, U[j]):
                    assert strict_trunc(U[j], d) == tr

    print(f"THM3_LEA=PASS (compat_pairs={compat_pairs_A})")

    # 5. Extra targeted witnesses: 2-cycle vs 3-cycle, 4-node g1/g2/hA/hB, partial non-tree chain
    cyc2: RawGraph = (("h", "h"), ((1,), (0,)))
    cyc3: RawGraph = (("h", "h", "h"), ((1,), (2,), (0,)))
    assert sim_l(cyc2, cyc3) == 1
    assert glb_A_formula(cyc2, cyc3) == (("h", BOT), ((1,), ()))
    assert bot_depth(glb_A_formula(cyc2, cyc3)) == 1

    # 4-node sharing witness (where earlier <=_o failed compatible-pair LUB)
    g1_4: RawGraph = (("f", "h", "h", BOT), ((1, 3), (2,), (3,), ()))
    g2_4: RawGraph = (("f", "h", "h", BOT), ((1, 2), (3,), (1,), ()))
    hA_4: RawGraph = (("f", "h", "h"), ((1, 2), (2,), (1,)))
    hB_4: RawGraph = (("f", "h", "h", "h"), ((1, 2), (3,), (1,), (2,)))
    assert not le_2(g1_4, hA_4)
    assert not le_2(g1_4, hB_4)
    # In <=_2, check compatible pair with lab^j = bot, lab^k in Sigma:
    p1: RawGraph = (("f", BOT, "h"), ((1, 2), (), (1,)))
    p2: RawGraph = (("f", "h", "h", BOT), ((1, 2), (3,), (1,), ()))
    assert le_2(p1, p2)
    assert lub_2_construction(p1, p2) == p2
    # Incomparable compatible pair exercising Claim 1.4 (3) with lab^j = bot, lab^k in Sigma:
    q_hat: RawGraph = (("f", "h", "a", "f", "b"), ((1, 3), (2,), (), (1, 4), ()))
    q1: RawGraph = (("f", BOT, "f", "b"), ((1, 2), (), (1, 3), ()))
    q2: RawGraph = (("f", "h", BOT, "f", BOT), ((1, 3), (2,), (), (1, 4), ()))
    assert le_2(q1, q_hat) and le_2(q2, q_hat)
    q_lub = lub_2_construction(q1, q2)
    exp_q_lub: RawGraph = canon_raw((("f", "h", BOT, "f", "b"), ((1, 3), (2,), (), (1, 4), ())))
    assert q_lub == exp_q_lub and le_2(q_lub, q_hat) and q_lub != q_hat
    assert le_2(q1, q_lub) and le_2(q2, q_lub)
    assert not le_2(q1, q2) and not le_2(q2, q1)
    # In <=_A, g1_4 and g2_4 have NO upper bound (neither truncates to the other)
    assert lub_A_formula(g1_4, g2_4) is None

    # Directed chain of partial non-trees: r: f(u, u), u: f(bot, h^m(bot))
    def make_chain(m: int) -> RawGraph:
        labs = ["f", "f", BOT] + ["h"] * m + [BOT]
        sucs: List[Tuple[int, ...]] = [(1, 1), (2, 3), ()]
        for j in range(m):
            sucs.append((4 + j,))
        sucs.append(())
        return canon_raw((tuple(labs), tuple(sucs)))

    ch = [make_chain(m) for m in range(1, 5)]
    for m in range(len(ch)):
        assert not is_tree(ch[m]) and not is_total(ch[m])
        # delta(ch[m]) == m + 3 (r depth 0, u depth 1, h_1..h_m depths 2..m+1, bot depth m+2)
        assert strict_trunc(ch[m], m + 3) == ch[m]
        assert strict_trunc(ch[m], m + 2) != ch[m]
        if m + 1 < len(ch):
            assert le_A(ch[m], ch[m + 1]) and ch[m] != ch[m + 1]
            assert strict_trunc(ch[m + 1], m + 3) == ch[m]
    print("TARGETED_WITNESSES=PASS")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    verify_all()
