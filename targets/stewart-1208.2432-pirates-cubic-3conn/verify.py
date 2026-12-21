"""Exact-arithmetic verifier for Stewart arXiv:1208.2432v2 Conjecture 10.

Checks both polynomial-time reductions (Part 1: 3-connected, weights in {1, 2n};
Part 2: cubic, weights in {1, 2}) using pure integers only (zero floats, zero
division operators).
"""

from collections import deque


def is_simple(adj, n):
    for u in range(n):
        if u in adj[u]:
            return False
    return True


def is_connected(adj, n, removed=()):
    rem = set(removed)
    verts = [v for v in range(n) if v not in rem]
    if not verts:
        return True
    seen = {verts[0]}
    q = deque([verts[0]])
    while q:
        u = q.popleft()
        for v in adj[u]:
            if v not in rem and v not in seen:
                seen.add(v)
                q.append(v)
    return len(seen) == len(verts)


def vertex_connectivity_is_3(adj, n):
    if n <= 3:
        return False
    if not is_connected(adj, n, ()):
        return False
    for u in range(n):
        if not is_connected(adj, n, (u,)):
            return False
    for u in range(n):
        for v in range(u + 1, n):
            if not is_connected(adj, n, (u, v)):
                return False
    return True


def has_ham_path(adj, n, start=None, end=None):
    def dfs(u, mask, count):
        if count == n:
            return end is None or u == end
        for v in adj[u]:
            if not (mask & (1 << v)):
                if dfs(v, mask | (1 << v), count + 1):
                    return True
        return False

    starts = [start] if start is not None else list(range(n))
    for s in starts:
        if dfs(s, 1 << s, 1):
            return True
    return False


def has_ham_cycle(adj, n):
    if n < 3:
        return False

    def dfs(u, mask, count):
        if count == n:
            return 0 in adj[u]
        for v in adj[u]:
            if not (mask & (1 << v)):
                if dfs(v, mask | (1 << v), count + 1):
                    return True
        return False

    return dfs(0, 1, 1)


def add_edge(adj, u, v):
    adj[u].add(v)
    adj[v].add(u)


def build_3conn(h_edges, n):
    """Build G_A(H) on 2n + 3 vertices."""
    # Vertices: 0..n-1 = H, n..2n-1 = K_n (q_1 = n, q_2 = n+1), L = 2n, R = 2n+1, x = 2n+2
    N = 2 * n + 3
    adj = [set() for _ in range(N)]
    for u, v in h_edges:
        add_edge(adj, u, v)
    for i in range(n):
        for j in range(i + 1, n):
            add_edge(adj, n + i, n + j)
    L, R, x = 2 * n, 2 * n + 1, 2 * n + 2
    q1, q2, h2 = n, n + 1, 0
    add_edge(adj, L, R)
    add_edge(adj, L, x)
    add_edge(adj, R, x)
    for v in range(n):
        add_edge(adj, L, v)
        add_edge(adj, x, v)
    add_edge(adj, L, q2)
    for i in range(n):
        add_edge(adj, R, n + i)
    add_edge(adj, R, h2)
    add_edge(adj, x, q1)
    weights = [1] * N
    weights[L] = 0
    weights[R] = 0
    weights[x] = 2 * n
    weights[q1] = 2 * n
    return adj, N, weights, L, R, x


def left_wins_minimax(adj, weights, L, R):
    """Exact minimax solver for Pirates and Treasure (Left moves first).

    Returns True iff Left can force final_score_L > final_score_R.
    Uses memoization on (pos_L, pos_R, visited_mask, turn) returning optimal
    score differential (Left - Right) from the remaining moves.
    """
    memo = {}

    def solve(pl, pr, mask, left_turn):
        key = (pl, pr, mask, left_turn)
        if key in memo:
            return memo[key]
        if left_turn:
            moves = [v for v in adj[pl] if not (mask & (1 << v))]
            if not moves:
                return 0
            best = None
            for v in moves:
                val = weights[v] + solve(v, pr, mask | (1 << v), False)
                if best is None or val > best:
                    best = val
            memo[key] = best
            return best
        else:
            moves = [v for v in adj[pr] if not (mask & (1 << v))]
            if not moves:
                return 0
            best = None
            for v in moves:
                val = -weights[v] + solve(pl, v, mask | (1 << v), True)
                if best is None or val < best:
                    best = val
            memo[key] = best
            return best

    init_mask = (1 << L) | (1 << R)
    return solve(L, R, init_mask, True) > 0


def test_part1_3conn():
    # Connected 4-vertex graphs (and note disconnected H is mapped to K_{1,3})
    graphs = [
        ("P4", [(0, 1), (1, 2), (2, 3)], True),
        ("C4", [(0, 1), (1, 2), (2, 3), (3, 0)], True),
        ("K4", [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)], True),
        ("paw", [(0, 1), (1, 2), (2, 0), (0, 3)], True),
        ("diamond", [(0, 1), (1, 2), (2, 3), (3, 0), (0, 2)], True),
        ("K13", [(0, 1), (0, 2), (0, 3)], False),
    ]
    for name, edges, expected in graphs:
        n = 4
        h_adj = [set() for _ in range(n)]
        for u, v in edges:
            add_edge(h_adj, u, v)
        assert is_connected(h_adj, n)
        assert has_ham_path(h_adj, n) == expected, f"HP mismatch on {name}"

        adj, N, weights, L, R, x = build_3conn(edges, n)
        assert is_simple(adj, N), f"not simple: {name}"
        assert vertex_connectivity_is_3(adj, N), f"not 3-conn: {name}"
        assert not is_connected(adj, N, (L, R, x)), f"expected 3-cut: {name}"
        for v in range(N):
            if v in (L, R):
                assert weights[v] == 0
            else:
                assert weights[v] in (1, 2 * n)
        got = left_wins_minimax(adj, weights, L, R)
        assert got == expected, f"minimax mismatch on {name}: got {got}, expected {expected}"
    print("TEST 1 PASS: Part 1 (3-connected, 6 connected 4-vertex graphs exact minimax + kappa=3)")


def build_cubic(h_edges, n, k, u_pick, a_pick, b_pick):
    """Build G_B(H) on 3n + 16 vertices, where n = 2*k >= 8."""
    assert n == 2 * k and k >= 4
    # Layout:
    # H^(1): 0 .. n-1
    # D5^(1): n .. n+4  (z, x, y, p, q)
    # H^(2): n+5 .. 2n+4
    # D5^(2): 2n+5 .. 2n+9
    # Q: 2n+10 .. 3n+13 (u_1..u_k, v_1..v_k, dQ1, dQ2, xQ, yQ)
    # L: 3n+14, R: 3n+15
    off_h1 = 0
    off_d1 = n
    off_h2 = n + 5
    off_d2 = 2 * n + 5
    off_q = 2 * n + 10
    L = 3 * n + 14
    R = 3 * n + 15
    N = 3 * n + 16
    adj = [set() for _ in range(N)]
    weights = [0] * N

    e1 = tuple(sorted((u_pick, a_pick)))
    e2 = tuple(sorted((u_pick, b_pick)))

    def fill_d5(off):
        z, x, y, p, q = off, off + 1, off + 2, off + 3, off + 4
        for s, t in [(z, x), (z, y), (x, p), (x, q), (y, p), (y, q), (p, q)]:
            add_edge(adj, s, t)
        for v in range(off, off + 5):
            weights[v] = 1

    for s, t in h_edges:
        st = tuple(sorted((s, t)))
        if st != e1:
            add_edge(adj, off_h1 + s, off_h1 + t)
        if st != e2:
            add_edge(adj, off_h2 + s, off_h2 + t)
    for v in range(n):
        weights[off_h1 + v] = 2
        weights[off_h2 + v] = 2

    fill_d5(off_d1)
    add_edge(adj, off_h1 + a_pick, off_d1)
    fill_d5(off_d2)
    add_edge(adj, off_h2 + b_pick, off_d2)

    u_nodes = [off_q + i for i in range(k)]
    v_nodes = [off_q + k + i for i in range(k)]
    dQ1, dQ2, xQ, yQ = off_q + 2 * k, off_q + 2 * k + 1, off_q + 2 * k + 2, off_q + 2 * k + 3
    for i in range(k - 1):
        add_edge(adj, u_nodes[i], u_nodes[i + 1])
        add_edge(adj, v_nodes[i], v_nodes[i + 1])
    for i in range(k):
        add_edge(adj, u_nodes[i], v_nodes[i])
    add_edge(adj, u_nodes[k - 1], dQ1)
    add_edge(adj, v_nodes[k - 1], dQ2)
    for s, t in [(dQ1, xQ), (dQ1, yQ), (dQ2, xQ), (dQ2, yQ), (xQ, yQ)]:
        add_edge(adj, s, t)
    for v in range(off_q, off_q + 2 * k + 4):
        weights[v] = 2
    for i in range(4):
        weights[v_nodes[i]] = 1

    add_edge(adj, L, R)
    add_edge(adj, L, off_h1 + u_pick)
    add_edge(adj, L, off_h2 + u_pick)
    add_edge(adj, R, u_nodes[0])
    add_edge(adj, R, v_nodes[0])

    pq = u_nodes + [dQ1, xQ, yQ, dQ2] + list(reversed(v_nodes))
    meta = {
        "off_h1": off_h1, "off_d1": off_d1,
        "off_h2": off_h2, "off_d2": off_d2,
        "off_q": off_q, "L": L, "R": R, "pq": pq,
    }
    return adj, N, weights, meta


def verify_cubic_instance(name, h_edges, n, k, expected_ham):
    h_adj = [set() for _ in range(n)]
    for s, t in h_edges:
        add_edge(h_adj, s, t)
    assert is_simple(h_adj, n)
    assert is_connected(h_adj, n)
    assert all(len(h_adj[v]) == 3 for v in range(n))
    # Verify 2-edge-connected by deleting each edge
    for s, t in h_edges:
        h_adj[s].remove(t)
        h_adj[t].remove(s)
        assert is_connected(h_adj, n), f"{name} has bridge {(s, t)}"
        add_edge(h_adj, s, t)
    assert has_ham_cycle(h_adj, n) == expected_ham

    u_pick = 0
    nbrs = sorted(h_adj[u_pick])
    a_pick, b_pick = nbrs[0], nbrs[1]
    adj, N, weights, meta = build_cubic(h_edges, n, k, u_pick, a_pick, b_pick)
    L, R, pq = meta["L"], meta["R"], meta["pq"]

    assert is_simple(adj, N), f"{name}: G_B not simple"
    assert is_connected(adj, N), f"{name}: G_B not connected"
    assert all(len(adj[v]) == 3 for v in range(N)), f"{name}: G_B not cubic"
    for v in range(N):
        if v in (L, R):
            assert weights[v] == 0
        else:
            assert weights[v] in (1, 2)

    # Check P_Q is a valid Hamiltonian path of Q with exact weights
    q_set = set(range(meta["off_q"], meta["off_q"] + n + 4))
    assert len(pq) == n + 4 and set(pq) == q_set
    for i in range(len(pq) - 1):
        assert pq[i + 1] in adj[pq[i]]
    assert pq[0] in adj[R]
    q_w = [weights[v] for v in pq]
    assert q_w == [2] * n + [1] * 4

    # Check deleting {L, R} splits into exactly 3 components: C1, C2, Q
    c1 = set(range(meta["off_h1"], meta["off_h1"] + n + 5))
    c2 = set(range(meta["off_h2"], meta["off_h2"] + n + 5))
    for v in c1:
        assert adj[v].issubset(c1 | {L})
    for v in c2:
        assert adj[v].issubset(c2 | {L})
    for v in q_set:
        assert adj[v].issubset(q_set | {R})

    # Compute g(t) from P_Q
    g = [0]
    acc = 0
    for w in q_w:
        acc += w
        g.append(acc)

    # Exhaustively explore ALL simple paths in C1 and C2 starting at u^(i)
    # against Right's P_Q strategy, AND verify YES winning path against early-suicide
    found_winning = False
    for ci_idx, (off_h, off_d, end_v) in enumerate([
        (meta["off_h1"], meta["off_d1"], a_pick),
        (meta["off_h2"], meta["off_d2"], b_pick),
    ]):
        comp = set(range(off_h, off_h + n + 5))
        h_set = set(range(off_h, off_h + n))
        start_v = off_h + u_pick
        stack = [(start_v, 1 << start_v, 1, 0, 2)]
        # (cur, mask, th, td, score)
        max_len = 0
        max_beats = False
        while stack:
            cur, mask, th, td, score = stack.pop()
            t = th + td
            if t > max_len:
                max_len = t
            if t == n + 5:
                # Right stuck after n+4 moves
                assert th == n and td == 5 and score == 2 * n + 5
                assert score > g[n + 4]
                # Check early-stop beating against max possible Right score in Q
                for r in range(n + 5):
                    # Left's (r+1)-th move score along [2]*n + [1]*5
                    left_r1 = 2 * (r + 1) if r + 1 <= n else n + r + 1
                    right_max_r = 2 * r if r <= n else n + r
                    assert left_r1 > right_max_r
                max_beats = True
                found_winning = True
            else:
                # If Left terminates at t <= n+4, compare against g[t]
                if score > g[t]:
                    raise AssertionError(
                        f"{name} C{ci_idx+1}: unexpected win at t={t} (th={th},td={td}): {score} > {g[t]}"
                    )
            for nxt in adj[cur]:
                if nxt in comp and not (mask & (1 << nxt)):
                    if nxt in h_set:
                        stack.append((nxt, mask | (1 << nxt), th + 1, td, score + 2))
                    else:
                        stack.append((nxt, mask | (1 << nxt), th, td + 1, score + 1))
        e_used = (u_pick, end_v)
        h_adj[e_used[0]].remove(e_used[1])
        h_adj[e_used[1]].remove(e_used[0])
        has_ep = has_ham_path(h_adj, n, u_pick, end_v)
        add_edge(h_adj, e_used[0], e_used[1])
        assert max_beats == has_ep, f"{name} C{ci_idx+1}: {max_beats} != {has_ep}"
    assert found_winning == expected_ham, f"{name}: found_winning={found_winning}, expected={expected_ham}"
    return N


def test_part2_cubic():
    # Cube Q3: n=8, k=4, Hamiltonian (YES)
    q3_edges = [
        (0, 1), (1, 2), (2, 3), (3, 0),
        (4, 5), (5, 6), (6, 7), (7, 4),
        (0, 4), (1, 5), (2, 6), (3, 7),
    ]
    n_q3 = verify_cubic_instance("Q3", q3_edges, 8, 4, True)

    # Petersen graph: n=10, k=5, 3-connected cubic non-Hamiltonian (NO)
    pet_edges = [
        (0, 1), (1, 2), (2, 3), (3, 4), (4, 0),
        (5, 7), (7, 9), (9, 6), (6, 8), (8, 5),
        (0, 5), (1, 6), (2, 7), (3, 8), (4, 9),
    ]
    n_pet = verify_cubic_instance("Petersen", pet_edges, 10, 5, False)
    print(f"TEST 2 PASS: Part 2 (cubic, Q3 |V|={n_q3} YES & Petersen |V|={n_pet} NO exact full path DFS)")


def test_algebraic_table():
    # Verify f(th, td) <= g(th + td) for all 0<=th<=n, 0<=td<=5, (th,td)!=(n,5)
    # and f(n, 5) > g(n + 4), plus early-stop inequality for all even n in [8, 40].
    for n in range(8, 42, 2):
        g = [2 * t if t <= n else n + t for t in range(n + 5)]
        for th in range(n + 1):
            for td in range(6):
                t = th + td
                f = 2 * th + td
                if th == n and td == 5:
                    assert f > g[n + 4]
                elif t <= n + 4:
                    assert f <= g[t]
        for r in range(n + 5):
            left_r1 = 2 * (r + 1) if r + 1 <= n else n + r + 1
            right_max_r = g[r]
            assert left_r1 > right_max_r
    print("TEST 3 PASS: Algebraic score inequalities for all even n in [8, 40]")


def main():
    test_part1_3conn()
    test_part2_cubic()
    test_algebraic_table()
    print("PASS")


if __name__ == "__main__":
    main()
