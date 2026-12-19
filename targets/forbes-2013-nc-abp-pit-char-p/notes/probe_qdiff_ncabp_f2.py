#!/usr/bin/env python3
"""
Probe q-difference transfer of arXiv:2610.37677 / OpenAI (2026) frame to small characteristic (GF(2^deg) / Mat(GF(2))).
Zero floating-point arithmetic: pure bitmask GF(2^deg) and exact GF(2) linear algebra.
"""
import random
import time

def gf_mul(a, b, mod, deg):
    res = 0
    while b:
        if b & 1:
            res ^= a
        a <<= 1
        if a & (1 << deg):
            a ^= mod
        b >>= 1
    return res

def gf_pow(a, e, mod, deg):
    res = 1
    while e:
        if e & 1:
            res = gf_mul(res, a, mod, deg)
        a = gf_mul(a, a, mod, deg)
        e >>= 1
    return res

def gf_inv(a, mod, deg):
    assert a != 0
    return gf_pow(a, (1 << deg) - 2, mod, deg)

def gf_rank(vecs, dim, mod, deg):
    rows = [list(v) for v in vecs]
    rk = 0
    for col in range(dim):
        piv = None
        for r in range(rk, len(rows)):
            if rows[r][col] != 0:
                piv = r
                break
        if piv is None:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        inv_p = gf_inv(rows[rk][col], mod, deg)
        for c in range(col, dim):
            rows[rk][c] = gf_mul(rows[rk][c], inv_p, mod, deg)
        for r in range(len(rows)):
            if r != rk and rows[r][col] != 0:
                factor = rows[r][col]
                for c in range(col, dim):
                    rows[r][c] ^= gf_mul(factor, rows[rk][c], mod, deg)
        rk += 1
    return rk

def build_q_frame_matrices(m, S, deg, mod, q=2):
    """
    Compile the left-linear q-difference recurrence P_{k,j,b} (0 <= j <= k < d, 0 <= b < r)
    into explicit strictly-lower-triangular matrices T_1,...,T_m over GF(2^deg) and readout vector b_out!
    Recurrence:
      P_{0,0,0} = 1, others 0.
      P_{k+1,j,0} = [j-k]_q P_{k,j,0} + sum_{i=1}^m x_i (P_{k,j,i} - P_{k,j,m+1})
      P_{k+1,j,b} = [j-k]_q P_{k,j,b} + P_{k,j,0} + tag_b * P_{k,j-1,b}   (1 <= b <= m+1)
    Writing p = b_vec + C_0 p + sum_i x_i C_i p (with C_0 strictly lower triangular!),
      (I - C_0) p = b_vec + sum_i x_i C_i p => p = b' + sum_i x_i T_i p,
    where b' = (I - C_0)^{-1} b_vec and T_i = (I - C_0)^{-1} C_i.
    Wait: for each word w = i_1...i_t, [w]p = T_{i_1}...T_{i_t} b', so
      [w]P_a = e_a^T T_w b', and e_a^T f(T) b' = sum_w ([w]f) ([w]P_a)!
    """
    r = m + 2
    d = r * S
    tags = [0] + [gf_pow(q, i, mod, deg) for i in range(m + 1)]
    assert len(set(tags)) == r
    order = (1 << deg) - 1
    q_inv_m1 = gf_inv(q ^ 1, mod, deg)
    def q_int(n):
        return gf_mul(gf_pow(q, n % order, mod, deg) ^ 1, q_inv_m1, mod, deg)

    idx_map = {}
    rev_map = []
    for k in range(d):
        for j in range(k + 1):
            for b in range(r):
                idx_map[(k, j, b)] = len(rev_map)
                rev_map.append((k, j, b))
    R = len(rev_map)

    # C_0 sparse rows: list of list of (col, coeff) with col < row
    C0_rows = [[] for _ in range(R)]
    Ci_rows = [[[] for _ in range(R)] for _ in range(m)]

    for row, (k, j, b) in enumerate(rev_map):
        if k == 0:
            continue
        kp = k - 1
        coeff = q_int(j - kp)
        if coeff != 0 and (kp, j, b) in idx_map:
            C0_rows[row].append((idx_map[(kp, j, b)], coeff))
        if b == 0:
            if (kp, j, m + 1) in idx_map:
                col_m1 = idx_map[(kp, j, m + 1)]
                for i in range(m):
                    Ci_rows[i][row].append((col_m1, 1))
            for i in range(m):
                if (kp, j, i + 1) in idx_map:
                    Ci_rows[i][row].append((idx_map[(kp, j, i + 1)], 1))
        else:
            if (kp, j, 0) in idx_map:
                C0_rows[row].append((idx_map[(kp, j, 0)], 1))
            if j > 0 and (kp, j - 1, b) in idx_map:
                tb = tags[b]
                if tb != 0:
                    C0_rows[row].append((idx_map[(kp, j - 1, b)], tb))

    # Solve (I - C_0) b' = e_0 and (I - C_0) T_i = C_i row by row (strictly lower triangular!)
    b_prime = [0] * R
    b_prime[0] = 1
    for row in range(1, R):
        acc = 0
        for col, coeff in C0_rows[row]:
            acc ^= gf_mul(coeff, b_prime[col], mod, deg)
        b_prime[row] = acc

    T_mats = [[[0] * R for _ in range(R)] for _ in range(m)]
    for i in range(m):
        Ti = T_mats[i]
        for row in range(R):
            # Start with Ci_rows[i][row]
            rvec = Ti[row]
            for col, coeff in Ci_rows[i][row]:
                rvec[col] ^= coeff
            for col, coeff in C0_rows[row]:
                if coeff == 1:
                    src = Ti[col]
                    for c in range(col):
                        rvec[c] ^= src[c]
                else:
                    src = Ti[col]
                    for c in range(col):
                        if src[c]:
                            rvec[c] ^= gf_mul(coeff, src[c], mod, deg)
    central_indices = [idx_map[(k, j, 0)] for k in range(d) for j in range(k + 1)]
    return T_mats, b_prime, central_indices, rev_map

def eval_abp_on_matrices(layers, T_mats, mod, deg):
    """
    Evaluate an ABP given by affine edge layers M_0,...,M_{D-1} (each M_t is dict {var_idx: w_t x w_{t+1} matrix},
    var_idx in 0..m-1 or -1 for constant) on matrix tuple T_1,...,T_m of order R.
    Here width w_0 = 1, w_D = 1.
    Returns R x R matrix f(T_1,...,T_m).
    """
    R = len(T_mats[0])
    # State at node u of layer t is an R x R matrix! Start with state[0] = I_R
    eye = [[1 if a == b else 0 for b in range(R)] for a in range(R)]
    cur = [eye]
    for M_layer in layers:
        w_in = len(cur)
        # Find w_out
        first_mat = next(iter(M_layer.values()))
        w_out = len(first_mat[0])
        nxt = [[[0] * R for _ in range(R)] for _ in range(w_out)]
        for var_idx, W in M_layer.items():
            # Multiply each cur[u] on the LEFT (or right, careful with word order!)
            # Wait: word w = i_1 ... i_D has T_w = T_{i_1} ... T_{i_D} if layer 0 is i_1 (leftmost) -> multiply on RIGHT!
            # Check: M^{(0)}(T) * M^{(1)}(T) * ... * M^{(D-1)}(T): left-to-right!
            # So state[v] = sum_u state[u] @ (W[u][v] * T_var)
            T_op = eye if var_idx == -1 else T_mats[var_idx]
            for u in range(w_in):
                Au = cur[u]
                for v in range(w_out):
                    scal = W[u][v]
                    if scal == 0:
                        continue
                    # Add scal * (Au @ T_op) into nxt[v]
                    Nv = nxt[v]
                    if var_idx == -1:
                        for a in range(R):
                            for b in range(R):
                                if Au[a][b]:
                                    Nv[a][b] ^= gf_mul(scal, Au[a][b], mod, deg)
                    else:
                        # Sparse matmul Au @ T_op! Use nonzero entries of T_op
                        for a in range(R):
                            rowA = Au[a]
                            rowN = Nv[a]
                            for mid in range(R):
                                av = rowA[mid]
                                if av == 0:
                                    continue
                                s_av = av if scal == 1 else gf_mul(scal, av, mod, deg)
                                rowT = T_op[mid]
                                for b in range(R):
                                    if rowT[b]:
                                        rowN[b] ^= gf_mul(s_av, rowT[b], mod, deg)
        cur = nxt
    assert len(cur) == 1
    return cur[0]

def mat_vec_gf(M, v, mod, deg):
    out = []
    for row in M:
        acc = 0
        for a, b in zip(row, v):
            if a and b:
                acc ^= gf_mul(a, b, mod, deg)
        out.append(acc)
    return out

if __name__ == "__main__":
    t0 = time.time()
    # Test compilation & exact duality + nonzero detection at (m=2, S=3) over GF(2^5) (deg=5, mod=0x25, ord=31)
    # Note: In arXiv:2610.37677, (m=2, S=3) mod 2 failed on x_1^2!
    deg, mod = 5, 0x25
    T_mats, b_prime, c_idx, rev_map = build_q_frame_matrices(m=2, S=3, deg=deg, mod=mod, q=2)
    R = len(b_prime)
    print(f"Compiled q-frame for (m=2, S=3) over GF(2^{deg}): matrix order R={R} (F_2-embedded order {R*deg}), built in {time.time()-t0:.2f}s")

    # Test 1: f = x_1^2 (S=3 ABP)
    f_x1sq = [{0: [[1]]}, {0: [[1]]}]
    M_out = eval_abp_on_matrices(f_x1sq, T_mats, mod, deg)
    vec_out = mat_vec_gf(M_out, b_prime, mod, deg)
    print("  x_1^2: f(T) b' != 0 ?", any(vec_out), "(nonzero entries in M_out:", sum(1 for r in M_out for x in r if x), ")")

    # Test 2: f = x_1^3 (needs S=4? Wait: S=3 can compute x_1^2, let's also test [x_1, x_2] = x_1 x_2 + x_2 x_1 mod 2 (S=4 ABP, Wait S=3? width 2 depth 2 = 4 vertices))
    # In S=3: x_1 x_2 + x_1^2
    f_mixed = [{0: [[1, 0]]}, {0: [[1], [0]], 1: [[0], [1]]}]  #Wait: layer0 (1x2) -> x_1 goes to node0; wait make x_1(x_1 + x_2):
    f_test2 = [{0: [[1]]}, {0: [[1]], 1: [[1]]}]  # x_1(x_1+x_2), 3 vertices!
    M_out2 = eval_abp_on_matrices(f_test2, T_mats, mod, deg)
    print("  x_1(x_1+x_2): f(T) b' != 0 ?", any(mat_vec_gf(M_out2, b_prime, mod, deg)))

    # Test 3: f = x_1 + x_1^2 (nonhomogeneous, S=3: v0 -> v1 (x_1), v1 -> v2 (1 + x_1))
    f_nonhom = [{0: [[1]]}, {-1: [[1]], 0: [[1]]}]
    M_out3 = eval_abp_on_matrices(f_nonhom, T_mats, mod, deg)
    print("  x_1 + x_1^2: f(T) b' != 0 ?", any(mat_vec_gf(M_out3, b_prime, mod, deg)))

    # Test 4: Test S=4 compiled over GF(2^6) (deg=6, mod=0x43, R=4*4*17/2? d=16, R=4*16*17/2=544? Wait: S=4 -> d=16 -> R=4*136=544, fast enough? Let's test S=4 at deg=5!)
    t1 = time.time()
    T4, bp4, _, _ = build_q_frame_matrices(m=2, S=4, deg=5, mod=0x25, q=2)
    print(f"Compiled S=4 over GF(2^5): order R={len(bp4)} in {time.time()-t1:.2f}s")
    # Commutator [x1, x2] = x1 x2 - x2 x1 (width 2, depth 2 -> S=4 vertices!)
    f_comm = [{0: [[1, 0]], 1: [[0, 1]]}, {1: [[1], [0]], 0: [[0], [1]]}]
    M_comm = eval_abp_on_matrices(f_comm, T4, 0x25, 5)
    print("  [x_1, x_2] (S=4): f(T) b' != 0 ?", any(mat_vec_gf(M_comm, bp4, 0x25, 5)))
    # Nonzero width-2 depth-3 ABP: x1 x2 x1 + x2 x1 x2 (S <= 6? No, check x1^3 + x1 x2 x1, S=4: v0->v1(x1), v1->v2(x1+x2), v2->v3(x1))
    f_d3 = [{0: [[1]]}, {0: [[1]], 1: [[1]]}, {0: [[1]]}]
    M_d3 = eval_abp_on_matrices(f_d3, T4, 0x25, 5)
    print("  x_1^3 + x_1 x_2 x_1 (S=4): f(T) b' != 0 ?", any(mat_vec_gf(M_d3, bp4, 0x25, 5)))
    # Test ZERO polynomial (x1 + x2)^2 - x1^2 - x1 x2 - x2 x1 - x2^2 == 0 in GF(2)
    # Specifically (x1+x2)(x1+x2) + x1^2 + x1 x2 + x2 x1 + x2^2 -> width 4 depth 2
    f_zero = [
        {0: [[1, 1, 0, 0]], 1: [[1, 0, 1, 1]]},
        {0: [[1], [1], [0], [0]], 1: [[1], [0], [1], [1]]},
    ]  # wait: v0->(x1+x2)n0 + (x1)n1 + (x2)n2 + (x2)n3? Let's write exact zero:
    # n0: x1+x2 -> x1+x2; n1: x1 -> x1; n2: x1 -> x2; n3: x2 -> x1+x2
    f_zero = [
        {0: [[1, 1, 1, 0]], 1: [[1, 0, 0, 1]]},
        {0: [[1], [1], [0], [1]], 1: [[1], [0], [1], [1]]},
    ]
    M_z = eval_abp_on_matrices(f_zero, T4, 0x25, 5)
    print("  Exact zero polynomial: f(T) == 0 ?", not any(x for r in M_z for x in r))
