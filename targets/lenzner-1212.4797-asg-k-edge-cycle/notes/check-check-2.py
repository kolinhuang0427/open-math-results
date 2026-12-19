"""Independent blind zero-float verifier for targets/lenzner-1212.4797-asg-k-edge-cycle/.

Written BLIND to verify.py, strictly from arXiv:1212.4797v2 and PROOF.md.
Zero floats anywhere.
"""

from collections import deque
import sys

failures = []


def check(cond, msg):
    if not cond:
        failures.append(msg)
        print(f"FAIL: {msg}")


def bfs_dists(verts, adj, src):
    dist = {src: 0}
    dq = deque([src])
    while dq:
        u = dq.popleft()
        du = dist[u]
        for w in adj[u]:
            if w not in dist:
                dist[w] = du + 1
                dq.append(w)
    return dist


def build_undir(verts, owned):
    adj = {v: set() for v in verts}
    for u, targets in owned.items():
        for w in targets:
            check(u != w, f"self-loop {u}")
            check(w not in adj[u], f"parallel edge {u}-{w}")
            adj[u].add(w)
            adj[w].add(u)
    return adj


def make_sum_base(state):
    verts = ([f"a{i}" for i in range(1, 6)] + [f"b{i}" for i in range(1, 4)] +
             [f"c{i}" for i in range(1, 9)] + [f"d{i}" for i in range(1, 5)])
    check(len(verts) == 20, "Sum base != 20 verts")
    owned = {v: set() for v in verts}
    for a, b in [("a5", "a4"), ("a4", "a3"), ("a3", "a2"), ("a2", "a1"),
                 ("c1", "b1"), ("d1", "b3"), ("b3", "b2"), ("b2", "b1")]:
        owned[a].add(b)
    for j in range(2, 9): owned[f"c{j}"].add("c1")
    for j in range(2, 5): owned[f"d{j}"].add("d1")
    mov = {
        1: ("b1", "d1"),
        2: ("c1", "d1"),
        3: ("c1", "a4"),
        4: ("b1", "a4"),
    }
    owned["a1"].add(mov[state][0])
    owned["b1"].add(mov[state][1])
    mover = {1: "a1", 2: "b1", 3: "a1", 4: "b1"}[state]
    tgt = {1: "c1", 2: "a4", 3: "b1", 4: "d1"}[state]
    return verts, owned, mover, tgt


def make_max_base(state):
    verts = ([f"a{i}" for i in range(1, 7)] + [f"b{i}" for i in range(1, 5)] +
             ["c1"] + [f"d{i}" for i in range(1, 4)] + [f"e{i}" for i in range(1, 7)])
    check(len(verts) == 20, "Max base != 20 verts")
    owned = {v: set() for v in verts}
    for a, b in [("a6", "a5"), ("a5", "a4"), ("a4", "a3"), ("a3", "a2"), ("a2", "a1"),
                 ("e6", "e5"), ("e5", "e4"), ("e4", "e3"), ("e3", "e2"), ("e2", "e1"), ("e1", "d1"),
                 ("d3", "d2"), ("d2", "d1"), ("d1", "c1"), ("c1", "b1"),
                 ("b4", "b3"), ("b3", "b2"), ("b2", "b1")]:
        owned[a].add(b)
    mov = {
        1: ("e1", "a1"),
        2: ("e5", "a1"),
        3: ("e5", "a3"),
        4: ("e1", "a3"),
    }
    owned["a1"].add(mov[state][0])
    owned["b1"].add(mov[state][1])
    mover = {1: "a1", 2: "b1", 3: "a1", 4: "b1"}[state]
    tgt = {1: "e5", 2: "a3", 3: "e1", 4: "a1"}[state]
    return verts, owned, mover, tgt


def lift_k(verts0, owned0, k):
    s = 2 * k + 1
    verts = list(verts0)
    owned = {v: set(owned0[v]) for v in verts0}
    if k >= 2:
        for v in verts0:
            for j in range(1, k):
                h_nodes = [(v, j, r) for r in range(s)]
                verts.extend(h_nodes)
                for hn in h_nodes:
                    owned[hn] = set()
                for r in range(s):
                    for t in range(1, k + 1):
                        owned[(v, j, r)].add((v, j, (r + t) % s))
                owned[v].add((v, j, 0))
    # Verify uniform ownership == k and simple loopless connected
    for v in verts:
        check(len(owned[v]) == k, f"node {v} owns {len(owned[v])} != {k}")
    adj = build_undir(verts, owned)
    d0 = bfs_dists(verts, adj, verts[0])
    check(len(d0) == len(verts), "lifted graph disconnected")
    check(len(verts) == len(verts0) * (1 + (k - 1) * s), "lifted vertex count mismatch")
    return verts, owned, adj


def check_family(name, maker, is_sum):
    print(f"[{'1' if is_sum else '2'}] Checking {name} base + universal all-k>=2 Lemma 1 + actual Lift_k for k=1,2,3...")
    min_coeffs = []
    for st in range(1, 5):
        verts, owned, u, w_star = maker(st)
        check(all(len(owned[v]) == 1 for v in verts), f"{name} st={st}: not 1-edge")
        adj = build_undir(verts, owned)
        d_cur = bfs_dists(verts, adj, u)
        check(len(d_cur) == len(verts), f"{name} st={st}: base disconnected")
        cur_val = sum(d_cur.values()) if is_sum else max(d_cur.values())

        # Remove e_u
        e_u = next(iter(owned[u]))
        owned_rem = {v: set(owned[v]) for v in verts}
        owned_rem[u].remove(e_u)
        adj_rem = build_undir(verts, owned_rem)
        d_rem_u = bfs_dists(verts, adj_rem, u)

        # Check all admissible base targets
        adm = [w for w in verts if w != u and w not in adj[u]]
        best_val = None
        w_val = None
        d_mv = None
        for w in adm:
            adj_t = {v: set(adj_rem[v]) for v in verts}
            adj_t[u].add(w); adj_t[w].add(u)
            dt = bfs_dists(verts, adj_t, u)
            if len(dt) < len(verts):
                continue
            val = sum(dt.values()) if is_sum else max(dt.values())
            if best_val is None or val < best_val:
                best_val = val
            if w == w_star:
                w_val = val
                d_mv = dt
        check(w_val is not None and w_val < cur_val and w_val == best_val,
              f"{name} st={st}: w*={w_star} not BR! cur={cur_val}, w_val={w_val}, best={best_val}")
        # Check next state matches swapping e_u -> w_star
        _, owned_nxt, _, _ = maker((st % 4) + 1)
        owned_after = {v: set(owned_rem[v]) for v in verts}
        owned_after[u].add(w_star)
        check(owned_after == owned_nxt, f"{name} st={st}: next state mismatch!")

        # Check Lemma 1(2) (same base vertex u)
        if len(d_rem_u) == len(verts):
            if is_sum:
                check(sum(d_rem_u.values()) - w_val >= 1, f"{name} st={st}: L1(2) fail")
            else:
                check(max(d_rem_u.values()) >= w_val, f"{name} st={st}: L1(2) fail")

        # Check Lemma 1(3) universally for ALL k >= 2 via exact integer coefficients (3') or (4)!
        c2_min = c1_min = c0_min = None
        dmax_min = None
        for v in verts:
            if v == u:
                continue
            d_rem_v = bfs_dists(verts, adj_rem, v)
            # If u and v are in different components of G_0 - e_u, wait: u reconnecting to v gives finite d_lb!
            d_lb = {}
            all_reach = True
            for y in verts:
                du = d_rem_u.get(y)
                dv = d_rem_v.get(y)
                dv2 = None if dv is None else dv + 2
                if du is None and dv2 is None:
                    all_reach = False
                    break
                elif du is None:
                    d_lb[y] = dv2
                elif dv2 is None:
                    d_lb[y] = du
                else:
                    d_lb[y] = min(du, dv2)
            if not all_reach:
                continue  # cost = +infinity!
            if is_sum:
                Av = sum(d_lb[y] - d_mv[y] for y in verts if y != v)
                Bv = d_lb[v] - d_mv[v]
                Cv = d_mv[v]
                c2 = 2 * (Av + Bv)
                c1 = 7 * Av + 5 * Bv - 2 * Cv
                c0 = 6 * Av + Bv - 5 * Cv
                check(c2 >= 0 and c1 >= 0 and c0 >= 0,
                      f"{name} st={st}, v={v}: negative coeff {(c2, c1, c0)}")
                c2_min = c2 if c2_min is None else min(c2_min, c2)
                c1_min = c1 if c1_min is None else min(c1_min, c1)
                c0_min = c0 if c0_min is None else min(c0_min, c0)
            else:
                dm = max(d_lb[y] for y in verts if y != v)
                check(dm >= w_val, f"{name} st={st}, v={v}: max lb {dm} < {w_val}")
                dmax_min = dm if dmax_min is None else min(dmax_min, dm)

        # Direct end-to-end BFS check on actual Lift_k(G_0) for k = 1, 2, 3!
        for k in (1, 2, 3):
            lv, lowned, ladj = lift_k(verts, owned, k)
            ld_cur = bfs_dists(lv, ladj, u)
            lcur = sum(ld_cur.values()) if is_sum else max(ld_cur.values())
            # Exact cost of target w_star
            ladj_t = {x: set(ladj[x]) for x in lv}
            ladj_t[u].remove(e_u); ladj_t[e_u].remove(u)
            ladj_t[u].add(w_star); ladj_t[w_star].add(u)
            ld_t = bfs_dists(lv, ladj_t, u)
            ltgt = sum(ld_t.values()) if is_sum else max(ld_t.values())
            check(ltgt < lcur, f"{name} st={st}, k={k}: not improving")
            # Check ALL k owned edges of u and ALL admissible targets (by clique symmetry,
            # test h_{v,j,0} AND h_{v,j,1} for every v and j=1, plus all V_0 targets!)
            for eu in sorted(lowned[u], key=str):
                # Test targets: all V_0 + rep clique nodes
                cand_ws = [w for w in verts if w != u and w not in ladj[u]]
                if k >= 2:
                    for v in verts:
                        for r in (0, 1):
                            wn = (v, 1, r)
                            if wn not in ladj[u]:
                                cand_ws.append(wn)
                for w in cand_ws:
                    ladj_x = {x: set(ladj[x]) for x in lv}
                    ladj_x[u].remove(eu); ladj_x[eu].remove(u)
                    ladj_x[u].add(w); ladj_x[w].add(u)
                    ld_x = bfs_dists(lv, ladj_x, u)
                    if len(ld_x) < len(lv):
                        continue
                    lx = sum(ld_x.values()) if is_sum else max(ld_x.values())
                    check(lx >= ltgt, f"{name} st={st}, k={k}: swap {eu}->{w} beats target! {lx} < {ltgt}")

        if is_sum:
            print(f"    st={st}: {cur_val}->{w_val}, min (c2,c1,c0)={(c2_min, c1_min, c0_min)}")
        else:
            print(f"    st={st}: {cur_val}->{w_val}, min max_d_lb={dmax_min}")


check_family("Sum-ASG", make_sum_base, True)
check_family("Max-ASG", make_max_base, False)

# Also verify (3') algebraic expansion for k = 2..10
for k in range(2, 11):
    s = 2 * k + 1
    M = 1 + (k - 1) * s
    t = k - 2
    for Av, Bv, Cv in [(5, 1, 2), (3, -1, 4), (10, 0, 1)]:
        lhs = M * Av + (1 + (k - 2) * s) * Bv - s * Cv
        rhs = 2 * (Av + Bv) * t * t + (7 * Av + 5 * Bv - 2 * Cv) * t + (6 * Av + Bv - 5 * Cv)
        check(lhs == rhs, "(3') identity fail")

print()
if failures:
    print(f"OVERALL: FAIL ({len(failures)} failures)")
    sys.exit(1)
else:
    print("OVERALL: PASS (0 failures, zero floats)")
