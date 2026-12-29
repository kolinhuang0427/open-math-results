#!/usr/bin/env python3
"""Exact-arithmetic (zero-float) verification for targets/bredereck-1604.06302-nddcc-npc.

Checks:
  1. Exhaustive equivalence between Partition and both #DDCC reductions
     (primary |tau(i)|=2 reduction and strengthened constant-tau reduction)
     on all positive-integer multisets summing to 2B <= 12 (n <= 6) plus
     targeted edge cases (n=1, a_i > B, a_i = B, duplicates, larger YES/NO).
  2. Exact equivalence between brute-force #DDCC definition (arXiv:1604.06302v3
     L1138-1146) and the Lemma lem:nDDCC-poly DP recurrence (L1151-1173),
     including deterministic general non-uniform instances.
  3. Structural invariants (1)-(3) for both reductions (constant tau, strictly
     positive distinct input tuples, pairwise-distinct T, strict box separation,
     reachability within budget s, bounds in {0..r}^2).
  4. Forward/backward witness mappings and corrupted-certificate rejections.
"""

import itertools


def solve_partition_bruteforce(a):
    total = sum(a)
    assert total % 2 == 0 and total > 0 and all(x > 0 for x in a)
    B = total // 2
    n = len(a)
    for mask in range(1, (1 << n) - 1):
        s = 0
        for i in range(n):
            if (mask >> i) & 1:
                s += a[i]
        if s == B:
            return [i for i in range(n) if (mask >> i) & 1]
    return None


def solve_partition_dp(a):
    total = sum(a)
    assert total % 2 == 0 and total > 0 and all(x > 0 for x in a)
    B = total // 2
    dp = {0: []}
    for i, x in enumerate(a):
        new_dp = dict(dp)
        for val, idxs in dp.items():
            nv = val + x
            if nv <= B and nv not in new_dp:
                new_dp[nv] = idxs + [i]
        dp = new_dp
    if B in dp:
        J = dp[B]
        assert 0 < len(J) < len(a)
        assert sum(a[i] for i in J) == B
        return J
    return None


def reduce_primary(a):
    total = sum(a)
    assert total % 2 == 0 and total > 0 and all(x > 0 for x in a)
    B = total // 2
    sigma = [(0, 0) for _ in a]
    tau = [[(x, 0), (0, x)] for x in a]
    s = B
    r = max(a)
    return sigma, s, r, tau


def reduce_strengthened(a):
    total = sum(a)
    assert total % 2 == 0 and total > 0 and all(x > 0 for x in a)
    B = total // 2
    n = len(a)
    if any(x > B for x in a):
        # Fixed trivial NO instance satisfying (1)-(3):
        # T={(1,1)} is reachable from (1,1) within budget s=1, positive, distinct.
        return [(1, 1)], 1, 2, [[(1, 1)]]
    sigma = [(2 * B * (i + 1), 2 * B * (i + 1)) for i in range(n)]
    T = []
    for i, x in enumerate(a):
        base = 2 * B * (i + 1)
        T.append((base + x, base))
        T.append((base, base + x))
    tau = [list(T) for _ in range(n)]
    s = B
    r = 2 * B * n + B
    return sigma, s, r, tau


def verify_nddcc_certificate(sigma, s, r, tau, sigma_prime):
    n = len(sigma)
    if len(sigma_prime) != n:
        return False, "length mismatch"
    if len(tau) != n or s <= 0:
        return False, "invalid instance"
    sum_c = 0
    sum_d = 0
    for i in range(n):
        c, d = sigma[i]
        cp, dp = sigma_prime[i]
        if c < 0 or d < 0:
            return False, "negative input tuple"
        if not (0 <= cp <= r and 0 <= dp <= r):
            return False, "output coordinate out of [0, r]"
        if cp < c or dp < d:
            return False, "coordinate decreased"
        if (cp, dp) not in tau[i]:
            return False, "tuple not in tau(i)"
        sum_c += cp - c
        sum_d += dp - d
    if sum_c != s or sum_d != s:
        return False, "sum mismatch"
    return True, "ok"


def solve_nddcc_bruteforce(sigma, s, r, tau):
    n = len(sigma)
    for choice in itertools.product(*tau):
        ok, _ = verify_nddcc_certificate(sigma, s, r, tau, list(choice))
        if ok:
            return list(choice)
    return None


def solve_nddcc_dp(sigma, s, r, tau):
    """Exact implementation of Lemma lem:nDDCC-poly (arXiv:1604.06302v3:1151-1173)."""
    n = len(sigma)
    assert n >= 1 and s >= 1
    # Store backpointer to reconstruct a witness when solvable.
    prev = {}
    c1, d1 = sigma[0]
    for cp, dp in tau[0]:
        dc = cp - c1
        dd = dp - d1
        if 0 <= dc <= s and 0 <= dd <= s and 0 <= cp <= r and 0 <= dp <= r:
            prev[(dc, dd)] = [(cp, dp)]
    for i in range(1, n):
        ci, di = sigma[i]
        cur = {}
        allowed = []
        for cp, dp in tau[i]:
            dc = cp - ci
            dd = dp - di
            if 0 <= dc <= s and 0 <= dd <= s and 0 <= cp <= r and 0 <= dp <= r:
                allowed.append((dc, dd, cp, dp))
        for (j_prev, l_prev), wit in prev.items():
            for dc, dd, cp, dp in allowed:
                jn = j_prev + dc
                ln = l_prev + dd
                if jn <= s and ln <= s and (jn, ln) not in cur:
                    cur[(jn, ln)] = wit + [(cp, dp)]
        prev = cur
    return prev.get((s, s), None)


def check_primary_invariants(a, sigma, s, r, tau):
    n = len(a)
    assert len(sigma) == n and len(tau) == n
    assert s > 0 and r >= 0
    for i in range(n):
        c, d = sigma[i]
        assert c >= 0 and d >= 0
        assert len(tau[i]) == 2
        assert len(set(tau[i])) == 2
        for x, y in tau[i]:
            assert 0 <= x <= r and 0 <= y <= r


def check_strengthened_invariants(a, sigma, s, r, tau):
    n = len(sigma)
    assert n >= 1 and len(tau) == n and s > 0 and r >= 0
    # (1) Constant tau
    T = tau[0]
    for i in range(n):
        assert tau[i] == T
    # (2) Strictly positive pairwise-distinct input tuples
    assert len(set(sigma)) == n
    for c, d in sigma:
        assert c > 0 and d > 0
        assert 0 <= c <= r and 0 <= d <= r
    # (3) Pairwise-distinct T in {0..r}^2, each reachable from some (c_i, d_i) within budget s
    assert len(set(T)) == len(T)
    for x, y in T:
        assert 0 <= x <= r and 0 <= y <= r
        assert any(c <= x <= c + s and d <= y <= d + s for c, d in sigma)
    # Non-trivial branch: verify strict box separation and exact size 2n
    B = sum(a) // 2
    if all(x <= B for x in a):
        assert n == len(a) and len(T) == 2 * n
        for i in range(n):
            lo = 2 * B * (i + 1)
            hi = lo + B
            hits = [(x, y) for (x, y) in T if lo <= x <= hi and lo <= y <= hi]
            assert set(hits) == {(lo + a[i], lo), (lo, lo + a[i])}
            for j in range(i + 1, n):
                lo_j = 2 * B * (j + 1)
                assert hi < lo_j


def forward_map_primary(a, J):
    Jset = set(J)
    return [(a[i], 0) if i in Jset else (0, a[i]) for i in range(len(a))]


def backward_map_primary(a, sigma_prime):
    return [i for i, (cp, dp) in enumerate(sigma_prime) if (cp, dp) == (a[i], 0)]


def forward_map_strengthened(a, J):
    B = sum(a) // 2
    Jset = set(J)
    res = []
    for i, x in enumerate(a):
        base = 2 * B * (i + 1)
        res.append((base + x, base) if i in Jset else (base, base + x))
    return res


def backward_map_strengthened(a, sigma_prime):
    B = sum(a) // 2
    return [
        i
        for i, (cp, dp) in enumerate(sigma_prime)
        if (cp, dp) == (2 * B * (i + 1) + a[i], 2 * B * (i + 1))
    ]


def gen_even_multisets(max_sum, max_n):
    """All nondecreasing positive integer tuples of length 1..max_n with even sum <= max_sum."""
    def rec(rem_sum, min_val, cur):
        if cur and sum(cur) % 2 == 0:
            yield tuple(cur)
        if len(cur) == max_n:
            return
        for v in range(min_val, rem_sum + 1):
            cur.append(v)
            yield from rec(rem_sum - v, v, cur)
            cur.pop()
    yield from rec(max_sum, 1, [])


def main():
    # --- Suite 1: Exhaustive equivalence on all multisets with 2B <= 12, n <= 6 ---
    instances = list(gen_even_multisets(12, 6))
    # Add targeted edge cases & larger YES/NO instances (distinct sets, duplicates, a_i=B, a_i>B, n=1)
    extra = [
        (2,),
        (10,),
        (1, 1),
        (5, 5),
        (1, 2, 5),
        (1, 2, 3, 6),
        (1, 2, 3, 4),
        (1, 5, 11, 5),       # classic YES
        (1, 2, 4, 8, 15),    # exact YES
        (1, 2, 4, 8, 17),    # NO
        (3, 3, 3, 5, 6),     # NO with duplicates (sum=20, B=10; unreachable)
        (2, 2, 2, 3, 3),     # YES: 2+2+2=6, 3+3=6
        (2, 4, 6, 8, 10),    # NO (all even, sum=30, B=15 odd)
        (1, 3, 5, 7, 9, 11), # YES (sum=36, B=18: 1+11+... e.g. 7+11)
        (1, 3, 5, 7, 9, 13), # NO? sum=38, B=19 (1+5+13=19 -> YES)
        (4, 4, 4, 4, 6),     # NO (sum=22, B=11 odd)
    ]
    all_instances = instances + extra
    yes_cnt = 0
    no_cnt = 0
    bf_checked = 0

    for a in all_instances:
        B = sum(a) // 2
        J_dp = solve_partition_dp(a)
        if len(a) <= 6 and sum(a) <= 12:
            J_bf = solve_partition_bruteforce(a)
            assert (J_dp is not None) == (J_bf is not None), f"Partition mismatch on {a}"

        # Primary reduction
        p_sig, p_s, p_r, p_tau = reduce_primary(a)
        check_primary_invariants(a, p_sig, p_s, p_r, p_tau)
        p_wit = solve_nddcc_dp(p_sig, p_s, p_r, p_tau)
        assert (p_wit is not None) == (J_dp is not None), f"Primary DP mismatch on {a}"
        if len(a) <= 5 and sum(a) <= 10:
            p_bf = solve_nddcc_bruteforce(p_sig, p_s, p_r, p_tau)
            assert (p_bf is not None) == (p_wit is not None), f"Primary BF mismatch on {a}"
            bf_checked += 1

        # Strengthened constant-tau reduction
        q_sig, q_s, q_r, q_tau = reduce_strengthened(a)
        check_strengthened_invariants(a, q_sig, q_s, q_r, q_tau)
        q_wit = solve_nddcc_dp(q_sig, q_s, q_r, q_tau)
        assert (q_wit is not None) == (J_dp is not None), f"Strengthened DP mismatch on {a}"
        if len(a) <= 4 and sum(a) <= 8:
            q_bf = solve_nddcc_bruteforce(q_sig, q_s, q_r, q_tau)
            assert (q_bf is not None) == (q_wit is not None), f"Strengthened BF mismatch on {a}"

        if J_dp is not None:
            yes_cnt += 1
            # Forward maps
            fp = forward_map_primary(a, J_dp)
            ok, msg = verify_nddcc_certificate(p_sig, p_s, p_r, p_tau, fp)
            assert ok, f"Primary forward failed on {a}: {msg}"
            fq = forward_map_strengthened(a, J_dp)
            ok, msg = verify_nddcc_certificate(q_sig, q_s, q_r, q_tau, fq)
            assert ok, f"Strengthened forward failed on {a}: {msg}"
            # Backward maps
            ok, msg = verify_nddcc_certificate(p_sig, p_s, p_r, p_tau, p_wit)
            assert ok, f"Primary DP witness invalid on {a}: {msg}"
            Jp = backward_map_primary(a, p_wit)
            assert 0 < len(Jp) < len(a) and sum(a[i] for i in Jp) == B
            ok, msg = verify_nddcc_certificate(q_sig, q_s, q_r, q_tau, q_wit)
            assert ok, f"Strengthened DP witness invalid on {a}: {msg}"
            Jq = backward_map_strengthened(a, q_wit)
            assert 0 < len(Jq) < len(a) and sum(a[i] for i in Jq) == B
        else:
            no_cnt += 1

    print(
        f"PASS Suite 1 (exhaustive+edge): {len(all_instances)} instances "
        f"(YES={yes_cnt}, NO={no_cnt}, BF_cross_checked={bf_checked})"
    )

    # --- Suite 2: General non-uniform #DDCC instances (DP vs brute force) ---
    # Deterministic LCG, zero floats.
    state = 20261223
    def nxt(mod):
        nonlocal state
        state = (1103515245 * state + 12345) & 0x7FFFFFFF
        return state % mod

    gen_yes = 0
    gen_no = 0
    for idx in range(80):
        n = 1 + nxt(4)
        r = 2 + nxt(5)
        sigma = [(nxt(r), nxt(r)) for _ in range(n)]
        tau = []
        for c, d in sigma:
            k = 1 + nxt(3)
            opts = {(nxt(r + 1), nxt(r + 1)) for _ in range(k)}
            # Guarantee reachable options on half the instances for balanced YES/NO
            if idx % 2 == 0:
                opts.add((c + nxt(r - c + 1), d + nxt(r - d + 1)))
            tau.append(sorted(opts))
        if idx % 2 == 0:
            # Pick s from actual reachable target or nearby integer
            chosen = [tau[i][nxt(len(tau[i]))] for i in range(n)]
            sc = sum(max(0, chosen[i][0] - sigma[i][0]) for i in range(n))
            sd = sum(max(0, chosen[i][1] - sigma[i][1]) for i in range(n))
            s = max(1, (sc + sd) // 2)
        else:
            s = 1 + nxt(5)
        w_dp = solve_nddcc_dp(sigma, s, r, tau)
        w_bf = solve_nddcc_bruteforce(sigma, s, r, tau)
        assert (w_dp is not None) == (w_bf is not None)
        if w_dp is not None:
            ok, msg = verify_nddcc_certificate(sigma, s, r, tau, w_dp)
            assert ok, msg
            gen_yes += 1
        else:
            gen_no += 1

    print(f"PASS Suite 2 (general #DDCC DP vs BF): 80 instances (YES={gen_yes}, NO={gen_no})")

    # --- Suite 3: Corrupted-certificate & trivial-NO gadget rejections ---
    a_test = (1, 5, 11, 5)
    J_test = solve_partition_dp(a_test)
    assert J_test is not None
    sig, s, r, tau = reduce_strengthened(a_test)
    good = forward_map_strengthened(a_test, J_test)
    assert verify_nddcc_certificate(sig, s, r, tau, good)[0] is True

    # Wrong sum in first coordinate
    bad1 = list(good)
    bad1[0] = (sig[0][0] + 1, sig[0][1])
    assert verify_nddcc_certificate(sig, s, r, tau, bad1)[0] is False

    # Wrong sum in second coordinate (swap one tuple's choice)
    bad2 = list(good)
    i0 = J_test[0]
    B_t = sum(a_test) // 2
    base0 = 2 * B_t * (i0 + 1)
    bad2[i0] = (base0, base0 + a_test[i0])
    assert verify_nddcc_certificate(sig, s, r, tau, bad2)[0] is False

    # Tuple outside tau(i)
    bad3 = list(good)
    bad3[0] = (sig[0][0] + 1, sig[0][1] + 1)
    assert verify_nddcc_certificate(sig, s, r, tau, bad3)[0] is False

    # Decreasing coordinate even if in tau(i) (swap i=1 to pick i=0's tuple)
    bad4 = list(good)
    bad4[1] = good[0]
    assert verify_nddcc_certificate(sig, s, r, tau, bad4)[0] is False

    # Out-of-range coordinate > r
    bad5 = list(good)
    bad5[0] = (r + 1, sig[0][1])
    assert verify_nddcc_certificate(sig, s, r, tau, bad5)[0] is False

    # Wrong certificate length
    assert verify_nddcc_certificate(sig, s, r, tau, good[:-1])[0] is False

    # Trivial NO gadget for a_i > B
    tsig, ts, tr, ttau = reduce_strengthened((1, 2, 10, 1))
    assert tsig == [(1, 1)] and ts == 1 and tr == 2 and ttau == [[(1, 1)]]
    assert verify_nddcc_certificate(tsig, ts, tr, ttau, [(1, 1)])[0] is False
    assert solve_nddcc_bruteforce(tsig, ts, tr, ttau) is None

    # Primary reduction on non-trivial a_i > B (automatic NO)
    psig, ps, pr, ptau = reduce_primary((1, 2, 10, 1))
    assert solve_nddcc_dp(psig, ps, pr, ptau) is None
    assert solve_nddcc_bruteforce(psig, ps, pr, ptau) is None

    # Cross-box witness attempt on strengthened reduction: choosing j=0 tuple for i=1
    a_sep = (2, 2, 2, 2)  # B=4
    ssig, ss, sr, stau = reduce_strengthened(a_sep)
    assert solve_nddcc_dp(ssig, ss, sr, stau) is not None
    # Verify no tuple from another box j != i is within [c_i, c_i+B] x [d_i, d_i+B]
    for i in range(len(a_sep)):
        ci, di = ssig[i]
        in_box = [t for t in stau[i] if ci <= t[0] <= ci + ss and di <= t[1] <= di + ss]
        assert len(in_box) == 2

    print("PASS Suite 3 (corrupted certificates & box-separation/edge gadgets)")
    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
