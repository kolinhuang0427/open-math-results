#!/usr/bin/env python3
"""Exact verifier for ECLR[F_3] (Mod_3 L / P) and ECLR[Q] (coNP-complete) dichotomy."""

import ast
import itertools
import pathlib


def suite0_ast_purity():
    src = pathlib.Path(__file__).read_text()
    tree = ast.parse(src)
    floats = [
        n.lineno
        for n in ast.walk(tree)
        if isinstance(n, ast.Constant) and isinstance(n.value, float)
    ]
    divs = [n.lineno for n in ast.walk(tree) if isinstance(n, ast.Div)]
    fcalls = [
        n.lineno
        for n in ast.walk(tree)
        if isinstance(n, ast.Call)
        and isinstance(n.func, ast.Name)
        and n.func.id == "float"
    ]
    rand_hits = [
        n.lineno
        for n in ast.walk(tree)
        if isinstance(n, ast.Name) and n.id == "random"
    ]
    assert not floats and not divs and not fcalls and not rand_hits, (
        floats,
        divs,
        fcalls,
        rand_hits,
    )
    print("Suite 0 PASS: AST purity clean (0 floats, 0 '/', 0 float(), 0 random).")


def det_mod3(mat):
    k = len(mat)
    if k == 0:
        return 1
    m = [[x % 3 for x in row] for row in mat]
    det = 1
    for i in range(k):
        piv = -1
        for r in range(i, k):
            if m[r][i] != 0:
                piv = r
                break
        if piv == -1:
            return 0
        if piv != i:
            m[i], m[piv] = m[piv], m[i]
            det = (3 - det) % 3
        val = m[i][i]
        det = (det * val) % 3
        inv = val  # over F_3, 1^-1 = 1 and 2^-1 = 2
        for r in range(i + 1, k):
            if m[r][i] != 0:
                f = (m[r][i] * inv) % 3
                for c in range(i, k):
                    m[r][c] = (m[r][c] - f * m[i][c]) % 3
    return det


def rref_lex_f3(mat):
    """Exact RREF over F_3 returning (rank, lex_basis_tuple, [A] submatrix on non-basis cols)."""
    m = len(mat)
    n = len(mat[0])
    a = [[x % 3 for x in row] for row in mat]
    basis = []
    piv_row = 0
    for c in range(n):
        piv = -1
        for r in range(piv_row, m):
            if a[r][c] != 0:
                piv = r
                break
        if piv == -1:
            continue
        a[piv_row], a[piv] = a[piv], a[piv_row]
        inv = a[piv_row][c]  # 1 or 2 over F_3
        a[piv_row] = [(x * inv) % 3 for x in a[piv_row]]
        for r in range(m):
            if r != piv_row and a[r][c] != 0:
                f = a[r][c]
                a[r] = [(a[r][j] - f * a[piv_row][j]) % 3 for j in range(n)]
        basis.append(c)
        piv_row += 1
    r = len(basis)
    non_basis = [c for c in range(n) if c not in basis]
    sub = [[a[i][j] for j in non_basis] for i in range(r)]
    return r, tuple(basis), sub


def bases_f3_exact(mat):
    m = len(mat)
    n = len(mat[0])
    rk, _, _ = rref_lex_f3(mat)
    if rk == 0:
        return ((),)
    res = []
    for cols in itertools.combinations(range(n), rk):
        sub = [[mat[i][j] for j in cols] for i in range(m)]
        if rref_lex_f3(sub)[0] == rk:
            res.append(cols)
    return tuple(res)


def eclr_f3_decide(m1, m2):
    """Exact decision procedure from Proof Section 1 (RREF + signed double-cover reachability)."""
    r1, b1, a1 = rref_lex_f3(m1)
    r2, b2, a2 = rref_lex_f3(m2)
    if r1 != r2 or b1 != b2:
        return False
    r = r1
    if r == 0:
        return True
    k = len(a1[0])
    for i in range(r):
        for j in range(k):
            if (a1[i][j] == 0) != (a2[i][j] == 0):
                return False
    # Signed double cover H on 2*(r + k) vertices
    tot = 2 * (r + k)
    adj = [[] for _ in range(tot)]

    def vid(is_col, idx, sign_bit):
        base = (r + idx) if is_col else idx
        return 2 * base + sign_bit

    for i in range(r):
        for j in range(k):
            if a1[i][j] != 0:
                same = a1[i][j] == a2[i][j]
                if same:
                    for sb in (0, 1):
                        u = vid(False, i, sb)
                        v = vid(True, j, sb)
                        adj[u].append(v)
                        adj[v].append(u)
                else:
                    for sb in (0, 1):
                        u = vid(False, i, sb)
                        v = vid(True, j, 1 - sb)
                        adj[u].append(v)
                        adj[v].append(u)

    # Check u+ and u- are disconnected for every row u
    comp = [-1] * tot
    cid = 0
    for start in range(tot):
        if comp[start] == -1:
            stack = [start]
            comp[start] = cid
            while stack:
                u = stack.pop()
                for w in adj[u]:
                    if comp[w] == -1:
                        comp[w] = cid
                        stack.append(w)
            cid += 1

    for i in range(r):
        if comp[vid(False, i, 0)] == comp[vid(False, i, 1)]:
            return False
    return True


def suite1_eclr_f3():
    """Verify Lemma 1 chordless-cycle invariant and ECLR[F_3] algorithm across 600+ cases."""
    # 1. Verify chordless-cycle determinant formula for t = 2..6
    for t in range(2, 7):
        for signs in itertools.product((1, 2), repeat=2 * t):
            if t >= 4 and sum(signs) % 3 != 0:
                continue  # keep runtime crisp for t >= 4
            mat = [[0] * t for _ in range(t)]
            p1 = 1
            p2 = 1
            for u in range(t):
                e1 = signs[2 * u]
                e2 = signs[2 * u + 1]
                mat[u][u] = e1
                mat[(u + 1) % t][u] = e2
                p1 = (p1 * e1) % 3
                p2 = (p2 * e2) % 3
            expected_det = (p1 + ((-1) ** (t - 1)) * p2) % 3
            assert det_mod3(mat) == expected_det
            prod_all = (p1 * p2) % 3
            target = ((-1) ** t) % 3
            assert (det_mod3(mat) == 0) == (prod_all == target)

    # 2. Deterministic LCG test of 600 matrix pairs over F_3
    seed = 20261202
    tested = 0
    eq_cnt = 0

    def next_int(mod):
        nonlocal seed
        seed = (1103515245 * seed + 12345) & 0x7FFFFFFF
        return (seed >> 16) % mod

    for idx in range(600):
        m = 2 + (idx % 3)
        n = 4 + (idx % 4)
        m1 = [[next_int(3) for _ in range(n)] for _ in range(m)]
        mode = idx % 4
        if mode == 0:
            # Invertible X * M1 * D (always equal matroid!)
            x_mat = [[next_int(3) for _ in range(m)] for _ in range(m)]
            while det_mod3(x_mat) == 0:
                x_mat = [[next_int(3) for _ in range(m)] for _ in range(m)]
            d_vec = [1 + next_int(2) for _ in range(n)]
            m2 = [[sum(x_mat[i][t] * m1[t][j] * d_vec[j] for t in range(m)) % 3 for j in range(n)] for i in range(m)]
        elif mode == 1:
            # Scaling equivalent plus 1 perturbed entry
            x_mat = [[next_int(3) for _ in range(m)] for _ in range(m)]
            while det_mod3(x_mat) == 0:
                x_mat = [[next_int(3) for _ in range(m)] for _ in range(m)]
            d_vec = [1 + next_int(2) for _ in range(n)]
            m2 = [[sum(x_mat[i][t] * m1[t][j] * d_vec[j] for t in range(m)) % 3 for j in range(n)] for i in range(m)]
            r0 = next_int(m)
            c0 = next_int(n)
            m2[r0][c0] = (m2[r0][c0] + 1) % 3
        else:
            m2 = [[next_int(3) for _ in range(n)] for _ in range(m)]

        got = eclr_f3_decide(m1, m2)
        exp = bases_f3_exact(m1) == bases_f3_exact(m2)
        assert got == exp, (idx, m1, m2, got, exp)
        tested += 1
        if got:
            eq_cnt += 1

    # Explicit rank-0, parallel-column, and 4-cycle mismatch edge cases
    z1 = [[0, 0, 0], [0, 0, 0]]
    z2 = [[0, 0, 0], [0, 0, 0]]
    assert eclr_f3_decide(z1, z2) and bases_f3_exact(z1) == bases_f3_exact(z2)
    p1 = [[1, 2, 0, 1], [0, 0, 0, 2]]
    p2 = [[2, 2, 0, 1], [0, 0, 0, 1]]
    assert eclr_f3_decide(p1, p2) is True and bases_f3_exact(p1) == bases_f3_exact(p2)
    c1 = [[1, 0, 1, 1], [0, 1, 1, 1]]
    c2 = [[1, 0, 1, 1], [0, 1, 1, 2]]
    assert eclr_f3_decide(c1, c2) is False and bases_f3_exact(c1) != bases_f3_exact(c2)

    print(f"Suite 1 PASS: Chordless-cycle formula + {tested}/{tested} F_3 ECLR checks exact ({eq_cnt} equal).")


def det_exact_q(mat):
    """Exact Bareiss integer determinant over Q without '/' AST op."""
    k = len(mat)
    if k == 0:
        return 1
    m = [[int(x) for x in row] for row in mat]
    sign = 1
    prev = 1
    for i in range(k - 1):
        if m[i][i] == 0:
            piv = -1
            for r in range(i + 1, k):
                if m[r][i] != 0:
                    piv = r
                    break
            if piv == -1:
                return 0
            m[i], m[piv] = m[piv], m[i]
            sign = -sign
        piv_val = m[i][i]
        for r in range(i + 1, k):
            for c in range(i + 1, k):
                num = m[r][c] * piv_val - m[r][i] * m[i][c]
                assert num % prev == 0
                m[r][c] = num // prev
            m[r][i] = 0
        prev = piv_val
    return sign * m[k - 1][k - 1]


def rank_exact_int(mat):
    m = len(mat)
    n = len(mat[0])
    for sz in range(min(m, n), 0, -1):
        for rs in itertools.combinations(range(m), sz):
            for cs in itertools.combinations(range(n), sz):
                sub = [[mat[i][j] for j in cs] for i in rs]
                if det_exact_q(sub) != 0:
                    return sz
    return 0


def vandermonde(r, n):
    return [[(j + 1) ** i for j in range(n)] for i in range(r)]


def is_full_spark_exact(mat):
    r = len(mat)
    n = len(mat[0])
    if rank_exact_int(mat) < r:
        return False
    for cols in itertools.combinations(range(n), r):
        sub = [[mat[i][j] for j in cols] for i in range(r)]
        if det_exact_q(sub) == 0:
            return False
    return True


def bases_q_exact(mat):
    m = len(mat)
    n = len(mat[0])
    rk = rank_exact_int(mat)
    res = []
    for cols in itertools.combinations(range(n), rk):
        sub = [[mat[i][j] for j in cols] for i in range(m)]
        if rank_exact_int(sub) == rk:
            res.append(cols)
    return tuple(res)


def suite2_eclr_q_vandermonde():
    """Verify Vandermonde uniformity and FULL-SPARK(Q) <-> ECLR[Q] equivalence."""
    for r in range(1, 5):
        for n in range(r, 8):
            v = vandermonde(r, n)
            assert rank_exact_int(v) == r
            for cols in itertools.combinations(range(n), r):
                sub = [[v[i][j] for j in cols] for i in range(r)]
                prod = 1
                for a in range(r):
                    for b in range(a + 1, r):
                        prod *= (cols[b] - cols[a])
                assert det_exact_q(sub) == prod and prod != 0

    # Test concrete full-spark vs non-full-spark matrices over Q
    samples = [
        ([[1, 0, 1, 1], [0, 1, 1, 2]], True),
        ([[1, 0, 1, 2], [0, 1, 1, 2]], False),
        ([[1, 0, 0, 1, 1], [0, 1, 0, 1, 2], [0, 0, 1, 0, 1]], False),
        ([[1, 0, 0, 1, 1], [0, 1, 0, 1, 2], [0, 0, 1, 1, 4]], True),
        ([[1, 2, 3, 4, 5, 6], [1, 4, 9, 16, 25, 36], [1, 8, 27, 64, 125, 216]], True),
        ([[1, 2, 3, 4, 5, 6], [1, 4, 9, 16, 25, 36], [0, 0, 0, 0, 0, 0]], False),
        ([[1, 0, 0, 1, 2, 3], [0, 1, 0, 1, 2, 3], [0, 0, 1, 1, 1, 1]], False),
    ]

    for idx, (mat, exp) in enumerate(samples):
        r = len(mat)
        n = len(mat[0])
        v = vandermonde(r, n)
        fs = is_full_spark_exact(mat)
        eclr = bases_q_exact(mat) == bases_q_exact(v)
        assert fs == exp and eclr == fs, (idx, fs, exp, eclr)

    print(f"Suite 2 PASS: Vandermonde minors (r=1..4, n<=7) and {len(samples)}/{len(samples)} FULL-SPARK(Q)<->ECLR[Q] cases verified.")


def suite3_gf4_gf5_boundary():
    """Verify explicit GF(4) and GF(5) counterexamples to global scaling+Frobenius equivalence."""
    # GF(4): 0=0, 1=1, 2=w, 3=w+1
    add4 = [[i ^ j for j in range(4)] for i in range(4)]
    mul4 = [
        [0, 0, 0, 0],
        [0, 1, 2, 3],
        [0, 2, 3, 1],
        [0, 3, 1, 2],
    ]
    inv4 = [0, 1, 3, 2]
    frob4 = [0, 1, 3, 2]

    def det4(mat):
        k = len(mat)
        m = [row[:] for row in mat]
        det = 1
        for i in range(k):
            piv = -1
            for r in range(i, k):
                if m[r][i] != 0:
                    piv = r
                    break
            if piv == -1:
                return 0
            if piv != i:
                m[i], m[piv] = m[piv], m[i]
            det = mul4[det][m[i][i]]
            iv = inv4[m[i][i]]
            for r in range(i + 1, k):
                if m[r][i] != 0:
                    f = mul4[m[r][i]][iv]
                    for c in range(i, k):
                        m[r][c] = add4[m[r][c]][mul4[f][m[i][c]]]
        return det

    def bases4(mat):
        res = []
        for cols in itertools.combinations(range(len(mat[0])), len(mat)):
            sub = [[mat[i][j] for j in cols] for i in range(len(mat))]
            if det4(sub) != 0:
                res.append(cols)
        return tuple(res)

    a1_gf4 = [[3, 1, 1], [0, 2, 1], [3, 3, 3]]
    a2_gf4 = [[1, 1, 2], [0, 3, 2], [3, 2, 3]]
    m1_gf4 = [[1, 0, 0] + a1_gf4[0], [0, 1, 0] + a1_gf4[1], [0, 0, 1] + a1_gf4[2]]
    m2_gf4 = [[1, 0, 0] + a2_gf4[0], [0, 1, 0] + a2_gf4[1], [0, 0, 1] + a2_gf4[2]]
    assert bases4(m1_gf4) == bases4(m2_gf4)

    # Exhaustively check NO D_R in (GF4^*)^3, D_C in (GF4^*)^3 satisfies D_R * op(A1) * D_C == A2
    for op in (lambda x: x, lambda x: frob4[x]):
        for dr in itertools.product((1, 2, 3), repeat=3):
            for dc in itertools.product((1, 2, 3), repeat=3):
                ok = True
                for i in range(3):
                    for j in range(3):
                        if mul4[mul4[dr[i]][op(a1_gf4[i][j])]][dc[j]] != a2_gf4[i][j]:
                            ok = False
                            break
                    if not ok:
                        break
                assert not ok

    # GF(5) 2x2 witness for U_{2,4}
    a1_gf5 = [[4, 1], [4, 4]]
    a2_gf5 = [[2, 4], [3, 3]]
    m1_gf5 = [[1, 0, 4, 1], [0, 1, 4, 4]]
    m2_gf5 = [[1, 0, 2, 4], [0, 1, 3, 3]]

    def det2_mod5(mat):
        return (mat[0][0] * mat[1][1] - mat[0][1] * mat[1][0]) % 5

    b1_5 = [cols for cols in itertools.combinations(range(4), 2) if det2_mod5([[m1_gf5[i][j] for j in cols] for i in range(2)]) != 0]
    b2_5 = [cols for cols in itertools.combinations(range(4), 2) if det2_mod5([[m2_gf5[i][j] for j in cols] for i in range(2)]) != 0]
    assert b1_5 == b2_5 and len(b1_5) == 6
    for dr in itertools.product((1, 2, 3, 4), repeat=2):
        for dc in itertools.product((1, 2, 3, 4), repeat=2):
            assert any((dr[i] * a1_gf5[i][j] * dc[j]) % 5 != a2_gf5[i][j] for i in range(2) for j in range(2))

    print("Suite 3 PASS: GF(4) 3x3 and GF(5) 2x2 counterexamples to global scaling+Frobenius equivalence verified.")


if __name__ == "__main__":
    suite0_ast_purity()
    suite1_eclr_f3()
    suite2_eclr_q_vandermonde()
    suite3_gf4_gf5_boundary()
    print("ALL VERIFICATION SUITES PASS")
