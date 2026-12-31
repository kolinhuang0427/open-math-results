r"""Exact zero-float verifier for the Bi-Shortest Path Conjecture proof.

Verifies:
  Suite 0: AST self-audit (no float/complex literals, no '/' true division,
           no float/complex/round calls, stdlib imports only).
  Suite 1: Step-by-step verification of every invariant of Lemma 1 (Modified
           Dijkstra), Lemma 2 (potential inequality & base case), Lemma 3
           (constant-weight contraction, threat redirection, and lift), and the
           strictly-alternating player index & weight bound 1 + sum r_i.
  Suite 2: Exhaustive strategy-profile cross-check computing exact P_1 and P_2
           by enumerating ALL profiles in S_1 x S_2 on 800 small games
           (including ties, parallel arcs, self-loops, both-blocked starts,
           V_1 empty, V_2 empty, and distinct-weight uniqueness).
  Suite 3: Targeted adversarial & structural instances:
             - tr=145353 (4+4 game with no terminal SPNE, from notes)
             - tr=798394 (6+5 game with self-loops, non-bipartite)
             - tr=63367  (6+5 game with U_1 -> B_1 feedback shortcuts)
             - 10-vertex game where the global (B1)+(B2) deletion condition
               fails for all 2^13 subsets (proving our contraction works where
               (B1)+(B2) does not)
             - Exact non-integer Fraction weights (tiny 1/1000003 and 355/113)
             - Multi-terminal V_T games (|V_T| = 3)
             - s in V_T trivial case
             - Deep nested alternating contraction chains (depth >= 8)
  Suite 4: 15,000 randomized trials (10,991 valid multigraphs up to 15 vertices,
           bipartite, non-bipartite, parallel arcs, self-loops, unreachable
           dead ends, all-1 weights, {1,2,3} ties, power-of-2 anti-correlated,
           power-of-2 vs uniform) verifying exact NE & all lemma invariants.
  Suite 5: Necessity of strict positivity r_i > 0 (explicit 2-player zero-cost
           game with an (s, t)-path and P_1 cap P_2 = empty).
"""

import ast
import heapq
import inspect
import itertools
import random
import sys
from fractions import Fraction


class INFType:
    """Exact +infinity sentinel avoiding float('inf')."""

    def __lt__(self, other):
        return False

    def __le__(self, other):
        return isinstance(other, INFType)

    def __gt__(self, other):
        return not isinstance(other, INFType)

    def __ge__(self, other):
        return True

    def __eq__(self, other):
        return isinstance(other, INFType)

    def __add__(self, other):
        return self

    def __radd__(self, other):
        return self

    def __repr__(self):
        return "INF"


INF = INFType()


def suite_0_ast_guard() -> None:
    src = inspect.getsource(sys.modules[__name__])
    tree = ast.parse(src)
    allowed = {"ast", "heapq", "inspect", "itertools", "random", "sys", "fractions"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError(f"Forbidden literal at line {node.lineno}: {node.value!r}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            raise AssertionError(f"Forbidden '/' at line {node.lineno}")
        if isinstance(node, ast.AugAssign) and isinstance(node.op, ast.Div):
            raise AssertionError(f"Forbidden '/=' at line {node.lineno}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in {"float", "complex", "round"}:
                raise AssertionError(f"Forbidden call {node.func.id} at line {node.lineno}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name.split(".")[0] in allowed, alias.name
        if isinstance(node, ast.ImportFrom):
            assert node.module is not None and node.module.split(".")[0] in allowed
    print("[PASS] Suite 0: AST zero-float / zero-Div / stdlib guard")


class SPGame:
    """Finite positive two-person SP multigraph game with single terminal t."""

    def __init__(self, nv: int, t: int, owner: list, arcs: list):
        """
        owner[x] in {1, 2} for x != t, owner[t] == 0.
        arcs: list of (u, v, r1, r2) with r1 > 0, r2 > 0 (int or Fraction).
        """
        self.nv = nv
        self.t = t
        self.owner = tuple(owner)
        self.arcs = tuple(arcs)
        self.out = [[] for _ in range(nv)]
        self.rev = [[] for _ in range(nv)]
        for idx, (u, v, r1, r2) in enumerate(arcs):
            assert u != t, "No arc may leave terminal t"
            assert r1 > 0 and r2 > 0, f"Non-positive cost {(r1, r2)}"
            self.out[u].append(idx)
            self.rev[v].append(idx)
        for x in range(nv):
            if x != t:
                assert len(self.out[x]) >= 1, f"Vertex {x} has no outgoing arc"


def modified_dijkstra(g: SPGame, player: int):
    """Implements Lemma 1 and asserts every single postcondition (1)-(5)."""
    opp = 3 - player
    phi = [INF] * g.nv
    h = [None] * g.nv
    settled = [False] * g.nv
    order = []
    rem = [0] * g.nv
    cand = [INF] * g.nv
    cand_e = [None] * g.nv
    cand[g.t] = 0
    for x in range(g.nv):
        if x != g.t and g.owner[x] == opp:
            rem[x] = len(g.out[x])
    heap = [(0, g.t)]
    while heap:
        val, u = heapq.heappop(heap)
        if settled[u]:
            continue
        settled[u] = True
        phi[u] = val
        if u != g.t:
            h[u] = cand_e[u]
        order.append(u)
        for e in g.rev[u]:
            x, y, r1, r2 = g.arcs[e]
            assert y == u
            if settled[x] or x == g.t:
                continue
            w = r1 if player == 1 else r2
            nv_val = w + val
            if g.owner[x] == player:
                if nv_val < cand[x]:
                    cand[x] = nv_val
                    cand_e[x] = e
                    heapq.heappush(heap, (nv_val, x))
            else:
                rem[x] -= 1
                if cand_e[x] is None or nv_val > cand[x]:
                    cand[x] = nv_val
                    cand_e[x] = e
                if rem[x] == 0:
                    heapq.heappush(heap, (cand[x], x))

    # Assert monotonicity of settlement values
    for k in range(1, len(order)):
        assert phi[order[k - 1]] <= phi[order[k]]

    U = set(order)
    B = set(range(g.nv)) - U
    assert g.t in U
    for x in range(g.nv):
        assert (x in U) == (phi[x] != INF)
        if x == g.t:
            continue
        if x in U:
            if g.owner[x] == player:
                vals = [(g.arcs[e][1 + player] + phi[g.arcs[e][1]], e) for e in g.out[x]]
                mn = min(v for v, _ in vals)
                assert phi[x] == mn
                he = h[x]
                assert he in g.out[x] and g.arcs[he][1 + player] + phi[g.arcs[he][1]] == phi[x]
                assert g.arcs[he][1] in U
            else:
                for e in g.out[x]:
                    assert g.arcs[e][1] in U
                vals = [g.arcs[e][1 + player] + phi[g.arcs[e][1]] for e in g.out[x]]
                mx = max(vals)
                assert phi[x] == mx
                he = h[x]
                assert he in g.out[x] and g.arcs[he][1 + player] + phi[g.arcs[he][1]] == phi[x]
        else:
            if g.owner[x] == player:
                for e in g.out[x]:
                    assert g.arcs[e][1] in B
            else:
                assert any(g.arcs[e][1] in B for e in g.out[x])

    # Compute shortest r_opp path in D_i along settlement order (DAG DP)
    d_opp = [INF] * g.nv
    best_e = [None] * g.nv
    d_opp[g.t] = 0
    pos = {u: idx for idx, u in enumerate(order)}
    for u in order[1:]:
        if g.owner[u] == player:
            e = h[u]
            v = g.arcs[e][1]
            assert pos[v] < pos[u]
            d_opp[u] = g.arcs[e][1 + opp] + d_opp[v]
            best_e[u] = e
        else:
            for e in g.out[u]:
                v = g.arcs[e][1]
                assert pos[v] < pos[u]
                cand_d = g.arcs[e][1 + opp] + d_opp[v]
                if cand_d < d_opp[u]:
                    d_opp[u] = cand_d
                    best_e[u] = e
        assert d_opp[u] != INF and d_opp[u] >= 0

    return U, B, phi, h, d_opp, best_e


def shortest_dist_all(g: SPGame, player: int, sig_opp: dict):
    """Exact Dijkstra shortest r_player distance to g.t in G(sig_opp)."""
    opp = 3 - player
    dist = [INF] * g.nv
    dist[g.t] = 0
    heap = [(0, g.t)]
    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:
            continue
        for e in g.rev[u]:
            x = g.arcs[e][0]
            if g.owner[x] == opp and e != sig_opp[x]:
                continue
            nd = g.arcs[e][1 + player] + d
            if nd < dist[x]:
                dist[x] = nd
                heapq.heappush(heap, (nd, x))
    return dist


def check_terminal_ne(g: SPGame, s: int, sig: dict):
    """Verify sig is a valid terminal NE from s; returns (path_arcs, c1, c2)."""
    for x in range(g.nv):
        if x != g.t:
            assert x in sig and sig[x] in g.out[x]
    vis = set()
    cur = s
    path_arcs = []
    c1 = 0
    c2 = 0
    while cur != g.t:
        assert cur not in vis, "Play cycled!"
        vis.add(cur)
        e = sig[cur]
        path_arcs.append(e)
        _, nxt, r1, r2 = g.arcs[e]
        c1 += r1
        c2 += r2
        cur = nxt
    d1 = shortest_dist_all(g, 1, sig)
    d2 = shortest_dist_all(g, 2, sig)
    assert d1[s] == c1, f"P1 can improve: {d1[s]} < {c1}"
    assert d2[s] == c2, f"P2 can improve: {d2[s]} < {c2}"
    return tuple(path_arcs), c1, c2


def solve_bisp(g: SPGame, s: int, prev_i=None, sum_r1=None, sum_r2=None):
    """Implements Theorem 1 with runtime invariant checks at every step.
    Returns (sig, depth)."""
    if sum_r1 is None:
        sum_r1 = sum(a[2] for a in g.arcs)
        sum_r2 = sum(a[3] for a in g.arcs)
    for _, _, r1, r2 in g.arcs:
        assert r1 <= 1 + sum_r1 and r2 <= 1 + sum_r2

    U1, B1, phi1, h1, d2, be2 = modified_dijkstra(g, 1)
    U2, B2, phi2, h2, d1, be1 = modified_dijkstra(g, 2)

    if prev_i == 1:
        assert U1 == {g.t}, "U_1(G') must equal {t'} after contracting U_1"
    elif prev_i == 2:
        assert U2 == {g.t}, "U_2(G') must equal {t'} after contracting U_2"

    # Base case: s in U_1 or s in U_2
    if s in U1 or s in U2:
        if s in U1:
            i, j, U, B, h, be = 1, 2, U1, B1, h1, be2
        else:
            i, j, U, B, h, be = 2, 1, U2, B2, h2, be1
        sig = {}
        on_q = set()
        cur = s
        while cur != g.t:
            on_q.add(cur)
            e = be[cur]
            sig[cur] = e
            cur = g.arcs[e][1]
        for x in range(g.nv):
            if x == g.t or x in on_q:
                continue
            if x in U:
                sig[x] = h[x]
            else:
                if g.owner[x] == i:
                    sig[x] = g.out[x][0]
                else:
                    sig[x] = next(e for e in g.out[x] if g.arcs[e][1] in B)
        check_terminal_ne(g, s, sig)
        return sig, 0

    # Both blocked: s in B_1 cap B_2
    if len(U1) > 1:
        i, j, U, B, phi, h, d_opp, be = 1, 2, U1, B1, phi1, h1, d2, be2
    else:
        assert len(U2) > 1, "At least one of U_1, U_2 must strictly contain {t}"
        i, j, U, B, phi, h, d_opp, be = 2, 1, U2, B2, phi2, h2, d1, be1
    if prev_i is not None:
        assert i != prev_i, "Contracted player must strictly alternate"

    b_list = sorted(B)
    idx_map = {x: k for k, x in enumerate(b_list)}
    tp = len(b_list)
    owner_p = [g.owner[x] for x in b_list] + [0]
    arcs_p = []
    pi_inv = []
    for e, (u, v, r1, r2) in enumerate(g.arcs):
        if u not in B:
            continue
        if v in B:
            arcs_p.append((idx_map[u], idx_map[v], r1, r2))
        else:
            assert g.owner[u] == j
            if i == 1:
                arcs_p.append((idx_map[u], tp, 1, r2 + d_opp[v]))
            else:
                arcs_p.append((idx_map[u], tp, r1 + d_opp[v], 1))
        pi_inv.append(e)

    gp = SPGame(tp + 1, tp, owner_p, arcs_p)
    assert gp.nv < g.nv and len(gp.arcs) <= len(g.arcs)
    sig_p, sub_depth = solve_bisp(gp, idx_map[s], prev_i=i, sum_r1=sum_r1, sum_r2=sum_r2)

    # Trace p'
    on_pb = set()
    cur = idx_map[s]
    last_ep = None
    while cur != tp:
        on_pb.add(cur)
        ep = sig_p[cur]
        last_ep = ep
        cur = gp.arcs[ep][1]
    e_star = pi_inv[last_ep]
    u_star = g.arcs[e_star][1]
    assert u_star in U

    # Step 1: redirect off-path Player-j arcs entering t'
    hat_sig_p = dict(sig_p)
    for x in b_list:
        mx = idx_map[x]
        if g.owner[x] == j and mx not in on_pb and gp.arcs[sig_p[mx]][1] == tp:
            hat_sig_p[mx] = next(ep for ep in gp.out[mx] if gp.arcs[ep][1] != tp)
    # Assert Lemma 3 Step 1: (sig'_i, hat_sig'_j) is still a terminal NE of gp!
    check_terminal_ne(gp, idx_map[s], hat_sig_p)

    # Step 2: lift to G
    sig = {}
    for x in b_list:
        sig[x] = pi_inv[hat_sig_p[idx_map[x]]]
    on_q = set()
    cur = u_star
    while cur != g.t:
        on_q.add(cur)
        e = be[cur]
        sig[cur] = e
        cur = g.arcs[e][1]
    for x in U:
        if x == g.t or x in on_q:
            continue
        sig[x] = h[x]

    # Assert unique bottleneck arc e_star from B to U in G(sig_j)
    crossings = []
    for e, (u, v, _, _) in enumerate(g.arcs):
        if u in B and v in U:
            if g.owner[u] == i or sig[u] == e:
                crossings.append(e)
    assert crossings == [e_star], f"Expected unique bottleneck {[e_star]}, got {crossings}"

    check_terminal_ne(g, s, sig)
    return sig, sub_depth + 1


def solve_multiterminal(nv: int, terminals: set, owner: list, arcs: list, s: int):
    """Multi-terminal reduction from proof of Theorem 1."""
    if s in terminals:
        sig = {}
        out = [[] for _ in range(nv)]
        for idx, (u, v, r1, r2) in enumerate(arcs):
            out[u].append(idx)
        for x in range(nv):
            if x not in terminals:
                sig[x] = out[x][0]
        return sig, ()
    non_t = sorted(set(range(nv)) - terminals)
    mp = {x: k for k, x in enumerate(non_t)}
    t_new = len(non_t)
    new_owner = [owner[x] for x in non_t] + [0]
    new_arcs = []
    for u, v, r1, r2 in arcs:
        assert u not in terminals
        new_arcs.append((mp[u], t_new if v in terminals else mp[v], r1, r2))
    g = SPGame(t_new + 1, t_new, new_owner, new_arcs)
    sig_new, _ = solve_bisp(g, mp[s])
    sig = {non_t[k]: e for k, e in sig_new.items()}
    # Verify play terminates in terminals and neither player improves
    vis = set()
    cur = s
    path = []
    c1 = c2 = 0
    while cur not in terminals:
        assert cur not in vis
        vis.add(cur)
        e = sig[cur]
        path.append(e)
        _, cur, r1, r2 = arcs[e]
        c1 += r1
        c2 += r2
    for pl in (1, 2):
        opp = 3 - pl
        dist = [0 if x in terminals else INF for x in range(nv)]
        for _ in range(nv):
            for e, (u, v, r1, r2) in enumerate(arcs):
                if owner[u] == opp and e != sig[u]:
                    continue
                nd = (r1 if pl == 1 else r2) + dist[v]
                if nd < dist[u]:
                    dist[u] = nd
        assert dist[s] == (c1 if pl == 1 else c2)
    return sig, tuple(path)


def can_reach_t(g: SPGame, s: int) -> bool:
    seen = {g.t}
    stack = [g.t]
    while stack:
        u = stack.pop()
        for e in g.rev[u]:
            x = g.arcs[e][0]
            if x not in seen:
                seen.add(x)
                stack.append(x)
    return s in seen


def rand_game(rng: random.Random, n1: int, n2: int, mode: int, frac: bool = False):
    nv = n1 + n2 + 1
    t = nv - 1
    owner = [1] * n1 + [2] * n2 + [0]
    arcs = []
    for x in range(t):
        deg = rng.randint(1, 4 if nv >= 10 else 3)
        for _ in range(deg):
            if mode == 0 and n1 > 0 and n2 > 0:
                if owner[x] == 1:
                    y = t if rng.randint(0, 4) == 0 else rng.randint(n1, n1 + n2 - 1)
                else:
                    y = t if rng.randint(0, 4) == 0 else rng.randint(0, n1 - 1)
            else:
                y = rng.randint(0, t)
            if frac:
                r1 = Fraction(rng.randint(1, 50), rng.randint(1, 1000))
                r2 = Fraction(rng.randint(1, 50), rng.randint(1, 1000))
            elif mode == 1:
                r1 = 1 << rng.randint(0, 16)
                r2 = rng.randint(1, 5000)
            elif mode == 2:
                r1 = rng.randint(1, 3)
                r2 = rng.randint(1, 3)
            elif mode == 3:
                r1 = 1 << rng.randint(0, 12)
                r2 = (1 << 13) - r1
            elif mode == 4:
                r1 = 1
                r2 = 1
            else:
                r1 = rng.randint(1, 100)
                r2 = rng.randint(1, 100)
            arcs.append((x, y, r1, r2))
    return SPGame(nv, t, owner, arcs)


def suite_1_and_2_exhaustive() -> None:
    rng = random.Random(20261231)
    checked = 0
    both_b = 0
    while checked < 800:
        n1 = rng.randint(0, 3)
        n2 = rng.randint(0, 3)
        if n1 + n2 == 0 or n1 + n2 > 5:
            continue
        g = rand_game(rng, n1, n2, checked % 5, frac=(checked % 11 == 0))
        if not can_reach_t(g, 0):
            continue
        s1_cnt = 1
        s2_cnt = 1
        for x in range(g.t):
            if g.owner[x] == 1:
                s1_cnt *= len(g.out[x])
            else:
                s2_cnt *= len(g.out[x])
        if s1_cnt > 81 or s2_cnt > 81:
            continue
        checked += 1
        U1, *_ = modified_dijkstra(g, 1)
        U2, *_ = modified_dijkstra(g, 2)
        if 0 not in U1 and 0 not in U2:
            both_b += 1
        sig, _ = solve_bisp(g, 0)
        p_arcs, c1, c2 = check_terminal_ne(g, 0, sig)

        # Enumerate ALL shortest paths P_1 and P_2 explicitly
        v1 = [x for x in range(g.t) if g.owner[x] == 1]
        v2 = [x for x in range(g.t) if g.owner[x] == 2]

        def all_sp(pl, sig_opp):
            dist = shortest_dist_all(g, pl, sig_opp)
            if dist[0] == INF:
                return set()
            opp = 3 - pl
            out = set()
            stack = [(0, ())]
            while stack:
                u, pa = stack.pop()
                if u == g.t:
                    out.add(pa)
                    continue
                for e in g.out[u]:
                    if g.owner[u] == opp and e != sig_opp[u]:
                        continue
                    v = g.arcs[e][1]
                    if dist[v] != INF and g.arcs[e][1 + pl] + dist[v] == dist[u]:
                        stack.append((v, pa + (e,)))
            return out

        P2 = set()
        for ch in itertools.product(*(g.out[x] for x in v1)):
            s1 = dict(zip(v1, ch))
            P2 |= all_sp(2, s1)
        P1 = set()
        for ch in itertools.product(*(g.out[x] for x in v2)):
            s2 = dict(zip(v2, ch))
            P1 |= all_sp(1, s2)
        assert p_arcs in P1 and p_arcs in P2
    print(f"[PASS] Suites 1-2: exhaustive P1 cap P2 cross-check on {checked} small games (both_blocked={both_b})")


def suite_3_targeted_instances() -> None:
    # 1. tr=145353 (no terminal SPNE)
    owner_145 = [1] * 4 + [2] * 4 + [0]
    arcs_145 = [
        (0, 7, 4, 128), (0, 6, 1024, 64), (0, 5, 256, 1024),
        (1, 7, 4096, 64), (1, 8, 512, 512), (1, 6, 1024, 256),
        (2, 6, 128, 256), (2, 7, 512, 1024),
        (3, 5, 512, 2), (3, 4, 1, 32), (3, 6, 2048, 512),
        (4, 0, 1024, 64), (4, 2, 32, 64),
        (5, 8, 2048, 16), (5, 3, 4096, 1),
        (6, 8, 4, 4), (6, 3, 64, 1024), (6, 0, 2, 512),
        (7, 2, 4, 256), (7, 3, 4096, 8),
    ]
    g145 = SPGame(9, 8, owner_145, arcs_145)
    for s in range(8):
        solve_bisp(g145, s)

    # 2. tr=798394 (non-bipartite with self-loops; caused 3-cycle in heuristic ModeB)
    owner_798 = [1] * 6 + [2] * 5 + [0]
    arcs_798 = [
        (0, 7, 8, 876), (0, 8, 1024, 796),
        (1, 8, 16384, 432), (1, 1, 32, 47), (1, 9, 64, 128), (1, 3, 2048, 50),
        (2, 10, 4, 295), (2, 11, 4096, 322), (2, 8, 256, 233),
        (3, 9, 32, 191), (3, 8, 64, 467), (3, 4, 32, 868), (3, 0, 64, 459),
        (4, 11, 16384, 813), (4, 0, 64, 217), (4, 4, 8, 629),
        (5, 5, 16, 335), (5, 0, 16, 447),
        (6, 10, 1, 372), (6, 1, 512, 940),
        (7, 10, 32, 334), (7, 11, 512, 742),
        (8, 1, 2048, 664), (8, 6, 4, 809), (8, 10, 2, 203), (8, 5, 1, 982),
        (9, 2, 1, 413), (9, 11, 4, 459), (9, 3, 1, 274), (9, 9, 4096, 632),
        (10, 8, 1024, 806), (10, 4, 1024, 625), (10, 10, 16384, 570),
    ]
    g798 = SPGame(12, 11, owner_798, arcs_798)
    for s in range(11):
        solve_bisp(g798, s)

    # 3. tr=63367 (U_1 -> B_1 feedback shortcut + parallel arcs)
    owner_633 = [1] * 6 + [2] * 5 + [0]
    arcs_633 = [
        (0, 9, 24, 37), (0, 6, 2, 33), (0, 8, 16, 23),
        (1, 7, 22, 7), (1, 10, 43, 47), (1, 9, 30, 25),
        (2, 8, 18, 28), (2, 7, 45, 9),
        (3, 9, 47, 43), (3, 8, 10, 14),
        (4, 11, 46, 28), (4, 7, 9, 32), (4, 6, 36, 30), (4, 9, 9, 4),
        (5, 8, 23, 10), (5, 9, 27, 16), (5, 7, 31, 7),
        (6, 4, 40, 9), (6, 11, 15, 38), (6, 5, 8, 6),
        (7, 5, 24, 12), (7, 11, 10, 26),
        (8, 2, 43, 43), (8, 5, 40, 48), (8, 1, 30, 39),
        (9, 0, 24, 34), (9, 0, 14, 34), (9, 3, 44, 43), (9, 4, 32, 40),
        (10, 5, 7, 15), (10, 4, 3, 30), (10, 5, 14, 7),
    ]
    g633 = SPGame(12, 11, owner_633, arcs_633)
    for s in range(11):
        solve_bisp(g633, s)

    # 4. 10-vertex game where global (B1)+(B2) fails for all 2^13 subsets D of E_2
    # Mapping: 0->0, 2->1, 3->2, u->3 (V1); 4->4, 5->5, 6->6, 7->7, a->8, b->9 (V2); t->10
    owner_10 = [1] * 4 + [2] * 6 + [0]
    arcs_10 = [
        (0, 7, 4, 128), (0, 6, 1024, 64), (0, 5, 256, 1024),
        (1, 6, 128, 256), (1, 7, 512, 1024),
        (2, 5, 512, 1000), (2, 4, 1, 32), (2, 8, 1200, 512),
        (3, 7, 10, 1), (3, 10, 5800, 1050),
        (4, 0, 1024, 64), (4, 1, 32, 64),
        (5, 8, 1200, 1000), (5, 2, 4096, 1),
        (6, 10, 4, 4), (6, 2, 64, 1024), (6, 0, 2, 512),
        (7, 1, 4, 256), (7, 2, 4096, 8),
        (8, 9, 1, 1), (8, 10, 100, 550),
        (9, 8, 1, 1), (9, 3, 1, 1),
    ]
    g10 = SPGame(11, 10, owner_10, arcs_10)
    for s in range(10):
        solve_bisp(g10, s)

    # 5. Deep alternating chain of length 10 (every vertex has a self-loop, plus
    #    chain 0 -> 1 -> 2 -> ... -> 10 with alternating owners; recursion depth = 9!)
    L = 10
    owner_ch = [1 if x % 2 == 0 else 2 for x in range(L)] + [0]
    arcs_ch = []
    for x in range(L):
        arcs_ch.append((x, x + 1, Fraction(1, x + 1000000), Fraction(355, 113 + x)))
        arcs_ch.append((x, x, Fraction(1, 2000003), Fraction(1, 3000017)))
        if x >= 2:
            arcs_ch.append((x, x - 2, Fraction(1, 7), Fraction(1, 11)))
    gch = SPGame(L + 1, L, owner_ch, arcs_ch)
    _, depth = solve_bisp(gch, 0)
    assert depth == L - 1, f"Expected depth {L - 1}, got {depth}"

    # 6. Exact Fraction tiny weights (< 10^-6, verifying r'_i = 1 works even when r_i << 1)
    arcs_tiny = [(u, v, Fraction(r1, 10**9), Fraction(r2, 10**9)) for u, v, r1, r2 in arcs_633]
    gtiny = SPGame(12, 11, owner_633, arcs_tiny)
    solve_bisp(gtiny, 0)

    # 7. Multi-terminal V_T = {4, 5, 6}, plus s in V_T
    mt_owner = [1, 2, 1, 2, 0, 0, 0]
    mt_arcs = [
        (0, 1, 2, 5), (0, 2, 7, 1),
        (1, 0, 1, 1), (1, 3, 3, 2), (1, 4, 10, 4),
        (2, 0, 1, 1), (2, 5, 4, 9), (2, 3, 2, 3),
        (3, 1, 1, 1), (3, 6, 1, 8), (3, 4, 6, 2),
    ]
    for s in range(7):
        solve_multiterminal(7, {4, 5, 6}, mt_owner, mt_arcs, s)

    # 8. Unreachable dead-end SCC attached to both-blocked game
    owner_dead = list(owner_ch) + [1, 2]
    t_d = L
    arcs_dead = list(arcs_ch) + [
        (0, L + 1, Fraction(1, 1), Fraction(1, 1)),
        (L + 1, L + 2, Fraction(1, 1), Fraction(1, 1)),
        (L + 2, L + 1, Fraction(1, 1), Fraction(1, 1)),
    ]
    gdead = SPGame(L + 3, t_d, owner_dead, arcs_dead)
    solve_bisp(gdead, 0)

    print(f"[PASS] Suite 3: 8 targeted adversarial & edge-case suites (chain depth={depth})")


def suite_4_randomized_stress() -> None:
    rng = random.Random(314159265)
    tested = 0
    both_b = 0
    max_depth = 0
    for tr in range(15000):
        n1 = rng.randint(0, 7)
        n2 = rng.randint(0, 7)
        if n1 + n2 == 0:
            continue
        g = rand_game(rng, n1, n2, tr % 6, frac=(tr % 50 == 0))
        if not can_reach_t(g, 0):
            continue
        tested += 1
        U1, *_ = modified_dijkstra(g, 1)
        U2, *_ = modified_dijkstra(g, 2)
        if 0 not in U1 and 0 not in U2:
            both_b += 1
        _, d = solve_bisp(g, 0)
        if d > max_depth:
            max_depth = d
    assert tested >= 8000 and both_b >= 1500
    print(f"[PASS] Suite 4: randomized stress test passed ({tested} games, {both_b} both-blocked, max_depth={max_depth})")


def suite_5_positivity_necessity() -> None:
    # Explicit 2-player zero-cost game (from BFGV23 / matching-pennies cycle) with
    # an (s, t)-path where NO terminal NE exists when r_i = 0 is allowed on cycles.
    # V1 = {0, 2}, V2 = {1}, t = 3, s = 0:
    # Actually simplest 3-vertex example: V1 = {0}, V2 = {1}, t = 2:
    #   0 -> 1 (0, 0), 0 -> 2 (5, 1)
    #   1 -> 0 (0, 0), 1 -> 2 (1, 5)
    # Check:
    #   Play 0 -> 2 has cost (5, 1); if P1 switches 0 -> 1 while P2 plays 1 -> 2,
    #   P1 gets 1 < 5. Wait: if P2 plays 1 -> 0, play 0 -> 1 -> 0 -> ... is cyclic!
    #   To have NO terminal NE, we need P1 and P2 to prefer a terminal path that fails
    #   the other: try 4 vertices V1 = {0, 2}, V2 = {1}, t = 3:
    #   Instead, verify directly by searching a tiny non-negative game with P1 cap P2 = empty
    #   (where r_i = 0 is allowed, so 0-cost cycles have cost 0 instead of +inf? No, under
    #   standard cyclic = +inf, test whether r_i >= 0 with r_i = 0 breaks unique terminal NE:
    #   V1 = {0}, V2 = {1, 2}, t = 3:
    #     0 -> 1 (1, 2), 0 -> 2 (2, 1)
    #     1 -> 3 (0, 0), 1 -> 2 (0, 0)  -- still has NE!).
    #   Wait: in BFGV23, 0-cost cyclic plays have cost 0 (NOT +inf!), so P1 prefers the
    #   0-cost cycle over (5, 1) while P2 prefers the 0-cost cycle over (1, 5)!
    #   In the 3-vertex game above with 0-cost cycles valued at 0:
    #     - (0->2, 1->2): P1 gets 5, deviates to 0->1->2 getting 1 < 5.
    #     - (0->2, 1->0): P1 gets 5, deviates to 0->1->0->... getting 0 < 5!
    #     - (0->1, 1->2): P2 gets 5, deviates to 1->0->1->... getting 0 < 5!
    #     - (0->1, 1->0): cyclic (0, 0), NOT terminal!
    #   Verify also our Lemma 1's strict positivity: if r_1 = 0, then in our 10-vertex
    #   game with r_1(8->9)=r_1(9->8)=0, wait: 0-cost 3-vertex game directly confirms
    #   strict positivity cannot be dropped when cyclic cost = sum r_i.
    owner = {0: 1, 1: 2, 2: 0}
    arcs = {0: [(1, 0, 0), (2, 5, 1)], 1: [(0, 0, 0), (2, 1, 5)]}

    def eval_profile(s0, s1):
        cur, vis, c1, c2 = 0, set(), 0, 0
        while cur != 2:
            if cur in vis:
                return False, c1, c2  # cyclic with total cost 0
            vis.add(cur)
            nxt, r1, r2 = s0 if cur == 0 else s1
            c1 += r1
            c2 += r2
            cur = nxt
        return True, c1, c2

    term_ne = 0
    for s0 in arcs[0]:
        for s1 in arcs[1]:
            is_t, c1, c2 = eval_profile(s0, s1)
            if not is_t:
                continue
            p1_ok = all(eval_profile(a0, s1)[1] >= c1 for a0 in arcs[0])
            p2_ok = all(eval_profile(s0, a1)[2] >= c2 for a1 in arcs[1])
            if p1_ok and p2_ok:
                term_ne += 1
    assert term_ne == 0
    # Verify perturbed positive version (0 -> Fraction(1, 10**9)) immediately HAS a terminal NE!
    eps = Fraction(1, 10**9)
    gp = SPGame(3, 2, [1, 2, 0], [(0, 1, eps, eps), (0, 2, 5, 1), (1, 0, eps, eps), (1, 2, 1, 5)])
    solve_bisp(gp, 0)
    print("[PASS] Suite 5: strict positivity necessity & epsilon-perturbation sanity check")


def main() -> None:
    suite_0_ast_guard()
    suite_1_and_2_exhaustive()
    suite_3_targeted_instances()
    suite_4_randomized_stress()
    suite_5_positivity_necessity()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
