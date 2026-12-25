"""Exact zero-float verifier for Kosa (CJTCS 1999, Art. 9, doi:10.4086/cjtcs.1999.009).

Verifies:
1. The 4-state deterministic, total, prefix-closed ADT T satisfies the hypothesis
   of Theorem 1 (slow-op): GO immediately does not commute with itself.
2. Protocol Pi achieves |SET| = |GO| = 0, satisfies all phase/message invariants,
   and our explicit Case 1a / 1b / 2 / 3 serialization algorithm yields a legal
   serialization tau with tau|p == ops(sigma)|p on:
   - exhaustive reachable executions for n = 2 up to L = 6 calls with adversarial
     message delivery subsets (including out-of-order and simultaneous delivery),
   - n = 1 single-process executions up to L = 6 calls,
   - targeted n = 3 stress executions covering every subcase of Cases 1a/1b/2/3
     (including all rule (2a) and rule (2b) entry paths and same-time call/receive),
   - finite prefixes of infinite-tail patterns (Case 1a, 1b, 2, 3 round-robin).
3. Scope remarks:
   - 2-object remark: all 70 interleavings of the 2-process, 2-object trace on T
     are illegal.
   - Non-deterministic T' remark: hypothesis holds and 0-message local protocol
     produces legal serializations across exhaustive 2-process traces.
"""

from __future__ import annotations

import itertools

# States of the 4-state deterministic ADT T.
S0 = "s0"
S_RHO = "s_rho"
S1 = "s1"
S2 = "s2"
STATES = (S0, S_RHO, S1, S2)

# Transition function: (state, call_name) -> (response, next_state)
DELTA = {
    (S0, "set"): ("()", S_RHO),
    (S0, "go"): ("empty", S1),
    (S_RHO, "set"): ("()", S_RHO),
    (S_RHO, "go"): ("ok", S0),
    (S1, "set"): ("()", S2),
    (S1, "go"): ("empty", S1),
    (S2, "set"): ("()", S2),
    (S2, "go"): ("ok", S2),
}


def is_legal_T(seq: list[tuple[str, str]]) -> bool:
    """Check whether a sequence of (call, resp) operations is legal for T from s0."""
    state = S0
    for call, resp in seq:
        exp_resp, next_state = DELTA[(state, call)]
        if resp != exp_resp:
            return False
        state = next_state
    return True


def check_adt_and_hypothesis() -> None:
    """Verify determinism, totality, prefix-closure, and non-self-commutativity of GO."""
    for st in STATES:
        for call in ("set", "go"):
            assert (st, call) in DELTA
            resp, nxt = DELTA[(st, call)]
            assert nxt in STATES
            if call == "set":
                assert resp == "()"
            else:
                assert resp in ("ok", "empty")

    # Witness for Theorem slow-op: rho = [set()], op = go(ok).
    rho = [("set", "()")]
    op = ("go", "ok")
    assert is_legal_T(rho), "rho must be legal"
    assert is_legal_T(rho + [op]), "rho o op must be legal"
    assert not is_legal_T(rho + [op, op]), "rho o op o op must be illegal"

    # Prefix-closure holds by definition; spot-check all length <= 4 sequences.
    ops = [("set", "()"), ("go", "ok"), ("go", "empty")]
    for k in range(5):
        for seq in itertools.product(ops, repeat=k):
            seq_l = list(seq)
            if is_legal_T(seq_l):
                for p in range(k):
                    assert is_legal_T(seq_l[:p])


# Protocol Pi state representation (immutable tuples for DFS dedup).
# Per-process state: (tok, did_empty, saw_empty, mode)
#   tok: 0 or 1
#   did_empty: bool
#   saw_empty: bool
#   mode: "S0" or "S2"
INIT_PROC = (0, False, False, "S0")


def step_call(
    n: int,
    p: int,
    call: str,
    pstate: tuple[int, bool, bool, str],
) -> tuple[tuple[int, bool, bool, str], str, list[tuple[int, int, str]], str]:
    """Execute a call event at process p.

    Returns (new_pstate, resp, sent_msgs, entry_tag) where:
      sent_msgs is a list of (sender, receiver, msg_type),
      entry_tag is "" or "2a_from_p0_tok0" or "2a_from_p1".
    """
    tok, did_empty, saw_empty, mode = pstate
    msgs: list[tuple[int, int, str]] = []
    entry = ""
    if call == "set":
        resp = "()"
        if mode == "S2":
            new_state = pstate
        elif saw_empty:
            entry = "2a_from_p1" if did_empty else "2a_from_p0_tok0"
            new_state = (tok, did_empty, saw_empty, "S2")
            for q in range(n):
                if q != p:
                    msgs.append((p, q, "UNLOCK"))
        else:
            new_state = (1, did_empty, saw_empty, "S0")
    elif call == "go":
        if mode == "S2":
            resp = "ok"
            new_state = pstate
        elif tok == 1:
            resp = "ok"
            new_state = (0, did_empty, saw_empty, "S0")
        else:
            resp = "empty"
            if not did_empty:
                for q in range(n):
                    if q != p:
                        msgs.append((p, q, "EMPTY"))
            new_state = (0, True, True, "S0")
    else:
        raise ValueError(call)
    return new_state, resp, msgs, entry


def step_recv(
    n: int,
    p: int,
    msg_type: str,
    pstate: tuple[int, bool, bool, str],
) -> tuple[tuple[int, bool, bool, str], list[tuple[int, int, str]], str]:
    """Execute a receive event at process p.

    Returns (new_pstate, sent_msgs, entry_tag) where entry_tag is "" or
    "2a_from_p0_tok1" or "2b".
    """
    tok, did_empty, saw_empty, mode = pstate
    msgs: list[tuple[int, int, str]] = []
    entry = ""
    if msg_type == "EMPTY":
        saw_empty = True
        if mode == "S0" and tok == 1:
            mode = "S2"
            entry = "2a_from_p0_tok1"
            for q in range(n):
                if q != p:
                    msgs.append((p, q, "UNLOCK"))
        new_state = (tok, did_empty, saw_empty, mode)
    elif msg_type == "UNLOCK":
        if mode == "S0":
            entry = "2b"
            mode = "S2"
        new_state = (tok, did_empty, saw_empty, mode)
    else:
        raise ValueError(msg_type)
    return new_state, msgs, entry


def decompose_phase(
    ops_with_phase: list[tuple[str, str, int]],
) -> tuple[list[list[tuple[str, str]]], list[tuple[str, str]], list[tuple[str, str]], list[tuple[str, str]]]:
    """Split a process's ops (call, resp, phase) into:
    (complete_blocks, trailing_T, phase1_ops, phase2_ops).
    """
    p0_ops: list[tuple[str, str]] = []
    p1_ops: list[tuple[str, str]] = []
    p2_ops: list[tuple[str, str]] = []
    last_ph = 0
    for call, resp, ph in ops_with_phase:
        assert ph >= last_ph, "phase must be nondecreasing"
        last_ph = ph
        if ph == 0:
            p0_ops.append((call, resp))
        elif ph == 1:
            assert (call, resp) == ("go", "empty"), "Phase 1 must be purely go(empty)"
            p1_ops.append((call, resp))
        else:
            assert ph == 2
            assert (call, resp) in (("set", "()"), ("go", "ok")), "Phase 2 forbids go(empty)"
            p2_ops.append((call, resp))

    blocks: list[list[tuple[str, str]]] = []
    cur: list[tuple[str, str]] = []
    for call, resp in p0_ops:
        if call == "set":
            cur.append((call, resp))
        else:
            assert (call, resp) == ("go", "ok"), "Phase 0 go must return ok"
            assert len(cur) >= 1, "Phase 0 go(ok) requires preceding set()"
            cur.append((call, resp))
            blocks.append(cur)
            cur = []
    trailing = cur
    for item in trailing:
        assert item == ("set", "()")
    # Invariant: Phase 1 and trailing T cannot both be nonempty.
    assert not (len(p1_ops) > 0 and len(trailing) > 0)
    return blocks, trailing, p1_ops, p2_ops


def construct_serialization(
    n: int,
    histories: list[list[tuple[str, str, int]]],
    entries: list[str],
    force_case1a_pstar: int | None = None,
    p0_choice: int | None = None,
) -> list[tuple[int, str, str]]:
    """Construct tau exactly as in COUNTEREXAMPLE.md (Cases 1a, 1b, 2, 3).

    Each item in tau is (proc_id, call, resp).
    """
    blocks: list[list[list[tuple[str, str]]]] = []
    tails: list[list[tuple[str, str]]] = []
    ph1: list[list[tuple[str, str]]] = []
    ph2: list[list[tuple[str, str]]] = []
    for i in range(n):
        b, t, o1, o2 = decompose_phase(histories[i])
        blocks.append(b)
        tails.append(t)
        ph1.append(o1)
        ph2.append(o2)

    s2_procs = [i for i in range(n) if entries[i].startswith("2a_")]
    has_empty = any(len(ph1[i]) > 0 for i in range(n))
    has_phase2 = any(len(ph2[i]) > 0 or entries[i] != "" for i in range(n))

    tau: list[tuple[int, str, str]] = []
    if not has_empty:
        # Case 1: no go(empty) anywhere.
        assert not has_phase2
        if force_case1a_pstar is not None:
            pstar = force_case1a_pstar
            m = [len(blocks[i]) for i in range(n)]
            max_rounds = max(
                [m[i] for i in range(n)] + [m[i] + len(tails[i]) for i in range(n)]
            )
            for j in range(1, max_rounds + 1):
                for i in range(n):
                    if i != pstar and j <= len(blocks[i]):
                        for c, r in blocks[i][j - 1]:
                            tau.append((i, c, r))
                if j <= len(blocks[pstar]):
                    blk = blocks[pstar][j - 1]
                    for c, r in blk[:-1]:
                        tau.append((pstar, c, r))
                for i in range(n):
                    if i != pstar and j > m[i]:
                        idx = j - m[i] - 1
                        if idx < len(tails[i]):
                            c, r = tails[i][idx]
                            tau.append((i, c, r))
                if j <= len(blocks[pstar]):
                    c, r = blocks[pstar][j - 1][-1]
                    tau.append((pstar, c, r))
        else:
            # Subcase 1b
            for i in range(n):
                for blk in blocks[i]:
                    for c, r in blk:
                        tau.append((i, c, r))
            max_t = max(len(tails[i]) for i in range(n))
            for k in range(max_t):
                for i in range(n):
                    if k < len(tails[i]):
                        c, r = tails[i][k]
                        tau.append((i, c, r))
    elif not has_phase2:
        # Case 2: at least one go(empty), no process enters Phase 2.
        assert len(s2_procs) == 0
        for i in range(n):
            assert len(tails[i]) == 0, "Case 2 forbids trailing T_p"
        for i in range(n):
            for blk in blocks[i]:
                for c, r in blk:
                    tau.append((i, c, r))
        max_e = max(len(ph1[i]) for i in range(n))
        assert max_e >= 1
        for k in range(max_e):
            for i in range(n):
                if k < len(ph1[i]):
                    c, r = ph1[i][k]
                    tau.append((i, c, r))
    else:
        # Case 3: at least one process enters Phase 2.
        assert len(s2_procs) >= 1, "Phase 2 requires S_2 nonempty"
        p0 = p0_choice if p0_choice is not None else s2_procs[0]
        assert p0 in s2_procs

        # Stage 1: all complete Phase 0 blocks.
        for i in range(n):
            for blk in blocks[i]:
                for c, r in blk:
                    tau.append((i, c, r))

        # Stage 2: all Phase 1 ops (must be nonempty).
        stage2_start = len(tau)
        for i in range(n):
            for c, r in ph1[i]:
                tau.append((i, c, r))
        assert len(tau) > stage2_start, "Case 3 Stage 2 must be nonempty"

        # Stage 3: witness set() / T_{p0} from p0.
        q_rem: list[list[tuple[str, str]]] = [[] for _ in range(n)]
        if entries[p0] == "2a_from_p0_tok1":
            assert len(tails[p0]) >= 1
            for c, r in tails[p0]:
                tau.append((p0, c, r))
            q_rem[p0] = list(ph2[p0])
        else:
            assert entries[p0] in ("2a_from_p0_tok0", "2a_from_p1")
            assert len(tails[p0]) == 0
            assert len(ph2[p0]) >= 1 and ph2[p0][0] == ("set", "()")
            tau.append((p0, ph2[p0][0][0], ph2[p0][0][1]))
            q_rem[p0] = list(ph2[p0][1:])

        # Stage 4: round-robin remaining ops.
        for i in range(n):
            if i != p0:
                q_rem[i] = list(tails[i]) + list(ph2[i])
        max_q = max(len(q_rem[i]) for i in range(n))
        for k in range(max_q):
            for i in range(n):
                if k < len(q_rem[i]):
                    c, r = q_rem[i][k]
                    tau.append((i, c, r))

    return tau


def verify_execution(
    n: int,
    histories: list[list[tuple[str, str, int]]],
    entries: list[str],
    sent_empty: frozenset[tuple[int, int]],
    sent_unlock: frozenset[tuple[int, int]],
    force_case1a_pstar: int | None = None,
) -> None:
    """Check message uniqueness, Phase 2 witness, and legal serialization for all p0 choices."""
    # Each sender->receiver gets at most one EMPTY and at most one UNLOCK (tracked via asserts in caller).
    assert len(sent_empty) <= n * (n - 1)
    assert len(sent_unlock) <= n * (n - 1)

    s2_procs = [i for i in range(n) if entries[i].startswith("2a_")]
    if s2_procs:
        # Test EVERY choice of p0 in S_2 (our proof says ANY p0 in S_2 works!).
        choices = s2_procs
    else:
        choices = [None]

    for p0_choice in choices:
        tau = construct_serialization(
            n,
            histories,
            entries,
            force_case1a_pstar=force_case1a_pstar,
            p0_choice=p0_choice,
        )
        # Check legality on T from s0.
        assert is_legal_T([(c, r) for _, c, r in tau]), f"illegal tau: {tau}"
        # Check program order preserved for every process.
        for i in range(n):
            got = [(c, r) for pid, c, r in tau if pid == i]
            exp = [(c, r) for c, r, _ in histories[i]]
            assert got == exp, f"process {i} mismatch: {got} != {exp}"


def exhaustive_explore(n: int, max_calls: int) -> tuple[int, int]:
    """Explore all reachable executions with n processes and up to max_calls calls.

    At each step we may either:
      (a) deliver any single in-flight message (allowing arbitrary reordering and delay >= 0), or
      (b) invoke 'set' or 'go' at any process (provided calls_so_far < max_calls).
    Also checks every terminal execution obtained by flushing all remaining in-flight
    messages (in arbitrary order) at the end, since Kosa requires every sent message
    to eventually be received!
    """
    init_procs = tuple(INIT_PROC for _ in range(n))
    init_hist = tuple(() for _ in range(n))
    init_entries = tuple("" for _ in range(n))
    init_inflight: tuple[tuple[int, int, str], ...] = ()
    init_se: frozenset[tuple[int, int]] = frozenset()
    init_su: frozenset[tuple[int, int]] = frozenset()

    seen = set()
    stack = [(init_procs, init_hist, init_entries, init_inflight, init_se, init_su, 0)]
    total_states = 0
    terminal_checked = 0

    while stack:
        procs, hist, entries, inflight, se, su, calls = stack.pop()
        key = (procs, hist, entries, inflight, calls)
        if key in seen:
            continue
        seen.add(key)
        total_states += 1

        if not inflight:
            # Valid complete execution (all sent messages delivered).
            verify_execution(n, [list(h) for h in hist], list(entries), se, su)
            terminal_checked += 1

        # (a) Deliver any distinct in-flight message.
        seen_msgs = set()
        for idx, msg in enumerate(inflight):
            if msg in seen_msgs:
                continue
            seen_msgs.add(msg)
            _, recv, mtype = msg
            new_ps, out_msgs, entry = step_recv(n, recv, mtype, procs[recv])
            new_procs = list(procs)
            new_procs[recv] = new_ps
            new_entries = list(entries)
            if entry:
                assert new_entries[recv] == ""
                new_entries[recv] = entry
            new_se = se
            new_su = su
            for s, r, mt in out_msgs:
                if mt == "EMPTY":
                    assert (s, r) not in new_se, "duplicate EMPTY"
                    new_se = new_se | {(s, r)}
                else:
                    assert (s, r) not in new_su, "duplicate UNLOCK"
                    new_su = new_su | {(s, r)}
            new_inflight = tuple(sorted(list(inflight[:idx] + inflight[idx + 1 :]) + out_msgs))
            stack.append(
                (tuple(new_procs), hist, tuple(new_entries), new_inflight, new_se, new_su, calls)
            )

        # (b) Issue a call event at any process.
        if calls < max_calls:
            for p in range(n):
                # Record phase of this op based on state at call step.
                _, did_empty, _, mode = procs[p]
                ph = 2 if mode == "S2" else (1 if did_empty else 0)
                new_ps, resp, out_msgs, entry = step_call(n, p, "set", procs[p])
                op_ph = 2 if (ph == 2 or entry != "") else ph
                assert op_ph in (0, 2), "set cannot occur in Phase 1"
                new_procs = list(procs)
                new_procs[p] = new_ps
                new_hist = list(hist)
                new_hist[p] = hist[p] + (("set", resp, op_ph),)
                new_entries = list(entries)
                if entry:
                    assert new_entries[p] == ""
                    new_entries[p] = entry
                new_su = su
                for s, r, mt in out_msgs:
                    assert mt == "UNLOCK"
                    assert (s, r) not in new_su, "duplicate UNLOCK"
                    new_su = new_su | {(s, r)}
                new_inflight = tuple(sorted(list(inflight) + out_msgs))
                stack.append(
                    (tuple(new_procs), tuple(new_hist), tuple(new_entries), new_inflight, se, new_su, calls + 1)
                )

                new_ps, resp, out_msgs, entry = step_call(n, p, "go", procs[p])
                if mode == "S2":
                    op_ph = 2
                elif resp == "ok":
                    op_ph = 0
                else:
                    op_ph = 1
                new_procs = list(procs)
                new_procs[p] = new_ps
                new_hist = list(hist)
                new_hist[p] = hist[p] + (("go", resp, op_ph),)
                new_se = se
                for s, r, mt in out_msgs:
                    assert mt == "EMPTY"
                    assert (s, r) not in new_se, "duplicate EMPTY"
                    new_se = new_se | {(s, r)}
                new_inflight = tuple(sorted(list(inflight) + out_msgs))
                stack.append(
                    (tuple(new_procs), tuple(new_hist), entries, new_inflight, new_se, su, calls + 1)
                )

    return total_states, terminal_checked


def run_trace(n: int, events: list[tuple], force_case1a_pstar: int | None = None) -> None:
    """Execute a scripted event trace and verify the resulting execution.

    Events:
      ("call", p, call_name)
      ("recv", recv_p, sender_p, msg_type)
    """
    procs = [INIT_PROC for _ in range(n)]
    hist: list[list[tuple[str, str, int]]] = [[] for _ in range(n)]
    entries = ["" for _ in range(n)]
    inflight: list[tuple[int, int, str]] = []
    se: frozenset[tuple[int, int]] = frozenset()
    su: frozenset[tuple[int, int]] = frozenset()

    for ev in events:
        if ev[0] == "call":
            _, p, cname = ev
            _, did_empty, _, mode = procs[p]
            new_ps, resp, out_msgs, entry = step_call(n, p, cname, procs[p])
            if cname == "set":
                op_ph = 2 if (mode == "S2" or entry != "") else (1 if did_empty else 0)
            else:
                op_ph = 2 if mode == "S2" else (0 if resp == "ok" else 1)
            procs[p] = new_ps
            hist[p].append((cname, resp, op_ph))
            if entry:
                assert entries[p] == ""
                entries[p] = entry
            for s, r, mt in out_msgs:
                if mt == "EMPTY":
                    assert (s, r) not in se
                    se = se | {(s, r)}
                else:
                    assert (s, r) not in su
                    su = su | {(s, r)}
                inflight.append((s, r, mt))
        elif ev[0] == "recv":
            _, rp, sp, mt = ev
            assert (sp, rp, mt) in inflight, f"msg not in flight: {(sp, rp, mt)}"
            inflight.remove((sp, rp, mt))
            new_ps, out_msgs, entry = step_recv(n, rp, mt, procs[rp])
            procs[rp] = new_ps
            if entry:
                assert entries[rp] == ""
                entries[rp] = entry
            for s, r, omt in out_msgs:
                if omt == "EMPTY":
                    assert (s, r) not in se
                    se = se | {(s, r)}
                else:
                    assert (s, r) not in su
                    su = su | {(s, r)}
                inflight.append((s, r, omt))
        else:
            raise ValueError(ev)

    assert len(inflight) == 0, f"undelivered msgs: {inflight}"
    verify_execution(n, hist, entries, se, su, force_case1a_pstar=force_case1a_pstar)


def check_n3_stress_and_infinite_prefixes() -> int:
    """Stress-test n = 3 covering Cases 1a, 1b, 2, and all Case 3 entry combinations."""
    count = 0

    # Case 1a prefix: p0 runs (set go)^K, p1 runs set^K, p2 runs set go set^K.
    for k in (2, 4, 6):
        evs = []
        for _ in range(k):
            evs.append(("call", 0, "set"))
            evs.append(("call", 0, "go"))
            evs.append(("call", 1, "set"))
        evs.extend([("call", 2, "set"), ("call", 2, "go")])
        for _ in range(k):
            evs.append(("call", 2, "set"))
        run_trace(3, evs, force_case1a_pstar=0)
        count += 1

    # Case 1b: p0 runs set set go set, p1 runs set^5, p2 runs set go set go.
    run_trace(
        3,
        [
            ("call", 0, "set"), ("call", 0, "set"), ("call", 0, "go"), ("call", 0, "set"),
            ("call", 1, "set"), ("call", 1, "set"), ("call", 1, "set"), ("call", 1, "set"), ("call", 1, "set"),
            ("call", 2, "set"), ("call", 2, "go"), ("call", 2, "set"), ("call", 2, "go"),
        ],
    )
    count += 1

    # Case 2: p0 runs set go set go, p1 runs go^5, p2 runs set go go^3, EMPTY delivered before trailing ops.
    run_trace(
        3,
        [
            ("call", 0, "set"), ("call", 0, "go"), ("call", 0, "set"), ("call", 0, "go"),
            ("call", 1, "go"),
            ("call", 2, "set"), ("call", 2, "go"),
            ("recv", 0, 1, "EMPTY"), ("recv", 2, 1, "EMPTY"),
            ("call", 1, "go"), ("call", 1, "go"), ("call", 1, "go"),
            ("call", 2, "go"), ("call", 2, "go"),
            ("recv", 0, 2, "EMPTY"), ("recv", 1, 2, "EMPTY"),
        ],
    )
    count += 1

    # Case 3a: ALL three processes enter via (2a) simultaneously via different subcases!
    # p0: Phase 0 tok=1 + recv(EMPTY) -> 2a_from_p0_tok1
    # p1: Phase 1 + call(set)         -> 2a_from_p1
    # p2: Phase 0 tok=0 + recv(EMPTY) + call(set) -> 2a_from_p0_tok0
    run_trace(
        3,
        [
            ("call", 0, "set"), ("call", 0, "go"), ("call", 0, "set"), ("call", 0, "set"),
            ("call", 1, "go"), ("call", 1, "go"),
            ("call", 2, "set"), ("call", 2, "go"),
            ("recv", 0, 1, "EMPTY"),     # p0 enters 2a_from_p0_tok1
            ("call", 1, "set"),          # p1 enters 2a_from_p1
            ("recv", 2, 1, "EMPTY"),
            ("call", 2, "set"),          # p2 enters 2a_from_p0_tok0
            # Deliver all UNLOCKs in arbitrary order.
            ("recv", 1, 0, "UNLOCK"), ("recv", 2, 0, "UNLOCK"),
            ("recv", 0, 1, "UNLOCK"), ("recv", 2, 1, "UNLOCK"),
            ("recv", 0, 2, "UNLOCK"), ("recv", 1, 2, "UNLOCK"),
            ("call", 0, "go"), ("call", 0, "set"), ("call", 0, "go"),
            ("call", 1, "go"), ("call", 1, "set"), ("call", 1, "go"),
            ("call", 2, "go"), ("call", 2, "set"), ("call", 2, "go"),
        ],
    )
    count += 1

    # Case 3b: p0 triggers 2a_from_p0_tok1; p1 receives UNLOCK in Phase 0 tok=1 (with T_1 nonempty);
    # p2 receives UNLOCK in Phase 1 (with T_2 empty).
    run_trace(
        3,
        [
            ("call", 0, "set"),
            ("call", 1, "set"), ("call", 1, "go"), ("call", 1, "set"),
            ("call", 2, "go"),
            ("recv", 0, 2, "EMPTY"),     # p0 enters 2a_from_p0_tok1
            ("recv", 1, 0, "UNLOCK"),    # p1 enters 2b with tok=1!
            ("recv", 2, 0, "UNLOCK"),    # p2 enters 2b from Phase 1!
            ("recv", 1, 2, "EMPTY"),     # late EMPTY at p1 (no-op in S2)
            ("call", 0, "go"), ("call", 1, "go"), ("call", 2, "go"),
            ("call", 0, "set"), ("call", 1, "go"), ("call", 2, "go"),
        ],
    )
    count += 1

    # Case 3c: p0 triggers 2a_from_p0_tok0 and stops immediately; p1 is in Phase 0 tok=0 (2b);
    # p2 sent EMPTY and enters 2b from Phase 1.
    run_trace(
        3,
        [
            ("call", 2, "go"),
            ("recv", 0, 2, "EMPTY"),
            ("recv", 1, 2, "EMPTY"),
            ("call", 0, "set"),          # p0 enters 2a_from_p0_tok0, no more ops!
            ("recv", 1, 0, "UNLOCK"),    # p1 enters 2b with tok=0
            ("recv", 2, 0, "UNLOCK"),    # p2 enters 2b from Phase 1
            ("call", 1, "go"), ("call", 2, "go"),
        ],
    )
    count += 1

    # Case 3d: p0 triggers 2a_from_p1 and stops immediately after that single set().
    run_trace(
        3,
        [
            ("call", 0, "go"),
            ("call", 1, "set"), ("call", 1, "go"),
            ("call", 2, "set"),
            ("call", 0, "set"),          # p0 enters 2a_from_p1
            ("recv", 1, 0, "EMPTY"),
            ("recv", 2, 0, "EMPTY"),     # p2 also enters 2a_from_p0_tok1
            ("recv", 1, 0, "UNLOCK"),
            ("recv", 2, 0, "UNLOCK"),
            ("recv", 0, 2, "UNLOCK"),
            ("recv", 1, 2, "UNLOCK"),
            ("call", 1, "go"), ("call", 2, "go"),
        ],
    )
    count += 1

    # Same-time tie-break check: p0 has set + recv(EMPTY) in BOTH orders.
    for order in ("set_first", "recv_first"):
        evs = [("call", 1, "go")]
        if order == "set_first":
            evs.extend([("call", 0, "set"), ("recv", 0, 1, "EMPTY")])
        else:
            evs.extend([("recv", 0, 1, "EMPTY"), ("call", 0, "set")])
        evs.extend([("recv", 1, 0, "UNLOCK"), ("call", 0, "go"), ("call", 1, "go")])
        run_trace(2, evs)
        count += 1

    return count


def check_two_object_remark() -> int:
    """Exhaustively check all C(8,4)=70 interleavings of the 2-object trace on T."""
    p1 = [
        ("A", "set", "()"),
        ("B", "go", "empty"),
        ("A", "go", "ok"),
        ("A", "go", "empty"),
    ]
    p2 = [
        ("B", "set", "()"),
        ("A", "go", "empty"),
        ("B", "go", "ok"),
        ("B", "go", "empty"),
    ]
    checked = 0
    for pos1 in itertools.combinations(range(8), 4):
        pos1_set = set(pos1)
        merged = []
        i1 = 0
        i2 = 0
        for idx in range(8):
            if idx in pos1_set:
                merged.append(p1[i1])
                i1 += 1
            else:
                merged.append(p2[i2])
                i2 += 1
        seq_a = [(c, r) for obj, c, r in merged if obj == "A"]
        seq_b = [(c, r) for obj, c, r in merged if obj == "B"]
        assert not (is_legal_T(seq_a) and is_legal_T(seq_b)), f"unexpected legal interleaving: {merged}"
        checked += 1
    assert checked == 70
    return checked


def check_nondet_remark() -> int:
    """Verify the non-deterministic ADT T' (put, take) remark."""

    def is_legal_Tp(seq: list[tuple[str, str]]) -> bool:
        balance = 0
        for call, resp in seq:
            if call == "put" and resp == "()":
                balance += 1
            elif call == "take" and resp == "ok":
                balance -= 1
                if balance < 0:
                    return False
            elif call == "take" and resp == "empty":
                pass
            else:
                return False
        return True

    # Hypothesis of Theorem slow-op.
    assert is_legal_Tp([("put", "()")])
    assert is_legal_Tp([("put", "()"), ("take", "ok")])
    assert not is_legal_Tp([("put", "()"), ("take", "ok"), ("take", "ok")])

    # Every 2-process local trace (0 messages) interleaves legally (e.g., p1 then p2).
    checked = 0
    for l1 in range(5):
        for l2 in range(5):
            for c1s in itertools.product(("put", "take"), repeat=l1):
                h1 = []
                b1 = 0
                for c in c1s:
                    if c == "put":
                        b1 += 1
                        h1.append(("put", "()"))
                    elif b1 >= 1:
                        b1 -= 1
                        h1.append(("take", "ok"))
                    else:
                        h1.append(("take", "empty"))
                for c2s in itertools.product(("put", "take"), repeat=l2):
                    h2 = []
                    b2 = 0
                    for c in c2s:
                        if c == "put":
                            b2 += 1
                            h2.append(("put", "()"))
                        elif b2 >= 1:
                            b2 -= 1
                            h2.append(("take", "ok"))
                        else:
                            h2.append(("take", "empty"))
                    assert is_legal_Tp(h1 + h2)
                    checked += 1
    return checked


def main() -> None:
    check_adt_and_hypothesis()
    print("CHECK 1 PASS: 4-state deterministic total prefix-closed ADT T; GO immediately does not commute with itself.")

    s1, t1 = exhaustive_explore(1, 6)
    print(f"CHECK 2 PASS: n=1 exhaustive (L<=6) states={s1} terminal={t1}")

    s2, t2 = exhaustive_explore(2, 6)
    print(f"CHECK 3 PASS: n=2 exhaustive (L<=6, arbitrary msg delivery) states={s2} terminal={t2}")

    stress = check_n3_stress_and_infinite_prefixes()
    print(f"CHECK 4 PASS: n=3 stress + Case 1a/1b/2/3 + same-time tie-breaks traces={stress}")

    inter = check_two_object_remark()
    print(f"CHECK 5 PASS: 2-object remark all {inter}/70 interleavings illegal.")

    nd = check_nondet_remark()
    print(f"CHECK 6 PASS: non-deterministic T' remark hypothesis + {nd} 2-process traces legal.")

    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
