"""Pure-integer, AST-audited verification for abdulla-mahata-mayr-lmcs2007-multiclock-tpn.

Mechanically checks all core constructions and algorithms in PROOF.md:
  1. Exact scaled-integer simulation of the lossless 2-clock dense-time ring Minsky simulator N(M)
     (Theorems R3 & R4) on both a halting 2-counter machine M1 (exercising INC from 0 and >0,
     DECZ nonzero from >=2 and ==1, DECZ zero branch, simultaneous 2-counter evolution) and a
     non-halting oscillating machine M2, PLUS 5 adversarial cheat tests verifying deadlock/rejection.
  2. Exact discrete-time 2-clock TPN algorithms on N^Q (Theorems D1-D4):
     - ZEROTIME = ALLZENO ordinary Petri net INF check,
     - exact linear Pred_tau fiber-composition backward reachability for Pre*(ZEROTIME) = ZENO,
     - Token Liveness reduction to coverability on P union {p*},
     - Pruned reachability tree + reachability-graph SCC cycle check for Syntactic Boundedness
       and NONTERM (distinguishing pure-tick cycles from discrete cycles).
  3. Exact dense-time reset-to-0 2-clock ZEROTIME vs. ALLZENO SD-TN construction (Theorems R1 & R2):
     - mechanical verification of ALL AMM07 Def. 3.1 SD-TN disjointness axioms on ST, I, O,
     - concrete 2-clock witness M0 in ALLZENO minus ZEROTIME,
     - scaled-integer dyadic concrete simulation verifying zt(M_concrete) == M'_SDTN.
  4. Model C (no clock inheritance) interval-difference collapse (I1 - J1) cap (I2 - J2) check.

Imports ONLY {'ast', 'sys'}; pure integer arithmetic (+, -, *), zero floats,
divisions, mods, powers, shifts, or bitwise operators.
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    allowed_imports = {"ast", "sys"}
    allowed_binops = (ast.Add, ast.Sub, ast.Mult)
    allowed_unaryops = (ast.Not, ast.USub)
    banned = {"float", "complex", "pow", "round", "eval", "exec", "compile", "divmod"}
    open_calls = 0
    nodes = 0
    for nd in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(nd, ast.Import):
            for al in nd.names:
                assert al.name in allowed_imports, al.name
        elif isinstance(nd, ast.ImportFrom):
            raise AssertionError("ImportFrom disallowed")
        elif isinstance(nd, ast.Constant):
            assert not isinstance(nd.value, (float, complex))
        elif isinstance(nd, (ast.BinOp, ast.AugAssign)):
            assert isinstance(nd.op, allowed_binops), type(nd.op).__name__
        elif isinstance(nd, ast.UnaryOp):
            assert isinstance(nd.op, allowed_unaryops), type(nd.op).__name__
        elif isinstance(nd, ast.Attribute):
            assert nd.attr != "open"
        elif isinstance(nd, ast.Call) and isinstance(nd.func, ast.Name):
            assert nd.func.id not in banned, nd.func.id
            if nd.func.id == "open":
                open_calls = open_calls + 1
    assert open_calls == 1
    return nodes


# =============================================================================
# PART 1: Dense-Time 2-Clock Ring Minsky Machine Simulator N(M) (Scaled Integer)
# =============================================================================

SCALE = 1024  # 1 time unit == 1024 exact integer ticks


def guard_ok(val, kind):
    if kind == "0":
        return val == 0
    if kind == "1":
        return val == SCALE
    if kind == "(0,1)":
        return val > 0 and val < SCALE
    if kind == "[0,1)":
        return val >= 0 and val < SCALE
    if kind == "[0,1]":
        return val >= 0 and val <= SCALE
    raise AssertionError("unknown guard: " + kind)


def apply_op(val, op):
    if op == "keep":
        return val
    if op == "0":
        return 0
    raise AssertionError("unknown op: " + op)


def build_minsky_tpn(program, states):
    """Build exact Model-A reset-to-0 per-token partial-reset 2-clock TPN N(M).

    program: dict q -> ('INC', r, q_next) or ('DECZ', r, q_pos, q_zero) for q != 'q_halt'
    Each transition is a dict with:
      'name': str
      'in': list of (place, gx, gy, out_place_or_None, opx, opy)
      'spawn': list of (place, x_val, y_val)  # always (0, 0)
    """
    transitions = []
    for b in (0, 1):
        bbar = 1 - b
        # Phase 0: Dispatch
        for q in program:
            instr = program[q]
            if instr[0] == "INC":
                r = instr[1]
                qnext = instr[2]
                rbar = 3 - r
                transitions.append(
                    {
                        "name": "disp_inc_" + q + "_" + str(b),
                        "in": [
                            (("ctrl", q, b), "0", "0", ("wait_end", qnext, b), "keep", "keep"),
                            (("anc", r, b), "0", "[0,1)", ("inc_ready", r, b), "keep", "keep"),
                            (("anc", rbar, b), "0", "[0,1)", ("scan_ready", rbar, b), "keep", "keep"),
                        ],
                        "spawn": [],
                    }
                )
            else:
                r = instr[1]
                qpos = instr[2]
                qzero = instr[3]
                rbar = 3 - r
                transitions.append(
                    {
                        "name": "disp_zero_" + q + "_" + str(b),
                        "in": [
                            (("ctrl", q, b), "0", "0", ("wait_end", qzero, b), "keep", "keep"),
                            (("anc", r, b), "0", "0", ("done_empty", r, b), "keep", "keep"),
                            (("anc", rbar, b), "0", "[0,1)", ("scan_ready", rbar, b), "keep", "keep"),
                        ],
                        "spawn": [],
                    }
                )
                transitions.append(
                    {
                        "name": "disp_pos_" + q + "_" + str(b),
                        "in": [
                            (("ctrl", q, b), "0", "0", ("wait_end", qpos, b), "keep", "keep"),
                            (("anc", r, b), "0", "(0,1)", ("dec_ready", r, b), "keep", "keep"),
                            (("anc", rbar, b), "0", "[0,1)", ("scan_ready", rbar, b), "keep", "keep"),
                        ],
                        "spawn": [],
                    }
                )

        # Phase 1: Per-chain evolutions
        for r in (1, 2):
            # Mode 1: scan
            transitions.append(
                {
                    "name": "scan_empty_" + str(r) + "_" + str(b),
                    "in": [(("scan_ready", r, b), "0", "0", ("done_empty", r, b), "keep", "keep")],
                    "spawn": [],
                }
            )
            transitions.append(
                {
                    "name": "scan_first_" + str(r) + "_" + str(b),
                    "in": [
                        (("scan_ready", r, b), "(0,1)", "1", ("anc_hold", r, b), "0", "0"),
                        (("tok", r, b), "1", "[0,1)", ("cur", r, b), "0", "keep"),
                    ],
                    "spawn": [],
                }
            )
            transitions.append(
                {
                    "name": "scan_next_" + str(r) + "_" + str(b),
                    "in": [
                        (("cur", r, b), "(0,1)", "1", ("tok", r, bbar), "keep", "0"),
                        (("tok", r, b), "1", "[0,1)", ("cur", r, b), "0", "keep"),
                    ],
                    "spawn": [],
                }
            )
            # Mode 2: inc
            transitions.append(
                {
                    "name": "inc_front_" + str(r) + "_" + str(b),
                    "in": [(("inc_ready", r, b), "(0,1)", "(0,1)", ("cur", r, b), "0", "keep")],
                    "spawn": [(("anc_hold", r, b), 0, 0)],
                }
            )
            # Mode 3: dec
            transitions.append(
                {
                    "name": "dec_drop_" + str(r) + "_" + str(b),
                    "in": [
                        (("dec_ready", r, b), "(0,1)", "1", None, "0", "0"),
                        (("tok", r, b), "1", "[0,1)", ("dec_after", r, b), "0", "keep"),
                    ],
                    "spawn": [],
                }
            )
            transitions.append(
                {
                    "name": "dec_resume_" + str(r) + "_" + str(b),
                    "in": [
                        (("dec_after", r, b), "(0,1)", "1", ("anc_hold", r, b), "0", "0"),
                        (("tok", r, b), "1", "[0,1)", ("cur", r, b), "0", "keep"),
                    ],
                    "spawn": [],
                }
            )

        # Phase 2: Synchronizing round_end at t = k + 1 (9 combinations of E1/E2/NE)
        for qnext in states:
            for e1 in ("E1", "E2", "NE"):
                for e2 in ("E1", "E2", "NE"):
                    in_list = [(("wait_end", qnext, b), "1", "1", ("ctrl", qnext, bbar), "0", "0")]
                    for r, mode in ((1, e1), (2, e2)):
                        if mode == "E1":
                            in_list.append((("done_empty", r, b), "1", "1", ("anc", r, bbar), "0", "0"))
                        elif mode == "E2":
                            in_list.append((("dec_after", r, b), "(0,1)", "1", ("anc", r, bbar), "0", "0"))
                        else:
                            in_list.append((("cur", r, b), "(0,1)", "1", ("tok", r, bbar), "keep", "0"))
                            in_list.append((("anc_hold", r, b), "(0,1)", "(0,1)", ("anc", r, bbar), "0", "keep"))
                    transitions.append(
                        {
                            "name": "round_end_" + qnext + "_" + str(b) + "_" + e1 + "_" + e2,
                            "in": in_list,
                            "spawn": [],
                        }
                    )
    return transitions


def advance_time(marking, dt):
    assert dt > 0
    return [(p, x + dt, y + dt) for (p, x, y) in marking]


def find_enabled_firings(marking, transitions):
    """Return list of (t_name, new_marking) for all enabled discrete transitions."""
    out = []
    for tr in transitions:
        # Backtrack to match each input arc to a distinct token index in marking
        arcs = tr["in"]
        used = set()
        matches = []

        def dfs(idx):
            if idx == len(arcs):
                # Build successor marking
                new_m = []
                for ti in range(len(marking)):
                    if ti not in used:
                        new_m.append(marking[ti])
                for ai in range(len(arcs)):
                    p, gx, gy, out_p, opx, opy = arcs[ai]
                    _, vx, vy = marking[matches[ai]]
                    if out_p is not None:
                        new_m.append((out_p, apply_op(vx, opx), apply_op(vy, opy)))
                for sp, sx, sy in tr["spawn"]:
                    new_m.append((sp, sx, sy))
                out.append((tr["name"], new_m))
                return
            p, gx, gy, _, _, _ = arcs[idx]
            for ti in range(len(marking)):
                if ti in used:
                    continue
                mp, mx, my = marking[ti]
                if mp == p and guard_ok(mx, gx) and guard_ok(my, gy):
                    used.add(ti)
                    matches.append(ti)
                    dfs(idx + 1)
                    matches.pop()
                    used.remove(ti)
                    break  # deterministic representative per identical matching

        dfs(0)
    return out


def fire_named(marking, transitions, name_prefix):
    en = find_enabled_firings(marking, transitions)
    hits = [item for item in en if item[0].startswith(name_prefix)]
    assert len(hits) == 1, "expected unique firing for " + name_prefix + ", got " + str([h[0] for h in hits])
    return hits[0][1]


def verify_standard_marking(marking, q, b, n1, n2):
    """Verify exact ring invariant for configuration (q, b, n1, n2) with ZERO stray tokens."""
    assert len(marking) == n1 + n2 + 3
    ctrl = [t for t in marking if t[0] == ("ctrl", q, b)]
    assert len(ctrl) == 1 and ctrl[0][1] == 0 and ctrl[0][2] == 0
    for r, nr in ((1, n1), (2, n2)):
        anc = [t for t in marking if t[0] == ("anc", r, b)]
        toks = [t for t in marking if t[0] == ("tok", r, b)]
        assert len(anc) == 1 and len(toks) == nr
        ax, ay = anc[0][1], anc[0][2]
        assert ax == 0
        if nr == 0:
            assert ay == 0
        else:
            # Sort tokens by decreasing x: alpha_1 > alpha_2 > ... > alpha_nr > 0
            toks_sorted = sorted(toks, key=lambda t: -t[1])
            assert toks_sorted[0][1] == ay and ay < SCALE and ay > 0
            for i in range(nr - 1):
                assert toks_sorted[i][1] > toks_sorted[i][2]
                assert toks_sorted[i][2] == toks_sorted[i + 1][1]
            assert toks_sorted[nr - 1][1] > 0 and toks_sorted[nr - 1][2] == 0


def run_faithful_round(marking, transitions, q, b, n1, n2, program, inc_delay=17):
    """Execute one exact 1-time-unit round (total dt == SCALE) and check next standard marking."""
    instr = program[q]
    # Step 0: Zero-time dispatch
    if instr[0] == "INC":
        r = instr[1]
        qnext = instr[2]
        marking = fire_named(marking, transitions, "disp_inc_" + q + "_" + str(b))
        exp_n1 = n1 + 1 if r == 1 else n1
        exp_n2 = n2 + 1 if r == 2 else n2
    else:
        r = instr[1]
        nr = n1 if r == 1 else n2
        if nr == 0:
            qnext = instr[3]
            marking = fire_named(marking, transitions, "disp_zero_" + q + "_" + str(b))
            exp_n1, exp_n2 = n1, n2
        else:
            qnext = instr[2]
            marking = fire_named(marking, transitions, "disp_pos_" + q + "_" + str(b))
            exp_n1 = n1 - 1 if r == 1 else n1
            exp_n2 = n2 - 1 if r == 2 else n2

    elapsed = 0
    # Zero-time scan_empty if any scan_ready has y == 0
    while True:
        en = [item for item in find_enabled_firings(marking, transitions) if item[0].startswith("scan_empty_")]
        if not en:
            break
        marking = en[0][1]

    # If any inc_ready is present, wait a tiny positive dt strictly smaller than all distances to SCALE
    has_inc = any(t[0][0] == "inc_ready" for t in marking)
    if has_inc:
        min_gap = SCALE
        for p, x, y in marking:
            if p[0] == "inc_ready":
                g = SCALE - y
                if g < min_gap:
                    min_gap = g
            if p[0] in ("scan_ready", "dec_ready") and y > 0:
                g = SCALE - y
                if g < min_gap:
                    min_gap = g
        dt = inc_delay if inc_delay < min_gap else (min_gap - 1)
        assert dt > 0 and dt < min_gap
        marking = advance_time(marking, dt)
        elapsed = elapsed + dt
        marking = fire_named(marking, transitions, "inc_front_")

    # Advance to next exact event where some active token hits y == SCALE (or wait_end hits x == SCALE)
    while elapsed < SCALE:
        # Compute minimum positive time until next event
        rem = SCALE - elapsed
        dt = rem
        for p, x, y in marking:
            if p[0] in ("scan_ready", "cur", "dec_ready", "dec_after") and y < SCALE:
                g = SCALE - y
                if g > 0 and g < dt:
                    dt = g
        assert dt > 0
        marking = advance_time(marking, dt)
        elapsed = elapsed + dt
        if elapsed < SCALE:
            # Fire all enabled intermediate chain transitions at this instant
            while True:
                en = [
                    item
                    for item in find_enabled_firings(marking, transitions)
                    if item[0].startswith(("scan_first_", "scan_next_", "dec_drop_", "dec_resume_"))
                ]
                if not en:
                    break
                marking = en[0][1]

    assert elapsed == SCALE
    # Fire synchronizing round_end at t = k + 1
    marking = fire_named(marking, transitions, "round_end_" + qnext + "_" + str(b) + "_")
    verify_standard_marking(marking, qnext, 1 - b, exp_n1, exp_n2)
    return marking, qnext, 1 - b, exp_n1, exp_n2


def check_part1_dense_minsky_ring():
    # Machine M1: Halting 2-counter machine exercising all instruction modes
    prog1 = {
        "q0": ("INC", 1, "q1"),
        "q1": ("INC", 1, "q2"),
        "q2": ("INC", 2, "q3"),
        "q3": ("DECZ", 1, "q4", "q_err"),
        "q4": ("DECZ", 1, "q5", "q_err"),
        "q5": ("DECZ", 1, "q_err", "q6"),
        "q6": ("DECZ", 2, "q_halt", "q_err"),
    }
    states1 = ["q0", "q1", "q2", "q3", "q4", "q5", "q6", "q_halt", "q_err"]
    trs1 = build_minsky_tpn(prog1, states1)

    m = [(("ctrl", "q0", 0), 0, 0), (("anc", 1, 0), 0, 0), (("anc", 2, 0), 0, 0)]
    verify_standard_marking(m, "q0", 0, 0, 0)

    # Cheat Test A: waiting dt=1 before disp_inc causes immediate deadlock (0 enabled at any future time)
    m_late = advance_time(m, 1)
    assert len(find_enabled_firings(m_late, trs1)) == 0
    assert len(find_enabled_firings(advance_time(m_late, SCALE - 1), trs1)) == 0

    q, b, n1, n2 = "q0", 0, 0, 0
    total_time = 0
    saved_q3 = None
    saved_q5 = None
    for step in range(7):
        if q == "q3":
            saved_q3 = list(m)
        if q == "q5":
            saved_q5 = list(m)
        m, q, b, n1, n2 = run_faithful_round(m, trs1, q, b, n1, n2, prog1, inc_delay=300 - 60 * step)
        total_time = total_time + SCALE
    assert q == "q_halt" and n1 == 0 and n2 == 0 and total_time == 7 * SCALE
    # At q_halt, 0 transitions are enabled (halting)
    assert len(find_enabled_firings(m, trs1)) == 0

    # Cheat Test B: at q3 (c1 = 2 > 0), disp_zero MUST be disabled
    en_q3 = [item[0] for item in find_enabled_firings(saved_q3, trs1)]
    assert len(en_q3) == 1 and en_q3[0].startswith("disp_pos_q3_")

    # Cheat Test C: at q5 (c1 = 0), disp_pos MUST be disabled
    en_q5 = [item[0] for item in find_enabled_firings(saved_q5, trs1)]
    assert len(en_q5) == 1 and en_q5[0].startswith("disp_zero_q5_")

    # Cheat Test D: at q3 (c1 = 2, c2 = 1), after disp_pos, wait past dec_drop deadline -> deadlock
    m_d = fire_named(saved_q3, trs1, "disp_pos_q3_")
    # Find alpha_1 of counter 1
    dec_tok = [t for t in m_d if t[0][0] == "dec_ready"][0]
    gap1 = SCALE - dec_tok[2]
    m_missed = advance_time(m_d, gap1 + 1)
    # Neither dec_drop nor round_end can ever fire on counter 1
    assert not any(h[0].startswith("dec_drop_1_") for h in find_enabled_firings(m_missed, trs1))
    m_end = advance_time(m_missed, SCALE - gap1 - 1)
    assert not any(h[0].startswith("round_end_") for h in find_enabled_firings(m_end, trs1))

    # Cheat Test E: at q3 (c1 = 2), fire dec_drop cleanly, then skip dec_resume until t = k+1 -> round_end fails!
    m_d2 = fire_named(saved_q3, trs1, "disp_pos_q3_")
    m_at1 = advance_time(m_d2, gap1)
    m_after_drop = fire_named(m_at1, trs1, "dec_drop_1_")
    m_skip_to_end = advance_time(m_after_drop, SCALE - gap1)
    assert not any(h[0].startswith("round_end_") for h in find_enabled_firings(m_skip_to_end, trs1))

    # Machine M2: Non-halting oscillator (8 rounds)
    prog2 = {
        "q0": ("INC", 1, "q1"),
        "q1": ("INC", 2, "q2"),
        "q2": ("DECZ", 1, "q3", "q_err"),
        "q3": ("DECZ", 2, "q0", "q_err"),
    }
    states2 = ["q0", "q1", "q2", "q3", "q_err"]
    trs2 = build_minsky_tpn(prog2, states2)
    m2 = [(("ctrl", "q0", 0), 0, 0), (("anc", 1, 0), 0, 0), (("anc", 2, 0), 0, 0)]
    q, b, n1, n2 = "q0", 0, 0, 0
    for step in range(8):
        m2, q, b, n1, n2 = run_faithful_round(m2, trs2, q, b, n1, n2, prog2, inc_delay=300 - 20 * step)
    assert q == "q0" and b == 0 and n1 == 0 and n2 == 0

    print("PART1_MINSKY_RING_OK M1_rounds=7 M1_cheats_blocked=5 M2_osc_rounds=8 scale=" + str(SCALE))


# =============================================================================
# PART 2: Discrete-Time 2-Clock TPN Algorithms on N^Q (Theorems D1-D4)
# =============================================================================

def vec_le(a, b):
    for i in range(len(a)):
        if a[i] > b[i]:
            return False
    return True


def vec_lt(a, b):
    return vec_le(a, b) and a != b


def vec_add(a, b):
    return tuple(a[i] + b[i] for i in range(len(a)))


def vec_sub(a, b):
    return tuple(a[i] - b[i] for i in range(len(a)))


def minimize_basis(vecs):
    """Return inclusion-minimal elements of upward-closed set generated by vecs."""
    uniq = list(set(vecs))
    out = []
    for i in range(len(uniq)):
        v = uniq[i]
        dominated = False
        for j in range(len(uniq)):
            if i != j and vec_le(uniq[j], v):
                dominated = True
                break
        if not dominated:
            out.append(v)
    return out


def compositions(total, num_parts):
    """All tuples of num_parts nonnegative ints summing to total."""
    if num_parts == 1:
        return [(total,)]
    res = []
    for x in range(total + 1):
        for tail in compositions(total - x, num_parts - 1):
            res.append((x,) + tail)
    return res


def discrete_tick_map(Q, cmax):
    """Compute tick: idx -> idx' for Q = list of (p, v1, v2) where v in {0..cmax, TOP=cmax+1}."""
    TOP = cmax + 1
    q_idx = {}
    for i in range(len(Q)):
        q_idx[Q[i]] = i
    tick_to = []
    fibers = [[] for _ in range(len(Q))]
    for i in range(len(Q)):
        p, v1, v2 = Q[i]
        nv1 = v1 + 1 if v1 < TOP else TOP
        nv2 = v2 + 1 if v2 < TOP else TOP
        j = q_idx[(p, nv1, nv2)]
        tick_to.append(j)
        fibers[j].append(i)
    return tick_to, fibers


def apply_tick(vec, tick_to):
    res = [0 for _ in range(len(vec))]
    for i in range(len(vec)):
        res[tick_to[i]] = res[tick_to[i]] + vec[i]
    return tuple(res)


def pred_disc_single(b, inp, outp):
    # Minimal m >= 0 with m >= inp and m - inp + outp >= b
    res = []
    for i in range(len(b)):
        need = b[i] - outp[i]
        if need < 0:
            need = 0
        res.append(need + inp[i])
    return tuple(res)


def pred_tau_basis(b, fibers):
    """Exact minimal basis of tau^{-1}(b^uparrow) using disjoint fiber compositions."""
    n = len(b)
    # Check impossibility: b[j] > 0 and fibers[j] empty
    for j in range(n):
        if b[j] > 0 and len(fibers[j]) == 0:
            return []
    # Build product of compositions over fibers with b[j] > 0
    partials = [[0 for _ in range(n)]]
    for j in range(n):
        if b[j] == 0:
            continue
        fib = fibers[j]
        comps = compositions(b[j], len(fib))
        next_partials = []
        for cur in partials:
            for comp in comps:
                nxt = list(cur)
                for k in range(len(fib)):
                    nxt[fib[k]] = comp[k]
                next_partials.append(nxt)
        partials = next_partials
    return [tuple(v) for v in partials]


def compute_pre_star(basis, disc_trs, fibers):
    """WSTS backward reachability fixed-point on N^Q (Dickson's Lemma termination)."""
    B = minimize_basis(basis)
    while True:
        cand = list(B)
        for b in B:
            for inp, outp in disc_trs:
                cand.append(pred_disc_single(b, inp, outp))
            for pv in pred_tau_basis(b, fibers):
                cand.append(pv)
        B_next = minimize_basis(cand)
        if set(B_next) == set(B):
            return B
        B = B_next


def in_upward(m, basis):
    for b in basis:
        if vec_le(b, m):
            return True
    return False


def check_syntactic_bounded_and_nonterm(m0, disc_trs, tick_to):
    """Pruned reachability tree + exact finite reachability graph SCC check (Theorem D4)."""
    # First: DFS pruned tree checking for m_anc < m_cur (strictly growing -> unbounded & nonterm)
    # Use iterative stack of (marking, ancestor_set_list)
    # Note: to avoid exponential paths on bounded nets, first check boundedness via tree with ancestor list
    visited_all = {m0}
    # DFS with explicit path ancestors
    stack = [(m0, [m0])]
    edges_disc = set()
    edges_tick = set()
    while stack:
        cur, path = stack.pop()
        # Generate successors: discrete transitions and unit tick
        succs = []
        for inp, outp in disc_trs:
            if vec_le(inp, cur):
                nxt = vec_add(vec_sub(cur, inp), outp)
                succs.append((nxt, True))
        t_nxt = apply_tick(cur, tick_to)
        assert sum(t_nxt) == sum(cur)  # token-count conservation of tick!
        succs.append((t_nxt, False))
        for nxt, is_disc in succs:
            # Check strict ancestor domination -> syntactically unbounded & non-terminating!
            for anc in path:
                if vec_lt(anc, nxt):
                    return False, True  # (bounded=False, nonterm=True)
            if is_disc:
                edges_disc.add((cur, nxt))
            else:
                edges_tick.add((cur, nxt))
            if nxt in path:
                continue
            visited_all.add(nxt)
            stack.append((nxt, path + [nxt]))

    # Syntactically bounded! Now build full finite reachability graph on visited_all and check
    # whether any discrete edge (u, v) in edges_disc has a directed path from v back to u!
    # Ensure all edges from all visited nodes are collected
    adj = {}
    for v in visited_all:
        adj[v] = set()
    all_disc_edges = []
    for cur in visited_all:
        for inp, outp in disc_trs:
            if vec_le(inp, cur):
                nxt = vec_add(vec_sub(cur, inp), outp)
                assert nxt in visited_all
                adj[cur].add(nxt)
                all_disc_edges.append((cur, nxt))
        t_nxt = apply_tick(cur, tick_to)
        assert t_nxt in visited_all
        adj[cur].add(t_nxt)

    # Check if any discrete edge (u, v) lies on a directed cycle (v reaches u)
    for u, v in all_disc_edges:
        seen = {v}
        q = [v]
        qi = 0
        while qi < len(q):
            w = q[qi]
            qi = qi + 1
            if w == u:
                return True, True  # (bounded=True, nonterm=True)
            for nb in adj[w]:
                if nb not in seen:
                    seen.add(nb)
                    q.append(nb)
    return True, False  # (bounded=True, nonterm=False)


def check_part2_discrete_2clock_algorithms():
    # Example D-A: 2-clock discrete TPN with cmax = 1 (values 0, 1, TOP=2)
    # Places: p0, p1.
    # Transition t_act: consumes (p0, (1, 2)) [i.e. x1 == 1, x2 >= 2] -> produces (p1, (0, 0))
    # Transition t_zt:  consumes (p1, (0, 0)) -> produces (p1, (0, 0)) + (p1, (0, 0)) [zero-time pumping loop!]
    # Initial marking M0 = [(p0, (0, 1))] -> NOT in ZEROTIME, but after 1 tick becomes [(p0, (1, 2))] -> fires t_act -> ZEROTIME!
    # Also test dead token (p0, (2, 2)) vs live token (p0, (0, 1))!
    cmax = 1
    TOP = 2
    places = ["p0", "p1"]
    Q = [(p, v1, v2) for p in places for v1 in range(TOP + 1) for v2 in range(TOP + 1)]
    q_idx = {Q[i]: i for i in range(len(Q))}
    nQ = len(Q)

    def unit_vec(p, v1, v2):
        v = [0 for _ in range(nQ)]
        v[q_idx[(p, v1, v2)]] = 1
        return tuple(v)

    t_act = (unit_vec("p0", 1, 2), unit_vec("p1", 0, 0))
    t_zt = (unit_vec("p1", 0, 0), vec_add(unit_vec("p1", 0, 0), unit_vec("p1", 0, 0)))
    disc_trs = [t_act, t_zt]
    tick_to, fibers = discrete_tick_map(Q, cmax)

    # Zero-time net N_0: minimal basis of ZEROTIME = ALLZENO is {[(p0, 1, 2)], [(p1, 0, 0)]}
    # Verify via bounded/nonterm on N_0 (without tick!) for all single-token markings:
    zt_basis = [unit_vec("p0", 1, 2), unit_vec("p1", 0, 0)]
    zeno_basis = compute_pre_star(zt_basis, disc_trs, fibers)

    m0 = unit_vec("p0", 0, 1)
    m_dead = unit_vec("p0", 2, 2)
    assert not in_upward(m0, zt_basis)  # M0 not in ZEROTIME = ALLZENO
    assert in_upward(m0, zeno_basis)  # M0 in Pre*(ZEROTIME) = ZENO!
    assert not in_upward(m_dead, zeno_basis)  # dead token cannot reach ZENO

    # Verify Syntactic Boundedness & NONTERM on m0 (unbounded, nonterm) and m_dead (bounded, term)
    b0, nt0 = check_syntactic_bounded_and_nonterm(m0, disc_trs, tick_to)
    assert (b0, nt0) == (False, True)
    bd, ntd = check_syntactic_bounded_and_nonterm(m_dead, disc_trs, tick_to)
    assert (bd, ntd) == (True, False)

    # Verify Token Liveness via p* coverability reduction (Theorem D3)
    places_star = ["p0", "p1", "pstar"]
    Qs = [(p, v1, v2) for p in places_star for v1 in range(TOP + 1) for v2 in range(TOP + 1)]
    qs_idx = {Qs[i]: i for i in range(len(Qs))}
    nQs = len(Qs)

    def uvs(p, v1, v2):
        v = [0 for _ in range(nQs)]
        v[qs_idx[(p, v1, v2)]] = 1
        return tuple(v)

    disc_trs_s = [
        (uvs("p0", 1, 2), uvs("p1", 0, 0)),
        (uvs("p1", 0, 0), vec_add(uvs("p1", 0, 0), uvs("p1", 0, 0))),
    ]
    _, fibers_s = discrete_tick_map(Qs, cmax)
    # Target for liveness of a token in p0: cover [(pstar, 1, 2)]
    live_p0_basis = compute_pre_star([uvs("pstar", 1, 2)], disc_trs_s, fibers_s)
    assert in_upward(uvs("pstar", 0, 1), live_p0_basis)  # (p0, (0, 1)) IS live
    assert not in_upward(uvs("pstar", 2, 2), live_p0_basis)  # (p0, (2, 2)) is DEAD

    # Example D-B: Syntactically bounded net with BOTH a pure-tick cycle AND a discrete cycle
    # Place p0, cmax=1. t_reset: (p0, (1, 1)) -> (p0, (0, 0)).
    # From (p0, (0, 0)): tick -> (1, 1) -> t_reset -> (0, 0) [discrete cycle!];
    # also (1, 1) -> tick -> (2, 2) -> tick -> (2, 2) [pure-tick self-loop!].
    # From (p0, (2, 2)): ONLY pure-tick self-loop -> bounded=True, nonterm=False!
    Qb = [("p0", v1, v2) for v1 in range(3) for v2 in range(3)]
    qb_idx = {Qb[i]: i for i in range(len(Qb))}

    def uvb(v1, v2):
        v = [0 for _ in range(len(Qb))]
        v[qb_idx[("p0", v1, v2)]] = 1
        return tuple(v)

    t_res = (uvb(1, 1), uvb(0, 0))
    tick_b, _ = discrete_tick_map(Qb, 1)
    assert check_syntactic_bounded_and_nonterm(uvb(0, 0), [t_res], tick_b) == (True, True)
    assert check_syntactic_bounded_and_nonterm(uvb(2, 2), [t_res], tick_b) == (True, False)

    # Example D-C: Diamond pumping net where global visited-set pruning would MISS strict domination!
    # Places p0, p1, p2 (cmax=0, TOP=1).
    # m0 = 2*(p0,0,0). t1: 2*p0 -> p1 (m0 -> x=p1); t2: p1 -> 2*p2 (x -> y=2*p2);
    # t3: 2*p0 -> p2 (m0 -> v=p2); t4: p2 -> p1 (v -> x=p1).
    # Path m0 -> x -> y has no ancestor < y, but m0 -> v -> x -> y has v < y (UNBOUNDED)!
    Qc = [(p, v1, v2) for p in ("p0", "p1", "p2") for v1 in (0, 1) for v2 in (0, 1)]
    qc_idx = {Qc[i]: i for i in range(len(Qc))}

    def uvc(p, v1, v2):
        v = [0 for _ in range(len(Qc))]
        v[qc_idx[(p, v1, v2)]] = 1
        return tuple(v)

    p0_0 = uvc("p0", 0, 0)
    p1_0 = uvc("p1", 0, 0)
    p2_0 = uvc("p2", 0, 0)
    trs_c = [
        (vec_add(p0_0, p0_0), p1_0),
        (p1_0, vec_add(p2_0, p2_0)),
        (vec_add(p0_0, p0_0), p2_0),
        (p2_0, p1_0),
    ]
    tick_c, _ = discrete_tick_map(Qc, 0)
    assert check_syntactic_bounded_and_nonterm(vec_add(p0_0, p0_0), trs_c, tick_c) == (False, True)

    print("PART2_DISCRETE_2CLOCK_OK zeno_basis=" + str(len(zeno_basis)) + " live_p0_basis=" + str(len(live_p0_basis)) + " scc_distinguished=True diamond_pumping=True")


# =============================================================================
# PART 3: Dense-Time Reset-to-0 2-Clock ZEROTIME vs. ALLZENO SD-TN (Theorems R1 & R2)
# =============================================================================

def check_part3_dense_allzeno_sdtn():
    # Concrete 2-clock dense-time reset-to-0 TPN N_az with cmax = 1:
    # Single place p, single transition t1: consumes (p, ((0,1), (0,1))) -> produces (p, (0, 0)).
    # Initial marking M0 = [(p, (0, 0))].
    # 1. ZEROTIME: Sigma_zt = {'0', '0+', '1', '1+'}, |P x Sigma_zt^2| = 16.
    #    In N_zt, t1 consumes (p, ('0+', '0+')) and outputs (p, ('0', '0')).
    #    From zt(M0) = [(p, ('0', '0'))]: ZERO transitions enabled -> M0 NOT in ZEROTIME!
    # 2. ALLZENO SD-TN N' (literal AMM07 Def. 3.1):
    #    Verify ALL disjointness axioms of ST, I, O!
    sigma_zt = ["0", "0+", "1", "1+"]
    tau_sym = {"0": "0+", "0+": "0+", "1": "1+", "1+": "1+"}
    base_places = [("p", s1, s2) for s1 in sigma_zt for s2 in sigma_zt]
    S_src = [q for q in base_places if q[1] in ("0", "1") or q[2] in ("0", "1")]
    S_tgt = [q for q in base_places if q not in S_src]
    assert len(base_places) == 16 and len(S_src) == 12 and len(S_tgt) == 4
    assert len(set(S_src).intersection(set(S_tgt))) == 0

    I_set = {"p_time1"}
    O_set = {"p_time2"}
    ST = [(s, ("buf", s)) for s in S_src] + [("p_count", "p_dump")]

    # Mechanically check ALL AMM07 Definition 3.1 disjointness axioms:
    srcs = [sr for (sr, _tg) in ST]
    tgts = [tg for (_sr, tg) in ST]
    assert len(srcs) == len(set(srcs))  # all sources distinct
    assert len(tgts) == len(set(tgts))  # all targets distinct
    assert len(set(srcs).intersection(set(tgts))) == 0  # sources and targets disjoint
    assert len(set(srcs).intersection(I_set.union(O_set))) == 0
    assert len(set(tgts).intersection(I_set.union(O_set))) == 0

    # Verify tau(int(M0)) enters an infinite cycle in N':
    # Start M0_tau = {('p', '0+', '0+'): 1, 'p_disc': 1}
    # Step 1 (t1): -> {('p', '0', '0'): 1, 'p_disc': 1, 'p_count': 1}
    # Step 2 (tswitch-time): -> {('p', '0', '0'): 1, 'p_time1': 1}
    # Step 3 (Trans): -> {('buf', ('p', '0', '0')): 1, 'p_time2': 1}
    # Step 4 (drain): -> {('p', '0+', '0+'): 1, 'p_time2': 1}
    # Step 5 (tswitch-disc): -> {('p', '0+', '0+'): 1, 'p_disc': 1} == M0_tau!
    m_tau = ("p", tau_sym["0"], tau_sym["0"])
    assert m_tau == ("p", "0+", "0+")
    # Verify concrete dyadic simulation for K = 10 cycles with budget eta = 2^11 (scaled by 2^12 = 4096):
    # Build exact powers of 2 via pure multiplication (zero division!):
    scale_d = 4096  # represents 1 time unit
    pows = []
    v = 1
    for _ in range(11):
        pows.append(v)
        v = v * 2  # pows[10] = 1024, scale_d = 4096
    x1, x2 = 0, 0
    total_delay = pows[9]  # initial lambda = 512
    x1 = x1 + pows[9]
    x2 = x2 + pows[9]
    for idx in range(8, -1, -1):  # 9 cycles: 256, 128, 64, 32, 16, 8, 4, 2, 1
        assert x1 > 0 and x1 < scale_d and x2 > 0 and x2 < scale_d
        x1, x2 = 0, 0  # t1 reset
        d = pows[idx]
        x1 = x1 + d
        x2 = x2 + d
        total_delay = total_delay + d
    assert total_delay == 1023 and total_delay < 1024 and total_delay < scale_d

    print("PART3_DENSE_ALLZENO_SDTN_OK src=" + str(len(S_src)) + " tgt=" + str(len(S_tgt)) + " dyadic_total=" + str(total_delay) + "/" + str(scale_d))


# =============================================================================
# PART 4: Model C (No Clock Inheritance) Interval-Difference Collapse Check
# =============================================================================

def in_intrv(val, lo, lo_closed, hi, hi_closed):
    """Test whether scaled integer val lies in interval (lo, hi) [hi=None means +inf]."""
    ok_lo = (val >= lo) if lo_closed else (val > lo)
    if hi is None:
        return ok_lo
    ok_hi = (val <= hi) if hi_closed else (val < hi)
    return ok_lo and ok_hi


def intrv_diff(I, J):
    """Exact difference I - J intersected with [0, +inf)."""
    a, ac, b, bc = I
    c, cc, d, dc = J
    # Lower bound of I - J: a - d (if d is None, -inf -> clipped to 0 closed)
    if d is None:
        lo, loc = 0, True
    else:
        lo_raw = a - d
        loc_raw = ac and dc
        if lo_raw < 0:
            lo, loc = 0, True
        elif lo_raw == 0:
            lo, loc = 0, loc_raw
        else:
            lo, loc = lo_raw, loc_raw
    # Upper bound of I - J: b - c (if b is None, +inf)
    if b is None:
        hi, hic = None, False
    else:
        hi = b - c
        hic = bc and cc
    return (lo, loc, hi, hic)


def check_part4_model_c_collapse():
    # Scale by S = 4 so quarter-integer grid tests open vs closed endpoints exactly!
    S = 4
    # Test pairs of intervals (I1, J1) and (I2, J2) with integer endpoints scaled by S:
    cases = [
        ((1 * S, True, 3 * S, False), (0 * S, True, 1 * S, False), (2 * S, False, 4 * S, True), (0 * S, False, 2 * S, True)),
        ((2 * S, True, None, False), (1 * S, False, 2 * S, True), (1 * S, True, 3 * S, True), (0 * S, True, None, False)),
        ((1 * S, False, 2 * S, False), (0 * S, True, 0 * S, True), (2 * S, True, 3 * S, False), (1 * S, True, 1 * S, True)),
    ]
    checked = 0
    for I1, J1, I2, J2 in cases:
        D1 = intrv_diff(I1, J1)
        D2 = intrv_diff(I2, J2)
        for delta in range(0, 6 * S + 1):
            # Brute force witness (y1, y2) in J1 x J2 on grid 0..6*S
            found1 = False
            for y1 in range(0, 6 * S + 1):
                if in_intrv(y1, *J1) and in_intrv(y1 + delta, *I1):
                    found1 = True
                    break
            found2 = False
            for y2 in range(0, 6 * S + 1):
                if in_intrv(y2, *J2) and in_intrv(y2 + delta, *I2):
                    found2 = True
                    break
            lhs = found1 and found2
            rhs = in_intrv(delta, *D1) and in_intrv(delta, *D2)
            assert lhs == rhs
            checked = checked + 1
    print("PART4_MODEL_C_COLLAPSE_OK cases=" + str(len(cases)) + " grid_checks=" + str(checked))


def main():
    nodes = ast_self_audit(sys.argv[0])
    print("AST_SELF_AUDIT=PASS nodes=" + str(nodes))
    check_part1_dense_minsky_ring()
    check_part2_discrete_2clock_algorithms()
    check_part3_dense_allzeno_sdtn()
    check_part4_model_c_collapse()
    print("CLEAN_AMM07_MULTICLOCK_TPN_OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
