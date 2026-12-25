"""Exact zero-float verifier for Pachter (1997) E-JC 4 #R29, Conjecture 5.

Refutes the consecutive-removal perfect-square clause of Conjecture 2 as
extended to all holey squares H(n, m) by Conjecture 5.

Smallest counterexample: H(4, 1) with k = 2 step-diagonal dominoes removed:
    #G = 53858 = 2^1 * 26929,  164^2 = 26896 < 26929 < 27225 = 165^2.
"""

import ast
import pathlib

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
}
PRIMES = (1000000007, 1000000009, 998244353)


def ast_self_audit():
    src = pathlib.Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src, filename=__file__)
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                top = alias.name.split(".")[0]
                if top not in ALLOWED_IMPORTS:
                    raise AssertionError(f"Disallowed import: {alias.name}")
        elif isinstance(node, ast.ImportFrom):
            top = (node.module or "").split(".")[0]
            if node.level != 0 or top not in ALLOWED_IMPORTS:
                raise AssertionError(f"Disallowed from-import: {node.module}")
        elif isinstance(node, ast.Name):
            if node.id in BANNED_NAMES:
                raise AssertionError(f"Disallowed name: {node.id}")
        elif isinstance(node, ast.Attribute):
            if node.attr in BANNED_NAMES:
                raise AssertionError(f"Disallowed attribute: {node.attr}")
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ in ("float", "complex"):
                raise AssertionError(f"Disallowed constant: {node.value!r}")
        elif isinstance(node, (ast.BinOp, ast.AugAssign)):
            if isinstance(node.op, (ast.Div, ast.FloorDiv, ast.Pow)):
                raise AssertionError(f"Disallowed op: {type(node.op).__name__}")
    print("AST_SELF_AUDIT=PASS")


def hole_cells(n, m):
    if m == 0:
        return set()
    return {
        (r, c)
        for r in range(n - m, n + m)
        for c in range(n - m, n + m)
    }


def step_diag_dominoes(indices):
    out = set()
    for t in indices:
        out.add((t, t))
        out.add((t, t + 1))
    return out


def split_two(x):
    if x <= 0:
        raise AssertionError(f"Expected positive count, got {x}")
    e = 0
    while (x & 1) == 0:
        x >>= 1
        e += 1
    return e, x


def isqrt_exact(x):
    if x < 0:
        raise AssertionError("Negative input to isqrt_exact")
    lo = 0
    hi = 1
    while hi * hi < x:
        hi <<= 1
    while lo < hi:
        mid = (lo + hi + 1) >> 1
        if mid * mid <= x:
            lo = mid
        else:
            hi = mid - 1
    return lo


def check_square(x):
    r = isqrt_exact(x)
    return (r * r == x), r


def count_tilings_dp(side, blocked, banned_edges=()):
    banned = set()
    for a, b in banned_edges:
        banned.add((a, b))
        banned.add((b, a))
    dp = {0: 1}
    for r in range(side):
        for c in range(side):
            u = r * side + c
            is_blk = (r, c) in blocked
            ndp = {}
            for mask, cnt in dp.items():
                if is_blk:
                    if not (mask & 1):
                        nm = mask >> 1
                        ndp[nm] = ndp.get(nm, 0) + cnt
                elif mask & 1:
                    nm = mask >> 1
                    ndp[nm] = ndp.get(nm, 0) + cnt
                else:
                    if (
                        c + 1 < side
                        and (r, c + 1) not in blocked
                        and not (mask & 2)
                        and (u, u + 1) not in banned
                    ):
                        nm = (mask >> 1) | 1
                        ndp[nm] = ndp.get(nm, 0) + cnt
                    if (
                        r + 1 < side
                        and (r + 1, c) not in blocked
                        and (u, u + side) not in banned
                    ):
                        nm = (mask >> 1) | (1 << (side - 1))
                        ndp[nm] = ndp.get(nm, 0) + cnt
            dp = ndp
    return dp.get(0, 0)


def mod_pow(base, exp, mod):
    res = 1
    b = base % mod
    e = exp
    while e > 0:
        if e & 1:
            res = (res * b) % mod
        b = (b * b) % mod
        e >>= 1
    return res


def kasteleyn_matrix(side, blocked):
    blacks = []
    whites = []
    for r in range(side):
        for c in range(side):
            if (r, c) in blocked:
                continue
            if ((r + c) & 1) == 0:
                blacks.append((r, c))
            else:
                whites.append((r, c))
    if len(blacks) != len(whites):
        raise AssertionError("Imbalanced bipartition")
    w_idx = {pos: i for i, pos in enumerate(whites)}
    dim = len(blacks)
    mat = [[0] * dim for _ in range(dim)]
    for i, (r, c) in enumerate(blacks):
        # Horizontal edges have weight +1.
        for dc in (-1, 1):
            nb = (r, c + dc)
            if nb in w_idx:
                mat[i][w_idx[nb]] = 1
        # Vertical edges in column c have weight (-1)^c.
        w = 1 if (c & 1) == 0 else -1
        for dr in (-1, 1):
            nb = (r + dr, c)
            if nb in w_idx:
                mat[i][w_idx[nb]] = w
    return mat


def det_mod(mat, mod):
    n = len(mat)
    a = [[x % mod for x in row] for row in mat]
    det = 1
    for col in range(n):
        pivot = -1
        for r in range(col, n):
            if a[r][col] != 0:
                pivot = r
                break
        if pivot == -1:
            return 0
        if pivot != col:
            a[col], a[pivot] = a[pivot], a[col]
            det = (mod - det) % mod
        pv = a[col][col]
        det = (det * pv) % mod
        inv_pv = mod_pow(pv, mod - 2, mod)
        row_c = a[col]
        for r in range(col + 1, n):
            val = a[r][col]
            if val != 0:
                factor = (val * inv_pv) % mod
                row_r = a[r]
                for j in range(col, n):
                    row_r[j] = (row_r[j] - factor * row_c[j]) % mod
    return det


def count_tilings_kasteleyn_crt(side, blocked):
    mat = kasteleyn_matrix(side, blocked)
    val = 0
    mod_prod = 1
    for p in PRIMES:
        r = det_mod(mat, p)
        inv = mod_pow(mod_prod % p, p - 2, p)
        t = ((r - val) % p) * inv % p
        val += t * mod_prod
        mod_prod *= p
    if (val << 1) >= mod_prod:
        val -= mod_prod
    if val < 0:
        val = -val
    return val


def suite1_controls():
    expected_full = {
        2: [(2, 3), (1, 3), (0, 1)],
        3: [(3, 29), (2, 29), (1, 11), (0, 1)],
        4: [(4, 901), (3, 901), (2, 351), (1, 45), (0, 1)],
        5: [(5, 89893), (4, 89893), (3, 35307), (2, 5009), (1, 197), (0, 1)],
    }
    for n, exp_list in expected_full.items():
        for k, (exp_e, exp_root) in enumerate(exp_list):
            blk = step_diag_dominoes(range(k))
            cnt = count_tilings_dp(2 * n, blk)
            e, odd = split_two(cnt)
            sq, r = check_square(odd)
            if not (e == exp_e and sq and r == exp_root):
                raise AssertionError(f"Full control failed at n={n}, k={k}: {cnt}")

    # H(3, 1) and H(4, 2) pass for all k = 0, 1, 2.
    for n, m, exp_roots in ((3, 1, (19, 19, 1)), (4, 2, (129, 129, 1))):
        h = hole_cells(n, m)
        for k, er in enumerate(exp_roots):
            cnt = count_tilings_dp(2 * n, h | step_diag_dominoes(range(k)))
            e, odd = split_two(cnt)
            sq, r = check_square(odd)
            if not (e == (n - m - k) and sq and r == er):
                raise AssertionError(f"H({n},{m}) k={k} mismatch: {cnt}")

    # Confirm Conjecture 3 holds on H(4,1), H(5,1), H(5,2) for single dominoes d_t.
    single_checks = (
        (4, 1, 373, (556516, 228276, 353604)),
        (5, 1, 52861, (22354282568, 8733905864, 15234540200, 9265053192)),
        (5, 2, 5083, (103347556, 43327492, 65530036)),
    )
    for n, m, root0, exp_vals in single_checks:
        h = hole_cells(n, m)
        for t, exp_v in enumerate(exp_vals):
            cnt = count_tilings_dp(2 * n, h | step_diag_dominoes((t,)))
            e, odd = split_two(cnt)
            if cnt != exp_v or e != (n - m - 1) or (odd % root0) != 0:
                raise AssertionError(f"Single d_{t} check failed on H({n},{m})")

    # Primal edge deletion (without removing endpoints) fails on 4x4: both edges -> 13.
    e_del = count_tilings_dp(4, set(), banned_edges=((0, 1), (5, 6)))
    if e_del != 13:
        raise AssertionError(f"Expected primal-edge-only 4x4 count 13, got {e_del}")
    print("SUITE1_OK full_n=2..5 h31_h42=PASS singles_conj3=PASS primal_edge_4x4=13")


def suite2_primary_h41():
    h = hole_cells(4, 1)
    expected = (
        (0, 1113032, 3, 139129, True, 373),
        (1, 556516, 2, 139129, True, 373),
        (2, 53858, 1, 26929, False, 164),
        (3, 1, 0, 1, True, 1),
    )
    for k, exp_c, exp_e, exp_odd, exp_sq, exp_r in expected:
        cnt = count_tilings_dp(8, h | step_diag_dominoes(range(k)))
        e, odd = split_two(cnt)
        sq, r = check_square(odd)
        if (cnt, e, odd, sq, r) != (exp_c, exp_e, exp_odd, exp_sq, exp_r):
            raise AssertionError(f"H(4,1) k={k} mismatch: {(cnt, e, odd, sq, r)}")
    if not (164 * 164 < 26929 < 165 * 165):
        raise AssertionError("Bracket failed for 26929")

    # Reverse order from the hole corner also fails immediately.
    r1 = count_tilings_dp(8, h | step_diag_dominoes((2,)))
    r2 = count_tilings_dp(8, h | step_diag_dominoes((2, 1)))
    e1, o1 = split_two(r1)
    e2, o2 = split_two(r2)
    sq1, s1 = check_square(o1)
    sq2, s2 = check_square(o2)
    if (r1, e1, o1, sq1, s1) != (353604, 2, 88401, False, 297):
        raise AssertionError(f"H(4,1) rev k=1 mismatch: {r1}")
    if (r2, e2, o2, sq2, s2) != (60282, 1, 30141, False, 173):
        raise AssertionError(f"H(4,1) rev k=2 mismatch: {r2}")
    print("SUITE2_OK h41_k2=53858 odd=26929 bracket=164^2..165^2 rev_k1=353604 rev_k2=60282")


def suite3_additional():
    cases = (
        (5, 1, 0, 44708565136, 4, 2794285321, True, 52861),
        (5, 1, 1, 22354282568, 3, 2794285321, True, 52861),
        (5, 1, 2, 1577868964, 2, 394467241, False, 19861),
        (5, 1, 3, 2423906, 1, 1211953, False, 1100),
        (5, 1, 4, 1, 0, 1, True, 1),
        (5, 2, 0, 206695112, 3, 25836889, True, 5083),
        (5, 2, 1, 103347556, 2, 25836889, True, 5083),
        (5, 2, 2, 10676402, 1, 5338201, False, 2310),
        (5, 2, 3, 1, 0, 1, True, 1),
    )
    for n, m, k, exp_c, exp_e, exp_odd, exp_sq, exp_r in cases:
        blk = hole_cells(n, m) | step_diag_dominoes(range(k))
        cnt = count_tilings_dp(2 * n, blk)
        e, odd = split_two(cnt)
        sq, r = check_square(odd)
        if (cnt, e, odd, sq, r) != (exp_c, exp_e, exp_odd, exp_sq, exp_r):
            raise AssertionError(f"H({n},{m}) k={k} mismatch: {(cnt, e, odd, sq, r)}")
        if not exp_sq and not (r * r < odd < (r + 1) * (r + 1)):
            raise AssertionError(f"Bracket failed for H({n},{m}) k={k}")
    print("SUITE3_OK h51_k2=1577868964 h51_k3=2423906 h52_k2=10676402")


def suite4_kasteleyn_crosscheck():
    targets = (
        (4, 0, 0, 12988816),
        (4, 0, 2, 492804),
        (4, 0, 3, 4050),
        (4, 1, 0, 1113032),
        (4, 1, 1, 556516),
        (4, 1, 2, 53858),
        (4, 1, 3, 1),
        (5, 1, 0, 44708565136),
        (5, 1, 2, 1577868964),
        (5, 1, 3, 2423906),
        (5, 2, 2, 10676402),
    )
    for n, m, k, exp_c in targets:
        blk = hole_cells(n, m) | step_diag_dominoes(range(k))
        got = count_tilings_kasteleyn_crt(2 * n, blk)
        if got != exp_c:
            raise AssertionError(f"Kasteleyn CRT mismatch H({n},{m}) k={k}: {got} != {exp_c}")
    # Also cross-check reverse order on H(4, 1).
    h41 = hole_cells(4, 1)
    if count_tilings_kasteleyn_crt(8, h41 | step_diag_dominoes((2,))) != 353604:
        raise AssertionError("Kasteleyn CRT mismatch H(4,1) rev k=1")
    if count_tilings_kasteleyn_crt(8, h41 | step_diag_dominoes((2, 1))) != 60282:
        raise AssertionError("Kasteleyn CRT mismatch H(4,1) rev k=2")
    print(f"SUITE4_OK kasteleyn_crt_cases={len(targets) + 2} primes={list(PRIMES)}")


def main():
    ast_self_audit()
    suite1_controls()
    suite2_primary_h41()
    suite3_additional()
    suite4_kasteleyn_crosscheck()
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
