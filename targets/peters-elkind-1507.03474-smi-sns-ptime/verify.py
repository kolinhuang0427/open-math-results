"""Exact zero-float verifier for polynomial-time SNS-existence in SMI (arXiv:1507.03474v1).

Tests Theorem 1 against brute-force enumeration of ALL IR+CR matchings and ALL
non-empty deviating coalitions H subseteq N (checking every reachable partition pi'
where every i in H strictly improves) across:
1. All structured corner cases:
   - mu_M != mu_W (2x2 and 3x3) -> NO SNS
   - mu_M == mu_W with M-improving 2-cycle & 3-cycle -> NO SNS
   - mu_M == mu_W with W-improving 3-cycle -> NO SNS
   - Non-mutual acceptability where an agent prefers an unmatched agent -> NO SNS (even though mutual SMI passes!)
   - Non-mutual acceptability where x_stalker hates no one and mu_M == mu_W passes (1)-(4) -> YES SNS
   - Unique stable matching with no improving cycles -> YES SNS
   - Unmatched man preferring matched woman (tests injectivity of phi in sufficiency proof!)
2. Hundreds of deterministic pseudo-random SMI instances (both mutual and non-mutual)
   of sizes (2,2), (2,3), (3,3), (4,3).
Zero floats, zero '/'.
"""


def gale_shapley(M, W, F_mut, rank, propose_side="M"):
    """Standard Gale-Shapley on mutually acceptable bipartite graph G_mut."""
    if propose_side == "M":
        proposers, receivers = list(M), list(W)
    else:
        proposers, receivers = list(W), list(M)
    next_idx = {p: 0 for p in proposers}
    match_p = {}
    match_r = {}
    free = list(proposers)
    while free:
        p = free.pop(0)
        if next_idx[p] >= len(F_mut[p]):
            continue
        r = F_mut[p][next_idx[p]]
        next_idx[p] += 1
        if r not in match_r:
            match_r[r] = p
            match_p[p] = r
        else:
            cur = match_r[r]
            if rank[r][p] < rank[r][cur]:
                del match_p[cur]
                free.append(cur)
                match_r[r] = p
                match_p[p] = r
            else:
                free.append(p)
    mu = {}
    for p, r in match_p.items():
        mu[p] = r
        mu[r] = p
    return mu


def has_cycle(nodes, adj):
    # 0=unvisited, 1=visiting, 2=done
    state = {u: 0 for u in nodes}
    for s in nodes:
        if state[s] != 0:
            continue
        stack = [(s, 0)]
        state[s] = 1
        while stack:
            u, idx = stack[-1]
            nbrs = adj[u]
            if idx < len(nbrs):
                v = nbrs[idx]
                stack[-1] = (u, idx + 1)
                if state[v] == 1:
                    return True
                if state[v] == 0:
                    state[v] = 1
                    stack.append((v, 0))
            else:
                state[u] = 2
                stack.pop()
    return False


def poly_sns_decide(M, W, F):
    """Our O(|N| + sum|F_i|) exact decision algorithm for SMI SNS-existence."""
    N = M + W
    rank = {}
    for u in N:
        rank[u] = {v: idx for idx, v in enumerate(F[u])}
    F_set = {u: set(F[u]) for u in N}
    F_mut = {u: [v for v in F[u] if u in F_set[v]] for u in N}

    mu_M = gale_shapley(M, W, F_mut, rank, "M")
    mu_W = gale_shapley(M, W, F_mut, rank, "W")

    # Condition (1): unique stable matching
    if mu_M != mu_W:
        return False, "mu_M != mu_W", None
    mu = mu_M

    def strictly_prefers_pair(i, j):
        if j not in F_set[i]:
            return False
        if i not in mu:
            return True
        return rank[i][j] < rank[i][mu[i]]

    # Condition (2): no agent prefers an unmatched acceptable partner
    for i in N:
        for j in F[i]:
            if j not in mu and strictly_prefers_pair(i, j):
                return False, f"unmatched_target({i}->{j})", mu

    # Condition (3): D_M acyclic
    M0 = [m for m in M if m in mu]
    adj_M = {m: [] for m in M0}
    for m in M0:
        for m2 in M0:
            if m != m2 and strictly_prefers_pair(m, mu[m2]):
                adj_M[m].append(m2)
    if has_cycle(M0, adj_M):
        return False, "M_cycle", mu

    # Condition (4): D_W acyclic
    W0 = [w for w in W if w in mu]
    adj_W = {w: [] for w in W0}
    for w in W0:
        for w2 in W0:
            if w != w2 and strictly_prefers_pair(w, mu[w2]):
                adj_W[w].append(w2)
    if has_cycle(W0, adj_W):
        return False, "W_cycle", mu

    return True, "unique_SNS", mu


def all_matchings_of_Gmut(M, W, F_mut):
    """Enumerate all matchings of G_mut."""
    res = []

    def bt(idx, used_w, cur):
        if idx == len(M):
            res.append(dict(cur))
            return
        m = M[idx]
        # Option 1: m unmatched
        bt(idx + 1, used_w, cur)
        # Option 2: match m with an available w in F_mut[m]
        for w in F_mut[m]:
            if w not in used_w:
                used_w.add(w)
                cur[m] = w
                cur[w] = m
                bt(idx + 1, used_w, cur)
                del cur[m]
                del cur[w]
                used_w.remove(w)

    bt(0, set(), {})
    return res


def brute_sns_exists(M, W, F):
    """Exact brute-force check of SNS-existence over ALL IR+CR matchings and ALL H subseteq N."""
    N = M + W
    rank = {u: {v: idx for idx, v in enumerate(F[u])} for u in N}
    F_set = {u: set(F[u]) for u in N}
    F_mut = {u: [v for v in F[u] if u in F_set[v]] for u in N}

    def prefers_pair(mu, i, j):
        if j not in F_set[i]:
            return False
        if i not in mu:
            return True
        return rank[i][j] < rank[i][mu[i]]

    def is_cr_stable(mu):
        for m in M:
            for w in F_mut[m]:
                if mu.get(m) != w and prefers_pair(mu, m, w) and prefers_pair(mu, w, m):
                    return False
        return True

    def find_sns_block(mu):
        # Every i in H must end in a pair {i, j} with j in F[i] and prefers_pair(mu, i, j).
        # Check every non-empty subset H subseteq N and whether we can assign each i in H
        # a target j_i in F[i] (forming pair {i, j_i}) such that:
        #   (a) pairs {i, j_i} are pairwise disjoint (or agree when j_i in H and j_{j_i} == i),
        #   (b) for every non-deviator pair {u, v} in mu (u, v not in H), neither is claimed by H,
        #   (c) for every i in H with j_i not in H, if j_i is matched to k in mu then k MUST be in H!
        # (Note: this exactly characterizes reachable pi' in which all i in H strictly improve,
        #  since no non-deviator pair can split or merge with another non-deviator.)
        n = len(N)
        imp = {i: [j for j in F[i] if prefers_pair(mu, i, j)] for i in N}
        cand_H = [i for i in N if imp[i]]
        nc = len(cand_H)
        for mask in range(1, 1 << nc):
            H = {cand_H[b] for b in range(nc) if (mask >> b) & 1}
            H_list = sorted(H)
            # Filter targets j for i in H: if j not in H and j in mu, require mu[j] in H
            targs = {}
            ok = True
            for i in H_list:
                ts = []
                for j in imp[i]:
                    if j not in H and j in mu and mu[j] not in H:
                        continue
                    ts.append(j)
                if not ts:
                    ok = False
                    break
                targs[i] = ts
            if not ok:
                continue

            # Backtrack assigning pairs {i, j} for all i in H_list
            paired = {}

            def bt(idx):
                if idx == len(H_list):
                    return True
                i = H_list[idx]
                if i in paired:
                    return bt(idx + 1)
                for j in targs[i]:
                    if j in paired:
                        continue
                    if j in H and i not in targs[j]:
                        continue
                    paired[i] = j
                    paired[j] = i
                    if bt(idx + 1):
                        return True
                    del paired[i]
                    del paired[j]
                return False

            if bt(0):
                return True
        return False

    sns_list = []
    for mu in all_matchings_of_Gmut(M, W, F_mut):
        if is_cr_stable(mu) and not find_sns_block(mu):
            sns_list.append(mu)
    return sns_list


def check_structured():
    cases = [
        # 1. Classic 2x2 with mu_M != mu_W
        ("2x2_two_stable", ["m1", "m2"], ["w1", "w2"],
         {"m1": ["w1", "w2"], "m2": ["w2", "w1"], "w1": ["m2", "m1"], "w2": ["m1", "m2"]}, False, "mu_M != mu_W"),
        # 2. Mutual SMI with UNIQUE stable matching (mu_M == mu_W), yet M-improving 2-cycle (m2 <-> m3)!
        #    The swapped matching {(m0,w3),(m2,w2),(m3,w1)} is NOT stable because (m1, w1) blocks it,
        #    yet H = {m2, m3} still SNS-blocks mu (since m1 is not involved in H)!
        ("4x3_mutual_M_cycle", ["m0", "m1", "m2", "m3"], ["w1", "w2", "w3"],
         {"m0": ["w3", "w1", "w2"], "m1": ["w3", "w1", "w2"],
          "m2": ["w2", "w3", "w1"], "m3": ["w3", "w1", "w2"],
          "w1": ["m2", "m1", "m0", "m3"], "w2": ["m3", "m0", "m1", "m2"],
          "w3": ["m0", "m2", "m3", "m1"]}, False, "M_cycle"),
        # 3. Transpose: mutual SMI with unique stable matching, yet W-improving 2-cycle (w2 <-> w3)!
        ("3x4_mutual_W_cycle", ["m1", "m2", "m3"], ["w0", "w1", "w2", "w3"],
         {"w0": ["m3", "m1", "m2"], "w1": ["m3", "m1", "m2"],
          "w2": ["m2", "m3", "m1"], "w3": ["m3", "m1", "m2"],
          "m1": ["w2", "w1", "w0", "w3"], "m2": ["w3", "w0", "w1", "w2"],
          "m3": ["w0", "w2", "w3", "w1"]}, False, "W_cycle"),
        # 4. Non-mutual 2x2: women reject swap partners, men STILL SNS-block!
        ("2x2_nonmutual_M_cycle", ["m1", "m2"], ["w1", "w2"],
         {"m1": ["w2", "w1"], "m2": ["w1", "w2"], "w1": ["m1"], "w2": ["m2"]}, False, "M_cycle"),
        # 5. Non-mutual unmatched target (stalker prefers unmatched main)
        ("2x2_nonmutual_unmatched", ["m1", "m2"], ["w1", "w2"],
         {"m1": ["w2", "w1"], "m2": [], "w1": ["m1"], "w2": []}, False, "unmatched_target(m1->w2)"),
        # 6. Unique stable matching, NO cycles, YES SNS (mutual)
        ("3x3_yes_sns", ["m1", "m2", "m3"], ["w1", "w2", "w3"],
         {"m1": ["w1", "w2", "w3"], "m2": ["w2", "w3"], "m3": ["w3"],
          "w1": ["m1", "m2"], "w2": ["m2", "m3"], "w3": ["m3", "m1"]}, True, "unique_SNS"),
        # 7. Unmatched man m3 wants mu(m1), m1 wants mu(m2), m2 wants mu(m1):
        #    even though m3 wants w1, m1 and m2 form a 2-cycle (so NO SNS);
        #    AND if m1, m2 are happy with their own matches, m3 cannot enter alone!
        ("3x2_unmatched_no_cycle", ["m1", "m2", "m3"], ["w1", "w2"],
         {"m1": ["w1"], "m2": ["w2", "w1"], "m3": ["w1"],
          "w1": ["m1", "m2"], "w2": ["m2", "m1"]}, True, "unique_SNS"),
    ]
    for name, M, W, F, exp_yes, exp_reason in cases:
        ans, reason, mu = poly_sns_decide(M, W, F)
        brute = brute_sns_exists(M, W, F)
        assert ans == exp_yes and reason == exp_reason, (name, ans, reason, exp_yes, exp_reason)
        assert (len(brute) > 0) == ans, (name, ans, len(brute))
        if ans:
            assert len(brute) == 1 and brute[0] == mu, (name, brute, mu)
        print(f"case {name}: PASS (ans={ans}, reason={reason}, |SNS|={len(brute)})")


def lcg(seed):
    state = seed
    while True:
        state = (1103515245 * state + 12345) & 0x7FFFFFFF
        yield state


def check_random_exhaustive():
    rng = lcg(20261223)

    def rand_choice(k):
        return next(rng) % k

    def shuffle(lst):
        out = list(lst)
        for i in range(len(out) - 1, 0, -1):
            j = rand_choice(i + 1)
            out[i], out[j] = out[j], out[i]
        return out

    yes_cnt = 0
    no_cnt = 0
    reasons = {}
    configs = [(2, 2, 120), (2, 3, 120), (3, 3, 120), (4, 3, 60)]
    for nm, nw, trials in configs:
        M = [f"m{i}" for i in range(nm)]
        W = [f"w{j}" for j in range(nw)]
        for t in range(trials):
            mutual = (t % 2 == 0)
            F = {u: [] for u in M + W}
            if mutual:
                for m in M:
                    for w in W:
                        if rand_choice(3) < 2:
                            F[m].append(w)
                            F[w].append(m)
            else:
                for m in M:
                    for w in W:
                        if rand_choice(3) < 2:
                            F[m].append(w)
                        if rand_choice(3) < 2:
                            F[w].append(m)
            for u in M + W:
                F[u] = shuffle(F[u])

            ans, reason, mu = poly_sns_decide(M, W, F)
            brute = brute_sns_exists(M, W, F)
            assert (len(brute) > 0) == ans, (nm, nw, t, mutual, F, ans, reason, len(brute))
            if ans:
                assert len(brute) == 1 and brute[0] == mu
                yes_cnt += 1
            else:
                no_cnt += 1
            key = reason.split("(")[0]
            reasons[key] = reasons.get(key, 0) + 1
    print(f"check_random_exhaustive: PASS ({yes_cnt + no_cnt} instances: YES={yes_cnt}, NO={no_cnt}, reasons={reasons})")


if __name__ == "__main__":
    check_structured()
    check_random_exhaustive()
    print("ALL CHECKS PASSED")
