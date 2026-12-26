"""Exact pure-integer verification for Azar-Blum-Bunde-Mansour (ToC 1(6), 2005, S6 p. 114).

Strictly uses +, -, * (zero imports, zero floats, zero division/modulo/pow/bitwise).

Verifies the 10-copy ratio-oblivious randomized combining algorithm ALG
((b, c) in {0, 1} x {0, 1, 2, 3, 4}) proving simultaneous 10*c_A benefit and
17*c_R cost competitiveness (pointwise cost <= 17*COST_R(sigma_t) and
sum_{b,c} BENEFIT_{b,c}(sigma_t) >= BENEFIT_A(sigma_t) for every prefix t >= 1):
1. Exhaustive verification over ALL 2^(2*T) = 4096 non-preemptive (R, A)
   binary trajectories of length T = 6 (checking online validity, feasibility
   subset invariant, all state invariants (I1)-(I4), and exact master bounds).
2. 2000 deterministic pure-integer LCG adversarial torture streams up to T = 100
   with full preemptions of R and A, sharp oscillations across t/2 and t/4,
   and exact boundary triggers at t = 4*t_R - 1, 4*t_R, 4*t_R + 1. Confirms
   all 4 states, both holders p in {0, 1}, race aborts, dual entries, t=1/t=2
   rejects, and zero-cost runs are exercised.
3. Explicit tightness witness for the exact constant 10 (t=1, K_1=1, A_1={1},
   sum(benefits) == 1 == |A_1|) and high-cost ratio witness > 15*K_t.
"""


def mod_r(x, m):
    # Binary-doubling subtraction (strictly +, -, *).
    if x >= 0:
        r = x
        while r >= m:
            step = m
            while step + step <= r:
                step = step + step
            r = r - step
        return r
    r = x
    while r < 0:
        step = m
        while r + step + step < 0:
            step = step + step
        r = r + step
    return r


class LCG:
    def __init__(self, seed):
        self.s = seed

    def nxt(self, bound):
        # Modulus 65521 (largest prime < 2^16); strictly +, -, *
        self.s = mod_r(25173 * self.s + 13849, 65521)
        return mod_r(self.s, bound)


class Alg10:
    def __init__(self):
        self.state = "BOTH_R"
        self.p = 0
        self.t_H = 0
        self.t_R = 0
        self.a_p = 1
        self.a_q = 1
        self.S_holder = set()
        self.prev_R = set()
        self.held = [[set() for _ in range(5)] for _ in range(2)]

    def step(self, t, A_t, R_t, stats):
        K_t = t - len(R_t)
        assert K_t >= 0
        old_held = [[set(s) for s in row] for row in self.held]

        def track_R(player, anchor):
            ns = set()
            for x in R_t:
                if x >= anchor:
                    ns.add(x)
            for c in range(5):
                self.held[player][c] = set(ns)

        def set_empty(player):
            for c in range(5):
                self.held[player][c] = set()

        def run_holder(player, t_H, S_p):
            for c in range(4):
                self.held[player][c] = set(S_p)
            na = set()
            for x in A_t:
                if x >= t_H:
                    na.add(x)
            self.held[player][4] = na

        if self.state == "BOTH_R":
            if 2 * K_t > t:
                self.state = "H_WAIT"
                self.p = 0
                self.t_H = t
                self.S_holder = set(self.prev_R)
                run_holder(0, t, self.S_holder)
                set_empty(1)
                if t == 1:
                    stats["t1_reject"] = True
                elif t == 2:
                    stats["t2_reject"] = True
                elif t == 3:
                    stats["t3_reject"] = True
            else:
                track_R(0, 1)
                track_R(1, 1)
        elif self.state == "H_WAIT":
            p = self.p
            q = 1 - p
            if 4 * K_t <= t:
                self.state = "H_RACE"
                self.t_R = t
                run_holder(p, self.t_H, self.S_holder)
                track_R(q, t)
            else:
                run_holder(p, self.t_H, self.S_holder)
                set_empty(q)
        elif self.state == "H_RACE":
            p = self.p
            q = 1 - p
            if 2 * K_t > t:
                self.state = "H_WAIT"
                run_holder(p, self.t_H, self.S_holder)
                set_empty(q)
                stats["race_aborts"] = stats["race_aborts"] + 1
            elif t >= 4 * self.t_R:
                self.state = "DUAL_R"
                self.a_p = t
                self.a_q = self.t_R
                track_R(p, t)
                track_R(q, self.t_R)
                stats["duals"] = stats["duals"] + 1
            else:
                run_holder(p, self.t_H, self.S_holder)
                track_R(q, self.t_R)
        elif self.state == "DUAL_R":
            p = self.p
            q = 1 - p
            if 2 * K_t > t:
                self.state = "H_WAIT"
                self.p = q
                self.t_H = t
                S_new = set()
                for x in self.prev_R:
                    if x >= self.a_q:
                        S_new.add(x)
                self.S_holder = S_new
                run_holder(q, t, self.S_holder)
                set_empty(p)
            else:
                track_R(p, self.a_p)
                track_R(q, self.a_q)

        # Record coverage stats
        stats["states"].add(self.state)
        if K_t == 0:
            stats["zero_cost"] = True
        if self.state in ("H_WAIT", "H_RACE"):
            stats["holders"].add(self.p)

        # Check Lemma 1: online validity (no retroactive accept) and subset feasibility
        for b in range(2):
            for c in range(5):
                cur = self.held[b][c]
                for x in cur:
                    if x not in old_held[b][c]:
                        assert x == t
                assert cur.issubset(R_t) or cur.issubset(A_t) or cur.issubset(self.S_holder)

        # Check Lemma 2: state invariants (I1)-(I4)
        if self.state == "BOTH_R":
            assert 2 * K_t <= t
        elif self.state == "H_WAIT":
            assert 4 * K_t > t
            assert 4 * len(self.S_holder) >= self.t_H - 1
        elif self.state == "H_RACE":
            assert 2 * K_t <= t
            assert t < 4 * self.t_R
            assert self.t_R <= 4 * K_t
            assert 4 * len(self.S_holder) >= self.t_H - 1
        elif self.state == "DUAL_R":
            assert 2 * K_t <= t
            assert 4 * self.a_q == self.a_p
            assert self.a_p <= t
            assert self.a_q <= 4 * K_t

        # Check Theorem: exact pointwise cost <= 17*K_t and sum(benefits) >= |A_t|
        sum_ben = 0
        max_cost = 0
        for b in range(2):
            for c in range(5):
                bv = len(self.held[b][c])
                cv = t - bv
                sum_ben = sum_ben + bv
                if cv > max_cost:
                    max_cost = cv
        assert sum_ben >= len(A_t)
        assert max_cost <= 17 * K_t

        self.prev_R = set(R_t)
        return sum_ben, max_cost, K_t


def verify_exhaustive_small():
    T = 6
    stats = {"states": set(), "holders": set(), "race_aborts": 0, "duals": 0,
             "t1_reject": False, "t2_reject": False, "t3_reject": False, "zero_cost": False}
    # Enumerate all 2^(2*T) = 4096 binary (R, A) non-preemptive sequences
    total = 1
    for _ in range(2 * T):
        total = total + total
    for code in range(total):
        tmp = code
        r_bits = [0] * T
        a_bits = [0] * T
        for i in range(2 * T):
            # Extract bit without % or // via repeated subtraction by 2
            q = 0
            while tmp >= 2:
                tmp = tmp - 2
                q = q + 1
            bit = tmp
            tmp = q
            if i < T:
                r_bits[i] = bit
            else:
                a_bits[i - T] = bit
        alg = Alg10()
        R_set = set()
        A_set = set()
        for t in range(1, T + 1):
            if r_bits[t - 1] == 1:
                R_set.add(t)
            if a_bits[t - 1] == 1:
                A_set.add(t)
            alg.step(t, A_set, R_set, stats)
    assert stats["t1_reject"]
    assert stats["t3_reject"]
    assert stats["zero_cost"]


def verify_preemptive_torture():
    rng = LCG(31415)
    stats = {"states": set(), "holders": set(), "race_aborts": 0, "duals": 0,
             "t1_reject": False, "t2_reject": False, "t3_reject": False, "zero_cost": False}
    saw_ratio_gt_15 = False
    for trial in range(2000):
        alg = Alg10()
        R_set = set()
        A_set = set()
        mode = mod_r(trial, 5)
        T = 10 + rng.nxt(91)  # T in [10, 100]
        for t in range(1, T + 1):
            if mode == 0:
                if rng.nxt(2) == 0:
                    R_set.add(t)
                if R_set and rng.nxt(8) == 0:
                    R_list = sorted(R_set)
                    R_set.discard(R_list[rng.nxt(len(R_list))])
                if rng.nxt(2) == 0:
                    A_set.add(t)
                if A_set and rng.nxt(8) == 0:
                    A_list = sorted(A_set)
                    A_set.discard(A_list[rng.nxt(len(A_list))])
            elif mode == 1:
                # Adversarial oscillation + full A preemption of recent items
                if rng.nxt(10) < 6:
                    R_set.add(t)
                elif R_set and rng.nxt(4) == 0:
                    R_set.clear()
                if rng.nxt(10) < 8:
                    A_set.add(t)
                if rng.nxt(15) == 0:
                    half = 0
                    while half + half + 2 <= t:
                        half = half + 1
                    A_set = {x for x in A_set if x <= half}
            elif mode == 2:
                # Drive full cycle BOTH_R -> H_WAIT -> H_RACE -> DUAL_R -> H_WAIT -> ...
                if alg.state == "BOTH_R":
                    if t >= 3:
                        pass
                    else:
                        R_set.add(t)
                elif alg.state == "H_WAIT":
                    R_set.add(t)
                elif alg.state == "H_RACE":
                    if rng.nxt(40) == 0:
                        R_set.clear()
                    else:
                        R_set.add(t)
                elif alg.state == "DUAL_R":
                    if t >= alg.a_p + 5 and rng.nxt(3) == 0:
                        R_set.clear()
                    else:
                        R_set.add(t)
                if mod_r(t, 3) == 0:
                    A_set.add(t)
            elif mode == 3:
                # Exact boundary torture at 4*t_R - 1, 4*t_R, 4*t_R + 1
                if alg.state in ("BOTH_R", "DUAL_R"):
                    if 2 * (t - len(R_set)) <= t:
                        pass
                    else:
                        R_set.add(t)
                elif alg.state == "H_WAIT":
                    R_set.add(t)
                elif alg.state == "H_RACE":
                    if (t == 4 * alg.t_R - 1 or t == 4 * alg.t_R) and rng.nxt(2) == 0:
                        R_set.clear()
                    else:
                        R_set.add(t)
                if mod_r(t, 2) == 0:
                    A_set.add(t)
            else:
                # A accepts everything; R alternates full accept and full wipe
                A_set.add(t)
                phase = mod_r(t, 30)
                if phase < 15:
                    R_set.add(t)
                elif phase == 15:
                    R_set.clear()

            _sb, mc, kt = alg.step(t, A_set, R_set, stats)
            if kt > 0 and mc > 15 * kt:
                saw_ratio_gt_15 = True

    assert stats["states"] == {"BOTH_R", "H_WAIT", "H_RACE", "DUAL_R"}
    assert stats["holders"] == {0, 1}
    assert stats["race_aborts"] >= 1
    assert stats["duals"] >= 1
    assert stats["t1_reject"]
    assert stats["t3_reject"]
    assert stats["zero_cost"]
    assert saw_ratio_gt_15


def verify_tightness_witnesses():
    # Exact tightness witness for factor 10: t=1, R_1={}, A_1={1}
    stats = {"states": set(), "holders": set(), "race_aborts": 0, "duals": 0,
             "t1_reject": False, "t2_reject": False, "t3_reject": False, "zero_cost": False}
    alg = Alg10()
    sb, mc, kt = alg.step(1, {1}, set(), stats)
    assert sb == 1
    assert mc == 1
    assert kt == 1

    # Explicit t=2 preemptive exit witness: R accepts 1 at t=1, then wipes 1 and rejects 2 at t=2
    alg_t2 = Alg10()
    alg_t2.step(1, {1}, {1}, stats)
    alg_t2.step(2, {1, 2}, set(), stats)
    assert stats["t2_reject"]
    assert alg_t2.state == "H_WAIT"

    # Explicit high-cost ratio witness: t_R=4 (K_3=1, K_4=1), accept 5..15 ->
    # at t=15 in H_RACE, cost=15, K_15=1 -> ratio 15;
    # at t=16..47: keep accepting 5..15 (still K_15=1) -> at t=16 enters DUAL_R(0,16,4),
    # reject 16..16? Better: t_R=8 (K_7=2, K_8=2), reject nothing 9..31 -> at t=31, K_31=2, cost=31 (ratio 15.5)
    # Use t_R=12 (K_11=3, K_12=3), accept 13..47 -> at t=47, K_47=3, cost=47 (> 15*3 = 45)!
    alg2 = Alg10()
    R_set = set()
    A_set = set()
    # Build K_11 = 3: reject 1,2,3; accept 4..11 (wait: at t=1 K_1=1 enters H_WAIT, 4*1 > 1;
    # at t=4 K_4=1 enters H_RACE if we accepted 2,3,4; instead reject 1,2,3, accept 4..12 -> K_12=3, 4*3 <= 12!)
    for t in range(1, 48):
        if t <= 3:
            pass
        else:
            R_set.add(t)
        A_set.add(t)
        sb, mc, kt = alg2.step(t, A_set, R_set, stats)
        if t == 47:
            assert kt == 3
            assert mc == 47
            assert mc > 15 * kt


def main():
    verify_exhaustive_small()
    verify_preemptive_torture()
    verify_tightness_witnesses()
    print("OK: all exact pure-integer checks passed")


main()
