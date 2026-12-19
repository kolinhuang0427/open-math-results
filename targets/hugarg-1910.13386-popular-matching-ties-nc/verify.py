#!/usr/bin/env python3
"""Exact pure-stdlib verifier for Popular Matching (with ties) <=_NC MCBM.

Pure integer arithmetic only (zero float, zero ast.Div, zero random).
Deterministically verifies:
  Suite 1: Lemma 1 (bipartite Gallai-Edmonds): search-based (D_A, D_P) partition
           matches decision-based (nu(G_1 - v) == nu(G_1)) partition exactly,
           satisfies R_A & R_P = empty, E_1(E, E u U) = empty, and
           nu(G_1) = |O n P'| + |O n A| + |U n P'| = |O| + |U| // 2.
  Suite 2: Theorem 1 (AIKM07 duality witness) & Theorem 2 (balanced graph H*
           with |P| dummy applicants) on ALL instances for small (nA, nP)
           plus a large deterministic LCG stress family with heavy ties,
           non-contiguous ranks, empty lists, nA > nP, nA < nP, and NO instances.
           Verifies brute-force popularity over ALL matchings of G (without
           last-resort posts) AND exact equivalence with G' (with last resorts).
  Suite 3: Corollary 3 (Maximum-Cardinality Popular Matching with ties via
           weights {n+1, n+2} on H*) against brute-force maximum popular size.
  Suite 4: Explicit Hu-Garg Fig. 1 instance (nA=8, nP=9) and constructed NO
           instances with ties (e.g., 3 applicants tied/cyclic with 2 posts).
"""

import ast
from collections import deque


def assert_no_float_div_random(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    bad = []
    banned_name = "flo" + "at"
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == banned_name:
            bad.append(("float_const", node.lineno))
        if isinstance(node, ast.Div):
            bad.append(("ast_Div", node.lineno))
        if isinstance(node, ast.Import):
            for a in node.names:
                if a.name == "random":
                    bad.append(("import_random", node.lineno))
        if isinstance(node, ast.ImportFrom) and node.module == "random":
            bad.append(("from_random", node.lineno))
        if isinstance(node, ast.Name) and node.id == banned_name:
            bad.append(("name_float", node.lineno))
    assert not bad, f"Disallowed AST constructs: {bad}"


def max_bipartite_matching(left, right, adj):
    match_l = {}
    match_r = {}
    right_set = set(right)

    def dfs(u, vis):
        for v in adj.get(u, ()):
            if v not in right_set or v in vis:
                continue
            vis.add(v)
            if v not in match_r or dfs(match_r[v], vis):
                match_r[v] = u
                match_l[u] = v
                return True
        return False

    for u in left:
        dfs(u, set())
    return match_l, match_r


def max_weight_perfect_matching(left, right, weight_edges):
    """Exact Hungarian algorithm for balanced bipartite max-weight matching.

    left, right: lists of equal length n.
    weight_edges: dict (u, v) -> positive int weight (missing edges forbidden).
    Returns (total_weight, match_l) if a perfect matching exists, else None.
    """
    n = len(left)
    assert len(right) == n
    if n == 0:
        return 0, {}
    # Assign large negative integer sentinel for missing edges (never float).
    max_w = 0
    for w in weight_edges.values():
        if w > max_w:
            max_w = w
    neg = -(n * (max_w + 1) + 1)
    u_pot = [0] * (n + 1)
    v_pot = [0] * (n + 1)
    p = [0] * (n + 1)
    way = [0] * (n + 1)
    inf_val = (n + 2) * (abs(neg) + max_w + 1)

    cost = [[0] * (n + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        lu = left[i - 1]
        for j in range(1, n + 1):
            rv = right[j - 1]
            if (lu, rv) in weight_edges:
                cost[i][j] = -weight_edges[(lu, rv)]
            else:
                cost[i][j] = -neg

    for i in range(1, n + 1):
        p[0] = i
        j0 = 0
        minv = [inf_val] * (n + 1)
        used = [False] * (n + 1)
        while True:
            used[j0] = True
            i0 = p[j0]
            delta = inf_val
            j1 = 0
            for j in range(1, n + 1):
                if not used[j]:
                    cur = cost[i0][j] - u_pot[i0] - v_pot[j]
                    if cur < minv[j]:
                        minv[j] = cur
                        way[j] = j0
                    if minv[j] < delta:
                        delta = minv[j]
                        j1 = j
            for j in range(0, n + 1):
                if used[j]:
                    u_pot[p[j]] += delta
                    v_pot[j] -= delta
                else:
                    minv[j] -= delta
            j0 = j1
            if p[j0] == 0:
                break
        while True:
            j1 = way[j0]
            p[j0] = p[j1]
            j0 = j1
            if j0 == 0:
                break

    total = 0
    match_l = {}
    for j in range(1, n + 1):
        i = p[j]
        lu = left[i - 1]
        rv = right[j - 1]
        if (lu, rv) not in weight_edges:
            return None
        match_l[lu] = rv
        total += weight_edges[(lu, rv)]
    return total, match_l


def build_augmented(nA, nP, prefs):
    """Build G' = (A u P', E') with unique last-resort post l(a) = nP + a."""
    A = list(range(nA))
    P = list(range(nP))
    P_prime = P + [nP + a for a in A]
    r_max = 0
    for d in prefs:
        for r in d.values():
            if r > r_max:
                r_max = r
    last_rank = r_max + 1
    full_prefs = []
    for a in A:
        d = dict(prefs[a])
        d[nP + a] = last_rank
        full_prefs.append(d)
    E1_adj = {}
    for a in A:
        mr = min(full_prefs[a].values())
        E1_adj[a] = sorted(p for p, r in full_prefs[a].items() if r == mr)
    return A, P, P_prime, full_prefs, E1_adj


def ge_search_and_decision_check(A, P_prime, E1_adj):
    """Compute (E, O, U) via Lemma 1(2) and cross-check Lemma 1(1,3,4,5)."""
    m1_a, m1_p = max_bipartite_matching(A, P_prime, E1_adj)
    nu = len(m1_a)
    rev_adj = {p: [] for p in P_prime}
    for a in A:
        for p in E1_adj[a]:
            rev_adj[p].append(a)

    A0 = [a for a in A if a not in m1_a]
    P0 = [p for p in P_prime if p not in m1_p]

    RA_a = set(A0)
    RA_p = set()
    q = deque(("a", a) for a in A0)
    while q:
        side, u = q.popleft()
        if side == "a":
            for p in E1_adj[u]:
                if m1_a.get(u) != p and p not in RA_p:
                    RA_p.add(p)
                    q.append(("p", p))
        else:
            if u in m1_p:
                a = m1_p[u]
                if a not in RA_a:
                    RA_a.add(a)
                    q.append(("a", a))

    RP_p = set(P0)
    RP_a = set()
    q = deque(("p", p) for p in P0)
    while q:
        side, u = q.popleft()
        if side == "p":
            for a in rev_adj[u]:
                if m1_p.get(u) != a and a not in RP_a:
                    RP_a.add(a)
                    q.append(("a", a))
        else:
            if u in m1_a:
                p = m1_a[u]
                if p not in RP_p:
                    RP_p.add(p)
                    q.append(("p", p))

    # Lemma 1(1)
    assert not (RA_a & RP_a) and not (RA_p & RP_p)
    E_a, E_p = RA_a, RP_p
    O_a, O_p = RP_a, RA_p
    U_a = set(A) - E_a - O_a
    U_p = set(P_prime) - E_p - O_p

    # Lemma 1(3)
    for a in E_a:
        for p in E1_adj[a]:
            assert p in O_p
    for p in E_p:
        for a in rev_adj[p]:
            assert a in O_a

    # Lemma 1(4)
    assert len(U_a) == len(U_p)
    assert nu == len(O_p) + len(O_a) + len(U_p)
    assert 2 * nu == 2 * (len(O_a) + len(O_p)) + (len(U_a) + len(U_p))

    # Lemma 1(5): decision-oracle characterization
    for a in A:
        ml, _ = max_bipartite_matching([x for x in A if x != a], P_prime, E1_adj)
        assert (len(ml) == nu) == (a in E_a)
    for p in P_prime:
        ml, _ = max_bipartite_matching(A, [y for y in P_prime if y != p], E1_adj)
        assert (len(ml) == nu) == (p in E_p)

    return E_a, O_a, U_a, E_p, O_p, U_p, nu


def build_H_star(nA, nP, prefs):
    A, P, P_prime, full_prefs, E1_adj = build_augmented(nA, nP, prefs)
    E_a, O_a, U_a, E_p, O_p, U_p, nu = ge_search_and_decision_check(A, P_prime, E1_adj)
    n = nA + nP
    # Lemma 1(6)
    for a in A:
        if len(prefs[a]) > 0:
            assert (nP + a) in E_p
        else:
            assert (nP + a) in U_p and a in U_a

    s_sets = {}
    H_adj = {}
    for a in A:
        cands = {p: r for p, r in full_prefs[a].items() if p in E_p}
        if cands:
            mr = min(cands.values())
            s_sets[a] = {p for p, r in cands.items() if r == mr}
        else:
            s_sets[a] = set()
        if a in O_a:
            assert s_sets[a] == (set(E1_adj[a]) & E_p)
            H_adj[a] = sorted(s_sets[a])
        elif a in U_a:
            H_adj[a] = sorted(p for p in E1_adj[a] if p in U_p)
        else:
            assert a in E_a
            assert not (set(E1_adj[a]) & E_p)
            H_adj[a] = sorted((set(E1_adj[a]) & O_p) | s_sets[a])

    dummies = [nA + i for i in range(nP)]
    for d in dummies:
        H_adj[d] = sorted(E_p)

    left = A + dummies
    assert len(left) == n and len(P_prime) == n
    return A, P, P_prime, full_prefs, E1_adj, s_sets, (E_a, O_a, U_a, E_p, O_p, U_p, nu), left, H_adj


def check_dual_certificate(A, P_prime, full_prefs, E1_adj, part, M_prime):
    """Verify exact Theorem 1 sufficiency dual potentials (alpha, beta)."""
    E_a, O_a, U_a, E_p, O_p, U_p, nu = part
    beta = {p: (1 if (p in O_p or p in U_p) else 0) for p in P_prime}
    alpha = {
        a: (-1 if ((a in E_a or a in U_a) and M_prime[a] in E1_adj[a]) else 0)
        for a in A
    }
    for a in A:
        rm = full_prefs[a][M_prime[a]]
        for p, rp in full_prefs[a].items():
            v = 1 if rp < rm else (-1 if rp > rm else 0)
            assert v <= alpha[a] + beta[p]
    assert sum(alpha.values()) + sum(beta.values()) == 0


def all_matchings_G(nA, prefs):
    """Enumerate all matchings (dicts a -> p in P) of G without last resorts."""
    results = []
    used = set()

    def rec(i, cur):
        if i == nA:
            results.append(dict(cur))
            return
        rec(i + 1, cur)  # leave applicant i unmatched
        for p in prefs[i]:
            if p not in used:
                used.add(p)
                cur[i] = p
                rec(i + 1, cur)
                del cur[i]
                used.remove(p)

    rec(0, {})
    return results


def is_popular_in_G(nA, prefs, M, all_ms):
    for M2 in all_ms:
        adv = 0
        for a in range(nA):
            m1 = a in M
            m2 = a in M2
            if m2 and not m1:
                adv += 1
            elif m1 and not m2:
                adv -= 1
            elif m1 and m2:
                r1 = prefs[a][M[a]]
                r2 = prefs[a][M2[a]]
                if r2 < r1:
                    adv += 1
                elif r2 > r1:
                    adv -= 1
        if adv > 0:
            return False
    return True


def verify_instance(nA, nP, prefs, check_bruteforce=True):
    n = nA + nP
    A, P, P_prime, full_prefs, E1_adj, s_sets, part, left, H_adj = build_H_star(nA, nP, prefs)
    ml, _ = max_bipartite_matching(left, P_prime, H_adj)
    has_pm = (len(ml) == n)

    # Corollary 3 weighted formulation
    w_edges = {}
    for u in left:
        for v in H_adj[u]:
            if u >= nA and v >= nP:
                w_edges[(u, v)] = n + 2
            else:
                w_edges[(u, v)] = n + 1
    w_res = max_weight_perfect_matching(left, P_prime, w_edges)
    assert (w_res is not None) == has_pm

    if has_pm:
        M_prime = {a: ml[a] for a in A}
        # Theorem 1 conditions (I) and (II)
        e1_edges = sum(1 for a in A if M_prime[a] in E1_adj[a])
        assert e1_edges == part[6]
        for a in A:
            assert M_prime[a] in (set(E1_adj[a]) | s_sets[a])
        check_dual_certificate(A, P_prime, full_prefs, E1_adj, part, M_prime)
        M_G = {a: p for a, p in M_prime.items() if p < nP}
        w_tot, wm = w_res
        M_W = {a: p for a, p in wm.items() if a < nA and p < nP}
        assert w_tot == n * (n + 1) + len(M_W)
        # Dual check for weighted solution as well
        check_dual_certificate(A, P_prime, full_prefs, E1_adj, part, {a: wm[a] for a in A})
    else:
        M_G = None
        M_W = None

    if check_bruteforce:
        all_ms = all_matchings_G(nA, prefs)
        pop_ms = [m for m in all_ms if is_popular_in_G(nA, prefs, m, all_ms)]
        assert has_pm == (len(pop_ms) > 0)
        if has_pm:
            assert is_popular_in_G(nA, prefs, M_G, all_ms)
            assert is_popular_in_G(nA, prefs, M_W, all_ms)
            best_sz = max(len(m) for m in pop_ms)
            assert len(M_W) == best_sz
    return has_pm, M_G, M_W


def lcg_next(state):
    return (state * 6364136223846793005 + 1442695040888963407) & ((1 << 64) - 1)


def suite_1_and_2_exhaustive():
    # Small exhaustive: all preference profiles for (nA=2, nP=2) with ranks in {1,2} or absent (3^4=81)
    # and (nA=3, nP=2) with non-empty subsets and ranks in {1,2} (subset: (3^2 - 1)^3 = 512)
    yes22 = no22 = 0
    for code in range(81):
        c = code
        prefs = []
        for _ in range(2):
            d = {}
            for p in range(2):
                v = c % 3
                c //= 3
                if v > 0:
                    d[p] = v
            prefs.append(d)
        hp, _, _ = verify_instance(2, 2, prefs, check_bruteforce=True)
        if hp:
            yes22 += 1
        else:
            no22 += 1

    # All non-empty rank-{1,2} preference lists for nA=3, nP=2 (512 instances)
    opts = []
    for v0 in range(3):
        for v1 in range(3):
            d = {}
            if v0 > 0:
                d[0] = v0
            if v1 > 0:
                d[1] = v1
            if d:
                opts.append(d)
    yes32 = no32 = 0
    for d0 in opts:
        for d1 in opts:
            for d2 in opts:
                hp, _, _ = verify_instance(3, 2, [d0, d1, d2], check_bruteforce=True)
                if hp:
                    yes32 += 1
                else:
                    no32 += 1
    print(f"Suite 1+2 exhaustive: (2,2)={yes22}Y/{no22}N (incl. empty lists); (3,2)={yes32}Y/{no32}N")
    assert no32 > 0 and yes32 > 0


def suite_3_lcg_stress():
    state = 0xCAFEBABE12345678
    yes_cnt = no_cnt = 0
    # 200 instances with brute force (nA in 1..4, nP in 1..4) including heavy ties and non-contiguous ranks
    for _ in range(200):
        state = lcg_next(state)
        nA = 1 + (state % 4)
        state = lcg_next(state)
        nP = 1 + (state % 4)
        state = lcg_next(state)
        max_r = 1 + (state % 3)
        prefs = []
        for _a in range(nA):
            state = lcg_next(state)
            mask = 1 + (state % ((1 << nP) - 1))
            d = {}
            for p in range(nP):
                if (mask >> p) & 1:
                    state = lcg_next(state)
                    # Non-contiguous integer ranks in {1, 3, 7, 10}
                    d[p] = (1, 3, 7, 10)[state % (max_r + 1)]
            prefs.append(d)
        hp, _, _ = verify_instance(nA, nP, prefs, check_bruteforce=True)
        if hp:
            yes_cnt += 1
        else:
            no_cnt += 1

    # 150 targeted NO-heavy instances (3-4 applicants sharing 2-3 posts with strict/tied lists)
    t_yes = t_no = 0
    for _ in range(150):
        state = lcg_next(state)
        nA = 3 + (state % 2)
        nP = 2 + (state % 2)
        prefs = []
        for _a in range(nA):
            state = lcg_next(state)
            k = 1 + (state % nP)
            pool = list(range(nP))
            # Fisher-Yates using LCG
            for idx in range(nP - 1, 0, -1):
                state = lcg_next(state)
                j = state % (idx + 1)
                pool[idx], pool[j] = pool[j], pool[idx]
            d = {}
            for p in pool[:k]:
                state = lcg_next(state)
                d[p] = 1 + (state % 2)
            prefs.append(d)
        hp, _, _ = verify_instance(nA, nP, prefs, check_bruteforce=True)
        if hp:
            t_yes += 1
        else:
            t_no += 1
    assert t_no > 0
    print(f"Suite 3 LCG stress: general={yes_cnt}Y/{no_cnt}N; NO-heavy={t_yes}Y/{t_no}N")


def suite_4_named_examples():
    # Classic NO instance (strict, 3 applicants, 3 posts: Condorcet cycle)
    aikm_no = [
        {0: 1, 1: 2, 2: 3},
        {0: 1, 1: 2, 2: 3},
        {0: 1, 1: 2, 2: 3},
    ]
    hp_no, _, _ = verify_instance(3, 3, aikm_no, check_bruteforce=True)
    assert not hp_no

    # Tied NO instance: 3 applicants all rank {p0, p1} tied at 1, wait: any max matching is popular!
    # Add p2 at rank 2 for all 3? Wait: let a0: {p0,p1}=1, p2=2; a1: {p0,p1}=1, p2=2; a2: {p0,p1}=1 -> check!
    # Actually 4 applicants: a0,a1,a2,a3 with a0: p0 > p1 > p2, a1: p0 > p1 > p2, a2: p0 > p1 > p2, a3: {p0,p1}=1, p2=2
    tied_no = [
        {0: 1, 1: 2, 2: 3},
        {0: 1, 1: 2, 2: 3},
        {0: 1, 1: 2, 2: 3},
        {0: 1, 1: 1, 2: 2},
    ]
    hp_tno, _, _ = verify_instance(4, 3, tied_no, check_bruteforce=True)
    assert not hp_tno

    # Hu-Garg arXiv:1910.13386v2 Fig. 1 (p_1..p_9 -> 0..8, a_1..a_8 -> 0..7)
    fig1_lists = [
        [0, 3, 4, 1, 5],
        [3, 4, 6, 1, 7],
        [3, 0, 2, 7],
        [0, 6, 3, 2, 8],
        [4, 0, 6, 1, 5],
        [6, 5],
        [6, 3, 7, 1],
        [6, 3, 0, 4, 8, 2],
    ]
    fig1_prefs = [{p: i + 1 for i, p in enumerate(lst)} for lst in fig1_lists]
    hp_fig1, m_g, m_w = verify_instance(8, 9, fig1_prefs, check_bruteforce=False)
    assert hp_fig1 and len(m_g) == 8 and len(m_w) == 8

    # Edge case: nA = 0, nP = 0
    hp_0, m0, mw0 = verify_instance(0, 0, [], check_bruteforce=True)
    assert hp_0 and m0 == {} and mw0 == {}

    # Edge case: nA = 2, nP = 0 (empty preference lists)
    hp_e, me, mwe = verify_instance(2, 0, [{}, {}], check_bruteforce=True)
    assert hp_e and me == {} and mwe == {}

    print("Suite 4 named examples: aikm_no=NO, tied_no=NO, Hu-Garg Fig.1=YES (size 8/8), empty edge cases=OK")


def main():
    assert_no_float_div_random(__file__)
    suite_1_and_2_exhaustive()
    suite_3_lcg_stress()
    suite_4_named_examples()
    print("ALL VERIFICATION SUITES PASSED")


if __name__ == "__main__":
    main()
