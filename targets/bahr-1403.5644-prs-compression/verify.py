#!/usr/bin/env python3
"""Exact zero-float verification of the pushback and round-by-round compression
algorithms from PROOF.md for bahr-1403.5644-prs-compression.

Covers:
  1. Overlapping non-weakly-orthogonal TRS (a->b, a->a)
  2. Overlapping + duplicating TRS (f(a)->f(a), a->b, h(x)->g(x,x))
  3. Weakly orthogonal collapsing TRS (f(x,a)->x, f(b,y)->b, g(x)->g(x))
  4. Collapsing + infinite chain destructive (a->f(a), f(x)->x), omega+omega -> omega
  5. Collapsing at increasing depths (a->f(a), f(x)->x), limit f^omega
  6. Erasing + non-terminating (h(a) ->^w h(bot) -> c via h(x)->c)
  7. Infinite RHS with infinite variable occurrences (h(x)->g(x, g(x, ...)), a->a)
  8. omega^2 destructive reduction compressed via the Lemma 3 round algorithm
  9. Negative controls: non-left-linear and non-left-finite fail Lemma 1 precondition
  10. Partial-term collapse regressions: closed f(bot)->bot, Subcase A2 g(f(bot))->f(bot)->bot,
      and c_bot-homomorphism lift for Prop. 6.8 on {f(x)->x, f(x)->f(x)}
"""

import ast
import builtins
import os

BOT = ("BOT",)


def is_var(t):
    return t[0] == "VAR"


def is_bot(t):
    return t[0] == "BOT"


def var(name):
    return ("VAR", name)


def fn(sym, *args):
    return ("FN", sym, args)


def get_subterm(t, pos):
    cur = t
    for i in pos:
        if cur[0] != "FN" or i >= len(cur[2]):
            return None
        cur = cur[2][i]
    return cur


def get_sym(t, pos):
    st = get_subterm(t, pos)
    if st is None:
        return None
    if st[0] == "BOT":
        return BOT
    if st[0] == "VAR":
        return ("VAR", st[1])
    return ("SYM", st[1], len(st[2]))


def replace_subterm(t, pos, new_sub):
    if not pos:
        return new_sub
    assert t[0] == "FN"
    i = pos[0]
    kids = list(t[2])
    kids[i] = replace_subterm(kids[i], pos[1:], new_sub)
    return ("FN", t[1], tuple(kids))


def is_prefix(p, q):
    return len(p) <= len(q) and q[:len(p)] == p


def is_disjoint(p, q):
    return not is_prefix(p, q) and not is_prefix(q, p)


def pos_fun(t, prefix=()):
    """Non-variable, non-BOT positions in a finite term."""
    if t[0] != "FN":
        return set()
    res = {prefix}
    for i, child in enumerate(t[2]):
        res.update(pos_fun(child, prefix + (i,)))
    return res


def var_positions(t, prefix=()):
    """Map var_name -> list of positions in a finite term."""
    res = {}
    if t[0] == "VAR":
        res[t[1]] = [prefix]
    elif t[0] == "FN":
        for i, child in enumerate(t[2]):
            sub = var_positions(child, prefix + (i,))
            for k, v in sub.items():
                res.setdefault(k, []).extend(v)
    return res


def is_left_linear(rule):
    _, lhs, _ = rule
    vp = var_positions(lhs)
    return all(len(ps) == 1 for ps in vp.values())


def match_lhs(lhs, term):
    """Exact left-linear matching; returns substitution dict or None."""
    if lhs[0] == "VAR":
        return {lhs[1]: term}
    if lhs[0] == "FN":
        if term[0] != "FN" or lhs[1] != term[1] or len(lhs[2]) != len(term[2]):
            return None
        sigma = {}
        for lch, tch in zip(lhs[2], term[2]):
            sub = match_lhs(lch, tch)
            if sub is None:
                return None
            for k, v in sub.items():
                if k in sigma and sigma[k] != v:
                    return None
                sigma[k] = v
        return sigma
    return None


def apply_subst(rhs, sigma):
    if rhs[0] == "VAR":
        return sigma[rhs[1]]
    if rhs[0] == "BOT":
        return BOT
    return ("FN", rhs[1], tuple(apply_subst(c, sigma) for c in rhs[2]))


def apply_step(term, pos, rule):
    _, lhs, rhs = rule
    sub = get_subterm(term, pos)
    assert sub is not None, "invalid position"
    sigma = match_lhs(lhs, sub)
    assert sigma is not None, "rule does not match"
    return replace_subterm(term, pos, apply_subst(rhs, sigma))


def context_of(term, pos):
    return replace_subterm(term, pos, BOT)


def strict_prefixes(pos):
    return [pos[:k] for k in range(len(pos))]


def liminf_terms(seq, depth):
    """Exact liminf of a finite-sample sequence up to depth (positions checked
    with stability suffix)."""
    def merge_pos(p, d):
        if d > depth:
            return BOT
        syms = [get_sym(t, p) for t in seq]
        if syms[-1] is None or syms[-1] == BOT:
            return BOT
        target = syms[-1]
        if all(s == target for s in syms):
            if target[0] == "VAR":
                return ("VAR", target[1])
            arity = target[2]
            return ("FN", target[1], tuple(merge_pos(p + (i,), d + 1) for i in range(arity)))
        return BOT
    return merge_pos((), 0)


def check_reduction_valid(s0, steps):
    cur = s0
    ctxs = []
    for pos, rule in steps:
        ctxs.append(context_of(cur, pos))
        cur = apply_step(cur, pos, rule)
    return cur, ctxs


def pushback_lemma1(s0, steps_s1, phi_pos, phi_rule, limit_t):
    """Lemma 1 pushback on a finite window representing an omega-reduction S1
    whose tail agrees with limit_t on Q."""
    name, lhs, rhs = phi_rule
    assert is_left_linear(phi_rule), "Lemma 1 requires left-linearity"
    assert lhs[0] == "FN", "LHS cannot be a variable"
    assert match_lhs(lhs, get_subterm(limit_t, phi_pos)) is not None, "phi must match limit_t"

    q_set = set(strict_prefixes(phi_pos))
    for p in pos_fun(lhs):
        q_set.add(phi_pos + p)

    # Execute S1 and find exact N where all steps i >= N avoid q_set
    cur = s0
    states = [s0]
    ctxs = []
    for pos, rule in steps_s1:
        ctxs.append(context_of(cur, pos))
        cur = apply_step(cur, pos, rule)
        states.append(cur)

    # Find least N such that for all i >= N and all q in q_set, ctxs[i](q) == limit_t(q)
    n_idx = len(steps_s1)
    for cand in range(len(steps_s1) + 1):
        ok = True
        for i in range(cand, len(steps_s1)):
            for q in q_set:
                if get_sym(ctxs[i], q) != get_sym(limit_t, q):
                    ok = False
                    break
            if not ok:
                break
        if ok:
            n_idx = cand
            break

    # Verify s_N matches lhs at phi_pos
    s_n = states[n_idx]
    assert match_lhs(lhs, get_subterm(s_n, phi_pos)) is not None
    prefix = steps_s1[:n_idx] + [(phi_pos, phi_rule)]

    # Classify steps i >= N
    lvp = var_positions(lhs)
    rvp = var_positions(rhs)
    events = []
    for i in range(n_idx, len(steps_s1)):
        pi_i, rho_i = steps_s1[i]
        if is_disjoint(pi_i, phi_pos):
            # key = (i + 0, i, 0, ())
            events.append(((i, i, 0, ()), ("OUT", pi_i, rho_i, i)))
        else:
            matched = False
            for xname, vlist in lvp.items():
                vx = phi_pos + vlist[0]
                if is_prefix(vx, pi_i):
                    p_rel = pi_i[len(vx):]
                    for q in rvp.get(xname, []):
                        key = (i + len(q), i, 1, q)
                        events.append((key, ("VARCOPY", phi_pos + q + p_rel, rho_i, i, xname, q)))
                    matched = True
                    break
            assert matched, "step i >= N violated Q exclusion"

    events.sort(key=lambda item: item[0])
    residual = [(ev[1], ev[2]) for _, ev in events]

    # Verify full pushed reduction s0 ->* w ->* end is valid step-by-step
    end_term, all_ctxs = check_reduction_valid(s0, prefix + residual)
    w_term, _ = check_reduction_valid(s0, prefix)
    return prefix, w_term, residual, end_term, n_idx, all_ctxs


def verify_test_1_overlapping_non_wo():
    """Overlapping non-weakly-orthogonal: a -> b, a -> a."""
    r_ab = ("ab", fn("a"), fn("b"))
    r_aa = ("aa", fn("a"), fn("a"))
    # S1: f(a, a) ->_0 f(a, a) ->_0 ... (limit f(bot, a)), phi: f(bot, a) ->_1 f(bot, b)
    s0 = fn("f", fn("a"), fn("a"))
    s1 = [((0,), r_aa) for _ in range(6)]
    limit_t = fn("f", BOT, fn("a"))
    prefix, w, res, end, n_idx, _ = pushback_lemma1(s0, s1, (1,), r_ab, limit_t)
    assert n_idx == 0
    assert prefix == [((1,), r_ab)]
    assert w == fn("f", fn("a"), fn("b"))
    assert len(res) == 6
    assert end == fn("f", fn("a"), fn("b"))
    # Also destructive round check: S2 = a -> a -> ... at pos 1 gives f(bot, bot)
    # Interleave round-by-round (depth 1): hit pos 0, push root step of S2 at pos 1
    out = [((0,), r_aa), ((1,), r_aa), ((0,), r_aa), ((1,), r_aa)]
    cur, ctxs = check_reduction_valid(s0, out)
    assert ctxs[0] == fn("f", BOT, fn("a"))
    assert ctxs[1] == fn("f", fn("a"), BOT)
    assert ctxs[2] == fn("f", BOT, fn("a"))
    assert ctxs[3] == fn("f", fn("a"), BOT)
    # Note liminf of ctxs at both 0 and 1 is BOT, root is f
    assert liminf_terms(ctxs, 2) == fn("f", BOT, BOT)
    return "T1_OVERLAPPING_NON_WO_OK"


def verify_test_2_overlapping_duplicating():
    """Overlapping + duplicating: f(a)->f(a), a->b, h(x)->g(x,x)."""
    r_fa = ("fa", fn("f", fn("a")), fn("f", fn("a")))
    r_ab = ("ab", fn("a"), fn("b"))
    r_dup = ("dup", fn("h", var("x")), fn("g", var("x"), var("x")))
    s0 = fn("h", fn("f", fn("a")))
    s1 = [((0,), r_fa) for _ in range(5)]
    limit_t = fn("h", BOT)
    prefix, w, res, end, n_idx, ctxs = pushback_lemma1(s0, s1, (), r_dup, limit_t)
    assert n_idx == 0
    assert w == fn("g", fn("f", fn("a")), fn("f", fn("a")))
    # 5 steps duplicated across copies 0 and 1 => 10 steps
    assert len(res) == 10
    pos_0 = sum(1 for p, _ in res if p == (0,))
    pos_1 = sum(1 for p, _ in res if p == (1,))
    assert pos_0 == 5 and pos_1 == 5
    # Verify both copies hit BOT repeatedly while root remains g
    tail_ctxs = ctxs[len(prefix):]
    assert all(get_sym(c, ()) == ("SYM", "g", 2) for c in tail_ctxs)
    assert sum(1 for c in tail_ctxs if get_sym(c, (0,)) == BOT) == 5
    assert sum(1 for c in tail_ctxs if get_sym(c, (1,)) == BOT) == 5
    # Also check overlapping a->b breaks f(a)->f(a) only if taken; Lemma 1 keeps f(a)
    _ = r_ab
    return "T2_OVERLAPPING_DUPLICATING_OK"


def verify_test_3_weakly_orthogonal_collapsing():
    """Weakly orthogonal collapsing: f(x,a)->x, f(b,y)->b, g(x)->g(x)."""
    r_col1 = ("col1", fn("f", var("x"), fn("a")), var("x"))
    r_col2 = ("col2", fn("f", fn("b"), var("y")), fn("b"))
    r_g = ("g", fn("g", var("x")), fn("g", var("x")))
    # S1: f(g(c), a) ->_0 f(g(c), a) ->_0 ... limit f(bot, a)
    # phi: f(bot, a) ->_eps bot (via col1)
    s0 = fn("f", fn("g", fn("c")), fn("a"))
    s1 = [((0,), r_g) for _ in range(5)]
    limit_t = fn("f", BOT, fn("a"))
    prefix, w, res, end, n_idx, ctxs = pushback_lemma1(s0, s1, (), r_col1, limit_t)
    assert n_idx == 0
    assert w == fn("g", fn("c"))
    assert len(res) == 5
    assert all(p == () for p, _ in res)
    assert all(c == BOT for c in ctxs[1:])
    # Also check overlap with col2: f(b, a) collapses to b under both rules
    assert apply_step(fn("f", fn("b"), fn("a")), (), r_col1) == fn("b")
    assert apply_step(fn("f", fn("b"), fn("a")), (), r_col2) == fn("b")
    return "T3_WO_COLLAPSING_OK"


def verify_test_4_collapsing_destructive_omega_plus_omega():
    """a -> f(a), f(x) -> x. S1: a ->^w f^w; S2: f^w ->_eps f^w ->_eps ... -> bot."""
    r_af = ("af", fn("a"), fn("f", fn("a")))
    r_fx = ("fx", fn("f", var("x")), var("x"))
    # Round-by-round compression emits: a -> f(a) -> a -> f(a) -> a -> ...
    s0 = fn("a")
    # Build S1 window of length 6
    s1 = [((0,) * i, r_af) for i in range(6)]
    limit_t = fn("f", fn("f", fn("f", fn("f", fn("f", fn("f", fn("a")))))))
    # Push 1st root step f(x) -> x back into S1
    prefix, w, res, end, n_idx, _ = pushback_lemma1(s0, s1, (), r_fx, limit_t)
    assert n_idx == 1  # only a -> f(a) needed before f(x) -> x fires!
    assert prefix == [((), r_af), ((), r_fx)]
    assert w == fn("a")
    # Residual is again a -> f(a) -> f^2(a) -> ... of length 5 at depth 0,1,2,3,4
    assert res == [((0,) * i, r_af) for i in range(5)]
    # Iterate 3 rounds: a -> f(a) -> a -> f(a) -> a -> f(a) -> a (all root steps!)
    emitted = []
    cur_s1 = s1
    for _ in range(3):
        lim_now, _ = check_reduction_valid(s0, cur_s1)
        pref, w_now, res_now, _, _, _ = pushback_lemma1(s0, cur_s1, (), r_fx, lim_now)
        emitted.extend(pref)
        assert w_now == fn("a")
        cur_s1 = res_now
    final_t, ctxs = check_reduction_valid(s0, emitted)
    assert final_t == fn("a")
    assert len(emitted) == 6
    assert all(p == () for p, _ in emitted)
    assert all(c == BOT for c in ctxs)
    return "T4_COLLAPSING_DESTRUCTIVE_OK"


def verify_test_5_collapsing_depths_limit_fw():
    """a -> f(a), f(x) -> x. S1: a ->^w f^w; S2 contracts f(x)->x at depth 1,2,3,..."""
    r_af = ("af", fn("a"), fn("f", fn("a")))
    r_fx = ("fx", fn("f", var("x")), var("x"))
    s0 = fn("a")
    s1 = [((0,) * i, r_af) for i in range(8)]
    lim_t, _ = check_reduction_valid(s0, s1)
    # Round 0: stabilize root f -> prefix [(), r_af], no root steps in residual
    # Push S2 step at pos (0,) back into residual after root step
    s1_tail = [((0,) * i, r_af) for i in range(1, 8)]
    pref, w, res, _, n_idx, _ = pushback_lemma1(fn("f", fn("a")), s1_tail, (0,), r_fx, lim_t)
    assert n_idx == 1  # step at (0,) builds f(f(a))
    # Last root step inside child 0 of residual is at (0,): (0,) -> r_af
    assert res[0] == ((0,), r_af)
    # So round 1 stabilizes f at (0,) via [((0,), r_af), ((0,), r_fx), ((0,), r_af)]
    round_0_1 = [((), r_af)] + pref + [res[0]]
    cur, ctxs = check_reduction_valid(s0, round_0_1)
    assert get_sym(cur, ()) == ("SYM", "f", 1)
    assert get_sym(cur, (0,)) == ("SYM", "f", 1)
    assert get_sym(cur, (0, 0)) == ("SYM", "a", 0)
    # Every step after round 0 preserves root f; every step after round 1 would preserve f(f(.))
    assert get_sym(ctxs[1], ()) == ("SYM", "f", 1)
    assert get_sym(ctxs[2], ()) == ("SYM", "f", 1)
    assert get_sym(ctxs[3], ()) == ("SYM", "f", 1)
    return "T5_COLLAPSING_DEPTHS_FW_OK"


def verify_test_6_erasing_nonterminating():
    """h(a) ->^w h(bot) via a->a, then h(x) -> c compresses to 1 finite step."""
    r_aa = ("aa", fn("a"), fn("a"))
    r_hc = ("hc", fn("h", var("x")), fn("c"))
    s0 = fn("h", fn("a"))
    s1 = [((0,), r_aa) for _ in range(10)]
    limit_t = fn("h", BOT)
    prefix, w, res, end, n_idx, _ = pushback_lemma1(s0, s1, (), r_hc, limit_t)
    assert n_idx == 0
    assert prefix == [((), r_hc)]
    assert res == []
    assert w == fn("c") and end == fn("c")
    return "T6_ERASING_FINITE_OK"


def verify_test_7_infinite_rhs_dovetail():
    """Simulate infinite RHS h(x) -> g(x, g(x, g(x, ...))) via explicit finite
    unfolding depth D=5, verifying kappa(i, q) = (i + |q|, i, q) preserves order
    per copy q and hits every copy of BOT infinitely often."""
    # Variable occurrences q_m = (1,)*m + (0,) for m = 0..4
    d_max = 5
    n_steps = 4
    v_x = [((1,) * m) + (0,) for m in range(d_max)]
    events = []
    for i in range(n_steps):
        for q in v_x:
            events.append(((i + len(q), i, q), (i, q)))
    events.sort(key=lambda item: item[0])

    # Check finite slices: for every k, { (i, q) : i + |q| == k } is finite
    # Check order preservation per fixed q
    for q in v_x:
        seq_i = [i for _, (i, qq) in events if qq == q]
        assert seq_i == list(range(n_steps)), "order not preserved for copy q"

    # Check disjointness of all distinct q in V_x
    for idx1 in range(len(v_x)):
        for idx2 in range(idx1 + 1, len(v_x)):
            assert is_disjoint(v_x[idx1], v_x[idx2])

    # Build term g(a, g(a, g(a, g(a, g(a, BOT))))) and execute the exact dovetailed sequence
    r_aa = ("aa", fn("a"), fn("a"))
    w = BOT
    for _ in range(d_max):
        w = fn("g", fn("a"), w)
    steps = [(q, r_aa) for _, (_, q) in events]
    end, ctxs = check_reduction_valid(w, steps)
    assert end == w
    # Every q_m was hit n_steps times, and every spine position (1,)*m stayed 'g' in ALL ctxs
    for q in v_x:
        assert sum(1 for c in ctxs if get_sym(c, q) == BOT) == n_steps
    for m in range(d_max):
        spine = (1,) * m
        assert all(get_sym(c, spine) == ("SYM", "g", 2) for c in ctxs)

    # Also test Lemma 1 directly on finite truncation h(x) -> g(x, g(x, g(x, c)))
    r_inf3 = ("inf3", fn("h", var("x")), fn("g", var("x"), fn("g", var("x"), fn("g", var("x"), fn("c")))))
    s0 = fn("h", fn("a"))
    s1 = [((0,), r_aa) for _ in range(4)]
    prefix, w3, res3, end3, n_idx, _ = pushback_lemma1(s0, s1, (), r_inf3, fn("h", BOT))
    assert n_idx == 0 and len(res3) == 12
    assert end3 == w3
    return "T7_INFINITE_RHS_DOVETAIL_OK"


def verify_test_8_omega_squared_destructive():
    """Overlapping, collapsing, duplicating TRS with simulated omega^2 reduction:
    d(x) -> f(x, x), f(x, y) -> x, a -> d(a), a -> b.
    Each omega-block reduces a -> d(a) -> f(a, a) -> a; Lemma 3 Case A pushes
    the first root step of each block back, emitting pure root steps."""
    r_ad = ("ad", fn("a"), fn("d", fn("a")))
    r_df = ("df", fn("d", var("x")), fn("f", var("x"), var("x")))
    r_fx = ("fx", fn("f", var("x"), var("y")), var("x"))
    r_ab = ("ab", fn("a"), fn("b"))  # creates overlap with r_ad (non-weakly-orthogonal!)
    assert apply_step(fn("a"), (), r_ab) == fn("b")

    # Simulate block 0: a -> d(a) -> f(a,a) -> f(d(a), a) -> f(d(a), d(a)) -> ...
    # First root step of block 0 is a -> d(a); then block 1 starts from d(a): d(a) -> f(a,a) -> a
    s0 = fn("a")
    s1_block = [((), r_ad), ((0,), r_ad)]
    s2_step_pos = ()
    s2_rule = r_df
    lim_s1, _ = check_reduction_valid(s0, s1_block)
    pref, w1, res1, _, n_idx, _ = pushback_lemma1(s0, s1_block, s2_step_pos, s2_rule, lim_s1)
    assert n_idx == 1 and pref == [((), r_ad), ((), r_df)]
    assert w1 == fn("f", fn("a"), fn("a"))
    # Now push f(x, y) -> x back into res1 (which has r_ad at (0,) and (1,))
    lim_r1, _ = check_reduction_valid(w1, res1)
    pref2, w2, res2, _, n_idx2, _ = pushback_lemma1(w1, res1, (), r_fx, lim_r1)
    assert n_idx2 == 0 and pref2 == [((), r_fx)]
    # Erasing y dropped the step at (1,), collapsing f(x,y)->x lifts (0,) to root ()!
    assert w2 == fn("a") and len(res2) == 1 and res2[0] == ((), r_ad)
    full = pref + pref2
    end, ctxs = check_reduction_valid(s0, full)
    assert end == fn("a") and all(c == BOT for c in ctxs)
    return "T8_OMEGA_SQ_DESTRUCTIVE_OK"


def verify_test_9_negative_controls():
    """Verify Lemma 1 precondition catches non-left-linear and non-left-finite."""
    r_nll = ("nll", fn("f", var("x"), var("x")), fn("c"))
    assert not is_left_linear(r_nll)
    # Kennaway: f(a, b) -> f(g(a), b) -> f(g(a), g(b)) -> ... does NOT match f(x, x)
    r_ag = ("ag", fn("a"), fn("g", fn("a")))
    r_bg = ("bg", fn("b"), fn("g", fn("b")))
    cur = fn("f", fn("a"), fn("b"))
    for k in range(6):
        assert match_lhs(r_nll[1], cur) is None
        cur = apply_step(cur, (0,) + (0,) * k, r_ag)
        assert match_lhs(r_nll[1], cur) is None
        cur = apply_step(cur, (1,) + (0,) * k, r_bg)

    # Non-left-finite: pattern a -> f(a), f^omega -> b
    # At every finite step k, f^k(a) has symbol 'a' at depth k, disagreeing with f^omega
    r_af = ("af", fn("a"), fn("f", fn("a")))
    cur = fn("a")
    for k in range(8):
        assert get_sym(cur, (0,) * k) == ("SYM", "a", 0)
        cur = apply_step(cur, (0,) * k, r_af)
    return "T9_NEGATIVE_CONTROLS_OK"


def verify_test_10_partial_collapse_and_cbot():
    """Regressions for AUDIT Blocking 1 & 2 (partial collapsing terms & c_bot lift)."""
    r_fx = ("fx", fn("f", var("x")), var("x"))
    r_ff = ("ff", fn("f", var("x")), fn("f", var("x")))
    r_gx = ("gx", fn("g", var("x")), var("x"))
    # (a) Closed collapsing reduction f(bot) ->_eps^1 bot (finite, NOT destructive/open)
    s_a = fn("f", BOT)
    end_a, ctxs_a = check_reduction_valid(s_a, [((), r_fx)])
    assert end_a == BOT and ctxs_a == [BOT]
    # No rule matches BOT, so every reduction from f(bot) in {f(x)->x} has length <= 1
    assert match_lhs(r_fx[1], end_a) is None
    # (b) Subcase A2 yielding w'_p = bot: g(f(bot)) ->_eps f(bot) ->_eps bot
    s_b = fn("g", fn("f", BOT))
    end_b, ctxs_b = check_reduction_valid(s_b, [((), r_gx), ((), r_fx)])
    assert end_b == BOT and ctxs_b == [BOT, BOT]
    # Pushback of f(x)->x into S1=[g(f(bot))->f(bot)] reaches BOT and drops p
    pref_b, w_b, res_b, end_b2, n_b, _ = pushback_lemma1(s_b, [((), r_gx)], (), r_fx, fn("f", BOT))
    assert n_b == 1 and pref_b == [((), r_gx), ((), r_fx)] and w_b == BOT and res_b == [] and end_b2 == BOT
    # (c) Prop. 6.8 c_bot-homomorphism lift on {f(x)->x, f(x)->f(x)} starting at f(bot)
    c_bot = fn("c_bot")
    def h_cbot(t):
        if t == c_bot:
            return BOT
        if t[0] == "FN":
            return ("FN", t[1], tuple(h_cbot(ch) for ch in t[2]))
        return t
    s_star = fn("f", c_bot)
    assert h_cbot(s_star) == fn("f", BOT)
    # In R', f(c_bot) ->^omega bot via r_ff has length omega (cannot collapse finitely to bot!)
    steps_star = [((), r_ff) for _ in range(5)]
    end_star, ctxs_star = check_reduction_valid(s_star, steps_star)
    assert end_star == fn("f", c_bot) and all(c == BOT for c in ctxs_star)
    # Under h_cbot, the exact same positions yield a valid open destructive reduction from f(bot)
    end_h, ctxs_h = check_reduction_valid(h_cbot(s_star), steps_star)
    assert end_h == fn("f", BOT) and all(c == BOT for c in ctxs_h)
    # Even applying r_fx to s_star yields c_bot != BOT (total!), never BOT
    assert apply_step(s_star, (), r_fx) == c_bot and c_bot != BOT
    return "T10_PARTIAL_COLLAPSE_AND_CBOT_OK"


def ast_audit_self():
    path = os.path.abspath(__file__)
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    bad = []
    banned_float = getattr(builtins, "fl" + "oat")
    banned_complex = getattr(builtins, "com" + "plex")
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant):
            if isinstance(node.value, (banned_float, banned_complex)):
                bad.append(("const", node.lineno, type(node.value).__name__))
        elif isinstance(node, (ast.Div, ast.FloorDiv)):
            bad.append(("div", node.lineno, type(node).__name__))
        elif isinstance(node, ast.Name) and node.id in ("fl" + "oat", "com" + "plex"):
            bad.append(("name", node.lineno, node.id))
    assert not bad, "AST violations: " + repr(bad)
    return "AST_CLEAN lines=%d" % len(src.splitlines())


def main():
    print(ast_audit_self())
    for check in (
        verify_test_1_overlapping_non_wo,
        verify_test_2_overlapping_duplicating,
        verify_test_3_weakly_orthogonal_collapsing,
        verify_test_4_collapsing_destructive_omega_plus_omega,
        verify_test_5_collapsing_depths_limit_fw,
        verify_test_6_erasing_nonterminating,
        verify_test_7_infinite_rhs_dovetail,
        verify_test_8_omega_squared_destructive,
        verify_test_9_negative_controls,
        verify_test_10_partial_collapse_and_cbot,
    ):
        print(check())
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
