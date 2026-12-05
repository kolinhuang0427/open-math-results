#!/usr/bin/env python3
"""
Exact, pure-stdlib, zero-float, zero-truediv verification script for
targets/find-1304.0513-sum-or-gap/COUNTEREXAMPLE.md:

Refutation of Find, Goos, Jarvisalo, Kaski, Koivisto, Korhonen (arXiv:1304.0513v1 /
JCSS 2016, Section 3.3, L395-397):
    "Do we have C_SUM(B (x) A) >= rank_SUM(B) * C_SUM(A) for all A, B?" -> NO.

Checks performed (100% pure Python stdlib, exact integer arithmetic only):
  1. Self-AST check: zero float literals, zero float() calls, zero ast.Div ('/').
  2. Exhaustive proof that rank_SUM(B) == 5 for Watson's 5x5 matrix B (exact
     backtracking proves ZERO 4-rectangle partitions exist; explicit 5-partition
     gives upper bound; top 4x5 submatrix T is (1,1)-free with det(T[:,:4]) = 2).
  3. Exact entry-by-entry Z-verification of the 24-rectangle partition
     B (x) B = P Q^T with |P| = 59, |Q| = 98, |P| + |Q| = 157 (all 625 entries).
  4. Exhaustive verification of the finite projective plane incidence matrix H_q
     of PG(2, q) for q in {2, 3, 5, 7, 11}: exact N = q^2 + q + 1, row/col weight
     q + 1, |H_q| = (q + 1) * N, and every distinct pair of rows shares exactly 1
     common 1-column ((1,1)-free).
  5. Full explicit construction and topological-DP integer path-count verification
     of the 3-layer unambiguous SUM-circuit C_q for (B (x) B) (x) H_q at q = 2
     (N = 7, 175 x 175) and q = 3 (N = 13, 325 x 325): verifies DAG acyclicity,
     every non-input vertex has in-degree >= 1, exact wire count = 24*(q+1)*N + 157*N,
     and exact path count matrix == (B (x) B) (x) H_q over Z (all entries in {0, 1}).
  6. Exact verification at prime q = 157 (N = 24,807, 5N = 124,035): primality of
     157, point/line incidence degree = 158 for all 24,807 lines of PG(2, 157),
     and exact integer inequalities refuting Question 1 for BOTH unequal-size
     (B, A_157) and equal-size (I_N (x) B, A_157) square counterexamples.
"""
import ast
from pathlib import Path


B_MAT = (
    (1, 1, 1, 0, 0),
    (1, 0, 0, 1, 1),
    (0, 1, 0, 1, 0),
    (0, 0, 1, 0, 1),
    (1, 1, 1, 1, 1),
)

# Explicit 24-rectangle exact partition of B (x) B (25x25, 225 ones):
# |P| = 59, |Q| = 98, |P| + |Q| = 157
PARTITION_24 = (
    ((0,), (0, 1, 2, 5, 6, 7, 10, 11, 12)),
    ((2, 22), (1, 3, 6, 8, 11, 13)),
    ((3, 4, 8, 23), (2, 4)),
    ((1,), (3, 4, 5, 10)),
    ((10, 11, 14, 21), (5, 15)),
    ((12,), (6, 8, 16, 18)),
    ((3, 13, 23), (7, 9)),
    ((11, 14, 24), (8, 9, 18, 19)),
    ((15, 16, 19, 21), (10, 20)),
    ((17,), (11, 13, 21, 23)),
    ((3, 18, 23), (12, 14)),
    ((16, 19, 24), (13, 14, 23, 24)),
    ((5, 9, 20, 24), (0, 1, 2, 15, 16, 17, 20, 21, 22)),
    ((7, 22), (16, 18, 21, 23)),
    ((8, 13, 23), (17, 19)),
    ((6,), (0, 15, 18, 19, 20, 23, 24)),
    ((4, 7), (1, 3)),
    ((8, 18, 23), (22, 24)),
    ((9, 21), (3, 4, 18, 19, 23, 24)),
    ((15, 19), (11, 12, 21, 22)),
    ((4, 20, 24), (5, 6, 7, 10, 11, 12)),
    ((1, 4, 21), (0, 8, 9, 13, 14)),
    ((10, 14), (6, 7, 16, 17)),
    ((6, 24), (3, 4)),
)


def ast_audit_self():
    src = Path(__file__).read_text(encoding="utf-8")
    tree = ast.parse(src)
    for node in ast.walk(tree):
        if isinstance(node, ast.Constant) and isinstance(node.value, float):
            raise AssertionError(f"Float literal at line {node.lineno}")
        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "float":
            raise AssertionError(f"float() call at line {node.lineno}")
        if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
            raise AssertionError(f"ast.Div ('/') at line {node.lineno}")
    print("CHECK_1_AST_ZERO_FLOAT_AND_TRUEDIV_OK")


def kron(A, C):
    m1, n1 = len(A), len(A[0])
    m2, n2 = len(C), len(C[0])
    out = [[0] * (n1 * n2) for _ in range(m1 * m2)]
    for i1 in range(m1):
        for j1 in range(n1):
            if A[i1][j1]:
                for i2 in range(m2):
                    for j2 in range(n2):
                        out[i1 * m2 + i2][j1 * n2 + j2] = A[i1][j1] * C[i2][j2]
    return out


def det_4x4(M):
    # Exact integer Leibniz determinant for 4x4 matrix
    from itertools import permutations

    total = 0
    for p in permutations(range(4)):
        inv = 0
        for a in range(4):
            for b in range(a + 1, 4):
                if p[a] > p[b]:
                    inv += 1
        prod = 1
        for i in range(4):
            prod *= M[i][p[i]]
        total += prod if (inv % 2 == 0) else -prod
    return total


def check_rank_sum_B_equals_5():
    m, n = 5, 5
    # Verify top 4x5 submatrix T is (1,1)-free, |T| = 10, det(T[:, :4]) = -2
    T = [B_MAT[i] for i in range(4)]
    assert sum(sum(row) for row in T) == 10
    for r1 in range(4):
        for r2 in range(r1 + 1, 4):
            common = sum(1 for c in range(5) if T[r1][c] == 1 and T[r2][c] == 1)
            assert common <= 1
    assert det_4x4([T[i][:4] for i in range(4)]) == 2

    # Build bitmask representation of all nonempty all-1 rectangles of B
    full_mask = 0
    for i in range(m):
        for j in range(n):
            if B_MAT[i][j] == 1:
                full_mask |= 1 << (i * n + j)
    assert full_mask.bit_count() == 15

    rmasks = [sum((1 << j) for j in range(n) if B_MAT[i][j] == 1) for i in range(m)]
    rect_masks = []
    for rm in range(1, 1 << m):
        cm = (1 << n) - 1
        for i in range(m):
            if (rm >> i) & 1:
                cm &= rmasks[i]
        if cm == 0:
            continue
        sub = cm
        while sub:
            em = 0
            for i in range(m):
                if (rm >> i) & 1:
                    for j in range(n):
                        if (sub >> j) & 1:
                            em |= 1 << (i * n + j)
            rect_masks.append(em)
            sub = (sub - 1) & cm

    # Group rectangles by their lowest covered bit for instant exact cover search!
    by_bit = [[] for _ in range(m * n)]
    for em in rect_masks:
        lsb = (em & -em).bit_length() - 1
        by_bit[lsb].append(em)

    def can_partition(rem_mask, k_left):
        if rem_mask == 0:
            return True
        if k_left == 0:
            return False
        lsb = (rem_mask & -rem_mask).bit_length() - 1
        for em in by_bit[lsb]:
            if (em & rem_mask) == em:
                if can_partition(rem_mask ^ em, k_left - 1):
                    return True
        return False

    assert not can_partition(full_mask, 4), "Unexpected 4-partition of B!"
    assert can_partition(full_mask, 5), "Expected 5-partition of B!"
    print("CHECK_2_EXACT_RANK_SUM_B_EQ_5_PASS (exhaustive exact cover: 4=UNSAT, 5=SAT)")


def check_partition_24():
    BB = kron(B_MAT, B_MAT)
    assert len(BB) == 25 and len(BB[0]) == 25
    assert sum(sum(row) for row in BB) == 225
    assert len(PARTITION_24) == 24

    chk = [[0] * 25 for _ in range(25)]
    tot_p = 0
    tot_q = 0
    row_deg = [0] * 25
    col_deg = [0] * 25
    for rs, cs in PARTITION_24:
        assert len(rs) >= 1 and len(cs) >= 2
        assert len(set(rs)) == len(rs) and len(set(cs)) == len(cs)
        tot_p += len(rs)
        tot_q += len(cs)
        for i in rs:
            assert 0 <= i < 25
            row_deg[i] += 1
        for j in cs:
            assert 0 <= j < 25
            col_deg[j] += 1
        for i in rs:
            for j in cs:
                chk[i][j] += 1

    assert chk == BB, "Partition does NOT equal B (x) B over Z!"
    assert all(d >= 1 for d in row_deg) and all(d >= 1 for d in col_deg)
    assert tot_p == 59 and tot_q == 98 and tot_p + tot_q == 157
    print("CHECK_3_EXACT_24_PARTITION_PASS (|P|=59, |Q|=98, |P|+|Q|=157, all 625 entries exact over Z)")


def pg2_points(q):
    pts = []
    for a in range(q):
        for b in range(q):
            pts.append((1, a, b))
    for b in range(q):
        pts.append((0, 1, b))
    pts.append((0, 0, 1))
    assert len(pts) == q * q + q + 1
    return pts


def build_pg2_matrix(q):
    pts = pg2_points(q)
    N = len(pts)
    H = [[0] * N for _ in range(N)]
    for i, (v0, v1, v2) in enumerate(pts):
        for j, (u0, u1, u2) in enumerate(pts):
            if (v0 * u0 + v1 * u1 + v2 * u2) % q == 0:
                H[i][j] = 1
    return H


def check_pg2_small_primes():
    for q in (2, 3, 5, 7, 11):
        H = build_pg2_matrix(q)
        N = q * q + q + 1
        assert len(H) == N and len(H[0]) == N
        row_masks = []
        for i in range(N):
            assert sum(H[i]) == q + 1
            rm = 0
            for j in range(N):
                if H[i][j]:
                    rm |= 1 << j
            row_masks.append(rm)
        for j in range(N):
            assert sum(H[i][j] for i in range(N)) == q + 1
        # Exhaustive (1,1)-free check: every pair of distinct rows shares EXACTLY 1 column
        for i1 in range(N):
            m1 = row_masks[i1]
            for i2 in range(i1 + 1, N):
                assert (m1 & row_masks[i2]).bit_count() == 1
    print("CHECK_4_EXHAUSTIVE_PG2_SMALL_PRIMES_PASS (q in {2,3,5,7,11}: exact deg q+1 & (1,1)-free)")


def check_explicit_3layer_circuit(q):
    """
    Build the exact 3-layer DAG circuit C_q for (B (x) B) (x) H_q and verify:
      - Exact DAG acyclicity (strict layer progression 0 -> 1 -> 2 -> 3)
      - Every non-input vertex has in-degree >= 1
      - Exact wire count == 24 * (q + 1) * N + 157 * N
      - Exact integer path-count matrix over Z equals (B (x) B) (x) H_q entry-by-entry
        (confirming 0/1 unambiguity: at most 1 path between any input and any output!)
    """
    H = build_pg2_matrix(q)
    N = len(H)
    BB = kron(B_MAT, B_MAT)
    target = kron(BB, H)
    n_in = 25 * N
    n_l1 = 24 * N
    n_l2 = 24 * N
    n_out = 25 * N

    # Edges: Layer 0 (0..n_in-1) -> Layer 1 -> Layer 2 -> Layer 3
    # Store incoming lists for each layer to verify in-degrees & run topological DP
    in_l1 = [[] for _ in range(n_l1)]
    wires = 0
    for c, (_, cs) in enumerate(PARTITION_24):
        for j in range(N):
            gid = c * N + j
            for b in cs:
                in_l1[gid].append(b * N + j)
                wires += 1
    assert all(len(lst) >= 2 for lst in in_l1)

    in_l2 = [[] for _ in range(n_l2)]
    for c in range(24):
        for i in range(N):
            gid = c * N + i
            for j in range(N):
                if H[i][j]:
                    in_l2[gid].append(c * N + j)
                    wires += 1
    assert all(len(lst) == q + 1 for lst in in_l2)

    in_l3 = [[] for _ in range(n_out)]
    for c, (rs, _) in enumerate(PARTITION_24):
        for i in range(N):
            for a in rs:
                in_l3[a * N + i].append(c * N + i)
                wires += 1
    assert all(len(lst) >= 1 for lst in in_l3)

    expected_wires = 24 * (q + 1) * N + 157 * N
    assert wires == expected_wires

    # Topological DP over Z: propagate each input index (or row-wise backward DP!)
    # Forward DP per input column idx in 0..n_in-1? Even faster: compute all outputs
    # simultaneously by propagating integer vectors from Layer 3 backward to Layer 0,
    # or forward on sparse lists (since Layer 1 has fan-in <= 9 and Layer 2 has fan-in q+1):
    # Forward DP: for each input b*N + j, only layer-1 gates with same j are reached!
    # We compute directly via the exact DAG adjacency lists without using any shortcut formula:
    # Build outgoing adjacency lists from the exact incoming lists!
    out_l0 = [[] for _ in range(n_in)]
    for u_id, preds in enumerate(in_l1):
        for x_id in preds:
            out_l0[x_id].append(u_id)
    out_l1 = [[] for _ in range(n_l1)]
    for w_id, preds in enumerate(in_l2):
        for u_id in preds:
            out_l1[u_id].append(w_id)
    out_l2 = [[] for _ in range(n_l2)]
    for y_id, preds in enumerate(in_l3):
        for w_id in preds:
            out_l2[w_id].append(y_id)

    for x_id in range(n_in):
        cnt_l1 = {}
        for u_id in out_l0[x_id]:
            cnt_l1[u_id] = cnt_l1.get(u_id, 0) + 1
        cnt_l2 = {}
        for u_id, val in cnt_l1.items():
            for w_id in out_l1[u_id]:
                cnt_l2[w_id] = cnt_l2.get(w_id, 0) + val
        cnt_l3 = {}
        for w_id, val in cnt_l2.items():
            for y_id in out_l2[w_id]:
                cnt_l3[y_id] = cnt_l3.get(y_id, 0) + val
        for y_id in range(n_out):
            got = cnt_l3.get(y_id, 0)
            exp = target[y_id][x_id]
            assert got == exp, f"Mismatch at q={q}, y={y_id}, x={x_id}: got {got}, exp {exp}"
    print(f"CHECK_5_EXPLICIT_DAG_CIRCUIT_q={q}_PASS (size={n_out}x{n_in}, wires={wires}, exact 0/1 paths verified)")


def is_prime(n):
    if n < 2:
        return False
    d = 2
    while d * d <= n:
        if n % d == 0:
            return False
        d += 1
    return True


def check_q157_concrete_counterexample():
    q = 157
    assert is_prime(q)
    N = q * q + q + 1
    assert N == 24807
    weight_H = (q + 1) * N
    assert weight_H == 3919506

    # Verify all N = 24,807 lines of PG(2, 157) have exact point count q + 1 = 158
    # by explicit algebraic solution of v0*u0 + v1*u1 + v2*u2 = 0 (mod 157)
    pts = pg2_points(q)
    inv_table = [0] + [pow(a, q - 2, q) for a in range(1, q)]
    for v0, v1, v2 in pts:
        # Count normalized points (u0, u1, u2) orthogonal to (v0, v1, v2) mod q
        cnt = 0
        # Type (1, a, b): v0 + v1*a + v2*b = 0 (mod q)
        if v2 != 0:
            # For each a in 0..q-1, unique b = -(v0 + v1*a) * inv(v2) mod q
            iv2 = inv_table[v2]
            for a in range(q):
                b = (-(v0 + v1 * a) * iv2) % q
                assert (v0 + v1 * a + v2 * b) % q == 0
                cnt += 1
        elif v1 != 0:
            # v0 + v1*a = 0 => unique a, any b in 0..q-1
            a = (-v0 * inv_table[v1]) % q
            assert (v0 + v1 * a) % q == 0
            cnt += q
        # Type (0, 1, b): v1 + v2*b = 0 (mod q)
        if v2 != 0:
            b = (-v1 * inv_table[v2]) % q
            assert (v1 + v2 * b) % q == 0
            cnt += 1
        elif v1 == 0:
            cnt += q
        # Type (0, 0, 1): v2 = 0
        if v2 == 0:
            cnt += 1
        assert cnt == q + 1

    # Exact integer inequalities for Unequal-Size (B, A_157) and Equal-Size (I_N (x) B, A_157)
    pq_wires = 157
    ub_unequal = 24 * weight_H + pq_wires * N
    lb_unequal = 25 * weight_H
    assert ub_unequal == 97962843
    assert lb_unequal == 97987650
    assert ub_unequal < lb_unequal
    assert lb_unequal - ub_unequal == 24807

    ub_equal = N * ub_unequal
    lb_equal = N * lb_unequal
    assert ub_equal == 2430164246301
    assert lb_equal == 2430779633550
    assert ub_equal < lb_equal
    assert lb_equal - ub_equal == 615387249

    # Also verify strict violation for higher primes q in {163, 173, 199, 257, 1009}
    for qp in (163, 173, 199, 257, 1009):
        assert is_prime(qp)
        Np = qp * qp + qp + 1
        assert (24 * (qp + 1) + pq_wires) * Np < 25 * (qp + 1) * Np

    print(
        f"CHECK_6_Q157_CONCRETE_COUNTEREXAMPLE_PASS "
        f"(unequal: {ub_unequal} < {lb_unequal}; equal 124035x124035: {ub_equal} < {lb_equal})"
    )


def main():
    ast_audit_self()
    check_rank_sum_B_equals_5()
    check_partition_24()
    check_pg2_small_primes()
    check_explicit_3layer_circuit(2)
    check_explicit_3layer_circuit(3)
    check_q157_concrete_counterexample()
    print("ALL VERIFICATIONS PASSED FOR FIND-1304.0513 QUESTION 1 REFUTATION")


if __name__ == "__main__":
    main()
