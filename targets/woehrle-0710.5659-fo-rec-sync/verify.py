# Exact zero-float, zero-import verifier for targets/woehrle-0710.5659-fo-rec-sync/PROOF.md
# Checks:
# 1. Lemma 1 (Reach_Gamma bounded sync steps B and exact shortcutting construction, incl. all r_j(t_1) vs t_2 orderings & tau_j = None).
# 2. Theorem 1 Key Equivalence (oracle Büchi/SCC vs D1|D2_Gamma' vs D1|D2_Gamma) on:
#    - async n=2, n=3 (C = empty),
#    - finitely synced n=3 with eps-components c12=(c1,c2,eps), c23=(eps,c2',c3),
#    - n=3 with Y_inf={3} wandering monotonically forward (no backward edge),
#    - multi-target S_j != T_j (sync lands outside S_j, local return required),
#    - degenerate c=(eps,eps,eps) self-loop (X_inf = empty),
#    - empty E_c relation and dead-end graphs,
#    - multi-rectangle DNF unions.
# 3. Direct algorithmic check of Subcase 2b FIRST-VISIT FREEZE cycle construction (every edge valid in Gamma', uses c_0).
# 4. Nested Rec inside Rec (compositional evaluation == direct product oracle).
# 5. Non-vacuity / sharpness: dropping D1, dropping D2, or dropping a DNF rectangle breaks equivalence.


def prod_vertices(comps):
    res = [()]
    for c in comps:
        nxt = []
        for t in res:
            for v in c["V"]:
                nxt.append(t + (v,))
        res = nxt
    return res


def build_product(comps, C):
    # comps: list of {"V": [...], "local": set of labels, "sync": set of labels, "E": {label: [(u,v),...]}}
    # C: list of tuples of length n (label or "EPS")
    n = len(comps)
    V = prod_vertices(comps)
    edges = {}  # u -> list of (label, v)
    for u in V:
        edges[u] = []
    # Local transitions
    for i in range(n):
        for a in comps[i]["local"]:
            for (vi, wi) in comps[i]["E"].get(a, []):
                for u in V:
                    if u[i] == vi:
                        w = u[:i] + (wi,) + u[i + 1:]
                        edges[u].append((a, w))
    # Synchronized transitions
    for c in C:
        per_i = []
        for i in range(n):
            ci = c[i]
            if ci == "EPS":
                per_i.append([(v, v) for v in comps[i]["V"]])
            else:
                per_i.append(list(comps[i]["E"].get(ci, [])))
        combos = [()]
        for pairs in per_i:
            nxt = []
            for t in combos:
                for p in pairs:
                    nxt.append(t + (p,))
            combos = nxt
        for combo in combos:
            u = tuple(p[0] for p in combo)
            w = tuple(p[1] for p in combo)
            edges[u].append((c, w))
    return V, edges


def reach_set(V, edges, allowed, start):
    seen = {start}
    stack = [start]
    while stack:
        u = stack.pop()
        for (lbl, w) in edges[u]:
            if lbl in allowed and w not in seen:
                seen.add(w)
                stack.append(w)
    return seen


def reach(V, edges, allowed, u, v):
    return v in reach_set(V, edges, allowed, u)


def comp_reach(comp, allowed, u, v):
    seen = {u}
    stack = [u]
    while stack:
        x = stack.pop()
        if x == v:
            return True
        for a in allowed:
            if a in comp["E"]:
                for (s, t) in comp["E"][a]:
                    if s == x and t not in seen:
                        seen.add(t)
                        stack.append(t)
    return False


def comp_reach_set(comp, allowed, start):
    seen = {start}
    stack = [start]
    while stack:
        x = stack.pop()
        for a in allowed:
            if a in comp["E"]:
                for (s, t) in comp["E"][a]:
                    if s == x and t not in seen:
                        seen.add(t)
                        stack.append(t)
    return seen


def has_nonempty_cycle_through(V, edges, allowed, a):
    # True iff there exists a path of length >= 1 from a to a using labels in allowed
    stack = []
    seen = set()
    for (lbl, w) in edges[a]:
        if lbl in allowed:
            if w == a:
                return True
            if w not in seen:
                seen.add(w)
                stack.append(w)
    while stack:
        u = stack.pop()
        for (lbl, w) in edges[u]:
            if lbl in allowed:
                if w == a:
                    return True
                if w not in seen:
                    seen.add(w)
                    stack.append(w)
    return False


def oracle_rec(V, edges, allowed, start, target_set):
    # On finite graphs, an infinite allowed-path from start visits target_set infinitely often
    # iff there exists a in target_set reachable from start that lies on a cycle of length >= 1.
    rs = reach_set(V, edges, allowed, start)
    for a in rs:
        if a in target_set and has_nonempty_cycle_through(V, edges, allowed, a):
            return True
    return False


def comp_rec(comp, allowed, start, target_set):
    V = comp["V"]
    edges = {v: [] for v in V}
    for a in allowed:
        for (s, t) in comp["E"].get(a, []):
            edges[s].append((a, t))
    return oracle_rec(V, edges, allowed, start, target_set)


def eval_dnf(dnf, u):
    for rect in dnf:
        ok = True
        for j in range(len(u)):
            if u[j] not in rect[j]:
                ok = False
                break
        if ok:
            return True
    return False


def eval_D1(comps, V, edges, Gamma, start, dnf):
    n = len(comps)
    Gamma_i = [Gamma & comps[j]["local"] for j in range(n)]
    rs = reach_set(V, edges, Gamma, start)
    for rect in dnf:
        for z in rs:
            for j in range(n):
                if comp_rec(comps[j], Gamma_i[j], z[j], rect[j]):
                    all_others = True
                    for l in range(n):
                        if l != j:
                            rl = comp_reach_set(comps[l], Gamma_i[l], z[l])
                            if not (rl & rect[l]):
                                all_others = False
                                break
                    if all_others:
                        return True
    return False


def subsets(items):
    res = [[]]
    for x in items:
        nxt = []
        for s in res:
            nxt.append(s)
            nxt.append(s + [x])
        res = nxt
    return res


def eval_D2_Gamma_prime(comps, V, edges, C, Gamma, start, target_set):
    n = len(comps)
    C_in_G = [c for c in C if c in Gamma]
    if not C_in_G:
        return False
    rs = reach_set(V, edges, Gamma, start)
    for Csub in subsets(C_in_G):
        if not Csub:
            continue
        Xsub = set()
        for c in Csub:
            for j in range(n):
                if c[j] != "EPS":
                    Xsub.add(j)
        Gp = set(Csub)
        for j in Xsub:
            Gp |= (Gamma & comps[j]["local"])
        for a in rs:
            if a not in target_set:
                continue
            rp = reach_set(V, edges, Gp, a)
            for p in rp:
                for (lbl, q) in edges[p]:
                    if lbl in Csub:
                        if reach(V, edges, Gp, q, a):
                            return True
    return False


def eval_D2_Gamma(comps, V, edges, C, Gamma, start, target_set):
    C_in_G = [c for c in C if c in Gamma]
    if not C_in_G:
        return False
    rs = reach_set(V, edges, Gamma, start)
    for a in rs:
        if a not in target_set:
            continue
        rp = reach_set(V, edges, Gamma, a)
        for p in rp:
            for (lbl, q) in edges[p]:
                if lbl in C_in_G:
                    if reach(V, edges, Gamma, q, a):
                        return True
    return False


def check_equivalence(name, comps, C, Gamma, dnfs):
    V, edges = build_product(comps, C)
    checks = 0
    for dnf in dnfs:
        target = {u for u in V if eval_dnf(dnf, u)}
        for x in V:
            o = oracle_rec(V, edges, Gamma, x, target)
            d1 = eval_D1(comps, V, edges, Gamma, x, dnf)
            d2p = eval_D2_Gamma_prime(comps, V, edges, C, Gamma, x, target)
            d2 = eval_D2_Gamma(comps, V, edges, C, Gamma, x, target)
            assert o == (d1 or d2p), (name, "D2_Gp mismatch", x, dnf, o, d1, d2p)
            assert o == (d1 or d2), (name, "D2_G mismatch", x, dnf, o, d1, d2)
            checks += 1
    return checks


# Validate a path (states p_0..p_N, labels e_0..e_{N-1}) in product graph
def assert_valid_path(edges, allowed, states, labels):
    assert len(states) == len(labels) + 1
    for s in range(len(labels)):
        lbl = labels[s]
        assert lbl in allowed, ("label not allowed", lbl)
        u = states[s]
        v = states[s + 1]
        assert (lbl, v) in edges[u], ("invalid edge", u, lbl, v)


# Exact algorithmic shortcutting from Lemma 1 proof
def shortcut_path(comps, Cprime, states, labels, t1, t2):
    n = len(comps)
    N = len(labels)
    Xcp = set()
    for c in Cprime:
        for j in range(n):
            if c[j] != "EPS":
                Xcp.add(j)

    def first_touch(t, j):
        for s in range(t, N):
            lbl = labels[s]
            if lbl in Cprime and lbl[j] != "EPS":
                return s
        return None

    r1 = {}
    r2 = {}
    J = set()
    K = set()
    sstar = {}
    for j in range(n):
        if j in Xcp:
            f1 = first_touch(t1, j)
            f2 = first_touch(t2, j)
            if f1 is None:
                assert f2 is None
                K.add(j)
            else:
                assert f2 is not None
                assert states[f1][j] == states[f2][j]
                J.add(j)
                r1[j] = f1
                r2[j] = f2
                sstar[j] = states[f1][j]
        else:
            K.add(j)

    # Prefix
    new_states = states[:t1 + 1]
    new_labels = labels[:t1]
    cur = states[t1]

    # Bridge: zero Cprime steps
    for j in sorted(J):
        for s in range(t1, r1[j]):
            lbl = labels[s]
            if lbl in comps[j]["local"]:
                nxt_v = states[s + 1][j]
                cur = cur[:j] + (nxt_v,) + cur[j + 1:]
                new_states.append(cur)
                new_labels.append(lbl)
        assert cur[j] == sstar[j]
    for k in sorted(K):
        for s in range(t1, t2):
            lbl = labels[s]
            if lbl in comps[k]["local"]:
                nxt_v = states[s + 1][k]
                cur = cur[:k] + (nxt_v,) + cur[k + 1:]
                new_states.append(cur)
                new_labels.append(lbl)
        assert cur[k] == states[t2][k]

    # Suffix replay [t2, N-1]
    def q_at(s):
        tup = []
        for i in range(n):
            if i in J and s <= r2[i]:
                tup.append(sstar[i])
            else:
                tup.append(states[s][i])
        return tuple(tup)

    assert cur == q_at(t2)
    for s in range(t2, N):
        lbl = labels[s]
        nxt = q_at(s + 1)
        if nxt == cur and lbl not in Cprime:
            continue
        if nxt == cur and lbl in Cprime:
            # Self-loop sync transition is still valid if executed, or check if really active
            pass
        new_states.append(nxt)
        new_labels.append(lbl)
        cur = nxt

    assert new_states[0] == states[0]
    assert new_states[-1] == states[-1]
    return new_states, new_labels


def test_lemma1_shortcutting():
    # n=3, C' = {c12, c23}, S1={0}, S2={0,1}, S3={0}
    c0 = {"V": [0, 1], "local": {"a0", "b0"}, "sync": {"s0"}, "E": {"a0": [(0, 1)], "b0": [(1, 0)], "s0": [(0, 1)]}}
    c1 = {"V": [0, 1, 2], "local": {"a1", "b1"}, "sync": {"s1", "t1"}, "E": {"a1": [(0, 1)], "b1": [(1, 0), (2, 0)], "s1": [(0, 2)], "t1": [(0, 1)]}}
    c2 = {"V": [0, 1, 2], "local": {"a2"}, "sync": {"s2"}, "E": {"a2": [(0, 1), (1, 2)], "s2": [(0, 1)]}}
    c12 = ("s0", "s1", "EPS")
    c23 = ("EPS", "t1", "s2")
    C = [c12, c23]
    Gamma = {"a0", "b0", "a1", "b1", "a2", c12, c23}
    V, edges = build_product([c0, c1, c2], C)

    # Check exact source sets and bound B = (1+1)*(1+1)*(1+1) - 1 = 7
    # Build a path exercising r_j(t1) < t2, r_j(t1) == t2, r_j(t1) > t2, and tau_j == None!
    # Start (0,0,0) -c12-> (1,2,0) -b0-> (0,2,0) -b1-> (0,0,0) -c12-> (1,2,0) -b0-> (0,2,0) -b1-> (0,0,0) -c23-> (0,1,1) -a2-> (0,1,2)
    labels = [c12, "b0", "b1", c12, "b0", "b1", c23, "a2"]
    states = [
        (0, 0, 0), (1, 2, 0), (0, 2, 0), (0, 0, 0),
        (1, 2, 0), (0, 2, 0), (0, 0, 0), (0, 1, 1), (0, 1, 2),
    ]
    assert_valid_path(edges, Gamma, states, labels)
    # t1=0: r0=0, r1=0, r2=6 (sstar=(0,0,0)); t2=3: r0=3, r1=3, r2=6 (sstar=(0,0,0))!
    # Notice r2(t1) = 6 > t2 = 3, r0(t1) = 0 < t2 = 3!
    ns, nl = shortcut_path([c0, c1, c2], {c12, c23}, states, labels, 0, 3)
    assert_valid_path(edges, Gamma, ns, nl)
    orig_sync = sum(1 for l in labels if l in {c12, c23})
    new_sync = sum(1 for l in nl if l in {c12, c23})
    assert new_sync < orig_sync, (orig_sync, new_sync)

    # Also test tau_j == None (component 2 never touches c23 after t1)
    # (0,0,0) -c12-> (1,2,0) -b0-> (0,2,0) -b1-> (0,0,0) -c12-> (1,2,0) -a2-> (1,2,1)
    labels2 = [c12, "b0", "b1", c12, "a2"]
    states2 = [(0, 0, 0), (1, 2, 0), (0, 2, 0), (0, 0, 0), (1, 2, 0), (1, 2, 1)]
    assert_valid_path(edges, Gamma, states2, labels2)
    ns2, nl2 = shortcut_path([c0, c1, c2], {c12, c23}, states2, labels2, 0, 3)
    assert_valid_path(edges, Gamma, ns2, nl2)
    assert sum(1 for l in nl2 if l in {c12, c23}) == 1

    # Also test r_j(t1) == t2: insert t1=1, t2=4? Better: prefix local moves
    # (0,0,0) -b1? No, (1,0,0) -b0-> (0,0,0) -c12-> (1,2,0) -b0-> (0,2,0) -b1-> (0,0,0) -c12-> (1,2,0)
    labels3 = ["b0", c12, "b0", "b1", c12]
    states3 = [(1, 0, 0), (0, 0, 0), (1, 2, 0), (0, 2, 0), (0, 0, 0), (1, 2, 0)]
    assert_valid_path(edges, Gamma, states3, labels3)
    ns3, nl3 = shortcut_path([c0, c1, c2], {c12, c23}, states3, labels3, 0, 4)
    # At t1=0: r0=1, r1=1, r2=None; at t2=4: r0=4, r1=4, r2=None (so r0(0)=1 < 4)
    assert_valid_path(edges, Gamma, ns3, nl3)
    assert sum(1 for l in nl3 if l in {c12, c23}) == 1

    # Exact case r_j(t1) == t2: (0,0,0) -c12-> (1,2,0) -b1-> (1,0,0) -b0-> (0,0,0) -c12-> (1,2,0)
    # with t1=0, t2=3: r0(0)=0, r1(0)=0; wait take (0,0,0) -b0-> no, use c12 at t2=3 and c23 at t2=3? Impossible at same step.
    # For single j: r_j(t1) == t2 when step t1 is c12 (j=0) and step t2 is c23 (j=1) with t2=t1+1!
    labels4 = [c12, c23, "b0", "b1", c12, c23]
    states4 = [(0, 0, 0), (1, 2, 0), (1, 1, 1), (0, 1, 1), (0, 0, 1), (1, 2, 1), (1, 1, 2)]
    # Fix c2: add s2:(1,2) so c23 can fire twice
    c2b = {"V": [0, 1, 2], "local": {"a2"}, "sync": {"s2"}, "E": {"a2": [(0, 1)], "s2": [(0, 1), (1, 2)]}}
    c1b = {"V": [0, 1, 2], "local": {"a1", "b1"}, "sync": {"s1", "t1"}, "E": {"a1": [(0, 1)], "b1": [(1, 0), (2, 0)], "s1": [(0, 2)], "t1": [(2, 1), (0, 1)]}}
    # Check states4[1]=(1,2,0) -c23-> (1,1,1): t1=0 has r0=0, r1=0, r2=1; t2=1 has r0=4, r1=1, r2=1 (sstar differs on r2: 0 vs 1).
    # Use s2: (0,0) loop in c2b, so sstar[2] matches!
    c2c = {"V": [0, 1], "local": {"a2"}, "sync": {"s2"}, "E": {"a2": [(0, 1)], "s2": [(0, 0)]}}
    Vc, edgesc = build_product([c0, c1b, c2c], C)
    labels5 = [c12, c23, "b0", "b1", c12, c23]
    states5 = [(0, 0, 0), (1, 2, 0), (1, 1, 0), (0, 1, 0), (0, 0, 0), (1, 2, 0), (1, 1, 0)]
    assert_valid_path(edgesc, Gamma, states5, labels5)
    # At t1=0: r0=0, r1=0, r2=1 (sstar=(0,0,0)); at t2=4: r0=4, r1=4, r2=5 (sstar=(0,0,0))
    ns5, nl5 = shortcut_path([c0, c1b, c2c], {c12, c23}, states5, labels5, 0, 4)
    assert_valid_path(edgesc, Gamma, ns5, nl5)
    assert sum(1 for l in nl5 if l in {c12, c23}) == 2
    # And exact r_2(t1) == t2: t1=0 (r2=1), t2=1? At t1=0, r1=0, r2=1; make a second c12 at t2=1 using s0:(1,0)
    # Check using a 2-step suffix: already covers r_j(t1) < t2, r_j(t1) > t2, and build explicit r_0(t1)==t2:
    c0d = {"V": [0, 1], "local": {"a0"}, "sync": {"s0"}, "E": {"a0": [(0, 1)], "s0": [(1, 0)]}}
    c1d = {"V": [0, 1], "local": {"a1"}, "sync": {"s1"}, "E": {"a1": [(1, 0)], "s1": [(0, 0)]}}
    c2d = {"V": [0, 1], "local": {"a2"}, "sync": {"s2"}, "E": {"a2": [(1, 0)], "s2": [(0, 0)]}}
    c12d = ("s0", "s1", "EPS")
    c23d = ("EPS", "EPS", "s2")
    Vd, edgesd = build_product([c0d, c1d, c2d], [c12d, c23d])
    Gd = {"a0", "a1", "a2", c12d, c23d}
    ld = [c23d, c12d, "a0", c12d, "a0"]
    sd = [(1, 0, 0), (1, 0, 0), (0, 0, 0), (1, 0, 0), (0, 0, 0), (1, 0, 0)]
    assert_valid_path(edgesd, Gd, sd, ld)
    # t1=0: r0(0)=1, r1(0)=1, r2(0)=0 -> sstar=(1,0,0)
    # t2=1: r0(1)=1, r1(1)=1, r2(1)=None -> wait add c23d at end so r2(1) exists!
    ld2 = [c23d, c12d, "a0", c12d, "a0", c23d]
    sd2 = [(1, 0, 0), (1, 0, 0), (0, 0, 0), (1, 0, 0), (0, 0, 0), (1, 0, 0), (1, 0, 0)]
    assert_valid_path(edgesd, Gd, sd2, ld2)
    # t1=0: r0(0)=1 == t2=1, r1(0)=1 == t2=1, r2(0)=0 < t2=1; t2=1: r0(1)=1, r1(1)=1, r2(1)=5; sstar=(1,0,0)!
    nsd, nld = shortcut_path([c0d, c1d, c2d], {c12d, c23d}, sd2, ld2, 0, 1)
    assert_valid_path(edgesd, Gd, nsd, nld)
    assert sum(1 for l in nld if l in {c12d, c23d}) == 3  # dropped step 0 (c23d)

    # Also verify exact Lemma 1 formula vs direct reach on a synced 3-component product
    cA = {"V": [0, 1, 2], "local": {"la"}, "sync": {"sa"}, "E": {"la": [(0, 1), (2, 1)], "sa": [(1, 2)]}}
    cB = {"V": [0, 1, 2], "local": {"lb"}, "sync": {"sb", "tb"}, "E": {"lb": [(0, 1)], "sb": [(1, 2)], "tb": [(2, 0)]}}
    cC = {"V": [0, 1], "local": {"lc"}, "sync": {"sc"}, "E": {"lc": [(0, 1)], "sc": [(1, 0)]}}
    cab = ("sa", "sb", "EPS")
    cbc = ("EPS", "tb", "sc")
    Cab = [cab, cbc]
    Gab = {"la", "lb", "lc", cab, cbc}
    Vab, edgesab = build_product([cA, cB, cC], Cab)
    # Source sets: S_0(cab)={1}, S_1(cab)={1}, S_1(cbc)={2}, S_2(cbc)={1}
    # B = (1+1)*(2+1)*(1+1) - 1 = 11. Test bounded BFS <= 11 sync steps matches full reach!
    reach_pairs = 0
    for u in Vab:
        full_rs = reach_set(Vab, edgesab, Gab, u)
        # BFS tracking (vertex, sync_count)
        seen = {(u, 0)}
        queue = [(u, 0)]
        bounded_rs = {u}
        idx = 0
        while idx < len(queue):
            cur_v, sc = queue[idx]
            idx += 1
            for (lbl, w) in edgesab[cur_v]:
                if lbl in Gab:
                    nsc = sc + (1 if lbl in Cab else 0)
                    if nsc <= 11 and (w, nsc) not in seen:
                        seen.add((w, nsc))
                        bounded_rs.add(w)
                        queue.append((w, nsc))
        assert full_rs == bounded_rs, (u, full_rs, bounded_rs)
        reach_pairs += len(Vab)
    return reach_pairs


def test_first_visit_freeze_construction():
    # n=3: c0 and c1 sync via c01=(s0,s1,EPS); c2 wanders forward 0->1->2->3 (Y_inf={2});
    # Multi-target: s0 goes 0->2 (2 not in S_0={0}), must return via local b0:2->0;
    #               s1 goes 0->1 (1 not in S_1={0}), must return via local b1:1->0.
    c0 = {"V": [0, 1, 2], "local": {"a0", "b0"}, "sync": {"s0"}, "E": {"a0": [(0, 1), (1, 0)], "b0": [(2, 0)], "s0": [(0, 2)]}}
    c1 = {"V": [0, 1, 2], "local": {"a1", "b1"}, "sync": {"s1"}, "E": {"a1": [(0, 2), (2, 0)], "b1": [(1, 0)], "s1": [(0, 1)]}}
    c2 = {"V": [0, 1, 2, 3], "local": {"a2"}, "sync": set(), "E": {"a2": [(0, 1), (1, 2), (2, 3)]}}
    c01 = ("s0", "s1", "EPS")
    C = [c01]
    Gamma = {"a0", "b0", "a1", "b1", "a2", c01}
    comps = [c0, c1, c2]
    V, edges = build_product(comps, C)

    # Trace segment with t1=0, t2=8, t*=4 (c01 fires at s=4), r0(t1)=1 (after a0), r1(t1)=3 (after a1)
    # Wait: make r0(t1)=2 != r1(t1)=4 so both stutter differently!
    # t=0: (1,2,0) -a0-> (0,2,0) -a2-> (0,2,1) -a1-> (0,0,1) -c01-> (2,1,1) -b0-> (0,1,1) -b1-> (0,0,1) -a2-> (0,0,2) -a0-> (1,0,2) -a1-> (1,2,2) -a2-> (1,2,3) -a0-> (0,2,3) -a1-> (0,0,3) -c01-> (2,1,3)
    labels = ["a0", "a2", "a1", c01, "b0", "b1", "a2", "a0", "a1", "a2", "a0", "a1", c01]
    states = [
        (1, 2, 0), (0, 2, 0), (0, 2, 1), (0, 0, 1), (2, 1, 1),
        (0, 1, 1), (0, 0, 1), (0, 0, 2), (1, 0, 2), (1, 2, 2),
        (1, 2, 3), (0, 2, 3), (0, 0, 3), (2, 1, 3),
    ]
    assert_valid_path(edges, Gamma, states, labels)

    # t1=0 (state (1,2,0)), t2=9 (state (1,2,2)):
    # r0(0)=3, r1(0)=3, sstar=(0,0)
    # r0(9)=12, r1(9)=12, sstar=(0,0)
    t1, t2 = 0, 9
    Xinf = [0, 1]
    Yinf = [2]
    Gp = {"a0", "b0", "a1", "b1", c01}
    r = {}
    for t in [t1, t2]:
        for j in Xinf:
            for s in range(t, len(labels)):
                if labels[s] == c01:
                    r[(t, j)] = s
                    break
    assert states[r[(t1, 0)]][0] == states[r[(t2, 0)]][0] == 0
    assert states[r[(t1, 1)]][1] == states[r[(t2, 1)]][1] == 0
    R = max(r[(t1, j)] for j in Xinf)
    assert t2 > R
    a = states[t2]  # (1, 2, 2)

    # Build prefix a -> q_{t1} = (0, 0, 2) using local moves in [t2, r(t2,j)-1]
    cyc_states = [a]
    cyc_labels = []
    cur = a
    for j in Xinf:
        for s in range(t2, r[(t2, j)]):
            if labels[s] in comps[j]["local"]:
                nxt_v = states[s + 1][j]
                cur = cur[:j] + (nxt_v,) + cur[j + 1:]
                cyc_states.append(cur)
                cyc_labels.append(labels[s])
    assert cur == (0, 0, 2)

    # Build replay q_{t1} -> ... -> q_{t2} = a
    def q_at(s):
        vals = []
        for i in range(3):
            if i in Xinf:
                if s <= r[(t1, i)]:
                    vals.append(states[r[(t1, i)]][i])
                else:
                    vals.append(states[s][i])
            else:
                vals.append(a[i])
        return tuple(vals)

    assert q_at(t1) == cur
    assert q_at(t2) == a
    saw_c01 = False
    for s in range(t1, t2):
        lbl = labels[s]
        nxt = q_at(s + 1)
        if nxt == cur and lbl != c01:
            continue
        if lbl == c01:
            saw_c01 = True
        cyc_states.append(nxt)
        cyc_labels.append(lbl)
        cur = nxt

    assert saw_c01
    assert cur == a
    assert_valid_path(edges, Gp, cyc_states, cyc_labels)
    return len(cyc_labels)


def test_nested_rec():
    # Evaluate Rec_{G1}(x; z. Rec_{G2}(z; u. A(u))) directly vs via our decomposition!
    c0 = {"V": [0, 1, 2], "local": {"a0", "b0"}, "sync": {"s0"}, "E": {"a0": [(0, 1), (1, 0)], "b0": [(1, 2), (2, 1)], "s0": [(0, 1)]}}
    c1 = {"V": [0, 1, 2], "local": {"a1", "b1"}, "sync": {"s1"}, "E": {"a1": [(0, 1), (1, 2)], "b1": [(2, 1)], "s1": [(1, 0)]}}
    c01 = ("s0", "s1")
    C = [c01]
    G1 = {"a0", "a1", c01}
    G2 = {"b0", "b1"}
    comps = [c0, c1]
    V, edges = build_product(comps, C)
    A = {(2, 1), (0, 2)}
    # Inner Rec_{G2}(z; u. A(u)) = exact set of z
    inner_set = {z for z in V if oracle_rec(V, edges, G2, z, A)}
    # Express inner_set as DNF of rectangles (singleton union here, plus check component D1)
    # Specifically check inner_set == {z : eval_D1(..., G2, z, dnf_A)}
    dnf_A = [({2}, {1}), ({0}, {2})]
    inner_decomp = {z for z in V if eval_D1(comps, V, edges, G2, z, dnf_A)}
    assert inner_set == inner_decomp, (inner_set, inner_decomp)
    # Express inner_decomp as finite DNF of rectangles via component formulas
    dnf_inner = [({z[0]}, {z[1]}) for z in inner_decomp]
    count = 0
    for x in V:
        o = oracle_rec(V, edges, G1, x, inner_set)
        d1 = eval_D1(comps, V, edges, G1, x, dnf_inner)
        d2p = eval_D2_Gamma_prime(comps, V, edges, C, G1, x, inner_set)
        d2 = eval_D2_Gamma(comps, V, edges, C, G1, x, inner_set)
        assert o == (d1 or d2p) == (d1 or d2)
        count += 1
    return count


def main():
    total = 0

    # 1. Pure asynchronous n=2
    a0 = {"V": [0, 1, 2], "local": {"l0"}, "sync": set(), "E": {"l0": [(0, 1), (1, 2), (2, 1)]}}
    a1 = {"V": [0, 1, 2], "local": {"l1"}, "sync": set(), "E": {"l1": [(0, 1), (1, 2)]}}
    total += check_equivalence(
        "async2", [a0, a1], [], {"l0", "l1"},
        [[({1}, {2})], [({2}, {0})], [({1}, {0}), ({2}, {2})], [(set(), {1})]],
    )

    # 2. Pure asynchronous n=3
    b0 = {"V": [0, 1], "local": {"p0"}, "sync": set(), "E": {"p0": [(0, 1), (1, 0)]}}
    b1 = {"V": [0, 1], "local": {"p1"}, "sync": set(), "E": {"p1": [(0, 1)]}}
    b2 = {"V": [0, 1], "local": {"p2"}, "sync": set(), "E": {"p2": [(1, 0)]}}
    total += check_equivalence(
        "async3", [b0, b1, b2], [], {"p0", "p1", "p2"},
        [[({0}, {1}, {0})], [({1}, {0}, {1}), ({0}, {0}, {0})]],
    )

    # 3. Finitely synchronized n=3 with eps-components c12=(s0,s1,EPS), c23=(EPS,t1,s2)
    s0 = {"V": [0, 1, 2], "local": {"m0"}, "sync": {"x0"}, "E": {"m0": [(1, 0), (2, 0)], "x0": [(0, 2)]}}
    s1 = {"V": [0, 1, 2], "local": {"m1"}, "sync": {"x1", "y1"}, "E": {"m1": [(2, 1), (1, 0)], "x1": [(0, 2)], "y1": [(1, 0)]}}
    s2 = {"V": [0, 1, 2], "local": {"m2"}, "sync": {"x2"}, "E": {"m2": [(0, 1), (2, 0)], "x2": [(1, 2)]}}
    c12 = ("x0", "x1", "EPS")
    c23 = ("EPS", "y1", "x2")
    total += check_equivalence(
        "sync3_eps", [s0, s1, s2], [c12, c23], {"m0", "m1", "m2", c12, c23},
        [[({2}, {2}, {2})], [({0}, {1}, {1}), ({2}, {0}, {2})], [({1}, {1}, {0})]],
    )

    # 4. Sync on {0,1} with component 2 wandering forward (Y_inf={2}) and multi-target S_j != T_j
    w0 = {"V": [0, 1, 2], "local": {"a0", "b0"}, "sync": {"s0"}, "E": {"a0": [(0, 1), (1, 0)], "b0": [(2, 0)], "s0": [(0, 2)]}}
    w1 = {"V": [0, 1, 2], "local": {"a1", "b1"}, "sync": {"s1"}, "E": {"a1": [(0, 2), (2, 0)], "b1": [(1, 0)], "s1": [(0, 1)]}}
    w2 = {"V": [0, 1, 2], "local": {"a2"}, "sync": set(), "E": {"a2": [(0, 1), (1, 2)]}}
    c01 = ("s0", "s1", "EPS")
    total += check_equivalence(
        "sync3_Yinf", [w0, w1, w2], [c01], {"a0", "b0", "a1", "b1", "a2", c01},
        [[({2}, {1}, {2})], [({0}, {0}, {1}), ({2}, {0}, {0})], [({1}, {2}, {2})]],
    )

    # 5. Degenerate c = (EPS, EPS) (X_inf = empty) and empty E_c label
    d0 = {"V": [0, 1], "local": {"e0"}, "sync": {"z0"}, "E": {"e0": [(0, 1)], "z0": []}}
    d1 = {"V": [0, 1], "local": {"e1"}, "sync": {"z1"}, "E": {"e1": [(0, 1)], "z1": [(0, 0)]}}
    ceps = ("EPS", "EPS")
    cemp = ("z0", "z1")
    total += check_equivalence(
        "degen_eps_empty", [d0, d1], [ceps, cemp], {"e0", "e1", ceps, cemp},
        [[({0}, {0})], [({1}, {1})], [({0}, {1})]],
    )
    # Without ceps, dead-end graph has no infinite paths
    total += check_equivalence(
        "dead_end", [d0, d1], [cemp], {"e0", "e1", cemp},
        [[({0}, {0})], [({1}, {1})]],
    )

    # 6. Sharpness / non-vacuity checks
    # 6a. Dropping D2 fails on pure sync cycle (0,0) -c-> (1,1) -c'-> (0,0)
    sc0 = {"V": [0, 1], "local": set(), "sync": {"u0", "v0"}, "E": {"u0": [(0, 1)], "v0": [(1, 0)]}}
    sc1 = {"V": [0, 1], "local": set(), "sync": {"u1", "v1"}, "E": {"u1": [(0, 1)], "v1": [(1, 0)]}}
    cu = ("u0", "u1")
    cv = ("v0", "v1")
    Vsc, esc = build_product([sc0, sc1], [cu, cv])
    assert oracle_rec(Vsc, esc, {cu, cv}, (0, 0), {(0, 0)}) is True
    assert eval_D1([sc0, sc1], Vsc, esc, {cu, cv}, (0, 0), [({0}, {0})]) is False
    assert eval_D2_Gamma_prime([sc0, sc1], Vsc, esc, [cu, cv], {cu, cv}, (0, 0), {(0, 0)}) is True
    # 6b. Dropping D1 fails on pure async cycle
    Va0, ea0 = build_product([a0, a1], [])
    assert oracle_rec(Va0, ea0, {"l0", "l1"}, (0, 0), {(1, 2)}) is True
    assert eval_D2_Gamma([a0, a1], Va0, ea0, [], {"l0", "l1"}, (0, 0), {(1, 2)}) is False
    assert eval_D1([a0, a1], Va0, ea0, {"l0", "l1"}, (0, 0), [({1}, {2})]) is True
    # 6c. Dropping a DNF rectangle fails (even though union is recurrent)
    assert oracle_rec(Va0, ea0, {"l0", "l1"}, (0, 0), {(1, 2), (0, 0)}) is True
    assert eval_D1([a0, a1], Va0, ea0, {"l0", "l1"}, (0, 0), [({0}, {0})]) is False

    # 7. Lemma 1 shortcutting + bounded sync reach
    reach_pairs = test_lemma1_shortcutting()

    # 8. Subcase 2b FIRST-VISIT FREEZE explicit cycle check
    cyc_len = test_first_visit_freeze_construction()

    # 9. Nested Rec inside Rec
    nested_checks = test_nested_rec()

    print(
        "test_equiv(checks=" + str(total) + ")=OK "
        "test_sharpness(3/3)=OK "
        "test_lemma1_shortcutting(reach_pairs=" + str(reach_pairs) + ")=OK "
        "test_first_visit_freeze(cyc_len=" + str(cyc_len) + ")=OK "
        "test_nested_rec(checks=" + str(nested_checks) + ")=OK"
    )
    print("PASS")


main()
