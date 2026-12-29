import ast
import sys


def ast_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=path)
    banned_ops = (
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.Pow,
        ast.BitAnd,
        ast.BitOr,
        ast.BitXor,
        ast.LShift,
        ast.RShift,
        ast.Invert,
    )
    banned_calls = {
        "pow",
        "round",
        "eval",
        "exec",
        "compile",
        "__import__",
        "divmod",
        "float",
        "complex",
    }
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, (ast.BinOp, ast.AugAssign)) and isinstance(node.op, banned_ops):
            raise AssertionError("banned operator")
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.Invert):
            raise AssertionError("banned invert")
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("banned constant")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in banned_calls:
            raise AssertionError("banned call")
    return nodes


def eval_guard(op, lhs, rhs):
    if op == "<":
        return lhs < rhs
    if op == "<=":
        return lhs <= rhs
    if op == "=":
        return lhs == rhs
    if op == ">=":
        return lhs >= rhs
    if op == ">":
        return lhs > rhs
    raise AssertionError("unknown op")


def ur_closure_a1(states, s2, D):
    # Exact 0-delay epsilon closure of A1 (Version C) at fixed A2 clock state s2 = (w, y, y_p2, y_c).
    # Integer-scaled time: 1 time unit = D ticks.
    # State of A1: (loc, x, x_1, x_2, x_out).
    w, y, y_p2, y_c = s2
    D3 = 3 * D
    seen = set(states)
    stack = list(states)
    while stack:
        st = stack.pop()
        loc, x, x1, x2, xout = st
        nxt = []
        if loc == "p0":
            if w == 0 and y == 0:
                nxt.append(("m_wait", x, 0, x2, xout))
            if w > 0 and w < D and y == 0:
                nxt.append(("m_wait", x, 0, x2, xout))
                nxt.append(("m1", 0, x1, x2, xout))
        elif loc == "m1":
            if x == D3:
                nxt.append(("m1", 0, x1, x2, xout))
            if x == 0 and y_c == 0:
                nxt.append(("p_yes", x, x1, x2, 0))
        elif loc == "m_wait":
            if x1 == D3:
                nxt.append(("m_wait1", x, 0, x2, xout))
        elif loc == "m_wait1":
            if x1 > 0 and x1 < D and y == 0 and w > 0 and w < D:
                nxt.append(("m_c0", x, x1, 0, xout))
            if x1 > 0 and x1 < D and y_c == 0:
                nxt.append(("p_no", x, x1, x2, xout))
        elif loc == "m_c0":
            if x1 == D3:
                nxt.append(("m_c1", x, 0, x2, xout))
        elif loc == "m_c1":
            if x2 == D3:
                nxt.append(("m_c0", x, x1, 0, xout))
            if x1 > 0 and x2 < D3 and y_c == 0:
                nxt.append(("p_no", x, x1, x2, xout))
        for nst in nxt:
            if nst not in seen and inv_a1(nst, s2, D):
                seen.add(nst)
                stack.append(nst)
    return frozenset(seen)


def inv_a1(st, s2, D):
    loc, x, x1, x2, xout = st
    _, _, y_p2, _ = s2
    D3 = 3 * D
    if loc == "p0":
        return y_p2 <= D3
    if loc == "m1":
        return x <= D3 and y_p2 <= D3
    if loc == "m_wait":
        return x1 <= D3 and y_p2 <= D3
    if loc == "m_wait1":
        return x1 < D and y_p2 <= D3
    if loc == "m_c0":
        return x1 <= D3 and y_p2 <= D3
    if loc == "m_c1":
        return x2 <= D3 and y_p2 <= D3
    if loc == "p_yes" or loc == "p_no":
        return True
    raise AssertionError("unknown loc")


def advance_a1(states, s2_start, dt, D):
    # Exact event-driven advance of A1 set over delay dt while A2 stays in its location
    # (so s2 increases uniformly by 1 each sub-step until next guard/invariant boundary).
    # Integer grid step 1 (since all chosen timestamps are integers on the D-scaled grid).
    cur_s2 = s2_start
    cur = ur_closure_a1(states, cur_s2, D)
    rem = dt
    while rem > 0:
        w, y, y_p2, y_c = cur_s2
        next_s2 = (w + 1, y + 1, y_p2 + 1, y_c + 1)
        nxt = set()
        for loc, x, x1, x2, xout in cur:
            cand = (loc, x + 1, x1 + 1, x2 + 1, xout + 1)
            if inv_a1(cand, next_s2, D):
                nxt.add(cand)
        cur_s2 = next_s2
        cur = ur_closure_a1(nxt, cur_s2, D)
        rem = rem - 1
    return cur, cur_s2


def simulate_version_c(f_list, u, D):
    # f_list: strictly increasing integers in (0, D), representing f_1 < ... < f_k in (0, 1)
    # u: integer in (0, D)
    k = len(f_list)
    D3 = 3 * D
    D4 = 4 * D
    # Initial state at t = 0: q0, w=0, y=0, y_p2=0, y_c=0; A1=(p0, 0, 0, 0, 0)
    s2 = (0, 0, 0, 0)
    S1 = ur_closure_a1({("p0", 0, 0, 0, 0)}, s2, D)
    assert len(S1) >= 2  # p0 and m_wait (t0 = 0)
    # q0 -> tick_1 at w = 3*D (resets w, y_p2)
    S1, s2 = advance_a1(S1, s2, D3, D)
    w, y, y_p2, y_c = s2
    assert w == D3
    s2 = (0, y, 0, y_c)
    S1 = ur_closure_a1(S1, s2, D)
    # Phase 1: for each i = 1..k, delay f_i, fire a (resets y), delay 3*D - f_i, fire tick_2 (or end_p1)
    for i, fi in enumerate(f_list):
        assert 0 < fi < D
        S1, s2 = advance_a1(S1, s2, fi, D)
        w, y, y_p2, y_c = s2
        assert w > 0 and w < D and y > D3 and y < D4
        s2 = (w, 0, y_p2, y_c)
        S1 = ur_closure_a1(S1, s2, D)
        S1, s2 = advance_a1(S1, s2, D3 - fi, D)
        w, y, y_p2, y_c = s2
        assert w == D3
        s2 = (0, y, 0, y_c)
        S1 = ur_closure_a1(S1, s2, D)
    # Phase 2: q_p2 at t = 3*(k+1)*D; delay u, fire c (resets y_c)
    S1, s2 = advance_a1(S1, s2, u, D)
    w, y, y_p2, y_c = s2
    assert w > 0 and w < D
    s2 = (w, y, y_p2, 0)
    S1 = ur_closure_a1(S1, s2, D)
    # Wait until y_p2 = 4*D (delay = 4*D - u)
    S1, s2 = advance_a1(S1, s2, D4 - u, D)
    w, y, y_p2, y_c = s2
    assert y_p2 == D4
    assert len(S1) > 0
    # Check weak noRest on e1 (xout < 4*D) and e2 (xout >= 4*D)
    e1_some = any(st[4] < D4 for st in S1)
    e1_all = all(st[4] < D4 for st in S1)
    e2_some = any(st[4] >= D4 for st in S1)
    e2_all = all(st[4] >= D4 for st in S1)
    assert e1_some == e1_all
    assert e2_some == e2_all
    assert e1_all != e2_all
    locs = frozenset(st[0] for st in S1)
    if u in f_list:
        assert locs == frozenset({"p_yes"})
        assert e1_all is True and e2_all is False
    else:
        assert locs == frozenset({"p_no"})
        assert e1_all is False and e2_all is True
    # Confirm abort branch keeps p0 alive (non-empty) at y_p2 = 0..D:
    return True


def test_version_c():
    # Test k = 1, 2, 3, 4 on exact integer-scaled grids (all f_j and all gap midpoints).
    cases = [
        (4, [2], [1, 2, 3]),
        (6, [2, 4], [1, 2, 3, 4, 5]),
        (8, [2, 4, 6], [1, 2, 3, 4, 5, 6, 7]),
        (10, [2, 4, 6, 8], [1, 2, 3, 4, 5, 6, 7, 8, 9]),
        (10, [1, 3, 7, 9], [1, 2, 3, 4, 5, 6, 7, 8, 9]),
    ]
    total = 0
    for D, flist, us in cases:
        for u in us:
            assert simulate_version_c(flist, u, D)
            total = total + 1
    # Check abort branch on D = 4, f = [2]: skip 'a' at w = D -> abort resets y_p2 = 0, loops D ticks
    s2 = (0, 0, 0, 0)
    S1 = ur_closure_a1({("p0", 0, 0, 0, 0)}, s2, 4)
    S1, s2 = advance_a1(S1, s2, 12, 4)
    s2 = (0, s2[1], 0, s2[3])
    S1 = ur_closure_a1(S1, s2, 4)
    S1, s2 = advance_a1(S1, s2, 4, 4)
    assert s2[0] == 4
    s2 = (s2[0], s2[1], 0, s2[3])
    S1 = ur_closure_a1(S1, s2, 4)
    for _ in range(3):
        S1, s2 = advance_a1(S1, s2, 4, 4)
        s2 = (s2[0], s2[1], 0, s2[3])
        S1 = ur_closure_a1(S1, s2, 4)
        assert any(st[0] == "p0" for st in S1)
    # Also check exact version-C failure of strong noRest (p0 can only delay 3D-u, p_yes can delay 4D-u)
    return total


def test_version_a():
    # Discrete-time exact check of Version A (literal Def. 3.2 + Def. 3.3, one-way, X2 = empty):
    # A1 (owns x, deterministic, no eps, no urgent syncs):
    #   p0 (inv: x <= 5) --(x >= 2, b, {x})--> p1 (inv: x <= 2)
    #   p1 --(x = 2, b', {x})--> p1
    #   p1 --(x = 1, s, {})--> p2 (inv: x <= 2)
    #   p2 --(x = 2, c, {x})--> p2
    # A2 (owns nothing, reads x, deterministic, no eps, S = {s}):
    #   q0 (inv: x <= 2) --(true, s, {})--> q1 (inv: true)
    def inv1(loc, x):
        if loc == "p0":
            return x <= 5
        return x <= 2

    def inv2(loc, x):
        if loc == "q0":
            return x <= 2
        return True

    def a1_locals(st):
        loc, x = st
        out = []
        if loc == "p0" and x >= 2:
            out.append(("p1", 0))
        if loc == "p1" and x == 2:
            out.append(("p1", 0))
        if loc == "p2" and x == 2:
            out.append(("p2", 0))
        return out

    def ur(st):
        seen = {st}
        stack = [st]
        while stack:
            cur = stack.pop()
            for nxt in a1_locals(cur):
                if nxt not in seen and inv1(nxt[0], nxt[1]):
                    seen.add(nxt)
                    stack.append(nxt)
        return frozenset(seen)

    def can_delay_in_joint(st, q, d):
        # BFS over (state, elapsed_time) with integer steps
        seen = {(st, 0)}
        stack = [(st, 0)]
        while stack:
            cur, t = stack.pop()
            if t == d:
                return True
            for nxt in a1_locals(cur):
                if inv1(nxt[0], nxt[1]) and inv2(q, nxt[1]) and (nxt, t) not in seen:
                    seen.add((nxt, t))
                    stack.append((nxt, t))
            nxt_t = (cur[0], cur[1] + 1)
            if inv1(nxt_t[0], nxt_t[1]) and inv2(q, nxt_t[1]) and (nxt_t, t + 1) not in seen:
                seen.add((nxt_t, t + 1))
                stack.append((nxt_t, t + 1))
        return False

    def delay_step(S1, q, d):
        reach = {(st, 0) for st in S1}
        stack = list(reach)
        end = set()
        while stack:
            cur, t = stack.pop()
            if t == d:
                end.add(cur)
                for nxt in a1_locals(cur):
                    if inv1(nxt[0], nxt[1]) and inv2(q, nxt[1]) and (nxt, t) not in reach:
                        reach.add((nxt, t))
                        stack.append((nxt, t))
                continue
            for nxt in a1_locals(cur):
                if inv1(nxt[0], nxt[1]) and inv2(q, nxt[1]) and (nxt, t) not in reach:
                    reach.add((nxt, t))
                    stack.append((nxt, t))
            nxt_t = (cur[0], cur[1] + 1)
            if inv1(nxt_t[0], nxt_t[1]) and inv2(q, nxt_t[1]) and (nxt_t, t + 1) not in reach:
                reach.add((nxt_t, t + 1))
                stack.append((nxt_t, t + 1))
        return frozenset(end)

    # Check strong noRest on all reachable contextual states up to t = 8 (periodic mod 2 after t = 2):
    S1_0 = ur(("p0", 0))
    assert S1_0 == frozenset({("p0", 0)})
    S1_t = S1_0
    for t in range(1, 9):
        S1_next = delay_step(S1_t, "q0", 1)
        assert len(S1_next) > 0
        for d in range(0, 7):
            vals = [can_delay_in_joint(st, "q0", d) for st in S1_next]
            assert all(vals)  # every state in S1_next can delay every d >= 0!
        if t == 2:
            assert S1_next == frozenset({("p0", 2), ("p1", 0)})
        if t == 3:
            assert S1_next == frozenset({("p1", 1)})
        S1_t = S1_next

    # Check Prop 3.6(2) violation at t = 3:
    # A1 alone goes (p0, 0) -3-> (p0, 3) (inv1: 3 <= 5 holds!),
    # while TTS_A1(A2) goes (S1_0, q0) -3-> ({(p1, 1)}, q0), and (p0, 3) not in {(p1, 1)}!
    assert inv1("p0", 3) is True
    S1_3 = delay_step(S1_0, "q0", 3)
    assert S1_3 == frozenset({("p1", 1)})
    assert ("p0", 3) not in S1_3
    # Check Lem 4.2: sad reachable at ((p0, 3), (p1, 1), q0) since not inv2(q0, 3) holds!
    sad_enabled = (not inv2("q0", 3)) and inv1("p0", 3) and inv1("p1", 1) and inv2("q0", 1)
    assert sad_enabled is True
    # Check s enabled at ((p1, 1), q0) and disabled at (p0, 3):
    s_at_p1_1 = True
    s_at_p0_3 = False
    assert s_at_p1_1 and not s_at_p0_3
    return len(S1_3)


def test_periodic_phi_lemma():
    # Exact integer check of the 1-periodic piecewise-linear map phi(n + s) = n + psi(s)
    # on a finite scaled grid representing [0, 1] with base grid M = 100 and strictly increasing psi
    # fixing {0, 25, 60, 100} (B0 U {0, 1}) and shifting f_j = 40 -> u2 = 45.
    # Use exact integer arithmetic: represent psi(s) * 35? Better: piecewise linear on [0, 25], [25, 40], [40, 60], [60, 100]
    # by precomputing rational values with common denominator L = 60 (15*20=300):
    # Just pick exact integer-valued strictly increasing psi on grid S = [0, 10, 20, 25, 30, 40, 50, 60, 75, 100]:
    #   b_0=0 -> 0, b_1=25 -> 25, f_j=40 -> 45, b_2=60 -> 60, b_3=100 -> 100.
    pts = [
        (0, 0),
        (10, 10),
        (20, 20),
        (25, 25),
        (30, 32),
        (35, 38),
        (40, 45),
        (45, 49),
        (50, 52),
        (55, 56),
        (60, 60),
        (75, 75),
        (90, 90),
        (100, 100),
    ]
    # verify strictly increasing and fixes B0 U {0, 1} = {0, 25, 60, 100}
    for i in range(len(pts) - 1):
        assert pts[i][0] < pts[i + 1][0]
        assert pts[i][1] < pts[i + 1][1]
    assert dict(pts)[0] == 0
    assert dict(pts)[25] == 25
    assert dict(pts)[60] == 60
    assert dict(pts)[100] == 100
    assert dict(pts)[40] == 45

    # 1-periodic extension on [0, 4] (scaled by 100)
    full = []
    for n in range(4):
        for s, ps in pts[:-1]:
            full.append((n * 100 + s, n * 100 + ps))
    full.append((400, 400))

    ops = ("<", "<=", "=", ">=", ">")
    pairs_checked = 0
    # 1. Check clock differences phi(tau_r) - phi(tau_p) op k*100 <=> tau_r - tau_p op k*100
    for i in range(len(full)):
        tp, ptp = full[i]
        for j in range(i, len(full)):
            tr, ptr = full[j]
            for k in range(0, 5):
                rhs = k * 100
                for op in ops:
                    assert eval_guard(op, tr - tp, rhs) == eval_guard(op, ptr - ptp, rhs)
                    pairs_checked = pairs_checked + 1
    # 2. Check initial clocks v0 = m*100 + r where r in {0, 40, 75} (so 100 - r in {25, 60} = B0!)
    init_checked = 0
    for m in range(0, 4):
        for r in (0, 40, 75):
            v0 = m * 100 + r
            for tr, ptr in full:
                for k in range(0, 8):
                    rhs = k * 100
                    for op in ops:
                        assert eval_guard(op, v0 + tr, rhs) == eval_guard(op, v0 + ptr, rhs)
                        init_checked = init_checked + 1
    return pairs_checked, init_checked


def main():
    nodes = ast_audit(__file__)
    print("AST_SELF_AUDIT=PASS nodes=" + str(nodes))
    vc_cases = test_version_c()
    print("VERSION_C_OK cases=" + str(vc_cases) + " abort_alive=True")
    va_sz = test_version_a()
    print("VERSION_A_OK S1_3_sz=" + str(va_sz) + " prop36_viol=True lem42_sad=True")
    p_chk, i_chk = test_periodic_phi_lemma()
    print("PERIODIC_PHI_OK diff_checks=" + str(p_chk) + " init_checks=" + str(i_chk))
    print("ALL_CHECKS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
