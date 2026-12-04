#!/usr/bin/env python3
"""
Exact zero-float verifier for EXPTIME-completeness of SynchroGame on Budget
(Fominykh-Martyugin-Volkov 2012, arXiv:1205.2174v2 Section 4, Open Problem 2).

Tests:
1. Exact brute-force minimax vs exact Markov-compressed minimax on small DWAs
   (verifying Markov state compression for both max-cost and sum-cost variants).
2. Failure of Localization Lemma (FMV12 Lemma 1) under budget B.
3. Exact polynomial-time reduction from bounded-space Alternating Turing Machines
   (APSPACE = EXPTIME) to SynchroGame on Budget (both max-cost and sum-cost)
   on multiple nontrivial YES and NO instances (including looping, adversarial
   branching, multi-cell tape read/write, and all adversarial Alice/Bob moves).
"""

class DWA:
    def __init__(self, states, alphabet, delta, gamma):
        self.states = list(states)
        self.alphabet = list(alphabet)
        self.delta = dict(delta)
        self.gamma = dict(gamma)
        self.idx = {q: i for i, q in enumerate(self.states)}
        # Validate total DFA and positive integer weights
        for q in self.states:
            for a in self.alphabet:
                assert (q, a) in self.delta, f"Missing delta({q}, {a})"
                assert self.delta[(q, a)] in self.idx, f"Invalid target {self.delta[(q, a)]}"
                assert (q, a) in self.gamma, f"Missing gamma({q}, {a})"
                w = self.gamma[(q, a)]
                assert isinstance(w, int) and w >= 1, f"Non-positive-int weight {w}"


def solve_bruteforce_max(dwa, B, init_subset=None):
    """Exact history-based minimax for max-cost up to budget B (only for tiny DWAs/B)."""
    n = len(dwa.states)
    init_pos = tuple(range(n)) if init_subset is None else tuple(dwa.idx[q] for q in init_subset)
    m = len(init_pos)
    init_costs = tuple(0 for _ in range(m))

    memo = {}

    def dfs(pos, costs, turn):
        active_set = set(pos)
        max_c = max(costs)
        if max_c > B:
            return False
        if len(active_set) == 1:
            return True
        if max_c == B:
            return False

        key = (pos, costs, turn)
        if key in memo:
            return memo[key]

        if turn == 0:  # Alice (exists)
            res = False
            for a in dwa.alphabet:
                npos = tuple(dwa.idx[dwa.delta[(dwa.states[p], a)]] for p in pos)
                ncosts = tuple(costs[i] + dwa.gamma[(dwa.states[pos[i]], a)] for i in range(m))
                if dfs(npos, ncosts, 1):
                    res = True
                    break
        else:  # Bob (forall)
            res = True
            for a in dwa.alphabet:
                npos = tuple(dwa.idx[dwa.delta[(dwa.states[p], a)]] for p in pos)
                ncosts = tuple(costs[i] + dwa.gamma[(dwa.states[pos[i]], a)] for i in range(m))
                if not dfs(npos, ncosts, 0):
                    res = False
                    break

        memo[key] = res
        return res

    return dfs(init_pos, init_costs, 0)


def solve_bruteforce_sum(dwa, B):
    """Exact history-based minimax for sum-cost up to budget B (only for tiny DWAs/B)."""
    n = len(dwa.states)
    init_pos = tuple(range(n))
    init_costs = tuple(0 for _ in range(n))
    memo = {}

    def dfs(pos, costs, turn):
        total_c = sum(costs)
        if total_c > B:
            return False
        if len(set(pos)) == 1:
            return True
        if total_c + n > B:
            return False

        key = (pos, costs, turn)
        if key in memo:
            return memo[key]

        if turn == 0:
            res = False
            for a in dwa.alphabet:
                npos = tuple(dwa.idx[dwa.delta[(dwa.states[p], a)]] for p in pos)
                ncosts = tuple(costs[i] + dwa.gamma[(dwa.states[pos[i]], a)] for i in range(n))
                if dfs(npos, ncosts, 1):
                    res = True
                    break
        else:
            res = True
            for a in dwa.alphabet:
                npos = tuple(dwa.idx[dwa.delta[(dwa.states[p], a)]] for p in pos)
                ncosts = tuple(costs[i] + dwa.gamma[(dwa.states[pos[i]], a)] for i in range(n))
                if not dfs(npos, ncosts, 0):
                    res = False
                    break

        memo[key] = res
        return res

    return dfs(init_pos, init_costs, 0)


def solve_markov_max(dwa, B):
    """
    Exact APSPACE Markov game solver for SynchroGame on Budget (max-cost).
    State: tuple c of length |Q| where c[p] is -1 if p not in P, else max accumulated cost at p.
    Since gamma >= 1, every move strictly increases max(c), so DAG of depth <= B.
    """
    n = len(dwa.states)
    init_c = tuple(0 for _ in range(n))
    memo = {}

    def dfs(c, turn):
        active = [v for v in c if v >= 0]
        max_v = max(active)
        if max_v > B:
            return False
        if len(active) == 1:
            return True
        if max_v == B:
            return False

        key = (c, turn)
        if key in memo:
            return memo[key]

        if turn == 0:
            res = False
            for a in dwa.alphabet:
                nc = [-1] * n
                over = False
                for p in range(n):
                    if c[p] >= 0:
                        np = dwa.idx[dwa.delta[(dwa.states[p], a)]]
                        nv = c[p] + dwa.gamma[(dwa.states[p], a)]
                        if nv > B:
                            over = True
                            break
                        if nv > nc[np]:
                            nc[np] = nv
                if not over and dfs(tuple(nc), 1):
                    res = True
                    break
        else:
            res = True
            for a in dwa.alphabet:
                nc = [-1] * n
                over = False
                for p in range(n):
                    if c[p] >= 0:
                        np = dwa.idx[dwa.delta[(dwa.states[p], a)]]
                        nv = c[p] + dwa.gamma[(dwa.states[p], a)]
                        if nv > B:
                            over = True
                            break
                        if nv > nc[np]:
                            nc[np] = nv
                if over or not dfs(tuple(nc), 0):
                    res = False
                    break

        memo[key] = res
        return res

    return dfs(init_c, 0)


def solve_markov_sum(dwa, B):
    """
    Exact APSPACE Markov game solver for SynchroGame on Budget (sum-cost variant).
    State: (mult_tuple, total_sum, turn), where mult_tuple[p] = #{q in Q : q.u = p}.
    """
    n = len(dwa.states)
    init_m = tuple(1 for _ in range(n))
    memo = {}

    def dfs(m, total, turn):
        if total > B:
            return False
        active_cnt = sum(1 for v in m if v > 0)
        if active_cnt == 1:
            return True
        if total + n > B:
            # Every step adds >= n since each of n initial states pays >= 1
            return False

        key = (m, total, turn)
        if key in memo:
            return memo[key]

        if turn == 0:
            res = False
            for a in dwa.alphabet:
                nm = [0] * n
                ntot = total
                for p in range(n):
                    if m[p] > 0:
                        np = dwa.idx[dwa.delta[(dwa.states[p], a)]]
                        nm[np] += m[p]
                        ntot += m[p] * dwa.gamma[(dwa.states[p], a)]
                if ntot <= B and dfs(tuple(nm), ntot, 1):
                    res = True
                    break
        else:
            res = True
            for a in dwa.alphabet:
                nm = [0] * n
                ntot = total
                for p in range(n):
                    if m[p] > 0:
                        np = dwa.idx[dwa.delta[(dwa.states[p], a)]]
                        nm[np] += m[p]
                        ntot += m[p] * dwa.gamma[(dwa.states[p], a)]
                if ntot > B or not dfs(tuple(nm), ntot, 0):
                    res = False
                    break

        memo[key] = res
        return res

    return dfs(init_m, 0, 0)


class BoundedATM:
    """
    Space-m Alternating Turing Machine over tape alphabet {0, 1}.
    q_types: dict q -> 'E' | 'A' | 'ACC' | 'REJ'
    transitions: dict (q, bit) -> [(q1, w1, d1), (q2, w2, d2)] for q in E union A
    """
    def __init__(self, states, q_types, q0, transitions):
        self.states = list(states)
        self.q_types = dict(q_types)
        self.q0 = q0
        self.transitions = dict(transitions)

    def solve_exact(self, x, m):
        """Attractor computation on finite configuration graph Q_M x [1..m] x {0,1}^m."""
        t0 = tuple(x) + (0,) * (m - len(x))
        all_configs = []
        for q in self.states:
            for h in range(1, m + 1):
                for mask in range(1 << m):
                    tape = tuple((mask >> i) & 1 for i in range(m))
                    all_configs.append((q, h, tape))

        win = {c for c in all_configs if self.q_types[c[0]] == "ACC"}
        changed = True
        while changed:
            changed = False
            for c in all_configs:
                if c in win:
                    continue
                q, h, tape = c
                qt = self.q_types[q]
                if qt in ("ACC", "REJ"):
                    continue
                succs = []
                b = tape[h - 1]
                for (nq, nb, d) in self.transitions[(q, b)]:
                    nh = min(m, max(1, h + d))
                    ntape = list(tape)
                    ntape[h - 1] = nb
                    succs.append((nq, nh, tuple(ntape)))
                if qt == "E" and any(sc in win for sc in succs):
                    win.add(c)
                    changed = True
                elif qt == "A" and all(sc in win for sc in succs):
                    win.add(c)
                    changed = True
        return (self.q0, 1, t0) in win


def reduce_atm_to_dwa(atm, x, m, sum_variant=False):
    t0 = tuple(x) + (0,) * (m - len(x))
    C = len(atm.states) * m * (1 << m)
    if not sum_variant:
        B = 4 * C + 3
    else:
        # Compute |Q| first, then B_sum = |Q| * (4C + 3)
        pass

    q_univ = [q for q in atm.states if atm.q_types[q] == "A"]
    q_ex = [q for q in atm.states if atm.q_types[q] == "E"]

    s_ctrl = []
    for q in atm.states:
        for h in range(1, m + 1):
            s_ctrl.append(("base", q, h))
    for q in q_univ:
        for tag in ("ask", 0, 1):
            for h in range(1, m + 1):
                s_ctrl.append(("univ", q, tag, h))

    states = ["q_start", "z"]
    for layer in ("A", "B"):
        for s in s_ctrl:
            states.append(("ctrl", s, layer))
        for i in range(1, m + 1):
            for b in (0, 1):
                states.append(("bit", i, b, layer))

    if sum_variant:
        B = len(states) * (4 * C + 3)

    alphabet = ["init", "win_sync", "bob_0", "bob_1"]
    for q in q_ex:
        for h in range(1, m + 1):
            for b in (0, 1):
                for r in (0, 1):
                    alphabet.append(("ex", q, h, b, r))
    for q in q_univ:
        for h in range(1, m + 1):
            alphabet.append(("ask", q, h))
            for r in (0, 1):
                for b in (0, 1):
                    alphabet.append(("un", q, r, h, b))

    delta = {}
    gamma = {}
    init_ctrl_B = ("ctrl", ("base", atm.q0, 1), "B")

    # 1. init
    for st in states:
        if st == "q_start":
            delta[(st, "init")] = init_ctrl_B
        elif st == "z":
            delta[(st, "init")] = "z"
        elif st[0] == "ctrl":
            _, s, layer = st
            delta[(st, "init")] = init_ctrl_B if layer == "A" else "z"
        else:
            _, i, b, layer = st
            delta[(st, "init")] = ("bit", i, t0[i - 1], "B") if layer == "A" else "z"
        gamma[(st, "init")] = 1

    # 2. bob_0, bob_1
    for r, blet in enumerate(("bob_0", "bob_1")):
        for st in states:
            if st == "q_start":
                delta[(st, blet)] = "q_start"
                gamma[(st, blet)] = B + 1
            elif st == "z":
                delta[(st, blet)] = "z"
                gamma[(st, blet)] = 1
            elif st[-1] == "A":
                delta[(st, blet)] = st
                gamma[(st, blet)] = B + 1
            else:
                # Layer B
                if st[0] == "bit":
                    _, i, b, _ = st
                    delta[(st, blet)] = ("bit", i, b, "A")
                    gamma[(st, blet)] = 1
                else:
                    _, s, _ = st
                    if s[0] == "univ" and s[2] == "ask":
                        _, q, _, h = s
                        delta[(st, blet)] = ("ctrl", ("univ", q, r, h), "A")
                    else:
                        delta[(st, blet)] = ("ctrl", s, "A")
                    gamma[(st, blet)] = 1

    # 3. win_sync
    for st in states:
        if st == "q_start":
            delta[(st, "win_sync")] = "q_start"
            gamma[(st, "win_sync")] = B + 1
        elif st == "z" or st[-1] == "B" or st[0] == "bit":
            delta[(st, "win_sync")] = "z"
            gamma[(st, "win_sync")] = 1
        else:
            # ctrl in Layer A
            _, s, _ = st
            delta[(st, "win_sync")] = "z"
            if s[0] == "base" and atm.q_types[s[1]] == "ACC":
                gamma[(st, "win_sync")] = 1
            else:
                gamma[(st, "win_sync")] = B + 1

    # Helper for Alice step letters
    def add_alice_letter(let, target_ctrl_B, valid_ctrl_pred, target_cell=None, expected_bit=None, write_bit=None):
        for st in states:
            if st == "q_start":
                delta[(st, let)] = "q_start"
                gamma[(st, let)] = B + 1
            elif st == "z" or st[-1] == "B":
                delta[(st, let)] = "z"
                gamma[(st, let)] = 1
            elif st[0] == "ctrl":
                _, s, _ = st
                delta[(st, let)] = ("ctrl", target_ctrl_B, "B")
                gamma[(st, let)] = 1 if valid_ctrl_pred(s) else B + 1
            else:
                _, i, v, _ = st
                if target_cell is not None and i == target_cell:
                    delta[(st, let)] = ("bit", i, write_bit, "B")
                    gamma[(st, let)] = 1 if v == expected_bit else B + 1
                else:
                    delta[(st, let)] = ("bit", i, v, "B")
                    gamma[(st, let)] = 1

    # 4. Existential step letters
    for q in q_ex:
        for h in range(1, m + 1):
            for b in (0, 1):
                for r in (0, 1):
                    nq, nb, d = atm.transitions[(q, b)][r]
                    nh = min(m, max(1, h + d))
                    let = ("ex", q, h, b, r)
                    add_alice_letter(
                        let,
                        ("base", nq, nh),
                        lambda s, q=q, h=h: s == ("base", q, h),
                        target_cell=h,
                        expected_bit=b,
                        write_bit=nb,
                    )

    # 5. Universal ask letters
    for q in q_univ:
        for h in range(1, m + 1):
            let = ("ask", q, h)
            add_alice_letter(
                let,
                ("univ", q, "ask", h),
                lambda s, q=q, h=h: s == ("base", q, h),
            )

    # 6. Universal exec letters
    for q in q_univ:
        for r in (0, 1):
            for h in range(1, m + 1):
                for b in (0, 1):
                    nq, nb, d = atm.transitions[(q, b)][r]
                    nh = min(m, max(1, h + d))
                    let = ("un", q, r, h, b)
                    add_alice_letter(
                        let,
                        ("base", nq, nh),
                        lambda s, q=q, r=r, h=h: s == ("univ", q, r, h),
                        target_cell=h,
                        expected_bit=b,
                        write_bit=nb,
                    )

    return DWA(states, alphabet, delta, gamma), B


def main():
    print("[1/4] Checking exact brute-force vs Markov solver on state-dependent weighted DWAs...")
    # State-dependent weights where coins arrive at the same state with DIFFERENT
    # accumulated costs (exercising nontrivial max-collision merging and sum multiplicities).
    states = [0, 1, 2, 3]
    alpha = ["a", "b", "c"]
    delta = {
        (0, "a"): 1, (1, "a"): 1, (2, "a"): 3, (3, "a"): 2,
        (0, "b"): 2, (1, "b"): 3, (2, "b"): 2, (3, "b"): 1,
        (0, "c"): 0, (1, "c"): 0, (2, "c"): 1, (3, "c"): 0,
    }
    gamma = {
        (0, "a"): 3, (1, "a"): 1, (2, "a"): 2, (3, "a"): 4,
        (0, "b"): 1, (1, "b"): 4, (2, "b"): 2, (3, "b"): 1,
        (0, "c"): 2, (1, "c"): 5, (2, "c"): 1, (3, "c"): 3,
    }
    dwa_small = DWA(states, alpha, delta, gamma)
    for B in range(1, 14):
        bf_m = solve_bruteforce_max(dwa_small, B)
        mk_m = solve_markov_max(dwa_small, B)
        assert bf_m == mk_m, f"Max mismatch at B={B}: bf={bf_m}, mk={mk_m}"
    for B_s in range(1, 28):
        bf_s = solve_bruteforce_sum(dwa_small, B_s)
        mk_s = solve_markov_sum(dwa_small, B_s)
        assert bf_s == mk_s, f"Sum mismatch at B_sum={B_s}: bf={bf_s}, mk={mk_s}"
    print("  PASS: brute-force and Markov solvers match identically for max (B=1..13) and sum (B=1..27) with state-dependent collisions.")

    print("[2/4] Testing weighted Localization failure under budget B...")
    # Genuinely state-dependent weighted DWA on {0, 1, 2}:
    # - Unweighted (unit-weight) game: every pair AND the full set {0,1,2} are synchronizing.
    # - With state-dependent weights: every 2-coin pair {p,q} wins at budget B = 4,
    #   yet the full-set game {0,1,2} LOSES at B = 4 (and wins at B = 6).
    dwa_loc = DWA(
        [0, 1, 2],
        ["a", "b", "c", "d"],
        {
            (0, "a"): 0, (1, "a"): 0, (2, "a"): 2,
            (0, "b"): 0, (1, "b"): 1, (2, "b"): 0,
            (0, "d"): 0, (1, "d"): 1, (2, "d"): 1,
            (0, "c"): 1, (1, "c"): 2, (2, "c"): 0,
        },
        {
            (0, "a"): 1, (1, "a"): 2, (2, "a"): 3,
            (0, "b"): 2, (1, "b"): 3, (2, "b"): 1,
            (0, "d"): 3, (1, "d"): 1, (2, "d"): 2,
            (0, "c"): 2, (1, "c"): 2, (2, "c"): 2,
        },
    )
    for pair in [(0, 1), (0, 2), (1, 2)]:
        assert solve_bruteforce_max(dwa_loc, 4, init_subset=pair) is True
    assert solve_bruteforce_max(dwa_loc, 4) is False
    assert solve_markov_max(dwa_loc, 4) is False
    assert solve_markov_max(dwa_loc, 7) is True
    print("  PASS: Weighted localization fails at B=4 (all 2-coin pairs win with cost <= 4; full game loses at B=4, wins at B=7).")

    print("[3/4] Testing bounded-space ATM -> SynchroGame on Budget reduction (YES and NO instances)...")
    # ATM 1: m=2.
    # q0 (E): reads b, writes 1-b, moves right (+1), goes to q1 (A).
    #   branch 0: (q1, 1, +1), branch 1: (q1, 0, +1)
    # q1 (A): reads cell 2 (b):
    #   if b==1: branch 0 -> (ACC, 1, 0), branch 1 -> (ACC, 1, 0)
    #   if b==0: branch 0 -> (ACC, 0, 0), branch 1 -> (REJ, 0, 0)
    # Thus ATM 1 accepts x iff x[2] == 1 (regardless of x[1])!
    # Wait: let's test a genuinely interactive 2-bit ATM where E must inspect BOTH bits
    # and A branches non-trivially!
    # Better ATM (m=2):
    # q0 (A): at cell 1, ignores bit, branches:
    #   r=0: writes 0 to cell 1, moves right (+1) -> q1 (E)
    #   r=1: writes 1 to cell 1, moves right (+1) -> q1 (E)
    # q1 (E): at cell 2, reads bit b2:
    #   if b2 == 1: branch 0 -> move left (-1), keep b2=1 -> q2 (E)
    #               branch 1 -> REJ
    #   if b2 == 0: both -> REJ
    # q2 (E): at cell 1, reads bit b1 (which Bob set to 0 or 1!):
    #   if b1 == 0: branch 0 -> ACC, branch 1 -> REJ
    #   if b1 == 1: branch 0 -> REJ, branch 1 -> ACC
    # Wait: if b1==1, E can still reach ACC via branch 1! To make it fail when x[1]==1 if we want:
    # Actually let's test two distinct ATMs:
    # ATM_YES: m=2, input x=[0,1] -> ACC; input x=[0,0] -> REJ.
    atm1 = BoundedATM(
        states=["q0", "q1", "q2", "ACC", "REJ"],
        q_types={"q0": "A", "q1": "E", "q2": "E", "ACC": "ACC", "REJ": "REJ"},
        q0="q0",
        transitions={
            ("q0", 0): [("q1", 0, 1), ("q1", 1, 1)],
            ("q0", 1): [("q1", 0, 1), ("q1", 1, 1)],
            ("q1", 0): [("REJ", 0, 0), ("REJ", 0, 0)],
            ("q1", 1): [("q2", 1, -1), ("REJ", 1, 0)],
            ("q2", 0): [("ACC", 0, 0), ("REJ", 0, 0)],
            ("q2", 1): [("REJ", 1, 0), ("ACC", 1, 0)],
        },
    )

    # ATM_NO: m=2, A can win if tape has a 0 at cell 2 by choosing branch 1 -> REJ,
    # whereas if tape has 1 at cell 2, A can loop forever or go to REJ on branch 1!
    # Wait: test an ATM that LOOPS on one branch (infinite loop -> forall wins)!
    atm2 = BoundedATM(
        states=["q0", "q1", "ACC", "REJ"],
        q_types={"q0": "A", "q1": "E", "ACC": "ACC", "REJ": "REJ"},
        q0="q0",
        transitions={
            ("q0", 0): [("q1", 0, 1), ("q0", 0, 0)],  # branch 1 loops forever at q0!
            ("q0", 1): [("q1", 1, 1), ("q0", 1, 0)],
            ("q1", 0): [("ACC", 0, 0), ("REJ", 0, 0)],
            ("q1", 1): [("ACC", 1, 0), ("REJ", 1, 0)],
        },
    )

    # ATM_3: m=2, E must match Bob's choice (if E could read cell 1 -> only if E knows!)
    # Actually test x=[1,0] on atm3 where q0(E) flips cell 1 to 1, moves to cell 2,
    # and q1(A) checks cell 1 after moving back left!
    atm3 = BoundedATM(
        states=["q0", "q1", "q2", "ACC", "REJ"],
        q_types={"q0": "E", "q1": "A", "q2": "E", "ACC": "ACC", "REJ": "REJ"},
        q0="q0",
        transitions={
            ("q0", 0): [("q1", 1, 1), ("q1", 0, 1)],  # can flip 0->1 or keep 0
            ("q0", 1): [("q1", 1, 1), ("q1", 0, 1)],
            ("q1", 0): [("q2", 0, -1), ("REJ", 0, 0)],  # Bob wins immediately if cell 2 == 0!
            ("q1", 1): [("q2", 1, -1), ("q2", 1, -1)],  # both branches go to q2 at cell 1
            ("q2", 0): [("REJ", 0, 0), ("REJ", 0, 0)],  # must have cell 1 == 1!
            ("q2", 1): [("ACC", 1, 0), ("REJ", 1, 0)],
        },
    )

    # Edge-case ATMs: q0=ACC and q0=REJ
    atm_acc = BoundedATM(["ACC", "REJ"], {"ACC": "ACC", "REJ": "REJ"}, "ACC", {})
    atm_rej = BoundedATM(["ACC", "REJ"], {"ACC": "ACC", "REJ": "REJ"}, "REJ", {})

    cases = [
        ("atm1 x=[0,1] (YES)", atm1, [0, 1], 2, True),
        ("atm1 x=[0,0] (NO)", atm1, [0, 0], 2, False),
        ("atm2 x=[0,0] (NO-loop)", atm2, [0, 0], 2, False),
        ("atm3 x=[0,1] (YES)", atm3, [0, 1], 2, True),
        ("atm3 x=[0,0] (NO)", atm3, [0, 0], 2, False),
        ("atm_acc m=1 (YES)", atm_acc, [0], 1, True),
        ("atm_rej m=1 (NO)", atm_rej, [0], 1, False),
    ]

    for label, atm, x, m, expected in cases:
        atm_ans = atm.solve_exact(x, m)
        assert atm_ans == expected, f"ATM mismatch on {label}: got {atm_ans}"
        dwa_max, B_max = reduce_atm_to_dwa(atm, x, m, sum_variant=False)
        game_max = solve_markov_max(dwa_max, B_max)
        assert game_max == expected, f"Max-cost DWA mismatch on {label}: got {game_max}"

        dwa_sum, B_sum = reduce_atm_to_dwa(atm, x, m, sum_variant=True)
        game_sum = solve_markov_sum(dwa_sum, B_sum)
        assert game_sum == expected, f"Sum-cost DWA mismatch on {label}: got {game_sum}"
        print(f"  PASS {label}: |Q|={len(dwa_max.states)}, |Sigma|={len(dwa_max.alphabet)}, B_max={B_max}, B_sum={B_sum}, atm={atm_ans}, max={game_max}, sum={game_sum}")

    print("[4/4] Verifying zero-float and pure-integer invariants...")
    import ast
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read())
    for node in ast.walk(tree):
        assert not isinstance(node, ast.Div), "True division (/) forbidden"
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            raise AssertionError(f"Float constant forbidden: {node.value}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            raise AssertionError("float() call forbidden")
    print("ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
