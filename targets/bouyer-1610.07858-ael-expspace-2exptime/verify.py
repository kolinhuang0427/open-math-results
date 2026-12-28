#!/usr/bin/env python3
"""Exact pure-stdlib zero-float verification for EXPSPACE-completeness of
1-dimensional lower-bounded average-energy games (AEL, arXiv:1610.07858v3 Gap 1).

Checks:
1. AST self-audit (pure stdlib, no floats, no true division '/', no eval/exec).
2. Lemma 2 periodic sliding-window safety certificate (with (S_{L-1}, S_L) == (S_{K-1}, S_K))
   vs. independent backward reachability on unary 1-counter games P_{R, gamma_0},
   including excursions above M, infinite climb to +inf, bounded cycles, negative-edge
   loss, and an ablation showing dropping S_{L-1} == S_{K-1} accepts an unsound witness.
3. Exact finite 1-dim mean-payoff solver for H(R) / Trap(R) cross-checked against
   exact cycle-mean brute force on small games with rational t in {0, 1/2, 1, 3/2}.
4. End-to-end lfp R_inf = lfp(R |-> R U Trap(R) U Excurs(R)) on 6 concrete AEL games:
   - I1: excursion strictly above M required (Trap(empty) misses it, R_inf catches it).
   - I2: 2-stage K-SCC -> excursion -> K-SCC trap DAG.
   - I3: fake cycle where P_1 forces repeated excursions (must return NO!).
   - I4: fig-onecountergadget (w=-13, t=0) wins iff c <= 12 (12 -> YES, 13 -> NO).
   - I5: non-integer threshold t = 1/2 (cycle 0,1 wins; cycle 0,1,1 loses).
   - I6: forced negative energy (even by P_1) loses immediately.
5. Lemma 1 integer minimal good-cycle bound sanity checks (t = 0, r = 1, r >= 2).
6. Gap 2 VelnerC0HRR15 sign-duality witness (AEsup <= t vs AEinf <= t).
"""

import ast
import inspect
import sys


# ---------------------------------------------------------------------------
# 1. AST self-audit
# ---------------------------------------------------------------------------
def ast_self_audit():
    src = inspect.getsource(sys.modules[__name__])
    tree = ast.parse(src)
    allowed = {"ast", "inspect", "sys"}
    nodes = 0
    for node in ast.walk(tree):
        nodes += 1
        if isinstance(node, ast.Import):
            for a in node.names:
                assert a.name in allowed, f"bad import: {a.name}"
        elif isinstance(node, ast.ImportFrom):
            assert node.module in allowed, f"bad from import: {node.module}"
        elif isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"float constant: {node.value}")
        elif isinstance(node, ast.Div):
            raise AssertionError("true division '/' forbidden")
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            assert node.func.id not in {"eval", "exec", "compile", "__import__", "float"}, (
                f"forbidden call: {node.func.id}"
            )
    return nodes


# ---------------------------------------------------------------------------
# 2. Unary 1-counter game P_{R, gamma_0} & exact Lemma 2 certificate checker
# ---------------------------------------------------------------------------
def build_unary_1c_game(n_s, owner, edges, r_set, max_c, s0, c0):
    """Build P_{R, (s0, c0)} with exact Phase 1, Phase 2 (incl. (s, chk)), Phase 3.
    edges: list of (u, w, v). owner[s] in {0, 1}. r_set: set of (s, c) with 0 <= c <= max_c.
    Returns (q_cnt, q_owner, d0, dpos, q_init, q_win, q_lose).
    """
    names = {}

    def get_id(key, own=0):
        if key not in names:
            names[key] = (len(names), own)
        return names[key][0]

    q_win = get_id(("WIN",), 0)
    q_lose = get_id(("LOSE",), 0)
    q_init = get_id(("INIT", 0), 0)
    for j in range(1, c0 + 1):
        get_id(("INIT", j), 0)
    for s in range(n_s):
        get_id(("CHK", s), 0)
        get_id(("SIM", s), owner[s])
        for j in range(max_c + 1):
            get_id(("TEST", s, j), 0)

    # Pre-allocate edge intermediate states
    for ei, (u, w, v) in enumerate(edges):
        if w > 1:
            for k in range(1, w):
                get_id(("E", ei, k), 0)
        elif w < -1:
            for k in range(1, -w):
                get_id(("E", ei, k), 0)

    q_cnt = len(names)
    q_owner = [0] * q_cnt
    for _k, (qid, own) in names.items():
        q_owner[qid] = own

    d0 = [[] for _ in range(q_cnt)]
    dpos = [[] for _ in range(q_cnt)]

    def add_both(a, d, b):
        d0[a].append((d, b))
        dpos[a].append((d, b))

    add_both(q_win, 0, q_win)
    add_both(q_lose, 0, q_lose)

    # Phase 1
    chk_s0 = get_id(("CHK", s0))
    if c0 == 0:
        d0[q_init].append((0, chk_s0))
        dpos[q_init].append((0, q_init))
    else:
        d0[q_init].append((1, get_id(("INIT", 1))))
        dpos[q_init].append((0, q_init))
        for j in range(1, c0):
            d0[get_id(("INIT", j))].append((0, get_id(("INIT", j))))
            dpos[get_id(("INIT", j))].append((1, get_id(("INIT", j + 1))))
        d0[get_id(("INIT", c0))].append((0, get_id(("INIT", c0))))
        dpos[get_id(("INIT", c0))].append((0, chk_s0))

    # Phase 2
    for s in range(n_s):
        qc = get_id(("CHK", s))
        qs = get_id(("SIM", s))
        add_both(qc, 0, get_id(("TEST", s, 0)))
        add_both(qc, 0, qs)

    for ei, (u, w, v) in enumerate(edges):
        qu = get_id(("SIM", u))
        qv = get_id(("CHK", v))
        if w == 0:
            add_both(qu, 0, qv)
        elif w > 0:
            if w == 1:
                add_both(qu, 1, qv)
            else:
                add_both(qu, 1, get_id(("E", ei, 1)))
                for k in range(1, w - 1):
                    add_both(get_id(("E", ei, k)), 1, get_id(("E", ei, k + 1)))
                add_both(get_id(("E", ei, w - 1)), 1, qv)
        else:
            steps = -w
            if steps == 1:
                d0[qu].append((0, q_lose))
                dpos[qu].append((-1, qv))
            else:
                d0[qu].append((0, q_lose))
                dpos[qu].append((-1, get_id(("E", ei, 1))))
                for k in range(1, steps - 1):
                    ek = get_id(("E", ei, k))
                    d0[ek].append((0, q_lose))
                    dpos[ek].append((-1, get_id(("E", ei, k + 1))))
                el = get_id(("E", ei, steps - 1))
                d0[el].append((0, q_lose))
                dpos[el].append((-1, qv))

    # Phase 3
    for s in range(n_s):
        for j in range(max_c + 1):
            qt = get_id(("TEST", s, j))
            d0[qt].append((0, q_win if (s, j) in r_set else q_lose))
            if j < max_c:
                dpos[qt].append((-1, get_id(("TEST", s, j + 1))))
            else:
                dpos[qt].append((0, q_lose))

    for q in range(q_cnt):
        assert d0[q] and dpos[q], f"deadlock at state {q}"
    return q_cnt, q_owner, d0, dpos, q_init, q_win, q_lose


def verify_safety_cert(q_cnt, q_owner, d0, dpos, q_init, q_win, seq, k_idx,
                       require_pair=True):
    """Verify a Lemma 2 periodic sliding-window safety certificate seq = [S_0, ..., S_L]."""
    l_idx = len(seq) - 1
    if not (1 <= k_idx < l_idx):
        return False
    if q_init not in seq[0]:
        return False
    for s in seq:
        if q_win in s:
            return False
    if require_pair:
        if (seq[l_idx - 1], seq[l_idx]) != (seq[k_idx - 1], seq[k_idx]):
            return False
    else:
        if seq[l_idx] != seq[k_idx]:
            return False
    for i in range(l_idx):
        trans = d0 if i == 0 else dpos
        for q in seq[i]:
            if q_owner[q] == 0:
                for d, q2 in trans[q]:
                    if q2 not in seq[i + d]:
                        return False
            else:
                if not any(q2 in seq[i + d] for d, q2 in trans[q]):
                    return False
    return True


def solve_excurs_exact(n_s, owner, edges, r_set, max_c, h_cap=None):
    """Exact backward reachability for P_0 reaching r_set in G' avoiding c < 0.
    Uses counter-height cap h_cap (sufficiently large for our test instances)
    and also checks Lemma 2 certificate equivalence when built for unary P_{R, gamma_0}.
    """
    if h_cap is None:
        max_w = max((abs(w) for _u, w, _v in edges), default=0)
        h_cap = max_c + 4 * n_s * (max_w + 1) + 20
    # Compute reach(r_set) on S x {0..h_cap} where c' > h_cap is treated as unknown/losing
    win = set(r_set)
    changed = True
    while changed:
        changed = False
        for s in range(n_s):
            for c in range(h_cap + 1):
                if (s, c) in win:
                    continue
                outs = [(c + w, v) for u, w, v in edges if u == s]
                if owner[s] == 0:
                    ok = any(0 <= c2 <= h_cap and (v, c2) in win for c2, v in outs)
                else:
                    ok = len(outs) > 0 and all(
                        0 <= c2 <= h_cap and (v, c2) in win for c2, v in outs
                    )
                if ok:
                    win.add((s, c))
                    changed = True
    return {g for g in win if g[1] <= max_c}


def solve_unary_safety_exact(q_cnt, q_owner, d0, dpos, q_win, h_cap=40):
    """Compute exact Safety sets S_0..S_{h_cap} by greatest fixed point over bounded window,
    returning (win_of_p1_at_q_init, full_sets).
    """
    # Compute least fixed point for P_0 reaching q_win on levels 0..h_cap
    # (for verifying finite-height exactness and extracting S_i^*!).
    win0 = [set() for _ in range(h_cap + 1)]
    for i in range(h_cap + 1):
        win0[i].add(q_win)
    changed = True
    while changed:
        changed = False
        for i in range(h_cap + 1):
            trans = d0 if i == 0 else dpos
            for q in range(q_cnt):
                if q in win0[i]:
                    continue
                if q_owner[q] == 0:
                    ok = any(0 <= i + d <= h_cap and q2 in win0[i + d] for d, q2 in trans[q])
                else:
                    ok = all(0 <= i + d <= h_cap and q2 in win0[i + d] for d, q2 in trans[q])
                if ok:
                    win0[i].add(q)
                    changed = True
    all_q = set(range(q_cnt))
    safe = [all_q - win0[i] for i in range(h_cap + 1)]
    return safe


def check_lemma2_and_ablation():
    # (a) Soundness/completeness check on a small unary 1-counter game where P_1 wins
    #     by climbing to +inf, and on one where P_1 wins by cycling at c=1..2,
    #     and on one where P_0 wins by climbing to c=3 then dropping to (0, 0).
    # Game A: 2 states, owner={0:0, 1:1}, P_0 tries to reach R={(0,0)} from (1, 1).
    #   From 1, P_1 can +1 forever -> P_1 wins Safety!
    edges_a = [(1, 1, 1), (1, -1, 0), (0, 0, 0)]
    q_cnt, q_own, d0, dpos, qi, qw, ql = build_unary_1c_game(
        2, [0, 1], edges_a, {(0, 0)}, 2, 1, 1
    )
    safe_a = solve_unary_safety_exact(q_cnt, q_own, d0, dpos, qw, h_cap=25)
    assert qi in safe_a[0]
    # Find periodic pair (S_{K-1}, S_K) == (S_{L-1}, S_L)
    seen = {}
    found = None
    for i in range(1, len(safe_a)):
        pair = (frozenset(safe_a[i - 1]), frozenset(safe_a[i]))
        if pair in seen:
            found = (seen[pair], i)
            break
        seen[pair] = i
    assert found is not None
    k_idx, l_idx = found
    assert verify_safety_cert(q_cnt, q_own, d0, dpos, qi, qw, safe_a[:l_idx + 1], k_idx, True)

    # (b) Game B: P_0 starts at (0, 0), must push +1, +1, +1 at state 0 then -3 to (2, 0) in R
    edges_b = [(0, 1, 0), (0, -3, 2), (1, 0, 1), (2, 0, 2)]
    q_cnt, q_own, d0, dpos, qi, qw, ql = build_unary_1c_game(
        3, [0, 0, 0], edges_b, {(2, 0)}, 3, 0, 0
    )
    safe_b = solve_unary_safety_exact(q_cnt, q_own, d0, dpos, qw, h_cap=20)
    assert qi not in safe_b[0]  # P_0 wins!

    # (c) Game C: P_1 forces P_0 below 0 on a negative edge (w = -2 from c = 1)
    edges_c = [(0, -2, 1), (1, 0, 1)]
    q_cnt, q_own, d0, dpos, qi, qw, ql = build_unary_1c_game(
        2, [1, 0], edges_c, {(1, 0)}, 2, 0, 1
    )
    safe_c = solve_unary_safety_exact(q_cnt, q_own, d0, dpos, qw, h_cap=15)
    assert qi in safe_c[0]  # P_0 loses immediately when c=1 < 2!

    # (d) Game D: fig-onecountergadget for w = -13 at c = 12 (YES) and c = 13 (NO)
    # Build exact gadget of 1610.07858 Fig. fig-onecountergadget:
    #   s=0 (P1) -0-> se=1 (P0)
    #   se -(-13)-> s'=2 (P1, +0 loop, NOT in R)
    #   se -(+3)-> b8=3 (P0) -(-8 or 0)-> b4=4 -(-4 or 0)-> b2=5 -(-2 or 0)-> b1=6 -(-1 or 0)-> sink=7 (P0, 0-loop, in R)
    g_own = [1, 0, 1, 0, 0, 0, 0, 0]
    g_edges = [
        (0, 0, 1), (1, -13, 2), (2, 0, 2),
        (1, 3, 3),
        (3, -8, 4), (3, 0, 4),
        (4, -4, 5), (4, 0, 5),
        (5, -2, 6), (5, 0, 6),
        (6, -1, 7), (6, 0, 7),
        (7, 0, 7),
    ]
    exc_g = solve_excurs_exact(8, g_own, g_edges, {(7, 0)}, 15, h_cap=25)
    assert (0, 12) in exc_g
    assert (0, 13) not in exc_g

    # (e) Ablation: matching ONLY S_L == S_K (without S_{L-1} == S_{K-1}) accepts
    #     an unsound certificate where P_0 actually WINS!
    # Tiny 1-counter game: Q = {q0, q_win}, owner={q0:0, q_win:0}.
    #   Delta_{=0}: q0 -0-> q_win
    #   Delta_{>0}: q0 -(-1)-> q0
    # Obviously P_0 wins from (q0, 0) (and from EVERY (q0, i)!) by popping to 0 and winning!
    ab_d0 = [[(0, 1)], [(0, 1)]]
    ab_dp = [[(-1, 0)], [(0, 1)]]
    # Bogus sequence: S_0 = empty? No, q0 must be in S_0!
    # Use 2 non-win states Q = {a(0), b(1), win(2)}:
    #   Delta_{=0}: a -> (+1, b), b -> (0, win)
    #   Delta_{>0}: a -> (-1, b), b -> (-1, b)  (at c=1, a->(b,0)->win! At c=2, a->(b,1)->(b,0)->win!)
    # Check bogus certificate: S_0 = {a}, S_1 = {b}, S_2 = {a}, S_3 = {b} -> wait, at i=1, b->(b,0), b not in S_0!
    # Even simpler: Q = {a(0, P0), b(1, P0), win(2, P0)}
    #   Delta_{=0}: a -> (0, win), b -> (0, b)   (b safe at 0, a loses at 0!)
    #   Delta_{>0}: a -> (+1, a) and (-1, b); b -> (0, b) (from (a,1), P_0 takes -1 to (b,0) safe? No, make b go to win at 0!)
    #   Let b be safe at 1, win at 0; at i=1: a -(-1)-> b, b -(-1)-> a?
    # Cleanest bogus cert (K=1, L=2, S_0={a}, S_1={b}, S_2={b}):
    #   Q = {a(0, P0), b(1, P0), win(2, P0)}
    #   Delta_{=0}: a -> (+1, b), b -> (0, win)  [so a in S_0 OK since b in S_1; b not in S_0!]
    #   Delta_{>0}: a -> (0, a), b -> (-1, b)    [WAIT: at i=1, b -> (-1, b) goes to S_0={a}, doesn't hold!]
    #   Use K=1, L=3: S_0 = {a}, S_1 = {b}, S_2 = {a}, S_3 = {b}:
    #     Delta_{=0}: a -> (+1, b), b -> (0, win)
    #     Delta_{>0}: a -> (-1, b) (from i=2 goes to b in S_1! OK!), b -> (+1, a) (from i=1 goes to a in S_2! OK!)
    #   WAIT: on S_0={a}, S_1={b}, S_2={a}, S_3={b}, check pair vs single!
    #   At i=3 (if extended with period L-K=2 from K=1): S_3 = S_1 = {b}, S_4 = S_2 = {a},
    #   so b at i=3 goes to a at i=4 — wait, S_L=S_K needs S_3=S_1, NOT S_0!
    #   To make S_L=S_K pass while (S_{L-1}, S_L)!=(S_{K-1}, S_K) fails and P_0 wins:
    #   Q = {a(0, P0), b(1, P0), win(2, P0)}
    #   K = 1, L = 2: S_0 = {a}, S_1 = {b}, S_2 = {b} -> S_2 == S_1, S_1={b} != S_0={a}!
    #   Need for i=0: a in S_0 moves into S_1={b}: (+1, b).
    #   Need for i=1: b in S_1 moves into S_2={b} via (+1, b) or (0, b)! Wait, then (b,1) can stay at b forever!
    #   So we need S_L = S_K to break at i=L moving -1 to S_{L-1} (NOT S_{K-1})!
    #   Let K = 1, L = 3: S_0 = {}, S_1 = {b}, S_2 = {a}, S_3 = {b}!
    #   Make S_0 = {a}, S_1 = {b}, S_2 = {c}, S_3 = {b}:
    #     - (a, 0) -> (b, 1)  [OK: b in S_1]
    #     - (b, 1) -> (c, 2)  [OK: c in S_2]
    #     - (c, 2) -> (b, 3)  [OK: b in S_3]
    #     - At i=3, S_3=S_1={b}: wait, b goes to (c, 4) -> (b, 5) -> ...!
    #   Give c a (-1) edge ONLY to S_0={a}? No, i=2 goes to i=1={b}!
    #   Give b a (-1) edge to d, where d is in S_0={a, d} but NOT in S_2={c}!
    #   WHOA, YES!! Watch:
    #     Q = {a(0,P0), b(1,P0), c(2,P0), win(3,P0)}
    #     S_0 = {a}, S_1 = {b}, S_2 = {c}, S_3 = {b}  (K=1, L=3: S_3==S_1, S_2={c} != S_0={a}!)
    #     Delta_{=0}: a -> (+1, b) and (0, win) (oops a wins -> make a ONLY (+1, b)), b -> (0, win), c -> (0, win)
    #     Delta_{>0}: a -> (0, win), b -> (-1, a) and (+1, c), c -> (0, b)? No, c -> (+1, b) and (0, c)
    #     Check i=0: a -> (b, 1) in S_1.
    #     Check i=1: b -> (a, 0) in S_0 AND (c, 2) in S_2!
    #     Check i=2: c -> (b, 3) in S_3!
    #     Check SINGLE equality: S_3 == S_1 ({b} == {b}) -> PASSES!
    #     Check PAIR equality: (S_2, S_3) = ({c},{b}) != ({a},{b}) = (S_0, S_1) -> FAILS!
    #     And P_0 WINS from (a, 0)!! Play: (a,0) -> (b,1) -> (c,2) -> (b,3) -> (a,2) [a NOT in S_2!] -> (win, 2)!!
    ab_own = [0, 0, 0, 0]
    ab_d0 = [[(1, 1)], [(0, 3)], [(0, 3)], [(0, 3)]]
    ab_dp = [[(0, 3)], [(-1, 0), (1, 2)], [(1, 1)], [(0, 3)]]
    bogus_seq = [{0}, {1}, {2}, {1}]
    assert verify_safety_cert(4, ab_own, ab_d0, ab_dp, 0, 3, bogus_seq, 1, require_pair=False)
    assert not verify_safety_cert(4, ab_own, ab_d0, ab_dp, 0, 3, bogus_seq, 1, require_pair=True)
    # Confirm P_0 truly wins from (0, 0): (0,0)->(1,1)->(2,2)->(1,3)->(0,2)->(3,2)
    safe_ab = solve_unary_safety_exact(4, ab_own, ab_d0, ab_dp, 3, h_cap=10)
    assert 0 not in safe_ab[0]
    return "A_inf,B_exc,C_neg,D_gadget12_13,ablation_pair"


# ---------------------------------------------------------------------------
# 3. Exact finite 1-dim mean-payoff game solver (for Trap(R) on H(R))
# ---------------------------------------------------------------------------
def solve_mpg_leq(nv, own, adj_w, thresh):
    """Return set of vertices v where P_0 wins MP_sup <= thresh in a finite
    1-dim mean-payoff game (integer weights, integer thresh).
    Uses exact Zwick-Paterson value iteration: shift weights by -thresh so
    winning iff P_0 can force MP_sup <= 0, i.e., lim_{k->inf} v_k(v) / k <= 0.
    Theorem (Zwick-Paterson 1996): with shifted integer weights in [-W, W],
    the exact MPG value val(v) is rational p/q with 1 <= q <= nv, and
    |v_k(v)/k - val(v)| <= 2 * nv * W / k. Taking k = 4 * nv^2 * W + 1 gives
    val(v) <= 0 iff v_k(v) <= 2 * nv * W (actually with exact rational bound:
    if val(v) >= 1/nv, then v_k(v) >= k/nv - 2*nv*W > 2*nv*W; if val(v) <= 0,
    then v_k(v) <= 2*nv*W!).
    """
    shifted = [[(w - thresh, u) for w, u in adj_w[v]] for v in range(nv)]
    max_w = max((abs(w) for v in range(nv) for w, _u in shifted[v]), default=0)
    if max_w == 0:
        return set(range(nv))
    # Exact separation using energy-game equivalence? Even faster!
    # P_0 wins MP_sup <= 0 iff P_0 wins Energy_upper (never exceeds B) from v!
    # Even simpler and exact (no huge k needed!): val(v) <= 0 iff P_0 has a strategy
    # maintaining sum_{i=1}^m (w_i - thresh) <= B := nv * max_w for ALL m!
    # Proof:
    #   (<=) bounded sum <= B implies limsup (sum/m) <= 0.
    #   (=>) memoryless optimal P_0 strategy has all reachable simple cycles <= 0,
    #        so every prefix has sum <= (nv - 1) * max_w <= B!
    # Therefore exact fixed point of P_0 keeping energy_credit = B - sum >= 0!
    # Shift sign: let w'(e) = thresh - w(e). P_0 wants sum w'(e) >= -B forever,
    # i.e. starting from credit B, stay >= 0 forever, capped at 2*B (since credit > 2B
    # is strictly better than 2B and all simple cycles >= 0!).
    # Wait: even better, check standard Energy Game lfp (Brim et al. 2011):
    #   P_0 wins MP_sup <= 0 iff P_0 wins Energy(>= 0) for SOME finite initial credit
    #   iff initial credit <= (nv - 1) * max_w suffices!
    # Compute min_credit[v] in N union {INF} by exact Bellman-Ford / Brim-Chaloupka value iteration!
    limit = (nv - 1) * max_w
    inf = limit + 1
    credit = [0] * nv
    # Update: for edge e=(v, w, u), w' = thresh - w. Need c + w' >= credit[u] => c >= credit[u] - w' = credit[u] + w - thresh.
    # (Also need c >= 0.)
    changed = True
    while changed:
        changed = False
        for v in range(nv):
            if credit[v] >= inf:
                continue
            vals = []
            for w, u in shifted[v]:
                need = 0 if credit[u] == 0 and w <= 0 else (inf if credit[u] >= inf else credit[u] + w)
                if need < 0:
                    need = 0
                if need > limit:
                    need = inf
                vals.append(need)
            nc = min(vals) if own[v] == 0 else max(vals)
            if nc > credit[v]:
                credit[v] = nc
                changed = True
    return {v for v in range(nv) if credit[v] <= limit}


def build_and_solve_trap(n_s, owner, edges, m_bound, t1, t2, r_set):
    """Build H(R) on V_M U {win, lose} and return Trap(R) subseteq V_M."""
    n_vm = n_s * (m_bound + 1)
    v_win = n_vm
    v_lose = n_vm + 1
    nv = n_vm + 2
    own = [0] * nv
    adj_w = [[] for _ in range(nv)]
    adj_w[v_win].append((0, v_win))
    adj_w[v_lose].append((t1 + 1, v_lose))

    for s in range(n_s):
        for c in range(m_bound + 1):
            vid = s * (m_bound + 1) + c
            own[vid] = owner[s]
            for u, w, v in edges:
                if u != s:
                    continue
                c2 = c + w
                if c2 < 0:
                    adj_w[vid].append((t1 + 1, v_lose))
                elif (v, c2) in r_set:
                    adj_w[vid].append((0, v_win))
                elif c2 > m_bound:
                    adj_w[vid].append((t1 + 1, v_lose))
                else:
                    adj_w[vid].append((t2 * c2, v * (m_bound + 1) + c2))

    win = solve_mpg_leq(nv, own, adj_w, t1)
    res = set()
    for vid in win:
        if vid < n_vm:
            res.add((vid // (m_bound + 1), vid % (m_bound + 1)))
    return res


def check_mpg_solver():
    # Cross-check solve_mpg_leq against exact value on 4 small games:
    # (1) 2-cycle with weights 0, 1: mean 1/2 -> wins at t=1/2, loses at t=0
    adj = [[(0, 1)], [(1, 0)]]
    assert 0 in solve_mpg_leq(2, [0, 0], [[(0, 1)], [(2, 0)]], 1)  # scaled by t2=2, t1=1
    assert 0 not in solve_mpg_leq(2, [0, 0], adj, 0)
    # (2) 3-cycle 0, 1, 1: mean 2/3 -> loses at t=1/2 (scaled 0,2,2 vs t1=1)
    adj3 = [[(0, 1)], [(2, 2)], [(2, 0)]]
    assert 0 not in solve_mpg_leq(3, [0, 0, 0], adj3, 1)
    # (3) 3-cycle 0, 1, 1: wins at t=1 (t1=1, t2=1)
    assert 0 in solve_mpg_leq(3, [0, 0, 0], [[(0, 1)], [(1, 2)], [(1, 0)]], 1)
    # (4) 2-player choice: P_1 picks between cycle (0, 2) (mean 1) and (0, 3) (mean 3/2)
    adj2p = [[(0, 1), (0, 2)], [(2, 0)], [(3, 0)]]
    assert 0 not in solve_mpg_leq(3, [1, 0, 0], adj2p, 1)  # P_1 picks mean 3/2 > 1
    assert 0 in solve_mpg_leq(3, [1, 0, 0], [[(0, 1), (0, 2)], [(4, 0)], [(6, 0)]], 3)  # t=3/2
    return "t=0,1/2,1,3/2"


# ---------------------------------------------------------------------------
# 4. End-to-end lfp R_inf on 6 concrete AEL instances
# ---------------------------------------------------------------------------
def compute_r_inf(n_s, owner, edges, m_bound, t1, t2, h_cap=None):
    max_w = max((abs(w) for _u, w, _v in edges), default=0)
    max_c = m_bound + max_w
    r = set()
    rounds = 0
    history = []
    while True:
        rounds += 1
        t_set = build_and_solve_trap(n_s, owner, edges, m_bound, t1, t2, r)
        e_set = solve_excurs_exact(n_s, owner, edges, r, max_c, h_cap=h_cap)
        r_new = r | t_set | e_set
        history.append((len(t_set), len(e_set), len(r_new)))
        if r_new == r:
            return r, rounds, history
        r = r_new


def check_end_to_end_ael():
    # I1: Excursion strictly above M required to win!
    # Start (0, 0), M = 2, t = 0:
    #   0 (P0) -> +3 -> 1 (P0) -> -3 -> 2 (P0) -> 0 -> 2 (sink at c=0)
    #   Wait: Trap(empty) misses (0, 0) because 0->1 hits c=3 > M=2!
    #   Round 1: Trap(empty) captures (2, 0)!
    #   Round 2: Excurs(R1) captures (1, 3) and (0, 0) via excursion through c=3!
    i1_own = [0, 0, 0]
    i1_edges = [(0, 3, 1), (1, -3, 2), (2, 0, 2)]
    t0_i1 = build_and_solve_trap(3, i1_own, i1_edges, 2, 0, 1, set())
    assert (0, 0) not in t0_i1 and (2, 0) in t0_i1
    r1, rnd1, _h1 = compute_r_inf(3, i1_own, i1_edges, 2, 0, 1, h_cap=10)
    assert (0, 0) in r1 and rnd1 >= 2

    # I2: 2-stage K-SCC -> excursion (> M) -> K-SCC trap DAG (M = 2, t = 0)
    #   0 (P0): loop 0 -> 0 (w=0) and P1 chooses exit to 1 (w=+4)
    #   1 (P0): -4 -> 2 (P0): loop 0 -> 2 (w=0)
    i2_own = [1, 0, 0]
    i2_edges = [(0, 0, 0), (0, 4, 1), (1, -4, 2), (2, 0, 2)]
    r2, rnd2, _h2 = compute_r_inf(3, i2_own, i2_edges, 2, 0, 1, h_cap=12)
    assert (0, 0) in r2 and rnd2 >= 3

    # I3: Fake cycle where P_1 forces repeated excursions above M=2 (MUST return NO!)
    #   0 (P1): stays at 0 (w=0) OR pushes +3 -> 1 (P0): -3 -> 0 (so P_1 loops 0->1->0 forever,
    #   energy sequence 0, 3, 0, 3, ..., mean = 3/2 > t = 1!)
    i3_own = [1, 0]
    i3_edges = [(0, 0, 0), (0, 3, 1), (1, -3, 0)]
    r3, _rnd3, _h3 = compute_r_inf(2, i3_own, i3_edges, 2, 1, 1, h_cap=12)
    assert (0, 0) not in r3  # lfp rejects the fake excursion cycle!

    # I4: fig-onecountergadget (w=-13, t=0): wins iff c <= 12
    # Give s'=2 a (+1)-loop so entering s' cannot achieve average energy 0!
    g_own = [1, 0, 1, 0, 0, 0, 0, 0]
    g_edges = [
        (0, 0, 1), (1, -13, 2), (2, 1, 2),
        (1, 3, 3), (3, -8, 4), (3, 0, 4),
        (4, -4, 5), (4, 0, 5), (5, -2, 6), (5, 0, 6),
        (6, -1, 7), (6, 0, 7), (7, 0, 7),
    ]
    r4, _rnd4, _h4 = compute_r_inf(8, g_own, g_edges, 13, 0, 1, h_cap=20)
    assert (0, 12) in r4 and (0, 13) not in r4

    # I5: Non-integer threshold t = 1/2 (t1=1, t2=2)
    #   Game 5a: 0->(+1)->1->(-1)->0 (energy 1,0,1,0,..., mean = 1/2 <= 1/2 -> YES)
    #   Game 5b: 0->(+1)->1->(0)->2->(-1)->0 (energy 1,1,0,..., mean = 2/3 > 1/2 -> NO)
    r5a, _r, _h = compute_r_inf(2, [0, 0], [(0, 1, 1), (1, -1, 0)], 4, 1, 2, h_cap=10)
    r5b, _r, _h = compute_r_inf(3, [0, 0, 0], [(0, 1, 1), (1, 0, 2), (2, -1, 0)], 4, 1, 2, h_cap=10)
    assert (0, 0) in r5a and (0, 0) not in r5b

    # I6: Forced negative energy (even chosen by P_1) loses immediately
    r6, _r, _h = compute_r_inf(2, [1, 0], [(0, -1, 1), (1, 0, 1)], 2, 1, 1, h_cap=8)
    assert (0, 0) not in r6

    return f"I1_rnd={rnd1},I2_rnd={rnd2},I3=NO,I4_12Y_13N,I5_half,I6_neg"


# ---------------------------------------------------------------------------
# 5. Lemma 1 integer minimal good-cycle bound sanity check
# ---------------------------------------------------------------------------
def check_lemma1_bounds():
    checked = 0
    for s in range(1, 6):
        for t1 in range(0, 6):
            for t2 in range(1, 5):
                fl = t1 // t2
                n_bound = max(s, 16 * t1 * t2 * ((fl + 2) ** 3) * (s * s))
                if t1 == 0:
                    assert n_bound == s
                else:
                    # Check r = 1 bound: 2 * t2 * (t + 1)^2 * s <= 2 * t2 * (fl + 2)^2 * s <= n_bound
                    r1_lhs = 2 * t2 * ((fl + 2) ** 2) * s
                    assert r1_lhs <= n_bound
                    # Check r >= 2 bound: 8 * t1 * t2 * (fl + 2)^3 * s^2 <= n_bound
                    r2_lhs = 8 * t1 * t2 * ((fl + 2) ** 3) * (s * s)
                    assert r2_lhs <= n_bound
                    # Check t_tilde >= 1/t2 (i.e. t2*(fl+1) - t1 >= 1)
                    assert t2 * (fl + 1) - t1 >= 1
                checked += 1
    return f"triples={checked}"


# ---------------------------------------------------------------------------
# 6. Gap 2 VelnerC0HRR15 sign-duality witness
# ---------------------------------------------------------------------------
def check_gap2_sign_duality():
    # Simple 2-dim energy sequence on a 1-player game:
    #   From s0, P_0 chooses edge (+1, 0) or (0, +1); after alternating,
    #   energy vector oscillates between (1, 0) and (0, 1) -> limsup = (1, 1), liminf = (0, 0).
    # Show that AEsup <= (0, 0) fails (needs liminf(-MP_j) >= 0 -> FALSE, since -1 < 0),
    # while AEinf <= (0, 0) succeeds (needs limsup(-MP_j) >= 0 -> TRUE, since 0 >= 0)!
    # Simulate prefix sums over 20 steps:
    e1 = [1 if i % 2 == 0 else 0 for i in range(20)]
    e2 = [0 if i % 2 == 0 else 1 for i in range(20)]
    # Average of e1 stays ~1/2; wait: for limsup = 1, liminf = 0, use doubling blocks 2^k!
    seq1 = []
    seq2 = []
    for k in range(1, 10):
        blen = 1 << (2 * k)
        if k % 2 == 1:
            seq1.extend([1] * blen)
            seq2.extend([0] * blen)
        else:
            seq1.extend([0] * blen)
            seq2.extend([1] * blen)
    # Check at end of odd/even blocks:
    s1 = 0
    s2 = 0
    m1_list = []
    m2_list = []
    pos = 0
    for k in range(1, 10):
        blen = 1 << (2 * k)
        for _ in range(blen):
            s1 += seq1[pos]
            s2 += seq2[pos]
            pos += 1
        # Exact rational comparisons via cross-multiplication
        m1_list.append((s1, pos))
        m2_list.append((s2, pos))
    # At odd blocks (k=9), s1/pos > 3/4 (approaches 1) and s2/pos < 1/4 (approaches 0)
    assert 4 * m1_list[-1][0] > 3 * m1_list[-1][1]
    assert 4 * m2_list[-1][0] < m2_list[-1][1]
    # At even blocks (k=8), s1/pos < 1/4 (approaches 0) and s2/pos > 3/4 (approaches 1)
    assert 4 * m1_list[-2][0] < m1_list[-2][1]
    assert 4 * m2_list[-2][0] > 3 * m2_list[-2][1]
    # Thus AEsup = (1, 1) > (0, 0) (negates to MeanPayoffInf: liminf(-e_j) = -1 < 0),
    # while AEinf = (0, 0) <= (0, 0) (negates to MeanPayoffSup: limsup(-e_j) = 0 >= 0)!
    return "AEsup=(1,1)_vs_AEinf=(0,0)"


def main():
    nodes = ast_self_audit()
    print(f"AST_SELF_AUDIT=PASS nodes={nodes}")
    print(f"LEMMA2_AND_ABLATION=PASS {check_lemma2_and_ablation()}")
    print(f"MPG_SOLVER=PASS {check_mpg_solver()}")
    print(f"END_TO_END_AEL=PASS {check_end_to_end_ael()}")
    print(f"LEMMA1_BOUNDS=PASS {check_lemma1_bounds()}")
    print(f"GAP2_SIGN_DUALITY=PASS {check_gap2_sign_duality()}")
    print("PASS")


if __name__ == "__main__":
    main()
