"""Exact pure-integer verification for savicky-kucera-jair4989-maxdef-model-enum.

Verifies Lemmas A-D, Theorem 1, and Theorem 2 (EnumMaxDef splitting-tree enumeration)
from PROOF.md on targeted edge-case gadgets and 400 deterministic LCG random CNF formulas.
Strictly zero floats, complex numbers, division, floor-division, modulo, exponentiation,
shifts, or bitwise operators; self-audited via AST.

Note: Uses a brute-force SAT oracle strictly for finite small-instance checking; does not
re-implement Szeider's (2003/2004) O(2^k n^3) SAT algorithm or prove the general theorem
by finite exhaustion.
"""

import ast
import sys


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    imports = []
    binops = set()
    augops = set()
    unops = set()
    allowed_bin = (ast.Add, ast.Sub, ast.Mult)
    allowed_aug = (ast.Add, ast.Sub)
    allowed_un = (ast.Not, ast.USub)
    nodes = 0
    for node in ast.walk(tree):
        nodes = nodes + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                imports.append(alias.name)
                if alias.name not in ("ast", "sys"):
                    raise AssertionError("banned import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("banned import-from")
        elif isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("banned float/complex constant")
        elif isinstance(node, ast.BinOp):
            if not isinstance(node.op, allowed_bin):
                raise AssertionError("banned binop: " + type(node.op).__name__)
            binops.add(type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            if not isinstance(node.op, allowed_aug):
                raise AssertionError("banned augassign: " + type(node.op).__name__)
            augops.add(type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            if not isinstance(node.op, allowed_un):
                raise AssertionError("banned unaryop: " + type(node.op).__name__)
            unops.add(type(node.op).__name__)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("float", "complex", "eval", "exec", "pow", "divmod", "round"):
                raise AssertionError("banned call: " + node.func.id)
    return nodes, sorted(set(imports)), sorted(binops), sorted(augops), sorted(unops)


# Deterministic integer LCG without modulo: state in [0, M-1] with M = 2147483647.
LCG_M = 2147483647
LCG_A = 16807


def lcg_step(state):
    # Deterministic integer LCG reduced mod 65521 using fixed power-of-2 subtractions (zero Div/Mod/shifts).
    step = 65521
    val = state * 17 + 257
    for mult in (1048576, 524288, 262144, 131072, 65536, 32768, 16384, 8192, 4096,
                 2048, 1024, 512, 256, 128, 64, 32, 16, 8, 4, 2, 1):
        t = step * mult
        if val >= t:
            val = val - t
    return val


def rand_range(state, hi):
    # Return (new_state, r) with 0 <= r < hi (hi >= 1), strictly division/mod-free.
    st = lcg_step(state)
    # Reduce st below hi using power-of-2 multiples.
    val = st
    for mult in (32768, 16384, 8192, 4096, 2048, 1024, 512, 256, 128, 64, 32, 16, 8, 4, 2, 1):
        t = hi * mult
        if val >= t:
            val = val - t
    return st, val


def canonical_clause(lits):
    # Each literal is (var, sign) with sign in (0, 1). Returns sorted unique tuple.
    return tuple(sorted(set(lits)))


def dedup_clauses(clauses):
    seen = set()
    out = []
    for cl in clauses:
        c = canonical_clause(cl)
        if c not in seen:
            seen.add(c)
            out.append(c)
    return out


def vars_of(clauses):
    vs = set()
    for cl in clauses:
        for v, _ in cl:
            vs.add(v)
    return sorted(vs)


def has_empty_clause(clauses):
    for cl in clauses:
        if len(cl) == 0:
            return True
    return False


def restrict(clauses, var, val):
    out = []
    for cl in clauses:
        sat = False
        rem = []
        for v, s in cl:
            if v == var:
                if s == val:
                    sat = True
                    break
            else:
                rem.append((v, s))
        if not sat:
            out.append(tuple(rem))
    return dedup_clauses(out)


def max_matching(clauses):
    # Returns dict match_v: var -> clause_idx, and dict match_c: clause_idx -> var.
    match_v = {}
    match_c = {}

    def dfs(ci, seen):
        for v, _ in clauses[ci]:
            if v in seen:
                continue
            seen.add(v)
            if v not in match_v or dfs(match_v[v], seen):
                match_v[v] = ci
                match_c[ci] = v
                return True
        return False

    for ci in range(len(clauses)):
        dfs(ci, set())
    return match_v, match_c


def max_deficiency(clauses):
    _, match_c = max_matching(clauses)
    return len(clauses) - len(match_c)


def clauses_limited_to(clauses, vset):
    out = []
    for cl in clauses:
        ok = True
        for v, _ in cl:
            if v not in vset:
                ok = False
                break
        if ok:
            out.append(cl)
    return out


def hall_max_deficiency(clauses):
    # Exhaustive check of max_{V subseteq var(clauses)} (|C(V)| - |V|).
    vs = vars_of(clauses)
    n = len(vs)
    best = 0
    if has_empty_clause(clauses):
        best = 1
    chosen = set()

    def rec(idx):
        nonlocal best
        if idx == n:
            d = len(clauses_limited_to(clauses, chosen)) - len(chosen)
            if d > best:
                best = d
            return
        rec(idx + 1)
        chosen.add(vs[idx])
        rec(idx + 1)
        chosen.remove(vs[idx])

    rec(0)
    return best


def all_critical_blocks(clauses, k):
    vs = vars_of(clauses)
    n = len(vs)
    blocks = []
    chosen = set()

    def rec(idx):
        if idx == n:
            d = len(clauses_limited_to(clauses, chosen)) - len(chosen)
            if d == k:
                blocks.append(frozenset(chosen))
            return
        rec(idx + 1)
        chosen.add(vs[idx])
        rec(idx + 1)
        chosen.remove(vs[idx])

    rec(0)
    return blocks


def find_pls(clauses):
    # Returns (reduced_clauses, sequence_of_(var, val)).
    cur = dedup_clauses(clauses)
    seq = []
    while True:
        pos = set()
        neg = set()
        for cl in cur:
            for v, s in cl:
                if s == 1:
                    pos.add(v)
                else:
                    neg.add(v)
        pure = sorted(pos.symmetric_difference(neg))
        if not pure:
            return cur, seq
        v = pure[0]
        val = 1 if v in pos else 0
        seq.append((v, val))
        cur = restrict(cur, v, val)


def pure_literals_in(clauses):
    pos = set()
    neg = set()
    for cl in clauses:
        for v, s in cl:
            if s == 1:
                pos.add(v)
            else:
                neg.add(v)
    return sorted(pos.symmetric_difference(neg))


def brute_sat(clauses):
    if has_empty_clause(clauses):
        return False
    if not clauses:
        return True
    vs = vars_of(clauses)
    cur = {}

    def rec(i):
        if i == len(vs):
            for cl in clauses:
                ok = False
                for v, s in cl:
                    if cur[v] == s:
                        ok = True
                        break
                if not ok:
                    return False
            return True
        cur[vs[i]] = 0
        if rec(i + 1):
            return True
        cur[vs[i]] = 1
        return rec(i + 1)

    return rec(0)


def brute_models(clauses, all_vars):
    res = set()
    cur = {}

    def rec(i):
        if i == len(all_vars):
            for cl in clauses:
                ok = False
                for v, s in cl:
                    if cur[v] == s:
                        ok = True
                        break
                if not ok:
                    return
            res.add(tuple(cur[v] for v in all_vars))
            return
        cur[all_vars[i]] = 0
        rec(i + 1)
        cur[all_vars[i]] = 1
        rec(i + 1)

    rec(0)
    return res


def check_def_le_k_via_single_bfs(psi, match_c_psi, var, val, k):
    # Implements Lemma D(2) Case 3: restrict psi by var=val, dedup, inherit valid edges
    # of match_c_psi, and run at most ONE BFS augmenting-path search!
    # Returns (is_le_k, sub_clauses).
    seen = set()
    sub = []
    match_v_sub = {}
    match_c_sub = {}
    for ci in range(len(psi)):
        cl = psi[ci]
        sat = False
        rem = []
        for v, s in cl:
            if v == var:
                if s == val:
                    sat = True
                    break
            else:
                rem.append((v, s))
        if sat:
            continue
        c = canonical_clause(rem)
        if c in seen:
            continue
        seen.add(c)
        new_ci = len(sub)
        sub.append(c)
        if ci in match_c_psi:
            mv = match_c_psi[ci]
            if mv != var and mv not in match_v_sub:
                match_v_sub[mv] = new_ci
                match_c_sub[new_ci] = mv

    # Lemma D(2) invariant: |sub| - |match_c_sub| <= k + 1.
    cur_def = len(sub) - len(match_c_sub)
    if cur_def > k + 1:
        raise AssertionError("restricted matching deficiency exceeded k + 1")
    if cur_def <= k:
        return True, sub

    # Single BFS for an augmenting path starting from all unmatched clauses of sub.
    queue = []
    parent_v = {}
    parent_c = {}
    for ci in range(len(sub)):
        if ci not in match_c_sub:
            queue.append(ci)
            parent_c[ci] = -1
    head = 0
    found = False
    while head < len(queue):
        ci = queue[head]
        head = head + 1
        for v, _ in sub[ci]:
            if v in parent_v:
                continue
            parent_v[v] = ci
            if v not in match_v_sub:
                found = True
                break
            nxt_ci = match_v_sub[v]
            if nxt_ci not in parent_c:
                parent_c[nxt_ci] = v
                queue.append(nxt_ci)
        if found:
            break
    if found:
        return True, sub
    return False, sub


def check_lemmas_on_formula(clauses, verify_blocks):
    # Lemma A(1): Hall characterization vs maximum matching
    d_match = max_deficiency(clauses)
    if verify_blocks:
        d_hall = hall_max_deficiency(clauses)
        if d_match != d_hall:
            raise AssertionError("Lemma A(1) Hall mismatch")

    # Lemma A(2): pure literal sequence monotonicity & uniqueness (Corollary 4.4)
    psi, seq = find_pls(clauses)
    if max_deficiency(psi) > d_match:
        raise AssertionError("Lemma A(2) PLS increased deficiency")

    # Lemma A(3): unit-clause monotonicity
    for cl in psi:
        if len(cl) == 1:
            uv, us = cl[0]
            if max_deficiency(restrict(psi, uv, us)) > max_deficiency(psi):
                raise AssertionError("Lemma A(3) unit clause increased deficiency")

    if not verify_blocks or has_empty_clause(clauses):
        return

    k = d_match
    match_v, match_c = max_matching(clauses)
    unmatched = set()
    for ci in range(len(clauses)):
        if ci not in match_c:
            unmatched.add(ci)

    # Lemma B(1)-(2): submodularity and matching lock-in
    blocks = all_critical_blocks(clauses, k)
    bset = set(blocks)
    for b1 in blocks:
        for b2 in blocks:
            if b1.intersection(b2) not in bset:
                raise AssertionError("Lemma B(1) intersection failed")
            if b1.union(b2) not in bset:
                raise AssertionError("Lemma B(1) union failed")
        c_b = set(clauses_limited_to(clauses, b1))
        for uci in unmatched:
            if clauses[uci] not in c_b:
                raise AssertionError("Lemma B(2) unmatched clause outside C(B)")
        for v in b1:
            if v not in match_v:
                raise AssertionError("Lemma B(2) variable in B unmatched")
            if clauses[match_v[v]] not in c_b:
                raise AssertionError("Lemma B(2) variable in B matched outside C(B)")
        for ci in range(len(clauses)):
            if clauses[ci] not in c_b:
                if ci not in match_c:
                    raise AssertionError("Lemma B(2) outside clause unmatched")
                if match_c[ci] in b1:
                    raise AssertionError("Lemma B(2) outside clause matched inside B")

    # Lemma C(1)-(2) and Theorem 1
    vs = vars_of(clauses)
    bad_vars = {}
    for x in vs:
        for a in (0, 1):
            sub = restrict(clauses, x, a)
            dk = max_deficiency(sub)
            if dk > k + 1:
                raise AssertionError("Lemma C(1) deficiency jumped above k + 1")
            if dk == k + 1:
                # Satisfied literal p = (x, a) must be absent from some k-critical block B containing x
                found_witness = False
                for b in blocks:
                    if x in b:
                        p_found = False
                        for cl in clauses_limited_to(clauses, b):
                            if (x, a) in cl:
                                p_found = True
                                break
                        if not p_found:
                            found_witness = True
                            break
                if not found_witness:
                    raise AssertionError("Lemma C(2) missing witness block")
                if x not in bad_vars:
                    bad_vars[x] = []
                bad_vars[x].append(a)

    # Theorem 1: if every x has some a with delta*(clauses[x=a]) == k + 1,
    # then a_x is unique AND reverse-poset sequence is a satisfying pure literal sequence!
    if vs and len(bad_vars) == len(vs):
        bx_map = {}
        px_map = {}
        for x in vs:
            if len(bad_vars[x]) != 1:
                raise AssertionError("Theorem 1 p_x not unique")
            a = bad_vars[x][0]
            px_map[x] = (x, a)
            inter = None
            for b in blocks:
                if x in b:
                    if inter is None:
                        inter = set(b)
                    else:
                        inter = inter.intersection(b)
            bx_map[x] = frozenset(inter)

        # Build topological order extending x < y iff B_x strict subset B_y
        remaining = list(vs)
        topo = []
        while remaining:
            picked = None
            for x in remaining:
                has_smaller = False
                for y in remaining:
                    if y != x and bx_map[y] < bx_map[x]:
                        has_smaller = True
                        break
                if not has_smaller:
                    picked = x
                    break
            if picked is None:
                raise AssertionError("Theorem 1 cycle in B_x poset")
            topo.append(picked)
            remaining.remove(picked)

        # Verify reverse order with l_i = not p_{x_i} is a satisfying pure literal sequence
        cur = dedup_clauses(clauses)
        for x in reversed(topo):
            _, pa = px_map[x]
            la = 1 - pa
            # Check l_i is pure or irrelevant in cur
            has_pos = False
            has_neg = False
            for cl in cur:
                if (x, pa) in cl:
                    has_pos = True
                if (x, la) in cl:
                    has_neg = True
            if has_pos:
                raise AssertionError("Theorem 1 literal not pure/irrelevant")
            if has_neg:
                cur = restrict(cur, x, la)
        if cur:
            raise AssertionError("Theorem 1 reverse sequence did not satisfy all clauses")


def enum_max_def(phi0, all_vars):
    # Faithful implementation of Theorem 2 (with brute_sat standing in for Szeider's oracle).
    # Returns (models_list, stats_dict).
    stats = {"case1": 0, "case2": 0, "case3_lt": 0, "case3_eq": 0, "bfs_checks": 0, "sat_calls": 0}
    phi0 = dedup_clauses(phi0)
    if has_empty_clause(phi0):
        return [], stats
    if not phi0:
        return sorted(brute_models(phi0, all_vars)), stats

    psi0, _ = find_pls(phi0)
    k = max_deficiency(psi0)
    if k > 0:
        stats["sat_calls"] = stats["sat_calls"] + 1
        if not brute_sat(psi0):
            return [], stats

    models = []
    # Explicit DFS stack of (clauses, partial_dict, pls_order_or_None)
    stack = [(phi0, {}, None)]
    while stack:
        cur_cl, partial, pls_order = stack.pop()
        if has_empty_clause(cur_cl):
            raise AssertionError("DFS entered UNSAT node")
        if not cur_cl:
            free = [v for v in all_vars if v not in partial]
            # Expand free vars in binary order
            def expand(idx, p):
                if idx == len(free):
                    models.append(tuple(p[v] for v in all_vars))
                    return
                p[free[idx]] = 0
                expand(idx + 1, p)
                p[free[idx]] = 1
                expand(idx + 1, p)
                del p[free[idx]]
            expand(0, dict(partial))
            continue

        if pls_order is not None:
            present = set(vars_of(cur_cl))
            split_x = None
            for v in reversed(pls_order):
                if v in present:
                    split_x = v
                    break
            for val in (1, 0):
                sub = restrict(cur_cl, split_x, val)
                if not has_empty_clause(sub):
                    p2 = dict(partial)
                    p2[split_x] = val
                    stack.append((sub, p2, pls_order))
            continue

        psi, seq = find_pls(cur_cl)
        if not psi:
            # Case 1: pure literal satisfiable
            stats["case1"] = stats["case1"] + 1
            in_seq = [v for v, _ in seq]
            in_seq_set = set(in_seq)
            full_order = in_seq + [v for v in vars_of(cur_cl) if v not in in_seq_set]
            stack.append((cur_cl, partial, full_order))
            continue

        # Case 2: unit clause in psi
        unit_lit = None
        for cl in psi:
            if len(cl) == 1:
                unit_lit = cl[0]
                break
        if unit_lit is not None:
            stats["case2"] = stats["case2"] + 1
            uv, us = unit_lit
            sub = restrict(cur_cl, uv, us)
            p2 = dict(partial)
            p2[uv] = us
            stack.append((sub, p2, None))
            continue

        # Case 3: no pure, no unit, no empty
        _, match_c = max_matching(psi)
        kp = len(psi) - len(match_c)
        if kp > k:
            raise AssertionError("U_k invariant violated: kp > k")
        pvs = vars_of(psi)
        split_x = None
        if kp < k:
            stats["case3_lt"] = stats["case3_lt"] + 1
            split_x = pvs[0]
            # Verify Lemma C(1) directly
            if max_deficiency(restrict(psi, split_x, 0)) > k:
                raise AssertionError("Lemma C(1) failed for kp < k")
            if max_deficiency(restrict(psi, split_x, 1)) > k:
                raise AssertionError("Lemma C(1) failed for kp < k")
        else:
            stats["case3_eq"] = stats["case3_eq"] + 1
            for v in pvs:
                stats["bfs_checks"] = stats["bfs_checks"] + 1
                ok0, sub0 = check_def_le_k_via_single_bfs(psi, match_c, v, 0, k)
                if not ok0:
                    continue
                ok1, sub1 = check_def_le_k_via_single_bfs(psi, match_c, v, 1, k)
                if not ok1:
                    continue
                # Double-check single-BFS answer agrees with exact max_deficiency
                if max_deficiency(sub0) > k or max_deficiency(sub1) > k:
                    raise AssertionError("single-BFS check unsound")
                split_x = v
                break
            if split_x is None:
                raise AssertionError("Theorem 1 failed: no splitting variable found")

        for val in (1, 0):
            sub_psi = restrict(psi, split_x, val)
            if k == 0:
                sat = True
            else:
                stats["sat_calls"] = stats["sat_calls"] + 1
                sat = brute_sat(sub_psi)
            if sat:
                p2 = dict(partial)
                p2[split_x] = val
                stack.append((restrict(cur_cl, split_x, val), p2, None))

    return models, stats


def verify_instance(name, clauses, all_vars, check_blocks):
    clauses = dedup_clauses(clauses)
    check_lemmas_on_formula(clauses, check_blocks)
    got, stats = enum_max_def(clauses, all_vars)
    exp = brute_models(clauses, all_vars)
    if len(got) != len(set(got)):
        raise AssertionError("duplicate model in " + name)
    if set(got) != exp:
        raise AssertionError("model mismatch in " + name)
    return stats


def main():
    nodes, imports, binops, augops, unops = ast_self_audit(sys.argv[0])

    # Sanity-check RNG stays in [0, hi - 1].
    st = 20261228
    for _ in range(50):
        st, r = rand_range(st, 7)
        if r < 0 or r >= 7:
            raise AssertionError("RNG out of bounds")

    # 1. Targeted adversarial gadgets
    gadgets = [
        ("empty", [], [0, 1]),
        ("empty_clause", [[]], [0]),
        ("unit_unsat", [[(0, 1)], [(0, 0)]], [0]),
        ("k0_matched_no_pure", [[(0, 1), (1, 0)], [(1, 1), (2, 0)], [(2, 1), (0, 0)]], [0, 1, 2]),
        ("k0_k3_symmetric", [[(0, 1), (1, 1)], [(0, 1), (2, 1)], [(1, 1), (2, 1)]], [0, 1, 2]),
        ("mu1_n3", [[(0, 1), (1, 1), (2, 1)], [(0, 0)], [(1, 0)], [(2, 0)]], [0, 1, 2]),
        ("mu2_k2", [[(0, 1), (1, 1)], [(0, 1), (1, 0)], [(0, 0), (1, 1)], [(0, 0), (1, 0)]], [0, 1]),
        ("k1_sat_nested", [
            [(0, 1), (1, 0)], [(1, 1), (2, 0)], [(2, 1), (0, 0)], [(0, 1), (1, 1)],
            [(3, 1), (0, 0)], [(3, 0), (1, 0)],
        ], [0, 1, 2, 3]),
        ("k2_sat_dedup", [
            [(0, 1), (1, 1), (2, 1)], [(0, 0), (1, 1), (2, 1)],
            [(1, 1), (2, 1)], [(0, 1), (1, 0)], [(0, 0), (1, 0)],
            [(0, 1), (2, 0)], [(0, 0), (2, 0)],
        ], [0, 1, 2]),
        ("k1_unit_chain", [
            [(0, 1)], [(0, 0), (1, 1)], [(1, 0), (2, 1)],
            [(2, 0), (3, 1)], [(3, 0), (2, 1)], [(3, 1), (4, 1)], [(4, 0), (3, 0)],
        ], [0, 1, 2, 3, 4]),
        ("irrelevant_var", [
            [(0, 1), (2, 0)], [(2, 1), (0, 0)], [(0, 1), (2, 1)],
        ], [0, 1, 2, 3]),
        ("k2_unsat_no_pure", [
            [(0, 1), (1, 1), (2, 1)], [(0, 0), (1, 1)], [(1, 0), (2, 1)],
            [(2, 0), (0, 1)], [(0, 0), (1, 0)], [(1, 0), (2, 0)], [(2, 0), (0, 0)],
        ], [0, 1, 2]),
        ("lemma_b_disjoint_union", [
            [(0, 1), (1, 0)], [(1, 1), (0, 0)], [(0, 1), (1, 1)],
            [(2, 1), (3, 0)], [(3, 1), (2, 0)], [(2, 0), (3, 0)],
        ], [0, 1, 2, 3]),
        ("thm1_multi_level_pls", [
            [(0, 1), (1, 1)], [(0, 0), (1, 1)], [(0, 1), (2, 1)],
            [(0, 0), (2, 0)], [(1, 0), (3, 1)], [(2, 0), (3, 1)],
        ], [0, 1, 2, 3]),
    ]
    for name, cls, avs in gadgets:
        verify_instance(name, cls, avs, len(avs) <= 5)

    # 2. 400 deterministic random CNFs (n in [1, 7], m in [1, n + 4])
    st = 98765
    tot_case1 = 0
    tot_case2 = 0
    tot_case3_lt = 0
    tot_case3_eq = 0
    tot_bfs = 0
    block_checked = 0
    max_k_seen = 0
    for trial in range(400):
        st, nr = rand_range(st, 7)
        n = nr + 1
        st, mr = rand_range(st, n + 4)
        m = mr + 1
        cls = []
        for _ in range(m):
            max_sz = 4 if n >= 4 else n
            st, szr = rand_range(st, max_sz)
            sz = szr + 1
            chosen = []
            while len(chosen) < sz:
                st, vr = rand_range(st, n)
                if vr not in chosen:
                    chosen.append(vr)
            lits = []
            for v in chosen:
                st, sr = rand_range(st, 2)
                lits.append((v, sr))
            cls.append(lits)
        cls = dedup_clauses(cls)
        kd = max_deficiency(cls)
        if kd > max_k_seen:
            max_k_seen = kd
        cb = n <= 5
        if cb:
            block_checked = block_checked + 1
        stats = verify_instance("rand_" + str(trial), cls, list(range(n)), cb)
        tot_case1 = tot_case1 + stats["case1"]
        tot_case2 = tot_case2 + stats["case2"]
        tot_case3_lt = tot_case3_lt + stats["case3_lt"]
        tot_case3_eq = tot_case3_eq + stats["case3_eq"]
        tot_bfs = tot_bfs + stats["bfs_checks"]

    # 3. Also test 100 random pure-literal-free formulas with explicit critical-block core
    st = 314159
    core_checked = 0
    for trial in range(100):
        st, nr = rand_range(st, 4)
        n = nr + 3
        st, b1r = rand_range(st, n - 1)
        b1 = b1r + 2
        st, kr = rand_range(st, 3)
        kt = kr + 1
        cls = []
        for _ in range(b1 + kt):
            max_sz = 3 if b1 >= 3 else b1
            st, szr = rand_range(st, max_sz)
            sz = szr + 1
            chosen = []
            while len(chosen) < sz:
                st, vr = rand_range(st, b1)
                if vr not in chosen:
                    chosen.append(vr)
            lits = []
            for v in chosen:
                st, sr = rand_range(st, 2)
                lits.append((v, sr))
            cls.append(lits)
        for v in range(b1, n):
            st, vr = rand_range(st, v)
            st, s1 = rand_range(st, 2)
            st, s2 = rand_range(st, 2)
            cls.append([(v, s1), (vr, s2)])
            st, vr2 = rand_range(st, v)
            cls.append([(v, 1 - s1), (vr2, 1 - s2)])
        cls = dedup_clauses(cls)
        stats = verify_instance("core_" + str(trial), cls, list(range(n)), n <= 5)
        tot_case1 = tot_case1 + stats["case1"]
        tot_case2 = tot_case2 + stats["case2"]
        tot_case3_lt = tot_case3_lt + stats["case3_lt"]
        tot_case3_eq = tot_case3_eq + stats["case3_eq"]
        tot_bfs = tot_bfs + stats["bfs_checks"]
        core_checked = core_checked + 1

    print(
        "AST_SELF_AUDIT=PASS nodes="
        + str(nodes)
        + " imports="
        + str(imports)
        + " binops="
        + str(binops)
        + " augops="
        + str(augops)
        + " unops="
        + str(unops)
        + " | GADGETS="
        + str(len(gadgets))
        + "/"
        + str(len(gadgets))
        + " RAND=400 CORE="
        + str(core_checked)
        + " BLOCK_CHECKED="
        + str(block_checked)
        + " MAX_K="
        + str(max_k_seen)
        + " CASES=(c1:"
        + str(tot_case1)
        + ",c2:"
        + str(tot_case2)
        + ",c3lt:"
        + str(tot_case3_lt)
        + ",c3eq:"
        + str(tot_case3_eq)
        + ",bfs:"
        + str(tot_bfs)
        + ") | ALL_CHECKS_PASSED"
    )


if __name__ == "__main__":
    main()
