"""Independent exact-arithmetic verifier for targets/burke-1605.06801-graphdistance-open1.

Written strictly from arXiv:1605.06801v2 (keepingYourDistance_2019_01_27.tex) and PROOF.md
without reading verify.py. Uses exact integer/graph arithmetic only: 0 float, 0 ast.Div.
Run with: .venv/bin/python -B -W error -u targets/burke-1605.06801-graphdistance-open1/notes/check_c_chk_1.py
"""

import ast
import collections
import pathlib
import random


BLUE = 1
RED = 2
EMPTY = 0


def check_ast_clean():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    divs = []
    floats = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            divs.append(node.lineno)
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            floats.append(node.lineno)
        if isinstance(node, ast.Name) and node.id == "flo" + "at":
            floats.append(node.lineno)
    assert not divs, f"Found ast.Div on lines {divs}"
    assert not floats, f"Found float on lines {floats}"
    print("AST check: 0 float, 0 ast.Div PASS")


class SimpleGraph:
    def __init__(self, n=0):
        self.adj = [set() for _ in range(n)]

    def add_vertex(self):
        v = len(self.adj)
        self.adj.append(set())
        return v

    def add_edge(self, u, v):
        assert u != v, f"self-loop on {u}"
        assert 0 <= u < len(self.adj) and 0 <= v < len(self.adj)
        self.adj[u].add(v)
        self.adj[v].add(u)

    def n(self):
        return len(self.adj)

    def m(self):
        return sum(len(nb) for nb in self.adj) // 2

    def check_simple(self):
        for u, nb in enumerate(self.adj):
            assert u not in nb
            for v in nb:
                assert u in self.adj[v]

    def bfs_dists(self, src):
        dist = [-1] * len(self.adj)
        dist[src] = 0
        q = collections.deque([src])
        while q:
            u = q.popleft()
            du = dist[u]
            for v in self.adj[u]:
                if dist[v] == -1:
                    dist[v] = du + 1
                    q.append(v)
        return dist

    def all_pairs_dists_from(self, srcs):
        return {s: self.bfs_dists(s) for s in srcs}


def is_valid_coloring(G, colors, D, S):
    colored = [v for v, c in enumerate(colors) if c != EMPTY]
    for v in colored:
        dv = G.bfs_dists(v)
        cv = colors[v]
        for w in colored:
            if w <= v:
                continue
            d = dv[w]
            if d == -1:
                continue
            if colors[w] == cv:
                if d in S:
                    return False
            else:
                if d in D:
                    return False
    return True


def legal_moves(G, colors, player, D, S, dist_cache=None):
    opp = RED if player == BLUE else BLUE
    colored = [v for v, c in enumerate(colors) if c != EMPTY]
    if dist_cache is None:
        dist_cache = {w: G.bfs_dists(w) for w in colored}
    moves = []
    for v, c in enumerate(colors):
        if c != EMPTY:
            continue
        ok = True
        for w in colored:
            d = dist_cache[w][v]
            if d == -1:
                continue
            if colors[w] == player:
                if d in S:
                    ok = False
                    break
            else:
                if d in D:
                    ok = False
                    break
        if ok:
            moves.append(v)
    return moves


def build_sealed_gadget(D, S):
    """Exact Lemma 1 construction from PROOF.md lines 38-120."""
    assert D or S
    r = max(D | S)
    assert r >= 2
    full_r = set(range(1, r + 1))

    # Case 1: {1..r} subset D or {1..r} subset S
    if full_r.issubset(D) or full_r.issubset(S):
        q = r // 2
        G = SimpleGraph()
        x = [G.add_vertex() for _ in range(q + 1)]
        y = [G.add_vertex() for _ in range(q + 1)]
        z = [G.add_vertex() for _ in range(r - q)]  # z[0] = z_{q+1}, ..., z[-1] = z_r
        for i in range(q):
            G.add_edge(x[i], x[i + 1])
            G.add_edge(y[i], y[i + 1])
        G.add_edge(x[q], z[0])
        G.add_edge(y[q], z[0])
        for i in range(len(z) - 1):
            G.add_edge(z[i], z[i + 1])
        if r % 2 == 0:
            G.add_edge(x[q], y[q])
        colors = [EMPTY] * G.n()
        colors[x[0]] = BLUE
        colors[y[0]] = RED
        u = z[-1]
        return G, colors, u

    # Case 2: bridge-doubling construction
    t = min(d for d in range(1, r + 1) if d not in D)
    m = (t + 1) // 2
    assert 1 <= m <= r - 1

    G = SimpleGraph()
    v_path = [G.add_vertex() for _ in range(t + 1)]
    for i in range(t):
        G.add_edge(v_path[i], v_path[i + 1])
    colors = [EMPTY] * G.n()
    colors[v_path[0]] = BLUE
    colors[v_path[t]] = RED
    if t % 2 == 0:
        pm = v_path[m]
    else:
        pm = G.add_vertex()
        colors.append(EMPTY)
        G.add_edge(pm, v_path[m - 1])
        G.add_edge(pm, v_path[m])
    prev = pm
    for _ in range(m, r):
        nxt = G.add_vertex()
        colors.append(EMPTY)
        G.add_edge(prev, nxt)
        prev = nxt
    u = prev

    def check_invariant(k, Gc, col, uc):
        Gc.check_simple()
        assert is_valid_coloring(Gc, col, D, S)
        B = [v for v, c in enumerate(col) if c == BLUE]
        R = [v for v, c in enumerate(col) if c == RED]
        assert len(B) == len(R) >= 1 and len(B) <= (1 << k)
        dB = [Gc.bfs_dists(w) for w in B]
        dR = [Gc.bfs_dists(w) for w in R]

        def min_dist(dlist, v):
            best = -1
            for arr in dlist:
                d = arr[v]
                if d != -1 and (best == -1 or d < best):
                    best = d
            return best

        moves_B = set(legal_moves(Gc, col, BLUE, D, S))
        moves_R = set(legal_moves(Gc, col, RED, D, S))
        live = []
        for v in range(Gc.n()):
            if col[v] != EMPTY:
                continue
            dead = (v not in moves_B) and (v not in moves_R)
            db = min_dist(dB, v)
            dr = min_dist(dR, v)
            if v == uc:
                assert dead, f"u not dead at k={k} for D={D}, S={S}"
                assert db == r and dr == r, f"u dist mismatch {(db, dr)} != {r}"
            elif not dead:
                assert db == dr and (k + 1) <= db <= (r - 1), (
                    f"live v={v} at k={k}: db={db}, dr={dr}, D={D}, S={S}"
                )
                live.append((v, db))
        return live

    live = check_invariant(0, G, colors, u)
    for k in range(1, r):
        Lk = [v for v, d in live if d == k]
        if not Lk:
            live = check_invariant(k, G, colors, u)
            continue
        old_n = G.n()
        G2 = SimpleGraph(2 * old_n)
        for a in range(old_n):
            for b in G.adj[a]:
                if a < b:
                    G2.add_edge(a, b)
                    G2.add_edge(old_n + a, old_n + b)
        col2 = list(colors) + list(colors)
        for v in Lk:
            bridge_len = r - k
            assert bridge_len >= 1
            prev = v
            for _ in range(bridge_len - 1):
                mid = G2.add_vertex()
                col2.append(EMPTY)
                G2.add_edge(prev, mid)
                prev = mid
            G2.add_edge(prev, old_n + v)
        G, colors = G2, col2
        live = check_invariant(k, G, colors, u)

    assert not live
    return G, colors, u


def verify_sealed_gadget(D, S, H, colH, u):
    r = max(D | S)
    H.check_simple()
    assert is_valid_coloring(H, colH, D, S)
    B = [v for v, c in enumerate(colH) if c == BLUE]
    R = [v for v, c in enumerate(colH) if c == RED]
    assert len(B) == len(R) >= 1 and len(B) <= (1 << (r - 1))
    assert colH[u] == EMPTY
    assert not legal_moves(H, colH, BLUE, D, S)
    assert not legal_moves(H, colH, RED, D, S)
    du = H.bfs_dists(u)
    min_b = min(du[w] for w in B)
    min_r = min(du[w] for w in R)
    assert min_b == r and min_r == r


def reduce_game(G, colors, D, S, H, colH, u):
    r = max(D | S)
    n0 = G.n()
    Gp = SimpleGraph(n0)
    colp = list(colors)
    # Pad isolated vertices so #B = #R
    nb = sum(1 for c in colp if c == BLUE)
    nr = sum(1 for c in colp if c == RED)
    while nb < nr:
        Gp.add_vertex()
        colp.append(BLUE)
        nb += 1
    while nr < nb:
        Gp.add_vertex()
        colp.append(RED)
        nr += 1

    hn = H.n()

    def attach_gadget(root_v):
        mapping = {}
        for hv in range(hn):
            if hv == u:
                mapping[hv] = root_v
            else:
                nv = Gp.add_vertex()
                colp.append(colH[hv])
                mapping[hv] = nv
        for a in range(hn):
            for b in H.adj[a]:
                if a < b:
                    Gp.add_edge(mapping[a], mapping[b])

    for x in range(n0):
        for y in G.adj[x]:
            if x < y:
                prev = x
                for _ in range(r - 1):
                    w = Gp.add_vertex()
                    colp.append(EMPTY)
                    Gp.add_edge(prev, w)
                    attach_gadget(w)
                    prev = w
                Gp.add_edge(prev, y)
    return Gp, colp


def check_game_tree_isomorphism(G, c, D0, S0, Gp, cp, D, S, stats):
    """Exact recursive verification of play-for-play game-tree isomorphism on all reachable states."""
    assert is_valid_coloring(G, c, D0, S0)
    assert is_valid_coloring(Gp, cp, D, S)
    nb = sum(1 for v in cp if v == BLUE)
    nr = sum(1 for v in cp if v == RED)
    assert nb == nr
    n0 = G.n()
    seen = set()

    def dfs(c_orig, c_red, player):
        key = (tuple(c_orig), tuple(c_red), player)
        if key in seen:
            return
        seen.add(key)
        stats["states"] += 1
        m_orig = sorted(legal_moves(G, c_orig, player, D0, S0))
        m_red = sorted(legal_moves(Gp, c_red, player, D, S))
        assert m_orig == m_red, f"Mismatch moves: {m_orig} vs {m_red} for D={D}, S={S}"
        opp = RED if player == BLUE else BLUE
        for mv in m_orig:
            assert 0 <= mv < n0
            c1 = list(c_orig)
            c1[mv] = player
            c2 = list(c_red)
            c2[mv] = player
            dfs(c1, c2, opp)

    dfs(c, cp, BLUE)


def main():
    check_ast_clean()

    # 1. Exhaustive verification of Lemma 1 for ALL (D, S) with 2 <= max(D u S) <= 4
    #    Wait: for r=2: (2^2)^2 - 1 = 15 pairs; actually max=r gives (4^r - 4^{r-1}) pairs!
    #    r=2: 12; r=3: 48; r=4: 192 -> total 252 pairs!
    total_pairs = 0
    gadgets = {}
    for r in (2, 3, 4):
        count_r = 0
        for dm in range(1 << r):
            for sm in range(1 << r):
                D = {i + 1 for i in range(r) if (dm >> i) & 1}
                S = {i + 1 for i in range(r) if (sm >> i) & 1}
                if not D and not S:
                    continue
                if max(D | S) != r:
                    continue
                H, colH, u = build_sealed_gadget(D, S)
                verify_sealed_gadget(D, S, H, colH, u)
                gadgets[(frozenset(D), frozenset(S))] = (H, colH, u)
                count_r += 1
                total_pairs += 1
        print(f"  Lemma 1 exhaustive r={r}: {count_r}/{4**r - 4**(r-1)} pairs PASS")
    assert total_pairs == 252

    # 2. Stress test Lemma 1 for r in {5, 6, 7} (hard sparse pairs where |D|+|S|=1,2,3 and mixed)
    stress_pairs = [
        ({5}, set()), (set(), {5}), ({5}, {5}),
        ({1, 5}, {2}), ({3, 5}, {1, 4}), ({2, 4}, {5}), ({1, 2, 5}, {3, 4}),
        ({6}, set()), (set(), {6}), ({6}, {6}),
        ({1, 6}, set()), ({2, 4, 6}, {1, 3}), ({1, 2, 3, 4, 5}, {6}),
        ({7}, set()), (set(), {7}), ({7}, {7}),
        ({1, 3, 5, 7}, {2, 4}), ({2, 3, 7}, {1, 5}),
    ]
    rng = random.Random(20261217)
    for r in (5, 6, 7):
        for _ in range(12):
            D = {i for i in range(1, r + 1) if rng.randrange(3) == 0}
            S = {i for i in range(1, r + 1) if rng.randrange(3) == 0}
            if r not in D and r not in S:
                if rng.randrange(2) == 0:
                    D.add(r)
                else:
                    S.add(r)
            stress_pairs.append((D, S))
    max_H = 0
    for D, S in stress_pairs:
        H, colH, u = build_sealed_gadget(D, S)
        verify_sealed_gadget(D, S, H, colH, u)
        if H.n() > max_H:
            max_H = H.n()
    print(f"  Lemma 1 stress r in {{5,6,7}}: {len(stress_pairs)} pairs PASS (max |V_H|={max_H})")

    # 3. Full play-for-play game-tree isomorphism test on varied source graphs
    #    (empty, isolated, disconnected, P_3, K_3, C_4, partially-colored unbalanced #B != #R)
    def make_source_instances(D0, S0):
        insts = []
        # empty V=0
        insts.append((SimpleGraph(0), []))
        # isolated 3 vertices, unbalanced coloring (1 B, 0 R)
        G_iso = SimpleGraph(3)
        insts.append((G_iso, [BLUE, EMPTY, EMPTY]))
        # P_3 empty
        G_p3 = SimpleGraph(3)
        G_p3.add_edge(0, 1)
        G_p3.add_edge(1, 2)
        insts.append((G_p3, [EMPTY, EMPTY, EMPTY]))
        # K_3 + isolated vertex (disconnected)
        G_k3 = SimpleGraph(4)
        G_k3.add_edge(0, 1)
        G_k3.add_edge(1, 2)
        G_k3.add_edge(0, 2)
        insts.append((G_k3, [EMPTY, EMPTY, EMPTY, EMPTY]))
        # C_4 with valid initial coloring
        G_c4 = SimpleGraph(4)
        for i in range(4):
            G_c4.add_edge(i, (i + 1) % 4)
        c4_col = [BLUE, EMPTY, EMPTY, EMPTY]
        if 1 in S0:
            c4_col[2] = RED
        insts.append((G_c4, c4_col))
        return insts

    # Test ALL 60 pairs with r in {2, 3} + sampled r=4 pairs
    test_keys = [k for k in gadgets if max(k[0] | k[1]) in (2, 3)]
    r4_keys = [k for k in gadgets if max(k[0] | k[1]) == 4]
    test_keys.extend(rng.sample(r4_keys, 15))
    stats = {"states": 0, "instances": 0}
    for fD, fS in test_keys:
        D, S = set(fD), set(fS)
        r = max(D | S)
        if r in D and r not in S:
            D0, S0 = {1}, set()
        elif r in S and r not in D:
            D0, S0 = set(), {1}
        else:
            D0, S0 = {1}, {1}
        H, colH, u = gadgets[(fD, fS)]
        for G, c in make_source_instances(D0, S0):
            Gp, cp = reduce_game(G, c, D, S, H, colH, u)
            check_game_tree_isomorphism(G, c, D0, S0, Gp, cp, D, S, stats)
            stats["instances"] += 1
    print(
        f"  Play-for-play isomorphism PASS across {len(test_keys)} (D,S) pairs, "
        f"{stats['instances']} instances, {stats['states']} reachable game states"
    )
    print("\nALL CHECKS PASSED")


if __name__ == "__main__":
    main()
