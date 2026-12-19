"""Independent adversarial checker (check-7) for harary-1984-geodesic-interval-game.

Written strictly from PROOF.md before inspecting verify.py.
Pure integer arithmetic only (0 floats, 0 complex, 0 true division ast.Div).
"""

import ast
from collections import deque
from functools import lru_cache
import itertools
import random


def check_ast_purity(path):
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    bad_floats = 0
    bad_complex = 0
    bad_divs = 0
    bad_calls = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            if tname == "float":
                bad_floats += 1
            elif tname == "complex":
                bad_complex += 1
        elif isinstance(node, ast.Div):
            bad_divs += 1
        elif isinstance(node, ast.Name) and node.id in ("fl" + "oat", "com" + "plex"):
            bad_calls.append(node.id)
    return bad_floats, bad_complex, bad_divs, bad_calls


def make_graph(n, edges):
    norm_edges = []
    seen = set()
    for u, v in edges:
        if u == v:
            raise ValueError("self-loop")
        if u > v:
            u, v = v, u
        if (u, v) not in seen:
            seen.add((u, v))
            norm_edges.append((u, v))
    norm_edges.sort()
    return n, norm_edges


def adj_masks(n, edges):
    adj = [0] * n
    for u, v in edges:
        adj[u] |= 1 << v
        adj[v] |= 1 << u
    return adj


def canon_label(n, edges):
    """Exact canonical form for small n <= 6 (brute force over permutations)."""
    adj = adj_masks(n, edges)
    best = None
    for perm in itertools.permutations(range(n)):
        inv = [0] * n
        for i, p in enumerate(perm):
            inv[p] = i
        bits = 0
        idx = 0
        for i in range(n):
            for j in range(i + 1, n):
                if (adj[perm[i]] >> perm[j]) & 1:
                    bits |= 1 << idx
                idx += 1
        if best is None or bits < best:
            best = bits
    return best


def all_non_iso_graphs(n):
    if n == 0:
        return [(0, [])]
    pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
    seen = set()
    out = []
    for mask in range(1 << len(pairs)):
        edges = [pairs[k] for k in range(len(pairs)) if (mask >> k) & 1]
        c = canon_label(n, edges)
        if c not in seen:
            seen.add(c)
            out.append((n, edges))
    return out


def pad_2k2(n, edges):
    if len(edges) >= 2:
        return n, list(edges), False
    new_edges = list(edges)
    new_edges.append((n, n + 1))
    new_edges.append((n + 2, n + 3))
    return n + 4, new_edges, True


def node_kayles_winner(n, edges):
    """Return True if Alice (first player) wins Node Kayles on (n, edges)."""
    adj = adj_masks(n, edges)
    full = (1 << n) - 1

    @lru_cache(maxsize=None)
    def win(blocked):
        avail = full & ~blocked
        while avail:
            lsb = avail & -avail
            v = lsb.bit_length() - 1
            avail ^= lsb
            if not win(blocked | (1 << v) | adj[v]):
                return True
        return False

    return win(0)


def node_kayles_strategy(n, edges):
    """Return dict mapping blocked_mask -> winning move v (or None if losing)."""
    adj = adj_masks(n, edges)
    full = (1 << n) - 1
    memo = {}

    def solve(blocked):
        if blocked in memo:
            return memo[blocked]
        avail = full & ~blocked
        while avail:
            lsb = avail & -avail
            v = lsb.bit_length() - 1
            avail ^= lsb
            if solve(blocked | (1 << v) | adj[v]) is None:
                memo[blocked] = v
                return v
        memo[blocked] = None
        return None

    solve(0)
    return solve


def build_reduction(n0, edges0):
    """Build H and G = complement(H) exactly per PROOF.md Section 2."""
    n_p, edges_p, padded = pad_2k2(n0, edges0)
    m = len(edges_p)
    assert m >= 2
    n_h = n_p + 4 * m
    h_adj = [0] * n_h
    gadgets = []
    for i, (x, y) in enumerate(edges_p):
        base = n_p + 4 * i
        a, b, c, d = base, base + 1, base + 2, base + 3
        gadgets.append((x, y, a, b, c, d))
        h_edges = [(a, b), (a, c), (b, c), (b, d), (c, d), (x, a), (y, a)]
        for u, v in h_edges:
            h_adj[u] |= 1 << v
            h_adj[v] |= 1 << u
    full = (1 << n_h) - 1
    g_adj = [full ^ h_adj[u] ^ (1 << u) for u in range(n_h)]
    return {
        "n0": n0,
        "edges0": edges0,
        "n_p": n_p,
        "edges_p": edges_p,
        "padded": padded,
        "n": n_h,
        "full": full,
        "h_adj": h_adj,
        "g_adj": g_adj,
        "gadgets": gadgets,
    }


def bfs_distances(n, adj):
    """All-pairs shortest-path distances via BFS; -1 means unreachable."""
    dist = []
    for s in range(n):
        ds = [-1] * n
        ds[s] = 0
        q = deque([s])
        while q:
            u = q.popleft()
            du = ds[u] + 1
            nbrs = adj[u]
            while nbrs:
                lsb = nbrs & -nbrs
                v = lsb.bit_length() - 1
                nbrs ^= lsb
                if ds[v] == -1:
                    ds[v] = du
                    q.append(v)
        dist.append(ds)
    return dist


def precompute_pair_intervals(n, adj):
    """Independent BFS I_g(u, w) and direct-path-enumeration I_l2(u, w)."""
    dist = bfs_distances(n, adj)
    diam = 0
    ig = [[0] * n for _ in range(n)]
    il2 = [[0] * n for _ in range(n)]
    for u in range(n):
        for w in range(n):
            d = dist[u][w]
            if d == -1:
                diam = -1
            elif diam != -1 and d > diam:
                diam = d
            if u == w:
                ig[u][w] = 1 << u
                il2[u][w] = 1 << u
            elif d == -1:
                ig[u][w] = (1 << u) | (1 << w)
                il2[u][w] = (1 << u) | (1 << w)
            else:
                mask_g = (1 << u) | (1 << w)
                for v in range(n):
                    if dist[u][v] != -1 and dist[v][w] != -1 and dist[u][v] + dist[v][w] == d:
                        mask_g |= 1 << v
                ig[u][w] = mask_g
                # Independent I_l2: induced paths of length <= 2 between u and w
                if (adj[u] >> w) & 1:
                    # Length 1 edge exists; no length-2 path between u and w is induced
                    il2[u][w] = (1 << u) | (1 << w)
                else:
                    # Non-adjacent: any common neighbor gives an induced path u - v - w of length 2
                    common = adj[u] & adj[w]
                    il2[u][w] = (1 << u) | (1 << w) | common
    return diam, dist, ig, il2


def interval_of_set(s_mask, pair_table):
    res = s_mask
    verts = []
    tmp = s_mask
    while tmp:
        lsb = tmp & -tmp
        verts.append(lsb.bit_length() - 1)
        tmp ^= lsb
    for i in range(len(verts)):
        u = verts[i]
        row = pair_table[u]
        for j in range(i + 1, len(verts)):
            res |= row[verts[j]]
    return res


def playable_lemma1(s_mask, red):
    n = red["n"]
    full = red["full"]
    h_adj = red["h_adj"]
    p = full & ~s_mask
    verts = []
    tmp = s_mask
    while tmp:
        lsb = tmp & -tmp
        verts.append(lsb.bit_length() - 1)
        tmp ^= lsb
    for i in range(len(verts)):
        u = verts[i]
        hu = h_adj[u]
        for j in range(i + 1, len(verts)):
            w = verts[j]
            if (hu >> w) & 1:
                p &= hu | h_adj[w]
    return p


def check_star_and_degrees(red):
    """Verify PROOF.md Section 2 claims: V0 indep in H, gadgets, eq (*)."""
    n_p = red["n_p"]
    h_adj = red["h_adj"]
    v0_mask = (1 << n_p) - 1
    for v in range(n_p):
        assert (h_adj[v] & v0_mask) == 0, "V_0 must be independent in H"
    for x, y, a, b, c, d in red["gadgets"]:
        assert h_adj[a] == ((1 << x) | (1 << y) | (1 << b) | (1 << c))
        assert h_adj[b] == ((1 << a) | (1 << c) | (1 << d))
        assert h_adj[c] == ((1 << a) | (1 << b) | (1 << d))
        assert h_adj[d] == ((1 << b) | (1 << c))
        assert (h_adj[x] & h_adj[y]) == (1 << a), "eq (*) failed"


def check_lemma1_on_graph(red, exhaust_limit=15, rng=None, rand_samples=200):
    n = red["n"]
    full = red["full"]
    diam, dist, ig, il2 = precompute_pair_intervals(n, red["g_adj"])
    assert diam == 2, f"Expected diam=2, got {diam}"
    pair_checks = 0
    for u in range(n):
        for w in range(n):
            assert ig[u][w] == il2[u][w], f"I_g != I_l2 at ({u}, {w})"
            pair_checks += 1
    subset_checks = 0
    if n <= exhaust_limit:
        for s in range(1 << n):
            p_bfs = full & ~interval_of_set(s, ig)
            p_l2 = full & ~interval_of_set(s, il2)
            p_lem = playable_lemma1(s, red)
            assert p_bfs == p_l2 == p_lem, f"Lemma 1 mismatch for s={s}"
            subset_checks += 1
    else:
        assert rng is not None
        samples = [0, full, (1 << red["n_p"]) - 1]
        for x, y, a, b, c, d in red["gadgets"]:
            samples.append((1 << x) | (1 << y) | (1 << a))
            samples.append((1 << a) | (1 << b))
            samples.append((1 << b) | (1 << d))
            samples.append((1 << x) | (1 << a) | (1 << b) | (1 << d))
            samples.append((1 << a) | (1 << b) | (1 << c) | (1 << d))
            samples.append((1 << x) | (1 << y) | (1 << a) | (1 << b) | (1 << c) | (1 << d))
        for _ in range(rand_samples):
            k = rng.randint(0, min(n, 8))
            s = 0
            for v in rng.sample(range(n), k):
                s |= 1 << v
            samples.append(s)
        for s in samples:
            p_bfs = full & ~interval_of_set(s, ig)
            p_l2 = full & ~interval_of_set(s, il2)
            p_lem = playable_lemma1(s, red)
            assert p_bfs == p_l2 == p_lem, f"Lemma 1 mismatch on random/targeted s={s}"
            subset_checks += 1
    return pair_checks, subset_checks, ig, il2


def exact_cig_winner_bfs(red, ig):
    """Unpruned exact minimax on CIG_g(G) using raw BFS interval table."""
    full = red["full"]

    @lru_cache(maxsize=None)
    def win(s):
        p = full & ~interval_of_set(s, ig)
        while p:
            lsb = p & -p
            v = lsb.bit_length() - 1
            p ^= lsb
            if not win(s | (1 << v)):
                return True
        return False

    return win(0)


def exact_cig_winner_lemma1(red):
    full = red["full"]

    @lru_cache(maxsize=None)
    def win(s):
        p = playable_lemma1(s, red)
        while p:
            lsb = p & -p
            v = lsb.bit_length() - 1
            p ^= lsb
            if not win(s | (1 << v)):
                return True
        return False

    return win(0)


def lemma2_first_reply_and_check(s_mask, v, red, ig):
    """Check PROOF.md Lemma 2 exact P(S) formulas and all opponent continuations.

    Returns (case_name, branches_checked, max_plies_after_v).
    Assumes s_mask <= V_0 is an independent set of H_0' and v is a deviation.
    """
    n_p = red["n_p"]
    full = red["full"]
    s_prime = s_mask | (1 << v)

    def p_exact(st):
        pb = full & ~interval_of_set(st, ig)
        pl = playable_lemma1(st, red)
        assert pb == pl, "BFS vs Lemma 1 mismatch inside Lemma 2"
        return pb

    # Identify gadget e = {x, y}
    gadget = None
    case_kind = None
    if v < n_p:
        for g in red["gadgets"]:
            x, y, a, b, c, d = g
            if v == y and ((s_mask >> x) & 1):
                gadget = (x, y, a, b, c, d)
                case_kind = "Case 1"
                break
            if v == x and ((s_mask >> y) & 1):
                gadget = (y, x, a, b, c, d)
                case_kind = "Case 1"
                break
        assert gadget is not None, "v in V_0 was not adjacent to S"
    else:
        for g in red["gadgets"]:
            x, y, a, b, c, d = g
            if v in (a, b, c, d):
                in_x = (s_mask >> x) & 1
                in_y = (s_mask >> y) & 1
                assert not (in_x and in_y), "S was not an independent set"
                if in_x:
                    gadget = (x, y, a, b, c, d)
                    case_kind = "Case 2"
                elif in_y:
                    gadget = (y, x, a, b, c, d)
                    case_kind = "Case 2"
                else:
                    gadget = (x, y, a, b, c, d)
                    case_kind = "Case 3"
                break
        assert gadget is not None

    x, y, a, b, c, d = gadget
    branches = 0
    max_plies = 0

    def finish_case1_after_r1(r1):
        nonlocal branches, max_plies
        p1 = p_exact(r1)
        assert p1 == ((1 << b) | (1 << c)), f"Case 1 P(R1)={p1}"
        for yb, xc in ((b, c), (c, b)):
            r2 = r1 | (1 << yb)
            p2 = p_exact(r2)
            assert p2 == (1 << xc), f"Case 1 P(R2)={p2}"
            r3 = r2 | (1 << xc)
            assert p_exact(r3) == 0, "Case 1 P(R3) != 0"
            branches += 1
            if 3 > max_plies:
                max_plies = 3

    def finish_case2b_after_r1(r1, b_played, c_other):
        nonlocal branches, max_plies
        p1 = p_exact(r1)
        assert p1 == ((1 << a) | (1 << c_other)), f"Case 2b/2c/3a P(R1)={p1}"
        # Y plays c_other -> X plays a
        r2_c = r1 | (1 << c_other)
        assert p_exact(r2_c) == (1 << a)
        assert p_exact(r2_c | (1 << a)) == 0
        branches += 1
        # Y plays a -> X plays c_other
        r2_a = r1 | (1 << a)
        assert p_exact(r2_a) == (1 << c_other)
        assert p_exact(r2_a | (1 << c_other)) == 0
        branches += 1
        if 3 > max_plies:
            max_plies = 3

    if case_kind == "Case 1":
        p0 = p_exact(s_prime)
        assert (p0 >> a) & 1
        finish_case1_after_r1(s_prime | (1 << a))
        return "1", branches, max_plies

    if case_kind == "Case 2":
        if v == a:
            p0 = p_exact(s_prime)
            assert (p0 >> y) & 1
            finish_case1_after_r1(s_prime | (1 << y))
            return "2a", branches, max_plies
        if v == d:
            p0 = p_exact(s_prime)
            assert (p0 >> b) & 1
            finish_case2b_after_r1(s_prime | (1 << b), b, c)
            return "2b", branches, max_plies
        if v == b:
            p0 = p_exact(s_prime)
            assert (p0 >> d) & 1
            finish_case2b_after_r1(s_prime | (1 << d), b, c)
            return "2c(b)", branches, max_plies
        assert v == c
        p0 = p_exact(s_prime)
        assert (p0 >> d) & 1
        finish_case2b_after_r1(s_prime | (1 << d), c, b)
        return "2c(c)", branches, max_plies

    # Case 3
    if v in (b, c, d):
        p0 = p_exact(s_prime)
        if v == d:
            assert (p0 >> b) & 1
            finish_case2b_after_r1(s_prime | (1 << b), b, c)
            return "3a(d)", branches, max_plies
        if v == b:
            assert (p0 >> d) & 1
            finish_case2b_after_r1(s_prime | (1 << d), b, c)
            return "3a(b)", branches, max_plies
        assert v == c
        assert (p0 >> d) & 1
        finish_case2b_after_r1(s_prime | (1 << d), c, b)
        return "3a(c)", branches, max_plies

    assert v == a
    p0 = p_exact(s_prime)
    assert (p0 >> b) & 1
    r1 = s_prime | (1 << b)
    p1 = p_exact(r1)
    assert p1 == ((1 << x) | (1 << y) | (1 << c) | (1 << d)), f"Case 3b P(R1)={p1}"
    # Y plays d -> X plays c
    r2_d = r1 | (1 << d)
    assert p_exact(r2_d) == (1 << c)
    assert p_exact(r2_d | (1 << c)) == 0
    branches += 1
    # Y plays c -> X plays d
    r2_c = r1 | (1 << c)
    assert (p_exact(r2_c) >> d) & 1
    assert p_exact(r2_c | (1 << d)) == 0
    branches += 1
    # Y plays x -> X plays c
    r2_x = r1 | (1 << x)
    assert p_exact(r2_x) == ((1 << y) | (1 << c))
    assert p_exact(r2_x | (1 << c)) == 0
    branches += 1
    # Y plays y -> X plays c
    r2_y = r1 | (1 << y)
    assert p_exact(r2_y) == ((1 << x) | (1 << c))
    assert p_exact(r2_y | (1 << c)) == 0
    branches += 1
    max_plies = 3
    return "3b", branches, max_plies


def verify_all_lemma2_and_strategy(red, ig):
    """Exhaustively test Sigma_X against EVERY adversarial move of Y on every reachable IS."""
    n_p = red["n_p"]
    edges_p = red["edges_p"]
    nk_adj = adj_masks(n_p, edges_p)
    nk_full = (1 << n_p) - 1
    nk_solve = node_kayles_strategy(n_p, edges_p)
    alice_wins_nk = nk_solve(0) is not None
    full = red["full"]
    n = red["n"]

    case_counts = {}
    total_branches = 0
    max_plies_seen = 0

    # Walk all reachable game states where S <= V_0 is an independent set of H_0'
    # and X follows sigma_X while Y can play ANY legal NK move or ANY deviation in V(H) \ S.
    visited = set()

    def walk(s_mask, is_x_turn):
        nonlocal total_branches, max_plies_seen
        key = (s_mask, is_x_turn)
        if key in visited:
            return
        visited.add(key)
        blocked = s_mask
        tmp = s_mask
        while tmp:
            lsb = tmp & -tmp
            u = lsb.bit_length() - 1
            tmp ^= lsb
            blocked |= nk_adj[u]
        if is_x_turn:
            # X plays sigma_X(S)
            u = nk_solve(blocked)
            assert u is not None, "X ran out of NK moves on winning path!"
            assert (s_mask >> u) & 1 == 0
            assert (nk_adj[u] & s_mask) == 0
            p = full & ~interval_of_set(s_mask, ig)
            assert p == (full & ~s_mask)
            assert (p >> u) & 1
            walk(s_mask | (1 << u), False)
        else:
            # Y can play ANY v in V(H) \ S
            p = full & ~interval_of_set(s_mask, ig)
            assert p == (full & ~s_mask)
            legal_nk = nk_full & ~blocked
            rem = p
            while rem:
                lsb = rem & -rem
                v = lsb.bit_length() - 1
                rem ^= lsb
                if v < n_p and ((legal_nk >> v) & 1):
                    walk(s_mask | (1 << v), True)
                else:
                    cname, br, mp = lemma2_first_reply_and_check(s_mask, v, red, ig)
                    case_counts[cname] = case_counts.get(cname, 0) + 1
                    total_branches += br
                    if mp > max_plies_seen:
                        max_plies_seen = mp

    if alice_wins_nk:
        walk(0, True)
    else:
        walk(0, False)

    return alice_wins_nk, case_counts, total_branches, max_plies_seen


def check_padding_mirror_exhaustive(n0, edges0):
    """Explicitly check Claim 1 winner equality AND mirror strategy."""
    w0 = node_kayles_winner(n0, edges0)
    np_, ep, padded = pad_2k2(n0, edges0)
    wp = node_kayles_winner(np_, ep)
    assert w0 == wp, f"Claim 1 FAILED on n0={n0}, edges0={edges0}: {w0} != {wp}"
    if padded:
        # Also verify explicit mirror strategy against all opponent moves
        adj0 = adj_masks(n0, edges0)
        adjp = adj_masks(np_, ep)
        nk_solve = node_kayles_strategy(n0, edges0)
        e1_mask = (1 << n0) | (1 << (n0 + 1))
        e2_mask = (1 << (n0 + 2)) | (1 << (n0 + 3))
        full0 = (1 << n0) - 1
        fullp = (1 << np_) - 1

        def mirror_walk(blocked, is_x_turn):
            if is_x_turn:
                b0 = blocked & full0
                u = nk_solve(b0)
                assert u is not None
                mirror_walk(blocked | (1 << u) | adj0[u], False)
            else:
                avail = fullp & ~blocked
                while avail:
                    lsb = avail & -avail
                    v = lsb.bit_length() - 1
                    avail ^= lsb
                    nb = blocked | (1 << v) | adjp[v]
                    if v < n0:
                        mirror_walk(nb, True)
                    elif v in (n0, n0 + 1):
                        # Mirror in e2
                        assert (nb & e2_mask) == 0, "e2 not available for mirror!"
                        mirror_walk(nb | e2_mask, False)
                    else:
                        assert (nb & e1_mask) == 0, "e1 not available for mirror!"
                        mirror_walk(nb | e1_mask, False)

        mirror_walk(0, w0)
    return padded, w0


def main():
    bad_f, bad_c, bad_d, bad_calls = check_ast_purity(__file__)
    assert (bad_f, bad_c, bad_d, bad_calls) == (0, 0, 0, []), "Self AST check failed"

    rng = random.Random(20261214)

    # 1. All non-isomorphic graphs for n0 = 0..4
    small_graphs = []
    for n0 in range(5):
        gs = all_non_iso_graphs(n0)
        print(f"n0={n0}: {len(gs)} non-isomorphic graphs")
        small_graphs.extend(gs)

    # Confirm Claim 1 on ALL n0 = 0..4
    padded_count = 0
    for n0, edges0 in small_graphs:
        padded, _ = check_padding_mirror_exhaustive(n0, edges0)
        if padded:
            padded_count += 1
    print(f"Claim 1 OK on all {len(small_graphs)} graphs for n0=0..4 ({padded_count} padded)")

    # 2. All non-isomorphic graphs for n0 = 5
    gs5 = all_non_iso_graphs(5)
    assert len(gs5) == 34, f"Expected 34 non-iso graphs on 5 vertices, got {len(gs5)}"
    for n0, edges0 in gs5:
        check_padding_mirror_exhaustive(n0, edges0)
    print(f"Claim 1 OK on all {len(gs5)} non-isomorphic graphs for n0=5")

    # 3. Exhaustive Lemma 1 (all 2^|V| subsets where |V| <= 15) and full raw-BFS minimax
    tot_pairs = 0
    tot_subsets = 0
    tot_raw_minimax = 0
    tot_strat_branches = 0
    all_case_counts = {}
    global_max_plies = 0

    for n0, edges0 in small_graphs:
        red = build_reduction(n0, edges0)
        check_star_and_degrees(red)
        pc, sc, ig, il2 = check_lemma1_on_graph(red, exhaust_limit=15, rng=rng, rand_samples=300)
        tot_pairs += pc
        tot_subsets += sc
        nk_win, cc, br, mp = verify_all_lemma2_and_strategy(red, ig)
        tot_strat_branches += br
        if mp > global_max_plies:
            global_max_plies = mp
        for k, v in cc.items():
            all_case_counts[k] = all_case_counts.get(k, 0) + v
        # Full unpruned minimax on raw BFS I_g(G) for tractable sizes
        if red["n"] <= 16:
            w_bfs = exact_cig_winner_bfs(red, ig)
            w_l2 = exact_cig_winner_bfs(red, il2)
            w_lem = exact_cig_winner_lemma1(red)
            assert w_bfs == w_l2 == w_lem == nk_win, (
                f"MINIMAX MISMATCH on n0={n0}, edges={edges0}: bfs={w_bfs} l2={w_l2} lem={w_lem} nk={nk_win}"
            )
            tot_raw_minimax += 1
        elif red["n"] <= 20:
            # Lemma-1 minimax check (Lemma 1 verified on all subsets/samples)
            w_lem = exact_cig_winner_lemma1(red)
            assert w_lem == nk_win, f"Lemma-1 minimax mismatch on n0={n0}, edges={edges0}"
            tot_raw_minimax += 1

    print(
        f"n0=0..4 OK: pairs={tot_pairs}, subsets={tot_subsets}, "
        f"full_minimax={tot_raw_minimax}, strat_branches={tot_strat_branches}, "
        f"max_plies_after_v={global_max_plies}"
    )

    # 4. ALL 34 non-isomorphic graphs on n0 = 5 (Sigma_X exhaustive adversarial check + Lemma 1 samples)
    for n0, edges0 in gs5:
        red = build_reduction(n0, edges0)
        check_star_and_degrees(red)
        pc, sc, ig, il2 = check_lemma1_on_graph(red, exhaust_limit=15, rng=rng, rand_samples=150)
        tot_pairs += pc
        tot_subsets += sc
        nk_win, cc, br, mp = verify_all_lemma2_and_strategy(red, ig)
        tot_strat_branches += br
        if mp > global_max_plies:
            global_max_plies = mp
        for k, v in cc.items():
            all_case_counts[k] = all_case_counts.get(k, 0) + v
    print(f"All 34 n0=5 graphs OK (cumulative branches={tot_strat_branches}, max_plies={global_max_plies})")

    # 5. Adversarial larger graphs (n0 = 6..8): cliques, stars, paths, cycles,
    #    disconnected w/ isolated vertices, complete bipartite, wheel, diamond+isolated, etc.
    adv_graphs = [
        ("K6", 6, [(i, j) for i in range(6) for j in range(i + 1, 6)]),
        ("K6-e", 6, [(i, j) for i in range(6) for j in range(i + 1, 6) if (i, j) != (0, 1)]),
        ("K3,3", 6, [(i, j) for i in range(3) for j in range(3, 6)]),
        ("C6", 6, [(i, (i + 1) % 6) for i in range(6)]),
        ("P6", 6, [(i, i + 1) for i in range(5)]),
        ("K1,5", 6, [(0, i) for i in range(1, 6)]),
        ("2K3", 6, [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5)]),
        ("K3+3K1", 6, [(0, 1), (1, 2), (0, 2)]),
        ("K2+4K1", 6, [(0, 1)]),
        ("6K1", 6, []),
        ("W6", 6, [(0, i) for i in range(1, 6)] + [(i, 1 + (i % 5)) for i in range(1, 6)]),
        ("Prism6", 6, [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5), (0, 3), (1, 4), (2, 5)]),
        ("C7", 7, [(i, (i + 1) % 7) for i in range(7)]),
        ("P7", 7, [(i, i + 1) for i in range(6)]),
        ("K3+P4", 7, [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (5, 6)]),
        ("K3,4", 7, [(i, j) for i in range(3) for j in range(3, 7)]),
        ("K4+K2+K1", 7, [(i, j) for i in range(4) for j in range(i + 1, 4)] + [(4, 5)]),
        ("Petersen_minus2", 8, [(i, (i + 1) % 5) for i in range(5)] + [(5, 7), (7, 6), (6, 5), (0, 5), (1, 6), (2, 7)]),
        ("K4,4", 8, [(i, j) for i in range(4) for j in range(4, 8)]),
        ("C8", 8, [(i, (i + 1) % 8) for i in range(8)]),
        ("K2,2,2", 6, [(i, j) for i in range(6) for j in range(i + 1, 6) if i // 2 != j // 2]),
        ("K7_max_deg", 7, [(i, j) for i in range(7) for j in range(i + 1, 7)]),
    ]
    for name, n0, edges0 in adv_graphs:
        n0, edges0 = make_graph(n0, edges0)
        red = build_reduction(n0, edges0)
        check_star_and_degrees(red)
        pc, sc, ig, il2 = check_lemma1_on_graph(red, exhaust_limit=15, rng=rng, rand_samples=80)
        tot_pairs += pc
        tot_subsets += sc
        nk_win, cc, br, mp = verify_all_lemma2_and_strategy(red, ig)
        tot_strat_branches += br
        if mp > global_max_plies:
            global_max_plies = mp
        for k, v in cc.items():
            all_case_counts[k] = all_case_counts.get(k, 0) + v
        print(f"Adversarial {name} (n0={n0}, m0={len(edges0)}, N={red['n']}): nk_win={nk_win}, branches={br}, max_plies={mp}")

    # 6. Specifically test targeted Case 2 (S_0 has neighbors of y) and Case 3 (S_0 has common neighbor & separate neighbors of x, y)
    targeted_cases = [
        ("P3_S0_nbr_y", 3, [(0, 1), (1, 2)], (1 << 0) | (1 << 2)),
        ("P4_S0_nbr_xy", 4, [(0, 1), (1, 2), (2, 3)], (1 << 0) | (1 << 3)),
        ("K3_S0_common_nbr", 3, [(0, 1), (1, 2), (0, 2)], (1 << 0)),
        ("C5_S0_deg2", 5, [(i, (i + 1) % 5) for i in range(5)], (1 << 0) | (1 << 2)),
    ]
    targeted_hits = 0
    for name, n0, edges0, s_mask in targeted_cases:
        red = build_reduction(n0, edges0)
        check_star_and_degrees(red)
        _, _, ig, _ = check_lemma1_on_graph(red, exhaust_limit=15, rng=rng, rand_samples=40)
        # Check every deviation v not a legal NK move
        adj0 = adj_masks(n0, edges0)
        blocked = s_mask
        for u in range(n0):
            if (s_mask >> u) & 1:
                blocked |= adj0[u]
        for v in range(red["n"]):
            if (s_mask >> v) & 1:
                continue
            if v < n0 and not ((blocked >> v) & 1):
                continue
            cname, br, mp = lemma2_first_reply_and_check(s_mask, v, red, ig)
            targeted_hits += br
            assert mp <= 3
    print(f"Targeted S_0-neighbor checks OK: {targeted_hits} endgame branches")

    # 7. Test edge case: I_g(S) when |S| = 0, |S| = 1, and S = V_0 (all vertices of V_0 selected!)
    # Check: if S = V_0 and |E_0| >= 2, what is P(V_0)? Still all Z_e!
    red_k4 = build_reduction(4, [(i, j) for i in range(4) for j in range(i + 1, 4)])
    _, _, ig_k4, _ = check_lemma1_on_graph(red_k4, exhaust_limit=15, rng=rng, rand_samples=100)
    v0_all = (1 << 4) - 1
    assert (red_k4["full"] & ~interval_of_set(v0_all, ig_k4)) == (red_k4["full"] & ~v0_all)

    # 8. Test explicit counterexample attempt: what if |E_0| = 1 and we SKIP Step 1 padding?
    # (Just to verify Claim 1/Step 1 hypothesis |E_0| >= 2 really matters for diam=2!)
    n_p1, e_p1 = 2, [(0, 1)]
    h_adj1 = [0] * 6
    a, b, c, d = 2, 3, 4, 5
    for u, v in [(a, b), (a, c), (b, c), (b, d), (c, d), (0, a), (1, a)]:
        h_adj1[u] |= 1 << v
        h_adj1[v] |= 1 << u
    full1 = (1 << 6) - 1
    g_adj1 = [full1 ^ h_adj1[u] ^ (1 << u) for u in range(6)]
    diam1, _, _, _ = precompute_pair_intervals(6, g_adj1)
    print(f"Sanity check without Step 1 padding (K2, |E0|=1): diam(G)={diam1} (confirms |E0|>=2 is necessary!)")
    assert diam1 == 3, "Without padding, expected diam(G) == 3!"

    print("Case hit distribution:", sorted(all_case_counts.items()))
    print(f"Totals: pairs={tot_pairs}, subsets={tot_subsets}, raw_minimax={tot_raw_minimax}, strat_branches={tot_strat_branches}, max_plies_after_v={global_max_plies}")
    print("PASS")


if __name__ == "__main__":
    main()
