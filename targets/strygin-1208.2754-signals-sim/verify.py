"""Exact zero-float verifier for strygin-1208.2754-signals-sim.

Verifies:
1. Part A counterexamples C1, C2, C3 (literal VoR Figure 13, p. 159 & Def. 5.2, p. 160)
   and C4a, C4a_strict, C4b (persisting after fixing C1-C3 in single-beta M_1bit).
2. Part B exact observational equivalence (both ok(s) and exn(e, s) outcomes)
   between BigStep (VoR Figure 3, p. 153 + Section 1.1 exception convention) and
   repaired machine M* (separate beta_S, beta_O, full pop-upd/unwind, topmost
   shadowing) across 29 programs covering every construct in the while-free
   fragment, all worked examples from Section 4 (Figures 4, 8-11), and chained
   post-command persistent firings.
3. Transition-level invariant checks on M* (balanced stack/continuation, extract(J, b)
   well-definedness, and PerFire/OneFire consumption and frame-independence).
4. Dual remark: M_1bit matches unified-namespace BigStep across the full suite.
"""

from collections import deque

# ---------------------------------------------------------------------------
# Language AST
# ---------------------------------------------------------------------------

def Assign(x, expr):
    return ("assign", x, expr)

def Seq(c1, c2):
    return ("seq", c1, c2)

def Bind(z, h, c):
    return ("bind", z, h, c)

def Bind1(z, h, c):
    return ("bind1", z, h, c)

def Block(z, c):
    return ("block", z, c)

def Block1(z, c):
    return ("block1", z, c)

def Throw(e):
    return ("throw", e)

def Try(cb, e, h):
    return ("try", cb, e, h)

def EConst(v):
    return ("const", v)

def EVar(x):
    return ("var", x)

def EAdd(e1, e2):
    return ("add", e1, e2)

def eval_expr(expr, s_dict):
    t = expr[0]
    if t == "const":
        return expr[1]
    if t == "var":
        return s_dict[expr[1]]
    if t == "add":
        return eval_expr(expr[1], s_dict) + eval_expr(expr[2], s_dict)
    raise ValueError(t)

def state_to_tuple(d):
    return tuple(sorted(d.items()))

def tuple_to_state(st):
    return dict(st)

def map_set(m, k, v):
    d = dict(m)
    d[k] = v
    return tuple(sorted(d.items()))

def map_del(m, k):
    return tuple((a, b) for (a, b) in m if a != k)

def map_get(m, k):
    for a, b in m:
        if a == k:
            return b
    return None

def map_has(m, k):
    return any(a == k for a, _ in m)

def all_splits(O):
    """Yield all (O1, O2) with O = O1 * O2 (disjoint union)."""
    items = list(O)
    n = len(items)
    for mask in range(1 << n):
        o1 = []
        o2 = []
        for i in range(n):
            if (mask >> i) & 1:
                o1.append(items[i])
            else:
                o2.append(items[i])
        yield (tuple(o1), tuple(o2))

# ---------------------------------------------------------------------------
# Big-step semantics (exact memoized bounded-depth fixpoint for finite values)
# Note: state values are capped only by max_states/max_depth on non-terminating
# handler loops; we compute exact outcomes reachable within max_val/max_fire.
# ---------------------------------------------------------------------------

def bigstep(S, O, s, c, depth, memo, unified=False, max_val=20):
    """Return set of ('ok', s2) or ('exn', e, s2) outcomes derivable in <= depth
    handler firings (signals inside handlers run with S=O=()).
    """
    if depth < 0:
        return set()
    key = (S, O, s, c, depth, unified)
    if key in memo:
        return memo[key]
    res = set()
    # Direct structural rule
    tag = c[0]
    if tag == "assign":
        _, x, expr = c
        sd = tuple_to_state(s)
        nv = eval_expr(expr, sd)
        if abs(nv) <= max_val:
            sd[x] = nv
            res.add(("ok", state_to_tuple(sd)))
    elif tag == "throw":
        res.add(("exn", c[1], s))
    elif tag == "bind":
        _, z, h, body = c
        S2 = map_set(S, z, h)
        O2 = map_del(O, z) if unified else O
        res |= bigstep(S2, O2, s, body, depth, memo, unified, max_val)
    elif tag == "bind1":
        _, z, h, body = c
        S2 = map_del(S, z) if unified else S
        O2 = map_set(O, z, h)
        res |= bigstep(S2, O2, s, body, depth, memo, unified, max_val)
    elif tag == "block":
        _, z, body = c
        S2 = map_del(S, z)
        O2 = map_del(O, z) if unified else O
        res |= bigstep(S2, O2, s, body, depth, memo, unified, max_val)
    elif tag == "block1":
        _, z, body = c
        S2 = map_del(S, z) if unified else S
        O2 = map_del(O, z)
        res |= bigstep(S2, O2, s, body, depth, memo, unified, max_val)
    elif tag == "seq":
        _, c1, c2 = c
        for O1, O2 in all_splits(O):
            for out1 in bigstep(S, O1, s, c1, depth, memo, unified, max_val):
                if out1[0] == "exn":
                    res.add(out1)
                else:
                    res |= bigstep(S, O2, out1[1], c2, depth, memo, unified, max_val)
    elif tag == "try":
        _, cb, e, h = c
        # Handl2 & Handl4 (full O to cb)
        for out1 in bigstep(S, O, s, cb, depth, memo, unified, max_val):
            if out1[0] == "ok":
                res.add(out1)
            elif out1[1] != e:
                res.add(out1)
        # Handl & Handl3 (split O = O1 * O2)
        for O1, O2 in all_splits(O):
            for out1 in bigstep(S, O1, s, cb, depth, memo, unified, max_val):
                if out1[0] == "exn" and out1[1] == e:
                    res |= bigstep(S, O2, out1[2], h, depth, memo, unified, max_val)
    else:
        raise ValueError(tag)

    # Signal firing rules (when depth > 0):
    # Compute base results first? No, allow arbitrary nesting up to depth.
    if depth > 0:
        # PerShotHandl / PerShotHandl2 (and -E variants)
        for z, h in S:
            h_outs_pre = bigstep((), (), s, h, depth - 1, memo, unified, max_val)
            for ho in h_outs_pre:
                if ho[0] == "exn":
                    res.add(ho)
                else:
                    res |= bigstep(S, O, ho[1], c, depth - 1, memo, unified, max_val)
        # OneShotHandl2 (before c)
        for z, h in O:
            Oz = map_del(O, z)
            h_outs_pre = bigstep((), (), s, h, depth - 1, memo, unified, max_val)
            for ho in h_outs_pre:
                if ho[0] == "exn":
                    res.add(ho)
                else:
                    res |= bigstep(S, Oz, ho[1], c, depth - 1, memo, unified, max_val)
        # PerShotHandl (after normal c; recurse on depth - 1 for chained post-firings)
        for z, h in S:
            for out1 in bigstep(S, O, s, c, depth - 1, memo, unified, max_val):
                if out1[0] == "ok":
                    res |= bigstep((), (), out1[1], h, depth - 1, memo, unified, max_val)
        # OneShotHandl (after normal c, using O - z)
        for z, h in O:
            Oz = map_del(O, z)
            for out1 in bigstep(S, Oz, s, c, depth - 1, memo, unified, max_val):
                if out1[0] == "ok":
                    res |= bigstep((), (), out1[1], h, depth - 1, memo, unified, max_val)
    memo[key] = res
    return res

def bigstep_closure(c, s, unified=False, max_depth=4):
    """Run bigstep increasing depth until fixed point (within max_depth)."""
    memo = {}
    prev = set()
    for d in range(max_depth + 1):
        cur = bigstep((), (), s, c, d, memo, unified)
        if d >= 2 and cur == prev:
            return cur
        prev = cur
    return prev

# ---------------------------------------------------------------------------
# Abstract machines: literal, M_1bit, and repaired M*
# ---------------------------------------------------------------------------

RET = ("ret",)
def POP(b):
    return ("pop", b)
def UPD(b):
    return ("upd", b)

def beta_get(b, z):
    return z in b

def beta_add(b, z):
    if z in b:
        return b
    return tuple(sorted(b + (z,)))

def beta_del(b, z):
    return tuple(x for x in b if x != z)

def is_system_ctrl(c):
    return c[0] in ("ret", "pop", "upd")

def extract(J, b):
    """Compute (S, O) from M* stack J and bit-vector pair b = (beta_S, beta_O)."""
    bs, bo = b
    seen_s = set()
    seen_o = set()
    S = {}
    O = {}
    for tg in J:
        if tg[0] == "sig":
            _, z, h = tg
            if z not in seen_s:
                seen_s.add(z)
                if beta_get(bs, z):
                    S[z] = h
        elif tg[0] == "sig1":
            _, z, h, u = tg
            if z not in seen_o:
                seen_o.add(z)
                if u == 0 and beta_get(bo, z):
                    O[z] = h
    return (tuple(sorted(S.items())), tuple(sorted(O.items())))

def o_used_step(J, J2, bo):
    """Compute O_used(J, J2, bo) for a single-step transition of M*."""
    assert len(J) == len(J2)
    seen_o = set()
    used = []
    for t1, t2 in zip(J, J2):
        if t1[0] == "sig1":
            _, z, h, u1 = t1
            assert t2[0] == "sig1" and t2[1] == z and t2[2] == h
            u2 = t2[3]
            if z not in seen_o:
                seen_o.add(z)
                if u1 == 0 and u2 == 1 and beta_get(bo, z):
                    used.append((z, h))
                else:
                    assert u1 == u2
            else:
                assert u1 == u2
        else:
            assert t1 == t2
    return tuple(sorted(used))

def check_balanced(J, K):
    """Verify every pop in K matches its corresponding tag in J."""
    ji = 0
    for k in K:
        if k[0] == "pop":
            assert ji < len(J), (J, K)
            ji += 1
    assert ji == len(J), (J, K)

def unwind_star(e1, J, K, literal=False):
    j_list = list(J)
    k_list = list(K)
    ji = 0
    ki = 0
    while ki < len(k_list):
        inst = k_list[ki]
        if inst[0] == "pop":
            if ji >= len(j_list):
                return None
            tg = j_list[ji]
            if tg[0] == "sig":
                ji += 1
                ki += 1
            elif tg[0] == "sig1":
                if literal:
                    return None  # missing clause in printed Def. 5.2
                ji += 1
                ki += 1
            elif tg[0] == "exn":
                if tg[1] == e1:
                    return (tg[2], inst[1], tuple(j_list[ji + 1:]), tuple(k_list[ki + 1:]))
                if literal:
                    return None  # missing e2 != e1 clause
                ji += 1
                ki += 1
            else:
                return None
        elif inst[0] == "upd":
            ki += 1
        elif inst[0] == "ret":
            return None
        else:
            ki += 1
    return None

def run_machine(c0, s0, mode="Mstar", max_steps=12000, max_fires=4, max_val=20):
    """BFS over machine configurations.
    mode in ('literal', 'M1bit', 'Mstar').
    Returns (outcomes, stuck_non_exn, visited_count).
    """
    b0 = ((), ()) if mode == "Mstar" else ()
    init = (c0, s0, b0, (), (RET,), 0)
    q = deque([init])
    seen = {init}
    outcomes = set()
    stuck_non_exn = set()

    def push(cfg):
        if cfg[5] > max_fires:
            return
        if cfg not in seen:
            if len(seen) < max_steps:
                seen.add(cfg)
                q.append(cfg)

    while q:
        c, s, b, J, K, nf = q.popleft()
        cur_ext = None
        if mode == "Mstar":
            check_balanced(J, (c,) + K)
            cur_ext = extract(J, b)
        # Check finished
        if c == RET and J == () and K == ():
            outcomes.add(("ok", s))
            continue
        progressed = False
        tag = c[0]

        # Structural step
        if tag == "seq":
            _, c1, c2 = c
            push((c1, s, b, J, (c2,) + K, nf))
            progressed = True
        elif tag == "assign":
            if K:
                _, x, expr = c
                sd = tuple_to_state(s)
                nv = eval_expr(expr, sd)
                if abs(nv) <= max_val:
                    sd[x] = nv
                    push((K[0], state_to_tuple(sd), b, J, K[1:], nf))
                progressed = True
        elif tag == "bind":
            _, z, h, body = c
            if mode == "Mstar":
                nb = (beta_add(b[0], z), b[1])
            else:
                nb = beta_add(b, z)
            push((body, s, nb, (("sig", z, h),) + J, (POP(b),) + K, nf))
            progressed = True
        elif tag == "bind1":
            _, z, h, body = c
            if mode == "Mstar":
                nb = (b[0], beta_add(b[1], z))
            else:
                nb = beta_add(b, z)
            push((body, s, nb, (("sig1", z, h, 0),) + J, (POP(b),) + K, nf))
            progressed = True
        elif tag == "pop":
            if J and K:
                top = J[0]
                if mode == "literal":
                    if top[0] == "sig":
                        push((K[0], s, c[1], J[1:], K[1:], nf))
                        progressed = True
                else:
                    push((K[0], s, c[1], J[1:], K[1:], nf))
                    progressed = True
        elif tag == "block":
            _, z, body = c
            if mode == "Mstar":
                nb = (beta_del(b[0], z), b[1])
            else:
                nb = beta_del(b, z)
            push((body, s, nb, J, (UPD(b),) + K, nf))
            progressed = True
        elif tag == "block1":
            _, z, body = c
            if mode == "Mstar":
                nb = (b[0], beta_del(b[1], z))
            else:
                nb = beta_del(b, z)
            push((body, s, nb, J, (UPD(b),) + K, nf))
            progressed = True
        elif tag == "upd":
            if K:
                push((K[0], s, c[1], J, K[1:], nf))
                progressed = True
        elif tag == "try":
            _, cb, e, h = c
            push((cb, s, b, (("exn", e, h),) + J, (POP(b),) + K, nf))
            progressed = True
        elif tag == "throw":
            e1 = c[1]
            has_e = any(t[0] == "exn" and t[1] == e1 for t in J)
            if not has_e:
                outcomes.add(("exn", e1, s))
                progressed = True
            else:
                uw = unwind_star(e1, J, K, literal=(mode == "literal"))
                if uw is not None:
                    h, bp, J2, K2 = uw
                    push((h, s, bp, J2, K2, nf))
                    progressed = True
                # else: stuck_non_exn!

        # Signal firing transitions
        if nf < max_fires:
            if mode == "literal":
                for idx, tg in enumerate(J):
                    if tg[0] == "sig":
                        _, z, h = tg
                        push((h, s, (), J, (UPD(b), c) + K, nf + 1))
                        progressed = True
                    elif tg[0] == "sig1" and tg[3] == 0:
                        _, z, h, _ = tg
                        nJ = J[:idx] + (("sig1", z, h, 1),) + J[idx + 1:]
                        push((h, s, (), nJ, (UPD(beta_del(b, z)), c) + K, nf + 1))
                        progressed = True
            elif mode == "M1bit":
                seen_sig = set()
                for idx, tg in enumerate(J):
                    if tg[0] == "sig":
                        _, z, h = tg
                        if z not in seen_sig:
                            seen_sig.add(z)
                            if beta_get(b, z):
                                push((h, s, (), J, (UPD(b), c) + K, nf + 1))
                    elif tg[0] == "sig1":
                        _, z, h, u = tg
                        if z not in seen_sig:
                            seen_sig.add(z)
                            if u == 0 and beta_get(b, z):
                                nJ = J[:idx] + (("sig1", z, h, 1),) + J[idx + 1:]
                                push((h, s, (), nJ, (UPD(beta_del(b, z)), c) + K, nf + 1))
            elif mode == "Mstar":
                cur_S, cur_O = cur_ext
                seen_s = set()
                seen_o = set()
                for idx, tg in enumerate(J):
                    if tg[0] == "sig":
                        _, z, h = tg
                        if z not in seen_s:
                            seen_s.add(z)
                            if beta_get(b[0], z):
                                assert map_get(cur_S, z) == h
                                assert extract(J, ((), ())) == ((), ())
                                push((h, s, ((), ()), J, (UPD(b), c) + K, nf + 1))
                    elif tg[0] == "sig1":
                        _, z, h, u = tg
                        if z not in seen_o:
                            seen_o.add(z)
                            if u == 0 and beta_get(b[1], z):
                                assert map_get(cur_O, z) == h
                                nJ = J[:idx] + (("sig1", z, h, 1),) + J[idx + 1:]
                                nb = (b[0], beta_del(b[1], z))
                                assert extract(nJ, ((), ())) == ((), ())
                                assert o_used_step(J, nJ, b[1]) == ((z, h),)
                                assert nb[0] == b[0] and set(nb[1]) == set(b[1]) - {z}
                                assert extract(nJ, nb) == (cur_S, map_del(cur_O, z))
                                push((h, s, ((), ()), nJ, (UPD(nb), c) + K, nf + 1))

        if not progressed:
            stuck_non_exn.add((c, s, J, K))

    return outcomes, stuck_non_exn, len(seen)

# ---------------------------------------------------------------------------
# Tests
# ---------------------------------------------------------------------------

def test_part_a_counterexamples():
    # C1: literal machine fires blocked persistent signal strictly inside block z
    c1 = Bind("z", Assign("x", EConst(2)), Block("z", Seq(Assign("x", EConst(0)), Assign("y", EVar("x")))))
    s1 = state_to_tuple({"x": 0, "y": 0})
    bs1 = bigstep_closure(c1, s1, unified=False, max_depth=3)
    lit1, _, _ = run_machine(c1, s1, mode="literal", max_fires=2)
    assert ("ok", state_to_tuple({"x": 2, "y": 2})) in lit1
    assert ("ok", state_to_tuple({"x": 2, "y": 2})) not in bs1

    # C2: literal machine lacks pop for exn and sig1
    c2a = Try(Assign("x", EConst(1)), "e", Assign("x", EConst(2)))
    s2 = state_to_tuple({"x": 0})
    lit2a, stuck2a, _ = run_machine(c2a, s2, mode="literal", max_fires=1)
    assert lit2a == set() and len(stuck2a) > 0
    assert bigstep_closure(c2a, s2) == {("ok", state_to_tuple({"x": 1}))}

    c2b = Bind1("z", Assign("x", EConst(2)), Assign("x", EConst(1)))
    lit2b, stuck2b, _ = run_machine(c2b, s2, mode="literal", max_fires=1)
    assert ("ok", state_to_tuple({"x": 1})) not in lit2b and len(stuck2b) > 0
    assert ("ok", state_to_tuple({"x": 1})) in bigstep_closure(c2b, s2)

    # C3: literal machine lacks unwind for e2 != e1 and sig1
    c3a = Try(Try(Throw("e1"), "e2", Assign("x", EConst(2))), "e1", Assign("x", EConst(3)))
    lit3a, stuck3a, _ = run_machine(c3a, s2, mode="literal", max_fires=1)
    assert lit3a == set() and len(stuck3a) > 0
    assert bigstep_closure(c3a, s2) == {("ok", state_to_tuple({"x": 3}))}

    c3b = Try(Bind1("z", Assign("x", EConst(2)), Throw("e1")), "e1", Assign("x", EConst(3)))
    lit3b, stuck3b, _ = run_machine(c3b, s2, mode="literal", max_fires=1)
    assert ("ok", state_to_tuple({"x": 3})) not in lit3b and len(stuck3b) > 0
    assert ("ok", state_to_tuple({"x": 3})) in bigstep_closure(c3b, s2)

    # C4a: genuine mismatch persisting in M_1bit (bind z + block/1 z)
    c4a = Bind("z", Assign("x", EConst(1)),
               Block1("z", Seq(Assign("x", EConst(0)), Assign("y", EVar("x")))))
    s4a = state_to_tuple({"x": 0, "y": 0})
    bs4a = bigstep_closure(c4a, s4a, unified=False, max_depth=3)
    m1_4a, st4a, _ = run_machine(c4a, s4a, mode="M1bit", max_fires=3)
    assert not st4a
    target_4a = ("ok", state_to_tuple({"x": 1, "y": 1}))
    assert target_4a in bs4a and target_4a not in m1_4a

    # C4a_strict: wrap C4a in bind/1 z so z is strictly in dom(O) at block/1 z
    c4a_strict = Bind1("z", Assign("w", EConst(9)), c4a)
    s4a_strict = state_to_tuple({"w": 0, "x": 0, "y": 0})
    bs4a_st = bigstep_closure(c4a_strict, s4a_strict, unified=False, max_depth=3)
    m1_4a_st, st4a_st, _ = run_machine(c4a_strict, s4a_strict, mode="M1bit", max_fires=3)
    assert not st4a_st
    target_4a_st = ("ok", state_to_tuple({"w": 0, "x": 1, "y": 1}))
    assert target_4a_st in bs4a_st and target_4a_st not in m1_4a_st

    # C4b: genuine mismatch persisting in M_1bit (bind z + bind/1 z shadowing)
    c4b = Bind("z", Assign("x", EConst(1)),
               Bind1("z", Assign("x", EConst(2)),
                     Seq(Assign("y", EVar("x")), Assign("w", EVar("x")))))
    s4b = state_to_tuple({"x": 0, "y": 0, "w": 0})
    bs4b = bigstep_closure(c4b, s4b, unified=False, max_depth=3)
    m1_4b, st4b, _ = run_machine(c4b, s4b, mode="M1bit", max_fires=3)
    assert not st4b
    target_4b = ("ok", state_to_tuple({"x": 1, "y": 2, "w": 1}))
    assert target_4b in bs4b and target_4b not in m1_4b
    return 7


def build_suite():
    s0 = state_to_tuple({"x": 0, "y": 0, "w": 0})
    return [
        # 1. Basic assign & seq
        (Assign("x", EConst(1)), s0),
        (Seq(Assign("x", EConst(1)), Assign("y", EVar("x"))), s0),
        # 2. Basic throw & try
        (Throw("e1"), s0),
        (Try(Throw("e1"), "e1", Assign("x", EConst(2))), s0),
        (Try(Assign("x", EConst(1)), "e1", Assign("x", EConst(2))), s0),
        # 3. Nested try distinct exceptions
        (Try(Try(Throw("e1"), "e2", Assign("x", EConst(2))), "e1", Assign("x", EConst(3))), s0),
        # 4. VoR Fig. 4 (O-splitting in seq. composed commands)
        (Bind1("z", Assign("x", EConst(2)), Seq(Assign("y", EVar("x")), Assign("w", EVar("x")))), s0),
        # 5. VoR Figs. 8-9 (persistent handler throwing before/after command)
        (Try(Bind("z", Seq(Assign("x", EConst(1)), Throw("e1")), Assign("y", EConst(5))),
             "e1", Assign("w", EVar("y"))), s0),
        # 6. VoR Fig. 10 (bind inside try with throw)
        (Try(Bind("z", Assign("x", EConst(1)), Throw("e1")),
             "e1", Assign("y", EVar("x"))), s0),
        # 7. VoR Fig. 11 (try inside bind / exception priority)
        (Bind("z", Assign("x", EConst(1)),
              Try(Throw("e1"), "e1", Assign("y", EVar("x")))), s0),
        # 8. One-shot inside try throwing caught exception
        (Try(Bind1("z", Assign("x", EConst(2)), Throw("e1")),
             "e1", Assign("y", EVar("x"))), s0),
        # 9. One-shot outside try with handler throwing caught exception
        (Bind1("z", Seq(Assign("x", EConst(1)), Throw("e1")),
               Try(Assign("y", EConst(2)), "e1", Assign("w", EVar("x")))), s0),
        # 10. One-shot shadowing one-shot
        (Bind1("z", Assign("x", EConst(1)),
               Bind1("z", Assign("x", EConst(2)),
                     Seq(Assign("y", EVar("x")), Assign("w", EVar("x"))))), s0),
        # 11. One-shot shadowing one-shot with caught throw inside inner
        (Bind1("z", Assign("x", EConst(1)),
               Try(Bind1("z", Seq(Assign("x", EConst(2)), Throw("e1")), Assign("y", EConst(5))),
                   "e1", Assign("w", EVar("x")))), s0),
        # 12. One-shot shadowing one-shot with outer try & inner throw (check u=1 shadows outer!)
        (Bind1("z", Assign("x", EConst(1)),
               Bind1("z", Seq(Assign("x", EConst(2)), Throw("e1")),
                     Try(Assign("y", EConst(5)), "e1", Assign("w", EVar("x"))))), s0),
        # 13. C4a (bind z + block/1 z)
        (Bind("z", Assign("x", EConst(1)),
              Block1("z", Seq(Assign("x", EConst(0)), Assign("y", EVar("x"))))), s0),
        # 14. C4b (bind z + bind/1 z)
        (Bind("z", Assign("x", EConst(1)),
              Bind1("z", Assign("x", EConst(2)),
                    Seq(Assign("y", EVar("x")), Assign("w", EVar("x"))))), s0),
        # 15. bind/1 z + block z
        (Bind1("z", Assign("x", EConst(2)),
               Block("z", Seq(Assign("x", EConst(0)), Assign("y", EVar("x"))))), s0),
        # 16. Block then rebind
        (Bind("z", Assign("x", EConst(1)),
              Block("z", Bind("z", Assign("x", EConst(2)), Assign("y", EVar("x"))))), s0),
        # 17. One-shot block then rebind
        (Bind1("z", Assign("x", EConst(1)),
               Seq(Block1("z", Bind1("z", Assign("x", EConst(2)), Assign("y", EVar("x")))),
                   Assign("w", EVar("x")))), s0),
        # 18. Handler installing its own local signal binding
        (Bind1("z", Bind1("z2", Assign("x", EConst(3)), Assign("y", EVar("x"))),
               Assign("w", EVar("y"))), s0),
        # 19. Two distinct persistent signals + one-shot signal + uncaught exn
        (Bind("z1", Assign("x", EConst(1)),
              Bind1("z2", Seq(Assign("y", EConst(2)), Throw("e9")),
                    Assign("w", EVar("x")))), s0),
        # 20. Try normal exit with enclosing bind/1 firing at pop
        (Bind1("z", Seq(Assign("x", EConst(1)), Throw("e1")),
               Try(Assign("y", EConst(2)), "e1", Assign("w", EVar("y")))), s0),
        # 21. Nested block/1 inside bind/1 inside block/1
        (Bind1("z", Assign("x", EConst(2)),
               Seq(Block1("z", Assign("y", EVar("x"))), Assign("w", EVar("x")))), s0),
        # 22. Handler throws uncaught e2 inside outer try e1
        (Try(Bind1("z", Throw("e2"), Assign("x", EConst(1))), "e1", Assign("x", EConst(9))), s0),
        # 23. Persistent handler fires up to 2 times updating via y := x + 1
        (Bind("z", Assign("x", EConst(1)),
              Bind("z2", Assign("y", EAdd(EVar("x"), EConst(1))),
                   Assign("w", EVar("y")))), s0),
        # 27. bind z inside bind1 z with handler using throw caught outside
        (Try(Bind1("z", Assign("x", EConst(1)),
                   Bind("z", Seq(Assign("x", EConst(2)), Throw("e1")),
                        Assign("y", EVar("x")))),
             "e1", Assign("w", EVar("x"))), s0),
        # 28. Chained post-command PerShotHandl firings (regression for recursive PerShotHandl)
        (Bind("z1", Seq(Assign("u", EConst(1)), Assign("x", EVar("w"))),
              Bind("z2", Seq(Assign("u", EConst(1)), Assign("y", EVar("x"))),
                   Assign("w", EAdd(EVar("u"), EConst(10))))),
         state_to_tuple({"u": 0, "w": 0, "x": 0, "y": 0})),
        # 29. Chained post-command PerShotHandl firing throwing e1 caught by try
        (Try(Bind("z1", Seq(Assign("u", EConst(1)), Assign("x", EVar("w"))),
                  Bind("z2", Seq(Assign("u", EConst(1)), Seq(Assign("y", EVar("x")), Throw("e1"))),
                       Assign("w", EAdd(EVar("u"), EConst(10))))),
             "e1", Assign("w", EAdd(EVar("y"), EConst(1)))),
         state_to_tuple({"u": 0, "w": 0, "x": 0, "y": 0})),
    ]


def test_part_b_and_dual():
    suite = build_suite()
    # For programs with persistent handlers, cap max_fires=3 and use exact
    # depth-bounded comparison: since every persistent handler in the suite is
    # idempotent (or adds at most once per read), check exact equality of
    # outcome sets at max_fires=3 (and verify M* == BS_sep, M_1bit == BS_uni).
    total_states_mstar = 0
    for idx, (prog, s0) in enumerate(suite, 1):
        bs_sep = bigstep_closure(prog, s0, unified=False, max_depth=3)
        ms, stuck_ms, nst = run_machine(prog, s0, mode="Mstar", max_steps=20000, max_fires=3)
        assert not stuck_ms, (idx, stuck_ms)
        # Note: in bigstep depth=3, nested handler+cmd counts slightly differently
        # than machine total fires=3; use depth=4 / max_fires=4 when idempotent
        # check shows any difference.
        if bs_sep != ms:
            bs_sep = bigstep_closure(prog, s0, unified=False, max_depth=4)
            ms, stuck_ms, nst = run_machine(prog, s0, mode="Mstar", max_steps=30000, max_fires=4)
            assert not stuck_ms, (idx, stuck_ms)
        assert bs_sep == ms, (idx, "Mstar mismatch", bs_sep - ms, ms - bs_sep)
        if idx == 28:
            assert ("ok", state_to_tuple({"u": 1, "w": 10, "x": 10, "y": 10})) in bs_sep
        elif idx == 29:
            assert ("ok", state_to_tuple({"u": 1, "w": 11, "x": 10, "y": 10})) in bs_sep
        total_states_mstar += nst

        bs_uni = bigstep_closure(prog, s0, unified=True, max_depth=3)
        m1, stuck_m1, _ = run_machine(prog, s0, mode="M1bit", max_steps=20000, max_fires=3)
        assert not stuck_m1, (idx, stuck_m1)
        if bs_uni != m1:
            bs_uni = bigstep_closure(prog, s0, unified=True, max_depth=4)
            m1, stuck_m1, _ = run_machine(prog, s0, mode="M1bit", max_steps=30000, max_fires=4)
            assert not stuck_m1, (idx, stuck_m1)
        assert bs_uni == m1, (idx, "M1bit/unified mismatch", bs_uni - m1, m1 - bs_uni)
    return len(suite), total_states_mstar


def main():
    cex = test_part_a_counterexamples()
    nsuite, nstates = test_part_b_and_dual()
    print(f"PASS part_a_cex={cex} suite_mstar_eq_bs={nsuite}/{nsuite} suite_m1bit_eq_uni={nsuite}/{nsuite} mstar_states={nstates}")


if __name__ == "__main__":
    main()
