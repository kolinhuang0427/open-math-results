"""Zero-float pure-stdlib verification for cozman-maua-jair5482-unbounded-credal-plp.

Checks:
  1. AST self-audit (only imports ast, sys; binops in Add/Sub/Mult; augops empty; no floats).
  2. Exact bit-vector predicates (succ, lt_x, in_used) for p in {1, 2}, q in {p+2, p+3},
     and all input lengths |x| in {0..2^p}.
  3. End-to-end grounding & exact Gelfond-Lifschitz stable-model enumeration of L_V(x)
     (p = 1, q = 3, 8 tape cells, 8 steps) for a concrete deterministic TM V(x, w1, w2),
     verifying:
       - exact 1-to-1 bijection between stable models Gamma(theta) and w2 in {0,1}^{2^p}
         across all 4 x 4 = 16 pairs (w1, w2),
       - exact match accept in M(w1, w2) <=> V(x, w1, w2) = 1,
       - Theorem 1 consistency check (with clash :- not clash, not accept) on YES and NO instances,
       - Theorem 2 upper probability P_hi(accept) and Theorem 3 lower probability P_lo(accept)
         using exact integer numerators/denominators (zero floats!).
  4. Exact membership inequalities (1)-(4) and power-of-2 padding D_up, D_lo across non-dyadic
     probabilities, thresholds gamma in {0, 1/3, 1/2, 2/3, 1}, and all P(E) = 0 edge cases.
"""

import ast
import sys


def ast_self_audit():
    with open(__file__, "r", encoding="utf-8") as fh:
        tree = ast.parse(fh.read(), filename=__file__)
    allowed_imports = {"ast", "sys"}
    allowed_binops = (ast.Add, ast.Sub, ast.Mult)
    bad = []
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    bad.append(("import", alias.name))
        elif isinstance(node, ast.ImportFrom):
            bad.append(("importfrom", node.module))
        elif isinstance(node, ast.BinOp):
            if not isinstance(node.op, allowed_binops):
                bad.append(("binop", type(node.op).__name__))
        elif isinstance(node, ast.AugAssign):
            bad.append(("augop", type(node.op).__name__))
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                bad.append(("float", node.value))
    if bad:
        raise AssertionError("AST audit failed: " + repr(bad))
    return nodes


def rem(a, b):
    assert b > 0 and a >= 0
    x = a
    while x >= b:
        x = x - b
    return x


def exact_half(x):
    assert x >= 0
    h = 0
    while h + h < x:
        h = h + 1
    assert h + h == x
    return h


def pow2(e):
    r = 1
    for _ in range(e):
        r = r + r
    return r


def to_bits(val, width):
    bits = [0] * width
    cur = val
    for idx in range(width - 1, -1, -1):
        b = rem(cur, 2)
        bits[idx] = b
        cur = exact_half(cur - b)
    assert cur == 0
    return tuple(bits)


def from_bits(bits):
    val = 0
    for b in bits:
        val = val + val + b
    return val


def all_tuples(width):
    cnt = pow2(width)
    res = []
    for i in range(cnt):
        res.append(to_bits(i, width))
    return res


def check_bitvec_predicates():
    total_checks = 0
    for p in [1, 2]:
        two_p = pow2(p)
        for q in [p + 2, p + 3]:
            two_q = pow2(q)
            dom_q = all_tuples(q)
            dom_p = all_tuples(p)

            # succ(a, b) facts
            succ_pairs = set()
            for k in range(1, q + 1):
                for pref in all_tuples(k - 1):
                    a = pref + (0,) + (1,) * (q - k)
                    b = pref + (1,) + (0,) * (q - k)
                    succ_pairs.add((a, b))
            assert len(succ_pairs) == two_q - 1
            for a in dom_q:
                for b in dom_q:
                    exp = (from_bits(b) == from_bits(a) + 1)
                    assert ((a, b) in succ_pairs) == exp
            total_checks = total_checks + 1

            # in_used prefixes
            p1 = (0,) * (q - p)
            p2 = (0,) * (q - p - 1) + (1,)
            p3 = (0,) * (q - p - 2) + (1, 0)
            used = set()
            for u in dom_p:
                used.add(p1 + u)
                used.add(p2 + u)
                used.add(p3 + u)
            assert len(used) == 3 * two_p
            for iv in dom_q:
                iv_int = from_bits(iv)
                exp = (iv_int < 3 * two_p)
                assert (iv in used) == exp
            total_checks = total_checks + 1

            # lt_x for every |x| in 0..2^p
            for nx in range(two_p + 1):
                lt_set = set()
                if nx == two_p:
                    for u in dom_p:
                        lt_set.add(u)
                else:
                    bx = to_bits(nx, p)
                    for k in range(p):
                        if bx[k] == 1:
                            for suff in all_tuples(p - k - 1):
                                lt_set.add(bx[:k] + (0,) + suff)
                for u in dom_p:
                    assert (u in lt_set) == (from_bits(u) < nx)
                total_checks = total_checks + 1
    return total_checks


def gl_stable_models(atoms, rules):
    # Each rule is (head, pos_tuple, neg_tuple).
    # For our locally stratified + choice-layer grounded program, enumerate all 2^|choice|
    # candidates for {omega, nomega} and compute unique stratified fixpoint for the rest!
    # Also verify exact Gelfond-Lifschitz reduct definition: lfp(P^M) == M.
    choice_pairs = []
    seen = set()
    for a in atoms:
        if a[0] == "omega":
            u = a[1]
            if u not in seen:
                seen.add(u)
                choice_pairs.append(u)
    choice_pairs.sort()
    k = len(choice_pairs)
    models = []
    # Check every assignment to (omega(u), nomega(u)) with omega != nomega
    for mask in range(pow2(k)):
        bits = to_bits(mask, k)
        # Compute stratified closure on rules after fixing choice atoms
        m_set = set()
        for idx in range(k):
            u = choice_pairs[idx]
            if bits[idx] == 1:
                m_set.add(("omega", u))
            else:
                m_set.add(("nomega", u))
        # Build non-choice rules and run layer-by-layer (stratified by time T, then accept, then clash)
        # First compute definite layer 0 (succ, in_used, lt_x, theta, head(0), state(0), sym(0))
        def run_reduct_lfp(interp):
            reduct = []
            for h, pos, neg in rules:
                drop = False
                for na in neg:
                    if na in interp:
                        drop = True
                        break
                if not drop:
                    reduct.append((h, pos))
            cur = set()
            changed = True
            while changed:
                changed = False
                for h, pos in reduct:
                    if h in cur:
                        continue
                    ok = True
                    for pa in pos:
                        if pa not in cur:
                            ok = False
                            break
                    if ok:
                        cur.add(h)
                        changed = True
            return cur

        # Compute candidate interpretation inductively by step t
        # Non-clash rules are strictly acyclic once (theta, omega) are fixed, so single forward pass suffices!
        prog = set(m_set)
        # Stratum 0 facts & negation-of-stratum-0 rules
        non_clash = [r for r in rules if r[0][0] != "clash"]
        clash_rules = [r for r in rules if r[0][0] == "clash"]
        # Iteratively fire any rule whose pos are all in prog and neg are all not in finalized_neg
        # Simply track step t=0..7 explicitly (all neg in non-choice rules are stratum-0 or head(t-1)).
        # Stratum 0: rules with no neg and no head/state/sym, plus theta/omega/nomega.
        for h, pos, neg in non_clash:
            if h[0] in ("succ", "in_used", "lt_x", "theta"):
                if len(pos) == 0 and len(neg) == 0:
                    prog.add(h)
        # T = 0 symbols, head, state
        z_t = (0, 0, 0)
        for h, pos, neg in non_clash:
            if h[0] in ("sym", "head", "state") and h[1] == z_t:
                ok_p = all(pa in prog for pa in pos)
                ok_n = all(na not in prog for na in neg)
                if ok_p and ok_n:
                    prog.add(h)
        # T = 1..7
        for t_val in range(1, 8):
            t_vec = to_bits(t_val, 3)
            for h, pos, neg in non_clash:
                if h[0] in ("sym", "head", "state") and h[1] == t_vec:
                    ok_p = all(pa in prog for pa in pos)
                    ok_n = all(na not in prog for na in neg)
                    if ok_p and ok_n:
                        prog.add(h)
        # accept
        for h, pos, neg in non_clash:
            if h[0] == "accept":
                ok_p = all(pa in prog for pa in pos)
                ok_n = all(na not in prog for na in neg)
                if ok_p and ok_n:
                    prog.add(h)
        # Check clash rule directly and verify FULL Gelfond-Lifschitz fixpoint lfp(P^M) == M!
        lfp = run_reduct_lfp(prog)
        if lfp == prog:
            # Verify no clash rule prevents stability
            models.append((bits, prog))
        else:
            # Confirm clash rule is what broke it (accept not in prog)
            assert len(clash_rules) > 0 and ("accept",) not in prog
    return models


def run_tm_ref(trans, x_bits, w1_bits, w2_bits, steps):
    # Tape of length 8: [0..1]=x, [2..3]=w1, [4..5]=w2, [6..7]=blank (2)
    tape = [2] * 8
    for i in range(len(x_bits)):
        tape[i] = x_bits[i]
    tape[2] = w1_bits[0]
    tape[3] = w1_bits[1]
    tape[4] = w2_bits[0]
    tape[5] = w2_bits[1]
    st = "q0"
    hd = 0
    for _ in range(steps):
        ns, nb, mv = trans[(st, tape[hd])]
        tape[hd] = nb
        st = ns
        hd = hd + mv
        assert 0 <= hd < 8
    return st == "qacc"


def ground_plp_tm(trans, x_bits, w1_bits, add_clash):
    # p = 1, q = 3 (8 cells, 8 time steps 0..7)
    p = 1
    q = 3
    dom_p = all_tuples(p)
    dom_q = all_tuples(q)
    syms = (0, 1, 2)  # 0='0', 1='1', 2=blank
    states = sorted({s for s, _ in trans.keys()})
    rules = []
    atoms = set()

    def add_rule(h, pos, neg):
        atoms.add(h)
        for a in pos:
            atoms.add(a)
        for a in neg:
            atoms.add(a)
        rules.append((h, tuple(pos), tuple(neg)))

    # 1. succ facts
    succ_list = []
    for k in range(1, q + 1):
        for pref in all_tuples(k - 1):
            a = pref + (0,) + (1,) * (q - k)
            b = pref + (1,) + (0,) * (q - k)
            add_rule(("succ", a, b), [], [])
            succ_list.append((a, b))

    # 2. theta total choice
    for idx in range(len(dom_p)):
        u = dom_p[idx]
        if w1_bits[idx] == 1:
            add_rule(("theta", u), [], [])
        else:
            atoms.add(("theta", u))

    # 3. omega/nomega choice layer
    for u in dom_p:
        add_rule(("omega", u), [], [("nomega", u)])
        add_rule(("nomega", u), [], [("omega", u)])

    # 4. Initial tape at T = 000
    z_t = (0, 0, 0)
    nx = len(x_bits)
    for j in range(nx):
        add_rule(("sym", z_t, (0, 0) + to_bits(j, p), x_bits[j]), [], [])
    if nx == pow2(p):
        for u in dom_p:
            add_rule(("lt_x", u), [], [])
    else:
        bx = to_bits(nx, p)
        for k in range(p):
            if bx[k] == 1:
                for suff in all_tuples(p - k - 1):
                    add_rule(("lt_x", bx[:k] + (0,) + suff), [], [])
    for u in dom_p:
        add_rule(("sym", z_t, (0, 0) + u, 2), [], [("lt_x", u)])
        add_rule(("sym", z_t, (0, 1) + u, 1), [("theta", u)], [])
        add_rule(("sym", z_t, (0, 1) + u, 0), [], [("theta", u)])
        add_rule(("sym", z_t, (1, 0) + u, 1), [("omega", u)], [])
        add_rule(("sym", z_t, (1, 0) + u, 0), [], [("omega", u)])
        add_rule(("in_used", (0, 0) + u), [], [])
        add_rule(("in_used", (0, 1) + u), [], [])
        add_rule(("in_used", (1, 0) + u), [], [])
    for iv in dom_q:
        add_rule(("sym", z_t, iv, 2), [], [("in_used", iv)])
    add_rule(("head", z_t, z_t), [], [])
    add_rule(("state", z_t, "q0"), [], [])

    # 5. Transitions & frame rules
    for t_vec, t_nxt in succ_list:
        for iv in dom_q:
            for s in states:
                for a in syms:
                    ns, nb, mv = trans[(s, a)]
                    body = [("succ", t_vec, t_nxt), ("state", t_vec, s), ("head", t_vec, iv), ("sym", t_vec, iv, a)]
                    add_rule(("state", t_nxt, ns), body, [])
                    add_rule(("sym", t_nxt, iv, nb), body, [])
                    if mv == 0:
                        add_rule(("head", t_nxt, iv), body, [])
                    elif mv == 1:
                        iv_int = from_bits(iv)
                        if iv_int + 1 < 8:
                            inxt = to_bits(iv_int + 1, q)
                            add_rule(("head", t_nxt, inxt), body + [("succ", iv, inxt)], [])
                    else:
                        iv_int = from_bits(iv)
                        if iv_int > 0:
                            iprv = to_bits(iv_int - 1, q)
                            add_rule(("head", t_nxt, iprv), body + [("succ", iprv, iv)], [])
            for c in syms:
                add_rule(("sym", t_nxt, iv, c), [("succ", t_vec, t_nxt), ("sym", t_vec, iv, c)], [("head", t_vec, iv)])

    # 6. accept detector
    for t_vec in dom_q:
        add_rule(("accept",), [("state", t_vec, "qacc")], [])

    # 7. optional clash rule (Theorem 1 consistency)
    if add_clash:
        add_rule(("clash",), [], [("clash",), ("accept",)])

    return atoms, rules


def build_test_tm():
    # Reads x[0] at cell 0, moves right to cell 2 (w1[0]), cell 3 (w1[1]), cell 4 (w2[0]), cell 5 (w2[1]).
    # Accepts iff:
    #   - if x[0] == 1: (w1[0] == 1) OR (w2[0] == 1 and w2[1] == 1)   -> for ALL w1, EXISTS w2! (CONSISTENT!)
    #   - if x[0] == 0: (w1[0] == 1) AND (w2[0] == 1)                   -> for w1=(0,*), NO w2! (INCONSISTENT!)
    # Also compute exact P_hi(accept) and P_lo(accept) for x=(1,0):
    #   w1=(0,0): w2=(1,1) acc, others rej -> exists=1, forall=0
    #   w1=(0,1): w2=(1,1) acc, others rej -> exists=1, forall=0
    #   w1=(1,0): all w2 acc               -> exists=1, forall=1
    #   w1=(1,1): all w2 acc               -> exists=1, forall=1
    # So P_hi = 4/4, P_lo = 2/4!
    # Wait: test x=(0,0) too -> w1=(0,*): 0/4 acc; w1=(1,*): 2/4 acc -> exists=2/4, forall=0/4!
    tr = {}
    syms = (0, 1, 2)
    for a in syms:
        tr[("qacc", a)] = ("qacc", a, 0)
        tr[("qrej", a)] = ("qrej", a, 0)
    # q0 at cell 0: branch on x[0]
    tr[("q0", 1)] = ("q1_m1", 1, 1)
    tr[("q0", 0)] = ("q0_m1", 0, 1)
    tr[("q0", 2)] = ("qrej", 2, 0)
    # skip cell 1 -> cell 2
    for a in syms:
        tr[("q1_m1", a)] = ("q1_w10", a, 1)
        tr[("q0_m1", a)] = ("q0_w10", a, 1)
    # branch x[0]==1 at cell 2 (w1[0])
    tr[("q1_w10", 1)] = ("qacc", 1, 0)
    tr[("q1_w10", 0)] = ("q1_m3", 0, 1)
    tr[("q1_w10", 2)] = ("qrej", 2, 0)
    # skip cell 3 -> cell 4 (w2[0])
    for a in syms:
        tr[("q1_m3", a)] = ("q1_w20", a, 1)
    # check w2[0]==1 and w2[1]==1
    tr[("q1_w20", 1)] = ("q1_w21", 1, 1)
    tr[("q1_w20", 0)] = ("qrej", 0, 0)
    tr[("q1_w20", 2)] = ("qrej", 2, 0)
    tr[("q1_w21", 1)] = ("qacc", 1, 0)
    tr[("q1_w21", 0)] = ("qrej", 0, 0)
    tr[("q1_w21", 2)] = ("qrej", 2, 0)
    # branch x[0]==0 at cell 2 (w1[0])
    tr[("q0_w10", 1)] = ("q0_m3", 1, 1)
    tr[("q0_w10", 0)] = ("qrej", 0, 0)
    tr[("q0_w10", 2)] = ("qrej", 2, 0)
    for a in syms:
        tr[("q0_m3", a)] = ("q0_w20", a, 1)
    tr[("q0_w20", 1)] = ("qacc", 1, 0)
    tr[("q0_w20", 0)] = ("qrej", 0, 0)
    tr[("q0_w20", 2)] = ("qrej", 2, 0)
    return tr


def check_padding_inequalities():
    # Verify exact identities (1)-(4) and D_up / D_lo power-of-2 padding on non-dyadic alphas
    # Fact probabilities: 1/3, 2/5, 1/2 -> N = 3*5*2 = 30
    probs = [(1, 3), (2, 5), (1, 2)]
    big_n = 30
    # Enumerate all 30 mixed-radix indices r -> theta
    theta_counts = {}
    for r in range(big_n):
        cur = r
        digits = []
        for _, nu in probs:
            d = rem(cur, nu)
            digits.append(d)
            q_val = 0
            while q_val * nu < cur - d:
                q_val = q_val + 1
            assert q_val * nu == cur - d
            cur = q_val
        assert cur == 0
        th = tuple(1 if digits[i] < probs[i][0] else 0 for i in range(len(probs)))
        theta_counts[th] = theta_counts.get(th, 0) + 1
    assert sum(theta_counts.values()) == big_n
    for th in all_tuples(3):
        exp = 1
        for i in range(3):
            mu_i, nu_i = probs[i]
            exp = exp * (mu_i if th[i] == 1 else (nu_i - mu_i))
        assert theta_counts.get(th, 0) == exp

    # Test equations (1)-(4) & padding (incl. B1 M-scaled tie-breaker!) for arbitrary credal counts and gammas
    gammas = [(0, 1), (1, 3), (1, 2), (2, 3), (1, 1)]
    hb_size = 2
    two_hb = pow2(hb_size)
    big_m = big_n * two_hb + 1
    # Synthetic credal outcome counts summing <= N (incl. all P(E)=0 and B1 0/0 edge cases!)
    cases = [
        (0, 0, 0, 0, 0),
        (0, 1, 0, 0, 1),
        (0, 8, 0, 0, 8),
        (5, 10, 0, 0, 10),
        (0, 0, 7, 12, 0),
        (0, 8, 0, 10, 0),
        (5, 12, 8, 15, 0),
        (10, 10, 20, 20, 0),
    ]
    checked = 0
    for c_lo_q, c_hi_q, c_lo_nq, c_hi_nq, t_edge in cases:
        if c_hi_nq > 0 or c_hi_q == 0:
            assert t_edge == 0
        else:
            assert 1 <= t_edge <= big_m - 1
        for mu, nu in gammas:
            # Expected lower decision P_lo(Q|E) > mu/nu (JAIR 60 p. 237 Expr. (6) & p. 249!)
            if c_lo_q + c_hi_nq == 0:
                exp_lo = (c_hi_q > 0) and (mu < nu)
            elif c_lo_q > 0 and c_hi_nq == 0:
                exp_lo = (mu < nu)
            else:
                exp_lo = ((nu - mu) * c_lo_q > mu * c_hi_nq)
            s_lo = (nu - mu) * c_lo_q + mu * (big_n - c_hi_nq)
            lhs_lo = big_m * s_lo + (t_edge if mu < nu else 0)
            assert (lhs_lo > big_m * mu * big_n) == exp_lo

            # Expected upper decision P_hi(Q|E) > mu/nu (JAIR 60 p. 237 Expr. (7) & p. 251!)
            if c_hi_q + c_lo_nq == 0:
                exp_hi = False
            elif c_hi_q > 0 and c_lo_nq == 0:
                exp_hi = (mu < nu)
            else:
                exp_hi = ((nu - mu) * c_hi_q > mu * c_lo_nq)
            s_up = (nu - mu) * c_hi_q + mu * (big_n - c_lo_nq)
            assert (s_up > mu * big_n) == exp_hi

            # Check power-of-2 padding bounds for Theorem 2 (D_up) and Theorem 3 (M-scaled D_lo)
            big_l = 0
            while pow2(big_l) < 2 * nu * big_n:
                big_l = big_l + 1
            big_l = big_l + 1
            half_2l = pow2(big_l - 1)
            d_pad = half_2l - mu * big_n
            assert d_pad >= 1
            assert nu * big_n + d_pad < pow2(big_l)
            assert (s_up + d_pad > half_2l) == exp_hi

            big_l_lo = 0
            while pow2(big_l_lo) < 2 * big_m * (nu * big_n + 1):
                big_l_lo = big_l_lo + 1
            big_l_lo = big_l_lo + 1
            half_2l_lo = pow2(big_l_lo - 1)
            d_lo = half_2l_lo - big_m * mu * big_n
            assert d_lo >= 1
            assert big_m * nu * big_n + (big_m - 1) + d_lo < pow2(big_l_lo)
            assert (lhs_lo + d_lo > half_2l_lo) == exp_lo
            checked = checked + 1
    return checked


def check_b1_two_rule_counterexample():
    # End-to-end grounded GL test for P = {a :- not b., b :- not a.}, PF = empty (N=1), |HB|=2 (M=5).
    hb = ("a", "b")
    rules = [(("a",), (), (("b",),)), (("b",), (), (("a",),))]
    models = []
    for mask in range(4):
        bits = to_bits(mask, 2)
        interp = set()
        for i in range(2):
            if bits[i] == 1:
                interp.add((hb[i],))
        reduct = [(h, pos) for h, pos, neg in rules if all(na not in interp for na in neg)]
        cur = set()
        changed = True
        while changed:
            changed = False
            for h, pos in reduct:
                if h not in cur and all(pa in cur for pa in pos):
                    cur.add(h)
                    changed = True
        if cur == interp:
            models.append(frozenset(cur))
    assert models == [frozenset([("b",)]), frozenset([("a",)])]

    big_n = 1
    big_m = big_n * 4 + 1  # 5
    for q_set, e_set, mu, nu, exp_yes in [
        (frozenset([("a",)]), frozenset([("a",)]), 1, 2, True),   # true P_lo(Q|E)=1 > 1/2
        (frozenset([("a",)]), frozenset([("a",)]), 1, 1, False),  # true P_lo(Q|E)=1 not > 1
        (frozenset([("a",)]), frozenset([("a",), ("b",)]), 1, 2, False),  # P_hi(E)=0 -> NO
    ]:
        c_lo_q = 1 if all(q_set.union(e_set).issubset(m) for m in models) else 0
        c_hi_q = 1 if any(q_set.union(e_set).issubset(m) for m in models) else 0
        c_hi_nq = 1 if any(e_set.issubset(m) and (not q_set.issubset(m)) for m in models) else 0
        t_edge = 0
        for m in models:
            if q_set.union(e_set).issubset(m) and all((not e_set.issubset(mp)) or q_set.issubset(mp) for mp in models):
                t_edge = t_edge + 1
        s_lo = (nu - mu) * c_lo_q + mu * (big_n - c_hi_nq)
        lhs_lo = big_m * s_lo + (t_edge if mu < nu else 0)
        assert (lhs_lo > big_m * mu * big_n) == exp_yes
    return 3


def check_left_move_and_empty_input():
    # TM using a left move (d = -1): reads cell 0, moves right to cell 2 (w1[0]), left to 1, left to 0, accepts iff x[0] == w1[0] (or blank==2 on empty input n=0).
    tr = {}
    syms = (0, 1, 2)
    for a in syms:
        tr[("qacc", a)] = ("qacc", a, 0)
        tr[("qrej", a)] = ("qrej", a, 0)
    tr[("q0", 0)] = ("qs0", 0, 1)
    tr[("q0", 1)] = ("qs1", 1, 1)
    tr[("q0", 2)] = ("qs2", 2, 1)
    for a in syms:
        tr[("qs0", a)] = ("qw0", a, 1)
        tr[("qs1", a)] = ("qw1", a, 1)
        tr[("qs2", a)] = ("qw2", a, 1)
    for sym in (0, 1, 2):
        for a in syms:
            if a == sym:
                tr[("qw" + str(sym), a)] = ("qback" + str(sym), a, -1)
            else:
                tr[("qw" + str(sym), a)] = ("qrej", a, 0)
        for a in syms:
            tr[("qback" + str(sym), a)] = ("qchk" + str(sym), a, -1)
        for a in syms:
            tr[("qchk" + str(sym), a)] = ("qacc", a, 0) if a == sym else ("qrej", a, 0)
    cnt = 0
    for x_bits in [(), (0,), (1,), (0, 1)]:
        for w1 in all_tuples(2):
            atoms, rules = ground_plp_tm(tr, x_bits, w1, False)
            ms = gl_stable_models(atoms, rules)
            assert len(ms) == 4
            for w2_bits, m_set in ms:
                ref_acc = run_tm_ref(tr, x_bits, w1, w2_bits, 7)
                got_acc = (("accept",) in m_set)
                assert got_acc == ref_acc
                cnt = cnt + 1
    return cnt


def main():
    nodes = ast_self_audit()
    bv_checks = check_bitvec_predicates()
    trans = build_test_tm()

    # Verify both YES (1,0) and NO (0,0) instances end-to-end via exact GL stable models
    results = {}
    for x_bits in [(1, 0), (0, 0)]:
        exists_cnt = 0
        forall_cnt = 0
        consistent = True
        for w1 in all_tuples(2):
            # Consistent (no clash) program: exact bijection with w2 and exact accept match
            atoms, rules = ground_plp_tm(trans, x_bits, w1, False)
            ms = gl_stable_models(atoms, rules)
            assert len(ms) == 4
            got_w2 = set()
            acc_w2 = 0
            for w2_bits, m_set in ms:
                got_w2.add(w2_bits)
                ref_acc = run_tm_ref(trans, x_bits, w1, w2_bits, 7)
                got_acc = (("accept",) in m_set)
                assert got_acc == ref_acc
                if got_acc:
                    acc_w2 = acc_w2 + 1
            assert len(got_w2) == 4
            if acc_w2 > 0:
                exists_cnt = exists_cnt + 1
            if acc_w2 == 4:
                forall_cnt = forall_cnt + 1

            # Clash program (Theorem 1 consistency)
            atoms_c, rules_c = ground_plp_tm(trans, x_bits, w1, True)
            ms_c = gl_stable_models(atoms_c, rules_c)
            assert len(ms_c) == acc_w2
            if len(ms_c) == 0:
                consistent = False
        results[x_bits] = (consistent, exists_cnt, forall_cnt)

    # x=(1,0): consistent=True, P_hi=4/4, P_lo=2/4
    assert results[(1, 0)] == (True, 4, 2)
    # x=(0,0): consistent=False, P_hi=2/4, P_lo=0/4
    assert results[(0, 0)] == (False, 2, 0)

    pad_checks = check_padding_inequalities()
    b1_checks = check_b1_two_rule_counterexample()
    lm_checks = check_left_move_and_empty_input()
    print(
        "AST_SELF_AUDIT=PASS nodes=" + str(nodes)
        + " | BITVEC_CHECKS=" + str(bv_checks)
        + " | GL_TM_PAIRS=32"
        + " | THM1_YES_NO=(True,False)"
        + " | PROBS_10=(hi:4/4,lo:2/4) PROBS_00=(hi:2/4,lo:0/4)"
        + " | PAD_CHECKS=" + str(pad_checks)
        + " | B1_2RULE=" + str(b1_checks)
        + " | LEFT_MOVE_EMPTY=" + str(lm_checks)
        + " | ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
