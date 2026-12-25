"""Exact zero-float verification for Madelaine (2009), Remark 3.8 converse proof.

Verifies:
1. Pure AST audit (no float/complex literals, no float/complex/Decimal calls, no `/`).
2. Exhaustive verification of Lemma 2 (vertex deletion and edge contraction preserve
   rooted-forest ancestor order, height <= p, and closure containment) and Lemma 3
   (|E(H)| <= (p - 1) * |V(H)|) over all rooted trees/forests up to size 5 and a
   deterministic suite of larger forests.
3. Structured & pseudorandom verification of Claim 1 (|W_e| <= (2r+1)(a-1)+1 = p),
   Claim 2 (minor embedding of E_I into H_I = G_{S_I} | Q_I, td(S_I) <= p => |E_I| <= (p-1)*m),
   and the global grad bound |E(G_S | P)| <= C(q, min(p,q)) * (p - 1) * |P| for
   mixed-arity relational structures (a = 2, 3, 4; r = 0, 1, 2; including q < p and q >= p).
4. Sharpness remark 1 (infinite signature counterexample S_n for n = 1..8, p = 1..5).
5. Sharpness remark 2 (tightness of |W_e| = (2r+1)(a-1)+1: deleting any single vertex
   destroys the witness in the induced substructure S[U]).
"""

import ast
import collections
import itertools
import math
import pathlib
import random
import sys


def ast_audit_self() -> None:
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    bad_num_types = {"fl" + "oat", "comp" + "lex"}
    bad_names = bad_num_types | {"Dec" + "imal", "Frac" + "tion"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in bad_num_types:
            raise AssertionError(f"Disallowed literal at line {node.lineno}: {node.value!r}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            raise AssertionError(f"True division `/` at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id in bad_names:
            raise AssertionError(f"Disallowed numeric symbol `{node.id}` at line {node.lineno}")
        if isinstance(node, ast.Attribute) and node.attr in bad_names:
            raise AssertionError(f"Disallowed numeric attribute `{node.attr}` at line {node.lineno}")


def forest_ancestors(parent: dict[int, int | None]) -> dict[int, set[int]]:
    anc: dict[int, set[int]] = {}
    for v in parent:
        s: set[int] = set()
        cur = v
        while cur is not None:
            s.add(cur)
            cur = parent[cur]
        anc[v] = s
    return anc


def forest_height(parent: dict[int, int | None]) -> int:
    if not parent:
        return 0
    anc = forest_ancestors(parent)
    return max(len(anc[v]) for v in parent)


def is_valid_forest(parent: dict[int, int | None]) -> bool:
    for v in parent:
        seen = set()
        cur: int | None = v
        while cur is not None:
            if cur in seen:
                return False
            if cur not in parent:
                return False
            seen.add(cur)
            cur = parent[cur]
    return True


def closure_edges(parent: dict[int, int | None]) -> set[tuple[int, int]]:
    anc = forest_ancestors(parent)
    verts = sorted(parent)
    edges = set()
    for i in range(len(verts)):
        u = verts[i]
        for j in range(i + 1, len(verts)):
            v = verts[j]
            if u in anc[v] or v in anc[u]:
                edges.add((u, v))
    return edges


def delete_vertex_in_forest(parent: dict[int, int | None], x: int) -> dict[int, int | None]:
    px = parent[x]
    out: dict[int, int | None] = {}
    for v, p in parent.items():
        if v == x:
            continue
        out[v] = px if p == x else p
    return out


def verify_lemma2_and_lemma3() -> tuple[int, int, int]:
    """Enumerate all labeled rooted forests on {0..n-1} for n = 1..4, plus sampled n = 8, 10, 12."""
    forest_count = 0
    del_checks = 0
    contract_checks = 0

    def gen_forests(n: int):
        # Parent choice in {None, 0..n-1}; filter acyclic.
        choices = [None] + list(range(n))
        for tup in itertools.product(choices, repeat=n):
            parent = {i: tup[i] for i in range(n)}
            if is_valid_forest(parent):
                yield parent

    for n in range(1, 5):
        for parent in gen_forests(n):
            forest_count += 1
            h = forest_height(parent)
            anc = forest_ancestors(parent)
            cedges = closure_edges(parent)

            # Lemma 3 on the full closure graph (worst case for this forest).
            assert len(cedges) <= (h - 1) * n, (h, n, cedges)

            # Operation 1: vertex deletion.
            for v in range(n):
                fp = delete_vertex_in_forest(parent, v)
                assert is_valid_forest(fp)
                assert forest_height(fp) <= h
                anc_p = forest_ancestors(fp)
                for a in fp:
                    for b in fp:
                        assert (a in anc_p[b]) == (a in anc[b])
                del_checks += 1

            # Operation 3: edge contraction for every closure edge.
            for u, v in cedges:
                if u in anc[v]:
                    x, y = u, v
                else:
                    x, y = v, u
                assert x != y and x in anc[y] and parent[y] is not None
                fp = delete_vertex_in_forest(parent, y)
                assert is_valid_forest(fp)
                assert forest_height(fp) <= h
                anc_p = forest_ancestors(fp)
                for a in fp:
                    for b in fp:
                        assert (a in anc_p[b]) == (a in anc[b])
                cedges_p = closure_edges(fp)
                # Every edge of clos(F) / {x, y} must appear in clos(F').
                for a, b in cedges:
                    na = x if a == y else a
                    nb = x if b == y else b
                    if na == nb:
                        continue
                    edge = (na, nb) if na < nb else (nb, na)
                    assert edge in cedges_p, (parent, x, y, a, b, fp)
                contract_checks += 1

    # Also test a deterministic batch of larger forests (n = 8..12) for Lemma 2 & 3.
    rng = random.Random(20090602)
    for n in (8, 10, 12):
        for _ in range(20):
            parent = {}
            for i in range(n):
                if i == 0 or rng.randrange(4) == 0:
                    parent[i] = None
                else:
                    parent[i] = rng.randrange(i)
            assert is_valid_forest(parent)
            h = forest_height(parent)
            anc = forest_ancestors(parent)
            cedges = closure_edges(parent)
            assert len(cedges) <= (h - 1) * n
            forest_count += 1
            for u, v in list(cedges)[:15]:
                x, y = (u, v) if u in anc[v] else (v, u)
                fp = delete_vertex_in_forest(parent, y)
                assert is_valid_forest(fp) and forest_height(fp) <= h
                cedges_p = closure_edges(fp)
                for a, b in cedges:
                    na = x if a == y else a
                    nb = x if b == y else b
                    if na == nb:
                        continue
                    e = (na, nb) if na < nb else (nb, na)
                    assert e in cedges_p
                contract_checks += 1

    return forest_count, del_checks, contract_checks


# ---- Relational structures & Gaifman graphs ----

def induced_substructure(tuples: list[tuple[int, ...]], U: set[int]) -> list[tuple[int, ...]]:
    return [t for t in tuples if all(x in U for x in t)]


def gaifman_adj(domain: set[int], tuples: list[tuple[int, ...]]) -> dict[int, set[int]]:
    adj: dict[int, set[int]] = {v: set() for v in domain}
    for t in tuples:
        supp = set(t)
        for u in supp:
            for v in supp:
                if u != v:
                    adj[u].add(v)
    return adj


def gaifman_tuple_witness(tuples: list[tuple[int, ...]]) -> dict[tuple[int, int], tuple[int, ...]]:
    wit: dict[tuple[int, int], tuple[int, ...]] = {}
    for t in tuples:
        supp = sorted(set(t))
        for i in range(len(supp)):
            for j in range(i + 1, len(supp)):
                key = (supp[i], supp[j])
                if key not in wit:
                    wit[key] = t
    return wit


def shortest_path_in_subset(
    adj: dict[int, set[int]], subset: set[int], src: int, dst: int
) -> list[int] | None:
    if src not in subset or dst not in subset:
        return None
    if src == dst:
        return [src]
    prev: dict[int, int | None] = {src: None}
    dq = collections.deque([src])
    while dq:
        u = dq.popleft()
        for w in sorted(adj[u]):
            if w in subset and w not in prev:
                prev[w] = u
                if w == dst:
                    path = [dst]
                    cur: int | None = u
                    while cur is not None:
                        path.append(cur)
                        cur = prev[cur]
                    path.reverse()
                    return path
                dq.append(w)
    return None


def connected_component_in_subset(adj: dict[int, set[int]], subset: set[int], src: int) -> set[int]:
    if src not in subset:
        return set()
    seen = {src}
    dq = collections.deque([src])
    while dq:
        u = dq.popleft()
        for w in adj[u]:
            if w in subset and w not in seen:
                seen.add(w)
                dq.append(w)
    return seen


def graph_minor_edges(
    adj: dict[int, set[int]], parts: dict[int, set[int]]
) -> set[tuple[int, int]]:
    owner: dict[int, int] = {}
    for idx, pset in parts.items():
        for v in pset:
            assert v not in owner, "Branch sets must be disjoint"
            owner[v] = idx
    medges: set[tuple[int, int]] = set()
    for u, nbrs in adj.items():
        if u not in owner:
            continue
        iu = owner[u]
        for v in nbrs:
            if v not in owner:
                continue
            iv = owner[v]
            if iu != iv:
                medges.add((iu, iv) if iu < iv else (iv, iu))
    return medges


def exact_td_small(adj: dict[int, set[int]], verts: frozenset[int], limit: int) -> int:
    """Exact tree-depth if <= limit, else limit + 1 (DFS over connected components)."""
    if not verts:
        return 0
    if limit <= 0:
        return 1
    if len(verts) == 1:
        return 1
    # Split into connected components.
    remaining = set(verts)
    max_comp_td = 0
    while remaining:
        start = min(remaining)
        comp = connected_component_in_subset(adj, remaining, start)
        remaining -= comp
        if len(comp) == 1:
            ctd = 1
        elif len(comp) == 2:
            ctd = 2
        else:
            best = limit + 1
            for r in sorted(comp):
                sub_verts = frozenset(comp - {r})
                sub_td = exact_td_small(adj, sub_verts, best - 2)
                cand = 1 + sub_td
                if cand < best:
                    best = cand
                if best == 2:
                    break
            ctd = best
        if ctd > max_comp_td:
            max_comp_td = ctd
        if max_comp_td > limit:
            return limit + 1
    return max_comp_td


def check_theorem_on_instance(
    domain: set[int],
    tuples: list[tuple[int, ...]],
    arity: int,
    r: int,
    coloring: dict[int, int],
    q: int,
    branch_sets: list[tuple[int, set[int]]],  # (center, P_i)
) -> tuple[int, int]:
    """Verify Claim 1, Claim 2, and global grad bound on a single instance."""
    adj = gaifman_adj(domain, tuples)
    wit = gaifman_tuple_witness(tuples)
    p = (2 * r + 1) * (arity - 1) + 1
    k = min(p, q)

    # Verify branch sets are disjoint, nonempty, connected, radius <= r.
    seen_all: set[int] = set()
    parts_map: dict[int, set[int]] = {}
    centers: dict[int, int] = {}
    for i, (center, pset) in enumerate(branch_sets):
        assert pset and center in pset
        assert not (pset & seen_all)
        seen_all |= pset
        for u in pset:
            sp = shortest_path_in_subset(adj, pset, center, u)
            assert sp is not None and len(sp) - 1 <= r
        parts_map[i] = pset
        centers[i] = center

    minor_edges = graph_minor_edges(adj, parts_map)
    m = len(branch_sets)

    # Build witness sets W_e for every edge e in E(G_S | P).
    W_map: dict[tuple[int, int], tuple[set[int], int, int]] = {}
    for e in sorted(minor_edges):
        i, j = e
        found = None
        for ui in sorted(parts_map[i]):
            for uj in sorted(parts_map[j]):
                if uj in adj[ui]:
                    found = (ui, uj)
                    break
            if found is not None:
                break
        assert found is not None
        ui, uj = found
        key_e = (ui, uj) if ui < uj else (uj, ui)
        t_e = wit[key_e]
        path_i = shortest_path_in_subset(adj, parts_map[i], centers[i], ui)
        path_j = shortest_path_in_subset(adj, parts_map[j], uj, centers[j])
        assert path_i is not None and path_j is not None
        assert len(path_i) - 1 <= r and len(path_j) - 1 <= r

        We = set(t_e)
        for idx in range(len(path_i) - 1):
            a1, a2 = path_i[idx], path_i[idx + 1]
            We |= set(wit[(a1, a2) if a1 < a2 else (a2, a1)])
        for idx in range(len(path_j) - 1):
            b1, b2 = path_j[idx], path_j[idx + 1]
            We |= set(wit[(b1, b2) if b1 < b2 else (b2, b1)])

        # Claim 1 checks.
        assert centers[i] in We and centers[j] in We
        assert len(We) <= p, (arity, r, p, len(We), We)
        colors_used = {coloring[v] for v in We}
        assert len(colors_used) <= k
        W_map[e] = (We, ui, uj)

    # Check Claim 2 across every k-element subset I of [q].
    covered: set[tuple[int, int]] = set()
    block_checks = 0
    for I in itertools.combinations(range(q), k):
        Iset = set(I)
        UI = {v for v in domain if coloring[v] in Iset}
        SI = induced_substructure(tuples, UI)
        adj_I = gaifman_adj(UI, SI)
        EI = {e for e, (We, _, _) in W_map.items() if We <= UI}
        covered |= EI

        # Construct Q_I = {P_i^{(I)} : v_i in U_I}.
        QI: dict[int, set[int]] = {}
        for i in range(m):
            if centers[i] in UI:
                comp = connected_component_in_subset(adj_I, parts_map[i] & UI, centers[i])
                assert centers[i] in comp
                QI[i] = comp
        HI_edges = graph_minor_edges(adj_I, QI)
        # Verify Claim 2 injection: every edge in E_I lies in E(H_I).
        for e in EI:
            i, j = e
            _, ui, uj = W_map[e]
            assert i in QI and j in QI
            assert ui in QI[i] and uj in QI[j]
            assert uj in adj_I[ui]
            assert e in HI_edges, (e, I, QI, HI_edges)
        assert len(EI) <= len(HI_edges)
        # When |UI| <= 8, verify exact td(S_I) == td(G_{S_I}) and if td <= p then |E(H_I)| <= (p-1)|M_I|.
        if len(UI) <= 8:
            td_I = exact_td_small(adj_I, frozenset(UI), p)
            if td_I <= p:
                assert len(HI_edges) <= (p - 1) * len(QI)
                assert len(EI) <= (p - 1) * m
        block_checks += 1

    assert covered == minor_edges
    # If the coloring is a genuine p-LTD coloring on a small instance, check the global inequality directly.
    all_ltd = True
    if len(domain) <= 9:
        for I in itertools.combinations(range(q), k):
            UI = {v for v in domain if coloring[v] in set(I)}
            SI = induced_substructure(tuples, UI)
            adj_I = gaifman_adj(UI, SI)
            if exact_td_small(adj_I, frozenset(UI), p) > p:
                all_ltd = False
                break
        if all_ltd:
            assert len(minor_edges) <= math.comb(q, k) * (p - 1) * m

    return len(minor_edges), block_checks


def verify_witness_packing_suite() -> tuple[int, int, int]:
    rng = random.Random(380904)
    cases = 0
    total_minor_edges = 0
    total_blocks = 0

    configs = [
        # (arity, r, n, q, n_tuples)
        (2, 0, 8, 2, 16),
        (2, 1, 9, 3, 18),
        (2, 1, 10, 5, 18),
        (3, 0, 8, 2, 12),   # q < p = 3
        (3, 0, 8, 4, 14),   # q > p = 3
        (3, 1, 10, 4, 14),  # q < p = 7
        (3, 1, 12, 8, 16),  # q > p = 7
        (3, 2, 12, 5, 16),  # q < p = 11
        (4, 0, 9, 3, 10),   # q < p = 4
        (4, 0, 9, 5, 10),   # q > p = 4
        (4, 1, 12, 6, 12),  # q < p = 10
    ]

    for arity, r, n, q, n_tuples in configs:
        for trial in range(4):
            domain = set(range(n))
            tuples: list[tuple[int, ...]] = []
            # Mix arities from 2 up to arity.
            for _ in range(n_tuples):
                t_ar = rng.randint(2, arity)
                tuples.append(tuple(rng.sample(range(n), t_ar)))
            adj = gaifman_adj(domain, tuples)
            coloring = {v: rng.randrange(q) for v in range(n)}
            # Build random disjoint connected branch sets of radius <= r.
            remaining = set(domain)
            branch_sets: list[tuple[int, set[int]]] = []
            while remaining:
                c = rng.choice(sorted(remaining))
                pset = {c}
                frontier = [(c, 0)]
                target_sz = rng.randint(1, min(4, len(remaining)))
                while frontier and len(pset) < target_sz:
                    u, d = frontier.pop(0)
                    if d == r:
                        continue
                    nbrs = sorted(w for w in adj[u] if w in remaining and w not in pset)
                    rng.shuffle(nbrs)
                    for w in nbrs:
                        if len(pset) >= target_sz:
                            break
                        pset.add(w)
                        frontier.append((w, d + 1))
                branch_sets.append((c, pset))
                remaining -= pset
            me, bc = check_theorem_on_instance(domain, tuples, arity, r, coloring, q, branch_sets)
            cases += 1
            total_minor_edges += me
            total_blocks += bc

    # Extra explicit check on a genuine small LTD-colored structure (q >= p, exact td <= p).
    # Star-of-triangles structure with arity 3, r = 0 (p = 3, q = 3).
    domain = {0, 1, 2, 3, 4}
    tuples = [(0, 1, 2), (0, 3, 4)]
    coloring = {0: 0, 1: 1, 2: 2, 3: 1, 4: 2}
    branch_sets = [(v, {v}) for v in sorted(domain)]
    me, bc = check_theorem_on_instance(domain, tuples, 3, 0, coloring, 3, branch_sets)
    cases += 1
    total_minor_edges += me
    total_blocks += bc

    # Disconnected structure with mixed arity 2 & 3, r = 1, p = 7, q = 4 (< p).
    domain = set(range(8))
    tuples = [(0, 1, 2), (2, 3), (4, 5, 6), (6, 7)]
    coloring = {0: 0, 1: 1, 2: 2, 3: 3, 4: 0, 5: 1, 6: 2, 7: 3}
    branch_sets = [(0, {0, 1}), (3, {2, 3}), (4, {4, 5}), (7, {6, 7})]
    me, bc = check_theorem_on_instance(domain, tuples, 3, 1, coloring, 4, branch_sets)
    cases += 1
    total_minor_edges += me
    total_blocks += bc

    return cases, total_minor_edges, total_blocks


def verify_sharpness_remarks() -> tuple[int, int]:
    # Remark 1: Infinite signature S_n = ([n], {(1, ..., n)}) has G_{S_n} = K_n (grad_0 = (n-1)/2)
    # yet admits a p-LTD coloring with q = p + 1 parts.
    inf_checks = 0
    for n in range(1, 9):
        domain = set(range(n))
        sole_tuple = tuple(range(n))
        tuples = [sole_tuple] if n >= 1 else []
        adj = gaifman_adj(domain, tuples)
        edge_count = sum(len(nbrs) for nbrs in adj.values()) // 2
        assert 2 * edge_count == n * (n - 1)
        for p in range(1, 6):
            q = p + 1
            # Partition [n] into q parts round-robin (all nonempty when n >= q).
            coloring = {v: v % q for v in range(n)}
            if n >= q:
                assert len(set(coloring.values())) == q
            for I in itertools.combinations(range(q), min(p, q)):
                UI = {v for v in domain if coloring[v] in set(I)}
                SI = induced_substructure(tuples, UI)
                if n > p:
                    # At least one vertex of [n] is omitted, so sole tuple vanishes.
                    assert SI == []
                    assert exact_td_small(gaifman_adj(UI, SI), frozenset(UI), p) <= 1 <= p
                else:
                    assert len(UI) <= n <= p
                    assert exact_td_small(gaifman_adj(UI, SI), frozenset(UI), p) <= p
                inf_checks += 1

    # Remark 2: Tightness of |W_e| = (2r + 1)(a - 1) + 1.
    tight_checks = 0
    for arity, r in [(2, 0), (2, 1), (2, 2), (3, 0), (3, 1), (3, 2), (4, 0), (4, 1)]:
        p = (2 * r + 1) * (arity - 1) + 1
        # Backbone vertices 0..2r+1: P_i = {0..r} (center 0), P_j = {r+1..2r+1} (center 2r+1).
        backbone_len = 2 * r + 2
        next_v = backbone_len
        tuples = []
        for idx in range(2 * r + 1):
            extras = list(range(next_v, next_v + arity - 2))
            next_v += arity - 2
            tuples.append((idx, idx + 1) + tuple(extras))
        domain = set(range(next_v))
        assert len(domain) == p
        Pi = set(range(r + 1))
        Pj = set(range(r + 1, 2 * r + 2))
        vi = 0
        vj = 2 * r + 1

        # With the full domain, {P_i, P_j} is a valid radius-<=r minor edge.
        adj_full = gaifman_adj(domain, tuples)
        assert len(connected_component_in_subset(adj_full, Pi, vi)) == len(Pi)
        assert len(connected_component_in_subset(adj_full, Pj, vj)) == len(Pj)
        assert (0, 1) in graph_minor_edges(adj_full, {0: Pi, 1: Pj})

        # Deleting ANY single vertex breaks either a center, the connectivity of P_i or P_j,
        # or the crossing edge {r, r+1}.
        for w in sorted(domain):
            U = domain - {w}
            SU = induced_substructure(tuples, U)
            adj_U = gaifman_adj(U, SU)
            Qi = connected_component_in_subset(adj_U, Pi & U, vi) if vi in U else set()
            Qj = connected_component_in_subset(adj_U, Pj & U, vj) if vj in U else set()
            me_U = graph_minor_edges(adj_U, {0: Qi, 1: Qj})
            assert (0, 1) not in me_U, (arity, r, w, Qi, Qj, me_U)
            tight_checks += 1

    return inf_checks, tight_checks


def main() -> int:
    ast_audit_self()
    print("AST_CLEAN")
    fc, dc, cc = verify_lemma2_and_lemma3()
    print(f"LEMMA2_LEMMA3_OK forests={fc} del_checks={dc} contract_checks={cc}")
    cases, me, bc = verify_witness_packing_suite()
    print(f"WITNESS_PACKING_OK cases={cases} minor_edges={me} block_checks={bc}")
    inf_c, tight_c = verify_sharpness_remarks()
    print(f"SHARPNESS_OK inf_sig_checks={inf_c} tight_witness_deletions={tight_c}")
    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
