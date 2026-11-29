#!/usr/bin/env python3
"""Exact symbolic and matrix-algebra verification for targets/li-1312.6242-mat2-lb."""

from collections import defaultdict
from fractions import Fraction
import itertools
import math
import random


def zero_poly():
    return {}


def const_poly(c):
    c = Fraction(c)
    return {(): c} if c != 0 else {}


def var_poly(name):
    return {(name,): Fraction(1)}


def add_poly(p1, p2, s1=1, s2=1):
    res = defaultdict(Fraction)
    for m, c in p1.items():
        res[m] += s1 * c
    for m, c in p2.items():
        res[m] += s2 * c
    return {m: c for m, c in res.items() if c != 0}


def mul_poly(p1, p2):
    res = defaultdict(Fraction)
    for m1, c1 in p1.items():
        for m2, c2 in p2.items():
            res[m1 + m2] += c1 * c2
    return {m: c for m, c in res.items() if c != 0}


def comm(a, b):
    return add_poly(mul_poly(a, b), mul_poly(b, a), 1, -1)


def S4(a, b, c, d):
    args = [a, b, c, d]
    res = {}
    for perm in itertools.permutations(range(4)):
        inv = sum(1 for i in range(4) for j in range(i + 1, 4) if perm[i] > perm[j])
        sgn = 1 if inv % 2 == 0 else -1
        term = args[perm[0]]
        for idx in perm[1:]:
            term = mul_poly(term, args[idx])
        res = add_poly(res, term, 1, sgn)
    return res


def H5(a, b, c, d, e):
    c12 = comm(a, b)
    c34 = comm(c, d)
    anti = add_poly(mul_poly(c12, c34), mul_poly(c34, c12), 1, 1)
    return comm(anti, e)


def W(a, b, c):
    ab = comm(a, b)
    return comm(mul_poly(ab, ab), c)


def trace_cycle(p):
    """Li-Tzameret trace-cycling map [M1 z M2] = z M2 M1 for Z-deg 1, else 0."""
    res = defaultdict(Fraction)
    for m, c in p.items():
        z_pos = [i for i, v in enumerate(m) if v.startswith("z")]
        if len(z_pos) == 1:
            k = z_pos[0]
            new_m = (m[k],) + m[k + 1 :] + m[:k]
            res[new_m] += c
    return {m: c for m, c in res.items() if c != 0}


def T_proj(p):
    """Linear projection T(F) = ([F])^(4)_X."""
    tc = trace_cycle(p)
    return {
        m: c
        for m, c in tc.items()
        if sum(1 for v in m if v.startswith("x")) == 4
    }


def eval_mat(poly, env, dim):
    """Evaluate a non-commutative polynomial on dim x dim rational matrices."""
    total = [[Fraction(0) for _ in range(dim)] for _ in range(dim)]
    for mon, coeff in poly.items():
        cur = [
            [coeff if i == j else Fraction(0) for j in range(dim)]
            for i in range(dim)
        ]
        for v in mon:
            mat = env[v]
            nxt = [[Fraction(0) for _ in range(dim)] for _ in range(dim)]
            for i in range(dim):
                for k in range(dim):
                    if cur[i][k] == 0:
                        continue
                    for j in range(dim):
                        nxt[i][j] += cur[i][k] * mat[k][j]
            cur = nxt
        for i in range(dim):
            for j in range(dim):
                total[i][j] += cur[i][j]
    return total


def is_zero_mat(M):
    return all(entry == 0 for row in M for entry in row)


def main():
    x = [var_poly(f"x{i}") for i in range(1, 7)]
    z = [var_poly(f"z{i}") for i in range(1, 5)]
    x1, x2, x3, x4, x5, x6 = x
    z1, z2, z3, z4 = z

    # 1. Exact polynomial identity W(x1,x2,x3) == 1/2 * H5(x1,x2,x1,x2,x3)
    w_exact = W(x1, x2, x3)
    h5_half = mul_poly(const_poly(Fraction(1, 2)), H5(x1, x2, x1, x2, x3))
    assert w_exact == h5_half, "W != 1/2 H5"

    # 2. S4, W, H5 vanish identically on Mat_2(Q), nonzero on Mat_3(Q)
    rng = random.Random(20261128)
    s4_poly = S4(x1, x2, x3, x4)
    h5_poly = H5(x1, x2, x3, x4, x5)
    for trial in range(10):
        env2 = {
            f"x{i}": [[Fraction(rng.randint(-5, 5)) for _ in range(2)] for _ in range(2)]
            for i in range(1, 6)
        }
        assert is_zero_mat(eval_mat(s4_poly, env2, 2))
        assert is_zero_mat(eval_mat(w_exact, env2, 2))
        assert is_zero_mat(eval_mat(h5_poly, env2, 2))

    env3 = {
        "x1": [[Fraction(1 if (i == 0 and j == 1) else 0) for j in range(3)] for i in range(3)],
        "x2": [[Fraction(1 if (i == 1 and j == 0) else 0) for j in range(3)] for i in range(3)],
        "x3": [[Fraction(1 if (i == 1 and j == 2) else 0) for j in range(3)] for i in range(3)],
        "x4": [[Fraction(1 if (i == 2 and j == 1) else 0) for j in range(3)] for i in range(3)],
        "x5": [[Fraction(1 if (i == 1 and j == 2) else 0) for j in range(3)] for i in range(3)],
    }
    assert not is_zero_mat(eval_mat(s4_poly, env3, 3))
    assert not is_zero_mat(eval_mat(h5_poly, env3, 3))

    # 3. Verify Lemma 1: [H5(..., z1, ...)] == 0 in all 5 slots
    for q in range(5):
        args = [x1, x2, x3, x4]
        args.insert(q, z1)
        assert trace_cycle(H5(*args)) == zero_poly(), f"Lemma 1 failed at slot {q}"

    # 4. Verify Corollary 2: T(u * W(K1, K2, K3) * v) == 0 with constants, linear X/Z, and quadratic noise
    K1 = add_poly(const_poly(3), add_poly(x1, add_poly(mul_poly(const_poly(2), z1), mul_poly(x1, x2))))
    K2 = add_poly(const_poly(-5), add_poly(mul_poly(const_poly(4), x2), add_poly(z2, mul_poly(x3, z1))))
    K3 = add_poly(const_poly(7), add_poly(x3, add_poly(mul_poly(const_poly(-3), z1), mul_poly(x4, x5))))
    u = add_poly(const_poly(2), add_poly(x5, add_poly(z3, mul_poly(x1, z2))))
    v = add_poly(const_poly(-4), add_poly(x4, add_poly(z4, mul_poly(x2, x6))))
    w_ideal_term = mul_poly(u, mul_poly(W(K1, K2, K3), v))
    assert T_proj(w_ideal_term) == zero_poly(), "Corollary 2 failed for W"

    K4 = add_poly(const_poly(1), add_poly(x4, z3))
    K5 = add_poly(const_poly(-2), add_poly(x5, mul_poly(x6, z4)))
    h5_ideal_term = mul_poly(u, mul_poly(H5(K1, K2, K3, K4, K5), v))
    assert T_proj(h5_ideal_term) == zero_poly(), "Corollary 2 failed for H5"

    # 5. Verify Step 3: S4 Case (0,5) Subcases 2a and 2b vanish identically under T_proj
    assert T_proj(S4(mul_poly(x1, z1), x2, x3, x4)) == zero_poly()
    assert T_proj(S4(mul_poly(z1, x1), x2, x3, x4)) == zero_poly()
    assert T_proj(S4(mul_poly(x1, x5), z1, x3, x4)) == zero_poly()

    # Verify T(P_dot) == P_dot for an s-polynomial P_dot = z1*S4(x1,x2,x3,x4) + z2*S4(x2,x3,x4,x5)
    p_dot = add_poly(mul_poly(z1, S4(x1, x2, x3, x4)), mul_poly(z2, S4(x2, x3, x4, x5)))
    assert T_proj(p_dot) == p_dot

    # Verify S4(L1,L2,L3,L4) linear-span & transfer identity sign check:
    # [x1*S4(z1, x2, x3, x4) + S4(z1, x2, x3, x4)*x5] == - z1 * S4(x1 + x5, x2, x3, x4)
    lhs_transfer = T_proj(add_poly(mul_poly(x1, S4(z1, x2, x3, x4)), mul_poly(S4(z1, x2, x3, x4), x5)))
    rhs_transfer = mul_poly(const_poly(-1), mul_poly(z1, S4(add_poly(x1, x5), x2, x3, x4)))
    assert lhs_transfer == rhs_transfer

    # 6. Verify Leron (1973) obstruction: H5 is NOT in the degree-5 span of S4 instances
    # Dimension of multilinear degree-5 polynomials in x1..x5 is 5! = 120.
    # Span of x_k * S4(rest) and S4(rest) * x_k has 10 generators; compute exact rank over Q.
    perms5 = list(itertools.permutations(["x1", "x2", "x3", "x4", "x5"]))
    idx = {p: i for i, p in enumerate(perms5)}
    gens = []
    for k in range(5):
        rest = [x[j] for j in range(5) if j != k]
        s4r = S4(*rest)
        gens.append(mul_poly(x[k], s4r))
        gens.append(mul_poly(s4r, x[k]))

    def to_vec(poly):
        vec = [Fraction(0)] * len(perms5)
        for m, c in poly.items():
            vec[idx[m]] = c
        return vec

    def rref_rank(rows):
        rows = [r[:] for r in rows]
        rank = 0
        ncols = len(rows[0])
        for col in range(ncols):
            piv = None
            for r in range(rank, len(rows)):
                if rows[r][col] != 0:
                    piv = r
                    break
            if piv is None:
                continue
            rows[rank], rows[piv] = rows[piv], rows[rank]
            inv = Fraction(1) / rows[rank][col]
            rows[rank] = [val * inv for val in rows[rank]]
            for r in range(len(rows)):
                if r != rank and rows[r][col] != 0:
                    fac = rows[r][col]
                    rows[r] = [rows[r][c] - fac * rows[rank][c] for c in range(ncols)]
            rank += 1
        return rank

    mat_s4 = [to_vec(g) for g in gens]
    r_s4 = rref_rank(mat_s4)
    r_with_h5 = rref_rank(mat_s4 + [to_vec(h5_poly)])
    assert r_with_h5 == r_s4 + 1, "H5 unexpectedly in multilinear degree-5 ideal of S4!"

    # 7. Verify linear independence of S4(x_j1, x_j2, x_j3, x_j4) for n=5 (C(5,4)=5)
    s4_basis_5 = [
        S4(x[j1], x[j2], x[j3], x[j4])
        for j1, j2, j3, j4 in itertools.combinations(range(5), 4)
    ]
    mons4 = sorted({m for p in s4_basis_5 for m in p})
    m_idx = {m: i for i, m in enumerate(mons4)}
    mat4 = []
    for p in s4_basis_5:
        v = [Fraction(0)] * len(mons4)
        for m, c in p.items():
            v[m_idx[m]] = c
        mat4.append(v)
    assert rref_rank(mat4) == 5

    # 8. Check exact counting lower bound for n=100
    n = 100
    lb_s4 = math.comb(n, 4) * math.log(2) / (5 * math.log(10))
    lb_dre = lb_s4 / 5
    assert lb_dre > 47000

    print(
        f"PASS: W=(1/2)H5 exact, T_proj kills W/H5 & S4-(0,5) terms, "
        f"Leron rank gap {r_s4}->{r_with_h5}, S4 basis rank 5/5, "
        f"n=100 bound Q_Dre >= {lb_dre:.1f}."
    )


if __name__ == "__main__":
    main()
