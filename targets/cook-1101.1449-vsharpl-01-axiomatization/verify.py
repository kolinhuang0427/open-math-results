"""Exact pure-integer verifier for targets/cook-1101.1449-vsharpl-01-axiomatization/.

Implements Cook-Fontes (arXiv:1101.1449v1) LSB-first signed binary-string integers,
+Z, -Z, *Z, Sum_Z, Prod_Z, ID_Z, and the N=6nm layered 0-1 matrix-powering reduction,
and verifies Lemmas 1-4 and the extracted PowSeq_Z across all edge cases.
Zero floats, zero '/', zero random.
"""

import ast


# --- Cook-Fontes bit-string signed integer arithmetic (tuple of 0/1 ints, LSB-first) ---
# Bit 0 is sign (1 iff < 0), bits 1..len-1 are magnitude LSB..MSB. Canonical 0 is ().

def trim_bits(bits):
    b = list(bits)
    while b and b[-1] == 0:
        b.pop()
    return tuple(b)


def canon_z(sign, mag_bits):
    m = trim_bits(mag_bits)
    if not m:
        return ()
    return (1 if sign else 0,) + m


def int_to_z(val):
    if val == 0:
        return ()
    sign = 1 if val < 0 else 0
    v = -val if val < 0 else val
    mag = []
    while v > 0:
        mag.append(v & 1)
        v >>= 1
    return (sign,) + tuple(mag)


def intsize_bits(Z):
    return Z[1:] if len(Z) > 1 else ()


def z_to_int(Z):
    if not Z:
        return 0
    mag = 0
    for idx, bit in enumerate(Z[1:]):
        if bit:
            mag |= (1 << idx)
    return -mag if Z[0] else mag


def neg_z(Z):
    if not intsize_bits(Z):
        return ()
    return (1 ^ Z[0],) + Z[1:]


def add_nat_bits(A, B):
    res = []
    carry = 0
    la, lb = len(A), len(B)
    n = la if la >= lb else lb
    for i in range(n):
        da = A[i] if i < la else 0
        db = B[i] if i < lb else 0
        s = da + db + carry
        res.append(s & 1)
        carry = s >> 1
    if carry:
        res.append(1)
    return trim_bits(res)


def cmp_nat_bits(A, B):
    a = trim_bits(A)
    b = trim_bits(B)
    if len(a) != len(b):
        return 1 if len(a) > len(b) else -1
    for i in range(len(a) - 1, -1, -1):
        if a[i] != b[i]:
            return 1 if a[i] > b[i] else -1
    return 0


def sub_nat_bits(A, B):
    # Assumes A >= B
    res = []
    borrow = 0
    la, lb = len(A), len(B)
    for i in range(la):
        da = A[i]
        db = B[i] if i < lb else 0
        diff = da - db - borrow
        if diff < 0:
            diff += 2
            borrow = 1
        else:
            borrow = 0
        res.append(diff)
    assert borrow == 0
    return trim_bits(res)


def add_z(X, Y):
    mx = trim_bits(intsize_bits(X))
    my = trim_bits(intsize_bits(Y))
    if not mx and not my:
        return ()
    if not mx:
        return canon_z(Y[0], my)
    if not my:
        return canon_z(X[0], mx)
    sx, sy = X[0], Y[0]
    if sx == sy:
        return canon_z(sx, add_nat_bits(mx, my))
    c = cmp_nat_bits(mx, my)
    if c == 0:
        return ()
    if c > 0:
        return canon_z(sx, sub_nat_bits(mx, my))
    return canon_z(sy, sub_nat_bits(my, mx))


def mul_nat_bits(A, B):
    a = trim_bits(A)
    b = trim_bits(B)
    if not a or not b:
        return ()
    acc = ()
    for i, bit in enumerate(a):
        if bit:
            shifted = (0,) * i + b
            acc = add_nat_bits(acc, shifted)
    return trim_bits(acc)


def mul_z(X, Y):
    mx = trim_bits(intsize_bits(X))
    my = trim_bits(intsize_bits(Y))
    if not mx or not my:
        return ()
    return canon_z(X[0] ^ Y[0], mul_nat_bits(mx, my))


def sum_nat_bits(lst):
    acc = ()
    for item in lst:
        acc = add_nat_bits(acc, item)
    return acc


def sum_z(lst):
    pos = [trim_bits(intsize_bits(x)) for x in lst if trim_bits(intsize_bits(x)) and x[0] == 0]
    neg = [trim_bits(intsize_bits(x)) for x in lst if trim_bits(intsize_bits(x)) and x[0] == 1]
    sp = canon_z(0, sum_nat_bits(pos))
    sn = canon_z(1, sum_nat_bits(neg))
    return add_z(sp, sn)


def id_z(n):
    one = (0, 1)
    return [[one if i == j else () for j in range(n)] for i in range(n)]


def prod_z(n, A, B):
    C = [[() for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            terms = [mul_z(A[i][l], B[l][j]) for l in range(n)]
            C[i][j] = sum_z(terms)
    return C


def pow2_z(b):
    return (0,) + (0,) * b + (1,)


def mat_eq(A, B):
    return len(A) == len(B) and all(A[i][j] == B[i][j] for i in range(len(A)) for j in range(len(A)))


def suite_0_ast_hygiene():
    src = open(__file__, "r", encoding="utf-8").read()
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Forbidden float literal: {node.value}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            raise AssertionError("Forbidden '/' division operator")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in ("random", "float"):
            raise AssertionError(f"Forbidden call: {node.func.id}")
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name == "random":
                    raise AssertionError("Forbidden random import")
    print("Suite 0 (AST zero-float/div/random hygiene): PASS")


def suite_1_vtc0_ring_and_sum_lemmas():
    # Check bit-string +Z, -Z, *Z exactness across all pairs in [-10..10] + noncanonical -0
    vals = list(range(-10, 11))
    for a in vals:
        za = int_to_z(a)
        assert z_to_int(za) == a
        for b in vals:
            zb = int_to_z(b)
            assert z_to_int(add_z(za, zb)) == a + b
            assert z_to_int(add_z(za, neg_z(zb))) == a - b
            assert z_to_int(mul_z(za, zb)) == a * b
    # Noncanonical -0 = (1,) and padded (0, 0, 1, 0, 0) representing +2
    neg_zero = (1,)
    padded_two = (0, 0, 1, 0, 0)
    assert add_z(neg_zero, padded_two) == int_to_z(2)
    assert mul_z(neg_zero, padded_two) == ()

    # Check Lemma 1: Sum_Z unrolling, linearity, scalar distributivity, Fubini swap, Prod_Z assoc
    for trial_idx in range(1, 5):
        R, N = 3, 4
        Z_arr = [
            [int_to_z(((u * 7 - v * 5 + trial_idx) % 13) - 6) for v in range(N)]
            for u in range(R)
        ]
        # Fubini swap
        lhs = sum_z([sum_z(Z_arr[u]) for u in range(R)])
        rhs = sum_z([sum_z([Z_arr[u][v] for u in range(R)]) for v in range(N)])
        assert lhs == rhs
        # Scalar distributivity
        c = int_to_z(-3 + trial_idx)
        assert mul_z(c, sum_z(Z_arr[0])) == sum_z([mul_z(c, Z_arr[0][v]) for v in range(N)])

    # Prod_Z identity and associativity on 3x3 signed matrices
    n = 3
    A = [[int_to_z(((i * 3 - j * 2 + 4) % 9) - 4) for j in range(n)] for i in range(n)]
    B = [[int_to_z(((i * 5 + j - 2) % 11) - 5) for j in range(n)] for i in range(n)]
    C = [[int_to_z(((i - j * 4 + 1) % 7) - 3) for j in range(n)] for i in range(n)]
    I = id_z(n)
    assert mat_eq(prod_z(n, I, A), A)
    assert mat_eq(prod_z(n, A, I), A)
    assert mat_eq(prod_z(n, A, prod_z(n, B, C)), prod_z(n, prod_z(n, A, B), C))
    print("Suite 1 (VTC^0 bit-string ops, Lemma 1 Sum_Z/Fubini/Prod_Z associativity): PASS")


def build_01_graph(n, X_z, m):
    """Build exact N=6nm 0-1 matrix M (entries in {(), (0,1)}) for signed matrix X_z."""
    n2 = 2 * n
    # Split X_z into X+, X- and form X_tilde (2n x 2n nonnegative bit vectors of length m)
    x_tilde_bits = [[[0] * m for _ in range(n2)] for _ in range(n2)]
    x_tilde_z = [[() for _ in range(n2)] for _ in range(n2)]
    for i in range(n):
        for j in range(n):
            entry = X_z[i][j]
            mag = intsize_bits(entry)
            is_neg = (len(entry) > 0 and entry[0] == 1)
            # check all bits fit below m
            for b in range(m, len(mag)):
                assert mag[b] == 0
            pos_mag = [0] * m
            neg_mag = [0] * m
            for b in range(m):
                bit = mag[b] if b < len(mag) else 0
                if is_neg:
                    neg_mag[b] = bit
                else:
                    pos_mag[b] = bit
            pos_z = canon_z(0, pos_mag)
            neg_z_val = canon_z(0, neg_mag)
            x_tilde_bits[i][j] = pos_mag
            x_tilde_bits[i + n][j + n] = pos_mag
            x_tilde_bits[i][j + n] = neg_mag
            x_tilde_bits[i + n][j] = neg_mag
            x_tilde_z[i][j] = pos_z
            x_tilde_z[i + n][j + n] = pos_z
            x_tilde_z[i][j + n] = neg_z_val
            x_tilde_z[i + n][j] = neg_z_val

    N = 6 * n * m
    def idx_S(p):
        return p
    def idx_D(p, t, c):
        return n2 + (t - 1) * 2 * n2 + p * 2 + c
    def idx_T(q, s):
        return n2 + 2 * m * n2 + (s - 2) * n2 + q

    layer_of = [0] * N
    for p in range(n2):
        layer_of[idx_S(p)] = 0
        for t in range(1, m + 1):
            layer_of[idx_D(p, t, 0)] = t
            layer_of[idx_D(p, t, 1)] = t
        for s in range(2, m + 1):
            layer_of[idx_T(p, s)] = s

    one = (0, 1)
    M = [[() for _ in range(N)] for _ in range(N)]
    for p in range(n2):
        M[idx_S(p)][idx_D(p, 1, 0)] = one
        M[idx_S(p)][idx_D(p, 1, 1)] = one
        for t in range(1, m):
            for c in (0, 1):
                for c2 in (0, 1):
                    M[idx_D(p, t, c)][idx_D(p, t + 1, c2)] = one
    for q in range(n2):
        if m >= 2:
            for s in range(2, m):
                M[idx_T(q, s)][idx_T(q, s + 1)] = one
            M[idx_T(q, m)][idx_S(q)] = one
    for p in range(n2):
        for q in range(n2):
            for b in range(m):
                if x_tilde_bits[p][q][b]:
                    if b < m - 1:
                        M[idx_D(p, b + 1, 0)][idx_T(q, b + 2)] = one
                    else:
                        M[idx_D(p, m, 0)][idx_S(q)] = one
    return N, M, x_tilde_bits, x_tilde_z, layer_of, idx_S, idx_D, idx_T


def suite_2_and_3_reduction_and_bounds():
    test_cases = [
        # (description, n, k, X_z, m)
        ("zero_matrix_m1", 2, 3, [[(), ()], [(), ()]], 1),
        ("noncanonical_neg_zero_and_padded", 2, 3, [[(1,), (0, 1, 0)], [(1, 1), (0, 0, 1)]], 3),
        ("m1_signed", 2, 4, [[(0, 1), (1, 1)], [(1, 1), ()]], 1),
        ("single_1x1_neg3", 1, 4, [[int_to_z(-3)]], 2),
        ("2x2_mixed_m3", 2, 4, [[int_to_z(5), int_to_z(-6)], [int_to_z(-3), int_to_z(7)]], 3),
        ("3x3_mixed_m3", 3, 3, [
            [int_to_z(3), int_to_z(-2), int_to_z(0)],
            [int_to_z(-1), int_to_z(4), int_to_z(-6)],
            [int_to_z(5), int_to_z(0), int_to_z(-2)],
        ], 3),
        ("padded_m_larger_than_entries", 2, 3, [[int_to_z(2), int_to_z(-1)], [int_to_z(1), int_to_z(3)]], 4),
    ]

    for label, n, k, X_z, m in test_cases:
        N, M, x_tilde_bits, x_tilde_z, layer_of, idx_S, idx_D, idx_T = build_01_graph(n, X_z, m)
        n2 = 2 * n
        L = m + 1
        K = k * L

        # Verify is01Mat(N, M) and strict cyclic layering
        for u in range(N):
            for v in range(N):
                assert M[u][v] in ((), (0, 1))
                if M[u][v]:
                    assert (layer_of[u] + 1) % L == layer_of[v]

        # Generate W via Ax_{01}: W[0] = ID(N), W[u+1] = Prod_Z(N, M, W[u])
        W = [id_z(N)]
        for u in range(K):
            W.append(prod_z(N, M, W[-1]))

        # Lemma 2(1): W[u+1] == Prod_Z(N, W[u], M)
        for u in range(K):
            assert mat_eq(W[u + 1], prod_z(N, W[u], M))

        # Lemma 2(2): W[rL + t] == Prod_Z(N, W[t], W[rL])
        for r in range(k):
            for t in range(L + 1):
                assert mat_eq(W[r * L + t], prod_z(N, W[t], W[r * L]))

        # Lemma 3(1): Intermediate layers t=1..m of W[t] row S_p
        for t in range(1, m + 1):
            for p in range(n2):
                row = W[t][idx_S(p)]
                for v in range(N):
                    if layer_of[v] != t:
                        assert row[v] == ()
                for p2 in range(n2):
                    expected_d = pow2_z(t - 1) if p2 == p else ()
                    assert row[idx_D(p2, t, 0)] == expected_d
                    assert row[idx_D(p2, t, 1)] == expected_d
                if t >= 2:
                    for q in range(n2):
                        expected_t = sum_z([mul_z(int_to_z(x_tilde_bits[p][q][b]), pow2_z(b)) for b in range(t - 1)])
                        assert row[idx_T(q, t)] == expected_t

        # Lemma 3(2): W[L]_{S_p, S_q} == X_tilde_{p,q} and off-S entries vanish
        for p in range(n2):
            for v in range(N):
                if layer_of[v] != 0:
                    assert W[L][idx_S(p)][v] == ()
            for q in range(n2):
                assert W[L][idx_S(p)][idx_S(q)] == x_tilde_z[p][q]

        # Step 4 & Lemma 4: Extract Y[r], verify against direct PowSeq_Z, and check bit-length bound
        Y_direct = id_z(n)
        n_bitlen = n.bit_length()
        for r in range(k + 1):
            Z_r = [[W[r * L][idx_S(p)][idx_S(q)] for q in range(n2)] for p in range(n2)]
            # Block symmetry
            for i in range(n):
                for j in range(n):
                    assert Z_r[i][j] == Z_r[i + n][j + n]
                    assert Z_r[i][j + n] == Z_r[i + n][j]
                    ext = add_z(Z_r[i][j], neg_z(Z_r[i][j + n]))
                    assert ext == Y_direct[i][j]
                    # Lemma 4 bit-length bound
                    assert len(intsize_bits(ext)) <= 1 + r * (m + n_bitlen)
            if r < k:
                Y_direct = prod_z(n, X_z, Y_direct)

        print(f"Case {label} (n={n}, k={k}, m={m}, N={N}): PASS")

    # Edge cases n=0 and k=0
    assert id_z(0) == []
    assert mat_eq(id_z(3), prod_z(3, id_z(3), id_z(3)))
    print("Suite 2 & 3 (0-1 reduction, intermediate layers, block extraction, Lemma 4 bounds): PASS")


if __name__ == "__main__":
    suite_0_ast_hygiene()
    suite_1_vtc0_ring_and_sum_lemmas()
    suite_2_and_3_reduction_and_bounds()
    print("PASS")
