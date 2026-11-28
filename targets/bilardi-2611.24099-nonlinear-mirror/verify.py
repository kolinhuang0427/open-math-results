"""Exact zero-float verifier for targets/bilardi-2611.24099-nonlinear-mirror/.

Checks:
1. Bijectivity of f on {0,1}^2 x {0,1}^2 and exact agreement with its ANF F_2 polynomials.
2. Explicit depth-3, 8-leaf binary protocol tree computing f(w1, w2) correctly on all 16 inputs.
3. Exact exhaustive DP over all subgrids (rmask, cmask) proving:
     I(f) = 3, L_tree(f) = 8,
     I(f^-1) = 4, L_tree(f^-1) = 9.
4. Explicit infinite simultaneous family g_n for n = 2..6: bijectivity, S(g_n) = n + 1,
   and S(g_n^-1) = 2*n.
"""

from functools import lru_cache


FT = [
    [(2, 1), (1, 3), (2, 3), (2, 2)],
    [(0, 1), (1, 1), (1, 0), (1, 2)],
    [(3, 3), (0, 0), (0, 2), (3, 0)],
    [(0, 3), (3, 1), (3, 2), (2, 0)],
]


def eval_anf(w1, w2):
    x1, x0 = (w1 >> 1) & 1, w1 & 1
    y1, y0 = (w2 >> 1) & 1, w2 & 1
    z1 = 1 ^ y0 ^ (y1 & y0) ^ x0 ^ (x0 & y0) ^ (x0 & y1 & y0) ^ (x1 & y1) ^ (x1 & y1 & y0) ^ (x1 & x0 & y0)
    z0 = y0 ^ (y1 & y0) ^ (x0 & y1) ^ x1 ^ (x1 & y1) ^ (x1 & y1 & y0) ^ (x1 & x0) ^ (x1 & x0 & y1)
    u1 = y0 ^ y1 ^ (y1 & y0) ^ (x0 & y0) ^ (x0 & y1) ^ x1 ^ (x1 & y1) ^ (x1 & y1 & y0) ^ (x1 & x0 & y0) ^ (x1 & x0 & y1)
    u0 = 1 ^ (y1 & y0) ^ (x0 & y1) ^ (x0 & y1 & y0) ^ (x1 & y0) ^ (x1 & y1) ^ (x1 & x0 & y0) ^ (x1 & x0 & y1)
    return ((z1 << 1) | z0, (u1 << 1) | u0)


def invert_table(ft):
    n = len(ft)
    inv = [[None] * n for _ in range(n)]
    for a in range(n):
        for b in range(n):
            c, d = ft[a][b]
            assert inv[c][d] is None
            inv[c][d] = (a, b)
    return inv


def run_explicit_protocol_f(w1, w2):
    """Explicit depth-3, 8-leaf binary protocol tree for f, returning (W1, W2, bits, leaf_id)."""
    b1 = 1 if w1 in (0, 1) else 0
    if b1 == 1:
        b2 = 1 if w1 == 0 else 0
        if b2 == 1:
            # w1 == 0
            b3 = 1 if w2 == 1 else 0
            if b3 == 1:
                W1 = 1
                W2 = 3
                leaf = 0
            else:
                W1 = 2
                W2 = {0: 1, 2: 3, 3: 2}[w2]
                leaf = 1
        else:
            # w1 == 1
            b3 = 1 if w2 == 0 else 0
            if b3 == 1:
                W1 = 0
                W2 = 1
                leaf = 2
            else:
                W1 = 1
                W2 = {1: 1, 2: 0, 3: 2}[w2]
                leaf = 3
    else:
        # w1 in {2, 3}
        b2 = 1 if w2 in (0, 3) else 0
        if b2 == 1:
            b3 = 1 if w2 == 0 else 0
            if b3 == 1:
                W1 = {2: 3, 3: 0}[w1]
                W2 = 3
                leaf = 4
            else:
                W1 = {2: 3, 3: 2}[w1]
                W2 = 0
                leaf = 5
        else:
            # w2 in {1, 2}
            b3 = 1 if w1 == 2 else 0
            if b3 == 1:
                W1 = 0
                W2 = {1: 0, 2: 2}[w2]
                leaf = 6
            else:
                W1 = 3
                W2 = {1: 1, 2: 2}[w2]
                leaf = 7
    return W1, W2, 3, leaf


def exact_dp(ft):
    n = len(ft)
    full = (1 << n) - 1

    @lru_cache(maxsize=None)
    def solve(rmask, cmask):
        rows = [a for a in range(n) if (rmask >> a) & 1]
        cols = [b for b in range(n) if (cmask >> b) & 1]
        ok = True
        for a in rows:
            c0 = ft[a][cols[0]][0]
            if any(ft[a][b][0] != c0 for b in cols[1:]):
                ok = False
                break
        if ok:
            for b in cols:
                d0 = ft[rows[0]][b][1]
                if any(ft[a][b][1] != d0 for a in rows[1:]):
                    ok = False
                    break
        if ok:
            return 0, 1
        best_d = 999
        best_l = 999
        if len(rows) > 1:
            r0 = 1 << rows[0]
            rest = rows[1:]
            for sub in range(1 << len(rest)):
                r1 = r0
                for idx, a in enumerate(rest):
                    if (sub >> idx) & 1:
                        r1 |= 1 << a
                r2 = rmask ^ r1
                if r2:
                    d1, l1 = solve(r1, cmask)
                    d2, l2 = solve(r2, cmask)
                    best_d = min(best_d, 1 + max(d1, d2))
                    best_l = min(best_l, l1 + l2)
        if len(cols) > 1:
            c0 = 1 << cols[0]
            rest = cols[1:]
            for sub in range(1 << len(rest)):
                c1 = c0
                for idx, b in enumerate(rest):
                    if (sub >> idx) & 1:
                        c1 |= 1 << b
                c2 = cmask ^ c1
                if c2:
                    d1, l1 = solve(rmask, c1)
                    d2, l2 = solve(rmask, c2)
                    best_d = min(best_d, 1 + max(d1, d2))
                    best_l = min(best_l, l1 + l2)
        return best_d, best_l

    return solve(full, full)


def verify_simultaneous_family(n):
    N = 1 << n

    def inv_L(W2, y):
        if W2 == 0:
            return y
        j = (W2 & -W2).bit_length() - 1
        dot = (y & W2).bit_count() & 1
        if j == n - 1:
            return (y & ~(1 << (n - 1))) | (dot << (n - 1))
        z = y & ~((1 << (n - 1)) | (1 << j))
        z |= dot << (n - 1)
        z |= ((y >> (n - 1)) & 1) << j
        return z

    def fwd_L(W2, z):
        if W2 == 0:
            return z
        j = (W2 & -W2).bit_length() - 1
        if j == n - 1:
            dot = (z >> (n - 1)) & 1
            other = (z & W2 & ~(1 << (n - 1))).bit_count() & 1
            return (z & ~(1 << (n - 1))) | ((dot ^ other) << (n - 1))
        y = z & ~((1 << (n - 1)) | (1 << j))
        y |= ((z >> j) & 1) << (n - 1)
        other = (y & W2 & ~(1 << j)).bit_count() & 1
        y |= (((z >> (n - 1)) & 1) ^ other) << j
        return y

    fwd = [[None] * N for _ in range(N)]
    inv = [[None] * N for _ in range(N)]
    for w1 in range(N):
        s = (w1 >> (n - 1)) & 1
        for w2 in range(N):
            W2 = w2 ^ (s << (n - 1))
            W1 = fwd_L(W2, w1) ^ W2
            assert inv_L(W2, W1 ^ W2) == w1
            assert inv[W1][W2] is None
            fwd[w1][w2] = (W1, W2)
            inv[W1][W2] = (w1, w2)

    r_f = len({tuple(fwd[a][b][1] for b in range(N)) for a in range(N)})
    c_f = len({tuple(fwd[a][b][0] for a in range(N)) for b in range(N)})
    r_i = len({tuple(inv[a][b][1] for b in range(N)) for a in range(N)})
    c_i = len({tuple(inv[a][b][0] for a in range(N)) for b in range(N)})
    s_f = (r_f - 1).bit_length() + (c_f - 1).bit_length()
    s_i = (r_i - 1).bit_length() + (c_i - 1).bit_length()
    assert r_f == 2 and c_f == N and s_f == n + 1
    assert r_i == N and c_i == N and s_i == 2 * n
    return s_f, s_i


def main():
    # 1. Bijectivity + ANF agreement
    inv = invert_table(FT)
    leaves_seen = set()
    for w1 in range(4):
        for w2 in range(4):
            anf_val = eval_anf(w1, w2)
            assert anf_val == FT[w1][w2], (w1, w2, anf_val, FT[w1][w2])
            p_c, p_d, bits, leaf = run_explicit_protocol_f(w1, w2)
            assert (p_c, p_d) == FT[w1][w2]
            assert bits == 3
            assert inv[p_c][p_d] == (w1, w2)
            leaves_seen.add(leaf)
    assert leaves_seen == set(range(8))

    # 2. Exact exhaustive DP on interactive tree depth and leaf count
    d_f, l_f = exact_dp(FT)
    d_inv, l_inv = exact_dp(inv)
    print(f"Interactive f:     depth={d_f}, min_leaves={l_f}")
    print(f"Interactive f^-1:  depth={d_inv}, min_leaves={l_inv}")
    assert (d_f, l_f) == (3, 8)
    assert (d_inv, l_inv) == (4, 9)

    # 3. Simultaneous family g_n for n=2..6
    for n in range(2, 7):
        sf, si = verify_simultaneous_family(n)
        print(f"Simultaneous g_{n}: S(g_{n})={sf}, S(g_{n}^-1)={si}")

    print("PASS")


if __name__ == "__main__":
    main()
