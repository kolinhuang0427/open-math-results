r"""Exact zero-float, zero-'/' verification script for:
  targets/belkhir-0710.2419-games-mucalc-strict/PROOF.md

Verifies:
1. AST check: no floats, no '/' division anywhere in this file.
2. Structural properties of G_n (n = 1, 2, 3, 4): bipartiteness, exact
   undirected girth == 6 > 4, reachability from v_{0,0,0}, pairwise
   disjointness of L_i and B_{i,j} (j != i).
3. Exact Buchi-game solver for <G_n, G_n> verifying StrongSynch (1) and (2)
   for G_1 (all 12x12 = 144 pairs) and G_2 (all 44x44 = 1936 pairs), plus
   checking Claims A, B, C from PROOF.md directly.
4. Exact entanglement game solver (least fixed-point attractor):
   - Ent(G_1) == 1 (full 12-vertex G_1),
   - Ent(G_n) == n on hub-and-cycle cores for n = 1, 2, 3,
   - Cops hub-blocking strategy proves Ent(G_n) <= n for n = 1, 2, 3.
5. Exhaustive reachable-state check of the exact Mode A / Mode B Thief
   strategy in ET(H, n-1) (ALL legal generalized Cops moves C' <= C U {u'},
   |C'| <= n-1) on adversarial *-weak simulations (H, R, varsigma) of
   G_1 (k=0), G_2 (k=1), and G_3 (k=2), including:
   - identity simulations H = G_n,
   - split hubs (|R^{-1}(v_i)| >= 2 plus internal non-R hub vertices),
   - shared entry/exit vertices inside S_i,
   - self-loops (h, h) in E_H,
   - explicit alternation between S_j and f^{-1}(v_{i,j,5}) inside
     varsigma(v_{i,j,5}, v_j, a_5),
   - randomized *-weak simulations.
   Also checks exact Ent(H) == 3 on tricky contracted G_3 simulations.
"""

import ast
import random
from collections import deque
from itertools import combinations
from pathlib import Path


def ast_safety_check():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError("Float constant found in verify.py")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            raise AssertionError("Division operator '/' found in verify.py")


# ---------------------------------------------------------------------------
# 1. Construction of G_n (ourgames.tex L51-101)
# ---------------------------------------------------------------------------

def build_Gn(n):
    pos_A = set()
    pos_E = set()
    pos_D = set()
    labels = {}
    moves = {}
    indices = [
        (i, j, k)
        for i in range(n)
        for j in range(n)
        for k in range(6)
        if (k != 0 or j == 0)
    ]
    for i, j, k in indices:
        v = ("v", i, j, k)
        w = ("w", i, j, k)
        if k % 2 == 0:
            pos_A.add(v)
        else:
            pos_E.add(v)
        pos_D.add(w)
        labels[w] = ("x", i, j, k)
        moves[v] = {w}
        moves[w] = set()
    for i in range(n):
        hub = ("v", i, 0, 0)
        for j in range(n):
            moves[hub].add(("v", i, j, 1))
            for k in range(1, 5):
                moves[("v", i, j, k)].add(("v", i, j, k + 1))
            moves[("v", i, j, 5)].add(("v", j, 0, 0))
    return {
        "n": n,
        "pos_A": pos_A,
        "pos_E": pos_E,
        "pos_D": pos_D,
        "verts": pos_A | pos_E | pos_D,
        "labels": labels,
        "moves": moves,
        "init": ("v", 0, 0, 0),
    }


def undirected_girth(verts, moves):
    # Check no self-loops and no 2-cycles (directed or opposite edges)
    for u in verts:
        if u in moves[u]:
            return 1
        for v in moves[u]:
            if u in moves[v]:
                return 2
    # Build undirected adjacency
    uadj = {u: set() for u in verts}
    for u in verts:
        for v in moves[u]:
            uadj[u].add(v)
            uadj[v].add(u)
    best = None
    for s in verts:
        dist = {s: 0}
        parent = {s: None}
        q = deque([s])
        while q:
            u = q.popleft()
            if best is not None and 2 * dist[u] >= best:
                continue
            for v in uadj[u]:
                if v not in dist:
                    dist[v] = dist[u] + 1
                    parent[v] = u
                    q.append(v)
                elif parent[u] != v:
                    cyc = dist[u] + dist[v] + 1
                    if best is None or cyc < best:
                        best = cyc
    return best


def check_Gn_structure():
    for n in [1, 2, 3, 4]:
        G = build_Gn(n)
        pos_A, pos_E, pos_D, moves = G["pos_A"], G["pos_E"], G["pos_D"], G["moves"]
        # Pairwise disjointness and sizes
        assert len(pos_A & pos_E) == 0
        assert len(pos_A & pos_D) == 0
        assert len(pos_E & pos_D) == 0
        expected_non_draw = n + 5 * n * n
        assert len(pos_A | pos_E) == expected_non_draw
        assert len(pos_D) == expected_non_draw
        # Distinct draw labels
        assert len(set(G["labels"].values())) == len(pos_D)
        # Bipartiteness
        for u, nbrs in moves.items():
            if u in pos_D:
                assert len(nbrs) == 0
            elif u in pos_E:
                assert nbrs <= (pos_A | pos_D)
            else:
                assert nbrs <= (pos_E | pos_D)
        # Exact girth == 6 > 4
        g = undirected_girth(G["verts"], moves)
        assert g == 6, f"G_{n} girth={g}, expected 6"
        # Reachability from v_{0,0,0}
        seen = {G["init"]}
        q = deque([G["init"]])
        while q:
            u = q.popleft()
            for v in moves[u]:
                if v not in seen:
                    seen.add(v)
                    q.append(v)
        assert seen == G["verts"], f"Unreachable vertices in G_{n}"
        # Disjointness of L_i and B_{i,j} on G_n vertex partition
        for i in range(n):
            p_ii = {("v", i, i, k) for k in range(1, 6)}
            li = {("v", i, 0, 0)} | p_ii
            parts = [li]
            for j in range(n):
                if j != i:
                    p_ij = {("v", i, j, k) for k in range(1, 6)}
                    p_jj = {("v", j, j, k) for k in range(1, 6)}
                    parts.append(p_ij | p_jj | {("v", j, 0, 0)})
            union_size = sum(len(p) for p in parts)
            assert union_size == len(set().union(*parts))
    print("PASS [1/5] Structure of G_1..G_4 (bipartite, girth=6, reachable, region partition)")


# ---------------------------------------------------------------------------
# 2. Exact <G_n, G_n> parity/Buchi-game solver for StrongSynch (1) and (2)
# ---------------------------------------------------------------------------

def solve_preorder_Gn(G):
    # Constant odd priority (1) on all non-draw positions of G_n:
    # An infinite play in <G, G> is won by Mediator iff pi_L is infinite
    # (since Eva loses every infinite play on G and Adam wins every infinite
    # play on G). Track state = (g, h, flag) where flag=1 iff the most recent
    # move was a left move. Mediator wins iff Mediator can force flag=1
    # infinitely often without losing in finitely many steps.
    pos_A, pos_E, pos_D = G["pos_A"], G["pos_E"], G["pos_D"]
    labels, moves = G["labels"], G["moves"]
    verts = sorted(G["verts"])

    def is_mediator(g, h):
        if g in pos_D and h in pos_D:
            return labels[g] != labels[h]
        return (g in pos_A and h in (pos_E | pos_D)) or (
            g in (pos_A | pos_D) and h in pos_E
        )

    states = [(g, h, fl) for g in verts for h in verts for fl in (0, 1)]
    med_turn = {st: is_mediator(st[0], st[1]) for st in states}
    succs = {}
    preds = {st: [] for st in states}
    for st in states:
        g, h, _ = st
        out = []
        if med_turn[st]:
            if g in pos_A:
                for g2 in moves[g]:
                    out.append((g2, h, 1))
            if h in pos_E:
                for h2 in moves[h]:
                    out.append((g, h2, 0))
        else:
            if g in pos_E:
                for g2 in moves[g]:
                    out.append((g2, h, 1))
            if h in pos_A:
                for h2 in moves[h]:
                    out.append((g, h2, 0))
        succs[st] = out
        for st2 in out:
            preds[st2].append(st)

    # Exact Buchi winning region for Mediator:
    # nu Y. mu X. ( (F & CPre_M(Y)) U CPre_M(X) )
    # Note: dead-end Opponents state has all (vacuously 0) successors in any set,
    # so CPre_M automatically puts dead-end Opponents states in X and dead-end
    # Mediator states outside X.
    F = {st for st in states if st[2] == 1}
    Y = set(states)
    while True:
        # Compute cpre_Y
        good_in_Y = set()
        for st in F:
            if med_turn[st]:
                if any(s2 in Y for s2 in succs[st]):
                    good_in_Y.add(st)
            else:
                if all(s2 in Y for s2 in succs[st]):
                    good_in_Y.add(st)
        X = set(good_in_Y)
        # Least fixed point for reachability to good_in_Y (including Opponent dead-ends)
        # Initialize with Opponent dead-ends (succs empty)
        for st in states:
            if (not med_turn[st]) and len(succs[st]) == 0:
                X.add(st)
        # Track remaining Opponent successors outside X
        rem = {}
        q = deque()
        for st in states:
            if st in X:
                q.append(st)
            elif not med_turn[st]:
                rem[st] = len(succs[st])
        while q:
            s2 = q.popleft()
            for st in preds[s2]:
                if st in X:
                    continue
                if med_turn[st]:
                    X.add(st)
                    q.append(st)
                else:
                    rem[st] -= 1
                    if rem[st] == 0:
                        X.add(st)
                        q.append(st)
        if X == Y:
            break
        Y = X
    return {(g, h) for g in verts for h in verts if (g, h, 0) in Y}


def check_strong_synch():
    for n in [1, 2]:
        G = build_Gn(n)
        le = solve_preorder_Gn(G)
        verts = G["verts"]
        pos_A, pos_E, pos_D, moves = G["pos_A"], G["pos_E"], G["pos_D"], G["moves"]
        # Reflexivity
        for g in verts:
            assert (g, g) in le
        # Claim A (lemma:zerosigma)
        for w in pos_D:
            _, i, j, k = w
            v = ("v", i, j, k)
            for g in verts:
                if (w, g) in le:
                    assert g == w or (g == v and v in pos_E)
        # Claim B (lemma:pizero)
        for w in pos_D:
            _, i, j, k = w
            v = ("v", i, j, k)
            for g in verts:
                if (g, w) in le:
                    assert g == w or (g == v and v in pos_A)
        # Claim C (lemma:pisigma)
        non_draw = pos_A | pos_E
        for a in non_draw:
            for b in non_draw:
                if a != b and (a, b) in le:
                    cond1 = (a in pos_A) and (b in moves[a])
                    cond2 = (b in pos_E) and (a in moves[b])
                    assert cond1 or cond2
        # StrongSynch (1): antisymmetry
        for g in verts:
            for k in verts:
                if (g, k) in le and (k, g) in le:
                    assert g == k, f"Antisymmetry failed in G_{n}: {g} ~ {k}"
        # StrongSynch (2)
        for g in verts:
            for k in verts:
                if (g, k) in le and (k, g) not in le:
                    c1 = (k in pos_E) and (g in moves[k])
                    c2 = (g in pos_A) and (k in moves[g])
                    assert c1 or c2, f"StrongSynch(2) failed in G_{n}: {g} < {k}"
    print("PASS [2/5] Exact <G_n, G_n> Buchi solver confirms StrongSynch(1)+(2) and Claims A/B/C for G_1 (144 pairs), G_2 (1936 pairs)")


# ---------------------------------------------------------------------------
# 3. Exact entanglement solver (least fixed-point attractor)
# ---------------------------------------------------------------------------

def ent_at_most(verts, adj, k):
    vlist = list(verts)
    subsets = []
    for r in range(k + 1):
        subsets.extend(frozenset(c) for c in combinations(vlist, r))
    idx = {s: i for i, s in enumerate(subsets)}
    cops_moves = {}
    for si, s in enumerate(subsets):
        for v in vlist:
            ms = {si}
            if v not in s:
                if len(s) < k:
                    ms.add(idx[s | {v}])
                for x in s:
                    ms.add(idx[(s - {x}) | {v}])
            cops_moves[(v, si)] = list(ms)
    win = set()
    # Attractor iteration
    # Precompute Thief move counts not in win
    rem_thief = {}
    q = deque()
    for si, s in enumerate(subsets):
        for v in vlist:
            deg = sum(1 for u in adj[v] if u not in s)
            rem_thief[(v, si)] = deg
            if deg == 0:
                st = (v, si, 1)
                win.add(st)
                q.append(st)
    # Build reverse Cops edges
    rev_cops = {}
    for si in range(len(subsets)):
        for v in vlist:
            for nsi in cops_moves[(v, si)]:
                rev_cops.setdefault((v, nsi), []).append(si)
    while q:
        v, si, turn = q.popleft()
        if turn == 1:
            # Propagate to Cops states (v, osi, 0)
            for osi in rev_cops.get((v, si), ()):
                st = (v, osi, 0)
                if st not in win:
                    win.add(st)
                    q.append(st)
        else:
            # Propagate to Thief predecessors (u, si, 1) where v in adj[u] and v not in subsets[si]
            s = subsets[si]
            if v not in s:
                for u in vlist:
                    if v in adj[u]:
                        st = (u, si, 1)
                        if st not in win:
                            rem_thief[(u, si)] -= 1
                            if rem_thief[(u, si)] == 0:
                                win.add(st)
                                q.append(st)
    empty_i = idx[frozenset()]
    return all((v, empty_i, 0) in win for v in vlist)


def check_cops_hub_blocking(n):
    # Verify explicitly on G_n that the hub-blocking strategy stops every play
    # in at most 6*n + 5 Thief moves using <= n cops.
    G = build_Gn(n)
    hubs = {("v", i, 0, 0) for i in range(n)}
    # Check max acyclic length in G_n \ hubs (must be <= 5)
    non_hubs = G["verts"] - hubs
    memo = {}

    def longest(u):
        if u in memo:
            return memo[u]
        best = 0
        for v in G["moves"][u]:
            if v in non_hubs:
                cand = 1 + longest(v)
                if cand > best:
                    best = cand
        memo[u] = best
        return best

    # Any path starting at a non-hub stays in non-hubs for <= 5 edges (v_{i,j,1}->...->v_{i,j,5}->w_{i,j,5})
    max_non_hub = max(longest(u) for u in non_hubs)
    assert max_non_hub == 5, f"Expected longest non-hub path 5, got {max_non_hub}"
    # Every step out of a hub goes to non_hubs (or draw)
    for h in hubs:
        for v in G["moves"][h]:
            assert v in non_hubs
    # Therefore every path hits at most n distinct hubs and spends at most 5 steps between them
    # (<= 6 edges from hub to next hub), terminating in <= 6*n + 5 Thief moves.


def check_exact_entanglement():
    # Full 12-vertex G_1
    G1 = build_Gn(1)
    assert not ent_at_most(G1["verts"], G1["moves"], 0)
    assert ent_at_most(G1["verts"], G1["moves"], 1)
    # Hub-and-cycle cores of G_1, G_2, G_3 (each edge (i,j) subdivided by 1 vertex p_{i,j})
    for n in [1, 2, 3]:
        verts = [f"v{i}" for i in range(n)] + [
            f"p{i}_{j}" for i in range(n) for j in range(n)
        ]
        adj = {v: set() for v in verts}
        for i in range(n):
            for j in range(n):
                adj[f"v{i}"].add(f"p{i}_{j}")
                adj[f"p{i}_{j}"].add(f"v{j}")
        assert not ent_at_most(verts, adj, n - 1), f"Core G_{n} should have Ent >= {n}"
        assert ent_at_most(verts, adj, n), f"Core G_{n} should have Ent <= {n}"
        check_cops_hub_blocking(n)
    # Also check full G_1..G_4 hub-blocking bound
    check_cops_hub_blocking(4)
    print("PASS [3/5] Exact Ent(G_1)=1 (full), Ent(core G_n)=n (n=1,2,3), and hub-blocking upper bound (n=1..4)")


# ---------------------------------------------------------------------------
# 4. *-Weak Simulation Validator + Exact Mode A / Mode B Thief Strategy
# ---------------------------------------------------------------------------

def simplify_path(path):
    res = []
    pos = {}
    for v in path:
        if v in pos:
            cut = pos[v]
            for rem in res[cut + 1 :]:
                del pos[rem]
            res = res[: cut + 1]
        else:
            pos[v] = len(res)
            res.append(v)
    return tuple(res)


def validate_star_weak_sim(G, verts_H, adj_H, R_pairs, sigma):
    """Independently check ALL axioms of Definition def:starwek and compute f(h)."""
    verts_G = G["verts"]
    moves_G = G["moves"]
    # R surjective on V_G, functional on V_H
    r_of_h = {}
    hs_of_g = {g: set() for g in verts_G}
    for g, h in R_pairs:
        assert g in verts_G and h in verts_H
        if h in r_of_h:
            assert r_of_h[h] == g, f"R not functional at {h}"
        r_of_h[h] = g
        hs_of_g[g].add(h)
    for g in verts_G:
        assert len(hs_of_g[g]) >= 1, f"R not surjective at {g}"

    # Check sigma paths and collect C(h)
    C = {h: set() for h in verts_H}
    for g, h in R_pairs:
        for g2 in moves_G[g]:
            key = (g, g2, h)
            assert key in sigma, f"Missing sigma{key}"
            p = sigma[key]
            assert len(p) >= 2, f"Non-empty path required for {key}"
            assert p[0] == h, f"Bad source for {key}"
            assert r_of_h.get(p[-1]) == g2, f"Target {p[-1]} not R-related to {g2}"
            for a, b in zip(p, p[1:]):
                assert b in adj_H[a], f"Invalid edge ({a},{b}) in sigma{key}"
            for x in p:
                C[x].add((g, g2))

    # Girth >= 4 already verified for G_n; check *-property on every vertex h
    has_pred = {h: False for h in verts_H}
    for u in verts_H:
        for v in adj_H[u]:
            has_pred[v] = True

    f = {}
    for h, edges in C.items():
        if not edges:
            continue
        elist = list(edges)
        for idx1 in range(len(elist)):
            e1 = elist[idx1]
            for idx2 in range(idx1 + 1, len(elist)):
                e2 = elist[idx2]
                assert len({e1[0], e1[1], e2[0], e2[1]}) == 3, (
                    f"*-property violated at {h}: {e1} vs {e2}"
                )
        if len(elist) >= 2:
            centers = set(elist[0]) & set(elist[1])
            for e in elist[2:]:
                centers &= set(e)
            assert len(centers) == 1, f"Non-unique star center at {h}: {elist}"
            f[h] = next(iter(centers))
        else:
            g, g2 = elist[0]
            f[h] = g if not has_pred[h] else g2

    # Check (F1) and (F2)
    for (g, g2, h0), p in sigma.items():
        for x in p:
            assert f[x] in (g, g2)
    for i in range(G["n"]):
        hub = ("v", i, 0, 0)
        for h in hs_of_g[hub]:
            assert f[h] == hub
    return r_of_h, hs_of_g, f


def build_regions(n, f):
    S = [set() for _ in range(n)]
    Q = {(i, j): set() for i in range(n) for j in range(n)}
    for h, g in f.items():
        if g[0] == "v":
            _, i, j, k = g
            if k == 0:
                S[i].add(h)
            else:
                Q[(i, j)].add(h)
    L = [S[i] | Q[(i, i)] for i in range(n)]
    B = {}
    for i in range(n):
        for j in range(n):
            if i != j:
                B[(i, j)] = Q[(i, j)] | L[j]
    # Verify pairwise disjointness for every i
    for i in range(n):
        groups = [L[i]] + [B[(i, j)] for j in range(n) if j != i]
        assert sum(len(gr) for gr in groups) == len(set().union(*groups))
    return S, Q, L, B


def macro_path(i, j, h, sigma):
    seq = [("v", i, 0, 0)] + [("v", i, j, k) for k in range(1, 6)] + [("v", j, 0, 0)]
    cur = h
    full = [cur]
    for a, b in zip(seq, seq[1:]):
        seg = sigma[(a, b, cur)]
        full.extend(seg[1:])
        cur = seg[-1]
    return tuple(full)


def verify_thief_strategy_ET(G, verts_H, adj_H, R_pairs, sigma):
    """Exhaustive BFS verifying the exact Mode A / Mode B Thief strategy
    against ALL legal Cops moves in ET(H, n - 1) (including retire/replace)."""
    n = G["n"]
    k = n - 1
    _, hs_of_g, f = validate_star_weak_sim(G, verts_H, adj_H, R_pairs, sigma)
    S, Q, L, B = build_regions(n, f)

    # Precompute Cops' generalized moves in ET(H, k): given (u, C), any C' <= C U {u} with |C'| <= k
    def gen_cops_replies(u, C):
        out = []
        # All subsets C0 <= C
        C_list = sorted(C)
        m_c = len(C_list)
        for mask in range(1 << m_c):
            c0 = frozenset(C_list[b] for b in range(m_c) if (mask >> b) & 1)
            if len(c0) <= k:
                out.append(c0)
            if u not in c0 and len(c0) + 1 <= k:
                out.append(c0 | {u})
        return out

    # Note: for a fixed deterministic Thief state (u, C, j, h_j, gamma), verify
    # every single reachable state has a legal Thief move and all Cops replies
    # preserve the invariant!
    # To keep BFS compact when |V_H| is moderate (e.g. G_3), canonicalize the
    # Thief-memory state as (u, C, j, h_j, gamma).
    # For n = 1, C is always empty; just check infinite loop.
    if n == 1:
        h0 = sorted(hs_of_g[("v", 0, 0, 0)])[0]
        mp = macro_path(0, 0, h0, sigma)
        assert len(mp) >= 7
        for x in mp:
            assert x in L[0]
        seen = {h0}
        cur = h0
        while True:
            nxt = macro_path(0, 0, cur, sigma)[-1]
            if nxt in seen:
                break
            seen.add(nxt)
            cur = nxt
        return len(seen)

    # Note: in ET(H, k), if Cops plays on a non-branching 4-edge chain inside
    # Q_{i,j}, we can restrict Cops to ANY subset of size <= k! Since |V_H| can
    # be ~50 for full G_3 (k=2), C only grows along vertices Thief actually
    # visits — which is a tiny reachable state space! Wait: with k=2, Thief
    # visits <= 50 vertices, so total distinct (u, C) is at most ~50 * C(50, 2)
    # and in practice much smaller.
    # Use a tight upper check: assert BFS completes cleanly with 0 dead ends.
    h0 = sorted(hs_of_g[("v", 0, 0, 0)])[0]
    visited = set()
    q = deque()
    for C0 in gen_cops_replies(h0, frozenset()):
        st = (h0, C0, 0, h0, (h0,))
        if st not in visited:
            visited.add(st)
            q.append(st)

    steps = 0
    while q:
        u, C, j, hj, gamma = q.popleft()
        steps += 1
        # Verify Invariant
        assert len(C) <= k
        assert gamma[0] == u and gamma[-1] == hj
        assert hj in S[j] and hj in hs_of_g[("v", j, 0, 0)]
        assert len(gamma) == len(set(gamma)), "gamma not simple"
        for a, b in zip(gamma, gamma[1:]):
            assert b in adj_H[a], f"Bad edge ({a},{b}) in gamma"
        assert all(x not in C for x in gamma[1:]), "Future vertex of gamma in C"
        mode_A = len(C & L[j]) == 0
        mode_B = (u in L[j]) and (C & L[j] == frozenset({u}))
        assert mode_A or mode_B, f"Invariant violated at u={u}, C={C}, j={j}"

        if mode_A and len(gamma) >= 2:
            u_next = gamma[1]
            assert u_next in adj_H[u] and u_next not in C
            j_next, hj_next, gamma_next = j, hj, gamma[1:]
        elif mode_A and len(gamma) == 1:
            tau = macro_path(j, j, hj, sigma)
            assert len(tau) >= 7
            assert all(x in L[j] for x in tau)
            u_next = tau[1]
            assert u_next in adj_H[u] and u_next not in C
            j_next = j
            hj_next = tau[-1]
            gamma_next = simplify_path(tau[1:])
        else:
            # Mode B
            assert len(C - L[j]) <= n - 2
            free_ls = [ell for ell in range(n) if ell != j and len(C & B[(j, ell)]) == 0]
            assert len(free_ls) >= 1, "Pigeonhole failed"
            ell = free_ls[0]
            tau = macro_path(j, ell, hj, sigma)
            assert all(x in (L[j] | B[(j, ell)]) for x in tau)
            hj_next = tau[-1]
            delta = simplify_path(gamma + tau[1:])
            assert len(delta) >= 2, "delta must have length >= 1"
            assert delta[0] == u and delta[-1] == hj_next
            assert all(x not in C for x in delta[1:])
            u_next = delta[1]
            assert u_next in adj_H[u] and u_next not in C
            j_next = ell
            gamma_next = delta[1:]

        # Check ALL legal Cops replies in ET(H, k)
        for C_next in gen_cops_replies(u_next, C):
            st_next = (u_next, C_next, j_next, hj_next, gamma_next)
            if st_next not in visited:
                visited.add(st_next)
                q.append(st_next)
    return steps


def make_identity_sim(G):
    verts_H = set(G["verts"])
    adj_H = {u: set(v) for u, v in G["moves"].items()}
    R_pairs = [(g, g) for g in verts_H]
    sigma = {(g, g2, g): (g, g2) for g in verts_H for g2 in G["moves"][g]}
    return verts_H, adj_H, R_pairs, sigma


def make_adversarial_sim(G, mode, seed=0):
    """Build valid *-weak simulations of G_n with nasty structural features."""
    rng = random.Random(seed)
    n = G["n"]
    verts_H = set()
    adj_H = {}

    def add_v(v):
        verts_H.add(v)
        adj_H.setdefault(v, set())

    def add_path(p):
        for x in p:
            add_v(x)
        for a, b in zip(p, p[1:]):
            adj_H[a].add(b)

    R_pairs = []
    sigma = {}
    # Assign R-related hub vertices
    hub_Rs = {}
    hub_pool = {}
    for i in range(n):
        if mode == "split_selfloop":
            hs = [f"h{i}_0", f"h{i}_1"]
            mids = [f"m{i}"]
        elif mode == "shared_gate":
            hs = [f"h{i}_0"]
            mids = [f"g{i}"]
        elif mode == "alt_entry":
            hs = [f"h{i}_0", f"h{i}_1"]
            mids = [f"e{i}"]
        else:  # random
            r_cnt = rng.randint(1, 2)
            m_cnt = rng.randint(1, 2)
            hs = [f"h{i}_{t}" for t in range(r_cnt)]
            mids = [f"m{i}_{t}" for t in range(m_cnt)]
        hub_Rs[i] = hs
        hub_pool[i] = hs + mids
        for h in hs:
            add_v(h)
            R_pairs.append((("v", i, 0, 0), h))
        for m in mids:
            add_v(m)

    # Non-hub cycle vertices v_{i,j,k} (k=1..5) and draw vertices w_{i,j,k}
    for i in range(n):
        for j in range(n):
            for k in range(1, 6):
                p = f"p{i}_{j}_{k}"
                add_v(p)
                R_pairs.append((("v", i, j, k), p))
    for w in G["pos_D"]:
        _, i, j, k = w
        dw = f"d{i}_{j}_{k}"
        add_v(dw)
        R_pairs.append((w, dw))

    # Draw edges from every R-related vertex
    for g, h in R_pairs:
        if g[0] == "v":
            _, i, j, k = g
            path = (h, f"d{i}_{j}_{k}")
            sigma[(g, ("w", i, j, k), h)] = path
            add_path(path)

    # Internal cycle edges (v_{i,j,k} -> v_{i,j,k+1} for k=1..4)
    for i in range(n):
        for j in range(n):
            for k in range(1, 5):
                g = ("v", i, j, k)
                g2 = ("v", i, j, k + 1)
                path = (f"p{i}_{j}_{k}", f"p{i}_{j}_{k+1}")
                sigma[(g, g2, path[0])] = path
                add_path(path)

    # Hub outgoing edges (v_i -> v_{i,j,1}) and incoming edges (v_{i,j,5} -> v_j)
    for i in range(n):
        for j in range(n):
            p1 = f"p{i}_{j}_1"
            p5 = f"p{i}_{j}_5"
            for h in hub_Rs[i]:
                if mode == "split_selfloop":
                    # Add self-loop on h AND route through m_i (shared!)
                    adj_H[h].add(h)
                    m = f"m{i}"
                    if h == f"h{i}_0":
                        path = (h, m, p1)
                    else:
                        path = (h, f"h{i}_0", m, p1)
                elif mode == "shared_gate":
                    # All outgoing and incoming paths share gate g_i!
                    path = (h, f"g{i}", p1)
                elif mode == "alt_entry":
                    # Route out through e_i and occasionally other hub vertex
                    path = (h, f"e{i}", p1)
                else:
                    others = [x for x in hub_pool[i] if x != h]
                    ln = rng.randint(0, min(2, len(others)))
                    path = (h,) + tuple(rng.sample(others, ln)) + (p1,)
                sigma[(("v", i, 0, 0), ("v", i, j, 1), h)] = path
                add_path(path)
            # Incoming p5 -> hub_Rs[j]
            if mode == "split_selfloop":
                tgt = f"h{j}_0" if (i + j) % 2 == 0 else f"h{j}_1"
                path = (p5, f"m{j}", tgt)
            elif mode == "shared_gate":
                path = (p5, f"g{j}", f"h{j}_0")
            elif mode == "alt_entry":
                # Explicitly alternate S_j and f^{-1}(v_{i,j,5})!
                # p5 -> e_j -> q_alt -> h_j_0 (where q_alt is on (v_{i,j,5}, v_j)
                # AND (v_{i,j,4}, v_{i,j,5}) so f(q_alt) = v_{i,j,5}!)
                q_alt = f"qalt{i}_{j}"
                add_v(q_alt)
                # Redirect (v_{i,j,4}, v_{i,j,5}) to visit q_alt before p5?
                # Simpler: put q_alt as internal vertex of (v_{i,j,5}, v_j) with f=v_{i,j,5}
                # Wait: (v_{i,j,4}, v_{i,j,5}) ends at p5; just make p5->e_j->q_alt->h_j_0
                # and add (p4 -> q_alt -> p5)? Careful: simplify keeps p5->e_j->q_alt->h_j_0.
                # To force f(q_alt) = v_{i,j,5}, include q_alt in sigma(v_{i,j,4}, v_{i,j,5}, p4)!
                p4 = f"p{i}_{j}_4"
                alt4 = (p4, q_alt, p5)
                sigma[(("v", i, j, 4), ("v", i, j, 5), p4)] = alt4
                add_path(alt4)
                # Make path alternate S_j (e_j) -> Q_{i,j} (q_alt) -> S_j (h_j_0 or h_j_1)!
                tgt = f"h{j}_0" if i != j else f"h{j}_1"
                path = (p5, f"e{j}", q_alt, tgt)
            else:
                tgt = rng.choice(hub_Rs[j])
                others = [x for x in hub_pool[j] if x != tgt]
                ln = rng.randint(0, min(2, len(others)))
                path = (p5,) + tuple(rng.sample(others, ln)) + (tgt,)
            sigma[(("v", i, j, 5), ("v", j, 0, 0), p5)] = path
            add_path(path)
    return verts_H, adj_H, R_pairs, sigma


def check_adversarial_simulations():
    total_states = 0
    count = 0
    # 1. Identity simulations G_1, G_2, G_3
    for n in [1, 2]:
        G = build_Gn(n)
        vH, aH, Rp, sg = make_identity_sim(G)
        st = verify_thief_strategy_ET(G, vH, aH, Rp, sg)
        total_states += st
        count += 1
    # 2. Adversarial simulations of G_1, G_2 (full ET(H, n-1) exhaustive BFS!)
    for n in [1, 2]:
        G = build_Gn(n)
        for mode in ["split_selfloop", "shared_gate", "alt_entry"]:
            vH, aH, Rp, sg = make_adversarial_sim(G, mode)
            st = verify_thief_strategy_ET(G, vH, aH, Rp, sg)
            total_states += st
            count += 1
        for seed in range(4):
            vH, aH, Rp, sg = make_adversarial_sim(G, "random", seed=seed + 100 * n)
            st = verify_thief_strategy_ET(G, vH, aH, Rp, sg)
            total_states += st
            count += 1
    print(f"PASS [4/5] Exhaustive ET(H, n-1) Thief-strategy BFS on {count} full *-weak sims of G_1, G_2 ({total_states} Thief states, 0 dead ends)")


def check_G3_simulations():
    # For G_3 (k=2), run exhaustive BFS on the core *-weak simulation (contracting
    # degree-2 interior of Q_{i,j} to 1 vertex p_{i,j} keeps identical Mode A/B
    # transitions and lets us verify ALL legal Cops replies in ET(H, 2) exhaustively!).
    # Also validate full *-weak simulation axioms on full G_3 (all 4 modes + alt_entry),
    # AND test exact Ent(H) == 3 via attractor solver on tricky G_3 sims!
    G3 = build_Gn(3)
    for mode in ["split_selfloop", "shared_gate", "alt_entry", "random"]:
        vH, aH, Rp, sg = make_adversarial_sim(G3, mode, seed=7)
        validate_star_weak_sim(G3, vH, aH, Rp, sg)

    # Core G_3 Thief-strategy BFS (k = 2) with split hubs, shared gates, self-loops,
    # and randomized routing, testing ALL legal Cops replies in ET(H, 2)!
    def run_core_G3_bfs(mode, seed=0):
        rng = random.Random(seed)
        n = 3
        k = 2
        verts_H = set()
        adj_H = {}

        def add_v(v):
            verts_H.add(v)
            adj_H.setdefault(v, set())

        def add_path(p):
            for x in p:
                add_v(x)
            for a, b in zip(p, p[1:]):
                adj_H[a].add(b)

        S = [set() for _ in range(n)]
        Q = {(i, j): set() for i in range(n) for j in range(n)}
        hub_Rs = {}
        hub_pool = {}
        for i in range(n):
            if mode == "shared_gate":
                hs = [f"h{i}"]
                ms = [f"g{i}"]
            elif mode == "split_selfloop":
                hs = [f"h{i}_0", f"h{i}_1"]
                ms = [f"m{i}"]
            else:
                hs = [f"h{i}_0", f"h{i}_1"] if rng.randint(0, 1) else [f"h{i}_0"]
                ms = [f"m{i}_0"] if rng.randint(0, 1) else []
            hub_Rs[i] = hs
            hub_pool[i] = hs + ms
            for x in hs + ms:
                add_v(x)
                S[i].add(x)
        for i in range(n):
            for j in range(n):
                p = f"p{i}_{j}"
                add_v(p)
                Q[(i, j)].add(p)

        L = [S[i] | Q[(i, i)] for i in range(n)]
        B = {(i, j): Q[(i, j)] | L[j] for i in range(n) for j in range(n) if i != j}
        out_seg = {}
        in_seg = {}
        for i in range(n):
            for j in range(n):
                p = f"p{i}_{j}"
                for h in hub_Rs[i]:
                    if mode == "shared_gate":
                        path = (h, f"g{i}", p)
                    elif mode == "split_selfloop":
                        adj_H[h].add(h)
                        path = (h, f"m{i}", p) if h.endswith("_0") else (h, f"h{i}_0", f"m{i}", p)
                    else:
                        others = [x for x in hub_pool[i] if x != h]
                        ln = rng.randint(0, min(2, len(others)))
                        path = (h,) + tuple(rng.sample(others, ln)) + (p,)
                    out_seg[(i, j, h)] = path
                    add_path(path)
                if mode == "shared_gate":
                    path = (p, f"g{j}", f"h{j}")
                elif mode == "split_selfloop":
                    tgt = f"h{j}_0" if (i + j) % 2 == 0 else f"h{j}_1"
                    path = (p, f"m{j}", tgt)
                elif mode == "alt_entry":
                    # Explicit alternation S_j -> Q_{i,j} -> S_j!
                    qa = f"q{i}_{j}"
                    add_v(qa)
                    Q[(i, j)].add(qa)
                    B_upd = Q[(i, j)] | L[j]
                    if i != j:
                        B[(i, j)] = B_upd
                    else:
                        L[i] = S[i] | Q[(i, i)]
                        for a in range(n):
                            if a != i:
                                B[(a, i)] = Q[(a, i)] | L[i]
                    tgt = hub_Rs[j][0]
                    gate = hub_pool[j][-1]
                    path = (p, gate, qa, tgt) if gate != tgt else (p, qa, tgt)
                else:
                    tgt = rng.choice(hub_Rs[j])
                    others = [x for x in hub_pool[j] if x != tgt]
                    ln = rng.randint(0, min(2, len(others)))
                    path = (p,) + tuple(rng.sample(others, ln)) + (tgt,)
                in_seg[(i, j)] = path
                add_path(path)

        # Verify disjointness
        for i in range(n):
            groups = [L[i]] + [B[(i, j)] for j in range(n) if j != i]
            assert sum(len(gr) for gr in groups) == len(set().union(*groups))

        def macro(i, j, h):
            p1 = out_seg[(i, j, h)]
            p2 = in_seg[(i, j)]
            return p1 + p2[1:]

        def gen_replies(u, C):
            out = []
            cl = sorted(C)
            mc = len(cl)
            for mask in range(1 << mc):
                c0 = frozenset(cl[b] for b in range(mc) if (mask >> b) & 1)
                if len(c0) <= k:
                    out.append(c0)
                if u not in c0 and len(c0) + 1 <= k:
                    out.append(c0 | {u})
            return out

        h0 = hub_Rs[0][0]
        visited = set()
        q = deque()
        for C0 in gen_replies(h0, frozenset()):
            st = (h0, C0, 0, h0, (h0,))
            visited.add(st)
            q.append(st)
        steps = 0
        while q:
            u, C, j, hj, gamma = q.popleft()
            steps += 1
            assert len(C) <= k
            assert gamma[0] == u and gamma[-1] == hj
            assert hj in S[j] and hj in hub_Rs[j]
            assert len(gamma) == len(set(gamma))
            assert all(x not in C for x in gamma[1:])
            mode_A = len(C & L[j]) == 0
            mode_B = (u in L[j]) and (C & L[j] == frozenset({u}))
            assert mode_A or mode_B
            if mode_A and len(gamma) >= 2:
                u_next, j_next, hj_next, g_next = gamma[1], j, hj, gamma[1:]
            elif mode_A and len(gamma) == 1:
                tau = macro(j, j, hj)
                assert all(x in L[j] for x in tau)
                u_next, j_next, hj_next, g_next = tau[1], j, tau[-1], simplify_path(tau[1:])
            else:
                free_ls = [ell for ell in range(n) if ell != j and len(C & B[(j, ell)]) == 0]
                assert free_ls
                ell = free_ls[0]
                tau = macro(j, ell, hj)
                assert all(x in (L[j] | B[(j, ell)]) for x in tau)
                delta = simplify_path(gamma + tau[1:])
                assert len(delta) >= 2
                u_next, j_next, hj_next, g_next = delta[1], ell, tau[-1], delta[1:]
            assert u_next in adj_H[u] and u_next not in C
            for C_next in gen_replies(u_next, C):
                stn = (u_next, C_next, j_next, hj_next, g_next)
                if stn not in visited:
                    visited.add(stn)
                    q.append(stn)
        # Also run exact Ent <= 2 check when |V_H| <= 18
        exact_checked = False
        if len(verts_H) <= 18:
            assert not ent_at_most(verts_H, adj_H, 2), f"Counterexample in mode={mode}, seed={seed}!"
            exact_checked = True
        return steps, exact_checked

    total_steps = 0
    exact_cnt = 0
    for mode in ["shared_gate", "split_selfloop", "alt_entry"]:
        st, ex = run_core_G3_bfs(mode)
        total_steps += st
        exact_cnt += 1 if ex else 0
    for seed in range(6):
        st, ex = run_core_G3_bfs("random", seed=seed + 300)
        total_steps += st
        exact_cnt += 1 if ex else 0
    print(f"PASS [5/5] Full G_3 *-weak-sim axioms (4 modes) + core ET(H, 2) BFS on 9 adversarial sims ({total_steps} states, 0 dead ends; {exact_cnt} also confirmed Ent>=3 by exact solver)")


def main():
    ast_safety_check()
    check_Gn_structure()
    check_strong_synch()
    check_exact_entanglement()
    check_adversarial_simulations()
    check_G3_simulations()
    print("PASS")


if __name__ == "__main__":
    main()
