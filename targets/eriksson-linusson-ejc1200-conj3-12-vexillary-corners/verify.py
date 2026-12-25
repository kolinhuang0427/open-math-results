"""Pure-integer verification script for Eriksson-Linusson (1995), Conjecture 3.12."""

import ast
from pathlib import Path


def ast_self_audit() -> None:
    source = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(source, filename=__file__)
    allowed_imports = {"ast", "pathlib"}
    banned_names = {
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
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise AssertionError(f"Disallowed import: {alias.name}")
        elif isinstance(node, ast.ImportFrom):
            if node.module not in allowed_imports:
                raise AssertionError(f"Disallowed import from: {node.module}")
        elif isinstance(node, ast.Name) and node.id in banned_names:
            raise AssertionError(f"Banned name: {node.id}")
        elif isinstance(node, ast.Constant) and type(node.value).__name__ in {
            "float",
            "complex",
        }:
            raise AssertionError(f"Disallowed numeric literal: {node.value!r}")
        elif isinstance(node, (ast.BinOp, ast.AugAssign)) and isinstance(
            node.op, (ast.Div, ast.FloorDiv, ast.Pow)
        ):
            raise AssertionError(f"Disallowed operator: {type(node.op).__name__}")


def all_perms(items: tuple[int, ...]) -> list[tuple[int, ...]]:
    if len(items) <= 1:
        return [items]
    out: list[tuple[int, ...]] = []
    for idx, val in enumerate(items):
        rest = items[:idx] + items[idx + 1 :]
        for tail in all_perms(rest):
            out.append((val,) + tail)
    return out


def invert_perm(w: tuple[int, ...]) -> tuple[int, ...]:
    n = len(w)
    inv = [0] * n
    for i, val in enumerate(w):
        inv[val - 1] = i + 1
    return tuple(inv)


def rotate_180(w: tuple[int, ...]) -> tuple[int, ...]:
    n = len(w)
    return tuple(n + 1 - w[n - 1 - i] for i in range(n))


def essential_set(w: tuple[int, ...]) -> list[tuple[int, int]]:
    """Return Fulton's essential set E(w) in 1-indexed (row, col) coordinates."""
    n = len(w)
    inv = invert_perm(w)
    corners: list[tuple[int, int]] = []
    for i in range(1, n):
        wi = w[i - 1]
        wi1 = w[i]
        if wi1 < wi:
            for j in range(wi1, wi):
                if inv[j - 1] > i and inv[j] <= i:
                    corners.append((i, j))
    return corners


def has_comparable_pair(pts: list[tuple[int, int]]) -> bool:
    m = len(pts)
    for a in range(m):
        r1, c1 = pts[a]
        for b in range(m):
            if a == b:
                continue
            r2, c2 = pts[b]
            if r1 < r2 and c1 < c2:
                return True
    return False


def is_vex_by_corners(w: tuple[int, ...]) -> bool:
    return not has_comparable_pair(essential_set(w))


def avoids_2143(w: tuple[int, ...]) -> bool:
    n = len(w)
    for a1 in range(n):
        v1 = w[a1]
        for a2 in range(a1 + 1, n):
            v2 = w[a2]
            if v2 >= v1:
                continue
            for a3 in range(a2 + 1, n):
                v3 = w[a3]
                if v3 <= v1:
                    continue
                for a4 in range(a3 + 1, n):
                    v4 = w[a4]
                    if v1 < v4 < v3:
                        return False
    return True


def vexillary_perms(n: int) -> list[tuple[int, ...]]:
    """Backtracking generator for all 2143-avoiding permutations in S_n."""
    out: list[tuple[int, ...]] = []
    prefix: list[int] = []
    used = [False] * (n + 1)

    def can_extend(val: int) -> bool:
        m = len(prefix)
        # Check if (a1 < a2 < a3 < m) forms 2143 with w[m] = val
        for a3 in range(2, m):
            v3 = prefix[a3]
            if v3 <= val:
                continue
            for a1 in range(a3 - 1):
                v1 = prefix[a1]
                if v1 >= val:
                    continue
                for a2 in range(a1 + 1, a3):
                    if prefix[a2] < v1:
                        return False
        return True

    def dfs() -> None:
        if len(prefix) == n:
            out.append(tuple(prefix))
            return
        for val in range(1, n + 1):
            if not used[val] and can_extend(val):
                used[val] = True
                prefix.append(val)
                dfs()
                prefix.pop()
                used[val] = False

    dfs()
    return out


def nw_rank(w: tuple[int, ...], i: int, j: int) -> int:
    cnt = 0
    for r in range(i):
        if w[r] <= j:
            cnt += 1
    return cnt


def se_rank(w: tuple[int, ...], i: int, j: int) -> int:
    cnt = 0
    for r in range(i, len(w)):
        if w[r] > j:
            cnt += 1
    return cnt


def zone_n_pred(
    sigma: tuple[int, ...],
    inv_sigma: tuple[int, ...],
    i: int,
    j: int,
    sb_mask: int,
) -> tuple[bool, list[tuple[int, int]]]:
    """Exact 3-type classification of white corners in Z_N."""
    k = len(sigma)
    b = k - j
    pts: list[tuple[int, int]] = []
    # Type 0: c = c_0 = j, 1 <= r <= i - 1
    for r in range(1, i):
        if sigma[r - 1] > j and sigma[r] <= j and inv_sigma[j] <= r:
            pts.append((r, 0))
    # Types 1 and 2: 1 <= q <= b - 1
    for q in range(1, b):
        in_sb = (sb_mask & (1 << (q - 1))) != 0
        if not in_sb:
            # Type 1: c = c_q, 1 <= r <= i - 1
            for r in range(1, i):
                if (
                    sigma[r - 1] > j + q
                    and inv_sigma[j + q - 1] > r
                    and sigma[r] <= j + q
                    and inv_sigma[j + q] <= r
                ):
                    pts.append((r, 2 * q))
        else:
            # Type 2: c = c_{q+1} - 1, 1 <= r <= i
            for r in range(1, i + 1):
                if (
                    sigma[r - 1] >= j + q + 1
                    and sigma[r] <= j + q
                    and inv_sigma[j + q] <= r
                ):
                    pts.append((r, 2 * q + 1))
    return (not has_comparable_pair(pts)), pts


def build_cores(k: int) -> list[tuple[tuple[int, ...], tuple[int, ...], int, int]]:
    """Enumerate all (sigma, inv_sigma, i, j) in K_k."""
    cores: list[tuple[tuple[int, ...], tuple[int, ...], int, int]] = []
    for sigma in all_perms(tuple(range(1, k + 1))):
        inv = invert_perm(sigma)
        e_sig = essential_set(sigma)
        for i in range(1, k):
            for j in range(1, k):
                if sigma[i - 1] <= j or inv[j - 1] <= i:
                    continue
                if sigma[i] > j or inv[j] > i:
                    continue
                se_ok = True
                for r in range(i + 1, k + 1):
                    if sigma[r - 1] > j:
                        se_ok = False
                        break
                if not se_ok:
                    continue
                nw_ok = True
                for er, ec in e_sig:
                    if er < i and ec < j:
                        nw_ok = False
                        break
                if nw_ok:
                    cores.append((sigma, inv, i, j))
    return cores


def compositions(total: int, parts: int) -> list[tuple[int, ...]]:
    """All tuples of nonnegative integers of length `parts` summing to `total`."""
    if parts == 1:
        return [(total,)]
    out: list[tuple[int, ...]] = []
    for first in range(total + 1):
        for tail in compositions(total - first, parts - 1):
            out.append((first,) + tail)
    return out


def reconstruct(
    sigma: tuple[int, ...],
    i: int,
    j: int,
    alpha: tuple[int, ...],
    beta: tuple[int, ...],
) -> tuple[tuple[int, ...], list[int], list[int]]:
    """Reconstruct w in S_{k+m} together with core row map rho and col map gamma."""
    k = len(sigma)
    a = k - i
    b = k - j
    m = sum(alpha)
    assert m == sum(beta)
    n = k + m
    rho = [0] * (k + 1)
    for r in range(1, i + 1):
        rho[r] = r
    pos = i + 1
    for p in range(1, a + 1):
        rho[i + p] = pos
        pos += 1 + alpha[p - 1]
    assert pos == n + 1

    gamma = [0] * (k + 1)
    for c in range(1, j + 1):
        gamma[c] = c
    pos = j + 1
    for q in range(1, b + 1):
        gamma[j + q] = pos
        pos += 1 + beta[q - 1]
    assert pos == n + 1

    rho_set = set(rho[1:])
    gamma_set = set(gamma[1:])
    xs = [r for r in range(1, n + 1) if r not in rho_set]
    ys = [c for c in range(1, n + 1) if c not in gamma_set]
    assert len(xs) == m and len(ys) == m

    w = [0] * n
    for r in range(1, k + 1):
        w[rho[r] - 1] = gamma[sigma[r - 1]]
    for idx in range(m):
        w[xs[idx] - 1] = ys[idx]
    return tuple(w), rho, gamma


def build_pascal(max_n: int) -> list[list[int]]:
    table = [[0] * (max_n + 1) for _ in range(max_n + 1)]
    for n in range(max_n + 1):
        table[n][0] = 1
        table[n][n] = 1
        for r in range(1, n):
            table[n][r] = table[n - 1][r - 1] + table[n - 1][r]
    return table


def fall_binom_poly(x: int, r: int, pascal: list[list[int]]) -> int:
    """Exact integer value of binomial(x, r) for integer x and r >= 0."""
    if r == 0:
        return 1
    if x >= r:
        return pascal[x][r]
    if 0 <= x < r:
        return 0
    # x < 0: C(x, r) = (-1)^r C(-x + r - 1, r)
    val = pascal[-x + r - 1][r]
    return val if (r & 1) == 0 else -val


def eval_q_from_cores(
    cores: list[tuple[tuple[int, ...], tuple[int, ...], int, int]],
    k: int,
    n: int,
    pascal: list[list[int]],
) -> int:
    m = n - k
    total = 0
    for sigma, inv, i, j in cores:
        a = k - i
        b = k - j
        sa_sum = 0
        for mask in range(1, 1 << a):
            ok, _ = zone_n_pred(inv, sigma, j, i, mask)
            if ok:
                sz = bin(mask).count("1")
                sa_sum += fall_binom_poly(m - 1, sz - 1, pascal)
        sb_sum = 0
        for mask in range(1, 1 << b):
            ok, _ = zone_n_pred(sigma, inv, i, j, mask)
            if ok:
                sz = bin(mask).count("1")
                sb_sum += fall_binom_poly(m - 1, sz - 1, pascal)
        total += sa_sum * sb_sum
    return total


def eval_scaled_poly(coeffs_desc: list[int], n: int) -> int:
    acc = 0
    for c in coeffs_desc:
        acc = acc * n + c
    return acc


def main() -> None:
    ast_self_audit()
    print("AST_SELF_AUDIT=PASS")

    # Test 1: Fulton equivalence (vexillary via essential set == 2143-avoiding) for n=1..7
    expected_vn = {1: 1, 2: 2, 3: 6, 4: 23, 5: 103, 6: 513, 7: 2761}
    for n in range(1, 8):
        cnt = 0
        for w in all_perms(tuple(range(1, n + 1))):
            a = is_vex_by_corners(w)
            b = avoids_2143(w)
            assert a == b, f"Mismatch at n={n}, w={w}: corners={a}, 2143={b}"
            if a:
                cnt += 1
        assert cnt == expected_vn[n], f"v_{n}: got {cnt}, expected {expected_vn[n]}"
    print("TEST1_FULTON_EQUIV_N1_7=PASS")

    # Test 2: V_n(x) == V_n^se(x) and exact match with Table 5 (n=2..8)
    table5: dict[int, list[int]] = {
        2: [1],
        3: [5, 1],
        4: [25, 9, 1],
        5: [133, 65, 13, 1],
        6: [749, 446, 123, 17, 1],
        7: [4422, 3034, 1039, 199, 21, 1],
        8: [27147, 20752, 8342, 2000, 293, 25, 1],
    }
    for n in range(2, 9):
        vex = vexillary_perms(n)
        if n <= 7:
            assert len(vex) == expected_vn[n]
        poly_nw = [0] * (n - 1)
        poly_se = [0] * (n - 1)
        for w in vex:
            rt = rotate_180(w)
            assert avoids_2143(rt)
            for i, j in essential_set(w):
                poly_nw[nw_rank(w, i, j)] += 1
                poly_se[se_rank(w, i, j)] += 1
        assert poly_nw == table5[n], f"NW Table 5 mismatch at n={n}: {poly_nw}"
        assert poly_se == table5[n], f"SE Table 5 mismatch at n={n}: {poly_se}"
        if n == 8:
            print(f"TEST2_V8_COUNT={len(vex)}")
    print("TEST2_TABLE5_AND_ROTATION_N2_8=PASS")

    # Test 3: Core bijection, SE/NW blankness, exact 3-type Z_N predicate, and decoupling
    # Exhaustive for k=2..5 and m=0,1,2
    for k in range(2, 6):
        cores = build_cores(k)
        for m in range(3):
            n = k + m
            seen_pairs: set[tuple[tuple[int, ...], int, int]] = set()
            for sigma, inv, i, j in cores:
                a = k - i
                b = k - j
                for alpha in compositions(m, a):
                    sa_mask = 0
                    for p_idx, val in enumerate(alpha):
                        if val > 0:
                            sa_mask |= 1 << p_idx
                    ok_w, _ = zone_n_pred(inv, sigma, j, i, sa_mask)
                    for beta in compositions(m, b):
                        sb_mask = 0
                        for q_idx, val in enumerate(beta):
                            if val > 0:
                                sb_mask |= 1 << q_idx
                        ok_n, pred_n_pts = zone_n_pred(sigma, inv, i, j, sb_mask)
                        w, rho, gamma = reconstruct(sigma, i, j, alpha, beta)
                        e_w = essential_set(w)
                        assert (i, j) in e_w
                        assert se_rank(w, i, j) == m
                        # Check SE and NW contain no white corners
                        actual_n: list[tuple[int, int]] = []
                        actual_w: list[tuple[int, int]] = []
                        for er, ec in e_w:
                            assert not (er > i and ec > j), "white corner in SE"
                            assert not (er < i and ec < j), "white corner in NW"
                            if (er < i and ec >= j) or (er == i and ec > j):
                                actual_n.append((er, ec))
                            elif (er >= i and ec < j) or (er > i and ec == j):
                                actual_w.append((er, ec))
                        # Map actual_n columns to compressed 3-type coordinates
                        col_to_code: dict[int, int] = {j: 0}
                        for q in range(1, b):
                            if (sb_mask & (1 << (q - 1))) == 0:
                                col_to_code[gamma[j + q]] = 2 * q
                            else:
                                col_to_code[gamma[j + q + 1] - 1] = 2 * q + 1
                        mapped_actual = sorted(
                            (er, col_to_code[ec]) for er, ec in actual_n
                        )
                        assert mapped_actual == sorted(pred_n_pts), (
                            f"3-type Z_N mismatch k={k},m={m},sigma={sigma},"
                            f"ij={(i,j)},beta={beta}: {mapped_actual} vs {pred_n_pts}"
                        )
                        assert (not has_comparable_pair(actual_n)) == ok_n
                        assert (not has_comparable_pair(actual_w)) == ok_w
                        vex_w = is_vex_by_corners(w)
                        assert vex_w == (ok_n and ok_w)
                        if vex_w:
                            key = (w, i, j)
                            assert key not in seen_pairs, "Duplicate in bijection"
                            seen_pairs.add(key)
            # Compare against brute-force vexillary pairs with r_se = m
            brute_pairs: set[tuple[tuple[int, ...], int, int]] = set()
            for w in vexillary_perms(n):
                for er, ec in essential_set(w):
                    if se_rank(w, er, ec) == m:
                        brute_pairs.add((w, er, ec))
            assert seen_pairs == brute_pairs, (
                f"Bijection mismatch at k={k}, m={m}: "
                f"{len(seen_pairs)} vs {len(brute_pairs)}"
            )
    print("TEST3_BIJECTION_AND_3TYPE_ZN_K2_5_M0_2=PASS")

    # Test 4: Final-gap invariance, n=k cancellation identity, and exact scaled Q_k(n)
    pascal = build_pascal(30)
    scaled_polys: dict[int, tuple[int, list[int]]] = {
        2: (1, [1]),
        3: (1, [4, -7]),
        4: (1, [9, -41, 45]),
        5: (3, [44, -372, 1027, -936]),
        6: (12, [229, -3090, 15473, -34344, 28680]),
    }
    core_counts: dict[int, int] = {}
    for k in range(2, 7):
        cores = build_cores(k)
        core_counts[k] = len(cores)
        # Check q=b invariance and n=k alternating cancellation on every core
        for sigma, inv, i, j in cores:
            a = k - i
            b = k - j
            b_bit = 1 << (b - 1)
            chi_n = 0
            for mask in range(1, 1 << b):
                ok, _ = zone_n_pred(sigma, inv, i, j, mask)
                if (mask & b_bit) != 0:
                    ok_drop, _ = zone_n_pred(sigma, inv, i, j, mask ^ b_bit)
                    assert ok == ok_drop, "q=b invariance failed in Z_N"
                if ok:
                    sz = bin(mask).count("1")
                    chi_n += 1 if ((sz - 1) & 1) == 0 else -1
            ok_empty_n, _ = zone_n_pred(sigma, inv, i, j, 0)
            assert chi_n == (1 if ok_empty_n else 0)

            a_bit = 1 << (a - 1)
            chi_w = 0
            for mask in range(1, 1 << a):
                ok, _ = zone_n_pred(inv, sigma, j, i, mask)
                if (mask & a_bit) != 0:
                    ok_drop, _ = zone_n_pred(inv, sigma, j, i, mask ^ a_bit)
                    assert ok == ok_drop, "p=a invariance failed in Z_W"
                if ok:
                    sz = bin(mask).count("1")
                    chi_w += 1 if ((sz - 1) & 1) == 0 else -1
            ok_empty_w, _ = zone_n_pred(inv, sigma, j, i, 0)
            assert chi_w == (1 if ok_empty_w else 0)

        denom, coeffs = scaled_polys[k]
        # Degree k-2 polynomial is uniquely fixed by k-1 distinct points (we check 10 points)
        for n in range(k, k + 10):
            q_val = eval_q_from_cores(cores, k, n, pascal)
            p_val = eval_scaled_poly(coeffs, n)
            assert denom * q_val == p_val, (
                f"Poly mismatch k={k}, n={n}: {denom}*{q_val} != {p_val}"
            )
            if n in table5:
                assert q_val == table5[n][n - k], (
                    f"Table 5 mismatch k={k}, n={n}: {q_val} != {table5[n][n - k]}"
                )
    print(f"TEST4_Q2_TO_Q6_EXACT=PASS core_counts={core_counts}")

    # Test 5: Degree-(k-2) witness sigma = (2, 3, ..., k, 1), (i, j) = (k-1, 1)
    for k in range(2, 9):
        sigma = tuple(list(range(2, k + 1)) + [1])
        inv = invert_perm(sigma)
        i, j = k - 1, 1
        assert sigma[i - 1] > j and inv[j - 1] > i
        assert sigma[i] <= j and inv[j] <= i
        for r in range(i + 1, k + 1):
            assert sigma[r - 1] <= j
        for er, ec in essential_set(sigma):
            assert not (er < i and ec < j)
        ok_n, pts_n = zone_n_pred(sigma, inv, i, j, (1 << (k - 1)) - 1)
        ok_w, pts_w = zone_n_pred(inv, sigma, j, i, 1)
        assert ok_n and ok_w
        assert len(pts_n) == k - 2 and all(r == k - 1 for r, _ in pts_n)
        assert pts_w == []
        # Verify actual reconstructed matrix is vexillary for k<=6, m=k-1
        if k <= 6:
            m_test = k - 1
            alpha = (m_test,)
            beta = (1,) * (k - 1)
            w, _, _ = reconstruct(sigma, i, j, alpha, beta)
            assert is_vex_by_corners(w)
            assert (i, j) in essential_set(w)
            assert se_rank(w, i, j) == m_test
    print("TEST5_DEGREE_WITNESS_K2_8=PASS")
    print("ALL_CHECKS_PASS")


if __name__ == "__main__":
    main()
