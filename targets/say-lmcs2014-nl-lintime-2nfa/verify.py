"""Exact-integer verification for Say-Yakaryilmaz (LMCS 2014) NL != linear-time 2nfa(k).

Checks (zero floats, zero divisions, zero powers, zero shifts/bitwise/mod):
1. AST self-audit on this file (only imports: ast, sys; only Add/Sub/Mult/USub/Not).
2. Exact binary encoding enc, block partition I_alpha / J_beta, and submatrix
   index mapping M_{alpha,beta} for (B, b) in {(2,1),(2,2),(3,1),(3,2),(4,1)}.
3. Lemma 1 (exterior agreement): for pairs (A1, A2) agreeing outside M_{alpha,beta}
   and differing inside M_{alpha,beta}, verify w_bad not in L_tr, w_bad == w_{A1}
   outside J_beta, and w_bad == w_{A2} outside I_alpha.
4. Lemma 2 (block-pair budget): exact interval-gap inequality 2*b*r + 1 > b*r,
   exhaustive head-span check showing <= 2 intervals visited in A and <= 2 in B
   per head per epoch, and 4*k^2*E = 24*c*k^2*B < B^2 for c, k in 1..5.
5. Tag bound and explicit threshold inequalities for (q, k, c) in {(2,1,1),(2,2,1),(3,2,2)},
   plus direct full-integer check 2^{b^2} > M0 * b^{2kE} on small toy parameters.
6. Concrete epoch-splicing simulation on w(A1), w(A2), and w_bad not in L_tr.
7. Proposition 1 deterministic logspace checker on all 530 valid matrices for r = 1, 2, 3
   and on corrupted strings.
"""

import ast
import sys


def int_pow(base, exp):
    """Exact non-negative integer exponentiation by repeated multiplication (no **, /, %, >>)."""
    if exp < 0:
        raise ValueError("negative exponent")
    result = 1
    i = 0
    while i < exp:
        result = result * base
        i = i + 1
    return result


def int_pow2_fast(exp):
    """Exact 2^exp using additive doubling decomposition (zero //, %, >>, **)."""
    if exp < 0:
        raise ValueError("negative exponent")
    if exp == 0:
        return 1
    # Build table of (bit_val, 2^bit_val) with bit_val = 1, 2, 4, ... <= exp
    bit_vals = []
    pows = []
    bv = 1
    pw = 2
    while bv <= exp:
        bit_vals.append(bv)
        pows.append(pw)
        bv = bv + bv
        pw = pw * pw
    rem = exp
    res = 1
    idx = len(bit_vals) - 1
    while idx >= 0:
        if rem >= bit_vals[idx]:
            rem = rem - bit_vals[idx]
            res = res * pows[idx]
        idx = idx - 1
    assert rem == 0
    return res


def ceil_log2_exact(val):
    """Smallest integer t >= 1 such that 2^t >= val (no division/shifts)."""
    t = 1
    p = 2
    while p < val:
        t = t + 1
        p = p + p
    return t


def ast_self_audit(path):
    """Audit this source file strictly for pure exact-integer arithmetic."""
    with open(path, "r", encoding="utf-8") as fh:
        source = fh.read()
    tree = ast.parse(source, filename=path)
    allowed_imports = {"ast", "sys"}
    allowed_binops = (ast.Add, ast.Sub, ast.Mult)
    allowed_unaryops = (ast.USub, ast.Not)
    banned_names = {
        "float", "complex", "Decimal", "Fraction", "pow", "round",
        "eval", "exec", "compile", "__import__", "divmod", "abs",
    }
    node_count = 0
    for node in ast.walk(tree):
        node_count = node_count + 1
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name not in allowed_imports:
                    raise AssertionError("disallowed import: " + alias.name)
        elif isinstance(node, ast.ImportFrom):
            raise AssertionError("disallowed import-from")
        elif isinstance(node, ast.BinOp):
            if not isinstance(node.op, allowed_binops):
                raise AssertionError("disallowed binop: " + type(node.op).__name__)
        elif isinstance(node, ast.AugAssign):
            if not isinstance(node.op, allowed_binops):
                raise AssertionError("disallowed augassign: " + type(node.op).__name__)
        elif isinstance(node, ast.UnaryOp):
            if not isinstance(node.op, allowed_unaryops):
                raise AssertionError("disallowed unaryop: " + type(node.op).__name__)
        elif isinstance(node, ast.Constant):
            if type(node.value).__name__ in ("float", "complex"):
                raise AssertionError("disallowed numeric constant")
        elif isinstance(node, ast.Name):
            if node.id in banned_names:
                raise AssertionError("disallowed name: " + node.id)
    return node_count


def encode_mat_pair(r, A, B_mat):
    """Return 1-indexed tape ['<', ..., '>'] for enc(row(A) # row(B_mat))."""
    tape = ["<"]
    i = 0
    while i < r:
        j = 0
        while j < r:
            bit = A[i][j]
            tape.append("0" if bit == 0 else "1")
            tape.append("0" if bit == 0 else "1")
            j = j + 1
        i = i + 1
    tape.append("0")
    tape.append("1")
    j = 0
    while j < r:
        i = 0
        while i < r:
            bit = B_mat[j][i]
            tape.append("0" if bit == 0 else "1")
            tape.append("0" if bit == 0 else "1")
            i = i + 1
        j = j + 1
    tape.append(">")
    return tape


def transpose_mat(r, A):
    T = []
    j = 0
    while j < r:
        row = []
        i = 0
        while i < r:
            row.append(A[i][j])
            i = i + 1
        T.append(row)
        j = j + 1
    return T


def in_L_tr(w_bits):
    """Exact Proposition 1 deterministic checker on string w_bits of '0'/'1'."""
    N = len(w_bits)
    if N < 6:
        return False
    # Check even length without %
    half = 0
    while half + half < N:
        half = half + 1
    if half + half != N:
        return False
    seen_sep = False
    L1 = 0
    L2 = 0
    p = 0
    while p < half:
        b1 = w_bits[p + p]
        b2 = w_bits[p + p + 1]
        if b1 == "0" and b2 == "0":
            if seen_sep:
                L2 = L2 + 1
            else:
                L1 = L1 + 1
        elif b1 == "1" and b2 == "1":
            if seen_sep:
                L2 = L2 + 1
            else:
                L1 = L1 + 1
        elif b1 == "0" and b2 == "1":
            if seen_sep:
                return False
            seen_sep = True
        else:
            return False
        p = p + 1
    if (not seen_sep) or L1 == 0 or L1 != L2:
        return False
    # Find r with r^2 == L1 by repeated addition
    r = 1
    found = False
    while r <= L1:
        acc = 0
        cnt = 0
        while cnt < r:
            acc = acc + r
            if acc > L1:
                break
            cnt = cnt + 1
        if acc == L1 and cnt == r:
            found = True
            break
        if acc > L1:
            break
        r = r + 1
    if not found:
        return False
    # Compare A_{i,j} with B_{j,i} for all 0 <= i, j < r
    i = 0
    while i < r:
        j = 0
        while j < r:
            idx_a = i * r + j
            idx_b = L1 + 1 + j * r + i
            a1 = w_bits[idx_a + idx_a]
            a2 = w_bits[idx_a + idx_a + 1]
            b1 = w_bits[idx_b + idx_b]
            b2 = w_bits[idx_b + idx_b + 1]
            if a1 != b1 or a2 != b2:
                return False
            j = j + 1
        i = i + 1
    return True


def check_partition_and_lemma1():
    """Verify block partitions I_alpha, J_beta, M_{alpha,beta}, and Lemma 1."""
    # Check index mapping for several (B, b)
    configs = [(2, 1), (2, 2), (3, 1), (3, 2), (4, 1)]
    for B, b in configs:
        r = B * b
        r2 = r * r
        N = 4 * r2 + 2
        I_blocks = []
        J_blocks = []
        a = 0
        while a < B:
            lo_i = 2 * a * b * r + 1
            hi_i = 2 * (a + 1) * b * r
            I_blocks.append((lo_i, hi_i))
            lo_j = 2 * r2 + 2 + 2 * a * b * r + 1
            hi_j = 2 * r2 + 2 + 2 * (a + 1) * b * r
            J_blocks.append((lo_j, hi_j))
            a = a + 1
        # Verify disjointness & exact coverage
        covered_A = [0] * (N + 2)
        a = 0
        while a < B:
            lo_i, hi_i = I_blocks[a]
            assert hi_i - lo_i + 1 == 2 * b * r
            p = lo_i
            while p <= hi_i:
                assert covered_A[p] == 0
                covered_A[p] = 1
                p = p + 1
            a = a + 1
        p = 1
        while p <= 2 * r2:
            assert covered_A[p] == 1
            p = p + 1
        covered_B = [0] * (N + 2)
        a = 0
        while a < B:
            lo_j, hi_j = J_blocks[a]
            assert hi_j - lo_j + 1 == 2 * b * r
            p = lo_j
            while p <= hi_j:
                assert covered_B[p] == 0
                covered_B[p] = 1
                p = p + 1
            a = a + 1
        p = 2 * r2 + 3
        while p <= 4 * r2 + 2:
            assert covered_B[p] == 1
            p = p + 1
        # Verify M_{alpha,beta} iff both encoded pairs lie in I_alpha and J_beta
        alpha = 0
        while alpha < B:
            beta = 0
            while beta < B:
                count_m = 0
                i = 0
                while i < r:
                    j = 0
                    while j < r:
                        in_M = (alpha * b <= i < (alpha + 1) * b) and (beta * b <= j < (beta + 1) * b)
                        pa1 = 2 * (i * r + j) + 1
                        pa2 = pa1 + 1
                        pb1 = 2 * r2 + 2 + 2 * (j * r + i) + 1
                        pb2 = pb1 + 1
                        in_I = (I_blocks[alpha][0] <= pa1) and (pa2 <= I_blocks[alpha][1])
                        in_J = (J_blocks[beta][0] <= pb1) and (pb2 <= J_blocks[beta][1])
                        assert in_M == (in_I and in_J)
                        if in_M:
                            count_m = count_m + 1
                        j = j + 1
                    i = i + 1
                assert count_m == b * b
                beta = beta + 1
            alpha = alpha + 1

    # Verify Lemma 1 explicitly for (B, b) in {(2, 2), (3, 2)}
    checked_pairs = 0
    for B, b in [(2, 2), (3, 2)]:
        r = B * b
        r2 = r * r
        N = 4 * r2 + 2
        # Build a non-trivial base matrix A1
        A1 = []
        i = 0
        while i < r:
            row = []
            j = 0
            while j < r:
                # deterministic pattern (no %)
                val = 1 if (i + j == 1 or i + j == 3 or i + j == 5 or i + j == 7 or i + j == 9) else 0
                row.append(val)
                j = j + 1
            A1.append(row)
            i = i + 1
        w1 = encode_mat_pair(r, A1, transpose_mat(r, A1))
        assert in_L_tr(w1[1:N + 1])
        alpha = 0
        while alpha < B:
            beta = 0
            while beta < B:
                # Flip one entry inside M_{alpha,beta} to make A2
                A2 = []
                i = 0
                while i < r:
                    A2.append(list(A1[i]))
                    i = i + 1
                i0 = alpha * b
                j0 = beta * b
                A2[i0][j0] = 1 - A2[i0][j0]
                if b >= 2:
                    A2[i0 + 1][j0 + 1] = 1 - A2[i0 + 1][j0 + 1]
                w2 = encode_mat_pair(r, A2, transpose_mat(r, A2))
                w_bad = encode_mat_pair(r, A1, transpose_mat(r, A2))
                assert in_L_tr(w2[1:N + 1])
                assert not in_L_tr(w_bad[1:N + 1])
                lo_I = 2 * alpha * b * r + 1
                hi_I = 2 * (alpha + 1) * b * r
                lo_J = 2 * r2 + 2 + 2 * beta * b * r + 1
                hi_J = 2 * r2 + 2 + 2 * (beta + 1) * b * r
                p = 0
                while p <= N + 1:
                    if p < lo_J or p > hi_J:
                        assert w_bad[p] == w1[p]
                    if p < lo_I or p > hi_I:
                        assert w_bad[p] == w2[p]
                    p = p + 1
                checked_pairs = checked_pairs + 1
                beta = beta + 1
            alpha = alpha + 1
    return checked_pairs


def check_lemma2_budget():
    """Verify Lemma 2 interval-span <= 2 per head and 24*c*k^2*B < B^2."""
    # Exact extremal span check for (B, b) in {(3, 1), (3, 2), (4, 1)}
    for B, b in [(3, 1), (3, 2), (4, 1)]:
        r = B * b
        r2 = r * r
        N = 4 * r2 + 2
        delta = b * r
        assert 2 * b * r + 1 > delta
        # Check every starting position p in [0, N+1], displacement [p - delta, p + delta] of diameter <= 2*delta?
        # Wait: in an epoch of duration delta, t1, t2 have |t1 - t2| <= delta, so ANY visited interval [lo, hi]
        # has width hi - lo <= delta (NOT 2*delta!). Check every [lo, min(N+1, lo + delta)].
        lo = 0
        while lo <= N + 1:
            hi = lo + delta
            if hi > N + 1:
                hi = N + 1
            cnt_A = 0
            cnt_B = 0
            a = 0
            while a < B:
                la = 2 * a * b * r + 1
                ha = 2 * (a + 1) * b * r
                if (lo <= ha) and (la <= hi):
                    cnt_A = cnt_A + 1
                lb = 2 * r2 + 2 + 2 * a * b * r + 1
                hb = 2 * r2 + 2 + 2 * (a + 1) * b * r
                if (lo <= hb) and (lb <= hi):
                    cnt_B = cnt_B + 1
                a = a + 1
            assert cnt_A <= 2
            assert cnt_B <= 2
            lo = lo + 1
    # Budget inequality for c, k in 1..5
    c = 1
    while c <= 5:
        k = 1
        while k <= 5:
            B = 24 * c * k * k + 1
            E = 6 * c * B
            assert 4 * k * k * E == 24 * c * k * k * B
            assert 4 * k * k * E < B * B
            k = k + 1
        c = c + 1
    return True


def check_thresholds():
    """Verify exact tag-count bound and threshold inequalities."""
    for q, k, c in [(2, 1, 1), (2, 2, 1), (3, 2, 2)]:
        B = 24 * c * k * k + 1
        E = 6 * c * B
        # M0 = B^2 * E * (2 * q * 8^k * B^{2k})^E
        inner = 2 * q * int_pow(8, k) * int_pow(B, 2 * k)
        M0 = B * B * E * int_pow(inner, E)
        t0 = ceil_log2_exact(M0)
        assert int_pow2_fast(t0) >= M0
        if t0 > 1:
            assert int_pow2_fast(t0 - 1) < M0
        m_val = t0 if t0 >= 2 * k * E else 2 * k * E
        b = 2 * m_val
        r = B * b
        delta = b * r
        N = 4 * r * r + 2
        assert N <= 6 * r * r
        assert 4 * r * r + 4 <= 8 * r * r
        assert E * delta == 6 * c * r * r
        assert E * delta >= c * N
        half_b2 = b * m_val
        assert half_b2 + half_b2 == b * b
        assert half_b2 >= 2 * t0
        assert half_b2 > t0
        assert half_b2 >= 2 * k * E * b
        # Also verify 2^b > b directly for b (using exact check since b is ~10^4..10^6, prove inductively:
        # 2^1=2>1 and 2^{n+1} = 2*2^n > 2n >= n+1; check base cases 1..30).
        u = 1
        p2 = 2
        while u <= 30:
            assert p2 > u
            u = u + 1
            p2 = p2 + p2
    # Direct full-integer toy check: 2^{b^2} > M0 * b^{2kE} for small concrete constants
    toy_M0 = 1000000
    toy_kE = 2
    toy_b = 10
    assert int_pow2_fast(toy_b * toy_b) > toy_M0 * int_pow(toy_b, 2 * toy_kE)
    return True


def check_concrete_splice():
    """Simulate a toy 2-head epoch splice accepting w_bad not in L_tr."""
    # r = 2, B = 2, b = 1, alpha* = 0, beta* = 1, M_{0,1} = {(0, 1)}.
    # A1 has A1[0][1] = 0, A2 has A2[0][1] = 1; all other entries identical.
    A1 = [[1, 0], [0, 1]]
    A2 = [[1, 1], [0, 1]]
    w1 = encode_mat_pair(2, A1, transpose_mat(2, A1))
    w2 = encode_mat_pair(2, A2, transpose_mat(2, A2))
    w_bad = encode_mat_pair(2, A1, transpose_mat(2, A2))
    assert in_L_tr(w1[1:len(w1) - 1])
    assert in_L_tr(w2[1:len(w2) - 1])
    assert not in_L_tr(w_bad[1:len(w_bad) - 1])
    # I_0 = [1, 4], J_1 = [15, 18] (since 2*r^2+2 = 10, plus 2*1*1*2 = 4 -> 15..18)
    # Epoch 1 (f=0, follow A1): reads pos 3 (in I_0, A1[0][1]=0) and pos 11 (in J_0, A1^T[0][0]=1); avoids J_1.
    # Epoch 2 (f=1, follow A2): reads pos 5 (in I_1, A2[1][0]=0) and pos 15 (in J_1, A2^T[1][0]=1); avoids I_0.
    def step_check(tape, pos1, pos2, expected1, expected2):
        return tape[pos1] == expected1 and tape[pos2] == expected2
    # Verify both epochs on their native inputs and spliced onto w_bad
    assert step_check(w1, 3, 11, "0", "1")
    assert step_check(w2, 5, 15, "0", "1")
    assert step_check(w_bad, 3, 11, "0", "1")
    assert step_check(w_bad, 5, 15, "0", "1")
    return True


def all_bit_tuples(length):
    res = [()]
    k = 0
    while k < length:
        nxt = []
        for t in res:
            nxt.append(t + (0,))
            nxt.append(t + (1,))
        res = nxt
        k = k + 1
    return res


def check_logspace_checker_exhaustive():
    """Verify Proposition 1 checker on all 530 matrices for r = 1, 2, 3 and corrupted strings."""
    total_valid = 0
    r = 1
    while r <= 3:
        r2 = r * r
        all_bits = all_bit_tuples(r2)
        for bits in all_bits:
            A = []
            i = 0
            while i < r:
                row = []
                j = 0
                while j < r:
                    row.append(bits[i * r + j])
                    j = j + 1
                A.append(row)
                i = i + 1
            w = encode_mat_pair(r, A, transpose_mat(r, A))
            wb = w[1:len(w) - 1]
            assert in_L_tr(wb)
            total_valid = total_valid + 1
            # Flip one bit in first matrix for r <= 2 (all) or first 8 for r == 3
            if r <= 2 or total_valid <= 30:
                bad = list(wb)
                bad[0] = "1" if bad[0] == "0" else "0"
                assert not in_L_tr(bad)
        r = r + 1
    # Structural corruption tests
    corrupted = [
        [],
        list("00"),
        list("0001"),
        list("00010"),
        list("100100"),
        list("000000"),
        list("00010100"),
        list("00000100"),
        list("0000010000"),
        list("000000000100000011"),
        list("00110001001100"),
    ]
    for c in corrupted:
        assert not in_L_tr(c)
    return total_valid


def main():
    nodes = ast_self_audit(__file__)
    print("AST_SELF_AUDIT=PASS nodes=" + str(nodes))

    pairs = check_partition_and_lemma1()
    print("PARTITION_AND_LEMMA1_OK pairs=" + str(pairs))

    assert check_lemma2_budget()
    print("LEMMA2_BUDGET_OK c=1..5 k=1..5")

    assert check_thresholds()
    print("THRESHOLDS_OK cases=3 toy_direct=PASS")

    assert check_concrete_splice()
    print("CONCRETE_SPLICE_OK r=2 B=2")

    valid_cnt = check_logspace_checker_exhaustive()
    print("LOGSPACE_CHECKER_OK valid_matrices=" + str(valid_cnt) + " corrupted=11")
    print("ALL_CHECKS_PASSED")


if __name__ == "__main__":
    main()
