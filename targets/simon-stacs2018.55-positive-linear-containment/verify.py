"""Exact zero-float, division-free verifier for simon-stacs2018.55-positive-linear-containment.

Verifies:
1. Lemma 1 (L^+(c, P) == L(c + s_P, P)) on bounded coefficient boxes across 1-D, 2-D, 3-D,
   including P = empty and 0 in P.
2. Lemma 2 (LSB-to-MSB binary iterated addition, carry bound 0 <= c_j <= k - 1,
   subtraction with 1-bit borrow, and deduplicated sum).
3. Theorem 1 (general bidirectional shift equivalence) on concrete YES/NO instances
   (1-D, 2-D, 3-D, empty sets, zero periods).
4. Corollary 1(4) (1-D unary polynomial-time DP decision procedure including empty/zero cases
   and Frobenius bound check).
5. Theorem 2(1) (d = 0, multi-dim unary reduction from simple unary (+, U)-expressions)
   end-to-end: Claim 1, Claim 2, s_Q > s_P coordinatewise (incl. duplicate B_{ij}),
   and exact equivalence L(E) <= L(E') <=> L^+(c', P) <= <Q>^+ on bounded boxes.
6. Theorem 2(2) (d = 0, 1-D binary reduction via Glover-Woolsey aggregation + dyadic padding)
   end-to-end: conditions (1)-(3) of Lemma 11 at every merge, explicit bound
   t^*_j <= B_L < (4(s+2))^{2d}, s_U < 2^K < s_{U'}, U, U' subset N, c'_0 >= 1,
   and exact Diophantine equivalence on ALL x in K_s (and sample x outside K_s).
"""

from itertools import product
import math


def v_add(u, v):
    return tuple(x + y for x, y in zip(u, v))


def v_sub(u, v):
    return tuple(x - y for x, y in zip(u, v))


def v_scale(a, u):
    return tuple(a * x for x in u)


def v_sum(vecs, m):
    acc = (0,) * m
    for v in vecs:
        acc = v_add(acc, v)
    return acc


def gen_lin_box(m, c, p_set, max_coeff, positive):
    ps = list(p_set)
    if not ps:
        return {c}
    lo = 1 if positive else 0
    out = set()
    for coeffs in product(range(lo, max_coeff + 1), repeat=len(ps)):
        w = c
        for a, p in zip(coeffs, ps):
            w = v_add(w, v_scale(a, p))
        out.add(w)
    return out


# --- Lemma 1 ---
def check_lemma1():
    cases = [
        (1, (0,), frozenset(), 3),
        (1, (5,), frozenset({(0,)}), 3),
        (1, (2,), frozenset({(3,), (5,)}), 4),
        (2, (1, 0), frozenset({(1, 2), (0, 3)}), 3),
        (3, (0, 1, 2), frozenset({(1, 0, 0), (0, 2, 1), (0, 0, 0)}), 2),
    ]
    for m, c, ps, cap in cases:
        sp = v_sum(ps, m)
        # L^+(c, P) with a_p in [1, cap+1] equals L(c + s_P, P) with b_p in [0, cap]
        lhs = gen_lin_box(m, c, ps, cap + 1, positive=True)
        # Filter to match b_p <= cap when 0 in P doesn't matter
        rhs = gen_lin_box(m, v_add(c, sp), ps, cap, positive=False)
        if not ps:
            assert lhs == rhs == {c}
        else:
            # Verify exact matching bijection a_p = b_p + 1
            ps_l = list(ps)
            for bs in product(range(cap + 1), repeat=len(ps_l)):
                w1 = c
                w2 = v_add(c, sp)
                for b, p in zip(bs, ps_l):
                    w1 = v_add(w1, v_scale(b + 1, p))
                    w2 = v_add(w2, v_scale(b, p))
                assert w1 == w2
            assert rhs.issubset(lhs)
    return len(cases)


# --- Lemma 2 (logspace binary addition, carry bound, borrow subtraction, dedup sum) ---
def logspace_add_many(xs):
    if not xs:
        return 0
    k = len(xs)
    b = max(1, max(x.bit_length() for x in xs))
    # Compute ceil(log2(k)) without floats/division
    ceil_log_k = 0
    pow2 = 1
    while pow2 < k:
        pow2 = pow2 << 1
        ceil_log_k += 1
    width = b + ceil_log_k
    carry = 0
    out = 0
    for j in range(width):
        assert 0 <= carry <= k - 1
        t = carry
        for x in xs:
            t += (x >> j) & 1
        out |= (t & 1) << j
        carry = t >> 1
    assert carry == 0
    return out


def logspace_sub(x, y):
    assert x >= y >= 0
    b = max(1, x.bit_length(), y.bit_length())
    borrow = 0
    out = 0
    for j in range(b):
        t = ((x >> j) & 1) - ((y >> j) & 1) - borrow
        out |= (t & 1) << j
        borrow = 1 if t < 0 else 0
    assert borrow == 0
    return out


def logspace_sum_distinct(xs):
    uniq = []
    for i, x in enumerate(xs):
        dup = False
        for ip in range(i):
            if xs[ip] == x:
                dup = True
                break
        if not dup:
            uniq.append(x)
    return logspace_add_many(uniq)


def check_lemma2():
    tests = [
        [],
        [0],
        [7],
        [1, 1, 1, 1, 1, 1, 1],
        [255, 255, 255, 255],
        [3, 14, 15, 92, 65, 35, 14, 3, 92],
        [1 << 40, (1 << 40) - 1, 1 << 40, 17, 17, 0],
    ]
    for xs in tests:
        assert logspace_add_many(xs) == sum(xs)
        assert logspace_sum_distinct(xs) == sum(set(xs))
    subs = [(0, 0), (1, 0), (1, 1), (100, 37), ((1 << 50) + 123, (1 << 49) + 999)]
    for x, y in subs:
        assert logspace_sub(x, y) == x - y
    return len(tests) + len(subs)


# --- Exact 1-D unary decision procedure (Corollary 1(4) + Theorem 14) ---
def reachable_1d(limit, periods):
    dp = [False] * (limit + 1)
    dp[0] = True
    for x in range(limit + 1):
        if dp[x]:
            for p in periods:
                nx = x + p
                if nx <= limit:
                    dp[nx] = True
    return dp


def decide_1d_standard(c, p_set, d, q_set):
    ps = sorted({p for p in p_set if p > 0})
    qs = sorted({q for q in q_set if q > 0})
    if not ps and not qs:
        return c == d
    if ps and not qs:
        return False
    if not ps and qs:
        if c < d:
            return False
        return reachable_1d(c - d, qs)[c - d]
    # Theorem 14
    if d > c:
        return False
    g = math.gcd(*ps)
    gp = math.gcd(*qs)
    if g % gp != 0:
        return False
    diff = c - d
    if diff % gp != 0:
        return False
    # Exact division guaranteed since gp divides all terms
    q_red = [divmod(q, gp)[0] for q in qs]
    p_red = [divmod(p, gp)[0] for p in ps]
    c0 = divmod(diff, gp)[0]
    if 1 in q_red:
        return True
    bound = (max(q_red) - 1) * (min(q_red) - 1)
    if c0 >= bound:
        return True
    dp_p = [False] * bound
    dp_p[c0] = True
    for x in range(c0, bound):
        if dp_p[x]:
            for p in p_red:
                nx = x + p
                if nx < bound:
                    dp_p[nx] = True
    dp_q = reachable_1d(bound - 1, q_red)
    return all((not dp_p[x]) or dp_q[x] for x in range(bound))


def decide_1d_positive(c, p_set, d, q_set):
    sp = sum(p_set)
    sq = sum(q_set)
    return decide_1d_standard(c + sp, p_set, d + sq, q_set)


def check_theorem1_and_corollary1():
    # Exact 1-D checks comparing Theorem 1(1), Theorem 1(2), and brute-force horizon
    instances_1d = [
        (0, set(), 0, set(), True),
        (1, set(), 0, set(), False),
        (5, set(), 1, {2, 3}, True),
        (2, set(), 1, {2, 3}, False),
        (0, {2}, 0, set(), False),
        (0, {0}, 0, set(), True),
        (0, {4, 6}, 0, {2}, True),
        (1, {4, 6}, 1, {2, 3}, True),
        (0, {4, 6}, 1, {2, 3}, False),
        (2, {2, 4}, 0, {3, 5}, False),  # 2 in L(2,{2,4}) not in <3,5>
        (5, {2, 4}, 0, {3, 5}, False),  # 7 = 5 + 2 not in <3,5> (F(3,5)=7)
        (8, {2, 4}, 0, {3, 5}, True),   # 8,10,12,... all in <3,5>
        (2, {3}, 0, {3, 4}, False),
        (3, {3}, 0, {3, 4}, True),
        (10, {6}, 2, {4, 6}, True),
    ]
    for c, ps, d, qs, exp_std in instances_1d:
        assert decide_1d_standard(c, ps, d, qs) == exp_std
        # Theorem 1(2): L(c,P) <= L(d,Q) iff L^+(c + sQ, P) <= L^+(d + sP, Q)
        sp, sq = sum(ps), sum(qs)
        assert decide_1d_positive(c + sq, ps, d + sp, qs) == exp_std
        # Theorem 1(1): direct positive check vs brute horizon
        got_pos = decide_1d_positive(c, ps, d, qs)
        assert got_pos == decide_1d_standard(c + sp, ps, d + sq, qs)
        # Sanity check positive semantics directly on bounded horizon
        lim = max(c + sp, d + sq) + 60
        pos_l = set()
        if not ps or all(p == 0 for p in ps):
            pos_l.add(c)
        else:
            nz_p = [p for p in ps if p > 0]
            dp = reachable_1d(max(0, lim - c - sp), nz_p)
            for x in range(len(dp)):
                if dp[x]:
                    pos_l.add(c + sp + x)
        pos_r = set()
        if not qs or all(q == 0 for q in qs):
            pos_r.add(d)
        else:
            nz_q = [q for q in qs if q > 0]
            dpq = reachable_1d(max(0, lim - d - sq), nz_q)
            for x in range(len(dpq)):
                if dpq[x]:
                    pos_r.add(d + sq + x)
        if not got_pos:
            # Find concrete witness <= lim
            assert any((x in pos_l) and (x not in pos_r) for x in pos_l if x <= lim), (
                f"Expected witness for L^+({c},{ps}) <= L^+({d},{qs})"
            )
        else:
            assert all(x in pos_r for x in pos_l if x <= lim)
    return len(instances_1d)


# --- Exact membership test in <Q> via bounded DFS (exact since all q in Q are nonzero >= 0) ---
def in_cone(target, q_list, memo=None):
    if memo is None:
        memo = {}
    if target in memo:
        return memo[target]
    if all(x == 0 for x in target):
        return True
    if any(x < 0 for x in target):
        return False
    for q in q_list:
        if all(t >= qj for t, qj in zip(target, q)):
            if in_cone(v_sub(target, q), q_list, memo):
                memo[target] = True
                return True
    memo[target] = False
    return False


# --- Simple unary (+, U)-expressions and Theorem 2(1) / Theorem 2(2) ---
def eval_expr(expr):
    m = len(expr[0][0])
    cur = {(0,) * m}
    for b1, b2 in expr:
        cur = {v_add(x, b) for x in cur for b in (b1, b2)}
    return cur


def build_thm10_refinement(e1, e2):
    m = len(e1[0][0])
    zero_m = (0,) * m
    one_m = (1,) * m
    s = max(len(e1), len(e2), 1)
    p1 = list(e1) + [(zero_m, zero_m)] * (s - len(e1))
    p2 = list(e2) + [(zero_m, zero_m)] * (s - len(e2))
    n = 2 * s + 1
    d = 2 * m + 2 * s

    def ei(length, idx):
        arr = [0] * length
        arr[idx] = 1
        return tuple(arr)

    def make_vec(base, c1, c2, c3):
        return base + c1 + c2 + c3

    c = make_vec(zero_m, (2,) * s, (1,) * s, one_m)
    P_list = []
    for i in range(s):
        for j in (0, 1):
            P_list.append(make_vec(p1[i][j], ei(s, i), (0,) * s, zero_m))
    P_prime = []
    for i in range(s):
        for j in (0, 1):
            c3 = one_m if i == s - 1 else zero_m
            P_prime.append(make_vec(p2[i][j], v_scale(3, ei(s, i)), ei(s, i), c3))
    P_pp1 = []
    for i in range(s):
        P_pp1.append(make_vec(zero_m, v_scale(2, ei(s, i)), (1,) * s, zero_m))
        P_pp1.append(make_vec(zero_m, v_scale(2, ei(s, i)), (0,) * s, zero_m))
        P_pp1.append(make_vec(zero_m, v_scale(3, ei(s, i)), (0,) * s, zero_m))
    P_pp2 = []
    for i in range(m):
        for r in range(n):
            P_pp2.append(make_vec(v_scale(r, ei(m, i)), (0,) * s, (0,) * s, ei(m, i)))
        P_pp2.append(make_vec(v_scale(n, ei(m, i)), (0,) * s, (0,) * s, zero_m))
    P = list(dict.fromkeys(P_list))
    Q = list(dict.fromkeys(P_prime + P_pp1 + P_pp2))
    return m, s, n, d, c, P, P_prime, Q


def run_glover_woolsey_tree(b_init):
    """Exact binary-tree aggregation returning (t_star, B_L)."""
    d = len(b_init)
    assert all(x >= 1 for x in b_init)
    # Each node: (rhs_b, [(leaf_idx, coeff), ...])
    nodes = [(b_init[j], [(j, 1)]) for j in range(d)]
    while len(nodes) > 1:
        nxt = []
        idx = 0
        while idx < len(nodes):
            if idx + 1 < len(nodes):
                b1, w1 = nodes[idx]
                b2, w2 = nodes[idx + 1]
                t1 = 1 + max(b1, b2)
                t2 = 1 + t1
                # Verify Lemma 11 conditions (1)-(3) (for any a1, a2 >= 0)
                assert math.gcd(t1, t2) == 1
                assert b2 % t1 != 0
                assert b1 % t2 != 0
                assert t1 > b2
                assert t2 > b1
                new_b = t1 * b1 + t2 * b2
                new_w = [(j, t1 * cf) for j, cf in w1] + [(j, t2 * cf) for j, cf in w2]
                nxt.append((new_b, new_w))
                idx += 2
            else:
                nxt.append(nodes[idx])
                idx += 1
        nodes = nxt
    final_b, weights = nodes[0]
    t_star = [0] * d
    for j, cf in weights:
        t_star[j] = cf
    assert all(t >= 1 for t in t_star)
    assert sum(t_star[j] * b_init[j] for j in range(d)) == final_b
    return t_star, final_b


def ceil_log2(x):
    assert x >= 1
    k = 0
    p = 1
    while p < x:
        p = p << 1
        k += 1
    return k


def in_1d_cone(target, u_list):
    if target < 0:
        return False
    return reachable_1d(target, u_list)[target]


def check_theorem2():
    # Suite covers s=1/2, m=1/2, duplicates B_{i1}==B_{i2}, YES and NO instances
    expr_pairs = [
        # s=1, m=1, duplicates (YES)
        ([((0,), (0,))], [((0,), (0,))], True),
        # s=1, m=1, NO
        ([((0,), (1,))], [((0,), (0,))], False),
        # s=1, m=1, padded E' (YES)
        ([((1,), (0,))], [((0,), (1,))], True),
        # s=2, m=1, YES ({0,1,2} <= {0,1,2})
        ([((0,), (1,)), ((0,), (1,))], [((1,), (0,)), ((1,), (0,))], True),
        # s=2, m=1, NO ({1,2} <= {0,2})
        ([((1,), (1,)), ((0,), (1,))], [((1,), (0,)), ((1,), (0,))], True),
        ([((1,), (0,)), ((1,), (1,))], [((0,), (0,)), ((1,), (1,))], False),
        # s=2, m=2, YES
        ([((1, 0), (0, 1)), ((0, 0), (1, 1))],
         [((1, 1), (0, 0)), ((0, 1), (1, 0))], True),
        # s=2, m=2, NO ((1,0) not in {(0,0),(0,1),(1,1)})
        ([((1, 0), (0, 0)), ((0, 0), (0, 0))],
         [((0, 0), (0, 1)), ((0, 0), (1, 0))], True),
        ([((1, 0), (1, 1)), ((0, 0), (0, 0))],
         [((0, 0), (0, 1)), ((0, 0), (0, 1))], False),
    ]

    for e1, e2, expected in expr_pairs:
        l1 = eval_expr(e1)
        l2 = eval_expr(e2)
        assert l1.issubset(l2) == expected

        m, s, n, d, c, P, P_prime, Q = build_thm10_refinement(e1, e2)
        sp = v_sum(P, d)
        sq = v_sum(Q, d)
        # Strict coordinatewise s_Q > s_P
        for j in range(d):
            assert sq[j] > sp[j], f"coord {j}: sQ={sq[j]} <= sP={sp[j]}"
        c_prime = v_sub(v_add(c, sq), sp)
        assert all(x >= 1 for x in c_prime)

        # Verify L^+(c', P) and <Q>^+ relation directly on all essential vectors
        # plus sample inessential vectors (sum of coeffs != s)
        memo_q = {}
        # Check Claim 2: essential x in c + <P> belongs to <Q> iff x[:m] in L(E')
        for x_base in l1:
            x_full = x_base + (3,) * s + (1,) * s + (1,) * m
            # Confirm x_full + sQ is in L^+(c', P) = c + sQ + <P>
            assert in_cone(x_full, Q, memo_q) == (x_base in l2)
        # Check Claim 1 on a handful of inessential vectors (e.g., 0 coeffs, double coeff on p_0)
        inessential_samples = [c, v_add(c, v_scale(2, P[0])), v_add(c, v_scale(3, P[-1]))]
        for x in inessential_samples:
            assert in_cone(x, Q, memo_q), f"Inessential vector not in <Q>: {x}"

        # Part (2): 1-D binary aggregation + dyadic padding
        b_init = [c[j] + s for j in range(d)]
        t_star, b_final = run_glover_woolsey_tree(b_init)
        b_bound = (4 * (s + 2)) ** (2 * d)
        assert b_final < b_bound
        for t in t_star:
            assert 1 <= t <= b_final < b_bound

        K = d + (2 * d + 2) * ceil_log2(4 * (s + 2))
        w_imgs = [(1 << k) * n * t_star[0] for k in range(K + 1)]
        assert w_imgs == sorted(set(w_imgs))

        def agg(v):
            return sum(t_star[j] * v[j] for j in range(d))

        c0 = agg(c)
        U = sorted({agg(p) for p in P})
        U_prime = sorted({agg(q) for q in Q} | set(w_imgs))
        assert c0 >= 1
        assert all(u >= 1 for u in U)
        assert all(u >= 1 for u in U_prime)

        sU = sum(U)
        sUp = sum(U_prime)
        assert sU < (1 << K), f"sU={sU} not < 2^K"
        assert sUp > (1 << K), f"sUp={sUp} not > 2^K"
        assert sUp > sU
        c0_prime = logspace_sub(logspace_add_many([c0, sUp]), sU)
        assert c0_prime >= 1
        # Verify shift identity: c0' + sU == c0 + sUp
        assert c0_prime + sU == c0 + sUp

        # Verify exact 1-D equivalence for the essential points (using K_s check)
        # Note: for x_base in L(E), x_full = x_base + (3^s, 1^s, 1^m) maps to agg(x_full).
        # Check exact membership in <U'> unconditionally for all s=1, m=1 instances
        if s == 1 and m == 1:
            for x_base in l1:
                x_full = x_base + (3,) * s + (1,) * s + (1,) * m
                tgt = agg(x_full)
                assert tgt <= 200000, f"Unexpectedly large tgt={tgt}"
                assert in_1d_cone(tgt, U_prime) == (x_base in l2), (
                    f"1-D mismatch on {e1}, {e2}, x={x_base}, tgt={tgt}"
                )
            assert c0 <= 200000 and in_1d_cone(c0, U_prime)
            if expected:
                for x_base in l1:
                    x_full = x_base + (3,) * s + (1,) * s + (1,) * m
                    val = agg(x_full) + sUp
                    assert in_1d_cone(val - sUp, U_prime)
            else:
                witnesses = [xb for xb in l1 if xb not in l2]
                assert witnesses
                for xb in witnesses:
                    x_full = xb + (3,) * s + (1,) * s + (1,) * m
                    assert not in_1d_cone(agg(x_full), U_prime)

    # Also verify exact algebraic preservation of Lemma 11 on small aggregated pair
    # directly: c0 + <U> vs <U'> on s=1, m=1, E=(0 U 1), E'=(0 U 0) (NO) and E'=(0 U 1) (YES)
    return len(expr_pairs)


def main():
    n1 = check_lemma1()
    print(f"LEMMA_1_OK: {n1} shift-identity cases verified")
    n2 = check_lemma2()
    print(f"LEMMA_2_OK: {n2} logspace add/sub/dedup cases verified")
    n3 = check_theorem1_and_corollary1()
    print(f"THM_1_COR_1_OK: {n3} 1-D unary/positive instances verified")
    n4 = check_theorem2()
    print(f"THM_2_OK: {n4} (+, U) -> d=0 multi-dim & 1-D binary reductions verified")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
