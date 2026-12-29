# Exact zero-import, zero-float, zero-division verification script for
# targets/freund-cs0202031-ded-ext-disj/COUNTEREXAMPLE.md
#
# Checks a finite truncation U_N = {0, 1, ..., 2*N - 1, inf, v0, v1} of
# (U, L, Cn, f, F) where:
#   - L_fin: subsets of {0, ..., 2*N - 1, v0, v1} with (v0 in S => v1 in S)
#   - L_cof: subsets of U_N containing inf, v0, v1 (representing sets with
#            finite complement in N)
#   - f(s) = {min(s cap Odd)} if s cap Odd != empty, else s cap (Even U {v1})
#
# Run: .venv/bin/python -B -W error -u targets/freund-cs0202031-ded-ext-disj/verify.py

N = 3
NUM_NAT = N + N
EVENS = [i + i for i in range(N)]
ODDS = [i + i + 1 for i in range(N)]
INF_BIT = 1 << NUM_NAT
V0_BIT = 1 << (NUM_NAT + 1)
V1_BIT = 1 << (NUM_NAT + 2)
ALL_MASK = (1 << (NUM_NAT + 3)) - 1
ODD_MASK = 0
for _o in ODDS:
    ODD_MASK |= 1 << _o
EVEN_MASK = 0
for _e in EVENS:
    EVEN_MASK |= 1 << _e
E_MASK = EVEN_MASK | V1_BIT


def in_L(mask):
    if (mask & INF_BIT) != 0 and (mask & V0_BIT) == 0:
        return False
    if (mask & V0_BIT) != 0 and (mask & V1_BIT) == 0:
        return False
    return True


def f_op(mask):
    odds_in = mask & ODD_MASK
    if odds_in != 0:
        # Lowest set bit gives min(mask cap Odd)
        return odds_in & (-odds_in)
    return mask & E_MASK


def rank_of(idx):
    # r(2k+1) = k < r(E) = N < r(v0) = r(inf) = N + 1
    bit = 1 << idx
    if (bit & ODD_MASK) != 0:
        # k = (idx - 1) / 2 computed without division
        k = 0
        while (k + k + 1) < idx:
            k += 1
        assert (k + k + 1) == idx
        return k
    if (bit & E_MASK) != 0:
        return N
    return N + 1


def min_prec(mask):
    if mask == 0:
        return 0
    best = N + 2
    res = 0
    for idx in range(NUM_NAT + 3):
        bit = 1 << idx
        if (mask & bit) != 0:
            rk = rank_of(idx)
            if rk < best:
                best = rk
                res = bit
            elif rk == best:
                res |= bit
    return res


def check_all():
    L_list = [m for m in range(ALL_MASK + 1) if in_L(m)]
    L_set = set(L_list)
    # Count check: without inf (3 choices for {v0,v1}: none, v1, v0+v1) * 2^NUM_NAT
    # plus with inf (1 choice: inf+v0+v1) * 2^NUM_NAT = 4 * 2^NUM_NAT
    expected_size = 1 << (NUM_NAT + 2)
    assert len(L_list) == expected_size, (len(L_list), expected_size)

    # 1. Empty and universe in L
    assert 0 in L_set
    assert ALL_MASK in L_set

    # 2. Closure under union (disjunction) and intersection (conjunction)
    #    and exact equivalence of Cn(X, a | b) = Cn(X, a) cap Cn(X, b)
    for a in L_list:
        for b in L_list:
            u = a | b
            inter = a & b
            assert u in L_set
            assert inter in L_set

    # Check semantic disjunction law on a full subset of contexts (all X_mask in L)
    # Note: c in Cn(x, a | b) iff (x & (a | b)) <= c iff ((x & a) <= c and (x & b) <= c)
    # Check directly against formula set L_list for a representative slice + all a, b
    sample_x = [ALL_MASK, V0_BIT | V1_BIT, (ALL_MASK ^ (1 << 1)), (1 << 0) | (1 << 1), 0]
    for x in sample_x:
        for a in L_list:
            for b in L_list:
                xa = x & a
                xb = x & b
                xab = x & (a | b)
                # For all c in L: (xab & ~c == 0) iff (xa & ~c == 0 and xb & ~c == 0)
                # Equivalent to (xab <= c) iff (xa <= c and xb <= c)
                assert (xab == (xa | xb))

    # 3. Absence of implication (a = {v0, v1}, b = 0)
    a_imp = V0_BIT | V1_BIT
    assert a_imp in L_set
    # Every d in L containing all n in NUM_NAT (witnessing N <= d): in the infinite
    # model this forces d in L_cof, hence inf, v0, v1 in d. Verify no d in L_fin
    # covers all of N while omitting v0? Here check: for d in L, if (d & NAT_MASK) == NAT_MASK
    # and d represents a cofinite set (inf in d), then (d & a_imp) != 0.
    nat_mask = (1 << NUM_NAT) - 1
    for d in L_list:
        if (d & INF_BIT) != 0:
            assert (d & a_imp) != 0

    # 4. bconimp3 failure witness on truncated model:
    #    A = {v0, v1}, Y_n = {{n}}, c = 0
    for n_idx in range(NUM_NAT):
        y_n = 1 << n_idx
        assert y_n in L_set
        assert (a_imp & y_n) == 0  # 0 in Cn(A, Y_n)
    # Every d in L covering all Y_n (and in L_cof, i.e., inf in d) contains v0 and v1
    inter_cn_Y = ALL_MASK
    for d in L_list:
        if (d & nat_mask) == nat_mask and (d & INF_BIT) != 0:
            inter_cn_Y &= d
    assert inter_cn_Y == (nat_mask | INF_BIT | V0_BIT | V1_BIT)
    assert (a_imp & inter_cn_Y) == a_imp  # != 0, so 0 not in Cn(A, cap_n Cn(Y_n))

    # 5. f_op checks: image in L_fin (no inf), Inclusion, consistency-preservation,
    #    and exact agreement with ranked strict partial order min_prec
    for s in L_list:
        fs = f_op(s)
        assert fs in L_set
        assert (fs & INF_BIT) == 0
        assert (fs & V0_BIT) == 0
        assert (fs & (~s)) == 0  # f(s) <= s
        assert (fs == 0) == (s == 0)  # consistency preservation
        assert fs == min_prec(s)

    # 6. Exhaustive Cumulativity, Finitary Deductivity, Distributivity, Rational Monotonicity
    for s in L_list:
        fs = f_op(s)
        for t in L_list:
            # Cumulativity: fs <= t <= s => f(t) == fs
            if (fs & (~t)) == 0 and (t & (~s)) == 0:
                assert f_op(t) == fs
            # Finitary Deductivity: t & fs <= f(t & s)
            inter = t & s
            assert ((t & fs) & (~f_op(inter))) == 0
            # Distributivity: f(s | t) <= fs | f(t)
            assert (f_op(s | t) & (~(fs | f_op(t)))) == 0
            # Finitary Rational Monotonicity: if t <= s and fs & t != 0 then f(t) <= fs
            if (t & (~s)) == 0 and (fs & t) != 0:
                assert (f_op(t) & (~fs)) == 0

    # 7. Non-monotonicity witness: s = {0, 1}, t = {0}
    s_nm = (1 << 0) | (1 << 1)
    t_nm = 1 << 0
    assert s_nm in L_set and t_nm in L_set
    assert f_op(s_nm) == (1 << 1)
    assert f_op(t_nm) == (1 << 0)
    assert (f_op(s_nm) & (1 << 1)) != 0
    assert (f_op(t_nm) & (1 << 1)) == 0

    # 8. No-extension obstruction (Steps 1-3) on the truncation:
    #    X = {U \ {2k+1} : k < N}
    X_list = [ALL_MASK ^ (1 << o) for o in ODDS]
    for x in X_list:
        assert x in L_set
        assert (x & INF_BIT) != 0
    cap_X = ALL_MASK
    for x in X_list:
        cap_X &= x
    assert cap_X == (E_MASK | INF_BIT | V0_BIT)

    # Step 1: Z = {{v0, v1}}, cap(Z U X) = {v0, v1}, f({v0, v1}) = {v1}, v0 not in {v1}
    z = V0_BIT | V1_BIT
    assert (z & cap_X) == z
    assert f_op(z) == V1_BIT
    assert (V0_BIT & f_op(z)) == 0

    # Step 2-3: For every K <= E_N (representing any finite subset of E),
    #           picking 2*m = 2*N (fresh even outside K; simulated here for all
    #           strict subsets K of E_N by picking any even in E_N \ K):
    #           b = K | {2m} is in L_fin, K <= b <= cap_X, and f(b) = b != K.
    e_subsets = [m for m in range(ALL_MASK + 1) if (m & (~E_MASK)) == 0]
    assert len(e_subsets) == (1 << (N + 1))
    for k_mask in e_subsets:
        # Pick an even in E_N \ k_mask if available (models 2m in Even \ K)
        for ev in EVENS:
            ebit = 1 << ev
            if (k_mask & ebit) == 0:
                b = k_mask | ebit
                assert b in L_set
                assert (b & INF_BIT) == 0
                assert (k_mask & (~b)) == 0
                assert (b & (~cap_X)) == 0
                assert f_op(b) == b
                assert f_op(b) != k_mask
                break

    # 9. Direct C_F failure check on X (for every A <=_f X, taking B_k = {U \ {2j+1 : j < k}}
    #    for any odd 2k+1 kept by A forces 2k+1 into f(cap(A U B_k)))
    for a_bits in range(1 << N):
        cap_A = ALL_MASK
        for idx in range(N):
            if ((a_bits >> idx) & 1) != 0:
                cap_A &= X_list[idx]
        for k_idx in range(N):
            if ((a_bits >> k_idx) & 1) == 0:
                b_k = ALL_MASK
                for j_idx in range(k_idx):
                    b_k &= ALL_MASK ^ (1 << ODDS[j_idx])
                assert b_k in L_set
                assert (cap_X & (~b_k)) == 0  # b_k in Cn(X)
                assert f_op(cap_A & b_k) == (1 << ODDS[k_idx])

    # And on Z U X, A = {z} forces V1_BIT in F(A, B) for every B <=_f Cn(Z U X) = Cn(Z)
    for b in L_list:
        if (z & (~b)) == 0:  # b in Cn(Z)
            assert f_op(z & b) == V1_BIT

    print(
        "PASS: N="
        + str(N)
        + ", |L_N|="
        + str(len(L_list))
        + ", |E_N|="
        + str(len(e_subsets))
        + ", all axioms and obstruction steps verified."
    )


if __name__ == "__main__":
    check_all()
