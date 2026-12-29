"""Pure-integer, zero-float, zero-div/mod/pow stdlib verifier for notes/scout-2-proof.md
(de-boer-lmcs2014-actor-futures-release, R1 repaired #3368).

Verifies:
1. Theorem 1 (`Box` + `Ctrl` 2-actor blocking `get`, 2-actor `await f?; get`,
   and 1-actor `await f?; get`, with `Inc` split into two small steps `b!id`
   then `this!run` and uniform `return nil` idle hygiene): exact DAG acyclicity
   on a halting 2CM (counters up to 3), delayed-Box looping 2CM exact state
   correspondence (>=40 macro-steps, zero `%`), and 1-step self-loop check for
   unguarded spinny `await`.
2. Theorem 2 (`release` WSTS + pool-only `await [E=E']`): exact upward
   compatibility (pool + FIFO, non-empty q_0, inert pool `await [x=y]`, plus
   explicit FIFO deadlock CEX for `await [x=y]`), exact pred(uparrow S)
   soundness & completeness for `rel`/`res` in BOTH pool and FIFO modes, and
   an actual truncate-at-(l-1) + new-branch + replay-R simulation starting from
   a concrete `choice=1` (plus-r) trace with brand-new message draining on
   B != A* in BOTH pool and FIFO modes and exact updated injection I'.
"""

import ast
from collections import deque
import sys


# ---------------------------------------------------------------------------
# Part 1: Exact operational semantics for Actor^{fut} (2-actor & 1-actor 2CM)
# ---------------------------------------------------------------------------

def decode_peano(val, gamma, q_box, active_box):
    """Exact decoding of register value; raises AssertionError if malformed."""
    steps = 0
    cur = val
    seen = set()
    while cur != ("var", "nil"):
        assert cur[0] == "fut", f"unexpected value {cur}"
        fid = cur[1]
        assert fid not in seen, "cycle in future chain"
        seen.add(fid)
        assert fid in gamma, f"unknown future {fid}"
        if gamma[fid] is not None:
            cur = gamma[fid]
        else:
            matches = [msg[1] for msg in q_box if msg[0] == "id" and msg[2] == fid]
            if active_box is not None and active_box[0] == "id" and active_box[2] == fid:
                matches.append(active_box[1])
            assert len(matches) == 1, f"unresolved future {fid} has {len(matches)} producers"
            cur = matches[0]
        steps = steps + 1
    return steps


def make_2cm_init(mode):
    nil = ("var", "nil")
    return (1, ((0, None),), None, (("run", nil, nil, 1, 0),), (), None, (), False, mode)


def step_2cm(st, prog, allow_spin_await=False):
    next_fid, g_items, c_act, c_q, c_pool, b_act, b_q, halted, mode = st
    gamma = dict(g_items)
    succs = []

    def freeze_g(g):
        return tuple(sorted(g.items()))

    def add_future(g, nf):
        g2 = dict(g)
        g2[nf] = None
        return nf, freeze_g(g2), nf + 1

    # Ctrl transitions (Inc split into 2 small steps: b!id -> inc_send -> this!run + return nil)
    if c_act is None:
        if c_q:
            msg = c_q[0]
            rest = c_q[1:]
            if msg[0] == "run":
                _, r1, r2, pc, gfid = msg
                succs.append((next_fid, g_items, ("run_eval", r1, r2, pc, gfid), rest, c_pool, b_act, b_q, halted, mode))
            elif msg[0] == "id":
                assert mode == "1actor_await"
                _, v, fid = msg
                succs.append((next_fid, g_items, ("id_ret", v, fid), rest, c_pool, b_act, b_q, halted, mode))
        for idx, susp in enumerate(c_pool):
            _, fid, other_r, which, npc, gfid = susp
            if allow_spin_await or gamma[fid] is not None:
                rem = c_pool[:idx] + c_pool[idx + 1:]
                if gamma[fid] is not None:
                    succs.append((next_fid, g_items, ("get_wait", fid, other_r, which, npc, gfid), c_q, rem, b_act, b_q, halted, mode))
                else:
                    # Spinny re-suspend (1-step self-loop when c_pool has size 1)
                    succs.append((next_fid, g_items, None, c_q, rem + (susp,), b_act, b_q, halted, mode))
    elif c_act[0] == "run_eval":
        _, r1, r2, pc, gfid = c_act
        ins = prog[pc]
        op = ins[0]
        if op == "INC1":
            f, g2, nf = add_future(gamma, next_fid)
            if mode == "1actor_await":
                succs.append((nf, g2, ("inc_send", ("fut", f), r2, pc + 1, gfid), c_q + (("id", r1, f),), c_pool, b_act, b_q, halted, mode))
            else:
                succs.append((nf, g2, ("inc_send", ("fut", f), r2, pc + 1, gfid), c_q, c_pool, b_act, b_q + (("id", r1, f),), halted, mode))
        elif op == "INC2":
            f, g2, nf = add_future(gamma, next_fid)
            if mode == "1actor_await":
                succs.append((nf, g2, ("inc_send", r1, ("fut", f), pc + 1, gfid), c_q + (("id", r2, f),), c_pool, b_act, b_q, halted, mode))
            else:
                succs.append((nf, g2, ("inc_send", r1, ("fut", f), pc + 1, gfid), c_q, c_pool, b_act, b_q + (("id", r2, f),), halted, mode))
        elif op == "DEC1":
            k = ins[1]
            if r1 == ("var", "nil"):
                g_ret = dict(gamma)
                g_ret[next_fid] = None
                g_ret[gfid] = ("var", "nil")
                succs.append((next_fid + 1, freeze_g(g_ret), None, c_q + (("run", r1, r2, k, next_fid),), c_pool, b_act, b_q, halted, mode))
            else:
                nxt = "get_wait" if mode == "2actor_get" else "await_wait"
                succs.append((next_fid, g_items, (nxt, r1[1], r2, 1, pc + 1, gfid), c_q, c_pool, b_act, b_q, halted, mode))
        elif op == "DEC2":
            k = ins[1]
            if r2 == ("var", "nil"):
                g_ret = dict(gamma)
                g_ret[next_fid] = None
                g_ret[gfid] = ("var", "nil")
                succs.append((next_fid + 1, freeze_g(g_ret), None, c_q + (("run", r1, r2, k, next_fid),), c_pool, b_act, b_q, halted, mode))
            else:
                nxt = "get_wait" if mode == "2actor_get" else "await_wait"
                succs.append((next_fid, g_items, (nxt, r2[1], r1, 2, pc + 1, gfid), c_q, c_pool, b_act, b_q, halted, mode))
        elif op == "HALT":
            g_ret = dict(gamma)
            g_ret[gfid] = ("var", "nil")
            succs.append((next_fid, freeze_g(g_ret), None, c_q, c_pool, b_act, b_q, True, mode))
        else:
            raise AssertionError(f"bad op {op}")
    elif c_act[0] == "inc_send":
        _, nr1, nr2, npc, gfid = c_act
        g_ret = dict(gamma)
        g_ret[next_fid] = None
        g_ret[gfid] = ("var", "nil")
        succs.append((next_fid + 1, freeze_g(g_ret), None, c_q + (("run", nr1, nr2, npc, next_fid),), c_pool, b_act, b_q, halted, mode))
    elif c_act[0] == "get_wait":
        _, fid, other_r, which, npc, gfid = c_act
        if gamma[fid] is not None:
            p = gamma[fid]
            nr1, nr2 = (p, other_r) if which == 1 else (other_r, p)
            g_ret = dict(gamma)
            g_ret[next_fid] = None
            g_ret[gfid] = ("var", "nil")
            succs.append((next_fid + 1, freeze_g(g_ret), None, c_q + (("run", nr1, nr2, npc, next_fid),), c_pool, b_act, b_q, halted, mode))
    elif c_act[0] == "await_wait":
        _, fid, other_r, which, npc, gfid = c_act
        if gamma[fid] is not None:
            succs.append((next_fid, g_items, ("get_wait", fid, other_r, which, npc, gfid), c_q, c_pool, b_act, b_q, halted, mode))
        else:
            succs.append((next_fid, g_items, None, c_q, c_pool + (c_act,), b_act, b_q, halted, mode))
    elif c_act[0] == "id_ret":
        _, v, fid = c_act
        g_ret = dict(gamma)
        g_ret[fid] = v
        succs.append((next_fid, freeze_g(g_ret), None, c_q, c_pool, b_act, b_q, halted, mode))

    # Box transitions (2-actor modes)
    if mode != "1actor_await":
        if b_act is None:
            if b_q:
                msg = b_q[0]
                succs.append((next_fid, g_items, c_act, c_q, c_pool, ("id_ret", msg[1], msg[2]), b_q[1:], halted, mode))
        else:
            _, v, fid = b_act
            g_ret = dict(gamma)
            g_ret[fid] = v
            succs.append((next_fid, freeze_g(g_ret), c_act, c_q, c_pool, None, b_q, halted, mode))

    return succs


def run_2cm_ref(prog, max_steps=60):
    pc, r1, r2 = 1, 0, 0
    trace = [(pc, r1, r2)]
    for _ in range(max_steps):
        ins = prog[pc]
        op = ins[0]
        if op == "INC1":
            r1 = r1 + 1; pc = pc + 1
        elif op == "INC2":
            r2 = r2 + 1; pc = pc + 1
        elif op == "DEC1":
            if r1 == 0:
                pc = ins[1]
            else:
                r1 = r1 - 1; pc = pc + 1
        elif op == "DEC2":
            if r2 == 0:
                pc = ins[1]
            else:
                r2 = r2 - 1; pc = pc + 1
        elif op == "HALT":
            return trace, True
        trace.append((pc, r1, r2))
    return trace, False


def check_theorem1():
    halting_prog = {
        1: ("INC1",),
        2: ("INC1",),
        3: ("INC1",),
        4: ("INC2",),
        5: ("INC2",),
        6: ("DEC1", 8),
        7: ("DEC1", 8),
        8: ("DEC1", 10),
        9: ("DEC1", 10),
        10: ("DEC2", 12),
        11: ("DEC2", 12),
        12: ("DEC2", 13),
        13: ("HALT",),
    }
    ref_trace, ref_halts = run_2cm_ref(halting_prog)
    assert ref_halts

    total_states = 0
    for mode in ("2actor_get", "2actor_await", "1actor_await"):
        init = make_2cm_init(mode)
        seen = {init}
        q = deque([init])
        terminals = 0
        while q:
            st = q.popleft()
            _, g_items, c_act, c_q, c_pool, b_act, b_q, halted, _ = st
            gamma = dict(g_items)
            if c_act is not None and c_act[0] == "run_eval":
                _, r1, r2, pc, _ = c_act
                b_msg = None if b_act is None else ("id", b_act[1], b_act[2])
                q_all = b_q if mode != "1actor_await" else c_q
                v1 = decode_peano(r1, gamma, q_all, b_msg)
                v2 = decode_peano(r2, gamma, q_all, b_msg)
                assert (pc, v1, v2) in ref_trace
            succs = step_2cm(st, halting_prog, allow_spin_await=False)
            if not succs:
                assert halted, f"deadlock in {mode}: {st}"
                assert c_act is None and not c_q and not c_pool and b_act is None and not b_q
                terminals = terminals + 1
            for s2 in succs:
                if s2 not in seen:
                    seen.add(s2)
                    q.append(s2)
        assert terminals == 1
        # Verify DAG (acyclic) via Kahn's algorithm
        indeg = {s: 0 for s in seen}
        for s in seen:
            for s2 in step_2cm(s, halting_prog, allow_spin_await=False):
                indeg[s2] = indeg[s2] + 1
        zero_q = deque([s for s, d in indeg.items() if d == 0])
        visited = 0
        while zero_q:
            s = zero_q.popleft()
            visited = visited + 1
            for s2 in step_2cm(s, halting_prog, allow_spin_await=False):
                indeg[s2] = indeg[s2] - 1
                if indeg[s2] == 0:
                    zero_q.append(s2)
        assert visited == len(seen), f"cycle detected in {mode}"
        total_states = total_states + len(seen)

    # Non-halting 2CM: 1: INC1, 2: INC2, 3: DEC1->6, 4: DEC2->6, 5: DEC1->1
    # Loops forever: (1,0,0)->(2,1,0)->(3,1,1)->(4,0,1)->(5,0,0)->(1,0,0)
    loop_prog = {
        1: ("INC1",),
        2: ("INC2",),
        3: ("DEC1", 6),
        4: ("DEC2", 6),
        5: ("DEC1", 1),
        6: ("HALT",),
    }
    loop_ref, loop_halts = run_2cm_ref(loop_prog, max_steps=20)
    assert not loop_halts
    for mode in ("2actor_get", "2actor_await", "1actor_await"):
        st = make_2cm_init(mode)
        seen_pcs = []
        for _ in range(300):
            _, g_items, c_act, c_q, c_pool, b_act, b_q, halted, _ = st
            assert not halted
            if c_act is not None and c_act[0] == "run_eval":
                _, r1, r2, pc, _ = c_act
                gamma = dict(g_items)
                b_msg = None if b_act is None else ("id", b_act[1], b_act[2])
                q_all = b_q if mode != "1actor_await" else c_q
                v1 = decode_peano(r1, gamma, q_all, b_msg)
                v2 = decode_peano(r2, gamma, q_all, b_msg)
                seen_pcs.append((pc, v1, v2))
            succs = step_2cm(st, loop_prog, allow_spin_await=False)
            assert succs, f"unexpected deadlock in looping {mode}: {st}"
            st = succs[0]
        assert len(seen_pcs) >= 40
        phase = 0
        for triple in seen_pcs:
            assert triple == loop_ref[phase], f"{mode} mismatch at phase {phase}: {triple} vs {loop_ref[phase]}"
            phase = 0 if phase == 4 else phase + 1

    # Unguarded/spinny await exhibits a 1-step self-loop even on a halting 2CM
    spin_prog = {1: ("INC1",), 2: ("DEC1", 3), 3: ("HALT",)}
    st = make_2cm_init("2actor_await")
    found_spin = False
    seen_spin = set()
    q_spin = deque([st])
    while q_spin and len(seen_spin) < 300:
        s = q_spin.popleft()
        if s in seen_spin:
            continue
        seen_spin.add(s)
        for s2 in step_2cm(s, spin_prog, allow_spin_await=True):
            if s2 == s:
                found_spin = True
                break
            q_spin.append(s2)
        if found_spin:
            break
    assert found_spin, "expected unguarded await 1-step self-resumption loop"
    return total_states


# ---------------------------------------------------------------------------
# Part 2: Exact WSTS & B1/B2 checks for Theorem 2 (Actor^{rel} pool & FIFO)
# ---------------------------------------------------------------------------

def equiv_proc(p1, p2):
    if p1 == p2 == "0":
        return True
    if not (isinstance(p1, tuple) and isinstance(p2, tuple)):
        return False
    if p1[0] != p2[0]:
        return False
    if p1[0] == "rel":
        return equiv_proc(p1[1], p2[1])
    if p1[0] == "await_eq":
        # ("await_eq", v1, v2, cont)
        return equiv_vals((p1[1], p1[2]), (p2[1], p2[2])) and equiv_proc(p1[3], p2[3])
    if p1[0] == "invk":
        return p1[1] == p2[1] and p1[2] == p2[2] and equiv_vals(p1[3], p2[3]) and equiv_proc(p1[4], p2[4])
    if p1[0] == "msg":
        return p1[1] == p2[1] and equiv_vals(p1[2], p2[2])
    if p1[0] == "cont":
        return equiv_proc(p1[1], p2[1])
    raise AssertionError(f"bad term {p1}")


def equiv_vals(vs1, vs2):
    if len(vs1) != len(vs2):
        return False
    m12 = {}
    m21 = {}
    for a, b in zip(vs1, vs2):
        if a[0] != b[0]:
            return False
        if a[0] == "C":
            if a[1] != b[1]:
                return False
        else:
            if a[1] in m12 and m12[a[1]] != b[1]:
                return False
            if b[1] in m21 and m21[b[1]] != a[1]:
                return False
            m12[a[1]] = b[1]
            m21[b[1]] = a[1]
    return True


def subseq_le(q1, q2):
    j = 0
    for x in q1:
        while j < len(q2) and not equiv_proc(x, q2[j]):
            j = j + 1
        if j == len(q2):
            return False
        j = j + 1
    return True


def multiset_le(s1, s2):
    used = [False for _ in range(len(s2))]
    def dfs(i):
        if i == len(s1):
            return True
        for j in range(len(s2)):
            if not used[j] and equiv_proc(s1[i], s2[j]):
                used[j] = True
                if dfs(i + 1):
                    return True
                used[j] = False
        return False
    return dfs(0)


def check_theorem2():
    cls = "C"

    def body(m, args):
        if m == "m":
            return ("rel", ("invk", cls, "n", args, "0"))
        if m == "n":
            return ("rel", "0")
        if m == "k":
            return ("invk", cls, "n", args, ("rel", "0"))
        raise AssertionError(m)

    def drain_to_idle_pool(p, q, pool):
        while p != "0":
            if p[0] == "rel":
                pool = pool + (p[1],)
                p = "0"
            elif p[0] == "await_eq":
                if p[1] == p[2]:
                    p = p[3]
                else:
                    pool = pool + (p,)
                    p = "0"
            elif p[0] == "invk":
                _, tcls, m, args, cont = p
                assert tcls == cls
                q = q + (("msg", m, args),)
                p = cont
        return p, q, pool

    def drain_to_idle_fifo(p, q):
        while p != "0":
            if p[0] == "rel":
                q = q + (("cont", p[1]),)
                p = "0"
            elif p[0] == "invk":
                _, tcls, m, args, cont = p
                assert tcls == cls
                q = q + (("msg", m, args),)
                p = cont
        return p, q

    # B1 checks:
    # (a) Pool mode: inert await [x=y] in pool S does NOT block inst on m(a)!
    false_await = ("await_eq", ("v", 10), ("v", 11), "0")
    p_small = ("0", (("msg", "m", (("v", 1),)),), ())
    p_big = ("0", (("msg", "m", (("v", 4),)),), (false_await,))
    assert subseq_le(p_small[1], p_big[1]) and multiset_le(p_small[2], p_big[2])
    p_small2 = (body("m", (("v", 1),)), (), ())
    p_big2 = (body("m", (("v", 4),)), (), (false_await,))
    assert equiv_proc(p_small2[0], p_big2[0]) and subseq_le(p_small2[1], p_big2[1]) and multiset_le(p_small2[2], p_big2[2])

    # (b) FIFO mode counterexample confirming why await [x=y] must be excluded from FIFO queues:
    def fifo_head_enabled(st):
        p_s, q_s = st
        if p_s != "0":
            return True
        if not q_s:
            return False
        hd = q_s[0]
        if hd[0] == "msg":
            return True
        if hd[0] == "cont" and isinstance(hd[1], tuple) and hd[1][0] == "await_eq":
            return hd[1][1] == hd[1][2]
        return True

    assert fifo_head_enabled(("0", (("msg", "m", (("v", 1),)),)))
    assert not fifo_head_enabled(("0", (("cont", false_await), ("msg", "m", (("v", 1),)))))

    # Upward compatibility in pool mode with non-empty q_0
    s1 = ("0", (("msg", "m", (("v", 1),)),), ("0",))
    s1p = ("0", (("msg", "k", (("v", 2),)), ("msg", "n", (("v", 3),)), ("msg", "m", (("v", 4),)), ("msg", "n", (("v", 2),))), ("0",))
    assert subseq_le(s1[1], s1p[1]) and multiset_le(s1[2], s1p[2])
    s2 = (body("m", (("v", 1),)), (), ("0",))
    p, q, pool = s1p
    while not equiv_proc(q[0], s1[1][0]):
        hd = q[0]; q = q[1:]
        p, q, pool = drain_to_idle_pool(body(hd[1], hd[2]), q, pool)
    hd = q[0]; q = q[1:]
    s2p = (body(hd[1], hd[2]), q, pool)
    assert equiv_proc(s2[0], s2p[0]) and subseq_le(s2[1], s2p[1]) and multiset_le(s2[2], s2p[2])

    # Upward compatibility for rel and res in pool mode
    r2 = ("0", s2[1], s2[2] + (s2[0][1],))
    r2p = ("0", s2p[1], s2p[2] + (s2p[0][1],))
    assert equiv_proc(r2[0], r2p[0]) and subseq_le(r2[1], r2p[1]) and multiset_le(r2[2], r2p[2])
    res2 = (r2[2][1], r2[1], (r2[2][0],))
    idx = next(i for i, e in enumerate(r2p[2]) if equiv_proc(res2[0], e))
    res2p = (r2p[2][idx], r2p[1], r2p[2][:idx] + r2p[2][idx + 1:])
    assert equiv_proc(res2[0], res2p[0]) and subseq_le(res2[1], res2p[1]) and multiset_le(res2[2], res2p[2])

    # Upward compatibility in FIFO mode on q_0 containing both msg and cont
    f1 = ("0", (("cont", ("invk", cls, "n", (("v", 1),), "0")), ("msg", "n", (("v", 2),))))
    f1p = ("0", (("msg", "k", (("v", 9),)), ("cont", ("rel", "0")), ("cont", ("invk", cls, "n", (("v", 5),), "0")), ("msg", "n", (("v", 6),))))
    assert subseq_le(f1[1], f1p[1])
    f2 = (f1[1][0][1], f1[1][1:])
    pf, qf = f1p
    while not equiv_proc(qf[0], f1[1][0]):
        hd = qf[0]; qf = qf[1:]
        pb = body(hd[1], hd[2]) if hd[0] == "msg" else hd[1]
        pf, qf = drain_to_idle_fifo(pb, qf)
    hd = qf[0]; qf = qf[1:]
    f2p = (hd[1], qf)
    assert equiv_proc(f2[0], f2p[0]) and subseq_le(f2[1], f2p[1])

    # pred(uparrow S) soundness AND completeness for BOTH pool and FIFO modes
    rel_conts = ("0", ("invk", cls, "n", (("v", 1),), "0"))

    def pred_rel_res_pool(target):
        p_t, q_t, s_t = target
        basis = []
        if p_t == "0":
            for c in rel_conts:
                basis.append((("rel", c), q_t, s_t))
            for i, c in enumerate(s_t):
                basis.append((("rel", c), q_t, s_t[:i] + s_t[i + 1:]))
        if any(equiv_proc(p_t, c) for c in rel_conts):
            basis.append(("0", q_t, s_t + (p_t,)))
        return basis

    def step_rel_res_pool(st):
        p_s, q_s, s_s = st
        out = []
        if isinstance(p_s, tuple) and p_s[0] == "rel":
            out.append(("0", q_s, s_s + (p_s[1],)))
        if p_s == "0":
            for i, c in enumerate(s_s):
                out.append((c, q_s, s_s[:i] + s_s[i + 1:]))
        return out

    def cfg_le_pool(a, b):
        return equiv_proc(a[0], b[0]) and subseq_le(a[1], b[1]) and multiset_le(a[2], b[2])

    targets = [
        ("0", (), ()),
        ("0", (), ("0",)),
        ("0", (), (("invk", cls, "n", (("v", 1),), "0"), "0")),
        (("invk", cls, "n", (("v", 2),), "0"), (), ("0",)),
    ]
    all_pool = []
    for p_s in ("0", ("rel", "0"), ("rel", ("invk", cls, "n", (("v", 3),), "0"))):
        for s_s in ((), ("0",), (("invk", cls, "n", (("v", 4),), "0"),), ("0", "0")):
            all_pool.append((p_s, (), s_s))

    checks = 2
    for tgt in targets:
        basis = pred_rel_res_pool(tgt)
        for b in basis:
            assert any(cfg_le_pool(tgt, b2) for b2 in step_rel_res_pool(b))
            checks = checks + 1
        for s0 in all_pool:
            if any(cfg_le_pool(tgt, s1) for s1 in step_rel_res_pool(s0)):
                assert any(cfg_le_pool(b, s0) for b in basis)
                checks = checks + 1

    def pred_rel_res_fifo(target):
        p_t, q_t = target
        basis = []
        if p_t == "0":
            for c in rel_conts:
                basis.append((("rel", c), q_t))
            if q_t and q_t[-1][0] == "cont":
                basis.append((("rel", q_t[-1][1]), q_t[:-1]))
        if any(equiv_proc(p_t, c) for c in rel_conts):
            basis.append(("0", (("cont", p_t),) + q_t))
        return basis

    def step_rel_res_fifo(st):
        p_s, q_s = st
        out = []
        if isinstance(p_s, tuple) and p_s[0] == "rel":
            out.append(("0", q_s + (("cont", p_s[1]),)))
        if p_s == "0" and q_s and q_s[0][0] == "cont":
            out.append((q_s[0][1], q_s[1:]))
        return out

    def cfg_le_fifo(a, b):
        return equiv_proc(a[0], b[0]) and subseq_le(a[1], b[1])

    fifo_targets = [
        ("0", ()),
        ("0", (("cont", "0"),)),
        ("0", (("msg", "n", (("v", 1),)), ("cont", ("invk", cls, "n", (("v", 1),), "0")))),
        (("invk", cls, "n", (("v", 2),), "0"), (("msg", "n", (("v", 1),)),)),
    ]
    c0 = ("cont", "0")
    c1 = ("cont", ("invk", cls, "n", (("v", 3),), "0"))
    mn = ("msg", "n", (("v", 4),))
    all_fifo = []
    for p_s in ("0", ("rel", "0"), ("rel", ("invk", cls, "n", (("v", 5),), "0"))):
        for q_s in ((), (c0,), (c1,), (mn,), (c0, mn), (mn, c1), (c1, c0)):
            all_fifo.append((p_s, q_s))
    for tgt in fifo_targets:
        basis = pred_rel_res_fifo(tgt)
        for b in basis:
            assert any(cfg_le_fifo(tgt, b2) for b2 in step_rel_res_fifo(b))
            checks = checks + 1
        for s0 in all_fifo:
            if any(cfg_le_fifo(tgt, s1) for s1 in step_rel_res_fifo(s0)):
                assert any(cfg_le_fifo(b, s0) for b in basis), f"FIFO incomplete: {s0} for {tgt}"
                checks = checks + 1

    # B2: Actual truncate-at-(l-1) + new-branch + replay-R simulation starting from
    # a concrete trace that took choice=1 (plus-r) at step l=3 on actor 0 (A*):
    # - Phase 1 (plus-l at l=3) emits a BRAND-NEW message `p` onto actor B=2 AHEAD of
    #   a replayed message `n` from R sent by actor D=1 (testing B != A* queue draining
    #   in BOTH pool and FIFO modes!).
    # - Asserts the exact updated injection I' matches every surviving & replayed label!
    def run_dec_step(actors, idx, fifo_mode, choice=0, prefer_pool=False):
        cls_a, aid, (seq, proc), q_a, pool_a = actors[idx]
        if proc == "0":
            if not fifo_mode and prefer_pool and pool_a:
                pseq, pproc = pool_a[0]
                actors[idx][4] = pool_a[1:]
                nseq = pseq[:-1] + (pseq[-1] + 1,)
                actors[idx][2] = (nseq, pproc)
                return ("res", nseq)
            if q_a:
                hd = q_a[0]
                if hd[0] == "cont":
                    assert fifo_mode
                    _, (pseq, pproc) = hd
                    actors[idx][3] = q_a[1:]
                    nseq = pseq[:-1] + (pseq[-1] + 1,)
                    actors[idx][2] = (nseq, pproc)
                    return ("res", nseq)
                mname, args, mseq, taid = hd
                actors[idx][3] = q_a[1:]
                nseq = mseq + (0,)
                if mname == "m":
                    bproc = ("rel", ("invk", args[0], "n", (taid,), "0"))
                elif mname == "p":
                    bproc = ("rel", "0")
                else:
                    bproc = ("rel", "0")
                actors[idx][2] = (nseq, bproc)
                return ("inst", nseq, mname)
            if not fifo_mode and pool_a:
                pseq, pproc = pool_a[0]
                actors[idx][4] = pool_a[1:]
                nseq = pseq[:-1] + (pseq[-1] + 1,)
                actors[idx][2] = (nseq, pproc)
                return ("res", nseq)
            return None
        nseq = seq[:-1] + (seq[-1] + 1,)
        if proc[0] == "new":
            _, ncls, cont = proc
            nid = len(actors)
            actors.append([ncls, nid, ((0,), "0"), [], []])
            actors[idx][2] = (nseq, cont)
            return ("new", nseq)
        if proc[0] == "plus":
            nxt = proc[1] if choice == 0 else proc[2]
            actors[idx][2] = (nseq, nxt)
            return ("plus", nseq)
        if proc[0] == "invk":
            _, dest, mname, args, cont = proc
            actors[dest][3].append((mname, args, nseq, dest))
            actors[idx][2] = (nseq, cont)
            return ("invk", nseq, mname)
        if proc[0] == "rel":
            if fifo_mode:
                actors[idx][3].append(("cont", (nseq, proc[1])))
            else:
                actors[idx][4].append((nseq, proc[1]))
            actors[idx][2] = (nseq, "0")
            return ("rel", nseq)
        raise AssertionError(proc)

    def drain_actor_idle(actors, idx, fifo_mode, log):
        while actors[idx][2][1] != "0":
            log.append((idx, run_dec_step(actors, idx, fifo_mode, choice=0)))

    def is_bad_label(lbl, pref, k_plus_1):
        # lbl[1] is sequence tuple
        seq = lbl[1]
        return len(seq) >= len(pref) + 1 and seq[:len(pref)] == pref and seq[len(pref)] >= k_plus_1

    for fifo_mode in (False, True):
        # root spawns actor 1 and actor 2, sends 1!m(2) (pre-l, seq=(3,)), then plus at seq=(4,):
        #   plus-l (desired at l=3): 2!p (brand-new! lands AHEAD of R's later 2!n!)
        #   plus-r (original wrong choice at l=3): 1!p (A_bad!)
        # In the original trace, after step l=3 (plus-r) and step 4 (1!p in A_bad),
        # surviving steps R run actor 1's pre-l m(2) -> rel -> res -> invk 2!n -> inst n on 2 (B=2 != A*=0!).
        # In FIFO mode, actor 1 drains A_bad's 1!p before resuming m(2)'s cont (both in A_bad!).
        init_prog2 = (
            "new", "C",
            ("new", "C",
             ("invk", 1, "m", (2,),
              ("plus",
               ("invk", 2, "p", (), "0"),
               ("invk", 1, "p", (), "0"))))
        )
        orig2 = [["root", 0, ((0,), init_prog2), [], []]]
        t2 = [
            (0, run_dec_step(orig2, 0, fifo_mode)),          # 0: (1,) new 1
            (0, run_dec_step(orig2, 0, fifo_mode)),          # 1: (2,) new 2
            (0, run_dec_step(orig2, 0, fifo_mode)),          # 2: (3,) invk 1!m(2)
        ]
        snap2 = [[a[0], a[1], a[2], list(a[3]), list(a[4])] for a in orig2]
        t2.append((0, run_dec_step(orig2, 0, fifo_mode, choice=1)))  # 3 (l): (4,) plus-r (A_bad)
        t2.append((0, run_dec_step(orig2, 0, fifo_mode)))            # 4: (5,) invk 1!p (A_bad)
        t2.append((1, run_dec_step(orig2, 1, fifo_mode)))            # 5 (R): (3,0) inst m on 1
        t2.append((1, run_dec_step(orig2, 1, fifo_mode)))            # 6 (R): (3,1) rel on 1
        if fifo_mode:
            t2.append((1, run_dec_step(orig2, 1, fifo_mode)))        # (5,0) inst p on 1 (A_bad)
            t2.append((1, run_dec_step(orig2, 1, fifo_mode)))        # (5,1) rel on 1 (A_bad)
        t2.append((1, run_dec_step(orig2, 1, fifo_mode, prefer_pool=not fifo_mode)))  # (3,2) res on 1 (R)
        t2.append((1, run_dec_step(orig2, 1, fifo_mode)))            # (3,3) invk 2!n (R)
        t2.append((2, run_dec_step(orig2, 2, fifo_mode)))            # (3,3,0) inst n on 2 (R, B=2 != A*=0!)
        assert all(lbl is not None for _, lbl in t2)

        # Compute A_bad and R:
        l_idx = 3
        a_bad = {idx for idx, (_, lbl) in enumerate(t2) if is_bad_label(lbl, (), 4)}
        if fifo_mode:
            assert a_bad == {3, 4, 7, 8}
            R = [idx for idx in range(l_idx + 1, len(t2)) if idx not in a_bad]
            assert R == [5, 6, 9, 10, 11]
            I_old = {0: 0, 1: 1, 2: 2, 3: 5, 4: 10, 5: 11}
        else:
            assert a_bad == {3, 4}
            R = [idx for idx in range(l_idx + 1, len(t2)) if idx not in a_bad]
            assert R == [5, 6, 7, 8, 9]
            I_old = {0: 0, 1: 1, 2: 2, 3: 5, 4: 8, 5: 9}
        assert all(v not in a_bad for v in I_old.values())

        # Truncate at l-1, fire choice=0 at l, finish A*=0 to idle:
        new_log = list(t2[:l_idx])
        rebuilt = snap2
        new_log.append((0, run_dec_step(rebuilt, 0, fifo_mode, choice=0)))  # l: (4,) plus-l
        drain_actor_idle(rebuilt, 0, fifo_mode, new_log)                    # emits brand-new (5,) 2!'p' AHEAD of R's 2!'n'!

        # Replay R chronologically, draining brand-new queue items ahead of target inst/res on any B!
        pi = {}
        drained_brand_new = 0
        for r_idx in R:
            actor_id, orig_lbl = t2[r_idx]
            if orig_lbl[0] == "inst":
                target_mseq = orig_lbl[1][:-1]
                # Drain preceding brand-new messages ahead of target_mseq on actor_id
                while True:
                    hd = rebuilt[actor_id][3][0]
                    if hd[0] != "cont" and hd[2] == target_mseq:
                        break
                    # Brand-new item sitting ahead of target_mseq!
                    new_log.append((actor_id, run_dec_step(rebuilt, actor_id, fifo_mode, choice=0)))
                    drain_actor_idle(rebuilt, actor_id, fifo_mode, new_log)
                    drained_brand_new = drained_brand_new + 1
            elif orig_lbl[0] == "res" and fifo_mode:
                target_pseq = orig_lbl[1][:-1] + (orig_lbl[1][-1] - 1,)
                while True:
                    hd = rebuilt[actor_id][3][0]
                    if hd[0] == "cont" and hd[1][0] == target_pseq:
                        break
                    new_log.append((actor_id, run_dec_step(rebuilt, actor_id, fifo_mode, choice=0)))
                    drain_actor_idle(rebuilt, actor_id, fifo_mode, new_log)
                    drained_brand_new = drained_brand_new + 1
            new_pos = len(new_log)
            res_lbl = run_dec_step(rebuilt, actor_id, fifo_mode, choice=0)
            assert res_lbl == orig_lbl, f"fifo={fifo_mode} r={r_idx}: {res_lbl} != {orig_lbl}"
            new_log.append((actor_id, res_lbl))
            pi[r_idx] = new_pos

        # Verify brand-new 2!'p' WAS actually drained on B=2 != A*=0 in BOTH pool and FIFO modes!
        assert drained_brand_new >= 1
        # Construct and verify updated injection I'
        I_new = {}
        for k_i, v_i in I_old.items():
            I_new[k_i] = v_i if v_i < l_idx else pi[v_i]
        I_new[6] = l_idx
        for k_i, v_i in I_old.items():
            assert new_log[I_new[k_i]][1] == t2[v_i][1]
        assert new_log[I_new[6]][1] == ("plus", (4,))
        assert len(set(I_new.values())) == len(I_new)
        checks = checks + len(I_new) + drained_brand_new

    return checks


def ast_audit():
    with open(__file__, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src)
    imports = []
    banned = (
        ast.Div, ast.FloorDiv, ast.Mod, ast.Pow,
        ast.LShift, ast.RShift, ast.BitOr, ast.BitAnd, ast.BitXor, ast.Invert,
    )
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            imports.extend(a.name for a in node.names)
        elif isinstance(node, ast.ImportFrom):
            imports.append(node.module)
        elif isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Float/complex literal forbidden")
        elif isinstance(node, ast.BinOp) and isinstance(node.op, banned):
            raise AssertionError(f"Banned binop: {type(node.op).__name__}")
        elif isinstance(node, ast.AugAssign) and isinstance(node.op, banned):
            raise AssertionError(f"Banned augassign: {type(node.op).__name__}")
    assert set(imports) <= {"ast", "collections", "sys"}, f"Unexpected imports: {imports}"
    return sorted(set(imports))


def main():
    imports = ast_audit()
    t1_states = check_theorem1()
    t2_checks = check_theorem2()
    print(f"DEBOER_LMCS2014_VERIFY PASS | imports={imports} | thm1_dag_states={t1_states} thm2_wsts_checks={t2_checks}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
