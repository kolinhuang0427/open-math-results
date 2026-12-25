"""Pure-integer verification of the counterexample to Adler (1997, E-JC 4 #R15) Remark (1.22)."""

import ast
from pathlib import Path

ALLOWED_IMPORTS = {"ast", "pathlib"}
BANNED_NAMES = {
    "float",
    "complex",
    "Decimal",
    "Fraction",
    "math",
    "cmath",
    "decimal",
    "fractions",
    "eval",
    "exec",
    "compile",
    "__import__",
    "pow",
    "divmod",
}


def ast_self_audit(path):
    source = Path(path).read_text(encoding="utf-8")
    tree = ast.parse(source, filename=str(path))
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                if root not in ALLOWED_IMPORTS:
                    raise AssertionError(f"Disallowed import: {alias.name}")
        elif isinstance(node, ast.ImportFrom):
            if node.module is None:
                raise AssertionError("Relative import disallowed")
            root = node.module.split(".")[0]
            if root not in ALLOWED_IMPORTS:
                raise AssertionError(f"Disallowed import-from: {node.module}")
        elif isinstance(node, ast.Name):
            if node.id in BANNED_NAMES:
                raise AssertionError(f"Banned name: {node.id}")
        elif isinstance(node, ast.Attribute):
            if node.attr in BANNED_NAMES:
                raise AssertionError(f"Banned attribute: {node.attr}")
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ in ("float", "complex"):
                raise AssertionError(f"Banned numeric constant: {node.value!r}")
        elif isinstance(node, (ast.BinOp, ast.AugAssign)):
            if isinstance(node.op, (ast.Div, ast.FloorDiv, ast.Pow)):
                raise AssertionError(f"Banned operator: {type(node.op).__name__}")
    print("AST_SELF_AUDIT=PASS")


def magic_sum(order):
    # n * (n^2 + 1) / 2 computed strictly without division.
    prod = order * (order * order + 1)
    assert (prod & 1) == 0
    return prod >> 1


def check_semimagic(mat, lo):
    n = len(mat)
    assert all(len(row) == n for row in mat)
    flat = sorted(x for row in mat for x in row)
    assert flat == list(range(lo, lo + n * n))
    s = (sum(flat))
    # Verify exact division s == n * target via row 0 sum.
    target = sum(mat[0])
    assert target * n == s
    assert all(sum(row) == target for row in mat)
    assert all(sum(mat[i][j] for i in range(n)) == target for j in range(n))
    md = sum(mat[i][i] for i in range(n))
    ad = sum(mat[i][n - 1 - i] for i in range(n))
    return target, md, ad


def adler_product(A, B, u):
    m = len(A)
    n = len(B)
    m2 = m * m
    mn = m * n
    C = [[0] * mn for _ in range(mn)]
    for k in range(n):
        for l in range(n):
            bkl_term = m2 * (B[k][l] + u)
            for i in range(m):
                for j in range(m):
                    C[m * k + i][m * l + j] = bkl_term + A[i][j]
    return C


def all_permutations(items):
    if len(items) <= 1:
        return [tuple(items)]
    out = []
    for i in range(len(items)):
        head = items[i]
        rest = items[:i] + items[i + 1 :]
        for tail in all_permutations(rest):
            out.append((head,) + tail)
    return out


def verify_minimality_semimagic():
    # Order 2: no semimagic square with entries 1..4.
    count_2 = 0
    for p in all_permutations([1, 2, 3, 4]):
        if p[0] + p[1] == 5 and p[2] + p[3] == 5 and p[0] + p[2] == 5 and p[1] + p[3] == 5:
            count_2 += 1
    assert count_2 == 0

    # Order 3: enumerate all 9! permutations to check all semimagic 3x3 diagonal deviations.
    # Optimize by fixing row 0 sum = 15, row 1 sum = 15, col sums = 15.
    diffs_3 = set()
    used = [False] * 10
    for a0 in range(1, 10):
        used[a0] = True
        for a1 in range(1, 10):
            if used[a1]:
                continue
            a2 = 15 - a0 - a1
            if not (1 <= a2 <= 9) or used[a2] or a2 == a1:
                continue
            used[a1] = used[a2] = True
            for b0 in range(1, 10):
                if used[b0]:
                    continue
                c0 = 15 - a0 - b0
                if not (1 <= c0 <= 9) or used[c0] or c0 == b0:
                    continue
                used[b0] = used[c0] = True
                for b1 in range(1, 10):
                    if used[b1]:
                        continue
                    c1 = 15 - a1 - b1
                    if not (1 <= c1 <= 9) or used[c1] or c1 == b1:
                        continue
                    b2 = 15 - b0 - b1
                    c2 = 15 - c0 - c1
                    if not (1 <= b2 <= 9 and 1 <= c2 <= 9):
                        continue
                    if b2 == c2 or b2 in (b1, c1) or c2 in (b1, c1):
                        continue
                    if used[b2] or used[c2]:
                        continue
                    if a2 + b2 + c2 == 15:
                        diffs_3.add((a0 + b1 + c2 - 15, a2 + b1 + c0 - 15))
                used[b0] = used[c0] = False
            used[a1] = used[a2] = False
        used[a0] = False

    # Check (3, 3): 27 * dB + 3 * dA = 0 <=> dA = -9 * dB has only (0, 0) solution.
    for mdB, adB in diffs_3:
        if (-9 * mdB, -9 * adB) in diffs_3:
            assert mdB == 0 and adB == 0

    # Check (3, 4), (4, 3), (3, 5), (5, 3): gcd(m^3, n) = 1 and max |dA| < m^3.
    # For order k, max |sum of k distinct entries in 1..k^2 minus magic_sum(k)| is bounded
    # by (top k entries) - magic_sum(k).
    def max_dev(k):
        k2 = k * k
        top_k = sum(range(k2 - k + 1, k2 + 1))
        bot_k = sum(range(1, k + 1))
        s = magic_sum(k)
        return max(top_k - s, s - bot_k)

    def gcd_int(x, y):
        while y != 0:
            r = x % y
            x = y
            y = r
        return x

    for m, n in ((3, 4), (4, 3), (3, 5), (5, 3)):
        m3 = m * m * m
        assert gcd_int(m3, n) == 1
        assert max_dev(m) < m3

    print(f"MINIMALITY_OK order2=0 order3_diffs={len(diffs_3)} coprime_pairs=4")


def main():
    ast_self_audit(__file__)

    A = [
        [5, 12, 13, 4],
        [8, 14, 3, 9],
        [11, 1, 16, 6],
        [10, 7, 2, 15],
    ]
    B = [
        [1, 13, 16, 4],
        [6, 10, 7, 11],
        [12, 9, 8, 5],
        [15, 2, 3, 14],
    ]

    tA, mdA, adA = check_semimagic(A, lo=1)
    tB, mdB, adB = check_semimagic(B, lo=1)
    assert (tA, mdA, adA) == (34, 50, 18)
    assert (tB, mdB, adB) == (34, 33, 35)
    assert mdA != tA and adA != tA and mdA != adA
    assert mdB != tB and adB != tB and mdB != adB

    # Primary u = -1 counterexample: C = A * B is a 16x16 magic square.
    C = adler_product(A, B, u=-1)
    tC, mdC, adC = check_semimagic(C, lo=1)
    expected_C = magic_sum(16)
    assert expected_C == 2056
    assert (tC, mdC, adC) == (2056, 2056, 2056)
    print(f"COUNTEREXAMPLE_U_NEG1_OK A=({mdA},{adA}) B=({mdB},{adB}) C=({tC},{mdC},{adC})")

    # Shifted u = 0 counterexample (entries 0..n^2-1).
    A0 = [[x - 1 for x in row] for row in A]
    B0 = [[x - 1 for x in row] for row in B]
    tA0, mdA0, adA0 = check_semimagic(A0, lo=0)
    tB0, mdB0, adB0 = check_semimagic(B0, lo=0)
    assert (tA0, mdA0, adA0) == (30, 46, 14)
    assert (tB0, mdB0, adB0) == (30, 29, 31)
    C0 = adler_product(A0, B0, u=0)
    tC0, mdC0, adC0 = check_semimagic(C0, lo=0)
    assert (tC0, mdC0, adC0) == (2040, 2040, 2040)
    print(f"COUNTEREXAMPLE_U_ZERO_OK A0=({mdA0},{adA0}) B0=({mdB0},{adB0}) C0=({tC0},{mdC0},{adC0})")

    # Gauge-shift remark at m = 3, t = 1 (entries leave 1..9, product is still M * M).
    M = [[8, 1, 6], [3, 5, 7], [4, 9, 2]]
    assert check_semimagic(M, lo=1) == (15, 15, 15)
    Ag = [[x - 9 for x in row] for row in M]
    Bg = [[x + 1 for x in row] for row in M]
    Cg = adler_product(Ag, Bg, u=-1)
    assert Cg == adler_product(M, M, u=-1)
    assert check_semimagic(Cg, lo=1) == (369, 369, 369)
    print("GAUGE_SHIFT_REMARK_OK m=3 t=1 Cg=M*M magic_sum=369")

    verify_minimality_semimagic()
    print("DISPROOF_VERIFIED: M_2 is not inescapable in A(Z) (nor among semimagic squares)")


if __name__ == "__main__":
    main()
