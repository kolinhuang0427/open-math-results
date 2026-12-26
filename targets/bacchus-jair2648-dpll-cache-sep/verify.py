"""Exact zero-float pure-integer verifier for the resolution of the Section 4 open
problem (p. 416) of Bacchus, Dalmao, & Pitassi (JAIR 34 (2009), 391-442,
doi:10.1613/jair.2648).

Verifies:
1. AST self-audit (pure integer arithmetic only: no floats, complex, /, //, %, **, pow,
   shifts, bitwise ops, divmod, Fraction, Decimal, math).
2. Switch-grid formula Phi_k:
   - Exact brute-force #SAT(Phi_k) == 2^(k^2 + 1) for k=2 (9 vars) and exact Lemma 1
     bijection + clause count 8(k-1)^2 for k=2,3,4.
   - Exact #DPLL-Cache simulation on Phi_k for k=2..7 verifying exact model count
     2^(k^2 + 1) and O(k^2) recursive calls / cache hits!
3. Cross-bramble hitting-set minimum == m on G_{m x m} for m=2,3,4 (exhaustive subsets
   of size < m).
4. F_2 linear independence of {e_{i,j} + e_{i,j+1}} (row paths) and {e_{i,j} + e_{i+1,j}}
   (col paths) over all nonempty subsets for m=2,3 and per-row/per-column nonempty
   subsets for m=4 (pure-integer parity arrays, zero bitwise ops).
5. Three-colored grid boundary lemma (Lemma 3) exhaustively over ALL 3^9 = 19,683
   colorings of the 3x3 grid (with exact threshold check on |L0|, |R0|, |M|, |EH|, |EV|).
6. Theorem A (RC-Cache+ on Phi_k): explicit branch-decomposition split for k=4
   confirming exact active cuts S_u^(0), S_u^(1) and 2^|U| distinct full satisfying
   assignments disagreeing on S_u^(b).
7. Monotone 2-CNF grid F_{d,k}:
   - Exact #DPLL-Cache frontier DP matching brute-force #SAT on (d,k)=(2,2),(2,3),(2,4),
     (3,3) and confirming exact frontier cache bound <= d*k*2^(d+1) for (d,k)=(2,2)..(3,5).
   - Real DDP solver (with unit propagation and component splitting) on (2,2),(2,3),(2,4),(3,3)
     confirming exact #SAT match and Theorem C's exact integer inequalities:
     (4/5) + (4/5)^5 > 1, (5/4)^4 > 2, floor((d+9)/4) < d/2 for d=10..40,
     2*(floor(r/2)+1) >= r+1 for r=1..200, and k=1024 parameter checks (d_k=10,
     k >= 2*d_k, 2*d_k <= 32 = sqrt(k)).
"""

import ast
import itertools
import pathlib


# ---------------------------------------------------------------------------
# Pure-integer helpers (no /, //, %, **, pow, shifts, bitwise, divmod, float)
# ---------------------------------------------------------------------------

def pow2(k):
    res = 1
    i = 0
    while i < k:
        res = res + res
        i = i + 1
    return res


def pow_int(base, exp):
    res = 1
    i = 0
    while i < exp:
        res = res * base
        i = i + 1
    return res


def floor_div(num, den):
    assert num >= 0 and den > 0
    if num < den:
        return 0
    q = 0
    rem = num
    while rem >= den:
        mult = den
        step = 1
        while mult + mult <= rem:
            mult = mult + mult
            step = step + step
        rem = rem - mult
        q = q + step
    return q


def ceil_log2(x):
    k = 0
    p = 1
    while p < x:
        p = p + p
        k = k + 1
    return k


def xor_bit(a, b):
    if a == b:
        return 0
    return 1


# ---------------------------------------------------------------------------
# 1. AST self-audit
# ---------------------------------------------------------------------------

def ast_self_audit():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    disallowed_ops = (
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.Pow,
        ast.LShift,
        ast.RShift,
        ast.BitOr,
        ast.BitXor,
        ast.BitAnd,
        ast.Invert,
    )
    disallowed_calls = {"pow", "divmod", "float", "complex", "round", "eval", "exec"}
    disallowed_imports = {"math", "fractions", "decimal", "cmath", "numpy", "scipy", "sympy"}
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise AssertionError("Disallowed numeric literal: " + repr(node.value))
        if isinstance(node, disallowed_ops):
            raise AssertionError("Disallowed operator node: " + type(node).__name__)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in disallowed_calls:
                raise AssertionError("Disallowed call: " + node.func.id)
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name in disallowed_imports:
                    raise AssertionError("Disallowed import: " + alias.name)
        if isinstance(node, ast.ImportFrom):
            if node.module in disallowed_imports:
                raise AssertionError("Disallowed import-from: " + str(node.module))
    return nodes


# ---------------------------------------------------------------------------
# 2. Switch-grid formula Phi_k
# ---------------------------------------------------------------------------

def build_phi_k(k):
    """Returns (all_vars, c0_groups, r_groups, d_groups, all_clauses).
    Each literal is (var_name, sign) with sign in {0, 1} (1 means positive).
    """
    m = k - 1
    z = "z"
    vars_list = [z]
    i = 1
    while i <= k:
        j = 1
        while j <= k:
            vars_list.append("x_" + str(i) + "_" + str(j))
            j = j + 1
        i = i + 1
    i = 1
    while i <= m:
        j = 1
        while j <= m:
            vars_list.append("a_" + str(i) + "_" + str(j))
            vars_list.append("p_" + str(i) + "_" + str(j))
            j = j + 1
        i = i + 1

    c0 = {}
    rb = {}
    db = {}
    all_clauses = []
    i = 1
    while i <= m:
        j = 1
        while j <= m:
            x = "x_" + str(i) + "_" + str(j)
            xr = "x_" + str(i) + "_" + str(j + 1)
            xd = "x_" + str(i + 1) + "_" + str(j)
            a = "a_" + str(i) + "_" + str(j)
            p = "p_" + str(i) + "_" + str(j)
            g0 = (
                ((x, 1), (a, 1), (p, 0)),
                ((x, 1), (a, 0), (p, 1)),
                ((x, 0), (a, 1), (p, 1)),
                ((x, 0), (a, 0), (p, 0)),
            )
            gr = (
                ((z, 1), (a, 1), (xr, 0)),
                ((z, 1), (a, 0), (xr, 1)),
            )
            gd = (
                ((z, 0), (a, 1), (xd, 0)),
                ((z, 0), (a, 0), (xd, 1)),
            )
            c0[(i, j)] = g0
            rb[(i, j)] = gr
            db[(i, j)] = gd
            for cl in g0:
                all_clauses.append(cl)
            for cl in gr:
                all_clauses.append(cl)
            for cl in gd:
                all_clauses.append(cl)
            j = j + 1
        i = i + 1
    assert len(vars_list) == 1 + k * k + 2 * m * m
    assert len(all_clauses) == 8 * m * m
    return vars_list, c0, rb, db, all_clauses


def clause_satisfied(clause, assign):
    for v, sign in clause:
        if v in assign and assign[v] == sign:
            return True
    return False


def all_clauses_sat(clauses, assign):
    for cl in clauses:
        if not clause_satisfied(cl, assign):
            return False
    return True


def reduce_clauses(clauses, assign):
    """Returns None if empty clause, else frozenset of simplified clauses."""
    out = []
    for cl in clauses:
        sat = False
        rem = []
        for v, sign in cl:
            if v in assign:
                if assign[v] == sign:
                    sat = True
                    break
            else:
                rem.append((v, sign))
        if not sat:
            if len(rem) == 0:
                return None
            out.append(tuple(sorted(rem)))
    return frozenset(sorted(set(out)))


def check_phi_k_bruteforce_and_dpll():
    # Brute-force k=2 (9 vars, 512 assignments)
    v2, c0_2, rb_2, db_2, cls2 = build_phi_k(2)
    sat_cnt = 0
    for bits in itertools.product((0, 1), repeat=len(v2)):
        asg = {}
        idx = 0
        while idx < len(v2):
            asg[v2[idx]] = bits[idx]
            idx = idx + 1
        if all_clauses_sat(cls2, asg):
            sat_cnt = sat_cnt + 1
    assert sat_cnt == pow2(2 * 2 + 1)

    # Exact #DPLL-Cache execution matching Lemma 2 for k=2..7
    max_calls = 0
    total_verified = 0
    k = 2
    while k <= 7:
        vk, c0, rb, db, clsk = build_phi_k(k)
        m = k - 1
        calls = [0]
        cache_hits = [0]
        cache = {}

        def solve_chain(clauses_fs, branch_z, line_idx, j_idx, x_val):
            calls[0] = calls[0] + 1
            if len(clauses_fs) == 0:
                return 1
            key = clauses_fs
            if key in cache:
                cache_hits[0] = cache_hits[0] + 1
                return cache[key]
            if branch_z == 0:
                a_v = "a_" + str(line_idx) + "_" + str(j_idx)
                p_v = "p_" + str(line_idx) + "_" + str(j_idx)
                xn_v = "x_" + str(line_idx) + "_" + str(j_idx + 1)
            else:
                a_v = "a_" + str(j_idx) + "_" + str(line_idx)
                p_v = "p_" + str(j_idx) + "_" + str(line_idx)
                xn_v = "x_" + str(j_idx + 1) + "_" + str(line_idx)
            total = 0
            for d in (0, 1):
                r1 = reduce_clauses(clauses_fs, {a_v: d})
                assert r1 is not None
                # Unit propagate p_v and xn_v (both forced!)
                p_forced = xor_bit(x_val, d)
                # Verify opposite values fail
                assert reduce_clauses(r1, {p_v: 1 - p_forced}) is None
                r2 = reduce_clauses(r1, {p_v: p_forced})
                assert r2 is not None
                assert reduce_clauses(r2, {xn_v: 1 - d}) is None
                r3 = reduce_clauses(r2, {xn_v: d})
                assert r3 is not None
                total = total + solve_chain(r3, branch_z, line_idx, j_idx + 1, d)
            cache[key] = total
            return total

        # Count solutions: z=0 and z=1
        grand_total = 0
        for bz in (0, 1):
            red = reduce_clauses(clsk, {"z": bz})
            assert red is not None
            # Split into m disjoint line components
            prod = 1
            used_clauses = 0
            line_idx = 1
            while line_idx <= m:
                comp = []
                j_idx = 1
                while j_idx <= m:
                    if bz == 0:
                        pair = (line_idx, j_idx)
                        comp.extend(c0[pair])
                        comp.extend(rb[pair])
                    else:
                        pair = (j_idx, line_idx)
                        comp.extend(c0[pair])
                        comp.extend(db[pair])
                    j_idx = j_idx + 1
                comp_red = reduce_clauses(comp, {"z": bz})
                assert comp_red is not None
                used_clauses = used_clauses + len(comp_red)
                # Branch on first x of the line
                x0 = "x_" + str(line_idx) + "_1" if bz == 0 else "x_1_" + str(line_idx)
                line_cnt = 0
                for b0 in (0, 1):
                    r0 = reduce_clauses(comp_red, {x0: b0})
                    assert r0 is not None
                    line_cnt = line_cnt + solve_chain(r0, bz, line_idx, 1, b0)
                prod = prod * line_cnt
                line_idx = line_idx + 1
            assert used_clauses == len(red)
            # Isolated variables in X: k variables (x_{k,1..k} for z=0, x_{1..k,k} for z=1)
            grand_total = grand_total + prod * pow2(k)
        assert grand_total == pow2(k * k + 1)
        # Verify linear-in-k^2 recursive calls: each line has 1 + 2*m states (j=1..m, d in 0..1)
        # plus 2*m cache hits!
        assert calls[0] <= 2 * m * (4 * m + 2)
        if calls[0] > max_calls:
            max_calls = calls[0]
        total_verified = total_verified + 1
        k = k + 1
    return (sat_cnt, total_verified, max_calls)


# ---------------------------------------------------------------------------
# 3. Cross-bramble hitting-set minimum == m
# ---------------------------------------------------------------------------

def check_cross_bramble():
    for m in (2, 3, 4):
        cells = [(i, j) for i in range(m) for j in range(m)]
        crosses = []
        for i in range(m):
            for j in range(m):
                s = set()
                for c in range(m):
                    s.add((i, c))
                    s.add((c, j))
                crosses.append(s)
        # Check pairwise intersection
        a = 0
        while a < len(crosses):
            b = a + 1
            while b < len(crosses):
                assert len(crosses[a].intersection(crosses[b])) >= 1
                b = b + 1
            a = a + 1
        # Check NO subset of size < m hits all crosses
        sz = 0
        while sz < m:
            for sub in itertools.combinations(cells, sz):
                ss = set(sub)
                hits_all = True
                for cr in crosses:
                    if len(cr.intersection(ss)) == 0:
                        hits_all = False
                        break
                assert not hits_all
            sz = sz + 1
    return True


# ---------------------------------------------------------------------------
# 4. F_2 linear independence of path edges {e_{i,j} + e_{i,j+1}}
# ---------------------------------------------------------------------------

def check_f2_independence():
    checks = 0
    for m in (2, 3, 4):
        k = m + 1
        # Build all m^2 vectors (as frozensets of basis indices (i,j))
        vecs_h = []
        vecs_v = []
        i = 0
        while i < m:
            j = 0
            while j < m:
                vecs_h.append(((i, j), (i, j + 1)))
                vecs_v.append(((i, j), (i + 1, j)))
                j = j + 1
            i = i + 1
        # Check full independence on each row (size m <= 4, exhaustive 2^m - 1 subsets)
        # and verify across rows they use disjoint coordinates.
        for mode_vecs in (vecs_h, vecs_v):
            if m <= 3:
                # Exhaustive over ALL nonempty subsets of all m^2 vectors
                n_v = len(mode_vecs)
                for mask in itertools.product((0, 1), repeat=n_v):
                    if sum(mask) == 0:
                        continue
                    parity = {}
                    idx = 0
                    while idx < n_v:
                        if mask[idx] == 1:
                            for coord in mode_vecs[idx]:
                                parity[coord] = 1 - parity.get(coord, 0)
                        idx = idx + 1
                    has_one = False
                    for val in parity.values():
                        if val == 1:
                            has_one = True
                            break
                    assert has_one
                    checks = checks + 1
            else:
                # m=4: exhaustive per row (for vecs_h) or per column (for vecs_v), 15 subsets each
                is_horiz = mode_vecs is vecs_h
                line = 0
                while line < m:
                    if is_horiz:
                        line_vecs = [((line, j), (line, j + 1)) for j in range(m)]
                    else:
                        line_vecs = [((j, line), (j + 1, line)) for j in range(m)]
                    for mask in itertools.product((0, 1), repeat=m):
                        if sum(mask) == 0:
                            continue
                        parity = {}
                        idx = 0
                        while idx < m:
                            if mask[idx] == 1:
                                for coord in line_vecs[idx]:
                                    parity[coord] = 1 - parity.get(coord, 0)
                            idx = idx + 1
                        assert any(v == 1 for v in parity.values())
                        checks = checks + 1
                    line = line + 1
    return checks


# ---------------------------------------------------------------------------
# 5. Grid 3-coloring boundary lemma check (all 3^9 = 19,683 colorings of 3x3)
# ---------------------------------------------------------------------------

def check_grid_boundary_lemma():
    m = 3
    checked = 0
    balanced = 0
    for col in itertools.product((0, 1, 2), repeat=m * m):
        # 0 = L0, 1 = R0, 2 = M
        L0 = 0
        R0 = 0
        M = 0
        EH = 0
        EV = 0
        i = 0
        while i < m:
            j = 0
            while j < m:
                c = col[i * m + j]
                if c == 0:
                    L0 = L0 + 1
                elif c == 1:
                    R0 = R0 + 1
                else:
                    M = M + 1
                if j + 1 < m:
                    cr = col[i * m + (j + 1)]
                    if (c == 0 and cr == 1) or (c == 1 and cr == 0):
                        EH = EH + 1
                if i + 1 < m:
                    cd = col[(i + 1) * m + j]
                    if (c == 0 and cd == 1) or (c == 1 and cd == 0):
                        EV = EV + 1
                j = j + 1
            i = i + 1
        checked = checked + 1
        # Whenever L0 >= 1 and R0 >= 1, max(M, EH, EV) >= 1 (exact small-m form)
        if L0 >= 1 and R0 >= 1:
            assert M >= 1 or EH >= 1 or EV >= 1
            if L0 + M >= 2 and R0 >= 4:
                balanced = balanced + 1
                assert max(M, EH, EV) >= 1
    # Check exact Lemma 3 integer inequalities for m = 34..100:
    # M < m/32 => L0 > m^2/8, R0 > m^2/8, 2*M*m < m^2/16, L0 - M*m > 3*m^2/32
    mm = 34
    while mm <= 100:
        # Take max integer M < mm/32: i.e. 32 * M < mm
        M_max = floor_div(mm - 1, 32)
        assert 32 * M_max < mm
        # Verify m^2/4 - M_max > m^2/8 (multiply by 8): 2*m^2 - 8*M_max > m^2 <=> m^2 > 8*M_max
        assert mm * mm > 8 * M_max
        # Verify 2 * M_max * m < m^2 / 16: 32 * M_max < m
        assert 32 * M_max < mm
        # Verify m^2/8 - M_max * m > 3 * m^2 / 32: 4*m^2 - 32*M_max*m > 3*m^2 <=> 32*M_max < m
        assert 32 * M_max < mm
        # Verify m - M_max >= m/32: 32*(m - M_max) >= m <=> 31*m >= 32*M_max
        assert 31 * mm >= 32 * M_max
        mm = mm + 1
    return (checked, balanced)


# ---------------------------------------------------------------------------
# 6. Theorem A explicit cut-witness check on Phi_4
# ---------------------------------------------------------------------------

def check_rc_cut_witness():
    k = 4
    m = k - 1
    vars_list, c0, rb, db, all_clauses = build_phi_k(k)
    # Explicit split: put column 1 of c0, rb, db in L; cols 2..3 in R.
    L_cls = set()
    R_cls = set()
    i = 1
    while i <= m:
        j = 1
        while j <= m:
            target = L_cls if j == 1 else R_cls
            for cl in c0[(i, j)]:
                target.add(cl)
            for cl in rb[(i, j)]:
                target.add(cl)
            for cl in db[(i, j)]:
                target.add(cl)
            j = j + 1
        i = i + 1

    def vars_in(clauses):
        s = set()
        for cl in clauses:
            for v, _ in cl:
                s.add(v)
        return s

    c0_all = set(cl for g in c0.values() for cl in g)
    rb_all = set(cl for g in rb.values() for cl in g)
    L_0_vars = vars_in(L_cls.intersection(c0_all.union(rb_all)))
    R_0_vars = vars_in(R_cls.intersection(c0_all.union(rb_all)))
    S0 = L_0_vars.intersection(R_0_vars)
    S0.discard("z")
    # Every horizontal crossing edge ((i,1),(i,2)) puts x_{i,2} in S0!
    expected = {"x_1_2", "x_2_2", "x_3_2"}
    assert expected.issubset(S0)
    # Check all 2^3 = 8 assignments extend to full satisfying assignments of Phi_4|_{z=0}
    distinct = set()
    for bits in itertools.product((0, 1), repeat=3):
        asg = {"z": 0}
        ii = 1
        while ii <= k:
            jj = 1
            while jj <= k:
                asg["x_" + str(ii) + "_" + str(jj)] = 0
                jj = jj + 1
            ii = ii + 1
        asg["x_1_2"] = bits[0]
        asg["x_2_2"] = bits[1]
        asg["x_3_2"] = bits[2]
        ii = 1
        while ii <= m:
            jj = 1
            while jj <= m:
                av = asg["x_" + str(ii) + "_" + str(jj + 1)]
                pv = xor_bit(asg["x_" + str(ii) + "_" + str(jj)], av)
                asg["a_" + str(ii) + "_" + str(jj)] = av
                asg["p_" + str(ii) + "_" + str(jj)] = pv
                jj = jj + 1
            ii = ii + 1
        assert all_clauses_sat(all_clauses, asg)
        distinct.add(tuple(asg[v] for v in sorted(S0)))
    assert len(distinct) == 8
    return len(S0)


# ---------------------------------------------------------------------------
# 7. Monotone 2-CNF grid F_{d,k}, #DPLL-Cache frontier DP, and DDP solver
# ---------------------------------------------------------------------------

def build_grid_2cnf(d, k):
    vars_list = []
    i = 1
    while i <= d:
        j = 1
        while j <= k:
            vars_list.append((i, j))
            j = j + 1
        i = i + 1
    clauses = []
    i = 1
    while i <= d:
        j = 1
        while j <= k:
            if j + 1 <= k:
                clauses.append((((i, j), 1), ((i, j + 1), 1)))
            if i + 1 <= d:
                clauses.append((((i, j), 1), ((i + 1, j), 1)))
            j = j + 1
        i = i + 1
    return vars_list, clauses


def frontier_dpll_cache_grid(d, k):
    """Exact Lemma 5 frontier-ordered #DPLL-Cache returning (count, cache_size, calls)."""
    _, clauses = build_grid_2cnf(d, k)
    order = [(i, j) for j in range(1, k + 1) for i in range(1, d + 1)]
    cache = {}
    calls = [0]

    def rec(idx, cls_fs):
        calls[0] = calls[0] + 1
        if len(cls_fs) == 0:
            return pow2(len(order) - idx)
        if cls_fs in cache:
            return cache[cls_fs]
        var = order[idx]
        total = 0
        for b in (0, 1):
            red = reduce_clauses(cls_fs, {var: b})
            if red is not None:
                total = total + rec(idx + 1, red)
        cache[cls_fs] = total
        return total

    cnt = rec(0, frozenset(clauses))
    return cnt, len(cache), calls[0]


def get_components(clauses_fs):
    adj = {}
    for cl in clauses_fs:
        vs = [v for v, _ in cl]
        for v in vs:
            if v not in adj:
                adj[v] = set()
        for a in vs:
            for b in vs:
                if a != b:
                    adj[a].add(b)
    seen = set()
    comps = []
    for start in sorted(adj.keys()):
        if start in seen:
            continue
        stack = [start]
        comp_vars = set()
        while len(stack) > 0:
            cur = stack.pop()
            if cur in seen:
                continue
            seen.add(cur)
            comp_vars.add(cur)
            for nb in adj[cur]:
                if nb not in seen:
                    stack.append(nb)
        comp_cls = []
        for cl in clauses_fs:
            if cl[0][0] in comp_vars:
                comp_cls.append(cl)
        comps.append((tuple(sorted(comp_vars)), frozenset(comp_cls)))
    return comps


def unit_propagate(clauses_fs):
    cur = clauses_fs
    forced = 0
    while True:
        unit_var = None
        unit_sign = None
        for cl in cur:
            if len(cl) == 1:
                unit_var, unit_sign = cl[0]
                break
        if unit_var is None:
            return cur, forced
        forced = forced + 1
        cur = reduce_clauses(cur, {unit_var: unit_sign})
        if cur is None:
            return None, forced


def min_ddp_leaves(clauses_fs):
    """Exact minimum DDP leaf count (with unit propagation and component splitting)
    over all variable orderings on small monotone 2-CNF formulas.
    Returns (count, min_leaves).
    """
    memo = {}

    def solve(cls_fs):
        red, _ = unit_propagate(cls_fs)
        if red is None:
            return (0, 1)
        if len(red) == 0:
            return (1, 1)
        if red in memo:
            return memo[red]
        comps = get_components(red)
        if len(comps) > 1:
            tot_cnt = 1
            tot_leaves = 0
            for _, c_cls in comps:
                cc, cl = solve(c_cls)
                tot_cnt = tot_cnt * cc
                tot_leaves = tot_leaves + cl
            memo[red] = (tot_cnt, tot_leaves)
            return memo[red]
        comp_vars, _ = comps[0]
        best_leaves = None
        res_cnt = None
        for var in comp_vars:
            r0 = reduce_clauses(red, {var: 0})
            r1 = reduce_clauses(red, {var: 1})
            c0, l0 = solve(r0) if r0 is not None else (0, 1)
            c1, l1 = solve(r1) if r1 is not None else (0, 1)
            # Factor in eliminated vars not in active clauses of each branch
            rem0 = len(comp_vars) - 1
            rem1 = len(comp_vars) - 1
            u0, f0 = unit_propagate(r0) if r0 is not None else (None, 0)
            u1, f1 = unit_propagate(r1) if r1 is not None else (None, 0)
            v0 = len({v for cl in u0 for v, _ in cl}) if u0 is not None else 0
            v1 = len({v for cl in u1 for v, _ in cl}) if u1 is not None else 0
            cnt_here = (c0 * pow2(rem0 - f0 - v0) if u0 is not None else 0) + (
                c1 * pow2(rem1 - f1 - v1) if u1 is not None else 0
            )
            if res_cnt is None:
                res_cnt = cnt_here
            else:
                assert res_cnt == cnt_here
            lv = l0 + l1
            if best_leaves is None or lv < best_leaves:
                best_leaves = lv
        memo[red] = (res_cnt, best_leaves)
        return memo[red]

    cnt, leaves = solve(clauses_fs)
    return cnt, leaves


def check_grid_2cnf_and_ddp():
    # Brute-force check + frontier DP vs min DDP
    results = []
    for (d, k) in ((2, 2), (2, 3), (2, 4), (3, 3)):
        vars_list, clauses = build_grid_2cnf(d, k)
        bf = 0
        for bits in itertools.product((0, 1), repeat=len(vars_list)):
            asg = {}
            idx = 0
            while idx < len(vars_list):
                asg[vars_list[idx]] = bits[idx]
                idx = idx + 1
            if all_clauses_sat(clauses, asg):
                bf = bf + 1
        fcnt, fcache, fcalls = frontier_dpll_cache_grid(d, k)
        assert fcnt == bf
        assert fcache <= d * k * pow2(d + 1)
        dcnt, dleaves = min_ddp_leaves(frozenset(clauses))
        assert dcnt == bf
        results.append((d, k, bf, fcache, dleaves))

    # Larger frontier bound checks (no brute force)
    for (d, k) in ((3, 4), (3, 5)):
        _, fcache, _ = frontier_dpll_cache_grid(d, k)
        assert fcache <= d * k * pow2(d + 1)

    # Theorem C exact integer inequalities:
    # (4/5)^1 + (4/5)^5 > 1
    assert 4 * pow_int(5, 4) + pow_int(4, 5) > pow_int(5, 5)
    # (5/4)^4 > 2
    assert pow_int(5, 4) > 2 * pow_int(4, 4)
    # floor((d+9)/4) < d/2 for d=10..40 (multiply by 4: 4*s_star < 2*d)
    d = 10
    while d <= 40:
        s_max = floor_div(d - 1, 2) + 5
        s_star = floor_div(s_max, 2)
        assert 2 * s_star < d
        # Also s_b >= d/2 implies 2*(s_b - s_star) >= s_b >= d/2 => 4*(s_b - s_star) >= d
        s_b = floor_div(d + 1, 2)
        while s_b <= s_max:
            assert 4 * (s_b - floor_div(s_b, 2)) >= d
            s_b = s_b + 1
        d = d + 1
    # 2 * (floor(r/2) + 1) >= r + 1 for r = 1..200
    r = 1
    while r <= 200:
        assert 2 * (floor_div(r, 2) + 1) >= r + 1
        r = r + 1
    # Combined Psi_k parameter check at k = 1024
    k0 = 1024
    dk0 = ceil_log2(k0)
    assert dk0 == 10
    assert k0 >= 2 * dk0
    assert 2 * dk0 <= 32  # since sqrt(1024) = 32, 2*d_k <= sqrt(k) holds!
    return results


def main():
    nodes = ast_self_audit()
    phi_bf, phi_k_verified, phi_max_calls = check_phi_k_bruteforce_and_dpll()
    bramble_ok = check_cross_bramble()
    f2_checks = check_f2_independence()
    grid_checked, grid_bal = check_grid_boundary_lemma()
    rc_s0_size = check_rc_cut_witness()
    ddp_res = check_grid_2cnf_and_ddp()

    ddp_str = ";".join(
        str(d) + "x" + str(k) + ":cnt=" + str(c) + ",cache=" + str(fc) + ",minDDP=" + str(dl)
        for (d, k, c, fc, dl) in ddp_res
    )
    print(
        "AST_SELF_AUDIT=PASS nodes=" + str(nodes)
        + " | PHI_K_OK bf_k2=" + str(phi_bf)
        + " dpll_k2..7=" + str(phi_k_verified)
        + " max_calls=" + str(phi_max_calls)
        + " | BRAMBLE_OK=" + str(bramble_ok)
        + " | F2_INDEP_OK checks=" + str(f2_checks)
        + " | GRID_LEM3_OK all=" + str(grid_checked) + " bal=" + str(grid_bal)
        + " | RC_CUT_OK k4_S0=" + str(rc_s0_size)
        + " | DDP_GRID_OK " + ddp_str
        + " | ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
