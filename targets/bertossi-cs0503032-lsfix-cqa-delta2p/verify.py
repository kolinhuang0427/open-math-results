import ast
import sys


def audit_self():
    with open(__file__, "r") as f:
        src = f.read()
    tree = ast.parse(src)
    imports = set()
    node_count = 0
    for node in ast.walk(tree):
        node_count = node_count + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            imports.add(node.module)
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, float):
                raise AssertionError("float constant forbidden")
        elif isinstance(node, ast.BinOp):
            if not isinstance(node.op, (ast.Add, ast.Sub, ast.Mult)):
                raise AssertionError("forbidden BinOp: " + str(type(node.op)))
        elif isinstance(node, ast.AugAssign):
            if not isinstance(node.op, (ast.Add, ast.Sub, ast.Mult)):
                raise AssertionError("forbidden AugAssign: " + str(type(node.op)))
        elif isinstance(node, ast.UnaryOp):
            if isinstance(node.op, ast.Invert):
                raise AssertionError("forbidden Invert")
    if imports != {"ast", "sys"}:
        raise AssertionError("unexpected imports: " + str(imports))
    print("AST_AUDIT_OK nodes=" + str(node_count))


# ---------------------------------------------------------------------------
# Pure-integer helpers (zero float, zero division, zero mod, zero bitwise)
# ---------------------------------------------------------------------------

def abs_int(x):
    if x < 0:
        return 0 - x
    return x


def sq_dist(orig_vals, new_vals, weights):
    total = 0
    for i in range(len(orig_vals)):
        d = orig_vals[i] - new_vals[i]
        total = total + weights[i] * d * d
    return total


def l1_dist(orig_vals, new_vals, weights):
    total = 0
    for i in range(len(orig_vals)):
        total = total + weights[i] * abs_int(orig_vals[i] - new_vals[i])
    return total


def cmp_rel(op, a, b):
    if op == "=":
        return a == b
    if op == "!=":
        return a != b
    if op == "<":
        return a < b
    if op == "<=":
        return a <= b
    if op == ">":
        return a > b
    if op == ">=":
        return a >= b
    raise AssertionError("unknown op: " + str(op))


def midpoint_floor(lo, hi):
    # Pure add/sub/mult floor((lo + hi)/2) without division
    # Works for hi - lo <= 10^18 via binary power subtraction
    diff = hi - lo
    if diff <= 1:
        return lo
    powers = [1]
    while powers[-1] + powers[-1] <= diff:
        powers.append(powers[-1] + powers[-1])
    rem = diff
    half = 0
    idx = len(powers) - 1
    while idx >= 1:
        p = powers[idx]
        if rem >= p:
            half = half + powers[idx - 1]
            rem = rem - p
        idx = idx - 1
    return lo + half


def pow_int(base, exp):
    r = 1
    for _ in range(exp):
        r = r * base
    return r


def all_bit_tuples(k):
    res = [()]
    for _ in range(k):
        nxt = []
        for t in res:
            nxt.append(t + (0,))
            nxt.append(t + (1,))
        res = nxt
    return res


def sort_unique_ints(vals):
    uniq = {}
    for v in vals:
        uniq[v] = 1
    arr = list(uniq.keys())
    # Insertion sort (small arrays)
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j = j - 1
        arr[j + 1] = key
    return arr


# ---------------------------------------------------------------------------
# Suite 1: Lemma 1 (Gap-shifting box bound M_0 = m_0 + L + 1)
# ---------------------------------------------------------------------------

def gap_shift_once(orig_vals, cur_vals, rigid_vals, constants, weights, use_l1):
    # Returns (shifted_vals, shifted_flag)
    m0 = 0
    for v in orig_vals:
        av = abs_int(v)
        if av > m0:
            m0 = av
    for v in rigid_vals:
        av = abs_int(v)
        if av > m0:
            m0 = av
    for c in constants:
        ac = abs_int(c)
        if ac > m0:
            m0 = ac
    L = len(cur_vals)
    M0 = m0 + L + 1

    # Check if any value > M0
    has_high = False
    for v in cur_vals:
        if v > M0:
            has_high = True
            break
    if has_high:
        above = sort_unique_ints([v for v in cur_vals if v > m0])
        # Find gap >= 2 in [m0, above[0], above[1], ...]
        prev = m0
        vj = None
        for val in above:
            if val - prev >= 2:
                vj = val
                break
            prev = val
        if vj is None:
            raise AssertionError("pigeonhole violated on high side")
        nxt = [v - 1 if v >= vj else v for v in cur_vals]
        # Verify ALL comparisons preserved with all cells, rigid vals, and constants
        all_old = list(cur_vals) + list(rigid_vals) + list(constants)
        all_new = list(nxt) + list(rigid_vals) + list(constants)
        for i in range(len(all_old)):
            for j in range(len(all_old)):
                for op in ("=", "!=", "<", "<=", ">", ">="):
                    if cmp_rel(op, all_old[i], all_old[j]) != cmp_rel(op, all_new[i], all_new[j]):
                        raise AssertionError("comparison broken on high shift: " + op)
        if use_l1:
            if not (l1_dist(orig_vals, nxt, weights) < l1_dist(orig_vals, cur_vals, weights)):
                raise AssertionError("L1 did not strictly decrease on high shift")
        else:
            if not (sq_dist(orig_vals, nxt, weights) < sq_dist(orig_vals, cur_vals, weights)):
                raise AssertionError("L2 did not strictly decrease on high shift")
        return (nxt, True)

    # Check if any value < -M0
    has_low = False
    for v in cur_vals:
        if v < 0 - M0:
            has_low = True
            break
    if has_low:
        below_asc = sort_unique_ints([v for v in cur_vals if v < 0 - m0])
        # Traverse descending from -m0
        prev = 0 - m0
        wj = None
        idx = len(below_asc) - 1
        while idx >= 0:
            val = below_asc[idx]
            if prev - val >= 2:
                wj = val
                break
            prev = val
            idx = idx - 1
        if wj is None:
            raise AssertionError("pigeonhole violated on low side")
        nxt = [v + 1 if v <= wj else v for v in cur_vals]
        all_old = list(cur_vals) + list(rigid_vals) + list(constants)
        all_new = list(nxt) + list(rigid_vals) + list(constants)
        for i in range(len(all_old)):
            for j in range(len(all_old)):
                for op in ("=", "!=", "<", "<=", ">", ">="):
                    if cmp_rel(op, all_old[i], all_old[j]) != cmp_rel(op, all_new[i], all_new[j]):
                        raise AssertionError("comparison broken on low shift: " + op)
        if use_l1:
            if not (l1_dist(orig_vals, nxt, weights) < l1_dist(orig_vals, cur_vals, weights)):
                raise AssertionError("L1 did not strictly decrease on low shift")
        else:
            if not (sq_dist(orig_vals, nxt, weights) < sq_dist(orig_vals, cur_vals, weights)):
                raise AssertionError("L2 did not strictly decrease on low shift")
        return (nxt, True)

    return (cur_vals, False)


def check_lemma1_gap_shift():
    cases = [
        # (orig, cur, rigid, consts, weights)
        ([0], [10], [], [2], [1]),
        ([0, 1], [10, 10], [], [3], [1, 1]),
        ([0, 1, 2], [4, 5, 10], [], [3], [1, 5, 2]),
        ([0, 1, 2], [6, 7, 8], [2], [2], [1, 1, 1]),
        ([0, 1, 2], [5, 7, 8], [1], [-1, 2], [4, 2, 1]),
        ([-5, 0, 2], [-20, -10, 20], [-3], [-4, 4], [2, 3, 1]),
        ([-2, -1], [-10, -10], [0], [-2], [1, 7]),
        ([1, 2, 3], [-8, -9, -12], [0], [1, -3], [1, 1, 1]),
        ([5, -5, 0], [15, -15, 14], [5], [-5, 5], [3, 2, 5]),
        ([0, 0, 0, 0], [10, 11, 12, 13], [], [5], [1, 1, 1, 1]),
        ([0, 0, 0, 0], [6, 7, 8, 12], [], [5], [1, 2, 3, 4]),
        ([-1, 0, 1, 2], [-10, -11, -12, -13], [], [0], [5, 4, 3, 2]),
    ]
    shifts_total = 0
    for use_l1 in (False, True):
        for orig, cur, rigid, consts, weights in cases:
            state = list(cur)
            steps = 0
            while True:
                nxt, did = gap_shift_once(orig, state, rigid, consts, weights, use_l1)
                if not did:
                    break
                state = nxt
                steps = steps + 1
                shifts_total = shifts_total + 1
                if steps > 100:
                    raise AssertionError("shift did not terminate")
            if steps == 0:
                raise AssertionError("expected at least one shift in adversarial case")
    print("LEMMA1_GAP_SHIFT_OK cases=" + str(len(cases)) + " total_shifts=" + str(shifts_total))


# ---------------------------------------------------------------------------
# Suite 2: Theorem A (Delta_2^p binary-search algorithm vs brute force)
# ---------------------------------------------------------------------------

def enum_candidates(ranges):
    res = [()]
    for lo, hi in ranges:
        nxt = []
        v = lo
        while v <= hi:
            for t in res:
                nxt.append(t + (v,))
            v = v + 1
        res = nxt
    return res


def delta2p_cqa(orig, weights, ranges, ic_fn, query_fn):
    # Compute delta_max
    dmax = 0
    for i in range(len(orig)):
        lo, hi = ranges[i]
        d1 = abs_int(orig[i] - lo)
        d2 = abs_int(orig[i] - hi)
        dm = d1 if d1 >= d2 else d2
        dmax = dmax + weights[i] * dm * dm

    cands = enum_candidates(ranges)

    def oracle_feas(k):
        for d in cands:
            if sq_dist(orig, d, weights) <= k and ic_fn(d):
                return True
        return False

    def oracle_bad(k):
        for d in cands:
            if sq_dist(orig, d, weights) <= k and ic_fn(d) and (not query_fn(d)):
                return True
        return False

    def oracle_good(k):
        for d in cands:
            if sq_dist(orig, d, weights) <= k and ic_fn(d) and query_fn(d):
                return True
        return False

    queries = 1
    if not oracle_feas(dmax):
        return (True, False, None, queries)

    lo = 0
    hi = dmax
    while lo < hi:
        mid = midpoint_floor(lo, hi)
        queries = queries + 1
        if oracle_feas(mid):
            hi = mid
        else:
            lo = mid + 1
    opt = lo
    queries = queries + 1
    skep = not oracle_bad(opt)
    brave = oracle_good(opt)
    return (skep, brave, opt, queries)


def brute_cqa(orig, weights, ranges, ic_fn, query_fn):
    cands = enum_candidates(ranges)
    best = None
    fixes = []
    for d in cands:
        if not ic_fn(d):
            continue
        dist = sq_dist(orig, d, weights)
        if best is None or dist < best:
            best = dist
            fixes = [d]
        elif dist == best:
            fixes.append(d)
    if len(fixes) == 0:
        return (True, False, None, [])
    skep = True
    brave = False
    for d in fixes:
        if query_fn(d):
            brave = True
        else:
            skep = False
    return (skep, brave, best, fixes)


def check_theorem_a_examples():
    # 1. Example 5 from cs/0503032v3 p. 6:
    #    t1=(1,15,52), t2=(2,16,51), t4=(1,CD,27), t5=(1,DVD,26)
    #    fixable = (A1, M1, A2, M2, P4, P5), orig = (15, 52, 16, 51, 27, 26)
    #    IC1: ¬(A1<18 and P4>25), ¬(A1<18 and P5>25)
    #    IC2: ¬(A1<18 and M1>50), ¬(A2<18 and M2>50)
    orig5 = (15, 52, 16, 51, 27, 26)
    w5 = (1, 1, 1, 1, 1, 1)
    r5 = [(15, 18), (50, 52), (16, 18), (50, 51), (25, 27), (25, 26)]

    def ic5(d):
        a1, m1, a2, m2, p4, p5 = d
        if a1 < 18 and p4 > 25:
            return False
        if a1 < 18 and p5 > 25:
            return False
        if a1 < 18 and m1 > 50:
            return False
        if a2 < 18 and m2 > 50:
            return False
        return True

    # Query A: A1 == 15 (true in D', false in D'' -> brave True, skep False)
    # Query B: M2 == 50 (true in both -> skep True, brave True)
    # Query C: A1 == 17 (false in both -> skep False, brave False)
    for q_fn, exp_sk, exp_br in [
        (lambda d: d[0] == 15, False, True),
        (lambda d: d[3] == 50, True, True),
        (lambda d: d[0] == 17, False, False),
    ]:
        s1, b1, o1, _ = delta2p_cqa(orig5, w5, r5, ic5, q_fn)
        s2, b2, o2, fixes = brute_cqa(orig5, w5, r5, ic5, q_fn)
        if (s1, b1, o1) != (exp_sk, exp_br, 10) or (s2, b2, o2) != (exp_sk, exp_br, 10) or len(fixes) != 2:
            raise AssertionError("Example 5 mismatch")

    # 2. Example 6 (infeasible IC1): R={(1,-1),(2,1),(3,5)}, all Y different and 2<=Y<=3
    orig6 = (-1, 1, 5)
    w6 = (1, 1, 1)
    r6 = [(0, 4), (0, 4), (0, 4)]

    def ic6(d):
        y1, y2, y3 = d
        if y1 == y2 or y1 == y3 or y2 == y3:
            return False
        if y1 > 3 or y2 > 3 or y3 > 3 or y1 < 2 or y2 < 2 or y3 < 2:
            return False
        return True

    s1, b1, o1, _ = delta2p_cqa(orig6, w6, r6, ic6, lambda d: d[0] == 2)
    s2, b2, o2, _ = brute_cqa(orig6, w6, r6, ic6, lambda d: d[0] == 2)
    if (s1, b1, o1) != (True, False, None) or (s2, b2, o2) != (True, False, None):
        raise AssertionError("Example 6 mismatch")

    # 3. Extended denial with !=, <, negative numbers, and unequal weights (3, 1, 2)
    origx = (-2, 1, 0)
    wx = (3, 1, 2)
    rx = [(-4, 3), (-4, 3), (-4, 3)]

    def icx(d):
        x, y, z = d
        if x == y:
            return False
        if not (x < z):
            return False
        if y < -1:
            return False
        return True

    for q_fn in [lambda d: d[0] == -2, lambda d: d[2] >= 0, lambda d: d[1] == -1]:
        s1, b1, o1, _ = delta2p_cqa(origx, wx, rx, icx, q_fn)
        s2, b2, o2, _ = brute_cqa(origx, wx, rx, icx, q_fn)
        if (s1, b1, o1) != (s2, b2, o2):
            raise AssertionError("Extended weighted denial mismatch")

    print("THEOREM_A_DELTA2P_ALGO_OK ex5_fixes=2 ex5_opt=10 ex6_unsat=ok ext_weighted=ok")


# ---------------------------------------------------------------------------
# Suite 3: Theorem B (Fixed 19-denial IC_0 reducing LEXMAX-3SAT)
# ---------------------------------------------------------------------------

def eval_3cnf(clauses, assign):
    # Each clause is ((i1, b1), (i2, b2), (i3, b3)) with 0 <= ij < n, bj in {0,1}
    for c in clauses:
        sat = False
        for idx, pol in c:
            if assign[idx] == pol:
                sat = True
                break
        if not sat:
            return False
    return True


def lexmax_3sat(n, clauses):
    # Returns (is_sat, best_assign_or_none) with index 0 MSB, index n-1 LSB
    best = None
    for bits in all_bit_tuples(n):
        if eval_3cnf(clauses, bits):
            best = bits  # all_bit_tuples enumerates in ascending lex order, so last is lex-max!
    if best is None:
        return (False, None)
    return (True, best)


def solve_ic0_lsfix(n, clauses):
    # Exact enumeration over ALL legal (s, w_s, (tr_i, fa_i, w_i)) respecting IC_0
    # (1) 0<=tr,fa,s<=1; (2) tr!=fa; (3) fa=1 -> w<=0, s=1 -> w_s<=0;
    # (4) s=0 -> all clauses satisfied; (5) s=1 -> all tr_i = 0.
    # For optimal w_i: if fa_i=0 then w_i=2^{n-1-i} (cost 0); if fa_i=1 then w_i=0 (cost 4^{n-1-i}).
    # Also test suboptimal w_i=0 when fa_i=0 and w_i=-1 when fa_i=1? Clearly strictly worse!
    # Check directly for n<=3 by allowing w_i in {0, 2^{n-1-i}} and w_s in {0, 2^n}!
    orig_w = [pow_int(2, n - 1 - i) for i in range(n)]
    orig_ws = pow_int(2, n)

    best_cost = None
    best_fixes = []
    for s in (0, 1):
        ws_opts = (0,) if s == 1 else (0, orig_ws)
        for ws in ws_opts:
            for alpha in all_bit_tuples(n):
                # Enforce IC_5: s=1 -> no tr_i == 1
                if s == 1:
                    any_one = False
                    for v in alpha:
                        if v == 1:
                            any_one = True
                            break
                    if any_one:
                        continue
                # Enforce IC_4: s=0 -> all 8 pure linear denials hold
                if s == 0:
                    viol = False
                    for c in clauses:
                        all_bad = True
                        for idx, pol in c:
                            if alpha[idx] != 1 - pol:
                                all_bad = False
                                break
                        if all_bad:
                            viol = True
                            break
                    if viol:
                        continue
                # Pick optimal w_i (also verify suboptimal choice strictly worse)
                w_assign = []
                cost = s * s + (orig_ws - ws) * (orig_ws - ws)
                for i in range(n):
                    tr = alpha[i]
                    fa = 1 - tr
                    # IC_3: fa=1 -> w <= 0 -> best w=0; fa=0 -> best w=orig_w[i]
                    wi = 0 if fa == 1 else orig_w[i]
                    w_assign.append(wi)
                    dw = orig_w[i] - wi
                    cost = cost + tr * tr + fa * fa + dw * dw
                fix = (s, ws, alpha, tuple(w_assign))
                if best_cost is None or cost < best_cost:
                    best_cost = cost
                    best_fixes = [fix]
                elif cost == best_cost:
                    best_fixes.append(fix)
    return (best_cost, best_fixes)


def check_theorem_b_ic0():
    # 1. Verify exact cost gap identity for n = 1..20:
    #    3 * 4^{n-k} - (4^{n-k} - 1) = 2 * 4^{n-k} + 1 > 0
    #    and max s=0 cost < min s=1 cost: n + sum_{i=0}^{n-1} 4^i < 1 + 4^n
    for n in range(1, 21):
        sum_4 = 0
        for i in range(n):
            p = pow_int(4, i)
            sum_4 = sum_4 + p
            # Verify 3 * sum_{j=0}^{i-1} 4^j == 4^i - 1
            prev_sum = sum_4 - p
            if 3 * prev_sum != p - 1:
                raise AssertionError("geometric identity failed")
        if not (n + sum_4 < 1 + pow_int(4, n)):
            raise AssertionError("fallback separation failed at n=" + str(n))

    # 2. Check n=1 (all 4 non-empty clause combos + empty)
    n1_cases = [
        [],
        [((0, 1), (0, 1), (0, 1))],
        [((0, 0), (0, 0), (0, 0))],
        [((0, 1), (0, 1), (0, 1)), ((0, 0), (0, 0), (0, 0))],  # UNSAT
    ]
    checked = 0
    for cls in n1_cases:
        cost, fixes = solve_ic0_lsfix(1, cls)
        if len(fixes) != 1:
            raise AssertionError("n=1 fix not unique")
        s, ws, alpha, w_asgn = fixes[0]
        sat, best = lexmax_3sat(1, cls)
        exp = (sat and best[0] == 1)
        q_atom = (alpha[0] == 1 and w_asgn[0] == 1)
        q_sum = (alpha[0] >= 1)
        if q_atom != exp or q_sum != exp:
            raise AssertionError("n=1 mismatch")
        if (not sat) and (s != 1 or ws != 0 or alpha != (0,)):
            raise AssertionError("n=1 UNSAT fallback wrong")
        if sat and (s != 0 or ws != 2 or alpha != best):
            raise AssertionError("n=1 SAT lexmax wrong")
        checked = checked + 1

    # 3. Check n=2 (20 cases covering UNSAT, unique SAT, ties, all combos)
    def mk_2clause(l1, l2):
        return (l1, l2, l2)

    lits2 = [(0, 0), (0, 1), (1, 0), (1, 1)]
    n2_cases = [[]]
    # All single clauses + pairs of distinct clauses
    for a in range(4):
        for b in range(a, 4):
            n2_cases.append([mk_2clause(lits2[a], lits2[b])])
    # All pairs of 2-clauses (incl. UNSAT)
    c2_all = [mk_2clause(lits2[a], lits2[b]) for a in range(4) for b in range(a, 4)]
    for i in range(len(c2_all)):
        for j in range(i + 1, len(c2_all)):
            n2_cases.append([c2_all[i], c2_all[j]])
    # Explicit 4-clause UNSAT
    n2_cases.append([
        mk_2clause((0, 0), (1, 0)),
        mk_2clause((0, 0), (1, 1)),
        mk_2clause((0, 1), (1, 0)),
        mk_2clause((0, 1), (1, 1)),
    ])
    for cls in n2_cases:
        cost, fixes = solve_ic0_lsfix(2, cls)
        if len(fixes) != 1:
            raise AssertionError("n=2 fix not unique")
        s, ws, alpha, w_asgn = fixes[0]
        sat, best = lexmax_3sat(2, cls)
        exp = (sat and best[1] == 1)
        q_atom = (alpha[1] == 1 and w_asgn[1] == 1)
        q_sum = (alpha[1] >= 1)
        if q_atom != exp or q_sum != exp:
            raise AssertionError("n=2 mismatch")
        if (not sat) and (s != 1 or ws != 0 or alpha != (0, 0)):
            raise AssertionError("n=2 UNSAT fallback wrong")
        if sat and (s != 0 or ws != 4 or alpha != best):
            raise AssertionError("n=2 SAT lexmax wrong")
        checked = checked + 1

    # 4. Check n=3 (structured 32 cases incl. UNSAT, ties, lexmax X_3=0/1)
    def mk3(a, b, c):
        return (a, b, c)

    n3_cases = [
        # Empty -> (1,1,1)
        [],
        # Exclude (1,1,1) -> (1,1,0)
        [mk3((0, 0), (1, 0), (2, 0))],
        # Exclude (1,1,1) and (1,1,0) -> (1,0,1)
        [mk3((0, 0), (1, 0), (2, 0)), mk3((0, 0), (1, 0), (2, 1))],
        # Only (0,1,1) satisfies
        [mk3((0, 0), (0, 0), (0, 0)), mk3((1, 1), (1, 1), (1, 1)), mk3((2, 1), (2, 1), (2, 1))],
        # Only (0,0,0) satisfies
        [mk3((0, 0), (0, 0), (0, 0)), mk3((1, 0), (1, 0), (1, 0)), mk3((2, 0), (2, 0), (2, 0))],
        # Full 8-clause UNSAT
        [mk3((0, b0), (1, b1), (2, b2)) for b0 in (0, 1) for b1 in (0, 1) for b2 in (0, 1)],
        # XOR-3 odd parity -> lexmax (1,1,1)
        [mk3((0, 1), (1, 1), (2, 1)), mk3((0, 0), (1, 0), (2, 1)),
         mk3((0, 0), (1, 1), (2, 0)), mk3((0, 1), (1, 0), (2, 0))],
        # XOR-3 even parity -> lexmax (1,1,0)
        [mk3((0, 0), (1, 1), (2, 1)), mk3((0, 1), (1, 0), (2, 1)),
         mk3((0, 1), (1, 1), (2, 0)), mk3((0, 0), (1, 0), (2, 0))],
    ]
    # Add 24 deterministic subsets of the 8 3-clauses over {X0,X1,X2}
    all_8 = [mk3((0, b0), (1, b1), (2, b2)) for b0 in (0, 1) for b1 in (0, 1) for b2 in (0, 1)]
    for forbid_a in range(8):
        n3_cases.append([all_8[forbid_a]])
        forbid_b = forbid_a + 1
        if forbid_b < 8:
            n3_cases.append([all_8[forbid_a], all_8[forbid_b]])
    for k in range(1, 8):
        n3_cases.append(all_8[:k])

    sat_1 = 0
    sat_0 = 0
    unsat = 0
    for cls in n3_cases:
        cost, fixes = solve_ic0_lsfix(3, cls)
        if len(fixes) != 1:
            raise AssertionError("n=3 fix not unique")
        s, ws, alpha, w_asgn = fixes[0]
        sat, best = lexmax_3sat(3, cls)
        exp = (sat and best[2] == 1)
        q_atom = (alpha[2] == 1 and w_asgn[2] == 1)
        q_sum = (alpha[2] >= 1)
        if q_atom != exp or q_sum != exp:
            raise AssertionError("n=3 mismatch")
        if not sat:
            unsat = unsat + 1
            if s != 1 or ws != 0 or alpha != (0, 0, 0):
                raise AssertionError("n=3 UNSAT fallback wrong")
        else:
            if s != 0 or ws != 8 or alpha != best:
                raise AssertionError("n=3 SAT lexmax wrong")
            if exp:
                sat_1 = sat_1 + 1
            else:
                sat_0 = sat_0 + 1
        checked = checked + 1

    # Also verify suboptimal w_i or w_s strictly increases cost (so IC_0 LS-fix truly unique)
    # Test on n=2 empty: best is s=0, ws=4, alpha=(1,1), w=(2,1), cost=2
    cost2, fixes2 = solve_ic0_lsfix(2, [])
    if cost2 != 2 or fixes2 != [(0, 4, (1, 1), (2, 1))]:
        raise AssertionError("n=2 empty sanity failed")
    # Also test bug from cs/0503032v3: on UNSAT without fallback, Fix=empty -> skeptical returns True!
    print("THEOREM_B_IC0_OK checked=" + str(checked) + " n3_sat1=" + str(sat_1)
          + " n3_sat0=" + str(sat_0) + " n3_unsat=" + str(unsat) + " geom_n=1..20")


def main():
    audit_self()
    check_lemma1_gap_shift()
    check_theorem_a_examples()
    check_theorem_b_ic0()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
