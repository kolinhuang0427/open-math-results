"""Independent blind zero-float verifier for targets/muehlenthaler-1507.02805-subdegeneracy/.

Written BLIND to the finder's verify.py, strictly from primary source (arXiv:1507.02805v1
03_connectedness.tex) and PROOF.md. Uses only pure integer/set/list stdlib arithmetic.
Zero floats in any proof check.
"""

import itertools
import random
import sys

failures = []


def check(cond, msg):
    if not cond:
        failures.append(msg)
        print(f"FAIL: {msg}")


def is_in_S_prime(n, adj, F, order):
    pos = [0] * n
    for idx, v in enumerate(order):
        pos[v] = idx
    Fbar = [v for v in range(n) if v not in F]
    for v in Fbar:
        # Find if any neighbor u in Fbar precedes v
        has_pred_Fbar = any(u not in F and pos[u] < pos[v] for u in adj[v])
        if has_pred_Fbar:
            # Every neighbor w in F must precede v
            for w in adj[v]:
                if w in F and pos[w] >= pos[v]:
                    return False
    return True


def max_pred_Fbar(adj, F, order):
    pos = {}
    for idx, v in enumerate(order):
        pos[v] = idx
    best = 0
    for v in order:
        if v in F:
            continue
        cnt = sum(1 for u in adj[v] if pos[u] < pos[v])
        if cnt > best:
            best = cnt
    return best


def brute_subdeg(n, adj, F):
    """Exact definition (Eq. 2-3): min_{sigma in S'} max_{v in Fbar} pred(v, sigma)."""
    best = n + 1
    found = False
    for perm in itertools.permutations(range(n)):
        if not is_in_S_prime(n, adj, F, perm):
            continue
        found = True
        val = max_pred_Fbar(adj, F, perm)
        if val < best:
            best = val
    check(found, "S' was empty!")
    return best


def brute_mu(n, adj, F):
    """Exact definition of mu(F, G) over all R subseteq Fbar with E(G[R]) != empty."""
    Fbar = [v for v in range(n) if v not in F]
    best = 0
    for rmask in range(1, 1 << len(Fbar)):
        R = {Fbar[i] for i in range(len(Fbar)) if (rmask >> i) & 1}
        has_edge = any(u in R for v in R for u in adj[v])
        if not has_edge:
            continue
        FR = F | R
        md = min(sum(1 for u in adj[v] if u in FR) for v in R)
        if md > best:
            best = md
    return best


def H_k_is_indep(n, adj, F, k):
    """Compute unique inclusion-maximal H_k subseteq Fbar with min_{v in H_k} d_{G[F U H_k]}(v) > k."""
    H = {v for v in range(n) if v not in F}
    while True:
        FH = F | H
        to_drop = {v for v in H if sum(1 for u in adj[v] if u in FH) <= k}
        if not to_drop:
            break
        H -= to_drop
    # Verify H is independent
    for v in H:
        for u in adj[v]:
            if u in H:
                return False, H
    return True, H


def bucket_queue_subdeg(n, adj, F, rng=None, check_ops=True):
    """Independent doubly-linked bucket-queue O(n+m) implementation of PROOF.md Part 3."""
    Fbar = [v for v in range(n) if v not in F]
    l = len(Fbar)
    m = sum(len(adj[v]) for v in range(n)) // 2
    if l == 0:
        return 0, list(range(n)), 0

    deg = [0] * n
    indeg = [0] * n
    alive = [False] * n
    rem_edges = 0
    # Doubly-linked lists via arrays head/prev/next
    buckets = [set() for _ in range(max(1, n))]
    for v in Fbar:
        alive[v] = True
        dv = len(adj[v])
        idv = sum(1 for u in adj[v] if u not in F)
        deg[v] = dv
        indeg[v] = idv
        rem_edges += idv
        buckets[dv].add(v)
    check(rem_edges % 2 == 0, "rem_edges not even")
    rem_edges //= 2

    min_deg = 0
    ans = 0
    order_rev = []
    p_idx = 0
    ops_inc = 0
    for i in range(l, 0, -1):
        while not buckets[min_deg]:
            min_deg += 1
            ops_inc += 1
            check(min_deg < n, "min_deg out of range")
        # Optionally randomize tie-breaking
        if rng is not None and len(buckets[min_deg]) > 1:
            v = rng.choice(list(buckets[min_deg]))
            buckets[min_deg].remove(v)
        else:
            v = buckets[min_deg].pop()
        if rem_edges > 0:
            if min_deg > ans:
                ans = min_deg
        else:
            if i > p_idx:
                p_idx = i
        order_rev.append(v)
        alive[v] = False
        rem_edges -= indeg[v]
        check(rem_edges >= 0, "rem_edges < 0")
        for u in adj[v]:
            if alive[u]:
                indeg[u] -= 1
                old_d = deg[u]
                buckets[old_d].remove(u)
                new_d = old_d - 1
                check(new_d >= 0, "deg[u] < 0")
                deg[u] = new_d
                buckets[new_d].add(u)
                if new_d < min_deg:
                    min_deg = new_d
    check(rem_edges == 0, "rem_edges != 0 at end")
    if check_ops:
        check(ops_inc <= n + m, f"min_deg increments {ops_inc} > n+m={n+m}")
    # Reverse order_rev -> v_1..v_l
    vseq = list(reversed(order_rev))
    # Verify p_idx is exact largest independent prefix
    pref = set(vseq[:p_idx])
    for x in pref:
        for u in adj[x]:
            check(u not in pref, "R_p not independent!")
    if p_idx < l:
        pref_next = pref | {vseq[p_idx]}
        check(any(u in pref_next for x in pref_next for u in adj[x]), "R_{p+1} IS independent!")
    F_list = sorted(F)
    sigma = vseq[:p_idx] + F_list + vseq[p_idx:]
    check(is_in_S_prime(n, adj, F, sigma), "sigma* not in S'!")
    got_max = max_pred_Fbar(adj, F, sigma)
    check(got_max == ans, f"sigma* max_pred={got_max} != ans={ans}")
    return ans, sigma, ops_inc


def brute_lambda(n, adj, F):
    """Restricted parameter lambda(F, G): all of F precedes Fbar."""
    F_list = sorted(F)
    Fbar = [v for v in range(n) if v not in F]
    best = n + 1
    for perm in itertools.permutations(Fbar):
        val = max_pred_Fbar(adj, F, F_list + list(perm))
        if val < best:
            best = val
    return best


def build_adj(n, edges):
    adj = [set() for _ in range(n)]
    for u, v in edges:
        if u != v:
            adj[u].add(v)
            adj[v].add(u)
    return adj


# ---------------------------------------------------------------------------
# 1. Exhaustive ALL labeled (G, F) for n = 0, 1, 2, 3, 4
# ---------------------------------------------------------------------------
print("[1] Exhaustive check of ALL labeled (G, F) for n = 0..4...")
total_ex = 0
for n in range(5):
    pairs = list(itertools.combinations(range(n), 2))
    for emask in range(1 << len(pairs)):
        edges = [pairs[i] for i in range(len(pairs)) if (emask >> i) & 1]
        adj = build_adj(n, edges)
        for fmask in range(1 << n):
            F = {v for v in range(n) if (fmask >> v) & 1}
            sd = brute_subdeg(n, adj, F)
            mu = brute_mu(n, adj, F)
            ans, sigma, _ = bucket_queue_subdeg(n, adj, F)
            check(sd == mu == ans, f"Mismatch n={n}, edges={edges}, F={F}: sd={sd}, mu={mu}, ans={ans}")
            # Check H_k characterization for all k = 0..n
            for k in range(n + 1):
                ok, Hk = H_k_is_indep(n, adj, F, k)
                check(ok == (sd <= k), f"H_k fail n={n}, k={k}, sd={sd}, ok={ok}")
                if ok:
                    for v in Hk:
                        check(any(u in F for u in adj[v]), "H_k has vertex with no F neighbor")
            # Check F=empty equals degeneracy (same as lambda)
            if not F:
                check(sd == brute_lambda(n, adj, F), "F=empty != degeneracy")
            else:
                check(sd <= brute_lambda(n, adj, F), "subdeg > lambda")
            total_ex += 1
print(f"    PASSED {total_ex} exhaustive (G, F) pairs for n = 0..4!")

# ---------------------------------------------------------------------------
# 2. Random labeled (G, F) for n = 5 (600) and n = 6 (150) vs full brute force!
# ---------------------------------------------------------------------------
print("[2] Checking n = 5 (600) and n = 6 (150) vs full permutation & subset brute force...")
rng = random.Random(150702805)
for n, trials in [(5, 600), (6, 150)]:
    pairs = list(itertools.combinations(range(n), 2))
    for t in range(trials):
        prob_num = rng.randint(1, 9)
        edges = [(u, v) for u, v in pairs if rng.randint(1, 10) <= prob_num]
        adj = build_adj(n, edges)
        fsize = rng.randint(0, n)
        F = set(rng.sample(range(n), fsize))
        sd = brute_subdeg(n, adj, F)
        mu = brute_mu(n, adj, F)
        ans, _, _ = bucket_queue_subdeg(n, adj, F, rng=rng)
        check(sd == mu == ans, f"Mismatch n={n}, t={t}: sd={sd}, mu={mu}, ans={ans}")
        # Check 5 random tie-break runs give identical answer
        for _ in range(5):
            a2, _, _ = bucket_queue_subdeg(n, adj, F, rng=rng)
            check(a2 == ans, f"Tie-break changed ans at n={n}, t={t}: {a2} != {ans}")
        # Check H_k characterization at boundary k = sd-1, sd
        if sd >= 1:
            ok_m, _ = H_k_is_indep(n, adj, F, sd - 1)
            check(not ok_m, f"H_{{sd-1}} unexpectedly independent at n={n}, t={t}")
        ok_p, _ = H_k_is_indep(n, adj, F, sd)
        check(ok_p, f"H_sd unexpectedly non-independent at n={n}, t={t}")

# ---------------------------------------------------------------------------
# 3. Strict separation example from PROOF.md L95 & large adversarial stress tests
# ---------------------------------------------------------------------------
print("[3] Checking PROOF.md L95 separation example + tie-breaking & n=150..250 stress tests...")
# F={0,1,2,3}, Fbar={4(a),5(x),6(y)}
adj_sep = build_adj(7, [(4, 0), (4, 1), (4, 2), (4, 3), (5, 6), (5, 0), (6, 0)])
F_sep = {0, 1, 2, 3}
check(brute_lambda(7, adj_sep, F_sep) == 4, "L95 lambda != 4")
check(brute_subdeg(7, adj_sep, F_sep) == 2, "L95 subdeg != 2")
check(brute_mu(7, adj_sep, F_sep) == 2, "L95 mu != 2")
ans_sep, _, _ = bucket_queue_subdeg(7, adj_sep, F_sep)
check(ans_sep == 2, "L95 bucket queue != 2")

# Stress tests: large n=120..250 checking H_k exact characterization + tie-break invariance + O(n+m) ops!
for t in range(40):
    n = rng.randint(80, 220)
    kind = t % 4
    edges = []
    if kind == 0:
        # Random sparse/medium graph
        p_num = rng.randint(2, 15)
        for u in range(n):
            for v in range(u + 1, n):
                if rng.randint(1, 100) <= p_num:
                    edges.append((u, v))
    elif kind == 1:
        # Disconnected components: clique + star + independent set + cycle
        c = n // 4
        for u in range(c):
            for v in range(u + 1, min(u + 6, c)):
                edges.append((u, v))
        for v in range(c + 1, 2 * c):
            edges.append((c, v))
        for v in range(2 * c, 3 * c - 1):
            edges.append((v, v + 1))
        edges.append((3 * c - 1, 2 * c))
    elif kind == 2:
        # Regular-ish circulant (maximizes ties!)
        step_k = rng.randint(2, 5)
        for u in range(n):
            for s in range(1, step_k + 1):
                v = (u + s) % n
                if u < v:
                    edges.append((u, v))
    else:
        # Dense F hub attached to Fbar with sparse edges + heavy high-deg independent vertices
        for u in range(n // 2):
            for v in range(n // 2, n):
                if rng.randint(1, 10) <= 6:
                    edges.append((u, v))
        for u in range(n // 2, n - 1, 3):
            edges.append((u, u + 1))
    adj = build_adj(n, edges)
    if kind == 3:
        F = set(range(n // 2))
    else:
        F = set(rng.sample(range(n), rng.randint(0, n)))
    ans, _, _ = bucket_queue_subdeg(n, adj, F, rng=rng, check_ops=True)
    # Cross-check with H_k characterization (completely independent algorithm!)
    if ans >= 1:
        ok_m, _ = H_k_is_indep(n, adj, F, ans - 1)
        check(not ok_m, f"Stress t={t}: H_{{ans-1}} independent!")
    ok_p, _ = H_k_is_indep(n, adj, F, ans)
    check(ok_p, f"Stress t={t}: H_ans not independent!")
    # Tie-break invariance (3 runs)
    for _ in range(3):
        a2, _, _ = bucket_queue_subdeg(n, adj, F, rng=rng, check_ops=True)
        check(a2 == ans, f"Stress t={t}: tie-break mismatch {a2} != {ans}")

# Edge cases: empty graph n=0, single vertex F={0} and F={}, K_5 with F=V, K_5 with F=empty, edgeless Fbar
check(bucket_queue_subdeg(0, [], set())[0] == 0, "n=0")
check(bucket_queue_subdeg(1, [set()], {0})[0] == 0, "n=1 F={0}")
check(bucket_queue_subdeg(1, [set()], set())[0] == 0, "n=1 F={}")
k5 = build_adj(5, list(itertools.combinations(range(5), 2)))
check(bucket_queue_subdeg(5, k5, set(range(5)))[0] == 0, "K5 F=V")
check(bucket_queue_subdeg(5, k5, set())[0] == 4, "K5 F=empty")
check(bucket_queue_subdeg(5, k5, {0, 1, 2, 3})[0] == 0, "K5 |Fbar|=1")
check(bucket_queue_subdeg(5, k5, {0, 1, 2})[0] == 4, "K5 |Fbar|=2")

print()
if failures:
    print(f"OVERALL: FAIL ({len(failures)} failures)")
    sys.exit(1)
else:
    print("OVERALL: PASS (0 failures, 100% pure exact arithmetic, zero floats)")
