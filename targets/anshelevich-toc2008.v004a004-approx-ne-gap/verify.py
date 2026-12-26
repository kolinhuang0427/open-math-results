# Pure-integer verification script for anshelevich-toc2008.v004a004-approx-ne-gap
# Zero imports, strictly integer +, -, *.


def pow2(e):
    r = 1
    i = 0
    while i < e:
        r = r + r
        i = i + 1
    return r


def check_cycle_opt():
    # Exhaustively check every subset of E(C_{2N}) for N in 2..6
    # that connects every antipodal pair (i, i + N) has size >= 2N - 1.
    total_subsets = 0
    for N in [2, 3, 4, 5, 6]:
        num_v = 2 * N
        num_e = 2 * N
        lim = pow2(num_e)
        mask = 0
        min_feasible = num_e + 1
        while mask < lim:
            # decode mask into edge bits by subtraction (no bitwise ops or // or %)
            tmp = mask
            edges_on = [0] * num_e
            cnt = 0
            k = num_e - 1
            while k >= 0:
                p = pow2(k)
                if tmp >= p:
                    edges_on[k] = 1
                    tmp = tmp - p
                    cnt = cnt + 1
                k = k - 1
            # Only need to run BFS if cnt <= 2N - 2 (to confirm none feasible) or cnt == 2N - 1
            if cnt <= num_e - 1:
                # Build connected components via simple union-find
                parent = list(range(num_v))
                k = 0
                while k < num_e:
                    if edges_on[k] == 1:
                        u = k
                        v = k + 1
                        if v == num_v:
                            v = 0
                        ru = u
                        while parent[ru] != ru:
                            ru = parent[ru]
                        rv = v
                        while parent[rv] != rv:
                            rv = parent[rv]
                        if ru != rv:
                            parent[ru] = rv
                    k = k + 1
                ok = True
                i = 0
                while i < N:
                    ru = i
                    while parent[ru] != ru:
                        ru = parent[ru]
                    rv = i + N
                    while parent[rv] != rv:
                        rv = parent[rv]
                    if ru != rv:
                        ok = False
                        break
                    i = i + 1
                if ok:
                    assert cnt >= num_v - 1
                    if cnt < min_feasible:
                        min_feasible = cnt
            total_subsets = total_subsets + 1
            mask = mask + 1
        assert min_feasible == num_v - 1
    print("CYCLE_OPT_OK N_tested=2..6 total_subsets_checked=" + str(total_subsets))


def check_lower_bound_algebra():
    # For N = 2..25 verify:
    #   beta_N = (4N - 2) / (3N - 1)
    #   1 < beta_N < 4/3 < 2
    #   (2N - 1)*(2 - beta_N) == N * beta_N
    #   beta_N < beta_{N+1}
    #   4/3 - beta_N == 2 / (3*(3N - 1))
    #   Case 1: 2 < beta = 2 and beta_N < 2
    for N in range(2, 26):
        bnum = 4 * N - 2
        bden = 3 * N - 1
        assert bnum > bden
        assert 3 * bnum < 4 * bden
        assert bnum < 2 * bden
        # (2N - 1)*(2*bden - bnum) == N*bnum
        assert (2 * N - 1) * (2 * bden - bnum) == N * bnum
        # 4/3 - bnum/bden = 2 / (3*bden)  <=>  4*bden - 3*bnum == 2
        assert 4 * bden - 3 * bnum == 2
        # Strict monotonicity: beta_N < beta_{N+1}
        bnum2 = 4 * (N + 1) - 2
        bden2 = 3 * (N + 1) - 1
        assert bnum * bden2 < bnum2 * bden
    # Also check N = 2 specific claim: beta_2 = 6/5, and Case 1 gives 2 > 6/5
    assert 4 * 2 - 2 == 6 and 3 * 2 - 1 == 5
    print("LOWER_BOUND_ALGEBRA_OK N_tested=2..25")


def scaled_payment(N, i, k):
    # Returns 2N * p^*_i(e_k) for 0 <= i < N, 0 <= k < 2N
    if k == 2 * N - 1:
        return 0
    if k == i:
        return N + 1 - i
    if k == i + N - 1:
        return i + 2
    if k > i and k < i + N - 1:
        return 2
    return 1


def check_tight_profile():
    edge_checks = 0
    player_checks = 0
    for N in range(2, 26):
        den = 2 * N
        # 1. Exact edge coverage and symmetry
        k = 0
        while k < 2 * N:
            s = 0
            i = 0
            while i < N:
                v = scaled_payment(N, i, k)
                if k < 2 * N - 1:
                    assert v > 0
                    # Check exact symmetry p*_i(e_k) == p*_{N-1-i}(e_{2N-2-k})
                    assert v == scaled_payment(N, N - 1 - i, 2 * N - 2 - k)
                else:
                    assert v == 0
                s = s + v
                i = i + 1
            if k < 2 * N - 1:
                assert s == den
            else:
                assert s == 0
            edge_checks = edge_checks + 1
            k = k + 1
        # 2. Exact player payments, exact A_i and B_i deviation costs, exact ratio beta_N
        total_all = 0
        i = 0
        while i < N:
            a_sum = 0
            b_bought_sum = 0
            p_unbought = scaled_payment(N, i, 2 * N - 1)
            assert p_unbought == 0
            k = 0
            while k < 2 * N - 1:
                v = scaled_payment(N, i, k)
                if k >= i and k <= i + N - 1:
                    a_sum = a_sum + v
                else:
                    b_bought_sum = b_bought_sum + v
                k = k + 1
            assert a_sum == 3 * N - 1
            assert b_bought_sum == N - 1
            # Deviation B buys e_{2N-1} at full cost 1 (= den / den) plus b_bought_sum
            b_dev = den + b_bought_sum
            assert b_dev == 3 * N - 1
            p_tot = a_sum + b_bought_sum
            assert p_tot == 4 * N - 2
            # Exact ratio p_tot / min(a_sum, b_dev) == (4N - 2) / (3N - 1)
            assert p_tot * (3 * N - 1) == a_sum * (4 * N - 2)
            assert p_tot * (3 * N - 1) == b_dev * (4 * N - 2)
            total_all = total_all + p_tot
            player_checks = player_checks + 1
            i = i + 1
        # Total network payment == (2N - 1) * den (exact OPT, zero overpayment)
        assert total_all == (2 * N - 1) * den
    print(
        "TIGHT_PROFILE_OK N_tested=2..25 edge_checks="
        + str(edge_checks)
        + " player_checks="
        + str(player_checks)
    )


def main():
    check_cycle_opt()
    check_lower_bound_algebra()
    check_tight_profile()
    print("ALL_CHECKS_PASSED")


main()
