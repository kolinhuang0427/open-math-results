"""Pure-integer verifier for the (m, k') and (t, k') polynomial kernels of Lobbying.

Checks:
1. AST self-audit: zero floats, complex literals, /, //, %, **, pow, shifts, bitwise ops, or divmod.
2. Exactness of the kernelization algorithm against a brute-force Lobbying solver on:
   - all small binary matrices (exhaustive enumeration of distinct column-sum / row-type cases),
   - structured random-style deterministic LCG instances covering (m, k') and (t, k').
3. Parameter monotonicity (m_out <= m, t_out <= t, k'_out <= max(0, T - k)) and exact size bounds
   (n_out * m_out <= max(1, 2*m*(m-1)*kp) and <= max(1, 4*t*(2*t-1)*kp)).
4. Tightness witness A_{m, k'} at n = 2(m-1)k' (NO-instance) and explicit certificate construction
   at n = 2(m-1)k' + 1 and n = 2(m-1)k' + 2 (YES-instances) for m = 2..6, k' = 1..4.
5. Boundary/edge cases (m=0, m=1, k=0, k>=T, t=0, n=1, n=2, n=0).
"""

import ast
from itertools import combinations, product


def ast_self_audit(path):
    with open(path, "r", encoding="utf-8") as fh:
        src = fh.read()
    tree = ast.parse(src, filename=path)
    banned_binops = (
        ast.Div,
        ast.FloorDiv,
        ast.Mod,
        ast.Pow,
        ast.LShift,
        ast.RShift,
        ast.BitOr,
        ast.BitXor,
        ast.BitAnd,
    )
    banned_unary = (ast.Invert,)
    banned_calls = {"pow", "divmod", "float", "complex"}
    count = 0
    for node in ast.walk(tree):
        count = count + 1
        if isinstance(node, ast.Constant) and isinstance(node.value, (float, complex)):
            raise AssertionError("Float or complex constant found")
        if isinstance(node, ast.BinOp) and isinstance(node.op, banned_binops):
            raise AssertionError("Banned binary operator: " + type(node.op).__name__)
        if isinstance(node, ast.AugAssign) and isinstance(node.op, banned_binops):
            raise AssertionError("Banned augassign operator: " + type(node.op).__name__)
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, banned_unary):
            raise AssertionError("Banned unary operator: " + type(node.op).__name__)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            if node.func.id in banned_calls:
                raise AssertionError("Banned call: " + node.func.id)
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name != "ast":
                    raise AssertionError("Unexpected import: " + alias.name)
        if isinstance(node, ast.ImportFrom):
            if node.module != "itertools":
                raise AssertionError("Unexpected from-import: " + str(node.module))
    return count


def majority_threshold(n):
    """Return T = ceil((n + 1) / 2) for n >= 1 using pure integer arithmetic."""
    if n < 1:
        raise AssertionError("majority_threshold requires n >= 1")
    t = 1
    while 2 * t <= n:
        t = t + 1
    if not (2 * t > n and 2 * (t - 1) <= n):
        raise AssertionError("majority_threshold postcondition failed")
    return t


def max_zeros_per_row(mat, m):
    if m == 0 or len(mat) == 0:
        return 0
    best = 0
    for row in mat:
        z = m - sum(row)
        if z > best:
            best = z
    return best


def col_sums(mat, m):
    sums = [0] * m
    for row in mat:
        for j in range(m):
            sums[j] = sums[j] + row[j]
    return sums


def below_guarantee(n, m, k):
    if n == 0:
        return 0
    t = majority_threshold(n)
    if k >= t:
        return 0
    return t - k


def solve_bruteforce(mat, m, k):
    """Exact Lobbying solver: can modifying <= k rows to all-1s give strict majority in all cols?"""
    n = len(mat)
    if m == 0:
        return True
    if n == 0:
        return False
    thresh = majority_threshold(n)
    limit = k if k <= n else n
    for size in range(limit + 1):
        for chosen in combinations(range(n), size):
            chosen_flag = [False] * n
            for i in chosen:
                chosen_flag[i] = True
            ok = True
            for j in range(m):
                ones = 0
                for i in range(n):
                    if chosen_flag[i] or mat[i][j] == 1:
                        ones = ones + 1
                if ones < thresh:
                    ok = False
                    break
            if ok:
                return True
    return False


def kernelize(mat, m, k):
    """Implement the O(nm)-time kernelization of Theorem 1 (PROOF.md)."""
    n = len(mat)
    if k < 0:
        raise AssertionError("k must be >= 0")
    if n == 0:
        if m == 0:
            return ([[]], 0, 1, "R0_n0_yes")
        return ([], 1, 0, "R0_n0_no")

    thresh = majority_threshold(n)
    kp = thresh - k

    # Rule 0
    if m == 0:
        return ([[]], 0, 1, "R0_m0_yes")
    if kp <= 0:
        return ([[1]], 1, 1, "R0_kp0_yes")

    # Rule 1: keep columns with sum < thresh
    sums = col_sums(mat, m)
    keep = [j for j in range(m) if sums[j] < thresh]
    mp = len(keep)
    if mp == 0:
        return ([[1]], 1, 0, "R1_all_maj_yes")

    mat_p = [[row[j] for j in keep] for row in mat]

    # Rule 2: check if any kept column has < kp ones
    sums_p = col_sums(mat_p, mp)
    for j in range(mp):
        if sums_p[j] < kp:
            return ([[0]], 1, 0, "R2_low_col_no")

    # Rule 3: if n >= 2*(mp - 1)*kp + 1, return trivial YES
    if n >= 2 * (mp - 1) * kp + 1:
        return ([[1]], 1, 0, "R3_many_rows_yes")

    return (mat_p, mp, k, "IRREDUCIBLE")


def check_instance(mat, m, k):
    n = len(mat)
    t_in = max_zeros_per_row(mat, m)
    kp_in = below_guarantee(n, m, k)

    kmat, km, kk, rule = kernelize(mat, m, k)
    kn = len(kmat)
    t_out = max_zeros_per_row(kmat, km)
    kp_out = below_guarantee(kn, km, kk)

    # Check equivalence
    ans_in = solve_bruteforce(mat, m, k)
    ans_out = solve_bruteforce(kmat, km, kk)
    if ans_in != ans_out:
        raise AssertionError(
            "Equivalence failed! rule=" + rule + " in=" + str(ans_in) + " out=" + str(ans_out)
        )

    # Check parameter monotonicity
    if km > m:
        raise AssertionError("m increased: " + str((m, km)))
    if t_out > t_in:
        raise AssertionError("t increased: " + str((t_in, t_out, rule)))
    if kp_out > kp_in:
        raise AssertionError("kp increased: " + str((kp_in, kp_out, rule)))

    # Check polynomial size bounds
    bound_m = 2 * m * (m - 1) * kp_in if m >= 2 else 0
    if bound_m < 1:
        bound_m = 1
    if kn * km > bound_m:
        raise AssertionError("m-kernel bound exceeded: " + str((kn, km, bound_m)))

    bound_t = 4 * t_in * (2 * t_in - 1) * kp_in if t_in >= 1 else 0
    if bound_t < 1:
        bound_t = 1
    if kn * km > bound_t:
        raise AssertionError("t-kernel bound exceeded: " + str((kn, km, bound_t)))

    # Also verify double-counting inequality m' <= 2t' on irreducible output
    if rule == "IRREDUCIBLE":
        if km < 2:
            raise AssertionError("Irreducible instance should have km >= 2")
        if km > 2 * t_out:
            raise AssertionError("Double-counting bound m' <= 2t' violated")
        if kn > 2 * (km - 1) * kp_in:
            raise AssertionError("Row bound violated on irreducible output")

    return ans_in


def make_prng():
    """Pure-integer xorshift-free additive Fibonacci generator mod M = 2147483647."""
    mod = 2147483647
    buf = [17, 313, 4999, 65521, 104729, 1299709, 27644437]
    idx = [0]

    def nxt():
        i = idx[0]
        j = i + 3
        if j >= 7:
            j = j - 7
        val = buf[i] + buf[j]
        if val >= mod:
            val = val - mod
        buf[i] = val
        i = i + 1
        if i >= 7:
            i = 0
        idx[0] = i
        return val

    def bit(num_thresh):
        # Return 1 if nxt() >= num_thresh else 0
        return 1 if nxt() >= num_thresh else 0

    return nxt, bit


def run_exhaustive():
    checked = 0
    # All matrices with n in 1..4, m in 1..2 (up to row sorting? just all small ones)
    for n in range(1, 5):
        for m in range(1, 3):
            all_rows = list(product([0, 1], repeat=m))
            # Enumerate all multisets of size n (up to row permutation, exact equivalence!)
            def enum_rows(start, left, acc):
                nonlocal checked
                if left == 0:
                    mat = [list(r) for r in acc]
                    thresh = majority_threshold(n)
                    for k in range(thresh + 2):
                        check_instance(mat, m, k)
                        checked = checked + 1
                    return
                for idx in range(start, len(all_rows)):
                    acc.append(all_rows[idx])
                    enum_rows(idx, left - 1, acc)
                    acc.pop()
            enum_rows(0, n, [])
    # All multisets of size n=3, m=3
    all_rows3 = list(product([0, 1], repeat=3))
    def enum3(start, left, acc):
        nonlocal checked
        if left == 0:
            mat = [list(r) for r in acc]
            for k in range(4):
                check_instance(mat, 3, k)
                checked = checked + 1
            return
        for idx in range(start, len(all_rows3)):
            acc.append(all_rows3[idx])
            enum3(idx, left - 1, acc)
            acc.pop()
    enum3(0, 3, [])
    return checked


def run_structured():
    _, bit = make_prng()
    thresholds = [536870912, 1073741824, 1610612736]
    checked = 0
    for trial in range(600):
        # n in 1..10, m in 1..5
        n_idx = trial
        while n_idx >= 10:
            n_idx = n_idx - 10
        n = n_idx + 1
        m_idx = trial
        while m_idx >= 5:
            m_idx = m_idx - 5
        m = m_idx + 1
        t_idx = trial
        while t_idx >= 3:
            t_idx = t_idx - 3
        p = thresholds[t_idx]
        mat = [[bit(p) for _ in range(m)] for _ in range(n)]
        thresh = majority_threshold(n)
        k_val = trial
        while k_val >= thresh + 1:
            k_val = k_val - (thresh + 1)
        check_instance(mat, m, k_val)
        checked = checked + 1
    return checked


def verify_certificate_rule3(mat, m, k):
    """Explicitly construct R of size n - k via U = union R_j and verify solution."""
    n = len(mat)
    thresh = majority_threshold(n)
    kp = thresh - k
    if kp < 1:
        raise AssertionError("Expected kp >= 1")
    if n < 2 * (m - 1) * kp + 1:
        raise AssertionError("Expected n >= 2*(m-1)*kp + 1")
    chosen_u = [False] * n
    u_size = 0
    for j in range(m):
        picked = 0
        for i in range(n):
            if mat[i][j] == 1:
                if not chosen_u[i]:
                    chosen_u[i] = True
                    u_size = u_size + 1
                picked = picked + 1
                if picked == kp:
                    break
        if picked < kp:
            raise AssertionError("Column lacks kp ones")
    target_r = n - k
    if u_size > m * kp or m * kp > target_r or target_r > n:
        raise AssertionError("Certificate size chain failed")
    for i in range(n):
        if u_size == target_r:
            break
        if not chosen_u[i]:
            chosen_u[i] = True
            u_size = u_size + 1
    if u_size != target_r:
        raise AssertionError("Failed to extend U to size n - k")
    # Modify rows NOT in chosen_u
    mod_count = 0
    for i in range(n):
        if not chosen_u[i]:
            mod_count = mod_count + 1
    if mod_count != k:
        raise AssertionError("Modified row count != k")
    for j in range(m):
        ones = mod_count
        for i in range(n):
            if chosen_u[i] and mat[i][j] == 1:
                ones = ones + 1
        if ones < thresh:
            raise AssertionError("Column failed strict majority after Rule 3 certificate")


def run_tightness_witnesses():
    no_cases = 0
    yes_cases = 0
    for m in range(2, 7):
        for kp in range(1, 5):
            # Tight NO-instance A_{m, kp} at n = 2*(m - 1)*kp
            n = 2 * (m - 1) * kp
            thresh = majority_threshold(n)
            k = thresh - kp
            if thresh != (m - 1) * kp + 1 or k != (m - 2) * kp + 1 or k < 1:
                raise AssertionError("Tightness arithmetic mismatch")
            if n - k != m * kp - 1:
                raise AssertionError("n - k mismatch")
            mat = []
            for j in range(m):
                for _ in range(kp):
                    row = [0] * m
                    row[j] = 1
                    mat.append(row)
            while len(mat) < n:
                mat.append([0] * m)
            sums = col_sums(mat, m)
            for j in range(m):
                if sums[j] != kp or sums[j] >= thresh:
                    raise AssertionError("Tightness column sum mismatch")
            kmat, km, kk, rule = kernelize(mat, m, k)
            if rule != "IRREDUCIBLE" or km != m or len(kmat) != n or kk != k:
                raise AssertionError("Tightness witness unexpectedly reduced")
            # For small instances, also confirm by brute force
            if n <= 10:
                if solve_bruteforce(mat, m, k):
                    raise AssertionError("Tightness witness was a YES-instance!")
            # For all instances, verify exact pairwise-disjoint lower bound argument
            # Every row has at most 1 one, so sum_{i in R} sum_j A[i,j] <= |R| = m*kp - 1 < m*kp
            for row in mat:
                if sum(row) > 1:
                    raise AssertionError("Row weight > 1 in witness")
            if n - k >= m * kp:
                raise AssertionError("Witness should have n - k < m*kp")
            no_cases = no_cases + 1

            # Add 1 or 2 zero rows -> n = 2*(m-1)*kp + 1 and + 2: Rule 3 MUST give YES with valid certificate
            for extra in (1, 2):
                n2 = n + extra
                thresh2 = majority_threshold(n2)
                k2 = thresh2 - kp
                mat2 = [list(r) for r in mat]
                for _ in range(extra):
                    mat2.append([0] * m)
                verify_certificate_rule3(mat2, m, k2)
                _, _, _, rule2 = kernelize(mat2, m, k2)
                if rule2 != "R3_many_rows_yes":
                    raise AssertionError("Expected R3_many_rows_yes at n=" + str(n2))
                yes_cases = yes_cases + 1

            # Also test 2 variants with extra all-1 rows / random-like 1s at +1 and +2
            for extra in (1, 2):
                n2 = n + extra
                thresh2 = majority_threshold(n2)
                k2 = thresh2 - kp
                mat3 = [list(r) for r in mat]
                for e in range(extra):
                    row = [1 if (j + e == 0 or j == m - 1) else 0 for j in range(m)]
                    mat3.append(row)
                verify_certificate_rule3(mat3, m, k2)
                _, _, _, rule3 = kernelize(mat3, m, k2)
                if rule3 not in ("R3_many_rows_yes", "R1_all_maj_yes"):
                    raise AssertionError("Expected R3 or R1 YES (variant), got " + rule3)
                yes_cases = yes_cases + 1

    return no_cases, yes_cases


def run_edge_cases():
    cases = [
        ([], 0, 0, True),              # n=0, m=0, k=0
        ([], 1, 0, False),             # n=0, m=1, k=0 (canonical 0x1 NO)
        ([], 3, 2, False),             # n=0, m=3, k=2
        ([[]], 0, 0, True),            # n=1, m=0, k=0
        ([[]], 0, 5, True),            # n=1, m=0, k>T
        ([[1, 1, 1]], 3, 0, True),     # t=0, k=0
        ([[0, 0, 0]], 3, 0, False),    # k=0, no 1s
        ([[0, 0, 0]], 3, 1, True),     # n=1, k=T=1
        ([[1], [0], [0]], 1, 1, True), # m=1, n=3, kp=1, Rule 3 fires
        ([[0], [0], [0]], 1, 1, False),# m=1, n=3, kp=1, Rule 2 fires
        ([[1, 0], [0, 1]], 2, 0, False), # n=2, T=2, k=0
        ([[1, 0], [0, 1]], 2, 1, False), # n=2, T=2, k=1 (tight NO-instance A_{2,1})
        ([[1, 0], [0, 1]], 2, 10, True), # k >> n
    ]
    for mat, m, k, expected in cases:
        got = check_instance(mat, m, k)
        if got != expected:
            raise AssertionError("Edge case mismatch: " + str((mat, m, k, expected, got)))
    return len(cases)


def main():
    nodes = ast_self_audit(__file__)
    print("AST_SELF_AUDIT=PASS nodes=" + str(nodes))
    ex = run_exhaustive()
    print("KERNEL_EXHAUSTIVE_OK checked=" + str(ex))
    st = run_structured()
    print("KERNEL_STRUCTURED_OK checked=" + str(st))
    nc, yc = run_tightness_witnesses()
    print("TIGHTNESS_WITNESS_OK no_cases=" + str(nc) + " yes_cases=" + str(yc))
    ec = run_edge_cases()
    print("EDGE_CASES_OK checked=" + str(ec))
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
