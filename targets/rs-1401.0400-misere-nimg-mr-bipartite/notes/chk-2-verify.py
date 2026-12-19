"""Independent exact-arithmetic verifier for targets/rs-1401.0400-misere-nimg-mr-bipartite.

Written strictly from TARGET.md, PROOF.md, and arXiv:1401.0400v2 without reading
the author's verify.py. Uses integer arithmetic only (no float, no ast.Div).
"""

import ast
import itertools
import random
from collections import defaultdict

H_VERTS = ["a", "b", "c", "d", "e", "f", "g", "l"]
H_LEFT = {"a", "c", "d", "e"}
H_RIGHT = {"b", "f", "g", "l"}
H_EDGES = [
    ("a", "f"), ("a", "g"),
    ("e", "f"), ("e", "g"),
    ("d", "f"), ("d", "g"), ("d", "l"), ("d", "b"),
    ("c", "g"), ("c", "b"),
]


def check_no_float_or_div(path):
    with open(path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=path)
    banned = "fl" + "oat"
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            raise AssertionError(f"Forbidden ast.Div at line {node.lineno}")
        if isinstance(node, ast.Constant) and type(node.value).__name__ == banned:
            raise AssertionError(f"Forbidden {banned} constant at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id == banned:
            raise AssertionError(f"Forbidden {banned} reference at line {node.lineno}")


def misere_uvg(n, adj, start):
    """Exact misere Undirected Vertex Geography outcome ('N' or 'P')."""
    memo = {}

    def solve(cur, alive):
        nbrs = adj[cur] & alive
        if nbrs == 0:
            return True  # No move -> current player wins (misere)
        key = (cur, alive)
        if key in memo:
            return memo[key]
        rem = alive ^ (1 << cur)
        res = False
        tmp = nbrs
        while tmp:
            lsb = tmp & -tmp
            nxt = lsb.bit_length() - 1
            tmp ^= lsb
            if not solve(nxt, rem):
                res = True
                break
        memo[key] = res
        return res

    return "N" if solve(start, (1 << n) - 1) else "P"


def misere_nimg_mr(n, adj, loops_mask, start, init_weights):
    """Exact misere NimG-MR outcome ('N' or 'P').
    On turn from cur: pick neighbor nxt (allowing nxt == cur iff cur has a loop)
    with w[nxt] >= 1, and set w[nxt] = k in {0, ..., w[nxt] - 1}.
    No legal move -> current player WINS.
    Uses component-restricted / weight-zero-pruned state for speed.
    """
    memo = {}
    # Precompute non-loop adjacency masks + optional loop bit
    move_adj = [adj[u] | ((1 << u) if ((loops_mask >> u) & 1) else 0) for u in range(n)]

    def solve(cur, weights):
        # Collect legal destinations
        pos_mask = 0
        nbrs = move_adj[cur]
        while nbrs:
            lsb = nbrs & -nbrs
            v = lsb.bit_length() - 1
            nbrs ^= lsb
            if weights[v] > 0:
                pos_mask |= lsb
        if pos_mask == 0:
            return True  # No legal move -> current player WINS
        # Restrict weights to vertices reachable from cur via positive-weight vertices
        # (Wait: exact canonical key is just (cur, weights) when all weights <= 2; zeroing unreachable helps too)
        reach = 1 << cur
        frontier = 1 << cur
        while frontier:
            u_lsb = frontier & -frontier
            u = u_lsb.bit_length() - 1
            frontier ^= u_lsb
            cand = adj[u] & ~reach
            while cand:
                v_lsb = cand & -cand
                v = v_lsb.bit_length() - 1
                cand ^= v_lsb
                if weights[v] > 0:
                    reach |= v_lsb
                    frontier |= v_lsb
        # Fast path: build reduced tuple key (only reachable vertices keep nonzero weight)
        key_w = tuple(weights[i] if ((reach >> i) & 1) else 0 for i in range(n))
        key = (cur, key_w)
        if key in memo:
            return memo[key]
        res = False
        tmp = pos_mask
        while tmp:
            lsb = tmp & -tmp
            v = lsb.bit_length() - 1
            tmp ^= lsb
            wv = weights[v]
            for k in range(wv):
                nw = list(key_w)
                nw[v] = k
                if not solve(v, tuple(nw)):
                    res = True
                    break
            if res:
                break
        memo[key] = res
        return res

    return "N" if solve(start, tuple(init_weights)) else "P"


def misere_nimg_mr_binary_fast(n, adj, loops_mask, start, init_weights):
    """Same exact NimG-MR solver using a single dict-based weight representation for w <= 2,
    working directly on graph adjacency dicts for G_0(D), G^+, G^#.
    Since in G^+/G^# at most 1 vertex has weight 2 and all others have weight <= 1,
    encode state as (cur, alive_mask, extra_t_val) where alive_mask tracks w >= 1!
    """
    # Generalize: track (cur, w1_mask, w2_mask) where w[v] = 0/1/2
    w1 = 0
    w2 = 0
    for i, wv in enumerate(init_weights):
        assert 0 <= wv <= 2
        if wv == 1:
            w1 |= 1 << i
        elif wv == 2:
            w2 |= 1 << i
    move_adj = [adj[u] | ((1 << u) if ((loops_mask >> u) & 1) else 0) for u in range(n)]
    memo = {}

    def solve(cur, m1, m2):
        alive = m1 | m2
        pos = move_adj[cur] & alive
        if pos == 0:
            return True
        # Fast BFS reachability pruning from cur through positive vertices
        key = (cur, m1, m2)
        if key in memo:
            return memo[key]
        res = False
        tmp = pos
        while tmp:
            lsb = tmp & -tmp
            v = lsb.bit_length() - 1
            tmp ^= lsb
            if m2 & lsb:
                # w[v] = 2 -> try k=0 and k=1
                if not solve(v, m1, m2 ^ lsb):
                    res = True
                    break
                if not solve(v, m1 | lsb, m2 ^ lsb):
                    res = True
                    break
            else:
                # w[v] = 1 -> only k=0
                if not solve(v, m1 ^ lsb, m2):
                    res = True
                    break
        memo[key] = res
        return res

    return "N" if solve(start, w1, w2) else "P"


def is_bipartite(n, adj):
    color = [-1] * n
    for s in range(n):
        if color[s] != -1:
            continue
        color[s] = 0
        stack = [s]
        while stack:
            u = stack.pop()
            mask = adj[u]
            while mask:
                lsb = mask & -mask
                w = lsb.bit_length() - 1
                mask ^= lsb
                if color[w] == -1:
                    color[w] = 1 - color[u]
                    stack.append(w)
                elif color[w] != 1 - color[u]:
                    return False, None
    return True, color


def build_g_plus(n, adj, loops_g, s):
    """Build G^+ (s1=n+1 loopless, s0=n, w^+ == 1 everywhere)."""
    s0 = n
    s1 = n + 1
    n2 = n + 2
    adj2 = list(adj) + [0, 0]
    # edge s1-s0, s0-s
    adj2[s1] |= 1 << s0
    adj2[s0] |= (1 << s1) | (1 << s)
    adj2[s] |= 1 << s0
    # s1 MUST be loopless
    loops2 = loops_g & ~(1 << s1)
    weights2 = [1] * n2
    return n2, adj2, loops2, s1, weights2


def build_g_sharp(n, adj, loops_g, s):
    """Build G^# (t=n looped, w(t)=2, w(v)=1 for v in G)."""
    t = n
    n2 = n + 1
    adj2 = list(adj) + [0]
    adj2[t] |= 1 << s
    adj2[s] |= 1 << t
    loops2 = loops_g | (1 << t)
    weights2 = [1] * n + [2]
    return n2, adj2, loops2, t, weights2


def verify_lemma_a_and_claims_1_2():
    rng = random.Random(14010401)
    checked_a = 0
    checked_c1 = 0
    checked_c2 = 0

    graphs = []
    # Isolated vertex
    graphs.append((1, [0]))
    # All simple bipartite graphs on n=2, 3, 4
    for n in (2, 3, 4):
        pairs = list(itertools.combinations(range(n), 2))
        for mask in range(1 << len(pairs)):
            adj = [0] * n
            for i, (u, v) in enumerate(pairs):
                if (mask >> i) & 1:
                    adj[u] |= 1 << v
                    adj[v] |= 1 << u
            bip, _ = is_bipartite(n, adj)
            if bip:
                graphs.append((n, adj))

    # Named bipartite graphs up to n=7 (P3, P4, P5, C4, C6, K13, K23, tree)
    def make_adj(n, edges):
        adj = [0] * n
        for u, v in edges:
            adj[u] |= 1 << v
            adj[v] |= 1 << u
        return n, adj

    graphs.extend([
        make_adj(5, [(0, 1), (1, 2), (2, 3), (3, 4)]),
        make_adj(6, [(i, (i + 1) % 6) for i in range(6)]),
        make_adj(5, [(i, 2 + j) for i in range(2) for j in range(3)]),
        make_adj(7, [(0, 1), (0, 2), (1, 3), (1, 4), (2, 5), (2, 6)]),
        make_adj(6, [(0, 1), (1, 2), (2, 3), (0, 4), (4, 5)]),
    ])
    # 20 random bipartite graphs on n=5..7
    for _ in range(20):
        n = rng.randint(5, 7)
        side = [rng.randint(0, 1) for _ in range(n)]
        adj = [0] * n
        for u in range(n):
            for v in range(u + 1, n):
                if side[u] != side[v] and rng.randint(0, 1) == 1:
                    adj[u] |= 1 << v
                    adj[v] |= 1 << u
        graphs.append((n, adj))

    for n, adj in graphs:
        starts = range(n) if n <= 4 else [0, 1, n - 1]
        for s in starts:
            uvg_out = misere_uvg(n, adj, s)

            # Lemma A: +NL, +L, and 1 random loop mask
            w0 = [0 if i == s else 1 for i in range(n)]
            full_loops = (1 << n) - 1
            for lm in (0, full_loops, rng.randrange(1 << n)):
                mr_out = misere_nimg_mr_binary_fast(n, adj, lm, s, w0)
                assert mr_out == uvg_out, f"Lemma A failed n={n} s={s} lm={lm}"
                if n <= 4:
                    assert misere_nimg_mr(n, adj, lm, s, w0) == uvg_out
                checked_a += 1

            # Claim 1: +NL, and mixed (incl. loop on s0 and random loops in G)
            for lm_base in (0, full_loops, rng.randrange(1 << n)):
                lm_with_s0 = lm_base | (1 << n) if lm_base != 0 else 0
                n2, adj2, loops2, s1, w2 = build_g_plus(n, adj, lm_with_s0, s)
                assert all(wv == 1 for wv in w2)
                assert not ((loops2 >> s1) & 1)
                c1_out = misere_nimg_mr_binary_fast(n2, adj2, loops2, s1, w2)
                assert c1_out == uvg_out, f"Claim 1 failed n={n} s={s} lm={lm_base}"
                checked_c1 += 1

            # Claim 2: +L, and mixed (random loops in G, loop on t)
            for lm_base in (full_loops, 0, rng.randrange(1 << n)):
                n2, adj2, loops2, t, w2 = build_g_sharp(n, adj, lm_base, s)
                assert all(wv in (1, 2) for wv in w2)
                assert w2.count(2) == 1 and w2[t] == 2
                assert (loops2 >> t) & 1
                c2_out = misere_nimg_mr_binary_fast(n2, adj2, loops2, t, w2)
                assert c2_out == uvg_out, f"Claim 2 failed n={n} s={s} lm={lm_base}"
                checked_c2 += 1

    # Also test explicit Claim 2 subcases on a P-position (K2, P3_mid, C4):
    # verify P2 wins against (t,0,t), (t,0,s), and (t,1,t)
    for name, n, edges, s in [
        ("K2", 2, [(0, 1)], 0),
        ("P3_mid", 3, [(0, 1), (1, 2)], 1),
        ("C4", 4, [(0, 1), (1, 2), (2, 3), (3, 0)], 0),
    ]:
        n, adj = make_adj(n, edges)
        assert misere_uvg(n, adj, s) == "P"
        n2, adj2, loops2, t, w2 = build_g_sharp(n, adj, (1 << n) - 1, s)
        # 1. P1 plays (t, 0, t) -> P2 plays (t, 0, s) -> P1 loses
        w_1 = list(w2); w_1[t] = 0; w_1[s] = 0
        assert misere_nimg_mr_binary_fast(n2, adj2, loops2, s, w_1) == "P"
        # 2. P1 plays (t, 0, s) -> P2 plays (s, 1, t) -> P1 forced (t, 0, t) -> P2 wins
        w_2 = list(w2); w_2[s] = 0; w_2[t] = 1
        assert misere_nimg_mr_binary_fast(n2, adj2, loops2, t, w_2) == "P"
        # 3. P1 plays (t, 1, t) -> P2 plays (t, 0, s) -> P1 loses against all replies
        w_3 = list(w2); w_3[t] = 1; w_3[s] = 0
        assert misere_nimg_mr_binary_fast(n2, adj2, loops2, s, w_3) == "P"

    print(f"Lemma A & Claims 1–2 PASS: A={checked_a}, C1={checked_c1}, C2={checked_c2} exact checks")


def normal_directed_outcome(n, arcs, start):
    out_masks = [0] * n
    for u, v in arcs:
        out_masks[u] |= 1 << v
    memo = {}

    def solve(cur, alive):
        nbrs = out_masks[cur] & alive
        if nbrs == 0:
            return False
        key = (cur, alive)
        if key in memo:
            return memo[key]
        rem = alive ^ (1 << cur)
        res = False
        tmp = nbrs
        while tmp:
            lsb = tmp & -tmp
            nxt = lsb.bit_length() - 1
            tmp ^= lsb
            if not solve(nxt, rem):
                res = True
                break
        memo[key] = res
        return res

    return "N" if solve(start, (1 << n) - 1) else "P"


def build_g0_indexed(n, arcs):
    """Build G_0(D) indexed 0..N-1."""
    idx_of = {}
    def get_id(label):
        if label not in idx_of:
            idx_of[label] = len(idx_of)
        return idx_of[label]

    edges = []
    for u in range(n):
        nu = get_id(("V", u))
        pu = get_id(("P", u))
        edges.append((nu, pu))
    for u, v in arcs:
        tag = ("A", u, v)
        for x, y in H_EDGES:
            edges.append((get_id((tag, x)), get_id((tag, y))))
        edges.append((get_id(("V", u)), get_id((tag, "a"))))
        edges.append((get_id((tag, "b")), get_id(("V", v))))
    N = len(idx_of)
    adj = [0] * N
    for a, b in edges:
        assert a != b
        adj[a] |= 1 << b
        adj[b] |= 1 << a
    return N, adj, idx_of


def verify_end_to_end():
    rng = random.Random(20150503)
    # 1. End-to-end D -> G0(D) -> G+(D) (+NL, w==1) & G#(D) (+L, w in {1,2})
    # Test all n=1, n=2 (incl. 2-cycle), and key n=3 digraphs (chain, fork, 3-cycle, 2-cycle+out)
    cases = []
    for n in (1, 2):
        all_arcs = [(u, v) for u in range(n) for v in range(n) if u != v]
        for mask in range(1 << len(all_arcs)):
            arcs = [all_arcs[i] for i in range(len(all_arcs)) if (mask >> i) & 1]
            cases.append((n, arcs))
    cases.extend([
        (3, [(0, 1), (1, 2)]),
        (3, [(0, 1), (0, 2)]),
        (3, [(0, 1), (1, 2), (2, 0)]),
        (3, [(0, 1), (1, 0), (1, 2)]),
        (3, [(0, 1), (1, 0), (0, 2)]),
    ])
    tested = 0
    for n, arcs in cases:
        N, adj, idx_of = build_g0_indexed(n, arcs)
        assert N == 2 * n + 8 * len(arcs)
        for s in range(n):
            exp = normal_directed_outcome(n, arcs, s)
            s_id = idx_of[("V", s)]
            # +NL (w == 1)
            n_p, adj_p, loops_p, s1, w_p = build_g_plus(N, adj, 0, s_id)
            assert n_p == 2 * n + 8 * len(arcs) + 2
            assert loops_p == 0 and all(x == 1 for x in w_p)
            assert misere_nimg_mr_binary_fast(n_p, adj_p, loops_p, s1, w_p) == exp
            # +L (w in {1, 2}, single 2 at t)
            n_s, adj_s, loops_s, t, w_s = build_g_sharp(N, adj, (1 << N) - 1, s_id)
            assert n_s == 2 * n + 8 * len(arcs) + 1
            assert loops_s == (1 << n_s) - 1 and w_s[t] == 2 and w_s.count(2) == 1
            assert misere_nimg_mr_binary_fast(n_s, adj_s, loops_s, t, w_s) == exp
            tested += 1

    # 2. Structural check on 25 random bipartite max-deg-3 digraphs up to n=12
    for _ in range(25):
        n = rng.randint(4, 12)
        side = [rng.randint(0, 1) for _ in range(n)]
        deg = [0] * n
        arcs = []
        arc_set = set()
        cands = [(u, v) for u in range(n) for v in range(n) if side[u] != side[v]]
        rng.shuffle(cands)
        for u, v in cands:
            if deg[u] < 3 and deg[v] < 3 and (u, v) not in arc_set:
                arcs.append((u, v))
                arc_set.add((u, v))
                deg[u] += 1
                deg[v] += 1
        N, adj, idx_of = build_g0_indexed(n, arcs)
        s_id = idx_of[("V", rng.randrange(n))]
        for builder, exp_n in ((build_g_plus, N + 2), (build_g_sharp, N + 1)):
            n2, adj2, _, _, _ = builder(N, adj, 0, s_id)
            assert n2 == exp_n
            bip, _ = is_bipartite(n2, adj2)
            assert bip
            assert max(m.bit_count() for m in adj2) <= 5
            for u in range(n2):
                assert not ((adj2[u] >> u) & 1)

    print(f"End-to-End NimG-MR PASS: {tested} full D->G+/G# game-tree checks + 25 bipartite max-deg-5 structural checks")


def main():
    check_no_float_or_div(__file__)
    verify_lemma_a_and_claims_1_2()
    verify_end_to_end()
    print("PASS")


if __name__ == "__main__":
    main()
