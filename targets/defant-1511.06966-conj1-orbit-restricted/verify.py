"""Pure-stdlib, exact-integer, zero-float verifier for Defant (arXiv:1511.06966v4) Conj1."""

import itertools


def ipow(base, exp):
    res = 1
    b = base
    e = exp
    while e > 0:
        if e & 1:
            res *= b
        b *= b
        e >>= 1
    return res


def sds_step(state, m, c):
    """Apply F_{m,n} (c=0) or G_{m,n} (c=1) with identity update order 1..n."""
    x = list(state)
    n = len(x)
    for i in range(n):
        im = (i - 1) % n
        ip = (i + 1) % n
        x[i] = (c + x[im] + x[i] + x[ip]) % m
    return tuple(x)


def reconstruct_orbit(trace_v1, trace_v2, m, n, c):
    """Reconstruct x^{(t)}_j for all t in Z/rZ and j in 0..n-1 using Eq. (1)."""
    r = len(trace_v1)
    cols = [list(trace_v1), list(trace_v2)]
    for j in range(2, n):
        im1 = cols[j - 2]
        i0 = cols[j - 1]
        nxt = [0] * r
        for t in range(r):
            tp1 = (t + 1) % r
            nxt[t] = (i0[tp1] - im1[tp1] - i0[t] - c) % m
        cols.append(nxt)
    return tuple(tuple(cols[j][t] for j in range(n)) for t in range(r))


def mobius(n):
    tmp = n
    primes = 0
    d = 2
    while d * d <= tmp:
        if tmp % d == 0:
            cnt = 0
            while tmp % d == 0:
                tmp //= d
                cnt += 1
            if cnt > 1:
                return 0
            primes += 1
        d += 1
    if tmp > 1:
        primes += 1
    return -1 if (primes & 1) else 1


def check_example1():
    """Verify Example 1 of arXiv:1511.06966v4 (L91): F_{2,4}(1,0,1,1) = (0,1,1,0)."""
    got = sds_step((1, 0, 1, 1), 2, 0)
    assert got == (0, 1, 1, 0), f"Example 1 mismatch: {got}"


def check_exhaustive():
    """Exhaustively verify Eq. (1), Phi injectivity, reconstruction, and |Per_r| <= |Per_1(T^r)| <= m^{2r}."""
    cases = [
        (2, [3, 4, 5, 6, 7, 8], [1, 2, 3, 4, 5, 6]),
        (3, [3, 4, 5, 6], [1, 2, 3, 4]),
        (4, [3, 4, 5], [1, 2, 3, 4]),
        (5, [3, 4], [1, 2, 3]),
        (6, [3, 4], [1, 2, 3]),
    ]
    total_orbits_checked = 0
    for m, ns, rs in cases:
        for n in ns:
            # Verify state space size fits comfortably
            states = list(itertools.product(range(m), repeat=n))
            for c in (0, 1):
                nxt_map = {st: sds_step(st, m, c) for st in states}
                # Check bijection (sanity)
                assert len(set(nxt_map.values())) == len(states)
                # Compute orbits / minimal period of every state
                min_period = {}
                for st in states:
                    if st in min_period:
                        continue
                    cyc = []
                    cur = st
                    while True:
                        cyc.append(cur)
                        cur = nxt_map[cur]
                        if cur == st:
                            break
                    p = len(cyc)
                    for u in cyc:
                        min_period[u] = p
                per1_counts = {}
                for r in rs:
                    bound = ipow(m, 2 * r)
                    seen_traces = {}
                    per_r_direct = 0
                    for st in states:
                        if min_period[st] == r:
                            per_r_direct += 1
                        if r % min_period[st] != 0:
                            continue
                        # Build orbit of length r
                        traj = [st]
                        cur = st
                        for _ in range(r - 1):
                            cur = nxt_map[cur]
                            traj.append(cur)
                        assert nxt_map[traj[-1]] == st
                        # Check Eq. (1) directly for every interior i in 1..n-2 (0-indexed)
                        for t in range(r):
                            tp1 = (t + 1) % r
                            for i in range(1, n - 1):
                                lhs = traj[tp1][i]
                                rhs = (c + traj[tp1][i - 1] + traj[t][i] + traj[t][i + 1]) % m
                                assert lhs == rhs
                                lhs2 = traj[t][i + 1]
                                rhs2 = (traj[tp1][i] - traj[tp1][i - 1] - traj[t][i] - c) % m
                                assert lhs2 == rhs2
                        tr1 = tuple(traj[t][0] for t in range(r))
                        tr2 = tuple(traj[t][1] for t in range(r))
                        key = (tr1, tr2)
                        assert key not in seen_traces, f"Collision for m={m}, n={n}, r={r}, c={c}"
                        seen_traces[key] = st
                        rec = reconstruct_orbit(tr1, tr2, m, n, c)
                        assert rec == tuple(traj)
                        total_orbits_checked += 1
                    per1 = len(seen_traces)
                    per1_counts[r] = per1
                    assert 0 <= per_r_direct <= per1 <= bound
                    # Verify Mobius inversion identity Eq. (3) when all divisors in rs
                    if all(d in per1_counts for d in range(1, r + 1) if r % d == 0):
                        mob_sum = sum(mobius(r // d) * per1_counts[d] for d in range(1, r + 1) if r % d == 0)
                        assert mob_sum == per_r_direct
    return total_orbits_checked


def check_sharpness_and_neg_control():
    """Verify sharpness of m^{2r} and non-surjectivity negative control."""
    # Sharpness 1: |Per_1(F_{m,4})| = m^2 for m = 2..10
    for m in range(2, 11):
        cnt = 0
        for a in range(m):
            for b in range(m):
                st = (a, b, (-a) % m, (-b) % m)
                assert sds_step(st, m, 0) == st
                cnt += 1
        assert cnt == ipow(m, 2)
        # Also verify no other fixed points for m <= 6
        if m <= 6:
            all_fp = sum(
                1 for st in itertools.product(range(m), repeat=4) if sds_step(st, m, 0) == st
            )
            assert all_fp == ipow(m, 2)

    # Sharpness 2: m=3, n=4, r=2, c=0 gives F_{3,4}^2 = id, so |Per_1(F_{3,4}^2)| = 3^4 = 81
    all_states = list(itertools.product(range(3), repeat=4))
    fp2 = 0
    for st in all_states:
        if sds_step(sds_step(st, 3, 0), 3, 0) == st:
            fp2 += 1
    assert fp2 == 81 == ipow(3, 4)

    # Negative control: trace map Phi need not be surjective (m=2, n=3, r=1: |Per_1(F_{2,3})| = 2 < 4)
    fp_23 = [st for st in itertools.product(range(2), repeat=3) if sds_step(st, 2, 0) == st]
    assert len(fp_23) == 2 < ipow(2, 2)
    # Reconstruct (0, 1) -> fails boundary at v_1 or v_3
    rec = reconstruct_orbit((0,), (1,), 2, 3, 0)[0]
    assert sds_step(rec, 2, 0) != rec


def check_large_n_linear_algebra():
    """Verify affine matrix reconstruction identity for n=3..20, m=2..12, r=1..4."""
    def mat_vec_aff(M, b, x, m):
        n = len(M)
        return tuple((sum(M[i][j] * x[j] for j in range(n)) + b[i]) % m for i in range(n))

    def build_aff(n, m, c):
        M = [[1 if i == j else 0 for j in range(n)] for i in range(n)]
        b = [0] * n
        for i in range(n):
            im = (i - 1) % n
            ip = (i + 1) % n
            M[i] = [(M[im][j] + M[i][j] + M[ip][j]) % m for j in range(n)]
            b[i] = (b[im] + b[i] + b[ip] + c) % m
        return M, b

    def build_reconstruct_aff(n, m, r, c):
        # Variables: z = (v1[0..r-1], v2[0..r-1]) of length d = 2*r.
        # Represent each (t, j) as linear row of length d plus constant mod m.
        d = 2 * r
        cols = []
        for j in (0, 1):
            col = []
            for t in range(r):
                row = [0] * d
                row[j * r + t] = 1
                col.append((row, 0))
            cols.append(col)
        for j in range(2, n):
            im1 = cols[j - 2]
            i0 = cols[j - 1]
            nxt = []
            for t in range(r):
                tp1 = (t + 1) % r
                row = [(i0[tp1][0][k] - im1[tp1][0][k] - i0[t][0][k]) % m for k in range(d)]
                cst = (i0[tp1][1] - im1[tp1][1] - i0[t][1] - c) % m
                nxt.append((row, cst))
            cols.append(nxt)
        return cols

    # Verify symbolically (for ALL z in (Z/mZ)^{2r} simultaneously!) that for every interior i in 1..n-2
    # and every t in 0..r-1, the reconstructed affine expressions satisfy Eq. (1) identically!
    checked = 0
    for m in range(2, 13):
        for n in (3, 4, 5, 7, 10, 15, 20):
            for c in (0, 1):
                M, b = build_aff(n, m, c)
                # Also cross-check build_aff agrees with sds_step on zero and all basis vectors
                z0 = tuple(0 for _ in range(n))
                assert mat_vec_aff(M, b, z0, m) == sds_step(z0, m, c)
                for ej in range(n):
                    eb = tuple(1 if idx == ej else 0 for idx in range(n))
                    assert mat_vec_aff(M, b, eb, m) == sds_step(eb, m, c)
                for r in (1, 2, 3, 4):
                    cols = build_reconstruct_aff(n, m, r, c)
                    d = 2 * r
                    for t in range(r):
                        tp1 = (t + 1) % r
                        for i in range(1, n - 1):
                            for k in range(d):
                                lhs = cols[i][tp1][0][k]
                                rhs = (cols[i - 1][tp1][0][k] + cols[i][t][0][k] + cols[i + 1][t][0][k]) % m
                                assert lhs == rhs
                            lhs_c = cols[i][tp1][1]
                            rhs_c = (c + cols[i - 1][tp1][1] + cols[i][t][1] + cols[i + 1][t][1]) % m
                            assert lhs_c == rhs_c
                    checked += 1
    return checked


def check_mixed_extension():
    """Verify Remark 1: injectivity also holds for mixed vertex rules c_i in {0, 1}."""
    m = 3
    n = 5
    r = 2
    cs = (0, 1, 0, 1, 1)

    def mixed_step(state):
        x = list(state)
        for i in range(n):
            x[i] = (cs[i] + x[(i - 1) % n] + x[i] + x[(i + 1) % n]) % m
        return tuple(x)

    seen = set()
    for st in itertools.product(range(m), repeat=n):
        traj = [st]
        cur = st
        for _ in range(r - 1):
            cur = mixed_step(cur)
            traj.append(cur)
        if mixed_step(traj[-1]) != st:
            continue
        key = (tuple(traj[t][0] for t in range(r)), tuple(traj[t][1] for t in range(r)))
        assert key not in seen
        seen.add(key)
    assert len(seen) <= ipow(m, 2 * r)


def main():
    check_example1()
    print("PASS: Example 1 (F_{2,4}(1,0,1,1) = (0,1,1,0))")
    orbits = check_exhaustive()
    print(f"PASS: Exhaustive check ({orbits} periodic-orbit instances verified)")
    check_sharpness_and_neg_control()
    print("PASS: Sharpness witnesses (m^2 for m=2..10, 3^4=81) and non-surjectivity negative control")
    sym_cases = check_large_n_linear_algebra()
    print(f"PASS: Symbolic affine reconstruction identity ({sym_cases} (m,n,c,r) cases, n up to 20, m up to 12)")
    check_mixed_extension()
    print("PASS: Mixed vertex-rule remark check")
    print("ALL SUITES PASS")


if __name__ == "__main__":
    main()
