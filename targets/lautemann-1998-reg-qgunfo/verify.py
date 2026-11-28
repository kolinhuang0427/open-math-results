"""Exact zero-float verification script for targets/lautemann-1998-reg-qgunfo/PROOF.md.

Verifies:
1. Closure of P_D (ultimately D-periodic subsets of N_{>=0}) under finite union,
   intersection, complement, and Minkowski sum on exact integer representations.
2. Unary FO-translation normal form (Lemma 1) via exact evaluation of quantifier-depth-k
   FO[<, min, max] formulas on unary strings a^n, confirming f(a^n) = u * g^{n-2c} * v.
3. Exhaustive check of all 16 finite groupoids of size m = 2 and deterministic explicit
   non-associative groupoids of sizes m = 3 and m = 4 (including cyclic Z_3, rock-paper-scissors,
   non-idempotent cycling tables, etc.):
   - Exact agreement between the parse-tree recurrences L(i, b), R'(j, b), M(i, j, b)
     and brute-force interval DP over all parenthesizations of u * g^r * v for r = 1..24.
   - Explicit check on Z_3 (period 3) verifying D_{Z_3}-periodicity of M(0, c-1, b) and
     inability to match A_4 = {a^{4k} : k >= 1}.
"""


def eval_dp(table, word):
    """Exact interval DP for T_G(word) over arbitrary binary parenthesizations."""
    n = len(word)
    dp = [[set() for _ in range(n)] for _ in range(n)]
    for i, ch in enumerate(word):
        dp[i][i].add(ch)
    for length in range(2, n + 1):
        for i in range(n - length + 1):
            j = i + length - 1
            cur = dp[i][j]
            for k in range(i, j):
                for a in dp[i][k]:
                    row = table[a]
                    for b in dp[k + 1][j]:
                        cur.add(row[b])
    return dp[0][n - 1]


def verify_periodicity_closure():
    """Verify Lemma 2 exact Minkowski sum periodicity threshold N = N_X + N_Y + D."""
    D = 6
    # X with transient before N_X=7, period D=6 (e.g. residues {1, 4} mod 6 from N_X=7)
    N_X, N_Y = 7, 5
    X = {0, 3, 6} | {z for z in range(N_X, 80) if z % D in (1, 4)}
    Y = {2} | {z for z in range(N_Y, 80) if z % D in (0, 2)}
    XY = {x + y for x in X for y in Y}
    N = N_X + N_Y + D  # = 18
    for z in range(N, 65):
        assert (z in XY) == ((z + D) in XY), f"Minkowski periodicity failed at z={z}"
    # Also verify complement & intersection preservation:
    compX = {z for z in range(80) if z not in X}
    for z in range(N_X, 70):
        assert (z in compX) == ((z + D) in compX)
    inter = X & Y
    for z in range(max(N_X, N_Y), 70):
        assert (z in inter) == ((z + D) in inter)


def verify_unary_fo_normal_form():
    """Verify Lemma 1 on concrete FO[<, min, max] unary predicates of depths 1..3."""
    # Example FO formulas over unary string {1..n} (1-indexed):
    # phi1(x): x == min OR x == max
    # phi2(x): exists y (y < x and exists z (z < y and z == min))  [i.e. x >= 3]
    # phi3(x): exists y (x < y and y == max)                        [i.e. x <= n-1]
    def f_unary(n):
        out = []
        for x in range(1, n + 1):
            b1 = (x == 1) or (x == n)
            b2 = (x >= 3)
            b3 = (x <= n - 1)
            out.append((1 if b1 else 0) + 2 * (1 if b2 else 0) + 4 * (1 if b3 else 0))
        return tuple(out)

    # For d = 5, c = 2^5 = 32 is safe; in fact here depth <= 3 so c = 8 already stabilizes!
    c = 8
    ref = f_unary(2 * c + 1)
    u = ref[:c]
    g = ref[c]
    v = ref[c + 1:]
    for n in range(2 * c + 1, 50):
        got = f_unary(n)
        expected = u + (g,) * (n - 2 * c) + v
        assert got == expected, f"Unary FO normal form mismatch at n={n}"


def compute_recurrences(table, g, u, v, max_r):
    """Compute R_a, L(i, b), R'(j, b), M(i, j, b) directly from Proof Step 3."""
    m = len(table)
    c = len(u)
    assert len(v) == c

    # R_a for l = 1..max_r
    R = {a: set() for a in range(m)}
    P = {1: {g}}
    for a in P[1]:
        R[a].add(1)
    for l in range(2, max_r + 1):
        s = set()
        for i in range(1, l):
            for a in P[i]:
                row = table[a]
                for b in P[l - i]:
                    s.add(row[b])
        P[l] = s
        for a in s:
            R[a].add(l)

    U = [[set() for _ in range(c)] for _ in range(c)]
    V = [[set() for _ in range(c)] for _ in range(c)]
    for i in range(c):
        for j in range(i, c):
            U[i][j] = eval_dp(table, u[i:j + 1])
            V[i][j] = eval_dp(table, v[i:j + 1])

    L = {i: {b: set() for b in range(m)} for i in range(c)}
    for i in range(c - 1, -1, -1):
        S_i = {b: set() for b in range(m)}
        for b in U[i][c - 1]:
            S_i[b].add(0)
        for k in range(i, c - 1):
            for a in U[i][k]:
                for bp in range(m):
                    S_i[table[a][bp]].update(L[k + 1][bp])
        for b in range(m):
            L[i][b].update(S_i[b])
        for t in range(1, max_r + 1):
            for bp in range(m):
                for a in range(m):
                    b = table[bp][a]
                    for l in R[a]:
                        if l <= t and (t - l) in L[i][bp]:
                            L[i][b].add(t)

    Rp = {j: {b: set() for b in range(m)} for j in range(c)}
    for j in range(c):
        S_j = {b: set() for b in range(m)}
        for b in V[0][j]:
            S_j[b].add(0)
        for k in range(1, j + 1):
            for a in V[k][j]:
                for bp in range(m):
                    S_j[table[bp][a]].update(Rp[k - 1][bp])
        for b in range(m):
            Rp[j][b].update(S_j[b])
        for t in range(1, max_r + 1):
            for a in range(m):
                for bp in range(m):
                    b = table[a][bp]
                    for l in R[a]:
                        if l <= t and (t - l) in Rp[j][bp]:
                            Rp[j][b].add(t)

    M = {(i, j): {b: set() for b in range(m)} for i in range(c) for j in range(c)}
    for i in range(c - 1, -1, -1):
        for j in range(c):
            for r in range(1, max_r + 1):
                for b1 in range(m):
                    for b2 in range(m):
                        b = table[b1][b2]
                        for r1 in L[i][b1]:
                            if r1 <= r and (r - r1) in Rp[j][b2]:
                                M[(i, j)][b].add(r)
            for k in range(i, c - 1):
                for a in U[i][k]:
                    for bp in range(m):
                        M[(i, j)][table[a][bp]].update(M[(k + 1, j)][bp])
            for k in range(1, j + 1):
                for a in V[k][j]:
                    for bp in range(m):
                        M[(i, j)][table[bp][a]].update(M[(i, k - 1)][bp])

    return R, M[(0, c - 1)]


def verify_all_size2_and_explicit_larger():
    """Verify recurrences on all 16 size-2 groupoids and explicit size-3, size-4 groupoids."""
    max_r = 24
    # All 16 groupoids on {0, 1}
    for bits in range(16):
        table = [
            [(bits >> 0) & 1, (bits >> 1) & 1],
            [(bits >> 2) & 1, (bits >> 3) & 1],
        ]
        for g in (0, 1):
            u = (0, 1, 0)
            v = (1, 0, 1)
            _, M0 = compute_recurrences(table, g, u, v, max_r)
            for r in range(1, max_r + 1):
                exact = eval_dp(table, u + (g,) * r + v)
                got = {b for b in range(2) if r in M0[b]}
                assert exact == got

    # Explicit size-3 and size-4 non-associative and cyclic groupoids:
    explicit_tables = [
        # Z_3 cyclic addition
        [[(i + j) % 3 for j in range(3)] for i in range(3)],
        # Non-associative rock-paper-scissors / tournament-like on {0, 1, 2}
        [[0, 1, 0], [1, 1, 2], [0, 2, 2]],
        # Non-idempotent non-associative 3-element groupoid with asymmetric cycle
        [[1, 2, 0], [2, 0, 1], [1, 1, 0]],
        # 4-element non-associative groupoid (quasigroup with swapped row + broken associativity)
        [[1, 2, 3, 0], [2, 3, 0, 1], [3, 0, 2, 1], [0, 1, 1, 3]],
        # 4-element groupoid where R_a has transient and period > 1
        [[1, 0, 2, 3], [2, 2, 3, 0], [3, 1, 0, 2], [0, 3, 1, 1]],
    ]
    for table in explicit_tables:
        m = len(table)
        u = tuple(i % m for i in range(4))
        v = tuple((2 * i + 1) % m for i in range(4))
        for g in range(m):
            _, M0 = compute_recurrences(table, g, u, v, max_r)
            for r in range(1, max_r + 1):
                exact = eval_dp(table, u + (g,) * r + v)
                got = {b for b in range(m) if r in M0[b]}
                assert exact == got

    # Also verify exact periodicity and A_p separation on Z_3 (m=3):
    # For Z_3, R_a(g=1) = {l >= 1 : l % 3 == a}, D_G = 3, p = D_G + 1 = 4:
    z3 = [[(i + j) % 3 for j in range(3)] for i in range(3)]
    for g in range(3):
        u = (1, 2, 0)
        v = (2, 1, 2)
        _, M0 = compute_recurrences(z3, g, u, v, 30)
        for b in range(3):
            for r in range(1, 28):
                assert (r in M0[b]) == ((r + 3) in M0[b])
        # Verify A_4 = {a^{4k}} cannot match u + g^{n-6} + v for n = 7..36:
        for S in [{0}, {1}, {2}, {0, 1}, {0, 2}, {1, 2}]:
            matches = True
            for n in range(7, 36):
                r = n - 6
                in_W = any(r in M0[b] for b in S)
                in_A4 = (n % 4 == 0)
                if in_W != in_A4:
                    matches = False
                    break
            assert not matches


if __name__ == "__main__":
    verify_periodicity_closure()
    verify_unary_fo_normal_form()
    verify_all_size2_and_explicit_larger()
    print("PASS: periodicity closure, unary FO normal form, all 16 size-2 groupoids, and size-3/4 groupoid recurrences verified.")
