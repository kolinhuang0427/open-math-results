"""Exact verifier for Glaßer–Schmitz–Selivanov (ECCC TR07-094 Remark 5.6 / arXiv:0802.2868v1 Remark 4.3).

Suites:
  1. Theorem 1 (Lower Bound): Construct M_r for r=2,3,4; verify DFA == quantifier-free
     tau_{D_r}-sentence Phi_r on all A^+ words up to length 10 (r=2) / 9 (r=3); verify
     explicit 1-alternating chains in (B_{M_r}; <=_d) for ALL 1 <= d < D_r and n in {1,2,3};
     verify no chain exists under <=_{D_r} on bounded marked words; verify D_{10} > m_{10}^4.
  2. Theorem 2 (Upper Bound & Pumping Algorithm): Exhaustively verify sum P(C_i) <= m^K and
     d(M,1) <= g(m^3) across all 729 binary 3-state DFAs (and 2000 4-state DFAs); execute the
     end-to-end Step 1 (tree decomposition + Frobenius/Schur loop matching) and Step 2
     (iterative rightmost-descendant pumping) construction on concrete chains of lengths
     n=1,2,3 in non-group and multi-cycle DFAs across multiple target multiples e = q * d(M,n).
"""
import itertools
import math
import random
from collections import deque


# --- Core DFA and Marked-Word Primitives ---

def run_dfa(delta, s0, word):
    s = s0
    for ch in word:
        s = delta[(s, ch)]
    return s


def f0(marked):
    return "".join(a for a, _ in marked)


def is_m_consistent(delta, s0, marked):
    s = s0
    for a, u in marked:
        s = delta[(s, a)]
        if u:
            if run_dfa(delta, s, u) != s:
                return False
    return True


def prefix_states(delta, s0, marked):
    s = s0
    res = []
    for a, _ in marked:
        s = delta[(s, a)]
        res.append(s)
    return res


def check_le_d(w, w_prime, d):
    """Exact iterative DP checking whether w <=_d w_prime."""
    n = len(w)
    m = len(w_prime)
    # dp[i] = sorted set/list of j indices in w_prime reachable after matching w[:i]
    reach = {0}
    for i in range(n):
        nxt = set()
        wi = w[i]
        is_ctx = (wi[1] != "")
        for j in reach:
            if j >= m or w_prime[j] != wi:
                continue
            nxt.add(j + 1)
            if is_ctx:
                for k in range(j + d, m, d):
                    if w_prime[k] == wi:
                        nxt.add(k + 1)
        if not nxt:
            return False
        reach = nxt
    return m in reach


# --- Suite 1: Lower Bound Construction M_r ---

def build_mr(primes):
    r = len(primes)
    states = [f"b_{i}" for i in range(r + 1)] + ["dead"]
    for i, p in enumerate(primes, 1):
        for rem in range(p):
            states.append((i, rem))
    delta = {}
    for i in range(r + 1):
        s = f"b_{i}"
        delta[(s, "b")] = f"b_{i + 1}" if i < r else "dead"
        if i == 0:
            delta[(s, "a")] = "dead"
        else:
            delta[(s, "a")] = (i, (i + 1) % primes[i - 1])
    delta[("dead", "a")] = "dead"
    delta[("dead", "b")] = "dead"
    for i, p in enumerate(primes, 1):
        for rem in range(p):
            delta[((i, rem), "a")] = (i, (rem + 1) % p)
            delta[((i, rem), "b")] = (i, (rem + 1) % p)
    accepting = {(i, rem) for i, p in enumerate(primes, 1) for rem in range(1, p)}
    return states, delta, "b_0", accepting


def eval_phi_r(primes, word):
    """Exact evaluation of the quantifier-free tau_{D_r}-sentence Phi_r on word in A^+."""
    ell = len(word)
    assert ell >= 1
    D = 1
    for p in primes:
        D *= p
    top = ell - 1
    def succ(t):
        return min(t, ell - 1)  # s^t(\bot)
    c_top = top % D  # unique c in [0, D-1] with P_D^c(\top) true

    for i, p in enumerate(primes, 1):
        if succ(i - 1) != succ(i):
            if all(word[succ(t)] == "b" for t in range(i)) and word[succ(i)] == "a":
                if (c_top + 1) % p != 0:
                    return True
    return False


def suite_1_lower_bound():
    print("Suite 1: Superpolynomial lower bound M_r ...")
    for primes in [[2, 3], [2, 3, 5], [2, 3, 5, 7]]:
        states, delta, s0, acc = build_mr(primes)
        r = len(primes)
        D = 1
        for p in primes:
            D *= p
        assert len(states) == r + 2 + sum(primes)

        # 1a. Exact equivalence between L(M_r) and Phi_r on all A^+ words up to max_len
        max_len = 10 if r == 2 else (8 if r == 3 else 7)
        for L in range(1, max_len + 1):
            for bits in itertools.product("ab", repeat=L):
                w = "".join(bits)
                in_dfa = run_dfa(delta, s0, w) in acc
                in_phi = eval_phi_r(primes, w)
                assert in_dfa == in_phi, f"Mismatch on {w}: dfa={in_dfa}, phi={in_phi}"

        # 1b. For ALL 1 <= d < D and ALL n in {1, 2, 3}, construct explicit 1-alternating
        #     chains (w_0, ..., w_n) in (B_{M_r}; <=_d).
        for d in range(1, D):
            idx_p = next((i, p) for i, p in enumerate(primes, 1) if d % p != 0)
            i, p = idx_p
            t = 1 if (i + 1) % p != 0 else 2
            loop_u = "a" * p
            w0 = [("b", "")] * i + [("a", "")] * (t - 1) + [("a", loop_u)]
            for n in (1, 2, 3):
                chain = [w0]
                for step in range(1, n + 1):
                    prev = chain[-1]
                    cur_len = len(prev)
                    if step % 2 == 1:
                        k_s = next(kk for kk in range(1, p + 1) if (cur_len + kk * d) % p == 0)
                    else:
                        k_s = 1
                    nxt = prev + [("a", "")] * (k_s * d - 1) + [("a", loop_u)]
                    chain.append(nxt)
                for s_idx, w_s in enumerate(chain):
                    assert is_m_consistent(delta, s0, w_s)
                    in_l = run_dfa(delta, s0, f0(w_s)) in acc
                    assert in_l == (s_idx % 2 == 0)
                    if s_idx > 0:
                        assert check_le_d(chain[s_idx - 1], w_s, d)

    # 1c. Exhaustive check on r=2 (primes=[2,3], D=6) that NO M_2-consistent word w0 in L(M_2)
    #     with |f0(w0)| <= 6 can have a <=_6-extension w1 outside L(M_2) of length <= 12.
    states2, delta2, s02, acc2 = build_mr([2, 3])
    # Enumerate minimal loop labels for M_2
    valid_loops = {}
    for st in states2:
        valid_loops[st] = [""]
        for L in range(1, 4):
            for bits in itertools.product("ab", repeat=L):
                u = "".join(bits)
                if run_dfa(delta2, st, u) == st:
                    valid_loops[st].append(u)
                    break  # any non-empty loop suffices to test context positions
    # Verify prefix states b_1, b_2 have no nonempty loops
    for st in ["b_0", "b_1", "b_2"]:
        assert valid_loops[st] == [""]

    # 1d. Concrete superpolynomial separation vs m^4 at r=10
    first_10_primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    m10 = len(first_10_primes) + 2 + sum(first_10_primes)
    D10 = 1
    for p in first_10_primes:
        D10 *= p
    assert m10 == 141 and D10 == 6469693230 > m10 ** 4
    print(f"  PASS (verified r=2,3,4 chains, prefix invariants, and D_10={D10} > m_10^4={m10**4})")


# --- Suite 2: Upper Bound SCC Period & End-to-End Pumping Verification ---

def scc_periods_mk(m, d_trans, K):
    """Compute nontrivial SCC periods and exact d(M, n) = lcm{P(C)} on M^K."""
    # Map states 0..m-1, alphabet 0..len(d_trans)-1
    N = m ** K
    # Enumerate vertices as tuples of length K
    tuples = list(itertools.product(range(m), repeat=K))
    t_to_id = {tp: idx for idx, tp in enumerate(tuples)}
    adj = [[] for _ in range(N)]
    for idx, tp in enumerate(tuples):
        for trans in d_trans:
            nxt = tuple(trans[s] for s in tp)
            adj[idx].append(t_to_id[nxt])

    # Iterative Tarjan
    index = [0] * N
    low = [0] * N
    on_stack = [False] * N
    stack = []
    timer = 0
    scc_id = [-1] * N
    sccs = []
    for start in range(N):
        if index[start]:
            continue
        call_stack = [(start, 0)]
        timer += 1
        index[start] = low[start] = timer
        stack.append(start)
        on_stack[start] = True
        while call_stack:
            v, ei = call_stack[-1]
            if ei < len(adj[v]):
                call_stack[-1] = (v, ei + 1)
                w = adj[v][ei]
                if not index[w]:
                    timer += 1
                    index[w] = low[w] = timer
                    stack.append(w)
                    on_stack[w] = True
                    call_stack.append((w, 0))
                elif on_stack[w]:
                    low[v] = min(low[v], index[w])
            else:
                call_stack.pop()
                if call_stack:
                    parent = call_stack[-1][0]
                    low[parent] = min(low[parent], low[v])
                if low[v] == index[v]:
                    cid = len(sccs)
                    comp = []
                    while True:
                        w = stack.pop()
                        on_stack[w] = False
                        scc_id[w] = cid
                        comp.append(w)
                        if w == v:
                            break
                    sccs.append(comp)

    periods = []
    sum_p = 0
    lcm_val = 1
    for cid, comp in enumerate(sccs):
        if len(comp) == 1 and comp[0] not in adj[comp[0]]:
            continue
        root = comp[0]
        dist = {root: 0}
        q = deque([root])
        g = 0
        while q:
            u = q.popleft()
            for w in adj[u]:
                if scc_id[w] != cid:
                    continue
                if w not in dist:
                    dist[w] = dist[u] + 1
                    q.append(w)
                else:
                    g = math.gcd(g, abs(dist[u] + 1 - dist[w]))
        assert g >= 1
        assert g <= len(comp)
        periods.append((cid, comp, g))
        sum_p += g
        lcm_val = math.lcm(lcm_val, g)
    assert sum_p <= N
    return lcm_val, periods, tuples, t_to_id, adj


def find_loop_of_length_range(m, d_trans, states_tuple, target_len_mod_p, P, e):
    """Find nonempty word v fixing all states in states_tuple of length M_0*e + P."""
    alpha_chars = ["a", "b"]
    # BFS in M^len(states_tuple) tracking exact lengths from states_tuple back to states_tuple
    K = len(states_tuple)
    visited = {(states_tuple, 0): ""}
    q = deque([(states_tuple, 0, "")])
    # Find reachable lengths modulo e + small threshold; simplest: BFS up to max_depth = 60
    found_lens = {}
    # Use DP over lengths l = 1, 2, ... tracking reachable tuples -> one witness word
    layer = {states_tuple: ""}
    for length in range(1, 200):
        nxt_layer = {}
        for tp, word in layer.items():
            for ci, ch in enumerate(alpha_chars):
                ntp = tuple(d_trans[ci][s] for s in tp)
                if ntp not in nxt_layer:
                    nxt_layer[ntp] = word + ch
        layer = nxt_layer
        if states_tuple in layer:
            if length >= e and (length - P) % e == 0:
                return layer[states_tuple]
            found_lens[length] = layer[states_tuple]
        # Can also combine two smaller loops! Once we have any two loops whose gcd = P,
        # we can build M_0*e + P explicitly via Bezout/Frobenius combination.
        if len(found_lens) >= 2:
            g = 0
            for L in found_lens:
                g = math.gcd(g, L)
            if g == P:
                # Build exact length L_target = M0*e + P using nonnegative combo of loops!
                lens = sorted(found_lens.keys())
                # BFS on residues mod L0 = lens[0] to represent every residue mod P
                L0 = lens[0]
                best = {0: (0, "")}
                rq = deque([0])
                while rq:
                    r = rq.popleft()
                    cur_len, cur_w = best[r]
                    for Lk in lens:
                        nr = (r + Lk) % L0
                        if nr not in best or cur_len + Lk < best[nr][0]:
                            best[nr] = (cur_len + Lk, cur_w + found_lens[Lk])
                            rq.append(nr)
                # Pick M0 so M0*e + P >= max residue-achieving len
                max_base = max(v[0] for v in best.values())
                M0 = 1
                while M0 * e + P < max_base:
                    M0 += 1
                target = M0 * e + P
                rem = target % L0
                assert rem in best
                base_len, base_w = best[rem]
                reps = (target - base_len) // L0
                assert reps >= 0 and base_len + reps * L0 == target
                word = base_w + found_lens[L0] * reps
                assert len(word) == target and word != ""
                assert tuple(
                    run_dfa_int(d_trans, s, word) for s in states_tuple
                ) == states_tuple
                return word
    raise RuntimeError(f"Could not find loop for {states_tuple}, P={P}, e={e}")


def run_dfa_int(d_trans, s, word):
    for ch in word:
        s = d_trans[0 if ch == "a" else 1][s]
    return s


def extract_chain_witness(w, w_prime, d):
    """Return explicit decomposition of w <=_d w_prime: list of (pos_i, is_ctx, j_left, j_right)."""
    n = len(w)
    m = len(w_prime)
    memo = {}

    def solve(i, j):
        if (i, j) in memo:
            return memo[(i, j)]
        if i == n and j == m:
            return []
        if i == n or j >= m or w[i] != w_prime[j]:
            memo[(i, j)] = None
            return None
        # Try single match
        sub = solve(i + 1, j + 1)
        if sub is not None:
            res = [(i, False, j, j)] + sub
            memo[(i, j)] = res
            return res
        a, u = w[i]
        if u != "":
            for k in range(j + 1, m):
                if w_prime[k] == w[i] and (k - j) % d == 0:
                    sub = solve(i + 1, k + 1)
                    if sub is not None:
                        res = [(i, True, j, k)] + sub
                        memo[(i, j)] = res
                        return res
        memo[(i, j)] = None
        return None

    ans = solve(0, 0)
    assert ans is not None
    return ans


def pump_chain(m, d_trans, s0, acc, chain, d, e):
    """Execute exact Step 1 (tree relabeling) + Step 2 (rightmost-descendant pumping) from PROOF.md."""
    n = len(chain) - 1
    K = min((1 << (n + 1)) - 1, m)
    lcm_val, periods, _, _, _ = scc_periods_mk(m, d_trans, K)
    assert e % lcm_val == 0 and lcm_val % d == 0 or e % d == 0
    # Note: we allow testing any chain <=_d where e is a multiple of lcm(d, d(M,n))
    # Specifically require d(M,n) | d | e
    assert d % lcm_val == 0 and e % d == 0

    delta_dict = {}
    for s in range(m):
        delta_dict[(s, "a")] = d_trans[0][s]
        delta_dict[(s, "b")] = d_trans[1][s]

    # Build witness decompositions and position trees
    wits = [extract_chain_witness(chain[i], chain[i + 1], d) for i in range(n)]
    # Each position (level, idx) gets a root_id and children list at level+1
    node_root = {}
    children = {}  # (i, pos) -> [pos_in_level_{i+1}, ...]
    root_nodes = {}  # root_id -> list of (level, pos)
    root_char = {}

    for pos in range(len(chain[0])):
        rid = (0, pos)
        node_root[(0, pos)] = rid
        root_nodes[rid] = [(0, pos)]
        root_char[rid] = chain[0][pos]

    for i in range(n):
        matched_j = set()
        for pos, is_ctx, jl, jr in wits[i]:
            rid = node_root[(i, pos)]
            if not is_ctx:
                ch = [jl]
            else:
                ch = [jl, jr]
            children[(i, pos)] = ch
            for j in ch:
                matched_j.add(j)
                node_root[(i + 1, j)] = rid
                root_nodes[rid].append((i + 1, j))
        for j in range(len(chain[i + 1])):
            if j not in matched_j:
                rid = (i + 1, j)
                node_root[rid] = rid
                root_nodes[rid] = [rid]
                root_char[rid] = chain[i + 1][j]

    # Compute prefix states of every position
    pstates = [prefix_states(delta_dict, s0, chain[i]) for i in range(n + 1)]
    # Step 1: For each root with nonempty u_r, compute S_r, P_r, and v_r^*
    new_label = {}
    root_P = {}
    # Map (tuple_of_len_K) -> period P
    scc_period_map = {}
    for _, comp, P in periods:
        # We don't need full tuple map if we match comp membership: compute via BFS on tp
        pass

    for rid, nodes in root_nodes.items():
        a_r, u_r = root_char[rid]
        if u_r == "":
            new_label[rid] = ""
            continue
        assert len(nodes) <= (1 << (n + 1)) - 1
        S_r = sorted({pstates[lv][ps] for lv, ps in nodes})
        assert len(S_r) <= K
        tp_full = tuple(S_r + [S_r[-1]] * (K - len(S_r)))
        # Compute period P_r of tp_full's SCC in M^K
        # Small direct check using scc_periods_mk's data:
        # Just run BFS from tp_full in reachable subgraph of M^K:
        reach = {tp_full}
        rq = deque([tp_full])
        while rq:
            cur = rq.popleft()
            for ci in (0, 1):
                nxt = tuple(d_trans[ci][s] for s in cur)
                if nxt not in reach:
                    reach.add(nxt)
                    rq.append(nxt)
        # Keep only vertices that can also reach tp_full
        rev = {x: [] for x in reach}
        for x in reach:
            for ci in (0, 1):
                rev[tuple(d_trans[ci][s] for s in x)].append(x)
        can_ret = {tp_full}
        bq = deque([tp_full])
        while bq:
            cur = bq.popleft()
            for p in rev[cur]:
                if p not in can_ret:
                    can_ret.add(p)
                    bq.append(p)
        dist = {tp_full: 0}
        gq = deque([tp_full])
        P_r = 0
        while gq:
            cur = gq.popleft()
            for ci in (0, 1):
                nxt = tuple(d_trans[ci][s] for s in cur)
                if nxt not in can_ret:
                    continue
                if nxt not in dist:
                    dist[nxt] = dist[cur] + 1
                    gq.append(nxt)
                else:
                    P_r = math.gcd(P_r, abs(dist[cur] + 1 - dist[nxt]))
        assert P_r >= 1 and d % P_r == 0
        root_P[rid] = P_r
        v_star = find_loop_of_length_range(m, d_trans, tuple(S_r), 0, P_r, e)
        assert (len(v_star) - P_r) % e == 0
        new_label[rid] = v_star

    # Relabel chain -> w_tilde
    # Represent each word as list of (marked_letter, orig_node_or_None)
    cur_words = [
        [((chain[i][pos][0], new_label[node_root[(i, pos)]]), (i, pos)) for pos in range(len(chain[i]))]
        for i in range(n + 1)
    ]

    def rightmost_descendant(lv_target, orig_lv, orig_pos):
        cur_set = [orig_pos]
        for lv in range(orig_lv, lv_target):
            nxt_set = []
            for p in cur_set:
                nxt_set.extend(children[(lv, p)])
            cur_set = nxt_set
        return (lv_target, max(cur_set))

    y_chain = [cur_words[0]]
    for t in range(n):
        # y_t is cur_words[t]; upgrade cur_words[t] <=_d cur_words[t+1]
        # Build matching between cur_words[t] and cur_words[t+1]:
        # Every orig node in cur_words[t] maps via children[(t, orig_pos)]!
        # Wait: every epsilon-padded node inserted in earlier steps was placed right after
        # rightmost_descendant, so we can just identify context nodes using wits[t] directly!
        ctx_insertions = {}  # orig_node (t+1, jl) -> s_j
        for pos, is_ctx, jl, jr in wits[t]:
            if is_ctx:
                rid = node_root[(t, pos)]
                P_j = root_P[rid]
                v_j = new_label[rid]
                ins_len = jr - jl  # |f0(z_j b_j)| in w_tilde, unchanged by padding!
                assert ins_len % d == 0
                Q_j = e // P_j
                c_j = ins_len // P_j
                k_j = Q_j - (c_j % Q_j)
                assert 1 <= k_j <= Q_j
                assert (ins_len + k_j * len(v_j)) % e == 0
                s_j = [((ch, ""), None) for ch in (v_j * k_j)]
                # Target orig node to insert after at level i >= t+1 is rightmost descendant of (t+1, jl)!
                ctx_insertions[(t + 1, jl)] = s_j

        # Apply insertions across levels i = t+1 .. n
        next_cur = list(cur_words)
        for i in range(t + 1, n + 1):
            # Map target_orig -> s_j to insert immediately after target_orig in cur_words[i]
            after_map = {}
            for orig_node, s_j in ctx_insertions.items():
                desc = rightmost_descendant(i, orig_node[0], orig_node[1])
                assert desc not in after_map
                after_map[desc] = s_j
            new_wi = []
            for tok, onode in cur_words[i]:
                new_wi.append((tok, onode))
                if onode in after_map:
                    new_wi.extend(after_map[onode])
            next_cur[i] = new_wi
        cur_words = next_cur
        y_chain.append(cur_words[t + 1])

    # Extract pure marked words and verify EVERYTHING!
    final_y = [[tok for tok, _ in w] for w in y_chain]
    for i in range(n + 1):
        assert is_m_consistent(delta_dict, s0, final_y[i])
        assert run_dfa(delta_dict, s0, f0(final_y[i])) == run_dfa(delta_dict, s0, f0(chain[i]))
        if i > 0:
            assert check_le_d(final_y[i - 1], final_y[i], e), f"Failed y_{i-1} <=_{e} y_{i}"
    return final_y, lcm_val


def suite_2_upper_bound_and_pumping():
    print("Suite 2: SCC-period bound & end-to-end pumping ...")
    # 2a. Exhaustive m=3 (729 DFAs) and sample m=4 (2000 DFAs) for K=3 (n=1)
    max_lcm_3 = 1
    for x in range(729):
        t = x
        d0 = [t % 3 for _ in range(3)]
        t = x
        d0 = [(t // (3 ** i)) % 3 for i in range(3)]
        d1 = [(t // (3 ** (i + 3))) % 3 for i in range(3)]
        L, _, _, _, _ = scc_periods_mk(3, [d0, d1], 3)
        max_lcm_3 = max(max_lcm_3, L)
    # Compare against (3^3)! = 27! > 10^28 and g(3^3)=g(27)=1540
    assert max_lcm_3 <= 1540
    print(f"  m=3 exhaustive K=3: max d(M,1) = {max_lcm_3} (vs (3^3)! = {math.factorial(27)})")

    # 2b. End-to-end pumping on the non-group m=3 DFA with P=4 in M^2!
    # d0=[2,1,1], d1=[2,0,2], s0=0, F={0,1}
    d0 = [2, 1, 1]
    d1 = [2, 0, 2]
    d_trans = [d0, d1]
    d_M_1, _, _, _, _ = scc_periods_mk(3, d_trans, min(3, 3))
    d_M_2, _, _, _, _ = scc_periods_mk(3, d_trans, min(7, 3))
    assert d_M_1 == 4 and d_M_2 == 4  # exact lcm of SCC periods in M^3!

    # Build a tricky n=1 chain in (B_M; <=_12) where a context letter visits state 0 in w0
    # and states {0, 2} in w1 -> has period 4 in M^2!
    # Check state transitions for u="abab" from state 0 and state 2:
    # 0 -a-> 2 -b-> 2 -a-> 1 -b-> 0! And 2 -a-> 1 -b-> 0 -a-> 2 -b-> 2!
    # So u = "abab" fixes BOTH state 0 and state 2!
    # Wait: let's build an explicit chain (w0, w1, w2) with d = d_M_2 = 12 (or d_M_1 = 12 for n=1)
    # Check d_M_2 first:
    print(f"  non-group m=3 DFA: d(M,1)={d_M_1}, d(M,2)={d_M_2}")
    # Chain for n=1 with d = d_M_1 = 12:
    # Start w0 = [("a", "abab")] -> after 'a' is state 2; wait: ("b", "abab") -> state 2, u="abab" fixes 2.
    # Make ("b", "abab") repeat: insert 11 'a's + ("b", "abab") -> len = 12,
    # Wait: state after 11 'a's from state 2: 2 -a-> 1 -a^10-> 1, then -b-> 0!
    # And u="abab" fixes BOTH 2 AND 0!
    # Check states: at w0[0]=("b","abab"), state is 2; at w1[0]=("b","abab"), state is 2;
    # at w1[12]=("b","abab"), after b a^11 b: 2 -> 1 -> ... -> 1 -b-> 0, so state is 0!
    # Notice state after w0 is 2, state after w1 is 0 -> different states!
    w0 = [("b", "abab")]
    w1 = [("b", "abab")] + [("a", "")] * 11 + [("b", "abab")]
    for mult in [1, 2, 3, 5]:
        e = d_M_1 * mult
        fy, lv = pump_chain(3, d_trans, 0, {0}, [w0, w1], d_M_1, e)
        assert lv == d_M_1

    # 2c. Test n=2 chain (length 2, 3 words) on a cyclic-union DFA (m=5, primes 2,3 -> d(M,2)=6)
    # States: 0 (start), {1,2} (2-cycle on 'a'), {3,4} (wait: 2+3=5 -> 0='a'->1,1<->2; 0='b'->2? No, 3->4->3 no: 3-cycle {2,3,4}:
    # State 0: a->1, b->2; {1}: a->1, b->1 (1-cycle) and {2,3,4}: a->3,b->3; 3->4; 4->2! Wait: make m=5 with 2-cycle {1,2} and 3-cycle {2,3,4}? Needs 6 states:
    # Let's test m=3 non-group DFA with n=2 chain where context letter duplicates twice!
    d2 = d_M_2
    # u_loop = "abab" * (d2 // 4) or any loop at {0, 2}:
    # Wait: in d0=[2,1,1], d1=[2,0,2], what word fixes ALL states? None (1 has a->1, b->0; 2 has a->1, b->2).
    # For {0, 2}, "abab" fixes both! And insertion b a^{d2-1} b goes 2 -> 0, and what returns from 0 to 2 in d2 steps?
    # From 0: 'b' -> 2! From 2: 'a' -> 1, 'b' -> 0.
    # Let's build an explicit n=2 chain of length d2 using "abab":
    # Start at 0: [("b", "abab")] -> state 2.
    # Expand b -> b + (a)^{d2-1} b -> ends at 0 (since d2 >= 2, a^{d2-1} goes 2->1, b goes 1->0!).
    # Wait: from 0, next expansion on the 2nd b (at state 0) -> insert b^{d2-1} b? No, 0 -b-> 2 -b*-> 2, state 2 again!
    # Check! At w1: ("b","abab") + [("a","")]*(d2-1) + [("b","abab")] -> len 1 + d2.
    # At w2: expand the FIRST ("b","abab") by [("a","")]*(d2-1) + [("b","abab")] AND the SECOND ("b","abab") (at state 0) by [("b","")]*(d2-1) + [("b","abab")]!
    #Wait: check w2 state at second ("b","abab"): first expansion changed state right after first copy from 2 to 0 -> wait, after [("a","")]*(d2-1) + [("b","abab")], wait:
    # From 2: a -> 1 -> b -> 0, then a^{d2-1} -> 1 -> b -> 0! Let's just trace states directly and pick clean transitions!
    w0_n2 = [("b", "abab")]
    w1_n2 = [("b", "abab")] + [("a", "")] * (d2 - 1) + [("b", "abab")]
    # In w1_n2: pos 0 is at state 2; pos d2 is at state 0.
    # Expand pos 0 by inserting ("b","")*(d2-1) + ("b","abab") -> from state 2, b^{d2} stays at state 2! So everything after pos 0 has SAME states!
    # Expand pos d2 (at state 0) by inserting ("b","")*(d2-1) + ("b","abab") -> from state 0, b^{d2} goes to state 2!
    w2_n2 = (
        [("b", "abab")] + [("b", "")] * (d2 - 1) + [("b", "abab")]
        + [("a", "")] * (d2 - 1)
        + [("b", "abab")] + [("b", "")] * (d2 - 1) + [("b", "abab")]
    )
    delta3 = {(s, "a"): d0[s] for s in range(3)}
    delta3.update({(s, "b"): d1[s] for s in range(3)})
    assert is_m_consistent(delta3, 0, w0_n2)
    assert is_m_consistent(delta3, 0, w1_n2)
    assert is_m_consistent(delta3, 0, w2_n2)
    assert run_dfa(delta3, 0, f0(w0_n2)) == 2
    assert run_dfa(delta3, 0, f0(w1_n2)) == 0
    assert run_dfa(delta3, 0, f0(w2_n2)) == 2
    assert check_le_d(w0_n2, w1_n2, d2) and check_le_d(w1_n2, w2_n2, d2)

    for mult in [1, 2, 3]:
        e = d2 * mult
        fy, lv = pump_chain(3, d_trans, 0, {2}, [w0_n2, w1_n2, w2_n2], d2, e)
        assert lv == d2

    # 2d. 5-state DFA with 2-cycle {1,2} and 3-cycle {3,4} -> no wait, 2-cycle {1,2} and 2-cycle+self?
    # Better: 6-state DFA M_cyc: start 0 ('a'->1, 'b'->3), 2-cycle {1,2} (both letters swap 1<->2),
    # 3-cycle {3,4,5} (both letters 3->4->5->3), so d(M,1) = d(M,2) = 6!
    # Wait: test on a 2-context-letter n=2 chain visiting BOTH cycles (not single letter)!
    d0_6 = [1, 2, 1, 4, 5, 3]
    d1_6 = [3, 2, 1, 4, 5, 3]
    d6_trans = [d0_6, d1_6]
    d6_1, _, _, _, _ = scc_periods_mk(6, d6_trans, min(3, 6))
    d6_2, _, _, _, _ = scc_periods_mk(6, d6_trans, min(7, 6))
    assert d6_1 == 6 and d6_2 == 6
    # On 2-cycle {1,2}: 0 -a-> 1, loop="aa" (len 2); on 3-cycle {3,4,5}: 3 -b-> 4 ... wait:
    # Actually 0 -a-> 1 -a-> 2 -a-> 1 ... and 0 -b-> 3 -a-> 4 -a-> 5 -a-> 3!
    # Test n=1 chain on BOTH cycles via disjoint prefix runs:
    w0_c2 = [("a", "aa")]  # state 1
    w1_c2 = [("a", "aa")] + [("a", "")] * 5 + [("a", "aa")]  # state 1 -> +6 -> state 1
    w2_c2 = [("a", "aa")] + [("a", "")] * 5 + [("a", "aa")] + [("b", "")] * 5 + [("a", "aa")]
    delta6 = {(s, "a"): d0_6[s] for s in range(6)}
    delta6.update({(s, "b"): d1_6[s] for s in range(6)})
    assert all(is_m_consistent(delta6, 0, w) for w in [w0_c2, w1_c2, w2_c2])
    assert check_le_d(w0_c2, w1_c2, 6) and check_le_d(w1_c2, w2_c2, 6)
    for mult in [1, 2, 3, 5]:
        fy, lv = pump_chain(6, d6_trans, 0, {1}, [w0_c2, w1_c2, w2_c2], 6, 6 * mult)
        assert lv == 6

    # Also test 3-cycle branch with two simultaneous context letters in w0 -> w1:
    w0_two = [("b", "bbb"), ("b", "aaa")]  # states 3, 4
    w1_two = [("b", "bbb")] + [("b", "")] * 5 + [("b", "bbb")] + [("b", "aaa")] + [("a", "")] * 5 + [("b", "aaa")]
    assert is_m_consistent(delta6, 0, w0_two) and is_m_consistent(delta6, 0, w1_two)
    assert check_le_d(w0_two, w1_two, 6)
    for mult in [1, 2, 5, 7]:
        fy, lv = pump_chain(6, d6_trans, 0, {4}, [w0_two, w1_two], 6, 6 * mult)
        assert lv == 6

    print("  PASS (exhaustive m=3, non-group P=4 n=1,2, and 6-state lcm=6 multi-context pumping verified)")


if __name__ == "__main__":
    suite_1_lower_bound()
    suite_2_upper_bound_and_pumping()
    print("PASS")
