"""Exact zero-float verification of the IS -> MaxDiCut reduction on D(1,1)."""


def build_DG(n, g_edges):
    m = len(g_edges)
    N = 1 + n + 3 * m
    arcs = [(0, 1 + v) for v in range(n)]
    layers = [0] * N
    for v in range(n):
        layers[1 + v] = 1
    for idx, (u, v) in enumerate(g_edges):
        a = 1 + n + 3 * idx
        b = a + 1
        c = a + 2
        layers[a] = 2
        layers[b] = 3
        layers[c] = 4
        arcs.extend([(1 + u, a), (a, b), (1 + v, b), (b, c)])
    return N, arcs, layers


def check_DG_props(N, arcs, layers):
    aset = set(arcs)
    assert len(aset) == len(arcs), "duplicate arc"
    ind = [0] * N
    outd = [0] * N
    adj = [set() for _ in range(N)]
    for x, y in arcs:
        assert 0 <= x < N and 0 <= y < N and x != y
        assert (y, x) not in aset, "antiparallel arc"
        assert layers[x] < layers[y], "not layered DAG"
        outd[x] += 1
        ind[y] += 1
        adj[x].add(y)
        adj[y].add(x)

    # Connected
    seen = {0}
    stack = [0]
    while stack:
        w = stack.pop()
        for t in adj[w]:
            if t not in seen:
                seen.add(t)
                stack.append(t)
    assert len(seen) == N, "not connected"

    # D(1, 1)
    for v in range(N):
        assert ind[v] <= 1 or outd[v] <= 1, f"vertex {v} violates D(1,1)"

    # Girth >= 5 (no C3, no C4 in underlying undirected graph)
    for u in range(N):
        for v in adj[u]:
            if v > u:
                assert not (adj[u] & adj[v]), f"triangle {u}-{v}"
    for u in range(N):
        two = {}
        for v in adj[u]:
            for w in adj[v]:
                if w != u:
                    assert w not in two, f"4-cycle {u}-{two[w]}-{w}-{v}"
                    two[w] = v


def max_dicut_all(N, arcs):
    best = 0
    for mask in range(1 << N):
        cut = 0
        for x, y in arcs:
            if not ((mask >> x) & 1) and ((mask >> y) & 1):
                cut += 1
        if cut > best:
            best = cut
    return best


def max_is(n, g_edges):
    adj = [0] * n
    for u, v in g_edges:
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    best = 0
    for mask in range(1 << n):
        ok = True
        for u in range(n):
            if ((mask >> u) & 1) and (adj[u] & mask):
                ok = False
                break
        if ok:
            sz = mask.bit_count()
            if sz > best:
                best = sz
    return best


def test_nand_gadget():
    # 0=u, 1=v, 2=a, 3=b, 4=c
    gadget = [(0, 2), (2, 3), (1, 3), (3, 4)]
    for xu in (0, 1):
        for xv in (0, 1):
            mx = 0
            for xa in (0, 1):
                for xb in (0, 1):
                    for xc in (0, 1):
                        col = (xu, xv, xa, xb, xc)
                        val = sum(1 for p, q in gadget if col[p] == 0 and col[q] == 1)
                        if val > mx:
                            mx = val
            expected = 2 - xu * xv
            assert mx == expected, f"({xu},{xv}): got {mx}, expected {expected}"
    print("TEST 1 PASS: 4-arc NAND gadget exact over all 32 assignments")


def test_reduction_exact():
    cases = [
        ("K2", 2, [(0, 1)]),
        ("P3", 3, [(0, 1), (1, 2)]),
        ("K3", 3, [(0, 1), (1, 2), (0, 2)]),
        ("P4", 4, [(0, 1), (1, 2), (2, 3)]),
        ("K1,3", 4, [(0, 1), (0, 2), (0, 3)]),
        ("C4", 4, [(0, 1), (1, 2), (2, 3), (3, 0)]),
    ]
    for name, n, ge in cases:
        N, arcs, layers = build_DG(n, ge)
        check_DG_props(N, arcs, layers)
        alpha = max_is(n, ge)
        if N <= 14:
            # Exhaustive over ALL 2^N bipartitions (both x(s)=0 and x(s)=1)
            mc = max_dicut_all(N, arcs)
        else:
            # For C4 (N=17), check all 2^4 * 2^12? Verify via DP over s=0/1 and independent gadgets:
            # Still fast to check all 2^n x 2 choices of x(s), plus verify gadget optimum independently
            mc = 0
            for xs in (0, 1):
                for vmask in range(1 << n):
                    tot = sum(1 for v in range(n) if xs == 0 and ((vmask >> v) & 1))
                    for u, v in ge:
                        xu = (vmask >> u) & 1
                        xv = (vmask >> v) & 1
                        mx = 0
                        for xa in (0, 1):
                            for xb in (0, 1):
                                for xc in (0, 1):
                                    gval = (
                                        (1 if xu == 0 and xa == 1 else 0)
                                        + (1 if xa == 0 and xb == 1 else 0)
                                        + (1 if xv == 0 and xb == 1 else 0)
                                        + (1 if xb == 0 and xc == 1 else 0)
                                    )
                                    if gval > mx:
                                        mx = gval
                        tot += mx
                    if tot > mc:
                        mc = tot
        assert mc == 2 * len(ge) + alpha, f"{name}: mc={mc} != {2*len(ge)+alpha}"
    print("TEST 2 PASS: exact maxdicut(D(G)) = 2|E| + alpha(G) and girth >= 5 on K2,P3,K3,P4,K1,3,C4")


def test_cubic_props():
    # Verify K4 and cube Q3 produce simple, connected, acyclic, girth >= 5 D(1,1) graphs
    k4_edges = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]
    q3_edges = [
        (0, 1), (0, 2), (0, 4), (1, 3), (1, 5), (2, 3),
        (2, 6), (3, 7), (4, 5), (4, 6), (5, 7), (6, 7),
    ]
    for name, n, ge in (("K4", 4, k4_edges), ("Q3", 8, q3_edges)):
        N, arcs, layers = build_DG(n, ge)
        check_DG_props(N, arcs, layers)
        alpha = max_is(n, ge)
        assert 4 * alpha >= n
        # Constructive witness attaining 2m + alpha
        # Find an actual max IS
        adj = [0] * n
        for u, v in ge:
            adj[u] |= 1 << v
            adj[v] |= 1 << u
        best_mask = 0
        for mask in range(1 << n):
            ok = all(not (((mask >> u) & 1) and (adj[u] & mask)) for u in range(n))
            if ok and mask.bit_count() == alpha:
                best_mask = mask
                break
        col = [0] * N
        for v in range(n):
            col[1 + v] = (best_mask >> v) & 1
        for idx, (u, v) in enumerate(ge):
            a = 1 + n + 3 * idx
            b = a + 1
            c = a + 2
            xu, xv = col[1 + u], col[1 + v]
            if xu == 1 and xv == 0:
                col[a], col[b], col[c] = 0, 1, 0
            else:
                col[a], col[b], col[c] = 1, 0, 1
        cut = sum(1 for p, q in arcs if col[p] == 0 and col[q] == 1)
        assert cut == 2 * len(ge) + alpha, f"{name}: witness cut {cut}"
    print("TEST 3 PASS: cubic K4, Q3 D(G) girth >= 5, D(1,1), witness achieves 2m + alpha")


if __name__ == "__main__":
    test_nand_gadget()
    test_reduction_exact()
    test_cubic_props()
    print("PASS")
