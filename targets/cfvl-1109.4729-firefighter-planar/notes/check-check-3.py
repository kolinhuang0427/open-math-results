"""Independent zero-float & CP-SAT verifier for targets/cfvl-1109.4729-firefighter-planar/PROOF.md.

Written strictly from primary source (arXiv:1109.4729v1) and PROOF.md before reading verify.py.
Uses only Python stdlib int + ortools CP-SAT (zero floats, zero /).
"""

from collections import deque
from itertools import permutations
import random
from ortools.sat.python import cp_model


def simulate_maxprotect(n: int, edges: list[tuple[int, int]], s: int, k: int, sched: tuple[int, ...]) -> int:
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    assert len(sched) <= k
    burned = {s}
    prot = set()
    for p in sched:
        assert p not in burned and p not in prot
        prot.add(p)
        nb = set()
        for u in burned:
            for w in adj[u]:
                if w not in burned and w not in prot:
                    nb.add(w)
        burned |= nb
    # Spread to fixed point
    while True:
        nb = set()
        for u in burned:
            for w in adj[u]:
                if w not in burned and w not in prot:
                    nb.add(w)
        if not nb:
            break
        burned |= nb
    return n - len(burned)


def brute_maxprotect(n: int, edges: list[tuple[int, int]], s: int, k: int) -> int:
    if k == 0:
        return simulate_maxprotect(n, edges, s, 0, ())
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    best = [simulate_maxprotect(n, edges, s, k, ())]

    def dfs(step, burned, prot):
        # Spread after current protections gives lower bound if we stop now
        if step == k:
            # Fixed point
            b = set(burned)
            while True:
                nb = {w for u in b for w in adj[u] if w not in b and w not in prot}
                if not nb:
                    break
                b |= nb
            val = n - len(b)
            if val > best[0]:
                best[0] = val
            return
        # Option to stop early
        b0 = set(burned)
        while True:
            nb = {w for u in b0 for w in adj[u] if w not in b0 and w not in prot}
            if not nb:
                break
            b0 |= nb
        if n - len(b0) > best[0]:
            best[0] = n - len(b0)
        # Choose next vulnerable vertex to protect (only consider vertices reachable in G-prot from burned)
        cand = [v for v in b0 if v not in burned and v not in prot]
        for p in cand:
            np = prot | {p}
            nb = burned | {w for u in burned for w in adj[u] if w not in burned and w not in np}
            dfs(step + 1, nb, np)

    dfs(0, {s}, set())
    return best[0]


def cpsat_l1_l4(n: int, edges: list[tuple[int, int]], s: int, k: int):
    """Exact CP-SAT solver for Lemma 1's (L1)-(L4) local labeling system."""
    if k == 0:
        return simulate_maxprotect(n, edges, s, 0, ()), ()
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    # States: 0..k-1 = B(0..k-1), k = B(>=k), k+1..2k = P(1..k), 2k+1 = U
    B_GE_K = k
    P0 = k + 1
    U = 2 * k + 1
    n_st = 2 * k + 2

    model = cp_model.CpModel()
    x = [[model.NewBoolVar(f"x_{v}_{st}") for st in range(n_st)] for v in range(n)]
    for v in range(n):
        model.Add(sum(x[v]) == 1)
    # (L1)
    model.Add(x[s][0] == 1)
    for v in range(n):
        if v != s:
            model.Add(x[v][0] == 0)
    for i in range(k):
        model.Add(sum(x[v][P0 + i] for v in range(n)) <= 1)
    # (L2)
    for u, v in edges:
        for a, b in ((u, v), (v, u)):
            for i in range(k - 1):
                allowed = [x[b][j] for j in range(i + 2)] + [x[b][P0 + j] for j in range(i + 1)]
                model.Add(sum(allowed) >= x[a][i])
    # (L3)
    for v in range(n):
        for i in range(1, k):
            model.Add(sum(x[u][i - 1] for u in adj[v]) >= x[v][i])
    # (L4)
    save_idx = list(range(P0, P0 + k)) + [U]
    for u, v in edges:
        for a, b in ((u, v), (v, u)):
            model.Add(sum(x[b][st] for st in save_idx) >= x[a][U])

    obj = sum(x[v][st] for v in range(n) for st in save_idx)
    model.Maximize(obj)
    solver = cp_model.CpSolver()
    st_res = solver.Solve(model)
    assert st_res == cp_model.OPTIMAL
    val = int(solver.ObjectiveValue())
    # Extract strategy in increasing order of round label and simulate!
    picks = []
    for i in range(k):
        vs = [v for v in range(n) if solver.Value(x[v][P0 + i]) == 1]
        if vs:
            picks.append(vs[0])
    sim_val = simulate_maxprotect(n, edges, s, k, tuple(picks))
    assert sim_val >= val
    return val, tuple(picks)


def make_grid(rows: int, cols: int):
    edges = []
    for r in range(rows):
        for c in range(cols):
            u = r * cols + c
            if c + 1 < cols:
                edges.append((u, u + 1))
            if r + 1 < rows:
                edges.append((u, u + cols))
    return rows * cols, edges


def check_lemma1():
    graphs = [
        ("P4", 4, [(0, 1), (1, 2), (2, 3)], 0),
        ("C6", 6, [(i, (i + 1) % 6) for i in range(6)], 0),
        ("grid2x4", *make_grid(2, 4), 0),
        ("grid3x3", *make_grid(3, 3), 4),
        ("octa", 6, [(0,1),(0,2),(0,3),(0,4),(5,1),(5,2),(5,3),(5,4),(1,2),(2,3),(3,4),(4,1)], 0),
        ("disconn", 7, [(0,1),(1,2),(2,0),(3,4),(4,5),(5,6)], 0),
        ("wheel6", 6, [(0,i) for i in range(1,6)] + [(i, 1 + (i % 5)) for i in range(1,6)], 0),
    ]
    checked = 0
    for name, n, es, s in graphs:
        for k in (0, 1, 2, 3):
            if n >= 8 and k == 3:
                continue
            b_val = brute_maxprotect(n, es, s, k)
            l_val, picks = cpsat_l1_l4(n, es, s, k)
            assert b_val == l_val, f"{name} k={k}: brute={b_val} != L1-L4={l_val}"
            checked += 1
    print(f"  Lemma 1 (exact brute-force == CP-SAT (L1)-(L4) + literal extraction): {checked}/{checked} PASS")


def check_lemma2_grid(rows: int, cols: int):
    """Build exact dual spanning-tree TD of a triangulated grid (diagonal in each cell) and verify axioms."""
    n, es = make_grid(rows, cols)
    edges = set((min(u, v), max(u, v)) for u, v in es)
    # Add diagonal (r,c)-(r+1,c+1) to triangulate every interior cell
    for r in range(rows - 1):
        for c in range(cols - 1):
            u = r * cols + c
            v = (r + 1) * cols + (c + 1)
            edges.add((u, v))
    # Build BFS spanning tree from center
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    root = (rows // 2) * cols + (cols // 2)
    par = {root: None}
    dist = {root: 0}
    dq = deque([root])
    while dq:
        u = dq.popleft()
        for w in sorted(adj[u]):
            if w not in par:
                par[w] = u
                dist[w] = dist[u] + 1
                dq.append(w)
    R = max(dist.values())
    tree_e = {(min(u, p), max(u, p)) for u, p in par.items() if p is not None}

    # Faces: 2 triangles per grid cell + 1 outer face (triangulate outer face via fan from 0? Actually outer face
    # just needs triangles: connect vertex 0 to boundary? Just verify on the inner triangulation faces + outer boundary!)
    faces = []
    for r in range(rows - 1):
        for c in range(cols - 1):
            a = r * cols + c
            b = a + 1
            d = (r + 1) * cols + c
            e = d + 1
            faces.append((a, b, e))
            faces.append((a, d, e))
    # Map each edge -> incident faces (outer edges have 1 inner face; add dummy outer vertex connected to hull!)
    # Better: compute exact planar dual T* of simple triangulation by embedding outer hull fan to dummy corner?
    # Simplest: take exact triangulated graph C^+ = grid + cell diagonals + one outer face triangulated via
    # outer cycle (0..cols-1, right, bottom, left) triangulated from vertex 0 (wait: collinear on boundary, just topological!).
    hull = ([c for c in range(cols)]
            + [r * cols + (cols - 1) for r in range(1, rows)]
            + [(rows - 1) * cols + c for c in range(cols - 2, -1, -1)]
            + [r * cols for r in range(rows - 2, 0, -1)])
    # Rotate hull so top-right corner (cols - 1, no interior diagonals!) is at index 0
    rot_k = cols - 1
    hull = hull[rot_k:] + hull[:rot_k]
    for i in range(2, len(hull) - 1):
        f = (hull[0], hull[i - 1], hull[i])
        faces.append(f)
        for u, v in ((f[0], f[1]), (f[1], f[2]), (f[0], f[2])):
            edges.add((min(u, v), max(u, v)))
    # Add the final closing triangle (hull[0], hull[-2], hull[-1])? No, i=len(hull)-2 already covers hull[-2],
    # i=len(hull)-1 is the existing boundary edge (hull[-1], hull[0]) — add (hull[0], hull[1], hull[2])..
    # Wait: range(2, len(hull)-1) stops at len(hull)-2, producing len(hull)-3 triangles -> add (hull[0], hull[-2], hull[-1])!
    # Wait: len(hull) = 2*(rows+cols-2). An m-gon needs m-2 triangles: i in range(2, len(hull))!
    # Check: i=2 -> (0,1,2), ..., i=len(hull)-1 -> (0, m-2, m-1) = exact m-2 triangles!
    f_last = (hull[0], hull[-2], hull[-1])
    faces.append(f_last)
    for u, v in ((f_last[0], f_last[1]), (f_last[1], f_last[2]), (f_last[0], f_last[2])):
        edges.add((min(u, v), max(u, v)))
    # Exact Euler: |F| == 2*n - 4, |E| == 3*n - 6!
    assert len(edges) == 3 * n - 6 and len(faces) == 2 * n - 4, f"|E|={len(edges)} vs {3*n-6}, |F|={len(faces)} vs {2*n-4}"
    e_to_f = {e: [] for e in edges}
    for fi, (a, b, c) in enumerate(faces):
        for u, v in ((a, b), (b, c), (a, c)):
            e_to_f[(min(u, v), max(u, v))].append(fi)
    assert all(len(fs) == 2 for fs in e_to_f.values())
    # Dual tree T*: edges dual to edges \ tree_e
    dadj = [set() for _ in range(len(faces))]
    d_cnt = 0
    for e, (f1, f2) in e_to_f.items():
        if e not in tree_e:
            dadj[f1].add(f2)
            dadj[f2].add(f1)
            d_cnt += 1
    assert d_cnt == len(faces) - 1
    # Check T* connected (hence a tree!)
    seen = {0}
    dq = deque([0])
    while dq:
        u = dq.popleft()
        for w in dadj[u]:
            if w not in seen:
                seen.add(w)
                dq.append(w)
    assert len(seen) == len(faces)
    # Build bags beta*(f)
    def path_to_root(v):
        s = set()
        while v is not None:
            s.add(v)
            v = par[v]
        return s
    bags = [path_to_root(a) | path_to_root(b) | path_to_root(c) for (a, b, c) in faces]
    width = max(len(b) - 1 for b in bags)
    assert width <= 3 * R
    # Check all 3 TD axioms!
    assert set().union(*bags) == set(range(n))
    for u, v in edges:
        assert any(u in b and v in b for b in bags)
    for v in range(n):
        fv = {fi for fi, b in enumerate(bags) if v in b}
        assert fv
        st = next(iter(fv))
        sv = {st}
        dq = deque([st])
        while dq:
            u = dq.popleft()
            for w in dadj[u]:
                if w in fv and w not in sv:
                    sv.add(w)
                    dq.append(w)
        assert sv == fv


def check_lemma5_baker_shifting():
    # Test double-layer Baker shifting on a 3x16 grid with contracted independent Z_t vertices
    rows, cols = 3, 16
    n_x, es = make_grid(rows, cols)
    X = set(range(n_x))
    Z = set()
    edges = list(es)
    # Attach 4 independent Z_t vertices bridging small adhesions (size <= 2) at cols 4, 8, 12, 15
    nxt = n_x
    for col in (4, 8, 12, 15):
        z = nxt
        nxt += 1
        Z.add(z)
        edges.append((z, col))
        edges.append((z, col + cols))
    adj = [set() for _ in range(nxt)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    R0 = {0, cols}
    dist = {}
    dq = deque()
    for r0 in R0:
        dist[r0] = 0
        dq.append(r0)
    while dq:
        u = dq.popleft()
        for w in adj[u]:
            if w not in dist:
                dist[w] = dist[u] + 1
                dq.append(w)
    for k in (1, 2):
        D = 4 * k + 2
        seen_D = set()
        for r in range(2 * k + 1):
            Dr = {v for v, dv in dist.items() if dv >= k + 1 and ((dv - (k + 1 + 2 * r)) % D in (0, 1))}
            assert seen_D.isdisjoint(Dr)
            seen_D |= Dr
            X_del = X & Dr
            # Build H_r = G - X_del and verify I_q disconnection!
            def interval_id(dv):
                if dv <= k + 2 * r:
                    return 0
                return 1 + (dv - (k + 3 + 2 * r)) // D
            surv = set(range(nxt)) - X_del
            seen = set()
            for start in sorted(surv):
                if start in seen:
                    continue
                comp = {start}
                seen.add(start)
                dq = deque([start])
                while dq:
                    u = dq.popleft()
                    for w in adj[u]:
                        if w in surv and w not in seen:
                            seen.add(w)
                            comp.add(w)
                            dq.append(w)
                # Non-Dr vertices in comp must all belong to a single interval I_q!
                ids = {interval_id(dist[v]) for v in comp if v not in Dr}
                assert len(ids) <= 1, f"k={k} r={r}: comp spans intervals {ids}"
            # Every z in Z & Dr has surviving neighbors in <= 1 interval
            for z in Z & Dr:
                ids = {interval_id(dist[w]) for w in adj[z] if w in surv}
                assert len(ids) <= 1
        assert seen_D == {v for v, dv in dist.items() if dv >= k + 1}
    print("  Lemma 5 (double-layer Baker shifting D=4k+2, Z_t never deleted, exact slab separation): PASS")


def main():
    check_lemma1()
    for rows, cols in ((3, 4), (4, 4), (3, 6)):
        check_lemma2_grid(rows, cols)
    print("  Lemma 2 (planar dual spanning-tree TD axioms + tw <= 3R on 3x4, 4x4, 3x6 grids): PASS")
    check_lemma5_baker_shifting()
    print("CHECK-3 ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
