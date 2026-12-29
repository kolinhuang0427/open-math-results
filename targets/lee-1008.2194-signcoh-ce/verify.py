"""Pure-stdlib exact-integer verifier for lee-1008.2194-signcoh-ce.

Refutes Conjecture `signcohconj` of Kyungyong Lee, arXiv:1008.2194v1 (2010),
using zero floats, zero complex numbers, zero `/` (ast.Div), and zero `**` (ast.Pow).
"""

from math import comb, factorial


def ipow(base, exp):
    res = 1
    for _ in range(exp):
        res = res * base
    return res


def exact_ec_full_eval_bf(n, zs, q_val, t_val, r_val):
    """Direct brute-force evaluation of n! * sum_P e(P) prod_j fac_j (exact int)."""
    fn = factorial(n)

    def e_scaled(elems):
        m = len(elems)
        if m == 1:
            return 1
        tot = 0

        def perm_rec(chosen_mask, cur_sum, step):
            nonlocal tot
            if step == m:
                tot = tot + 1
                return
            for pos in range(1, m):
                bit = 1 << pos
                if not (chosen_mask & bit):
                    z_next = zs[elems[pos]]
                    fac = r_val * (cur_sum - step * z_next) - step
                    if fac != 0:
                        saved = tot
                        tot = 0
                        perm_rec(chosen_mask | bit, cur_sum + z_next, step + 1)
                        tot = saved + fac * tot

        perm_rec(1, zs[elems[0]], 1)
        return tot

    e_cache = {}
    for mask in range(1, 1 << n):
        elems = [i for i in range(n) if (mask >> i) & 1]
        e_cache[mask] = (e_scaled(elems), factorial(len(elems)))

    total = 0

    def part_rec(rem, blocks):
        nonlocal total
        if rem == 0:
            denom = 1
            num = fn
            for j, bm in enumerate(blocks):
                es_num, es_den = e_cache[bm]
                num = num * es_num
                denom = denom * es_den
                sz_j = bm.bit_count()
                sig_j = sum(zs[i] for i in range(n) if (bm >> i) & 1)
                dsum = 0
                for i in range(j):
                    bi = blocks[i]
                    sz_i = bi.bit_count()
                    sig_i = sum(zs[k] for k in range(n) if (bi >> k) & 1)
                    dsum = dsum + sz_j * sig_i - sz_i * sig_j
                fac = -sz_j * q_val + t_val * sig_j - r_val * dsum
                num = num * fac
            assert num % denom == 0
            total = total + (num // denom)
            return
        lsb = rem & -rem
        other = rem ^ lsb
        sub = other
        while True:
            bm = sub | lsb
            blocks.append(bm)
            part_rec(rem ^ bm, blocks)
            blocks.pop()
            if sub == 0:
                break
            sub = (sub - 1) & other

    part_rec((1 << n) - 1, [])
    return total


def exact_ec_top_eval_bf(n, zs, t_val, r_val):
    """Direct brute-force evaluation of EC_n^top(Z; t, r) verbatim from Definition."""
    fn = factorial(n)

    def e_top_scaled(elems):
        m = len(elems)
        if m == 1:
            return 1
        # iterative/recursive sum over all permutations of indices 1..m-1
        def rec(used_mask, cur_sum, step):
            if step == m:
                return 1
            acc = 0
            for pos in range(1, m):
                bit = 1 << pos
                if not (used_mask & bit):
                    z_next = zs[elems[pos]]
                    fac = r_val * (cur_sum - step * z_next)
                    if fac != 0:
                        acc = acc + fac * rec(used_mask | bit, cur_sum + z_next, step + 1)
            return acc

        return rec(1, zs[elems[0]], 1)

    e_cache = {}
    for mask in range(1, 1 << n):
        elems = [i for i in range(n) if (mask >> i) & 1]
        e_cache[mask] = (e_top_scaled(elems), factorial(len(elems)))

    total = 0

    def part_rec(rem, blocks):
        nonlocal total
        if rem == 0:
            denom = 1
            num = fn
            for j, bm in enumerate(blocks):
                es_num, es_den = e_cache[bm]
                num = num * es_num
                denom = denom * es_den
                sz_j = bm.bit_count()
                sig_j = sum(zs[i] for i in range(n) if (bm >> i) & 1)
                dsum = 0
                for i in range(j):
                    bi = blocks[i]
                    sz_i = bi.bit_count()
                    sig_i = sum(zs[k] for k in range(n) if (bi >> k) & 1)
                    dsum = dsum + sz_j * sig_i - sz_i * sig_j
                fac = t_val * sig_j - r_val * dsum
                num = num * fac
            assert num % denom == 0
            total = total + (num // denom)
            return
        lsb = rem & -rem
        other = rem ^ lsb
        sub = other
        while True:
            bm = sub | lsb
            blocks.append(bm)
            part_rec(rem ^ bm, blocks)
            blocks.pop()
            if sub == 0:
                break
            sub = (sub - 1) & other

    part_rec((1 << n) - 1, [])
    return total


def exact_ec_top_symbolic(n):
    """Exact pure-integer expansion of EC_n^top(Z; t, r) in Z[t, r][z_0,...,z_{n-1}].

    Returns dict mapping (exp_tuple, deg_r) -> int coefficient (with deg_t = n - deg_r).
    Uses H[M] = (|M|! / n!) * contribution, so every transition multiplies by the
    integer binomial coefficient C(|M|+|S|, |S|), avoiding all division.
    """
    full = 1 << n
    zero_exp = (0,) * n
    e_poly = [None] * full
    for mask in range(1, full):
        lsb = mask & -mask
        if mask == lsb:
            e_poly[mask] = {zero_exp: 1}
        else:
            sz = mask.bit_count()
            res = {}
            xm = mask ^ lsb
            while xm:
                xb = xm & -xm
                xi = xb.bit_length() - 1
                prev = mask ^ xb
                lin = [(i, 1) for i in range(n) if (prev >> i) & 1]
                lin.append((xi, -(sz - 1)))
                for exp_p, vp in e_poly[prev].items():
                    for vi, c in lin:
                        ne = list(exp_p)
                        ne[vi] = ne[vi] + 1
                        key = tuple(ne)
                        nv = res.get(key, 0) + vp * c
                        if nv:
                            res[key] = nv
                        elif key in res:
                            del res[key]
                xm = xm ^ xb
            e_poly[mask] = res

    h_dp = [None] * full
    h_dp[0] = {(zero_exp, 0): 1}
    for m_mask in range(full - 1):
        val = h_dp[m_mask]
        if not val:
            continue
        rem = (full - 1) ^ m_mask
        lsb = rem & -rem
        other = rem ^ lsb
        m_sz = m_mask.bit_count()
        m_vars = [i for i in range(n) if (m_mask >> i) & 1]
        sub = other
        while True:
            s_mask = sub | lsb
            s_sz = s_mask.bit_count()
            s_vars = [i for i in range(n) if (s_mask >> i) & 1]
            c_binom = comb(m_sz + s_sz, s_sz)
            es = e_poly[s_mask]
            es_dr = s_sz - 1
            nm = m_mask | s_mask
            dst = h_dp[nm]
            if dst is None:
                dst = {}
                h_dp[nm] = dst
            tmp = {}
            for (exps, dr), va in val.items():
                va_c = va * c_binom
                for v in s_vars:
                    ne = list(exps)
                    ne[v] = ne[v] + 1
                    nt = tuple(ne)
                    key = (nt, dr)
                    tmp[key] = tmp.get(key, 0) + va_c
                    if m_sz:
                        key2 = (nt, dr + 1)
                        tmp[key2] = tmp.get(key2, 0) + va_c * m_sz
                for u in m_vars:
                    ne = list(exps)
                    ne[u] = ne[u] + 1
                    key2 = (tuple(ne), dr + 1)
                    tmp[key2] = tmp.get(key2, 0) - va_c * s_sz
            for (ea, da), va in tmp.items():
                if not va:
                    continue
                nda = da + es_dr
                for eb, vb in es.items():
                    ne = tuple(a + b for a, b in zip(ea, eb))
                    key = (ne, nda)
                    nv = dst.get(key, 0) + va * vb
                    if nv:
                        dst[key] = nv
                    elif key in dst:
                        del dst[key]
            if sub == 0:
                break
            sub = (sub - 1) & other
        h_dp[m_mask] = None
    return h_dp[full - 1]


def eval_symbolic_top(poly, n, zs, t_val, r_val):
    total = 0
    for (exps, dr), c in poly.items():
        term = c * ipow(t_val, n - dr) * ipow(r_val, dr)
        for i in range(n):
            if exps[i]:
                term = term * ipow(zs[i], exps[i])
        total = total + term
    return total


def partitions(d, max_part=None):
    if max_part is None:
        max_part = d
    if d == 0:
        yield ()
        return
    for first in range(min(d, max_part), 0, -1):
        for rest in partitions(d - first, first):
            yield (first,) + rest


def conjugate(lam):
    return tuple(sum(1 for r in lam if r >= c) for c in range(1, lam[0] + 1))


def kostka_row(lam, ps):
    """Exact Kostka numbers K_{lam, mu} by counting SSYT of shape lam and content mu."""
    rows = len(lam)
    col_h = conjugate(lam)
    cells = [(r, c) for r in range(rows) for c in range(lam[r])]
    nc = len(cells)
    res = {}
    for mu in ps:
        k = len(mu)
        ok = True
        sl = 0
        sm = 0
        for j in range(max(rows, k)):
            sl = sl + (lam[j] if j < rows else 0)
            sm = sm + (mu[j] if j < k else 0)
            if sl < sm:
                ok = False
                break
        if not ok:
            continue
        rem = list(mu)
        grid = [[0] * lam[r] for r in range(rows)]
        cnt = [0]

        def bt(idx):
            if idx == nc:
                cnt[0] = cnt[0] + 1
                return
            r, c = cells[idx]
            lo = grid[r][c - 1] if c > 0 else 1
            if r > 0 and grid[r - 1][c] + 1 > lo:
                lo = grid[r - 1][c] + 1
            hi = k - (col_h[c] - 1 - r)
            for v in range(lo, hi + 1):
                if rem[v - 1] > 0:
                    rem[v - 1] = rem[v - 1] - 1
                    grid[r][c] = v
                    bt(idx + 1)
                    rem[v - 1] = rem[v - 1] + 1

        bt(0)
        if cnt[0]:
            res[mu] = cnt[0]
    return res


def e_to_m_row(lam, ps):
    """Exact coeff M_{lam, mu} of m_mu in e_lam (counts 0-1 matrices with row sums lam, col sums mu)."""
    res = {}
    for mu in ps:
        memo = {}

        def rec(ri, cols):
            if ri == len(lam):
                return 1 if all(c == 0 for c in cols) else 0
            nz = tuple(sorted((c for c in cols if c > 0), reverse=True))
            key = (ri, nz)
            v = memo.get(key)
            if v is not None:
                return v
            k = lam[ri]
            if k > len(nz):
                memo[key] = 0
                return 0
            tot = 0

            def ch(start, left, chosen):
                nonlocal tot
                if left == 0:
                    nc = list(nz)
                    for idx in chosen:
                        nc[idx] = nc[idx] - 1
                    tot = tot + rec(ri + 1, nc)
                    return
                for i in range(start, len(nz) - left + 1):
                    chosen.append(i)
                    ch(i + 1, left - 1, chosen)
                    chosen.pop()

            ch(0, k, [])
            memo[key] = tot
            return tot

        val = rec(0, mu)
        if val:
            res[mu] = val
    return res


def solve_unimodular_int(ps, rows, rhs):
    """Solve sum_lam c_lam * rows[lam][mu] = rhs[mu] purely over Z (no division!)."""
    known = {}
    rem_rows = set(ps)  # equations mu
    rem_cols = set(ps)  # unknowns lam
    while rem_cols:
        progressed = False
        for mu in list(rem_rows):
            unknowns = [lam for lam in rem_cols if rows[lam].get(mu, 0) != 0]
            if len(unknowns) == 1:
                lam = unknowns[0]
                d = rows[lam][mu]
                assert d == 1, f"expected unit pivot, got {d}"
                s = rhs[mu] - sum(known[l] * rows[l].get(mu, 0) for l in known)
                known[lam] = s
                rem_rows.remove(mu)
                rem_cols.remove(lam)
                progressed = True
                break
        assert progressed, f"system not unit-triangular: rem_cols={rem_cols}"
    # Verify every single equation!
    for mu in ps:
        lhs = sum(known[lam] * rows[lam].get(mu, 0) for lam in ps)
        assert lhs == rhs[mu], f"reconstruction failed at {mu}: {lhs} != {rhs[mu]}"
    return known


def check_symmetry(poly):
    for (exps, dr), val in poly.items():
        s_exps = tuple(sorted(exps, reverse=True))
        assert poly.get((s_exps, dr), 0) == val, f"not symmetric at {exps}, dr={dr}"


def expand_basis(poly, n, ps, mat):
    coeffs = {lam: [0] * n for lam in ps}
    for dr in range(n):
        rhs = {mu: poly.get((mu + (0,) * (n - len(mu)), dr), 0) for mu in ps}
        sol = solve_unimodular_int(ps, mat, rhs)
        for lam in ps:
            coeffs[lam][dr] = sol[lam]
    return coeffs


def suite_1_examples_and_bruteforce():
    # Match Lee Example EC_1, EC_2, EC_3 verbatim on multiple integer points!
    pts_1 = [(5, 3, 7, 11), (-2, 4, -1, 3)]
    for z1, q, t, r in pts_1:
        assert exact_ec_full_eval_bf(1, [z1], q, t, r) == -q + t * z1

    pts_2 = [(2, 5, 3, 7, 11), (1, -3, 2, -4, 5)]
    for z1, z2, q, t, r in pts_2:
        got = exact_ec_full_eval_bf(2, [z1, z2], q, t, r)
        exp = (
            -t * r * (z1 * z1 + z2 * z2)
            + (2 * t * t + 2 * t * r) * z1 * z2
            + (-2 * q * t - t) * (z1 + z2)
            + 2 * q * q
            + 2 * q
        )
        assert got == exp

    pts_3 = [(2, 5, 9, 3, 7, 11), (-1, 3, 4, -2, 5, -3)]
    for z1, z2, z3, q, t, r in pts_3:
        got = exact_ec_full_eval_bf(3, [z1, z2, z3], q, t, r)
        s1 = z1 + z2 + z3
        s2 = z1 * z1 + z2 * z2 + z3 * z3
        s11 = z1 * z2 + z1 * z3 + z2 * z3
        s3 = z1 * z1 * z1 + z2 * z2 * z2 + z3 * z3 * z3
        s21 = (
            z1 * z1 * z2 + z1 * z1 * z3
            + z2 * z2 * z1 + z2 * z2 * z3
            + z3 * z3 * z1 + z3 * z3 * z2
        )
        s111 = z1 * z2 * z3
        exp = (
            2 * t * r * r * s3
            + (-3 * t * t * r - 3 * t * r * r) * s21
            + (6 * t * t * t + 18 * t * t * r + 12 * t * r * r) * s111
            + (6 * q * t * r + 6 * t * r) * s2
            + (-6 * q * t * t - 6 * q * t * r - 6 * t * t - 6 * t * r) * s11
            + (6 * q * q * t + 12 * q * t + 4 * t) * s1
            - 6 * q * q * q - 18 * q * q - 12 * q
        )
        assert got == exp

    # Cross-check exact_ec_top_symbolic against brute-force verbatim EC_n^top!
    for n in (6, 7):
        poly = exact_ec_top_symbolic(n)
        zs = list(range(1, n + 1))
        for t_val, r_val in ((1, 2), (3, -1)):
            bf = exact_ec_top_eval_bf(n, zs, t_val, r_val)
            sym = eval_symbolic_top(poly, n, zs, t_val, r_val)
            assert bf == sym, f"n={n} bf={bf} != sym={sym}"
            # Also confirm q=0 equivalence with full definition at leading Z-degree for n=4
    # Direct q=0 check on n=4: EC_4(u*Z; 0, t, r) leading u^4 coefficient == EC_4^top(Z; t, r)
    z4 = [1, 2, 4, 7]
    top4 = exact_ec_top_eval_bf(4, z4, 3, 5)
    # Using finite differences? Even simpler: EC_4(Z; 0, u*t, u*r) = sum_{d=1}^4 u^d c_d, so
    # u^4 coeff via exact 4-point check: eval at t=3, r=5, scaled zs -> u*z4 for u=1..4
    vals = [exact_ec_full_eval_bf(4, [u * z for z in z4], 0, 3, 5) for u in (1, 2, 3, 4)]
    # 4th forward diff of degree-4 poly with zero constant term: wait, at u=0 EC_4=0!
    v0 = exact_ec_full_eval_bf(4, [0, 0, 0, 0], 0, 3, 5)
    assert v0 == 0
    # (1/24) * sum_{k=0}^4 (-1)^{4-k} C(4,k) f(k) == coeff of u^4
    seq = [v0] + vals
    d4 = seq[4] - 4 * seq[3] + 6 * seq[2] - 4 * seq[1] + seq[0]
    assert d4 == 24 * top4
    print("suite_1 PASS (EC_1..3 verbatim, EC_4 top=lead(q=0), EC_6..7 bf==sym)")


def suite_2_ec6_parity_and_n1_to_5():
    for n in range(1, 6):
        poly = exact_ec_top_symbolic(n)
        check_symmetry(poly)
        ps = list(partitions(n))
        kmat = {lam: kostka_row(lam, ps) for lam in ps}
        s_exp = expand_basis(poly, n, ps, kmat)
        by_par = {}
        for lam, row in s_exp.items():
            sgs = {1 if c > 0 else -1 for c in row if c != 0}
            assert len(sgs) <= 1, f"unexpected mixed sign at n={n}, lam={lam}: {row}"
            if sgs:
                by_par.setdefault(len(lam) % 2, set()).add(next(iter(sgs)))
        assert all(len(v) == 1 for v in by_par.values())

    p6 = exact_ec_top_symbolic(6)
    assert len(p6) == 1512
    check_symmetry(p6)
    ps6 = list(partitions(6))
    k6 = {lam: kostka_row(lam, ps6) for lam in ps6}
    s6 = expand_basis(p6, 6, ps6, k6)
    assert s6[(2, 2, 2)] == [0, 0, 0, 0, 120, 120]
    assert s6[(6,)] == [0, 0, 0, 0, 0, -120]
    assert s6[(4, 1, 1)] == [0, 0, 0, -180, -1044, -984]
    assert s6[(3, 2, 1)] == [0, 0, 0, -180, -876, -696]
    assert s6[(2, 1, 1, 1, 1)] == [0, -360, -4920, -22680, -40344, -22344]
    assert len((2, 2, 2)) % 2 == 1 and len((6,)) % 2 == 1
    assert all(c >= 0 for c in s6[(2, 2, 2)]) and any(c > 0 for c in s6[(2, 2, 2)])
    assert all(c <= 0 for c in s6[(6,)]) and any(c < 0 for c in s6[(6,)])
    print("suite_2 PASS (n=1..5 clean; n=6 sym 1512 terms; s_(2,2,2) parity violation)")


def suite_3_ec7_mixed_signs():
    p7 = exact_ec_top_symbolic(7)
    assert len(p7) == 6468
    check_symmetry(p7)
    ps7 = list(partitions(7))
    k7 = {lam: kostka_row(lam, ps7) for lam in ps7}
    m7 = {lam: e_to_m_row(lam, ps7) for lam in ps7}
    s7 = expand_basis(p7, 7, ps7, k7)
    e7 = expand_basis(p7, 7, ps7, m7)

    # Exact Schur witness: s_{(3,2,2)} = 168 t^3 r^4 - 1176 t^2 r^5 - 1344 t r^6
    w_s = s7[(3, 2, 2)]
    assert w_s == [0, 0, 0, 0, 168, -1176, -1344], f"got {w_s}"
    assert s7[(3, 3, 1)] == [0, 0, 0, 0, 840, 4200, 3360]
    assert s7[(7,)] == [0, 0, 0, 0, 0, 0, 720]
    assert s7[(2, 2, 2, 1)] == [0, 0, 0, 0, 672, 3696, 3024]
    assert s7[(6, 1)] == [0, 0, 0, 0, 0, -840, -1560]

    # Exact Elementary witness: e_{(3,3,1)} = -168 t^3 r^4 - 504 t^2 r^5 + 4704 t r^6
    w_e = e7[(3, 3, 1)]
    assert w_e == [0, 0, 0, 0, -168, -504, 4704], f"got {w_e}"

    # Verify mixed signs persist under ALL 4 sign changes (t, r) -> (st * t, sr * r)!
    for witness_name, coeffs in (("s_(3,2,2)", w_s), ("e_(3,3,1)", w_e)):
        for st in (1, -1):
            for sr in (1, -1):
                flipped = [
                    c * ipow(st, 7 - dr) * ipow(sr, dr)
                    for dr, c in enumerate(coeffs)
                    if c != 0
                ]
                has_pos = any(x > 0 for x in flipped)
                has_neg = any(x < 0 for x in flipped)
                assert has_pos and has_neg, f"{witness_name} sign-flipped ({st},{sr}): {flipped}"
    print("suite_3 PASS (n=7 sym 6468 terms; s_(3,2,2) & e_(3,3,1) mixed under all sign flips)")


if __name__ == "__main__":
    suite_1_examples_and_bruteforce()
    suite_2_ec6_parity_and_n1_to_5()
    suite_3_ec7_mixed_signs()
    print("ALL SUITES PASS")
