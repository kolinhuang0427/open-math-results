"""Pure-exact zero-float verifier for Zhang (arXiv:1012.5141) Item 2 asymptotic bounds.

Zero floats, zero complex, zero ast.Div ('/' operator), stdlib-only, PYTHONHASHSEED-invariant.
Includes an inline AST self-audit before running all proofs/checks.
"""

import ast
import itertools
import signal
import sys
from fractions import Fraction

signal.alarm(30)


def ast_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError(f"Forbidden float/complex constant: {node.value!r}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            raise AssertionError(f"Forbidden ast.Div at line {node.lineno}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("float", "complex", "eval", "exec"):
                raise AssertionError(f"Forbidden call: {node.func.id}")


def F(num, den=1):
    return Fraction(num, den)


def f_div(x, y):
    # Exact Fraction division without ast.Div
    return Fraction(x.numerator * y.denominator, x.denominator * y.numerator)


def verify_symplectic_pg(m):
    n = (1 << (2 * m)) - 1
    s = (1 << (2 * m - 1)) - 1
    lam = (1 << (2 * m - 2)) - 1
    vecs = [v for v in itertools.product((0, 1), repeat=2 * m) if any(v)]
    assert len(vecs) == n

    def omega(u, v):
        acc = 0
        for r in range(m):
            acc ^= (u[2 * r] & v[2 * r + 1]) ^ (u[2 * r + 1] & v[2 * r])
        return acc

    H = [[1 if omega(u, v) == 0 else 0 for v in vecs] for u in vecs]
    # 1. Symmetry, diagonal = 1, row/col sum = s, H^2 = (s - lam)I + lam J
    for i in range(n):
        assert H[i][i] == 1
        assert sum(H[i]) == s
        assert sum(H[r][i] for r in range(n)) == s
        for j in range(i, n):
            assert H[i][j] == H[j][i]
            dot = sum(H[i][k] * H[k][j] for k in range(n))
            assert dot == (s if i == j else lam)

    # 2. CE validity for symmetric game (I_n, I_n) AND (I_n, J_n)
    # p_{ij} = H_{ij} / (n * s): P1 requires p_{ii} >= p_{i,i'}, P2 requires p_{jj} >= p_{i,j}
    assert sum(sum(row) for row in H) == n * s
    for i in range(n):
        for j in range(n):
            assert H[i][i] >= H[i][j]
            assert H[j][j] >= H[i][j]

    # 3. Exact rational orthogonal matrix W = a H + b J_n in O(n, Q)
    a = F(1, 1 << (m - 1))
    b = f_div(F(1) - a * s, F(n))
    assert a * a * (s - lam) == 1
    assert a * s + b * n == 1
    assert a + b == F(1, (1 << m) - 1)

    W = [[a * H[i][j] + b for j in range(n)] for i in range(n)]
    # Check symmetry and W * W^T == I_n directly entrywise
    for i in range(n):
        for j in range(i, n):
            assert W[i][j] == W[j][i]
            dot = sum(W[i][k] * W[j][k] for k in range(n))
            assert dot == (1 if i == j else 0)

    # 4. Exact classical and quantum payoffs (sqrt(n*s*p_{ki}) = H_{ki} in {0, 1})
    cl = F(sum(H[i][i] for i in range(n)), n * s)
    qu_num = sum((sum(W[i][k] * H[k][i] for k in range(n))) ** 2 for i in range(n))
    qu = qu_num * F(1, n * s)
    assert cl == F(1, s)
    assert qu == F(s, ((1 << m) - 1) ** 2)
    mul = f_div(qu, cl)
    assert mul == F(s * s, ((1 << m) - 1) ** 2)
    assert mul > F(n, 4)

    # 5. Check zero-padding to n' = n + 2 preserves CE, sum E_i = I_{n'}, and exact payoffs
    npad = n + 2
    Hpad = [[H[i][j] if (i < n and j < n) else 0 for j in range(npad)] for i in range(npad)]
    for i in range(npad):
        for j in range(npad):
            assert Hpad[i][i] >= Hpad[i][j] and Hpad[j][j] >= Hpad[i][j]
    # Padded POVM: E_i = diag(w_i w_i^T, 0) for i < n-1, diag(w_{n-1} w_{n-1}^T, I_2) for i=n-1, 0 for i>=n
    for i in range(npad):
        for j in range(npad):
            total_ij = sum(
                (W[u][i] * W[u][j] if (i < n and j < n) else F(0))
                + (F(1) if (u == n - 1 and i >= n and i == j) else F(0))
                for u in range(n)
            )
            assert total_ij == (1 if i == j else 0)
    cl_pad = F(sum(Hpad[i][i] for i in range(npad)), n * s)
    qu_pad = sum((sum(W[i][k] * Hpad[k][i] for k in range(n))) ** 2 for i in range(n)) * F(1, n * s)
    assert cl_pad == cl and qu_pad == qu

    print(
        f"THEOREM_A m={m} n={n:2d} s={s:2d} lam={lam:2d}: "
        f"cl={cl} qu={qu} add={qu - cl} mul={mul} (> n/4={F(n, 4)}) pad_ok=True PASS"
    )


def verify_affine_ag(q):
    # Exact arithmetic in Q(sqrt(q)): (a, b) represents a + b * sqrt(q)
    def add_q(x, y):
        return (x[0] + y[0], x[1] + y[1])

    def mul_q(x, y):
        return (x[0] * y[0] + q * x[1] * y[1], x[0] * y[1] + x[1] * y[0])

    n = q * q
    pts = [(x, y) for x in range(q) for y in range(q)]
    H = [[1 if (y - c) % q == (a * (x - a)) % q else 0 for (a, c) in pts] for (x, y) in pts]

    # 1. Diag = 1, row/col sum = q, CE for (I_n, J_n), and exact H H^T
    assert sum(sum(row) for row in H) == n * q
    for i, (x, y) in enumerate(pts):
        assert H[i][i] == 1
        assert sum(H[i]) == q
        assert sum(H[r][i] for r in range(n)) == q
        for j, (xp, yp) in enumerate(pts):
            assert H[i][i] >= H[i][j]  # Player 1 CE for I_n (Player 2 trivial for J_n)
            dot = sum(H[i][k] * H[j][k] for k in range(n))
            exp = q if i == j else (0 if x == xp else 1)
            assert dot == exp

    # 2. Orthogonal projections P0, P1, P2 summing to I_n
    P0 = [[F(1, n) for _ in range(n)] for _ in range(n)]
    B = [[F(1, q) if pts[i][0] == pts[j][0] else F(0) for j in range(n)] for i in range(n)]
    P1 = [[B[i][j] - P0[i][j] for j in range(n)] for i in range(n)]
    P2 = [[(F(1) if i == j else F(0)) - B[i][j] for j in range(n)] for i in range(n)]

    projs = (P0, P1, P2)
    for a_idx in range(3):
        Pa = projs[a_idx]
        for i in range(n):
            for j in range(n):
                assert Pa[i][j] == Pa[j][i]
        for b_idx in range(a_idx, 3):
            Pb = projs[b_idx]
            for i in range(n):
                for j in range(n):
                    prod = sum(Pa[i][k] * Pb[k][j] for k in range(n))
                    exp = Pa[i][j] if a_idx == b_idx else F(0)
                    assert prod == exp

    # 3. Verify P0 + P1 + P2 = I_n, G = (1/q) H H^T = q P0 + P2, and P1 H = 0
    for i in range(n):
        for j in range(n):
            assert P0[i][j] + P1[i][j] + P2[i][j] == (1 if i == j else 0)
            g_ij = F(sum(H[i][k] * H[j][k] for k in range(n)), q)
            assert g_ij == q * P0[i][j] + P2[i][j]
            assert sum(P1[i][k] * H[k][j] for k in range(n)) == 0

    # 4. Verify sum_{i=1}^n E_i == I_n entrywise, where
    #    E_i = G^{+1/2} |v_i><v_i| G^{+1/2} + (1/n) P1 (rank-1 PSD + PSD proj!),
    #    G^{+1/2} = (sqrt(q)/q) P0 + P2, |v_i> = H[:, i] / sqrt(q).
    #    Notice w_i := G^{+1/2} |v_i> = (1/n) * 1 + (1/sqrt(q)) * (H[:, i] - (1/q) * 1),
    #    so in w_i w_i^T the rational part is (1/n^2) J + (1/q) u_i u_i^T and the sqrt(q) part
    #    is (1/(n*q)) * (1 u_i^T + u_i 1^T), where u_i = H[:, i] - (1/q) * 1.
    for i in range(n):
        assert sum(F(H[i][k]) - F(1, q) for k in range(n)) == 0
    for i in range(n):
        for j in range(n):
            rat_sum = F(0)
            sq_sum = F(0)
            for k in range(n):
                u_ik = F(H[i][k]) - F(1, q)
                u_jk = F(H[j][k]) - F(1, q)
                rat_sum += F(1, n * n) + F(1, q) * u_ik * u_jk
                sq_sum += F(1, n * q) * (u_ik + u_jk)
            assert sq_sum == 0
            assert rat_sum + P1[i][j] == (1 if i == j else 0)

    # 5. Exact payoff in Q(sqrt(q)):
    #    <h_i | G^{+1/2} | h_i> = (sqrt(q)/q) * (q^2/q^2) * q + (q - 1) = (q - 1) + (1/q) * sqrt(q)
    #    Actually h_dot_1 = q => <h_i | P0 | h_i> = q^2 / n = 1, so (sqrt(q)/q) * 1 = (1/q)*sqrt(q).
    #    And <h_i | P2 | h_i> = h_dot_h - (1/q) * h_dot_1 = q - 1.
    #    Then <v_i | G^{+1/2} | v_i> = (1/q) * ((q - 1) + (1/q)*sqrt(q)) = (q-1)/q + (1/n)*sqrt(q).
    dot_q = (F(q - 1, q), F(1, n))
    qu_q = mul_q(dot_q, dot_q)
    acc = (F(0), F(0))
    for i in range(n):
        h_dot_1 = sum(H[r][i] for r in range(n))
        h_dot_h = sum(H[r][i] * H[r][i] for r in range(n))
        h_dot_p2 = sum(F(H[r][i]) * sum(P2[r][k] * H[k][i] for k in range(n)) for r in range(n))
        d = (h_dot_p2, F(h_dot_1, n))
        acc = add_q(acc, mul_q(d, d))
    scale = F(1, n * q * q)
    qu_direct = (acc[0] * scale, acc[1] * scale)
    assert qu_direct == qu_q

    cl = F(1, q)
    # Verify exact closed form: 1 - 2/q + 2(q-1)/q^{5/2} + 1/q^2 + 1/q^3
    assert qu_q[0] == F(1) - F(2, q) + F(1, q * q) + F(1, q * q * q)
    assert qu_q[1] == F(2 * (q - 1), q * q * q)
    assert qu_q[0] > F(q - 2, q) and qu_q[1] > 0
    assert qu_q[0] - cl > F(q - 3, q) and qu_q[1] > 0

    # 6. Check zero-padding to n' = n + 2 preserves CE, sum E_i = I_{n'}, and exact payoffs
    npad = n + 2
    Hpad = [[H[i][j] if (i < n and j < n) else 0 for j in range(npad)] for i in range(npad)]
    for i in range(npad):
        for j in range(npad):
            assert Hpad[i][i] >= Hpad[i][j]
    # Padded POVM: E_i = diag(E_i^(0), 0) for i < n-1, diag(E_{n-1}^(0), I_2) for i=n-1, 0 for i>=n
    for i in range(npad):
        for j in range(npad):
            rat_pad = F(0)
            sq_pad = F(0)
            for k in range(n):
                if i < n and j < n:
                    u_ik = F(H[i][k]) - F(1, q)
                    u_jk = F(H[j][k]) - F(1, q)
                    rat_pad += F(1, n * n) + F(1, q) * u_ik * u_jk + F(1, n) * P1[i][j]
                    sq_pad += F(1, n * q) * (u_ik + u_jk)
                elif k == n - 1 and i >= n and i == j:
                    rat_pad += F(1)
            assert sq_pad == 0
            assert rat_pad == (1 if i == j else 0)
    cl_pad = F(sum(Hpad[i][i] for i in range(npad)), n * q)
    assert cl_pad == F(1, q)

    print(
        f"THEOREM_B q={q} n={n:2d}: cl={cl} "
        f"qu=({qu_q[0]})+({qu_q[1]})*sqrt({q}) add>({F(q - 3, q)}) pad_ok=True PASS"
    )


def verify_pg_k_minus_1_2(k):
    # Explicit PG(k-1, 2) matrix check for (I_n, J_n) remark (Theorem A Step 6)
    n = (1 << k) - 1
    s = (1 << (k - 1)) - 1
    lam = (1 << (k - 2)) - 1
    vecs = [v for v in itertools.product((0, 1), repeat=k) if any(v)]
    assert len(vecs) == n

    def dot2(u, v):
        acc = 0
        for a, b in zip(u, v):
            acc ^= a & b
        return acc

    H0 = [[1 if dot2(u, v) == 0 else 0 for v in vecs] for u in vecs]
    # Find explicit column permutation making diag(H) == 1 (multiplication by an invertible k x k GF(2) matrix
    # or simple greedy/backtracking bipartite matching — here deterministic DFS augmenting path!)
    match_col = [-1] * n
    def aug(u, seen):
        for v in range(n):
            if H0[u][v] == 1 and not seen[v]:
                seen[v] = True
                if match_col[v] == -1 or aug(match_col[v], seen):
                    match_col[v] = u
                    return True
        return False
    for u in range(n):
        assert aug(u, [False] * n)
    # inv_match[u] = column matched to row u
    inv_match = [0] * n
    for v, u in enumerate(match_col):
        inv_match[u] = v
    H = [[H0[i][inv_match[j]] for j in range(n)] for i in range(n)]
    for i in range(n):
        assert H[i][i] == 1
        assert sum(H[i]) == s
        assert sum(H[r][i] for r in range(n)) == s
        for j in range(i, n):
            assert H[i][i] >= H[i][j]
            dot = sum(H[i][r] * H[j][r] for r in range(n))
            assert dot == (s if i == j else lam)
    print(f"PG({k - 1},2) EXPLICIT MATRIX n={n} s={s} lam={lam} matching=OK H*H^T=OK PASS")


def verify_all_n_bounds():
    # Theorem A algebraic inequality 4*s^2 > n*(2^m - 1)^2 for m = 2..50
    for m in range(2, 51):
        n = (1 << (2 * m)) - 1
        s = (1 << (2 * m - 1)) - 1
        lhs = 4 * s * s
        rhs = n * ((1 << m) - 1) ** 2
        assert lhs - rhs == (1 << (m + 1)) * ((1 << (2 * m)) - (1 << (m + 1)) - 1) + 5 > 0
    # Theorem A zero-padding lower bound for all n = 15..5000
    for n in range(15, 5001):
        m = 2
        while (1 << (2 * (m + 1))) - 1 <= n:
            m += 1
        n0 = (1 << (2 * m)) - 1
        s0 = (1 << (2 * m - 1)) - 1
        mul0 = F(s0 * s0, ((1 << m) - 1) ** 2)
        assert mul0 > F(n0, 4) > F(n - 3, 16)
    # PG(k-1, 2) remark inequality 2*s - (2^{k/2}-1)^2 = 2^{k/2+1} - 3 > 0 for k = 2..50
    # Equivalently: (2*s - (2^k + 1))^2 < 4 * 2^k, i.e., 2*s > 2^k + 1 - 2*2^{k/2} <=> 2^{k/2+1} > 3 <=> 4*2^k > 9
    for k in range(2, 51):
        assert 4 * (1 << k) > 9
        n0 = (1 << k) - 1
        s0 = (1 << (k - 1)) - 1
        assert 2 * s0 == n0 - 1
    # All n = 7..5000 for PG(k-1, 2): n0 = 2^k - 1 <= n => (n0-1)/4 > (n-3)/8
    for n in range(7, 5001):
        k = 3
        while (1 << (k + 1)) - 1 <= n:
            k += 1
        n0 = (1 << k) - 1
        assert F(n0 - 1, 4) > F(n - 3, 8)
    # Theorem B prime-search check (Bertrand) for all n = 4..5000: exists prime q with q^2 <= n and q > sqrt(n)/2
    def is_prime(x):
        if x < 2:
            return False
        d = 2
        while d * d <= x:
            if x % d == 0:
                return False
            d += 1
        return True

    for n in range(4, 5001):
        r = 2
        while (r + 1) * (r + 1) <= n:
            r += 1
        qs = [q for q in range(2, r + 1) if is_prime(q) and 4 * q * q > n]
        assert qs, f"No prime q for n={n}"
        q = qs[-1]
        assert q * q <= n and 4 * q * q > n
    print("ALL_N_BOUNDS (m=2..50, n=15..5000 sym, n=7..5000 PG, n=4..5000 AG) PASS")


if __name__ == "__main__":
    ast_audit(sys.argv[0])
    print("AST_AUDIT PASS (zero float/complex/Div)")
    for m in (2, 3):
        verify_symplectic_pg(m)
    for q in (2, 3, 5, 7):
        verify_affine_ag(q)
    for k in (3, 4, 5):
        verify_pg_k_minus_1_2(k)
    verify_all_n_bounds()
    print("ALL_EXACT_CHECKS_PASS")
