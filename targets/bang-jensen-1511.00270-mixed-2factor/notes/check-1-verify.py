"""Independent exact verifier for targets/bang-jensen-1511.00270-mixed-2factor.

Written from scratch directly from arXiv:1511.00270v1 and PROOF.md,
WITHOUT reading verify.py. Zero floating point.
"""

from collections import deque
import itertools
import random


def build_digraph(n, clauses):
    """Exact PROOF.md construction Phi -> D_Phi (clauses: list of 3-tuples of nonzero ints)."""
    used = sorted({abs(lit) for cl in clauses for lit in cl})
    remap = {v: i + 1 for i, v in enumerate(used)}
    np = len(used)
    m = len(clauses)
    arcs = []
    verts = {'w0'}
    for i in range(1, np + 1):
        verts.add(('s', i))
        verts.add(('t', i))
    for i in range(1, np):
        arcs.append((('t', i), ('s', i + 1)))
    arcs.append((('t', np), 'w0'))
    arcs.append(('w0', ('s', 1)))

    # Group occurrences by variable and polarity
    pos_occ = {i: [] for i in range(1, np + 1)}  # positive literal -> goes on P^-
    neg_occ = {i: [] for i in range(1, np + 1)}  # negative literal -> goes on P^+
    for j, cl in enumerate(clauses, 1):
        cj = ('c', j)
        verts.add(cj)
        for r, lit in enumerate(cl, 1):
            vi = remap[abs(lit)]
            p, q = ('p', j, r), ('q', j, r)
            d1, d2, d3 = ('d1', j, r), ('d2', j, r), ('d3', j, r)
            verts.update([p, q, d1, d2, d3])
            arcs.extend([
                (p, q), (p, d1), (q, d2), (d1, d2), (d1, d3), (d2, d3),
                (p, cj), (q, cj),
            ])
            if lit > 0:
                pos_occ[vi].append((j, r))
            else:
                neg_occ[vi].append((j, r))

    for i in range(1, np + 1):
        for occ, sgn in [(neg_occ[i], '+'), (pos_occ[i], '-')]:
            prev = ('s', i)
            for j, r in occ:
                arcs.append((prev, ('p', j, r)))
                prev = ('q', j, r)
            arcs.append((prev, ('t', i)))

    # Verify simple oriented graph: no loops, no parallel arcs, no 2-cycles
    arc_set = set(arcs)
    assert len(arc_set) == len(arcs), "Parallel arc!"
    for u, v in arcs:
        assert u != v and (v, u) not in arc_set, ("Loop or 2-cycle!", u, v)
    assert len(verts) == 2 * np + 16 * m + 1
    return verts, arcs, np, used


def is_dag(verts, arcs):
    indeg = {v: 0 for v in verts}
    adj = {v: [] for v in verts}
    for u, v in arcs:
        indeg[v] += 1
        adj[u].append(v)
    q = deque(v for v in verts if indeg[v] == 0)
    cnt = 0
    while q:
        u = q.popleft()
        cnt += 1
        for w in adj[u]:
            indeg[w] -= 1
            if indeg[w] == 0:
                q.append(w)
    return cnt == len(verts)


def all_dicycles(verts, arcs):
    """Enumerate ALL simple directed cycles (all pass through w0 since D - w0 is a DAG!)."""
    assert is_dag(verts - {'w0'}, [(u, v) for u, v in arcs if u != 'w0' and v != 'w0'])
    adj = {v: [] for v in verts}
    for u, v in arcs:
        adj[u].append(v)
    cycles = []
    def dfs(u, path, in_path):
        for w in adj[u]:
            if w == 'w0':
                cycles.append(tuple(path))
            elif w not in in_path:
                in_path.add(w)
                path.append(w)
                dfs(w, path, in_path)
                path.pop()
                in_path.remove(w)
    dfs('w0', ['w0'], {'w0'})
    return cycles


def has_undirected_2factor(rem_verts, ug_adj):
    """Exact backtracking search for a 2-factor in UG[rem_verts].
    Each vertex must have degree exactly 2 in chosen edges.
    (Note: in any simple graph, a 2-regular spanning subgraph IS a disjoint union of cycles len >= 3!)
    """
    rem = set(rem_verts)
    if not rem:
        return True
    adj = {v: [w for w in ug_adj[v] if w in rem] for v in rem}
    if any(len(adj[v]) < 2 for v in rem):
        return False
    # Branch on choosing 2 incident edges at vertex with fewest remaining candidates (MRV + unit propagation)
    def solve(need, edges_pool):
        # need[v] in {0, 1, 2}; edges_pool[v] = set of undecided neighbors
        # Propagate forced edges
        changes = []
        changed = True
        while changed:
            changed = False
            for v, nd in need.items():
                ep = edges_pool[v]
                if nd < 0 or len(ep) < nd:
                    undo(need, edges_pool, changes)
                    return False
                if nd == 0 and ep:
                    for w in list(ep):
                        ep.remove(w)
                        edges_pool[w].remove(v)
                        changes.append(('rem', v, w))
                    changed = True
                elif nd > 0 and len(ep) == nd:
                    for w in list(ep):
                        ep.remove(w)
                        edges_pool[w].remove(v)
                        need[v] -= 1
                        need[w] -= 1
                        changes.append(('add', v, w))
                    changed = True
        # Pick vertex with need > 0 and min len(edges_pool)
        cand = [v for v, nd in need.items() if nd > 0]
        if not cand:
            return True
        v = min(cand, key=lambda x: len(edges_pool[x]))
        w = next(iter(edges_pool[v]))
        # Branch 1: pick edge (v, w)
        edges_pool[v].remove(w)
        edges_pool[w].remove(v)
        need[v] -= 1
        need[w] -= 1
        if solve(need, edges_pool):
            return True
        need[v] += 1
        need[w] += 1
        # Branch 2: forbid edge (v, w)
        if solve(need, edges_pool):
            return True
        edges_pool[v].add(w)
        edges_pool[w].add(v)
        undo(need, edges_pool, changes)
        return False

    def undo(need, edges_pool, changes):
        for kind, v, w in reversed(changes):
            edges_pool[v].add(w)
            edges_pool[w].add(v)
            if kind == 'add':
                need[v] += 1
                need[w] += 1

    need = {v: 2 for v in rem}
    pool = {v: set(adj[v]) for v in rem}
    return solve(need, pool)


def verify_instance(name, n, clauses):
    verts, arcs, np, used = build_digraph(n, clauses)
    ug_adj = {v: set() for v in verts}
    for u, v in arcs:
        ug_adj[u].add(v)
        ug_adj[v].add(u)
    # Exact 3-SAT check
    sat = any(
        all(any((lit > 0 and assign[abs(lit) - 1]) or (lit < 0 and not assign[abs(lit) - 1]) for lit in cl) for cl in clauses)
        for assign in itertools.product((False, True), repeat=n)
    )
    dicyc = all_dicycles(verts, arcs)
    assert len(dicyc) == (1 << np), (name, len(dicyc), 1 << np)
    found_2f = any(has_undirected_2factor(verts - set(c1), ug_adj) for c1 in dicyc)
    assert found_2f == sat, (name, sat, found_2f)
    print(f"{name}: |V|={len(verts)}, dicycles={len(dicyc)}, sat={sat}, D1-2F={found_2f} OK")


def main():
    instances = [
        ("1var-SAT", 1, [(1, 1, 1)]),
        ("1var-UNSAT", 1, [(1, 1, 1), (-1, -1, -1)]),
        ("dup-var-SAT", 2, [(2, 2, -2)]),  # drops unused x_1!
        ("2var-XOR-SAT", 2, [(1, 2, 2), (-1, -2, -2)]),
        ("2var-all4-UNSAT", 2, [(1, 2, 2), (1, -2, -2), (-1, 2, 2), (-1, -2, -2)]),
        ("3var-7cl-SAT", 3, [(1, 2, 3), (1, 2, -3), (1, -2, 3), (1, -2, -3), (-1, 2, 3), (-1, 2, -3), (-1, -2, 3)]),
        ("3var-8cl-UNSAT", 3, [(s1 * 1, s2 * 2, s3 * 3) for s1 in (1, -1) for s2 in (1, -1) for s3 in (1, -1)]),
    ]
    for name, n, cls in instances:
        verify_instance(name, n, cls)
    # Plus 10 random 3-SAT instances (n=3, m=4..7)
    rng = random.Random(606)
    for t in range(10):
        m = rng.randint(4, 7)
        cls = [tuple(rng.choice((1, -1)) * rng.randint(1, 3) for _ in range(3)) for _ in range(m)]
        verify_instance(f"rand-{t}", 3, cls)
    print("PASS")


if __name__ == "__main__":
    main()
