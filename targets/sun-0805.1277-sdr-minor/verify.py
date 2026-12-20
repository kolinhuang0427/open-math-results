"""Exact zero-float verification for targets/sun-0805.1277-sdr-minor/.

Verifies Theorem 1 (M and A = M_5 (+) P satisfy Definition 1.1 of arXiv:0805.1277v1),
Theorem 2 (M_[2] and A_[2] fail SDR_3, hence SDR_infty, at (p,r,n,k)=(2,0,1,0) with
0 != -1 and at (2,1,1,0) with -1 != 0), and the Section 5 Proposition (nowhere-zero
SDR_3 matrices factor as a_k b_{n-k} c_n).
"""

import ast
import math
from fractions import Fraction


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    bad = []
    for node in ast.walk(tree):
        if isinstance(node, (ast.Div, ast.Pow)):
            bad.append(f"forbidden op {type(node).__name__} at line {node.lineno}")
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ in ("float", "complex"):
                bad.append(f"forbidden constant {type(node.value).__name__} at line {node.lineno}")
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("float", "complex", "pow"):
                bad.append(f"forbidden call {node.func.id} at line {node.lineno}")
        elif isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in ("ast", "math"):
                    bad.append(f"unexpected import {alias.name} at line {node.lineno}")
        elif isinstance(node, ast.ImportFrom):
            if node.module not in ("fractions",):
                bad.append(f"unexpected from-import {node.module} at line {node.lineno}")
    assert not bad, f"AST self-audit failed: {bad}"


def M_entry(u, v):
    if u < 0 or v < 0 or v > u:
        return 0
    if u - v in (0, 1) or (u == 3 and v == 0):
        return 1
    return 0


def A_entry(u, v):
    if u < 0 or v < 0 or v > u:
        return 0
    if u <= 4 and v <= 4:
        return M_entry(u, v)
    if u >= 5 and v >= 5:
        return math.comb(u - 5, v - 5)
    return 0


def det2_entry(fn, u, v):
    return fn(u, v) * fn(u + 1, v + 1) - fn(u, v + 1) * fn(u + 1, v)


def sdr_indices(p, r, n, k):
    g1 = [(n + i, k + r - i) for i in range(r + 1)]
    g2 = [(n + p - i, k + r + i + 1) for i in range(p - r)]
    h1 = [(n + p - i, k + p - r + i) for i in range(r + 1)]
    h2 = [(n + i, k + p - r - i - 1) for i in range(p - r)]
    return g1 + g2, h1 + h2


def prod_entries(entry_fn, coords):
    out = 1
    for u, v in coords:
        out *= entry_fn(u, v)
    return out


def suite1_verify_M_and_A_in_sdr():
    # Verify M and A satisfy Definition 1.1 for all 2 <= p <= 12, 0 <= r <= p-1,
    # and all 0 <= n, k <= 16 - p.
    N = 17
    checked_M = 0
    checked_A = 0
    for p in range(2, 13):
        for r in range(p):
            for n in range(N - p):
                for k in range(N - p):
                    lhs_idx, rhs_idx = sdr_indices(p, r, n, k)
                    assert len(lhs_idx) == p + 1 and len(set(lhs_idx)) == p + 1
                    assert len(rhs_idx) == p + 1 and len(set(rhs_idx)) == p + 1
                    lm = prod_entries(M_entry, lhs_idx)
                    rm = prod_entries(M_entry, rhs_idx)
                    assert lm == 0 and rm == 0
                    checked_M += 1
                    la = prod_entries(A_entry, lhs_idx)
                    ra = prod_entries(A_entry, rhs_idx)
                    assert la == ra
                    if min(n, k) <= 4:
                        assert la == 0 and ra == 0
                    checked_A += 1
    # Verify strictly positive witnesses for every (p, r) with 2 <= p <= 12, 0 <= r <= p-1
    pos_witnesses = 0
    for p in range(2, 13):
        for r in range(p):
            lhs_idx, rhs_idx = sdr_indices(p, r, 5 + p, 5)
            assert all(5 <= v <= u for u, v in lhs_idx + rhs_idx)
            la = prod_entries(A_entry, lhs_idx)
            ra = prod_entries(A_entry, rhs_idx)
            assert la > 0 and la == ra
            pos_witnesses += 1
    assert pos_witnesses == sum(range(2, 13))
    print(f"Suite 1 PASS: M ({checked_M} checks, all 0=0), A ({checked_A} checks, {pos_witnesses} positive (p,r) witnesses)")


def suite2_verify_minor_disproof():
    # Verify all six 2x2 minors listed in Section 4 of PROOF.md on both M and A
    expected = {
        (1, 0): 1,
        (1, 1): 1,
        (2, 0): -1,
        (2, 2): 1,
        (3, 1): 0,
        (3, 2): 1,
    }
    for name, fn in (("M", M_entry), ("A", A_entry)):
        for (u, v), val in expected.items():
            assert 0 <= v <= u <= 3
            assert det2_entry(fn, u, v) == val, f"{name}_[2]({u},{v}) != {val}"
        # Verify lower-triangularity of X_[2] on 0 <= u, v <= 10
        for u in range(11):
            for v in range(u + 1, 11):
                assert det2_entry(fn, u, v) == 0
        # Verify failure at (p, r, n, k) = (2, 0, 1, 0) and (2, 1, 1, 0)
        for r in (0, 1):
            lhs_idx, rhs_idx = sdr_indices(2, r, 1, 0)
            assert all(0 <= v <= u <= 3 for u, v in lhs_idx + rhs_idx)
            lv = prod_entries(lambda u, v, f=fn: det2_entry(f, u, v), lhs_idx)
            rv = prod_entries(lambda u, v, f=fn: det2_entry(f, u, v), rhs_idx)
            want_lv, want_rv = (0, -1) if r == 0 else (-1, 0)
            assert lv == want_lv and rv == want_rv and lv != rv
    print("Suite 2 PASS: all 6 minors match PROOF.md; M_[2] and A_[2] fail SDR_3 (0 != -1 at (2,0,1,0), -1 != 0 at (2,1,1,0))")


def suite3_verify_proposition():
    def fdiv(x, y):
        return Fraction(x.numerator * y.denominator, x.denominator * y.numerator)

    N = 9
    a_seq = [Fraction(2 * k + 1, k + 2) for k in range(N)]
    b_seq = [Fraction(1)] + [Fraction(3 * d + 1, d + 1) for d in range(1, N)]
    c_seq = [Fraction(n + 3, 2 * n + 1) for n in range(N)]

    def nar(u, v):
        return Fraction(0) if v > u or v < 0 else Fraction(math.comb(u + 1, v + 1) * math.comb(u + 1, v), u + 1)

    def gen(u, v):
        return Fraction(0) if v > u or v < 0 else a_seq[v] * b_seq[u - v] * c_seq[u]

    for name, fn in (("Narayana", nar), ("Generic", gen)):
        X = [[fn(u, v) for v in range(N)] for u in range(N)]
        Q = {(r, c): fdiv(X[r + 1][c], X[r][c]) for r in range(N - 1) for c in range(r + 1)}
        alpha = {}
        for d in range(1, N - 1):
            vals = [fdiv(Q[(n, n - d)], Q[(n, n - d + 1)]) for n in range(d, N - 1)]
            assert all(val == vals[0] for val in vals)
            alpha[d] = vals[0]
        c_rec = [Fraction(1)]
        for m in range(1, N):
            c_rec.append(c_rec[-1] * Q[(m - 1, m - 1)])
        a_rec = [fdiv(X[m][m], c_rec[m]) for m in range(N)]
        b_rec = [Fraction(1)]
        for m in range(1, N):
            val = Fraction(1)
            for j in range(1, m):
                for _ in range(m - j):
                    val *= alpha[j]
            b_rec.append(val)
        for n in range(N):
            for k in range(n + 1):
                assert X[n][k] == a_rec[k] * b_rec[n - k] * c_rec[n]
        # Verify X_[2] satisfies SDR_5 on 0..N-2
        def x2(u, v):
            return Fraction(0) if v > u or v < 0 else X[u][v] * X[u + 1][v + 1] - X[u][v + 1] * X[u + 1][v]
        for p in range(2, 5):
            for r in range(p):
                for n in range(N - 1 - p):
                    for k in range(N - 1 - p):
                        lhs_idx, rhs_idx = sdr_indices(p, r, n, k)
                        assert prod_entries(x2, lhs_idx) == prod_entries(x2, rhs_idx)
    print(f"Suite 3 PASS: Section 5 factorization and X_[2] in SDR_5 verified on Narayana & Generic ({N}x{N})")


if __name__ == "__main__":
    ast_self_audit(__file__)
    suite1_verify_M_and_A_in_sdr()
    suite2_verify_minor_disproof()
    suite3_verify_proposition()
    print("ALL 3 SUITES PASSED")
