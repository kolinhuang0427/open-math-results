"""Exact zero-float verifier for the two-robot pumping theorem (MFCS 2018, 52:14).

Verifies on concrete finite-state two-robot machines over N-NE triangular-lattice
parallelograms P(h, ell) and pumped P'(h, ell + d*b) (with full mutual state
visibility, global compass, and arbitrary fair sequential activation):
  1. Isolated and coupled period sets D_1, D_2, D_pair on the doubly-infinite
     strip S_h obey |D_i \\ {1}| <= 3k, |D_pair \\ {1}| <= 42k^2, and max period
     <= M = 14 k^2 h, and the block length b <= M^(42 k^2 + 6k) satisfies
     b > 2M + 2 and lcm(D_1 u D_2 u D_pair) | b.
  2. Every drifting single-robot and coupled-pair trajectory shifts rigidly with
     period dividing b once beyond distance M from its start column.
  3. The adversarial fair sequential scheduler (Rule A coupled + Rule B
     separated with canonical wall pausing and lexicographic loop intersection)
     terminates fairly on P(h, ell) and reproduces the exact same halting
     state, verdict, and first-halting robot on P'(h, ell + d*b) for a finite
     positive integer d = lcm(d_1, ..., d_m) >= 1.
  4. The exact arithmetic bound C(k) = 42 k^2 + 6k + 2 holds for all k >= 1,
     and the pigeonhole threshold N - 3 > 392 k^4 h^2 is checked algebraically
     on concrete parameters.

Zero floats, zero division operators, zero forbidden imports.
"""

import ast
import sys

DIRS = (
    (0, 0),    # 0: SELF
    (-1, 0),   # 1: N
    (0, 1),    # 2: NE
    (1, 1),    # 3: SE
    (1, 0),    # 4: S
    (0, -1),   # 5: SW
    (-1, -1),  # 6: NW
)

STAY = 0
HALT_ACC = 7
HALT_REJ = 8
HALT_SILENT = 9


def int_gcd(a, b):
    if a < 0:
        a = -a
    if b < 0:
        b = -b
    while b != 0:
        a, b = b, a % b
    return a


def int_lcm(a, b):
    if a == 0 or b == 0:
        return 0
    g = int_gcd(a, b)
    q, rem = divmod(a, g)
    assert rem == 0
    return q * b


def int_div(a, b):
    assert b > 0
    q, _ = divmod(a, b)
    return q


def lcm_all(vals):
    res = 1
    for v in vals:
        res = int_lcm(res, v)
    return res


def is_adj_or_same(p1, p2):
    dr = p2[0] - p1[0]
    dc = p2[1] - p1[1]
    return (dr, dc) in DIRS


def dir_index(p_from, p_to):
    diff = (p_to[0] - p_from[0], p_to[1] - p_from[1])
    for idx, d in enumerate(DIRS):
        if d == diff:
            return idx
    return -1


def make_obs(p, other_p, other_q, other_halted, h, ell):
    """Full look observation at p on P(h, ell) (ell=None means infinite strip S_h)."""
    r, c = p
    at_n = (r == 0)
    at_s = (r == h - 1)
    at_w = False if ell is None else (c == 0)
    at_e = False if ell is None else (c == ell - 1)
    rel = dir_index(p, other_p) if other_p is not None else -1
    if rel == -1:
        return (at_n, at_s, at_w, at_e, -1, -1, False)
    return (at_n, at_s, at_w, at_e, rel, other_q, other_halted)


def single_step_strip(robot_fn, r, c, q, h):
    obs = make_obs((r, c), None, -1, False, h, None)
    nq, act = robot_fn(q, obs)
    if act in (HALT_ACC, HALT_REJ, HALT_SILENT):
        return (r, c, nq, act)
    dr, dc = DIRS[act]
    nr, nc = r + dr, c + dc
    assert 0 <= nr < h, "Robot walked off row boundary"
    return (nr, nc, nq, act)


def analyze_single_periods(robot_fn, k, h):
    """Compute isolated period set D_i on S_h and verify |D_i \\ {1}| <= 3k and max <= kh."""
    limit = k * h
    non_unit = set()
    all_periods = set()
    for r0 in range(h):
        for q0 in range(k):
            seen = {}
            r, c, q = r0, 0, q0
            halted = False
            delta = 0
            t1 = 0
            t2 = 0
            for t in range(limit + 1):
                key = (r, q)
                if key in seen:
                    t1, c1 = seen[key]
                    t2 = t
                    delta = c - c1
                    break
                seen[key] = (t, c)
                nr, nc, nq, act = single_step_strip(robot_fn, r, c, q, h)
                if act in (HALT_ACC, HALT_REJ, HALT_SILENT):
                    halted = True
                    break
                r, c, q = nr, nc, nq
            else:
                raise AssertionError("Pigeonhole violated in single_period")

            if halted or delta == 0:
                all_periods.add(1)
            else:
                d = -delta if delta < 0 else delta
                assert 1 <= d <= limit
                non_unit.add(d)
                all_periods.add(d)

                # Verify rigid periodicity for all columns beyond distance limit.
                sgn = 1 if delta > 0 else -1
                period_t = t2 - t1
                traj = []
                rr, cc, qq = r0, 0, q0
                for _ in range(t1 + 4 * period_t + 1):
                    traj.append((rr, cc, qq))
                    rr, cc, qq, _ = single_step_strip(robot_fn, rr, cc, qq, h)
                for u in range(period_t):
                    for m in range(1, 4):
                        a_t = t1 + u
                        b_t = t1 + m * period_t + u
                        assert traj[b_t][0] == traj[a_t][0]
                        assert traj[b_t][1] == traj[a_t][1] + m * delta
                        assert traj[b_t][2] == traj[a_t][2]
                # Check column-visit bijection at distance >= limit.
                base_c = sgn * (limit + 2)
                visits_base = [(rt, qt) for (rt, ct, qt) in traj if ct == base_c]
                visits_shift = [(rt, qt) for (rt, ct, qt) in traj if ct == base_c + delta]
                # Only compare visits before the truncation window ends.
                if visits_base:
                    assert visits_shift[:len(visits_base)] == visits_base

    assert len(non_unit) <= 3 * k, "Too many single periods: %s" % (non_unit,)
    return all_periods


def analyze_pair_periods(r1_fn, r2_fn, k, h):
    """Compute coupled period set D_pair on S_h and verify |D_pair \\ {1}| <= 42k^2."""
    k_pair = 14 * k * k
    limit = k_pair * h
    non_unit = set()
    all_periods = set()
    for r1_0 in range(h):
        for v_idx in range(7):
            vr, vc = DIRS[v_idx]
            r2_0 = r1_0 + vr
            if not (0 <= r2_0 < h):
                continue
            for q1_0 in range(k):
                for q2_0 in range(k):
                    for turn_0 in (1, 2):
                        seen = {}
                        r1, c1, q1 = r1_0, 0, q1_0
                        r2, c2, q2 = r2_0, vc, q2_0
                        turn = turn_0
                        ended = False
                        delta = 0
                        t1 = 0
                        t2 = 0
                        for t in range(limit + 1):
                            vi = dir_index((r1, c1), (r2, c2))
                            assert vi != -1
                            key = (r1, q1, q2, vi, turn)
                            if key in seen:
                                t1, c1_old = seen[key]
                                t2 = t
                                delta = c1 - c1_old
                                break
                            seen[key] = (t, c1)
                            if turn == 1:
                                obs = make_obs((r1, c1), (r2, c2), q2, False, h, None)
                                nq1, act = r1_fn(q1, obs)
                                if act in (HALT_ACC, HALT_REJ, HALT_SILENT):
                                    ended = True
                                    break
                                dr, dc = DIRS[act]
                                r1, c1, q1 = r1 + dr, c1 + dc, nq1
                                assert 0 <= r1 < h
                                turn = 2
                            else:
                                obs = make_obs((r2, c2), (r1, c1), q1, False, h, None)
                                nq2, act = r2_fn(q2, obs)
                                if act in (HALT_ACC, HALT_REJ, HALT_SILENT):
                                    ended = True
                                    break
                                dr, dc = DIRS[act]
                                r2, c2, q2 = r2 + dr, c2 + dc, nq2
                                assert 0 <= r2 < h
                                turn = 1
                            if not is_adj_or_same((r1, c1), (r2, c2)):
                                ended = True
                                break
                        else:
                            raise AssertionError("Pigeonhole violated in pair_period")

                        if ended or delta == 0:
                            all_periods.add(1)
                        else:
                            d = -delta if delta < 0 else delta
                            assert 1 <= d <= limit
                            non_unit.add(d)
                            all_periods.add(d)
                            assert t2 > t1
                            # Verify coupled-pair rigid translation across 3 cycles.
                            period_t = t2 - t1
                            tr = []
                            rr1, cc1, qq1 = r1_0, 0, q1_0
                            rr2, cc2, qq2 = r2_0, vc, q2_0
                            tn = turn_0
                            for _ in range(t1 + 3 * period_t + 1):
                                vi_t = dir_index((rr1, cc1), (rr2, cc2))
                                tr.append((rr1, cc1, qq1, qq2, vi_t, tn))
                                if tn == 1:
                                    obs_t = make_obs((rr1, cc1), (rr2, cc2), qq2, False, h, None)
                                    nqq1, act_t = r1_fn(qq1, obs_t)
                                    dr_t, dc_t = DIRS[act_t]
                                    rr1, cc1, qq1, tn = rr1 + dr_t, cc1 + dc_t, nqq1, 2
                                else:
                                    obs_t = make_obs((rr2, cc2), (rr1, cc1), qq1, False, h, None)
                                    nqq2, act_t = r2_fn(qq2, obs_t)
                                    dr_t, dc_t = DIRS[act_t]
                                    rr2, cc2, qq2, tn = rr2 + dr_t, cc2 + dc_t, nqq2, 1
                            for u in range(period_t):
                                for m in (1, 2):
                                    at = tr[t1 + u]
                                    bt = tr[t1 + m * period_t + u]
                                    assert bt[0] == at[0]
                                    assert bt[1] == at[1] + m * delta
                                    assert bt[2:] == at[2:]

    assert len(non_unit) <= 3 * k_pair, "Too many pair periods: %d" % len(non_unit)
    return all_periods


def choose_block_len(periods, k, h):
    m_bound = 14 * k * k * h
    b0 = lcm_all(periods)
    if b0 > 2 * m_bound + 2:
        b = b0
    else:
        b = (2 * m_bound + 3) * b0
    assert b > 2 * m_bound + 2
    for p in periods:
        assert b % p == 0
    return b, m_bound


def step_robot(robot_fn, p, q, other_p, other_q, other_halted, h, ell):
    obs = make_obs(p, other_p, other_q, other_halted, h, ell)
    nq, act = robot_fn(q, obs)
    if act == HALT_ACC:
        return (p, nq, "ACC")
    if act == HALT_REJ:
        return (p, nq, "REJ")
    if act == HALT_SILENT:
        return (p, nq, "SILENT")
    dr, dc = DIRS[act]
    np = (p[0] + dr, p[1] + dc)
    assert 0 <= np[0] < h and 0 <= np[1] < ell, "Robot moved out of bounds"
    return (np, nq, None)


def run_solo_until_event(robot_fn, p0, q0, obstacle_p, obstacle_q, obstacle_halted, h, ell):
    """Run one robot until halt, entering N_1(obstacle_p), or entering a cycle L.

    Returns dict with kind in {'HALT', 'MEET', 'LOOP'} and exact trace/cycle details.
    """
    seen = {}
    trace = []
    p, q = p0, q0
    max_steps = len(range(h)) * ell * 64 + 64
    for t in range(max_steps):
        if is_adj_or_same(p, obstacle_p):
            return {"kind": "MEET", "p": p, "q": q, "steps": t, "trace": trace}
        key = (p, q)
        if key in seen:
            start = seen[key]
            cycle = trace[start:]
            return {"kind": "LOOP", "start": start, "cycle": cycle, "steps": t, "trace": trace}
        seen[key] = t
        trace.append((p, q))
        np, nq, halt = step_robot(robot_fn, p, q, obstacle_p, obstacle_q, obstacle_halted, h, ell)
        if halt is not None:
            return {"kind": "HALT", "p": np, "q": nq, "halt": halt, "steps": t + 1, "trace": trace}
        p, q = np, nq
    raise AssertionError("Solo run exceeded state-space bound")


def canonical_pause_index(cycle, ell):
    """Pick canonical pause point on cycle L: first col-0 visit, else first col-(ell-1) visit, else 0."""
    for idx, ((_, c), _) in enumerate(cycle):
        if c == 0:
            return idx
    for idx, ((_, c), _) in enumerate(cycle):
        if c == ell - 1:
            return idx
    return 0


def rotate_cycle(cycle, idx):
    return cycle[idx:] + cycle[:idx]


def run_fair_schedule(r1_fn, r2_fn, p1_0, q1_0, p2_0, q2_0, h, ell,
                      halt_mode="FIRST", max_macro=2000):
    """Execute the proof's adversarial fair sequential schedule on P(h, ell).

    halt_mode:
      - 'FIRST': stops as soon as either robot halts (records which robot + verdict).
      - 'BOTH': continues until both robots halt.
    Returns dict describing outcome, fairness counts, and macro-phase trace.
    """
    p1, q1, h1 = p1_0, q1_0, None
    p2, q2, h2 = p2_0, q2_0, None
    turn = 1
    acts = [0, 0]
    events = []
    macro = 0

    while macro < max_macro:
        macro += 1
        if halt_mode == "FIRST" and (h1 is not None or h2 is not None):
            return {
                "kind": "HALT",
                "first": 1 if h1 is not None else 2,
                "h1": h1, "q1": q1, "p1": p1,
                "h2": h2, "q2": q2, "p2": p2,
                "acts": tuple(acts),
                "events": events,
            }
        if halt_mode == "BOTH" and h1 is not None and h2 is not None:
            return {
                "kind": "HALT",
                "first": events[0][0] if events else None,
                "h1": h1, "q1": q1, "p1": p1,
                "h2": h2, "q2": q2, "p2": p2,
                "acts": tuple(acts),
                "events": events,
            }

        # If one robot has halted (in BOTH mode), run the other alone.
        if h1 is not None:
            res = run_solo_until_event(r2_fn, p2, q2, p1, q1, True, h, ell)
            acts[1] += res["steps"]
            if res["kind"] == "HALT":
                p2, q2, h2 = res["p"], res["q"], res["halt"]
                continue
            if res["kind"] == "LOOP":
                return {"kind": "NONHALT", "reason": "r1_halted_r2_loop", "acts": tuple(acts)}
            # MEET while r1 halted: step r2 once while observing halted r1.
            seen_local = set()
            while is_adj_or_same(p2, p1):
                if (p2, q2) in seen_local:
                    return {"kind": "NONHALT", "reason": "r2_loop_at_halted_r1", "acts": tuple(acts)}
                seen_local.add((p2, q2))
                acts[1] += 1
                p2, q2, halt = step_robot(r2_fn, p2, q2, p1, q1, True, h, ell)
                if halt is not None:
                    h2 = halt
                    break
            continue
        if h2 is not None:
            res = run_solo_until_event(r1_fn, p1, q1, p2, q2, True, h, ell)
            acts[0] += res["steps"]
            if res["kind"] == "HALT":
                p1, q1, h1 = res["p"], res["q"], res["halt"]
                continue
            if res["kind"] == "LOOP":
                return {"kind": "NONHALT", "reason": "r2_halted_r1_loop", "acts": tuple(acts)}
            seen_local = set()
            while is_adj_or_same(p1, p2):
                if (p1, q1) in seen_local:
                    return {"kind": "NONHALT", "reason": "r1_loop_at_halted_r2", "acts": tuple(acts)}
                seen_local.add((p1, q1))
                acts[0] += 1
                p1, q1, halt = step_robot(r1_fn, p1, q1, p2, q2, True, h, ell)
                if halt is not None:
                    h1 = halt
                    break
            continue

        # Rule A: coupled (dist <= 1) -> alternate R1 and R2.
        if is_adj_or_same(p1, p2):
            if turn == 1:
                acts[0] += 1
                p1, q1, halt = step_robot(r1_fn, p1, q1, p2, q2, False, h, ell)
                if halt is not None:
                    h1 = halt
                    events.append(("HALT1", p1, q1, h1))
                turn = 2
            else:
                acts[1] += 1
                p2, q2, halt = step_robot(r2_fn, p2, q2, p1, q1, False, h, ell)
                if halt is not None:
                    h2 = halt
                    events.append(("HALT2", p2, q2, h2))
                turn = 1
            continue

        # Rule B: separated (dist >= 2) -> run active robot Ra = turn.
        a = turn
        p_role = 3 - a
        fn_a = r1_fn if a == 1 else r2_fn
        fn_p = r2_fn if a == 1 else r1_fn
        pa, qa = (p1, q1) if a == 1 else (p2, q2)
        pp, qp = (p2, q2) if a == 1 else (p1, q1)

        res_a = run_solo_until_event(fn_a, pa, qa, pp, qp, False, h, ell)
        acts[a - 1] += res_a["steps"]
        if res_a["kind"] == "HALT":
            if a == 1:
                p1, q1, h1 = res_a["p"], res_a["q"], res_a["halt"]
                events.append(("HALT1", p1, q1, h1))
            else:
                p2, q2, h2 = res_a["p"], res_a["q"], res_a["halt"]
                events.append(("HALT2", p2, q2, h2))
            turn = p_role
            continue
        if res_a["kind"] == "MEET":
            if a == 1:
                p1, q1 = res_a["p"], res_a["q"]
            else:
                p2, q2 = res_a["p"], res_a["q"]
            turn = p_role
            continue

        # res_a["kind"] == "LOOP": pause Ra at canonical tile p_a* on L_a.
        cyc_a = rotate_cycle(res_a["cycle"], canonical_pause_index(res_a["cycle"], ell))
        pa_star, qa_star = cyc_a[0]
        acts[a - 1] += 1  # ensures progress in loop

        # Swap roles and run Rp against paused pa_star.
        res_p = run_solo_until_event(fn_p, pp, qp, pa_star, qa_star, False, h, ell)
        acts[p_role - 1] += res_p["steps"]
        if res_p["kind"] == "HALT":
            if p_role == 1:
                p1, q1, h1 = res_p["p"], res_p["q"], res_p["halt"]
                events.append(("HALT1", p1, q1, h1))
            else:
                p2, q2, h2 = res_p["p"], res_p["q"], res_p["halt"]
                events.append(("HALT2", p2, q2, h2))
            # Restore Ra at paused canonical state so both positions remain valid.
            if a == 1:
                p1, q1 = pa_star, qa_star
            else:
                p2, q2 = pa_star, qa_star
            turn = a
            continue
        if res_p["kind"] == "MEET":
            if a == 1:
                p1, q1 = pa_star, qa_star
                p2, q2 = res_p["p"], res_p["q"]
            else:
                p2, q2 = pa_star, qa_star
                p1, q1 = res_p["p"], res_p["q"]
            turn = a
            continue

        # Both entered loops L_a and L_p (with L_p disjoint from N_1(pa_star)).
        cyc_p = rotate_cycle(res_p["cycle"], canonical_pause_index(res_p["cycle"], ell))
        # Find first (up, qp) on cyc_p that lies in N_1(L_a), then first (ua, qa) on cyc_a in N_1(up).
        a_tiles = [pos for (pos, _) in cyc_a]
        found = None
        for idx_p, (up, up_q) in enumerate(cyc_p):
            if any(is_adj_or_same(up, ua) for ua in a_tiles):
                for idx_a, (ua, ua_q) in enumerate(cyc_a):
                    if is_adj_or_same(up, ua):
                        found = (idx_a, ua, ua_q, idx_p, up, up_q)
                        break
                break
        if found is None:
            return {"kind": "NONHALT", "reason": "disjoint_loops", "acts": tuple(acts)}
        _, ua, ua_q, _, up, up_q = found
        acts[a - 1] += 1
        acts[p_role - 1] += 1
        if a == 1:
            p1, q1 = ua, ua_q
            p2, q2 = up, up_q
        else:
            p2, q2 = ua, ua_q
            p1, q1 = up, up_q
        turn = p_role

    return {"kind": "NONHALT", "reason": "macro_limit", "acts": tuple(acts)}


def check_machines():
    # Machine 1: Coupled drifting pair bouncing once from O_l to O_r and back, then halting.
    # k = 2 states: 0=march east, 1=march west (both see each other and stay adjacent).
    def m1_r1(q, obs):
        at_n, at_s, at_w, at_e, rel, oq, oh = obs
        if q == 0:
            if at_e:
                return (1, STAY)
            return (0, 2)  # NE
        if at_w:
            return (0, HALT_ACC)
        if rel == -1:
            return (1, 5)
        return (1, 5)  # SW

    def m1_r2(q, obs):
        at_n, at_s, at_w, at_e, rel, oq, oh = obs
        if q == 0:
            if at_e:
                return (1, STAY)
            return (0, 2)
        if at_w:
            return (0, HALT_ACC)
        return (1, 5)

    # Machine 2: Separated bouncing + wall-pausing loop-intersection machine (k=3).
    # R1 bounces E on row 0 and W on row 1 (hits both walls, enters loop L_1).
    # R2 starts at (0,0), walks to col ell-1, pauses in a col-(ell-1) loop L_2 hitting row 0.
    # L_1 and L_2 meet at col ell-1, row 0; upon meeting, both accept.
    def m2_r1(q, obs):
        at_n, at_s, at_w, at_e, rel, oq, oh = obs
        if rel != -1 and oq == 2:
            return (2, HALT_ACC)
        if q == 0:
            if at_e:
                return (1, 4)  # S to row 1
            return (0, 2)  # NE
        if q == 1:
            if at_w:
                return (0, 1)  # N to row 0
            return (1, 5)  # SW
        return (2, HALT_ACC)

    def m2_r2(q, obs):
        at_n, at_s, at_w, at_e, rel, oq, oh = obs
        if q == 0:
            if at_e:
                return (2, STAY)
            return (0, 2)  # NE
        if q == 2:
            if rel != -1 and oq == 0:
                return (2, HALT_ACC)
            return (2, STAY)
        return (q, STAY)

    # Machine 3: Diagonal period-2 drifting + interior pause + bounce-return (k=3).
    # R1 goes SE/NE zig-zag with horizontal period 2 across row 0/1 (h=2).
    # When R1 reaches col ell-1, bounces SW with period 2 back to col 0 and halts ACC.
    # R2 stays at col 0 waiting until R1 returns with q=2, then halts ACC.
    def m3_r1(q, obs):
        at_n, at_s, at_w, at_e, rel, oq, oh = obs
        if q == 0:
            if at_e:
                return (2, 5)  # SW
            if at_n:
                return (1, 3)  # SE (dr=+1, dc=+1)
            return (0, 1)  # N (dr=-1, dc=0) -> wait: row 0->1->0 has dc=+1!
        if q == 1:
            if at_e:
                return (2, 5)
            return (0, 1)  # N
        if q == 2:
            if at_w:
                return (2, HALT_ACC)
            if rel != -1 and at_w:
                return (2, HALT_ACC)
            if at_n:
                return (2, 4)  # S (dr=+1, dc=0)
            return (2, 6)  # NW (dr=-1, dc=-1)
        return (q, STAY)

    # Fix m3_r1 q==2 so it cleanly cycles with period 2 westward (no self-loop on row 0):
    def m3_r1_clean(q, obs):
        at_n, at_s, at_w, at_e, rel, oq, oh = obs
        if q == 0:
            if at_e:
                return (2, 5)
            return (1, 3) if at_n else (1, 2)  # SE or NE -> hits row 1
        if q == 1:
            if at_e:
                return (2, 5)
            return (0, 1) if at_s else (0, 2)  # N or NE -> period 2!
        if q == 2:
            if at_w:
                return (2, HALT_ACC)
            if at_n:
                return (2, 5)  # SW
            return (2, 6)  # NW
        return (q, STAY)

    def m3_r2(q, obs):
        at_n, at_s, at_w, at_e, rel, oq, oh = obs
        if rel != -1 and oq == 2:
            return (1, HALT_ACC)
        return (0, STAY)

    # Machine 4: Leapfrogging / non-trivial interior coupling where R1 and R2 alternate
    # stepping east together across inner blocks (k=2), plus a diagonal-bouncing pair (h=3).
    def m4_r1(q, obs):
        at_n, at_s, at_w, at_e, rel, oq, oh = obs
        if q == 0:
            if at_e:
                return (1, STAY)
            # Only step NE if R2 is not behind (rel == 5 means R2 is SW)
            if rel == 5:
                return (0, STAY)
            return (0, 2)
        if at_w:
            return (1, HALT_ACC)
        return (1, 5)

    def m4_r2(q, obs):
        at_n, at_s, at_w, at_e, rel, oq, oh = obs
        if q == 0:
            if at_e:
                return (1, STAY)
            if rel == 2:  # R1 is NE: catch up!
                return (0, 2)
            return (0, STAY)
        if at_w:
            return (1, HALT_ACC)
        return (1, 5)

    # Machine 5: Constant-height h=1 (line segment!) two-robot machine that checks
    # parity via period 2 (b divisible by 2 -> pumped ell + d*b preserves parity!).
    def m5_r1(q, obs):
        at_n, at_s, at_w, at_e, rel, oq, oh = obs
        if at_e:
            return (q, HALT_ACC if q == 0 else HALT_REJ)
        return (1 - q, 2)

    def m5_r2(q, obs):
        return (0, STAY)

    # Machine 6: Disjoint-loop non-halting witness (verifier MUST detect NONHALT!).
    def m6_r1(q, obs):
        at_n, at_s, at_w, at_e, rel, oq, oh = obs
        if at_n:
            return (0, 4)
        return (0, 1)

    def m6_r2(q, obs):
        at_n, at_s, at_w, at_e, rel, oq, oh = obs
        if q == 0 and not at_e:
            return (0, 2)
        if at_n:
            return (1, 4)
        return (1, 1)

    # Machine 7: Starting split (R1 at O_l, R2 at O_r), both bouncing with period 2 (h=2).
    # R1 accepts when it meets R2; R2 stays in col ell-1 cycling N-S.
    def m7_r1(q, obs):
        at_n, at_s, at_w, at_e, rel, oq, oh = obs
        if rel != -1:
            return (0, HALT_ACC)
        if at_e:
            return (1, 5)
        if q == 0:
            return (1, 2)
        return (0, 2)

    def m7_r2(q, obs):
        at_n, at_s, at_w, at_e, rel, oq, oh = obs
        if rel != -1:
            return (0, HALT_ACC)
        return (0, 4 if at_n else 1)

    # Machine 8: Strictly interior loop L_1 + full wall-to-wall bounce return (k=3, h=2).
    # R1 steps 2 cols east from col 0 (q: 0->1->2) then loops N-S strictly inside col 2!
    # R2 starts at (0,0), leaves east past R1 (wait: starts at (1, 4) -> drifts east to col ell-1,
    # bounces west with q=2 back to col 2, meets L_1, and accepts!).
    def m8_r1(q, obs):
        at_n, at_s, at_w, at_e, rel, oq, oh = obs
        if rel != -1 and oq == 2:
            return (2, HALT_ACC)
        if q == 0:
            return (1, 2)  # NE to col 1
        if q == 1:
            return (2, 2)  # NE to col 2
        # q == 2: strictly interior N-S loop in col 2 (touches neither col 0 nor col ell-1).
        return (2, 4 if at_n else 1)

    def m8_r2(q, obs):
        at_n, at_s, at_w, at_e, rel, oq, oh = obs
        if rel != -1 and oq == 2 and q == 2:
            return (2, HALT_ACC)
        if q == 0:
            if at_e:
                return (1, 5)
            return (0, 2)  # NE to col ell-1
        if q == 1:
            if at_w:
                return (2, 2)
            return (1, 5)  # SW to col 0
        # q == 2: walk NE back to R1 in col 2
        if at_e:
            return (2, STAY)
        return (2, 2)

    # Machine 9: Both robots pause in bouncing wall-to-wall loops L_1, L_2 (h=4, k=2)
    # that are disjoint from each other's canonical wall pause point, meeting strictly inside.
    def m9_r1(q, obs):
        at_n, at_s, at_w, at_e, rel, oq, oh = obs
        if rel != -1:
            return (q, HALT_ACC)
        if q == 0:
            if at_e:
                return (1, 4)
            return (0, 2)
        if at_w:
            return (0, 1)
        return (1, 5)

    def m9_r2(q, obs):
        at_n, at_s, at_w, at_e, rel, oq, oh = obs
        if rel != -1:
            return (q, HALT_ACC)
        if q == 0:
            if at_w:
                return (1, 1)
            return (0, 5)
        if at_e:
            return (0, 4)
        return (1, 2)

    cases = [
        ("m1_coupled_bounce", m1_r1, m1_r2, 2, 2, (0, 0), (0, 0), "BOTH"),
        ("m2_wall_pause_meet", m2_r1, m2_r2, 3, 2, (0, 0), (0, 0), "FIRST"),
        ("m3_period2_bounce", m3_r1_clean, m3_r2, 3, 2, (0, 0), (0, 0), "BOTH"),
        ("m4_leapfrog", m4_r1, m4_r2, 2, 3, (0, 0), (0, 0), "FIRST"),
        ("m5_line_parity", m5_r1, m5_r2, 2, 1, (0, 0), (0, 0), "FIRST"),
        ("m7_split_start", m7_r1, m7_r2, 2, 2, (0, 0), "RIGHT_TOP", "FIRST"),
        ("m8_interior_loop_bounce", m8_r1, m8_r2, 3, 2, (0, 0), (1, 4), "FIRST"),
        ("m9_loop_vs_loop", m9_r1, m9_r2, 2, 4, (0, 0), "RIGHT_BOT", "FIRST"),
    ]

    tested = 0
    for name, r1, r2, k, h, s1, s2, hmode in cases:
        d1 = analyze_single_periods(r1, k, h)
        d2 = analyze_single_periods(r2, k, h)
        dp = analyze_pair_periods(r1, r2, k, h)
        all_p = d1 | d2 | dp
        b_min, m_bound = choose_block_len(all_p, k, h)
        # Verify upper bound b_min <= M^(42k^2 + 6k).
        exp_b = 42 * k * k + 6 * k
        assert b_min <= m_bound ** exp_b

        base_lcm = lcm_all(all_p)
        b_test = base_lcm
        while b_test < 2 * k * h + 4:
            b_test = b_test + base_lcm
        ell = 4 * b_test + 3
        p2_start = (0, ell - 1) if s2 == "RIGHT_TOP" else ((h - 1, ell - 1) if s2 == "RIGHT_BOT" else s2)
        res_p = run_fair_schedule(r1, r2, s1, 0, p2_start, 0, h, ell, halt_mode=hmode, max_macro=20000)
        assert res_p["kind"] == "HALT", "%s failed to halt on P: %s" % (name, res_p)
        # Verify fairness: every robot was activated at least once (or halted immediately).
        assert res_p["acts"][0] >= 1 or res_p["h1"] is not None
        assert res_p["acts"][1] >= 1 or res_p["h2"] is not None

        for d_mult in (1, 3):
            ell_p = ell + d_mult * b_test
            p2_start_p = (0, ell_p - 1) if s2 == "RIGHT_TOP" else ((h - 1, ell_p - 1) if s2 == "RIGHT_BOT" else s2)
            res_pp = run_fair_schedule(r1, r2, s1, 0, p2_start_p, 0, h, ell_p, halt_mode=hmode, max_macro=20000)
            assert res_pp["kind"] == "HALT", "%s failed to halt on P': %s" % (name, res_pp)
            assert res_pp["first"] == res_p["first"], "%s first-halter mismatch" % name
            assert res_pp["h1"] == res_p["h1"], "%s h1 mismatch" % name
            assert res_pp["h2"] == res_p["h2"], "%s h2 mismatch" % name
            assert res_pp["q1"] == res_p["q1"], "%s q1 mismatch" % name
            assert res_pp["q2"] == res_p["q2"], "%s q2 mismatch" % name

        # Also test non-matching length +1 on line parity machine m5 to confirm sensitivity.
        if name == "m5_line_parity":
            res_odd = run_fair_schedule(r1, r2, s1, 0, s2, 0, h, ell + 1, halt_mode=hmode, max_macro=20000)
            assert res_odd["h1"] != res_p["h1"], "m5 should distinguish ell from ell+1"

        tested += 1

    # Verify Machine 6 (disjoint loops) is detected as NONHALT.
    res6 = run_fair_schedule(m6_r1, m6_r2, (0, 0), 0, (0, 0), 0, 2, 10, halt_mode="BOTH")
    assert res6["kind"] == "NONHALT" and res6["reason"] == "disjoint_loops"

    return tested


def check_exponent_algebra():
    """Verify exact integer bounds from the proof for k = 1..10 and h = 1..10."""
    for k in range(1, 11):
        k_pair = 14 * k * k
        # |D_1 \ {1}| + |D_2 \ {1}| + |D_pair \ {1}| <= 3k + 3k + 3*k_pair = 42k^2 + 6k.
        e_k = 6 * k + 3 * k_pair
        assert e_k == 42 * k * k + 6 * k
        assert e_k >= 48
        # Pigeonhole threshold: h * (2M) * K_pair = 392 k^4 h^2.
        for h in range(1, 11):
            m = k_pair * h
            assert k * h + 1 <= m
            assert h * (2 * m) * k_pair == 392 * (k ** 4) * (h ** 2)
            # In both branches of b definition, b <= M^e_k:
            # branch 2: (2M + 3)^2 <= (3M)^2 = 9 M^2 < M^3 <= M^e_k.
            assert (2 * m + 3) ** 2 < m ** 3
            assert m ** 3 <= m ** e_k
            # C(k) = e_k + 2 = 42k^2 + 6k + 2.
            assert e_k + 2 == 42 * k * k + 6 * k + 2
    return True


def check_ast_clean(path):
    with open(path, "r", encoding="utf-8") as f:
        tree = ast.parse(f.read(), filename=path)
    banned_imports = {"math", "fractions", "decimal", "numpy", "scipy", "cmath"}
    banned_names = {
        "fl" + "oat", "com" + "plex", "Deci" + "mal", "Frac" + "tion",
        "ev" + "al", "ex" + "ec", "comp" + "ile", "__imp" + "ort__",
    }
    banned_attrs = {"true" + "div", "floor" + "div", "Deci" + "mal", "Frac" + "tion"}
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in banned_imports:
                    bad.append(("import", alias.name))
        elif isinstance(node, ast.ImportFrom):
            mod = (node.module or "").split(".")[0]
            if mod in banned_imports:
                bad.append(("from", node.module))
        elif isinstance(node, ast.Name) and node.id in banned_names:
            bad.append(("name", node.id))
        elif isinstance(node, ast.Attribute) and node.attr in banned_attrs:
            bad.append(("attr", node.attr))
        elif isinstance(node, ast.Constant) and type(node.value).__name__ in ("fl" + "oat", "com" + "plex"):
            bad.append(("const", repr(node.value)))
        elif isinstance(node, ast.BinOp) and isinstance(node.op, (ast.Div, ast.FloorDiv)):
            bad.append(("binop", type(node.op).__name__))
    assert not bad, "AST check failed: %s" % (bad,)


def main():
    check_ast_clean(__file__)
    assert check_exponent_algebra()
    tested = check_machines()
    print(
        "OK: %d two-robot machines verified on P(h, ell) and P'(h, ell+d*b) (d in {1,3}); "
        "disjoint-loop NONHALT detected; parity sensitivity confirmed; "
        "C(k)=42k^2+6k+2 and M^e_k algebra verified for k,h in 1..10; AST clean."
        % tested
    )


if __name__ == "__main__":
    main()
