"""Exact-arithmetic mechanical verification for Bollig (2000 / ECCC TR00-048):
Exponential separation between unrestricted OR-BP1 and guess-and-verify BP1.

Pure Python stdlib using exact int and fractions.Fraction only:
zero floats, zero complex, zero ast.Div (/), zero ast.Pow (**), zero pow(),
zero random, zero third-party imports.
"""

from collections import deque
from fractions import Fraction
import itertools
import math


def int_pow(base, exp):
    """Exact integer exponentiation without ** or pow()."""
    if exp < 0:
        raise ValueError("negative integer exponent")
    result = 1
    b = base
    e = exp
    while e > 0:
        if e & 1:
            result = result * b
        e = e >> 1
        if e > 0:
            b = b * b
    return result


def frac_pow(f, exp):
    """Exact Fraction exponentiation without ** or pow()."""
    if exp < 0:
        raise ValueError("negative Fraction exponent")
    return Fraction(int_pow(f.numerator, exp), int_pow(f.denominator, exp))


def ceil_div(a, b):
    """Exact ceiling division ceil(a / b) for integers a >= 0, b > 0."""
    return (a + b - 1) // b


class DeterministicLCG:
    """Pure-integer 64-bit LCG (no random module)."""

    def __init__(self, seed):
        self.state = seed & ((1 << 64) - 1)

    def next_u64(self):
        self.state = (
            self.state * 6364136223846793005 + 1442695040888963407
        ) & ((1 << 64) - 1)
        return self.state

    def randbelow(self, bound):
        return self.next_u64() % bound


# =============================================================================
# Core Boolean Functions: P_n, R_n, C_n, S_n, F_{m,n}
# =============================================================================


def eval_path_parity(n, bits):
    acc = 0
    for j in range(n - 1):
        acc ^= bits[j] & bits[j + 1]
    return acc


def eval_R_C_S(n, bits):
    """Evaluate R_n, C_n, S_n on a row-major list of n*n bits."""
    R = 0
    for i in range(n):
        row_off = i * n
        for j in range(n - 1):
            R ^= bits[row_off + j] & bits[row_off + j + 1]
    C = 0
    for j in range(n):
        for i in range(n - 1):
            C ^= bits[i * n + j] & bits[(i + 1) * n + j]
    S = 1 if (R or C) else 0
    return R, C, S


def eval_F(m, n, bits):
    blk = n * n
    for k in range(m):
        _, _, S = eval_R_C_S(n, bits[k * blk : (k + 1) * blk])
        if S == 0:
            return 0
    return 1


# =============================================================================
# Branching Program Helpers (OR-BP1, Deterministic BP1, Contraction, Rectangles)
# =============================================================================


def build_single_obdd_reachable(n, block_offset, transpose):
    """Build reachable deterministic OBDD for R_n (transpose=False) or C_n (True).

    Returns (source_id, nodes_dict) where:
      nodes_dict[nid] = ("VAR", var_idx, child0, child1)
    and sink targets are the sentinels ("EXIT", 0) and ("EXIT", 1).
    """
    start = (1, 1, 0, 0)  # (i, j, parity, prev_bit); at j=1 prev_bit is canonical 0
    adj = {}
    q = deque([start])
    seen = {start}
    while q:
        st = q.popleft()
        i, j, p, a = st
        if not transpose:
            var_idx = block_offset + (i - 1) * n + (j - 1)
        else:
            var_idx = block_offset + (j - 1) * n + (i - 1)
        ch = []
        for b in (0, 1):
            p2 = (p ^ (a & b)) if j >= 2 else p
            if j < n:
                nxt = (i, j + 1, p2, b)
            elif i < n:
                nxt = (i + 1, 1, p2, 0)
            else:
                nxt = ("EXIT", p2)
            ch.append(nxt)
            if nxt[0] != "EXIT" and nxt not in seen:
                seen.add(nxt)
                q.append(nxt)
        adj[st] = ("VAR", var_idx, ch[0], ch[1])
    return start, adj


def build_G_mn(m, n):
    """Construct the exact linear-size syntactic OR-BP1 G_{m,n} for F_{m,n}.

    Returns (source, nodes) where nodes maps node_id -> tuple:
      - ("SINK", 0) or ("SINK", 1)
      - ("OR", child0, child1)
      - ("VAR", var_idx, child0, child1)
    """
    nodes = {}
    t0 = ("SINK", 0)
    t1 = ("SINK", 1)
    nodes[t0] = ("SINK", 0)
    nodes[t1] = ("SINK", 1)

    blk = n * n
    for k in range(m):
        next_target = ("OR", k + 1) if k + 1 < m else t1
        r_src, r_adj = build_single_obdd_reachable(n, k * blk, False)
        c_src, c_adj = build_single_obdd_reachable(n, k * blk, True)

        def remap(tag, st):
            if st[0] == "EXIT":
                return next_target if st[1] == 1 else t0
            return (k, tag, st)

        for st, (_, var_idx, c0, c1) in r_adj.items():
            nodes[(k, "R", st)] = ("VAR", var_idx, remap("R", c0), remap("R", c1))
        for st, (_, var_idx, c0, c1) in c_adj.items():
            nodes[(k, "C", st)] = ("VAR", var_idx, remap("C", c0), remap("C", c1))

        nodes[("OR", k)] = ("OR", (k, "R", r_src), (k, "C", c_src))

    return ("OR", 0), nodes


def check_dag_reachability_and_read_once(source, nodes):
    """Verify unique source, full reachability, acyclicity, and syntactic read-once.

    Syntactic read-once on EVERY directed path is exact-checked via DAG DP:
    past_mask[v] = bitmask of variables tested strictly before v on SOME path from source.
    Every path tests each variable <= 1 time iff for every VAR node v,
    (past_mask[v] >> var_v) & 1 == 0.
    """
    # Reachability BFS
    reach = {source}
    q = deque([source])
    while q:
        u = q.popleft()
        info = nodes[u]
        if info[0] == "SINK":
            continue
        children = (info[1], info[2]) if info[0] == "OR" else (info[2], info[3])
        for w in children:
            assert w in nodes, f"dangling edge target {w}"
            if w not in reach:
                reach.add(w)
                q.append(w)
    assert len(reach) == len(nodes), "unreachable nodes present"

    # In-degree check and Kahn topological sort
    indeg = {u: 0 for u in nodes}
    for u, info in nodes.items():
        if info[0] == "SINK":
            continue
        children = (info[1], info[2]) if info[0] == "OR" else (info[2], info[3])
        for w in children:
            indeg[w] += 1

    zero_indeg = [u for u, d in indeg.items() if d == 0]
    assert zero_indeg == [source], f"expected unique source {source}, got {zero_indeg}"

    topo = []
    q = deque([source])
    rem = dict(indeg)
    while q:
        u = q.popleft()
        topo.append(u)
        info = nodes[u]
        if info[0] == "SINK":
            continue
        children = (info[1], info[2]) if info[0] == "OR" else (info[2], info[3])
        for w in children:
            rem[w] -= 1
            if rem[w] == 0:
                q.append(w)
    assert len(topo) == len(nodes), "graph is not acyclic"

    # Syntactic read-once exact check over ALL directed paths
    past_mask = {u: 0 for u in nodes}
    for u in topo:
        info = nodes[u]
        if info[0] == "SINK":
            continue
        if info[0] == "OR":
            pm = past_mask[u]
            past_mask[info[1]] |= pm
            past_mask[info[2]] |= pm
        else:
            var_idx = info[1]
            assert ((past_mask[u] >> var_idx) & 1) == 0, (
                f"read-once violated at node {u} for var {var_idx}"
            )
            pm_next = past_mask[u] | (1 << var_idx)
            past_mask[info[2]] |= pm_next
            past_mask[info[3]] |= pm_next

    return topo


def eval_or_bp(source, nodes, bits):
    """Evaluate OR-BP1 by exact DP (equivalently reachability of SINK 1)."""
    memo = {}

    def go(u):
        if u in memo:
            return memo[u]
        info = nodes[u]
        if info[0] == "SINK":
            val = info[1]
        elif info[0] == "OR":
            val = 1 if (go(info[1]) or go(info[2])) else 0
        else:
            child = info[3] if bits[info[1]] == 1 else info[2]
            val = go(child)
        memo[u] = val
        return val

    return go(source)


def eval_det_bp(source, nodes, bits):
    """Evaluate deterministic BP along its unique computation path."""
    cur = source
    while True:
        info = nodes[cur]
        if info[0] == "SINK":
            return info[1]
        assert info[0] == "VAR"
        cur = info[3] if bits[info[1]] == 1 else info[2]


def contract_det_bp(source, nodes, keep_vars, fixed_assignment):
    """Proposition 3: reverse-topological contraction of a deterministic BP1.

    fixed_assignment maps var_idx (not in keep_vars) -> bit in {0, 1}.
    Returns (new_source, new_nodes) on variables in keep_vars.
    """
    keep_set = set(keep_vars)
    # Topological sort on reachable subgraph
    reach = {source}
    q = deque([source])
    while q:
        u = q.popleft()
        info = nodes[u]
        if info[0] == "VAR":
            for w in (info[2], info[3]):
                if w not in reach:
                    reach.add(w)
                    q.append(w)

    indeg = {u: 0 for u in reach}
    for u in reach:
        info = nodes[u]
        if info[0] == "VAR":
            indeg[info[2]] += 1
            indeg[info[3]] += 1
    topo = []
    q = deque([u for u in reach if indeg[u] == 0])
    while q:
        u = q.popleft()
        topo.append(u)
        info = nodes[u]
        if info[0] == "VAR":
            for w in (info[2], info[3]):
                indeg[w] -= 1
                if indeg[w] == 0:
                    q.append(w)
    assert len(topo) == len(reach)

    phi = {}
    for u in reversed(topo):
        info = nodes[u]
        if info[0] == "SINK" or info[1] in keep_set:
            phi[u] = u
        else:
            b = fixed_assignment[info[1]]
            child = info[3] if b == 1 else info[2]
            phi[u] = phi[child]

    new_source = phi[source]
    # Keep only nodes reachable from new_source in contracted graph
    new_nodes = {}
    q = deque([new_source])
    seen = {new_source}
    while q:
        u = q.popleft()
        info = nodes[u]
        if info[0] == "SINK":
            new_nodes[u] = info
        else:
            c0 = phi[info[2]]
            c1 = phi[info[3]]
            new_nodes[u] = ("VAR", info[1], c0, c1)
            for w in (c0, c1):
                if w not in seen:
                    seen.add(w)
                    q.append(w)
    return new_source, new_nodes


def decompose_det_bp1_to_balanced_rectangles(source, nodes, all_vars, k):
    """Lemma 5: exact Past/Fut disjoint balanced rectangle decomposition.

    all_vars is an ordered list of M variable indices; 1 <= k <= M - 1.
    Returns list of (U_set, V_set, A_set_on_P, P_list, C_set_on_F, F_list, label)
    where each rectangle R is {y : y|_P in A_set and y|_F in C_set} with
    P subset U, F subset V, |U| = k, |V| = M - k.
    """
    M = len(all_vars)
    assert 1 <= k <= M - 1

    # Step 1: restrict to reachable nodes and merge 0-sinks and 1-sinks
    reach = {source}
    q = deque([source])
    while q:
        u = q.popleft()
        info = nodes[u]
        if info[0] == "VAR":
            for w in (info[2], info[3]):
                if w not in reach:
                    reach.add(w)
                    q.append(w)

    T0 = ("MERGED_SINK", 0)
    T1 = ("MERGED_SINK", 1)

    def map_sink(u):
        info = nodes[u]
        if info[0] == "SINK":
            return T1 if info[1] == 1 else T0
        return u

    simp_src = map_sink(source)
    simp = {}
    has_t1 = False
    for u in reach:
        info = nodes[u]
        if info[0] == "SINK":
            snode = T1 if info[1] == 1 else T0
            simp[snode] = ("SINK", info[1])
            if info[1] == 1:
                has_t1 = True
        else:
            simp[u] = ("VAR", info[1], map_sink(info[2]), map_sink(info[3]))

    if not has_t1:
        return []

    topo = check_dag_reachability_and_read_once(simp_src, simp)

    # Compute exact Past(v) and Fut(v) sets
    past = {u: set() for u in simp}
    for u in topo:
        info = simp[u]
        if info[0] == "VAR":
            p_next = past[u] | {info[1]}
            past[info[2]] |= p_next
            past[info[3]] |= p_next

    fut = {u: set() for u in simp}
    for u in reversed(topo):
        info = simp[u]
        if info[0] == "VAR":
            fut[u] = {info[1]} | fut[info[2]] | fut[info[3]]

    # Verify Lemma 5 invariants: Past(v) cap Fut(v) == empty and strict edge monotonicity
    for u, info in simp.items():
        assert past[u].isdisjoint(fut[u]), f"Past/Fut overlap at {u}"
        if info[0] == "VAR":
            assert len(past[info[2]]) >= len(past[u]) + 1
            assert len(past[info[3]]) >= len(past[u]) + 1

    all_vars_set = set(all_vars)

    def make_partition(P_set, F_set):
        assert P_set.isdisjoint(F_set)
        assert len(P_set) <= k and len(F_set) <= M - k
        rem = [v for v in all_vars if v not in P_set and v not in F_set]
        need = k - len(P_set)
        U_set = set(P_set) | set(rem[:need])
        V_set = all_vars_set - U_set
        assert len(U_set) == k and len(V_set) == M - k
        assert P_set.issubset(U_set) and F_set.issubset(V_set)
        return U_set, V_set

    # Helper: exact set of assignments on P_list reaching target_edge=(u,b) or target_node
    def assignments_reaching_node_or_edge(P_list, target_u, req_bit):
        P_index = {v: idx for idx, v in enumerate(P_list)}
        acc = set()
        for mask in range(1 << len(P_list)):
            cur = simp_src
            hit = False
            while True:
                if req_bit is None and cur == target_u:
                    hit = True
                    break
                info = simp[cur]
                if info[0] == "SINK":
                    break
                v = info[1]
                if v not in P_index:
                    break
                b = (mask >> P_index[v]) & 1
                if req_bit is not None and cur == target_u and b == req_bit:
                    hit = True
                    break
                cur = info[3] if b == 1 else info[2]
            if hit:
                acc.add(mask)
        return acc

    def assignments_accepting_from(start_w, F_list):
        F_index = {v: idx for idx, v in enumerate(F_list)}
        acc = set()
        for mask in range(1 << len(F_list)):
            cur = start_w
            while True:
                info = simp[cur]
                if info[0] == "SINK":
                    if info[1] == 1:
                        acc.add(mask)
                    break
                b = (mask >> F_index[info[1]]) & 1
                cur = info[3] if b == 1 else info[2]
            # loop ends at sink
        return acc

    # Case A: |Past(t1)| < k
    if len(past[T1]) < k:
        P_set = past[T1]
        F_set = set()
        U_set, V_set = make_partition(P_set, F_set)
        P_list = sorted(P_set)
        A_set = assignments_reaching_node_or_edge(P_list, T1, None)
        return [(U_set, V_set, A_set, P_list, {0}, [], "CaseA_sink")]

    # Case B: |Past(t1)| >= k
    rects = []
    for u in topo:
        info = simp[u]
        if info[0] != "VAR":
            continue
        if len(past[u]) >= k:
            continue
        for b, w in ((0, info[2]), (1, info[3])):
            if len(past[w]) >= k:
                P_set = past[u] | {info[1]}
                F_set = fut[w]
                U_set, V_set = make_partition(P_set, F_set)
                P_list = sorted(P_set)
                F_list = sorted(F_set)
                A_set = assignments_reaching_node_or_edge(P_list, u, b)
                C_set = assignments_accepting_from(w, F_list)
                rects.append((U_set, V_set, A_set, P_list, C_set, F_list, (u, b, w)))
    return rects


def rect_contains(rect, bits):
    _, _, A_set, P_list, C_set, F_list, _ = rect
    pmask = 0
    for idx, v in enumerate(P_list):
        if bits[v]:
            pmask |= 1 << idx
    if pmask not in A_set:
        return False
    fmask = 0
    for idx, v in enumerate(F_list):
        if bits[v]:
            fmask |= 1 << idx
    return fmask in C_set


# =============================================================================
# Suite 1: Linear-Size OR-BP1 Construction & Exact Evaluation
# =============================================================================


def verify_suite_1():
    print("[Suite 1] Verifying explicit OR-BP1 G_{m,n} construction & evaluation...")

    # Exhaustive truth-table verification for small (m, n)
    for m, n in [(1, 2), (1, 3), (1, 4), (2, 2)]:
        src, nodes = build_G_mn(m, n)
        check_dag_reachability_and_read_once(src, nodes)
        expected_size = (19 * m + 2) if n == 2 else (m * (8 * n * n - 4 * n - 7) + 2)
        assert len(nodes) == expected_size, (
            f"size mismatch for (m={m},n={n}): {len(nodes)} != {expected_size}"
        )
        assert len(nodes) < 8 * m * n * n

        N0 = m * n * n
        for mask in range(1 << N0):
            bits = [(mask >> idx) & 1 for idx in range(N0)]
            v_bp = eval_or_bp(src, nodes, bits)
            v_ref = eval_F(m, n, bits)
            assert v_bp == v_ref, f"eval mismatch at (m={m},n={n}), mask={mask}"

    # Deterministic LCG spot-checks on (2, 3) and (3, 2) (18 and 12 variables)
    lcg = DeterministicLCG(2026121101)
    for m, n in [(2, 3), (3, 2)]:
        src, nodes = build_G_mn(m, n)
        check_dag_reachability_and_read_once(src, nodes)
        expected_size = (19 * m + 2) if n == 2 else (m * (8 * n * n - 4 * n - 7) + 2)
        assert len(nodes) == expected_size
        assert len(nodes) < 8 * m * n * n
        N0 = m * n * n
        for _ in range(4096):
            bits = [int(lcg.next_u64() & 1) for _ in range(N0)]
            assert eval_or_bp(src, nodes, bits) == eval_F(m, n, bits)

    # Structural & exact size verification for larger (m, n) including N >= 512 regime
    for m, n in [(1, 8), (2, 16), (3, 24), (4, 32)]:
        src, nodes = build_G_mn(m, n)
        check_dag_reachability_and_read_once(src, nodes)
        expected_size = m * (8 * n * n - 4 * n - 7) + 2
        assert len(nodes) == expected_size
        assert len(nodes) < 8 * m * n * n
        assert len(nodes) < 9 * m * n * n

    print("  [OK] G_{m,n}: unique source, DAG, syntactic read-once, exact size < 8N, exact eval.")


# =============================================================================
# Suite 2: Exact Biases, 2-Step Recurrence, Transfer Matrix & n >= 8 Bounds
# =============================================================================


def exact_grid_xor_bias_transfer(n):
    """Exact sum_{Y in {0,1}^{n x n}} (-1)^{R_n(Y) xor C_n(Y)} via exact integer WHT."""
    size = 1 << n
    row_sign = [0] * size
    for r in range(size):
        # adjacent bit pairs in row r: popcount(r & (r >> 1)) mod 2
        adj = (r & (r >> 1)).bit_count() & 1
        row_sign[r] = -1 if adj else 1

    vec = list(row_sign)  # after row 1
    for _ in range(n - 1):
        # In-place exact integer Walsh-Hadamard transform: w[r'] = sum_r (-1)^{<r, r'>} vec[r]
        step = 1
        while step < size:
            jump = step << 1
            for start in range(0, size, jump):
                for j in range(step):
                    a = vec[start + j]
                    b = vec[start + j + step]
                    vec[start + j] = a + b
                    vec[start + j + step] = a - b
            step = jump
        for r in range(size):
            vec[r] = vec[r] * row_sign[r]

    total_sum = sum(vec)
    return Fraction(total_sum, 1 << (n * n))


def exact_grid_xor_bias_direct_tm(n):
    """Independent O(4^n) direct transfer matrix sum for cross-checking WHT."""
    size = 1 << n
    row_sign = [-1 if ((r & (r >> 1)).bit_count() & 1) else 1 for r in range(size)]
    vec = list(row_sign)
    for _ in range(n - 1):
        nxt = [0] * size
        for r2 in range(size):
            acc = 0
            for r1 in range(size):
                sgn = -1 if ((r1 & r2).bit_count() & 1) else 1
                acc += vec[r1] * sgn
            nxt[r2] = acc * row_sign[r2]
        vec = nxt
    return Fraction(sum(vec), 1 << (n * n))


def verify_suite_2():
    print("[Suite 2] Verifying exact biases, 2-step recurrence, and n >= 8 bounds...")

    # Lemma 1: exhaustive path parity bias mu_n = 2^{-floor(n/2)} and mu_n = (1/2) mu_{n-2}
    mu = {}
    for n in range(1, 13):
        s = 0
        for mask in range(1 << n):
            bits = [(mask >> j) & 1 for j in range(n)]
            p = eval_path_parity(n, bits)
            s += -1 if p else 1
        mu[n] = Fraction(s, 1 << n)
        assert mu[n] == Fraction(1, 1 << (n // 2)), f"mu_{n} mismatch"
        if n >= 3:
            assert mu[n] == Fraction(1, 2) * mu[n - 2]

    # Exhaustive 2^{n^2} verification for n = 2, 3, 4 and cross-check vs transfer matrix
    for n in (2, 3, 4):
        M = n * n
        tot = 1 << M
        sum_R = 0
        sum_C = 0
        sum_RC = 0
        cnt_S = 0
        cnt_E = 0
        for mask in range(tot):
            bits = [(mask >> idx) & 1 for idx in range(M)]
            R, C, S = eval_R_C_S(n, bits)
            sum_R += -1 if R else 1
            sum_C += -1 if C else 1
            sum_RC += -1 if (R ^ C) else 1
            if S:
                cnt_S += 1
            if R and C:
                cnt_E += 1
        eR = Fraction(sum_R, tot)
        eC = Fraction(sum_C, tot)
        eRC = Fraction(sum_RC, tot)
        pS = Fraction(cnt_S, tot)
        q = Fraction(cnt_E, tot)

        assert eR == Fraction(1, 1 << (n * (n // 2)))
        assert eC == eR
        assert eRC == exact_grid_xor_bias_transfer(n)
        assert eRC == exact_grid_xor_bias_direct_tm(n)
        assert eRC * eRC <= Fraction(1, 1 << n)
        assert q == Fraction(1, 4) * (1 - eR - eC + eRC)
        assert pS == Fraction(1, 4) * (3 - eR - eC - eRC)

    # Exact transfer-matrix check for n = 2..10 (both even and odd n, incl. n = 8)
    for n in range(2, 11):
        eRC = exact_grid_xor_bias_transfer(n)
        if n <= 6:
            assert eRC == exact_grid_xor_bias_direct_tm(n)
        assert eRC * eRC <= Fraction(1, 1 << n), f"cut bound failed for n={n}"
        eR = Fraction(1, 1 << (n * (n // 2)))
        q = Fraction(1, 4) * (1 - 2 * eR + eRC)
        pS = Fraction(1, 4) * (3 - 2 * eR - eRC)
        if n >= 8:
            assert q < Fraction(17, 64), f"q_{n} not < 17/64"
            assert pS > Fraction(23, 32), f"Pr[S_{n}=1] not > 23/32"

    # Analytic rational verification at threshold n = 8 (monotone for all n >= 8)
    assert Fraction(1, 4) + Fraction(1, 4) * Fraction(1, 16) == Fraction(17, 64)
    assert Fraction(3, 4) - Fraction(1, 1 << 33) - Fraction(1, 64) > Fraction(23, 32)

    print("  [OK] Exact path recurrence (n=1..12), brute-force (n=2..4), exact WHT (n=2..10), n>=8 bounds.")


# =============================================================================
# Suite 3: Balanced Grid Cut F2-Rank >= ceil(n/4) & Zero-Cross-Edge Matching
# =============================================================================


def gf2_rank_bitmasks(row_masks):
    """Exact Gaussian elimination over F_2 on list of integer row bitmasks."""
    basis = {}
    for m in row_masks:
        x = m
        while x:
            pivot = x.bit_length() - 1
            if pivot in basis:
                x ^= basis[pivot]
            else:
                basis[pivot] = x
                break
    return len(basis)


def check_balanced_grid_cut(n, U_set):
    """Verify Lemma 4 completely on a single balanced cut U_set of [n]^2."""
    M = n * n
    k = M // 2
    assert len(U_set) == k

    # Count split rows and split columns
    split_rows = []
    for i in range(n):
        cnt_u = sum(1 for j in range(n) if (i * n + j) in U_set)
        if 0 < cnt_u < n:
            split_rows.append(i)
    split_cols = []
    for j in range(n):
        cnt_u = sum(1 for i in range(n) if (i * n + j) in U_set)
        if 0 < cnt_u < n:
            split_cols.append(j)

    s_row = len(split_rows)
    s_col = len(split_cols)
    assert s_row + s_col >= n, f"s_row+s_col < n for n={n}"
    assert max(s_row, s_col) >= ceil_div(n, 2)

    # Construct explicit odd/even induced matching from Lemma 4
    matching = []
    if s_row >= s_col:
        odd_r = [i for i in split_rows if i & 1]
        even_r = [i for i in split_rows if not (i & 1)]
        chosen = odd_r if len(odd_r) >= len(even_r) else even_r
        for i in chosen:
            found = None
            for j in range(n - 1):
                a = i * n + j
                b = i * n + j + 1
                if (a in U_set) != (b in U_set):
                    found = (a, b) if a in U_set else (b, a)
                    break
            assert found is not None
            matching.append(found)
    else:
        odd_c = [j for j in split_cols if j & 1]
        even_c = [j for j in split_cols if not (j & 1)]
        chosen = odd_c if len(odd_c) >= len(even_c) else even_c
        for j in chosen:
            found = None
            for i in range(n - 1):
                a = i * n + j
                b = (i + 1) * n + j
                if (a in U_set) != (b in U_set):
                    found = (a, b) if a in U_set else (b, a)
                    break
            assert found is not None
            matching.append(found)

    r_match = len(matching)
    target = ceil_div(n, 4)
    assert r_match >= target, f"matching {r_match} < ceil({n}/4)={target}"

    # Verify submatrix on matching is EXACT identity I_r (zero cross-edges!)
    for idx1, (u1, _) in enumerate(matching):
        r1, c1 = u1 // n, u1 % n
        for idx2, (_, v2) in enumerate(matching):
            r2, c2 = v2 // n, v2 % n
            l1 = abs(r1 - r2) + abs(c1 - c2)
            adj = 1 if l1 == 1 else 0
            expected = 1 if idx1 == idx2 else 0
            assert adj == expected, (
                f"cross-edge violation at n={n}: ({u1},{v2}) adj={adj} != {expected}"
            )

    # Compute exact F_2 rank of full crossing biadjacency matrix A_R + A_C
    U_list = sorted(U_set)
    V_index = {}
    v_pos = 0
    for idx in range(M):
        if idx not in U_set:
            V_index[idx] = v_pos
            v_pos += 1

    row_masks = []
    for u in U_list:
        r, c = u // n, u % n
        mask = 0
        for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < n and 0 <= nc < n:
                nb = nr * n + nc
                if nb in V_index:
                    mask |= 1 << V_index[nb]
        row_masks.append(mask)

    rk = gf2_rank_bitmasks(row_masks)
    assert rk >= r_match >= target
    return rk


def make_adversarial_cuts(n):
    """Build adversarial balanced cuts of exact size floor(n^2 / 2)."""
    M = n * n
    k = M // 2
    cuts = []

    # 1. Top half-grid (row-major prefix)
    cuts.append(set(range(k)))

    # 2. Left half-grid (column-major prefix)
    col_major = [i * n + j for j in range(n) for i in range(n)]
    cuts.append(set(col_major[:k]))

    # 3. Checkerboard
    chk = [i * n + j for i in range(n) for j in range(n) if ((i + j) & 1) == 0]
    if len(chk) > k:
        chk = chk[:k]
    elif len(chk) < k:
        for idx in range(M):
            if idx not in chk:
                chk.append(idx)
                if len(chk) == k:
                    break
    cuts.append(set(chk))

    # 4. Corner square (L_infinity ball from (0,0))
    corner = sorted(range(M), key=lambda idx: (max(idx // n, idx % n), idx // n, idx % n))
    cuts.append(set(corner[:k]))

    # 5. L-shape (first r rows and first c cols)
    l_order = sorted(range(M), key=lambda idx: (min(idx // n, idx % n), idx))
    cuts.append(set(l_order[:k]))

    # 6. Diagonal triangle (i + j order)
    tri = sorted(range(M), key=lambda idx: (idx // n + idx % n, idx // n))
    cuts.append(set(tri[:k]))

    # 7. Concentric center square
    center_order = sorted(
        range(M),
        key=lambda idx: (max(abs(2 * (idx // n) - (n - 1)), abs(2 * (idx % n) - (n - 1))), idx),
    )
    cuts.append(set(center_order[:k]))

    # 8. Alternating 2-row stripes
    stripes = [i * n + j for i in range(n) for j in range(n) if ((i // 2) & 1) == 0]
    rem = [i * n + j for i in range(n) for j in range(n) if ((i // 2) & 1) == 1]
    cuts.append(set((stripes + rem)[:k]))

    return cuts


def verify_suite_3():
    print("[Suite 3] Verifying balanced grid cut F2-rank >= ceil(n/4)...")

    # Exhaustive check over ALL C(n^2, floor(n^2/2)) balanced cuts for n = 2, 3, 4
    total_exhaustive = 0
    for n in (2, 3, 4):
        M = n * n
        k = M // 2
        count = 0
        min_rk = M
        for comb in itertools.combinations(range(M), k):
            rk = check_balanced_grid_cut(n, set(comb))
            if rk < min_rk:
                min_rk = rk
            count += 1
        assert count == math.comb(M, k)
        assert min_rk >= ceil_div(n, 4)
        total_exhaustive += count

    # Adversarial + deterministic-LCG balanced cuts for even & odd n = 5..25
    lcg = DeterministicLCG(2026121103)
    tested_large = 0
    for n in (5, 6, 7, 8, 9, 10, 11, 12, 15, 16, 17, 20, 24, 25):
        for U_set in make_adversarial_cuts(n):
            check_balanced_grid_cut(n, U_set)
            tested_large += 1
        M = n * n
        k = M // 2
        for _ in range(50):
            arr = list(range(M))
            for i in range(k):
                j = i + lcg.randbelow(M - i)
                arr[i], arr[j] = arr[j], arr[i]
            check_balanced_grid_cut(n, set(arr[:k]))
            tested_large += 1

    print(
        f"  [OK] Exhaustive ({total_exhaustive} cuts for n=2,3,4) + "
        f"{tested_large} adversarial/LCG cuts (n=5..25) all satisfy rank >= ceil(n/4) & I_r."
    )


# =============================================================================
# Suite 4: Pointwise Halving Identity & Cauchy-Schwarz Discrepancy
# =============================================================================


def verify_suite_4():
    print("[Suite 4] Verifying pointwise halving identity & Cauchy-Schwarz discrepancy...")

    # Pointwise halving identity on all 4 truth-table entries of (R, C)
    for R in (0, 1):
        for C in (0, 1):
            S = 1 if (R or C) else 0
            E = 1 if (R and C) else 0
            rhs = Fraction(1 + (-1 if (R ^ C) else 1), 2)
            if S == 1:
                assert Fraction(E, 1) == rhs
            else:
                assert Fraction(E, 1) != rhs  # confirms R <= S_n^{-1}(1) is necessary

    # Lemma 2: exact Cauchy-Schwarz discrepancy with nontrivial q_U, q_V
    # Test 1: custom bilinear form on |U|=4, |V|=4 with arbitrary nonlinear q_U, q_V
    lcg = DeterministicLCG(2026121104)
    u_len = 4
    v_len = 4
    A_rows = [0b1011, 0b0110, 0b1101, 0b0011]
    rk = gf2_rank_bitmasks(A_rows)
    assert rk == 3  # row 0 ^ row 1 == row 2; rows 0, 1, 3 are F_2-linearly independent
    qU = [int(lcg.next_u64() & 1) for _ in range(1 << u_len)]
    qV = [int(lcg.next_u64() & 1) for _ in range(1 << v_len)]

    # Test 40 rectangles (including full cube and structured subsets)
    rect_pairs = [
        (list(range(1 << u_len)), list(range(1 << v_len))),
        ([u for u in range(1 << u_len) if qU[u] == 0], [v for v in range(1 << v_len) if qV[v] == 0]),
    ]
    for _ in range(38):
        A_sub = [u for u in range(1 << u_len) if (lcg.next_u64() & 1)]
        C_sub = [v for v in range(1 << v_len) if (lcg.next_u64() & 1)]
        rect_pairs.append((A_sub, C_sub))

    tot_uv = 1 << (u_len + v_len)
    for A_sub, C_sub in rect_pairs:
        acc = 0
        for u in A_sub:
            Au = 0
            for i in range(u_len):
                if (u >> i) & 1:
                    Au ^= A_rows[i]
            qu = qU[u]
            for v in C_sub:
                bilin = (Au & v).bit_count() & 1
                val = qu ^ qV[v] ^ bilin
                acc += -1 if val else 1
        D = Fraction(acc, tot_uv)
        pr_R = Fraction(len(A_sub) * len(C_sub), tot_uv)
        assert D * D <= pr_R * Fraction(1, 1 << rk)
        assert D * D <= Fraction(1, 1 << rk)

    # Test 2: actual grid form Q_n = R_n xor C_n on n = 3 across 8 balanced cuts
    n = 3
    M = 9
    k = 4
    for U_set in make_adversarial_cuts(n):
        rk_cut = check_balanced_grid_cut(n, U_set)
        U_list = sorted(U_set)
        V_list = [idx for idx in range(M) if idx not in U_set]
        # Random LCG rectangle on (U, V)
        A_sub = [u for u in range(1 << k) if (lcg.next_u64() & 1)]
        C_sub = [v for v in range(1 << (M - k)) if (lcg.next_u64() & 1)]
        acc = 0
        for um in A_sub:
            for vm in C_sub:
                bits = [0] * M
                for idx, pos in enumerate(U_list):
                    bits[pos] = (um >> idx) & 1
                for idx, pos in enumerate(V_list):
                    bits[pos] = (vm >> idx) & 1
                R, C, _ = eval_R_C_S(n, bits)
                acc += -1 if (R ^ C) else 1
        D = Fraction(acc, 1 << M)
        pr_R = Fraction(len(A_sub) * len(C_sub), 1 << M)
        assert D * D <= pr_R * Fraction(1, 1 << rk_cut)

    print("  [OK] Pointwise halving & Cauchy-Schwarz discrepancy verified with nontrivial q_U, q_V.")


# =============================================================================
# Suite 5: Disjoint Balanced Rectangle Decomposition, Contraction & Telescoping
# =============================================================================


def build_det_bp_from_obdd(n, transpose):
    src, adj = build_single_obdd_reachable(n, 0, transpose)
    t0 = ("SINK", 0)
    t1 = ("SINK", 1)
    nodes = {t0: ("SINK", 0), t1: ("SINK", 1)}

    def remap(st):
        if st[0] == "EXIT":
            return t1 if st[1] == 1 else t0
        return st

    for st, (_, var_idx, c0, c1) in adj.items():
        nodes[st] = ("VAR", var_idx, remap(c0), remap(c1))
    return src, nodes


def build_adaptive_bp1_le_S(n):
    """Non-oblivious deterministic BP1 D <= S_n:
    Tests y_{0,0}; if 0, checks R_n (contracted at y_{0,0}=0);
    if 1, checks C_n (contracted at y_{0,0}=1).
    """
    r_src, r_nodes = build_det_bp_from_obdd(n, False)
    c_src, c_nodes = build_det_bp_from_obdd(n, True)
    keep = list(range(1, n * n))
    r0_src, r0_nodes = contract_det_bp(r_src, r_nodes, keep, {0: 0})
    c1_src, c1_nodes = contract_det_bp(c_src, c_nodes, keep, {0: 1})

    t0 = ("SINK", 0)
    t1 = ("SINK", 1)
    nodes = {t0: ("SINK", 0), t1: ("SINK", 1)}

    def add_sub(tag, sub):
        for u, info in sub.items():
            if info[0] == "SINK":
                continue
            c0 = (t1 if sub[info[2]][1] == 1 else t0) if sub[info[2]][0] == "SINK" else (tag, info[2])
            c1 = (t1 if sub[info[3]][1] == 1 else t0) if sub[info[3]][0] == "SINK" else (tag, info[3])
            nodes[(tag, u)] = ("VAR", info[1], c0, c1)

    add_sub("R0", r0_nodes)
    add_sub("C1", c1_nodes)
    src = ("ROOT",)
    r0_entry = (t1 if r0_nodes[r0_src][1] == 1 else t0) if r0_nodes[r0_src][0] == "SINK" else ("R0", r0_src)
    c1_entry = (t1 if c1_nodes[c1_src][1] == 1 else t0) if c1_nodes[c1_src][0] == "SINK" else ("C1", c1_src)
    nodes[src] = ("VAR", 0, r0_entry, c1_entry)
    return src, nodes


def build_tricky_edge_case_bp1s_n3():
    """Construct edge-case deterministic BP1s on 9 variables (n=3, k=4) to test Lemma 5:
    1. Case A (|Past(t1)| = 2 < 4), with parallel edges to t0 and an unreachable node.
    2. Case B (|Past(t1)| >= 4), with skipped variables, merged paths having different
       Past sets, parallel edges to a shared internal node, and duplicate 1-sinks.
    """
    t0 = ("SINK", 0)
    t1 = ("SINK", 1)

    # Edge case 1 (for Lemma 5 Case A: |Past(t1)| = 2 < 4, plus parallel edge and unreachable node)
    short_nodes = {
        t0: ("SINK", 0),
        t1: ("SINK", 1),
        "s": ("VAR", 0, "p", "a"),
        "p": ("VAR", 2, t0, t0),  # parallel edges both to t0
        "a": ("VAR", 1, t0, t1),
        "dead": ("VAR", 5, t0, t1),  # unreachable node
    }

    # Edge case 2 (for Lemma 5 Case B with skipped variables, different Past sets merging at node m,
    # parallel edges, and multiple 1-sinks):
    # Path 1: x0=0 -> x1=1 -> m (tests x3,x4,x5)
    # Path 2: x0=1 -> x2=1 -> m (tests x3,x4,x5)
    # So Past(m) = {0,1,2} (size 3 < 4), while Fut(m) = {3,4,5}; crossing happens at m's outgoing edges!
    t1_dup = ("SINK_DUP", 1)
    merge_nodes = {
        t0: ("SINK", 0),
        t1: ("SINK", 1),
        t1_dup: ("SINK", 1),
        "s": ("VAR", 0, "u0", "u1"),
        "u0": ("VAR", 1, t0, "m"),
        "u1": ("VAR", 2, "m", "m"),  # parallel edges to m!
        "m": ("VAR", 3, "v0", "v1"),  # |Past(m)| = 3 < 4, |Past(v0)| = |Past(v1)| = 4 >= 4!
        "v0": ("VAR", 4, t0, t1),
        "v1": ("VAR", 5, t1_dup, t0),
    }

    return [("s", short_nodes, False), ("s", merge_nodes, False)]


def check_det_bp1_decomposition(n, src, nodes, check_le_S):
    M = n * n
    k = M // 2
    S_size = len(nodes)
    all_vars = list(range(M))
    rects = decompose_det_bp1_to_balanced_rectangles(src, nodes, all_vars, k)
    assert len(rects) <= 2 * S_size, f"too many rects: {len(rects)} > 2*{S_size}"

    cnt_D = 0
    cnt_DE = 0
    for mask in range(1 << M):
        bits = [(mask >> idx) & 1 for idx in range(M)]
        val = eval_det_bp(src, nodes, bits)
        hits = sum(1 for r in rects if rect_contains(r, bits))
        if val == 1:
            assert hits == 1, f"expected 1 rect hit on 1-input, got {hits}"
            cnt_D += 1
            if check_le_S:
                R, C, S_val = eval_R_C_S(n, bits)
                assert S_val == 1, "D <= S_n violated"
                if R and C:
                    cnt_DE += 1
        else:
            assert hits == 0, f"expected 0 rect hits on 0-input, got {hits}"

    if check_le_S:
        # Verify Lemma 6 exact inequality (squared error form):
        # Pr[D=1 and E] >= (1/2) Pr[D=1] - S * 2^{-ceil(n/4)/2}
        pr_D = Fraction(cnt_D, 1 << M)
        pr_DE = Fraction(cnt_DE, 1 << M)
        deficit = Fraction(1, 2) * pr_D - pr_DE
        if deficit > 0:
            r_min = ceil_div(n, 4)
            assert deficit * deficit <= Fraction(S_size * S_size, 1 << r_min)


def verify_suite_5():
    print("[Suite 5] Verifying Lemma 5 rectangle decomposition, Prop. 3 contraction & Lemma 7 step...")

    # Test Lemma 5 + Lemma 6 on R_n, C_n, and adaptive non-oblivious BP1 <= S_n for n = 2, 3
    for n in (2, 3):
        for transpose in (False, True):
            src, nodes = build_det_bp_from_obdd(n, transpose)
            check_det_bp1_decomposition(n, src, nodes, check_le_S=True)
        asrc, anodes = build_adaptive_bp1_le_S(n)
        check_det_bp1_decomposition(n, asrc, anodes, check_le_S=True)

    # Test Lemma 5 on tricky edge-case BP1s (Case A |Past(t1)|<k, parallel edges, merged Past, dup sinks)
    for src, nodes, check_le in build_tricky_edge_case_bp1s_n3():
        check_det_bp1_decomposition(3, src, nodes, check_le_S=check_le)

    # Test Proposition 3 (contraction closure) and Lemma 7 induction step on an explicit
    # 2-block interleaved deterministic BP1 B <= F_{2,2}: the root queries bit 0 of block 2
    # first, branching to R_2(X^{(1)}) when X^{(2)}_{0,0}=0 or C_2(X^{(1)}) when X^{(2)}_{0,0}=1,
    # and on acceptance continues to the contracted remainder of C_2(X^{(2)}).
    # Total 8 variables: block 1 = {0,1,2,3}, block 2 = {4,5,6,7}.
    r1_src, r1_nodes = build_single_obdd_reachable(2, 0, False)
    c1_src, c1_nodes = build_single_obdd_reachable(2, 0, True)
    c2_src_raw, c2_nodes_raw = build_single_obdd_reachable(2, 4, True)
    t0 = ("SINK", 0)
    t1 = ("SINK", 1)

    # Build full C_2 on block 2 (vars 4..7) then contract var 4 = 0 and var 4 = 1
    c2_full = {t0: ("SINK", 0), t1: ("SINK", 1)}
    for st, (_, v, ch0, ch1) in c2_nodes_raw.items():
        c2_full[st] = (
            "VAR",
            v,
            (t1 if ch0[1] == 1 else t0) if ch0[0] == "EXIT" else ch0,
            (t1 if ch1[1] == 1 else t0) if ch1[0] == "EXIT" else ch1,
        )
    c2_b0_src, c2_b0 = contract_det_bp(c2_src_raw, c2_full, [5, 6, 7], {4: 0})
    c2_b1_src, c2_b1 = contract_det_bp(c2_src_raw, c2_full, [5, 6, 7], {4: 1})

    # Combine into interleaved 2-block deterministic BP1 B <= F_{2,2}:
    # Root tests var 4 (in block 2!);
    #   if 0 -> runs R_2 on block 1 -> if 1, runs c2_b0 on block 2\{4}
    #   if 1 -> runs C_2 on block 1 -> if 1, runs c2_b1 on block 2\{4}
    B_nodes = {t0: ("SINK", 0), t1: ("SINK", 1)}

    def copy_tail(tag, sub):
        for u, info in sub.items():
            if info[0] == "SINK":
                continue
            n0 = (t1 if sub[info[2]][1] == 1 else t0) if sub[info[2]][0] == "SINK" else (tag, info[2])
            n1 = (t1 if sub[info[3]][1] == 1 else t0) if sub[info[3]][0] == "SINK" else (tag, info[3])
            B_nodes[(tag, u)] = ("VAR", info[1], n0, n1)

    copy_tail("T0", c2_b0)
    copy_tail("T1", c2_b1)
    t0_entry = (t1 if c2_b0[c2_b0_src][1] == 1 else t0) if c2_b0[c2_b0_src][0] == "SINK" else ("T0", c2_b0_src)
    t1_entry = (t1 if c2_b1[c2_b1_src][1] == 1 else t0) if c2_b1[c2_b1_src][0] == "SINK" else ("T1", c2_b1_src)

    for st, (_, v, ch0, ch1) in r1_nodes.items():
        n0 = (t0_entry if ch0[1] == 1 else t0) if ch0[0] == "EXIT" else ("R1", ch0)
        n1 = (t0_entry if ch1[1] == 1 else t0) if ch1[0] == "EXIT" else ("R1", ch1)
        B_nodes[("R1", st)] = ("VAR", v, n0, n1)
    for st, (_, v, ch0, ch1) in c1_nodes.items():
        n0 = (t1_entry if ch0[1] == 1 else t0) if ch0[0] == "EXIT" else ("C1", ch0)
        n1 = (t1_entry if ch1[1] == 1 else t0) if ch1[0] == "EXIT" else ("C1", ch1)
        B_nodes[("C1", st)] = ("VAR", v, n0, n1)

    B_src = ("INTERLEAVED_ROOT",)
    B_nodes[B_src] = ("VAR", 4, ("R1", r1_src), ("C1", c1_src))

    check_dag_reachability_and_read_once(B_src, B_nodes)
    S_B = len(B_nodes)

    # Verify B <= F_{2,2} on all 256 inputs and verify Proposition 3 + Lemma 7 step for t = 0, 1
    p_vals = [0, 0, 0]
    for mask in range(1 << 8):
        bits = [(mask >> idx) & 1 for idx in range(8)]
        b_val = eval_det_bp(B_src, B_nodes, bits)
        R1, C1, S1 = eval_R_C_S(2, bits[0:4])
        R2, C2, S2 = eval_R_C_S(2, bits[4:8])
        if b_val == 1:
            assert S1 == 1 and S2 == 1, "interleaved B <= F_{2,2} violated"
            p_vals[0] += 1
            if R1 and C1:
                p_vals[1] += 1
                if R2 and C2:
                    p_vals[2] += 1

    # Check contraction for EVERY z in {0,1}^4 for both block 1 (t=0) and block 2 (t=1)
    for t_blk, (keep_vars, fix_vars) in enumerate([([0, 1, 2, 3], [4, 5, 6, 7]), ([4, 5, 6, 7], [0, 1, 2, 3])]):
        for zmask in range(1 << 4):
            fixed = {fix_vars[j]: (zmask >> j) & 1 for j in range(4)}
            bz_src, bz_nodes = contract_det_bp(B_src, B_nodes, keep_vars, fixed)
            check_dag_reachability_and_read_once(bz_src, bz_nodes)
            assert len(bz_nodes) <= S_B
            # Verify B_z(Y) == B(z, Y) <= S_2(Y) on all 16 Y
            for ymask in range(1 << 4):
                full_bits = [0] * 8
                for j, fv in enumerate(fix_vars):
                    full_bits[fv] = (zmask >> j) & 1
                y_bits = [(ymask >> j) & 1 for j in range(4)]
                for j, kv in enumerate(keep_vars):
                    full_bits[kv] = y_bits[j]
                val_bz = eval_det_bp(bz_src, bz_nodes, full_bits)
                val_B = eval_det_bp(B_src, B_nodes, full_bits)
                assert val_bz == val_B
                _, _, s_y = eval_R_C_S(2, y_bits)
                assert val_bz <= s_y

    # Verify exact Lemma 7 induction inequality p_{t+1} >= (1/2) p_t - S_B * 2^{-1/2} * q^t
    # (for n=2, q = 1/4, ceil(2/4) = 1)
    q2 = Fraction(1, 4)
    for t in (0, 1):
        pt = Fraction(p_vals[t], 256)
        pt1 = Fraction(p_vals[t + 1], 256)
        deficit = Fraction(1, 2) * pt - pt1
        if deficit > 0:
            rhs_sq = Fraction(S_B * S_B, 2) * frac_pow(q2, 2 * t)
            assert deficit * deficit <= rhs_sq

    # Verify Proposition 2 on an explicit guess-and-verify BP1 with a non-tree top
    # guessing DAG (diamond of OR-nodes with 4 paths into 2 entry nodes) and shared
    # deterministic sub-DAG computing S_2 = R_2 OR C_2:
    r2_src, r2_adj = build_single_obdd_reachable(2, 0, False)
    c2_src, c2_adj = build_single_obdd_reachable(2, 0, True)
    gv_nodes = {t0: ("SINK", 0), t1: ("SINK", 1)}
    # Shared deterministic sub-DAG (sharing the two sinks and a shared bottom tail node)
    for st, (_, v, ch0, ch1) in r2_adj.items():
        n0 = (t1 if ch0[1] == 1 else t0) if ch0[0] == "EXIT" else ("R", ch0)
        n1 = (t1 if ch1[1] == 1 else t0) if ch1[0] == "EXIT" else ("R", ch1)
        gv_nodes[("R", st)] = ("VAR", v, n0, n1)
    for st, (_, v, ch0, ch1) in c2_adj.items():
        n0 = (t1 if ch0[1] == 1 else t0) if ch0[0] == "EXIT" else ("C", ch0)
        n1 = (t1 if ch1[1] == 1 else t0) if ch1[0] == "EXIT" else ("C", ch1)
        gv_nodes[("C", st)] = ("VAR", v, n0, n1)
    # Non-tree top guessing DAG: g0 -> (g1, g2); g1 -> (g3, R_entry); g2 -> (g3, C_entry); g3 -> (R_entry, C_entry)
    gv_nodes["g3"] = ("OR", ("R", r2_src), ("C", c2_src))
    gv_nodes["g1"] = ("OR", "g3", ("R", r2_src))
    gv_nodes["g2"] = ("OR", "g3", ("C", c2_src))
    gv_nodes["g0"] = ("OR", "g1", "g2")
    check_dag_reachability_and_read_once("g0", gv_nodes)

    # Extract entry set W into V_det via Proposition 2
    W = set()
    seen_g = {"g0"}
    qg = deque(["g0"])
    while qg:
        u = qg.popleft()
        info = gv_nodes[u]
        if info[0] == "OR":
            for w in (info[1], info[2]):
                if gv_nodes[w][0] == "OR":
                    if w not in seen_g:
                        seen_g.add(w)
                        qg.append(w)
                else:
                    W.add(w)
        else:
            W.add(u)
    assert len(W) == 2 and len(W) <= len(gv_nodes)
    # Build deterministic BP1 B_w for each w in W and verify f_G == OR_{w in W} B_w on all 16 inputs
    branches = []
    for w in sorted(W, key=str):
        b_nodes = {}
        qb = deque([w])
        seen_b = {w}
        while qb:
            u = qb.popleft()
            info = gv_nodes[u]
            assert info[0] != "OR", "OR-node reachable from V_det"
            b_nodes[u] = info
            if info[0] == "VAR":
                for nxt in (info[2], info[3]):
                    if nxt not in seen_b:
                        seen_b.add(nxt)
                        qb.append(nxt)
        check_dag_reachability_and_read_once(w, b_nodes)
        assert len(b_nodes) <= len(gv_nodes)
        branches.append((w, b_nodes))
    for mask in range(1 << 4):
        bits = [(mask >> idx) & 1 for idx in range(4)]
        val_g = eval_or_bp("g0", gv_nodes, bits)
        val_disj = 1 if any(eval_det_bp(w, bn, bits) == 1 for w, bn in branches) else 0
        _, _, val_s2 = eval_R_C_S(2, bits)
        assert val_g == val_disj == val_s2

    print("  [OK] Lemma 5 decomposition (Case A/B, parallel edges, merges), Props. 2-3 & Lemma 7 step.")


# =============================================================================
# Suite 6: Non-Asymptotic Exact Rational/Integer Inequalities & Padding (N >= 512)
# =============================================================================


def padding_params(N):
    """Find largest integer n such that floor(n/8) * n^2 <= N."""
    assert N >= 512
    # Start near integer cube root of 8*N
    lo = 16
    hi = 16
    while (hi // 8) * hi * hi <= N:
        hi = hi * 2
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if (mid // 8) * mid * mid <= N:
            lo = mid
        else:
            hi = mid - 1
    n = lo
    m = n // 8
    return n, m, m * n * n


def verify_suite_6():
    print("[Suite 6] Verifying all non-asymptotic rational/integer inequalities & N >= 512 padding...")

    # 1. Exact telescoping geometric series sum_{t=0}^{m-1} 2^{t+1} (17/64)^t < 64/15 < 5
    q_bound = Fraction(17, 64)
    closed_limit = Fraction(2, 1) * Fraction(32, 15)
    assert closed_limit == Fraction(64, 15)
    assert closed_limit < 5
    running = Fraction(0, 1)
    for m in range(1, 51):
        running = running + Fraction(1 << m, 1) * frac_pow(q_bound, m - 1)
        assert running < closed_limit
    assert Fraction(1, 1) + closed_limit == Fraction(79, 15)

    # 2. Exact integer inequalities powering Theorem 1 & Corollaries 2-3
    lhs1 = int_pow(23, 5)
    rhs1 = 4 * int_pow(17, 5)
    assert lhs1 == 6436343 and rhs1 == 5679428 and lhs1 > rhs1

    lhs2 = 16 * int_pow(79, 10)
    rhs2 = int_pow(105, 10)
    assert lhs2 == 151492417322029555216
    assert rhs2 == 162889462677744140625
    assert lhs2 < rhs2
    assert 105 == 7 * 15
    assert 7 < 3 * 3  # 1/sqrt(7) > 1/3

    # Also verify exact double-ceiling identity ceil(ceil(n/2)/2) == ceil(n/4) for n = 1..200
    for n in range(1, 201):
        assert ceil_div(ceil_div(n, 2), 2) == ceil_div(n, 4)

    # Also verify Case 3 odd-n & even-n inequality 4 * floor(n^2 / 2) > (n - 1)^2 for n = 2..200
    for n in range(2, 201):
        assert 4 * ((n * n) // 2) > (n - 1) * (n - 1)

    # 3. Padding verification for all N in [512, 10000] and boundary values up to m = 100
    test_Ns = list(range(512, 10001))
    for m_b in range(2, 101):
        b = 64 * int_pow(m_b + 1, 3)
        test_Ns.append(b - 1)
        test_Ns.append(b)
        test_Ns.append(b + 1)

    for N in test_Ns:
        n, m, N0 = padding_params(N)
        assert n >= 16 and m >= 2
        assert N0 <= N
        assert ((n + 1) // 8) * (n + 1) * (n + 1) > N
        # Exact upper bound on N from maximality of n: N < 64 (m + 1)^3
        assert N < 64 * int_pow(m + 1, 3)
        # Upper bound node count strictly < 8 N0 <= 8 N < 9 N
        g_size = m * (8 * n * n - 4 * n - 7) + 2
        assert g_size < 8 * N0 <= 8 * N < 9 * N
        # Exact integer verification of the 10th-power lower bound:
        # (15/79)^10 * (23/17)^(10*m) > 7^{-10} * 2^{4m + 4} > 7^{-10} * 2^{N^{1/3}}
        # Note: 4(m+1) > N^{1/3} <=> 64(m+1)^3 > N (checked above!).
        # Check exact rational inequality (15/79)^10 * (23/17)^(10*m) > 7^{-10} * 2^{4m+4}
        # Equivalently: 15^10 * 23^{10m} * 7^10 > 79^10 * 17^{10m} * 2^{4m+4}
        # Only compute explicitly for m <= 30 (and algebraically implied by lhs1>rhs1, lhs2<rhs2 for all m!)
        if m <= 30:
            left_num = int_pow(105, 10) * int_pow(23, 10 * m)
            right_num = int_pow(79, 10) * int_pow(17, 10 * m) * (1 << (4 * m + 4))
            assert left_num > right_num

    print("  [OK] All rational/integer inequalities & padding verified (N=512..10000 + boundaries up to N>6.5e7).")


def main():
    verify_suite_1()
    verify_suite_2()
    verify_suite_3()
    verify_suite_4()
    verify_suite_5()
    verify_suite_6()
    print("PASS")


if __name__ == "__main__":
    main()
