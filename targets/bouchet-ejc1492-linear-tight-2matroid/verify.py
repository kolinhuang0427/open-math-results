"""Exact pure-integer verifier for Bouchet-Jackson (E-JC 2000, #R14) linear tight 2-matroid converse.

Verifies:
  1. AST self-audit (import allowlist {"ast", "itertools", "pathlib"}; no float, complex,
     Decimal, Fraction, Div, FloorDiv, Pow, pow, eval, exec, compile, __import__).
  2. Exhaustive check over F_2 (n=2,3,4), F_3 (n=2,3,4), and F_5 (n=2,3) of all
     zero-diagonal symmetric matrices: for p in {3, 5}, every matrix whose principal
     submatrices all have even rank has bipartite support graph; for p=2, non-bipartite
     ones exist and are already skew-symmetric.
  3. Exact Leibniz determinant formula on induced odd cycles C_3, C_5, C_7 over F_3, F_5, F_7
     (all 9 (p, length) pairs with explicit nonzero edge weightings).
  4. Sign-flip M' = D M verification: skew-symmetry, exact rank preservation across all
     256 submatrix pairs (R, C) for every even-rank n=4 symmetric matrix over F_3, and
     2-matroid axioms 2.1-2.4 plus tightness on all 81 subtransversals / 16 transversals
     for all 249 even-rank n=4 matrices over F_3 and K_{2,2} (plus submatrix rank equality
     for structured n=5, 6 bipartite symmetric matrices over F_5, F_7).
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
                root = alias.name.split(".")[0]
                if root not in allowed_imports:
                    raise AssertionError(f"Unlisted import {alias.name!r} at line {node.lineno}")
        if isinstance(node, ast.ImportFrom):
            mod_root = (node.module or "").split(".")[0]
            if mod_root not in allowed_imports:
                raise AssertionError(f"Unlisted import-from {node.module!r} at line {node.lineno}")
            for alias in node.names:
                if alias.name in banned_names:
                    raise AssertionError(f"Banned imported symbol {alias.name!r} at line {node.lineno}")


def mod_inv(a: int, p: int) -> int:
    a = a % p
    assert a != 0
    for x in range(1, p):
        if (a * x) % p == 1:
            return x
    raise AssertionError(f"No inverse for {a} mod {p}")


def mat_rank_mod_p(rows, p: int) -> int:
    if not rows or not rows[0]:
        return 0
    m = [[x % p for x in r] for r in rows]
    nr = len(m)
    nc = len(m[0])
    rk = 0
    for c in range(nc):
        piv = None
        for r in range(rk, nr):
            if m[r][c] != 0:
                piv = r
                break
        if piv is None:
            continue
        m[rk], m[piv] = m[piv], m[rk]
        inv = mod_inv(m[rk][c], p)
        m[rk] = [(x * inv) % p for x in m[rk]]
        for r in range(nr):
            if r != rk and m[r][c] != 0:
                f = m[r][c]
                m[r] = [(m[r][j] - f * m[rk][j]) % p for j in range(nc)]
        rk += 1
    return rk


def det_leibniz_mod_p(mat, p: int) -> int:
    n = len(mat)
    total = 0
    for perm in itertools.permutations(range(n)):
        prod = 1
        for i in range(n):
            prod = (prod * mat[i][perm[i]]) % p
            if prod == 0:
                break
        if prod == 0:
            continue
        inv_cnt = 0
        for i in range(n):
            for j in range(i + 1, n):
                if perm[i] > perm[j]:
                    inv_cnt += 1
        if (inv_cnt & 1) == 0:
            total = (total + prod) % p
        else:
            total = (total - prod) % p
    return total


def bipartition_support(mat):
    n = len(mat)
    color = [-1] * n
    for s in range(n):
        if color[s] != -1:
            continue
        color[s] = 0
        stack = [s]
        while stack:
            u = stack.pop()
            for v in range(n):
                if mat[u][v] != 0:
                    if color[v] == -1:
                        color[v] = color[u] ^ 1
                        stack.append(v)
                    elif color[v] == color[u]:
                        return None
    return color


def build_skew_flip(mat, color, p: int):
    n = len(mat)
    d = [1 if color[i] == 0 else p - 1 for i in range(n)]
    m_prime = [[(d[i] * mat[i][j]) % p for j in range(n)] for i in range(n)]
    for i in range(n):
        assert m_prime[i][i] == 0
        for j in range(n):
            assert (m_prime[i][j] + m_prime[j][i]) % p == 0
    return m_prime


def check_2matroid_and_tight(mat, p: int) -> None:
    """Verify axioms 2.1-2.4 and tightness on the 2-matroid represented by mat w.r.t. T={0..n-1}."""
    n = len(mat)
    # Encode subtransversal as tuple of length n with entries: 0 (absent), 1 (in T), 2 (in T~).
    ranks = {}
    for a in itertools.product((0, 1, 2), repeat=n):
        rows = [i for i in range(n) if a[i] == 2]
        cols = [i for i in range(n) if a[i] != 1]
        a2_sz = 0
        for i in range(n):
            if a[i] == 1:
                a2_sz += 1
        sub = [[mat[r][c] for c in cols] for r in rows]
        ranks[a] = mat_rank_mod_p(sub, p) + a2_sz

    # Axiom 2.1
    assert ranks[(0,) * n] == 0
    # Axioms 2.2 and 2.4
    for a, ra in ranks.items():
        for i in range(n):
            if a[i] == 0:
                a1 = list(a)
                a1[i] = 1
                a2 = list(a)
                a2[i] = 2
                r1 = ranks[tuple(a1)]
                r2 = ranks[tuple(a2)]
                assert ra <= r1 <= ra + 1
                assert ra <= r2 <= ra + 1
                assert (r1 - ra) + (r2 - ra) >= 1
    # Axiom 2.3 (submodularity on compatible pairs)
    states = list(ranks.keys())
    for a in states:
        ra = ranks[a]
        for b in states:
            compat = True
            u = [0] * n
            inter = [0] * n
            for i in range(n):
                ai, bi = a[i], b[i]
                if ai != 0 and bi != 0 and ai != bi:
                    compat = False
                    break
                u[i] = ai if ai != 0 else bi
                inter[i] = ai if ai == bi else 0
            if compat:
                assert ra + ranks[b] >= ranks[tuple(u)] + ranks[tuple(inter)]
    # Tightness on all transversals (entries in {1, 2})
    for t in itertools.product((1, 2), repeat=n):
        rt = ranks[t]
        for i in range(n):
            tf = list(t)
            tf[i] = 2 if t[i] == 1 else 1
            assert (rt - ranks[tuple(tf)]) & 1 == 1


def main() -> None:
    ast_self_audit(Path(__file__).resolve())
    print("AST_SELF_AUDIT=PASS")

    # Suite 1: exhaustive zero-diagonal symmetric matrices over F_2, F_3, F_5.
    suite1_counts = []
    f3_n4_even_mats = []
    for (p, ns) in ((2, (2, 3, 4)), (3, (2, 3, 4)), (5, (2, 3))):
        for n in ns:
            pairs = [(i, j) for i in range(n) for j in range(i + 1, n)]
            total = 0
            even_cnt = 0
            nonbip_even = 0
            for vals in itertools.product(range(p), repeat=len(pairs)):
                total += 1
                mat = [[0] * n for _ in range(n)]
                for (i, j), v in zip(pairs, vals):
                    mat[i][j] = v
                    mat[j][i] = v
                all_even = True
                for mask in range(1, 1 << n):
                    s = [i for i in range(n) if (mask >> i) & 1]
                    sub = [[mat[i][j] for j in s] for i in s]
                    if (mat_rank_mod_p(sub, p) & 1) == 1:
                        all_even = False
                        break
                if all_even:
                    even_cnt += 1
                    col = bipartition_support(mat)
                    if col is None:
                        nonbip_even += 1
                    if p == 3 and n == 4:
                        f3_n4_even_mats.append((mat, col))
            if p != 2:
                assert nonbip_even == 0, (p, n, nonbip_even)
            else:
                # Over F_2, zero-diagonal symmetric matrices are already skew-symmetric.
                if n >= 3:
                    assert nonbip_even > 0
            suite1_counts.append((p, n, total, even_cnt, nonbip_even))
    print(f"SUITE1_OK counts={suite1_counts}")

    # Suite 2: exact Leibniz determinant formula on induced odd cycles C_3, C_5, C_7.
    cyc_checked = 0
    for (p, length, weights) in (
        (3, 3, (1, 2, 1)),
        (3, 5, (1, 1, 2, 1, 2)),
        (3, 7, (2, 1, 1, 2, 2, 1, 1)),
        (5, 3, (2, 3, 4)),
        (5, 5, (1, 2, 3, 4, 2)),
        (5, 7, (3, 1, 4, 2, 2, 3, 1)),
        (7, 3, (2, 4, 6)),
        (7, 5, (2, 5, 3, 6, 4)),
        (7, 7, (1, 3, 5, 2, 4, 6, 1)),
    ):
        mat = [[0] * length for _ in range(length)]
        prod_w = 1
        for r in range(length):
            nxt = (r + 1) % length
            w = weights[r] % p
            assert w != 0
            mat[r][nxt] = w
            mat[nxt][r] = w
            prod_w = (prod_w * w) % p
        expected = (2 * prod_w) % p
        assert expected != 0
        got = det_leibniz_mod_p(mat, p)
        assert got == expected, (p, length, got, expected)
        assert mat_rank_mod_p(mat, p) == length
        cyc_checked += 1
    print(f"SUITE2_OK odd_cycles_leibniz_checked={cyc_checked}")

    # Suite 3: sign-flip M' = DM rank equality across all 256 (R, C) pairs and full
    # 2-matroid axioms 2.1-2.4 & tightness for every even-rank n=4 symmetric matrix over F_3.
    sub_pairs_checked = 0
    axioms_checked = 0
    for mat, col in f3_n4_even_mats:
        assert col is not None
        m_prime = build_skew_flip(mat, col, 3)
        for rmask in range(16):
            rows = [i for i in range(4) if (rmask >> i) & 1]
            for cmask in range(16):
                cols = [j for j in range(4) if (cmask >> j) & 1]
                s1 = [[mat[r][c] for c in cols] for r in rows]
                s2 = [[m_prime[r][c] for c in cols] for r in rows]
                assert mat_rank_mod_p(s1, 3) == mat_rank_mod_p(s2, 3)
                sub_pairs_checked += 1
        check_2matroid_and_tight(mat, 3)
        check_2matroid_and_tight(m_prime, 3)
        axioms_checked += 1
    # Also check a dense K_{2,2} (4-cycle) with distinct nonzero weights over F_3 and K_{2,3}, K_{3,3} over F_5, F_7.
    k22 = [[0, 0, 1, 2], [0, 0, 2, 1], [1, 2, 0, 0], [2, 1, 0, 0]]
    check_2matroid_and_tight(k22, 3)
    k22_p = build_skew_flip(k22, bipartition_support(k22), 3)
    check_2matroid_and_tight(k22_p, 3)
    extra_checked = 0
    for (p, xsz, ysz, weights) in (
        (5, 2, 3, [[1, 2, 3], [4, 1, 2]]),
        (7, 3, 3, [[1, 2, 4], [3, 5, 1], [2, 6, 3]]),
    ):
        n = xsz + ysz
        mat = [[0] * n for _ in range(n)]
        for i in range(xsz):
            for j in range(ysz):
                w = weights[i][j]
                mat[i][xsz + j] = w
                mat[xsz + j][i] = w
        col = bipartition_support(mat)
        assert col is not None
        m_prime = build_skew_flip(mat, col, p)
        # Verify principal ranks are all even and all (R, C) ranks agree on all masks.
        for rmask in range(1 << n):
            rows = [i for i in range(n) if (rmask >> i) & 1]
            s_diag = [[mat[r][c] for c in rows] for r in rows]
            assert (mat_rank_mod_p(s_diag, p) & 1) == 0
            for cmask in range(1 << n):
                cols = [j for j in range(n) if (cmask >> j) & 1]
                s1 = [[mat[r][c] for c in cols] for r in rows]
                s2 = [[m_prime[r][c] for c in cols] for r in rows]
                assert mat_rank_mod_p(s1, p) == mat_rank_mod_p(s2, p)
                extra_checked += 1
    print(f"SUITE3_OK f3_n4_even={len(f3_n4_even_mats)} sub_pairs={sub_pairs_checked} axioms_checked={axioms_checked} extra_pairs={extra_checked}")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
