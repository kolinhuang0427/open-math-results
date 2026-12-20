"""Exact verification for disproof of Dukes (arXiv:math/0412222v1) Conjecture 4.1(i)."""

import ast


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as f:
        src = f.read()
    tree = ast.parse(src, filename=path)
    for node in ast.walk(tree):
        if isinstance(node, (ast.Div, ast.Pow)):
            raise AssertionError(f"Disallowed op {type(node).__name__} at line {node.lineno}")
        if isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise AssertionError(f"Disallowed literal {type(node.value).__name__} at line {node.lineno}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in ("float", "complex", "pow"):
                raise AssertionError(f"Disallowed call {node.func.id} at line {node.lineno}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name in ("math", "cmath", "fractions", "decimal", "numpy", "scipy", "sympy", "mpmath"):
                    raise AssertionError(f"Disallowed import {alias.name} at line {node.lineno}")
        if isinstance(node, ast.ImportFrom) and node.module in (
            "math", "cmath", "fractions", "decimal", "numpy", "scipy", "sympy", "mpmath"
        ):
            raise AssertionError(f"Disallowed import-from {node.module} at line {node.lineno}")


def is_involution(perm):
    n = len(perm)
    seen = [False] * n
    for i, v in enumerate(perm):
        if not (1 <= v <= n) or seen[v - 1]:
            return False
        seen[v - 1] = True
        if perm[v - 1] != i + 1:
            return False
    return True


def maj(perm):
    total = 0
    for i in range(len(perm) - 1):
        if perm[i] > perm[i + 1]:
            total += i + 1
    return total


def involutions(n):
    res = []
    used = [False] * (n + 1)
    p = [0] * (n + 1)

    def bt(i):
        if i > n:
            res.append(tuple(p[1:]))
            return
        if used[i]:
            bt(i + 1)
            return
        used[i] = True
        p[i] = i
        bt(i + 1)
        for j in range(i + 1, n + 1):
            if not used[j]:
                used[j] = True
                p[i] = j
                p[j] = i
                bt(i + 1)
                used[j] = False
        used[i] = False

    bt(1)
    return res


def maj_coeffs_bruteforce(n):
    deg = n * (n - 1) // 2
    coeffs = [0] * (deg + 1)
    invs = involutions(n)
    for pi in invs:
        assert is_involution(pi)
        coeffs[maj(pi)] += 1
    return len(invs), coeffs


def maj_coeffs_gf(n):
    qmax = n * (n - 1) // 2
    c = [{0: 1}]
    for j in range(n + 1):
        nc = [dict(d) for d in c] + [{}]
        for k, d in enumerate(c):
            for q0, v in d.items():
                nc[k + 1][q0 + j] = nc[k + 1].get(q0 + j, 0) - v
        c = nc

    def g_nr(r):
        dp = [{} for _ in range(n + 1)]
        dp[0][0] = 1

        def add_factor(wt_u, wt_q):
            for u in range(wt_u, n + 1):
                src = dp[u - wt_u]
                if not src:
                    continue
                dst = dp[u]
                for q0, val in src.items():
                    nq = q0 + wt_q
                    if nq <= qmax:
                        dst[nq] = dst.get(nq, 0) + val

        for s in range(r + 1):
            add_factor(1, s)
        for i in range(r + 1):
            for j in range(i + 1, r + 1):
                add_factor(2, i + j)
        return dp[n]

    G = [g_nr(r) for r in range(n + 1)]
    ans = {}
    for k in range(n + 1):
        for r in range(n + 1 - k):
            for q1, v1 in c[k].items():
                for q2, v2 in G[r].items():
                    q = q1 + q2
                    if q <= qmax:
                        ans[q] = ans.get(q, 0) + v1 * v2
    return [ans.get(i, 0) for i in range(qmax + 1)]


def log_concave_failures(coeffs):
    return [
        (i, coeffs[i - 1], coeffs[i], coeffs[i + 1])
        for i in range(1, len(coeffs) - 1)
        if coeffs[i] * coeffs[i] < coeffs[i - 1] * coeffs[i + 1]
    ]


DUKES_N10 = [
    1, 1, 2, 4, 7, 12, 19, 29, 44, 64, 89, 119, 158, 201, 250, 304,
    358, 412, 464, 508, 546, 572, 584, 584, 572, 546, 508, 464, 412,
    358, 304, 250, 201, 158, 119, 89, 64, 44, 29, 19, 12, 7, 4, 2, 1, 1,
]


def main():
    ast_self_audit(__file__)
    print("AST self-audit: PASS")

    # Suite 1: Brute-force enumeration for 1 <= n <= 10
    expected_counts = {1: 1, 2: 2}
    for n in range(3, 11):
        expected_counts[n] = expected_counts[n - 1] + (n - 1) * expected_counts[n - 2]

    expected_fails = {
        1: [],
        2: [],
        3: [],
        4: [(1, 1, 1, 2), (5, 2, 1, 1)],
        5: [(1, 1, 1, 2), (9, 2, 1, 1)],
        6: [(1, 1, 1, 2), (4, 4, 5, 7), (11, 7, 5, 4), (14, 2, 1, 1)],
        7: [(1, 1, 1, 2), (20, 2, 1, 1)],
        8: [
            (1, 1, 1, 2),
            (5, 7, 10, 16),
            (9, 30, 37, 46),
            (11, 46, 52, 60),
            (17, 60, 52, 46),
            (19, 46, 37, 30),
            (23, 16, 10, 7),
            (27, 2, 1, 1),
        ],
        9: [
            (1, 1, 1, 2),
            (5, 7, 11, 18),
            (7, 18, 26, 38),
            (29, 38, 26, 18),
            (31, 18, 11, 7),
            (35, 2, 1, 1),
        ],
        10: [(1, 1, 1, 2), (44, 2, 1, 1)],
    }

    bf_results = {}
    for n in range(1, 11):
        cnt, coeffs = maj_coeffs_bruteforce(n)
        assert cnt == expected_counts[n], f"n={n}: cnt={cnt} != {expected_counts[n]}"
        assert sum(coeffs) == cnt
        assert coeffs == coeffs[::-1], f"n={n}: not symmetric"
        if n >= 4:
            assert coeffs[0] == 1 and coeffs[1] == 1 and coeffs[2] == 2
        if n == 4:
            assert coeffs == [1, 1, 2, 2, 2, 1, 1]
        if n == 10:
            assert coeffs == DUKES_N10, "n=10 mismatch with Dukes printed polynomial"
        fails = log_concave_failures(coeffs)
        assert fails == expected_fails[n], f"n={n}: fails={fails} != {expected_fails[n]}"
        bf_results[n] = coeffs
    print("Suite 1 (brute-force n=1..10, symmetry, Dukes n=10 match, failure sets): PASS")

    # Suite 2: Independent Adin-Brenti-Roichman generating function cross-check
    for n in range(1, 11):
        gf_coeffs = maj_coeffs_gf(n)
        assert gf_coeffs == bf_results[n], f"GF mismatch at n={n}"
    print("Suite 2 (independent ABR generating function n=1..10): PASS")

    # Suite 3: Explicit witness checks for n=6 interior failure and universal witnesses n=4..25
    invs6 = involutions(6)
    by_maj = {3: [], 4: [], 5: []}
    for pi in invs6:
        m = maj(pi)
        if m in by_maj:
            by_maj[m].append(pi)
    assert len(by_maj[3]) == 4
    assert len(by_maj[4]) == 5
    assert len(by_maj[5]) == 7
    assert 5 * 5 < 4 * 7

    for n in range(4, 26):
        p_id = tuple(range(1, n + 1))
        p_12 = (2, 1) + tuple(range(3, n + 1))
        p_23 = (1, 3, 2) + tuple(range(4, n + 1))
        p_1324 = (3, 4, 1, 2) + tuple(range(5, n + 1))
        for p, want in [(p_id, 0), (p_12, 1), (p_23, 2), (p_1324, 2)]:
            assert is_involution(p)
            assert maj(p) == want
        assert p_23 != p_1324
    print("Suite 3 (explicit I_6 interior witnesses 4,5,7 and universal witnesses n=4..25): PASS")
    print("I_6 maj=3:", by_maj[3])
    print("I_6 maj=4:", by_maj[4])
    print("I_6 maj=5:", by_maj[5])
    print("ALL 3 SUITES PASSED")


if __name__ == "__main__":
    main()
