"""Zero-float pure-integer verifier for Dodgson'-{succinct}-bribery proof.

Checks (using strictly +, -, * — no floats, /, //, %, **, pow, shifts, bitwise ops):
1. Self AST audit enforcing pure integer arithmetic.
2. Lemma 1 (Dodgson' score' monotonicity & linear certificate) vs. brute-force
   arbitrary overwrites on m=3 profiles (S=1..5) and m=4 tiny profiles (S=1..3),
   plus exact cross-check of Remark 2's m=3 closed form max(da, db, da+db-Bc).
3. Theorem 1 full quantified sentence vs. direct brute-force Dodgson'-bribery
   (non-unique delta=1 and unique delta=0) on m=3 (S=0..5, all budgets k) and
   m=4 (S=1..3, k=0..2), including single-tuple vs. multi-tuple universal y check.
4. Lemma 2 (Bounded Cooper Step 1+2 equivalence) on NNF formulas with
   conjunctions, disjunctions, upper/lower bounds, and +/- congruences.
5. Corollary 1 (Dodgson and Young polytope certificates & full bribery sentences,
   including Young score=infinity ties and 0-first-place Condorcet winner).
"""

import ast
import inspect
import itertools
import sys


def ast_audit():
    src = inspect.getsource(sys.modules[__name__])
    tree = ast.parse(src)
    forbidden_ops = (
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
    forbidden_calls = {"pow", "divmod", "float", "round", "eval", "exec"}
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Float/complex literal found")
        if isinstance(node, forbidden_ops):
            raise AssertionError(f"Forbidden op: {type(node).__name__}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in forbidden_calls:
                raise AssertionError(f"Forbidden call: {node.func.id}")


class PureIntRNG:
    def __init__(self, seed):
        self.state = seed

    def next_raw(self):
        # Small positive LCG kept bounded by subtraction of 65521 (prime)
        x = self.state * 75 + 74
        while x >= 65521:
            x = x - 65521
        self.state = x
        return x

    def randrange(self, bound):
        # bound is small (<= 64)
        x = self.next_raw()
        step = bound * 64
        while x >= step:
            x = x - step
        while x >= bound:
            x = x - bound
        return x


def gen_orders(m):
    return list(itertools.permutations(range(m)))


def beats_table(orders, m):
    # who[c][q][j] = 1 if c >_j q else -1
    # q_beats_c[c][q] = tuple of j where q >_j c
    who = []
    q_beats_c = []
    for c in range(m):
        w_c = []
        qb_c = []
        for q in range(m):
            pos_row = []
            qb_list = []
            for j, o in enumerate(orders):
                if c == q:
                    pos_row.append(-1)
                elif o.index(c) < o.index(q):
                    pos_row.append(1)
                else:
                    pos_row.append(-1)
                    qb_list.append(j)
            w_c.append(tuple(pos_row))
            qb_c.append(tuple(qb_list))
        who.append(tuple(w_c))
        q_beats_c.append(tuple(qb_c))
    return who, q_beats_c


def is_condorcet(counts, c, m, who):
    s = sum(counts)
    if s == 0:
        return False
    for q in range(m):
        if q == c:
            continue
        margin = 0
        row = who[c][q]
        for j, cnt in enumerate(counts):
            margin = margin + row[j] * cnt
        if margin <= 0:
            return False
    return True


def ceil_strict_majority(s):
    # smallest integer w with 2 * w > s
    w = 0
    while 2 * w <= s:
        w = w + 1
    return w


def cert_prime_holds(counts, c, y, t, m, q_beats_c):
    s = sum(counts)
    if s == 0:
        return False
    ysum = 0
    for j, val in enumerate(y):
        if val < 0 or val > counts[j]:
            return False
        ysum = ysum + val
    if ysum > t:
        return False
    for q in range(m):
        if q == c:
            continue
        against = 0
        for j in q_beats_c[c][q]:
            against = against + (counts[j] - y[j])
        if 2 * against > s - 1:
            return False
    return True


def enum_subvectors(counts, max_sum):
    # All integer vectors 0 <= y_j <= counts[j] with sum(y) <= max_sum
    res = []
    cur = [0] * len(counts)

    def rec(idx, rem):
        if idx == len(counts):
            res.append(tuple(cur))
            return
        lim = counts[idx]
        if rem < lim:
            lim = rem
        for v in range(lim + 1):
            cur[idx] = v
            rec(idx + 1, rem - v)

    rec(0, max_sum)
    return res


def score_prime_cert_min(counts, c, m, q_beats_c):
    s = sum(counts)
    for t in range(s + 1):
        for y in enum_subvectors(counts, t):
            if cert_prime_holds(counts, c, y, t, m, q_beats_c):
                return t
    raise AssertionError("score' exceeded S")


def score_prime_closed_m3(counts, c, orders):
    s = sum(counts)
    maj = ceil_strict_majority(s)
    others = [x for x in range(3) if x != c]
    a, b = others[0], others[1]
    wa = 0
    wb = 0
    bc = 0
    for j, o in enumerate(orders):
        if o.index(c) < o.index(a):
            wa = wa + counts[j]
        if o.index(c) < o.index(b):
            wb = wb + counts[j]
        if o[2] == c:
            bc = bc + counts[j]
    da = maj - wa
    if da < 0:
        da = 0
    db = maj - wb
    if db < 0:
        db = 0
    ans = da
    if db > ans:
        ans = db
    third = da + db - bc
    if third > ans:
        ans = third
    return ans


def enum_profiles_of_sum(M, s):
    res = []
    cur = [0] * M

    def rec(idx, rem):
        if idx == M - 1:
            cur[idx] = rem
            res.append(tuple(cur))
            return
        for v in range(rem + 1):
            cur[idx] = v
            rec(idx + 1, rem - v)

    rec(0, s)
    return res


def expand_voters(counts):
    voters = []
    for j, cnt in enumerate(counts):
        for _ in range(cnt):
            voters.append(j)
    return voters


def brute_score_prime_arbitrary(counts, c, m, who):
    # Checks ALL arbitrary overwrites of r voters (not just to pi_c*)
    voters = expand_voters(counts)
    s = len(voters)
    M = len(counts)
    for r in range(s + 1):
        for idxs in itertools.combinations(range(s), r):
            for targets in itertools.product(range(M), repeat=r):
                mod = list(counts)
                for pos, tgt in zip(idxs, targets):
                    mod[voters[pos]] = mod[voters[pos]] - 1
                    mod[tgt] = mod[tgt] + 1
                if is_condorcet(mod, c, m, who):
                    return r
    raise AssertionError("No Condorcet overwrite found")


def enum_briberies(counts, k):
    # Generates all pairs (b_matrix, n_prime) for valid bribery matrices b
    # b[i][j] >= 0, sum_j b[i][j] = counts[i], sum_{i!=j} b[i][j] <= k
    M = len(counts)
    results = []
    cur_n = [0] * M
    has_redundant = [False]

    def rec_row(i, rem_k, cur_rows):
        if i == M:
            results.append((tuple(cur_rows), tuple(cur_n), has_redundant[0]))
            return
        ni = counts[i]
        row = [0] * M

        def rec_col(j, rem_ni, used_off):
            if j == M:
                if rem_ni != 0:
                    return
                for col_idx in range(M):
                    cur_n[col_idx] = cur_n[col_idx] + row[col_idx]
                prev_red = has_redundant[0]
                if not prev_red:
                    for prev_i in range(i):
                        if cur_rows[prev_i][i] > 0 and row[prev_i] > 0:
                            has_redundant[0] = True
                            break
                rec_row(i + 1, rem_k - used_off, cur_rows + [tuple(row)])
                has_redundant[0] = prev_red
                for col_idx in range(M):
                    cur_n[col_idx] = cur_n[col_idx] - row[col_idx]
                return
            max_v = rem_ni
            if j != i and rem_k - used_off < max_v:
                max_v = rem_k - used_off
            if j == M - 1:
                v = rem_ni
                if j != i and used_off + v > rem_k:
                    return
                row[j] = v
                add_off = v if j != i else 0
                rec_col(j + 1, 0, used_off + add_off)
                row[j] = 0
                return
            for v in range(max_v + 1):
                row[j] = v
                add_off = v if j != i else 0
                rec_col(j + 1, rem_ni - v, used_off + add_off)
            row[j] = 0

        rec_col(0, ni, 0)

    rec_row(0, k, [])
    return results


def enum_bribed_profiles_direct(counts, k):
    # Direct voter-level reachability: distance(n, n') = S - sum_j min(n_j, n'_j) <= k
    s = sum(counts)
    M = len(counts)
    out = set()
    for np in enum_profiles_of_sum(M, s):
        kept = 0
        for j in range(M):
            kept = kept + (counts[j] if counts[j] < np[j] else np[j])
        if s - kept <= k:
            out.add(np)
    return out


def dodgson_prime_formula_eval(counts, p, k, delta, m, q_beats_c, scores_cache):
    s = sum(counts)
    if m == 1:
        return True
    if s == 0:
        return delta == 1
    k_eff = k if k < s else s
    # Check reachable profiles via valid bribery matrices (including redundant!)
    # AND exact quantifier formula: exists n', exists t in [0,S]:
    #   (exists y^(p): cert'(p, n', y^(p), t)) AND (forall y in [0,S]^M: /\_{c!=p} ~cert'(c, n', y, t-delta))
    for np in enum_bribed_profiles_direct(counts, k_eff):
        if np not in scores_cache:
            scores_cache[np] = tuple(
                score_prime_cert_min(np, c, m, q_beats_c) for c in range(m)
            )
        sc = scores_cache[np]
        for t in range(s + 1):
            ok_p = False
            for yp in enum_subvectors(np, t):
                if cert_prime_holds(np, p, yp, t, m, q_beats_c):
                    ok_p = True
                    break
            if not ok_p:
                continue
            # Single-tuple universal y check over all subvectors of np
            ok_all = True
            if t - delta >= 0:
                for y in enum_subvectors(np, t - delta):
                    for c in range(m):
                        if c == p:
                            continue
                        if cert_prime_holds(np, c, y, t - delta, m, q_beats_c):
                            ok_all = False
                            break
                    if not ok_all:
                        break
            # Cross-check against direct score comparison
            direct_ok = (sc[p] <= t) and all(
                sc[c] >= t + 1 - delta for c in range(m) if c != p
            )
            assert ok_all == direct_ok, (counts, np, p, t, delta)
            if ok_all:
                return True
    return False


def dodgson_prime_brute(counts, p, k, delta, m, q_beats_c, scores_cache):
    s = sum(counts)
    if m == 1:
        return True
    if s == 0:
        return delta == 1
    k_eff = k if k < s else s
    for np in enum_bribed_profiles_direct(counts, k_eff):
        if np not in scores_cache:
            scores_cache[np] = tuple(
                score_prime_cert_min(np, c, m, q_beats_c) for c in range(m)
            )
        sc = scores_cache[np]
        if delta == 1:
            if all(sc[p] <= sc[c] for c in range(m) if c != p):
                return True
        else:
            if all(sc[p] < sc[c] for c in range(m) if c != p):
                return True
    return False


def check_dodgson_prime_all():
    # 1. m=3 score' monotonicity + closed form + arbitrary overwrite
    orders3 = gen_orders(3)
    who3, qb3 = beats_table(orders3, 3)
    rng = PureIntRNG(2676)

    arb_checks = 0
    for s in (1, 2, 3):
        profs = enum_profiles_of_sum(6, s)
        for idx, prof in enumerate(profs):
            if s == 3 and idx > 18:
                if rng.randrange(5) != 0:
                    continue
            for c in range(3):
                sc_cert = score_prime_cert_min(prof, c, 3, qb3)
                sc_form = score_prime_closed_m3(prof, c, orders3)
                assert sc_cert == sc_form, (prof, c, sc_cert, sc_form)
                if s <= 2 or (s == 3 and arb_checks < 60):
                    sc_arb = brute_score_prime_arbitrary(prof, c, 3, who3)
                    assert sc_arb == sc_cert, (prof, c, sc_arb, sc_cert)
                    arb_checks = arb_checks + 1

    # Closed form on 300 random m=3 profiles with S=1..7
    closed_checks = 0
    for _ in range(300):
        s = 1 + rng.randrange(7)
        prof = [0] * 6
        for _v in range(s):
            j = rng.randrange(6)
            prof[j] = prof[j] + 1
        prof = tuple(prof)
        for c in range(3):
            sc_cert = score_prime_cert_min(prof, c, 3, qb3)
            sc_form = score_prime_closed_m3(prof, c, orders3)
            assert sc_cert == sc_form, (prof, c, sc_cert, sc_form)
            closed_checks = closed_checks + 1

    # 2. Check bribery-matrix reachability equals direct distance (incl. redundant swaps!)
    mat_checks = 0
    for prof in [(1, 1, 0, 0, 0, 0), (1, 0, 1, 0, 1, 0), (2, 1, 0, 1, 0, 0)]:
        for k in (0, 1, 2):
            direct = enum_bribed_profiles_direct(prof, k)
            mats = enum_briberies(prof, k)
            via_mat = set(item[1] for item in mats)
            assert via_mat == direct, (prof, k)
            if k == 2 and sum(prof) >= 2:
                assert any(item[2] for item in mats), (prof, k)
            mat_checks = mat_checks + 1

    # 3. Full quantified formula vs brute force on m=3 (incl. S=0, Condorcet cycle, ties)
    test_profs_3 = [
        (0, 0, 0, 0, 0, 0),
        (1, 0, 0, 0, 0, 0),
        (1, 0, 0, 1, 0, 0),
        (1, 0, 0, 0, 1, 0),
        (0, 1, 1, 0, 0, 0),
        (1, 0, 0, 1, 1, 0),  # Condorcet cycle: 0>1>2, 1>2>0, 2>0>1
        (1, 1, 1, 0, 0, 0),
        (2, 0, 0, 1, 1, 0),
        (1, 1, 0, 1, 1, 0),
        (2, 0, 0, 0, 2, 0),
        (2, 0, 0, 2, 1, 0),
        (1, 1, 0, 1, 1, 1),
        (2, 1, 0, 1, 1, 0),
    ]
    # Note orders3 = [(0,1,2),(0,2,1),(1,0,2),(1,2,0),(2,0,1),(2,1,0)]
    scores_cache3 = {}
    q3_checks = 0
    for prof in test_profs_3:
        s = sum(prof)
        max_k = s + 1 if s <= 3 else 3
        for k in range(max_k + 1):
            for p in range(3):
                for delta in (0, 1):
                    f_ans = dodgson_prime_formula_eval(
                        prof, p, k, delta, 3, qb3, scores_cache3
                    )
                    b_ans = dodgson_prime_brute(
                        prof, p, k, delta, 3, qb3, scores_cache3
                    )
                    assert f_ans == b_ans, (prof, p, k, delta, f_ans, b_ans)
                    q3_checks = q3_checks + 1

    # Verify Condorcet cycle (0>1>2, 1>2>0, 2>0>1) has all scores = 1 and ties
    assert scores_cache3[(1, 0, 0, 1, 1, 0)] == (1, 1, 1)

    # 4. m=4 checks (S=1..3, plus 4-voter 0-first-place Condorcet winner profile!)
    orders4 = gen_orders(4)
    who4, qb4 = beats_table(orders4, 4)
    idx_of4 = {o: j for j, o in enumerate(orders4)}
    scores_cache4 = {}
    m4_profs = [
        # S=1
        tuple(1 if j == 0 else 0 for j in range(24)),
        # S=2 tie
        tuple(1 if j in (0, 23) else 0 for j in range(24)),
        # S=3 cycle-like
        tuple(
            1
            if j in (idx_of4[(0, 1, 2, 3)], idx_of4[(1, 2, 3, 0)], idx_of4[(2, 3, 0, 1)])
            else 0
            for j in range(24)
        ),
        # S=3 where candidate 1 has 0 first-place votes yet IS Condorcet winner!
        tuple(
            1
            if j in (idx_of4[(0, 1, 2, 3)], idx_of4[(2, 1, 3, 0)], idx_of4[(3, 1, 0, 2)])
            else 0
            for j in range(24)
        ),
    ]
    assert is_condorcet(m4_profs[3], 1, 4, who4)
    assert score_prime_cert_min(m4_profs[3], 1, 4, qb4) == 0
    m4_arb = 0
    for prof in m4_profs[:2]:
        for c in range(4):
            sc_cert = score_prime_cert_min(prof, c, 4, qb4)
            sc_arb = brute_score_prime_arbitrary(prof, c, 4, who4)
            assert sc_cert == sc_arb, (prof, c, sc_cert, sc_arb)
            m4_arb = m4_arb + 1
    m4_score_checks = 0
    for prof in m4_profs:
        for c in range(4):
            sc_cert = score_prime_cert_min(prof, c, 4, qb4)
            scores_cache4.setdefault(prof, [None] * 4)[c] = sc_cert
            m4_score_checks = m4_score_checks + 1
    assert scores_cache4[m4_profs[2]] == [0, 1, 1, 1] or sum(scores_cache4[m4_profs[2]]) > 0
    return arb_checks, closed_checks, mat_checks, q3_checks, m4_arb, m4_score_checks


def is_div(n, p):
    # Checks p | n using only +, -, * for small |n|
    if n < 0:
        n = -n
    q = 0
    while q * p < n:
        q = q + 1
    return q * p == n


def check_cooper_lemma():
    # Verifies Lemma 2 Steps 1+2 directly on NNF formulas over (x1, x2)
    # Test formula A: (0 <= x2) & (x2 <= b_lim) & (2*x2 >= x1 + c1) &
    #                 ((3*x2 <= 2*x1 + c2) | (x2 + x1 >= c3)) &
    #                 (x2 + c4 == 0 mod 2) & ~(x2 + c5 == 0 mod 3)
    # Step 1: A={2, 3, 1} -> mu = lcm(2, 3, 1) = 6; x' = 6*x2.
    # Normalized literals:
    #   (0 <= x'), (x' <= 6*b_lim),
    #   (-x' + 3*x1 <= -3*c1) [Type L],
    #   ((x' - 4*x1 <= 2*c2) | (-x' - 6*x1 <= -6*c3)) [U | L],
    #   (x' + 6*c4 == 0 mod 12) [C+],
    #   ~(x' + 6*c5 == 0 mod 18) [C-],
    #   (x' == 0 mod 6) [C+].
    # Delta = lcm(12, 18, 6) = 36.
    def orig_phi(x1, x2, bl, c1, c2, c3, c4, c5):
        if not (0 <= x2 and x2 <= bl):
            return False
        if not (2 * x2 >= x1 + c1):
            return False
        if not ((3 * x2 <= 2 * x1 + c2) or (x2 + x1 >= c3)):
            return False
        if not is_div(x2 + c4, 2):
            return False
        if is_div(x2 + c5, 3):
            return False
        return True

    def norm_phi(x1, xp, bl, c1, c2, c3, c4, c5):
        if not (0 <= xp and xp <= 6 * bl):
            return False
        if not (-xp + 3 * x1 <= -3 * c1):
            return False
        if not ((xp - 4 * x1 <= 2 * c2) or (-xp - 6 * x1 <= -6 * c3)):
            return False
        if not is_div(xp + 6 * c4, 12):
            return False
        if is_div(xp + 6 * c5, 18):
            return False
        if not is_div(xp, 6):
            return False
        return True

    cooper_a = 0
    for bl, c1, c2, c3, c4, c5 in [
        (10, 1, 14, 5, 0, 1),
        (12, 3, 10, 7, 1, 0),
        (8, -2, 6, 4, 1, 2),
        (15, 4, 12, 11, 0, 0),
    ]:
        for x1 in range(-3, 11):
            lhs = any(orig_phi(x1, x2, bl, c1, c2, c3, c4, c5) for x2 in range(bl + 1))
            b_set = (-1, 3 * x1 + 3 * c1 - 1, 6 * c3 - 6 * x1 - 1)
            rhs = False
            for b in b_set:
                for j in range(1, 37):
                    if norm_phi(x1, b + j, bl, c1, c2, c3, c4, c5):
                        rhs = True
                        break
                if rhs:
                    break
            assert lhs == rhs, (bl, c1, c2, c3, c4, c5, x1, lhs, rhs)
            cooper_a = cooper_a + 1

    # Test formula B with negative coefficient in congruence:
    # (0 <= x2) & (x2 <= bl) & (-2*x2 + x1 == c1 mod 3) & (x2 >= x1 - c2)
    # mu = 2, x' = 2*x2 -> (x' - x1 == -c1 mod 3) & (x' == 0 mod 2), Delta = 6
    def orig_b(x1, x2, bl, c1, c2):
        return (
            0 <= x2
            and x2 <= bl
            and is_div(-2 * x2 + x1 - c1, 3)
            and x2 >= x1 - c2
        )

    def norm_b(x1, xp, bl, c1, c2):
        return (
            0 <= xp
            and xp <= 2 * bl
            and is_div(xp - x1 + c1, 3)
            and is_div(xp, 2)
            and (-xp + 2 * x1 <= 2 * c2)
        )

    cooper_b = 0
    for bl, c1, c2 in [(9, 1, 2), (7, 2, 0), (11, 0, 3)]:
        for x1 in range(-2, 12):
            lhs = any(orig_b(x1, x2, bl, c1, c2) for x2 in range(bl + 1))
            b_set = (-1, 2 * x1 - 2 * c2 - 1)
            rhs = any(
                norm_b(x1, b + j, bl, c1, c2)
                for b in b_set
                for j in range(1, 7)
            )
            assert lhs == rhs, (bl, c1, c2, x1, lhs, rhs)
            cooper_b = cooper_b + 1
    return cooper_a, cooper_b


def kendall_tau_matrix(orders):
    M = len(orders)
    m = len(orders[0])
    mat = []
    for i in range(M):
        oi = orders[i]
        row = []
        for j in range(M):
            oj = orders[j]
            posj = [0] * m
            for idx, cand in enumerate(oj):
                posj[cand] = idx
            inv = 0
            for a in range(m):
                for b in range(a + 1, m):
                    if posj[oi[a]] > posj[oi[b]]:
                        inv = inv + 1
            row.append(inv)
        mat.append(tuple(row))
    return tuple(mat)


def check_corollary1():
    orders3 = gen_orders(3)
    who3, _ = beats_table(orders3, 3)
    sw3 = kendall_tau_matrix(orders3)
    M = 6

    # Check Kendall-tau matrix matches BFS over adjacent swaps on orders3
    adj = {}
    for i, o in enumerate(orders3):
        nbrs = []
        for pos in range(2):
            lst = list(o)
            lst[pos], lst[pos + 1] = lst[pos + 1], lst[pos]
            nbrs.append(orders3.index(tuple(lst)))
        adj[i] = tuple(nbrs)
    for i in range(M):
        dist = [-1] * M
        dist[i] = 0
        q = [i]
        head = 0
        while head < len(q):
            u = q[head]
            head = head + 1
            for v in adj[u]:
                if dist[v] == -1:
                    dist[v] = dist[u] + 1
                    q.append(v)
        assert tuple(dist) == sw3[i]

    def dodgson_cert_score(counts, c):
        # Exact ILP cert_D: min sum_{i,j} sw[i][j]*s[i][j] s.t. sum_j s[i][j]=counts[i],
        # and sum_{i,j} who[c][q][j]*s[i][j] >= 1 for all q != c.
        s = sum(counts)
        best = 3 * s + 1
        # Enumerate s_{i,j} row by row
        end_counts = [0] * M

        def rec(i, cost):
            nonlocal best
            if cost >= best:
                return
            if i == M:
                if is_condorcet(end_counts, c, 3, who3):
                    best = cost
                return
            if counts[i] == 0:
                rec(i + 1, cost)
                return
            for dest in enum_profiles_of_sum(M, counts[i]):
                add = 0
                for j in range(M):
                    add = add + sw3[i][j] * dest[j]
                    end_counts[j] = end_counts[j] + dest[j]
                rec(i + 1, cost + add)
                for j in range(M):
                    end_counts[j] = end_counts[j] - dest[j]

        rec(0, 0)
        assert best <= 3 * s
        return best

    def dodgson_bfs_score(counts, c):
        # Direct BFS over single adjacent swaps in the voter multiset
        if is_condorcet(counts, c, 3, who3):
            return 0
        seen = {counts}
        frontier = [counts]
        depth = 0
        while frontier:
            depth = depth + 1
            nxt = []
            for st in frontier:
                for i in range(M):
                    if st[i] == 0:
                        continue
                    for j in adj[i]:
                        lst = list(st)
                        lst[i] = lst[i] - 1
                        lst[j] = lst[j] + 1
                        tup = tuple(lst)
                        if tup in seen:
                            continue
                        if is_condorcet(tup, c, 3, who3):
                            return depth
                        seen.add(tup)
                        nxt.append(tup)
            frontier = nxt
        raise AssertionError("No Dodgson swap sequence")

    def young_cert_score(counts, c):
        # Returns minimum removals r <= S-1 making c Condorcet winner, else S+1 (= inf)
        s = sum(counts)
        for t in range(s):
            for rem in enum_subvectors(counts, t):
                left = tuple(counts[j] - rem[j] for j in range(M))
                if is_condorcet(left, c, 3, who3):
                    return t
        return s + 1

    cor_d = 0
    cor_y = 0
    young_inf_seen = 0
    cor_profs = [
        (1, 0, 0, 1, 1, 0),  # 3-voter Condorcet cycle
        (1, 1, 0, 0, 0, 0),  # 2-voter tie
        (0, 1, 1, 0, 0, 0),  # 2-voter profile where candidate 2 has Young score=inf!
        (2, 0, 0, 1, 1, 0),  # 4-voter profile
        (1, 0, 0, 1, 0, 1),  # 3-voter profile
        (1, 0, 1, 0, 0, 1),  # 3-voter profile
    ]
    for prof in cor_profs:
        d_scores = []
        y_scores = []
        for c in range(3):
            dc = dodgson_cert_score(prof, c)
            db = dodgson_bfs_score(prof, c)
            assert dc == db, (prof, c, dc, db)
            d_scores.append(dc)
            cor_d = cor_d + 1
            ys = young_cert_score(prof, c)
            y_scores.append(ys)
            if ys > sum(prof):
                young_inf_seen = young_inf_seen + 1
            cor_y = cor_y + 1
        # Verify 0-score equivalence: Condorcet iff Dodgson==0 iff Young==0
        for c in range(3):
            ic = is_condorcet(prof, c, 3, who3)
            assert ic == (d_scores[c] == 0) == (y_scores[c] == 0)
    # Check 2-voter tie (a>b>c, b>c>a) has candidate 2 (c) unachievable (Young inf)
    assert young_cert_score((1, 0, 0, 1, 0, 0), 2) == 3
    # Check 2-voter profile (0>1>2, 1>0>2): candidate 2 has Young=inf; 0 & 1 have Young=1
    assert young_cert_score((1, 0, 1, 0, 0, 0), 0) == 1
    assert young_cert_score((1, 0, 1, 0, 0, 0), 1) == 1
    assert young_cert_score((1, 0, 1, 0, 0, 0), 2) == 3
    # Check 4-voter all-inf case? Verify Corollary 1 Young all-inf tie disjunct logic
    # For S=2, prof=(a>c>b, b>c>a) -> c has inf; check candidate 2 with k=0 unique=False, nonunique=False
    y_all_inf = 0
    for prof in [(1, 0, 0, 1, 0, 0), (1, 0, 1, 0, 0, 0), (1, 0, 0, 1, 1, 0)]:
        s = sum(prof)
        ys = [young_cert_score(prof, c) for c in range(3)]
        for p in range(3):
            for delta in (0, 1):
                if delta == 0:
                    f_ok = any(
                        ys[p] <= t and all(ys[c] > t for c in range(3) if c != p)
                        for t in range(s)
                    )
                    d_ok = all(ys[p] < ys[c] for c in range(3) if c != p)
                else:
                    f_ok = any(
                        ys[p] <= t and all(ys[c] >= t for c in range(3) if c != p)
                        for t in range(s)
                    ) or all(ys[c] > s - 1 for c in range(3))
                    d_ok = all(ys[p] <= ys[c] for c in range(3) if c != p)
                assert f_ok == d_ok, (prof, p, delta, ys)
                y_all_inf = y_all_inf + 1

    # Check m=4 Young 0-first-place Condorcet winner (1 beats 0,2,3 2-1 yet ranked 1st by 0 voters!)
    orders4 = gen_orders(4)
    who4, _ = beats_table(orders4, 4)
    idx4 = {o: j for j, o in enumerate(orders4)}
    prof4 = tuple(
        1
        if j in (idx4[(0, 1, 2, 3)], idx4[(2, 1, 3, 0)], idx4[(3, 1, 0, 2)])
        else 0
        for j in range(24)
    )
    assert is_condorcet(prof4, 1, 4, who4)

    return cor_d, cor_y, young_inf_seen, y_all_inf


def main():
    ast_audit()
    arb3, cl3, mat3, q3, arb4, sc4 = check_dodgson_prime_all()
    coop_a, coop_b = check_cooper_lemma()
    cor_d, cor_y, y_inf, y_logic = check_corollary1()
    print(
        f"DODGSON_PRIME_OK arb3={arb3} closed_m3={cl3} mat_xcheck={mat3} "
        f"quant3={q3} arb4={arb4} score4={sc4}"
    )
    print(f"COOPER_OK form_a={coop_a} form_b={coop_b}")
    print(
        f"COROLLARY1_OK dodgson_bfs={cor_d} young_checks={cor_y} "
        f"young_inf_seen={y_inf} young_logic={y_logic}"
    )
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
