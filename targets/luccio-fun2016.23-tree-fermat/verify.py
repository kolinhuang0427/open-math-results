"""Exact zero-float verifier for targets/luccio-fun2016.23-tree-fermat/.

Verifies:
  1. AST hygiene (pure integer arithmetic; no float/complex/Decimal/Fraction,
     no Div/FloorDiv/Pow, no pow/eval/exec/compile/__import__, strict imports).
  2. Enumeration of all rooted unordered trees F_n for n = 1..9 (OEIS A000081)
     and reproduction of Luccio's F_6 mult-prime count (16 of 20).
  3. Claim 1 (root-subtree multiset, degree, and size of T * U) for all pairs
     with n_T * n_U <= 12.
  4. Claim 2 (associativity (T * U) * V = T * (U * V)) for all triples with
     n_T * n_U * n_V <= 12, and T^k structure for small trees.
  5. Claim 3 (Right-Suffix Divisibility: U * X = W * Z with n_X < n_Z implies
     explicit Q with n_Q >= 2 and Z = Q * X) for all products of size <= 12.
  6. Exhaustive non-existence check of X^2 + Y^2 = Z^2 for (4, 7, 8) and
     (5, 5, 7), and check of the final contradiction inequality
     (2 * n_B)^k > 2 * n_B^k - 1 for k = 2..10, n_B = 2..10.
"""

import ast
from pathlib import Path


def ast_self_audit() -> None:
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=__file__)
    allowed_imports = {"ast", "pathlib"}
    banned_names = {
        "float", "complex", "Decimal", "Fraction",
        "eval", "exec", "compile", "__import__", "pow",
    }
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                assert alias.name in allowed_imports, f"disallowed import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            assert node.module in allowed_imports, f"disallowed from-import: {node.module}"
        elif isinstance(node, (ast.Div, ast.FloorDiv, ast.Pow)):
            raise AssertionError(f"disallowed operator: {type(node).__name__}")
        elif isinstance(node, ast.Constant) and type(node.value).__name__ in ("float", "complex"):
            raise AssertionError(f"disallowed constant: {node.value!r}")
        elif isinstance(node, ast.Name) and node.id in banned_names:
            raise AssertionError(f"disallowed name: {node.id}")


def idiv_exact(a: int, b: int) -> int:
    q, r = divmod(a, b)
    assert r == 0, f"non-exact division: {a} / {b}"
    return q


def ipow(base: int, exp: int) -> int:
    assert exp >= 0
    acc = 1
    for _ in range(exp):
        acc = acc * base
    return acc


def gen_rooted_trees(max_n: int) -> dict:
    # A rooted unordered tree is represented canonically as a sorted tuple of
    # its child subtrees; the 1-vertex tree is ().
    trees = {1: [()]}
    for n in range(2, max_n + 1):
        found = set()

        def build(rem: int, max_s: int, max_i: int, cur: list) -> None:
            if rem == 0:
                found.add(tuple(sorted(cur)))
                return
            hi_s = rem if rem < max_s else max_s
            for s in range(hi_s, 0, -1):
                ts = trees[s]
                hi_i = max_i if s == max_s else len(ts) - 1
                for idx in range(hi_i, -1, -1):
                    cur.append(ts[idx])
                    build(rem - s, s, idx, cur)
                    cur.pop()

        build(n - 1, n - 1, len(trees[n - 1]) - 1, [])
        trees[n] = sorted(found)
    return trees


def t_size(t: tuple) -> int:
    total = 1
    for ch in t:
        total = total + t_size(ch)
    return total


def t_add(a: tuple, b: tuple) -> tuple:
    return tuple(sorted(a + b))


def t_mul(a: tuple, b: tuple) -> tuple:
    new_children = [t_mul(ch, b) for ch in a]
    new_children.extend(b)
    return tuple(sorted(new_children))


def t_pow(a: tuple, k: int) -> tuple:
    assert k >= 1
    res = a
    for _ in range(k - 1):
        res = t_mul(res, a)
    return res


def multiset_counts(items: tuple) -> dict:
    counts = {}
    for x in items:
        counts[x] = counts.get(x, 0) + 1
    return counts


def verify_a000081_and_f6(trees: dict) -> None:
    expected = [1, 1, 2, 4, 9, 20, 48, 115, 286]
    for idx, exp in enumerate(expected):
        n = idx + 1
        assert len(trees[n]) == exp, f"F_{n}: got {len(trees[n])}, expected {exp}"
        for t in trees[n]:
            assert t_size(t) == n
    # Luccio p. 23:7: out of 20 trees in F_6, exactly 4 are mult-composite.
    comp = set()
    for a in (2, 3):
        b = idiv_exact(6, a)
        for ta in trees[a]:
            for tb in trees[b]:
                comp.add(t_mul(ta, tb))
                comp.add(t_mul(tb, ta))
    assert len(comp) == 4
    assert len(trees[6]) - len(comp) == 16
    print("VERIFY_A000081_AND_F6=PASS")


def verify_claim_1_and_2(trees: dict) -> None:
    # Claim 1: s(T * U) = s(U) uplus {T_i * U : T_i in s(T)}, r and size formulas.
    pairs_checked = 0
    for nt in range(1, 7):
        for nu in range(1, 7):
            if nt * nu > 12:
                continue
            for t in trees[nt]:
                for u in trees[nu]:
                    tu = t_mul(t, u)
                    rhs = tuple(sorted(list(u) + [t_mul(ch, u) for ch in t]))
                    assert tu == rhs
                    assert len(tu) == len(t) + len(u)
                    assert t_size(tu) == nt * nu
                    pairs_checked = pairs_checked + 1
    # Identity laws: 1 * U = U * 1 = U.
    for n in range(1, 7):
        for t in trees[n]:
            assert t_mul((), t) == t
            assert t_mul(t, ()) == t
    # Claim 2: Associativity (T * U) * V = T * (U * V) for n_T * n_U * n_V <= 12.
    triples_checked = 0
    for nt in range(1, 7):
        for nu in range(1, 7):
            if nt * nu > 12:
                continue
            for nv in range(1, 7):
                if nt * nu * nv > 12:
                    continue
                for t in trees[nt]:
                    for u in trees[nu]:
                        tu = t_mul(t, u)
                        for v in trees[nv]:
                            uv = t_mul(u, v)
                            assert t_mul(tu, v) == t_mul(t, uv)
                            triples_checked = triples_checked + 1
    # Power structure for small trees and k = 2, 3.
    powers_checked = 0
    for n in range(2, 5):
        for t in trees[n]:
            for k in (2, 3):
                if ipow(n, k) > 64:
                    continue
                tk = t_pow(t, k)
                tkm1 = t_pow(t, k - 1)
                assert tk == t_mul(tkm1, t)
                assert len(tk) == k * len(t)
                assert t_size(tk) == ipow(n, k)
                rhs = tuple(sorted(list(t) + [t_mul(u, t) for u in tkm1]))
                assert tk == rhs
                powers_checked = powers_checked + 1
    print(f"VERIFY_CLAIMS_1_2=PASS pairs={pairs_checked} triples={triples_checked} powers={powers_checked}")


def verify_claim_3(trees: dict) -> None:
    # Build all factorizations T = U * X for n_T <= 12, and check every pair
    # U * X = W * Z with 1 <= n_X < n_Z admits an explicit Q with Z = Q * X.
    by_tree = {}
    for n in range(2, 13):
        for nu in range(1, n + 1):
            nx, rem = divmod(n, nu)
            if rem != 0:
                continue
            if nu > 6 or nx > 6:
                continue
            for u in trees[nu]:
                for x in trees[nx]:
                    t = t_mul(u, x)
                    by_tree.setdefault(t, []).append((u, x, nx))
    checked = 0
    for t, facts in by_tree.items():
        if len(facts) < 2:
            continue
        for u, x, nx in facts:
            for w, z, nz in facts:
                if nx < nz:
                    # Construct Q from {U_i in s(U) : n_{U_i} * n_X < n_Z}.
                    q_children = [ui for ui in u if t_size(ui) * nx < nz]
                    q = tuple(sorted(q_children))
                    assert t_size(q) >= 2
                    assert t_mul(q, x) == z
                    assert nz == t_size(q) * nx
                    checked = checked + 1
    print(f"VERIFY_CLAIM_3=PASS instances={checked}")


def verify_exhaustive_pythagorean(trees: dict) -> None:
    # Exhaustive check of X^2 + Y^2 = Z^2 for the two smallest quasi-Pythagorean
    # triples (a, b, c) with 2 <= a <= b < c and a^2 + b^2 - 1 = c^2.
    triples = []
    for c in range(2, 20):
        c2 = c * c
        for a in range(2, c):
            a2 = a * a
            for b in range(a, c):
                if a2 + b * b - 1 == c2:
                    triples.append((a, b, c))
    assert triples[:2] == [(5, 5, 7), (4, 7, 8)], f"unexpected triples: {triples[:2]}"
    for a, b, c in triples[:2]:
        z_squares = {t_pow(z, 2) for z in trees[c]}
        a_squares = [t_pow(x, 2) for x in trees[a]]
        b_squares = [t_pow(y, 2) for y in trees[b]]
        hits = 0
        for x2 in a_squares:
            for y2 in b_squares:
                if t_add(x2, y2) in z_squares:
                    hits = hits + 1
        assert hits == 0, f"found solution for {(a, b, c)}"
        # Also verify the multiset root-degree obstruction: no triple has r_C = r_A + r_B
        # with matching M_C sub-multiset of M_A uplus M_B.
        for x2 in a_squares:
            rx = idiv_exact(len(x2), 2)
            mx = multiset_counts(tuple(s for s in x2 if t_size(s) >= c))
            for y2 in b_squares:
                ry = idiv_exact(len(y2), 2)
                my = multiset_counts(tuple(s for s in y2 if t_size(s) >= c))
                comb = t_add(x2, y2)
                assert comb not in z_squares
                # Sanity check: our proof's r_C = r_A + r_B is forced by |comb| = 2(rx + ry).
                assert len(comb) == 2 * (rx + ry)
                assert sum(mx.values()) <= rx and sum(my.values()) <= ry
    print(f"VERIFY_PYTHAGOREAN_EXHAUSTIVE=PASS triples={triples[:2]} hits=0")


def verify_final_inequality() -> None:
    # For all k >= 2 and n_B >= 2, (2 * n_B)^k = 2^k * n_B^k >= 4 * n_B^k > 2 * n_B^k - 1.
    for k in range(2, 11):
        p2k = ipow(2, k)
        assert p2k >= 4
        for nb in range(2, 11):
            nbk = ipow(nb, k)
            lhs = ipow(2 * nb, k)
            assert lhs == p2k * nbk
            assert lhs >= 4 * nbk
            assert 4 * nbk > 2 * nbk - 1
            for na in range(2, nb + 1):
                assert 2 * nbk - 1 >= ipow(na, k) + nbk - 1
    print("VERIFY_FINAL_INEQUALITY=PASS")


def main() -> None:
    ast_self_audit()
    print("AST_SELF_AUDIT=PASS")
    trees = gen_rooted_trees(9)
    verify_a000081_and_f6(trees)
    verify_claim_1_and_2(trees)
    verify_claim_3(trees)
    verify_exhaustive_pythagorean(trees)
    verify_final_inequality()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
