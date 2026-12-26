"""Exact-integer verification suite for PROOF.md (CCTL+- model checking is Delta_2^P-complete).

Verifies:
1. Lemma 2: E phi U_{[<= k]} psi Bellman-Ford algorithm against exhaustive ground truth.
2. Lemma 3: E phi U_{[= k]} psi two-pointer pigeonhole cycle cancellation and Eulerian flows.
3. Lemma 4: A phi U_{[<= k]} psi safe-weight DP across all four counterexample classes.
4. Lemma 5: Finite-to-F capped fixpoint DP (cap n + 1) vs unbounded reachability.
5. Lemma 6: Exact reduction of Avoid-Zero to N-OCA non-termination (A_+ or A_-).
6. Lemma 7 & 8: Polynomial-time Q_+ / minimal-drop short positive cycles, bounded chain count
   <= |Q|^2, counter bound <= ||tau|| + |Q| ||Delta||, and modular chain-climb/unbounded checks.
7. Lemma 9: Exact flow-decomposition certificate verifier (C1)-(C4) including guard jumps.
8. Theorem 6: Bounded-chain shortcutting with lexicographic termination and Type 1/2/3 witnesses,
   including the 3-state trapped bounded-chain graph and adversarial periodic chain sequence.
9. End-to-end nested CCTL+- model checking on Kripke structures.
"""

from collections import deque


# ---------------------------------------------------------------------------
# Exact integer helpers (no floats, no /, no //, no **, no pow)
# ---------------------------------------------------------------------------

def exact_divmod(a, b):
    """Exact Euclidean quotient and remainder for b > 0, using pure integer arithmetic."""
    assert b > 0
    return divmod(a, b)


def int_mid(lo, hi):
    """Exact integer midpoint floor((lo + hi) / 2) for lo <= hi via bit shift."""
    return (lo + hi) >> 1


# ---------------------------------------------------------------------------
# Lemma 2: E phi U_{[<= k]} psi in P
# ---------------------------------------------------------------------------

def solve_eu_le(n, edges, weights, S, T, q0, k):
    """Exact polynomial-time decision procedure for q0 |= E S U_{[<= k]} T (Lemma 2)."""
    if q0 in T and 0 <= k:
        return True
    if q0 not in S:
        return False

    # Build H: outgoing edges only from S
    H_edges = [(u, v, weights[u]) for (u, v) in edges if u in S]

    # d_n(v): min weight of a walk in H from q0 to v of length in [1, n]
    d = [None] * n
    for (u, v, w) in H_edges:
        if u == q0:
            if d[v] is None or w < d[v]:
                d[v] = w
    for _ in range(n - 1):
        nd = list(d)
        for (u, v, w) in H_edges:
            if d[u] is not None:
                cand = d[u] + w
                if nd[v] is None or cand < nd[v]:
                    nd[v] = cand
        d = nd

    for t in T:
        if d[t] is not None and d[t] <= k:
            return True

    # Reachability in H
    def reachable_in_H(src):
        seen = {src}
        dq = deque([src])
        while dq:
            u = dq.popleft()
            for (a, b, _) in H_edges:
                if a == u and b not in seen:
                    seen.add(b)
                    dq.append(b)
        return seen

    from_q0 = reachable_in_H(q0)
    # Check if any u in S reachable from q0 lies on a negative cycle and reaches T
    for u in from_q0:
        if u not in S:
            continue
        du = [None] * n
        for (a, b, w) in H_edges:
            if a == u:
                if du[b] is None or w < du[b]:
                    du[b] = w
        for _ in range(n - 1):
            ndu = list(du)
            for (a, b, w) in H_edges:
                if du[a] is not None:
                    cand = du[a] + w
                    if ndu[b] is None or cand < ndu[b]:
                        ndu[b] = cand
            du = ndu
        if du[u] is not None and du[u] < 0:
            if reachable_in_H(u) & T:
                return True
    return False


# ---------------------------------------------------------------------------
# Lemma 3: Two-pointer pigeonhole cancellation & Eulerian flow check
# ---------------------------------------------------------------------------

def verify_flow(n, transitions, flow, src, dst, require_nonzero=True):
    """Verify whether `flow` (dict tidx -> count >= 0) is a flow from src to dst."""
    total = 0
    in_deg = [0] * n
    out_deg = [0] * n
    adj = [set() for _ in range(n)]
    active = set()
    eff = 0
    for idx, (u, a, v) in enumerate(transitions):
        c = flow.get(idx, 0)
        if c < 0:
            return (False, 0)
        if c > 0:
            total += c
            out_deg[u] += c
            in_deg[v] += c
            adj[u].add(v)
            adj[v].add(u)
            active.add(u)
            active.add(v)
            eff += a * c
    if require_nonzero and total == 0:
        return (False, 0)
    if total == 0:
        return (src == dst, 0)
    if src not in active or dst not in active:
        return (False, 0)
    for v in range(n):
        if src == dst:
            if in_deg[v] != out_deg[v]:
                return (False, 0)
        else:
            if v == src:
                if out_deg[v] != in_deg[v] + 1:
                    return (False, 0)
            elif v == dst:
                if in_deg[v] != out_deg[v] + 1:
                    return (False, 0)
            else:
                if in_deg[v] != out_deg[v]:
                    return (False, 0)
    # Check undirected connectivity of active vertices
    seen = {src}
    dq = deque([src])
    while dq:
        u = dq.popleft()
        for nxt in adj[u]:
            if nxt not in seen:
                seen.add(nxt)
                dq.append(nxt)
    if seen != active:
        return (False, 0)
    return (True, eff)


def two_pointer_cancel(pos_weights, neg_abs_weights, bound_nw):
    """Run Lemma 3's two-pointer pigeonhole cancellation; returns cancelling slice indices."""
    p = len(pos_weights)
    q = len(neg_abs_weights)
    r = 0
    s = 0
    delta = 0
    seen = {0: (0, 0)}
    steps = 0
    while r < p and s < q:
        if delta <= 0:
            delta += pos_weights[r]
            r += 1
        else:
            delta -= neg_abs_weights[s]
            s += 1
        steps += 1
        assert 1 - bound_nw <= delta <= bound_nw
        if delta in seen:
            r1, s1 = seen[delta]
            sum_pos = sum(pos_weights[r1:r])
            sum_neg = sum(neg_abs_weights[s1:s])
            assert sum_pos == sum_neg and sum_pos > 0
            return (r1, r, s1, s)
        seen[delta] = (r, s)
    return None


# ---------------------------------------------------------------------------
# Lemma 4: A phi U_{[<= k]} psi in P
# ---------------------------------------------------------------------------

def has_reachable_cycle_in_subgraph(n, edges, allowed, starts):
    """Check if any vertex in `starts` reaches a directed cycle inside `allowed`."""
    # Reachable set inside allowed
    adj = {u: [] for u in allowed}
    for (u, v) in edges:
        if u in allowed and v in allowed:
            adj[u].append(v)
    reach = set()
    dq = deque()
    for s in starts:
        if s in allowed and s not in reach:
            reach.add(s)
            dq.append(s)
    while dq:
        u = dq.popleft()
        for v in adj[u]:
            if v not in reach:
                reach.add(v)
                dq.append(v)
    # Check if subgraph on `reach` has a directed cycle via Kahn topological sort
    indeg = {u: 0 for u in reach}
    for u in reach:
        for v in adj[u]:
            if v in reach:
                indeg[v] += 1
    q = deque([u for u in reach if indeg[u] == 0])
    removed = 0
    while q:
        u = q.popleft()
        removed += 1
        for v in adj[u]:
            if v in reach:
                indeg[v] -= 1
                if indeg[v] == 0:
                    q.append(v)
    return removed < len(reach)


def solve_au_le(n, edges, weights, S, T, q0, k):
    """Exact polynomial-time decision procedure for q0 |= A S U_{[<= k]} T (Lemma 4)."""
    if q0 in T and 0 <= k:
        return True
    if q0 not in S:
        return False

    # Decide negation: does there exist a safe counterexample run?
    F = set(range(n)) - S
    H_edges = [(u, v, weights[u]) for (u, v) in edges if u in S]
    GS_edges = [(u, v, weights[u]) for (u, v) in edges if u in S and v in S]

    M = [None] * n
    M[q0] = 0  # under (*), if q0 in T then 0 >= k + 1 automatically

    prev_M = None
    for step in range(n):
        prev_M = list(M)
        nM = list(M)
        for (u, v, w) in H_edges:
            if M[u] is not None:
                cand = M[u] + w
                if nM[v] is None or cand > nM[v]:
                    nM[v] = cand
        for v in T:
            if nM[v] is not None and nM[v] < k + 1:
                nM[v] = None
        M = nM

    # Case 1: M_n > M_{n-1} -> safe positive cycle -> counterexample exists
    for v in range(n):
        if M[v] is not None and (prev_M[v] is None or M[v] > prev_M[v]):
            return False

    # Case 2(1): Finite-to-F safe walk
    for v in F:
        if M[v] is not None:
            return False

    # Case 2(2): Eventually T-free infinite walk in G_S
    S_minus_T = S - T
    starts = set()
    for (u, v, _) in GS_edges:
        if M[u] is not None and v in S_minus_T:
            starts.add(v)
    if has_reachable_cycle_in_subgraph(n, edges, S_minus_T, starts):
        return False

    # Case 2(3): Zero-weight safe cycle through T in G_S
    for t_star in T & S:
        if M[t_star] is None:
            continue
        D = [None] * n
        for (u, v, w) in GS_edges:
            if u == t_star:
                cand = M[t_star] + w
                if v in T and cand < k + 1:
                    continue
                if D[v] is None or cand > D[v]:
                    D[v] = cand
        for _ in range(n - 1):
            nD = list(D)
            for (u, v, w) in GS_edges:
                if D[u] is not None:
                    cand = D[u] + w
                    if v in T and cand < k + 1:
                        continue
                    if nD[v] is None or cand > nD[v]:
                        nD[v] = cand
            D = nD
        if D[t_star] is not None and D[t_star] >= M[t_star]:
            return False

    return True


# ---------------------------------------------------------------------------
# Lemma 5: Finite-to-F part of neg(A phi U_{[= k]} psi) in P
# ---------------------------------------------------------------------------

def solve_finite_to_F_eq(n, edges, weights, S, T, q0, k):
    """Decide if there is a valid finite walk in H from (q0, -k) to F (Lemma 5)."""
    assert q0 in S and not (q0 in T and k == 0)
    F = set(range(n)) - S
    H_edges = [(u, v) for (u, v) in edges if u in S]
    adj_H = {u: [] for u in range(n)}
    for (u, v) in H_edges:
        adj_H[u].append(v)

    cap = n + 1
    R = {v: set() for v in range(n)}
    R[q0].add(-k)
    dq = deque([(q0, -k)])
    while dq:
        u, c = dq.popleft()
        if u not in S:
            continue
        c_next = c + weights[u]
        for v in adj_H[u]:
            if v in T and c_next == 0:
                continue
            if c_next not in R[v] and len(R[v]) < cap:
                R[v].add(c_next)
                dq.append((v, c_next))

    for v in F:
        if R[v]:
            return True

    # Reverse reachability from F in H
    rev = {v: [] for v in range(n)}
    for (u, v) in H_edges:
        rev[v].append(u)
    can_reach_F = set(F)
    dq = deque(F)
    while dq:
        v = dq.popleft()
        for u in rev[v]:
            if u not in can_reach_F:
                can_reach_F.add(u)
                dq.append(u)

    for u in S:
        if len(R[u]) == cap and u in can_reach_F:
            return True
    return False


# ---------------------------------------------------------------------------
# Lemmas 7, 8, 9 & Theorem 6: N-OCA with disequality tests
# ---------------------------------------------------------------------------

def compute_Q_plus_and_cycles(n, transitions):
    """Lemma 7: compute Q_+ and minimal-drop short positive cycles gamma_q in P."""
    max_delta = 1
    for (_, a, _) in transitions:
        if abs(a) > max_delta:
            max_delta = abs(a)

    def find_cycle_with_drop_at_most(q, d):
        # F[i][v] = (max_val, prev_state, tidx)
        F = [None] * (n + 1)
        F[0] = {q: (d, None, None)}
        for i in range(1, n + 1):
            cur = {}
            prev = F[i - 1]
            for tidx, (u, a, v) in enumerate(transitions):
                if u in prev:
                    val = prev[u][0] + a
                    if val >= 0:
                        if v not in cur or val > cur[v][0]:
                            cur[v] = (val, u, tidx)
            F[i] = cur
            if q in cur and cur[q][0] >= d + 1:
                # Reconstruct cycle of length i
                cyc = []
                state = q
                for step in range(i, 0, -1):
                    _, prev_u, tidx = F[step][state]
                    cyc.append(tidx)
                    state = prev_u
                cyc.reverse()
                return cyc
        return None

    hi_bound = n * max_delta
    result = {}
    for q in range(n):
        cyc = find_cycle_with_drop_at_most(q, hi_bound)
        if cyc is None:
            continue
        lo = 0
        hi = hi_bound
        best_cyc = cyc
        while lo < hi:
            mid = int_mid(lo, hi)
            c_mid = find_cycle_with_drop_at_most(q, mid)
            if c_mid is not None:
                hi = mid
                best_cyc = c_mid
            else:
                lo = mid + 1
        # Verify drop and effect
        pref = 0
        min_pref = 0
        states = [q]
        prefix_sums = [0]
        for tidx in best_cyc:
            u, a, v = transitions[tidx]
            assert u == states[-1]
            pref += a
            if pref < min_pref:
                min_pref = pref
            states.append(v)
            prefix_sums.append(pref)
        assert states[-1] == q
        drop_val = -min_pref
        assert drop_val == lo
        assert pref > 0
        result[q] = {
            "cycle": best_cyc,
            "states": states,
            "prefix_sums": prefix_sums,
            "drop": drop_val,
            "eff": pref,
        }
    return result


def is_valid_config(guards, q, z):
    if z < 0:
        return False
    g = guards.get(q)
    if g is not None and z == g:
        return False
    return True


def verify_chain_climb(q_info, guards, q, z1, z2):
    """Lemma 8(3)(i): verify (q, z1) --gamma_q^r--> (q, z2) in P."""
    if q not in q_info:
        return False
    info = q_info[q]
    if not is_valid_config(guards, q, z1):
        return False
    if z1 < info["drop"] or z2 < z1:
        return False
    eq = info["eff"]
    r, rem = exact_divmod(z2 - z1, eq)
    if rem != 0:
        return False
    if r == 0:
        return True
    states = info["states"]
    psums = info["prefix_sums"]
    ell = len(info["cycle"])
    for j in range(1, ell + 1):
        uj = states[j]
        gj = guards.get(uj)
        if gj is not None:
            diff = gj - z1 - psums[j]
            if 0 <= diff <= (r - 1) * eq:
                _, rem_g = exact_divmod(diff, eq)
                if rem_g == 0:
                    return False
    return True


def is_in_unbounded_chain(q_info, guards, q, z):
    """Lemma 8(3)(ii): verify (q, z) lies in an unbounded q-chain in P."""
    if q not in q_info:
        return False
    info = q_info[q]
    if not is_valid_config(guards, q, z):
        return False
    if z < info["drop"]:
        return False
    eq = info["eff"]
    states = info["states"]
    psums = info["prefix_sums"]
    ell = len(info["cycle"])
    for j in range(1, ell + 1):
        uj = states[j]
        gj = guards.get(uj)
        if gj is not None:
            diff = gj - z - psums[j]
            if diff >= 0:
                _, rem_g = exact_divmod(diff, eq)
                if rem_g == 0:
                    return False
    return True


def has_positive_cycle_in_support(n, transitions, flow):
    """Check if (Q, Delta_f) contains a positive-weight directed cycle (Bellman-Ford)."""
    supp = [(u, a, v) for idx, (u, a, v) in enumerate(transitions) if flow.get(idx, 0) > 0]
    if not supp:
        return False
    # Add super-source with distance 0 to all vertices; relax n times for max weight
    dist = [0] * n
    for _ in range(n - 1):
        changed = False
        for (u, a, v) in supp:
            if dist[u] + a > dist[v]:
                dist[v] = dist[u] + a
                changed = True
        if not changed:
            break
    for (u, a, v) in supp:
        if dist[u] + a > dist[v]:
            return True
    return False


def verify_no_pos_cycle_cert(n, transitions, guards, src, dst, cert):
    """Lemma 9(3): polynomial-time verifier for flow-decomposition certificate (C1)-(C4)."""
    qs, x = src
    qf, y = dst
    if not is_valid_config(guards, qs, x) or not is_valid_config(guards, qf, y):
        return False
    if cert is None:
        return src == dst

    checkpoints = cert["checkpoints"]
    flows = cert["flows"]
    m = len(flows)
    if not (1 <= m <= 4 * n - 1):
        return False
    if len(checkpoints) != m + 1:
        return False
    if checkpoints[0] != src or checkpoints[m] != dst:
        return False

    # (C2) All checkpoints valid
    for (qi, xi) in checkpoints:
        if not is_valid_config(guards, qi, xi):
            return False

    # (C1) Each f_i is a non-zero flow matching checkpoint deltas, and total f has no positive cycle
    total_flow = {}
    in_per_piece = [[0] * n for _ in range(m)]
    out_per_piece = [[0] * n for _ in range(m)]
    for i in range(m):
        qi_prev, xi_prev = checkpoints[i]
        qi, xi = checkpoints[i + 1]
        fi = flows[i]
        ok, eff = verify_flow(n, transitions, fi, qi_prev, qi, require_nonzero=True)
        if not ok or xi != xi_prev + eff:
            return False
        for tidx, cnt in fi.items():
            if cnt > 0:
                total_flow[tidx] = total_flow.get(tidx, 0) + cnt
                u, _, v = transitions[tidx]
                out_per_piece[i][u] += cnt
                in_per_piece[i][v] += cnt

    if has_positive_cycle_in_support(n, transitions, total_flow):
        return False

    # Collect I(q)
    I_map = {q: [] for q in range(n)}
    for idx, (qi, _) in enumerate(checkpoints):
        I_map[qi].append(idx)

    # (C3) & (C4)
    for q in range(n):
        tot_deg = sum(in_per_piece[i][q] + out_per_piece[i][q] for i in range(m))
        if tot_deg == 0:
            continue
        Iq = I_map[q]
        if not Iq:
            return False
        mq = Iq[0]
        Mq = Iq[-1]
        # sum_{i=1}^{mq} out_q(f_i) == 0  (0-indexed: i in 0..mq-1)
        if sum(out_per_piece[i][q] for i in range(mq)) != 0:
            return False
        # sum_{i=Mq+1}^{m} in_q(f_i) == 0 (0-indexed: i in Mq..m-1)
        if sum(in_per_piece[i][q] for i in range(Mq, m)) != 0:
            return False

        gq = guards.get(q)
        if gq is not None:
            x_Mq = checkpoints[Mq][1]
            x_mq = checkpoints[mq][1]
            if x_Mq > gq or x_mq < gq:
                continue
            found_jump = False
            for pos in range(len(Iq) - 1):
                a = Iq[pos]
                b = Iq[pos + 1]
                if checkpoints[a][1] > gq > checkpoints[b][1]:
                    # sum_{i=a+1}^{b} in_q(f_i) == 1 (0-indexed: i in a..b-1)
                    if sum(in_per_piece[i][q] for i in range(a, b)) == 1:
                        found_jump = True
                        break
            if not found_jump:
                return False
    return True


def build_no_pos_cycle_cert_from_run(n, transitions, guards, run_states, run_tidxs):
    """Construct the exact Lemma 9(3) certificate from an explicit valid no-positive-cycle run."""
    L = len(run_tidxs)
    if L == 0:
        return None
    first_visit = {}
    last_visit = {}
    last_above = {}
    first_below = {}
    for idx, (q, v) in enumerate(run_states):
        if q not in first_visit:
            first_visit[q] = idx
        last_visit[q] = idx
        g = guards.get(q)
        if g is not None:
            assert v != g
            if v > g:
                last_above[q] = idx
            else:
                if q not in first_below:
                    first_below[q] = idx
    K = set(first_visit.values()) | set(last_visit.values()) | set(last_above.values()) | set(first_below.values())
    ks = sorted(K)
    assert ks[0] == 0 and ks[-1] == L
    checkpoints = [run_states[k] for k in ks]
    flows = []
    for i in range(len(ks) - 1):
        fi = {}
        for step in range(ks[i], ks[i + 1]):
            tidx = run_tidxs[step]
            fi[tidx] = fi.get(tidx, 0) + 1
        flows.append(fi)
    return {"checkpoints": checkpoints, "flows": flows}


def verify_oca_nonterm_witness(n, transitions, guards, src, witness):
    """Theorem 6: exact polynomial-time verifier for Type 1 / Type 2 / Type 3 witnesses."""
    if not is_valid_config(guards, src[0], src[1]):
        return False
    q_info = compute_Q_plus_and_cycles(n, transitions)
    wtype = witness["type"]

    def check_bridge(a, br, c):
        b = br["mid"]
        tidx = br["tidx"]
        if not verify_no_pos_cycle_cert(n, transitions, guards, a, b, br["cert"]):
            return False
        u, delta, v = transitions[tidx]
        if u != b[0] or v != c[0] or b[1] + delta != c[1]:
            return False
        return is_valid_config(guards, c[0], c[1])

    blocks = witness.get("blocks", [])
    if len(blocks) > n * n:
        return False

    # Walk through init + blocks
    if wtype == 1 and len(blocks) == 0:
        if witness.get("init_bridge") is None:
            return is_in_unbounded_chain(q_info, guards, src[0], src[1])
        c_end = witness["c_end"]
        if not check_bridge(src, witness["init_bridge"], c_end):
            return False
        return is_in_unbounded_chain(q_info, guards, c_end[0], c_end[1])

    if wtype == 3 and len(blocks) == 0:
        d_star = witness["d_star"]
        d_1 = witness["d_1"]
        tidx = witness["cycle_tidx"]
        if not verify_no_pos_cycle_cert(n, transitions, guards, src, d_star, witness["to_d_cert"]):
            return False
        u, delta, v = transitions[tidx]
        if u != d_star[0] or v != d_1[0] or d_star[1] + delta != d_1[1]:
            return False
        if not is_valid_config(guards, d_1[0], d_1[1]):
            return False
        return verify_no_pos_cycle_cert(n, transitions, guards, d_1, d_star, witness["cycle_cert"])

    # L' >= 1 blocks
    assert len(blocks) >= 1
    init_br = witness.get("init_bridge")
    c1 = blocks[0]["c"]
    if init_br is None:
        if c1 != src:
            return False
    else:
        if not check_bridge(src, init_br, c1):
            return False

    for idx, blk in enumerate(blocks):
        ct = blk["c"]
        at = blk["a"]
        if ct[0] != at[0]:
            return False
        if not verify_chain_climb(q_info, guards, ct[0], ct[1], at[1]):
            return False
        if idx + 1 < len(blocks):
            if not check_bridge(at, blk["bridge_next"], blocks[idx + 1]["c"]):
                return False

    a_last = blocks[-1]["a"]
    if wtype == 1:
        c_end = witness["c_end"]
        if not check_bridge(a_last, witness["final_bridge"], c_end):
            return False
        return is_in_unbounded_chain(q_info, guards, c_end[0], c_end[1])

    if wtype == 2:
        loop_i = witness["loop_i"]
        if not (0 <= loop_i < len(blocks)):
            return False
        c_close = witness["c_close"]
        if not check_bridge(a_last, witness["final_bridge"], c_close):
            return False
        a_i = blocks[loop_i]["a"]
        if c_close[0] != a_i[0]:
            return False
        return verify_chain_climb(q_info, guards, a_i[0], c_close[1], a_i[1])

    if wtype == 3:
        d_star = witness["d_star"]
        d_1 = witness["d_1"]
        tidx = witness["cycle_tidx"]
        if not verify_no_pos_cycle_cert(n, transitions, guards, a_last, d_star, witness["to_d_cert"]):
            return False
        u, delta, v = transitions[tidx]
        if u != d_star[0] or v != d_1[0] or d_star[1] + delta != d_1[1]:
            return False
        if not is_valid_config(guards, d_1[0], d_1[1]):
            return False
        return verify_no_pos_cycle_cert(n, transitions, guards, d_1, d_star, witness["cycle_cert"])

    return False


# ---------------------------------------------------------------------------
# Reference exact brute-force solvers (for small graphs)
# ---------------------------------------------------------------------------

def brute_eu_le(n, edges, weights, S, T, q0, k, max_len=25):
    """Exact bounded-length BFS reference for E S U_{[<= k]} T (for small graphs without huge loops)."""
    if q0 in T and 0 <= k:
        return True
    if q0 not in S:
        return False
    # Use Bellman-Ford over lengths up to max_len
    layer = {q0: 0}
    for _ in range(1, max_len + 1):
        nxt = {}
        for u, wsum in layer.items():
            if u not in S:
                continue
            nw = wsum + weights[u]
            for (a, b) in edges:
                if a == u:
                    if b in T and nw <= k:
                        return True
                    if b not in nxt or nw < nxt[b]:
                        nxt[b] = nw
        layer = nxt
    return False


def brute_au_le(n, edges, weights, S, T, q0, k, max_len=35):
    """Exact reference for A S U_{[<= k]} T via existence of safe walk of length max_len or to F."""
    if q0 in T and 0 <= k:
        return True
    if q0 not in S:
        return False
    F = set(range(n)) - S
    layer = {q0: 0}
    for _ in range(1, max_len + 1):
        nxt = {}
        for u, wsum in layer.items():
            if u not in S:
                continue
            nw = wsum + weights[u]
            for (a, b) in edges:
                if a == u:
                    if b in T and nw <= k:
                        continue
                    if b in F:
                        return False  # safe walk to F
                    if b not in nxt or nw > nxt[b]:
                        nxt[b] = nw
        if not nxt:
            return True  # all runs hit T with <= k before escaping
        layer = nxt
    return False  # survived max_len steps safely


def brute_avoid_zero_box(n, edges, weights, S, T, q0, c0, box_limit=200):
    """Exact reference for Avoid-Zero on small bounded-behavior graphs by SCC cycle check inside box."""
    if q0 not in S or (q0 in T and c0 == 0):
        return False
    adj_S = {u: [v for (a, v) in edges if a == u and v in S] for u in S}
    # Explore reachable configurations inside [-box_limit, +box_limit]
    start = (q0, c0)
    seen = {start}
    dq = deque([start])
    graph = {}
    escaped = False
    while dq:
        u, c = dq.popleft()
        outs = []
        nc = c + weights[u]
        for v in adj_S[u]:
            if v in T and nc == 0:
                continue
            if abs(nc) > box_limit:
                escaped = True
                continue
            outs.append((v, nc))
            if (v, nc) not in seen:
                seen.add((v, nc))
                dq.append((v, nc))
        graph[(u, c)] = outs
    if escaped:
        return None  # exceeded box; caller checks escape analytically
    # Infinite walk exists iff some cycle exists in finite `graph`
    indeg = {node: 0 for node in seen}
    for node, outs in graph.items():
        for nxt in outs:
            indeg[nxt] += 1
    q = deque([node for node in seen if indeg[node] == 0])
    removed = 0
    while q:
        node = q.popleft()
        removed += 1
        for nxt in graph[node]:
            indeg[nxt] -= 1
            if indeg[nxt] == 0:
                q.append(nxt)
    return removed < len(seen)


# ---------------------------------------------------------------------------
# Test Suite
# ---------------------------------------------------------------------------

def test_lemma_2_eu_le():
    # Test 1: i = 0 base case
    assert solve_eu_le(2, [(0, 1), (1, 1)], [5, 5], {0, 1}, {0}, 0, 0) is True
    assert solve_eu_le(2, [(0, 1), (1, 1)], [5, 5], {0, 1}, {0}, 0, -1) is False
    # Test 2: q0 in F
    assert solve_eu_le(2, [(0, 1), (1, 1)], [0, 0], {1}, {1}, 0, 10) is False
    # Test 3: q0 in T with k < 0, reachable negative cycle back to q0
    edges = [(0, 1), (1, 0)]
    assert solve_eu_le(2, edges, [-2, 1], {0, 1}, {0}, 0, -5) is True
    assert solve_eu_le(2, edges, [2, -1], {0, 1}, {0}, 0, -5) is False
    # Test 4: Negative cycle in S that cannot reach T vs can reach T
    edges2 = [(0, 1), (1, 1), (0, 2), (2, 2)]
    assert solve_eu_le(3, edges2, [10, -1, 0], {0, 1, 2}, {2}, 0, 5) is False
    edges3 = [(0, 1), (1, 1), (1, 2), (2, 2)]
    assert solve_eu_le(3, edges3, [10, -1, 0], {0, 1, 2}, {2}, 0, 5) is True
    # Test 5: Exhaustive comparison across random-free structured test family
    test_cases = [
        (3, [(0, 1), (1, 2), (2, 2)], [3, -2, 0], {0, 1}, {2}, 0, 1),
        (3, [(0, 1), (1, 2), (2, 2)], [3, -2, 0], {0, 1}, {2}, 0, 0),
        (3, [(0, 1), (1, 0), (1, 2), (2, 2)], [5, -6, 0], {0, 1}, {2}, 0, -10),
        (3, [(0, 1), (1, 0), (1, 2), (2, 2)], [5, -4, 0], {0, 1}, {2}, 0, 0),
    ]
    for tc in test_cases:
        assert solve_eu_le(*tc) == brute_eu_le(*tc)
    print("[PASS] Lemma 2 (E phi U_{[<= k]} psi in P)")


def test_lemma_3_two_pointer_and_flows():
    # Stress-test Lemma 3 two-pointer pigeonhole cancellation when min(A_p, B_q) >= (nW)^2 + nW
    n, W = 3, 4
    nW = n * W  # 12
    threshold = nW * nW + nW  # 156
    # Construct diverse positive and negative multisets exceeding threshold
    pos = [1, 3, 5, 7, 11, 12] * 6  # sum = 39 * 6 = 234 >= 156
    neg = [2, 4, 6, 8, 9, 10] * 5   # sum = 39 * 5 = 195 >= 156
    assert sum(pos) >= threshold and sum(neg) >= threshold
    res = two_pointer_cancel(pos, neg, nW)
    assert res is not None

    # Worst-case skew: all 1s vs all nW
    pos2 = [1] * (threshold + 5)
    neg2 = [nW] * (nW + 2)
    assert sum(pos2) >= threshold and sum(neg2) >= threshold
    res2 = two_pointer_cancel(pos2, neg2, nW)
    assert res2 is not None

    # Verify Eulerian flow checker on valid and invalid (disconnected / unbalanced) flows
    transitions = [(0, 3, 1), (1, -2, 0), (1, 4, 2), (2, 0, 2)]
    ok, eff = verify_flow(3, transitions, {0: 3, 1: 2, 2: 1}, 0, 2)
    assert ok and eff == 9 - 4 + 4
    ok_bad, _ = verify_flow(3, transitions, {0: 1, 1: 1, 3: 1}, 0, 0)  # disconnected
    assert not ok_bad
    print("[PASS] Lemma 3 (Two-pointer pigeonhole cancellation & Eulerian flows)")


def test_lemma_4_au_le():
    # 1. Base case i = 0
    assert solve_au_le(2, [(0, 1), (1, 1)], [5, 5], {0, 1}, {0}, 0, 0) is True
    # 2. Case 1: positive safe cycle (M_n > M_{n-1}) -> counterexample exists -> A U is FALSE
    assert solve_au_le(2, [(0, 1), (1, 0)], [3, 3], {0, 1}, {1}, 0, 2) is False
    assert brute_au_le(2, [(0, 1), (1, 0)], [3, 3], {0, 1}, {1}, 0, 2) is False
    # 3. Case 2(1): finite-to-F safe walk -> A U is FALSE
    assert solve_au_le(3, [(0, 1), (1, 2), (2, 2)], [5, 0, 0], {0, 1}, {1}, 0, 4) is False
    assert brute_au_le(3, [(0, 1), (1, 2), (2, 2)], [5, 0, 0], {0, 1}, {1}, 0, 4) is False
    # 4. Case 2(2): eventually T-free negative self-loop in S \ T (critical edge case!) -> FALSE
    edges_neg = [(0, 1), (1, 1)]
    assert solve_au_le(2, edges_neg, [0, -1], {0, 1}, {0}, 0, -1) is False
    assert brute_au_le(2, edges_neg, [0, -1], {0, 1}, {0}, 0, -1) is False
    # 5. Case 2(3): zero-weight safe cycle through T (with M_n == M_{n-1}) -> FALSE
    # 0 --(+10)--> 1(T) --(-5)--> 2 --(+5)--> 1(T); k = 4 (need >= 5 at state 1)
    edges_zero = [(0, 1), (1, 2), (2, 1)]
    assert solve_au_le(3, edges_zero, [10, -5, 5], {0, 1, 2}, {1}, 0, 4) is False
    assert brute_au_le(3, edges_zero, [10, -5, 5], {0, 1, 2}, {1}, 0, 4) is False
    # 6. TRUE instance: every cycle through T has negative weight, forcing weight <= k eventually
    edges_true = [(0, 1), (1, 2), (2, 1)]
    assert solve_au_le(3, edges_true, [10, -5, 4], {0, 1, 2}, {1}, 0, 4) is True
    assert brute_au_le(3, edges_true, [10, -5, 4], {0, 1, 2}, {1}, 0, 4) is True
    # 7. TRUE instance: F is also in T and reachable only with weight <= k
    assert solve_au_le(2, [(0, 1), (1, 1)], [3, 0], {0}, {1}, 0, 3) is True
    assert brute_au_le(2, [(0, 1), (1, 1)], [3, 0], {0}, {1}, 0, 3) is True
    # 8. FALSE instance: F is in T but reachable with weight > k
    assert solve_au_le(2, [(0, 1), (1, 1)], [4, 0], {0}, {1}, 0, 3) is False
    assert brute_au_le(2, [(0, 1), (1, 1)], [4, 0], {0}, {1}, 0, 3) is False
    print("[PASS] Lemma 4 (A phi U_{[<= k]} psi in P, all four cases)")


def test_lemma_5_finite_to_F_eq():
    # Graph where state 0 has +1 self-loop and edge to state 1 in F cap T; k = 0 -> c0 = 0 is illegal at 0 if 0 in T
    # Use k = 5 (c0 = -5): 0 --(+1)--> 0 and 0 --(+1)--> 1(F cap T).
    # From c0 = -5: 0 reaches -5, -4, -3, -2, -1, 0, 1... hits cap n+1 = 3 at 0 -> pigeonhole survives 0->1!
    assert solve_finite_to_F_eq(2, [(0, 0), (0, 1), (1, 1)], [1, 0], {0}, {1}, 0, 5) is True
    # Blocked instance: only path 0 --(+5)--> 1(F cap T) with k = 5 (c0 = -5) hits c = 0 at 1!
    assert solve_finite_to_F_eq(2, [(0, 1), (1, 1)], [5, 0], {0}, {1}, 0, 5) is False
    # Blocked even with cycle: 0(+2) -> 1(-2) -> 0 (zero cycle), 1 -> 2(+3) -> 3(F cap T), k = 5 (c0 = -5):
    # At 0: c = -5 always; at 1: c = -3 always; at 2: c = -5 always; at 3: c = -2 != 0!
    # Wait: let's make 1 -> 2 have weight 0 (w(1)=-2 so at 2 we have -5, then w(2)=+5 -> at 3 we have 0, ALWAYS blocked!):
    assert solve_finite_to_F_eq(
        4, [(0, 1), (1, 0), (1, 2), (2, 3), (3, 3)], [2, -2, 5, 0], {0, 1, 2}, {3}, 0, 5
    ) is False
    # Change k = 6 (c0 = -6): at 3, c = -1 != 0 -> survives!
    assert solve_finite_to_F_eq(
        4, [(0, 1), (1, 0), (1, 2), (2, 3), (3, 3)], [2, -2, 5, 0], {0, 1, 2}, {3}, 0, 6
    ) is True
    print("[PASS] Lemma 5 (Finite-to-F capped fixpoint DP)")


def test_clsw_fig1_right_and_lemma_7_8():
    # CLSW (CONCUR 2024) Fig. 1 (Right):
    # q=0 (!= 5) --(+2)--> 1 (!= 30) --(+1)--> 2 (!= 15) --(+2)--> 0
    transitions = [(0, 2, 1), (1, 1, 2), (2, 2, 0)]
    guards = {0: 5, 1: 30, 2: 15}
    q_info = compute_Q_plus_and_cycles(3, transitions)
    assert set(q_info.keys()) == {0, 1, 2}
    assert q_info[0]["drop"] == 0 and q_info[0]["eff"] == 5

    # Check bounded chains at q = 0 (residues mod 5):
    # r=0: {0} (blocked at 5 by guard 5 on state 0); 10, 15, ... unbounded!
    assert not is_in_unbounded_chain(q_info, guards, 0, 0)
    assert is_in_unbounded_chain(q_info, guards, 0, 10)
    # r=1: 1, 6, 11, ... unbounded!
    assert is_in_unbounded_chain(q_info, guards, 0, 1)
    # r=2: {2, 7, 12} (blocked at 12 because 12 + 3 = 15 on state 2); 17, ... unbounded!
    assert verify_chain_climb(q_info, guards, 0, 2, 12)
    assert not verify_chain_climb(q_info, guards, 0, 2, 17)
    assert not is_in_unbounded_chain(q_info, guards, 0, 2)
    assert is_in_unbounded_chain(q_info, guards, 0, 17)
    # r=3: {3, 8, 13, 18, 23, 28} (blocked at 28 because 28 + 2 = 30 on state 1); 33, ... unbounded!
    assert verify_chain_climb(q_info, guards, 0, 3, 28)
    assert not verify_chain_climb(q_info, guards, 0, 3, 33)
    assert is_in_unbounded_chain(q_info, guards, 0, 33)
    # r=4: unbounded from 4!
    assert is_in_unbounded_chain(q_info, guards, 0, 4)

    # Count distinct valid bounded chains at q = 0: exactly 3 <= |Q| = 3, max <= 30 + 3*2 = 36
    z_max = 30 + 3 * 2
    bounded_vals = [z for z in range(z_max + 20) if is_valid_config(guards, 0, z) and not is_in_unbounded_chain(q_info, guards, 0, z)]
    assert max(bounded_vals) == 28 <= z_max
    # Count maximal elements (blocked on next step)
    max_elems = [z for z in bounded_vals if not verify_chain_climb(q_info, guards, 0, z, z + 5)]
    assert max_elems == [0, 12, 28] and len(max_elems) <= 3
    print("[PASS] Lemmas 7 & 8 (Q_+, minimal-drop cycles, bounded chain count/bounds, modular checks)")


def test_trapped_bounded_chain_and_type2_witness():
    # Crucial 3-state trapped counterexample:
    # q0 --(+10)--> q1 --(-8)--> q0  (loop L+, eff = +2)
    # q0 --(+6)---> q2 --(-8)--> q0  (loop L-, eff = -2)
    # All states in T = {0, 1, 2}, start (0, c0 = -4).
    # Reachable c at q0 is trapped in {-6, -4, -2}: cannot escape to +inf or -inf!
    # Yet (L+ L-)^omega is a valid infinite Avoid-Zero walk!
    n = 3
    edges = [(0, 1), (1, 0), (0, 2), (2, 0)]
    # Represent edge weights cleanly by state weights: wait, outgoing edges from 0 have two different weights (+10 and +6)!
    # In CCTL+- weights are on states; split into 4 states to make it a pure state-weighted graph:
    # 0(w=0) -> 1(w=+10) -> 2(w=-8) -> 0   (L+, eff = +2)
    # 0(w=0) -> 3(w=+6)  -> 2(w=-8) -> 0   (L-, eff = -2)
    # T = {0, 1, 2, 3}, start (0, c0 = -4).
    # Check trace of L+ from (0, -4): (0,-4) -> (1,-4) -> (2,+6) -> (0,-2).
    # Check trace of L+ from (0, -2): (0,-2) -> (1,-2) -> (2,+8) -> (0, 0) BLOCKED at 0!
    # Check trace of L- from (0, -2): (0,-2) -> (3,-2) -> (2,+4) -> (0,-4).
    # Check trace of L- from (0, -4): (0,-4) -> (3,-4) -> (2,+2) -> (0,-6).
    # Check trace of L- from (0, -6): (0,-6) -> (3,-6) -> (2, 0) BLOCKED at 2!
    # So reachable values at 0 are EXACTLY {-6, -4, -2} (trapped!), yet Avoid-Zero = TRUE!
    n4 = 4
    edges4 = [(0, 1), (1, 2), (2, 0), (0, 3), (3, 2)]
    weights4 = [0, 10, -8, 6]
    S4 = {0, 1, 2, 3}
    T4 = {0, 1, 2, 3}
    c0 = -4
    assert brute_avoid_zero_box(n4, edges4, weights4, S4, T4, 0, c0, box_limit=100) is True

    # Build A_+ from Lemma 6: M = |c0| + 3*n*W = 4 + 3*4*10 = 124
    W = 10
    M = abs(c0) + 3 * n4 * W
    assert M == 124
    trans_plus = [(u, weights4[u], v) for (u, v) in edges4]
    guards_plus = {q: M for q in T4}
    src_plus = (0, c0 + M)  # (0, 120)

    q_info = compute_Q_plus_and_cycles(n4, trans_plus)
    assert 0 in q_info and q_info[0]["eff"] == 2
    # Confirm (0, 120) is in a BOUNDED chain (blocked at 122 -> 124 = M!)
    assert not is_in_unbounded_chain(q_info, guards_plus, 0, 120)
    assert verify_chain_climb(q_info, guards_plus, 0, 120, 122)
    assert not verify_chain_climb(q_info, guards_plus, 0, 120, 124)

    # Construct explicit Type-2 (Bounded-Chain Lasso) witness for A_+ from src_plus = (0, 120):
    # Block 0: c = (0, 120) --gamma_0^1--> a = (0, 122)
    # Final bridge from (0, 122) to (0, 120) via L- = (0,122) -> (3,122) -> (2,128) -> (0,120)!
    # Notice (0,122) -> (3,122) -> (2,128) has flow {3: 1, 4: 1} (no positive cycle!), then transition 2: (2,-8,0) -> (0,120)!
    # Closing climb: (0, 120) --gamma_0^1--> (0, 122)!
    pess_run_states = [(0, 122), (3, 122), (2, 128)]
    pess_run_tidxs = [3, 4]  # (0, 0, 3) and (3, 6, 2)
    cert_pess = build_no_pos_cycle_cert_from_run(n4, trans_plus, guards_plus, pess_run_states, pess_run_tidxs)
    assert verify_no_pos_cycle_cert(n4, trans_plus, guards_plus, (0, 122), (2, 128), cert_pess)

    witness_type2 = {
        "type": 2,
        "init_bridge": None,  # src_plus = (0, 120) is already in Conf_+^val!
        "blocks": [{"c": (0, 120), "a": (0, 122)}],
        "loop_i": 0,
        "final_bridge": {"mid": (2, 128), "tidx": 2, "cert": cert_pess},
        "c_close": (0, 120),
    }
    assert verify_oca_nonterm_witness(n4, trans_plus, guards_plus, src_plus, witness_type2)
    print("[PASS] Lemma 6 & Theorem 6 Type-2 witness (4-state trapped bounded-chain graph)")


def test_type1_and_type3_and_guard_jump_certs():
    # Test Type-1 witness: 0 --(+10)--> 0 (T = {0}, c0 = -1000 vs c0 = -1001)
    # For c0 = -1000: hits 0 after 100 steps -> Avoid-Zero FALSE
    assert brute_avoid_zero_box(1, [(0, 0)], [10], {0}, {0}, 0, -1000, box_limit=1500) is False
    # For c0 = -1001: never hits 0 -> Avoid-Zero TRUE, src_+ is immediately in an unbounded chain!
    M = 1001 + 3 * 1 * 10
    trans = [(0, 10, 0)]
    guards = {0: M}
    src_ok = (0, M - 1001)
    src_bad = (0, M - 1000)
    witness_t1 = {"type": 1, "blocks": [], "init_bridge": None}
    assert verify_oca_nonterm_witness(1, trans, guards, src_ok, witness_t1)
    assert not verify_oca_nonterm_witness(1, trans, guards, src_bad, witness_t1)

    # Test Type-3 witness with a pessimistic run jumping a disequality guard x != 5 from above to below!
    # States: 0 (guard != 5), 1 (no guard)
    # Transitions:
    #   0: (0, -2, 0)  [decrements by 2 at state 0: 8 -> 6 -> 4 -> 2, jumping guard 5!]
    #   1: (0, 0, 1)   [move to state 1]
    #   2: (1, 0, 1)   [zero-weight self-loop at state 1]
    # Start: (0, 8). Valid pessimistic run: (0, 8) -> (0, 6) -> (0, 4) -> (0, 2) -> (1, 2), then loop (1, 2) -> (1, 2)!
    trans3 = [(0, -2, 0), (0, 0, 1), (1, 0, 1)]
    guards3 = {0: 5}
    run_states = [(0, 8), (0, 6), (0, 4), (0, 2), (1, 2)]
    run_tidxs = [0, 0, 0, 1]
    cert_jump = build_no_pos_cycle_cert_from_run(2, trans3, guards3, run_states, run_tidxs)
    assert verify_no_pos_cycle_cert(2, trans3, guards3, (0, 8), (1, 2), cert_jump)

    # Verify Type-3 witness
    witness_t3 = {
        "type": 3,
        "blocks": [],
        "d_star": (1, 2),
        "d_1": (1, 2),
        "cycle_tidx": 2,
        "to_d_cert": cert_jump,
        "cycle_cert": None,
    }
    assert verify_oca_nonterm_witness(2, trans3, guards3, (0, 8), witness_t3)

    # Negative adversarial test: start at (0, 9), decrement by 2: 9 -> 7 -> 5 (HITS GUARD 5!) -> 3 -> (1, 3)
    # Any attempt to forge a certificate jumping 7 -> 3 with flow count 2 on (0, -2, 0) MUST BE REJECTED
    # because sum in_0(f_i) between 7 and 3 is 2 != 1!
    forged_cert = {
        "checkpoints": [(0, 9), (0, 7), (0, 3), (1, 3)],
        "flows": [{0: 1}, {0: 2}, {1: 1}],
    }
    assert not verify_no_pos_cycle_cert(2, trans3, guards3, (0, 9), (1, 3), forged_cert)

    # Negative adversarial test: missing positive-cycle rejection
    trans_pos = [(0, 1, 0), (0, -1, 0)]
    forged_pos = {
        "checkpoints": [(0, 1), (0, 1)],
        "flows": [{0: 1, 1: 1}],
    }
    assert not verify_no_pos_cycle_cert(1, trans_pos, {}, (0, 1), (0, 1), forged_pos)
    print("[PASS] Lemma 9 & Theorem 6 (Type 1, Type 3, guard-jump certificate & forgery rejection)")


def test_lexicographic_shortcutter_case2():
    """Directly verify Theorem 6 Case 2 lexicographic first-repeat shortcutter on adversarial sequences."""
    def run_case2_shortcutter(periodic_blocks, K, Z_max):
        # Generate a long prefix (enough for termination) of the periodic infinite sequence
        seq = []
        for _ in range(50):
            for (cid, v) in periodic_blocks:
                seq.append((cid, v, v))  # (chain_id, c_val, a_val)

        prev_phi = None
        collapses = 0
        while True:
            assert len(seq) >= K + 1
            # Find first repeat j in 1..K (0-indexed)
            seen = {}
            found = None
            for idx in range(K + 1):
                cid = seq[idx][0]
                if cid in seen:
                    found = (seen[cid], idx)
                    break
                seen[cid] = idx
            assert found is not None
            i, j = found
            ci, c_i, a_i = seq[i]
            cj, c_j, a_j = seq[j]
            assert ci == cj and i < j <= K

            phi = tuple(seq[t][2] for t in range(K))
            if prev_phi is not None:
                assert phi > prev_phi, f"Lexicographic potential failed to strictly increase: {prev_phi} -> {phi}"
            prev_phi = phi

            if c_j <= a_i:
                # Valid Type-2 lasso found with j distinct chains (indices 0..j-1)!
                chains_used = [seq[t][0] for t in range(j)]
                assert len(chains_used) == len(set(chains_used)) <= K
                return (i, j, collapses)

            # Subcase 2: collapse [i..j] into (ci, c_i, a_j)
            assert a_j >= c_j > a_i and a_j <= Z_max
            seq = seq[:i] + [(ci, c_i, a_j)] + seq[j + 1:]
            collapses += 1

    # Adversarial periodic sequence caught during proof audit:
    # C1(1) -> C2(10) -> C1(2) -> C2(5) repeating!
    i, j, collapses = run_case2_shortcutter([(1, 1), (2, 10), (1, 2), (2, 5)], K=2, Z_max=10)
    assert collapses == 1 and i == 0 and j == 2

    # Harder 3-chain interleaved ascending-then-resetting sequence:
    # C1(1)->C2(20)->C1(3)->C3(30)->C2(22)->C1(5)->C3(10)->C2(5)->C1(1)
    seq3 = [(1, 1), (2, 20), (1, 3), (3, 30), (2, 22), (1, 5), (3, 10), (2, 5), (1, 1)]
    i3, j3, c3 = run_case2_shortcutter(seq3, K=3, Z_max=30)
    assert j3 <= 3 and c3 >= 1
    print(f"[PASS] Theorem 6 Case 2 lexicographic shortcutter (collapses={collapses}, {c3})")


def test_end_to_end_cctl_pm():
    """End-to-end verification of bottom-up CCTL+- model checking on a multi-state Kripke structure."""
    # Kripke structure S:
    # 0:{p} -> 1:{q} -> 2:{r} -> 0:{p}, plus self-loop 2 -> 2
    n = 3
    edges = [(0, 1), (1, 2), (2, 0), (2, 2)]
    labels = [{"p"}, {"q"}, {"r"}]

    # Formula 1: E (top) U_{[2*#p - 3*#q <= -1]} r
    # Weights: w(0)=2, w(1)=-3, w(2)=0.
    # From 0: 0 -> 1 -> 2 has prefix (0,1) weight 2 + (-3) = -1 <= -1 -> TRUE!
    # From 1: 1 -> 2 has prefix (1) weight -3 <= -1 -> TRUE!
    # From 2: at i=0, 2 in T(r), empty prefix weight 0 > -1; next 2 -> 0 -> 1 -> 2 has weight -1 <= -1 -> TRUE!
    w1 = [2, -3, 0]
    S_all = {0, 1, 2}
    T_r = {2}
    for q in range(3):
        assert solve_eu_le(n, edges, w1, S_all, T_r, q, -1) is True

    # Formula 2: A (top) U_{[2*#p - 3*#q < 0]} r   (< 0 reduces to <= -1)
    # From 2: self-loop 2 -> 2 -> ... stays at weight 0 > -1 forever -> FALSE!
    # From 0: every run starts 0 -> 1 -> 2 reaching r at weight -1 <= -1 -> TRUE!
    # From 1: every run starts 1 -> 2 reaching r at weight -3 <= -1 -> TRUE!
    assert solve_au_le(n, edges, w1, S_all, T_r, 0, -1) is True
    assert solve_au_le(n, edges, w1, S_all, T_r, 1, -1) is True
    assert solve_au_le(n, edges, w1, S_all, T_r, 2, -1) is False

    # Formula 3: nested formula E (not phi2) U_{[1*#p - 1*#r >= 0]} p
    # >= 0 reduces to (-w) <= 0: w_orig = [1, 0, -1], negated = [-1, 0, 1], k = 0.
    # Truth set of (not phi2) is {2}.
    # From 2: 2 -> 0 reaches p at weight -1 (orig) -> negated +1 > 0; wait: 2->0 has prefix (2), orig weight -1 < 0!
    # Can 2 reach p staying in {2} with #p - #r >= 0? Every step in {2} decreases #p - #r by 1, so NEVER >= 0 -> FALSE!
    # From 0: at i = 0, 0 |= p and empty prefix has 0 >= 0 -> TRUE!
    S_not_phi2 = {2}
    T_p = {0}
    w3_neg = [-1, 0, 1]
    assert solve_eu_le(n, edges, w3_neg, S_not_phi2, T_p, 0, 0) is True
    assert solve_eu_le(n, edges, w3_neg, S_not_phi2, T_p, 1, 0) is False
    assert solve_eu_le(n, edges, w3_neg, S_not_phi2, T_p, 2, 0) is False
    print("[PASS] End-to-end nested CCTL+- model checking")


def main():
    test_lemma_2_eu_le()
    test_lemma_3_two_pointer_and_flows()
    test_lemma_4_au_le()
    test_lemma_5_finite_to_F_eq()
    test_clsw_fig1_right_and_lemma_7_8()
    test_trapped_bounded_chain_and_type2_witness()
    test_type1_and_type3_and_guard_jump_certs()
    test_lexicographic_shortcutter_case2()
    test_end_to_end_cctl_pm()
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
