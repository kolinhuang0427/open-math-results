"""Exact zero-float stdlib verifier for targets/bredereck-1604.06302-da-fpt-delta/PROOF.md."""

from collections import Counter, deque
import random


def edmonds_karp(n_nodes, src, snk, adj_cap):
    """Exact integer Edmonds-Karp max-flow. adj_cap: list of dict {v: cap}."""
    cap = [dict(d) for d in adj_cap]
    for u in range(n_nodes):
        for v in list(cap[u].keys()):
            if u not in cap[v]:
                cap[v][u] = 0
    flow = 0
    while True:
        parent = [-1] * n_nodes
        parent[src] = src
        q = deque([src])
        while q and parent[snk] == -1:
            u = q.popleft()
            for v, c in cap[u].items():
                if c > 0 and parent[v] == -1:
                    parent[v] = u
                    if v == snk:
                        break
                    q.append(v)
        if parent[snk] == -1:
            break
        aug = None
        v = snk
        while v != src:
            u = parent[v]
            c = cap[u][v]
            aug = c if aug is None or c < aug else aug
            v = u
        v = snk
        while v != src:
            u = parent[v]
            cap[u][v] -= aug
            cap[v][u] += aug
            v = u
        flow += aug
    return flow, cap


def degrees(n, edges):
    ind = [0] * n
    outd = [0] * n
    for u, v in edges:
        assert 0 <= u < n and 0 <= v < n and u != v
        outd[u] += 1
        ind[v] += 1
    return ind, outd


def is_k_anonymous(ind, outd, k):
    cnt = Counter(zip(ind, outd))
    return all(c >= k for c in cnt.values())


def realize_lemma1(n, edges, x, y, r):
    """Construct flow network of Lemma 1 and return realized arc set A'."""
    assert len(x) == n and len(y) == n
    assert r <= n - 1
    ind, outd = degrees(n, edges)
    for v in range(n):
        assert x[v] >= 0 and y[v] >= 0
        assert ind[v] + x[v] <= r
        assert outd[v] + y[v] <= r
    s = sum(x)
    assert s == sum(y)
    assert s > 2 * r * r

    src = 2 * n
    snk = 2 * n + 1
    adj = [{} for _ in range(2 * n + 2)]
    for v in range(n):
        if y[v] > 0:
            adj[src][v] = y[v]
        if x[v] > 0:
            adj[n + v][snk] = x[v]
    for u in range(n):
        for w in range(n):
            if u != w and (u, w) not in edges:
                adj[u][n + w] = 1
    val, res = edmonds_karp(2 * n + 2, src, snk, adj)
    assert val == s, f"flow {val} != s {s}"
    added = set()
    for u in range(n):
        for nv, c in res[u].items():
            if n <= nv < 2 * n and c == 0:
                w = nv - n
                if u != w and (u, w) not in edges:
                    added.add((u, w))
    assert len(added) == s
    assert added.isdisjoint(edges)
    for u, w in added:
        assert u != w
    n_ind, n_outd = degrees(n, edges | added)
    for v in range(n):
        assert n_ind[v] == ind[v] + x[v]
        assert n_outd[v] == outd[v] + y[v]
    return added


def make_random_simple_digraph(rng, n, max_deg):
    edges = set()
    ind = [0] * n
    outd = [0] * n
    pairs = [(u, v) for u in range(n) for v in range(n) if u != v]
    rng.shuffle(pairs)
    for u, v in pairs:
        if outd[u] < max_deg and ind[v] < max_deg and rng.randrange(100) < 45:
            edges.add((u, v))
            outd[u] += 1
            ind[v] += 1
    return edges


def suite_1_lemma1():
    rng = random.Random(160406302)
    tested = 0
    for r in [1, 2, 3, 4]:
        n = max(r + 2, 2 * r + 3)
        for trial in range(5):
            edges = make_random_simple_digraph(rng, n, max(0, r - 1))
            ind, outd = degrees(n, edges)
            # Build demands with sum == 2*r*r + 1 (tightest threshold!)
            target_s = 2 * r * r + 1
            if sum(r - ind[v] for v in range(n)) < target_s:
                n2 = 2 * r * r + 3
                edges = make_random_simple_digraph(rng, n2, max(0, r - 1))
                ind, outd = degrees(n2, edges)
                cur_n = n2
            else:
                cur_n = n
            x = [0] * cur_n
            y = [0] * cur_n
            rem = target_s
            idxs = list(range(cur_n))
            rng.shuffle(idxs)
            for v in idxs:
                take = min(rem, r - ind[v])
                x[v] = take
                rem -= take
                if rem == 0:
                    break
            assert rem == 0
            rem = target_s
            rng.shuffle(idxs)
            for v in idxs:
                take = min(rem, r - outd[v])
                y[v] = take
                rem -= take
                if rem == 0:
                    break
            assert rem == 0
            realize_lemma1(cur_n, edges, x, y, r)
            tested += 1
    assert tested == 20
    print(f"PASS suite_1_lemma1 ({tested} tight flow realizations)")


def case1_reduce(n, edges, s_edges, k):
    """Execute Case 1 of Lemma 2 directly on (D, S) and verify result."""
    ind_d, outd_d = degrees(n, edges)
    delta_d = max(max(ind_d), max(outd_d))
    assert delta_d >= 1 and k >= 2
    assert s_edges.isdisjoint(edges)
    ind_s, outd_s = degrees(n, edges | s_edges)
    assert is_k_anonymous(ind_s, outd_s, k)
    delta_ds = max(max(ind_s), max(outd_s))
    assert delta_ds >= delta_d + 5
    u_set = set()
    for u, v in s_edges:
        u_set.add(u)
        u_set.add(v)
    assert len(u_set) >= 4 * k * (delta_d + 2) ** 2

    cap = delta_d + 1
    tau_m = [min(cap, ind_s[v]) for v in range(n)]
    tau_p = [min(cap, outd_s[v]) for v in range(n)]
    flipped = False
    diff = sum(tau_p) - sum(tau_m)
    if diff < 0:
        flipped = True
        edges = {(v, u) for u, v in edges}
        s_edges = {(v, u) for u, v in s_edges}
        ind_d, outd_d = outd_d, ind_d
        ind_s, outd_s = outd_s, ind_s
        tau_m, tau_p = tau_p, tau_m
        diff = -diff
    assert diff >= 0
    assert sum(ind_s) - sum(tau_m) >= 4 * k

    if diff == 0:
        subcase = "1.0"
    elif diff >= k:
        subcase = "1.1"
        while diff >= 3 * k:
            v0 = next(v for v in range(n) if tau_m[v] <= delta_d)
            t0 = (tau_m[v0], tau_p[v0])
            block = [u for u in range(n) if (tau_m[u], tau_p[u]) == t0]
            assert len(block) >= k
            if len(block) <= 2 * k:
                for u in block:
                    tau_m[u] += 1
                diff -= len(block)
            else:
                for u in block[:k]:
                    tau_m[u] += 1
                diff -= k
            assert is_k_anonymous(tau_m, tau_p, k)
            assert max(tau_m) <= cap and max(tau_p) <= cap
        assert k <= diff < 3 * k
        # Pigeonhole on U
        cnt_u = Counter((tau_m[v], tau_p[v]) for v in u_set)
        t_big, _ = cnt_u.most_common(1)[0]
        block = [v for v in range(n) if (tau_m[v], tau_p[v]) == t_big]
        assert len(block) >= 4 * k
        for u in block[:diff]:
            tau_m[u] += 1
        assert is_k_anonymous(tau_m, tau_p, k)
        assert sum(tau_m) == sum(tau_p)
        assert sum(tau_p) <= sum(outd_s)
    else:
        subcase = "1.2"
        assert 1 <= diff < k
        cnt_u = Counter((tau_m[v], tau_p[v]) for v in u_set)
        t_big, _ = cnt_u.most_common(1)[0]
        block = [v for v in range(n) if (tau_m[v], tau_p[v]) == t_big]
        assert len(block) >= 4 * k
        for u in block[: k + diff]:
            tau_m[u] += 1
        for u in block[k + diff : 2 * k + diff]:
            tau_p[u] += 1
        assert is_k_anonymous(tau_m, tau_p, k)
        assert sum(tau_m) == sum(tau_p)
        assert sum(tau_p) < sum(outd_s)

    r = delta_d + 2
    assert max(tau_m) <= r and max(tau_p) <= r
    x = [tau_m[v] - ind_d[v] for v in range(n)]
    y = [tau_p[v] - outd_d[v] for v in range(n)]
    s_new = sum(x)
    assert s_new == sum(y)
    assert 2 * s_new >= len(u_set)
    assert s_new > 2 * r * r
    added = realize_lemma1(n, edges, x, y, r)
    n_ind, n_outd = degrees(n, edges | added)
    assert is_k_anonymous(n_ind, n_outd, k)
    new_delta = max(max(n_ind), max(n_outd))
    assert new_delta <= delta_d + 2 < delta_ds
    assert (len(added), new_delta) < (len(s_edges), delta_ds)
    return subcase, flipped, len(added), new_delta


def build_case1_instance(delta_d, k, mode):
    """Build a valid simple digraph D (max deg = delta_d) + k-anon S with |U| >= 4k(delta_d+2)^2 and delta_ds = delta_d+5."""
    assert delta_d == 1 and k == 2
    # 4*2*9 = 72 vertices in U. Build D with 1-arcs and S achieving specific diff(tau_0).
    if mode == "1.0":
        # 2 blocks of size 40 in D+S: (6, 0) and (0, 6) -> tau_0 has (2,0):40 and (0,2):40 -> diff=0
        n = 80
        edges = set()
        # Give D max deg 1 using 2 disjoint arcs inside each half (so ind_d, outd_d <= 1)
        for i in range(0, 80, 2):
            edges.add((i, i + 1))
        # Target in D+S: (6, 1) on [0..39] and (1, 6) on [40..79]
        # Wait: (0,1) edges mean evens have (0,1), odds have (1,0).
        # Let's make D a single 4-cycle? No, just 40 disjoint arcs (a_i -> b_i): a_i has (0,1), b_i has (1,0).
        # Add S making a_i -> (6,1) (needs +6 in, 0 out) and b_i -> (1,6) (needs 0 in, +5 out)!
        # Wait: 40*6 = 240 in vs 40*5 = 200 out! So make a_i -> (6,1) and b_i -> (1,6)? No, 10 extra.
        # Exact: a_i (0,1) -> (6,1) (+6 in, 0 out); b_i (1,0) -> (1,6) (0 in, +6 out)!
        # Wait: (1,0) -> (1,6) needs +6 out, (0,1) -> (6,1) needs +6 in! Equal sum = 240!
        a = list(range(0, 80, 2))
        b = list(range(1, 80, 2))
        s_edges = set()
        # Add 6 arcs from each b[i] to a[(i+j)%40] for j=1..6 (none in edges since edges is b[i]<-a[i]!)
        for i in range(40):
            for j in range(1, 7):
                s_edges.add((b[i], a[(i + j) % 40]))
        return n, edges, s_edges
    elif mode == "1.1":
        # Need diff(tau_0) >= 3k = 6 so Round 1 actually executes!
        # Let D have 40 arcs (a_i -> b_i), a_i:(0,1), b_i:(1,0).
        # Wait: make block 1 (size 30): (6, 2) [+6 in, +1 out]
        #       block 2 (size 50): (1, 4) [0 in, +4 out] -> no, sum in = 180, sum out = 230.
        # Easy: block A (size 10): (6, 1) (cap: (2,1)), block B (size 50): (1, 2) (cap: (1,2)), block C (size 20): (2, 1) (cap: (2,1))
        # Check diff: A: 10*(1-2)=-10, B: 50*(2-1)=+50, C: 20*(1-2)=-20 -> diff = +20 >= 3k=6!
        # Sum in D+S: A=60, B=50, C=40 -> 150. Sum out D+S: A=10, B=100, C=20 -> 130. Adjust C to (2,2): sum in=150, out=150!
        # Wait: then C cap is (2,2), diff = -10 + 50 + 0 = +40 >= 6!
        n = 80
        # D = empty? Need delta_d = 1, so put 1 arc (0,1). Better: put 40 disjoint arcs (i -> i+40)
        # No, easiest: D has 1 arc per vertex? 1-regular: 40 disjoint 2-cycles! Every vertex has (1,1)!
        edges = set()
        for i in range(0, 80, 2):
            edges.add((i, i + 1))
            edges.add((i + 1, i))
        # Now every vertex has deg_D = (1, 1). Demands:
        # A (0..9, size 10): target (6, 1) -> x=5, y=0 -> cap (2,1) -> tau+ - tau- = -1 => -10
        # B (10..59, size 50): target (1, 2) -> x=0, y=1 -> cap (1,2) -> tau+ - tau- = +1 => +50
        # C (60..79, size 20): target (2, 2) -> x=1, y=1 -> cap (2,2) -> 0
        # Total x = 50 + 0 + 20 = 70. Total y = 0 + 50 + 20 = 70. diff(tau_0) = +40!
        # Realize with Lemma 1 (r=6, s=70 -> wait 2*36=72, add 2 more to C: target (2,2) on 22, so total 82).
        n = 82
        edges = set()
        for i in range(0, 82, 2):
            edges.add((i, i + 1))
            edges.add((i + 1, i))
        x = [5] * 10 + [0] * 50 + [1] * 22
        y = [0] * 10 + [1] * 50 + [1] * 22
        # Adjust 10 -> 11 for A so x=55, y=50? No, C has x=y=22 -> s=72! Wait 72 <= 72, use C=24 (n=84): x=y=74 > 72!
        n = 84
        edges = set()
        for i in range(0, 84, 2):
            edges.add((i, i + 1))
            edges.add((i + 1, i))
        x = [5] * 10 + [0] * 50 + [1] * 24
        y = [0] * 10 + [1] * 50 + [1] * 24
        s_edges = realize_lemma1(n, edges, x, y, 6)
        return n, edges, s_edges
    elif mode == "1.2":
        # Need 1 <= diff(tau_0) < k = 2, i.e. diff(tau_0) = 1!
        # D = 42 disjoint 2-cycles (n=84), every vertex has (1, 1).
        # A (size 10): target (6, 1) -> x=5, y=0 -> cap (2,1) -> -10
        # B (size 11): target (1, 2) -> x=0, y=1 -> cap (1,2) -> +11 -> total diff = +1!
        # C (size 63): target (2, 2) -> x=1, y=1 -> cap (2,2) -> 0
        # Total x = 50 + 63 = 113; total y = 11 + 63 = 74 -> mismatch 39!
        # So make B size 50: target (1,2) -> +50, and A1 size 49: target (2,1) -> -49! Total diff = +1!
        # Wait need delta_ds = 6: make A0 size 2: (6, 1) [cap (2,1), -2], A1 size 47: (2, 1) [-47], B size 50: (1, 2) [+50], C size 20: (2, 2) [0].
        # Check sum x = 2*5 + 47*1 + 0 + 20 = 77. Check sum y = 0 + 0 + 50 + 20 = 70.
        # Add 7 to A1? No, just make A0 size 2: (6,1) [x=10, y=0, cap -2], A1 size 40: (2,1) [x=40, y=0, cap -40], B size 43: (1,2) [x=0, y=43, cap +43], need y += 7 -> add 7 to B? No, B gives +1 diff each!
        # Put (1, 3) on 7 vertices of B! Cap is STILL (1, 2) (diff=+1), while actual y=2!
        # Check: A0=2: (6,1) [x=5, y=0, d=-1], A1=40: (2,1) [x=1, y=0, d=-1], B0=7: (1,3) [x=0, y=2, d=+1], B1=36: (1,2) [x=0, y=1, d=+1], C=25: (2,2) [x=1, y=1, d=0].
        # Sum x = 10 + 40 + 0 + 0 + 25 = 75. Sum y = 0 + 0 + 14 + 36 + 25 = 75! > 72!
        # Sum diff = -2 - 40 + 7 + 36 + 0 = +1!
        # Total n = 2 + 40 + 7 + 36 + 25 = 110 (even!).
        n = 110
        edges = set()
        for i in range(0, 110, 2):
            edges.add((i, i + 1))
            edges.add((i + 1, i))
        x = [5] * 2 + [1] * 40 + [0] * 7 + [0] * 36 + [1] * 25
        y = [0] * 2 + [0] * 40 + [2] * 7 + [1] * 36 + [1] * 25
        s_edges = realize_lemma1(n, edges, x, y, 6)
        return n, edges, s_edges
    else:
        raise ValueError(mode)


def suite_2_case1():
    for mode in ["1.0", "1.1", "1.2"]:
        n, edges, s_edges = build_case1_instance(1, 2, mode)
        sub, flp, s_new, d_new = case1_reduce(n, edges, s_edges, 2)
        assert sub == mode and not flp
        print(f"  Case 1 subcase {sub}: n={n} |S|={len(s_edges)} -> |S'|={s_new}, max_deg={d_new}")
    # Also test reversed (diff < 0) branch on 1.1 and 1.2
    for mode in ["1.1", "1.2"]:
        n, edges, s_edges = build_case1_instance(1, 2, mode)
        edges_r = {(v, u) for u, v in edges}
        s_r = {(v, u) for u, v in s_edges}
        sub, flp, s_new, d_new = case1_reduce(n, edges_r, s_r, 2)
        assert sub == mode and flp
    print("PASS suite_2_case1 (subcases 1.0, 1.1, 1.2 + reversed symmetry)")


def simulate_case2b(n, edges, s_edges, k, delta_d, do_flow=False, u_override=None):
    """Run U_0 absorption + Steps A, B, C of Case 2b exactly as written in PROOF.md and verify every invariant."""
    ind_d, outd_d = degrees(n, edges)
    assert max(max(ind_d), max(outd_d)) == delta_d >= 1
    c_p = 5 * (delta_d + 2) ** 2
    c = 4 * (delta_d + 2) ** 2
    K = (c_p * (delta_d + 1) + 2) * (8 * delta_d + 2)
    if s_edges is not None:
        assert s_edges.isdisjoint(edges)
        assert is_k_anonymous(*degrees(n, edges | s_edges), k)
        u_set = {u for e in s_edges for u in e}
    else:
        u_set = set(u_override)
    assert len(u_set) >= k and len(u_set) < c * k

    # Absorb incomplete residual blocks B_D(t) \ U into U_0
    u_0 = set(u_set)
    res_blocks = {}
    for v in range(n):
        if v not in u_set:
            res_blocks.setdefault((ind_d[v], outd_d[v]), []).append(v)
    for t, vs in res_blocks.items():
        if 0 < len(vs) < k:
            u_0.update(vs)
    assert len(u_set) <= len(u_0) < c_p * k

    # Verify block invariant on V \ U_0
    blocks_init = {}
    for v in range(n):
        if v not in u_0:
            t = (ind_d[v], outd_d[v])
            blocks_init.setdefault(t, []).append(v)
    for t, vs in blocks_init.items():
        assert len(vs) >= k

    T0 = sum(ind_d[v] - outd_d[v] for v in u_0)
    if T0 < 0:
        edges = {(v, u) for u, v in edges}
        ind_d, outd_d = outd_d, ind_d
        T0 = -T0
    assert 0 <= T0 < c_p * delta_d * k

    u_cur = set(u_0)

    def get_blocks():
        bl = {}
        for v in range(n):
            if v not in u_cur:
                bl.setdefault((ind_d[v], outd_d[v]), []).append(v)
        for vs in bl.values():
            assert len(vs) >= k
        return bl

    def imb():
        return sum(ind_d[v] - outd_d[v] for v in u_cur)

    # Step A
    while imb() > k * delta_d:
        bl = get_blocks()
        cand = [t for t in bl if t[1] > t[0]]
        assert cand
        t = cand[0]
        B = bl[t]
        d_B = t[1] - t[0]
        assert 1 <= d_B <= delta_d
        if len(B) >= 2 * k:
            take = min(len(B) - k, imb() // d_B)
            assert take >= k
        else:
            take = len(B)
        for v in B[:take]:
            u_cur.add(v)
    T_a = imb()
    assert abs(T_a) <= k * delta_d
    assert len(u_cur) <= len(u_0) + T0 + 2 * k
    assert len(u_cur) < (c_p * (delta_d + 1) + 2) * k

    # Step B
    iters = 0
    while len(u_cur) < 4 * k:
        bl = get_blocks()
        if not bl:
            break
        iters += 1
        t = sorted(bl)[0]
        B = bl[t]
        take = k if len(B) >= 2 * k else len(B)
        for v in B[:take]:
            u_cur.add(v)
    assert iters <= 3

    bl_final = get_blocks()
    if len(u_cur) < 4 * k:
        # Possibility (i): Step B termination with |U'| < 4k forces V \ U' empty
        assert not bl_final
        assert len(u_cur) == n and n < 4 * k
        assert imb() == 0
        r_p = delta_d + 2
        x = [r_p - ind_d[v] for v in range(n)]
        y = [r_p - outd_d[v] for v in range(n)]
        s_p = sum(x)
        assert s_p == sum(y) and s_p >= 2 * n >= 2 * k > 2 * r_p * r_p
        assert s_p < 4 * k * (delta_d + 2) < K * k
        if do_flow:
            added = realize_lemma1(n, edges, x, y, r_p)
            n_ind, n_outd = degrees(n, edges | added)
            assert is_k_anonymous(n_ind, n_outd, k)
        return "i"

    # Possibility (ii): |U'| >= 4k (works whether V \ U' is nonempty or empty!)
    assert 4 * k <= len(u_cur) < (c_p * (delta_d + 1) + 2) * k
    T_p = imb()
    assert abs(T_p) < 7 * k * delta_d
    q, R = divmod(abs(T_p), k)
    assert 0 <= q <= 7 * delta_d - 1 and 0 <= R <= k - 1
    u_list = sorted(u_cur)
    A1 = u_list[: k + R]
    A2 = u_list[k + R : 2 * k + R]
    A3 = u_list[2 * k + R :]
    assert len(A1) >= k and len(A2) == k and len(A3) >= k + 1
    tau = {}
    if T_p >= 0:
        for v in A1:
            tau[v] = (delta_d + 3, delta_d + 2)
        for v in A2:
            tau[v] = (delta_d + 2 + q, delta_d + 3)
        for v in A3:
            tau[v] = (delta_d + 2, delta_d + 2)
    else:
        for v in A1:
            tau[v] = (delta_d + 2, delta_d + 3)
        for v in A2:
            tau[v] = (delta_d + 3, delta_d + 2 + q)
        for v in A3:
            tau[v] = (delta_d + 2, delta_d + 2)
    assert sum(tau[v][0] - tau[v][1] for v in u_list) == T_p

    r_p = 8 * delta_d + 2
    for v in u_list:
        assert delta_d + 2 <= tau[v][0] < r_p
        assert delta_d + 2 <= tau[v][1] < r_p
    x = [tau[v][0] - ind_d[v] for v in u_list]
    y = [tau[v][1] - outd_d[v] for v in u_list]
    assert all(a >= 2 for a in x) and all(b >= 2 for b in y)
    s_p = sum(x)
    assert s_p == sum(y)
    assert s_p >= 2 * len(u_list) >= 8 * k
    assert s_p < K * k
    if do_flow:
        assert s_p > 2 * r_p * r_p and r_p <= len(u_list) - 1
        idx_map = {v: i for i, v in enumerate(u_list)}
        sub_edges = {(idx_map[u], idx_map[v]) for u, v in edges if u in idx_map and v in idx_map}
        added_sub = realize_lemma1(len(u_list), sub_edges, x, y, r_p)
        added = {(u_list[u], u_list[v]) for u, v in added_sub}
        assert added.isdisjoint(edges)
        n_ind, n_outd = degrees(n, edges | added)
        assert is_k_anonymous(n_ind, n_outd, k)
    return ("ii", q, R, T_p >= 0)


def suite_3_case2b():
    # Test pure-algebraic Case 2b scenarios covering Step A all branches, Step B (i) & (ii), q=0, q=1, q>=2, R=0, R=k-1, T'<0
    delta_d = 1
    k = 201  # > 2 * 10^2 = 200
    # Wait: for fast flow test with do_flow=True, we run one real graph with n ~ 900? Actually 804 vertices takes ~1s or less?
    # Better: verify exact Case 2b invariants on realistic large k=201 degree lists AND run full flow realization on reduced k=201 (actually n_U' = 4k = 804 is slow for O(n^2) dict).
    # Instead, let's check: realize_lemma1 for n=120 with a smaller k=30 (just to test the flow & k-anon wiring on D[U'] -> D+S'), with r_p=10 so s_p >= 240 > 200!
    # Wait: even for k=201, Lemma 1 only checks |U'| >= 4k = 804 and r'=10. Let's check speed with a 1-time flow on k=26? No, 8*26=208 > 200!
    # 4*26 = 104 vertices -> super fast!
    # Check: k=26 fails k > 2*(8*1+2)^2 = 200, yet s' >= 8*26 = 208 > 200 = 2*r'^2 and |U'|-1 = 103 > 10!
    def build_degree_case(delta_d, k, u_in, u_out, outside_blocks):
        # Construct a balanced simple digraph via exact edge counts? Actually we only need a digraph with given degrees when testing flow.
        # For pure Step A/B/C verification (no flow), we just verify via balanced fake edges? No, build real simple digraph!
        # Easy real simple digraph: disjoint arcs and isolated vertices for delta_d=1!
        # For delta_d=1: let a=#(0,1), b=#(1,0), c=#(1,1), d=#(0,0) with a==b!
        # Put a disjoint arcs (u -> v) and a cycle C_c (if c>=2) and d isolated vertices!
        u_a = u_out
        u_b = u_in
        out_a = outside_blocks.get((0, 1), 0)
        out_b = outside_blocks.get((1, 0), 0)
        out_c = outside_blocks.get((1, 1), 0)
        out_d = outside_blocks.get((0, 0), 0)
        assert u_a + out_a == u_b + out_b
        tot_a = u_a + out_a
        tot_c = out_c
        tot_d = out_d
        n = 2 * tot_a + tot_c + tot_d
        edges = set()
        # (0,1) vertices: 0..tot_a-1; (1,0): tot_a..2*tot_a-1
        for i in range(tot_a):
            edges.add((i, tot_a + i))
        # (1,1) vertices: 2*tot_a .. 2*tot_a + tot_c - 1
        base = 2 * tot_a
        if tot_c >= 2:
            for i in range(tot_c):
                edges.add((base + i, base + (i + 1) % tot_c))
        u_set = set(range(u_a)) | set(range(tot_a, tot_a + u_b))
        return n, edges, u_set

    # Scenario 1: Possibility (i) (V \ U' empty, n = 2*k + k = 3k < 4k)
    n, edges, u_set = build_degree_case(1, 201, 201, 201, {})
    assert simulate_case2b(n, edges, None, 201, 1, do_flow=False, u_override=u_set) == "i"

    # Scenario 2: Step A runs with |B| >= 2k and hits floor(T/d_B), Step B doesn't run, T' >= 0, q = 0
    n, edges, u_set = build_degree_case(1, 201, 500, 0, {(0, 1): 500, (1, 1): 500})
    res = simulate_case2b(n, edges, None, 201, 1, do_flow=False, u_override=u_set)
    assert res[0] == "ii" and res[1] == 0 and res[3] is True

    # Scenario 3: Step B takes (0,1) x2 (201 then 201 -> T' = 101-402 = -301, |U'|=703), then (0,1) all 201 -> T'=-502 < 0!
    n, edges, u_set = build_degree_case(1, 201, 201, 100, {(0, 1): 603, (1, 0): 502, (1, 1): 400})
    res = simulate_case2b(n, edges, None, 201, 1, do_flow=False, u_override=u_set)
    assert res[0] == "ii" and res[3] is False

    # Scenario 4: full Edmonds-Karp realization on D[U'] -> D+S' (note s' >= 8*26 = 208 > 200 = 2*10^2)
    k_small = 26
    n, edges, u_set = build_degree_case(1, k_small, 26, 0, {(0, 1): 26, (1, 1): 100})
    res = simulate_case2b(n, edges, None, k_small, 1, do_flow=True, u_override=u_set)
    assert res[0] == "ii"

    # Scenario 5: real k-anonymous S where U-vertices land on an incomplete residual block B_D(t) \ U!
    # Check-2's exact witness: n=7, k=2, A={(1,0),(0,2),(5,6)}, S={(3,4),(4,3)} -> |B_D((1,1))\U|=1
    n5 = 7
    d5 = {(1, 0), (0, 2), (5, 6)}
    s5 = {(3, 4), (4, 3)}
    ind5, outd5 = degrees(n5, d5)
    assert is_k_anonymous(*degrees(n5, d5 | s5), 2)
    u5 = {u for e in s5 for u in e}
    assert len([v for v in range(n5) if v not in u5 and (ind5[v], outd5[v]) == (1, 1)]) == 1
    u0_5 = set(u5)
    rb5 = {}
    for v in range(n5):
        if v not in u5:
            rb5.setdefault((ind5[v], outd5[v]), []).append(v)
    for t, vs in rb5.items():
        if 0 < len(vs) < 2:
            u0_5.update(vs)
    for t in {(a, b) for a in range(2) for b in range(2)}:
        rem = [v for v in range(n5) if v not in u0_5 and (ind5[v], outd5[v]) == t]
        assert len(rem) == 0 or len(rem) >= 2
    assert 0 in u0_5

    # Also test q = 0, 1, 2, 6, R = 0, k-1, T' >= 0 and T' < 0 (3 target tuples are pairwise distinct for all q >= 0)!
    for Tp in [0, 1, k_small - 1, k_small, k_small + 5, 2 * k_small + 25, -1, -k_small, -k_small - 5, -6 * k_small - 25]:
        delta_d = 1
        u_n = 4 * k_small
        q, R = divmod(abs(Tp), k_small)
        assert 0 <= q <= 7 * delta_d - 1 and 0 <= R <= k_small - 1
        a1, a2, a3 = k_small + R, k_small, u_n - 2 * k_small - R
        assert a1 >= k_small and a2 == k_small and a3 >= k_small + 1
        if Tp >= 0:
            s_diff = a1 * 1 + a2 * (q - 1)
            max_c = max(delta_d + 3, delta_d + 2 + q)
        else:
            s_diff = a1 * (-1) + a2 * (1 - q)
            max_c = max(delta_d + 3, delta_d + 2 + q)
        assert s_diff == Tp
        assert max_c < 8 * delta_d + 2
        # Check pairwise distinctness & anonymity of target degrees (even for q=1!)
        cnt = Counter()
        if Tp >= 0:
            cnt[(delta_d + 3, delta_d + 2)] += a1
            cnt[(delta_d + 2 + q, delta_d + 3)] += a2
            cnt[(delta_d + 2, delta_d + 2)] += a3
        else:
            cnt[(delta_d + 2, delta_d + 3)] += a1
            cnt[(delta_d + 3, delta_d + 2 + q)] += a2
            cnt[(delta_d + 2, delta_d + 2)] += a3
        assert len(cnt) == 3
        assert all(v >= k_small for v in cnt.values())
    # Scenario 6 (R1 audit B1 regression A): U = V with n = 5k >= 4k (0 Step B iters, V \ U' empty!)
    n6 = 5 * 201
    edges6 = {(i, (i + 1) % n6) for i in range(n6)}
    res6 = simulate_case2b(n6, edges6, None, 201, 1, do_flow=False, u_override=set(range(n6)))
    assert res6 == ("ii", 0, 0, True)
    # Live flow realization on U = V, n = 5*k_small (130 vertices):
    n6s = 5 * k_small
    edges6s = {(i, (i + 1) % n6s) for i in range(n6s)}
    res6s = simulate_case2b(n6s, edges6s, None, k_small, 1, do_flow=True, u_override=set(range(n6s)))
    assert res6s == ("ii", 0, 0, True)

    # Scenario 7 (R1 audit B1 regression B): Step B jumps 3k -> 4.5k emptying V \ U' in 1 iteration!
    n7 = 3 * 201 + 301
    edges7 = {(i, (i + 1) % n7) for i in range(n7)}
    res7 = simulate_case2b(n7, edges7, None, 201, 1, do_flow=False, u_override=set(range(3 * 201)))
    assert res7 == ("ii", 0, 0, True)
    # Live flow realization on Step B jump 3*k_small -> 3*k_small + 39 (117 vertices):
    n7s = 3 * k_small + 39
    edges7s = {(i, (i + 1) % n7s) for i in range(n7s)}
    res7s = simulate_case2b(n7s, edges7s, None, k_small, 1, do_flow=True, u_override=set(range(3 * k_small)))
    assert res7s == ("ii", 0, 0, True)

    print("PASS suite_3_case2b (U_0 absorption + check-2 CE, Step A/B/C, Possibility i/ii, B1 regressions, q=0/1/2+, R=0/k-1, T'<0, live flow)")


def suite_4_bounds_and_remark1():
    for d in range(1, 51):
        c_p = 5 * (d + 2) ** 2
        r_p = 8 * d + 2
        B = d + 8 * r_p * r_p * (d + 2) ** 2
        K = (c_p * (d + 1) + 2) * r_p
        assert 4 * (d + 2) ** 2 + (d + 1) ** 2 < c_p
        assert B - d > K
        assert 4 * (d + 2) < K
        assert 6 < c_p * (d + 1) + 2
        assert d + 3 <= r_p - 1
        assert d + 2 + (7 * d - 1) <= r_p - 1
        k_min = 2 * r_p * r_p + 1
        assert d + 2 < k_min
        assert r_p < 4 * k_min - 1
        assert 8 * k_min > 2 * r_p * r_p
        # Phase 2 block-set inequality
        for s0 in range(1, 20):
            assert 2 * s0 * (d + 1) > 2 * s0 * d + 2 * s0 - 1
        # Phase 1 R <= n-1 from n(n-1) > 2*R^2
        # Check minimal n with n(n-1) > 2*B*B
        # (B)*(B-1) < B*B < 2*B*B so n >= B+1
        assert B * (B - 1) <= 2 * B * B

    # Check Remark 1 (subtle issue (b) in source paper L1794-1797):
    # A vertex v in V(S) gaining ONLY incoming arc (u, v) has tau+(v) == deg_D+(v).
    n = 4
    D = set()
    S = {(0, 1), (2, 3)}
    ind_d, outd_d = degrees(n, D)
    ind_s, outd_s = degrees(n, D | S)
    delta_d = 0
    tau_p = [min(delta_d + 1, outd_s[v]) for v in range(n)]
    pos_out = sum(1 for v in range(n) if tau_p[v] > outd_d[v])
    assert pos_out == 2 < 4 == len({0, 1, 2, 3})
    print("PASS suite_4_bounds_and_remark1 (d=1..50 + Remark 1 witness)")


def suite_5_block_set_localization():
    # Verify Claim in Lemma 3 on concrete simple digraphs with s0=2, delta_d=1
    delta_d = 1
    s0 = 2
    alpha = 2 * s0 * (delta_d + 1)  # 8
    # D has alpha + 1 = 9 vertices of degree (0,0) (0..8) and 2 vertices (9,10) in a 2-cycle (1,1)
    # Wait: make C = {0..7, 9, 10}, so v = 8 is in V(A') \ C!
    n = 11
    edges = {(9, 10), (10, 9)}
    ind_d, outd_d = degrees(n, edges)
    C = set(range(8)) | {9, 10}
    assert len([v for v in C if (ind_d[v], outd_d[v]) == (0, 0)]) == alpha
    # A' uses v=8 outside C: {(8, 0), (0, 8)} (a 2-cycle giving 0 and 8 deg (1,1), joining 9,10 -> k=4 anon!)
    a_prime = {(8, 0), (0, 8)}
    assert is_k_anonymous(*degrees(n, edges | a_prime), 4)
    # Swap v=8 -> v* in (B_D(0,0) cap C) \ V(A') with no D-arcs to V_v = {0}
    v = 8
    v_minus = {u for u, w in a_prime if w == v}
    v_plus = {w for u, w in a_prime if u == v}
    v_a = {u for e in a_prime for u in e}
    forbidden = set(v_a)
    for u in v_minus:
        forbidden |= {w for x, w in edges if x == u}
    for u in v_plus:
        forbidden |= {x for x, w in edges if w == u}
    cands = [w for w in C if (ind_d[w], outd_d[w]) == (ind_d[v], outd_d[v]) and w not in forbidden]
    assert len(cands) >= 1
    v_star = cands[0]
    a_star = {(u, w) for u, w in a_prime if u != v and w != v} | {(u, v_star) for u in v_minus} | {(v_star, w) for w in v_plus}
    assert a_star.isdisjoint(edges)
    assert all(u != w for u, w in a_star)
    assert len(a_star) == len(a_prime)
    assert Counter(zip(*degrees(n, edges | a_star))) == Counter(zip(*degrees(n, edges | a_prime)))
    assert is_k_anonymous(*degrees(n, edges | a_star), 4)
    assert v_star in C and a_star.issubset({(u, w) for u in C for w in C})
    # Also verify Phase 2 max-degree filter rejects check-2's CE for r(d)=d:
    d_ce = {(0, 2), (0, 3), (2, 0), (2, 3)}
    s_ce = {(0, 1), (2, 1)}
    ind_ce0, outd_ce0 = degrees(4, d_ce)
    delta_ce0 = max(max(ind_ce0), max(outd_ce0))
    assert delta_ce0 == 2
    ind_ce1, outd_ce1 = degrees(4, d_ce | s_ce)
    assert is_k_anonymous(ind_ce1, outd_ce1, 2)
    assert max(max(ind_ce1), max(outd_ce1)) == 3 > delta_ce0
    print("PASS suite_5_block_set_localization (+ Phase 2 max_deg <= R check)")


def main():
    suite_1_lemma1()
    suite_2_case1()
    suite_3_case2b()
    suite_4_bounds_and_remark1()
    suite_5_block_set_localization()
    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
