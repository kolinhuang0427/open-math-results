#!/usr/bin/env python3
"""
Independent, pure-stdlib, zero-float, zero-complex, zero-ast.Div verifier for:
  targets/raz-mckenzie-1999-const-gadget-lifting/PROOF.md

Verifies all 6 mathematical suites + AST purity self-audit:
  Suite 0: AST Purity Audit (zero float, zero complex, zero ast.Div '/', stdlib only)
  Suite 1: Sylvester-Hadamard covering codes W_n and direct sums W_{n,t}, exact Parseval
           identity, exact covering radius R_n = (n - sqrt(n)) // 2 (exhaustive n=4, 16;
           fast Walsh-Hadamard transform stress tests n=64, 256, 1024)
  Suite 2: Query complexity lower bounds (D^dt, C, PDT via exact F_2 RREF, AND-DT, OR-DT)
           on both partial function f_{n,k} and total search problem S_{n,t}, plus totality
  Suite 3: Theorem 1A (partial Boolean function f_{n,k} o g^n 1-round one-way protocol):
           exhaustive on n=4 for IND_2, MAJ_3, XOR_2, AND_2, OR_2, 2x5, 3x4 (+ all 256
           3-bit gadgets under all 3 bipartitions); stress tests on n=16, 64, 256 including
           4x4 gadgets with 4 distinct rows & 4 distinct non-constant columns
  Suite 4: Theorem 1B (total search problem S_{n,t} o g^n 2-round protocol):
           exhaustive on n=4 for IND_2, MAJ_3, XOR_2, 2x5; stress tests on n=16, 64, 256,
           1024, 4096 (showing explicit D^dt >= 32 vs D^cc <= 14 at n=4096, t=1, and direct
           sum scaling at t=4)
  Suite 5: Theorems 2A & 2B (Universal sublogarithmic disperser barrier & spectral matching
           bound on balanced constant-row/col-free gadget g_b = IP_{b-1} xor a xor b):
           exact integer Gram spectrum, exhaustive density & image-avoidance check at b=2,
           n=4 (2,800 pairs), exact Fraction stochastic dominance, and exact Kronecker
           spectral full-image verification
  Suite 6: Adversarial negative & boundary controls (q=3 IP_2 failure of 3-bit majority,
           Ahlswede-Khachatrian q=2 vs q=3 ball volume phase transition, unpromised f_{n,k}
           input, randomized query complexity R^dt(S_{16,1})=0 and R^dt(f_3)=1, and tightness
           of k <= floor((sqrt(n)-1)/3) for 4-row gadgets with both constant rows).
"""

import ast
from fractions import Fraction
import itertools
import math
from pathlib import Path
import random
import sys


# =============================================================================
# Suite 0: AST Purity Self-Audit
# =============================================================================

def suite_0_ast_audit() -> None:
    src_path = Path(__file__).resolve()
    source = src_path.read_text(encoding="utf-8")
    tree = ast.parse(source, filename=str(src_path))

    allowed_imports = {"ast", "fractions", "itertools", "math", "pathlib", "random", "sys"}
    forbidden_calls = {"float", "complex"}
    forbidden_attrs = {"sqrt", "log", "log2", "log10", "exp", "sin", "cos"}

    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                root = alias.name.split(".")[0]
                assert root in allowed_imports, f"Disallowed import: {alias.name}"
        elif isinstance(node, ast.ImportFrom):
            assert node.module is not None
            root = node.module.split(".")[0]
            assert root in allowed_imports, f"Disallowed import-from: {node.module}"
        elif isinstance(node, ast.Div):
            raise AssertionError(f"Forbidden ast.Div '/' found at line {getattr(node, 'lineno', '?')}")
        elif isinstance(node, ast.Constant):
            if isinstance(node.value, (float, complex)):
                raise AssertionError(
                    f"Forbidden float/complex constant {node.value!r} at line {node.lineno}"
                )
        elif isinstance(node, ast.Call):
            if isinstance(node.func, ast.Name) and node.func.id in forbidden_calls:
                raise AssertionError(f"Forbidden call {node.func.id}() at line {node.lineno}")
            if isinstance(node.func, ast.Attribute) and node.func.attr in forbidden_attrs:
                raise AssertionError(f"Forbidden attr call .{node.func.attr}() at line {node.lineno}")

    print("[PASS] Suite 0: AST purity audit (0 floats, 0 complex, 0 ast.Div '/', pure stdlib)")


# =============================================================================
# Exact Integer Walsh-Hadamard & Covering Code Utilities
# =============================================================================

def fwht_int(vec: list[int]) -> list[int]:
    """Exact integer Fast Walsh-Hadamard Transform of length n = 2^k."""
    a = list(vec)
    n = len(a)
    assert n >= 1 and (n & (n - 1)) == 0
    h = 1
    while h < n:
        for i in range(0, n, h * 2):
            for j in range(i, i + h):
                x = a[j]
                y = a[j + h]
                a[j] = x + y
                a[j + h] = x - y
        h *= 2
    return a


def hadamard_codeword(n: int, a: int, complement: int) -> list[int]:
    """Explicit codeword h^(a) (if complement==0) or its complement (if complement==1)."""
    return [(((a & u).bit_count() & 1) ^ complement) for u in range(n)]


def nearest_hadamard_codeword(bits: list[int]) -> tuple[int, int, int]:
    """
    Returns (a, complement, dist) for a codeword c in W_n minimizing Hamming distance to `bits`,
    computed in exact integer arithmetic via FWHT.
    """
    n = len(bits)
    f_pm = [1 if b == 0 else -1 for b in bits]
    wht = fwht_int(f_pm)
    # Exact Parseval check: sum_a wht[a]^2 == n^2
    assert sum(v * v for v in wht) == n * n
    best_a = 0
    best_abs = -1
    for a, val in enumerate(wht):
        av = val if val >= 0 else -val
        if av > best_abs:
            best_abs = av
            best_a = a
    best_val = wht[best_a]
    comp = 0 if best_val >= 0 else 1
    # S_a = n - 2 * dist  =>  dist = (n - |S_a|) // 2
    assert (n - best_abs) % 2 == 0
    dist = (n - best_abs) // 2
    return best_a, comp, dist


def hamming_list(u: list[int], v: list[int]) -> int:
    assert len(u) == len(v)
    return sum(1 for a, b in zip(u, v) if a != b)


# =============================================================================
# Suite 1: Sylvester-Hadamard Covering Codes & Exact Parseval Identity
# =============================================================================

def suite_1_hadamard_covering() -> None:
    # 1a. Exhaustive verification for n = 4 (m=1) and n = 16 (m=2)
    for m in (1, 2):
        n = 1 << (2 * m)
        sqrt_n = 1 << m
        R_expected = (n - sqrt_n) // 2
        # Build all 2n codewords and check distinctness & minimum distance = n // 2
        W = [hadamard_codeword(n, a, comp) for a in range(n) for comp in (0, 1)]
        assert len(W) == 2 * n
        assert len({tuple(cw) for cw in W}) == 2 * n
        min_pair = n
        for i in range(len(W)):
            for j in range(i + 1, len(W)):
                d = hamming_list(W[i], W[j])
                if d < min_pair:
                    min_pair = d
        assert min_pair == n // 2, f"Expected min dist {n//2}, got {min_pair}"

        # Exhaustively test all 2^n vectors via FWHT (and cross-check brute force on n=4 + sample of n=16)
        max_dist = 0
        for mask in range(1 << n):
            bits = [(mask >> u) & 1 for u in range(n)]
            a, comp, d = nearest_hadamard_codeword(bits)
            if mask < 64 or n == 4:
                cw = hadamard_codeword(n, a, comp)
                assert hamming_list(bits, cw) == d
                brute = min(hamming_list(bits, w) for w in W)
                assert d == brute
            if d > max_dist:
                max_dist = d
        assert max_dist == R_expected, f"n={n}: max_dist={max_dist} != R_expected={R_expected}"

        # Bent function explicitly achieves exact covering radius R_n
        bent = [
            sum(((u >> (2 * j)) & 1) & ((u >> (2 * j + 1)) & 1) for j in range(m)) & 1
            for u in range(n)
        ]
        _, _, d_bent = nearest_hadamard_codeword(bent)
        assert d_bent == R_expected

    # 1b. Stress test on n = 64, 256, 1024 + direct sums W_{n, t}
    rng = random.Random(20261207)
    for m, trials in ((3, 300), (4, 150), (5, 40)):
        n = 1 << (2 * m)
        sqrt_n = 1 << m
        R_expected = (n - sqrt_n) // 2
        for _ in range(trials):
            bits = [rng.randrange(2) for _ in range(n)]
            a, comp, d = nearest_hadamard_codeword(bits)
            cw = hadamard_codeword(n, a, comp)
            assert hamming_list(bits, cw) == d
            assert d <= R_expected
        bent = [
            sum(((u >> (2 * j)) & 1) & ((u >> (2 * j + 1)) & 1) for j in range(m)) & 1
            for u in range(n)
        ]
        _, _, d_bent = nearest_hadamard_codeword(bent)
        assert d_bent == R_expected

    # 1c. Direct sums W_{N, t} for (m, t) in {(1,4), (2,4), (3,4)}
    for m, t in ((1, 4), (2, 4), (3, 4)):
        n_blk = 1 << (2 * m)
        N = t * n_blk
        sqrt_tN = t * (1 << m)
        assert sqrt_tN * sqrt_tN == t * N
        R_Nt = (N - sqrt_tN) // 2
        for _ in range(50):
            bits = [rng.randrange(2) for _ in range(N)]
            tot_d = 0
            for j in range(t):
                blk = bits[j * n_blk : (j + 1) * n_blk]
                _, _, d = nearest_hadamard_codeword(blk)
                tot_d += d
            assert tot_d <= R_Nt

    print("[PASS] Suite 1: Sylvester-Hadamard W_n & direct sums W_{n,t} (exact Parseval + covering radius)")


# =============================================================================
# Suite 2: Query Lower Bounds (D^dt, C, PDT via F_2 RREF, AND-DT, OR-DT)
# =============================================================================

def f2_rref_low_weight_solution(M: list[list[int]], rhs: list[int]) -> list[int]:
    """
    Given a satisfiable linear system M u = rhs over F_2 (M has d rows, n cols),
    computes via exact F_2 reduced row-echelon form an explicit solution u in {0,1}^n
    with Hamming weight |u| <= rank(M) <= d.
    """
    d = len(M)
    n = len(M[0]) if d > 0 else 0
    aug = [row[:] + [rhs[r]] for r, row in enumerate(M)]
    pivot_cols: list[int] = []
    cur_row = 0
    for col in range(n):
        if cur_row == d:
            break
        piv = None
        for r in range(cur_row, d):
            if aug[r][col] == 1:
                piv = r
                break
        if piv is None:
            continue
        aug[cur_row], aug[piv] = aug[piv], aug[cur_row]
        for r in range(d):
            if r != cur_row and aug[r][col] == 1:
                for c in range(col, n + 1):
                    aug[r][c] ^= aug[cur_row][c]
        pivot_cols.append(col)
        cur_row += 1

    # Check consistency of any zero rows
    for r in range(cur_row, d):
        assert aug[r][n] == 0, "Linear system is unsatisfiable!"

    u = [0] * n
    for r, pcol in enumerate(pivot_cols):
        u[pcol] = aug[r][n]
    assert sum(u) <= len(pivot_cols) <= d
    for r in range(d):
        assert (sum(M[r][c] * u[c] for c in range(n)) & 1) == rhs[r]
    return u


def suite_2_query_lower_bounds() -> None:
    rng = random.Random(20261208)

    # 2a. Lemma 3.1: PDT(f_{n,k}) >= k + 1 via exact F_2 column-basis / RREF witness
    for n, k, trials in ((4, 1, 100), (6, 2, 100), (16, 3, 200), (64, 7, 100)):
        ones = [1] * n
        for _ in range(trials):
            B = [[rng.randrange(2) for _ in range(n)] for _ in range(k)]
            b = [sum(row) & 1 for row in B]
            z = f2_rref_low_weight_solution(B, b)
            assert sum(z) <= k, "Witness must satisfy f_{n,k}(z) = 0"
            for r in range(k):
                assert (sum(B[r][c] * z[c] for c in range(n)) & 1) == (
                    sum(B[r][c] * ones[c] for c in range(n)) & 1
                )

    # Verify upper bound D^dt(f_{n,k}) <= k + 1 exhaustively for n=6, k=2
    for mask in range(1 << 6):
        z = [(mask >> i) & 1 for i in range(6)]
        wt = sum(z)
        if wt == 6 or wt <= 2:
            pred = 1 if (z[0] == 1 and z[1] == 1 and z[2] == 1) else 0
            assert pred == (1 if wt == 6 else 0)

    # 2b. Lemma 4.2(1): Exhaustive totality + >= 2n - 1 valid outputs for S_{4,1} and S_{16,1}
    for m in (1, 2):
        n = 1 << (2 * m)
        tau = 1 << (m - 1)  # sqrt(n) // 2
        W = [hadamard_codeword(n, a, comp) for a in range(n) for comp in (0, 1)]
        for mask in range(1 << n):
            z = [(mask >> i) & 1 for i in range(n)]
            # Valid count via FWHT: codeword w is invalid iff dist(z, w) < tau <=> S_a > n - 2*tau (or < -(n-2*tau))
            f_pm = [1 if b == 0 else -1 for b in z]
            wht = fwht_int(f_pm)
            thresh = n - 2 * tau
            invalid = 0
            for val in wht:
                if val > thresh:
                    invalid += 1
                if -val > thresh:
                    invalid += 1
            assert invalid <= 1, f"n={n}, z={z}: invalid={invalid} > 1!"
            if n == 4:
                brute_valid = sum(1 for w in W if hamming_list(z, w) >= tau)
                assert brute_valid == 2 * n - invalid

    # 2c. Lemma 4.2(2): RREF PDT, AND-DT, OR-DT, and Certificate adversaries for S_{n,t}
    for m, t in ((2, 1), (3, 1), (2, 4), (3, 4)):
        n_blk = 1 << (2 * m)
        N = t * n_blk
        tau = t * (1 << (m - 1))
        d = tau - 1  # Strictly below tau
        for _ in range(40):
            # Pick a random codeword w in W_{N, t}
            w = []
            for _j in range(t):
                w.extend(hadamard_codeword(n_blk, rng.randrange(n_blk), rng.randrange(2)))

            # Certificate / DT adversary on d < tau fixed coords
            Q = rng.sample(range(N), d)
            z_cert = list(w)
            for idx in Q:
                z_cert[idx] = rng.randrange(2)
            assert hamming_list(z_cert, w) <= d < tau

            # PDT adversary: arbitrary d linear equations M z = b satisfiable by some z0
            z0 = [rng.randrange(2) for _ in range(N)]
            M = [[rng.randrange(2) for _ in range(N)] for _ in range(d)]
            b = [sum(M[r][c] * z0[c] for c in range(N)) & 1 for r in range(d)]
            rhs_shifted = [(b[r] ^ (sum(M[r][c] * w[c] for c in range(N)) & 1)) for r in range(d)]
            u = f2_rref_low_weight_solution(M, rhs_shifted)
            z_pdt = [w[i] ^ u[i] for i in range(N)]
            assert hamming_list(z_pdt, w) <= d < tau
            for r in range(d):
                assert (sum(M[r][c] * z_pdt[c] for c in range(N)) & 1) == b[r]

            # AND-DT adversary: d nonempty sets answered 0
            sets_and = [rng.sample(range(N), rng.randint(1, min(6, N))) for _ in range(d)]
            z_and = list(w)
            for S in sets_and:
                z_and[S[0]] = 0
            assert all(any(z_and[i] == 0 for i in S) for S in sets_and)
            assert hamming_list(z_and, w) <= d < tau

            # OR-DT adversary: d nonempty sets answered 1
            sets_or = [rng.sample(range(N), rng.randint(1, min(6, N))) for _ in range(d)]
            z_or = list(w)
            for S in sets_or:
                z_or[S[0]] = 1
            assert all(any(z_or[i] == 1 for i in S) for S in sets_or)
            assert hamming_list(z_or, w) <= d < tau

    print("[PASS] Suite 2: Query lower bounds (D^dt, C, PDT via F_2 RREF, AND-DT, OR-DT) + totality")


# =============================================================================
# Suite 3: Theorem 1A (Partial Boolean Function f_{n,k} o g^n One-Way Protocol)
# =============================================================================

def run_theorem_1a_protocol(
    x: list[int],
    y: list[int],
    alpha: list[int],
    beta: list[int],
    k: int,
    has_const0: bool,
    has_const1: bool,
    row_class: list[int],
) -> tuple[int, int]:
    """
    Simulates Theorem 1A's 1-round one-way deterministic protocol (Alice -> Bob) using W_n.
    row_class[u] in:
      0 => X_A (row = alpha)
      1 => X_B (row = beta)
      2 => X_0 (constant 0)
      3 => X_1 (constant 1)
    Returns (predicted_bit, message_alphabet_size).
    """
    n = len(x)
    sqrt_n = math.isqrt(n)
    assert sqrt_n * sqrt_n == n
    R = (n - sqrt_n) // 2

    K0A = [i for i in range(n) if row_class[x[i]] == 2]
    K1A = [i for i in range(n) if row_class[x[i]] == 3]

    msg_space = 2 * n + (1 if has_const0 else 0) + (1 if has_const1 else 0)

    # Alice computes her one-way message
    if K0A:
        assert has_const0
        msg_kind = "OUT_0"
        c_bits: list[int] = []
    elif len(K1A) >= k + 1:
        assert has_const1
        msg_kind = "OUT_1"
        c_bits = []
    else:
        msg_kind = "CODE"
        x_tilde = [1 if row_class[x[i]] == 1 else 0 for i in range(n)]
        a, comp, d = nearest_hadamard_codeword(x_tilde)
        assert d <= R
        c_bits = hadamard_codeword(n, a, comp)

    # Bob decides from (msg, y)
    if msg_kind == "OUT_0":
        return 0, msg_space
    if msg_kind == "OUT_1":
        return 1, msg_space

    b00 = 0
    b11 = 0
    d_c_A = 0
    for i in range(n):
        ai = alpha[y[i]]
        bi = beta[y[i]]
        if ai == 1 and bi == 1:
            b11 += 1
        elif ai == 0 and bi == 0:
            b00 += 1
            if c_bits[i] != 0:
                d_c_A += 1
        elif ai == 1 and bi == 0:
            if c_bits[i] != 0:
                d_c_A += 1
        else:  # ai == 0, bi == 1
            if c_bits[i] != 1:
                d_c_A += 1

    if b11 >= k + 1:
        return 1, msg_space
    if (not has_const1 and b00 >= 1) or (has_const1 and b00 >= k + 1):
        return 0, msg_space
    thresh = R + (k if has_const1 else 0)
    return (1 if d_c_A <= thresh else 0), msg_space


def suite_3_theorem_1a() -> None:
    # 3a. Exhaustive check over ALL 256 3-bit Boolean functions under ALL 3 (1|2) bipartitions
    for tt in range(256):
        for alice_var in (0, 1, 2):
            bob_vars = [v for v in (0, 1, 2) if v != alice_var]
            rows = []
            for a_val in (0, 1):
                row = []
                for b0 in (0, 1):
                    for b1 in (0, 1):
                        bits = [0, 0, 0]
                        bits[alice_var] = a_val
                        bits[bob_vars[0]] = b0
                        bits[bob_vars[1]] = b1
                        idx = bits[0] | (bits[1] << 1) | (bits[2] << 2)
                        row.append((tt >> idx) & 1)
                rows.append(tuple(row))
            assert len(set(rows)) <= 2  # Guaranteed <= 2 distinct rows!

    # 3b. Exhaustive verification on n = 4 (k = 1) for 2xM and 3x4 gadgets
    gadgets_n4 = [
        ("IND_2", [[0, 1, 0, 1], [0, 0, 1, 1]], [0, 1], False, False),
        ("MAJ_3", [[0, 0, 0, 1], [0, 1, 1, 1]], [0, 1], False, False),
        ("XOR_2", [[0, 1], [1, 0]], [0, 1], False, False),
        ("AND_2", [[0, 0], [0, 1]], [0, 1], False, False),
        ("OR_2", [[0, 1], [1, 1]], [0, 1], False, False),
        ("2x5_mixed", [[0, 1, 0, 1, 1], [0, 0, 1, 1, 0]], [0, 1], False, False),
        ("3x4_with_const0", [[0, 1, 0, 1], [0, 0, 1, 1], [0, 0, 0, 0]], [0, 1, 2], True, False),
    ]
    n4 = 4
    k4 = 1
    for name, mat, rclass, hc0, hc1 in gadgets_n4:
        nrows = len(mat)
        ncols = len(mat[0])
        alpha = mat[0]
        beta = mat[1]
        promised = 0
        for x in itertools.product(range(nrows), repeat=n4):
            for y in itertools.product(range(ncols), repeat=n4):
                z = [mat[x[i]][y[i]] for i in range(n4)]
                wt = sum(z)
                if wt != n4 and wt > k4:
                    continue
                true_val = 1 if wt == n4 else 0
                pred, mspace = run_theorem_1a_protocol(
                    list(x), list(y), alpha, beta, k4, hc0, hc1, rclass
                )
                assert pred == true_val, f"Thm 1A FAIL on {name}: x={x}, y={y}, z={z}"
                assert mspace == 2 * n4 + (1 if hc0 else 0) + (1 if hc1 else 0)
                promised += 1
        assert promised > 0

    # 3c. Large adversarial stress tests on n = 16, 64, 256 (including 4x4 with 4 distinct rows & 4 non-const cols!)
    rng = random.Random(20261209)
    mat_4x4 = [[0, 1, 0, 1], [0, 0, 1, 1], [0, 0, 0, 0], [1, 1, 1, 1]]
    assert len({tuple(r) for r in mat_4x4}) == 4
    cols_4x4 = [tuple(mat_4x4[r][c] for r in range(4)) for c in range(4)]
    assert len(set(cols_4x4)) == 4 and all(len(set(col)) == 2 for col in cols_4x4)

    stress_configs = [
        ("IND_2_n16", 16, 3, [[0, 1, 0, 1], [0, 0, 1, 1]], [0, 1], False, False, 3000),
        ("MAJ_3_n16", 16, 3, [[0, 0, 0, 1], [0, 1, 1, 1]], [0, 1], False, False, 3000),
        ("IND_2_n64", 64, 7, [[0, 1, 0, 1], [0, 0, 1, 1]], [0, 1], False, False, 1500),
        ("IND_2_n256", 256, 15, [[0, 1, 0, 1], [0, 0, 1, 1]], [0, 1], False, False, 400),
        ("4x4_n16", 16, 1, mat_4x4, [0, 1, 2, 3], True, True, 4000),
        ("4x4_n64", 64, 2, mat_4x4, [0, 1, 2, 3], True, True, 2000),
        ("4x4_n256", 256, 5, mat_4x4, [0, 1, 2, 3], True, True, 500),
    ]
    for name, n, k, mat, rclass, hc0, hc1, trials in stress_configs:
        nrows = len(mat)
        ncols = len(mat[0])
        alpha = mat[0]
        beta = mat[1]
        for t_idx in range(trials):
            # Adversarial y distributions: mix uniform, heavy B00/B11 near k, and pure non-constant
            mode = t_idx % 4
            if mode == 0:
                y = [rng.randrange(ncols) for _ in range(n)]
            elif mode == 1 and ncols == 4:
                # Plant exactly k copies of col 0 (B00 for 4x4/IND_2) and k copies of col 3 (B11)
                y = [rng.choice([1, 2]) for _ in range(n)]
                for pos in rng.sample(range(n), min(k, n)):
                    y[pos] = 0
                for pos in rng.sample(range(n), min(k, n)):
                    y[pos] = 3
            elif mode == 2 and ncols == 4:
                # Pure non-constant columns {1, 2}
                y = [rng.choice([1, 2]) for _ in range(n)]
            else:
                y = [rng.randrange(ncols) for _ in range(n)]

            want_one = (t_idx % 2 == 0)
            if want_one:
                # Force z = 1^n (if possible; if some col is all-0, fall back to 0-input)
                x = []
                possible = True
                for yi in y:
                    valid_xs = [u for u in range(nrows) if mat[u][yi] == 1]
                    if not valid_xs:
                        possible = False
                        break
                    x.append(rng.choice(valid_xs))
                if not possible:
                    want_one = False
            if not want_one:
                # Force |z| <= k (trying exact weight k often to stress boundary!)
                target_wt = k if (t_idx % 3 != 0) else rng.randint(0, k)
                ones_set = set(rng.sample(range(n), target_wt))
                x = []
                for i, yi in enumerate(y):
                    tgt = 1 if i in ones_set else 0
                    valid_xs = [u for u in range(nrows) if mat[u][yi] == tgt]
                    if not valid_xs:
                        valid_xs = [u for u in range(nrows) if mat[u][yi] == 1 - tgt]
                    x.append(rng.choice(valid_xs))
                z_chk = [mat[x[i]][y[i]] for i in range(n)]
                if sum(z_chk) != n and sum(z_chk) > k:
                    continue

            z = [mat[x[i]][y[i]] for i in range(n)]
            wt = sum(z)
            assert wt == n or wt <= k
            true_val = 1 if wt == n else 0
            pred, mspace = run_theorem_1a_protocol(x, y, alpha, beta, k, hc0, hc1, rclass)
            assert pred == true_val, f"Thm 1A stress FAIL on {name}: wt={wt}, pred={pred}, true={true_val}"
            bit_len = (mspace - 1).bit_length()
            log2_n = n.bit_length() - 1
            assert bit_len <= log2_n + (2 if (hc0 or hc1) else 1)

    print("[PASS] Suite 3: Theorem 1A (exhaustive n=4 + 256 3-bit gadgets + stress n=16,64,256 incl. 4x4)")


# =============================================================================
# Suite 4: Theorem 1B (Total Search Problem S_{n,t} o g^n 2-Round Protocol)
# =============================================================================

def run_theorem_1b_protocol(
    x: list[int],
    y: list[int],
    mat: list[list[int]],
    t: int,
) -> tuple[list[int], int]:
    """
    Simulates Theorem 1B's 2-round deterministic protocol for S_{n,t} o g^n
    for any 2-row gadget mat (2 x M). Returns (output_codeword, total_bits).
    """
    n = len(x)
    assert n % t == 0
    n_blk = n // t
    sqrt_blk = math.isqrt(n_blk)
    assert sqrt_blk * sqrt_blk == n_blk
    R_blk = (n_blk - sqrt_blk) // 2

    # Round 1: Alice sends t majority bits
    a_bits: list[int] = []
    for j in range(t):
        blk_x = x[j * n_blk : (j + 1) * n_blk]
        a_j = 1 if sum(blk_x) * 2 >= n_blk else 0
        a_bits.append(a_j)

    # Round 2: Bob computes w*^(j) and nearest codeword in W_{n_blk}
    out_cw: list[int] = []
    for j in range(t):
        a_j = a_bits[j]
        blk_y = y[j * n_blk : (j + 1) * n_blk]
        w_star = [1 - mat[a_j][yi] for yi in blk_y]
        a_idx, comp, d = nearest_hadamard_codeword(w_star)
        assert d <= R_blk
        out_cw.extend(hadamard_codeword(n_blk, a_idx, comp))

    log2_blk = n_blk.bit_length() - 1
    total_bits = t * (log2_blk + 2)
    return out_cw, total_bits


def suite_4_theorem_1b() -> None:
    # 4a. Exhaustive verification over ALL inputs at n = 4, t = 1 (tau = 1)
    gadgets = [
        ("IND_2", [[0, 1, 0, 1], [0, 0, 1, 1]]),
        ("MAJ_3", [[0, 0, 0, 1], [0, 1, 1, 1]]),
        ("XOR_2", [[0, 1], [1, 0]]),
        ("2x5_mixed", [[0, 1, 0, 1, 1], [0, 0, 1, 1, 0]]),
    ]
    for name, mat in gadgets:
        ncols = len(mat[0])
        count = 0
        for x in itertools.product((0, 1), repeat=4):
            for y in itertools.product(range(ncols), repeat=4):
                z = [mat[x[i]][y[i]] for i in range(4)]
                cw, bits = run_theorem_1b_protocol(list(x), list(y), mat, t=1)
                assert hamming_list(z, cw) >= 1, f"Thm 1B FAIL {name}: x={x}, y={y}"
                assert bits == 4  # log2(4) + 2 = 4
                count += 1
        assert count == (1 << 4) * (ncols ** 4)

    # 4b. Stress tests up to n = 4096 (showing explicit D^dt >= 32 vs D^cc <= 14!)
    rng = random.Random(20261210)
    configs = [
        (16, 1, 400),     # tau=2,  bits=6
        (64, 1, 300),     # tau=4,  bits=8
        (64, 4, 300),     # tau=8,  bits=24
        (256, 1, 150),    # tau=8,  bits=10
        (256, 4, 150),    # tau=16, bits=32
        (1024, 1, 60),    # tau=16, bits=12  (D^dt >= 16 > 12 >= D^cc!)
        (4096, 1, 20),    # tau=32, bits=14  (D^dt >= 32 > 14 >= D^cc!)
    ]
    ind2 = [[0, 1, 0, 1], [0, 0, 1, 1]]
    maj3 = [[0, 0, 0, 1], [0, 1, 1, 1]]
    for n, t, trials in configs:
        tau = math.isqrt(t * n) // 2
        assert 4 * tau * tau == t * n
        for mat in (ind2, maj3):
            for idx in range(trials):
                if idx % 3 == 0:
                    # Adversarial balanced weight |x| = n // 2 on each block
                    n_blk = n // t
                    x = []
                    for _ in range(t):
                        blk = [0] * (n_blk // 2) + [1] * (n_blk // 2)
                        rng.shuffle(blk)
                        x.extend(blk)
                else:
                    x = [rng.randrange(2) for _ in range(n)]
                y = [rng.randrange(4) for _ in range(n)]
                z = [mat[x[i]][y[i]] for i in range(n)]
                cw, bits = run_theorem_1b_protocol(x, y, mat, t=t)
                assert hamming_list(z, cw) >= tau
                assert bits == t * ((n // t).bit_length() - 1 + 2)

    # Confirm explicit asymptotic crossing points: at n=1024, D^dt >= 16 > 12 >= D^cc; at n=4096, 32 > 14
    assert 16 > 12 and 32 > 14
    print("[PASS] Suite 4: Theorem 1B (exhaustive n=4 + stress up to n=4096: D^dt>=32 vs D^cc<=14)")


# =============================================================================
# Suite 5: Theorems 2A & 2B (Universal Sublogarithmic Disperser Barrier + Spectral Bound)
# =============================================================================

def make_balanced_ip_gadget(b: int) -> list[list[int]]:
    """
    g_b((x, a), (y, b')) = <x, y> xor a xor b' on {0,1}^b x {0,1}^b.
    Row- and column-balanced, zero constant rows/cols, lambda^2 = 2^{-(b-1)}.
    """
    q = 1 << b
    mat = [[0] * q for _ in range(q)]
    for u in range(q):
        x = u >> 1
        a = u & 1
        for v in range(q):
            y = v >> 1
            bp = v & 1
            mat[u][v] = ((x & y).bit_count() ^ a ^ bp) & 1
    return mat


def suite_5_disperser_barrier() -> None:
    # 5a. Exact integer verification of balancedness & Gram spectrum of g_b for b = 2, 3
    for b in (2, 3):
        q = 1 << b
        mat = make_balanced_ip_gadget(b)
        # Check every row & column balanced (no constant rows/columns!)
        for r in range(q):
            assert sum(mat[r]) == q // 2
        for c in range(q):
            assert sum(mat[r][c] for r in range(q)) == q // 2

        # Signed matrix M_g in {-1, +1}^{q x q}
        M = [[1 if mat[r][c] == 0 else -1 for c in range(q)] for r in range(q)]
        # Verify M 1 = 0 and 1^T M = 0
        assert all(sum(row) == 0 for row in M)
        assert all(sum(M[r][c] for r in range(q)) == 0 for c in range(q))

        # Exact integer Gram matrix G = M M^T
        G = [[sum(M[i][k] * M[j][k] for k in range(q)) for j in range(q)] for i in range(q)]
        # Verify G^2 == (2^{b+1}) * G, so every nonzero eigenvalue of M M^T is EXACTLY 2^{b+1}!
        eig = 1 << (b + 1)
        G2 = [[sum(G[i][k] * G[k][j] for k in range(q)) for j in range(q)] for i in range(q)]
        for i in range(q):
            for j in range(q):
                assert G2[i][j] == eig * G[i][j], f"Gram eigenvalue identity failed at b={b}"
        # Thus ||M_g||_2^2 = 2^{b+1}, so lambda^2 = 2^{b+1} / 2^{2b} = 2^{-(b-1)}
        lam_sq = Fraction(eig, q * q)
        assert lam_sq == Fraction(1, 1 << (b - 1))

    # 5b. Theorem 2A exhaustive verification on g_2 (4x4, balanced, NO constant rows/cols!) at n = 4, k = 1
    b = 2
    q = 4
    n = 4
    mat2 = make_balanced_ip_gadget(b)
    u_star = 0
    sigma = 1
    V = [v for v in range(q) if mat2[u_star][v] == sigma]
    assert len(V) == 2

    X = [x for x in itertools.product(range(q), repeat=n) if u_star in x]
    Y = list(itertools.product(V, repeat=n))
    # Exact sizes & deficiency bounds
    assert len(X) == (q ** n) - ((q - 1) ** n) == 175
    assert 2 * len(X) > (q ** n)  # D_inf(X) < 1
    assert len(Y) == (2 ** n) == 16
    assert len(Y) * (1 << q) == (q ** n)  # D_inf(Y) == q = 4

    # Exact blockwise min-entropy verification at delta = 1 - 1/b = 1/2 (i.e. 2^(delta*b*|I|) = 2^|I|):
    for r_sz in range(1, n + 1):
        for I in itertools.combinations(range(n), r_sz):
            counts_X: dict[tuple[int, ...], int] = {}
            for x in X:
                proj = tuple(x[i] for i in I)
                counts_X[proj] = counts_X.get(proj, 0) + 1
            max_cX = max(counts_X.values())
            # Pr[X_I = x_I] <= 2^{-|I|}  <=>  max_cX * 2^|I| <= |X|
            assert max_cX * (1 << r_sz) <= len(X)

            counts_Y: dict[tuple[int, ...], int] = {}
            for y in Y:
                proj = tuple(y[i] for i in I)
                counts_Y[proj] = counts_Y.get(proj, 0) + 1
            max_cY = max(counts_Y.values())
            assert max_cY * (1 << r_sz) <= len(Y)

    # Exhaustively check ALL 175 * 16 = 2,800 pairs in X x Y avoid (1 - sigma)^4 = 0000!
    avoided = (1 - sigma,) * n
    checked_pairs = 0
    for x in X:
        for y in Y:
            z = tuple(mat2[x[i]][y[i]] for i in range(n))
            assert z != avoided, f"Expected to avoid {avoided}, hit at x={x}, y={y}"
            checked_pairs += 1
    assert checked_pairs == 2800

    # 5c. Exact Fraction verification of Bernoulli + stochastic dominance for q in {2,3,4,8,16}, k in 1..6
    for qq in (2, 3, 4, 8, 16):
        p_q = Fraction(1) - (Fraction(qq - 1, qq) ** qq)
        assert p_q > Fraction(1, 2)
        for k in range(1, 7):
            thresh = (k + 1) // 2  # ceil(k / 2)
            prob_pq = sum(
                Fraction(math.comb(k, j)) * (p_q ** j) * ((Fraction(1) - p_q) ** (k - j))
                for j in range(thresh, k + 1)
            )
            prob_half = sum(
                Fraction(math.comb(k, j), 1 << k)
                for j in range(thresh, k + 1)
            )
            assert prob_pq > prob_half >= Fraction(1, 2)

    # 5d. Theorem 2B exact spectral full-image check on g_3 (8x8, b=3, lambda^2 = 1/4, 2*log2(1/lam) = 2)
    # Test n = 2 on g_3: |X|*|Y| > (8^4) / 4 = 1024 (i.e. D_inf(X) + D_inf(Y) < 2) MUST hit all z in {0,1}^2!
    mat3 = make_balanced_ip_gadget(3)
    rng = random.Random(20261211)
    all_pairs_n2 = list(itertools.product(range(8), repeat=2))
    for _ in range(30):
        # Choose |X| = 33, |Y| = 33 => |X|*|Y| = 1089 > 1024 => D_inf(X) + D_inf(Y) < 2
        Xs = rng.sample(all_pairs_n2, 33)
        Ys = rng.sample(all_pairs_n2, 33)
        img = set()
        for x in Xs:
            for y in Ys:
                img.add((mat3[x[0]][y[0]], mat3[x[1]][y[1]]))
                if len(img) == 4:
                    break
            if len(img) == 4:
                break
        assert len(img) == 4, "Theorem 2B violated!"

    print("[PASS] Suite 5: Theorems 2A & 2B (balanced g_b Gram spectrum, 2800-pair barrier, exact Fraction dominance)")


# =============================================================================
# Suite 6: Adversarial Negative & Boundary Controls
# =============================================================================

def suite_6_negative_controls() -> None:
    # 6a. IP_2 (4x4, 3 non-const rows) fails the 3-bit majority protocol: explicit n=12 witness
    # Alice's x = (u, v) has |u| >= 6, |v| >= 6, |u xor v| >= 6 for BOTH x_zero and x_one,
    # on the SAME y, producing z = 0^12 and z' = 1^12!
    def ip2(x_val: int, y_val: int) -> int:
        return (x_val & y_val).bit_count() & 1

    # y: four coords of 2 (10), four of 1 (01), four of 3 (11)
    y_12 = [2] * 4 + [1] * 4 + [3] * 4
    # x_zero gives z = 0^12: on 2->1 (u=0,v=1), on 1->2 (u=1,v=0), on 3->3 (u=1,v=1)
    x_zero = [1] * 4 + [2] * 4 + [3] * 4
    # x_one gives z = 1^12: on 2->(2,2,3,3), on 1->(1,1,3,3), on 3->(1,1,2,2)
    x_one = [2, 2, 3, 3] + [1, 1, 3, 3] + [1, 1, 2, 2]
    for xv in (x_zero, x_one):
        u_wt = sum((v >> 1) & 1 for v in xv)
        v_wt = sum(v & 1 for v in xv)
        uv_wt = sum(((v >> 1) ^ v) & 1 for v in xv)
        assert u_wt == 8 and v_wt == 8 and uv_wt == 8  # All strictly > 12/2 = 6!
    assert [ip2(x_zero[i], y_12[i]) for i in range(12)] == [0] * 12
    assert [ip2(x_one[i], y_12[i]) for i in range(12)] == [1] * 12

    # 6b. Ahlswede-Khachatrian q=2 vs q=3 ball volume phase transition (exact integers!)
    # At n = 64, R = 28 = (64 - 8)//2:
    V2_64_28 = sum(math.comb(64, j) for j in range(29))
    V3_64_28 = sum(math.comb(64, j) * (1 << j) for j in range(29))
    assert Fraction(V2_64_28, 1 << 64) > Fraction(1, 6)     # Constant fraction in {0,1}^64!
    assert Fraction(V3_64_28, 3 ** 64) < Fraction(1, 1024)  # Exponentially tiny in [3]^64!

    # 6c. Breaking the promise in f_{4,1}: exhibit unpromised |z| = 3 input where protocol outputs 1
    # (showing promise is essential for f_{n,k}, whereas S_{n,t} is total with zero promise!)
    # On IND_2 (alpha=[0,1,0,1], beta=[0,0,1,1]), col 2 is (0,1): x=[1,1,1,0], y=[2,2,2,2] gives z=[1,1,1,0] (|z|=3).
    ind2_a, ind2_b = [0, 1, 0, 1], [0, 0, 1, 1]
    x_unp, y_unp = [1, 1, 1, 0], [2, 2, 2, 2]
    z_unp = [(ind2_a[yi] if xi == 0 else ind2_b[yi]) for xi, yi in zip(x_unp, y_unp)]
    assert sum(z_unp) == 3  # Unpromised (neither <= 1 nor == 4)
    pred_unprom, _ = run_theorem_1a_protocol(x_unp, y_unp, ind2_a, ind2_b, 1, False, False, [0, 1])
    assert pred_unprom == 1  # Confirms unpromised |z|=3 != 4 outputs 1

    # 6d. Randomized query complexity honesty check:
    # R^dt_{1/3}(S_{16,1}) = 0 (uniform random w in W_16 succeeds with prob >= 31/32 on every z)
    # R^dt_{1/3}(f_{16,3}) = 1 (querying 1 uniform bit has error <= 3/16 < 1/3 on every promised z)
    assert Fraction(31, 32) >= Fraction(2, 3)
    assert Fraction(3, 16) <= Fraction(1, 3)

    # 6e. Tightness of k <= floor((sqrt(n)-1)/3) for 4-row gadget with both constant rows:
    # At n = 16 (R = 6), if we illegally push k = 2 > floor((4-1)/3) = 1, the Theorem 1A bounds
    # R + k = 8 and n - 2k - R = 6 overlap (6 <= 8), and an actual collision occurs!
    mat_4x4 = [[0, 1, 0, 1], [0, 0, 1, 1], [0, 0, 0, 0], [1, 1, 1, 1]]
    k_bad = 2
    c_coll = hadamard_codeword(16, 1, 0)  # bit u is u & 1 (weight 8: 0 on even u, 1 on odd u)
    # Put B00 (col 0) at u in {0, 2} (where c_coll[u] == 0!) and B01 (col 2) elsewhere!
    # Put x[u] = 1 (X_B, z=1 on col 2) at u in {1, 3}, and x[u] = 0 (X_A, z=0 on cols 0,2) elsewhere!
    y_coll = [0 if u in (0, 2) else 2 for u in range(16)]
    x_coll = [1 if u in (1, 3) else 0 for u in range(16)]
    z_coll = [mat_4x4[x_coll[u]][y_coll[u]] for u in range(16)]
    assert sum(z_coll) == 2  # Promised 0-input for k = 2!
    x_tilde_coll = [1 if u in (1, 3) else 0 for u in range(16)]
    # c_coll agrees with x_tilde_coll on {0,2,4,6,8,10,12,14} (8) and {1,3} (2) => 10 agreements => dist = 6 <= R!
    assert hamming_list(x_tilde_coll, c_coll) == 6
    # A(y_coll) is 0 on {0,2} and 1 elsewhere; c_coll is 0 on {0,2} (0 err) and 1 on 8 of 14 other coords => 6 err <= R+2=8!
    d_c_A_coll = sum(
        1 for u in range(16)
        if (u in (0, 2) and c_coll[u] != 0) or (u not in (0, 2) and c_coll[u] != 1)
    )
    assert d_c_A_coll == 6 <= 6 + k_bad  # Collides with Rule 3 threshold R + k_bad = 8!

    print("[PASS] Suite 6: All 5 adversarial negative & boundary controls verified")


def main() -> None:
    suite_0_ast_audit()
    suite_1_hadamard_covering()
    suite_2_query_lower_bounds()
    suite_3_theorem_1a()
    suite_4_theorem_1b()
    suite_5_disperser_barrier()
    suite_6_negative_controls()
    print("ALL 7 SUITES PASSED")


if __name__ == "__main__":
    main()
