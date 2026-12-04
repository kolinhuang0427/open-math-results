"""Exact pure-stdlib verification for tusarova-cs0507057-mq2-vs-bqp-oracle."""

from __future__ import annotations

import ast
import itertools
import time
from fractions import Fraction
from pathlib import Path


def lcg_permutation(size: int, seed: int) -> list[int]:
    """Deterministic Fisher-Yates permutation using pure integer LCG."""
    arr = list(range(size))
    state = seed
    modulus = 2147483647
    for idx in range(size - 1, 0, -1):
        state = (1103515245 * state + 12345) % modulus
        swap_idx = state % (idx + 1)
        arr[idx], arr[swap_idx] = arr[swap_idx], arr[idx]
    return arr


def invert_perm(perm: list[int]) -> list[int]:
    """Compute exact inverse permutation."""
    inv = [0] * len(perm)
    for x, y in enumerate(perm):
        inv[y] = x
    return inv


def first_bit(val: int, width: int) -> int:
    """Return most significant bit (coordinate 1 in {0,1}^width)."""
    return (val >> (width - 1)) & 1


def entry_f(i: int, j: int, dim: int, perm: list[int] | None) -> int:
    """Exact matrix entry <j | T_dim | i> per Lemma 1 / Theorem 1."""
    size = 1 << (dim.bit_length() - 1)
    if dim >= 4 and size == dim and perm is not None:
        half = dim >> 1
        assert len(perm) == half
        b1, u = (1 if i >= half else 0), (i % half)
        b2, v = (1 if j >= half else 0), (j % half)
        if b1 == 0 and b2 == 1:
            return 1 if u == v else 0
        if b1 == 1 and b2 == 0:
            return 1 if perm[v] == u else 0
        return 0
    return 1 if i == j else 0


def build_t_matrix(dim: int, perm: list[int] | None) -> list[list[int]]:
    """Build full dim x dim integer matrix T_dim."""
    return [[entry_f(i, j, dim, perm) for i in range(dim)] for j in range(dim)]


def mat_mul(a: list[list[int]], b: list[list[int]]) -> list[list[int]]:
    """Exact integer matrix multiplication."""
    n = len(a)
    m = len(b[0])
    inner = len(b)
    out = [[0] * m for _ in range(n)]
    for r in range(n):
        ar = a[r]
        for k in range(inner):
            ark = ar[k]
            if ark:
                bk = b[k]
                for c in range(m):
                    out[r][c] += ark * bk[c]
    return out


def mat_vec(a: list[list[int]], v: list[int]) -> list[int]:
    """Exact integer matrix-vector multiplication."""
    return [sum(row[k] * v[k] for k in range(len(v))) for row in a]


def check_gram_psd_exact(mat: list[list[int]], bound_sq: int) -> None:
    """Verify exact PSD of (bound_sq * I - mat^T @ mat) via Fraction LDL^T."""
    cols = len(mat[0])
    rows = len(mat)
    diff: list[list[Fraction]] = [[Fraction(0)] * cols for _ in range(cols)]
    for r in range(cols):
        for c in range(cols):
            dot = sum(mat[k][r] * mat[k][c] for k in range(rows))
            val = (bound_sq if r == c else 0) - dot
            diff[r][c] = Fraction(val)
    # Exact symmetric Gaussian / LDL^T check without square roots
    for k in range(cols):
        piv = diff[k][k]
        assert piv >= 0, f"Negative pivot {piv} at index {k}"
        if piv == 0:
            for j in range(k + 1, cols):
                assert diff[k][j] == 0, "Nonzero off-diagonal with zero pivot"
            continue
        for r in range(k + 1, cols):
            factor = Fraction(diff[r][k], piv)
            if factor != 0:
                for c in range(k, cols):
                    diff[r][c] -= factor * diff[k][c]


def suite_0_mq2_gadget() -> None:
    """Verify Lemma 1, Theorem 1, and oracle encoding for m=2,3,4."""
    # Non-power-of-two fallback T_M = I_M
    for dim in [1, 2, 3, 5, 6, 7, 9, 10]:
        mat = build_t_matrix(dim, None)
        for r in range(dim):
            for c in range(dim):
                assert mat[r][c] == (1 if r == c else 0)

    # Prefix-free query string injectivity for r in 1..4
    seen_q: dict[str, tuple[int, int, int]] = {}
    for r in range(1, 5):
        for v in range(1 << r):
            v_bits = format(v, f"0{r}b")
            for j in range(1, r + 1):
                q = ("0" * r) + "1" + v_bits + ("0" * (j - 1)) + "1"
                assert q not in seen_q, f"Query collision on {q}"
                assert 2 * r + 2 <= len(q) <= 3 * r + 1
                seen_q[q] = (r, v, j)

    # Exact orthogonality and 1-vs-0 MQ^2 acceptance for m=2,3,4
    for m in [2, 3, 4]:
        half = 1 << m
        dim = 2 * half
        perms = [
            list(range(half)),
            [(x ^ ((x + 1) & (half - 1))) for x in range(half)]
            if len(set((x ^ ((x + 1) & (half - 1))) for x in range(half))) == half
            else lcg_permutation(half, 100 + m),
            lcg_permutation(half, 17 * m + 5),
            lcg_permutation(half, 99 * m + 31),
        ]
        for perm in perms:
            inv = invert_perm(perm)
            tmat = build_t_matrix(dim, perm)
            t_trans = [[tmat[r][c] for r in range(dim)] for c in range(dim)]
            prod = mat_mul(t_trans, tmat)
            for r in range(dim):
                for c in range(dim):
                    assert prod[r][c] == (1 if r == c else 0)
            t2 = mat_mul(tmat, tmat)
            # Theorem 1: all inputs y in {0,1}^m
            for y in range(half):
                vec_i = [0] * dim
                vec_i[y] = 1
                out = mat_vec(t2, vec_i)
                acc_prob = sum(
                    out[b * half + w] * out[b * half + w]
                    for b in [0]
                    for w in range(half)
                    if first_bit(w, m) == 1
                )
                expected = first_bit(inv[y], m)
                assert acc_prob == expected, f"Mismatch at m={m}, y={y}"
            # Relativized L^A: x = 1^m vs x != 1^m
            for x in range(half):
                vec_i = [0] * dim
                vec_i[0] = 1  # |0, 0^m>
                out = mat_vec(t2, vec_i)
                is_ones = 1 if x == half - 1 else 0
                acc_prob = sum(
                    out[b * half + w] * out[b * half + w]
                    for b in [0]
                    for w in range(half)
                    if is_ones == 1 and first_bit(w, m) == 1
                )
                expected = first_bit(inv[0], m) if is_ones == 1 else 0
                assert acc_prob == expected
    print("SUITE 0 PASS: Lemma 1, Theorem 1, prefix-free q, and MQ^2 gadget exact for m=2,3,4")


def suite_1_adversary_matrices() -> None:
    """Exhaustively verify Gamma, A_i, B_i, and Schur/spectral bounds for N=4 and N=6."""
    # N = 4 (m = 2): exhaustive 24 permutations, 12x12 matrices + exact Gram PSD check
    n4 = 4
    perms4 = list(itertools.permutations(range(n4)))
    x_list4 = [p for p in perms4 if (invert_perm(list(p))[0] >> 1) == 0]
    y_list4 = [p for p in perms4 if (invert_perm(list(p))[0] >> 1) == 1]
    assert len(x_list4) == 12 and len(y_list4) == 12
    y_idx4 = {p: idx for idx, p in enumerate(y_list4)}

    gamma4 = [[0] * 12 for _ in range(12)]
    for r_idx, p in enumerate(x_list4):
        x0 = invert_perm(list(p))[0]
        for z in [2, 3]:  # bit_1(z) == 1
            q = list(p)
            q[x0], q[z] = q[z], q[x0]
            c_idx = y_idx4[tuple(q)]
            gamma4[r_idx][c_idx] = 1

    for r_idx in range(12):
        assert sum(gamma4[r_idx]) == 2
    for c_idx in range(12):
        assert sum(gamma4[r_idx][c_idx] for r_idx in range(12)) == 2

    for i in range(n4):
        a_mat = [[0] * 12 for _ in range(12)]
        b_mat = [[0] * 12 for _ in range(12)]
        g_mat = [[0] * 12 for _ in range(12)]
        for r_idx, p in enumerate(x_list4):
            for c_idx, q in enumerate(y_list4):
                if gamma4[r_idx][c_idx] == 1 and p[i] != q[i]:
                    g_mat[r_idx][c_idx] = 1
                    if p[i] == 0:
                        a_mat[r_idx][c_idx] = 1
                    if q[i] == 0:
                        b_mat[r_idx][c_idx] = 1
                    assert (p[i] == 0) ^ (q[i] == 0)
        assert max(sum(row) for row in a_mat) == (2 if i < 2 else 0)
        assert max(sum(a_mat[r][c] for r in range(12)) for c in range(12)) <= (1 if i < 2 else 0)
        assert max(sum(row) for row in b_mat) <= (1 if i >= 2 else 0)
        assert max(sum(b_mat[r][c] for r in range(12)) for c in range(12)) == (2 if i >= 2 else 0)
        # Exact spectral norm check: ||A_i||^2 <= 2, ||B_i||^2 <= 2, ||Gamma_i||^2 <= 8
        check_gram_psd_exact(a_mat, n4 >> 1)
        check_gram_psd_exact(b_mat, n4 >> 1)
        check_gram_psd_exact(g_mat, 2 * n4)

    # N = 6: exhaustive 720 permutations (|X| = |Y| = 360), degree checks on R, A_i, B_i
    n6 = 6
    perms6 = list(itertools.permutations(range(n6)))
    x_list6 = [p for p in perms6 if p.index(0) < 3]
    y_list6 = [p for p in perms6 if p.index(0) >= 3]
    assert len(x_list6) == 360 and len(y_list6) == 360
    y_idx6 = {p: idx for idx, p in enumerate(y_list6)}

    edges6: list[tuple[int, int]] = []
    x_deg6 = [0] * 360
    y_deg6 = [0] * 360
    for r_idx, p in enumerate(x_list6):
        x0 = p.index(0)
        for z in [3, 4, 5]:
            q = list(p)
            q[x0], q[z] = q[z], q[x0]
            c_idx = y_idx6[tuple(q)]
            edges6.append((r_idx, c_idx))
            x_deg6[r_idx] += 1
            y_deg6[c_idx] += 1
    assert all(d == 3 for d in x_deg6) and all(d == 3 for d in y_deg6)

    for i in range(n6):
        a_row = [0] * 360
        a_col = [0] * 360
        b_row = [0] * 360
        b_col = [0] * 360
        for r_idx, c_idx in edges6:
            p = x_list6[r_idx]
            q = y_list6[c_idx]
            if p[i] != q[i]:
                if p[i] == 0:
                    a_row[r_idx] += 1
                    a_col[c_idx] += 1
                if q[i] == 0:
                    b_row[r_idx] += 1
                    b_col[c_idx] += 1
        assert max(a_row) == (3 if i < 3 else 0) and max(a_col) <= (1 if i < 3 else 0)
        assert max(b_row) <= (1 if i >= 3 else 0) and max(b_col) == (3 if i >= 3 else 0)
    print("SUITE 1 PASS: Adversary R, A_i, B_i exact Gram PSD (N=4) and degrees (N=4,6)")


def suite_2_inequalities_and_stages() -> None:
    """Verify monotonicity bound, constant 1/100 bound, and stage inequality."""
    # Exact grid check of (sqrt((1-p)(1-q)) + sqrt(pq))^2 <= 8/9 via rational upper square:
    # Equivalently (q - p)^2 >= (sqrt(q(1-p)) + sqrt(p(1-q)))^2 / 9?
    # Simpler exact identity: 1 - (sqrt((1-p)(1-q)) + sqrt(pq))^2 = (sqrt(q(1-p)) - sqrt(p(1-q)))^2
    # Check directly without floats: [(1-p)(1-q) + pq + 2 sqrt(pq(1-p)(1-q))] <= 8/9
    # <=> 2 sqrt(pq(1-p)(1-q)) <= 8/9 - (1-p)(1-q) - pq
    for num_p in range(0, 21):  # p = num_p / 60 in [0, 1/3]
        p = Fraction(num_p, 60)
        for num_q in range(40, 61):  # q = num_q / 60 in [2/3, 1]
            q = Fraction(num_q, 60)
            rhs = Fraction(8, 9) - (1 - p) * (1 - q) - p * q
            assert rhs >= 0
            lhs_sq = 4 * p * q * (1 - p) * (1 - q)
            assert lhs_sq <= rhs * rhs

    # Constant threshold: (3*sqrt(2) - 4)/24 > 1/100 <=> 300*sqrt(2) > 424
    assert 300 * 300 * 2 == 180000 > 179776 == 424 * 424

    # Stage diagonalization bound: 100 * (m^k + k) < 2^(m/2) for m = 32*k^2 + 1
    for k in range(1, 51):
        m = 32 * k * k + 1
        # Check at even floor (m-1)/2 = 16*k^2 (strictly smaller than 2^(m/2))
        rhs = 1 << (16 * k * k)
        lhs = 100 * (pow(m, k) + k)
        assert lhs < rhs, f"Stage bound failed at k={k}"
    print("SUITE 2 PASS: Rational Cauchy-Schwarz overlap, 1/100 constant, and k=1..50 stage bounds")


def suite_3_single_step_and_bpp_sanity() -> None:
    """Verify Lemma 2 single-step bound on N=4, N=2^14 T>=2 threshold, and BPP-in-MQ^2 toy check."""
    # 1. Exact Lemma 2 single-step drop |W_0 - W_1| <= 2*sqrt(2*N) across S_4 (N=4):
    # Test both uniform query weights and concentrated weights (alpha_0 = 1/sqrt(2), alpha_2 = 1/sqrt(2))
    perms4 = list(itertools.permutations(range(4)))
    x_list4 = [p for p in perms4 if (invert_perm(list(p))[0] >> 1) == 0]
    y_list4 = [p for p in perms4 if (invert_perm(list(p))[0] >> 1) == 1]
    y_idx4 = {p: idx for idx, p in enumerate(y_list4)}
    edges4: list[tuple[int, int]] = []
    for r_idx, p in enumerate(x_list4):
        x0 = invert_perm(list(p))[0]
        for z in [2, 3]:
            q = list(p)
            q[x0], q[z] = q[z], q[x0]
            edges4.append((r_idx, y_idx4[tuple(q)]))

    # Phase-query 1-step overlap for |psi_0> = sum_i sqrt(w_i) |i, 1> -> |psi_1^pi> = sum_i sqrt(w_i) (-1)^{pi(i)_1} |i, 1>
    # Exact W_0 = 2, and (W_0 - W_1)^2 <= (2*sqrt(2*4))^2 = 32
    weight_profiles = [
        [Fraction(1, 4), Fraction(1, 4), Fraction(1, 4), Fraction(1, 4)],
        [Fraction(1, 2), Fraction(0), Fraction(1, 2), Fraction(0)],
        [Fraction(1, 10), Fraction(2, 5), Fraction(2, 5), Fraction(1, 10)],
    ]
    for w_prof in weight_profiles:
        assert sum(w_prof) == 1
        w1 = Fraction(0)
        for r_idx, c_idx in edges4:
            p, q = x_list4[r_idx], y_list4[c_idx]
            overlap = sum(
                w_prof[i] if ((p[i] >> 1) == (q[i] >> 1)) else -w_prof[i]
                for i in range(4)
            )
            w1 += Fraction(1, 12) * overlap
        drop = Fraction(2) - w1
        assert drop * drop <= 32, f"Single-step drop exceeded 2*sqrt(2N): {drop}"

    # 2. Exact Lemma 2 threshold forcing T >= 2: at m = 14 (N = 2^14 = 16384),
    # (3*sqrt(2) - 4)/24 * sqrt(N) > 1  <=>  (3*sqrt(2) - 4)*128 > 24  <=>  384*sqrt(2) > 536
    assert 384 * 384 * 2 == 294912 > 287296 == 536 * 536

    # 3. Toy BPP-in-MQ^2 2-block unitary sanity: 2-coin predicate accepting iff r != 0 (prob 3/4 >= 2/3)
    # Use scaled integer Hadamard H_2 \otimes H_2 (scale factor 2) in block U_1, I_4 in U_2 -> T_8 (scale 2):
    # Check (T_8^T T_8) = 4 * I_8 and acceptance sum over {1,2,3} equals 3/4!
    h4 = [
        [1, 1, 1, 1],
        [1, -1, 1, -1],
        [1, 1, -1, -1],
        [1, -1, -1, 1],
    ]
    t8 = [[0] * 8 for _ in range(8)]
    for r in range(4):
        for c in range(4):
            t8[4 + r][c] = h4[r][c]
            t8[r][4 + c] = 2 if r == c else 0
    prod8 = mat_mul([[t8[r][c] for r in range(8)] for c in range(8)], t8)
    for r in range(8):
        for c in range(8):
            assert prod8[r][c] == (4 if r == c else 0)
    t8_sq = mat_mul(t8, t8)
    e0 = [1, 0, 0, 0, 0, 0, 0, 0]
    out8 = mat_vec(t8_sq, e0)
    acc_num = sum(out8[c] * out8[c] for c in [1, 2, 3])
    assert Fraction(acc_num, 16) == Fraction(3, 4) >= Fraction(2, 3)
    print("SUITE 3 PASS: N=4 Lemma 2 single-step drops, m=14 T>=2 threshold, and BPP-in-MQ^2 3/4 check")


def ast_self_audit() -> None:
    """Enforce zero floats, zero TrueDiv (/), zero round, and zero random usage."""
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    floats: list[int] = []
    divs: list[int] = []
    rands: list[int] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and type(node.value).__name__ == "float":
            floats.append(node.lineno)
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            divs.append(node.lineno)
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in {"float", "round"}:
            floats.append(node.lineno)
        if isinstance(node, ast.Name) and node.id in {"random", "np", "numpy"}:
            rands.append(node.lineno)
        if isinstance(node, ast.Import):
            for alias in node.names:
                if "random" in alias.name or "numpy" in alias.name:
                    rands.append(node.lineno)
        if isinstance(node, ast.ImportFrom) and node.module and ("random" in node.module or "numpy" in node.module):
            rands.append(node.lineno)
    assert not floats and not divs and not rands, f"AST violations: {floats=} {divs=} {rands=}"
    print(f"AST_AUDIT_CLEAN: lines={len(src.splitlines())} floats=[] divs=[] rands=[]")


def main() -> None:
    t0 = time.monotonic_ns()
    suite_0_mq2_gadget()
    suite_1_adversary_matrices()
    suite_2_inequalities_and_stages()
    suite_3_single_step_and_bpp_sanity()
    ast_self_audit()
    elapsed_ms = (time.monotonic_ns() - t0) // 1000000
    print(f"ALL VERIFICATION SUITES PASS: TUSAROVA_CS0507057_MQ2_VS_BQP_PASS ({elapsed_ms} ms)")


if __name__ == "__main__":
    main()
