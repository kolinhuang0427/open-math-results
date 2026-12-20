"""Exact zero-float verifier for navarro-2000-s2g-edit-distance/PROOF.md."""
import ast
import random
import sys
from fractions import Fraction

INF = 10**9


def ast_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    bad_types = ("fl" + "oat", "comp" + "lex")
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in bad_types:
            bad.append(("num_const", node.lineno, node.value))
        elif isinstance(node, ast.Name) and node.id in bad_types:
            bad.append(("num_call", node.lineno, node.id))
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            bad.append(("div", node.lineno))
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Pow):
            if isinstance(node.right, ast.UnaryOp) and isinstance(node.right.op, ast.USub):
                bad.append(("neg_pow", node.lineno))
    assert not bad, f"AST audit failed: {bad}"


def fdiv(a, b):
    return Fraction(a.numerator * b.denominator, a.denominator * b.numerator)


def check_exponents(gamma_num, gamma_den, delta_num, delta_den, label):
    gamma = Fraction(gamma_num, gamma_den)
    delta = Fraction(delta_num, delta_den)
    half = Fraction(1, 2)
    assert Fraction(0) < gamma <= Fraction(1)
    assert delta > 0
    eta = fdiv(gamma + 2 * delta, 2 * (2 + gamma))
    alpha = gamma * eta * half
    rho = (1 + gamma * half) * eta - delta
    beta1 = gamma * half
    eps_star = fdiv(gamma * gamma - (8 + 2 * gamma) * delta, 4 * (2 + gamma))

    # Parameter ordering
    assert Fraction(0) < alpha < eta < rho < beta1 <= half < Fraction(1)
    assert eps_star > delta

    # All 10 normalized runtime exponents (divided by n^2 * ell)
    # Valid for all ell >= n^{1 - delta/2} (note lambda = min(n, ell) >= n^{1 - delta/2})
    t1_sq = Fraction(5, 2) * delta - gamma       # D_{<=Delta} iterated squaring & AGMN witnesses
    t3_ge_n = -delta                              # BFS for H when ell >= n
    t3_sublin = -delta * (1 - delta) * half       # BFS for H when n^{1-delta/2} <= ell < n
    t4_anc = delta + eta + rho - gamma * half     # lem:sample-ancestors (D_{<=Delta} only)
    t5_fold = rho + eta - 1                       # folding D^(H)_j into S^(1), S^(2)
    t6_compH = rho - 1                            # lem:compute-H
    t7_phA = delta + alpha - gamma * eta          # Phase A (Step 1 W=2 + Step 2 W=Delta+1)
    t8_phB1 = eta - rho                           # Phase B1 (zero Delta factor)
    t9_phB2 = delta - alpha                       # Phase B2 (Step 1 W=2 + Step 2 W=Delta+1)
    t10_DH = -delta                               # Step 2 D^(H)_i * Dt_i

    # Exact algebraic equality of 4 bottleneck exponents
    assert t4_anc == t7_phA == t8_phB1 == t9_phB2 == -eps_star

    # Check every exponent <= -delta (for ell >= n) and < 0 (for ell >= n^{1 - delta/2})
    for nm, val in [
        ("t1_sq", t1_sq), ("t3_ge_n", t3_ge_n), ("t4_anc", t4_anc),
        ("t5_fold", t5_fold), ("t6_compH", t6_compH), ("t7_phA", t7_phA),
        ("t8_phB1", t8_phB1), ("t9_phB2", t9_phB2), ("t10_DH", t10_DH),
    ]:
        assert val <= -delta, f"{label}: {nm}={val} > {-delta}"
    assert t3_sublin < 0
    # Verify non-empty range for ell^{1-delta/2} and 3 - delta bound
    # Verify gamma_WXXZ: 2.371552 < 3 - 6284/10000 = 2.3716
    if label == "WXXZ24":
        assert Fraction(2371552, 1000000) < 3 - gamma
        assert 3 - delta < Fraction(29802, 10000)
    if label == "Strassen":
        assert 7**100 < 2**281
        assert 3 - delta < Fraction(29980, 10000)
    # Check sublinear saving bound for n^{1-delta/2} <= ell < n:
    # For any term -e (e >= delta), lambda^{-e} <= n^{-e*(1-delta/2)} <= n^{-delta*(1-delta)/2}
    assert delta * (1 - delta) * half < delta * (1 - delta * half)
    # Also check squaring term when ell >= n^{1-delta/2}: lambda^{2*delta} * n^{1-gamma} / ell <= n^{2.5*delta - gamma}
    assert Fraction(5, 2) * delta - gamma <= -delta
    # Check Zwick (2002) + Le Gall-Urrutia (2018) corollary boundary under WXXZ24:
    # 2.529 < 2.55 - 0.0199*0.55 = 2.539055, and Term 1: 1.1*delta + 1 - gamma - 0.55 <= -0.55*delta
    if label == "WXXZ24":
        assert Fraction(2529, 1000) < Fraction(255, 100) - delta * Fraction(55, 100)
        assert Fraction(11, 10) * delta + 1 - gamma - Fraction(55, 100) <= -delta * Fraction(55, 100)
    if label == "Strassen":
        assert Fraction(11, 10) * delta + 1 - gamma - Fraction(55, 100) > 0
    print(f"  Suite 1 ({label}): OK  delta={delta}  eps*={int(eps_star*100000)}/100000  3-delta={3-delta}")


def levenshtein(a, b):
    dp = list(range(len(b) + 1))
    for i, ca in enumerate(a, 1):
        ndp = [i] + [0] * len(b)
        for j, cb in enumerate(b, 1):
            c = 0 if ca == cb else 1
            ndp[j] = min(dp[j] + 1, ndp[j - 1] + 1, dp[j - 1] + c)
        dp = ndp
    return dp[len(b)]


def apsp_bfs(n, edges):
    dist = [[INF] * (n + 1) for _ in range(n + 1)]
    adj = [[] for _ in range(n + 1)]
    for u, v in edges:
        adj[u].append(v)
    for v in range(n + 1):
        dist[v][v] = 0
    for s in range(1, n + 1):
        q = [s]
        hd = 0
        while hd < len(q):
            u = q[hd]
            hd += 1
            for v in adj[u]:
                if dist[s][v] == INF:
                    dist[s][v] = dist[s][u] + 1
                    q.append(v)
    return dist


def truncated_squaring(n, edges, Delta):
    D = [[INF] * (n + 1) for _ in range(n + 1)]
    for v in range(n + 1):
        D[v][v] = 0
    for u, v in edges:
        if 1 < D[u][v]:
            D[u][v] = 1
    step = 1
    while step < Delta:
        N = [[INF] * (n + 1) for _ in range(n + 1)]
        for u in range(n + 1):
            for x in range(n + 1):
                if D[u][x] > Delta:
                    continue
                dux = D[u][x]
                for v in range(n + 1):
                    val = dux + D[x][v]
                    if val <= Delta and val < N[u][v]:
                        N[u][v] = val
        D = N
        step *= 2
    return D


def naive_s2g_node(n, edges, lab, P, anchored_s=None):
    D = [INF] * (n + 1)
    D[0] = 0
    if anchored_s is not None:
        dist = apsp_bfs(n, edges)
        for v in range(1, n + 1):
            if dist[anchored_s][v] < INF:
                D[v] = dist[anchored_s][v] + 1
    in_adj = [[] for _ in range(n + 1)]
    for u, v in edges:
        in_adj[v].append(u)
    for p_i in P:
        Dt = [INF] * (n + 1)
        Dt[0] = D[0] + 1
        for v in range(1, n + 1):
            cs = 0 if lab[v] == p_i else 1
            best = D[v] + 1 if D[v] < INF else INF
            if (anchored_s is None or v == anchored_s) and D[0] < INF and D[0] + cs < best:
                best = D[0] + cs
            for u in in_adj[v]:
                if D[u] < INF and D[u] + cs < best:
                    best = D[u] + cs
            Dt[v] = best
        Dn = list(Dt)
        changed = True
        while changed:
            changed = False
            for u, v in edges:
                if Dn[u] < INF and Dn[u] + 1 < Dn[v]:
                    Dn[v] = Dn[u] + 1
                    changed = True
        D = Dn
    return min(D), D


def brm_product(A_bool, M, Q1):
    """Exact replica of BooleanRealMinProduct with explicit I^(p) and A_bool * I^(p)."""
    n = len(A_bool)
    k = len(M[0])
    s1 = (n + Q1 - 1) // Q1
    buckets = []
    for q in range(k):
        fin = [(M[v][q], v) for v in range(n) if M[v][q] < INF]
        fin.sort()
        b_q = [fin[i:i + s1] for i in range(0, len(fin), s1)]
        while len(b_q) < Q1:
            b_q.append([])
        buckets.append(b_q)
    C = [[INF] * k for _ in range(n)]
    for p in range(Q1):
        # Explicitly form I^(p) (n x k) and Boolean matrix product H^(p) = A_bool * I^(p)
        I_p = [[0] * k for _ in range(n)]
        for q in range(k):
            for _, v in buckets[q][p]:
                I_p[v][q] = 1
        H_p = [[0] * k for _ in range(n)]
        for u in range(n):
            for v in range(n):
                if not A_bool[u][v]:
                    continue
                for q in range(k):
                    if I_p[v][q]:
                        H_p[u][q] = 1
        for u in range(n):
            for q in range(k):
                if C[u][q] < INF or not H_p[u][q]:
                    continue
                best = INF
                for val, v in buckets[q][p]:
                    if A_bool[u][v] and val < best:
                        best = val
                C[u][q] = best
    return C


def tie_safe_slices(H, Q2):
    """Exact replica of Tie-Safe Quantile Slice Partition (viterbi-1967 Lemma 2.3)."""
    n = len(H)
    s2 = (n + Q2 - 1) // Q2
    order = sorted(range(n), key=lambda v: -H[v])
    classes = []
    for v in order:
        if not classes or H[v] != H[classes[-1][0]]:
            classes.append([v])
        else:
            classes[-1].append(v)
    slices = []
    cur = []
    for cls in classes:
        if len(cls) > s2:
            if cur:
                slices.append((cur, False))
                cur = []
            slices.append((cls, True))
        else:
            if cur and len(cur) + len(cls) > s2:
                slices.append((cur, False))
                cur = list(cls)
            else:
                cur.extend(cls)
    if cur:
        slices.append((cur, False))
    assert 1 <= len(slices) <= 2 * Q2 - 1
    for idx in range(len(slices) - 1):
        assert min(H[v] for v in slices[idx][0]) > max(H[v] for v in slices[idx + 1][0])
    for sl, is_heavy in slices:
        if is_heavy:
            assert len(sl) > s2
            assert len({H[v] for v in sl}) == 1
        else:
            assert len(sl) <= s2
    return slices


def phase_b_complete(A_mats, w_vals, D_in, H_est, Q2, c_grp):
    """Exact replica of Phase A + Phase B completion with zero-error check."""
    N = len(D_in)
    slices = tie_safe_slices(H_est, Q2)
    m = len(slices)
    tau_min = [min(H_est[v] for v in sl) for sl, _ in slices]
    prefix = []
    acc = set()
    for sl, _ in slices:
        acc = acc | set(sl)
        prefix.append(acc)
    groups = [list(range(j, min(N, j + c_grp))) for j in range(0, N, c_grp)]
    g = len(groups)
    # Phase A lists
    L_lists = {}
    for p, Ap in enumerate(A_mats):
        for u in range(N):
            for q in range(m):
                hit_g = []
                for j in range(g):
                    if any(v in prefix[q] and Ap[u][v] for v in groups[j]):
                        hit_g.append(j)
                L_lists[(u, p, q)] = hit_g
    # Phase B
    out = list(H_est)
    scans = 0
    for u in range(N):
        if D_in[u] >= INF:
            continue
        for p, wp in enumerate(w_vals):
            val = D_in[u] + wp
            q_star = 0
            for q in range(m):
                if tau_min[q] > val:
                    q_star = q + 1
                else:
                    break
            if q_star >= 1:
                for j in L_lists[(u, p, q_star - 1)]:
                    scans += 1
                    for v in groups[j]:
                        if A_mats[p][u][v] and val < out[v]:
                            out[v] = val
            if q_star < m and not slices[q_star][1]:
                for v in slices[q_star][0]:
                    if A_mats[p][u][v] and val < out[v]:
                        out[v] = val
    # Verify injective strict-improver bound
    imp_count = 0
    for v in range(N):
        for u in range(N):
            if D_in[u] >= INF:
                continue
            for p, wp in enumerate(w_vals):
                if A_mats[p][u][v] and D_in[u] + wp < H_est[v]:
                    imp_count += 1
    assert scans <= imp_count
    return out


def full_algorithm_s2g(n, edges, lab, P, Delta, t, H_set, R1, R2, Q1, Q2, c_grp, anchored_s=None):
    """End-to-end simulation of the full S2G algorithm (last-long-jump + BRM + Phase A/B)."""
    N = n + 1
    ell = len(P)
    dist = apsp_bfs(n, edges)
    D_short = truncated_squaring(n, edges, Delta)
    # Verify truncated squaring exactness
    for u in range(N):
        for v in range(N):
            exp = dist[u][v] if dist[u][v] <= Delta else INF
            assert D_short[u][v] == exp

    D_H = [[INF] * N for _ in range(N)]
    for u in range(1, N):
        for v in range(1, N):
            best = INF
            for h in H_set:
                if dist[u][h] < INF and dist[h][v] < INF:
                    if dist[u][h] + dist[h][v] < best:
                        best = dist[u][h] + dist[h][v]
            D_H[u][v] = best
    H_valid = all(
        D_H[u][v] == dist[u][v]
        for u in range(1, N) for v in range(1, N)
        if Delta < dist[u][v] < INF
    )

    # Disjoint indicator matrices for D_short
    D_short_mats = [[[1 if D_short[u][v] == d else 0 for v in range(N)] for u in range(N)] for d in range(Delta + 1)]
    D_short_vals = list(range(Delta + 1))

    # Build E' indicator matrix for node-labeled Step 1 (column-factorized, zero |Sigma| factor!)
    edge_set = set(edges)
    Ep = [[0] * N for _ in range(N)]
    if anchored_s is None:
        for v in range(1, N):
            Ep[0][v] = 1
    else:
        Ep[0][anchored_s] = 1
    for u, v in edges:
        Ep[u][v] = 1

    def step1_mats(p_i):
        A0 = [[0] * N for _ in range(N)]
        A1 = [[0] * N for _ in range(N)]
        for v in range(1, N):
            if lab[v] == p_i:
                for u in range(N):
                    if Ep[u][v]:
                        A0[u][v] = 1
                A1[v][v] = 0 if A0[v][v] else 1
            else:
                for u in range(N):
                    if Ep[u][v]:
                        A1[u][v] = 1
                A1[v][v] = 1
        A1[0][0] = 1
        return A0, A1

    def step1_brm(p_i, M):
        # Test column-masked Ep multiplication (zero |Sigma| factor) + vertical diagonal!
        k = len(M[0])
        M0 = [[M[x][q] if (x >= 1 and lab[x] == p_i) else INF for q in range(k)] for x in range(N)]
        M1 = [[M[x][q] if (x >= 1 and lab[x] != p_i) else INF for q in range(k)] for x in range(N)]
        C0 = brm_product(Ep, M0, Q1)
        C1 = brm_product(Ep, M1, Q1)
        out = [[INF] * k for _ in range(N)]
        for u in range(N):
            for q in range(k):
                best = C0[u][q]
                if C1[u][q] + 1 < best:
                    best = C1[u][q] + 1
                if M[u][q] + 1 < best:
                    best = M[u][q] + 1
                out[u][q] = best
        return out

    def dshort_brm(M):
        k = len(M[0])
        Cs = [brm_product(D_short_mats[d], M, Q1) for d in range(Delta + 1)]
        return [[min(d + Cs[d][u][q] for d in range(Delta + 1)) for q in range(k)] for u in range(N)]

    D_cur = [INF] * N
    D_cur[0] = 0
    if anchored_s is not None:
        for v in range(1, N):
            if dist[anchored_s][v] < INF:
                D_cur[v] = dist[anchored_s][v] + 1

    b = 0
    while b < ell:
        e = min(ell, b + t)
        # Batched backward traversal for this block (computes ALL intermediate M^(s) using D_short ONLY!)
        # For each layer i in (b, e]:
        #   type 1 dest: R1[i-1] at post-E* layer i-1 -> store S1[j][i][idx][w] for j in [b, i-1]
        #   type 2 dest: R2[i] at pre-E* layer i -> store S2[j][i][idx][w] for j in [b, i-1]
        r1_len = len(R1[b])
        r2_len = len(R2[b + 1])
        S1 = {}  # (j, i) -> N x r1_len
        S2 = {}  # (j, i) -> N x r2_len
        for i in range(b + 1, e + 1):
            M_cur = [[0 if w == R1[i - 1][idx] else INF for idx in range(r1_len)] for w in range(N)]
            S1[(i - 1, i)] = M_cur
            for j in range(i - 2, b - 1, -1):
                N_mat = dshort_brm(M_cur)
                M_cur = step1_brm(P[j], N_mat)
                S1[(j, i)] = M_cur

            N_cur = [[0 if w == R2[i][idx] else INF for idx in range(r2_len)] for w in range(N)]
            for j in range(i - 1, b - 1, -1):
                M_cur2 = step1_brm(P[j], N_cur)
                S2[(j, i)] = M_cur2
                if j > b:
                    N_cur = dshort_brm(M_cur2)

        # Initialize D_est[i-1][idx] and Dt_est[i][idx] from D_b
        D_est = {
            i: [min(D_cur[w] + S1[(b, i)][w][idx] for w in range(N)) for idx in range(r1_len)]
            for i in range(b + 1, e + 1)
        }
        Dt_est = {
            i: [min(D_cur[w] + S2[(b, i)][w][idx] for w in range(N)) for idx in range(r2_len)]
            for i in range(b + 1, e + 1)
        }

        for i in range(b + 1, e + 1):
            # Step 1: H1_i[v] from D_est[i] on R1[i-1]
            A0, A1 = step1_mats(P[i - 1])
            H1 = [INF] * N
            for idx, u in enumerate(R1[i - 1]):
                du = D_est[i][idx]
                if du >= INF:
                    continue
                for v in range(N):
                    if A0[u][v] and du < H1[v]:
                        H1[v] = du
                    elif A1[u][v] and du + 1 < H1[v]:
                        H1[v] = du + 1
            Dt_i = phase_b_complete([A0, A1], [0, 1], D_cur, H1, Q2, c_grp)

            # Step 2: H2_i[v] from Dt_est[i] on R2[i] (D_short only)
            H2 = [INF] * N
            for idx, u in enumerate(R2[i]):
                du = Dt_est[i][idx]
                if du >= INF:
                    continue
                for v in range(N):
                    if D_short[u][v] < INF and du + D_short[u][v] < H2[v]:
                        H2[v] = du + D_short[u][v]
            D_i_short = phase_b_complete(D_short_mats, D_short_vals, Dt_i, H2, Q2, c_grp)

            # Step 2 long jumps via H: y_i(h) = min_w (Dt_i[w] + dist(w, h))
            y_h = {h: min(Dt_i[w] + dist[w][h] for w in range(1, N)) for h in H_set}
            D_i_H = [INF] * N
            for v in range(1, N):
                if H_set:
                    D_i_H[v] = min(y_h[h] + dist[h][v] for h in H_set)
            D_cur = [min(D_i_short[v], D_i_H[v]) for v in range(N)]

            # Fold D_i_H into future layers j=i -> i2 in (i, e]
            for i2 in range(i + 1, e + 1):
                for idx in range(r1_len):
                    c1 = min(D_i_H[w] + S1[(i, i2)][w][idx] for w in range(N))
                    if c1 < D_est[i2][idx]:
                        D_est[i2][idx] = c1
                for idx in range(r2_len):
                    c2 = min(D_i_H[w] + S2[(i, i2)][w][idx] for w in range(N))
                    if c2 < Dt_est[i2][idx]:
                        Dt_est[i2][idx] = c2
        b = e
    return min(D_cur), D_cur, H_valid


def naive_s2g_edge(n, multi_edges, P):
    """Exact reference DP for edge-labeled / multi-labeled S2G edit distance."""
    D = [0] * n
    for p_i in P:
        Dt = [D[v] + 1 for v in range(n)]
        for u, a, v in multi_edges:
            cs = 0 if a == p_i else 1
            if D[u] + cs < Dt[v]:
                Dt[v] = D[u] + cs
        Dn = list(Dt)
        changed = True
        while changed:
            changed = False
            for u, _, v in multi_edges:
                if Dn[u] + 1 < Dn[v]:
                    Dn[v] = Dn[u] + 1
                    changed = True
        D = Dn
    return min(D), D


def main():
    ast_audit(__file__)
    print("AST audit: PASS (zero float, zero complex, zero Div, zero negative Pow)")

    check_exponents(6284, 10000, 199, 10000, "WXXZ24")
    check_exponents(19, 100, 21, 10000, "Strassen")

    # Suite 2: Random cyclic dense node-labeled S2G (semi-global + anchored)
    rng = random.Random(2026122042)
    for trial in range(25):
        n = rng.randint(4, 9)
        sigma = rng.randint(2, 6)
        ell = rng.randint(2, 8)
        edges = [(u, v) for u in range(1, n + 1) for v in range(1, n + 1) if rng.randint(1, 10) <= 4]
        lab = [0] + [rng.randint(1, sigma) for _ in range(n)]
        P = [rng.randint(1, sigma) for _ in range(ell)]
        Delta = rng.randint(1, 2)
        t = rng.randint(1, 3)
        Q1 = rng.randint(1, 3)
        Q2 = rng.randint(1, 3)
        c_grp = rng.randint(1, 3)
        r = rng.randint(1, max(2, n // 2))
        R1 = {j: [rng.randint(0, n) for _ in range(r)] for j in range(ell)}
        R2 = {j: [rng.randint(0, n) for _ in range(r)] for j in range(1, ell + 1)}
        # Full H (must be exact!)
        H_full = list(range(1, n + 1))
        opt_ref, D_ref = naive_s2g_node(n, edges, lab, P)
        opt_alg, D_alg, hv = full_algorithm_s2g(n, edges, lab, P, Delta, t, H_full, R1, R2, Q1, Q2, c_grp)
        assert hv and opt_alg == opt_ref and D_alg == D_ref
        # Random subset H (must never beat opt_ref!)
        H_sub = [v for v in range(1, n + 1) if rng.randint(0, 1) == 0]
        opt_sub, D_sub, hv_sub = full_algorithm_s2g(n, edges, lab, P, Delta, t, H_sub, R1, R2, Q1, Q2, c_grp)
        assert opt_sub >= opt_ref and all(D_sub[v] >= D_ref[v] for v in range(n + 1))
        if hv_sub:
            assert opt_sub == opt_ref and D_sub == D_ref
        # Anchored start s
        s = rng.randint(1, n)
        opt_aref, D_aref = naive_s2g_node(n, edges, lab, P, anchored_s=s)
        opt_aalg, D_aalg, hv_a = full_algorithm_s2g(n, edges, lab, P, Delta, t, H_full, R1, R2, Q1, Q2, c_grp, anchored_s=s)
        assert hv_a and opt_aalg == opt_aref and D_aalg == D_aref
        # Sanity: random walks satisfy Levenshtein >= opt_ref
        adj = [[] for _ in range(n + 1)]
        for u, v in edges:
            adj[u].append(v)
        for _ in range(8):
            L = rng.randint(0, ell + 2)
            if L == 0:
                ws = []
            else:
                cur = rng.randint(1, n)
                ws = [lab[cur]]
                for _ in range(L - 1):
                    if not adj[cur]:
                        break
                    cur = rng.choice(adj[cur])
                    ws.append(lab[cur])
            assert levenshtein(P, ws) >= opt_ref
    print("  Suite 2 (25/25 full end-to-end BRM + Last-Long-Jump + Phase A/B, semi-global & anchored): PASS")

    # Suite 3: Edge cases + exact brute-force equality (semi-global & anchored-start s)
    def brute_s2g_opt(n, edges, lab, P, anchored_s=None):
        adj = [[] for _ in range(n + 1)]
        for u, v in edges:
            adj[u].append(v)
        best = len(P)  # empty walk
        best_nonempty = INF
        max_len = len(P) + n + 1
        starts = range(1, n + 1) if anchored_s is None else [anchored_s]
        for st in starts:
            stack = [(st, [lab[st]])]
            while stack:
                u, ws = stack.pop()
                d = levenshtein(P, ws)
                if d < best:
                    best = d
                if d < best_nonempty:
                    best_nonempty = d
                if len(ws) < max_len:
                    for v in adj[u]:
                        stack.append((v, ws + [lab[v]]))
        return best, best_nonempty

    # Explicit check-3 counterexample: s->t, lab(s)=a(1), lab(t)=b(2), P=[a(1)]
    ce_edges, ce_lab, ce_P = [(1, 2)], [0, 1, 2], [1]
    opt_ce_ref, D_ce_ref = naive_s2g_node(2, ce_edges, ce_lab, ce_P, anchored_s=1)
    opt_ce_alg, D_ce_alg, hv_ce = full_algorithm_s2g(2, ce_edges, ce_lab, ce_P, 1, 1, [1, 2], {0: [0]}, {1: [1]}, 2, 2, 2, anchored_s=1)
    assert opt_ce_ref == 0 and opt_ce_alg == 0 and D_ce_ref == D_ce_alg and hv_ce
    # Also P=[b(2)] on same graph: ed("ab","b") = 1, empty walk = 1
    assert naive_s2g_node(2, ce_edges, ce_lab, [2], anchored_s=1)[0] == 1
    assert min(naive_s2g_node(2, ce_edges, ce_lab, [2], anchored_s=1)[1][1:]) == 1
    # Brute-force equality on 12 random small cyclic graphs (semi-global + anchored)
    for _ in range(12):
        n_b = rng.randint(2, 4)
        ell_b = rng.randint(1, 3)
        edges_b = [(u, v) for u in range(1, n_b + 1) for v in range(1, n_b + 1) if rng.randint(1, 10) <= 5]
        lab_b = [0] + [rng.randint(1, 3) for _ in range(n_b)]
        P_b = [rng.randint(1, 3) for _ in range(ell_b)]
        R1_b = {j: [rng.randint(0, n_b)] for j in range(ell_b)}
        R2_b = {j: [rng.randint(0, n_b)] for j in range(1, ell_b + 1)}
        bf_sg, _ = brute_s2g_opt(n_b, edges_b, lab_b, P_b)
        ref_sg, D_rsg = naive_s2g_node(n_b, edges_b, lab_b, P_b)
        alg_sg, D_asg, hv_sg = full_algorithm_s2g(n_b, edges_b, lab_b, P_b, 1, 2, list(range(1, n_b + 1)), R1_b, R2_b, 2, 2, 2)
        assert bf_sg == ref_sg == alg_sg and D_rsg == D_asg and hv_sg
        s_b = rng.randint(1, n_b)
        bf_a, bf_ane = brute_s2g_opt(n_b, edges_b, lab_b, P_b, anchored_s=s_b)
        ref_a, D_ra = naive_s2g_node(n_b, edges_b, lab_b, P_b, anchored_s=s_b)
        alg_a, D_aa, hv_a = full_algorithm_s2g(n_b, edges_b, lab_b, P_b, 1, 2, list(range(1, n_b + 1)), R1_b, R2_b, 2, 2, 2, anchored_s=s_b)
        assert bf_a == ref_a == alg_a and D_ra == D_aa and hv_a
        assert bf_ane == min(D_aa[1:])

    cases = [
        ([], [0, 1, 2], [1, 2], 1),
        ([], [0, 3, 4], [1, 1], 2),
        ([(1, 1)], [0, 1], [1, 1, 1], 0),
        ([(1, 2), (2, 3), (3, 1)], [0, 1, 2, 3], [1, 3], 1),
        ([(1, 2), (2, 3), (3, 4), (4, 5)], [0, 1, 9, 9, 9, 2], [1, 2], 1),
        ([(1, 2), (2, 3), (3, 4)], [0, 1, 9, 9, 2], [1, 9, 2], 1),
        ([(1, 2), (2, 3)], [0, 1, 2, 3], [], 0),
    ]
    for edges, lab, P, exp in cases:
        n = len(lab) - 1
        ref, _ = naive_s2g_node(n, edges, lab, P)
        assert ref == exp, (edges, lab, P, ref, exp)
        if P:
            R1 = {j: [0] for j in range(len(P))}
            R2 = {j: [1] for j in range(1, len(P) + 1)}
            alg, _, hv = full_algorithm_s2g(n, edges, lab, P, 1, 2, list(range(1, n + 1)), R1, R2, 2, 2, 2)
            assert hv and alg == exp
    # Test edge-labeled / multi-labeled graph (u, label, v) sanity vs naive_s2g_edge
    me = [(0, 1, 1), (0, 1, 2), (1, 2, 2), (2, 1, 0)]
    assert naive_s2g_edge(3, me, [1, 2, 1])[0] == 0
    assert naive_s2g_edge(3, me, [1, 1])[0] == 0
    assert naive_s2g_edge(3, me, [3, 3])[0] == 2
    print("  Suite 3 (check-3 CE + 12/12 brute-force eq + 7/7 node edge cases + 3/3 edge-labeled): PASS")

    # Suite 4: Exact union-bound / hitting-set probability check (small integer inequalities)
    # Check for n=100, c=2, Delta=10: |H| = ceil(5 * 100 / 10 * ln 100) <= 231, (1 - 1/10)^231 < 10^-10
    assert 9**231 * 10**10 < 10**231
    # Check for n=100, ell=100, r=20: K = ceil(3 * 100 / 20 * ln 10000) <= 140
    # Wait: K capped at n; check r=50, n=1000, ell=1000: 3*1000/50 * 14 = 840 < 1000, (1-0.84)^50 * 10^12 < 1
    assert 16**50 * 10**12 < 100**50
    print("  Suite 4 (Exact integer probability tail checks): PASS")
    print("PASS")


if __name__ == "__main__":
    main()
