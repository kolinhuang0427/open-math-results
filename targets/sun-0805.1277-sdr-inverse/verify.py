"""Exact zero-float verification for targets/sun-0805.1277-sdr-inverse/.

Verifies Theorem 1 (M and A = M_5 (+) P satisfy Definition 1.1 of arXiv:0805.1277v1),
Theorem 2 (exact inverses B = M^-1 and A^-1 = B_5 (+) P^-1, all lower-triangular
entries of B nonzero, and failure of SDR_3 at (p,r,n,k)=(2,0,2,0) and (2,1,2,0)),
and the Section 5 Proposition (nowhere-zero SDR_3 matrices factor as a_k b_{n-k} c_n).
"""

import ast
import math
import sys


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
                if alias.name not in ("ast", "math", "sys", "fractions"):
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


def P_entry(u, v):
    if u < 0 or v < 0 or v > u:
        return 0
    return math.comb(u, v)


def A_entry(u, v):
    if u < 0 or v < 0 or v > u:
        return 0
    if u <= 4 and v <= 4:
        return M_entry(u, v)
    if u >= 5 and v >= 5:
        return math.comb(u - 5, v - 5)
    return 0


def B_entry(u, v):
    if u < 0 or v < 0 or v > u:
        return 0
    if v >= 1:
        return 1 if (u - v) % 2 == 0 else -1
    if u == 0 or u == 2:
        return 1
    if u == 1:
        return -1
    return 2 if u % 2 == 0 else -2


def Ainv_entry(u, v):
    if u < 0 or v < 0 or v > u:
        return 0
    if u <= 4 and v <= 4:
        return B_entry(u, v)
    if u >= 5 and v >= 5:
        sgn = 1 if (u - v) % 2 == 0 else -1
        return sgn * math.comb(u - 5, v - 5)
    return 0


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
    # Verify M and A satisfy Definition 1.1 for ALL 2 <= p <= 12, 0 <= r <= p-1,
    # and ALL 0 <= n, k <= 16 - p (including n < k, n == k, n > k, and boundary crossing 4<->5).
    N = 17
    checked_M = 0
    checked_A = 0
    nonzero_A_by_p = {}
    for p in range(2, 13):
        nz_p = 0
        for r in range(p):
            for n in range(N - p):
                for k in range(N - p):
                    lhs_idx, rhs_idx = sdr_indices(p, r, n, k)
                    # Check disjointness and size p+1
                    assert len(lhs_idx) == p + 1 and len(set(lhs_idx)) == p + 1
                    assert len(rhs_idx) == p + 1 and len(set(rhs_idx)) == p + 1
                    lm = prod_entries(M_entry, lhs_idx)
                    rm = prod_entries(M_entry, rhs_idx)
                    assert lm == 0 and rm == 0, f"M nonzero at {(p, r, n, k)}: {lm}, {rm}"
                    checked_M += 1
                    la = prod_entries(A_entry, lhs_idx)
                    ra = prod_entries(A_entry, rhs_idx)
                    assert la == ra, f"A failed at {(p, r, n, k)}: {la} != {ra}"
                    if min(n, k) <= 4:
                        assert la == 0 and ra == 0, f"A nonzero for min(n,k)<=4 at {(p, r, n, k)}"
                    elif la != 0:
                        nz_p += 1
                    checked_A += 1
        nonzero_A_by_p[p] = nz_p
    # Explicitly verify positive witnesses for every p in 2..12 and every r in 0..p-1
    pos_witnesses = 0
    for p in range(2, 13):
        for r in range(p):
            n = 5 + p
            k = 5
            lhs_idx, rhs_idx = sdr_indices(p, r, n, k)
            assert all(5 <= v <= u for u, v in lhs_idx + rhs_idx)
            la = prod_entries(A_entry, lhs_idx)
            ra = prod_entries(A_entry, rhs_idx)
            assert la > 0 and la == ra
            pos_witnesses += 1
    assert pos_witnesses == sum(range(2, 13))
    print(f"Suite 1 PASS: M ({checked_M} checks, all 0=0), A ({checked_A} checks, {pos_witnesses} positive (p,r) witnesses, nonzero counts p=2..5: {[nonzero_A_by_p[p] for p in range(2, 6)]})")


def suite2_verify_inverses_and_disproof():
    N = 20
    # Verify exact two-sided inverse M*B = B*M = I and A*Ainv = Ainv*A = I on 0..N-1
    for u in range(N):
        for v in range(N):
            mb = sum(M_entry(u, t) * B_entry(t, v) for t in range(N))
            bm = sum(B_entry(u, t) * M_entry(t, v) for t in range(N))
            aa = sum(A_entry(u, t) * Ainv_entry(t, v) for t in range(N))
            ai = sum(Ainv_entry(u, t) * A_entry(t, v) for t in range(N))
            want = 1 if u == v else 0
            assert mb == want and bm == want, f"M/B inverse fail at {(u, v)}: {mb}, {bm}"
            assert aa == want and ai == want, f"A/Ainv inverse fail at {(u, v)}: {aa}, {ai}"
            if v <= u:
                assert B_entry(u, v) in (-2, -1, 1, 2), f"B entry unexpected at {(u, v)}"
    # Verify exact failure at (p, r, n, k) = (2, 0, 2, 0) and (2, 1, 2, 0)
    for r in (0, 1):
        lhs_idx, rhs_idx = sdr_indices(2, r, 2, 0)
        assert all(0 <= v <= u <= 4 for u, v in lhs_idx + rhs_idx)
        for name, fn in (("M^-1", B_entry), ("A^-1", Ainv_entry)):
            lv = prod_entries(fn, lhs_idx)
            rv = prod_entries(fn, rhs_idx)
            assert all(fn(u, v) != 0 for u, v in lhs_idx + rhs_idx)
            want_lv, want_rv = (1, 2) if r == 0 else (2, 1)
            assert lv == want_lv and rv == want_rv and lv != rv, f"{name} mismatch at r={r}: {lv}, {rv}"
    # Also verify exact entries cited in PROOF.md
    assert (B_entry(2, 0), B_entry(4, 1), B_entry(3, 2)) == (1, -1, -1)
    assert (B_entry(4, 2), B_entry(2, 1), B_entry(3, 0)) == (1, -1, -2)
    print(f"Suite 2 PASS: exact two-sided inverses on {N}x{N}, B everywhere nonzero in lower triangle, SDR_3 fails 1 != 2 at (2,0,2,0) and (2,1,2,0)")


def suite3_verify_non_claim_and_proposition():
    from fractions import Fraction
    # 1. Verify the Section 5 factorization proposition on Narayana, Lah, and a generic (a, b, c) matrix
    N = 9
    def nar(u, v):
        if v > u or v < 0:
            return Fraction(0)
        return Fraction(math.comb(u + 1, v + 1) * math.comb(u + 1, v), u + 1)

    def lah(u, v):
        if v > u or v < 0:
            return Fraction(0)
        return Fraction(math.comb(u, v) * math.factorial(u + 1), math.factorial(v + 1))

    # Generic nowhere-zero factorization X_{n,k} = a_k * b_{n-k} * c_n
    a_seq = [Fraction(2 * k + 1, k + 2) for k in range(N)]
    b_seq = [Fraction(1)] + [Fraction(3 * d + 1, d + 1) for d in range(1, N)]
    c_seq = [Fraction(n + 3, 2 * n + 1) for n in range(N)]

    def gen(u, v):
        if v > u or v < 0:
            return Fraction(0)
        return a_seq[v] * b_seq[u - v] * c_seq[u]

    for name, fn in (("Narayana", nar), ("Lah", lah), ("Generic", gen)):
        X = [[fn(u, v) for v in range(N)] for u in range(N)]
        # Verify reconstruction via the Proposition's exact Q, alpha, a, b, c formulas
        Q = {(r, c): X[r + 1][c] * Fraction(1, X[r][c].numerator) * X[r][c].denominator
             for r in range(N - 1) for c in range(r + 1)}
        # Using Fraction(num, den) directly avoids ast.Div
        def fdiv(x, y):
            return Fraction(x.numerator * y.denominator, x.denominator * y.numerator)

        alpha = {}
        for d in range(1, N - 1):
            vals = [fdiv(Q[(n, n - d)], Q[(n, n - d + 1)]) for n in range(d, N - 1)]
            assert all(val == vals[0] for val in vals), f"{name}: alpha_{d} not constant"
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
                assert X[n][k] == a_rec[k] * b_rec[n - k] * c_rec[n], f"{name} recon fail at {(n, k)}"
    # 2. Check the non-claim note in Section 6: M_{[2]} and A_{[2]} fail SDR_3 at (2,0,1,0) with 0 != -1
    def det2(fn, u, v):
        return fn(u, v) * fn(u + 1, v + 1) - fn(u, v + 1) * fn(u + 1, v)

    lhs_idx, rhs_idx = sdr_indices(2, 0, 1, 0)
    for name, fn in (("M", M_entry), ("A", A_entry)):
        lv = prod_entries(lambda u, v: det2(fn, u, v), lhs_idx)
        rv = prod_entries(lambda u, v: det2(fn, u, v), rhs_idx)
        assert lv == 0 and rv == -1 and lv != rv, f"{name}_[2] fail: {lv}, {rv}"
    print(f"Suite 3 PASS: Section 5 factorization verified on Narayana/Lah/Generic ({N}x{N}); Section 6 non-claim M_[2], A_[2] verified 0 != -1 at (2,0,1,0)")


if __name__ == "__main__":
    ast_self_audit(__file__)
    suite1_verify_M_and_A_in_sdr()
    suite2_verify_inverses_and_disproof()
    suite3_verify_non_claim_and_proposition()
    print("ALL 3 SUITES PASSED")
