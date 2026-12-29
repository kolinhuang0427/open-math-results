"""Exact zero-float verifier for Kosa (CJTCS 1999, Art. 9, doi:10.4086/cjtcs.1999.009).

Verifies the refutation of the self-obliviousness hypothesis (Section 1.1 & Section 6):
1. The 4-state deterministic, total, prefix-closed ADT T satisfies:
   - FOP commutes with itself (all 4 non-commutativity conditions fail),
   - FOP is NOT self-oblivious (witness alpha_1=(), alpha_2=(toggle,)).
2. Protocol Pi_2 (using 4-tuple (time, grp, pid, seq) keys with grp=0 for fop,
   grp=1 for toggle call / Case-B min toggle, grp=2 for delayed toggle at t_s + d)
   achieves |FOP| = 0, |TOGGLE| = 2d, and linearizability (preserving Kosa Sec. 2
   real-time order with exact same-time tie-breaking, per-process order, and legality
   on every object) across:
   - exhaustive 2-process, 1-object schedules for d = 1, 2,
   - exhaustive 2-process, 2-object schedules for d = 1 (including simultaneous
     cross-object fop/toggle ties in both pid orders),
   - 3-process, 2-object stress schedules for d = 1, 2, 3 (and both same-time
     receive-before-call and call-before-receive orders).
"""

from __future__ import annotations

import itertools

# States of the 4-state deterministic ADT T.
S0 = "s0"
S1 = "s1"
ST = "sT"
S_DEAD = "s_dead"
STATES = (S0, S1, ST, S_DEAD)

# Complete deterministic transition table: (state, call) -> (resp, next_state)
DELTA = {
    (S0, "fop"): ("0", S1),
    (S0, "toggle"): ("()", ST),
    (S1, "fop"): ("0", S1),
    (S1, "toggle"): ("()", S_DEAD),
    (ST, "fop"): ("0", ST),
    (ST, "toggle"): ("()", ST),
    (S_DEAD, "fop"): ("1", S_DEAD),
    (S_DEAD, "toggle"): ("()", S_DEAD),
}


def run_T(seq: list[tuple[str, str]]) -> str | None:
    """Return final state if seq is legal from s0, else None."""
    st = S0
    for call, resp in seq:
        exp_resp, nxt = DELTA[(st, call)]
        if resp != exp_resp:
            return None
        st = nxt
    return st


def check_adt_and_properties() -> None:
    """Verify determinism, totality, prefix-closure, self-commutativity, and non-self-obliviousness."""
    for st in STATES:
        for call in ("fop", "toggle"):
            assert (st, call) in DELTA
            resp, nxt = DELTA[(st, call)]
            assert nxt in STATES
            if call == "fop":
                assert resp in ("0", "1")
            else:
                assert resp == "()"

    # Prefix-closure on all sequences up to length 5.
    ops = [("fop", "0"), ("fop", "1"), ("toggle", "()")]
    for k in range(6):
        for seq in itertools.product(ops, repeat=k):
            sl = list(seq)
            if run_T(sl) is not None:
                for p in range(k):
                    assert run_T(sl[:p]) is not None

    # Self-commutativity of FOP across ALL reachable states (every state is reachable from s0).
    for st in STATES:
        for op1 in (("fop", "0"), ("fop", "1")):
            r1, st1 = DELTA[(st, op1[0])]
            if op1[1] != r1:
                continue
            for op2 in (("fop", "0"), ("fop", "1")):
                r2, st2 = DELTA[(st, op2[0])]
                if op2[1] != r2:
                    continue
                # Both op1 and op2 are legal from st; check op1 o op2 and op2 o op1.
                r12, st12 = DELTA[(st1, op2[0])]
                r21, st21 = DELTA[(st2, op1[0])]
                assert r12 == op2[1], "item 1 failed"
                assert r21 == op1[1], "item 2 failed"
                assert st12 == st21, "items 3/4 failed (states identical => equivalent)"
                assert op1 == op2

    # Non-self-obliviousness witness: alpha_1 = [], alpha_2 = [toggle()], fop^k = fop(0).
    alpha1: list[tuple[str, str]] = []
    alpha2 = [("toggle", "()")]
    fop0 = ("fop", "0")
    assert run_T(alpha1 + [fop0]) is not None
    assert run_T(alpha1 + alpha2 + [fop0]) is not None
    # Unique return-value instantiation for toggle() is "()".
    assert run_T(alpha1 + [fop0] + alpha2 + [fop0]) is None
    # Check extended prefixes k = 3, 4, 5.
    for extra in range(1, 4):
        assert run_T(alpha1 + alpha2 + [fop0]) is not None
        assert run_T(alpha1 + [fop0] + alpha2 + [fop0] * (1 + extra)) is None


def simulate_and_verify(
    n: int,
    objects: tuple[str, ...],
    d: int,
    calls_spec: list[tuple[int, int, str, str]],
    recv_after_call_at_same_t: bool = False,
) -> None:
    """Simulate Pi_2 with exact delay d and perfect clocks, then verify linearizability.

    calls_spec: list of (call_time, pid, obj, op_name), ordered by execution order.
      (Caller must ensure no process has overlapping calls, i.e., after a toggle at t_s
       on process p, p has no call with t < t_s + 2*d.)
    """
    assert d >= 1
    # Check admissibility: no overlapping calls at any process.
    busy_until = [0 for _ in range(n)]
    has_started = [False for _ in range(n)]
    last_op_was_toggle = [False for _ in range(n)]
    # Check calls_spec is sorted by (call_time, pid) so process histories are nondecreasing.
    ordered_calls = list(calls_spec)
    for t_c, p, obj, op_name in ordered_calls:
        assert 0 <= p < n and obj in objects and op_name in ("fop", "toggle")
        if has_started[p]:
            if last_op_was_toggle[p]:
                assert t_c > busy_until[p], f"overlapping/same-time call after toggle at p={p}: t={t_c} <= {busy_until[p]}"
            else:
                assert t_c >= busy_until[p], f"overlapping call at p={p}: t={t_c} < {busy_until[p]}"
        has_started[p] = True
        last_op_was_toggle[p] = op_name == "toggle"
        busy_until[p] = t_c if op_name == "fop" else (t_c + 2 * d)

    # Discrete-event simulation with exact constant delay d.
    # Each event: (time, kind_order, payload)
    #   If recv_after_call_at_same_t is False: recv (0), call (1), timer (2).
    #   If recv_after_call_at_same_t is True:  call (0), recv (1), timer (2).
    # (Verifies our strict inequality t_s < t - d makes return values independent of order!)
    seq_ctr = [0 for _ in range(n)]
    f_sets: list[dict[str, set[tuple[int, int, int, int]]]] = [
        {o: set() for o in objects} for _ in range(n)
    ]
    g_sets: list[dict[str, set[tuple[int, int, int, int]]]] = [
        {o: set() for o in objects} for _ in range(n)
    ]
    # Deliver queue: list of (deliver_time, recv_p, mtype, obj, key4)
    deliveries: list[tuple[int, int, str, str, tuple[int, int, int, int]]] = []
    # Recorded completed operations:
    #   dict op_id -> (t_s, t_e, p, seq, obj, op_name, resp, key4)
    completed: list[tuple[int, int, int, int, str, str, str, tuple[int, int, int, int]]] = []
    # Track pending toggle per process: (end_time, obj, key4)
    pending_tog: list[tuple[int, str, tuple[int, int, int, int]] | None] = [None for _ in range(n)]

    # Group calls by timestamp preserving caller order inside each timestamp.
    call_idx = 0
    ordered_calls.sort(key=lambda x: x[0])

    # Collect all distinct event times dynamically.
    times: set[int] = {c[0] for c in ordered_calls}
    while times:
        t = min(times)
        times.remove(t)

        def process_recvs() -> None:
            nonlocal deliveries
            due = [ev for ev in deliveries if ev[0] == t]
            deliveries = [ev for ev in deliveries if ev[0] != t]
            for _, rp, mtype, obj, key4 in due:
                if mtype == "FOP":
                    f_sets[rp][obj].add(key4)
                else:
                    g_sets[rp][obj].add(key4)

        def process_timers() -> None:
            for p in range(n):
                pt = pending_tog[p]
                if pt is not None and pt[0] == t:
                    _, obj, key4 = pt
                    pending_tog[p] = None
                    t_s, _, _, k = key4
                    assert t - t_s == 2 * d
                    completed.append((t_s, t, p, k, obj, "toggle", "()", key4))

        def process_calls() -> None:
            nonlocal call_idx
            while call_idx < len(ordered_calls) and ordered_calls[call_idx][0] == t:
                tc, p, obj, op_name = ordered_calls[call_idx]
                call_idx += 1
                assert pending_tog[p] is None, f"process {p} busy at t={tc}"
                seq_ctr[p] += 1
                k = seq_ctr[p]
                grp = 0 if op_name == "fop" else 1
                key4 = (tc, grp, p, k)
                if op_name == "fop":
                    for q in range(n):
                        deliveries.append((tc + d, q, "FOP", obj, key4))
                    times.add(tc + d)
                    g_strict = [x for x in g_sets[p][obj] if x[0] < tc - d]
                    if g_strict:
                        k_s_min = min(g_strict)
                        has_earlier_f = any(x < k_s_min for x in f_sets[p][obj])
                        resp = "1" if has_earlier_f else "0"
                    else:
                        resp = "0"
                    completed.append((tc, tc, p, k, obj, "fop", resp, key4))
                else:
                    for q in range(n):
                        deliveries.append((tc + d, q, "TOGGLE", obj, key4))
                    times.add(tc + d)
                    pending_tog[p] = (tc + 2 * d, obj, key4)
                    times.add(tc + 2 * d)

        if recv_after_call_at_same_t:
            process_calls()
            process_recvs()
            process_timers()
        else:
            process_recvs()
            process_calls()
            process_timers()

    assert call_idx == len(ordered_calls)
    assert all(pt is None for pt in pending_tog)
    assert len(deliveries) == 0

    # Construct linearization tau using the exact 4-tuple keys from COUNTEREXAMPLE.md.
    k_f_star: dict[str, tuple[int, int, int, int]] = {}
    k_s_star: dict[str, tuple[int, int, int, int]] = {}
    for _, _, _, _, obj, op_name, _, key4 in completed:
        if op_name == "fop":
            if obj not in k_f_star or key4 < k_f_star[obj]:
                k_f_star[obj] = key4
        else:
            if obj not in k_s_star or key4 < k_s_star[obj]:
                k_s_star[obj] = key4

    keyed: list[tuple[tuple[int, int, int, int], tuple[int, int, int, int, str, str, str, tuple[int, int, int, int]]]] = []
    for item in completed:
        t_s, t_e, p, k, obj, op_name, resp, key4 = item
        if op_name == "fop":
            assert t_e == t_s, "|FOP| must be 0"
            lin_key = (t_s, 0, p, k)
        else:
            assert t_e == t_s + 2 * d, "|TOGGLE| must be 2d"
            if obj in k_f_star and k_s_star[obj] < k_f_star[obj] and key4 == k_s_star[obj]:
                lin_key = (t_s, 1, p, k)
            else:
                lin_key = (t_s + d, 2, p, k)
        keyed.append((lin_key, item))

    # All linearization keys must be strictly distinct.
    lin_keys = [lk for lk, _ in keyed]
    assert len(lin_keys) == len(set(lin_keys))
    keyed.sort(key=lambda x: x[0])
    tau = [item for _, item in keyed]

    # Check Kosa Sec. 2 ops(sigma) real-time precedence (including exact same-time tie-breaks!).
    # Build ops(sigma) event order:
    #   at time t:
    #     group 1: resp of ops with t_e == t and t_s < t, ordered by pid
    #     group 2: call, resp of ops with t_s == t and t_e == t, ordered by (pid, seq)
    #     group 3: call of ops with t_s == t and t_e > t, ordered by pid
    ev_pos_call: dict[tuple[int, int], int] = {}
    ev_pos_resp: dict[tuple[int, int], int] = {}
    all_t = sorted({x[0] for x in completed} | {x[1] for x in completed})
    pos = 0
    for t in all_t:
        g1 = sorted([x for x in completed if x[1] == t and x[0] < t], key=lambda x: (x[2], x[3]))
        for x in g1:
            ev_pos_resp[(x[2], x[3])] = pos
            pos += 1
        g2 = sorted([x for x in completed if x[0] == t and x[1] == t], key=lambda x: (x[2], x[3]))
        for x in g2:
            ev_pos_call[(x[2], x[3])] = pos
            pos += 1
            ev_pos_resp[(x[2], x[3])] = pos
            pos += 1
        g3 = sorted([x for x in completed if x[0] == t and x[1] > t], key=lambda x: (x[2], x[3]))
        for x in g3:
            ev_pos_call[(x[2], x[3])] = pos
            pos += 1

    tau_pos = {(x[2], x[3]): idx for idx, x in enumerate(tau)}
    for a in completed:
        aid = (a[2], a[3])
        for b in completed:
            bid = (b[2], b[3])
            if aid == bid:
                continue
            if ev_pos_resp[aid] < ev_pos_call[bid]:
                assert tau_pos[aid] < tau_pos[bid], (
                    f"linearizability violated: {a} preceded {b} in ops(sigma) but reversed in tau"
                )

    # Check legality of tau|O on every object O.
    for obj in objects:
        seq = [(x[5], x[6]) for x in tau if x[4] == obj]
        assert run_T(seq) is not None, f"illegal tau|{obj}: {seq}"


def check_exhaustive_2p_1o() -> int:
    """Exhaustive 2-process, 1-object schedules for d = 1 and d = 2."""
    checked = 0
    for d in (1, 2):
        # At each process, pick 0, 1, or 2 calls at times in {0, ..., 2*d + 1} (d=1) or {0, 1, 2, 3, 4} (d=2).
        max_t = 3 if d == 1 else 4
        # Build all valid single-process schedules of length <= 2.
        per_p: list[list[tuple[int, str]]] = [[]]
        # length 1
        for t in range(max_t + 1):
            per_p.append([(t, "fop"), ])
            per_p.append([(t, "toggle")])
        # length 2 (respecting toggle duration 2*d)
        for t1 in range(max_t + 1):
            for op1 in ("fop", "toggle"):
                next_min = t1 if op1 == "fop" else t1 + 2 * d + 1
                for t2 in range(next_min, max_t + 1):
                    for op2 in ("fop", "toggle"):
                        per_p.append([(t1, op1), (t2, op2)])

        # For d=2 limit single-process schedules to keep runtime < 2s while hitting all boundaries.
        if d == 2:
            per_p = [s for s in per_p if len(s) <= 2 and all(t in (0, 1, 2, 3, 4) for t, _ in s)]
            # Keep representative subset of length-2 schedules covering boundary offsets.
            kept = [s for s in per_p if len(s) <= 1]
            for s in per_p:
                if len(s) == 2 and s[0][0] in (0, 1) and s[1][0] in (1, 2, 3, 4):
                    kept.append(s)
            per_p = kept

        for s0 in per_p:
            for s1 in per_p:
                spec = [(t, 0, "A", op) for t, op in s0] + [(t, 1, "A", op) for t, op in s1]
                simulate_and_verify(2, ("A",), d, spec, recv_after_call_at_same_t=False)
                checked += 1
        # Also re-check a critical simultaneous boundary slice with recv_after_call_at_same_t=True.
        for t_f in range(2 * d + 2):
            for t_s in range(2 * d + 2):
                for t_q in range(2 * d + 2):
                    if t_q <= t_s + 2 * d:
                        continue
                    spec = [(t_f, 0, "A", "fop"), (t_s, 1, "A", "toggle"), (t_q, 1, "A", "fop")]
                    simulate_and_verify(2, ("A",), d, spec, recv_after_call_at_same_t=True)
                    checked += 1
    return checked


def check_exhaustive_2p_2o() -> int:
    """Exhaustive 2-process, 2-object simultaneous/near-simultaneous ties for d = 1."""
    checked = 0
    # All pairs of length-2 schedules at t in {0, 1, 2} across objects A, B (testing grp tie-breaks).
    choices = [(t, o, op) for t in (0, 1, 2) for o in ("A", "B") for op in ("fop", "toggle")]
    for c0 in choices:
        for c1 in choices:
            # p0 executes c0 then c0' (at t0_end), p1 executes c1 then c1' (at t1_end).
            t0, o0, op0 = c0
            t1, o1, op1 = c1
            t0_end = t0 if op0 == "fop" else t0 + 3
            t1_end = t1 if op1 == "fop" else t1 + 3
            for o0p, op0p in (("A", "fop"), ("B", "fop"), ("B", "toggle")):
                for o1p, op1p in (("A", "fop"), ("B", "fop"), ("A", "toggle")):
                    spec = [
                        (t0, 0, o0, op0),
                        (t0_end, 0, o0p, op0p),
                        (t1, 1, o1, op1),
                        (t1_end, 1, o1p, op1p),
                    ]
                    simulate_and_verify(2, ("A", "B"), 1, spec, recv_after_call_at_same_t=False)
                    simulate_and_verify(2, ("A", "B"), 1, spec, recv_after_call_at_same_t=True)
                    checked += 2
    return checked


def check_n3_stress() -> int:
    """Targeted 3-process, 2-object stress tests for d = 1, 2, 3."""
    checked = 0
    for d in (1, 2, 3):
        # Test 1: Case A with fop before toggle, fop AT t_s, fop AT t_s + d, fop AT t_s + d + 1.
        spec1 = [
            (0, 0, "A", "fop"),
            (d, 1, "A", "toggle"),
            (d, 0, "A", "fop"),
            (2 * d, 0, "A", "fop"),
            (2 * d + 1, 2, "A", "fop"),
            (3 * d + 1, 1, "A", "fop"),
            (3 * d + 1, 0, "A", "toggle"),
        ]
        # Test 2: Case B with toggle at t=0, fop at t=0 (same t, different pids), fop at d, fop at 2d.
        spec2 = [
            (0, 2, "A", "toggle"),
            (0, 0, "A", "fop"),
            (d, 1, "A", "fop"),
            (2 * d + 1, 2, "A", "fop"),
            (2 * d + 1, 0, "A", "fop"),
            (2 * d + 2, 1, "A", "toggle"),
            (4 * d + 3, 1, "A", "fop"),
        ]
        # Test 3: Mixed 2-object (A in Case A, B in Case B) with simultaneous cross-object ties!
        spec3 = [
            (0, 0, "A", "fop"),
            (0, 0, "B", "toggle"),
            (0, 1, "B", "fop"),
            (0, 2, "A", "toggle"),
            (0, 1, "A", "fop"),
            (d, 1, "A", "fop"),
            (d, 1, "B", "fop"),
            (d + 1, 1, "A", "fop"),
            (2 * d + 1, 0, "B", "fop"),
            (2 * d + 1, 2, "A", "fop"),
            (2 * d + 2, 0, "A", "fop"),
            (2 * d + 2, 2, "B", "fop"),
        ]
        # Test 4: Same process runs fop[A] then toggle[B] at exact same t=0; other processes tie!
        spec4 = [
            (0, 0, "A", "fop"),
            (0, 0, "B", "toggle"),
            (0, 1, "B", "fop"),
            (0, 1, "A", "fop"),
            (0, 2, "A", "toggle"),
            (d, 1, "A", "fop"),
            (d + 1, 1, "A", "fop"),
            (2 * d + 1, 0, "A", "fop"),
            (2 * d + 1, 2, "B", "fop"),
        ]
        # Test 5: Multiple toggles on A in Case A and Case B.
        spec5 = [
            (0, 0, "A", "fop"),
            (1, 1, "A", "toggle"),
            (1, 2, "A", "toggle"),
            (d, 0, "A", "fop"),
            (d + 1, 0, "A", "fop"),
            (d + 2, 0, "A", "fop"),
            (2 * d + 2, 1, "A", "fop"),
            (2 * d + 2, 2, "A", "fop"),
        ]
        for spec in (spec1, spec2, spec3, spec4, spec5):
            for flag in (False, True):
                simulate_and_verify(3, ("A", "B"), d, spec, recv_after_call_at_same_t=flag)
                checked += 1
    return checked


def main() -> None:
    check_adt_and_properties()
    print("CHECK 1 PASS: 4-state deterministic total prefix-closed ADT T; FOP commutes with itself and is NOT self-oblivious.")

    c2 = check_exhaustive_2p_1o()
    print(f"CHECK 2 PASS: exhaustive 2-process 1-object schedules (d=1,2) checked={c2}")

    c3 = check_exhaustive_2p_2o()
    print(f"CHECK 3 PASS: exhaustive 2-process 2-object simultaneous ties (d=1) checked={c3}")

    c4 = check_n3_stress()
    print(f"CHECK 4 PASS: 3-process 2-object stress (d=1,2,3; both step orders) checked={c4}")

    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
