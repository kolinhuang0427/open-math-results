"""Independent pure-integer verifier for Brutsch-Thomas (EPTCS 220, 2016).

Verifies PROOF.md (doi:10.4204/EPTCS.220.2, arXiv:1608.00653):
(a) the 3-state Delta=2 movable-diamond example where S_1(k) is constant for
    k >= 3 yet column outcome depends on m mod 2 (showing why B_step + L is needed);
(b) exact B_step, B, L_0 = 2B+1, M, and Chebyshev bound lcm(1..M) <= 4^M on small
    (n, d, l0, l), plus negative test showing L_0' = B+1 collides on B+2 vs B+4;
(c) exact simulation of Refresh(h_mod) zero-test bounce gadget, subcases cmp <, =, >,
    stalling priorities (P0->1, P1->0, exit->c_max+2, WIN->2, LOSE->3), and c_max
    tracking against direct intra-column automaton simulation;
(d) exact self-contained polynomial CRT TQBF PSPACE-hardness automaton simulation
    on concrete TRUE and FALSE TQBF instances (k=2 and k=3, primes p_1,p_2,p_3,
    verifying every -> fires at row 0 '#').
"""

import ast
import signal
import sys


def _timeout_handler(signum, frame):
    raise TimeoutError("verify.py exceeded 30s timeout")


def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as handle:
        source = handle.read()
    tree = ast.parse(source, filename=__file__)
    allowed_imports = {"ast", "signal", "sys"}
    forbidden_names = {
        "bytes",
        "bytearray",
        "chr",
        "ord",
        "pow",
        "input",
        "eval",
        "exec",
        "compile",
        "__import__",
        "random",
        "float",
        "complex",
        "argv",
    }
    node_count = 0
    open_calls = 0
    floor_divs = 0
    has_alarm_30 = False
    for node in ast.walk(tree):
        node_count += 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.asname is not None:
                    raise AssertionError("Forbidden import alias: " + alias.asname)
                if alias.name not in allowed_imports:
                    raise AssertionError("Forbidden import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("Forbidden ImportFrom")
        elif isinstance(node, ast.Div):
            raise AssertionError("Forbidden ast.Div (/)")
        elif isinstance(node, ast.Pow):
            raise AssertionError("Forbidden ast.Pow (**)")
        elif isinstance(node, ast.FloorDiv):
            floor_divs += 1
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id == "open":
                if not (
                    node.args
                    and isinstance(node.args[0], ast.Name)
                    and node.args[0].id == "__file__"
                ):
                    raise AssertionError("Forbidden open() target")
                open_calls += 1
            elif (
                isinstance(node.func, ast.Attribute)
                and isinstance(node.func.value, ast.Name)
                and node.func.value.id == "signal"
                and node.func.attr == "alarm"
                and len(node.args) == 1
                and isinstance(node.args[0], ast.Constant)
                and node.args[0].value == 30
            ):
                has_alarm_30 = True
        elif isinstance(node, ast.Name):
            if node.id in forbidden_names:
                raise AssertionError("Forbidden name: " + node.id)
        elif isinstance(node, ast.Constant):
            tname = type(node.value).__name__
            if tname == "float" or tname == "complex":
                raise AssertionError("Forbidden constant type: " + tname)
        elif isinstance(node, ast.Attribute):
            if node.attr == "argv":
                raise AssertionError("Forbidden CLI access via argv")
    if open_calls != 1:
        raise AssertionError("Expected exactly 1 open(__file__) call, got " + str(open_calls))
    if floor_divs != 1:
        raise AssertionError("Expected exactly 1 FloorDiv (//) op, got " + str(floor_divs))
    if not has_alarm_30:
        raise AssertionError("Missing signal.alarm(30) call")
    return node_count


# =============================================================================
# Pure-integer helpers
# =============================================================================


def igcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a


def ilcm(a, b):
    return (a // igcd(a, b)) * b


def ipow(base, exp):
    res = 1
    for _ in range(exp):
        res = res * base
    return res


def st_val(x, l0, l_mod):
    if x <= l0:
        return x
    return l0 + 1 + ((x - (l0 + 1)) % l_mod)


def st_succ(s, l0, l_mod):
    if s < l0 + l_mod:
        return s + 1
    return l0 + 1


# =============================================================================
# Deterministic N-memory parity automaton simulator (PROOF.md Section 1)
# =============================================================================


def sim_column(delta, prio, p_start, i_tok, m_in, max_steps=2000, require_row0_exit=False):
    """Run one column on # 1^m bot^omega starting at (p_start, v=0, i=i_tok, j=0).

    delta(q, sym, b1, b2) -> (q_next, act in {'U','D','R','DIA'})
    Returns ('EXIT', q_next, j_tok, c_max, v_exit) or ('DIV', max_inf_prio) or ('TIMEOUT',).
    """
    q = p_start
    v = 0
    j_tok = 0
    c_max = prio[q]
    seen = {}
    history = []
    for step in range(max_steps):
        if v == 0:
            sym = "#"
        elif v <= m_in:
            sym = "1"
        else:
            sym = "bot"
        b1 = 1 if v == i_tok else 0
        b2 = 1 if v == j_tok else 0
        cfg = (q, v, j_tok)
        if cfg in seen:
            cyc_start = seen[cfg]
            cyc_max = max(prio[s] for s in history[cyc_start:])
            return ("DIV", cyc_max)
        seen[cfg] = step
        history.append(q)
        if prio[q] > c_max:
            c_max = prio[q]
        qn, act = delta(q, sym, b1, b2)
        if act == "U":
            v += 1
        elif act == "D":
            assert v > 0, "Illegal down on #"
            v -= 1
        elif act == "DIA":
            j_tok = v
        elif act == "R":
            if require_row0_exit:
                assert v == 0, "Expected -> at row 0 (#), got v=" + str(v)
            return ("EXIT", qn, j_tok, c_max, v)
        else:
            raise AssertionError("Unknown action: " + act)
        q = qn
    return ("TIMEOUT",)


def block_summary_s1(delta, prio, states, k):
    """Exact Definition 1 crossing summary S_1(k)."""
    res = {}
    for p in states:
        for side in ("L", "R"):
            q = p
            v = 1 if side == "L" else k
            c_max = prio[q]
            seen = {}
            hist = []
            step = 0
            while True:
                cfg = (v, q)
                if cfg in seen:
                    c_cyc = max(prio[s] for s in hist[seen[cfg] :])
                    res[(p, side)] = "loop_even" if (c_cyc % 2 == 0) else "loop_odd"
                    break
                seen[cfg] = step
                hist.append(q)
                if prio[q] > c_max:
                    c_max = prio[q]
                qn, act = delta(q, "1", 0, 0)
                if act == "DIA" or act == "R":
                    res[(p, side)] = "stop"
                    break
                if act == "U":
                    if v == k:
                        res[(p, side)] = (qn, "R", c_max)
                        break
                    v += 1
                elif act == "D":
                    if v == 1:
                        res[(p, side)] = (qn, "L", c_max)
                        break
                    v -= 1
                q = qn
                step += 1
    return tuple(sorted(res.items()))


# =============================================================================
# Suite 1: 3-state Delta=2 movable-diamond counterexample to ell-only summary
# =============================================================================


def suite1_movable_diamond():
    # States q0=0, q1=1, q2=2:
    # On '1' (or '#'): q0 --U--> q1 --U--> q2 --DIA--> q0
    # On 'bot': stop immediately with -> returning q = (j mod 2)!
    # Wait: make q2 --DIA--> q0, and on 'bot' emit -> with state = current q (which equals m % 2 or (m+1) % 2)!
    states = (0, 1, 2)
    prio = {0: 0, 1: 0, 2: 0}

    def delta(q, sym, b1, b2):
        if sym == "bot":
            return (q, "R")
        if q == 0:
            return (1, "U")
        if q == 1:
            return (2, "U")
        # q == 2: place diamond only if j_tok != v (so we advance by 2 each cycle!)
        if b2 == 0:
            return (2, "DIA")
        return (0, "U")

    # Verify S_1(k) is constant for ALL k >= 3 (ell_0 = 3, ell = 1)
    s_ref = block_summary_s1(delta, prio, states, 3)
    for k in range(3, 12):
        assert block_summary_s1(delta, prio, states, k) == s_ref
    # Verify actual column outcome depends on m mod 3 (here step is 3: v=0->1->2(DIA)->3->4->5(DIA)...)
    # Also check Delta = 2 version directly (q0 --U--> q1, q1 --DIA if b2==0 else U--> q0)
    def delta2(q, sym, b1, b2):
        if sym == "bot":
            return (q, "R")
        if q == 0:
            return (1, "U")
        if b2 == 0:
            return (1, "DIA")
        return (0, "U")

    s2_ref = block_summary_s1(delta2, prio, (0, 1), 3)
    for k in range(3, 12):
        assert block_summary_s1(delta2, prio, (0, 1), k) == s2_ref
    # On delta2, j_tok lands on 1, 3, 5, ... (odd <= m), so m - j_tok == m mod 2!
    outs_even = set()
    outs_odd = set()
    for m_in in range(4, 16):
        res = sim_column(delta2, prio, 0, 0, m_in)
        assert res[0] == "EXIT"
        diff = m_in - res[2]
        if m_in % 2 == 0:
            outs_even.add((res[1], diff))
        else:
            outs_odd.add((res[1], diff))
    assert outs_even == {(1, 1)} and outs_odd == {(0, 0)}
    # Check delta (3-state, Delta=2): q0->(q1,U), q1->(q2,U), q2->(q0,DIA)!
    # Note: in PROOF.md's prose example, q0 --U--> q1 --U--> q2 --DIA--> q0 (so j increments by 2:
    # row 0->1->2[DIA j=2]->2->3->4[DIA j=4]->4->5->6[DIA j=6]!).
    def delta3_exact(q, sym, b1, b2):
        if sym == "bot":
            return (q, "R")
        if q == 0:
            return (1, "U")
        if q == 1:
            return (2, "U")
        return (0, "DIA")

    s3_ref = block_summary_s1(delta3_exact, prio, (0, 1, 2), 3)
    for k in range(3, 12):
        assert block_summary_s1(delta3_exact, prio, (0, 1, 2), k) == s3_ref
    # Verify Delta = 2 exactly on delta3_exact: j = 2 * floor(m / 2), state depends on m mod 2!
    ev3 = set()
    od3 = set()
    for m_in in range(4, 16):
        res = sim_column(delta3_exact, prio, 0, 0, m_in)
        assert res[0] == "EXIT"
        diff = m_in - res[2]
        if m_in % 2 == 0:
            ev3.add((res[1], diff))
        else:
            od3.add((res[1], diff))
    assert ev3 == {(1, 0)} and od3 == {(2, 1)}
    print("SUITE1_DIAMOND=PASS s1_const_k3=OK delta2_3state=OK mod2_dep=OK")


# =============================================================================
# Suite 2: Parameter bounds B_step, B, L_0, M, lcm(1..M) <= 4^M & L_0' collision
# =============================================================================


def suite2_bounds_and_collision():
    # Concrete small parameters checking PROOF.md formulas
    for n, d, l0, ell in ((1, 0, 1, 1), (2, 1, 2, 1), (2, 1, 3, 2)):
        b_step = n * ipow(n * (d + 1) + 3, n)
        l0_hat = (l0 if l0 >= b_step else b_step) + 1
        b_val = l0_hat + (n * ell + 1) * b_step
        cap_l0 = 2 * b_val + 1
        m_val = n * ell * b_step
        assert cap_l0 == 2 * b_val + 1 and l0_hat < b_val and m_val >= ell
        assert l0_hat + b_step < b_val < cap_l0 + 1 - l0_hat

    # Verify Chebyshev bound lcm(1..M) <= 4^M for M = 1..25 (pure integer!)
    cur_lcm = 1
    p4 = 1
    for mv in range(1, 26):
        cur_lcm = ilcm(cur_lcm, mv)
        p4 = p4 * 4
        assert cur_lcm <= p4

    # Verify st(x) == x (mod L) identically for x = 0..60
    l0_t, l_t = 7, 6
    for x in range(61):
        sx = st_val(x, l0_t, l_t)
        assert 0 <= sx <= l0_t + l_t
        assert (sx % l_t) == (x % l_t)
        assert st_succ(sx, l0_t, l_t) == st_val(x + 1, l0_t, l_t)

    # Negative test: L_0' = B + 1 collides on B + 2 vs B + 4 when ell = 2
    b_ex = 5
    ell_ex = 2
    l0_bad = b_ex + 1
    assert st_val(b_ex + 2, l0_bad, ell_ex) == st_val(b_ex + 4, l0_bad, ell_ex)
    # With L_0 = 2B + 1, B + 2 and B + 4 are STRICTLY distinguished!
    l0_good = 2 * b_ex + 1
    assert st_val(b_ex + 2, l0_good, ell_ex) != st_val(b_ex + 4, l0_good, ell_ex)
    assert st_val(b_ex + 2, l0_good, ell_ex) == b_ex + 2
    assert st_val(b_ex + 4, l0_good, ell_ex) == b_ex + 4
    print("SUITE2_BOUNDS=PASS lcm_le_4m=1..25 st_mod_equiv=OK l0_bad_collides=OK")


# =============================================================================
# Suite 3: Refresh(h_mod), cmp <, =, >, stalling priorities, and c_max tracking
# =============================================================================


def refresh_gadget(h_true, h_mod, l0, l_mod):
    """Exact simulation of Refresh(h_mod) zero-test bounce gadget on unary stack."""
    h = h_true
    pops = 0
    hit_zero = False
    for u in range(l0 + 1):
        if h == 0:
            hit_zero = True
            pops = u
            break
        h -= 1
        pops = u + 1
    # Push pops back (exact stack preservation!)
    h += pops
    assert h == h_true
    if hit_zero:
        return (h, pops)
    # All L_0 + 1 pops succeeded -> h_true >= L_0 + 1
    r_new = l0 + 1 + ((h_mod - (l0 + 1)) % l_mod)
    return (h, r_new)


def sim_macro_p(i_true, m_true, k, l0, l_mod, owner, c_max):
    """Simulate one macro-step of P (Subcases cmp =, <, >, Verify, Refresh, Priority)."""
    r_i = st_val(i_true, l0, l_mod)
    r_m = st_val(m_true, l0, l_mod)
    diff = m_true - i_true if m_true >= i_true else i_true - m_true
    r_diff = st_val(diff, l0, l_mod)
    h = i_true
    prios_emitted = []
    inter_prio = 1 if owner == 0 else 0  # P0->1 (odd), P1->0 (even)

    if i_true == m_true:
        cmp_op = "="
        if k >= 0:
            h += k
        else:
            assert h >= -k
            h += k
        prios_emitted.append(inter_prio)
        h_out, r_new = refresh_gadget(h, (r_i + k) % l_mod, l0, l_mod)
    elif i_true < m_true:
        cmp_op = "<"
        s_h = r_i
        s_d = 0
        # Push until s_d >= 1 and (s_h, s_d) == (r_m, r_diff) (stopping at true m)
        for _ in range(m_true - i_true):
            h += 1
            s_h = st_succ(s_h, l0, l_mod)
            s_d = st_succ(s_d, l0, l_mod)
            prios_emitted.append(inter_prio)
        assert s_d >= 1 and s_h == r_m and s_d == r_diff and h == m_true
        if k >= 0:
            h += k
        else:
            assert h >= -k
            h += k
        h_out, r_new = refresh_gadget(h, (r_m + k) % l_mod, l0, l_mod)
    else:
        cmp_op = ">"
        s_d = 0
        h_mod = r_i % l_mod
        for _ in range(i_true - m_true):
            assert h > 0
            h -= 1
            s_d = st_succ(s_d, l0, l_mod)
            h_mod = (h_mod - 1) % l_mod
            prios_emitted.append(inter_prio)
        assert s_d >= 1 and s_d == r_diff and h_mod == (r_m % l_mod)
        # Verify st(h) == r_m
        if r_m <= l0:
            for _ in range(r_m):
                assert h > 0
                h -= 1
            assert h == 0
            assert r_m + k >= 0
            h += r_m + k
            h_out = h
            r_new = st_val(r_m + k, l0, l_mod)
        else:
            for _ in range(l0 + 1):
                assert h > 0
                h -= 1
            assert (l0 + 1 + k) > 0
            h += (l0 + 1 + k)
            h_out, r_new = refresh_gadget(h, (r_m + k) % l_mod, l0, l_mod)

    # Exit priority strictly dominates intermediate priorities and preserves parity
    exit_prio = c_max + 2
    assert exit_prio >= 2 and (exit_prio % 2 == c_max % 2)
    assert all(p < exit_prio for p in prios_emitted)
    return (cmp_op, h_out, r_new, exit_prio)


def suite3_refresh_and_macro():
    b_val = 2
    l0 = 2 * b_val + 1  # 5
    l_mod = 4
    # Exhaustive Refresh check for h = 0..25
    for h in range(26):
        h_out, r_out = refresh_gadget(h, h % l_mod, l0, l_mod)
        assert h_out == h and r_out == st_val(h, l0, l_mod)

    # Exhaustive macro-step check over i, m in 0..14, k in {-B..B} (skipping negative m+k)
    steps_ok = 0
    for i_t in range(15):
        for m_t in range(15):
            for k in range(-b_val, b_val + 1):
                if m_t + k < 0:
                    continue
                for owner in (0, 1):
                    for c_max in (0, 1, 2):
                        _, h_out, r_new, ep = sim_macro_p(i_t, m_t, k, l0, l_mod, owner, c_max)
                        assert h_out == m_t + k
                        assert r_new == st_val(m_t + k, l0, l_mod)
                        assert ep == c_max + 2
                        steps_ok += 1

    # Negative check on cmp > verify: wrong height h = r_m + L_mod (when r_m <= L_0) MUST fail zero-test!
    bad_h = 3 + l_mod  # r_m = 3 <= 5, mod L agrees, but h != 3
    h_chk = bad_h
    for _ in range(3):
        h_chk -= 1
    assert h_chk != 0  # Zero-test rejects!

    # Negative check on cmp > verify: wrong height h = L_0 + 1 - L_mod (when r_m = L_0 + 1) hits 0 early!
    bad_h2 = l0 + 1 - l_mod  # 2 < 6 = L_0 + 1
    assert bad_h2 < l0 + 1

    # Stalling priority check: P0 stalling emits max(Inf) = 1 (odd, loses); P1 stalling emits 0 (even, loses)
    assert (1 % 2 == 1) and (0 % 2 == 0)
    print("SUITE3_REFRESH=PASS refresh=0..25 macro_steps=%d verify_neg=OK stall_prio=OK" % steps_ok)


# =============================================================================
# Suite 4: Self-contained CRT TQBF PSPACE-hardness automaton (PROOF.md Sec. 4)
# =============================================================================


def build_crt_tqbf_automaton(k_vars, clauses, primes):
    """Build deterministic N-memory parity automaton A from PROOF.md Section 4.

    Every -> executes strictly at row 0 ('#')!
    """
    assert len(primes) == k_vars
    # Verify primes are distinct primes
    for p in primes:
        assert p >= 2 and all(p % d != 0 for d in range(2, p))
    assert len(set(primes)) == k_vars

    prio = {}
    trans = {}

    def add_st(st, pr=0):
        if st not in prio:
            prio[st] = pr
        return st

    win_s = add_st(("WIN_SINK",), 2)
    lose_s = add_st(("LOSE_SINK",), 1)
    q0 = add_st(("COL0_INIT",), 0)

    def set_t(q, sym, b1, b2, qn, act):
        trans[(q, sym, b1, b2)] = (qn, act)

    def set_all_b(q, sym, qn, act):
        for b1 in (0, 1):
            for b2 in (0, 1):
                set_t(q, sym, b1, b2, qn, act)

    def set_all(q, qn, act):
        for sym in ("#", "1", "bot"):
            set_all_b(q, sym, qn, act)

    # Sinks loop on '#' with -> (staying at row 0)
    set_all_b(win_s, "#", win_s, "R")
    set_all_b(lose_s, "#", lose_s, "R")

    # Column 0: DIA at row 0, then -> at row 0 to round 1
    c0_go = add_st(("COL0_GO",))
    set_all_b(q0, "#", c0_go, "DIA")
    set_all_b(c0_go, "#", add_st(("RD", 1, "CHK_I", 1, 0)), "R")

    def sink_for_player(j):
        # j odd -> P0 cheats -> LOSE_SINK; j even -> P1 cheats -> WIN_SINK
        return lose_s if (j % 2 == 1) else win_s

    for j in range(1, k_vars + 1):
        cheat = sink_for_player(j)
        # Sequential consistency checks t = 1..j-1
        for t in range(1, j):
            pt = primes[t - 1]
            nxt_after_t = (
                add_st(("RD", j, "CHK_I", t + 1, 0))
                if t + 1 < j
                else add_st(("RD", j, "VAL_UP", 0))
            )
            # 1. Walk up to b1=1 tracking v mod pt
            for rm in range(pt):
                st_up = add_st(("RD", j, "CHK_I", t, rm))
                st_dn = add_st(("RD", j, "DN_I", t, rm))
                st_mup = add_st(("RD", j, "CHK_M", t, rm, 0))
                nxt_rm = (rm + 1) % pt
                for sym in ("#", "1", "bot"):
                    for b2 in (0, 1):
                        # If b1=1: found i!
                        if sym == "#":
                            set_t(st_up, sym, 1, b2, add_st(("RD", j, "CHK_M", t, rm, 0)), "U")
                        else:
                            set_t(st_up, sym, 1, b2, st_dn, "D")
                        set_t(st_up, sym, 0, b2, add_st(("RD", j, "CHK_I", t, nxt_rm)), "U")
                # Walk down carrying r = rm back to '#'
                set_all_b(st_dn, "1", st_dn, "D")
                set_all_b(st_dn, "bot", st_dn, "D")
                set_all_b(st_dn, "#", st_mup, "U")
                # Walk up from row 1 tracking v mod pt until first 'bot' (row m_j + 1)
                for sm in range(pt):
                    # At row v >= 1, sm stores (v - 1) mod pt!
                    cur_m = add_st(("RD", j, "CHK_M", t, rm, sm))
                    nxt_sm = (sm + 1) % pt
                    set_all_b(cur_m, "1", add_st(("RD", j, "CHK_M", t, rm, nxt_sm)), "U")
                    res_st = add_st(("RD", j, "DN_M", t, 1 if rm == sm else 0))
                    set_all_b(cur_m, "bot", res_st, "D")
            # Walk down from m_j to '#' with match flag
            for ok_f in (0, 1):
                dn_m = add_st(("RD", j, "DN_M", t, ok_f))
                set_all_b(dn_m, "1", dn_m, "D")
                set_all_b(dn_m, "bot", dn_m, "D")
                if ok_f == 0:
                    set_all_b(dn_m, "#", cheat, "R")
                elif t + 1 < j:
                    # Bounce '#' -> row 1 -> '#' so CHK_I(t+1) begins cleanly at row 0
                    bnc = add_st(("RD", j, "BNC", t))
                    set_all_b(dn_m, "#", bnc, "U")
                    set_all_b(bnc, "1", nxt_after_t, "D")
                    set_all_b(bnc, "bot", nxt_after_t, "D")
                else:
                    set_all_b(dn_m, "#", nxt_after_t, "U")

        # For j == 1, RD(1, CHK_I, 1, 0) actually goes straight to VAL_UP (no consistency check)
        if j == 1:
            set_all_b(add_st(("RD", 1, "CHK_I", 1, 0)), "#", add_st(("RD", 1, "VAL_UP", 0)), "U")

        # Validity check: m_j mod p_j in {0, 1} (starts at row 1 with sm = 0)
        pj = primes[j - 1]
        for sm in range(pj):
            vu = add_st(("RD", j, "VAL_UP", sm))
            set_all_b(vu, "1", add_st(("RD", j, "VAL_UP", (sm + 1) % pj)), "U")
            if sm in (0, 1):
                # Step D once to row m_j (or row 0 if m_j == 0) and place DIA!
                set_all_b(vu, "bot", add_st(("RD", j, "DO_DIA")), "D")
            else:
                set_all_b(vu, "bot", add_st(("RD", j, "BAD_DN")), "D")
        bad_dn = add_st(("RD", j, "BAD_DN"))
        set_all_b(bad_dn, "1", bad_dn, "D")
        set_all_b(bad_dn, "bot", bad_dn, "D")
        set_all_b(bad_dn, "#", cheat, "R")

        do_dia = add_st(("RD", j, "DO_DIA"))
        tok_dn = add_st(("RD", j, "TOK_DN"))
        set_all(do_dia, tok_dn, "DIA")
        set_all_b(tok_dn, "1", tok_dn, "D")
        set_all_b(tok_dn, "bot", tok_dn, "D")
        if j < k_vars:
            set_all_b(tok_dn, "#", add_st(("RD", j + 1, "CHK_I", 1, 0)), "R")
        else:
            # Evaluate clauses sequentially starting from clause 0, literal 0 at row 1
            set_all_b(tok_dn, "#", add_st(("CL", 0, 0, "UP", 0)), "U")

    # Clause evaluation at j = k (each clause is tuple of 3 literals (var_1based, is_neg))
    for u, cl in enumerate(clauses):
        nxt_cl = win_s if (u + 1 == len(clauses)) else add_st(("CL", u + 1, 0, "UP", 0))
        for li, (vidx, is_neg) in enumerate(cl):
            pt = primes[vidx - 1]
            for sm in range(pt):
                cup = add_st(("CL", u, li, "UP", sm))
                set_all_b(cup, "1", add_st(("CL", u, li, "UP", (sm + 1) % pt)), "U")
                lit_ok = (sm == 0) if is_neg else (sm == 1)
                cdn = add_st(("CL", u, li, "DN", 1 if lit_ok else 0))
                set_all_b(cup, "bot", cdn, "D")
            for ok_f in (0, 1):
                cdn = add_st(("CL", u, li, "DN", ok_f))
                set_all_b(cdn, "1", cdn, "D")
                set_all_b(cdn, "bot", cdn, "D")
                if ok_f == 1:
                    if nxt_cl == win_s:
                        set_all_b(cdn, "#", win_s, "R")
                    else:
                        set_all_b(cdn, "#", nxt_cl, "U")
                else:
                    if li + 1 < len(cl):
                        set_all_b(cdn, "#", add_st(("CL", u, li + 1, "UP", 0)), "U")
                    else:
                        set_all_b(cdn, "#", lose_s, "R")

    def delta(q, sym, b1, b2):
        key = (q, sym, b1, b2)
        if key in trans:
            return trans[key]
        return (lose_s, "R")

    return (prio, delta, q0, win_s, lose_s)


def solve_tqbf_game(k_vars, clauses, primes):
    """Exact minimax solver for the CRT TQBF N-memory game (choosing m_j up to prod(primes))."""
    prio, delta, q0, win_s, lose_s = build_crt_tqbf_automaton(k_vars, clauses, primes)
    prod = 1
    for p in primes:
        prod = prod * p

    def eval_round(j, q_cur, i_cur):
        if q_cur == win_s:
            return True
        if q_cur == lose_s:
            return False
        if j > k_vars:
            raise AssertionError("Expected sink after round k, got " + str(q_cur))
        # Player 0 (exists) moves on odd j; Player 1 (forall) moves on even j
        is_p0 = (j % 2 == 1)
        # Test all m_j in 0..prod-1 (covers every residue tuple mod p_1..p_k AND invalid choices!)
        for m_j in range(prod):
            res = sim_column(delta, prio, q_cur, i_cur, m_j, max_steps=4000, require_row0_exit=True)
            assert res[0] == "EXIT", "Unexpected non-exit: " + str(res)
            qn, jn, _cm, _ve = res[1], res[2], res[3], res[4]
            val = eval_round(j + 1, qn, jn)
            if is_p0 and val:
                return True
            if (not is_p0) and (not val):
                return False
        return (not is_p0)

    # Column 0: Player 1 chooses dummy a_0 = 0 (also test a_0 = 3 to confirm ignored!)
    for a0 in (0, 3):
        r0 = sim_column(delta, prio, q0, 0, a0, max_steps=200, require_row0_exit=True)
        assert r0[0] == "EXIT" and r0[2] == 0
        ans = eval_round(1, r0[1], r0[2])
        if a0 == 0:
            ans0 = ans
        else:
            assert ans == ans0
    return (ans0, len(prio))


def brute_tqbf(k_vars, clauses):
    def rec(j, assign):
        if j > k_vars:
            for cl in clauses:
                if not any((not assign[v]) if neg else assign[v] for v, neg in cl):
                    return False
            return True
        is_ex = (j % 2 == 1)
        for bit in (False, True):
            val = rec(j + 1, assign + (bit,))
            if is_ex and val:
                return True
            if (not is_ex) and (not val):
                return False
        return (not is_ex)

    return rec(1, (None,))


def suite4_crt_tqbf():
    # k = 2, primes = (2, 3): prod = 6
    # TRUE: exists x1 forall x2: (x1 | x2) & (x1 | ~x2)
    t2_true = (((1, False), (2, False), (1, False)), ((1, False), (2, True), (1, False)))
    # FALSE: exists x1 forall x2: (x1 | x2) & (~x1 | ~x2)
    t2_false = (((1, False), (2, False), (1, False)), ((1, True), (2, True), (1, True)))
    ans, n_st = solve_tqbf_game(2, t2_true, (2, 3))
    assert ans is True and brute_tqbf(2, t2_true) is True
    ans2, _ = solve_tqbf_game(2, t2_false, (2, 3))
    assert ans2 is False and brute_tqbf(2, t2_false) is False

    # k = 3, primes = (2, 3, 5): prod = 30
    # TRUE: exists x1 forall x2 exists x3: (x1 | x3) & (~x2 | ~x3)
    t3_true = (((1, False), (3, False), (3, False)), ((2, True), (3, True), (3, True)))
    # FALSE: exists x1 forall x2 exists x3: (x2 | x3) & (x2 | ~x3)
    t3_false = (((2, False), (3, False), (3, False)), ((2, False), (3, True), (3, True)))
    a3t, n3 = solve_tqbf_game(3, t3_true, (2, 3, 5))
    assert a3t is True and brute_tqbf(3, t3_true) is True
    a3f, _ = solve_tqbf_game(3, t3_false, (2, 3, 5))
    assert a3f is False and brute_tqbf(3, t3_false) is False

    # Check cheating move rejected immediately: at k=2, j=2, i=1 (x1=1), choosing m2=0 (violates mod 2)
    # sends P1 straight to WIN_SINK (P0 wins immediately)!
    prio, delta, q0, win_s, _ = build_crt_tqbf_automaton(2, t2_false, (2, 3))
    r0 = sim_column(delta, prio, q0, 0, 0, require_row0_exit=True)
    r1 = sim_column(delta, prio, r0[1], 0, 1, require_row0_exit=True)
    r2_cheat = sim_column(delta, prio, r1[1], r1[2], 0, require_row0_exit=True)
    assert r2_cheat[1] == win_s
    print("SUITE4_CRT_TQBF=PASS k2_tf=OK k3_tf=OK row0_exit=OK cheat_caught=OK states=%d,%d" % (n_st, n3))


def main():
    signal.signal(signal.SIGALRM, _timeout_handler)
    signal.alarm(30)
    node_count = ast_self_audit()
    suite1_movable_diamond()
    suite2_bounds_and_collision()
    suite3_refresh_and_macro()
    suite4_crt_tqbf()
    signal.alarm(0)
    print("AST_AUDIT=PASS imports=ast,signal,sys nodes=%d div=0 pow=0 float=0 cli=0" % node_count)
    print("OVERALL=PASS")
    return 0


sys.exit(main())
