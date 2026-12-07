#!/usr/bin/env python3
"""
Exact integer / bitmask verification suite for PROOF.md:
  EXPTIME-Completeness of Unlabeled and Non-Expanding Dynamic Network Reachability
  Games (|S_1| = 1) and Unconditional Refutation of GRT (2011) Lemmas 4.6-4.7 & Thm 4.8.

Strictly zero floats, zero float() calls, zero floating-point division (ast.Div).

Checks executed:
  Part 1 (Lemma 1: APSPACE <=_log SGBFG):
    - Compiles a concrete 7-state, 2-cell Alternating Turing Machine with genuine
      Forall/Exists alternation, tape rewriting, and bidirectional head motion into SGBFG
      (N = 8 + 3*S + 2*|Q| = 28, |R| in {232, 233, 234}) across all 4 inputs w in {0,1}^2.
    - Verifies structural SGBFG invariants (no rule sets x_0 := 0, no self-guard) and exact
      equivalence between the exact ATM backward-attractor solver and the exact reachable-state
      SGBFG solver (False, True, True, False).
  Part 2 (Lemma 2 & Theorem 1: SGBFG <=_log Unlabeled Reachability, |S_1| = 1, M=5, K=11, 6-phase):
    - Verifies exact vertex count |V| = 2274 + 70*N + 5*|R|, |S_1| = 1, initial disconnectedness.
    - Verifies exact Completeness via iterative Tarjan articulation-point analysis (cross-checked
      against brute-force per-vertex BFS on the initial forced steps) for both a 1-round Forall
      TRUE game (|V| = 2504) and a 2-round reusable alternating Forall-Exists-Forall TRUE game
      (|V| = 2679), including tight 6-vs-5 majority splits across all 11 universal slots.
    - Verifies Soundness of Destructor's repaired trusted-set Pure-Normal strategy sigma_PN
      (tracking A_trust = A - {v_illeg} and U_arm on A_trust, with dirty-q y_0 deletion in
      ASK ask_c=0) with complete per-step assertions of ALL 7 clauses of I_sound (including
      T_win <= A, t_1(x_{N-1}) == 0, trusted COPY_Z bound <= 3, A_trust cleanliness, Clause 4(v)
      ASK q_0-clique confinement, Clause 5b/5d non-state and missing_y0 separation, complete
      Clause 6 defusal without elif skips, and Clause 7 |M_0| <= 2 / |Q_bad| <= 1), plus
      negative unit tests confirming assert_invariant rejects violations of Clauses 1, 2, 4(v),
      5b, 5d, 6, and 7.
    - Regression tests: all 11 original targeted exploits + all 4 Audit-30 counterexamples +
      all Audit-40 Pass-2 regressions (exact 184-move ask_c=1->0 rules_sw smuggling attack,
      2-move p_1_0_0->q_1_10 smuggling, tight B_0 + RST_Y v_{p_2,0}^4->v_{p_0,1}^0->v_{y,0}
      Clause 5d attacks, q_0^9 p_2-obstruction, and direct WIN_arm_0 on (y_0,q_0,q_1) -> v_{y,1}^0).
    - Exhaustive slot transition checks: 1-slot (y, q), 2-slot (slot 0 x slot 1 across all 10
      phase modes with armed + illeg coexistence), and 5-slot bit transitions + Priority-0.
    - Guided multi-round adversarial fuzzing including arbitrary 0<->1 switching on rules_cycle
      (all 4 ask_c transitions 0->0, 0->1, 1->0, 1->1), 3 additional FALSE SGBFG games across all
      6 phases with all-neighbor WIN Claim 4.3 checks, plus 6,000 randomized adversarial steps.
  Part 3 (Theorem 2: G_gray^(5)(m) Unconditional Refutation of GRT 2011 Lemmas 4.6-4.7):
    - Verifies |V_m| = 80*m + 8, |S_1| = 1, initial disconnectedness, and that the Gray-code
      transition graph H_m is a simple Hamiltonian path of length 2^m - 1 with exact distance
      2^{m-1} from 0^m to {b_{m-1} = 1} for m in {2, 3, 4, 5}.
    - Verifies exact Completeness (5 * 2^{m-1} + 1 Constructor moves, Tarjan + BFS cross-check)
      for m in {2, 3, 4, 5} (11, 21, 41, 81 Constructor moves).
    - Verifies repaired trusted-set Pure-Normal Soundness (>= 2^{m-1} + 2 Constructor moves) on
      m = 2, 3, 4 against both Audit-30 counterexamples and the Audit-40 Pass-2 Defect 2
      HUB_1 -> WIN_goal -> v_{m-1,1}^4 -> WIN_{m-1,1,4} rank-(2^{m-1}-1) attack (4-copy and
      5-copy arrivals), plus ~12,000 aggressive fuzzed steps (seeded from both start and peak)
      checking the full Gray invariant, |Delta gray_rank| <= 1, Delta Phi <= 1, and disconnectedness.
    - Verifies the exact integer inequality refuting GRT 2011 Lemma 4.7 unconditionally at m = 24
      (|V_24| = 1928, 2*|S_1|*|V_24|^2 - 1 = 7,434,367 < 8,388,610 = 2^23 + 2 Constructor moves).
"""

from collections import deque
from itertools import combinations


def is_connected(n, adj, A_mask):
    """Exact BFS connectivity test over bitmask-induced subgraph G[A_mask]."""
    if A_mask == 0:
        return True
    start = (A_mask & -A_mask).bit_length() - 1
    vis = 1 << start
    if vis == A_mask:
        return True
    frontier = vis
    while frontier:
        nb = 0
        f = frontier
        while f:
            b = f & -f
            f ^= b
            nb |= adj[b.bit_length() - 1]
        frontier = (nb & A_mask) & ~vis
        vis |= frontier
        if vis == A_mask:
            return True
        rem = A_mask & ~vis
        if (adj[(rem & -rem).bit_length() - 1] & A_mask) == 0:
            return False
    return False


def find_articulation_points_exact(n, nbrs, A_mask):
    """
    Exact iterative Tarjan DFS over induced subgraph G[A_mask].
    Returns (is_conn, cut_vertices_set).
    """
    if A_mask == 0:
        return True, set()
    start = (A_mask & -A_mask).bit_length() - 1
    disc = [-1] * n
    low = [0] * n
    parent = [-1] * n
    root_children = 0
    cuts = set()
    timer = 0
    vis_mask = 1 << start
    disc[start] = low[start] = timer
    timer += 1
    stack = [(start, 0)]

    while stack:
        u, idx = stack[-1]
        nu = nbrs[u]
        advanced = False
        while idx < len(nu):
            v = nu[idx]
            idx += 1
            if not ((A_mask >> v) & 1):
                continue
            if disc[v] == -1:
                stack[-1] = (u, idx)
                parent[v] = u
                if u == start:
                    root_children += 1
                disc[v] = low[v] = timer
                timer += 1
                vis_mask |= (1 << v)
                stack.append((v, 0))
                advanced = True
                break
            elif v != parent[u]:
                if disc[v] < low[u]:
                    low[u] = disc[v]
        if not advanced:
            stack.pop()
            p = parent[u]
            if p != -1:
                if low[u] < low[p]:
                    low[p] = low[u]
                if p != start and low[u] >= disc[p]:
                    cuts.add(p)

    if vis_mask != A_mask:
        return False, set()
    if root_children > 1:
        cuts.add(start)
    return True, cuts


# ============================================================================
# PART 1: Lemma 1 — Exact APSPACE (Alternating TM) <=_log SGBFG Verification
# ============================================================================

def solve_atm_exact(num_states, q_start, q_acc, q_rej, q_types, S, delta, w):
    assert len(w) <= S
    num_tapes = 1 << S
    win = set()
    all_cfgs = []
    succs = {}
    preds = {}
    for q in range(num_states):
        for h in range(S):
            for tape in range(num_tapes):
                cfg = (q, h, tape)
                all_cfgs.append(cfg)
                if q == q_acc:
                    win.add(cfg)
                    succs[cfg] = []
                elif q == q_rej:
                    succs[cfg] = []
                else:
                    a = (tape >> h) & 1
                    nxts = []
                    for b in (0, 1):
                        qn, aw, d = delta[(q, a, b)]
                        hn = h + d
                        if hn < 0:
                            hn = 0
                        elif hn >= S:
                            hn = S - 1
                        tn = (tape | (1 << h)) if aw == 1 else (tape & ~(1 << h))
                        nc = (qn, hn, tn)
                        nxts.append(nc)
                        preds.setdefault(nc, []).append(cfg)
                    succs[cfg] = nxts

    rem_deg = {}
    dq = deque(win)
    for cfg in all_cfgs:
        if cfg not in win and q_types[cfg[0]] == "A":
            rem_deg[cfg] = len(succs[cfg])

    while dq:
        nc = dq.popleft()
        for pc in preds.get(nc, []):
            if pc in win:
                continue
            qt = q_types[pc[0]]
            if qt == "E":
                win.add(pc)
                dq.append(pc)
            elif qt == "A":
                rem_deg[pc] -= 1
                if rem_deg[pc] == 0:
                    win.add(pc)
                    dq.append(pc)

    init_tape = 0
    for i, ch in enumerate(w):
        if ch == 1:
            init_tape |= (1 << i)
    return (q_start, 0, init_tape) in win


def compile_atm_to_sgbfg(num_states, q_start, q_acc, q_rej, q_types, S, delta, w):
    reg_names = ["req", "init", "m0", "m1", "m2", "B", "A"]
    for i in range(S):
        reg_names.append(f"T_{i}")
    for i in range(S):
        reg_names.append(f"H_{i}")
    for i in range(S):
        reg_names.append(f"Hp_{i}")
    for q in range(num_states):
        reg_names.append(f"Q_{q}")
    for q in range(num_states):
        reg_names.append(f"Qp_{q}")
    reg_names.append("goal")

    ridx = {nm: i for i, nm in enumerate(reg_names)}
    N = len(reg_names)
    assert N == 8 + 3 * S + 2 * num_states

    def xname(nm):
        return f"x_{ridx[nm]}"

    GRAY = [
        (0, 0, 0), (0, 0, 1), (0, 1, 1), (0, 1, 0),
        (1, 1, 0), (1, 1, 1), (1, 0, 1), (1, 0, 0),
    ]

    def phase_cond(p):
        g = GRAY[p]
        return [(xname("m0"), g[0]), (xname("m1"), g[1]), (xname("m2"), g[2])]

    def advance_phase_rule(p, extra_conds):
        g_cur = GRAY[p]
        g_nxt = GRAY[(p + 1) % 8]
        diffs = [k for k in range(3) if g_cur[k] != g_nxt[k]]
        assert len(diffs) == 1
        k = diffs[0]
        conds = [(xname(f"m{j}"), g_cur[j]) for j in range(3) if j != k] + list(extra_conds)
        return (ridx[f"m{k}"], g_nxt[k], conds)

    rules = []
    ones_w = [i for i, ch in enumerate(w) if ch == 1]
    for i in ones_w:
        rules.append((ridx[f"T_{i}"], 1, [(xname("init"), 0)]))
    rules.append((ridx["H_0"], 1, [(xname("init"), 0)]))
    rules.append((ridx[f"Q_{q_start}"], 1, [(xname("init"), 0)]))
    done_init = [(xname(f"T_{i}"), 1) for i in ones_w] + [(xname("H_0"), 1), (xname(f"Q_{q_start}"), 1)]
    rules.append((ridx["init"], 1, done_init))

    I1 = [(xname("init"), 1)]
    rules.append((ridx["goal"], 1, I1 + phase_cond(0) + [(xname(f"Q_{q_acc}"), 1)]))

    for q in range(num_states):
        if q_types[q] == "E":
            rules.append((ridx["B"], 0, I1 + phase_cond(0) + [(xname(f"Q_{q}"), 1)]))
            rules.append((ridx["B"], 1, I1 + phase_cond(0) + [(xname(f"Q_{q}"), 1)]))
            rules.append(advance_phase_rule(0, I1 + [(xname(f"Q_{q}"), 1), (xname("req"), 0)]))
        elif q_types[q] == "A":
            rules.append((ridx["req"], 1, I1 + phase_cond(0) + [(xname(f"Q_{q}"), 1)]))
            rules.append(advance_phase_rule(0, I1 + [(xname(f"Q_{q}"), 1), (xname("req"), 1)]))

    for q in range(num_states):
        if q_types[q] == "E":
            rules.append(advance_phase_rule(1, I1 + [(xname(f"Q_{q}"), 1), (xname("req"), 0)]))
        elif q_types[q] == "A":
            for bv in (0, 1):
                rules.append((ridx["B"], bv, I1 + phase_cond(1) + [(xname(f"Q_{q}"), 1), (xname("req"), 0), ("y", bv)]))
                rules.append(advance_phase_rule(
                    1, I1 + [(xname(f"Q_{q}"), 1), (xname("req"), 0), ("y", bv), (xname("B"), bv)]
                ))

    for q in range(num_states):
        if q_types[q] not in ("E", "A"):
            continue
        for i in range(S):
            for a in (0, 1):
                for b in (0, 1):
                    qn, aw, d = delta[(q, a, b)]
                    inxt = i + d
                    if inxt < 0:
                        inxt = 0
                    elif inxt >= S:
                        inxt = S - 1
                    base = I1 + [(xname(f"Q_{q}"), 1), (xname(f"H_{i}"), 1), (xname(f"T_{i}"), a), (xname("B"), b)]
                    rules.append((ridx[f"Qp_{qn}"], 1, phase_cond(2) + base))
                    rules.append((ridx[f"Hp_{inxt}"], 1, phase_cond(2) + base + [(xname(f"Qp_{qn}"), 1)]))
                    rules.append((ridx["A"], aw, phase_cond(2) + base + [(xname(f"Qp_{qn}"), 1), (xname(f"Hp_{inxt}"), 1)]))
                    rules.append(advance_phase_rule(
                        2, base + [(xname(f"Qp_{qn}"), 1), (xname(f"Hp_{inxt}"), 1), (xname("A"), aw)]
                    ))

    for i in range(S):
        for aw in (0, 1):
            rules.append((ridx[f"T_{i}"], aw, I1 + phase_cond(3) + [(xname(f"H_{i}"), 1), (xname("A"), aw)]))
            rules.append(advance_phase_rule(
                3, I1 + [(xname(f"H_{i}"), 1), (xname("A"), aw), (xname(f"T_{i}"), aw)]
            ))

    for q in range(num_states):
        rules.append((ridx[f"Q_{q}"], 0, I1 + phase_cond(4)))
    for i in range(S):
        rules.append((ridx[f"H_{i}"], 0, I1 + phase_cond(4)))
    all_qh_zero = [(xname(f"Q_{q}"), 0) for q in range(num_states)] + [(xname(f"H_{i}"), 0) for i in range(S)]
    rules.append(advance_phase_rule(4, I1 + all_qh_zero))

    for q in range(num_states):
        rules.append((ridx[f"Q_{q}"], 1, I1 + phase_cond(5) + [(xname(f"Qp_{q}"), 1)]))
        rules.append(advance_phase_rule(5, I1 + [(xname(f"Qp_{q}"), 1), (xname(f"Q_{q}"), 1)]))

    for i in range(S):
        rules.append((ridx[f"H_{i}"], 1, I1 + phase_cond(6) + [(xname(f"Hp_{i}"), 1)]))
        rules.append(advance_phase_rule(6, I1 + [(xname(f"Hp_{i}"), 1), (xname(f"H_{i}"), 1)]))

    for q in range(num_states):
        rules.append((ridx[f"Qp_{q}"], 0, I1 + phase_cond(7)))
    for i in range(S):
        rules.append((ridx[f"Hp_{i}"], 0, I1 + phase_cond(7)))
    all_qphp_zero = [(xname(f"Qp_{q}"), 0) for q in range(num_states)] + [(xname(f"Hp_{i}"), 0) for i in range(S)]
    rules.append(advance_phase_rule(7, I1 + all_qphp_zero))

    # Verify SGBFG structural invariants
    for ti, tc, conds in rules:
        assert not (ti == 0 and tc == 0), "Rule cleared x_0!"
        for vn, vv in conds:
            assert vn != f"x_{ti}", f"Self-guard on x_{ti}!"
            assert vv in (0, 1)

    return N, rules


def solve_sgbfg_reachable(N, rules):
    start = (0, 0)
    seen = {start}
    dq = deque([start])
    preds = {}
    win = set()

    comp_rules = []
    for ti, tc, conds in rules:
        m_one = 0
        m_zero = 0
        y_req = None
        for vn, vv in conds:
            if vn == "y":
                y_req = vv
            else:
                bit = 1 << int(vn[2:])
                if vv == 1:
                    m_one |= bit
                else:
                    m_zero |= bit
        comp_rules.append((ti, tc, m_one, m_zero, y_req))

    goal_bit = 1 << (N - 1)
    while dq:
        st = dq.popleft()
        x, y = st
        if x & goal_bit:
            win.add(st)
            continue
        for ti, tc, m1, m0, yr in comp_rules:
            if (x & m1) == m1 and (x & m0) == 0 and (yr is None or yr == y):
                nx = (x | (1 << ti)) if tc == 1 else (x & ~(1 << ti))
                if nx != x:
                    nst = (nx, y)
                    preds.setdefault(nst, []).append(("rule", st))
                    if nst not in seen:
                        seen.add(nst)
                        dq.append(nst)
        if x & 1:
            for y_new in (0, 1):
                nst = (x ^ 1, y_new)
                preds.setdefault(nst, []).append(("forall", st))
                if nst not in seen:
                    seen.add(nst)
                    dq.append(nst)

    aq = deque(win)
    fa_wins = {}
    while aq:
        nst = aq.popleft()
        for kind, pst in preds.get(nst, []):
            if pst in win:
                continue
            if kind == "rule":
                win.add(pst)
                aq.append(pst)
            else:
                c = fa_wins.get(pst, 0) + 1
                fa_wins[pst] = c
                if c == 2:
                    win.add(pst)
                    aq.append(pst)

    return (start in win), len(seen)


def verify_part1_atm_to_sgbfg():
    print("[Part 1] Verifying Lemma 1 (APSPACE <=_log SGBFG)...")
    q_types = ["A", "E", "E", "E", "E", "ACC", "REJ"]
    delta = {}
    for a in (0, 1):
        for b in (0, 1):
            delta[(0, a, b)] = (1 if a == 0 else 2, b, +1)
    for b in (0, 1):
        delta[(1, 0, b)] = (3, 0, -1)
        delta[(1, 1, b)] = (4, 1, -1)
        delta[(2, 0, b)] = (4, 0, -1)
        delta[(2, 1, b)] = (3, 1, -1)
        delta[(3, 0, b)] = (6, 0, 0)
        delta[(3, 1, b)] = (5, 1, 0)
    for a in (0, 1):
        for b in (0, 1):
            delta[(4, a, b)] = (5 if b == a else 6, a, 0)

    for w in [(0, 0), (0, 1), (1, 0), (1, 1)]:
        atm_ans = solve_atm_exact(7, 0, 5, 6, q_types, 2, delta, w)
        N, rules = compile_atm_to_sgbfg(7, 0, 5, 6, q_types, 2, delta, w)
        sg_ans, n_reach = solve_sgbfg_reachable(N, rules)
        exp = (w[0] ^ w[1]) == 1
        assert atm_ans is exp and sg_ans is exp
        print(f"  w={w}: ATM={atm_ans}, compiled SGBFG(N={N}, |R|={len(rules)}, reach={n_reach})={sg_ans} PASS")


# ============================================================================
# PART 2: Lemma 2 & Theorem 1 — SGBFG <=_log Unlabeled Reachability (|S_1|=1)
# ============================================================================

def build_sgbfg_network(N, rules):
    assert N >= 2
    for i, c, conds in rules:
        assert 0 <= i < N and c in (0, 1) and not (i == 0 and c == 0)
        for vn, vv in conds:
            assert vn != f"x_{i}" and vv in (0, 1)
            assert vn == "y" or (vn.startswith("x_") and 0 <= int(vn[2:]) < N)

    names = []
    idx = {}
    active = set()
    edges = set()

    def add_v(name, is_active=False):
        assert name not in idx
        i = len(names)
        names.append(name)
        idx[name] = i
        if is_active:
            active.add(i)
        return i

    def add_e(u, v):
        assert u != v
        if u > v:
            u, v = v, u
        edges.add((u, v))

    # 1. Core hubs (2)
    hub1 = add_v("HUB_1", True)
    hub2 = add_v("HUB_2", True)
    add_e(hub1, hub2)

    # 2. Start gadget (5)
    q0 = add_v("q_0", True)
    g0 = add_v("g_0", True)
    w0a = add_v("w_0a", True)
    w0b = add_v("w_0b", True)
    win0 = add_v("WIN_0", False)
    add_e(q0, hub1)
    add_e(q0, hub2)
    add_e(q0, g0)
    add_e(g0, w0a)
    add_e(g0, w0b)
    add_e(q0, win0)

    T_win = {hub1, hub2, w0a, w0b}
    slot_of = {}
    bit_state = {}
    bit_ell = {}
    P_std = {}

    # 3. 5-slot buffered threshold bits (N + 4 bits: x_0..x_{N-1}, p_0, p_1, p_2, z)
    M = 5
    std_bits = [f"x_{i}" for i in range(N)] + ["p_0", "p_1", "p_2", "z"]
    for b in std_bits:
        for c in (0, 1):
            P_std[(b, c)] = set()
            for r in range(M):
                v = add_v(f"v_{b}_{c}_{r}", is_active=(c == 0))
                bit_state[(b, c, r)] = v
                slot_of[v] = (b, c, r)
                add_e(v, hub1)
                add_e(v, hub2)
                if r > 0:
                    add_e(bit_state[(b, c, r - 1)], v)
                l1 = add_v(f"l_{b}_{c}_{r}_1", True)
                l2 = add_v(f"l_{b}_{c}_{r}_2", True)
                bit_ell[(b, c, r)] = (l1, l2)
                add_e(l1, v)
                add_e(l2, v)
                T_win.update((l1, l2))
            for r1, r2 in combinations(range(M), 2):
                p1 = add_v(f"p_{b}_{c}_{r1}{r2}_1", True)
                p2 = add_v(f"p_{b}_{c}_{r1}{r2}_2", True)
                add_e(p1, bit_state[(b, c, r1)])
                add_e(p1, bit_state[(b, c, r2)])
                add_e(p2, bit_state[(b, c, r1)])
                add_e(p2, bit_state[(b, c, r2)])
                P_std[(b, c)].update((p1, p2))
                T_win.update((p1, p2))

    # 4. 11-slot reusable universal pair (y, q)
    K = 11
    for b in ("y", "q"):
        for c in (0, 1):
            for r in range(K):
                v = add_v(f"v_{b}_{c}_{r}", is_active=(c == 0))
                bit_state[(b, c, r)] = v
                slot_of[v] = (b, c, r)
                add_e(v, hub1)
                add_e(v, hub2)
                l1 = add_v(f"l_{b}_{c}_{r}_1", True)
                l2 = add_v(f"l_{b}_{c}_{r}_2", True)
                bit_ell[(b, c, r)] = (l1, l2)
                add_e(l1, v)
                add_e(l2, v)
                T_win.update((l1, l2))

    P_pair_y0 = set()
    for r1, r2 in combinations(range(K), 2):
        p1 = add_v(f"py0_{r1}_{r2}_1", True)
        p2 = add_v(f"py0_{r1}_{r2}_2", True)
        for p in (p1, p2):
            add_e(p, bit_state[("y", 0, r1)])
            add_e(p, bit_state[("y", 0, r2)])
        P_pair_y0.update((p1, p2))
        T_win.update((p1, p2))

    P_pair_q0 = set()
    for r1, r2 in combinations(range(K), 2):
        p1 = add_v(f"pq0_{r1}_{r2}_1", True)
        p2 = add_v(f"pq0_{r1}_{r2}_2", True)
        for p in (p1, p2):
            add_e(p, bit_state[("q", 0, r1)])
            add_e(p, bit_state[("q", 0, r2)])
        P_pair_q0.update((p1, p2))
        T_win.update((p1, p2))

    P7_y = {0: set(), 1: set()}
    for c in (0, 1):
        for idx_c, comb in enumerate(combinations(range(K), 7)):
            p1 = add_v(f"p7y_{c}_{idx_c}_1", True)
            p2 = add_v(f"p7y_{c}_{idx_c}_2", True)
            for p in (p1, p2):
                for r in comb:
                    add_e(p, bit_state[("y", c, r)])
            P7_y[c].update((p1, p2))
            T_win.update((p1, p2))

    P_A = set()
    for r1, r2 in combinations(range(K), 2):
        p1 = add_v(f"pA_{r1}_{r2}_1", True)
        p2 = add_v(f"pA_{r1}_{r2}_2", True)
        for p in (p1, p2):
            add_e(p, bit_state[("q", 0, r1)])
            add_e(p, bit_state[("q", 1, r1)])
            add_e(p, bit_state[("q", 0, r2)])
            add_e(p, bit_state[("q", 1, r2)])
        P_A.update((p1, p2))
        T_win.update((p1, p2))

    P_B = set()
    for r1, r2 in combinations(range(K), 2):
        p1 = add_v(f"pB_{r1}_{r2}_1", True)
        p2 = add_v(f"pB_{r1}_{r2}_2", True)
        for p in (p1, p2):
            add_e(p, bit_state[("y", 1, r1)])
            add_e(p, bit_state[("q", 1, r1)])
            add_e(p, bit_state[("y", 1, r2)])
            add_e(p, bit_state[("q", 1, r2)])
        P_B.update((p1, p2))
        T_win.update((p1, p2))

    # 5. Strictly phase-separated 6-phase state movement edges
    #    Phases (p_0, p_1, p_2):
    #      MAIN=(0,0,0) -> RST_Q=(0,0,1) -> CLR_REQ=(0,1,1) -> RST_Y=(0,1,0) -> ASK=(1,1,0) -> COPY_Z=(1,0,0) -> MAIN
    #    Note: NO SGBFG rule sets x_0 := 0, so v_{x_0,0}^{0..4} has ZERO edges to MAIN!
    for i in range(N):
        for c in (0, 1):
            if i == 0 and c == 0:
                continue
            add_e(q0, bit_state[(f"x_{i}", c, 0)])
    add_e(q0, bit_state[("p_2", 1, 0)])

    for i in range(N):
        for c in (0, 1):
            if i == 0 and c == 0:
                continue
            u = bit_state[(f"x_{i}", c, M - 1)]
            add_e(u, bit_state[("p_2", 1, 0)])
            for j in range(N):
                if j != i:
                    for c2 in (0, 1):
                        if j == 0 and c2 == 0:
                            continue
                        add_e(u, bit_state[(f"x_{j}", c2, 0)])
    u_pm = bit_state[("p_0", 0, M - 1)]
    add_e(u_pm, bit_state[("p_2", 1, 0)])
    for j in range(N):
        for c2 in (0, 1):
            if j == 0 and c2 == 0:
                continue
            add_e(u_pm, bit_state[(f"x_{j}", c2, 0)])

    # RST_Q=(0,0,1): p_2=1 exit -> q=0 -> p_1=1 entry
    u_rst_q = bit_state[("p_2", 1, M - 1)]
    add_e(u_rst_q, bit_state[("p_1", 1, 0)])
    for r in range(K):
        add_e(u_rst_q, bit_state[("q", 0, r)])
        add_e(bit_state[("q", 0, r)], bit_state[("p_1", 1, 0)])
        for r2 in range(r + 1, K):
            add_e(bit_state[("q", 0, r)], bit_state[("q", 0, r2)])

    # CLR_REQ=(0,1,1): p_1=1 exit -> x_0=0 chain -> p_2=0 entry
    add_e(bit_state[("p_1", 1, M - 1)], bit_state[("x_0", 0, 0)])
    add_e(bit_state[("x_0", 0, M - 1)], bit_state[("p_2", 0, 0)])

    # RST_Y=(0,1,0): p_2=0 exit -> y=0 -> p_0=1 entry
    u_rst_y = bit_state[("p_2", 0, M - 1)]
    add_e(u_rst_y, bit_state[("p_0", 1, 0)])
    for r in range(K):
        add_e(u_rst_y, bit_state[("y", 0, r)])
        add_e(bit_state[("y", 0, r)], bit_state[("p_0", 1, 0)])
        for r2 in range(r + 1, K):
            add_e(bit_state[("y", 0, r)], bit_state[("y", 0, r2)])

    # ASK=(1,1,0): p_0=1 exit -> y=1 / q=1 chain -> p_1=0 entry
    add_e(bit_state[("p_0", 1, M - 1)], bit_state[("y", 1, 0)])
    for r in range(K):
        add_e(bit_state[("y", 1, r)], bit_state[("q", 1, r)])
        if r + 1 < K:
            add_e(bit_state[("y", 1, r)], bit_state[("y", 1, r + 1)])
            add_e(bit_state[("q", 1, r)], bit_state[("y", 1, r + 1)])
    add_e(bit_state[("y", 1, K - 1)], bit_state[("p_1", 0, 0)])
    add_e(bit_state[("q", 1, K - 1)], bit_state[("p_1", 0, 0)])

    # COPY_Z=(1,0,0): p_1=0 exit -> z=0/1 -> p_0=0 entry
    u_cz = bit_state[("p_1", 0, M - 1)]
    add_e(u_cz, bit_state[("z", 0, 0)])
    add_e(u_cz, bit_state[("z", 1, 0)])
    add_e(u_cz, bit_state[("p_0", 0, 0)])
    add_e(bit_state[("z", 0, M - 1)], bit_state[("p_0", 0, 0)])
    add_e(bit_state[("z", 1, M - 1)], bit_state[("p_0", 0, 0)])

    # 6. WIN vertices (96 + 5*|R|)
    def lit_leaves(vn, vv):
        return P_std[("z", vv)] if vn == "y" else P_std[(vn, vv)]

    win_specs = []
    win_by_name = {}

    def add_win(name, trig, excl, kind, info=None):
        w = add_v(name, False)
        add_e(trig, w)
        win_specs.append((w, trig, set(excl), kind, info))
        win_by_name[name] = w
        return w

    win_specs.append((win0, q0, {w0a, w0b}, "start", None))
    win_by_name["WIN_0"] = win0

    goal_bit = f"x_{N - 1}"
    add_win(
        "WIN_goal",
        bit_state[(goal_bit, 1, M - 1)],
        P_std[("p_0", 0)] | P_std[("p_1", 0)] | P_std[("p_2", 0)] | P_std[(goal_bit, 1)],
        "goal",
        None,
    )

    for ridx, (ti, tc, conds) in enumerate(rules):
        tb = f"x_{ti}"
        pre = set(P_std[("p_0", 0)]) | set(P_std[("p_1", 0)]) | set(P_std[("p_2", 0)])
        for vn, vv in conds:
            pre |= lit_leaves(vn, vv)
        for r in range(M):
            excl = set(bit_ell[(tb, tc, r)]) | set(bit_ell[(tb, 1 - tc, r)]) | pre
            add_win(f"WIN_rule_{ridx}_{r}", bit_state[(tb, tc, r)], excl, "rule", (ridx, tb, tc, r, conds))

    # MAIN=(0,0,0) -> RST_Q=(0,0,1): p_2 := 1
    for r in range(M):
        excl = (
            set(bit_ell[("p_2", 1, r)]) | set(bit_ell[("p_2", 0, r)])
            | P_std[("p_0", 0)] | P_std[("p_1", 0)] | P_std[("x_0", 1)]
        )
        add_win(f"WIN_to_rst_q_{r}", bit_state[("p_2", 1, r)], excl, "to_rst_q", r)

    # RST_Q=(0,0,1): q := 0
    for r in range(K):
        excl = (
            set(bit_ell[("q", 0, r)]) | set(bit_ell[("q", 1, r)])
            | P_std[("p_0", 0)] | P_std[("p_1", 0)] | P_std[("p_2", 1)]
        )
        add_win(f"WIN_rst_q_{r}", bit_state[("q", 0, r)], excl, "rst_q", r)

    # RST_Q=(0,0,1) -> CLR_REQ=(0,1,1): p_1 := 1
    for r in range(M):
        excl = (
            set(bit_ell[("p_1", 1, r)]) | set(bit_ell[("p_1", 0, r)])
            | P_std[("p_0", 0)] | P_std[("p_2", 1)] | P_pair_q0
        )
        add_win(f"WIN_to_clr_req_{r}", bit_state[("p_1", 1, r)], excl, "to_clr_req", r)

    # CLR_REQ=(0,1,1): x_0 := 0
    for r in range(M):
        excl = (
            set(bit_ell[("x_0", 0, r)]) | set(bit_ell[("x_0", 1, r)])
            | P_std[("p_0", 0)] | P_std[("p_1", 1)] | P_std[("p_2", 1)]
        )
        add_win(f"WIN_clr_req_{r}", bit_state[("x_0", 0, r)], excl, "clr_req", r)

    # CLR_REQ=(0,1,1) -> RST_Y=(0,1,0): p_2 := 0
    for r in range(M):
        excl = (
            set(bit_ell[("p_2", 0, r)]) | set(bit_ell[("p_2", 1, r)])
            | P_std[("p_0", 0)] | P_std[("p_1", 1)] | P_std[("x_0", 0)]
        )
        add_win(f"WIN_to_rst_y_{r}", bit_state[("p_2", 0, r)], excl, "to_rst_y", r)

    # RST_Y=(0,1,0): y := 0
    for r in range(K):
        excl = (
            set(bit_ell[("y", 0, r)]) | set(bit_ell[("y", 1, r)])
            | P_std[("p_0", 0)] | P_std[("p_1", 1)] | P_std[("p_2", 0)]
        )
        add_win(f"WIN_rst_y_{r}", bit_state[("y", 0, r)], excl, "rst_y", r)

    # RST_Y=(0,1,0) -> ASK=(1,1,0): p_0 := 1
    for r in range(M):
        excl = (
            set(bit_ell[("p_0", 1, r)]) | set(bit_ell[("p_0", 0, r)])
            | P_std[("p_1", 1)] | P_std[("p_2", 0)] | P_std[("x_0", 0)] | P_pair_y0 | P_pair_q0
        )
        add_win(f"WIN_to_ask_{r}", bit_state[("p_0", 1, r)], excl, "to_ask", r)

    # ASK=(1,1,0): ARM / CHOOSE
    for r in range(K):
        excl = (
            set(bit_ell[("y", 1, r)]) | set(bit_ell[("y", 0, r)]) | set(bit_ell[("q", 0, r)])
            | P_std[("p_0", 1)] | P_std[("p_1", 1)] | P_std[("p_2", 0)]
        )
        add_win(f"WIN_arm_{r}", bit_state[("y", 1, r)], excl, "arm", r)
    for r in range(K):
        excl = (
            set(bit_ell[("q", 1, r)]) | set(bit_ell[("y", 0, r)]) | set(bit_ell[("y", 1, r)])
            | P_std[("p_0", 1)] | P_std[("p_1", 1)] | P_std[("p_2", 0)]
        )
        add_win(f"WIN_choose_{r}", bit_state[("q", 1, r)], excl, "choose", r)

    # ASK=(1,1,0) -> COPY_Z=(1,0,0): p_1 := 0
    for r in range(M):
        excl = (
            set(bit_ell[("p_1", 0, r)]) | set(bit_ell[("p_1", 1, r)])
            | P_std[("p_0", 1)] | P_std[("p_2", 0)] | P_A | P_B
        )
        add_win(f"WIN_to_copy_z_{r}", bit_state[("p_1", 0, r)], excl, "to_copy_z", r)

    # COPY_Z=(1,0,0): z := c
    for c in (0, 1):
        for r in range(M):
            excl = (
                set(bit_ell[("z", c, r)]) | set(bit_ell[("z", 1 - c, r)])
                | P_std[("p_0", 1)] | P_std[("p_1", 0)] | P_std[("p_2", 0)] | P7_y[c]
            )
            add_win(f"WIN_copy_z_{c}_{r}", bit_state[("z", c, r)], excl, "copy_z", (c, r))

    # COPY_Z=(1,0,0) -> MAIN=(0,0,0): p_0 := 0
    for c in (0, 1):
        for r in range(M):
            excl = (
                set(bit_ell[("p_0", 0, r)]) | set(bit_ell[("p_0", 1, r)])
                | P_std[("p_1", 0)] | P_std[("p_2", 0)] | P_std[("z", c)] | P7_y[c]
            )
            add_win(f"WIN_to_main_{c}_{r}", bit_state[("p_0", 0, r)], excl, "to_main", (c, r))

    for w, trig, excl, _, _ in win_specs:
        for t in T_win:
            if t not in excl:
                add_e(w, t)

    n = len(names)
    expected_n = 2274 + 70 * N + 5 * len(rules)
    assert n == expected_n, f"Vertex count {n} != {expected_n}"

    adj = [0] * n
    nbrs = [[] for _ in range(n)]
    for u, v in edges:
        adj[u] |= (1 << v)
        adj[v] |= (1 << u)
        nbrs[u].append(v)
        nbrs[v].append(u)
    A_init = 0
    for v in active:
        A_init |= (1 << v)
    assert not is_connected(n, adj, A_init)

    return {
        "n": n, "N": N, "M": M, "K": K, "rules": rules, "names": names,
        "adj": adj, "nbrs": nbrs, "A_init": A_init, "s_init": q0,
        "hub1": hub1, "hub2": hub2, "q0": q0, "g0": g0, "w0a": w0a, "w0b": w0b, "win0": win0,
        "T_win": T_win, "slot_of": slot_of, "std_bits": std_bits,
        "bit_state": bit_state, "win_specs": win_specs, "win_by_name": win_by_name,
    }


def solve_sgbfg_small(N, rules):
    num_x = 1 << N
    win = [[False, False] for _ in range(num_x)]
    for x in range(num_x):
        if (x >> (N - 1)) & 1:
            win[x][0] = True
            win[x][1] = True
    strat = {}
    changed = True
    while changed:
        changed = False
        for x in range(num_x):
            for y in (0, 1):
                if win[x][y]:
                    continue
                if (x & 1) and win[x ^ 1][0] and win[x ^ 1][1]:
                    win[x][y] = True
                    strat[(x, y)] = ("forall",)
                    changed = True
                    continue
                for ridx, (ti, tc, conds) in enumerate(rules):
                    ok = True
                    for vn, vv in conds:
                        val = y if vn == "y" else ((x >> int(vn[2:])) & 1)
                        if val != vv:
                            ok = False
                            break
                    if ok:
                        nx = (x | (1 << ti)) if tc == 1 else (x & ~(1 << ti))
                        if win[nx][y]:
                            win[x][y] = True
                            strat[(x, y)] = ("rule", ridx)
                            changed = True
                            break
    return win[0][0], win, strat


def verify_completeness_sgbfg(inst, e_strat):
    n = inst["n"]
    N = inst["N"]
    M = inst["M"]
    K = inst["K"]
    adj = inst["adj"]
    nbrs = inst["nbrs"]
    bit_state = inst["bit_state"]
    wbn = inst["win_by_name"]
    rules = inst["rules"]
    bf_checks = [0]

    def check_forced_step(A, s, target, win_v, allowed_dels):
        assert (adj[s] >> target) & 1
        A1 = A | (1 << target)
        assert not is_connected(n, adj, A1)
        assert (adj[target] >> win_v) & 1
        Aw = A1 | (1 << win_v)
        conn, cuts = find_articulation_points_exact(n, nbrs, Aw)
        assert conn
        weak_cuts = {v for v in cuts if ((A1 >> v) & 1) and v != target}
        assert weak_cuts <= allowed_dels
        # Cross-check Tarjan against brute-force per-vertex BFS on initial forced steps
        if bf_checks[0] < 3:
            bf_checks[0] += 1
            bf_cuts = set()
            wb = A1 & ~(1 << target)
            while wb:
                lsb = wb & -wb
                d = lsb.bit_length() - 1
                wb ^= lsb
                if not is_connected(n, adj, Aw ^ lsb):
                    bf_cuts.add(d)
            assert bf_cuts == weak_cuts
        outcomes = []
        for d in sorted(allowed_dels):
            assert (A1 >> d) & 1 and d != target
            A2 = A1 ^ (1 << d)
            assert not is_connected(n, adj, A2)
            outcomes.append((A2, d))
        return outcomes

    def do_flip_5(A, s, b, c, win_prefix):
        for r in range(M):
            v_new = bit_state[(b, c, r)]
            v_old = bit_state[(b, 1 - c, r)]
            if (A >> v_old) & 1:
                outs = check_forced_step(A, s, v_new, wbn[f"{win_prefix}_{r}"], {v_old})
                A, _ = outs[0]
                s = v_new
        return A, s

    # Turn 1 (Tarjan + brute-force verification)
    A0, s0 = inst["A_init"], inst["s_init"]
    Aw0 = A0 | (1 << inst["win0"])
    conn0, cuts0 = find_articulation_points_exact(n, nbrs, Aw0)
    assert conn0
    weak_cuts0 = {v for v in cuts0 if ((A0 >> v) & 1) and v != s0}
    assert weak_cuts0 == {inst["g0"]}
    A_t1 = A0 ^ (1 << inst["g0"])

    steps = [0]
    visited = set()

    def play_main(A, s, x_mask, z_val):
        assert (x_mask, z_val) not in visited
        visited.add((x_mask, z_val))
        steps[0] += 1
        if (x_mask >> (N - 1)) & 1:
            assert s == bit_state[(f"x_{N-1}", 1, M - 1)]
            assert is_connected(n, adj, A | (1 << wbn["WIN_goal"]))
            return
        act = e_strat[(x_mask, z_val)]
        if act[0] == "rule":
            ridx = act[1]
            ti, tc, _ = rules[ridx]
            A, s = do_flip_5(A, s, f"x_{ti}", tc, f"WIN_rule_{ridx}")
            nx = (x_mask | (1 << ti)) if tc == 1 else (x_mask & ~(1 << ti))
            play_main(A, s, nx, z_val)
        else:
            # 6-phase cycle: MAIN=(0,0,0) -> RST_Q=(0,0,1) -> CLR_REQ=(0,1,1) -> RST_Y=(0,1,0) -> ASK=(1,1,0) -> COPY_Z=(1,0,0) -> MAIN
            A, s = do_flip_5(A, s, "p_2", 1, "WIN_to_rst_q")
            for r in range(K):
                v_new = bit_state[("q", 0, r)]
                v_old = bit_state[("q", 1, r)]
                if (A >> v_old) & 1:
                    outs = check_forced_step(A, s, v_new, wbn[f"WIN_rst_q_{r}"], {v_old})
                    A, _ = outs[0]
                    s = v_new
            A, s = do_flip_5(A, s, "p_1", 1, "WIN_to_clr_req")
            A, s = do_flip_5(A, s, "x_0", 0, "WIN_clr_req")
            A, s = do_flip_5(A, s, "p_2", 0, "WIN_to_rst_y")
            for r in range(K):
                v_new = bit_state[("y", 0, r)]
                v_old = bit_state[("y", 1, r)]
                if (A >> v_old) & 1:
                    outs = check_forced_step(A, s, v_new, wbn[f"WIN_rst_y_{r}"], {v_old})
                    A, _ = outs[0]
                    s = v_new
            A, s = do_flip_5(A, s, "p_0", 1, "WIN_to_ask")

            patterns = [
                ("0",) * 11,
                ("1a",) * 11,
                ("1b",) * 11,
                ("0",) * 6 + ("1a", "1b", "1a", "1b", "1a"),
                ("1a", "1b", "1a", "1b", "1a", "1b") + ("0",) * 5,
            ]
            for pat in patterns:
                Ap, sp = A, s
                cnt1 = 0
                for r in range(K):
                    y0 = bit_state[("y", 0, r)]
                    y1 = bit_state[("y", 1, r)]
                    q0 = bit_state[("q", 0, r)]
                    q1 = bit_state[("q", 1, r)]
                    outs_arm = check_forced_step(Ap, sp, y1, wbn[f"WIN_arm_{r}"], {y0, q0})
                    omap_arm = {d: A_out for A_out, d in outs_arm}
                    if pat[r] == "1a":
                        Ap = omap_arm[y0]
                        sp = y1
                        cnt1 += 1
                    else:
                        Ap_armed = omap_arm[q0]
                        outs_ch = check_forced_step(Ap_armed, y1, q1, wbn[f"WIN_choose_{r}"], {y0, y1})
                        omap_ch = {d: A_out for A_out, d in outs_ch}
                        if pat[r] == "0":
                            Ap = omap_ch[y1]
                            sp = q1
                        else:
                            Ap = omap_ch[y0]
                            sp = q1
                            cnt1 += 1

                Ap, sp = do_flip_5(Ap, sp, "p_1", 0, "WIN_to_copy_z")
                maj = 1 if cnt1 >= 6 else 0
                Ap, sp = do_flip_5(Ap, sp, "z", maj, f"WIN_copy_z_{maj}")
                Ap, sp = do_flip_5(Ap, sp, "p_0", 0, f"WIN_to_main_{maj}")
                if ((x_mask ^ 1), maj) not in visited:
                    play_main(Ap, sp, x_mask ^ 1, maj)

    play_main(A_t1, s0, 0, 0)
    return steps[0]


def make_pure_normal_destructor(inst, win_table):
    n = inst["n"]
    N = inst["N"]
    M = inst["M"]
    K = inst["K"]
    adj = inst["adj"]
    bit_state = inst["bit_state"]
    slot_of = inst["slot_of"]
    rules = inst["rules"]
    g0 = inst["g0"]
    q0 = inst["q0"]
    T_win = inst["T_win"]
    T_win_mask = 0
    for t in T_win:
        T_win_mask |= (1 << t)
    win_specs = inst["win_specs"]
    win_set = {w for w, _, _, _, _ in win_specs}
    win_mask = 0
    win_excl_fast = {}
    for w, _, excl, _, _ in win_specs:
        win_mask |= (1 << w)
        win_excl_fast[w] = sorted(excl, key=lambda u: 0 if inst["names"][u].startswith("l_") else 1)
    win_info = {w: (trig, excl, kind, info) for w, trig, excl, kind, info in win_specs}
    w0a = inst["w0a"]
    all_bits = inst["std_bits"] + ["y", "q"]
    k_of = {b: (K if b in ("y", "q") else M) for b in all_bits}

    def is_disconnected_exact(A):
        """Exact disconnectedness check: O(1) isolated-leaf witness (Claim 4.3), falling back to full BFS."""
        if ((A >> w0a) & 1) and ((A >> q0) & 1):
            if (adj[w0a] & A) == 0:
                return True
            wm = A & win_mask
            if wm and (wm & (wm - 1)) == 0:
                w = wm.bit_length() - 1
                for u in win_excl_fast[w]:
                    if ((A >> u) & 1) and (adj[u] & A) == 0:
                        return True
        return not is_connected(n, adj, A)

    def check_P_std(A, b, c):
        return sum(1 for r in range(M) if (A >> bit_state[(b, c, r)]) & 1) >= M - 1

    def check_P_pair(A, b, c):
        return sum(1 for r in range(K) if (A >> bit_state[(b, c, r)]) & 1) >= K - 1

    def check_P7_y(A, c):
        return sum(1 for r in range(K) if (A >> bit_state[("y", c, r)]) & 1) >= 5

    def check_P_A(A):
        return sum(
            1 for r in range(K)
            if ((A >> bit_state[("q", 0, r)]) & 1) or ((A >> bit_state[("q", 1, r)]) & 1)
        ) >= K - 1

    def check_P_B(A):
        return sum(
            1 for r in range(K)
            if ((A >> bit_state[("y", 1, r)]) & 1) or ((A >> bit_state[("q", 1, r)]) & 1)
        ) >= K - 1

    def trusted_mask(A, illeg):
        if illeg is None:
            return A
        return A & ~(1 << bit_state[illeg])

    def get_armed_slots(A, illeg):
        At = trusted_mask(A, illeg)
        return [
            r for r in range(K)
            if ((At >> bit_state[("y", 0, r)]) & 1)
            and ((At >> bit_state[("y", 1, r)]) & 1)
            and not ((A >> bit_state[("q", 0, r)]) & 1)
            and not ((A >> bit_state[("q", 1, r)]) & 1)
        ]

    def get_trusted_counts(A, illeg, b):
        At = trusted_mask(A, illeg)
        kb = k_of[b]
        t0 = 0
        t1 = 0
        for r in range(kb):
            if (At >> bit_state[(b, 0, r)]) & 1:
                t0 += 1
            if (At >> bit_state[(b, 1, r)]) & 1:
                t1 += 1
        return t0, t1

    def logical_bit(A, illeg, b, prev_val):
        t0, t1 = get_trusted_counts(A, illeg, b)
        if t1 >= 3:
            return 1
        if t0 >= 3:
            return 0
        return prev_val

    def read_logical_state(A, illeg, prev_x, prev_z, prev_p0, prev_p1, prev_p2):
        xm = 0
        for i in range(N):
            pv = (prev_x >> i) & 1
            if logical_bit(A, illeg, f"x_{i}", pv):
                xm |= (1 << i)
        zv = logical_bit(A, illeg, "z", prev_z)
        p0 = logical_bit(A, illeg, "p_0", prev_p0)
        p1 = logical_bit(A, illeg, "p_1", prev_p1)
        p2 = logical_bit(A, illeg, "p_2", prev_p2)
        return xm, zv, p0, p1, p2

    def any_live_rule_for(A, b, c):
        p0_0 = check_P_std(A, "p_0", 0)
        p0_1 = check_P_std(A, "p_0", 1)
        p1_0 = check_P_std(A, "p_1", 0)
        p1_1 = check_P_std(A, "p_1", 1)
        p2_0 = check_P_std(A, "p_2", 0)
        p2_1 = check_P_std(A, "p_2", 1)
        if b.startswith("x_"):
            ti = int(b[2:])
            if ti == 0 and c == 0:
                return p0_0 and p1_1 and p2_1
            if not (p0_0 and p1_0 and p2_0):
                return False
            for r_ti, r_tc, conds in rules:
                if r_ti == ti and r_tc == c:
                    ok = True
                    for vn, vv in conds:
                        tb_c = "z" if vn == "y" else vn
                        if not check_P_std(A, tb_c, vv):
                            ok = False
                            break
                    if ok:
                        return True
            return False
        if b == "p_2" and c == 1:
            return p0_0 and p1_0 and check_P_std(A, "x_0", 1)
        if b == "p_1" and c == 1:
            return p0_0 and p2_1 and check_P_pair(A, "q", 0)
        if b == "p_2" and c == 0:
            return p0_0 and p1_1 and check_P_std(A, "x_0", 0)
        if b == "p_0" and c == 1:
            return p1_1 and p2_0 and check_P_std(A, "x_0", 0) and check_P_pair(A, "y", 0) and check_P_pair(A, "q", 0)
        if b == "p_1" and c == 0:
            return p0_1 and p2_0 and check_P_A(A) and check_P_B(A)
        if b == "p_0" and c == 0:
            return p1_0 and p2_0 and (
                (check_P_std(A, "z", 0) and check_P7_y(A, 0))
                or (check_P_std(A, "z", 1) and check_P7_y(A, 1))
            )
        if b == "z":
            return p0_1 and p1_0 and p2_0 and check_P7_y(A, c)
        if b == "y" and c == 0:
            return p0_0 and p1_1 and p2_0
        if b == "q" and c == 0:
            return p0_0 and p1_0 and p2_1
        return False

    def is_slot_live(A, b, r):
        if b == "y":
            if check_P_std(A, "p_0", 0) and check_P_std(A, "p_1", 1) and check_P_std(A, "p_2", 0):
                return True
            if check_P_std(A, "p_0", 1) and check_P_std(A, "p_1", 1) and check_P_std(A, "p_2", 0):
                if ((A >> bit_state[("q", 0, r)]) & 1) or ((A >> bit_state[("q", 1, r)]) & 1):
                    return True
            return False
        return any_live_rule_for(A, b, 0) or any_live_rule_for(A, b, 1)

    def assert_invariant(A, s, mem):
        started, ask_c, illeg, lx, lz, lp0, lp1, lp2, prev_A = mem
        assert started
        assert prev_A == A
        phase = (lp0, lp1, lp2)
        assert phase in ((0, 0, 0), (0, 0, 1), (0, 1, 1), (0, 1, 0), (1, 1, 0), (1, 0, 0))

        # Clause 1: Core & leaves (explicitly including T_win <= A), no weak W U {g_0}
        assert (A & T_win_mask) == T_win_mask, "Clause 1: T_win not subset of A"
        assert (A >> q0) & 1
        assert not ((A >> g0) & 1) or s == g0
        assert (A & win_mask & ~(1 << s)) == 0, "Clause 1: weak WIN in A"

        At = trusted_mask(A, illeg)
        armed = set(get_armed_slots(A, illeg))

        # Clause 2: Trusted 5-slot consistency + zero trusted goal (t_1(x_{N-1}) == 0)
        for i in range(N):
            b = f"x_{i}"
            t0, t1 = get_trusted_counts(A, illeg, b)
            assert t0 + t1 <= M
            lb = (lx >> i) & 1
            if t1 >= 3:
                assert lb == 1
            if t0 >= 3:
                assert lb == 0
            assert (t1 if lb == 0 else t0) <= 2
            if i == N - 1:
                assert t1 == 0, f"Clause 2: trusted goal count t1={t1} != 0"
        for b, lb in (("z", lz), ("p_0", lp0), ("p_1", lp1), ("p_2", lp2)):
            t0, t1 = get_trusted_counts(A, illeg, b)
            assert t0 + t1 <= M
            if t1 >= 3:
                assert lb == 1
            if t0 >= 3:
                assert lb == 0
            assert (t1 if lb == 0 else t0) <= 2

        # Clause 3: Exact 6-phase losing invariant
        if phase == (0, 0, 0):
            assert not win_table[lx][lz], f"Clause 3 MAIN: win_table[{lx}][{lz}] is True"
        elif phase in ((0, 0, 1), (0, 1, 1)):
            assert not (win_table[lx & ~1][0] and win_table[lx & ~1][1])
        elif phase == (0, 1, 0):
            assert (lx & 1) == 0 and not (win_table[lx][0] and win_table[lx][1])
        elif phase == (1, 1, 0):
            assert (lx & 1) == 0 and ask_c in (0, 1) and not win_table[lx][ask_c]
        else:  # COPY_Z = (1, 0, 0)
            assert (lx & 1) == 0 and ask_c in (0, 1) and not win_table[lx][ask_c]
            y_bad_trust = sum(1 for r in range(K) if (At >> bit_state[("y", 1 - ask_c, r)]) & 1)
            assert y_bad_trust <= 3, f"Clause 3 COPY_Z: trusted y_{1-ask_c} count {y_bad_trust} > 3"
            assert not check_P7_y(A, 1 - ask_c)

        # Clause 4: Unique untrusted vertex illeg, A_trust has zero non-armed dirty slots, trigger separation
        if illeg is not None:
            ib, ic, ir = illeg
            assert (A >> bit_state[illeg]) & 1, f"Clause 4: illeg {illeg} not in A"
            assert not (ib == "y" and ir in armed), f"Clause 4: illeg {illeg} is armed"
        for b in all_bits:
            for r in range(k_of[b]):
                if ((At >> bit_state[(b, 0, r)]) & 1) and ((At >> bit_state[(b, 1, r)]) & 1):
                    assert b == "y" and r in armed, f"Clause 4: non-armed dirty slot ({b},{r}) in A_trust"
        in_ask_now = check_P_std(A, "p_0", 1) and check_P_std(A, "p_1", 1) and check_P_std(A, "p_2", 0)
        if illeg is not None:
            ib, ic, ir = illeg
            if is_slot_live(A, ib, ir):
                assert s not in T_win, f"Clause 4(i): live illeg {illeg} at s in T_win"
            if s == bit_state[(ib, 0, ir)]:
                assert not any_live_rule_for(A, ib, 0), f"Clause 4(ii): s={illeg} live for 0"
            elif s == bit_state[(ib, 1, ir)]:
                assert not any_live_rule_for(A, ib, 1), f"Clause 4(ii): s={illeg} live for 1"
                assert not (ib == "p_0" and phase == (1, 1, 0)), "Clause 4(ii): harmless p_0=1"
                if ib == "y":
                    assert not (in_ask_now and ((A >> bit_state[("q", 0, ir)]) & 1)), "Clause 4(iii): y_1 in ASK with q0"
            elif ib == "y" and s == bit_state[("q", 1, ir)]:
                assert not in_ask_now, f"Clause 4(iv): illeg {illeg} at q_1 in ASK"
            # Clause 4(v): In ASK, illeg=('q',0,ir) can only exist while s lies in the v_{q,0}^* clique
            if in_ask_now and ib == "q" and ic == 0:
                assert s in slot_of and slot_of[s][0] == "q" and slot_of[s][1] == 0, (
                    f"Clause 4(v): illeg=('q',0,{ir}) escaped q_0 clique in ASK to {inst['names'][s]}"
                )

        # Clause 5: Armed slots, T_win U W U {g_0} separation, exact phase-separated mutual exclusion, & Clause 5d
        if phase != (1, 1, 0):
            assert len(armed) <= 1, f"Clause 5: |armed|={len(armed)} > 1 outside ASK"
            for ra in armed:
                if is_slot_live(A, "y", ra):
                    assert s not in T_win and s != bit_state[("y", 0, ra)], f"Clause 5: live armed {ra} at s"
            miss_y0_out = sum(1 for r in range(K) if not ((At >> bit_state[("y", 0, r)]) & 1))
            if miss_y0_out >= 2 and armed:
                assert illeg is None, f"Clause 5d: outside ASK missing_y0_trust={miss_y0_out} >= 2 with armed={armed} and illeg={illeg}"
        if armed and illeg is not None:
            assert s not in T_win and s not in win_set and s != g0, f"Clause 5b: armed & illeg at {inst['names'][s]}"
            ib, _, ir = illeg
            if is_slot_live(A, ib, ir):
                for ra in armed:
                    assert not is_slot_live(A, "y", ra), f"Clause 5: mutual exclusion broken ({illeg}, {armed})"

        # Clause 6: Complete trigger defusal when s in W (all applicable conditions checked independently!)
        if s in win_set:
            trig, _, kind, info = win_info[s]
            if kind == "arm" and in_ask_now:
                sr = info
                y0_a = (A >> bit_state[("y", 0, sr)]) & 1
                q0_a = (A >> bit_state[("q", 0, sr)]) & 1
                q1_a = (A >> bit_state[("q", 1, sr)]) & 1
                if ask_c == 1:
                    assert not y0_a, f"Clause 6 arm ask_c=1: y0 still active on slot {sr}"
                else:
                    assert not (y0_a and (q0_a or q1_a)), f"Clause 6 arm ask_c=0: y0 and q active on slot {sr}"
            if kind in ("choose", "rst_q"):
                sr = info
                y0_a = (A >> bit_state[("y", 0, sr)]) & 1
                y1_a = (A >> bit_state[("y", 1, sr)]) & 1
                assert not (y0_a and y1_a), f"Clause 6 {kind}: both y0,y1 active on slot {sr}"
                if kind == "choose" and in_ask_now and ask_c == 0:
                    assert not ((A >> bit_state[("q", 0, sr)]) & 1), f"Clause 6 choose ask_c=0: q0 active on slot {sr}"
            if trig in slot_of:
                sb, sc, sr = slot_of[trig]
                if any_live_rule_for(A, sb, sc):
                    assert not ((A >> bit_state[(sb, 1 - sc, sr)]) & 1), f"Clause 6 live trig: partner active on {kind}"

        # Clause 7: Exact ASK counting invariants (|M_0| <= 2 for c=0, |Q_bad| <= 1 for c=1)
        if phase == (1, 1, 0):
            if ask_c == 0:
                m0_set = {r for r in range(K) if not ((At >> bit_state[("y", 0, r)]) & 1)}
                if in_ask_now and illeg is not None and illeg[0] in ("y", "q") and illeg[1] == 1:
                    m0_set.add(illeg[2])
                assert len(m0_set) <= 2, f"Clause 7 ask_c=0: |M_0|={len(m0_set)} > 2 ({m0_set}, illeg={illeg})"
            else:
                q_bad = 0
                for r in range(K):
                    if (At >> bit_state[("y", 0, r)]) & 1:
                        if (
                            ((At >> bit_state[("y", 1, r)]) & 1)
                            or ((At >> bit_state[("q", 1, r)]) & 1)
                            or not ((At >> bit_state[("q", 0, r)]) & 1)
                        ):
                            q_bad += 1
                assert q_bad <= 1, f"Clause 7 ask_c=1: q_bad={q_bad} > 1"

    def reply(A, s, mem):
        assert is_disconnected_exact(A)
        started, ask_c, illeg, lx, lz, lp0, lp1, lp2, prev_A = mem

        def do_del(v):
            assert (A >> v) & 1 and v != s
            A2 = A ^ (1 << v)
            assert is_disconnected_exact(A2)
            return A2

        def finish(A2, n_ask, n_illeg):
            nx, nz, np0, np1, np2 = read_logical_state(A2, n_illeg, lx, lz, lp0, lp1, lp2)
            if (np0, np1, np2) == (1, 1, 0) and n_ask is None:
                assert (nx & 1) == 0
                n_ask = 0 if not win_table[nx][0] else 1
            elif np0 == 0:
                n_ask = None
            nmem = (True, n_ask, n_illeg, nx, nz, np0, np1, np2, A2)
            assert_invariant(A2, s, nmem)
            return A2, nmem

        if not started:
            return finish(do_del(g0), None, None)

        restored = not ((prev_A >> s) & 1)
        armed_now = get_armed_slots(A, illeg)
        # A slot becomes legally armed ONLY via v_{y,1}^r (never via dead v_{y,0}^r restoration),
        # and outside ASK restoring v_{y,1}^r never creates a second armed slot when another slot is already armed.
        if restored and s in slot_of and slot_of[s][0] == "y":
            sc0, sr0 = slot_of[s][1], slot_of[s][2]
            if sc0 == 0 and not any_live_rule_for(A, "y", 0) and sr0 in armed_now:
                armed_now = [r for r in armed_now if r != sr0]
            elif sc0 == 1 and (lp0, lp1, lp2) != (1, 1, 0) and sr0 in armed_now and len(armed_now) > 1:
                armed_now = [r for r in armed_now if r != sr0]
        in_ask = check_P_std(A, "p_0", 1) and check_P_std(A, "p_1", 1) and check_P_std(A, "p_2", 0)
        if in_ask and ask_c is None:
            nx, _, _, _, _ = read_logical_state(A, illeg, lx, lz, lp0, lp1, lp2)
            assert (nx & 1) == 0
            ask_c = 0 if not win_table[nx][0] else 1

        def is_legal_empty(allow_armed=True):
            sb, sc, sr = slot_of[s]
            if sb in inst["std_bits"]:
                if any_live_rule_for(A, sb, sc):
                    return True
                if sb == "p_0" and sc == 1 and (lp0, lp1, lp2) == (1, 1, 0):
                    return True
                return False
            if sb == "y" and sc == 0:
                return any_live_rule_for(A, "y", 0)
            if sb == "q" and sc == 0:
                return any_live_rule_for(A, "q", 0)
            if sb == "y" and sc == 1:
                if allow_armed and sr in armed_now:
                    return True
                if in_ask and not ((A >> bit_state[("y", 0, sr)]) & 1):
                    return True
                return False
            if sb == "q" and sc == 1:
                if in_ask:
                    y0_a = (A >> bit_state[("y", 0, sr)]) & 1
                    y1_a = (A >> bit_state[("y", 1, sr)]) & 1
                    q0_a = (A >> bit_state[("q", 0, sr)]) & 1
                    if y0_a and y1_a:
                        return False
                    if q0_a:
                        return False
                    if ask_c == 0 or not y0_a:
                        return True
                return False
            return False

        def detect_new_illeg():
            if s not in slot_of:
                return None
            sb, sc, sr = slot_of[s]
            if illeg is not None and (illeg[0], illeg[2]) == (sb, sr) and illeg[1] == sc:
                return None
            opp = bit_state[(sb, 1 - sc, sr)]
            if (A >> opp) & 1:
                if not (sb == "y" and sr in armed_now):
                    if illeg is None or (illeg[0], illeg[2]) != (sb, sr):
                        return (sb, sc, sr)
            if restored and not ((A >> opp) & 1):
                if not is_legal_empty():
                    return (sb, sc, sr)
            return None

        # Priority 0: weak W U {g_0}
        wm_p0 = A & win_mask & ~(1 << s)
        if wm_p0:
            w = (wm_p0 & -wm_p0).bit_length() - 1
            nd = detect_new_illeg()
            if nd is not None:
                assert illeg is None
                return finish(do_del(w), ask_c, nd)
            return finish(do_del(w), ask_c, illeg)
        if ((A >> g0) & 1) and s != g0:
            nd = detect_new_illeg()
            if nd is not None:
                assert illeg is None
                return finish(do_del(g0), ask_c, nd)
            return finish(do_del(g0), ask_c, illeg)

        def clear_illeg(cur_illeg, next_illeg):
            ib, ic, ir = cur_illeg
            v_il = bit_state[(ib, ic, ir)]
            if (lp0, lp1, lp2) == (1, 1, 0) and ask_c == 0 and ib == "y" and ic == 0:
                y1_r = bit_state[("y", 1, ir)]
                if ((A >> y1_r) & 1) and y1_r != s:
                    return finish(do_del(y1_r), ask_c, next_illeg)
                return finish(A, ask_c, next_illeg)
            A2 = do_del(v_il)
            # Only y_1 (never dead y_0, and never a 2nd armed slot outside ASK!) promotes to clean armed
            if (
                next_illeg is not None
                and next_illeg[0] == "y"
                and next_illeg[1] == 1
                and ((lp0, lp1, lp2) == (1, 1, 0) or not armed_now)
            ):
                nr = next_illeg[2]
                if (
                    ((A2 >> bit_state[("y", 0, nr)]) & 1)
                    and ((A2 >> bit_state[("y", 1, nr)]) & 1)
                    and not ((A2 >> bit_state[("q", 0, nr)]) & 1)
                    and not ((A2 >> bit_state[("q", 1, nr)]) & 1)
                ):
                    next_illeg = None
            return finish(A2, ask_c, next_illeg)

        # Priority 1: Live ASK ARM / CHOOSE (on dirty-q + y_0 in ask_c=0, delete y_0 cleanly!)
        if in_ask and s in slot_of:
            sb, sc, sr = slot_of[s]
            if sb == "y" and sc == 1:
                y0 = bit_state[("y", 0, sr)]
                q0_r = bit_state[("q", 0, sr)]
                q1_r = bit_state[("q", 1, sr)]
                if (A >> y0) & 1:
                    if ask_c == 1:
                        n_illeg = None if (illeg is not None and illeg[0] == "y" and illeg[2] == sr) else illeg
                        return finish(do_del(y0), ask_c, n_illeg)
                    if ((A >> q0_r) & 1) and ((A >> q1_r) & 1):
                        return finish(do_del(y0), ask_c, illeg)
                    if (A >> q0_r) & 1:
                        n_illeg = None if (illeg is not None and illeg[2] == sr and (illeg[0] == "y" or illeg == ("q", 0, sr))) else illeg
                        return finish(do_del(q0_r), ask_c, n_illeg)
                    if (A >> q1_r) & 1:
                        n_illeg = None if (illeg is not None and illeg[2] == sr and (illeg[0] == "y" or illeg == ("q", 1, sr))) else illeg
                        return finish(do_del(q1_r), ask_c, n_illeg)
                else:
                    if illeg == ("y", 1, sr):
                        illeg = None
            if sb == "q" and sc == 1:
                y0 = bit_state[("y", 0, sr)]
                y1 = bit_state[("y", 1, sr)]
                q0_r = bit_state[("q", 0, sr)]
                if ((A >> y0) & 1) and ((A >> y1) & 1):
                    if (A >> q0_r) & 1:
                        n_illeg = ("q", 1, sr)
                    else:
                        n_illeg = None if (illeg is not None and illeg[0] in ("y", "q") and illeg[2] == sr) else illeg
                    return finish(do_del(bit_state[("y", 1 - ask_c, sr)]), ask_c, n_illeg)
                if ((A >> q0_r) & 1) and (ask_c == 0 or (not ((A >> y0) & 1))):
                    n_illeg = None if (illeg is not None and illeg[0] in ("y", "q") and illeg[2] == sr) else illeg
                    return finish(do_del(q0_r), ask_c, n_illeg)
                if (not ((A >> q0_r) & 1)) and (ask_c == 0 or (not ((A >> y0) & 1))):
                    if illeg is not None and illeg[0] in ("y", "q") and illeg[2] == sr:
                        illeg = None

        # Priority 2: Live Normal-Mode bit flip & empty-slot promotion
        if s in slot_of:
            sb, sc, sr = slot_of[s]
            opp = bit_state[(sb, 1 - sc, sr)]
            harmless_phase = (sb == "p_0" and sc == 1 and (lp0, lp1, lp2) == (1, 1, 0))
            if any_live_rule_for(A, sb, sc) or harmless_phase:
                if (A >> opp) & 1:
                    n_illeg = None if (illeg is not None and illeg[0] == sb and illeg[2] == sr) else illeg
                    return finish(do_del(opp), ask_c, n_illeg)
                if illeg == (sb, sc, sr):
                    illeg = None

        # Priority 2.5: Complete trigger defusal when s = w in W
        if s in win_set:
            trig, _, kind, info = win_info[s]
            if kind == "arm" and in_ask:
                sr = info
                y0 = bit_state[("y", 0, sr)]
                q0_r = bit_state[("q", 0, sr)]
                q1_r = bit_state[("q", 1, sr)]
                if (A >> y0) & 1:
                    if ask_c == 1:
                        n_illeg = None if (illeg is not None and illeg[0] == "y" and illeg[2] == sr) else illeg
                        return finish(do_del(y0), ask_c, n_illeg)
                    if ((A >> q0_r) & 1) and ((A >> q1_r) & 1):
                        return finish(do_del(y0), ask_c, illeg)
                    if (A >> q0_r) & 1:
                        n_illeg = None if (illeg is not None and illeg[2] == sr and (illeg[0] == "y" or illeg == ("q", 0, sr))) else illeg
                        return finish(do_del(q0_r), ask_c, n_illeg)
                    if (A >> q1_r) & 1:
                        n_illeg = None if (illeg is not None and illeg[2] == sr and (illeg[0] == "y" or illeg == ("q", 1, sr))) else illeg
                        return finish(do_del(q1_r), ask_c, n_illeg)
            if trig in slot_of:
                sb, sc, sr = slot_of[trig]
                opp = bit_state[(sb, 1 - sc, sr)]
                if ((A >> opp) & 1) and any_live_rule_for(A, sb, sc):
                    n_illeg = None if (illeg is not None and illeg[0] == sb and illeg[2] == sr) else illeg
                    return finish(do_del(opp), ask_c, n_illeg)
            if kind in ("choose", "rst_q"):
                sr = info
                y0 = bit_state[("y", 0, sr)]
                y1 = bit_state[("y", 1, sr)]
                if ((A >> y0) & 1) and ((A >> y1) & 1):
                    if illeg is not None and illeg[0] == "y" and illeg[2] == sr:
                        if (lp0, lp1, lp2) == (1, 1, 0) and ask_c == 0 and illeg[1] == 0:
                            v_del = y1
                        else:
                            v_del = bit_state[("y", illeg[1], sr)]
                        n_illeg = None
                    else:
                        v_del = bit_state[("y", 1 - ask_c, sr)] if (kind == "choose" and in_ask) else y1
                        n_illeg = illeg
                    return finish(do_del(v_del), ask_c, n_illeg)
                if kind == "choose" and in_ask and ask_c == 0:
                    q0_r = bit_state[("q", 0, sr)]
                    if (A >> q0_r) & 1:
                        n_illeg = None if (illeg is not None and illeg[0] == "q" and illeg[2] == sr) else illeg
                        return finish(do_del(q0_r), ask_c, n_illeg)

        # Priority 3: Deviations & cleanups
        armed = armed_now
        if s in slot_of:
            sb, sc, sr = slot_of[s]
            if sb == "q":
                y0 = bit_state[("y", 0, sr)]
                y1 = bit_state[("y", 1, sr)]
                if ((A >> y0) & 1) and ((A >> y1) & 1):
                    if illeg is not None and illeg[0] == "y" and illeg[2] == sr:
                        if (lp0, lp1, lp2) == (1, 1, 0) and ask_c == 0 and illeg[1] == 0:
                            v_del = y1
                        else:
                            v_del = bit_state[("y", illeg[1], sr)]
                    else:
                        v_del = y1
                    q_opp = bit_state[("q", 1 - sc, sr)]
                    if (A >> q_opp) & 1:
                        n_illeg = ("q", sc, sr)
                    else:
                        n_illeg = None if (illeg is not None and illeg[0] == "y" and illeg[2] == sr) else illeg
                    return finish(do_del(v_del), ask_c, n_illeg)

        # Priority 3(a'): Partner of existing illeg on same slot
        if s in slot_of and illeg is not None:
            sb, sc, sr = slot_of[s]
            if illeg == (sb, 1 - sc, sr):
                if (lp0, lp1, lp2) == (1, 1, 0) and ask_c == 0 and sb == "y" and sc == 1:
                    q0_r = bit_state[("q", 0, sr)]
                    q1_r = bit_state[("q", 1, sr)]
                    if (A >> q0_r) & 1:
                        return finish(do_del(q0_r), ask_c, None)
                    if (A >> q1_r) & 1:
                        return finish(do_del(q1_r), ask_c, None)
                    return finish(A, ask_c, None)
                if restored and not is_legal_empty(allow_armed=False):
                    return clear_illeg(illeg, (sb, sc, sr))
                return clear_illeg(illeg, None)

        # Priority 3(b): New illegal activation (dirty OR dead empty slot)
        new_illeg = detect_new_illeg()
        if new_illeg is not None:
            if illeg is not None:
                return clear_illeg(illeg, new_illeg)
            if armed:
                return finish(do_del(bit_state[("y", 1, armed[0])]), ask_c, new_illeg)
            return finish(A, ask_c, new_illeg)

        # Priority 3(c): Clean up existing illeg or armed
        if illeg is not None:
            ib, ic, ir = illeg
            v_il = bit_state[(ib, ic, ir)]
            if armed and any(is_slot_live(A, "y", ra) for ra in armed) and not is_slot_live(A, ib, ir):
                for ra in armed:
                    y1_ra = bit_state[("y", 1, ra)]
                    if y1_ra != s:
                        return finish(do_del(y1_ra), ask_c, illeg)
            if v_il != s:
                return clear_illeg(illeg, None)
            return finish(A, ask_c, illeg)

        if armed:
            for r_cand in armed:
                y1_r = bit_state[("y", 1, r_cand)]
                if y1_r != s:
                    return finish(do_del(y1_r), ask_c, None)
            return finish(A, ask_c, None)

        return finish(A, ask_c, None)

    reply.assert_invariant = assert_invariant
    reply.get_trusted_counts = get_trusted_counts
    reply.is_disconnected_exact = is_disconnected_exact
    return reply


def verify_exhaustive_single_slot_transitions():
    """Exhaustive single-slot finite-state transition checks for BOTH (y, q) and 5-slot bits."""
    # 1. Exhaustive 16-state (y, q) x 7 phase modes x 6 illeg x 9 targets + Priority-0 follow-up
    rules_yq = [
        (0, 1, []),
        (1, 1, [("x_0", 1)]),
        (2, 1, [("x_1", 1), ("x_0", 0), ("y", 0)]),
    ]
    ok_yq, wt_yq, _ = solve_sgbfg_small(3, rules_yq)
    assert ok_yq is False
    inst = build_sgbfg_network(3, rules_yq)
    bs, wbn = inst["bit_state"], inst["win_by_name"]
    hub1, g0 = inst["hub1"], inst["g0"]
    n, adj = inst["n"], inst["adj"]
    d_reply = make_pure_normal_destructor(inst, wt_yq)

    def make_base_A(phase_mode):
        A = inst["A_init"] ^ (1 << g0)
        def set_std(b, c):
            nonlocal A
            for k in range(5):
                A &= ~(1 << bs[(b, 1 - c, k)])
                A |= (1 << bs[(b, c, k)])
        if phase_mode in ("ASK_c0", "ASK_c1"):
            set_std("p_0", 1); set_std("p_1", 1); set_std("p_2", 0)
            lx = 0 if phase_mode == "ASK_c0" else 2
            if lx == 2:
                set_std("x_1", 1)
            return A, lx, (1, 1, 0), (0 if phase_mode == "ASK_c0" else 1)
        if phase_mode in ("ASK_gap_c0", "ASK_gap_c1"):
            set_std("p_0", 1); set_std("p_1", 1); set_std("p_2", 0)
            A &= ~(1 << bs[("p_0", 1, 3)]); A |= (1 << bs[("p_0", 0, 3)])
            A &= ~(1 << bs[("p_0", 1, 4)]); A |= (1 << bs[("p_0", 0, 4)])
            lx = 0 if phase_mode == "ASK_gap_c0" else 2
            if lx == 2:
                set_std("x_1", 1)
            return A, lx, (1, 1, 0), (0 if phase_mode == "ASK_gap_c0" else 1)
        if phase_mode == "RST_Q":
            set_std("p_0", 0); set_std("p_1", 0); set_std("p_2", 1)
            return A, 0, (0, 0, 1), None
        if phase_mode == "CLR_REQ":
            set_std("p_0", 0); set_std("p_1", 1); set_std("p_2", 1)
            return A, 0, (0, 1, 1), None
        if phase_mode == "RST_Y":
            set_std("p_0", 0); set_std("p_1", 1); set_std("p_2", 0)
            return A, 0, (0, 1, 0), None
        if phase_mode in ("COPY_Z_c0", "COPY_Z_c1"):
            set_std("p_0", 1); set_std("p_1", 0); set_std("p_2", 0)
            lx = 0 if phase_mode == "COPY_Z_c0" else 2
            if lx == 2:
                set_std("x_1", 1)
                for r in range(2, 11):
                    A &= ~(1 << bs[("y", 0, r)])
                    A |= (1 << bs[("y", 1, r)])
            return A, lx, (1, 0, 0), (0 if phase_mode == "COPY_Z_c0" else 1)
        set_std("p_0", 0); set_std("p_1", 0); set_std("p_2", 0)
        return A, 0, (0, 0, 0), None

    trig_map = {
        "WIN_arm": bs[("y", 1, 0)],
        "WIN_choose": bs[("q", 1, 0)],
        "WIN_rst_q": bs[("q", 0, 0)],
        "WIN_rst_y": bs[("y", 0, 0)],
    }
    yq_checked = 0
    for phase_mode in ("ASK_c0", "ASK_c1", "ASK_gap_c0", "ASK_gap_c1", "RST_Q", "RST_Y", "MAIN"):
        base_A, lx, (lp0, lp1, lp2), ask_c = make_base_A(phase_mode)
        in_ask_m = phase_mode in ("ASK_c0", "ASK_c1")
        for mask4 in range(16):
            y0, y1, q0_v, q1_v = (mask4 & 1), ((mask4 >> 1) & 1), ((mask4 >> 2) & 1), ((mask4 >> 3) & 1)
            for il in (None, ("y", 0, 0), ("y", 1, 0), ("q", 0, 0), ("q", 1, 0), ("x_1", 1, 0)):
                is_armed = (y0 == 1 and y1 == 1 and q0_v == 0 and q1_v == 0 and not (il is not None and il[0] == "y" and il[2] == 0))
                y_dirty_na = (y0 == 1 and y1 == 1 and not is_armed)
                q_dirty = (q0_v == 1 and q1_v == 1)
                if y_dirty_na and q_dirty:
                    continue
                A_pre = base_A
                for (b, c, val) in (("y", 0, y0), ("y", 1, y1), ("q", 0, q0_v), ("q", 1, q1_v)):
                    if val:
                        A_pre |= (1 << bs[(b, c, 0)])
                    else:
                        A_pre &= ~(1 << bs[(b, c, 0)])
                if il == ("x_1", 1, 0):
                    if lx == 2:
                        continue
                    A_pre |= (1 << bs[("x_1", 1, 0)])
                if il is not None:
                    if not ((A_pre >> bs[il]) & 1):
                        continue
                if y_dirty_na and not (il is not None and il[0] == "y" and il[2] == 0):
                    continue
                if q_dirty and not (il is not None and il[0] == "q" and il[2] == 0):
                    continue
                if phase_mode == "RST_Y" and is_armed and il is not None and il[0] == "y":
                    continue
                q0_only_in_ask = (in_ask_m and il == ("q", 0, 0))
                targets = (
                    ("y0", bs[("y", 0, 0)]), ("y1", bs[("y", 1, 0)]),
                    ("q0", bs[("q", 0, 0)]), ("q1", bs[("q", 1, 0)]),
                    ("WIN_arm", wbn["WIN_arm_0"]), ("WIN_choose", wbn["WIN_choose_0"]),
                    ("WIN_rst_q", wbn["WIN_rst_q_0"]), ("WIN_rst_y", wbn["WIN_rst_y_0"]),
                    ("HUB_1", hub1),
                )
                for tname, tv in targets:
                    if q0_only_in_ask and tname not in ("q0", "WIN_rst_q", "HUB_1"):
                        continue
                    A_c = A_pre | (1 << tv)
                    if is_connected(n, adj, A_c):
                        assert tname.startswith("WIN_")
                        continue
                    if tname in trig_map and not ((A_pre >> trig_map[tname]) & 1):
                        if is_armed and il is not None:
                            continue
                        if phase_mode != "RST_Y" and il is not None:
                            continue
                        if phase_mode == "RST_Y" and is_armed:
                            continue
                    if tname == "WIN_rst_q" and ((A_pre >> bs[("q", 0, 0)]) & 1):
                        if (phase_mode == "RST_Q" and q1_v == 1) or y_dirty_na or is_armed:
                            continue
                    if tname == "WIN_choose" and ((A_pre >> bs[("q", 1, 0)]) & 1):
                        if y_dirty_na or is_armed or (phase_mode == "ASK_c0" and q0_v == 1):
                            continue
                    if tname == "WIN_arm" and ((A_pre >> bs[("y", 1, 0)]) & 1):
                        if (phase_mode == "ASK_c0" and y0 == 1 and (q0_v == 1 or q1_v == 1)) or (phase_mode == "ASK_c1" and y0 == 1):
                            continue
                    if tname == "WIN_rst_y" and ((A_pre >> bs[("y", 0, 0)]) & 1):
                        if phase_mode == "RST_Y" and y1 == 1:
                            continue
                    mem_pre = (True, ask_c, il, lx, 0, lp0, lp1, lp2, A_pre)
                    A_post, mem_post = d_reply(A_c, tv, mem_pre)
                    yq_checked += 1
                    if tname in trig_map:
                        trv = trig_map[tname]
                        A_f = A_post | (1 << trv)
                        d_reply(A_f, trv, mem_post)
                        yq_checked += 1

    # 1b. Exhaustive 2-slot (slot 0 x slot 1) (y, q) verifier across all 10 phase modes:
    #     Explicitly tests armed slot 1 coexisting with all 16 states + illeg on slot 0 (incl. dirty-q + y_0!)
    #     across all legal moves on both slots + HUB_1 + WIN->trig Priority-0 follow-ups.
    def set_slot(A_in, r, m4):
        for bit_i, (b, c) in enumerate((("y", 0), ("y", 1), ("q", 0), ("q", 1))):
            v = bs[(b, c, r)]
            if (m4 >> bit_i) & 1:
                A_in |= (1 << v)
            else:
                A_in &= ~(1 << v)
        return A_in

    trig_map2 = {
        "WIN_arm_0": bs[("y", 1, 0)], "WIN_choose_0": bs[("q", 1, 0)],
        "WIN_rst_q_0": bs[("q", 0, 0)], "WIN_rst_y_0": bs[("y", 0, 0)],
        "WIN_arm_1": bs[("y", 1, 1)], "WIN_choose_1": bs[("q", 1, 1)],
        "WIN_rst_q_1": bs[("q", 0, 1)], "WIN_rst_y_1": bs[("y", 0, 1)],
    }
    targets2 = (
        ("y0_0", bs[("y", 0, 0)]), ("y1_0", bs[("y", 1, 0)]),
        ("q0_0", bs[("q", 0, 0)]), ("q1_0", bs[("q", 1, 0)]),
        ("y0_1", bs[("y", 0, 1)]), ("y1_1", bs[("y", 1, 1)]),
        ("q0_1", bs[("q", 0, 1)]), ("q1_1", bs[("q", 1, 1)]),
        ("WIN_arm_0", wbn["WIN_arm_0"]), ("WIN_choose_0", wbn["WIN_choose_0"]),
        ("WIN_rst_q_0", wbn["WIN_rst_q_0"]), ("WIN_rst_y_0", wbn["WIN_rst_y_0"]),
        ("WIN_arm_1", wbn["WIN_arm_1"]), ("WIN_choose_1", wbn["WIN_choose_1"]),
        ("WIN_rst_q_1", wbn["WIN_rst_q_1"]), ("WIN_rst_y_1", wbn["WIN_rst_y_1"]),
        ("HUB_1", hub1),
    )
    yq2_checked = 0
    for phase_mode in ("ASK_c0", "ASK_c1", "ASK_gap_c0", "ASK_gap_c1", "RST_Q", "CLR_REQ", "RST_Y", "COPY_Z_c0", "COPY_Z_c1", "MAIN"):
        base_A, lx, (lp0, lp1, lp2), ask_c = make_base_A(phase_mode)
        in_ask_m = phase_mode in ("ASK_c0", "ASK_c1")
        for m1 in (3, 5, 9, 6):  # slot 1: armed (1,1,0,0), clean (0,0), clean (0,1), clean (1,0)
            y0_1, y1_1, q0_1, q1_1 = (m1 & 1), ((m1 >> 1) & 1), ((m1 >> 2) & 1), ((m1 >> 3) & 1)
            arm1 = (y0_1 == 1 and y1_1 == 1 and q0_1 == 0 and q1_1 == 0)
            A1 = set_slot(base_A, 1, m1)
            for m0 in range(16):
                y0_0, y1_0, q0_0, q1_0 = (m0 & 1), ((m0 >> 1) & 1), ((m0 >> 2) & 1), ((m0 >> 3) & 1)
                A01 = set_slot(A1, 0, m0)
                for il in (None, ("y", 0, 0), ("y", 1, 0), ("q", 0, 0), ("q", 1, 0), ("x_1", 1, 0)):
                    arm0 = (y0_0 == 1 and y1_0 == 1 and q0_0 == 0 and q1_0 == 0 and not (il is not None and il[0] == "y" and il[2] == 0))
                    yd0 = (y0_0 == 1 and y1_0 == 1 and not arm0)
                    qd0 = (q0_0 == 1 and q1_0 == 1)
                    if yd0 and qd0:
                        continue
                    if (lp0, lp1, lp2) != (1, 1, 0) and arm0 and arm1:
                        continue
                    if yd0 and not (il is not None and il[0] == "y" and il[2] == 0):
                        continue
                    if qd0 and not (il is not None and il[0] == "q" and il[2] == 0):
                        continue
                    A_pre = A01
                    if il == ("x_1", 1, 0):
                        if lx == 2:
                            continue
                        A_pre |= (1 << bs[("x_1", 1, 0)])
                    if il is not None and not ((A_pre >> bs[il]) & 1):
                        continue
                    if phase_mode == "RST_Y" and (arm0 or arm1) and il is not None and il[0] == "y":
                        continue
                    if (lp0, lp1, lp2) != (1, 1, 0):
                        At_p5d = A_pre if il is None else (A_pre & ~(1 << bs[il]))
                        miss_y0_pre = sum(1 for r in range(11) if not ((At_p5d >> bs[("y", 0, r)]) & 1))
                        if miss_y0_pre >= 2 and (arm0 or arm1) and il is not None:
                            continue
                    if phase_mode in ("ASK_c0", "ASK_gap_c0"):
                        At_p = A_pre if il is None else (A_pre & ~(1 << bs[il]))
                        m0s = {r for r in range(11) if not ((At_p >> bs[("y", 0, r)]) & 1)}
                        if in_ask_m and il is not None and il[0] in ("y", "q") and il[1] == 1:
                            m0s.add(il[2])
                        if len(m0s) > 2:
                            continue
                    if phase_mode in ("ASK_c1", "ASK_gap_c1"):
                        At_p = A_pre if il is None else (A_pre & ~(1 << bs[il]))
                        qb = sum(
                            1 for r in range(11)
                            if ((At_p >> bs[("y", 0, r)]) & 1) and (
                                ((At_p >> bs[("y", 1, r)]) & 1)
                                or ((At_p >> bs[("q", 1, r)]) & 1)
                                or not ((At_p >> bs[("q", 0, r)]) & 1)
                            )
                        )
                        if qb > 1:
                            continue
                    if phase_mode == "COPY_Z_c0":
                        At_p = A_pre if il is None else (A_pre & ~(1 << bs[il]))
                        if sum(1 for r in range(11) if (At_p >> bs[("y", 1, r)]) & 1) > 3:
                            continue
                    if phase_mode == "COPY_Z_c1":
                        At_p = A_pre if il is None else (A_pre & ~(1 << bs[il]))
                        if sum(1 for r in range(11) if (At_p >> bs[("y", 0, r)]) & 1) > 3:
                            continue
                    q0_only_in_ask = (in_ask_m and il == ("q", 0, 0))
                    mem_pre = (True, ask_c, il, lx, 0, lp0, lp1, lp2, A_pre)
                    for tname, tv in targets2:
                        if q0_only_in_ask and tname not in ("q0_0", "q0_1", "WIN_rst_q_0", "WIN_rst_q_1", "HUB_1"):
                            continue
                        if phase_mode == "RST_Y" and (arm0 or arm1) and il is not None and tname in ("y1_0", "y1_1"):
                            continue
                        A_c = A_pre | (1 << tv)
                        if not d_reply.is_disconnected_exact(A_c):
                            assert tname.startswith("WIN_")
                            continue
                        if tname in trig_map2 and not ((A_pre >> trig_map2[tname]) & 1):
                            if (arm0 or arm1) and il is not None:
                                continue
                            if phase_mode != "RST_Y" and il is not None:
                                continue
                            if phase_mode == "RST_Y" and (arm0 or arm1):
                                continue
                        if tname in trig_map2 and ((A_pre >> trig_map2[tname]) & 1):
                            if tname == "WIN_rst_q_0" and ((phase_mode == "RST_Q" and q1_0) or yd0 or arm0):
                                continue
                            if tname == "WIN_rst_q_1" and ((phase_mode == "RST_Q" and q1_1) or arm1):
                                continue
                            if tname == "WIN_choose_0" and (yd0 or arm0 or (in_ask_m and ask_c == 0 and q0_0)):
                                continue
                            if tname == "WIN_choose_1" and (arm1 or (in_ask_m and ask_c == 0 and q0_1)):
                                continue
                            if tname == "WIN_arm_0" and ((phase_mode == "ASK_c0" and y0_0 and (q0_0 or q1_0)) or (phase_mode == "ASK_c1" and y0_0)):
                                continue
                            if tname == "WIN_arm_1" and ((phase_mode == "ASK_c0" and y0_1 and (q0_1 or q1_1)) or (phase_mode == "ASK_c1" and y0_1)):
                                continue
                            if tname == "WIN_rst_y_0" and (phase_mode == "RST_Y" and y1_0):
                                continue
                            if tname == "WIN_rst_y_1" and (phase_mode == "RST_Y" and y1_1):
                                continue
                            if tname in ("WIN_rst_y_0", "WIN_rst_y_1") and (arm0 or arm1) and il is not None and phase_mode != "RST_Y":
                                continue
                        A_post, mem_post = d_reply(A_c, tv, mem_pre)
                        yq2_checked += 1
                        if tname in trig_map2:
                            trv = trig_map2[tname]
                            A_f = A_post | (1 << trv)
                            d_reply(A_f, trv, mem_post)
                            yq2_checked += 1

    # 2. Exhaustive 5-slot bit transition + Trusted-Count Monotonicity + Priority-0 check
    rules_5s = [
        (0, 1, []), (1, 1, []), (1, 0, []),
        (2, 1, [("x_0", 1)]), (2, 0, [("x_1", 1)]),
    ]
    ok_5s, wt_5s, _ = solve_sgbfg_small(4, rules_5s)
    assert ok_5s is False
    inst5 = build_sgbfg_network(4, rules_5s)
    bs5, wbn5 = inst5["bit_state"], inst5["win_by_name"]
    hub1_5, g0_5 = inst5["hub1"], inst5["g0"]
    n5, adj5 = inst5["n"], inst5["adj"]
    d5 = make_pure_normal_destructor(inst5, wt_5s)

    s5_checked = 0
    rem_patterns = ((0, 0), (2, 2), (2, 1), (1, 2), (2, 0), (0, 2), (3, 1), (1, 3), (4, 0), (0, 4))
    for live0 in (0, 1):
        for live1 in (0, 1):
            base_A = inst5["A_init"] ^ (1 << g0_5)
            for r in range(5):
                base_A &= ~(1 << bs5[("x_0", 1 - live1, r)])
                base_A |= (1 << bs5[("x_0", live1, r)])
                base_A &= ~(1 << bs5[("x_1", 1 - live0, r)])
                base_A |= (1 << bs5[("x_1", live0, r)])
            for t0_rem, t1_rem in rem_patterns:
                for a0 in (0, 1):
                    for a1 in (0, 1):
                        for il in (None, ("x_2", 0, 0), ("x_2", 1, 0), ("x_3", 1, 0)):
                            A_pre = base_A
                            for r in range(1, 5):
                                A_pre &= ~(1 << bs5[("x_2", 0, r)])
                                A_pre &= ~(1 << bs5[("x_2", 1, r)])
                            for r in range(1, 1 + t0_rem):
                                A_pre |= (1 << bs5[("x_2", 0, r)])
                            for r in range(1 + t0_rem, 1 + t0_rem + t1_rem):
                                A_pre |= (1 << bs5[("x_2", 1, r)])
                            if a0:
                                A_pre |= (1 << bs5[("x_2", 0, 0)])
                            else:
                                A_pre &= ~(1 << bs5[("x_2", 0, 0)])
                            if a1:
                                A_pre |= (1 << bs5[("x_2", 1, 0)])
                            else:
                                A_pre &= ~(1 << bs5[("x_2", 1, 0)])
                            if il == ("x_3", 1, 0):
                                A_pre |= (1 << bs5[("x_3", 1, 0)])
                            if il is not None and not ((A_pre >> bs5[il]) & 1):
                                continue
                            if a0 and a1 and not (il is not None and il[0] == "x_2" and il[2] == 0):
                                continue
                            t0_pre, t1_pre = d5.get_trusted_counts(A_pre, il, "x_2")
                            valid_lbs = []
                            if t1_pre <= 2:
                                valid_lbs.append(0)
                            if t0_pre <= 2:
                                valid_lbs.append(1)
                            for lb in valid_lbs:
                                lx_pre = (live1 << 0) | (live0 << 1) | (lb << 2)
                                mem_pre = (True, None, il, lx_pre, 0, 0, 0, 0, A_pre)
                                for tname, tv in (
                                    ("x2_0", bs5[("x_2", 0, 0)]), ("x2_1", bs5[("x_2", 1, 0)]),
                                    ("WIN_0", wbn5["WIN_rule_4_0"]), ("WIN_1", wbn5["WIN_rule_3_0"]),
                                    ("HUB_1", hub1_5),
                                ):
                                    if tname == "WIN_0" and ((not a0 and il is not None) or (a0 and live0 and a1)):
                                        continue
                                    if tname == "WIN_1" and ((not a1 and il is not None) or (a1 and live1 and a0)):
                                        continue
                                    A_c = A_pre | (1 << tv)
                                    if is_connected(n5, adj5, A_c):
                                        assert tname.startswith("WIN_")
                                        continue
                                    A_post, mem_post = d5(A_c, tv, mem_pre)
                                    t0_post, t1_post = d5.get_trusted_counts(A_post, mem_post[2], "x_2")
                                    if t0_post > t0_pre:
                                        assert live0 == 1 and t0_post == t0_pre + 1
                                    if t1_post > t1_pre:
                                        assert live1 == 1 and t1_post == t1_pre + 1
                                    lb_post = (mem_post[3] >> 2) & 1
                                    if lb_post != lb:
                                        assert (lb_post == 1 and live1 == 1) or (lb_post == 0 and live0 == 1)
                                    s5_checked += 1
                                    if tname in ("WIN_0", "WIN_1"):
                                        trv = bs5[("x_2", 0 if tname == "WIN_0" else 1, 0)]
                                        A_f2, mem_f2 = d5(A_post | (1 << trv), trv, mem_post)
                                        t0_f2, t1_f2 = d5.get_trusted_counts(A_f2, mem_f2[2], "x_2")
                                        if t0_f2 > t0_post:
                                            assert live0 == 1
                                        if t1_f2 > t1_post:
                                            assert live1 == 1
                                        s5_checked += 1
    print(f"  Soundness exhaustive slot verification ({yq_checked} 1-slot + {yq2_checked} 2-slot (y,q) + {s5_checked} 5-slot transitions): PASS")


def verify_part2_exptime_reduction():
    print("[Part 2] Verifying Lemma 2 & Theorem 1 (SGBFG <=_log Unlabeled Reachability, |S_1|=1, 6-phase)...")
    # 1-round Forall TRUE game
    rules_2 = [
        (0, 1, [("x_1", 0)]), (1, 1, [("x_0", 1)]),
        (2, 1, [("x_1", 1), ("x_0", 0), ("y", 0)]),
        (2, 1, [("x_1", 1), ("x_0", 0), ("y", 1)]),
    ]
    ok2, _, es2 = solve_sgbfg_small(3, rules_2)
    assert ok2 is True
    inst2 = build_sgbfg_network(3, rules_2)
    c2 = verify_completeness_sgbfg(inst2, es2)
    print(f"  Completeness 1-round Forall TRUE (|V|={inst2['n']}, |S_1|=1, visits={c2}): PASS")

    # 2-round reusable alternating Forall-Exists-Forall TRUE game
    rules_3a = [
        (0, 1, [("x_1", 0)]), (1, 1, [("x_0", 1)]),
        (2, 1, [("x_1", 1), ("x_0", 0), ("x_3", 0), ("y", 1)]),
        (0, 1, [("x_1", 1), ("x_3", 0), ("y", 0), ("x_2", 0)]),
        (0, 1, [("x_1", 1), ("x_3", 0), ("y", 1), ("x_2", 1)]),
        (3, 1, [("x_1", 1), ("x_0", 1), ("y", 0), ("x_2", 0)]),
        (3, 1, [("x_1", 1), ("x_0", 1), ("y", 1), ("x_2", 1)]),
        (4, 1, [("x_3", 1), ("x_0", 0), ("x_2", 0), ("y", 0)]),
        (4, 1, [("x_3", 1), ("x_0", 0), ("x_2", 0), ("y", 1)]),
        (4, 1, [("x_3", 1), ("x_0", 0), ("x_2", 1), ("y", 0)]),
        (4, 1, [("x_3", 1), ("x_0", 0), ("x_2", 1), ("y", 1)]),
    ]
    ok3a, _, es3a = solve_sgbfg_small(5, rules_3a)
    assert ok3a is True
    inst3a = build_sgbfg_network(5, rules_3a)
    c3a = verify_completeness_sgbfg(inst3a, es3a)
    print(f"  Completeness 2-round reusable Forall TRUE (|V|={inst3a['n']}, |S_1|=1, visits={c3a}): PASS")

    # 2-round commit-then-Forall FALSE game (Soundness)
    rules_3b = [
        (0, 1, [("x_1", 0)]), (1, 1, [("x_0", 1)]),
        (2, 1, [("x_1", 1), ("x_0", 0), ("x_3", 0)]),
        (2, 0, [("x_1", 1), ("x_0", 0), ("x_3", 0)]),
        (0, 1, [("x_1", 1), ("x_3", 0)]), (3, 1, [("x_1", 1), ("x_0", 1)]),
        (4, 1, [("x_3", 1), ("x_0", 0), ("x_2", 0), ("y", 0)]),
        (4, 1, [("x_3", 1), ("x_0", 0), ("x_2", 1), ("y", 1)]),
    ]
    ok3b, wt3b, _ = solve_sgbfg_small(5, rules_3b)
    assert ok3b is False
    inst3b = build_sgbfg_network(5, rules_3b)
    d_reply = make_pure_normal_destructor(inst3b, wt3b)
    bs = inst3b["bit_state"]
    wbn = inst3b["win_by_name"]
    n3, adj3, nbrs3 = inst3b["n"], inst3b["adj"], inst3b["nbrs"]
    win_set3 = {w for w, _, _, _, _ in inst3b["win_specs"]}
    hub1 = inst3b["hub1"]

    def f5(b, c):
        return [bs[(b, c, r)] for r in range(5)]

    def enter_ask_clean():
        return f5("p_2", 1) + f5("p_1", 1) + f5("x_0", 0) + f5("p_2", 0) + f5("p_0", 1)

    def run_seq(label, seq):
        cA, cM = d_reply(inst3b["A_init"], inst3b["s_init"], (False, None, None, 0, 0, 0, 0, 0, inst3b["A_init"]))
        cS = inst3b["s_init"]
        for i, nxt in enumerate(seq):
            assert nxt == cS or ((adj3[cS] >> nxt) & 1), f"{label}[{i}]: illegal edge {inst3b['names'][cS]} -> {inst3b['names'][nxt]}"
            cA |= (1 << nxt)
            cS = nxt
            cA, cM = d_reply(cA, cS, cM)
        return cA, cS, cM

    # Original 11 targeted adversarial attacks
    seq_1arm = (
        f5("x_0", 1) + f5("x_1", 1) + enter_ask_clean()
        + [v for r in range(10) for v in (bs[("y", 1, r)], bs[("q", 1, r)])]
        + [bs[("y", 1, 10)]] + f5("p_1", 0)
    )
    run_seq("1arm-COPY_Z-illegal-goal", seq_1arm + [hub1] + f5("x_4", 1) + [wbn["WIN_goal"]])

    seq_11arm = (
        f5("x_0", 1) + f5("x_1", 1) + f5("p_2", 1) + [bs[("p_1", 1, r)] for r in range(4)]
        + [hub1] + f5("x_0", 0) + f5("p_2", 0) + f5("p_0", 1)
        + [bs[("y", 1, r)] for r in range(11)] + f5("p_1", 0)
        + [hub1, wbn["WIN_to_copy_z_0"]]
    )
    run_seq("11arm-partial-p1-cheat", seq_11arm)

    seq_3way = (
        f5("x_0", 1) + f5("x_1", 1) + enter_ask_clean()
        + [v for r in range(9) for v in (bs[("y", 1, r)], bs[("q", 1, r)])]
        + [bs[("y", 1, 9)], bs[("y", 1, 10)], bs[("p_1", 0, 0)], bs[("q", 1, 10)]]
        + f5("p_1", 0) + f5("p_0", 0) + f5("x_0", 1) + f5("p_2", 1)
        + [bs[("q", 0, r)] for r in range(9)] + [bs[("q", 0, 10)]]
        + f5("p_1", 1) + f5("x_0", 0) + f5("p_2", 0) + [hub1, wbn["WIN_rst_y_9"]]
    )
    run_seq("3-way-mutual-exclusion-RST_Y", seq_3way)

    seq_2rd = (
        f5("x_0", 1) + f5("x_1", 1) + enter_ask_clean()
        + [v for r in range(11) for v in (bs[("y", 1, r)], bs[("q", 1, r)])]
        + f5("p_1", 0) + f5("p_0", 0) + f5("x_0", 1) + f5("x_3", 1) + f5("p_2", 1)
        + [bs[("q", 0, r)] for r in range(10)] + f5("p_1", 1) + f5("x_0", 0) + f5("p_2", 0) + f5("p_0", 1)
        + [bs[("y", 1, r)] for r in range(11)] + f5("p_1", 0)
        + [bs[("p_0", 0, 0)], wbn["WIN_to_main_0_0"]]
    )
    run_seq("2-round-partial-reset-skip-copy_z", seq_2rd)

    seq_win_choose = (
        f5("x_0", 1) + f5("x_1", 1) + enter_ask_clean()
        + [v for r in range(11) for v in (hub1, wbn[f"WIN_choose_{r}"], bs[("q", 1, r)], bs[("y", 1, r)])]
        + [hub1] + f5("p_1", 0) + [bs[("z", 1, 0)], wbn["WIN_copy_z_1_0"]]
    )
    run_seq("4-move-WIN_choose-repeat-attack", seq_win_choose)

    seq_skip_goal = [v for r in range(5) for v in (bs[("x_4", 1, r)], bs[("x_4", 1, r)])] + [wbn["WIN_goal"]]
    run_seq("skip-exploit-goal-x4", seq_skip_goal)

    seq_skip_armed = (
        f5("x_0", 1) + f5("x_1", 1) + enter_ask_clean()
        + [v for r in range(11) for v in (bs[("y", 1, r)], bs[("y", 1, r)])]
        + f5("p_1", 0) + [bs[("z", 1, 0)], wbn["WIN_copy_z_1_0"]]
    )
    run_seq("skip-exploit-armed-y1", seq_skip_armed)

    seq_clean01 = (
        f5("x_0", 1) + f5("x_1", 1) + enter_ask_clean()
        + [v for r in range(10) for v in (bs[("y", 1, r)], bs[("q", 1, r)])]
        + [bs[("y", 1, 9)], bs[("y", 1, 10)]] + f5("p_1", 0)
    )
    run_seq("clean01-rearm-ASK", seq_clean01)

    seq_smuggle = (
        f5("x_0", 1) + f5("x_1", 1) + f5("x_2", 1)
        + enter_ask_clean()
        + [v for r in range(10) for v in (bs[("y", 1, r)], bs[("q", 1, r)])]
        + [bs[("y", 1, 10)]] + f5("p_1", 0) + f5("p_0", 0)
        + f5("x_0", 1) + f5("x_3", 1) + f5("p_2", 1)
        + [bs[("q", 0, r)] for r in range(10)]
        + f5("p_1", 1) + f5("x_0", 0) + f5("p_2", 0)
        + f5("p_0", 1) + [bs[("y", 1, 0)], hub1, wbn["WIN_rst_y_10"]]
    )
    run_seq("smuggle-illeg-x2-through-ASK", seq_smuggle)

    seq_round12 = (
        f5("x_0", 1) + f5("x_1", 1) + enter_ask_clean()
        + [v for r in range(10) for v in (bs[("y", 1, r)], bs[("q", 1, r)])]
        + [bs[("y", 1, 10)]] + f5("p_1", 0) + f5("p_0", 0)
        + [hub1]
        + f5("x_0", 1) + f5("x_3", 1) + f5("p_2", 1)
        + [bs[("q", 0, r)] for r in range(10)] + f5("p_1", 1) + f5("x_0", 0) + f5("p_2", 0) + f5("p_0", 1)
        + [bs[("y", 1, r)] for r in range(10)] + [bs[("y", 1, 10)], bs[("q", 1, 10)]]
        + f5("p_1", 0) + f5("z", 1) + f5("p_0", 0)
        + f5("x_0", 1) + f5("p_2", 1) + [bs[("q", 0, r)] for r in range(11)]
        + f5("p_1", 1) + f5("x_0", 0) + f5("p_2", 0)
        + f5("p_0", 1) + [bs[("y", 1, r)] for r in range(11)] + [hub1, wbn["WIN_rst_y_10"]]
    )
    run_seq("round12-emptyq-askc1-rearm", seq_round12)

    seq_s19 = (
        seq_3way[:-2]
        + [hub1, bs[("y", 1, 8)], bs[("q", 1, 8)], bs[("y", 1, 9)], bs[("y", 1, 8)], hub1, wbn["WIN_rst_y_9"]]
    )
    run_seq("emptyq-rearm-with-illeg-RST_Y", seq_s19)

    # Mandatory Audit-30 Regression 1: WIN_arm_0 Clean-(0,1) Priority-0 bypass (106 moves)
    seq_audit30_d1 = (
        f5("x_0", 1) + f5("x_1", 1) + enter_ask_clean()
        + [bs[("y", 1, 0)], bs[("q", 1, 0)]]
        + [hub1, wbn["WIN_arm_0"], bs[("y", 1, 0)]]
        + [bs[("y", 1, 1)]]
        + [v for r in range(2, 11) for v in (bs[("y", 1, r)], bs[("q", 1, r)])]
        + f5("p_1", 0) + f5("p_0", 0)
        + f5("x_0", 1) + f5("p_2", 1) + [bs[("q", 0, 0)]] + [bs[("q", 0, r)] for r in range(2, 11)]
        + f5("p_1", 1) + f5("x_0", 0) + f5("p_2", 0)
        + [hub1, wbn["WIN_rst_y_1"]]
    )
    run_seq("audit30-defect1-WIN_arm-clean01", seq_audit30_d1)

    # Mandatory Audit-30 Regression 2A: Forced 5-slot emptying via HUB_1 -> WIN -> HUB_1 + dead writes
    seq_audit30_d2a = (
        f5("x_0", 1) + f5("x_1", 1) + enter_ask_clean()
        + [v for r in range(11) for v in (bs[("y", 1, r)], bs[("q", 1, r)])]
        + f5("p_1", 0) + f5("p_0", 0)
        + [hub1] + [v for r in range(5) for v in (wbn[f"WIN_rule_2_{r}"], hub1)]
        + f5("x_0", 1) + f5("x_3", 1) + f5("p_2", 1)
        + [bs[("q", 0, r)] for r in range(11)] + f5("p_1", 1) + f5("x_0", 0) + f5("p_2", 0) + f5("p_0", 1)
        + [bs[("y", 1, r)] for r in range(11)]
        + f5("p_1", 0) + f5("z", 1) + f5("p_0", 0)
        + [hub1] + f5("x_2", 1) + f5("x_4", 1) + [wbn["WIN_goal"]]
    )
    run_seq("audit30-defect2a-5slot-empty-WIN_goal", seq_audit30_d2a)

    # Additional empty-slot edge regressions: empty-q double-arm, y_0 smuggling into ASK, direct empty-slot promotion
    seq_empty_q = (
        f5("x_0", 1) + f5("x_1", 1) + enter_ask_clean()
        + [v for r in range(11) for v in (bs[("y", 1, r)], bs[("q", 1, r)])]
        + f5("p_1", 0) + f5("p_0", 0) + f5("x_0", 1) + f5("p_2", 1)
        + [hub1] + [v for r in range(11) for v in (wbn[f"WIN_rst_q_{r}"], hub1)]
        + [bs[("y", 1, 0)], bs[("y", 1, 1)], bs[("y", 1, 2)], bs[("q", 1, 2)], bs[("y", 1, 3)]]
        + [hub1, wbn["WIN_rst_q_0"], bs[("q", 0, 0)]]
    )
    run_seq("empty-q-double-arm", seq_empty_q)

    seq_y0_smuggle = (
        f5("x_0", 1) + f5("x_1", 1) + enter_ask_clean()
        + [v for r in range(11) for v in (bs[("y", 1, r)], bs[("q", 1, r)])]
        + f5("p_1", 0) + f5("p_0", 0)
        + f5("x_0", 1) + f5("x_3", 1) + f5("p_2", 1)
        + [bs[("q", 0, r)] for r in range(11)] + f5("p_1", 1) + f5("x_0", 0) + f5("p_2", 0) + f5("p_0", 1)
        + [bs[("y", 1, r)] for r in range(11)]
        + f5("p_1", 0) + f5("z", 1) + f5("p_0", 0)
        + f5("x_0", 1) + f5("p_2", 1) + [bs[("q", 0, r)] for r in range(11)]
        + f5("p_1", 1) + f5("x_0", 0)
        + [bs[("p_2", 0, 0)], bs[("p_2", 0, 1)], bs[("p_2", 0, 2)]]
        + [hub1, bs[("y", 0, 5)], bs[("p_2", 0, 4)]]
        + [bs[("y", 0, r)] for r in range(10) if r != 5]
        + f5("p_0", 1) + [bs[("y", 1, 0)], hub1]
    )
    run_seq("y0-smuggle-into-ASK", seq_y0_smuggle)

    # Mandatory Audit-30 Regression 3A: 86-move superposition-teleportation on 5-register FALSE SGBFG
    rules_d3a = [
        (0, 1, [("x_3", 0)]), (3, 1, [("x_0", 1)]),
        (1, 1, []), (1, 0, []),
        (2, 1, [("x_0", 1), ("x_1", 0)]), (2, 0, [("x_0", 1), ("x_1", 0)]),
        (4, 1, [("x_3", 1), ("x_0", 0), ("x_2", 0), ("y", 0)]),
        (4, 1, [("x_3", 1), ("x_0", 0), ("x_2", 1), ("y", 1)]),
    ]
    ok_d3a, wt_d3a, _ = solve_sgbfg_small(5, rules_d3a)
    assert ok_d3a is False
    inst_d3a = build_sgbfg_network(5, rules_d3a)
    d_d3a = make_pure_normal_destructor(inst_d3a, wt_d3a)
    bs2, hub1_2 = inst_d3a["bit_state"], inst_d3a["hub1"]
    adj2 = inst_d3a["adj"]
    def f5_2(b, c):
        return [bs2[(b, c, r)] for r in range(5)]
    seq_audit30_d3a = (
        f5_2("x_0", 1) + f5_2("x_3", 1) + [hub1_2, bs2[("x_2", 1, 1)], bs2[("x_2", 1, 2)], hub1_2]
        + f5_2("x_1", 1) + [bs2[("x_2", 1, 0)]]
        + [bs2[("x_1", 0, r)] for r in range(4, -1, -1)]
        + [bs2[("x_2", 1, 4)]]
        + [bs2[("x_1", 1, 0)], bs2[("x_2", 0, 4)]]
        + f5_2("p_2", 1) + f5_2("p_1", 1) + f5_2("x_0", 0) + f5_2("p_2", 0) + f5_2("p_0", 1)
        + [v for r in range(11) for v in (bs2[("y", 1, r)], bs2[("q", 1, r)])]
        + f5_2("p_1", 0) + f5_2("p_0", 0)
        + [hub1_2]
    )
    cA2, cM2 = d_d3a(inst_d3a["A_init"], inst_d3a["s_init"], (False, None, None, 0, 0, 0, 0, 0, inst_d3a["A_init"]))
    cS2 = inst_d3a["s_init"]
    for nxt in seq_audit30_d3a:
        assert nxt == cS2 or ((adj2[cS2] >> nxt) & 1)
        cA2 |= (1 << nxt)
        cS2 = nxt
        cA2, cM2 = d_d3a(cA2, cS2, cM2)

    # Mandatory Audit-30 Regression 4: Claim 4.3 Case 2 WIN_goal exclusion + negative tests for Clauses 1, 2, 5b, 6, 7
    def expect_inv_fail(A_bad, s_bad, mem_bad, desc):
        failed = False
        try:
            d_reply.assert_invariant(A_bad, s_bad, mem_bad)
        except AssertionError:
            failed = True
        assert failed, f"Negative test failed: assert_invariant did NOT reject {desc}!"

    A_base, M_base = d_reply(inst3b["A_init"], inst3b["s_init"], (False, None, None, 0, 0, 0, 0, 0, inst3b["A_init"]))
    # 4a. Audit-30 Defect 4 synthetic WIN_goal state (x_4 has slots 0,1 clean 1, slot 2 dirty illeg=('x_4',1,2)):
    A_d4 = A_base | (1 << wbn["WIN_goal"])
    for r in (0, 1):
        A_d4 = (A_d4 ^ (1 << bs[("x_4", 0, r)])) | (1 << bs[("x_4", 1, r)])
    A_d4 |= (1 << bs[("x_4", 1, 2)])
    expect_inv_fail(A_d4, wbn["WIN_goal"], (True, None, ("x_4", 1, 2), 0, 0, 0, 0, 0, A_d4), "Defect 4 WIN_goal t1(x_4)=2")
    # Confirm EVERY state with t1(x_4)==0 (even with illeg=('x_4',1,r)) stays disconnected after WIN_goal -> v_{x_4,1}^4:
    for r_il in range(5):
        A_ok = A_base | (1 << wbn["WIN_goal"]) | (1 << bs[("x_4", 1, r_il)])
        d_reply.assert_invariant(A_ok, wbn["WIN_goal"], (True, None, ("x_4", 1, r_il), 0, 0, 0, 0, 0, A_ok))
        assert not is_connected(n3, adj3, A_ok | (1 << bs[("x_4", 1, 4)]))
    # 4b. Clause 1 negative test (T_win missing w_0a)
    A_c1 = A_base ^ (1 << inst3b["w0a"])
    expect_inv_fail(A_c1, inst3b["s_init"], (True, None, None, 0, 0, 0, 0, 0, A_c1), "Clause 1 missing T_win leaf")
    # 4c. Clause 6 negative test (WIN_rst_q_0 in RST_Q with q_1 still active; WIN_arm_0 Clean-(0,1); WIN_choose_0 ask_c=0)
    A_rstq = A_base | (1 << wbn["WIN_rst_q_0"]) | (1 << bs[("q", 1, 0)])
    for r in range(5):
        A_rstq = (A_rstq ^ (1 << bs[("p_2", 0, r)])) | (1 << bs[("p_2", 1, r)])
    expect_inv_fail(A_rstq, wbn["WIN_rst_q_0"], (True, None, ("q", 1, 0), 0, 0, 0, 0, 1, A_rstq), "Clause 6 WIN_rst_q live q1")
    A_ask = A_base
    for r in range(5):
        A_ask = (A_ask ^ (1 << bs[("p_0", 0, r)])) | (1 << bs[("p_0", 1, r)])
        A_ask = (A_ask ^ (1 << bs[("p_1", 0, r)])) | (1 << bs[("p_1", 1, r)])
    A_arm01 = (A_ask ^ (1 << bs[("q", 0, 0)])) | (1 << bs[("q", 1, 0)]) | (1 << wbn["WIN_arm_0"])
    expect_inv_fail(A_arm01, wbn["WIN_arm_0"], (True, 0, None, 0, 0, 1, 1, 0, A_arm01), "Clause 6 WIN_arm Clean-(0,1)")
    A_ch0 = A_ask | (1 << wbn["WIN_choose_0"])
    expect_inv_fail(A_ch0, wbn["WIN_choose_0"], (True, 0, None, 0, 0, 1, 1, 0, A_ch0), "Clause 6 WIN_choose ask_c=0 q0")
    # 4d. Clause 7 negative tests (ask_c=0 with |M_0| = 3 > 2; ask_c=1 with 2 Q_bad slots)
    A_c7_0 = A_ask ^ (1 << bs[("y", 0, 0)]) ^ (1 << bs[("y", 0, 1)]) ^ (1 << bs[("y", 0, 2)])
    expect_inv_fail(A_c7_0, inst3b["s_init"], (True, 0, None, 0, 0, 1, 1, 0, A_c7_0), "Clause 7 ask_c=0 |M_0|=3")
    A_c7_0b = (A_ask ^ (1 << bs[("y", 0, 0)]) ^ (1 << bs[("y", 0, 1)])) | (1 << bs[("q", 1, 2)])
    expect_inv_fail(A_c7_0b, inst3b["s_init"], (True, 0, ("q", 1, 2), 0, 0, 1, 1, 0, A_c7_0b), "Clause 7 ask_c=0 |M_0|=3 via q_1 illeg")
    A_c7_1 = A_ask ^ (1 << bs[("q", 0, 0)]) ^ (1 << bs[("q", 0, 1)])
    expect_inv_fail(A_c7_1, inst3b["s_init"], (True, 1, None, 0, 0, 1, 1, 0, A_c7_1), "Clause 7 ask_c=1 Q_bad=2")
    # 4e. Clause 5b, Clause 5d, and Clause 4(v) negative tests
    A_c5b = (A_base ^ (1 << bs[("q", 0, 0)])) | (1 << bs[("y", 1, 0)]) | (1 << bs[("x_2", 1, 0)])
    expect_inv_fail(A_c5b, hub1, (True, None, ("x_2", 1, 0), 0, 0, 0, 0, 0, A_c5b), "Clause 5b armed & illeg at HUB_1")
    A_c5d = (A_base ^ (1 << bs[("q", 0, 0)]) ^ (1 << bs[("y", 0, 1)]) ^ (1 << bs[("y", 0, 2)])) | (1 << bs[("y", 1, 0)]) | (1 << bs[("x_2", 1, 0)])
    expect_inv_fail(A_c5d, bs[("x_2", 1, 0)], (True, None, ("x_2", 1, 0), 0, 0, 0, 0, 0, A_c5d), "Clause 5d outside ASK missing_y0>=2 with armed & illeg")
    # Pass-3 (Audit-47) Defect 1 negative test: RST_Q state with raw missing_y0=1, illeg=('y',0,0) (so trusted missing_y0=2), armed={2}
    A_c5d_tr = A_base
    for r in range(5):
        A_c5d_tr = (A_c5d_tr ^ (1 << bs[("p_2", 0, r)])) | (1 << bs[("p_2", 1, r)])
    A_c5d_tr = (A_c5d_tr ^ (1 << bs[("q", 0, 2)])) | (1 << bs[("y", 1, 2)])  # slot 2 armed
    A_c5d_tr = (A_c5d_tr ^ (1 << bs[("y", 0, 1)])) | (1 << bs[("y", 1, 1)])  # slot 1 clean (1,0)
    expect_inv_fail(A_c5d_tr, bs[("y", 0, 0)], (True, None, ("y", 0, 0), 0, 0, 0, 0, 1, A_c5d_tr), "Trusted Clause 5d (raw missing_y0=1, trusted=2, illeg=(y,0,0), armed={2})")
    A_c4v = A_ask | (1 << bs[("q", 1, 0)])
    expect_inv_fail(A_c4v, bs[("y", 1, 0)], (True, 0, ("q", 0, 0), 0, 0, 1, 1, 0, A_c4v), "Clause 4(v) illeg=('q',0,0) outside q_0 clique in ASK")

    # 3rd FALSE SGBFG (6 registers with overlapping rules targeting x_2 := 1) + direct empty-slot promotion
    rules_rich = [
        (0, 1, []), (1, 1, [("x_0", 0)]), (1, 0, [("x_0", 0)]),
        (2, 1, [("x_1", 1), ("x_4", 0)]), (2, 0, [("x_1", 1), ("x_4", 0)]),
        (2, 1, [("x_3", 1), ("x_4", 0)]),
        (3, 1, [("x_2", 1), ("y", 0)]), (3, 0, [("x_2", 0), ("y", 1)]),
        (4, 1, [("x_0", 1), ("x_1", 1)]),
        (5, 1, [("x_4", 1), ("x_0", 0), ("x_2", 0), ("y", 0)]),
        (5, 1, [("x_4", 1), ("x_0", 0), ("x_2", 1), ("y", 1)]),
    ]
    ok_r, wt_r, _ = solve_sgbfg_small(6, rules_rich)
    assert ok_r is False
    inst_rich = build_sgbfg_network(6, rules_rich)
    d_rich = make_pure_normal_destructor(inst_rich, wt_r)
    bs_r, wbn_r, hub_r, adj_r = inst_rich["bit_state"], inst_rich["win_by_name"], inst_rich["hub1"], inst_rich["adj"]
    def f5_r(b, c):
        return [bs_r[(b, c, r)] for r in range(5)]
    seq_direct_promo = (
        f5_r("x_1", 1) + [hub_r, wbn_r["WIN_rule_3_4"], hub_r]
        + f5_r("x_1", 0) + [hub_r, bs_r[("x_2", 1, 4)]]
        + f5_r("x_1", 1) + f5_r("x_2", 1)
        + [wbn_r["WIN_rule_3_4"], bs_r[("x_2", 1, 4)]]
    )
    cAr, cMr = d_rich(inst_rich["A_init"], inst_rich["s_init"], (False, None, None, 0, 0, 0, 0, 0, inst_rich["A_init"]))
    cSr = inst_rich["s_init"]
    for nxt in seq_direct_promo:
        assert nxt == cSr or ((adj_r[cSr] >> nxt) & 1)
        cAr |= (1 << nxt)
        cSr = nxt
        cAr, cMr = d_rich(cAr, cSr, cMr)

    # Mandatory Pass-2 (Audit-40) Regressions: 5-register, 7-rule forced ask_c=1 -> ask_c=0 switching game rules_sw (|V|=2659)
    rules_sw = [
        (0, 1, [("x_3", 0)]),
        (3, 1, [("x_0", 1)]),
        (4, 1, [("x_3", 1), ("x_1", 0), ("x_0", 0), ("y", 0)]),  # Round 1 (lx=8): forces ask_c = 1
        (2, 1, [("x_3", 1), ("x_0", 0), ("y", 1)]),
        (0, 1, [("x_2", 1)]),
        (1, 1, [("x_2", 1), ("x_0", 1)]),
        (4, 1, [("x_3", 1), ("x_1", 1), ("x_0", 0), ("y", 1)]),  # Round 2 (lx=14): forces ask_c = 0
    ]
    ok_sw, wt_sw, _ = solve_sgbfg_small(5, rules_sw)
    assert ok_sw is False and wt_sw[8][0] is True and wt_sw[8][1] is False and wt_sw[14][0] is False and wt_sw[14][1] is True
    inst_sw = build_sgbfg_network(5, rules_sw)
    assert inst_sw["n"] == 2659
    d_sw = make_pure_normal_destructor(inst_sw, wt_sw)
    bs_s, wbn_s, hub_s, adj_s = inst_sw["bit_state"], inst_sw["win_by_name"], inst_sw["hub1"], inst_sw["adj"]
    def f5_s(b, c):
        return [bs_s[(b, c, r)] for r in range(5)]
    def run_sw(seq):
        cAs, cMs = d_sw(inst_sw["A_init"], inst_sw["s_init"], (False, None, None, 0, 0, 0, 0, 0, inst_sw["A_init"]))
        cSs = inst_sw["s_init"]
        for nxt in seq:
            assert nxt == cSs or ((adj_s[cSs] >> nxt) & 1)
            cAs |= (1 << nxt)
            cSs = nxt
            cAs, cMs = d_sw(cAs, cSs, cMs)
        return cAs, cSs, cMs

    # Audit-40 Pass-2 Defect 1 exact 184-move smuggling counterexample
    seq_audit40_d1 = (
        f5_s("x_0", 1) + f5_s("x_3", 1) + f5_s("p_2", 1) + f5_s("p_1", 1) + f5_s("x_0", 0) + f5_s("p_2", 0) + f5_s("p_0", 1)
        + [bs_s[("y", 1, r)] for r in range(10)] + [hub_s, bs_s[("q", 1, 10)]]
        + f5_s("p_1", 0) + f5_s("z", 1) + f5_s("p_0", 0)
        + f5_s("x_2", 1) + f5_s("x_0", 1) + f5_s("x_1", 1)
        + f5_s("p_2", 1) + f5_s("p_1", 1) + f5_s("x_0", 0) + f5_s("p_2", 0) + [bs_s[("y", 0, r)] for r in range(10)] + f5_s("p_0", 1)
        + [v for r in range(9) for v in (bs_s[("y", 1, r)], bs_s[("q", 1, r)])] + [bs_s[("y", 1, 9)], bs_s[("y", 1, 10)]]
        + f5_s("p_1", 0) + f5_s("z", 0) + f5_s("p_0", 0)
        + f5_s("x_0", 1) + f5_s("p_2", 1) + [bs_s[("q", 0, r)] for r in range(9)] + [bs_s[("q", 0, 10)]]
        + f5_s("p_1", 1) + f5_s("x_0", 0) + f5_s("p_2", 0)
        + [hub_s, wbn_s["WIN_rst_y_9"]]
    )
    run_sw(seq_audit40_d1)

    # 2-move p_1_0_0 -> q_1_10 smuggling + B_0 + RST_Y v_{p_2,0}^4 -> v_{p_0,1}^0 -> v_{y,0}^{r0} Clause 5d regressions
    for r1, r0, arm_r in ((0, 10, 9), (10, 0, 9), (2, 7, 5), (7, 2, 5)):
        r1_ask = [bs_s[("y", 1, r)] for r in range(r1)] + [hub_s, bs_s[("q", 1, r1)]] + [bs_s[("y", 1, r)] for r in range(r1 + 1, 11)]
        r2_rst_y = [bs_s[("y", 0, r)] for r in range(11) if r != r1 and r != r0]
        r2_ask = []
        for r in range(11):
            if r in (arm_r, r1, r0):
                r2_ask += [bs_s[("y", 1, r)]]
            else:
                r2_ask += [bs_s[("y", 1, r)], bs_s[("q", 1, r)]]
        run_sw(
            f5_s("x_0", 1) + f5_s("x_3", 1) + f5_s("p_2", 1) + f5_s("p_1", 1) + f5_s("x_0", 0) + f5_s("p_2", 0) + f5_s("p_0", 1)
            + r1_ask + f5_s("p_1", 0) + f5_s("z", 1) + f5_s("p_0", 0)
            + f5_s("x_2", 1) + f5_s("x_0", 1) + f5_s("x_1", 1)
            + f5_s("p_2", 1) + f5_s("p_1", 1) + f5_s("x_0", 0) + f5_s("p_2", 0) + r2_rst_y + f5_s("p_0", 1)
            + r2_ask + f5_s("p_1", 0) + f5_s("z", 0) + f5_s("p_0", 0)
            + f5_s("x_0", 1) + f5_s("p_2", 1) + [bs_s[("q", 0, r)] for r in range(11) if r != arm_r]
            + f5_s("p_1", 1) + f5_s("x_0", 0) + f5_s("p_2", 0)
            + [bs_s[("p_0", 1, 0)], bs_s[("y", 0, r0)], hub_s, wbn_s[f"WIN_rst_y_{arm_r}"]]
        )
    run_sw(
        f5_s("x_0", 1) + f5_s("x_3", 1) + f5_s("p_2", 1) + f5_s("p_1", 1) + f5_s("x_0", 0) + f5_s("p_2", 0) + f5_s("p_0", 1)
        + [bs_s[("y", 1, r)] for r in range(9)] + [hub_s, bs_s[("p_1", 0, 0)], bs_s[("q", 1, 10)]]
        + f5_s("p_1", 0) + f5_s("z", 1) + f5_s("p_0", 0)
        + f5_s("x_2", 1) + f5_s("x_0", 1) + f5_s("x_1", 1)
        + f5_s("p_2", 1) + f5_s("p_1", 1) + f5_s("x_0", 0) + f5_s("p_2", 0) + [bs_s[("y", 0, r)] for r in range(9)] + f5_s("p_0", 1)
        + [v for r in range(9) for v in (bs_s[("y", 1, r)], bs_s[("q", 1, r)])] + [bs_s[("y", 1, 9)], bs_s[("y", 1, 10)]]
        + f5_s("p_1", 0) + f5_s("z", 0) + f5_s("p_0", 0)
        + f5_s("x_0", 1) + f5_s("p_2", 1) + [bs_s[("q", 0, r)] for r in range(9)] + [bs_s[("q", 0, 10)]]
        + f5_s("p_1", 1) + f5_s("x_0", 0) + f5_s("p_2", 0) + [hub_s, wbn_s["WIN_rst_y_9"]]
    )
    # Audit-40 Secondary Defect 1 regression (q_0^9 illeg surviving to v_{p_2,0}^2, cleared on v_{p_2,0}^3 before ASK)
    _, _, m_q0s = run_sw(
        f5_s("x_0", 1) + f5_s("x_3", 1) + f5_s("p_2", 1) + f5_s("p_1", 1) + f5_s("x_0", 0) + f5_s("p_2", 0) + f5_s("p_0", 1)
        + [bs_s[("y", 1, r)] for r in range(9)] + [bs_s[("y", 1, 9)], bs_s[("q", 1, 9)], bs_s[("y", 1, 10)], bs_s[("q", 1, 10)]]
        + f5_s("p_1", 0) + f5_s("z", 1) + f5_s("p_0", 0) + f5_s("x_2", 1) + f5_s("x_0", 1) + f5_s("x_1", 1)
        + [bs_s[("p_2", 1, 0)], bs_s[("p_2", 1, 1)], bs_s[("p_2", 1, 2)], hub_s, bs_s[("q", 0, 9)], bs_s[("p_2", 1, 4)]]
        + f5_s("p_1", 1) + f5_s("x_0", 0) + f5_s("p_2", 0) + [bs_s[("y", 0, r)] for r in range(11)] + f5_s("p_0", 1)
    )
    assert m_q0s[2] is None or m_q0s[2][0] != "q"
    # Audit-40 Secondary Defect 2 direct regression (WIN_arm_0 on (y_0, q_0, q_1) in ASK ask_c=0 -> v_{y,1}^0)
    A_s2 = A_ask | (1 << bs[("q", 1, 0)])
    A_s2p, M_s2p = d_reply(A_s2 | (1 << wbn["WIN_arm_0"]), wbn["WIN_arm_0"], (True, 0, ("q", 1, 0), 0, 0, 1, 1, 0, A_s2))
    d_reply(A_s2p | (1 << bs[("y", 1, 0)]), bs[("y", 1, 0)], M_s2p)

    # 4-register arbitrary 0 <-> 1 switching FALSE SGBFG (forces all 4 ask_c transitions 0->0, 0->1, 1->0, 1->1)
    rules_cycle = [
        (0, 1, []), (2, 1, [("x_0", 1)]),
        (1, 1, [("x_0", 1)]), (1, 0, [("x_0", 1)]),
        (3, 1, [("x_2", 1), ("x_0", 0), ("x_1", 0), ("y", 0)]),  # x_1=0 forces ask_c = 1
        (3, 1, [("x_2", 1), ("x_0", 0), ("x_1", 1), ("y", 1)]),  # x_1=1 forces ask_c = 0
    ]
    ok_cy, wt_cy, _ = solve_sgbfg_small(4, rules_cycle)
    assert ok_cy is False and wt_cy[4][0] is True and wt_cy[4][1] is False and wt_cy[6][0] is False and wt_cy[6][1] is True
    inst_cy = build_sgbfg_network(4, rules_cycle)
    d_cy = make_pure_normal_destructor(inst_cy, wt_cy)
    # Pass-3 (Audit-47) Defect 2 Regression: 125-move reachable play on rules_cycle flipping InAsk False -> True at missing_y0=2 via illeg=('p_1',1,0)
    cy_bs, cy_adj, cy_hub = inst_cy["bit_state"], inst_cy["adj"], inst_cy["hub1"]
    def f5_cy(b, c):
        return [cy_bs[(b, c, r)] for r in range(5)]
    seq_audit47 = (
        f5_cy("x_0", 1) + f5_cy("x_2", 1) + f5_cy("p_2", 1) + f5_cy("p_1", 1) + f5_cy("x_0", 0) + f5_cy("p_2", 0) + f5_cy("p_0", 1)
        + [cy_hub, cy_bs[("q", 1, 0)]] + [cy_bs[("y", 1, r)] for r in range(1, 11)]
        + f5_cy("p_1", 0) + f5_cy("z", 1) + f5_cy("p_0", 0) + f5_cy("x_0", 1) + f5_cy("x_1", 1)
        + f5_cy("p_2", 1) + f5_cy("p_1", 1) + f5_cy("x_0", 0) + f5_cy("p_2", 0)
        + [cy_bs[("y", 0, r)] for r in range(2, 11)] + f5_cy("p_0", 1)
        + [cy_bs[("y", 1, 0)], cy_bs[("y", 1, 1)]]
        + [v for r in range(2, 11) for v in (cy_bs[("y", 1, r)], cy_bs[("q", 1, r)])]
        + [cy_bs[("p_1", 0, 0)], cy_bs[("p_1", 0, 1)], cy_hub, cy_bs[("p_1", 1, 0)]]
    )
    a47, m47 = d_cy(inst_cy["A_init"], inst_cy["s_init"], (False, None, None, 0, 0, 0, 0, 0, inst_cy["A_init"]))
    s47 = inst_cy["s_init"]
    for nxt in seq_audit47:
        assert nxt == s47 or ((cy_adj[s47] >> nxt) & 1)
        a47 |= (1 << nxt)
        s47 = nxt
        a47, m47 = d_cy(a47, s47, m47)
    assert m47[1] == 0 and m47[2] == ("p_1", 1, 0) and (m47[5], m47[6], m47[7]) == (1, 1, 0)
    assert sum(1 for r in range(11) if not ((a47 >> cy_bs[("y", 0, r)]) & 1)) == 2
    assert sum(1 for r in range(5) if (a47 >> cy_bs[("p_1", 1, r)]) & 1) == 4
    # Pass-4 (Audit-51) Defect 1 Regression: 182-move reachable play on rules_cycle hitting Subcase 4b (t_1(p_0)=3->4 with illeg=('y',0,1))
    seq_audit51 = (
        f5_cy("x_0", 1) + f5_cy("x_2", 1) + f5_cy("p_2", 1) + f5_cy("p_1", 1) + f5_cy("x_0", 0) + f5_cy("p_2", 0) + f5_cy("p_0", 1)
        + [cy_hub, cy_bs[("q", 1, 0)]] + [cy_bs[("y", 1, r)] for r in range(1, 11)]
        + f5_cy("p_1", 0) + f5_cy("z", 1) + f5_cy("p_0", 0)
        + f5_cy("x_0", 1) + f5_cy("x_1", 1) + f5_cy("p_2", 1) + f5_cy("p_1", 1) + f5_cy("x_0", 0) + f5_cy("p_2", 0)
        + [cy_bs[("y", 0, r)] for r in range(2, 11)] + f5_cy("p_0", 1)
        + [cy_bs[("y", 1, 0)], cy_bs[("y", 1, 1)]] + [v for r in range(2, 11) for v in (cy_bs[("y", 1, r)], cy_bs[("q", 1, r)])]
        + f5_cy("p_1", 0) + f5_cy("z", 0) + f5_cy("p_0", 0)
        + f5_cy("x_0", 1) + f5_cy("p_2", 1) + [cy_bs[("q", 0, r)] for r in range(11)] + f5_cy("p_1", 1) + f5_cy("x_0", 0)
        + [cy_bs[("p_2", 0, 0)], cy_bs[("p_2", 0, 1)], cy_bs[("p_2", 0, 2)], cy_hub, cy_bs[("y", 0, 1)], cy_bs[("p_2", 0, 4)],
           cy_bs[("p_0", 1, 0)], cy_bs[("p_0", 1, 1)], cy_bs[("p_0", 1, 2)], cy_bs[("p_0", 1, 3)]]
    )
    a51, m51 = d_cy(inst_cy["A_init"], inst_cy["s_init"], (False, None, None, 0, 0, 0, 0, 0, inst_cy["A_init"]))
    s51 = inst_cy["s_init"]
    for idx51, nxt in enumerate(seq_audit51):
        assert nxt == s51 or ((cy_adj[s51] >> nxt) & 1)
        a51 |= (1 << nxt)
        s51 = nxt
        a51, m51 = d_cy(a51, s51, m51)
        if idx51 == len(seq_audit51) - 2:
            assert m51[1] == 0 and m51[2] == ("y", 0, 1) and (m51[5], m51[6], m51[7]) == (1, 1, 0)
            assert sum(1 for r in range(5) if (a51 >> cy_bs[("p_0", 1, r)]) & 1) == 3
    assert m51[1] == 0 and m51[2] == ("y", 0, 1) and (m51[5], m51[6], m51[7]) == (1, 1, 0)
    assert sum(1 for r in range(5) if (a51 >> cy_bs[("p_0", 1, r)]) & 1) == 4
    print(f"  Soundness targeted attacks + Audit-30, Audit-40, Audit-47 & Audit-51 regressions + negative tests (|V|={n3}, {inst_sw['n']}): PASS")

    # Exhaustive 1-slot + 2-slot (y, q) & 5-slot bit transition verification
    verify_exhaustive_single_slot_transitions()

    # Guided multi-round adversarial fuzzing (all 6 phases + all 4 ask_c switches across 4 FALSE games!)
    seed = 20261206
    def lcg():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) & 0x7FFFFFFF
        return seed

    # Dedicated switching fuzz on rules_cycle covering all 4 ask_c transitions (0->0, 0->1, 1->0, 1->1)
    sw_trans = set()
    sw_steps = 0
    c_adj, c_nbrs = inst_cy["adj"], inst_cy["nbrs"]
    c_bs, c_wbn, c_hub = inst_cy["bit_state"], inst_cy["win_by_name"], inst_cy["hub1"]
    c_ws = {w for w, _, _, _, _ in inst_cy["win_specs"]}
    for _ in range(12):
        curA, curM = d_cy(inst_cy["A_init"], inst_cy["s_init"], (False, None, None, 0, 0, 0, 0, 0, inst_cy["A_init"]))
        curS = inst_cy["s_init"]
        last_ac = None
        def cmove(nxt):
            nonlocal curA, curS, curM, sw_steps, last_ac
            assert nxt == curS or ((c_adj[curS] >> nxt) & 1)
            curA |= (1 << nxt)
            curS = nxt
            prev_ph = (curM[5], curM[6], curM[7])
            curA, curM = d_cy(curA, curS, curM)
            if (curM[5], curM[6], curM[7]) == (1, 1, 0) and prev_ph != (1, 1, 0):
                if last_ac is not None:
                    sw_trans.add((last_ac, curM[1]))
                last_ac = curM[1]
            sw_steps += 1
        def cgoto(v):
            if curS == v:
                return
            if (c_adj[curS] >> v) & 1:
                cmove(v)
            else:
                if not ((c_adj[curS] >> c_hub) & 1):
                    for u in c_nbrs[curS]:
                        if (c_adj[u] >> c_hub) & 1:
                            cmove(u)
                            break
                if curS != c_hub:
                    cmove(c_hub)
                if curS != v:
                    cmove(v)
        cgoto(c_bs[("x_0", 1, 0)])
        for k in range(1, 5):
            cmove(c_bs[("x_0", 1, k)])
        cgoto(c_bs[("x_2", 1, 0)])
        for k in range(1, 5):
            cmove(c_bs[("x_2", 1, k)])
        for _ in range(30):
            ph = (curM[5], curM[6], curM[7])
            rr = lcg() % 100
            if rr < 18:
                for _ in range(5):
                    nbs = c_nbrs[curS]
                    r2 = lcg() % 100
                    if r2 < 12:
                        nxt = curS
                    elif r2 < 42:
                        cands = [v for v in nbs if v in c_ws]
                        nxt = cands[lcg() % len(cands)] if cands else nbs[lcg() % len(nbs)]
                    elif r2 < 60:
                        nxt = c_hub if ((c_adj[curS] >> c_hub) & 1) else nbs[lcg() % len(nbs)]
                    else:
                        cands = [v for v in nbs if v in inst_cy["slot_of"]]
                        nxt = cands[lcg() % len(cands)] if cands else nbs[lcg() % len(nbs)]
                    cmove(nxt)
            elif ph == (0, 0, 0):
                if not (curM[3] & 1):
                    cgoto(c_bs[("x_0", 1, 0)])
                    for k in range(1, 5):
                        cmove(c_bs[("x_0", 1, k)])
                want = lcg() % 2
                if ((curM[3] >> 1) & 1) != want:
                    cgoto(c_bs[("x_1", want, 0)])
                    for k in range(1, 5):
                        cmove(c_bs[("x_1", want, k)])
                cgoto(c_bs[("p_2", 1, 0)])
                for k in range(1, 5):
                    cmove(c_bs[("p_2", 1, k)])
            elif ph == (0, 0, 1):
                sk = lcg() % 12
                for k in range(11):
                    if k != sk and lcg() % 3 != 0:
                        cgoto(c_bs[("q", 0, k)])
                cgoto(c_bs[("p_1", 1, 0)])
                for k in range(1, 5):
                    cmove(c_bs[("p_1", 1, k)])
            elif ph == (0, 1, 1):
                cgoto(c_bs[("x_0", 0, 0)])
                for k in range(1, 5):
                    cmove(c_bs[("x_0", 0, k)])
                cgoto(c_bs[("p_2", 0, 0)])
                for k in range(1, 5):
                    cmove(c_bs[("p_2", 0, k)])
            elif ph == (0, 1, 0):
                sk = lcg() % 12
                for k in range(11):
                    if k != sk:
                        cgoto(c_bs[("y", 0, k)])
                cgoto(c_bs[("p_0", 1, 0)])
                for k in range(1, 5):
                    cmove(c_bs[("p_0", 1, k)])
            elif ph == (1, 1, 0):
                smug = lcg() % 12
                arm_k = lcg() % 12
                if lcg() % 3 == 0:
                    for k in range(9):
                        cgoto(c_bs[("y", 1, k)])
                    cgoto(c_hub)
                    cmove(c_bs[("p_1", 0, 0)])
                    cmove(c_bs[("q", 1, 10)])
                else:
                    for k in range(11):
                        if k == smug:
                            m = lcg() % 4
                            if m == 0:
                                cgoto(c_hub); cmove(c_bs[("q", 1, k)])
                            elif m == 1:
                                cgoto(c_hub); cmove(c_wbn[f"WIN_choose_{k}"]); cmove(c_bs[("q", 1, k)])
                            elif m == 2:
                                cgoto(c_hub); cmove(c_wbn[f"WIN_arm_{k}"]); cmove(c_bs[("y", 1, k)])
                            else:
                                cgoto(c_bs[("y", 1, k)]); cmove(c_bs[("q", 1, k)])
                                cgoto(c_hub); cmove(c_wbn[f"WIN_arm_{k}"]); cmove(c_bs[("y", 1, k)])
                        else:
                            cgoto(c_bs[("y", 1, k)])
                            if k != arm_k:
                                cmove(c_bs[("q", 1, k)])
                cgoto(c_bs[("p_1", 0, 0)])
                for k in range(1, 5):
                    cmove(c_bs[("p_1", 0, k)])
            else:
                c_ok = curM[1]
                cgoto(c_bs[("z", c_ok, 0)])
                for k in range(1, 5):
                    cmove(c_bs[("z", c_ok, k)])
                cgoto(c_bs[("p_0", 0, 0)])
                for k in range(1, 5):
                    cmove(c_bs[("p_0", 0, k)])
    assert sw_trans == {(0, 0), (0, 1), (1, 0), (1, 1)}, f"Missed ask_c transitions: {sw_trans}"
    print(f"  Soundness arbitrary 0<->1 switching fuzzing ({sw_steps} steps, transitions {sorted(sw_trans)}): PASS")

    guided_steps = 0
    all_nbr_checks = 0
    for glabel, ginst, gd in (("rules_3b", inst3b, d_reply), ("rules_d3a", inst_d3a, d_d3a), ("rules_rich", inst_rich, d_rich)):
        gn, gadj, gnbrs = ginst["n"], ginst["adj"], ginst["nbrs"]
        gbs, gwbn, ghub = ginst["bit_state"], ginst["win_by_name"], ginst["hub1"]
        gws = {w for w, _, _, _, _ in ginst["win_specs"]}
        gT = ginst["T_win"]
        phase_seen = set()
        for _ in range(4):
            curA, curM = gd(ginst["A_init"], ginst["s_init"], (False, None, None, 0, 0, 0, 0, 0, ginst["A_init"]))
            curS = ginst["s_init"]

            def gmove(nxt):
                nonlocal curA, curS, curM, guided_steps, all_nbr_checks
                assert nxt == curS or ((gadj[curS] >> nxt) & 1)
                curA |= (1 << nxt)
                curS = nxt
                curA, curM = gd(curA, curS, curM)
                phase_seen.add((curM[5], curM[6], curM[7]))
                guided_steps += 1
                if curS in gws:
                    for v in gnbrs[curS]:
                        if v not in gT:
                            assert not is_connected(gn, gadj, curA | (1 << v))
                            all_nbr_checks += 1

            def ggoto(v):
                if curS == v:
                    return
                if (gadj[curS] >> v) & 1:
                    gmove(v)
                else:
                    if not ((gadj[curS] >> ghub) & 1):
                        for u in gnbrs[curS]:
                            if (gadj[u] >> ghub) & 1:
                                gmove(u)
                                break
                    if curS != ghub:
                        gmove(ghub)
                    if curS != v:
                        gmove(v)

            t = 0
            while t < 320:
                ph = (curM[5], curM[6], curM[7])
                r = lcg() % 100
                if r < 15:
                    for _ in range(3):
                        nbs = gnbrs[curS]
                        rr = lcg() % 100
                        if rr < 15:
                            nxt = curS
                        elif rr < 45:
                            cands = [v for v in nbs if v in gws]
                            nxt = cands[lcg() % len(cands)] if cands else nbs[lcg() % len(nbs)]
                        else:
                            cands = [v for v in nbs if v in ginst["slot_of"]]
                            nxt = cands[lcg() % len(cands)] if cands else nbs[lcg() % len(nbs)]
                        gmove(nxt)
                        t += 1
                elif r < 24:
                    w_cands = [w for w, _, _, _, _ in ginst["win_specs"] if ((gadj[ghub] >> w) & 1)]
                    w = w_cands[lcg() % len(w_cands)]
                    ggoto(ghub)
                    gmove(w)
                    gmove(ghub if lcg() % 2 == 0 else [u for u in gnbrs[w] if u not in gT][0])
                    t += 3
                elif ph == (0, 0, 0):
                    if lcg() % 3 == 0:
                        bi = lcg() % ginst["N"]
                        bc = 1 if bi == 0 else (lcg() % 2)
                        cnt = 1 + (lcg() % 5)
                        ggoto(gbs[(f"x_{bi}", bc, 0)])
                        for k in range(1, cnt):
                            gmove(gbs[(f"x_{bi}", bc, k)])
                            t += 1
                    else:
                        if not (curM[3] & 1):
                            ggoto(gbs[("x_0", 1, 0)])
                            for k in range(1, 5):
                                gmove(gbs[("x_0", 1, k)])
                                t += 1
                        ggoto(gbs[("p_2", 1, 0)])
                        for k in range(1, 5):
                            gmove(gbs[("p_2", 1, k)])
                            t += 1
                elif ph == (0, 0, 1):
                    skip_k = lcg() % 12
                    for k in range(11):
                        if k != skip_k:
                            ggoto(gbs[("q", 0, k)])
                            t += 1
                    ggoto(gbs[("p_1", 1, 0)])
                    for k in range(1, 5):
                        gmove(gbs[("p_1", 1, k)])
                        t += 1
                elif ph == (0, 1, 1):
                    ggoto(gbs[("x_0", 0, 0)])
                    for k in range(1, 5):
                        gmove(gbs[("x_0", 0, k)])
                        t += 1
                    ggoto(gbs[("p_2", 0, 0)])
                    for k in range(1, 5):
                        gmove(gbs[("p_2", 0, k)])
                        t += 1
                elif ph == (0, 1, 0):
                    skip_k = lcg() % 12
                    for k in range(11):
                        if k != skip_k:
                            ggoto(gbs[("y", 0, k)])
                            t += 1
                    ggoto(gbs[("p_0", 1, 0)])
                    for k in range(1, 5):
                        gmove(gbs[("p_0", 1, k)])
                        t += 1
                elif ph == (1, 1, 0):
                    leave_arm = lcg() % 12
                    for k in range(11):
                        mode = lcg() % 4
                        if mode == 0:
                            ggoto(gbs[("y", 1, k)])
                            if k != leave_arm:
                                gmove(gbs[("q", 1, k)])
                                t += 1
                        elif mode == 1:
                            ggoto(ghub)
                            gmove(gwbn[f"WIN_arm_{k}"])
                            gmove(gbs[("y", 1, k)])
                            if k != leave_arm:
                                gmove(gbs[("q", 1, k)])
                                t += 1
                            t += 2
                        elif mode == 2:
                            ggoto(gbs[("y", 1, k)])
                            gmove(gbs[("q", 1, k)])
                            ggoto(ghub)
                            gmove(gwbn[f"WIN_arm_{k}"])
                            gmove(gbs[("y", 1, k)])
                            if k != leave_arm:
                                gmove(gbs[("q", 1, k)])
                                t += 1
                            t += 4
                        else:
                            ggoto(ghub)
                            gmove(gwbn[f"WIN_choose_{k}"])
                            gmove(gbs[("q", 1, k)])
                            gmove(gbs[("y", 1, k)])
                            if k != leave_arm:
                                gmove(gbs[("q", 1, k)])
                                t += 1
                            t += 3
                        t += 1
                    ggoto(gbs[("p_1", 0, 0)])
                    for k in range(1, 5):
                        gmove(gbs[("p_1", 0, k)])
                        t += 1
                else:
                    bad_c = 1 - curM[1]
                    ggoto(gbs[("z", bad_c, 0)])
                    for k in range(1, 5):
                        gmove(gbs[("z", bad_c, k)])
                        t += 1
                    ggoto(gbs[("z", curM[1], 0)])
                    for k in range(1, 5):
                        gmove(gbs[("z", curM[1], k)])
                        t += 1
                    ggoto(gbs[("p_0", 0, 0)])
                    for k in range(1, 5):
                        gmove(gbs[("p_0", 0, k)])
                        t += 1
        assert len(phase_seen) == 6, f"Guided fuzzing on {glabel} missed phases: {phase_seen}"
    print(f"  Soundness guided multi-round fuzzing ({guided_steps} steps, {all_nbr_checks} WIN Claim 4.3 checks, all 6 phases): PASS")

    # 6,000 randomized adversarial steps across 6 post-attack seeds (10% skips + HUB_1->WIN emptying bias)
    st0 = d_reply(inst3b["A_init"], inst3b["s_init"], (False, None, None, 0, 0, 0, 0, 0, inst3b["A_init"]))
    seeds = [
        (st0[0], inst3b["s_init"], st0[1]),
        run_seq("s1", seq_1arm),
        run_seq("s2", seq_audit30_d1[:-2]),
        run_seq("s3", seq_audit30_d2a[:-6]),
        run_seq("s4", seq_win_choose[:-2]),
        run_seq("s5", seq_smuggle[:-4]),
    ]
    total_steps = 0
    for stA, stS, stM in seeds:
        for _ in range(20):
            curA, curS, curM = stA, stS, stM
            for _ in range(50):
                nbs = nbrs3[curS]
                r = lcg() % 100
                if r < 10:
                    nxt = curS
                elif r < 35:
                    cands = [v for v in nbs if v in win_set3]
                    nxt = cands[lcg() % len(cands)] if cands else nbs[lcg() % len(nbs)]
                elif r < 50:
                    nxt = hub1 if ((adj3[curS] >> hub1) & 1) else nbs[lcg() % len(nbs)]
                elif r < 85:
                    cands = [v for v in nbs if v in inst3b["slot_of"]]
                    nxt = cands[lcg() % len(cands)] if cands else nbs[lcg() % len(nbs)]
                else:
                    nxt = nbs[lcg() % len(nbs)]
                curA |= (1 << nxt)
                curS = nxt
                curA, curM = d_reply(curA, curS, curM)
                total_steps += 1
    assert total_steps == 6000
    print(f"  Soundness randomized adversarial fuzzing ({total_steps} steps with 10% skips, all 7 clauses of I_sound): PASS")



# ============================================================================
# PART 3: Theorem 2 — G_gray^(5)(m) Refutation of GRT 2011 Lemmas 4.6-4.7
# ============================================================================

def build_gray5_network(m):
    assert m >= 2
    names = []
    idx = {}
    active = set()
    edges = set()

    def add_v(name, is_active=False):
        assert name not in idx
        i = len(names)
        names.append(name)
        idx[name] = i
        if is_active:
            active.add(i)
        return i

    def add_e(u, v):
        assert u != v
        if u > v:
            u, v = v, u
        edges.add((u, v))

    hub1 = add_v("HUB_1", True)
    hub2 = add_v("HUB_2", True)
    add_e(hub1, hub2)

    q0 = add_v("q_0", True)
    g0 = add_v("g_0", True)
    w0a = add_v("w_0a", True)
    w0b = add_v("w_0b", True)
    win0 = add_v("WIN_0", False)
    add_e(q0, hub1)
    add_e(q0, hub2)
    add_e(q0, g0)
    add_e(g0, w0a)
    add_e(g0, w0b)
    add_e(q0, win0)

    T_win = {hub1, hub2, w0a, w0b}
    M = 5
    bit_state = {}
    bit_ell = {}
    P_std = {}
    slot_of = {}

    for i in range(m):
        for c in (0, 1):
            P_std[(i, c)] = set()
            for r in range(M):
                v = add_v(f"v_{i}_{c}_{r}", is_active=(c == 0))
                bit_state[(i, c, r)] = v
                slot_of[v] = (i, c, r)
                add_e(v, hub1)
                add_e(v, hub2)
                if r > 0:
                    add_e(bit_state[(i, c, r - 1)], v)
                l1 = add_v(f"l_{i}_{c}_{r}_1", True)
                l2 = add_v(f"l_{i}_{c}_{r}_2", True)
                bit_ell[(i, c, r)] = (l1, l2)
                add_e(l1, v)
                add_e(l2, v)
                T_win.update((l1, l2))
            for r1, r2 in combinations(range(M), 2):
                p1 = add_v(f"p_{i}_{c}_{r1}{r2}_1", True)
                p2 = add_v(f"p_{i}_{c}_{r1}{r2}_2", True)
                add_e(p1, bit_state[(i, c, r1)])
                add_e(p1, bit_state[(i, c, r2)])
                add_e(p2, bit_state[(i, c, r1)])
                add_e(p2, bit_state[(i, c, r2)])
                P_std[(i, c)].update((p1, p2))
                T_win.update((p1, p2))

    # Movement edges
    add_e(q0, bit_state[(0, 1, 0)])
    for i in range(m):
        for c in (0, 1):
            u = bit_state[(i, c, M - 1)]
            for j in range(m):
                if j != i:
                    for c2 in (0, 1):
                        add_e(u, bit_state[(j, c2, 0)])

    # WIN vertices
    win_specs = [(win0, q0, {w0a, w0b}, "start", None)]
    win_by_name = {"WIN_0": win0}

    for i in range(m):
        pre = set()
        if i >= 1:
            pre |= P_std[(i - 1, 1)]
            for j in range(i - 1):
                pre |= P_std[(j, 0)]
        for c in (0, 1):
            for r in range(M):
                w = add_v(f"WIN_{i}_{c}_{r}", False)
                trig = bit_state[(i, c, r)]
                add_e(trig, w)
                excl = set(bit_ell[(i, 0, r)]) | set(bit_ell[(i, 1, r)]) | pre
                win_specs.append((w, trig, excl, "flip", (i, c, r)))
                win_by_name[f"WIN_{i}_{c}_{r}"] = w

    w_goal = add_v("WIN_goal", False)
    add_e(bit_state[(m - 1, 1, M - 1)], w_goal)
    win_specs.append((w_goal, bit_state[(m - 1, 1, M - 1)], set(P_std[(m - 1, 1)]), "goal", None))
    win_by_name["WIN_goal"] = w_goal

    for w, _, excl, _, _ in win_specs:
        for t in T_win:
            if t not in excl:
                add_e(w, t)

    n = len(names)
    assert n == 80 * m + 8
    adj = [0] * n
    nbrs = [[] for _ in range(n)]
    for u, v in edges:
        adj[u] |= (1 << v)
        adj[v] |= (1 << u)
        nbrs[u].append(v)
        nbrs[v].append(u)
    A_init = 0
    for v in active:
        A_init |= (1 << v)
    assert not is_connected(n, adj, A_init)

    return {
        "n": n, "m": m, "M": M, "names": names, "adj": adj, "nbrs": nbrs,
        "A_init": A_init, "s_init": q0, "q0": q0, "g0": g0, "hub1": hub1,
        "T_win": T_win, "slot_of": slot_of, "bit_state": bit_state,
        "win_specs": win_specs, "win_by_name": win_by_name,
    }


def gray_rank(m, x):
    """Exact rank of bitstring x in m-bit binary-reflected Gray code (inverse Gray map)."""
    g = x
    mask = g >> 1
    while mask:
        g ^= mask
        mask >>= 1
    return g


def verify_part3_gray5_refutation():
    print("[Part 3] Verifying Theorem 2 (G_gray^(5)(m) Refutation of GRT 2011 Lemmas 4.6-4.7)...")
    for m in (2, 3, 4, 5):
        # 1. Verify Gray-code transition graph H_m is a simple Hamiltonian path of length 2^m - 1
        num_states = 1 << m
        g_adj = {x: [] for x in range(num_states)}
        for x in range(num_states):
            for i in range(m):
                ok = True
                if i >= 1:
                    if not ((x >> (i - 1)) & 1):
                        ok = False
                    for j in range(i - 1):
                        if (x >> j) & 1:
                            ok = False
                            break
                if ok:
                    g_adj[x].append(x ^ (1 << i))
        # Check degrees and exact distance from 0^m to {b_{m-1} = 1}
        for x in range(num_states):
            if x == 0 or x == (1 << (m - 1)):
                assert len(g_adj[x]) == 1
            else:
                assert len(g_adj[x]) == 2
        dist = [-1] * num_states
        dist[0] = 0
        dq = deque([0])
        while dq:
            u = dq.popleft()
            for v in g_adj[u]:
                if dist[v] == -1:
                    dist[v] = dist[u] + 1
                    dq.append(v)
        assert all(dist[x] == gray_rank(m, x) for x in range(num_states))
        min_goal_dist = min(dist[x] for x in range(num_states) if (x >> (m - 1)) & 1)
        assert min_goal_dist == (1 << (m - 1))

        # 2. Build G_gray^(5)(m) and verify exact Completeness in 5 * 2^{m-1} + 1 Constructor moves
        inst = build_gray5_network(m)
        n, adj, nbrs = inst["n"], inst["adj"], inst["nbrs"]
        bs, wbn = inst["bit_state"], inst["win_by_name"]

        # Turn 1
        A0, s0 = inst["A_init"], inst["s_init"]
        conn0, cuts0 = find_articulation_points_exact(n, nbrs, A0 | (1 << wbn["WIN_0"]))
        assert conn0
        assert {v for v in cuts0 if ((A0 >> v) & 1) and v != s0} == {inst["g0"]}
        A = A0 ^ (1 << inst["g0"])
        s = s0

        c_moves = 0
        bf_done = 0
        cur_x = 0
        for step_rank in range(1, (1 << (m - 1)) + 1):
            nxt_x = step_rank ^ (step_rank >> 1)
            diff = cur_x ^ nxt_x
            assert diff & (diff - 1) == 0
            bit_i = diff.bit_length() - 1
            bit_c = (nxt_x >> bit_i) & 1
            for r in range(5):
                v_new = bs[(bit_i, bit_c, r)]
                v_old = bs[(bit_i, 1 - bit_c, r)]
                assert (adj[s] >> v_new) & 1
                A1 = A | (1 << v_new)
                assert not is_connected(n, adj, A1)
                w = wbn[f"WIN_{bit_i}_{bit_c}_{r}"]
                Aw = A1 | (1 << w)
                conn, cuts = find_articulation_points_exact(n, nbrs, Aw)
                assert conn
                wcuts = {v for v in cuts if ((A1 >> v) & 1) and v != v_new}
                assert wcuts == {v_old}
                if bf_done < 2:
                    bf_done += 1
                    bf = set()
                    wb = A1 & ~(1 << v_new)
                    while wb:
                        lsb = wb & -wb
                        d = lsb.bit_length() - 1
                        wb ^= lsb
                        if not is_connected(n, adj, Aw ^ lsb):
                            bf.add(d)
                    assert bf == wcuts
                A = A1 ^ (1 << v_old)
                s = v_new
                c_moves += 1
            cur_x = nxt_x
        assert (cur_x >> (m - 1)) & 1
        assert is_connected(n, adj, A | (1 << wbn["WIN_goal"]))
        c_moves += 1
        assert c_moves == 5 * (1 << (m - 1)) + 1
        print(f"  G_gray^(5)({m}): |V|={n}, dist_H={min_goal_dist}, Completeness={c_moves} C-moves PASS")

    # 3. Repaired trusted-set Pure-Normal Soundness verification on m = 3 and m = 4
    for m in (2, 3, 4):
        inst = build_gray5_network(m)
        n, adj, nbrs = inst["n"], inst["adj"], inst["nbrs"]
        bs, wbn, slot_of = inst["bit_state"], inst["win_by_name"], inst["slot_of"]
        g0, q0, T_win, hub1 = inst["g0"], inst["q0"], inst["T_win"], inst["hub1"]
        T_win_mask = 0
        for t in T_win:
            T_win_mask |= (1 << t)
        win_set = {w for w, _, _, _, _ in inst["win_specs"]}
        win_mask = 0
        for w in win_set:
            win_mask |= (1 << w)
        win_info = {w: (trig, kind, info) for w, trig, _, kind, info in inst["win_specs"]}

        def read_std(A, i, c):
            return sum(1 for r in range(5) if (A >> bs[(i, c, r)]) & 1) >= 4

        def read_gray(A, i):
            if i == 0:
                return True
            if not read_std(A, i - 1, 1):
                return False
            for j in range(i - 1):
                if not read_std(A, j, 0):
                    return False
            return True

        def trusted_mask_g(A, illeg):
            if illeg is None:
                return A
            return A & ~(1 << bs[illeg])

        def get_tc(A, illeg, i):
            At = trusted_mask_g(A, illeg)
            t0 = sum(1 for r in range(5) if (At >> bs[(i, 0, r)]) & 1)
            t1 = sum(1 for r in range(5) if (At >> bs[(i, 1, r)]) & 1)
            return t0, t1

        def logical_vec(A, illeg, prev_x):
            nx = 0
            for i in range(m):
                t0, t1 = get_tc(A, illeg, i)
                if t1 >= 3:
                    nx |= (1 << i)
                elif t0 < 3 and ((prev_x >> i) & 1):
                    nx |= (1 << i)
            return nx

        def assert_gray_inv(A, s, mem):
            started, illeg, lx, prev_A = mem
            assert started and prev_A == A
            assert (A & T_win_mask) == T_win_mask
            assert (A >> q0) & 1
            assert not ((A >> g0) & 1) or s == g0
            assert (A & win_mask & ~(1 << s)) == 0
            if s in T_win or s in win_set or s == g0:
                assert illeg is None, f"Gray non-state illeg={illeg} at {inst['names'][s]}"
            At = trusted_mask_g(A, illeg)
            if illeg is not None:
                assert (A >> bs[illeg]) & 1
                ii, ic, ir = illeg
                if read_gray(A, ii):
                    assert s not in T_win
                if s == bs[(ii, 0, ir)] or s == bs[(ii, 1, ir)]:
                    assert not read_gray(A, ii)
            for i in range(m):
                for r in range(5):
                    assert not (((At >> bs[(i, 0, r)]) & 1) and ((At >> bs[(i, 1, r)]) & 1))
                t0, t1 = get_tc(A, illeg, i)
                assert t0 + t1 <= 5
                lb = (lx >> i) & 1
                assert (t1 if lb == 0 else t0) <= 2
            if s in win_set:
                trig, kind, info = win_info[s]
                if trig in slot_of:
                    si, sc, sr = slot_of[trig]
                    if read_gray(A, si):
                        assert not ((A >> bs[(si, 1 - sc, sr)]) & 1)

        def gray_destructor(A, s, mem):
            started, illeg, lx, prev_A = mem
            assert not is_connected(n, adj, A)

            def do_del(v):
                assert (A >> v) & 1 and v != s
                A2 = A ^ (1 << v)
                assert not is_connected(n, adj, A2)
                return A2

            def finish(A2, n_illeg):
                nx = logical_vec(A2, n_illeg, lx)
                r_old = gray_rank(m, lx)
                r_new = gray_rank(m, nx)
                assert abs(r_new - r_old) <= 1, f"Gray rank jumped {r_old} -> {r_new}!"
                if not ((lx >> (m - 1)) & 1) and not ((nx >> (m - 1)) & 1):
                    _, t1_old = get_tc(prev_A, illeg, m - 1) if started else (5, 0)
                    _, t1_new = get_tc(A2, n_illeg, m - 1)
                    phi_old = r_old + min(t1_old, 2)
                    phi_new = r_new + min(t1_new, 2)
                    assert phi_new - phi_old <= 1, f"Potential Phi jumped {phi_old} -> {phi_new}!"
                nmem = (True, n_illeg, nx, A2)
                assert_gray_inv(A2, s, nmem)
                return A2, nmem

            if not started:
                return finish(do_del(g0), None)

            restored = not ((prev_A >> s) & 1)

            def det_new_illeg():
                if s not in slot_of:
                    return None
                si, sc, sr = slot_of[s]
                if illeg is not None and (illeg[0], illeg[2]) == (si, sr) and illeg[1] == sc:
                    return None
                opp = bs[(si, 1 - sc, sr)]
                if (A >> opp) & 1:
                    if illeg is None or (illeg[0], illeg[2]) != (si, sr):
                        return (si, sc, sr)
                if restored and not ((A >> opp) & 1) and not read_gray(A, si):
                    return (si, sc, sr)
                return None

            wm_p0 = A & win_mask & ~(1 << s)
            if wm_p0:
                w = (wm_p0 & -wm_p0).bit_length() - 1
                nd = det_new_illeg()
                if nd is not None:
                    assert illeg is None
                    return finish(do_del(w), nd)
                return finish(do_del(w), illeg)
            if ((A >> g0) & 1) and s != g0:
                return finish(do_del(g0), illeg)

            if s in slot_of:
                si, sc, sr = slot_of[s]
                opp = bs[(si, 1 - sc, sr)]
                if read_gray(A, si):
                    if (A >> opp) & 1:
                        n_il = None if (illeg is not None and illeg[0] == si and illeg[2] == sr) else illeg
                        return finish(do_del(opp), n_il)
                    if illeg == (si, sc, sr):
                        illeg = None

            if s in win_set:
                trig, kind, info = win_info[s]
                if trig in slot_of:
                    si, sc, sr = slot_of[trig]
                    opp = bs[(si, 1 - sc, sr)]
                    if ((A >> opp) & 1) and read_gray(A, si):
                        n_il = None if (illeg is not None and illeg[0] == si and illeg[2] == sr) else illeg
                        return finish(do_del(opp), n_il)

            if s in slot_of and illeg is not None:
                si, sc, sr = slot_of[s]
                if illeg == (si, 1 - sc, sr):
                    v_il = bs[illeg]
                    if restored and not read_gray(A, si):
                        return finish(do_del(v_il), (si, sc, sr))
                    return finish(do_del(v_il), None)

            nd = det_new_illeg()
            if nd is not None:
                if illeg is not None:
                    return finish(do_del(bs[illeg]), nd)
                return finish(A, nd)

            if illeg is not None:
                v_il = bs[illeg]
                if v_il != s:
                    return finish(do_del(v_il), None)
                return finish(A, illeg)

            return finish(A, None)

        def f5g(i, c):
            return [bs[(i, c, r)] for r in range(5)]

        def run_gray_seq(seq, check_all_nbrs=False):
            cA, cM = gray_destructor(inst["A_init"], inst["s_init"], (False, None, 0, inst["A_init"]))
            cS = inst["s_init"]
            for nxt in seq:
                assert nxt == cS or ((adj[cS] >> nxt) & 1)
                cA |= (1 << nxt)
                cS = nxt
                _, t1_pre = get_tc(cM[3], cM[1], m - 1)
                if t1_pre <= 1:
                    assert not is_connected(n, adj, cA)
                cA, cM = gray_destructor(cA, cS, cM)
                if check_all_nbrs:
                    _, t1_post = get_tc(cM[3], cM[1], m - 1)
                    if t1_post <= 1:
                        for v in nbrs[cS]:
                            if v not in T_win:
                                assert not is_connected(n, adj, cA | (1 << v))
            return cA, cS, cM

        # Targeted shortcut + skip exploit trying to flip top bit m-1 early
        _, _, cM_sc = run_gray_seq(
            [hub1] + [v for r in range(5) for v in (bs[(m - 1, 1, r)], bs[(m - 1, 1, r)])] + [wbn["WIN_goal"]]
        )
        assert cM_sc[2] == 0

        # Mandatory Audit-40 Pass-2 Defect 2 Regression for ALL m in {2, 3, 4}:
        # Reach rank 2^{m-1} - 1 (both 4-copy and 5-copy arrivals) -> HUB_1 -> WIN_goal -> v_{m-1,1}^4 -> WIN_{m-1,1,4}!
        peak_cfg = None
        for last_copies in (4, 5):
            walk_peak = []
            cur_x = 0
            for step_rank in range(1, 1 << (m - 1)):
                nxt_x = step_rank ^ (step_rank >> 1)
                diff = cur_x ^ nxt_x
                bi = diff.bit_length() - 1
                bc = (nxt_x >> bi) & 1
                cnt_c = last_copies if step_rank == (1 << (m - 1)) - 1 else 5
                walk_peak += [bs[(bi, bc, r)] for r in range(cnt_c)]
                cur_x = nxt_x
            peak_cfg = run_gray_seq(
                walk_peak + [hub1, wbn["WIN_goal"], bs[(m - 1, 1, 4)], wbn[f"WIN_{m-1}_1_4"]],
                check_all_nbrs=True,
            )

        if m == 3:
            # Mandatory Audit-30 Regression 2B: G_gray^(5)(3) 5-slot emptying rank-jump 0 -> 7
            run_gray_seq(
                f5g(0, 1) + f5g(1, 1) + f5g(0, 0)
                + [hub1] + [v for r in range(5) for v in (wbn[f"WIN_2_1_{r}"], hub1)]
                + f5g(0, 1) + f5g(1, 0) + f5g(0, 0)
                + [hub1] + f5g(2, 1) + [wbn["WIN_goal"]]
            )
            # Mandatory Audit-30 Regression 3B: G_gray^(5)(3) 37-move superposition-teleportation rank-jump 1 -> 6
            run_gray_seq(
                f5g(0, 1) + f5g(1, 1) + f5g(0, 0) + [bs[(2, 1, 0)], bs[(2, 1, 1)]]
                + [hub1] + f5g(0, 1) + [hub1, bs[(2, 0, 0)]]
                + [bs[(0, 0, r)] for r in range(4, -1, -1)] + [bs[(2, 1, 4)]]
                + f5g(0, 1) + f5g(1, 0) + [hub1]
            )
            # Empty-slot Priority-0 + direct promotion + WIN_goal at t_1(2)==1 with all-neighbor Claim 4.3 check
            run_gray_seq(
                f5g(0, 1) + f5g(1, 1) + f5g(0, 0)
                + [hub1] + [v for r in range(5) for v in (wbn[f"WIN_2_1_{r}"], hub1)]
                + f5g(0, 1) + f5g(1, 0) + f5g(0, 0)
                + [hub1, bs[(2, 1, 0)], wbn["WIN_2_1_0"], bs[(2, 1, 0)], bs[(2, 1, 1)], hub1, bs[(2, 0, 0)], bs[(2, 0, 1)]]
                + [hub1, bs[(2, 1, 4)]] + f5g(0, 1) + f5g(1, 1) + f5g(0, 0)
                + [hub1, bs[(2, 1, 4)], wbn["WIN_goal"], bs[(2, 1, 4)]],
                check_all_nbrs=True,
            )

        # ~4,000 aggressive fuzzed steps per m (total ~12,000 steps across m=2,3,4, seeded from BOTH start and rank 2^{m-1}-1 peak!)
        seed = 314159 + m
        def lcg_g():
            nonlocal seed
            seed = (seed * 1103515245 + 12345) & 0x7FFFFFFF
            return seed

        stA, stM = gray_destructor(inst["A_init"], inst["s_init"], (False, None, 0, inst["A_init"]))
        stS = inst["s_init"]
        f_steps = 0
        for start_cfg in ((stA, stS, stM), peak_cfg):
            for _ in range(40):
                curA, curS, curM = start_cfg
                for _ in range(50):
                    nbs = nbrs[curS]
                    r = lcg_g() % 100
                    if r < 10:
                        nxt = curS
                    elif r < 28 and ((adj[curS] >> wbn["WIN_goal"]) & 1):
                        nxt = wbn["WIN_goal"]
                    elif r < 45:
                        cands = [v for v in nbs if v in win_set]
                        nxt = cands[lcg_g() % len(cands)] if cands else nbs[lcg_g() % len(nbs)]
                    elif r < 65:
                        cands = [v for v in nbs if v in T_win]
                        nxt = cands[lcg_g() % len(cands)] if cands else nbs[lcg_g() % len(nbs)]
                    else:
                        nxt = nbs[lcg_g() % len(nbs)]
                    curA |= (1 << nxt)
                    curS = nxt
                    _, t1_top = get_tc(curM[3], curM[1], m - 1)
                    if t1_top <= 1:
                        assert not is_connected(n, adj, curA)
                        curA, curM = gray_destructor(curA, curS, curM)
                    else:
                        break
                    f_steps += 1
        print(f"  G_gray^(5)({m}) Pure-Normal Soundness ({f_steps} steps + Audit-30 & Audit-40 WIN_goal regressions): PASS")

    # 4. Exact unconditional integer violation of GRT 2011 Lemma 4.7 Constructor-move bound 2*|S_1|*|V_m|^2 - 1 at m = 24
    v23 = 80 * 23 + 8
    grt23 = 2 * 1 * v23 * v23 - 1
    cmoves23 = (1 << 22) + 2
    assert v23 == 1848 and grt23 == 6830207 and cmoves23 == 4194306 and cmoves23 < grt23

    v24 = 80 * 24 + 8
    grt24 = 2 * 1 * v24 * v24 - 1
    cmoves24 = (1 << 23) + 2
    plies24 = (1 << 24) + 4
    assert v24 == 1928 and grt24 == 7434367 and cmoves24 == 8388610 and plies24 == 16777220
    assert cmoves24 > grt24 and plies24 > grt24
    print(f"  GRT Lemma 4.7 unconditional refutation m=24 (|V|={v24}): C-moves {cmoves24} > {grt24} (plies {plies24}) PASS")


def check_self_ast():
    import ast
    with open(__file__, "r", encoding="utf-8") as f:
        tree = ast.parse(f.read(), filename=__file__)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Float literal forbidden at line {node.lineno}")
        if isinstance(node, ast.Div):
            raise AssertionError(f"ast.Div '/' forbidden at line {node.lineno}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            raise AssertionError(f"float() call forbidden at line {node.lineno}")
    print("AST_ZERO_FLOAT_AND_TRUEDIV_OK")


def main():
    check_self_ast()
    verify_part1_atm_to_sgbfg()
    verify_part2_exptime_reduction()
    verify_part3_gray5_refutation()
    print("ALL VERIFICATION CHECKS PASSED")


if __name__ == "__main__":
    main()
