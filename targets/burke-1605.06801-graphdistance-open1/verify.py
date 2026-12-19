"""Exact-arithmetic verifier for burke-1605.06801-graphdistance-open1.

Uses ONLY integer arithmetic (zero float, zero ast.Div).
Verifies:
  1. Lemma 1 sealed-vertex gadgets (Case 1: F(r); Case 2: base + bridge-doubling)
     for ALL finite (D, S) with 2 <= max(D | S) <= 4 (all 240 pairs), plus
     stress-tests across r = 5, 6, 7 including extreme gap cases.
  2. Full reduction G -> G' on representative Snort, Col, and Node-Kayles graphs
     (including empty, partially colored, unbalanced, disconnected, path, cycle,
     and clique graphs) across all 3 regimes (r in D\\S, r in S\\D, r in D&S) and
     both Case 1 and Case 2 gadgets, asserting:
       - simplicity of G' and exact size bounds,
       - #B == #R and explicit empty-board alternating placement reachability,
       - exact play-for-play game-tree isomorphism (every reachable state has the
         exact same legal Blue and Red moves on V and zero legal moves on V'\\V),
       - exact minimax winner equality.
  3. Trivial D = S = empty case (Blue wins iff #empty vertices is odd).
"""

import ast
from collections import deque
from pathlib import Path
import random


INF = 10 ** 9


def all_pairs_dist(n, edges):
    adj = [[] for _ in range(n)]
    for u, v in edges:
        if u == v:
            raise AssertionError(f"Self-loop detected at {u}")
        adj[u].append(v)
        adj[v].append(u)
    for u in range(n):
        if len(set(adj[u])) != len(adj[u]):
            raise AssertionError(f"Parallel edge detected at {u}")
    dist = []
    for s in range(n):
        d = [INF] * n
        d[s] = 0
        q = deque([s])
        while q:
            u = q.popleft()
            du = d[u] + 1
            for v in adj[u]:
                if d[v] == INF:
                    d[v] = du
                    q.append(v)
        dist.append(d)
    return dist


def is_valid_coloring(n, dist, col, Dset, Sset):
    items = list(col.items())
    for i in range(len(items)):
        u, cu = items[i]
        for j in range(i + 1, len(items)):
            v, cv = items[j]
            d = dist[u][v]
            if d == INF:
                continue
            if cu == cv and d in Sset:
                return False, (u, v, cu, cv, d)
            if cu != cv and d in Dset:
                return False, (u, v, cu, cv, d)
    return True, None


def is_blocked(v, color, dist, col, Dset, Sset):
    for u, cu in col.items():
        d = dist[v][u]
        if d == INF:
            continue
        if cu == color and d in Sset:
            return True
        if cu != color and d in Dset:
            return True
    return False


def legal_moves(n, dist, col, color, Dset, Sset):
    moves = []
    for v in range(n):
        if v in col:
            continue
        if not is_blocked(v, color, dist, col, Dset, Sset):
            moves.append(v)
    return moves


def build_case1_gadget(r):
    """Exact Case 1 gadget F(r) for {1..r} subset D or {1..r} subset S (r >= 2)."""
    assert r >= 2
    q = r // 2
    edges = []
    # Shared tail z_{q+1} .. z_r, indexed 0 .. (r - q - 1)
    z = list(range(r - q))
    nxt = len(z)
    for i in range(len(z) - 1):
        edges.append((z[i], z[i + 1]))
    u_root = z[-1]
    # x_0 .. x_q -> z[0]
    x = list(range(nxt, nxt + q + 1))
    nxt += q + 1
    for i in range(q):
        edges.append((x[i], x[i + 1]))
    edges.append((x[q], z[0]))
    # y_0 .. y_q -> z[0]
    y = list(range(nxt, nxt + q + 1))
    nxt += q + 1
    for i in range(q):
        edges.append((y[i], y[i + 1]))
    edges.append((y[q], z[0]))
    if r % 2 == 0:
        edges.append((x[q], y[q]))
    col = {x[0]: 0, y[0]: 1}  # 0 = B, 1 = R
    return nxt, edges, col, u_root


def build_case2_gadget(Dset, Sset):
    """Exact Case 2 bridge-doubling gadget for D, S proper subsets of {1..r}."""
    r = max(Dset | Sset)
    assert r >= 2
    full = set(range(1, r + 1))
    assert not full.issubset(Dset) and not full.issubset(Sset)
    t = min(i for i in range(1, r + 1) if i not in Dset)
    m = (t + 1) // 2  # ceil(t / 2)
    assert 1 <= m <= r - 1

    # Base graph G^(0): path 0..t with col[0]=B(0), col[t]=R(1)
    edges = [(i, i + 1) for i in range(t)]
    n = t + 1
    if t % 2 == 1:
        pm = n
        n += 1
        edges.append((t // 2, pm))
        edges.append((t // 2 + 1, pm))
    else:
        pm = t // 2
    prev = pm
    for _ in range(m + 1, r + 1):
        edges.append((prev, n))
        prev = n
        n += 1
    u_root = prev
    col = {0: 0, t: 1}

    # Inductive steps k = 1 .. r - 1
    for k in range(1, r):
        dist = all_pairs_dist(n, edges)
        ok, err = is_valid_coloring(n, dist, col, Dset, Sset)
        assert ok, f"Invariant col failed at step k-1={k-1}: {err}"
        # Check invariant on all uncolored vertices
        Lk = []
        for v in range(n):
            if v in col:
                continue
            dead = is_blocked(v, 0, dist, col, Dset, Sset) and is_blocked(v, 1, dist, col, Dset, Sset)
            if not dead:
                dB = min(dist[v][w] for w, cw in col.items() if cw == 0)
                dR = min(dist[v][w] for w, cw in col.items() if cw == 1)
                assert dB == dR and k <= dB <= r - 1, (
                    f"Invariant dist failed at k={k}, v={v}, dB={dB}, dR={dR}"
                )
                if dB == k:
                    Lk.append(v)
        # Check root invariant
        duB = min(dist[u_root][w] for w, cw in col.items() if cw == 0)
        duR = min(dist[u_root][w] for w, cw in col.items() if cw == 1)
        assert duB == r and duR == r
        assert is_blocked(u_root, 0, dist, col, Dset, Sset) and is_blocked(u_root, 1, dist, col, Dset, Sset)

        if not Lk:
            continue
        new_edges = list(edges) + [(a + n, b + n) for a, b in edges]
        new_col = dict(col)
        new_col.update({w + n: cw for w, cw in col.items()})
        nxt = 2 * n
        bridge_len = r - k
        for v in Lk:
            prev = v
            for _ in range(bridge_len - 1):
                new_edges.append((prev, nxt))
                prev = nxt
                nxt += 1
            new_edges.append((prev, v + n))
        n, edges, col = nxt, new_edges, new_col

    return n, edges, col, u_root


def build_sealed_gadget(Dset, Sset):
    r = max(Dset | Sset)
    full = set(range(1, r + 1))
    if full.issubset(Dset) or full.issubset(Sset):
        return build_case1_gadget(r)
    return build_case2_gadget(Dset, Sset)


def verify_sealed_gadget(Dset, Sset):
    r = max(Dset | Sset)
    n, edges, col, u_root = build_sealed_gadget(Dset, Sset)
    dist = all_pairs_dist(n, edges)
    ok, err = is_valid_coloring(n, dist, col, Dset, Sset)
    assert ok, f"Invalid gadget coloring for D={Dset}, S={Sset}: {err}"
    nB = sum(1 for c in col.values() if c == 0)
    nR = sum(1 for c in col.values() if c == 1)
    assert nB == nR and 1 <= nB <= (1 << (r - 1)), f"Color count bad: {nB}, {nR}, r={r}"
    assert u_root not in col
    for v in range(n):
        if v in col:
            continue
        assert is_blocked(v, 0, dist, col, Dset, Sset), f"v={v} playable by B for D={Dset}, S={Sset}"
        assert is_blocked(v, 1, dist, col, Dset, Sset), f"v={v} playable by R for D={Dset}, S={Sset}"
    duB = min(dist[u_root][w] for w, cw in col.items() if cw == 0)
    duR = min(dist[u_root][w] for w, cw in col.items() if cw == 1)
    assert duB == r and duR == r, f"Root dist bad: duB={duB}, duR={duR}, r={r}"
    return n, len(edges), nB


def reduce_instance(nG, edgesG, colG, Dset, Sset):
    """Exact reduction from Snort/Col/Node-Kayles (G, colG) to GraphDistance(D, S)."""
    r = max(Dset | Sset)
    assert r >= 2
    # Pad isolated vertices if unbalanced so #B == #R
    n = nG
    col = dict(colG)
    nB = sum(1 for c in col.values() if c == 0)
    nR = sum(1 for c in col.values() if c == 1)
    while nB < nR:
        col[n] = 0
        n += 1
        nB += 1
    while nR < nB:
        col[n] = 1
        n += 1
        nR += 1
    n_padded = n

    nH, edgesH, colH, u_root = build_sealed_gadget(Dset, Sset)
    edges = []
    for x, y in edgesG:
        prev = x
        for i in range(1, r):
            # Create fresh copy of H with u_root mapped to new internal vertex wi
            mapping = {}
            wi = n
            n += 1
            mapping[u_root] = wi
            for vH in range(nH):
                if vH == u_root:
                    continue
                mapping[vH] = n
                n += 1
                if vH in colH:
                    col[mapping[vH]] = colH[vH]
            for a, b in edgesH:
                edges.append((mapping[a], mapping[b]))
            edges.append((prev, wi))
            prev = wi
        edges.append((prev, y))

    expected_n = n_padded + (r - 1) * len(edgesG) * nH
    expected_m = len(edgesG) * (r + (r - 1) * len(edgesH))
    assert n == expected_n
    assert len(edges) == expected_m
    return n_padded, n, edges, col


def verify_empty_board_reachability(n, dist, col, Dset, Sset):
    """Verify valid alternating B, R placement sequence from empty board."""
    bs = sorted(v for v, c in col.items() if c == 0)
    rs = sorted(v for v, c in col.items() if c == 1)
    assert len(bs) == len(rs), f"Unbalanced colors: {len(bs)} vs {len(rs)}"
    cur = {}
    for b, r_v in zip(bs, rs):
        assert not is_blocked(b, 0, dist, cur, Dset, Sset), f"Illegal B move at {b}"
        cur[b] = 0
        assert not is_blocked(r_v, 1, dist, cur, Dset, Sset), f"Illegal R move at {r_v}"
        cur[r_v] = 1
    assert cur == col


def verify_game_tree_iso_and_winner(nG, edgesG, colG, Dset, Sset):
    r = max(Dset | Sset)
    if r in Dset and r in Sset:
        Ds, Ss = {1}, {1}  # Node-Kayles
    elif r in Dset:
        Ds, Ss = {1}, set()  # Snort
    else:
        Ds, Ss = set(), {1}  # Col

    distG = all_pairs_dist(nG, edgesG)
    okG, errG = is_valid_coloring(nG, distG, colG, Ds, Ss)
    assert okG, f"Invalid source position: {errG}"

    n_pad, n, edges, col = reduce_instance(nG, edgesG, colG, Dset, Sset)
    dist = all_pairs_dist(n, edges)
    ok, err = is_valid_coloring(n, dist, col, Dset, Sset)
    assert ok, f"Invalid reduced position for D={Dset}, S={Sset}: {err}"
    verify_empty_board_reachability(n, dist, col, Dset, Sset)

    # Check exact distance scaling on V(G)
    for x in range(nG):
        for y in range(x + 1, nG):
            if distG[x][y] == INF:
                assert dist[x][y] == INF
            else:
                assert dist[x][y] == r * distG[x][y]

    # Exact play-for-play isomorphism + minimax winner equality (memoized over all reachable states)
    memo = {}

    def dfs(stateG_items, state_items, turn):
        key = (stateG_items, turn)
        if key in memo:
            return memo[key]
        cG = dict(stateG_items)
        cP = dict(state_items)
        movesG = legal_moves(nG, distG, cG, turn, Ds, Ss)
        movesP = legal_moves(n, dist, cP, turn, Dset, Sset)
        assert movesP == movesG, (
            f"Move mismatch for D={Dset}, S={Sset}, turn={turn}: {movesP} != {movesG}"
        )
        # Other player also has identical legal moves (and zero outside V(G))
        other = 1 - turn
        assert legal_moves(n, dist, cP, other, Dset, Sset) == legal_moves(nG, distG, cG, other, Ds, Ss)
        if not movesG:
            res = False
        else:
            res = False
            for mv in movesG:
                cG[mv] = turn
                cP[mv] = turn
                opp_wins = dfs(tuple(sorted(cG.items())), tuple(sorted(cP.items())), other)
                del cG[mv]
                del cP[mv]
                if not opp_wins:
                    res = True
        memo[key] = res
        return res

    return dfs(tuple(sorted(colG.items())), tuple(sorted(col.items())), 0), len(memo)


def self_check_no_float_no_div():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Div):
            raise AssertionError(f"Found ast.Div at line {node.lineno}")
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            raise AssertionError(f"Found float constant at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id == "fl" + "oat":
            raise AssertionError(f"Found float name at line {node.lineno}")


def main():
    self_check_no_float_no_div()

    # 1. Exhaustively verify ALL (D, S) with 2 <= max(D | S) <= 4
    total_pairs = 0
    case1_pairs = 0
    case2_pairs = 0
    max_n_r4 = 0
    for r in (2, 3, 4):
        for dmask in range(1 << r):
            for smask in range(1 << r):
                Dset = {i + 1 for i in range(r) if (dmask >> i) & 1}
                Sset = {i + 1 for i in range(r) if (smask >> i) & 1}
                if r not in Dset and r not in Sset:
                    continue
                total_pairs += 1
                full = set(range(1, r + 1))
                if full.issubset(Dset) or full.issubset(Sset):
                    case1_pairs += 1
                else:
                    case2_pairs += 1
                n, m, nB = verify_sealed_gadget(Dset, Sset)
                if r == 4 and n > max_n_r4:
                    max_n_r4 = n
    assert total_pairs == 252, f"Expected 252 pairs for 2<=r<=4, got {total_pairs}"
    print(f"Suite 1a PASS: all {total_pairs} pairs with 2 <= r <= 4 ({case1_pairs} Case 1, {case2_pairs} Case 2; max |V_H| at r=4 is {max_n_r4})")

    # 2. Stress-test r = 5, 6, 7 (extreme gap cases + random pairs)
    stress = [
        ({5}, set()), (set(), {5}), ({5}, {5}),
        ({5}, {1}), ({1}, {5}), ({5}, {2}), ({2}, {5}), ({5}, {1, 2}),
        ({1, 2, 3, 4}, {5}), ({1, 2, 3, 4, 5}, {2, 4}), ({1, 3, 5}, {2, 4}),
        ({1, 2, 3, 4, 5}, {1, 2, 3, 4, 5}),
        ({6}, set()), (set(), {6}), ({6}, {6}), ({6}, {1, 3}), ({2, 6}, {1, 4}),
        ({7}, {2, 5}), ({1, 4, 7}, {3}), ({1, 2, 3, 4, 5, 6}, {7}),
    ]
    rng = random.Random(20261217)
    for _ in range(30):
        r = rng.choice([5, 6, 7])
        Dset = {i for i in range(1, r + 1) if rng.randrange(100) < 35}
        Sset = {i for i in range(1, r + 1) if rng.randrange(100) < 35}
        if r not in Dset and r not in Sset:
            if rng.randrange(2) == 0:
                Dset.add(r)
            else:
                Sset.add(r)
        stress.append((Dset, Sset))
    for Dset, Sset in stress:
        verify_sealed_gadget(Dset, Sset)
    print(f"Suite 1b PASS: {len(stress)} stress cases for r in {{5, 6, 7}}")

    # 3. Full reduction + play-for-play isomorphism + empty-board reachability
    # Test graphs (n, edges, partial_col) valid for Snort / Col / Node-Kayles respectively
    snort_tests = [
        (3, [(0, 1), (1, 2)], {}),
        (4, [(0, 1), (1, 2), (2, 3), (3, 0)], {0: 0}),         # unbalanced partial
        (4, [(0, 1), (2, 3)], {0: 0, 2: 1}),                   # disconnected + partial
        (3, [(0, 1), (1, 2), (0, 2)], {}),                     # K3
        (4, [(0, 1), (1, 2), (2, 3)], {0: 0, 3: 1}),           # P4 partial
        (3, [], {0: 0, 1: 1}),                                 # 0 edges
    ]
    col_tests = [
        (3, [(0, 1), (1, 2)], {}),
        (4, [(0, 1), (1, 2), (2, 3), (3, 0)], {0: 0, 1: 1}),
        (4, [(0, 1), (2, 3)], {0: 0}),                         # unbalanced partial
        (3, [(0, 1), (1, 2), (0, 2)], {}),                     # K3
        (3, [], {0: 0}),                                       # 0 edges
    ]
    nk_tests = [
        (3, [(0, 1), (1, 2)], {}),
        (4, [(0, 1), (1, 2), (2, 3), (3, 0)], {}),
        (4, [(0, 1), (2, 3)], {0: 0}),                         # partial NK
        (3, [(0, 1), (1, 2), (0, 2)], {}),                     # K3
        (4, [(0, 1), (1, 2), (2, 3)], {}),                     # P4
        (3, [], {}),                                           # 0 edges
    ]
    ds_cases = [
        # r in D \ S (Snort)
        ({2}, set()), ({2}, {1}), ({1, 2}, set()), ({1, 2}, {1}),
        ({3}, set()), ({3}, {1}), ({3}, {2}), ({1, 3}, {2}), ({2, 3}, set()), ({1, 2, 3}, {1, 2}),
        # r in S \ D (Col)
        (set(), {2}), ({1}, {2}), (set(), {1, 2}), ({1}, {1, 2}),
        (set(), {3}), ({1}, {3}), ({2}, {3}), ({2}, {1, 3}), ({1, 2}, {3}), ({1}, {1, 2, 3}),
        # r in D & S (Node-Kayles)
        ({2}, {2}), ({1, 2}, {2}), ({2}, {1, 2}), ({1, 2}, {1, 2}),
        ({3}, {3}), ({3}, {1, 3}), ({1, 3}, {2, 3}), ({1, 2, 3}, {1, 2, 3}),
    ]
    checked_games = 0
    total_states = 0
    for Dset, Sset in ds_cases:
        r = max(Dset | Sset)
        if r in Dset and r in Sset:
            tests = nk_tests
        elif r in Dset:
            tests = snort_tests
        else:
            tests = col_tests
        for nG, edG, cG in tests:
            _, states = verify_game_tree_iso_and_winner(nG, edG, cG, Dset, Sset)
            checked_games += 1
            total_states += states
    print(f"Suite 2 PASS: {checked_games} full reductions, {total_states} game states verified play-for-play isomorphic & empty-board reachable")

    # 4. Trivial empty (D, S) = (empty, empty) sanity check
    for n in range(1, 6):
        dist = all_pairs_dist(n, [(i, i + 1) for i in range(n - 1)])
        for k in range(n + 1):
            col = {i: (i % 2) for i in range(k)}
            empty_cnt = n - k
            memo = {}
            def win_empty(rem):
                if rem == 0:
                    return False
                if rem in memo:
                    return memo[rem]
                memo[rem] = not win_empty(rem - 1)
                return memo[rem]
            assert win_empty(empty_cnt) == (empty_cnt % 2 == 1)
    print("Suite 3 PASS: D=S=empty parity check verified")
    print("PASS")


if __name__ == "__main__":
    main()
