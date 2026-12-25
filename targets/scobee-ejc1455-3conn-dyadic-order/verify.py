"""Exact division-free pure-integer verifier for Scobee (E-JC 1999, #R23) Question 1 disproof.

Verifies:
  1. AST self-audit (import allowlist {"ast", "itertools", "pathlib"}; no float, complex,
     Decimal, Fraction, Div, FloorDiv, Pow, pow, math, cmath, decimal, fractions,
     eval, exec, compile, __import__).
  2. Construction S1+ = B1 * A1+ (det B1 = 1) and total dyadicity of both S1+ and A1+
     across all 1000 square subdeterminants of orders 1, 2, 3, 4.
  3. 3-connectivity of M1+ across all 511 nontrivial unordered bipartitions of E.
  4. Exhaustive signed circuit / cocircuit enumeration (72 circuits, 28 cocircuits),
     orthogonality, and Lee's k=1 sign-ratio bound [1/4, 4].
  5. Every step of the self-contained non-order-1 proof: zero pattern of X, all 7
     dependent 4-subsets in Step A, all 4 reorientation-invariant cross-ratio signs
     and even element multiplicities in Step B, exact determinant formulas for B1..B4
     over integer (a, f) pairs, exact values (-4, -1, 1, 2) at (2, 2), and matching
     element multiplicities of B1+B4 vs B2+B3 in Step C.
"""

import ast
import itertools
from pathlib import Path


def ast_self_audit(path: Path) -> None:
    tree = ast.parse(path.read_text(encoding="utf-8"))
    allowed_imports = {"ast", "itertools", "pathlib"}
    banned_names = {
        "float", "complex", "Decimal", "Fraction",
        "math", "cmath", "decimal", "fractions",
        "eval", "exec", "compile", "__import__", "pow",
    }
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex"):
            raise AssertionError(f"Banned literal {node.value!r} at line {node.lineno}")
        if isinstance(node, (ast.BinOp, ast.AugAssign)):
            if isinstance(node.op, (ast.Div, ast.FloorDiv, ast.Pow)):
                raise AssertionError(f"Banned operator {type(node.op).__name__} at line {node.lineno}")
        if isinstance(node, ast.Name) and node.id in banned_names:
            raise AssertionError(f"Banned name {node.id!r} at line {node.lineno}")
        if isinstance(node, ast.Attribute) and node.attr in banned_names:
            raise AssertionError(f"Banned attribute {node.attr!r} at line {node.lineno}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.split(".")[0] not in allowed_imports:
                    raise AssertionError(f"Unlisted import {alias.name!r} at line {node.lineno}")
        if isinstance(node, ast.ImportFrom):
            if (node.module or "").split(".")[0] not in allowed_imports:
                raise AssertionError(f"Unlisted import-from {node.module!r} at line {node.lineno}")
            for alias in node.names:
                if alias.name in banned_names:
                    raise AssertionError(f"Banned imported symbol {alias.name!r} at line {node.lineno}")


def det_int(mat) -> int:
    """Exact Laplace determinant over Z (no divisions)."""
    n = len(mat)
    if n == 1:
        return mat[0][0]
    if n == 2:
        return mat[0][0] * mat[1][1] - mat[0][1] * mat[1][0]
    total = 0
    for c in range(n):
        v = mat[0][c]
        if v == 0:
            continue
        sub = [[mat[r][j] for j in range(n) if j != c] for r in range(1, n)]
        term = v * det_int(sub)
        if (c & 1) == 0:
            total += term
        else:
            total -= term
    return total


def rank_int(mat, cols) -> int:
    """Exact rank over Q via division-free integer row elimination."""
    if not cols:
        return 0
    nr = len(mat)
    nc = len(cols)
    a = [[mat[r][c] for c in cols] for r in range(nr)]
    rk = 0
    for c in range(nc):
        piv = None
        for r in range(rk, nr):
            if a[r][c] != 0:
                piv = r
                break
        if piv is None:
            continue
        a[rk], a[piv] = a[piv], a[rk]
        pv = a[rk][c]
        for r in range(rk + 1, nr):
            if a[r][c] != 0:
                rv = a[r][c]
                a[r] = [a[r][j] * pv - a[rk][j] * rv for j in range(nc)]
        rk += 1
    return rk


def is_signed_pow2(x: int) -> bool:
    ax = -x if x < 0 else x
    return ax > 0 and (ax & (ax - 1)) == 0


def sign_of(x: int) -> int:
    if x > 0:
        return 1
    if x < 0:
        return -1
    return 0


def subdet_set(mat):
    nr = len(mat)
    nc = len(mat[0])
    vals = set()
    total_sub = 0
    for k in range(1, nr + 1):
        for rows in itertools.combinations(range(nr), k):
            for cols in itertools.combinations(range(nc), k):
                d = det_int([[mat[r][c] for c in cols] for r in rows])
                vals.add(-d if d < 0 else d)
                total_sub += 1
    return vals, total_sub


def signed_null_vec(mat, cols):
    """Exact integer kernel vector for dependent column set cols of size rank+1."""
    nr = len(mat)
    k = len(cols)
    for rows in itertools.combinations(range(nr), k - 1):
        sub = [[mat[r][c] for c in cols] for r in rows]
        if rank_int(sub, list(range(k))) == k - 1:
            vec = []
            for p in range(k):
                minor = [[sub[r][j] for j in range(k) if j != p] for r in range(k - 1)]
                d = det_int(minor)
                vec.append(d if (p & 1) == 0 else -d)
            for r in range(nr):
                assert sum(mat[r][cols[p]] * vec[p] for p in range(k)) == 0
            assert all(x != 0 for x in vec)
            return {cols[p]: sign_of(vec[p]) for p in range(k)}
    raise AssertionError(f"Failed null vector for {cols}")


def main() -> None:
    ast_self_audit(Path(__file__).resolve())
    print("AST_SELF_AUDIT=PASS")

    # Ground elements: 0=e1, 1=e2, 2=e3, 3=e4, 4=e5, 5=e6, 6=e7, 7=e8, 8=f1, 9=f2.
    s1p = [
        [1, 1, 0, 0, 1, 0, 0, 0, 0, 1],
        [0, 1, 1, 0, -1, 1, 0, 0, 1, -1],
        [0, 0, -2, 1, 0, -1, 1, 0, -1, 2],
        [0, 0, 0, 1, 0, 0, -1, 1, -1, 0],
    ]
    a1p = [
        [1, 1, 0, 0, 1, 0, 0, 0, 0, 1],
        [1, 2, 1, 0, 0, 1, 0, 0, 1, 0],
        [1, 2, -1, 1, 0, 0, 1, 0, 0, 2],
        [1, 2, -1, 2, 0, 0, 0, 1, -1, 2],
    ]
    b1_mat = [
        [1, 0, 0, 0],
        [-1, 1, 0, 0],
        [0, -1, 1, 0],
        [0, 0, -1, 1],
    ]
    assert det_int(b1_mat) == 1
    prod = [[sum(b1_mat[i][t] * a1p[t][j] for t in range(4)) for j in range(10)] for i in range(4)]
    assert prod == s1p

    # Check f1 = e6 - e8 and f2 = e1 - e3 in S1+.
    assert [s1p[i][8] for i in range(4)] == [s1p[i][5] - s1p[i][7] for i in range(4)]
    assert [s1p[i][9] for i in range(4)] == [s1p[i][0] - s1p[i][2] for i in range(4)]

    # Suite 1: total dyadicity of both S1+ and A1+.
    s_vals, s_cnt = subdet_set(s1p)
    a_vals, a_cnt = subdet_set(a1p)
    assert s_cnt == 1000 and a_cnt == 1000
    for v in s_vals:
        assert v == 0 or is_signed_pow2(v), v
    for v in a_vals:
        assert v == 0 or is_signed_pow2(v), v
    assert s_vals == {0, 1, 2, 4}
    assert a_vals == {0, 1, 2, 4}
    print(f"SUITE1_OK subdet_count={s_cnt} abs_subdets={sorted(s_vals)}")

    # Suite 2: 3-connectivity across all 511 unordered nontrivial bipartitions.
    all_e = list(range(10))
    assert rank_int(a1p, all_e) == 4
    bipartitions_checked = 0
    for mask in range(1, 1 << 9):
        u = [j for j in all_e if (mask >> j) & 1]
        v = [j for j in all_e if not ((mask >> j) & 1)]
        lam = rank_int(a1p, u) + rank_int(a1p, v) - 4
        min_sz = len(u) if len(u) < len(v) else len(v)
        assert lam >= 1, (u, v, lam)
        if min_sz >= 2:
            assert lam >= 2, (u, v, lam)
        bipartitions_checked += 1
    assert bipartitions_checked == 511
    print(f"SUITE2_OK bipartitions_checked={bipartitions_checked} 3_connected=True")

    # Suite 3: all signed circuits, all signed cocircuits, orthogonality, and k=1 ratio bound.
    circuits = []
    for sz in range(1, 6):
        for cols in itertools.combinations(all_e, sz):
            if rank_int(a1p, cols) == sz - 1:
                cset = frozenset(cols)
                if not any(prev < cset for prev, _ in circuits):
                    circuits.append((cset, signed_null_vec(a1p, cols)))
    hyperplanes = set()
    for cols in itertools.combinations(all_e, 3):
        if rank_int(a1p, cols) == 3:
            fl = frozenset(j for j in all_e if rank_int(a1p, list(cols) + [j]) == 3)
            hyperplanes.add(fl)
    cocircuits = []
    for fl in sorted(hyperplanes, key=lambda s: tuple(sorted(s))):
        comp = sorted(set(all_e) - fl)
        b3 = []
        for j in sorted(fl):
            if len(b3) < 3 and rank_int(a1p, b3 + [j]) == len(b3) + 1:
                b3.append(j)
        assert len(b3) == 3
        sub = [[a1p[i][j] for i in range(4)] for j in b3]
        nv = []
        for p in range(4):
            minor = [[sub[i][q] for q in range(4) if q != p] for i in range(3)]
            d = det_int(minor)
            nv.append(d if (p & 1) == 0 else -d)
        sv = {}
        for j in comp:
            val = sum(nv[i] * a1p[i][j] for i in range(4))
            assert val != 0
            sv[j] = sign_of(val)
        cocircuits.append((frozenset(comp), sv))

    assert len(circuits) == 72 and len(cocircuits) == 28
    min_c = min(len(c) for c, _ in circuits)
    max_c = max(len(c) for c, _ in circuits)
    min_d = min(len(d) for d, _ in cocircuits)
    assert min_c == 3 and max_c == 5 and min_d == 4
    max_num = 0
    max_den = 1
    for cset, cv in circuits:
        for dset, dv in cocircuits:
            inter = cset & dset
            if not inter:
                continue
            agree = sum(1 for e in inter if cv[e] == dv[e])
            disagree = sum(1 for e in inter if cv[e] != dv[e])
            assert agree >= 1 and disagree >= 1
            assert agree <= 4 * disagree and disagree <= 4 * agree
            if agree * max_den > max_num * disagree:
                max_num, max_den = agree, disagree
            if disagree * max_den > max_num * agree:
                max_num, max_den = disagree, agree
    assert max_num == 4 and max_den == 1
    print(f"SUITE3_OK circuits={len(circuits)} cocircuits={len(cocircuits)} max_ratio={max_num}/{max_den}")

    # Suite 4: verify every step of the self-contained non-order-1 proof.
    basis = (4, 5, 6, 7)
    assert [[a1p[i][j] for j in basis] for i in range(4)] == [
        [1 if i == j else 0 for j in range(4)] for i in range(4)
    ]
    # Zero pattern of X matches exact dependence of B_{i <- x}.
    for i in range(4):
        for x in (0, 1, 2, 3, 8, 9):
            rep = list(basis)
            rep[i] = x
            d = det_int([[a1p[r][c] for c in rep] for r in range(4)])
            assert d == a1p[i][x]
            assert (d == 0) == (a1p[i][x] == 0)

    # All 7 dependent 4-subsets used in Step A.
    step_a_deps = [
        (4, 7, 0, 1),  # a' = a
        (4, 6, 0, 1),  # a'' = a
        (4, 5, 0, 2),  # d' = d
        (4, 5, 0, 9),  # h' = h
        (7, 0, 2, 9),  # d = 1 - h
        (7, 1, 8, 9),  # h = a
        (4, 0, 3, 8),  # g = 1 - f
    ]
    for dep in step_a_deps:
        assert det_int([[a1p[r][c] for c in dep] for r in range(4)]) == 0, dep

    # Also verify the 3x3 minors displayed in Step A explicitly over integer test tuples.
    for a, d, f, g, h in ((2, -1, 2, -1, 2), (3, -2, 5, -4, 3), (-4, 5, 7, -6, -4)):
        assert det_int([[1, 0, 1], [1, 1, 0], [1, d, h]]) == h + d - 1
        assert det_int([[1, 0, 1], [a, 1, 0], [a, 0, h]]) == h - a
        assert det_int([[1, 0, 1], [1, 1, 0], [1, f, g]]) == g + f - 1

    # Reorientation-invariant cross-ratio signs and even element multiplicities in Step B.
    cross_ratios = [
        ("a", 1, 0, 1, 1),     # (i=1, p=0, x=e2) -> +1
        ("1-a", 2, 1, 2, -1),  # (i=2, p=1, x=e3) -> -1
        ("f", 3, 2, 3, 1),     # (i=3, p=2, x=e4) -> +1
        ("1-f", 3, 1, 8, -1),  # (i=3, p=1, x=f1) -> -1
    ]
    for name, i, p, x, expected_sgn in cross_ratios:
        t1 = list(basis)
        t1[i] = x
        t2 = list(basis)
        t2[p] = 0
        t3 = list(basis)
        t3[p] = x
        t4 = list(basis)
        t4[i] = 0
        counts = {}
        for tup in (t1, t2, t3, t4):
            for el in tup:
                counts[el] = counts.get(el, 0) + 1
        for el, cnt in counts.items():
            assert (cnt & 1) == 0, (name, el, cnt)
        d1 = det_int([[a1p[r][c] for c in t1] for r in range(4)])
        d2 = det_int([[a1p[r][c] for c in t2] for r in range(4)])
        d3 = det_int([[a1p[r][c] for c in t3] for r in range(4)])
        d4 = det_int([[a1p[r][c] for c in t4] for r in range(4)])
        assert sign_of(d1 * d2) * sign_of(d3 * d4) == expected_sgn, name

    # Step C: check algebraic formulas for det(W[B1..B4]) on integer (a, f) pairs.
    b_tuples = {
        "B1": (4, 1, 2, 7),
        "B2": (4, 6, 2, 7),
        "B3": (0, 1, 3, 5),
        "B4": (0, 6, 3, 5),
    }
    # Check adjacency: B1 vs B2 and B3 vs B4 differ only in e2(1) vs e7(6).
    assert set(b_tuples["B1"]) ^ set(b_tuples["B2"]) == {1, 6}
    assert set(b_tuples["B3"]) ^ set(b_tuples["B4"]) == {1, 6}
    # Check matching element multiplicities of B1 + B4 vs B2 + B3.
    assert sorted(b_tuples["B1"] + b_tuples["B4"]) == sorted(b_tuples["B2"] + b_tuples["B3"])

    for a in (2, 3, -1, 5):
        for f in (2, 4, -3, 7):
            w = [
                [1, 1, 0, 0, 1, 0, 0, 0, 0, 1],
                [1, a, 1, 0, 0, 1, 0, 0, 1, 0],
                [1, a, 1 - a, 1, 0, 0, 1, 0, 0, a],
                [1, a, 1 - a, f, 0, 0, 0, 1, 1 - f, a],
            ]
            assert det_int([[w[r][c] for c in b_tuples["B1"]] for r in range(4)]) == -a * a
            assert det_int([[w[r][c] for c in b_tuples["B2"]] for r in range(4)]) == -1
            assert det_int([[w[r][c] for c in b_tuples["B3"]] for r in range(4)]) == (a - 1) * (f - 1)
            assert det_int([[w[r][c] for c in b_tuples["B4"]] for r in range(4)]) == f

    # Exact values on A1+ and S1+ at (a, f) = (2, 2).
    for mat in (a1p, s1p):
        d1 = det_int([[mat[r][c] for c in b_tuples["B1"]] for r in range(4)])
        d2 = det_int([[mat[r][c] for c in b_tuples["B2"]] for r in range(4)])
        d3 = det_int([[mat[r][c] for c in b_tuples["B3"]] for r in range(4)])
        d4 = det_int([[mat[r][c] for c in b_tuples["B4"]] for r in range(4)])
        assert (d1, d2, d3, d4) == (-4, -1, 1, 2), (d1, d2, d3, d4)
        num = d1 * d4
        den = d2 * d3
        anum = -num if num < 0 else num
        aden = -den if den < 0 else den
        assert anum == 8 * aden and anum > 4 * aden
    print("SUITE4_OK step_a_deps=7 cross_ratios=4 b1_b4=(-4,-1,1,2) ratio_product=8>4")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
