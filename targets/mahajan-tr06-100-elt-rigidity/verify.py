"""Self-contained exact verification for targets/mahajan-tr06-100-elt-rigidity/.

Verifies:
1. AST cleanliness (no floats, no '/' or '//', no float(), no random).
2. Lemma 1: exact equality f(n, r) == Gamma + ell - 1, base case f(3r+1, r) == 2r + 1,
   and recurrence f(n, r) - f(n-1, r) == ell(n, r) + 1.
3. Lemma 2: explicit rank-r matrix construction for both r+2 <= n <= 3r and n >= 3r + 1,
   verifying exact support == formula and exact rank <= r over Q, F_2, F_3, F_5.
4. Lemma 3: exact EL_{n-1} submatrix preservation across all valid row/col deletions
   and exact rank(EL_n) == n - 1 over Q and F_p.
5. Exhaustive small-case exact checks of R_{EL_n}(r+1) and Lemma 5 (row ell + column
   chains impossibility) over F_2 and F_3, confirming strict separation from Gamma
   at boundary sizes n = (2r+1)*ell + r (e.g. (n,r)=(7,1) over F_2, F_3 and (7,2) over F_2).
"""

import ast
from pathlib import Path
import time


def assert_ast_clean(path: Path) -> None:
    src = path.read_text(encoding="utf-8")
    tree = ast.parse(src)
    floats = []
    divs = []
    fdivs = []
    fc = []
    rnd = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            floats.append(node.lineno)
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            divs.append(node.lineno)
        elif isinstance(node, ast.BinOp) and isinstance(node.op, ast.FloorDiv):
            fdivs.append(node.lineno)
        elif isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            fc.append(node.lineno)
        elif isinstance(node, ast.Import) and any(a.name == "random" for a in node.names):
            rnd.append(node.lineno)
        elif isinstance(node, ast.ImportFrom) and node.module == "random":
            rnd.append(node.lineno)
    assert not floats and not divs and not fdivs and not fc and not rnd, (
        floats, divs, fdivs, fc, rnd
    )


def exact_half(x: int) -> int:
    q, rem = divmod(x, 2)
    assert rem == 0, f"Expected even integer, got {x}"
    return q


def ms_params(n: int, r: int):
    two_r_plus_1 = 2 * r + 1
    k, rem_k = divmod(n - r - 1, two_r_plus_1)
    delta = (n - r) - k * two_r_plus_1
    gamma = exact_half((k + 1) * (n - r + delta))
    ell, tau = divmod(n - r, two_r_plus_1)
    return k, delta, gamma, ell, tau


def exact_formula(n: int, r: int) -> int:
    if n <= 3 * r:
        return n - r - 1
    _, _, _, ell, tau = ms_params(n, r)
    return exact_half((ell + 1) * (n - r + tau)) + ell - 1


def el_matrix(n: int):
    return [[1 if j <= i + 1 else 0 for j in range(1, n + 1)] for i in range(1, n + 1)]


def rank_over_q(mat) -> int:
    """Exact fraction-free rank over Q using integer cross-multiplication."""
    m = [row[:] for row in mat]
    nrows = len(m)
    ncols = len(m[0]) if nrows else 0
    rk = 0
    for c in range(ncols):
        piv = -1
        for i in range(rk, nrows):
            if m[i][c] != 0:
                piv = i
                break
        if piv == -1:
            continue
        m[rk], m[piv] = m[piv], m[rk]
        pv = m[rk][c]
        for i in range(rk + 1, nrows):
            factor = m[i][c]
            if factor != 0:
                for j in range(c, ncols):
                    m[i][j] = m[i][j] * pv - m[rk][j] * factor
        rk += 1
    return rk


def rank_mod_p(mat, p: int) -> int:
    m = [[x % p for x in row] for row in mat]
    nrows = len(m)
    ncols = len(m[0]) if nrows else 0
    rk = 0
    for c in range(ncols):
        piv = -1
        for i in range(rk, nrows):
            if m[i][c] % p != 0:
                piv = i
                break
        if piv == -1:
            continue
        m[rk], m[piv] = m[piv], m[rk]
        inv = pow(m[rk][c], p - 2, p)
        for i in range(rk + 1, nrows):
            factor = (m[i][c] * inv) % p
            if factor != 0:
                for j in range(c, ncols):
                    m[i][j] = (m[i][j] - factor * m[rk][j]) % p
        rk += 1
    return rk


def build_ub_matrix(n: int, r: int):
    E = el_matrix(n)
    if n <= 3 * r:
        slots = [0] * (2 * r - 1)
        for idx in range(n - r - 1):
            slots[idx] = 1
        preserved = []
        cur = 0
        for t in range(r):
            if t == 0:
                cur = 1 + slots[0]
            else:
                cur = cur + 1 + slots[2 * t - 1] + slots[2 * t]
            preserved.append(cur)
        assert preserved[-1] == n - 1
        M = []
        cost = 0
        for i in range(1, n + 1):
            best = min(
                preserved,
                key=lambda j: sum(1 for c in range(n) if E[i - 1][c] != E[j - 1][c]),
            )
            M.append(E[best - 1][:])
            cost += sum(1 for c in range(n) if E[i - 1][c] != E[best - 1][c])
        return M, cost

    _, _, _, ell, tau = ms_params(n, r)
    sizes = [ell] * (2 * r + 1 - tau) + [ell + 1] * tau
    assert sum(sizes) + r == n
    preserved = []
    cur = sizes[0]
    for t in range(1, r + 1):
        cur += sizes[2 * t - 1]
        j_t = cur + 1
        preserved.append(j_t)
        cur = j_t + sizes[2 * t]
    assert cur == n
    M = []
    cost = 0
    for i in range(1, n + 1):
        if i <= sizes[0]:
            row = [0] * n
        else:
            best_row = None
            best_c = n + 1
            for j in preserved:
                c = sum(1 for col in range(n) if E[i - 1][col] != E[j - 1][col])
                if c < best_c:
                    best_c = c
                    best_row = E[j - 1][:]
            row = best_row
        M.append(row)
        cost += sum(1 for col in range(n) if E[i - 1][col] != row[col])
    return M, cost


def suite_1_algebraic_recurrence() -> None:
    for r in range(1, 26):
        assert exact_formula(3 * r + 1, r) == 2 * r + 1
        for n in range(3 * r + 1, 121):
            _, _, gamma, ell, _ = ms_params(n, r)
            f_val = exact_formula(n, r)
            assert f_val == gamma + ell - 1, (n, r, f_val, gamma + ell - 1)
            if n >= 3 * r + 2:
                assert f_val - exact_formula(n - 1, r) == ell + 1


def suite_2_upper_bounds_and_ranks() -> None:
    for r in range(1, 9):
        for n in range(r + 2, 46):
            M, cost = build_ub_matrix(n, r)
            assert cost == exact_formula(n, r), (n, r, cost, exact_formula(n, r))
            if n <= 18:
                assert rank_over_q(M) <= r
                for p in (2, 3, 5):
                    assert rank_mod_p(M, p) <= r


def suite_3_deletion_and_el_rank() -> None:
    for n in range(2, 22):
        E = el_matrix(n)
        assert rank_over_q(E) == n - 1
        for p in (2, 3, 5):
            assert rank_mod_p(E, p) == n - 1
        E_prev = el_matrix(n - 1)
        for i_star in range(1, n):
            sub = [
                [E[i][j] for j in range(n) if j != i_star]
                for i in range(n)
                if i != i_star - 1
            ]
            assert sub == E_prev, (n, i_star)


def exact_r1_rigidity_fp(n: int, p: int) -> int:
    """Exact R_{EL_n}(2) over F_p by enumerating all nonzero row-generators v in F_p^n."""
    E = el_matrix(n)
    best = n * n
    # First non-zero entry of v can be normalized to 1 (projective scaling)
    for lead in range(n):
        rem_len = n - 1 - lead
        for code in range(p ** rem_len):
            v = [0] * n
            v[lead] = 1
            x = code
            for pos in range(lead + 1, n):
                x, digit = divmod(x, p)
                v[pos] = digit
            cost = 0
            for i in range(n):
                row = E[i]
                # Cost if row i becomes 0
                wt_row = i + 2 if i + 2 <= n else n
                min_r = wt_row
                # Cost if row i becomes c * v (c != 0): check all c in 1..p-1
                for c in range(1, p):
                    diff = 0
                    for j in range(n):
                        if row[j] != (c * v[j]) % p:
                            diff += 1
                    if diff < min_r:
                        min_r = diff
                cost += min_r
                if cost >= best:
                    break
            if cost < best:
                best = cost
    return best


def verify_lemma5_f2(n: int, r: int, ell: int) -> None:
    """Verify exhaustively over F_2 that no rank<=r matrix has <=ell errors in row ell and in all chain cols."""
    E = el_matrix(n)
    chain_cols = []
    for t in range(1, r + 1):
        for s in range(ell + 1):
            chain_cols.append((2 * t - 1) * ell + t + 1 + s)
    assert len(set(chain_cols)) == r * (ell + 1)
    assert min(chain_cols) == ell + 2
    assert max(chain_cols) == n - ell + 1

    # Enumerate all subspaces W <= F_2^n of dim <= r via r-tuples of column generators (basis matrix n x r)
    # Wait: for r=1, just 2^n vectors; for r=2, n=7: all pairs of linearly independent vectors with RREF!
    if r == 1:
        for mask in range(1 << n):
            v = [(mask >> i) & 1 for i in range(n)]
            # For each col j in chain_cols, min error to 0 or v
            ok = True
            for j1 in chain_cols:
                col_target = [E[i][j1 - 1] for i in range(n)]
                e0 = sum(col_target)
                e1 = sum(1 for i in range(n) if col_target[i] != v[i])
                if min(e0, e1) > ell:
                    ok = False
                    break
            if not ok:
                continue
            # Compute minimum row ell errors over valid column choices
            row_err_min = 0
            for j1 in range(1, n + 1):
                col_target = [E[i][j1 - 1] for i in range(n)]
                e0 = sum(col_target)
                e1 = sum(1 for i in range(n) if col_target[i] != v[i])
                # Row ell error if col j is 0 vs v
                re0 = E[ell - 1][j1 - 1]  # 1 if j1 <= ell+1 else 0
                re1 = 0 if v[ell - 1] == re0 else 1
                if j1 in chain_cols:
                    # Must have total col error <= ell
                    opts = []
                    if e0 <= ell:
                        opts.append(re0)
                    if e1 <= ell:
                        opts.append(re1)
                    row_err_min += min(opts)
                else:
                    row_err_min += min(re0, re1)
            assert row_err_min > ell
    elif r == 2:
        # Enumerate all 2-dim subspaces (and 1-dim / 0-dim via span of 2 vectors in F_2^n)
        # Canonical 2-row-echelon basis of size 2 x n -> transpose is n x 2, so columns lie in {0, v1, v2, v1^v2}
        all_vecs = [[(mask >> i) & 1 for i in range(n)] for mask in range(1 << n)]
        for idx1 in range(len(all_vecs)):
            v1 = all_vecs[idx1]
            for idx2 in range(idx1, len(all_vecs)):
                v2 = all_vecs[idx2]
                subspace = [
                    all_vecs[0],
                    v1,
                    v2,
                    [v1[i] ^ v2[i] for i in range(n)],
                ]
                row_err_min = 0
                possible = True
                for j1 in range(1, n + 1):
                    col_target = [E[i][j1 - 1] for i in range(n)]
                    re0 = E[ell - 1][j1 - 1]
                    best_re = 2
                    for vec in subspace:
                        if j1 in chain_cols:
                            ce = sum(1 for i in range(n) if col_target[i] != vec[i])
                            if ce > ell:
                                continue
                        re = 0 if vec[ell - 1] == re0 else 1
                        if re < best_re:
                            best_re = re
                    if best_re == 2:
                        possible = False
                        break
                    row_err_min += best_re
                    if row_err_min > ell:
                        break
                assert not possible or row_err_min > ell


def suite_4_exhaustive_rigidity() -> None:
    # Over F_2 for r=1, n=3..11 (covers ell=1,2,3 boundary points n=4,7,10!)
    for n in range(3, 12):
        got = exact_r1_rigidity_fp(n, 2)
        exp = exact_formula(n, 1)
        assert got == exp, (n, got, exp)
    # Over F_3 for r=1, n=3..7 (covers n=4 and n=7!)
    for n in range(3, 8):
        got = exact_r1_rigidity_fp(n, 3)
        exp = exact_formula(n, 1)
        assert got == exp, (n, got, exp)
    # Over F_2 exact Lemma 5 impossibility at boundary points
    verify_lemma5_f2(4, 1, 1)
    verify_lemma5_f2(7, 1, 2)
    verify_lemma5_f2(10, 1, 3)
    verify_lemma5_f2(7, 2, 1)
    # Over F_3 and F_5 exact Lemma 5 impossibility for r=1 boundary points
    for p, ell in ((3, 1), (3, 2), (5, 1)):
        n = 3 * ell + 1
        E = el_matrix(n)
        chain_cols = [ell + 2 + s for s in range(ell + 1)]
        for code in range(p ** n):
            v = []
            x = code
            for _ in range(n):
                x, d = divmod(x, p)
                v.append(d)
            row_err_min = 0
            possible = True
            for j1 in range(1, n + 1):
                col_target = [E[i][j1 - 1] for i in range(n)]
                re0 = E[ell - 1][j1 - 1]
                best_re = 2
                for c in range(p):
                    if j1 in chain_cols:
                        ce = sum(1 for i in range(n) if col_target[i] != (c * v[i]) % p)
                        if ce > ell:
                            continue
                    re = 0 if (c * v[ell - 1]) % p == re0 else 1
                    if re < best_re:
                        best_re = re
                if best_re == 2:
                    possible = False
                    break
                row_err_min += best_re
            assert not possible or row_err_min > ell


def main() -> None:
    t0 = time.monotonic()
    assert_ast_clean(Path(__file__))
    suite_1_algebraic_recurrence()
    suite_2_upper_bounds_and_ranks()
    suite_3_deletion_and_el_rank()
    suite_4_exhaustive_rigidity()
    elapsed_ms = int((time.monotonic() - t0) * 1000)
    print(f"PASS (MAHAJAN_TR06_100_ELT_RIGIDITY_PASS, elapsed_ms={elapsed_ms})")


if __name__ == "__main__":
    main()
