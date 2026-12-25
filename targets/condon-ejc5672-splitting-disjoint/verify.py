"""Exact pure-integer verifier for Condon-Coskey-Serafin-Stockdale (2016).

Disproves the final Conjecture of Section 3 (p. 18) of E-JC 23(3) (2016), #P3.36:
  "If B_1, ..., B_n is a collection of subsets of [k], then the number of
   splitters of B_1, ..., B_n is minimized when the collection is pairwise disjoint."

Checks:
  1. Strict AST self-audit (zero float/complex/Decimal/Fraction/Div/FloorDiv/Pow/
     eval/exec/compile/__import__, and zero decimal/fractions/math/cmath imports).
  2. Exhaustive subset enumeration for CE0 (unsplittable (2,2,2), k=6,7),
     CE1 (minimal splittable (3,2,2), k=7,8), and CE2 (uniform (3,3,3), k=9,10).
  3. Exhaustive Venn-region minimality check over all (2,2,2) and (3,2,2) triples.
  4. Exact Venn DP and closed-form Catalan deficit identity for the infinite uniform
     odd family (s = 2t+1, t = 1..8) and even family (s = 2t, t = 2..8), plus
     direct exhaustive 2^12 = 4,096 subset enumeration for s = 4, k = 12.
  5. Direct exhaustive subset enumeration for extensions to n = 3, 4, 5, 6.
"""

import ast


def ast_self_audit(path):
    """Fail if path uses floats, complex, Fraction, Decimal, /, //, **, or exec."""
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    banned_imports = {"decimal", "fractions", "math", "cmath"}
    banned_names = {
        "float",
        "complex",
        "Decimal",
        "Fraction",
        "eval",
        "exec",
        "compile",
        "__import__",
    }
    errors = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] in banned_imports:
                    errors.append(f"banned import {alias.name} at line {node.lineno}")
        elif isinstance(node, ast.ImportFrom):
            if (node.module or "").split(".")[0] in banned_imports:
                errors.append(f"banned from-import {node.module} at line {node.lineno}")
            for alias in node.names:
                if alias.name in banned_names or alias.name.split(".")[0] in banned_imports:
                    errors.append(f"banned from-import name {alias.name} at line {node.lineno}")
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ in ("float", "complex"):
                errors.append(f"banned literal {node.value!r} at line {node.lineno}")
        elif isinstance(node, (ast.BinOp, ast.AugAssign)) and isinstance(
            node.op, (ast.Div, ast.FloorDiv, ast.Pow)
        ):
            errors.append(f"banned op {type(node.op).__name__} at line {node.lineno}")
        elif isinstance(node, ast.Name) and node.id in banned_names:
            errors.append(f"banned name {node.id} at line {node.lineno}")
        elif isinstance(node, ast.Attribute) and node.attr in banned_names:
            errors.append(f"banned attribute {node.attr} at line {node.lineno}")
    if errors:
        raise AssertionError("AST audit failed: " + "; ".join(errors))
    print("AST_SELF_AUDIT=PASS")


def build_pascal(max_n):
    """Exact binomial coefficients table C[n][r] using integer addition only."""
    C = [[0] * (max_n + 1) for _ in range(max_n + 1)]
    for n in range(max_n + 1):
        C[n][0] = 1
        for r in range(1, n + 1):
            C[n][r] = C[n - 1][r - 1] + C[n - 1][r]
    return C


PASCAL = build_pascal(40)


def comb(n, r):
    if r < 0 or r > n:
        return 0
    return PASCAL[n][r]


def sp(s):
    """Number of splitters of a single s-element set inside [s]."""
    lo = s >> 1
    hi = (s + 1) >> 1
    total = comb(s, lo)
    if hi != lo:
        total += comb(s, hi)
    return total


def count_splitters_bruteforce(k, sets):
    """Exhaustively count all A subset of [k] splitting every B in sets."""
    # Convert 1-indexed sets to bitmasks
    masks = []
    bounds = []
    for B in sets:
        m = 0
        for x in B:
            assert 1 <= x <= k
            m |= 1 << (x - 1)
        sz = len(B)
        assert m.bit_count() == sz, "duplicate element in set"
        masks.append(m)
        bounds.append((sz >> 1, (sz + 1) >> 1))
    cnt = 0
    for a in range(1 << k):
        ok = True
        for m, (lo, hi) in zip(masks, bounds):
            c = (a & m).bit_count()
            if c < lo or c > hi:
                ok = False
                break
        if ok:
            cnt += 1
    return cnt


def count_3set_venn(p1, p2, p3, a12, a13, a23, a123, k):
    """Exact splitter count for a 3-set Venn configuration inside [k]."""
    s1 = p1 + a12 + a13 + a123
    s2 = p2 + a12 + a23 + a123
    s3 = p3 + a13 + a23 + a123
    u = p1 + p2 + p3 + a12 + a13 + a23 + a123
    assert s1 + s2 + s3 <= k and u <= k
    lo1, hi1 = s1 >> 1, (s1 + 1) >> 1
    lo2, hi2 = s2 >> 1, (s2 + 1) >> 1
    lo3, hi3 = s3 >> 1, (s3 + 1) >> 1
    ov = 0
    for c123 in range(a123 + 1):
        w0 = comb(a123, c123)
        for c12 in range(a12 + 1):
            w1 = w0 * comb(a12, c12)
            for c13 in range(a13 + 1):
                w2 = w1 * comb(a13, c13)
                for c23 in range(a23 + 1):
                    w3 = w2 * comb(a23, c23)
                    w_p1 = 0
                    for x in range(p1 + 1):
                        if lo1 <= x + c12 + c13 + c123 <= hi1:
                            w_p1 += comb(p1, x)
                    if w_p1 == 0:
                        continue
                    w_p2 = 0
                    for x in range(p2 + 1):
                        if lo2 <= x + c12 + c23 + c123 <= hi2:
                            w_p2 += comb(p2, x)
                    if w_p2 == 0:
                        continue
                    w_p3 = 0
                    for x in range(p3 + 1):
                        if lo3 <= x + c13 + c23 + c123 <= hi3:
                            w_p3 += comb(p3, x)
                    ov += w3 * w_p1 * w_p2 * w_p3
    ov_k = ov << (k - u)
    disj_k = (sp(s1) * sp(s2) * sp(s3)) << (k - s1 - s2 - s3)
    return ov_k, disj_k


def verify_concrete_witnesses():
    # CE0: unsplittable (2, 2, 2)
    b0 = [{1, 2}, {2, 3}, {1, 3}]
    d0 = [{1, 2}, {3, 4}, {5, 6}]
    assert count_splitters_bruteforce(6, b0) == 0
    assert count_splitters_bruteforce(6, d0) == 8
    assert count_splitters_bruteforce(7, b0) == 0
    assert count_splitters_bruteforce(7, d0) == 16
    print("CHECK_CE0_UNSPLITTABLE=PASS (k=6: 0<8, k=7: 0<16)")

    # CE1: minimal splittable (3, 2, 2)
    b1 = [{1, 2, 4}, {2, 3}, {1, 3}]
    d1 = [{1, 2, 3}, {4, 5}, {6, 7}]
    c_b1_7 = count_splitters_bruteforce(7, b1)
    c_d1_7 = count_splitters_bruteforce(7, d1)
    c_b1_8 = count_splitters_bruteforce(8, b1)
    c_d1_8 = count_splitters_bruteforce(8, d1)
    assert c_b1_7 == 16 and c_d1_7 == 24 and 0 < c_b1_7 < c_d1_7
    assert c_b1_8 == 32 and c_d1_8 == 48 and 0 < c_b1_8 < c_d1_8
    print("CHECK_CE1_MIN_SPLITTABLE=PASS (k=7: 16<24, k=8: 32<48)")

    # CE2: minimal uniform splittable (3, 3, 3)
    b2 = [{1, 2, 4}, {2, 3, 5}, {1, 3, 6}]
    d2 = [{1, 2, 3}, {4, 5, 6}, {7, 8, 9}]
    c_b2_9 = count_splitters_bruteforce(9, b2)
    c_d2_9 = count_splitters_bruteforce(9, d2)
    c_b2_10 = count_splitters_bruteforce(10, b2)
    c_d2_10 = count_splitters_bruteforce(10, d2)
    assert c_b2_9 == 208 and c_d2_9 == 216 and 0 < c_b2_9 < c_d2_9
    assert c_b2_10 == 416 and c_d2_10 == 432 and 0 < c_b2_10 < c_d2_10
    print("CHECK_CE2_UNIF3_SPLITTABLE=PASS (k=9: 208<216, k=10: 416<432)")


def verify_minimality():
    # All Venn-region configs for (2, 2, 2), (3, 2, 2), and (3, 3, 3)
    for sizes, exp_total, exp_split in [((2, 2, 2), 1, 0), ((3, 2, 2), 1, 1), ((3, 3, 3), 1, 1)]:
        s1, s2, s3 = sizes
        k = s1 + s2 + s3
        ce_all = []
        ce_split = []
        for a123 in range(min(sizes) + 1):
            for a12 in range(min(s1, s2) + 1):
                for a13 in range(min(s1, s3) + 1):
                    for a23 in range(min(s2, s3) + 1):
                        p1 = s1 - a12 - a13 - a123
                        p2 = s2 - a12 - a23 - a123
                        p3 = s3 - a13 - a23 - a123
                        if p1 < 0 or p2 < 0 or p3 < 0:
                            continue
                        ov, dj = count_3set_venn(p1, p2, p3, a12, a13, a23, a123, k)
                        if ov < dj:
                            ce_all.append((ov, dj, (p1, p2, p3, a12, a13, a23, a123)))
                            if ov > 0:
                                ce_split.append((ov, dj, (p1, p2, p3, a12, a13, a23, a123)))
        assert len(ce_all) == exp_total, (sizes, ce_all)
        assert len(ce_split) == exp_split, (sizes, ce_split)
    print("CHECK_MINIMALITY_N3_222_322_333=PASS ((2,2,2): 0 splittable CEs; (3,2,2): 1 CE 16<24; (3,3,3): 1 CE 208<216)")


def verify_infinite_families():
    # Odd uniform s = 2t + 1, t = 1..8, k = 6t + 3: diff == -8 * C_t^3
    for t in range(1, 9):
        p = 2 * t - 1
        k = 6 * t + 3
        ov, dj = count_3set_venn(p, p, p, 1, 1, 1, 0, k)
        A = comb(2 * t, t)
        B = comb(2 * t, t + 1)
        Ct = A - B
        assert Ct * (t + 1) == comb(2 * t, t), (t, Ct)
        assert ov == (2 * B * B * B + 6 * A * A * B) << 3
        assert dj == (2 * (A + B)) * (2 * (A + B)) * (2 * (A + B))
        assert ov > 0 and ov - dj == -8 * Ct * Ct * Ct < 0
    print("CHECK_UNIFORM_ODD_FAMILY=PASS (t=1..8, s=3..17, diff=-8*C_t^3)")

    # Even uniform s = 2t, t = 2..8, k = 6t: diff == -8 * C_{t-1}^3
    for t in range(2, 9):
        p = 2 * t - 2
        k = 6 * t
        ov, dj = count_3set_venn(p, p, p, 1, 1, 1, 0, k)
        Ap = comb(2 * t - 2, t - 1)
        Bp = comb(2 * t - 2, t)
        Ctm1 = Ap - Bp
        assert Ctm1 * t == comb(2 * t - 2, t - 1), (t, Ctm1)
        assert ov == (2 * Bp * Bp * Bp + 6 * Ap * Ap * Bp) << 3
        assert dj == (2 * (Ap + Bp)) * (2 * (Ap + Bp)) * (2 * (Ap + Bp))
        assert ov > 0 and ov - dj == -8 * Ctm1 * Ctm1 * Ctm1 < 0
    # Direct exhaustive 2^12 = 4,096 check for t = 2 (s = 4, k = 12)
    b_even4 = [{1, 2, 4, 5}, {2, 3, 6, 7}, {1, 3, 8, 9}]
    d_even4 = [{1, 2, 3, 4}, {5, 6, 7, 8}, {9, 10, 11, 12}]
    assert count_splitters_bruteforce(12, b_even4) == 208
    assert count_splitters_bruteforce(12, d_even4) == 216
    print("CHECK_UNIFORM_EVEN_FAMILY=PASS (t=2..8, s=4..16, diff=-8*C_{t-1}^3, s=4 brute=208<216)")


def verify_extensions_n3_to_6():
    base_b = [{1, 2, 4}, {2, 3}, {1, 3}]
    base_d = [{1, 2, 3}, {4, 5}, {6, 7}]
    parts = []
    for n in range(3, 7):
        extra = [{8 + 2 * i, 9 + 2 * i} for i in range(n - 3)]
        k = 7 + 2 * (n - 3)
        cb = count_splitters_bruteforce(k, base_b + extra)
        cd = count_splitters_bruteforce(k, base_d + extra)
        exp_b = 16 << (n - 3)
        exp_d = 24 << (n - 3)
        assert cb == exp_b and cd == exp_d and 0 < cb < cd
        parts.append(f"n={n}:{cb}<{cd}")
    print("CHECK_EXT_N3_TO_6=PASS (" + ", ".join(parts) + ")")


def main():
    ast_self_audit(__file__)
    verify_concrete_witnesses()
    verify_minimality()
    verify_infinite_families()
    verify_extensions_n3_to_6()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
