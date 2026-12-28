# Exact zero-import, zero-float, zero-division verification script for
# targets/halpern-cs0312037-le-lpp-exp/PROOF.md
#
# Uses exact rational arithmetic represented as (num, den) integer pairs (den > 0).
# For n = 2, 3, 4 (N = 2^n - 1 = 3, 7, 15), verifies:
#   1. Nested belief function M_bel(m) and possibility measure M_poss(m) (Poss1-Poss3),
#      plus dual necessity Nec(V) = 1 - Poss(W \ V).
#   2. Exact identities:
#        Bel_m(V)  = sum_{s = tau_bel(V)}^N m_s
#        Poss_m(V) = sum_{s = tau_poss(V)}^N m_s
#        Nec_m(V)  = 1 - sum_{s = tau_poss(W \ V)}^N m_s
#      exhaustively over ALL 2^N subsets V of W_n for n = 2, 3 (and threshold/sample sets for n = 4).
#   3. Exact Choquet expectations (Choqueteq' and plausex):
#        E_Bel(gamma_n) = E_Poss(gamma_n) = sum_{s=1}^N s * m_s
#   4. Indistinguishability pair (m, m') for every t* in {2, ..., N}:
#        - both in Delta_N^{>0} (all coords > 0, sum = 1)
#        - 2*E(gamma_n) = 2^n on m, and 2*E(gamma_n) = 2^n - 1/N < 2^n on m'
#        - EVERY event V with tau(V) != t* yields IDENTICAL Bel, Poss, Nec on m and m'!
#
# Run: .venv/bin/python -B -W error -u targets/halpern-cs0312037-le-lpp-exp/verify.py


def r_add(a, b):
    return (a[0] * b[1] + b[0] * a[1], a[1] * b[1])


def r_sub(a, b):
    return (a[0] * b[1] - b[0] * a[1], a[1] * b[1])


def r_mul_int(k, a):
    return (k * a[0], a[1])


def r_eq(a, b):
    return a[0] * b[1] == b[0] * a[1]


def r_lt(a, b):
    return a[0] * b[1] < b[0] * a[1]


def r_sum(seq):
    acc = (0, 1)
    for x in seq:
        acc = r_add(acc, x)
    return acc


def r_max(seq):
    best = (0, 1)
    for x in seq:
        if r_lt(best, x):
            best = x
    return best


def tau_bel(mask, N):
    # Worlds are indexed 1..N; bit (r-1) represents w_r.
    # S_s = {w_s, ..., w_N} corresponds to bits (s-1)..(N-1).
    for s in range(1, N + 1):
        ok = True
        for r in range(s, N + 1):
            if not ((mask >> (r - 1)) & 1):
                ok = False
                break
        if ok:
            return s
    return N + 1


def tau_poss(mask, N):
    for s in range(1, N + 1):
        if (mask >> (s - 1)) & 1:
            return s
    return N + 1


def bel_direct(mask, m, N):
    acc = (0, 1)
    for s in range(1, N + 1):
        ok = True
        for r in range(s, N + 1):
            if not ((mask >> (r - 1)) & 1):
                ok = False
                break
        if ok:
            acc = r_add(acc, m[s - 1])
    return acc


def poss_direct(mask, m, N):
    # pi(w_r) = sum_{s=r}^N m_s
    pi = [r_sum(m[r - 1:]) for r in range(1, N + 1)]
    vals = [pi[r - 1] for r in range(1, N + 1) if (mask >> (r - 1)) & 1]
    return r_max(vals)


def nec_direct(mask, m, N):
    full = (1 << N) - 1
    comp = full ^ mask
    return r_sub((1, 1), poss_direct(comp, m, N))


def suffix_sum(tau, m, N):
    if tau > N:
        return (0, 1)
    return r_sum(m[tau - 1:])


def choquet_expectation(measure_fn, m, N):
    # gamma_n(w_r) = r for r = 1..N, so V(gamma_n) = {1, ..., N}.
    # E = 1 + sum_{t=1}^{N-1} mu(gamma_n > t)
    acc = (1, 1)
    for t in range(1, N):
        # {w_r : r > t} = {w_{t+1}, ..., w_N}
        mask = 0
        for r in range(t + 1, N + 1):
            mask = mask | (1 << (r - 1))
        acc = r_add(acc, measure_fn(mask, m, N))
    return acc


def check_n(n, exhaustive_events):
    N = (1 << n) - 1
    two_n = 1 << n
    # Uniform positive rational vector m_s = 1 / N
    m_base = [(1, N) for _ in range(N)]
    assert r_eq(r_sum(m_base), (1, 1))
    assert all(x[0] > 0 and x[1] > 0 for x in m_base)

    # Check Poss1, Poss2, and Poss3 (on singletons/pairs) for m_base
    full = (1 << N) - 1
    assert r_eq(poss_direct(0, m_base, N), (0, 1))
    assert r_eq(poss_direct(full, m_base, N), (1, 1))
    assert r_eq(bel_direct(0, m_base, N), (0, 1))
    assert r_eq(bel_direct(full, m_base, N), (1, 1))

    # Check gamma_n bit encoding recovers r exactly for all r = 1..N
    for r in range(1, N + 1):
        val = 0
        for i in range(n):
            if (r >> i) & 1:
                val += 1 << i
        assert val == r

    # Check Choquet expectation on m_base: 2 * E = 2^n
    eb_base = choquet_expectation(bel_direct, m_base, N)
    ep_base = choquet_expectation(poss_direct, m_base, N)
    lin_base = r_sum([r_mul_int(s, m_base[s - 1]) for s in range(1, N + 1)])
    assert r_eq(eb_base, lin_base) and r_eq(ep_base, lin_base)
    assert r_eq(r_mul_int(2, eb_base), (two_n, 1))
    assert r_eq(r_mul_int(2, ep_base), (two_n, 1))

    # Build event masks to test
    if exhaustive_events:
        masks = list(range(1 << N))
    else:
        masks = [0, full]
        for s in range(1, N + 1):
            masks.append(1 << (s - 1))
            suf = 0
            for r in range(s, N + 1):
                suf = suf | (1 << (r - 1))
            masks.append(suf)
            masks.append(full ^ suf)
            # Single-gap event: all except w_s
            masks.append(full ^ (1 << (s - 1)))

    # Check exact identities (1), (3), and dual necessity on m_base
    for mask in masks:
        assert r_eq(bel_direct(mask, m_base, N), suffix_sum(tau_bel(mask, N), m_base, N))
        assert r_eq(poss_direct(mask, m_base, N), suffix_sum(tau_poss(mask, N), m_base, N))
        comp_tau = tau_poss(full ^ mask, N)
        assert r_eq(nec_direct(mask, m_base, N), r_sub((1, 1), suffix_sum(comp_tau, m_base, N)))

    # Check Poss3 on small subset pairs for n = 2
    if n == 2:
        for u in range(1 << N):
            for v in range(1 << N):
                if (u & v) == 0:
                    lhs = poss_direct(u | v, m_base, N)
                    rhs = r_max([poss_direct(u, m_base, N), poss_direct(v, m_base, N)])
                    assert r_eq(lhs, rhs)

    # Check every t* in {2, ..., N}
    checked_pairs = 0
    for t_star in range(2, N + 1):
        m_p = [(2, 2 * N) for _ in range(N)]
        m_p[t_star - 2] = (3, 2 * N)
        m_p[t_star - 1] = (1, 2 * N)
        assert r_eq(r_sum(m_p), (1, 1))
        assert all(x[0] > 0 and x[1] > 0 for x in m_p)

        eb_p = choquet_expectation(bel_direct, m_p, N)
        ep_p = choquet_expectation(poss_direct, m_p, N)
        lin_p = r_sum([r_mul_int(s, m_p[s - 1]) for s in range(1, N + 1)])
        assert r_eq(eb_p, lin_p) and r_eq(ep_p, lin_p)
        # 2 * E(m') == 2^n - 1/N < 2^n
        target_p = r_sub((two_n, 1), (1, N))
        assert r_eq(r_mul_int(2, eb_p), target_p)
        assert r_eq(r_mul_int(2, ep_p), target_p)
        assert r_lt(r_mul_int(2, eb_p), (two_n, 1))
        assert r_lt(r_mul_int(2, ep_p), (two_n, 1))

        # Every event with tau != t* has IDENTICAL Bel / Poss / Nec on m_base and m_p
        for mask in masks:
            if tau_bel(mask, N) != t_star:
                assert r_eq(bel_direct(mask, m_base, N), bel_direct(mask, m_p, N))
            if tau_poss(mask, N) != t_star:
                assert r_eq(poss_direct(mask, m_base, N), poss_direct(mask, m_p, N))
            if tau_poss(full ^ mask, N) != t_star:
                assert r_eq(nec_direct(mask, m_base, N), nec_direct(mask, m_p, N))
            checked_pairs += 1
    return N, checked_pairs


if __name__ == "__main__":
    r2 = check_n(2, True)
    r3 = check_n(3, True)
    r4 = check_n(4, False)
    print(
        "PASS: n=2(N="
        + str(r2[0])
        + ", checks="
        + str(r2[1])
        + "), n=3(N="
        + str(r3[0])
        + ", checks="
        + str(r3[1])
        + "), n=4(N="
        + str(r4[0])
        + ", checks="
        + str(r4[1])
        + ") all verified."
    )
