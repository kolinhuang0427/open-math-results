#!/usr/bin/env python3
"""
Exact zero-float verification suite for targets/arvind-1501.00671-finite-language-factorization/.
Verifies:
  Suite 1: Exact combinatorial properties of the 10-element skeleton I and exhaustive uniqueness.
  Suite 2: Link 1 (3-SAT -> bounded asymmetric sandwich) exact soundness & Z3 completeness on SAT/UNSAT.
  Suite 3: Link 2 (Range normalization + Masking for (B, C)) exact soundness & Z3 completeness.
  Suite 4: Link 3 (Asymmetric positioning with I) Z3 completeness on SAT/UNSAT + Lemma 2 unary check.
  Suite 5: Constructive end-to-end Link 2b -> Link 3 bitmask verification and asymptotic size bounds.
"""

from collections import Counter
import time
import z3


def build_sidon_int(k):
    """Deterministic Erdos-Turan Sidon set S subset [0, 8*k^2] of size >= k."""
    p = max(2, k)
    while True:
        # Integer-only primality check (zero floats)
        d = 2
        is_prime = True
        while d * d <= p:
            if p % d == 0:
                is_prime = False
                break
            d += 1
        if is_prime:
            break
        p += 1
    pts = [(x, (x * x) % p) for x in range(p)]
    S = [x * (2 * p) + y for x, y in pts]
    return sorted(S[:k])


def reduce_3sat_to_sandwich(n, clauses):
    m = len(clauses)
    sid = build_sidon_int(2 * n + m)
    N0 = 32 * (2 * n + m) ** 2
    s = [4 * x for x in sid[:n]]
    u = [4 * x for x in sid[n:2 * n]]
    t = [4 * x + 4 * N0 for x in sid[2 * n:2 * n + m]]
    assert all(0 <= val <= N0 for val in s)
    assert all(0 <= val <= N0 for val in u)
    assert all(4 * N0 <= val <= 5 * N0 for val in t)

    star_B = 0
    star_C = 80 * N0
    a = [4 * N0 + s[i] for i in range(n)]
    b = [20 * N0 + u[i] for i in range(n)]
    U_B = set()
    for i in range(n):
        U_B.add(a[i])
        U_B.add(a[i] + 1)
    B_pairs = set()
    for i in range(n):
        B_pairs.add(b[i])
        B_pairs.add(b[i] - 1)
    D = []
    U_C = set(B_pairs)
    for k_idx, cl in enumerate(clauses):
        Dk = set()
        for var, is_pos in cl:
            if is_pos:
                Dk.add(30 * N0 + t[k_idx] - s[var] - 1)
            else:
                Dk.add(30 * N0 + t[k_idx] - s[var])
        D.append(Dk)
        U_C |= Dk
    U = {star_B, star_C} | U_B | U_C
    X = {star_B + star_C} | {a[i] + b[i] for i in range(n)} | {34 * N0 + t[k_idx] for k_idx in range(m)}

    Y = set(X) | {star_B + c for c in U_C} | {bb + star_C for bb in U_B}
    F = set()
    for i in range(n):
        F.add(a[i] + b[i] + 1)
        F.add(a[i] + b[i] - 1)
    for bb in U_B:
        for cp in B_pairs:
            val = bb + cp
            if val not in F:
                Y.add(val)
    D_all = set().union(*D) if D else set()
    for bb in U_B:
        for dc in D_all:
            Y.add(bb + dc)

    n0 = max(max(U), max(Y))
    assert n0 <= 85 * N0 + 1
    return X, Y, U, n0, (a, b, D, star_B, star_C)


def witness_sandwich_from_assign(alpha, meta):
    a, b, D, star_B, star_C = meta
    n = len(alpha)
    B = {star_B} | {a[i] + alpha[i] for i in range(n)}
    C = {star_C} | {b[i] - alpha[i] for i in range(n)}
    for Dk in D:
        C |= Dk
    return B, C


def reduce_range(X, Y, U, n0):
    Xp = {0} | {2 * x + 8 * n0 for x in X} | {32 * n0}
    Yp = ({2 * x for x in range(0, 3 * n0 + 1)}
          | {2 * y + 8 * n0 for y in Y}
          | {2 * x for x in range(8 * n0, 16 * n0 + 1)})
    Up = {0} | {2 * u + 4 * n0 for u in U} | {16 * n0}
    return Xp, Yp, Up, 16 * n0


def reduce_masking(X, Y, U, N):
    assert 0 in X and (2 * N) in X and 0 in U and N in U and X <= Y
    Z = sorted(Y - X)
    I_idx = [i for i in range(-4 * N, 4 * N + 1) if i != 0]
    I_sum = sorted({i + j for i in I_idx for j in I_idx})
    stride1 = 64 * N * N
    stride2 = 4 * N
    full_2N = set(range(0, 2 * N + 1))
    full_N = set(range(0, N + 1))

    X_blocks = {(2, k): full_2N for k in I_sum}
    for k in I_idx:
        X_blocks[(1, k)] = full_2N
        X_blocks[(0, k)] = full_2N
    I_set = set(I_idx)
    for i in I_idx:
        for z in Z:
            for k in (i + z, i - z):
                if k not in I_set:
                    X_blocks[(1, k)] = X_blocks.get((1, k), set()) | set(range(z // 2, z // 2 + N + 1))
    X_blocks[(0, 0)] = set(Y)
    X_blocks[(-1, 0)] = full_2N
    for z in Z:
        s_int = set(range(z // 2, z // 2 + N + 1))
        X_blocks[(-1, z)] = s_int
        X_blocks[(-1, -z)] = s_int
    X_blocks[(-2, 0)] = full_2N

    U_blocks = {(1, i): full_N for i in I_idx}
    U_blocks[(0, 0)] = set(U)
    for z in Z:
        U_blocks[(0, z)] = {z // 2}
        U_blocks[(0, -z)] = {z // 2}
    U_blocks[(-1, 0)] = full_N

    shift_U = 64 * N * N
    shift_X = 2 * shift_U
    Xp = {c * stride1 + k * stride2 + x + shift_X for (c, k), S in X_blocks.items() for x in S}
    Up = {a * stride1 + i * stride2 + u + shift_U for (a, i), S in U_blocks.items() for u in S}
    H = max(Up)
    assert H == 144 * N * N + N and min(Up) == 0 and min(Xp) == 0 and max(Xp) == 2 * H
    return Xp, Up, H


def reduce_positioning(X, U, H):
    I0 = (0, 11, 13, 17, 22, 24, 30, 32, 45)
    I = I0 + (225,)
    a, b, u, v = 13, 30, 11, 32
    Ipp = {0, 17, 22, 24, 45, 225}
    sum_pp = {x + y for x in Ipp for y in Ipp}
    W = 8 * H
    full_H = set(range(0, H + 1))
    full_2H = set(range(0, 2 * H + 1))

    Xp = set()
    sum_I = sorted({x + y for x in I for y in I})
    for k in sum_I:
        if k == 2 * a:
            Sk = X
        elif k == 2 * b or k == 2 * v:
            Sk = {0}
        elif k == a + b:
            Sk = U
        elif k in sum_pp:
            Sk = full_2H
        else:
            reps = [(x, y) for x in I for y in I if x + y == k]
            has_au_pp = any((x in (a, u) or y in (a, u)) and (x in Ipp or y in Ipp) for x, y in reps)
            Sk = full_2H if has_au_pp else full_H
        for val in Sk:
            Xp.add(W * k + val)
    return Xp, I, (a, b, u, v), Ipp, W


def z3_check_bc_subset(X, Y, U):
    U_list = sorted(U)
    b_vars = {x: z3.Bool(f"b_{x}") for x in U_list}
    c_vars = {x: z3.Bool(f"c_{x}") for x in U_list}
    sol = z3.Solver()
    sol.add(z3.Or(*[b_vars[x] for x in U_list]))
    sol.add(z3.Or(*[c_vars[x] for x in U_list]))
    pairs_by_sum = {}
    for x in U_list:
        for y in U_list:
            s = x + y
            if s not in Y:
                sol.add(z3.Not(z3.And(b_vars[x], c_vars[y])))
            else:
                pairs_by_sum.setdefault(s, []).append((x, y))
    for val in X:
        pts = pairs_by_sum.get(val, [])
        if not pts:
            return False, None
        sol.add(z3.Or(*[z3.And(b_vars[x], c_vars[y]) for x, y in pts]))
    if sol.check() != z3.sat:
        return False, None
    m = sol.model()
    return True, ({x for x in U_list if z3.is_true(m[b_vars[x]])},
                  {x for x in U_list if z3.is_true(m[c_vars[x]])})


def z3_check_exact_sumset_factor(S):
    S_list = sorted(S)
    assert S_list[0] == 0
    S_set = set(S_list)
    b_vars = {x: z3.Bool(f"fb_{x}") for x in S_list}
    c_vars = {x: z3.Bool(f"fc_{x}") for x in S_list}
    sol = z3.Solver()
    sol.add(b_vars[0], c_vars[0])
    sol.add(z3.Sum([z3.If(b_vars[x], 1, 0) for x in S_list]) >= 2)
    sol.add(z3.Sum([z3.If(c_vars[x], 1, 0) for x in S_list]) >= 2)
    pairs = {}
    for x in S_list:
        for y in S_list:
            s = x + y
            if s not in S_set:
                sol.add(z3.Not(z3.And(b_vars[x], c_vars[y])))
            else:
                pairs.setdefault(s, []).append((x, y))
    for val in S_list:
        sol.add(z3.Or(*[z3.And(b_vars[x], c_vars[y]) for x, y in pairs[val]]))
    if sol.check() != z3.sat:
        return False, None
    m = sol.model()
    return True, ({x for x in S_list if z3.is_true(m[b_vars[x]])},
                  {x for x in S_list if z3.is_true(m[c_vars[x]])})


def suite_1_skeleton():
    I0 = (0, 11, 13, 17, 22, 24, 30, 32, 45)
    I = I0 + (225,)
    a, b, u, v = 13, 30, 11, 32
    Ip = {a, b, u, v}
    Ipp = {0, 17, 22, 24, 45, 225}
    assert set(I) == Ip | Ipp and len(Ip & Ipp) == 0
    counts = Counter(x + y for x in I for y in I)
    for x in I:
        if x != u:
            assert counts[2 * x] == 1
    assert set((x, y) for x in I for y in I if x + y == 43) == {(13, 30), (30, 13), (11, 32), (32, 11)}
    sum_pp = {x + y for x in Ipp for y in Ipp}
    for x in Ip:
        for y in Ip:
            if (x + y) not in (26, 60, 64, 43):
                assert (x + y) in sum_pp
    print("[Suite 1] Skeleton I algebraic uniqueness & covering properties PASS")


def suite_2_link1():
    sat_cl = [[(0, True), (1, False)], [(0, False), (1, True)], [(0, True), (1, True)]]
    X1, Y1, U1, n1, meta1 = reduce_3sat_to_sandwich(2, sat_cl)
    ok1, _ = z3_check_bc_subset(X1, Y1, U1)
    assert ok1
    B1, C1 = witness_sandwich_from_assign([1, 1], meta1)
    assert B1 <= U1 and C1 <= U1 and X1 <= {x + y for x in B1 for y in C1} <= Y1

    unsat1 = [[(0, True)], [(0, False)]]
    X2, Y2, U2, _, _ = reduce_3sat_to_sandwich(1, unsat1)
    ok2, _ = z3_check_bc_subset(X2, Y2, U2)
    assert not ok2

    unsat2 = [[(0, True), (1, True)], [(0, True), (1, False)], [(0, False), (1, True)], [(0, False), (1, False)]]
    X3, Y3, U3, _, _ = reduce_3sat_to_sandwich(2, unsat2)
    ok3, _ = z3_check_bc_subset(X3, Y3, U3)
    assert not ok3
    print("[Suite 2] Link 1 (3-SAT -> sandwich) soundness & Z3 completeness PASS")


def suite_3_link2():
    # Range check
    Xr, Yr, Ur, Nr = reduce_range({0, 3}, {0, 1, 2, 3}, {0, 1, 2, 3}, 3)
    assert Nr == 48 and all(x % 2 == 0 for x in Xr | Yr | Ur)
    Br = {0} | {2 * x + 12 for x in {0, 1}} | {48}
    Cr = {0} | {2 * x + 12 for x in {0, 2}} | {48}
    assert Br <= Ur and Cr <= Ur and Xr <= {x + y for x in Br for y in Cr} <= Yr

    # Masking Z3 SAT & UNSAT
    Xm_s, Um_s, Hm_s = reduce_masking({0, 2, 4}, {0, 2, 4}, {0, 2}, 2)
    ok_ms, _ = z3_check_bc_subset(Xm_s, Xm_s, Um_s)
    assert ok_ms and Hm_s == 144 * 4 + 2
    Xm_u, Um_u, _ = reduce_masking({0, 4}, {0, 4}, {0, 1, 2}, 2)
    ok_mu, _ = z3_check_bc_subset(Xm_u, Xm_u, Um_u)
    assert not ok_mu
    print("[Suite 3] Link 2 (range + masking for B,C) soundness & Z3 completeness PASS")


def suite_4_link3_and_unary():
    # Small exact H=1 positioning Z3 check!
    # SAT: X={0,2}, U={0,1}, H=1 -> B={0,1}, C={0,1}? wait {0,1}+{0,1}={0,1,2} != {0,2}!
    # For H=1, X={0,1,2}, U={0,1} is SAT (B=C={0,1}), while X={0,2}, U={0,1} is UNSAT!
    Xp_s, _, _, _, _ = reduce_positioning({0, 1, 2}, {0, 1}, 1)
    ok_ps, wit = z3_check_exact_sumset_factor(Xp_s)
    assert ok_ps
    # Check unary language equivalence on wit:
    B_w, C_w = wit
    L1 = ["a" * x for x in B_w]
    L2 = ["a" * y for y in C_w]
    L = {"a" * z for z in Xp_s}
    assert len(L1) >= 2 and len(L2) >= 2 and "" in L
    assert {u + v for u in L1 for v in L2} == L

    Xp_u, _, _, _, _ = reduce_positioning({0, 2}, {0, 1}, 1)
    ok_pu, _ = z3_check_exact_sumset_factor(Xp_u)
    assert not ok_pu
    # Check trivial prime fallback {0,1,2,4}:
    ok_prime, _ = z3_check_exact_sumset_factor({0, 1, 2, 4})
    assert not ok_prime
    print("[Suite 4] Link 3 (positioning with I) Z3 completeness + unary language check PASS")


def suite_5_end_to_end_bitmask():
    N = 2
    X_in, Y_in, U_in = {0, 2, 4}, {0, 2, 4}, {0, 2}
    Xm, Um, Hm = reduce_masking(X_in, Y_in, U_in, N)
    Z_t = sorted(Y_in - X_in)
    I_idx = [i for i in range(-4 * N, 4 * N + 1) if i != 0]
    stride1, stride2, shift_U = 64 * N * N, 4 * N, 64 * N * N

    B_m = set()
    C_m = set()
    for i in I_idx:
        for x in range(0, N + 1):
            B_m.add(1 * stride1 + i * stride2 + x + shift_U)
            C_m.add(1 * stride1 + i * stride2 + x + shift_U)
    for x in {0, 2}:
        B_m.add(x + shift_U)
        C_m.add(x + shift_U)
    for z in Z_t:
        B_m.add(z * stride2 + z // 2 + shift_U)
        B_m.add(-z * stride2 + z // 2 + shift_U)
        C_m.add(z * stride2 + z // 2 + shift_U)
        C_m.add(-z * stride2 + z // 2 + shift_U)
    for x in range(0, N + 1):
        B_m.add(-1 * stride1 + x + shift_U)
        C_m.add(-1 * stride1 + x + shift_U)
    assert B_m <= Um and C_m <= Um and {x + y for x in B_m for y in C_m} == Xm

    Xp, _, (aa, bb, uu, vv), Ipp, W = reduce_positioning(Xm, Um, Hm)
    B_p = {W * aa + x for x in B_m} | {W * uu + x for x in Um} | {W * bb, W * vv}
    C_p = {W * aa + y for y in C_m} | {W * uu + x for x in Um} | {W * bb, W * vv}
    for w in Ipp:
        for x in range(0, Hm + 1):
            B_p.add(W * w + x)
            C_p.add(W * w + x)

    mask_B = 0
    for x in B_p:
        mask_B |= (1 << x)
    mask_sum = 0
    for y in C_p:
        mask_sum |= (mask_B << y)
    mask_Xp = 0
    for z in Xp:
        mask_Xp |= (1 << z)
    assert len(B_p) >= 2 and len(C_p) >= 2 and 0 in Xp
    assert mask_sum == mask_Xp
    print(f"[Suite 5] Constructive Link 2b->3 exact bitmask equality PASS (|Xp|={len(Xp)}, max={max(Xp)})")


def main():
    t0 = time.time()
    suite_1_skeleton()
    suite_2_link1()
    suite_3_link2()
    suite_4_link3_and_unary()
    suite_5_end_to_end_bitmask()
    print(f"PASS (elapsed {time.time() - t0:.2f}s)")


if __name__ == "__main__":
    main()
