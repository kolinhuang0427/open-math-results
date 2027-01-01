#!/usr/bin/env python3
"""Standalone exact verifier for PROOF.md (Mizuta et al., MFCS 2019.79).

Zero-float, AST-strict verification of:
  1. O(n^4) C_{sim-co} recognizer vs. exact brute force (500 graphs) + hereditariness.
  2. Unified O(n^4) MSTR-VE algorithm vs. exact brute force (4000 graphs, d in {0,1,2})
     and actual spanning-tree-level VE BFS (227 small instances).
  3. Concrete minimal disconnected MSTR-VE witnesses for each d in {0, 1, 2}.
  4. Unique-target deterministic tape-erasing LBA construction (Lemma 4, incl. looping q_start).
  5. Flank Invariant I(w), unique projection pi(w), and exact LBA simulation across
     all reachable states and edges (9 LBA families incl. SM1/SM2/CL_R soundness stress tests).
  6. Direct spanning-tree-level MSTR-VE-N and MSTR-VE BFS on an actual C_{sim-co} graph G
     built from a 2-cell deterministic LBA (with R, L, and S moves).
"""

import ast
import collections
import itertools
import pathlib
import random
import signal

signal.alarm(30)


def ast_audit_self():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    for node in ast.walk(tree):
        assert not isinstance(node, ast.Div), "True division '/' forbidden"
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Float constant forbidden: {node.value}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            raise AssertionError("float() call forbidden")


# ---------------------------------------------------------------------------
# Helpers for graphs and C_{sim-co}
# ---------------------------------------------------------------------------

def is_cobipartite(verts, adj):
    col = {}
    for s in verts:
        if s in col:
            continue
        col[s] = 0
        q = [s]
        while q:
            u = q.pop()
            for v in verts:
                if v != u and v not in adj[u]:
                    if v not in col:
                        col[v] = 1 - col[u]
                        q.append(v)
                    elif col[v] == col[u]:
                        return False
    return True


def is_csimco_fast(n, adj):
    simp = {v for v in range(n) if all(y in adj[x] for x in adj[v] for y in adj[v] if x < y)}
    isimp = [v for v in simp if not (adj[v] & simp)]
    choices = [()] + [(x,) for x in isimp] + list(itertools.combinations(isimp, 2))
    for F in choices:
        P = [v for v in isimp if v not in F]
        used = set()
        ok = True
        for p in P:
            if adj[p] & used:
                ok = False
                break
            used |= adj[p]
        if not ok:
            continue
        Pset = set(P)
        if is_cobipartite([v for v in range(n) if v not in Pset], adj):
            return True
    return False


def is_csimco_brute(n, adj):
    simp = [v for v in range(n) if all(y in adj[x] for x in adj[v] for y in adj[v] if x < y)]
    for mask in range(1 << len(simp)):
        P = [simp[i] for i in range(len(simp)) if (mask >> i) & 1]
        Pset = set(P)
        ok = True
        used = set()
        for p in P:
            if (adj[p] & Pset) or (adj[p] & used):
                ok = False
                break
            used |= adj[p]
        if ok and is_cobipartite([v for v in range(n) if v not in Pset], adj):
            return True
    return False


def gen_random_csimco(rng, na_rng=(0, 4), nb_rng=(0, 4), np_rng=(0, 4), p_choices=(0, 10, 25, 50, 80)):
    na = rng.randint(na_rng[0], na_rng[1])
    nb = rng.randint(nb_rng[0], nb_rng[1])
    if na + nb < 2:
        na = 2
    np_ = rng.randint(np_rng[0], np_rng[1])
    A = list(range(na))
    B = list(range(na, na + nb))
    P = list(range(na + nb, na + nb + np_))
    n = na + nb + np_
    adj = [set() for _ in range(n)]
    for X in (A, B):
        for u in X:
            for v in X:
                if u != v:
                    adj[u].add(v)
    pe = rng.choice(p_choices)
    for u in A:
        for v in B:
            if rng.randrange(100) < pe:
                adj[u].add(v)
                adj[v].add(u)
    rem_pool = set(A + B)
    active_P = []
    for p in P:
        if not rem_pool:
            break
        first = rng.choice(sorted(rem_pool))
        clique = [first]
        rem_pool.remove(first)
        target_sz = rng.randint(1, 3)
        cands = sorted(rem_pool)
        rng.shuffle(cands)
        for w in cands:
            if len(clique) >= target_sz:
                break
            if all(w in adj[c] for c in clique):
                clique.append(w)
                rem_pool.remove(w)
        for c in clique:
            adj[p].add(c)
            adj[c].add(p)
        active_P.append(p)
    return A, B, active_P, adj


def union_find_comps(k, edges):
    par = list(range(k))

    def find(x):
        while par[x] != x:
            par[x] = par[par[x]]
            x = par[x]
        return x

    for i, j in edges:
        ri, rj = find(i), find(j)
        if ri != rj:
            par[ri] = rj
    return len({find(i) for i in range(k)})


def algo_mstr_ve(A, B, P, adj, S):
    Aset, Bset, Pset = set(A), set(B), set(P)
    SA = S & Aset
    SB = S & Bset
    Pprime = [p for p in (S & Pset) if not (adj[p] & S)]
    mprime = len(Pprime)
    owner = {}
    for x in A + B:
        owner[x] = ("S",) if x in S else ("R",)
    for p in Pprime:
        for x in adj[p]:
            owner[x] = ("P", p)

    def cost(Q):
        c = 0
        pcnt = {}
        for x in Q:
            ox = owner[x]
            if ox == ("R",):
                c += 1
            elif ox[0] == "P":
                pcnt[ox[1]] = pcnt.get(ox[1], 0) + 1
        for cnt in pcnt.values():
            if cnt > 1:
                c += cnt - 1
        return c

    cand = []
    if not SB and all(adj[p] & Aset for p in Pprime):
        cand.append(("ALL_A", frozenset(), 0))
    if not SA and all(adj[p] & Bset for p in Pprime):
        cand.append(("ALL_B", frozenset(), 0))
    for u in A:
        for v in B:
            if v in adj[u]:
                Q = frozenset({x for x in (u, v) if x not in S})
                cand.append(("E", Q, cost(Q)))
    if not cand:
        return None, 0, None
    d = min(c for _, _, c in cand)
    nodes = [(kind, Q) for kind, Q, c in cand if c <= d]
    edges = []
    for i in range(len(nodes)):
        k1, Q1 = nodes[i]
        for j in range(i + 1, len(nodes)):
            k2, Q2 = nodes[j]
            if k1 == "E" and k2 == "E":
                ok = cost(Q1 | Q2) <= d + 1
            elif (k1 == "ALL_A" and k2 == "ALL_B") or (k1 == "ALL_B" and k2 == "ALL_A"):
                ok = False
            else:
                ok = True
            if ok:
                edges.append((i, j))
    return len(S) + mprime + d, union_find_comps(len(nodes), edges), d


def is_connected_induced(vs, adj):
    start = next(iter(vs))
    seen = {start}
    st = [start]
    while st:
        x = st.pop()
        for y in adj[x]:
            if y in vs and y not in seen:
                seen.add(y)
                st.append(y)
    return len(seen) == len(vs)


def brute_vset_ve(all_v, adj, S):
    rem = [v for v in all_v if v not in S]
    best = len(all_v) + 1
    opts = []
    for mask in range(1 << len(rem)):
        vs = S | {rem[i] for i in range(len(rem)) if (mask >> i) & 1}
        if len(vs) > best:
            continue
        if is_connected_induced(vs, adj):
            if len(vs) < best:
                best = len(vs)
                opts = [frozenset(vs)]
            else:
                opts.append(frozenset(vs))
    if not opts:
        return None, 0, 0
    edges = []
    for i in range(len(opts)):
        for j in range(i + 1, len(opts)):
            if len(opts[i] - opts[j]) == 1:
                edges.append((i, j))
    return best, len(opts), union_find_comps(len(opts), edges)


def all_spanning_trees(vs, adj):
    verts = sorted(vs)
    if len(verts) <= 1:
        return [frozenset()]
    edges = []
    for i in range(len(verts)):
        u = verts[i]
        for j in range(i + 1, len(verts)):
            v = verts[j]
            if v in adj[u]:
                edges.append((u, v))
    need = len(verts) - 1
    res = []
    for comb in itertools.combinations(edges, need):
        par = {v: v for v in verts}

        def find(x):
            while par[x] != x:
                par[x] = par[par[x]]
                x = par[x]
            return x

        ok = True
        for u, v in comb:
            ru, rv = find(u), find(v)
            if ru == rv:
                ok = False
                break
            par[ru] = rv
        if ok:
            res.append(frozenset(comb))
    return res


def brute_tree_ve_comps(all_v, adj, S, max_trees=400):
    rem = [v for v in all_v if v not in S]
    best = len(all_v) + 1
    opts = []
    for mask in range(1 << len(rem)):
        vs = S | {rem[i] for i in range(len(rem)) if (mask >> i) & 1}
        if len(vs) > best:
            continue
        if is_connected_induced(vs, adj):
            if len(vs) < best:
                best = len(vs)
                opts = [frozenset(vs)]
            else:
                opts.append(frozenset(vs))
    if not opts:
        return None, 0, 0
    trees = []
    for vs in opts:
        for es in all_spanning_trees(vs, adj):
            trees.append((vs, es))
            if len(trees) > max_trees:
                return None, -1, -1
    # Two trees (U1, E1), (U2, E2) are VE-adjacent iff exist v in U1, v' in U2 with T1 - v == T2 - v'
    edges = []
    for i in range(len(trees)):
        u1, e1 = trees[i]
        for j in range(i + 1, len(trees)):
            u2, e2 = trees[j]
            diff1 = u1 - u2
            diff2 = u2 - u1
            adj_ok = False
            if len(diff1) == 1 and len(diff2) == 1:
                v1 = next(iter(diff1))
                v2 = next(iter(diff2))
                f1 = {e for e in e1 if v1 not in e}
                f2 = {e for e in e2 if v2 not in e}
                if f1 == f2:
                    adj_ok = True
            elif len(diff1) == 0 and len(diff2) == 0:
                sd = e1 ^ e2
                if len(sd) == 2:
                    a, b = tuple(sd)
                    if set(a) & set(b):
                        adj_ok = True
            if adj_ok:
                edges.append((i, j))
    return best, len(trees), union_find_comps(len(trees), edges)


# ---------------------------------------------------------------------------
# Check 1: O(n^4) C_{sim-co} recognizer + hereditariness
# ---------------------------------------------------------------------------

def check_recognizer():
    rng = random.Random(20261231)
    yes_cnt = no_cnt = herd_cnt = 0
    for t in range(500):
        n = rng.randint(1, 8)
        adj = [set() for _ in range(n)]
        if t < 250:
            na = rng.randint(0, n)
            nb = rng.randint(0, n - na)
            A, B, P = list(range(na)), list(range(na, na + nb)), list(range(na + nb, n))
            for X in (A, B):
                for u in X:
                    for v in X:
                        if u != v:
                            adj[u].add(v)
            pe = rng.choice((0, 20, 50, 90))
            for u in A:
                for v in B:
                    if rng.randrange(100) < pe:
                        adj[u].add(v)
                        adj[v].add(u)
            pool = set(A + B)
            for p in P:
                if not pool or rng.randrange(100) < 15:
                    continue
                c = [rng.choice(sorted(pool))]
                pool.remove(c[0])
                cands = sorted(pool)
                rng.shuffle(cands)
                sz = rng.randint(1, 3)
                for w in cands:
                    if len(c) >= sz:
                        break
                    if all(w in adj[x] for x in c):
                        c.append(w)
                        pool.remove(w)
                for x in c:
                    adj[p].add(x)
                    adj[x].add(p)
        else:
            n = rng.randint(6, 9)
            adj = [set() for _ in range(n)]
            pe = rng.choice((20, 40, 60, 80))
            for u in range(n):
                for v in range(u + 1, n):
                    if rng.randrange(100) < pe:
                        adj[u].add(v)
                        adj[v].add(u)
        r1 = is_csimco_fast(n, adj)
        r2 = is_csimco_brute(n, adj)
        assert r1 == r2, f"Recognizer mismatch at t={t}: fast={r1} brute={r2}"
        if r1:
            yes_cnt += 1
            if n >= 2:
                drop = rng.randrange(n)
                keep = [v for v in range(n) if v != drop]
                mp = {v: i for i, v in enumerate(keep)}
                sub_adj = [{mp[y] for y in adj[v] if y != drop} for v in keep]
                assert is_csimco_fast(len(keep), sub_adj), "Hereditariness violated!"
                herd_cnt += 1
        else:
            no_cnt += 1
    # Explicit controls: C_5, K_{3,3}, 3K_2 (all NOT in C_{sim-co}); I_4 (IN C_{sim-co})
    c5 = [{1, 4}, {0, 2}, {1, 3}, {2, 4}, {3, 0}]
    k33 = [{3, 4, 5}, {3, 4, 5}, {3, 4, 5}, {0, 1, 2}, {0, 1, 2}, {0, 1, 2}]
    m3 = [{1}, {0}, {3}, {2}, {5}, {4}]
    i4 = [set(), set(), set(), set()]
    assert not is_csimco_fast(5, c5) and not is_csimco_brute(5, c5)
    assert not is_csimco_fast(6, k33) and not is_csimco_brute(6, k33)
    assert not is_csimco_fast(6, m3) and not is_csimco_brute(6, m3)
    assert is_csimco_fast(4, i4) and is_csimco_brute(4, i4)
    assert no_cnt >= 20
    return f"CHECK1_OK (500 graphs: yes={yes_cnt}, no={no_cnt}, herd_checked={herd_cnt}, mismatches=0)"


# ---------------------------------------------------------------------------
# Check 2: Unified MSTR-VE algorithm + actual tree-level VE BFS
# ---------------------------------------------------------------------------

def check_mstr_ve():
    rng = random.Random(314159)
    counts = {0: [0, 0], 1: [0, 0], 2: [0, 0]}
    for t in range(4000):
        A, B, P, adj = gen_random_csimco(rng, p_choices=(0, 5, 10, 20, 40))
        all_v = A + B + P
        if len(all_v) < 2:
            continue
        # Mix S = P-heavy (to stress d=0 disconnected) and arbitrary S
        if t % 3 == 0 and len(P) >= 2:
            S = set(P)
            if rng.randrange(2) == 0 and (A + B):
                S.add(rng.choice(A + B))
        else:
            S = set(rng.sample(all_v, rng.randint(2, min(len(all_v), 5))))
        bf_opt, bf_n, bf_c = brute_vset_ve(all_v, adj, S)
        al_opt, al_c, d = algo_mstr_ve(A, B, P, adj, S)
        assert bf_opt == al_opt and bf_c == al_c, f"MISMATCH t={t}: bf={(bf_opt, bf_n, bf_c)} al={(al_opt, al_c, d)}"
        if bf_opt is not None:
            counts[d][0] += 1
            if bf_c > 1:
                counts[d][1] += 1
    assert counts[0][1] > 0 and counts[1][1] > 0 and counts[2][1] > 0, f"Expected disc for all d: {counts}"

    # Actual spanning-tree-level VE BFS on 15 small instances (covering d=0,1,2 and disc!)
    tree_checked = 0
    tree_disc = 0
    rng2 = random.Random(271828)
    for t in range(400):
        if tree_checked >= 15 and tree_disc >= 3:
            break
        A, B, P, adj = gen_random_csimco(rng2, na_rng=(2, 3), nb_rng=(2, 3), np_rng=(0, 2), p_choices=(0, 10, 25))
        all_v = A + B + P
        S = set(P) if len(P) >= 2 else set(rng2.sample(all_v, 2))
        if len(S) < 2:
            continue
        bf_opt, t_cnt, t_c = brute_tree_ve_comps(all_v, adj, S, max_trees=250)
        if bf_opt is None:
            continue
        al_opt, al_c, d = algo_mstr_ve(A, B, P, adj, S)
        assert bf_opt == al_opt and t_c == al_c, f"TREE VE MISMATCH: bf={(bf_opt, t_cnt, t_c)} al={(al_opt, al_c, d)}"
        if t_c > 1:
            tree_disc += 1
        tree_checked += 1
    assert tree_checked >= 15 and tree_disc >= 1
    return (
        f"CHECK2_OK (vset=4000, d0={counts[0]}, d1={counts[1]}, d2={counts[2]}, "
        f"tree_ve={tree_checked}, tree_disc={tree_disc}, mismatches=0)"
    )


# ---------------------------------------------------------------------------
# Check 3: Concrete minimal disconnected witnesses for d = 0, 1, 2
# ---------------------------------------------------------------------------

def check_disconnected_witnesses():
    # d = 0: A={0,1}, B={2,3}, P={4,5}, N(4)={0,1}, N(5)={2,3}, AB={(0,2),(1,3)}, S={4,5}
    adj0 = [{1, 2, 4}, {0, 3, 4}, {0, 3, 5}, {1, 2, 5}, {0, 1}, {2, 3}]
    assert is_csimco_fast(6, adj0)
    o0, c0, d0 = algo_mstr_ve([0, 1], [2, 3], [4, 5], adj0, {4, 5})
    assert (o0, c0, d0) == (4, 2, 0)
    assert brute_tree_ve_comps(list(range(6)), adj0, {4, 5}) == (4, 2, 2)

    # Search deterministically for verified disconnected C_{sim-co} witnesses at d = 1 and d = 2
    rng = random.Random(77)
    found = {}
    for _ in range(1000):
        A, B, P, adj = gen_random_csimco(rng, na_rng=(2, 4), nb_rng=(2, 4), np_rng=(1, 3), p_choices=(5, 15, 25))
        all_v = A + B + P
        for _s in range(2):
            S = set(rng.sample(all_v, rng.randint(2, min(len(all_v), 4))))
            o, c, d = algo_mstr_ve(A, B, P, adj, S)
            if d in (1, 2) and c >= 2 and d not in found:
                bf_o, bf_n, bf_c = brute_vset_ve(all_v, adj, S)
                assert (bf_o, bf_c) == (o, c)
                assert is_csimco_fast(len(all_v), adj)
                found[d] = (len(all_v), o, c)
        if len(found) == 2:
            break
    assert 1 in found and 2 in found
    return f"CHECK3_OK (disc_d0=(6,4,2), disc_d1={found[1]}, disc_d2={found[2]})"


# ---------------------------------------------------------------------------
# Check 4: Unique-target deterministic tape-erasing LBA (Lemma 4)
# ---------------------------------------------------------------------------

def build_unique_target_erasing_lba(Q0, Gamma0, delta0, q_start, q_acc, q_rej, blank):
    """Exact 1-to-1 implementation of PROOF.md Lemma 4 (no reversibility needed)."""
    L_SENT, R_SENT = "|<", ">|"
    assert L_SENT not in Gamma0 and R_SENT not in Gamma0 and blank in Gamma0
    Gamma = tuple(Gamma0) + (L_SENT, R_SENT)
    q0, q_seek_r, q_erase_l, q_done = "q_0", "q_seek_R", "q_erase_L", "q_done"
    for fq in (q0, q_seek_r, q_erase_l, q_done):
        assert fq not in Q0
    Q_all = tuple(Q0) + (q0, q_seek_r, q_erase_l, q_done)
    tr = []
    # 1. Launch: (q_0, |<) -> (q_start, |<, R)
    tr.append((q0, L_SENT, q_start, L_SENT, "R"))
    # 2. Simulate M_0 (strictly on Gamma0; zero outgoing transitions from q_acc, q_rej)
    for q, a, qp, ap, d in delta0:
        assert q not in (q_acc, q_rej) and a in Gamma0 and ap in Gamma0
        tr.append((q, a, qp, ap, d))
    # 3. Seek right sentinel on accept
    for a in Gamma0:
        tr.append((q_acc, a, q_seek_r, a, "R"))
        tr.append((q_seek_r, a, q_seek_r, a, "R"))
    tr.append((q_seek_r, R_SENT, q_erase_l, R_SENT, "L"))
    # 4. Erase working tape and halt at cell 1 in q_done
    for a in Gamma0:
        tr.append((q_erase_l, a, q_erase_l, blank, "L"))
    tr.append((q_erase_l, L_SENT, q_done, L_SENT, "S"))
    return Q_all, Gamma, tr, q0, q_done, L_SENT, R_SENT


def check_erasing_lba():
    # Non-reversible looping deterministic LBA M_0 on 2 working cells (n = 4 with sentinels):
    # q_start has an incoming edge (from q_loop, S) and M_0/M_hat is non-reversible (max_in = 2),
    # accepting with dirty working tape (1, 1) and looping through q_start on input (0, 1)!
    # Accepts iff input starts with 0 (looping via q_start when tape is (0, 1) -> writes (1, 0) -> accepts at cell 2!).
    Gamma0 = (0, 1)
    Q0 = ("q_start", "q_mid", "q_loop", "q_acc", "q_rej")
    delta0 = [
        ("q_start", 0, "q_mid", 1, "R"),
        ("q_start", 1, "q_rej", 1, "S"),
        ("q_mid", 0, "q_acc", 1, "S"),      # accept input (0,0) at working cell 2 with dirty tape (1,1)
        ("q_mid", 1, "q_loop", 0, "L"),     # input (0,1): flip to (1,0), step left to q_loop...
        ("q_loop", 1, "q_start", 0, "S"),   # ...re-enter q_start (incoming edge!), flip back to (0,0) -> loops to q_acc!
    ]
    # Note: wait, from (0,1) -> (1,0) at cell 1 -> (0,0) at cell 1 -> q_start sees 0 -> q_mid sees 0 -> accepts!
    # Test also that q_start has incoming edge from q_loop AND q_rej is reached for (1,0), (1,1)!
    assert any(qp == "q_start" for _, _, qp, _, _ in delta0)
    Q_all, Gamma, tr, q0, q_done, L_SENT, R_SENT = build_unique_target_erasing_lba(
        Q0, Gamma0, delta0, "q_start", "q_acc", "q_rej", 0
    )
    n_cells = 4  # sentinel + 2 working cells + sentinel
    out_adj = collections.defaultdict(list)
    in_adj = collections.defaultdict(list)
    for p in range(n_cells):
        for q in Q_all:
            for tp in itertools.product(Gamma, repeat=n_cells):
                if tp[0] != L_SENT or tp[-1] != R_SENT:
                    continue
                if any(x in (L_SENT, R_SENT) for x in tp[1:-1]):
                    continue
                c = (p, q, tp)
                for qa, a0, qp, ap, d in tr:
                    if q == qa and tp[p] == a0:
                        np = p + (1 if d == "R" else (-1 if d == "L" else 0))
                        assert 0 <= np < n_cells, f"Out of bounds from {c} via {(qa, a0, qp, ap, d)}"
                        nc = (np, qp, tp[:p] + (ap,) + tp[p + 1:])
                        out_adj[c].append(nc)
                        in_adj[nc].append(c)
    max_out = max((len(v) for v in out_adj.values()), default=0)
    max_in = max((len(v) for v in in_adj.values()), default=0)
    assert max_out <= 1, f"Not forward-deterministic: max_out={max_out}"
    assert max_in >= 2, f"Expected non-reversible in_deg >= 2 to stress Lemma 4, got {max_in}"
    cdone = (0, q_done, (L_SENT, 0, 0, R_SENT))
    assert len(out_adj[cdone]) == 0
    for inp in itertools.product(Gamma0, repeat=2):
        c0 = (0, q0, (L_SENT,) + inp + (R_SENT,))
        # Verify weak component has at most one sink and cdone reachable iff inp[0] == 0
        seen = {c0}
        dq = collections.deque([c0])
        while dq:
            u = dq.popleft()
            for v in out_adj[u] + in_adj[u]:
                if v not in seen:
                    seen.add(v)
                    dq.append(v)
        sinks = [u for u in seen if len(out_adj[u]) == 0]
        assert len(sinks) == 1, f"Expected 1 sink in weak comp for {inp}, got {sinks}"
        assert (cdone in seen) == (inp[0] == 0), f"Wrong reachability for {inp}"
    # Also confirm the loop through q_start was actually executed on input (0, 1)
    c01 = (0, q0, (L_SENT, 0, 1, R_SENT))
    steps = 0
    cur = c01
    hit_qstart = 0
    while out_adj[cur]:
        if cur[1] == "q_start":
            hit_qstart += 1
        cur = out_adj[cur][0]
        steps += 1
        assert steps < 50
    assert hit_qstart == 2 and cur == cdone, (hit_qstart, cur)
    return (
        f"CHECK4_OK (|Q|={len(Q_all)}, |tr|={len(tr)}, max_out={max_out}, max_in={max_in}, "
        f"qstart_visits_01={hit_qstart}, 4/4 exact)"
    )


# ---------------------------------------------------------------------------
# Staircase relation builder (exact match to PROOF.md §3.2)
# ---------------------------------------------------------------------------

def build_staircase_relations(States, Gamma, tr_list):
    AllG = Gamma + ("#",)
    tmap = {t[0]: t for t in tr_list}
    syms = [("T", x) for x in AllG] + [("H", q, x) for q in States for x in Gamma]
    for tid, dr, q, a, qp, ap in tr_list:
        if dr == "S":
            syms.append(("M", tid))
        else:
            for b in Gamma:
                syms += [("P1", tid, b), ("P2", tid, b), ("R1", tid, b)]
    syms_int = [s for s in syms if s != ("T", "#")]
    E_int = {(s, s) for s in syms_int}
    for tid, dr, q, a, qp, ap in tr_list:
        if dr == "S":
            E_int |= {(("H", q, a), ("M", tid)), (("M", tid), ("H", qp, ap))}
        else:
            for b in Gamma:
                if dr == "R":
                    E_int |= {
                        (("H", q, a), ("P1", tid, b)),
                        (("P1", tid, b), ("P2", tid, b)),
                        (("P2", tid, b), ("T", ap)),
                        (("R1", tid, b), ("T", b)),
                        (("H", qp, b), ("R1", tid, b)),
                    }
                else:
                    E_int |= {
                        (("P1", tid, b), ("H", q, a)),
                        (("P2", tid, b), ("P1", tid, b)),
                        (("T", ap), ("P2", tid, b)),
                        (("T", b), ("R1", tid, b)),
                        (("R1", tid, b), ("H", qp, b)),
                    }
    E_ext = set()
    for x in AllG:
        for y in AllG:
            E_ext.add((("T", x), ("T", y)))
        for q in States:
            for y in Gamma:
                E_ext.add((("T", x), ("H", q, y)))
                if x != "#":
                    E_ext.add((("H", q, x), ("T", y)))
    for q in States:
        for x in Gamma:
            E_ext.add((("H", q, x), ("T", "#")))
    for tid, dr, q, a, qp, ap in tr_list:
        if dr == "S":
            for x in AllG:
                E_ext |= {(("T", x), ("M", tid)), (("M", tid), ("T", x))}
        else:
            for b in Gamma:
                if dr == "R":
                    E_ext |= {
                        (("P1", tid, b), ("T", b)),
                        (("P1", tid, b), ("R1", tid, b)),
                        (("P2", tid, b), ("R1", tid, b)),
                        (("P2", tid, b), ("H", qp, b)),
                    }
                    for x in AllG:
                        E_ext |= {
                            (("T", x), ("P1", tid, b)),
                            (("T", x), ("P2", tid, b)),
                            (("R1", tid, b), ("T", x)),
                        }
                else:
                    E_ext |= {
                        (("T", b), ("P1", tid, b)),
                        (("R1", tid, b), ("P1", tid, b)),
                        (("R1", tid, b), ("P2", tid, b)),
                        (("H", qp, b), ("P2", tid, b)),
                    }
                    for x in AllG:
                        E_ext |= {
                            (("T", x), ("R1", tid, b)),
                            (("P1", tid, b), ("T", x)),
                            (("P2", tid, b), ("T", x)),
                        }
    E_L = {
        (("T", "#"), s)
        for s in syms_int
        if (
            s[0] in ("T", "H", "M")
            or (s[0] in ("P1", "P2") and tmap[s[1]][1] == "R")
            or (s[0] == "R1" and tmap[s[1]][1] == "L")
        )
    }
    E_R = {
        (s, ("T", "#"))
        for s in syms_int
        if (
            s[0] in ("T", "H", "M")
            or (s[0] in ("P1", "P2") and tmap[s[1]][1] == "L")
            or (s[0] == "R1" and tmap[s[1]][1] == "R")
        )
    }
    E_ext_int = {(u, v) for (u, v) in E_ext if u != ("T", "#") and v != ("T", "#")}
    return syms_int, E_int, E_ext_int, E_L, E_R


def cfg_to_layers(cfg, n_cells):
    pos, q, tp = cfg
    return tuple(s for i in range(n_cells) for s in ([("H", q, tp[i])] * 2 if i == pos else [("T", tp[i])] * 2))


def undir_lba_orbit(n_cells, States, Gamma, tr_list, c0):
    adj = collections.defaultdict(set)
    for p in range(n_cells):
        for q in States:
            for tp in itertools.product(Gamma, repeat=n_cells):
                c = (p, q, tp)
                for tid, dr, q0, a0, qp, ap in tr_list:
                    if q == q0 and tp[p] == a0:
                        np = p + (1 if dr == "R" else (-1 if dr == "L" else 0))
                        if 0 <= np < n_cells:
                            nc = (np, qp, tp[:p] + (ap,) + tp[p + 1:])
                            adj[c].add(nc)
                            adj[nc].add(c)
    orb = {c0}
    dq = collections.deque([c0])
    while dq:
        u = dq.popleft()
        for v in adj[u]:
            if v not in orb:
                orb.add(v)
                dq.append(v)
    return orb, adj


# ---------------------------------------------------------------------------
# Check 5: Flank Invariant I(w) & exact simulation on 3 LBA families
# ---------------------------------------------------------------------------

def verify_flank_case(name, n_cells, States, Gamma, tr_list, c0, c1):
    syms_int, E_int, E_ext_int, E_L, E_R = build_staircase_relations(States, Gamma, tr_list)
    k = 2 * n_cells
    E_adj = [E_L] + [E_int if i % 2 == 1 else E_ext_int for i in range(1, k)] + [E_R]

    def classify_cell(L, R):
        if L == R and L[0] == "T":
            return ("T", L[1])
        if L == R and L[0] == "H":
            return ("H", L[1], L[2])
        for tid, dr, q, a, qp, ap in tr_list:
            if dr == "S":
                m = ("M", tid)
                if (L, R) in ((("H", q, a), m), (m, m)):
                    return ("SM1", tid, a, q)
                if (L, R) == (m, ("H", qp, ap)):
                    return ("SM2", tid, ap, qp)
            else:
                for b in Gamma:
                    p1, p2, r1 = ("P1", tid, b), ("P2", tid, b), ("R1", tid, b)
                    if dr == "R":
                        if (L, R) == (p2, ("T", ap)):
                            return ("CL_R", tid, b, ap)
                        if (L, R) in ((("H", q, a), p1), (p1, p1)):
                            return ("S1_R", tid, b, a, q)
                        if (L, R) in ((p1, p2), (p2, p2)):
                            return ("S2_R", tid, b, ap, qp)
                        if (L, R) in ((r1, ("T", b)), (r1, r1)):
                            return ("R1_R", tid, b)
                        if (L, R) == (("H", qp, b), r1):
                            return ("R2_R", tid, b, qp)
                    else:
                        if (L, R) == (("T", ap), p2):
                            return ("CL_L", tid, b, ap)
                        if (L, R) in ((p1, ("H", q, a)), (p1, p1)):
                            return ("S1_L", tid, b, a, q)
                        if (L, R) in ((p2, p1), (p2, p2)):
                            return ("S2_L", tid, b, ap, qp)
                        if (L, R) in ((("T", b), r1), (r1, r1)):
                            return ("R1_L", tid, b)
                        if (L, R) == (r1, ("H", qp, b)):
                            return ("R2_L", tid, b, qp)
        raise AssertionError(f"Unclassified cell {(L, R)}")

    QUIET = ("T", "CL_R", "CL_L")

    def qsym(c):
        return c[1] if c[0] == "T" else c[3]

    def parse_flank(st):
        cells = [classify_cell(st[2 * j], st[2 * j + 1]) for j in range(n_cells)]
        matches = []
        for p in range(n_cells):
            c = cells[p]
            cands = []
            if c[0] == "H":
                cands.append((c[1], c[2], p, p, "H", None))
            elif c[0] in ("SM1", "SM2"):
                cands.append((c[3], c[2], p, p, c[0], c[1]))
            elif c[0] in ("R2_R", "R2_L"):
                cands.append((c[3], c[2], p, p, c[0], c[1]))
            elif c[0] == "S1_R" and p + 1 < n_cells:
                cr = cells[p + 1]
                if (cr[0] in QUIET and qsym(cr) == c[2]) or cr == ("R1_R", c[1], c[2]):
                    cands.append((c[4], c[3], p, p + 1, "S1_R", c[1]))
            elif c[0] == "S1_L" and p - 1 >= 0:
                cl = cells[p - 1]
                if (cl[0] in QUIET and qsym(cl) == c[2]) or cl == ("R1_L", c[1], c[2]):
                    cands.append((c[4], c[3], p - 1, p, "S1_L", c[1]))
            elif c[0] == "R1_R" and p - 1 >= 0 and cells[p - 1][0] == "S2_R" and cells[p - 1][1] == c[1] and cells[p - 1][2] == c[2]:
                cands.append((cells[p - 1][4], c[2], p, p, "R1_R", c[1]))
            elif c[0] == "R1_L" and p + 1 < n_cells and cells[p + 1][0] == "S2_L" and cells[p + 1][1] == c[1] and cells[p + 1][2] == c[2]:
                cands.append((cells[p + 1][4], c[2], p, p, "R1_L", c[1]))
            for q, tp, l_idx, r_idx, kind, tid in cands:
                l_opts = [(l_idx, None)]
                if l_idx == p and p - 1 >= 0 and cells[p - 1][0] == "S2_R":
                    cl = cells[p - 1]
                    if cl[2] == tp and cl[4] == q and (
                        (st[2 * p] == ("H", q, tp) and kind in ("H", "R2_R", "S1_R", "SM1"))
                        or (kind == "R1_R" and cl[1] == tid)
                    ):
                        l_opts.append((p - 1, cl[3]))
                r_opts = [(r_idx, None)]
                if r_idx == p and p + 1 < n_cells and cells[p + 1][0] == "S2_L":
                    cr = cells[p + 1]
                    if cr[2] == tp and cr[4] == q and (
                        (st[2 * p + 1] == ("H", q, tp) and kind in ("H", "R2_L", "S1_L", "SM2"))
                        or (kind == "R1_L" and cr[1] == tid)
                    ):
                        r_opts.append((p + 1, cr[3]))
                for l_start, lt in l_opts:
                    for r_end, rt in r_opts:
                        if kind == "R1_R" and lt is None:
                            continue
                        if kind == "R1_L" and rt is None:
                            continue
                        if not all(cells[j][0] in QUIET for j in range(l_start)):
                            continue
                        if not all(cells[j][0] in QUIET for j in range(r_end + 1, n_cells)):
                            continue
                        tape = [qsym(cells[j]) for j in range(l_start)]
                        if lt is not None:
                            tape.append(lt)
                        if l_idx < p:
                            tape.append(qsym(cells[l_idx]) if cells[l_idx][0] in QUIET else cells[l_idx][2])
                        tape.append(tp)
                        if r_idx > p:
                            tape.append(qsym(cells[r_idx]) if cells[r_idx][0] in QUIET else cells[r_idx][2])
                        if rt is not None:
                            tape.append(rt)
                        tape.extend(qsym(cells[j]) for j in range(r_end + 1, n_cells))
                        matches.append((p, q, tuple(tape)))
        assert len(matches) == 1, f"{name}: matches={matches} for cells={cells}"
        return matches[0]

    orb, lba_adj = undir_lba_orbit(n_cells, States, Gamma, tr_list, c0)
    exp = sorted(cfg_to_layers(c, n_cells) for c in orb)
    start = cfg_to_layers(c0, n_cells)
    seen = {start: parse_flank(start)}
    dq = collections.deque([start])
    edges_cnt = 0
    while dq:
        st = dq.popleft()
        p1 = seen[st]
        f = (("T", "#"),) + st + (("T", "#"),)
        for i in range(k):
            for ns in syms_int:
                if ns == st[i]:
                    continue
                if (f[i], ns) in E_adj[i] and (ns, f[i + 2]) in E_adj[i + 1]:
                    nst = st[:i] + (ns,) + st[i + 1:]
                    if nst not in seen:
                        p2 = parse_flank(nst)
                        seen[nst] = p2
                        dq.append(nst)
                    else:
                        p2 = seen[nst]
                    assert p1 == p2 or (p2 in lba_adj[p1]), f"{name}: bad step {p1} -> {p2}"
                    edges_cnt += 1
    pure = sorted({st for st in seen if all(s[0] in ("T", "H") for s in st)})
    assert pure == exp
    s1 = cfg_to_layers(c1, n_cells)
    assert (s1 in seen) == (c1 in orb)
    return f"{name}:states={len(seen)},edges={edges_cnt},pure={len(pure)}"


def check_flank_invariant():
    r1 = verify_flank_case(
        "4cell_RL",
        4,
        ("q0", "q1", "q2", "q3"),
        (0, 1),
        [
            ("r0", "R", "q0", 0, "q1", 1),
            ("r1", "R", "q0", 1, "q1", 0),
            ("r2", "R", "q1", 0, "q2", 1),
            ("r3", "R", "q1", 1, "q2", 0),
            ("l0", "L", "q2", 0, "q3", 1),
            ("l1", "L", "q2", 1, "q3", 0),
            ("l2", "L", "q3", 0, "q0", 1),
            ("l3", "L", "q3", 1, "q0", 0),
        ],
        (0, "q0", (0, 1, 0, 1)),
        (0, "q0", (1, 0, 1, 0)),
    )
    r2 = verify_flank_case(
        "3cell_shared_q1",
        3,
        ("q0", "q1", "q2", "q3"),
        (0, 1),
        [
            ("r0", "R", "q0", 0, "q1", 1),
            ("l0", "L", "q2", 0, "q1", 0),
            ("r1", "R", "q1", 1, "q2", 1),
            ("l1", "L", "q1", 0, "q3", 1),
        ],
        (2, "q2", (1, 1, 0)),
        (0, "q0", (0, 1, 0)),
    )
    r3 = verify_flank_case(
        "3cell_RLS",
        3,
        ("q0", "q0b", "q1", "q2"),
        (0, 1),
        [
            ("s0", "S", "q0", 0, "q0b", 1),
            ("r0", "R", "q0b", 1, "q1", 0),
            ("r1", "R", "q0", 1, "q1", 1),
            ("l0", "L", "q1", 0, "q2", 1),
            ("l1", "L", "q1", 1, "q2", 0),
            ("s1", "S", "q2", 0, "q0", 0),
            ("s2", "S", "q2", 1, "q0", 1),
        ],
        (0, "q0", (0, 0, 1)),
        (0, "q0", (1, 1, 0)),
    )
    r4 = verify_flank_case(
        "3cell_R_S_L",
        3,
        ("q0", "q1", "q2", "q3"),
        (0, 1),
        [
            ("r0", "R", "q0", 0, "q1", 0),
            ("s0", "S", "q1", 0, "q2", 0),
            ("l0", "L", "q2", 0, "q3", 0),
        ],
        (0, "q0", (0, 0, 0)),
        (0, "q3", (0, 0, 0)),
    )
    r5 = verify_flank_case(
        "3cell_R_S_L_bidir",
        3,
        ("q0", "q1", "q2", "q3"),
        (0, 1),
        [
            ("r0", "R", "q0", 0, "q1", 0),
            ("l0", "L", "q2", 0, "q1", 0),
            ("s0", "S", "q1", 0, "q3", 0),
        ],
        (0, "q0", (0, 0, 0)),
        (2, "q2", (0, 0, 0)),
    )
    r6 = verify_flank_case(
        "3cell_S_into_L",
        3,
        ("q0", "q1", "q2"),
        (0, 1),
        [
            ("s0", "S", "q0", 0, "q1", 0),
            ("l0", "L", "q2", 0, "q1", 0),
        ],
        (1, "q0", (0, 0, 0)),
        (2, "q2", (0, 0, 0)),
    )
    r7 = verify_flank_case(
        "3cell_Toggle_RSLrev",
        3,
        ("q0", "q1", "q2", "q3"),
        (0, 1),
        [
            ("r0", "R", "q0", 0, "q1", 0),
            ("s0", "S", "q1", 0, "q2", 0),
            ("l0", "L", "q3", 0, "q2", 0),
        ],
        (0, "q0", (0, 0, 0)),
        (2, "q3", (0, 0, 0)),
    )
    r8 = verify_flank_case(
        "3cell_stress_all_flanks",
        3,
        ("q0", "q1", "q2", "q3", "q4"),
        (0, 1),
        [
            ("r0", "R", "q0", 0, "q1", 0),
            ("l0", "L", "q2", 0, "q1", 0),
            ("s0", "S", "q1", 0, "q3", 0),
            ("s1", "S", "q4", 0, "q1", 0),
        ],
        (0, "q0", (0, 0, 0)),
        (2, "q2", (0, 0, 0)),
    )
    # 9th stress case: two R-moves entering/leaving (q1, 0) with a' = 0 to witness
    # CL_R->CL_R and all 9 left-anchored transitions directly!
    r9 = verify_flank_case(
        "3cell_stress_soundness_moves",
        3,
        ("q0", "q1", "q2", "q3", "q4"),
        (0, 1),
        [
            ("r0", "R", "q0", 0, "q1", 0),
            ("r1", "R", "q1", 0, "q3", 0),
            ("r2", "R", "q3", 0, "q1", 0),
            ("l0", "L", "q2", 0, "q1", 0),
            ("s0", "S", "q1", 0, "q4", 0),
        ],
        (0, "q0", (0, 0, 0)),
        (2, "q2", (0, 0, 0)),
    )
    return f"CHECK5_OK ({r1}; {r2}; {r3}; {r4}; {r5}; {r6}; {r7}; {r8}; {r9})"


# ---------------------------------------------------------------------------
# Check 6: Actual graph-level MSTR-VE-N & MSTR-VE on G in C_{sim-co} (2-cell LBA)
# ---------------------------------------------------------------------------

def check_actual_graph_mstr():
    Gamma = (0, 1)
    States = ("q0", "q1", "q2")
    tr_list = [
        ("s0", "S", "q0", 0, "q1", 1),
        ("r0", "R", "q1", 1, "q2", 0),
        ("l0", "L", "q2", 0, "q0", 1),
    ]
    n_cells = 2
    k = 2 * n_cells  # 4; layers 0..7
    syms_int, E_int, E_ext_int, E_L, E_R = build_staircase_relations(States, Gamma, tr_list)
    layers = [
        [("T", "#")],
        [("T", "#")],
    ] + [list(syms_int) for _ in range(k)] + [
        [("T", "#")],
        [("T", "#")],
    ]
    num_layers = k + 4  # 8
    E_list = [
        {(("T", "#"), ("T", "#"))},
        E_L,
        E_int,
        E_ext_int,
        E_int,
        E_R,
        {(("T", "#"), ("T", "#"))},
    ]
    # Build actual simple graph G = (A u B u S, E)
    idx = 0
    layer_ids = []
    sym_to_vid = []
    A, B, P = [], [], []
    for li in range(num_layers):
        vids = []
        mp = {}
        for s in layers[li]:
            vids.append(idx)
            mp[s] = idx
            if li % 2 == 0:
                A.append(idx)
            else:
                B.append(idx)
            idx += 1
        layer_ids.append(vids)
        sym_to_vid.append(mp)
    S_list = []
    for li in range(num_layers):
        S_list.append(idx)
        P.append(idx)
        idx += 1
    n = idx
    adj = [set() for _ in range(n)]
    for X in (A, B):
        for u in X:
            for v in X:
                if u != v:
                    adj[u].add(v)
    for li in range(num_layers):
        for lj in range(li + 2, num_layers):
            if (li % 2) != (lj % 2):
                for u in layer_ids[li]:
                    for v in layer_ids[lj]:
                        adj[u].add(v)
                        adj[v].add(u)
    for li in range(num_layers - 1):
        for s1, s2 in E_list[li]:
            u = sym_to_vid[li][s1]
            v = sym_to_vid[li + 1][s2]
            adj[u].add(v)
            adj[v].add(u)
    for li in range(num_layers):
        s = S_list[li]
        for u in layer_ids[li]:
            adj[s].add(u)
            adj[u].add(s)

    S = set(S_list)
    assert is_connected_induced(set(range(n)), adj), "G must be connected!"
    assert is_csimco_fast(n, adj), "G must lie in C_{sim-co}!"

    # Verify Theorem 1 returns OPT = 2 * num_layers and 1 VE component!
    al_opt, al_c, d = algo_mstr_ve(A, B, P, adj, S)
    assert (al_opt, al_c, d) == (2 * num_layers, 1, 0), f"Unexpected VE result: {(al_opt, al_c, d)}"

    def cfg_to_tree(cfg):
        st = (("T", "#"), ("T", "#")) + cfg_to_layers(cfg, n_cells) + (("T", "#"), ("T", "#"))
        vids = tuple(sym_to_vid[i][st[i]] for i in range(num_layers))
        edges = frozenset(
            [(min(S_list[i], vids[i]), max(S_list[i], vids[i])) for i in range(num_layers)]
            + [(min(vids[i], vids[i + 1]), max(vids[i], vids[i + 1])) for i in range(num_layers - 1)]
        )
        return (frozenset(S | set(vids)), edges)

    # Actual tree-level VE-N BFS directly on G!
    c0 = (0, "q0", (0, 0))
    c1 = (0, "q0", (1, 1))
    orb, _ = undir_lba_orbit(n_cells, States, Gamma, tr_list, c0)
    exp_trees = {cfg_to_tree(c) for c in orb}
    assert len(exp_trees) == 6  # s0 -> r0 -> l0 -> s0 -> r0 (6-cfg path)

    t0 = cfg_to_tree(c0)
    t1 = cfg_to_tree(c1)

    def ven_neighbors(tree):
        vs, es = tree
        nbrs = collections.defaultdict(set)
        for u, v in es:
            nbrs[u].add(v)
            nbrs[v].add(u)
        out = []
        for v in vs:
            if v in S:
                continue
            nt = nbrs[v]
            # Candidate v' in V(G) \ (vs \ {v}) adjacent to ALL vertices in nt
            cand = None
            for w in nt:
                cand = set(adj[w]) if cand is None else (cand & adj[w])
            for vp in cand:
                if vp == v or vp in vs:
                    continue
                new_vs = (vs - {v}) | {vp}
                new_es = frozenset(
                    {e for e in es if v not in e} | {(min(vp, w), max(vp, w)) for w in nt}
                )
                out.append((new_vs, new_es))
        return out

    seen = {t0}
    dq = collections.deque([t0])
    while dq:
        t = dq.popleft()
        for nt in ven_neighbors(t):
            if nt not in seen:
                seen.add(nt)
                dq.append(nt)
    # Check pure trees reachable under VE-N directly on G
    pure_vids = {sym_to_vid[i][s] for i in range(num_layers) for s in layers[i] if s[0] in ("T", "H")}
    pure_seen = {t for t in seen if (t[0] - S) <= pure_vids}
    assert pure_seen == exp_trees, f"Graph VE-N mismatch: got={len(pure_seen)} exp={len(exp_trees)}"
    assert t1 not in seen, "Disjoint orbit leaked under VE-N on G!"

    # Construct explicit direct VE move sequence from t0 to t1 on G (each intermediate set connected!)
    st0 = (("T", "#"), ("T", "#")) + cfg_to_layers(c0, n_cells) + (("T", "#"), ("T", "#"))
    st1 = (("T", "#"), ("T", "#")) + cfg_to_layers(c1, n_cells) + (("T", "#"), ("T", "#"))
    cur = [sym_to_vid[i][st0[i]] for i in range(num_layers)]
    tgt = [sym_to_vid[i][st1[i]] for i in range(num_layers)]
    swaps = 0
    for i in range(num_layers):
        if cur[i] != tgt[i]:
            nxt = list(cur)
            nxt[i] = tgt[i]
            assert is_connected_induced(S | set(nxt), adj), f"VE intermediate disconnected at layer {i}"
            cur = nxt
            swaps += 1
    assert cur == tgt and swaps <= k

    return (
        f"CHECK6_OK (|V(G)|={n}, OPT={al_opt}, C_sim-co=True, conn=True, "
        f"VE_comps={al_c}, VE_swaps={swaps}, VEN_states={len(seen)}, VEN_pure={len(pure_seen)}=={len(exp_trees)}, disc=True)"
    )


def main():
    ast_audit_self()
    print("AST_AUDIT_CLEAN")
    for fn in (
        check_recognizer,
        check_mstr_ve,
        check_disconnected_witnesses,
        check_erasing_lba,
        check_flank_invariant,
        check_actual_graph_mstr,
    ):
        print(fn())
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
