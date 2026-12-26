"""
Independent exact-integer verification of the disproof of Simonsen (RTA 2010)
Conjecture 5.1 (LIPIcs Vol. 6, pp. 311-324, p. 323).

Verifies:
  1. Valid iTRS (Def. 2.2), finiteness, non-collapsingness (hence almost
     non-collapsing), right-linearity of R_3, and full orthogonality (Def. 2.4:
     left-linearity + exhaustive non-overlapping via exact first-order
     unification at all non-variable positions) for both R_3 and R_4.
  2. Cauchy convergence of finite approximations T_{n,m}, W_m, E_m (Def. 2.2)
     via exact integer shortest-differing-position length k (where d = 2^{-k}).
  3. Exact step-by-step verification of:
       - R_3: s_n = f(T_n) -> s_{n+1} (n = 0..25), exact diff depth n + 3 to t_1;
       - R_3: u_0 = f(T_0) -> ... -> u_{N_k} (stages k = 0..12, 91 steps),
              exact redex depth k + 2 and exact diff depth k + 2 to t_2;
       - R_4: finite ground start f(G(d)) ->_w^omega t_1 (stages k = 0..16,
              51 finite rewrite steps), exact diff depth k + j + 1 to t_1;
       - R_4: finite ground start f(G(d)) ->_s^omega t_2 (stages k = 0..12,
              104 finite rewrite steps), exact redex depth and diff depth to t_2.
  4. Exhaustive one-step invariance check of t_1 = f(U) and t_2 = f(E) at every
     position up to depth 20 under all rules of R_4 (hence also R_3), plus
     exact separation d(t_1, t_2) = 2^{-2} at position 1.1 (h != e).

Uses strictly exact integer and symbolic operations (zero floats, zero division,
zero exponentiation).
"""

# ---------------------------------------------------------------------------
# Term representation (finite terms and depth-bounded prefixes with Hole)
# ---------------------------------------------------------------------------
# ('var', name)
# ('fun', sym, (arg1, ..., argn))
# ('hole',)  -- sentinel representing an unexpanded subterm strictly beyond
#               the current finite truncation depth.

def V(name):
    return ('var', name)

def F(sym, *args):
    return ('fun', sym, tuple(args))

HOLE = ('hole',)

ARITIES_R3 = {'f': 1, 'g': 2, 'h': 1, 'c': 1, 'd': 0, 'e': 0}
ARITIES_R4 = {'f': 1, 'g': 2, 'h': 1, 'c': 1, 'd': 0, 'e': 0, 'G': 1}

R3 = [
    ('r1', F('f', F('g', V('x'), V('y'))), F('f', V('y'))),
    ('r2', F('h', F('c', V('x'))), F('h', V('x'))),
    ('r3', F('h', F('d')), F('e')),
]

R4 = R3 + [
    ('r4', F('G', V('x')), F('g', F('h', V('x')), F('G', F('c', V('x'))))),
]

# ---------------------------------------------------------------------------
# 1. Exact iTRS, non-collapsing, right-linearity, and orthogonality checks
# ---------------------------------------------------------------------------

def collect_vars_list(term):
    kind = term[0]
    if kind == 'var':
        return [term[1]]
    if kind == 'fun':
        out = []
        for a in term[2]:
            out.extend(collect_vars_list(a))
        return out
    raise AssertionError('Unexpected hole in rule term')

def check_arities(term, arities):
    kind = term[0]
    if kind == 'var':
        return
    assert kind == 'fun'
    sym, args = term[1], term[2]
    assert sym in arities and len(args) == arities[sym], (sym, len(args))
    for a in args:
        check_arities(a, arities)

def rename_vars(term, suffix):
    if term[0] == 'var':
        return ('var', term[1] + suffix)
    return ('fun', term[1], tuple(rename_vars(a, suffix) for a in term[2]))

def nonvar_positions(term, prefix=()):
    if term[0] == 'var':
        return []
    assert term[0] == 'fun'
    out = [(prefix, term)]
    for idx, a in enumerate(term[2]):
        out.extend(nonvar_positions(a, prefix + (idx + 1,)))
    return out

def apply_subst(term, subst):
    kind = term[0]
    if kind == 'var':
        return subst[term[1]] if term[1] in subst else term
    if kind == 'hole':
        return HOLE
    return ('fun', term[1], tuple(apply_subst(a, subst) for a in term[2]))

def occurs_in(var_name, term):
    if term[0] == 'var':
        return term[1] == var_name
    if term[0] == 'fun':
        return any(occurs_in(var_name, a) for a in term[2])
    return False

def unify(t1, t2):
    """Exact Robinson first-order unification; returns subst dict or None."""
    eqs = [(t1, t2)]
    subst = {}
    while eqs:
        a, b = eqs.pop()
        a = apply_subst(a, subst)
        b = apply_subst(b, subst)
        if a == b:
            continue
        if a[0] == 'var':
            if occurs_in(a[1], b):
                return None
            subst = {k: apply_subst(v, {a[1]: b}) for k, v in subst.items()}
            subst[a[1]] = b
        elif b[0] == 'var':
            if occurs_in(b[1], a):
                return None
            subst = {k: apply_subst(v, {b[1]: a}) for k, v in subst.items()}
            subst[b[1]] = a
        elif a[0] == 'fun' and b[0] == 'fun':
            if a[1] != b[1] or len(a[2]) != len(b[2]):
                return None
            for sa, sb in zip(a[2], b[2]):
                eqs.append((sa, sb))
        else:
            return None
    return subst

def verify_system_hypotheses(name, rules, arities, expect_right_linear):
    assert len(rules) > 0
    for rname, lhs, rhs in rules:
        # Def. 2.2: finite non-variable LHS, valid RHS, Var(r) <= Var(l)
        assert lhs[0] == 'fun', f'{rname}: LHS must be non-variable'
        check_arities(lhs, arities)
        check_arities(rhs, arities)
        lvars = collect_vars_list(lhs)
        rvars = collect_vars_list(rhs)
        assert set(rvars).issubset(set(lvars)), f'{rname}: extra var in RHS'
        # Def. 2.2: non-collapsing (r not in V)
        assert rhs[0] != 'var', f'{rname}: collapsing rule'
        # Def. 2.4: left-linear
        assert len(lvars) == len(set(lvars)), f'{rname}: not left-linear'
        if expect_right_linear:
            assert len(rvars) == len(set(rvars)), f'{rname}: not right-linear'

    # Def. 2.4: non-overlapping (exhaustive unification at all non-var positions)
    for i, (ni, li, _) in enumerate(rules):
        li_ren = rename_vars(li, '_L')
        for pos, sub in nonvar_positions(li_ren):
            for j, (nj, lj, _) in enumerate(rules):
                lj_ren = rename_vars(lj, '_R')
                mgu = unify(sub, lj_ren)
                if mgu is not None:
                    assert pos == () and i == j, (
                        f'{name}: overlap between {ni} at {pos} and {nj}: {mgu}'
                    )
    print(f'[OK] {name}: {len(rules)} rules, valid iTRS, non-collapsing, orthogonal'
          + (', right-linear' if expect_right_linear else ''))

# ---------------------------------------------------------------------------
# 2. Exact matching, rewriting, and shortest differing position length
# ---------------------------------------------------------------------------

def match_pattern(pat, term, env=None):
    """Match finite left-linear pattern pat against term (may contain HOLE).
    Raises AssertionError if matching would inspect a HOLE."""
    if env is None:
        env = {}
    if pat[0] == 'var':
        assert pat[1] not in env, 'Pattern must be left-linear'
        env[pat[1]] = term
        return env
    assert pat[0] == 'fun'
    assert term[0] != 'hole', 'Pattern inspection hit truncation hole'
    if term[0] != 'fun' or term[1] != pat[1] or len(term[2]) != len(pat[2]):
        return None
    for pa, ta in zip(pat[2], term[2]):
        if match_pattern(pa, ta, env) is None:
            return None
    return env

def subterm_at(term, pos):
    cur = term
    for idx in pos:
        assert cur[0] == 'fun' and 1 <= idx <= len(cur[2])
        cur = cur[2][idx - 1]
    return cur

def replace_at(term, pos, new_sub):
    if not pos:
        return new_sub
    assert term[0] == 'fun'
    idx = pos[0]
    args = list(term[2])
    args[idx - 1] = replace_at(args[idx - 1], pos[1:], new_sub)
    return ('fun', term[1], tuple(args))

def rewrite_step(term, rule, pos):
    _, lhs, rhs = rule
    sub = subterm_at(term, pos)
    env = match_pattern(lhs, sub)
    assert env is not None, f'Rule {rule[0]} does not match at {pos}'
    return replace_at(term, pos, apply_subst(rhs, env))

def shortest_diff_len(t1, t2, depth=0, max_depth=None):
    """Exact length of shortest position where t1 and t2 differ, or None if
    identical (up to max_depth if specified). Raises if HOLE is reached before
    finding a difference and max_depth is None."""
    if max_depth is not None and depth > max_depth:
        return None
    if t1[0] == 'hole' or t2[0] == 'hole':
        assert max_depth is not None and depth >= max_depth, (
            f'Unexpected hole at depth {depth} (max_depth={max_depth})'
        )
        return None
    if t1[0] != t2[0]:
        return depth
    if t1[0] == 'var':
        return None if t1[1] == t2[1] else depth
    if t1[1] != t2[1] or len(t1[2]) != len(t2[2]):
        return depth
    best = None
    for a1, a2 in zip(t1[2], t2[2]):
        d = shortest_diff_len(a1, a2, depth + 1, max_depth)
        if d is not None and (best is None or d < best):
            best = d
    return best

def truncate_term(term, max_depth, depth=0):
    if depth >= max_depth:
        return HOLE
    if term[0] != 'fun':
        return term
    return ('fun', term[1], tuple(truncate_term(a, max_depth, depth + 1) for a in term[2]))

# ---------------------------------------------------------------------------
# 3. Exact builders for finite approximations and depth-D prefixes of T_n, U, E
# ---------------------------------------------------------------------------

def c_tower(k, base):
    t = base
    for _ in range(k):
        t = F('c', t)
    return t

def build_T_nm(n, m):
    t = F('d')
    for i in range(m - 1, -1, -1):
        t = F('g', F('h', c_tower(n + i, F('d'))), t)
    return t

def build_W_m(m):
    t = F('d')
    leaf = F('h', c_tower(m, F('d')))
    for _ in range(m):
        t = F('g', leaf, t)
    return t

def build_E_m(m):
    t = F('d')
    for _ in range(m):
        t = F('g', F('e'), t)
    return t

def c_omega_prefix(budget):
    if budget <= 0:
        return HOLE
    return F('c', c_omega_prefix(budget - 1))

def T_n_prefix(n, budget):
    if budget <= 0:
        return HOLE
    left = F('h', truncate_term(c_tower(n, F('d')), budget - 2)) if budget >= 2 else HOLE
    right = T_n_prefix(n + 1, budget - 1)
    return F('g', left, right)

def U_prefix(budget):
    if budget <= 0:
        return HOLE
    left = F('h', c_omega_prefix(budget - 2)) if budget >= 2 else HOLE
    right = U_prefix(budget - 1)
    return F('g', left, right)

def E_prefix(budget):
    if budget <= 0:
        return HOLE
    left = F('e') if budget >= 2 else HOLE
    right = E_prefix(budget - 1)
    return F('g', left, right)

# ---------------------------------------------------------------------------
# 4. Run all verifications
# ---------------------------------------------------------------------------

def verify_cauchy_definitions():
    for m1 in range(1, 10):
        for m2 in range(m1 + 1, 12):
            assert shortest_diff_len(build_T_nm(0, m1), build_T_nm(0, m2)) == m1
            assert shortest_diff_len(build_T_nm(3, m1), build_T_nm(3, m2)) == m1
            assert shortest_diff_len(build_W_m(m1), build_W_m(m2)) == m1
            assert shortest_diff_len(build_E_m(m1), build_E_m(m2)) == m1
    print('[OK] Cauchy convergence of T_{n,m}, W_m, E_m verified: exact diff depth = m_1')

def verify_R3_reductions():
    r1, r2, r3 = R3
    D = 40
    t1_pref = F('f', U_prefix(D - 1))
    t2_pref = F('f', E_prefix(D - 1))

    # Branch 1: s_n = f(T_n) ->_{r1, eps} s_{n+1} for n = 0..25
    for n in range(26):
        sn = F('f', T_n_prefix(n, D - 1))
        # Exact shortest differing position length between s_n and t_1 is n + 3
        diff = shortest_diff_len(sn, t1_pref, 0, D - 2)
        assert diff == n + 3, (n, diff)
        # Verify exact symbol difference at 1 . 1 . 1^{n+1}
        pos_star = (1, 1) + (1,) * (n + 1)
        assert len(pos_star) == n + 3
        assert subterm_at(sn, pos_star)[1] == 'd'
        assert subterm_at(t1_pref, pos_star)[1] == 'c'
        # Apply r1 at root epsilon and verify agreement with s_{n+1} up to D - 2
        sn_next_step = rewrite_step(sn, r1, ())
        sn_next_expected = F('f', T_n_prefix(n + 1, D - 2))
        assert shortest_diff_len(sn_next_step, sn_next_expected, 0, D - 3) is None
    print('[OK] R_3 Branch 1 (s_n -> s_{n+1}, n=0..25): exact diff depth = n + 3 to t_1')

    # Branch 2: strongly convergent reduction u_0 = f(T_0) -> ... ->_s t_2
    # Work with finite truncation budget large enough that no step touches HOLE
    D2 = 35
    cur = F('f', T_n_prefix(0, D2 - 1))
    t2_p2 = F('f', E_prefix(D2 - 1))
    step_count = 0
    for k in range(13):
        pos = (1,) + (2,) * k + (1,)
        assert len(pos) == k + 2
        for r in range(k):
            assert shortest_diff_len(cur, t2_p2, 0, D2 - 2) == k + 2
            cur = rewrite_step(cur, r2, pos)
            step_count += 1
        assert shortest_diff_len(cur, t2_p2, 0, D2 - 2) == k + 2
        cur = rewrite_step(cur, r3, pos)
        step_count += 1
        # After stage k, cur agrees with t_2 up to depth k + 2 (diff depth = k + 3)
        assert shortest_diff_len(cur, t2_p2, 0, D2 - 2) == k + 3
    assert step_count == 91
    print(f'[OK] R_3 Branch 2 ({step_count} steps, stages k=0..12): exact redex & diff depth = k + 2 to t_2')

def verify_R4_finite_start_reductions():
    r1, r2, r3, r4 = R4
    D = 40
    t1_pref = F('f', U_prefix(D - 1))
    t2_pref = F('f', E_prefix(D - 1))

    # Branch 1 in R_4: finite ground term f(G(d)) ->_w^omega t_1 (exact finite terms!)
    cur = F('f', F('G', F('d')))
    steps1 = 0
    for k in range(17):
        assert shortest_diff_len(cur, t1_pref, 0, D - 2) == k + 1
        cur = rewrite_step(cur, r4, (1,) + (2,) * k)
        steps1 += 1
        assert shortest_diff_len(cur, t1_pref, 0, D - 2) == k + 2
        cur = rewrite_step(cur, r4, (1,) + (2,) * (k + 1))
        steps1 += 1
        assert shortest_diff_len(cur, t1_pref, 0, D - 2) == k + 3
        cur = rewrite_step(cur, r1, ())
        steps1 += 1
        assert shortest_diff_len(cur, t1_pref, 0, D - 2) == k + 2
    assert steps1 == 51
    print(f'[OK] R_4 finite-start Branch 1 ({steps1} steps from f(G(d))): exact diff depth k + j + 1 to t_1')

    # Branch 2 in R_4: finite ground term f(G(d)) ->_s^omega t_2 (exact finite terms!)
    cur = F('f', F('G', F('d')))
    steps2 = 0
    for k in range(13):
        pos_g = (1,) + (2,) * k
        pos_h = pos_g + (1,)
        assert len(pos_g) == k + 1 and len(pos_h) == k + 2
        assert shortest_diff_len(cur, t2_pref, 0, D - 2) == k + 1
        cur = rewrite_step(cur, r4, pos_g)
        steps2 += 1
        for _ in range(k):
            assert shortest_diff_len(cur, t2_pref, 0, D - 2) == k + 2
            cur = rewrite_step(cur, r2, pos_h)
            steps2 += 1
        assert shortest_diff_len(cur, t2_pref, 0, D - 2) == k + 2
        cur = rewrite_step(cur, r3, pos_h)
        steps2 += 1
        assert shortest_diff_len(cur, t2_pref, 0, D - 2) == k + 2
    assert steps2 == 104
    print(f'[OK] R_4 finite-start Branch 2 ({steps2} steps from f(G(d))): exact redex & diff depth to t_2')

def all_positions_up_to(term, max_depth, prefix=()):
    if len(prefix) > max_depth or term[0] == 'hole':
        return []
    out = [prefix]
    if term[0] == 'fun' and len(prefix) < max_depth:
        for idx, a in enumerate(term[2]):
            out.extend(all_positions_up_to(a, max_depth, prefix + (idx + 1,)))
    return out

def verify_invariance_and_separation():
    # Max LHS depth across R_4 is 2, so inspecting positions up to depth 20
    # with truncation budget 25 guarantees no pattern match ever touches HOLE.
    check_depth = 20
    budget = 25
    t1 = F('f', U_prefix(budget))
    t2 = F('f', E_prefix(budget))

    # Separation: d(t_1, t_2) = 2^{-2} at position (1, 1)
    assert shortest_diff_len(t1, t2, 0, check_depth) == 2
    assert subterm_at(t1, (1, 1))[1] == 'h'
    assert subterm_at(t2, (1, 1))[1] == 'e'

    # Exhaustive one-step check on t_1 under R_4 (hence also R_3)
    pos_t1 = all_positions_up_to(t1, check_depth)
    t1_matches = 0
    for pos in pos_t1:
        sub = subterm_at(t1, pos)
        for rule in R4:
            if match_pattern(rule[1], sub) is not None:
                t1_matches += 1
                assert (rule[0] == 'r1' and pos == ()) or (
                    rule[0] == 'r2' and len(pos) >= 2 and pos[0] == 1
                    and pos[-1] == 1 and all(x == 2 for x in pos[1:-1])
                ), f'Unexpected redex {rule[0]} at {pos} in t_1'
                reduct = rewrite_step(t1, rule, pos)
                assert shortest_diff_len(reduct, t1, 0, check_depth) is None

    # Exhaustive one-step check on t_2 under R_4 (hence also R_3)
    pos_t2 = all_positions_up_to(t2, check_depth)
    t2_matches = 0
    for pos in pos_t2:
        sub = subterm_at(t2, pos)
        for rule in R4:
            if match_pattern(rule[1], sub) is not None:
                t2_matches += 1
                assert rule[0] == 'r1' and pos == (), (
                    f'Unexpected redex {rule[0]} at {pos} in t_2'
                )
                reduct = rewrite_step(t2, rule, pos)
                assert shortest_diff_len(reduct, t2, 0, check_depth) is None

    assert t1_matches == 20  # 1 root r1 + 19 positions 1.2^k.1 (k=0..18) of depth <= 20
    assert t2_matches == 1   # 1 root r1 only
    print(f'[OK] Invariance verified up to depth {check_depth}: '
          f'{len(pos_t1)} positions in t_1 ({t1_matches} self-loops), '
          f'{len(pos_t2)} positions in t_2 ({t2_matches} self-loop); '
          f'separation d(t_1, t_2) = 2^(-2)')

def main():
    verify_system_hypotheses('R_3', R3, ARITIES_R3, expect_right_linear=True)
    verify_system_hypotheses('R_4', R4, ARITIES_R4, expect_right_linear=False)
    verify_cauchy_definitions()
    verify_R3_reductions()
    verify_R4_finite_start_reductions()
    verify_invariance_and_separation()
    print('ALL CHECKS PASSED')

if __name__ == '__main__':
    main()
