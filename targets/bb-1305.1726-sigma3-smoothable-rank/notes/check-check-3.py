"""Independent zero-float verifier for targets/bb-1305.1726-sigma3-smoothable-rank/PROOF.md.

Written strictly from primary source (arXiv:1305.1726v2) and PROOF.md definitions
before reading verify.py. Uses only Python stdlib int/Fraction (zero floats, zero /).
"""

from fractions import Fraction
from itertools import combinations_with_replacement
from math import comb


def poly_trim(p: list[Fraction]) -> list[Fraction]:
    i = len(p) - 1
    while i > 0 and p[i] == 0:
        i -= 1
    return p[: i + 1]


def poly_add(a: list[Fraction], b: list[Fraction]) -> list[Fraction]:
    n = max(len(a), len(b))
    out = [Fraction(0)] * n
    for i, c in enumerate(a):
        out[i] += c
    for i, c in enumerate(b):
        out[i] += c
    return poly_trim(out)


def poly_mul(a: list[Fraction], b: list[Fraction]) -> list[Fraction]:
    out = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, ca in enumerate(a):
        if ca == 0:
            continue
        for j, cb in enumerate(b):
            if cb != 0:
                out[i + j] += ca * cb
    return poly_trim(out)


def poly_pow(a: list[Fraction], e: int) -> list[Fraction]:
    res = [Fraction(1)]
    for _ in range(e):
        res = poly_mul(res, a)
    return res


def poly_divmod(a: list[Fraction], b: list[Fraction]) -> tuple[list[Fraction], list[Fraction]]:
    a = poly_trim(list(a))
    b = poly_trim(list(b))
    if len(a) < len(b):
        return [Fraction(0)], a
    db = len(b) - 1
    lead_b = b[-1]
    q = [Fraction(0)] * (len(a) - db)
    rem = list(a)
    for i in range(len(a) - 1, db - 1, -1):
        if rem[i] != 0:
            coef = Fraction(rem[i], lead_b)
            q[i - db] = coef
            for j in range(db + 1):
                rem[i - db + j] -= coef * b[j]
    return poly_trim(q), poly_trim(rem)


def poly_eval_frac(a: list[Fraction], x: Fraction) -> Fraction:
    val = Fraction(0)
    for c in reversed(a):
        val = val * x + c
    return val


def hom_to_vec(poly_u: list[Fraction], deg_d: int) -> list[Fraction]:
    """Convert dehomogenized F(u, 1) (degree <= D) to vector of length D+1."""
    assert len(poly_u) <= deg_d + 1
    return poly_u + [Fraction(0)] * (deg_d + 1 - len(poly_u))


def hom_eval(vec: list[Fraction], s: Fraction, t: Fraction) -> Fraction:
    deg_d = len(vec) - 1
    acc = Fraction(0)
    for e, c in enumerate(vec):
        if c != 0:
            acc += c * (s ** e) * (t ** (deg_d - e))
    return acc


def hom_mul(a: list[Fraction], b: list[Fraction]) -> list[Fraction]:
    out = [Fraction(0)] * (len(a) + len(b) - 1)
    for i, ca in enumerate(a):
        if ca == 0:
            continue
        for j, cb in enumerate(b):
            if cb != 0:
                out[i + j] += ca * cb
    return out


def hom_pow(a: list[Fraction], e: int) -> list[Fraction]:
    res = [Fraction(1)]
    for _ in range(e):
        res = hom_mul(res, a)
    return res


def phi_vec(j: int, deg_d: int) -> list[Fraction]:
    """Row vector of Phi_j on basis S^e T^{D-e}, e = 0..D."""
    row = [Fraction(0)] * (deg_d + 1)
    for e in range(j, deg_d + 1):
        c = comb(e, j)
        term = Fraction(0)
        if e == j:
            term += Fraction(1)          # a = 0: u^e
        term += Fraction(c)              # a = 1: (1+u)^e
        term += Fraction(c) * (Fraction(-1) ** (e - j))  # a = -1: (-1+u)^e
        row[e] = term
    return row


def dot(u: list[Fraction], v: list[Fraction]) -> Fraction:
    acc = Fraction(0)
    for a, b in zip(u, v):
        acc += a * b
    return acc


def rref(rows: list[list[Fraction]]) -> tuple[list[list[Fraction]], list[int]]:
    if not rows:
        return [], []
    m = len(rows)
    n = len(rows[0])
    mat = [list(r) for r in rows]
    pivs: list[int] = []
    r = 0
    for c in range(n):
        piv = None
        for i in range(r, m):
            if mat[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        mat[r], mat[piv] = mat[piv], mat[r]
        pv = mat[r][c]
        mat[r] = [Fraction(x, pv) for x in mat[r]]
        for i in range(m):
            if i != r and mat[i][c] != 0:
                fac = mat[i][c]
                mat[i] = [mat[i][k] - fac * mat[r][k] for k in range(n)]
        pivs.append(c)
        r += 1
        if r == m:
            break
    return mat, pivs


def nullspace_basis(rows: list[list[Fraction]], n: int) -> list[list[Fraction]]:
    mat, pivs = rref(rows)
    pset = set(pivs)
    free_cols = [c for c in range(n) if c not in pset]
    basis = []
    for fc in free_cols:
        vec = [Fraction(0)] * n
        vec[fc] = Fraction(1)
        for row_idx, pc in enumerate(pivs):
            vec[pc] = -mat[row_idx][fc]
        basis.append(vec)
    return basis


def verify_m(m: int):
    deg_d = 4 * m + 2
    dim_u = deg_d + 1
    phis = [phi_vec(j, deg_d) for j in range(deg_d + 1)]

    # --- Step 1: F_i = S^i (S^2 - T^2)^{m+1} T^{2m - i}, i = 0..m ---
    s2_minus_t2 = [Fraction(-1), Fraction(0), Fraction(1)]  # -T^2 + S^2
    base_pow = hom_pow(s2_minus_t2, m + 1)
    f_list = []
    for i in range(m + 1):
        si = [Fraction(0)] * i + [Fraction(1)]
        ti = [Fraction(1)] + [Fraction(0)] * (2 * m - i)
        fi = hom_mul(hom_mul(si, base_pow), ti)
        assert len(fi) == dim_u
        f_list.append(fi)

    mat = [[dot(phis[j], f_list[i]) for i in range(m + 1)] for j in range(m + 1)]
    diag_val = Fraction(-1) ** (m + 1)
    for j in range(m + 1):
        for i in range(m + 1):
            if j < i:
                assert mat[j][i] == 0, f"m={m}, mat[{j}][{i}]={mat[j][i]} != 0"
            elif j == i:
                assert mat[j][i] == diag_val, f"m={m}, diag[{j}]={mat[j][i]}"
    # Confirm specifically lower-triangular (and NOT upper-triangular when m >= 1)!
    # Check if mat[1][0] != 0: Phi_1(F_0) = [u^1]((u^2-1)^{m+1}) = 0 actually!
    # Check mat[2][0]: Phi_2(F_0) = [u^2]((u^2-1)^{m+1}) = (m+1)*(-1)^m != 0 for m >= 2!
    if m >= 2:
        assert mat[2][0] != 0, "expected strictly lower-triangular entry != 0"

    _, pivs_phi = rref(phis[: m + 1])
    assert len(pivs_phi) == m + 1

    # Build basis of W = cap_{j=0}^{m-1} ker(Phi_j)
    w_basis = nullspace_basis(phis[:m], dim_u)
    assert len(w_basis) == 3 * m + 3
    for wv in w_basis:
        for j in range(m):
            assert dot(phis[j], wv) == 0
    # Phi_m|_W != 0
    assert any(dot(phis[m], wv) != 0 for wv in w_basis)

    # --- Step 2: Surjectivity of Theta & rho_Z for diverse length-2 divisors Z ---
    pts = [Fraction(0), Fraction(1), Fraction(-1), Fraction(2), Fraction(-2), Fraction(3), Fraction(1, 2)]
    lin_factors = [[-a, Fraction(1)] for a in pts] + [[Fraction(1), Fraction(0)]]  # S - aT, and T
    quad_zs = []
    # Reduced pairs + double points
    for i in range(len(lin_factors)):
        for j in range(i, len(lin_factors)):
            quad_zs.append(hom_mul(lin_factors[i], lin_factors[j]))
    # Irreducible quadratics over Q
    quad_zs.extend([
        [Fraction(1), Fraction(0), Fraction(1)],   # S^2 + T^2
        [Fraction(-2), Fraction(0), Fraction(1)],  # S^2 - 2T^2
        [Fraction(1), Fraction(1), Fraction(1)],   # S^2 + ST + T^2
    ])

    for qz in quad_zs:
        assert len(qz) == 3
        # Test explicit witness F from L67 for each r in 0..m-1
        supp_bad = [a for a in (Fraction(0), Fraction(1), Fraction(-1)) if hom_eval(qz, a, Fraction(1)) == 0]
        avail = [a for a in (Fraction(0), Fraction(1), Fraction(-1)) if a not in supp_bad]
        assert len(avail) >= 1
        a0 = avail[0]
        others = [x for x in (Fraction(0), Fraction(1), Fraction(-1)) if x != a0]
        b0, c0 = others[0], others[1]
        for r in range(m):
            f_wit = qz
            f_wit = hom_mul(f_wit, hom_pow([-b0, Fraction(1)], m))
            f_wit = hom_mul(f_wit, hom_pow([-c0, Fraction(1)], m))
            f_wit = hom_mul(f_wit, hom_pow([-a0, Fraction(1)], r))
            f_wit = hom_mul(f_wit, [Fraction(1)] + [Fraction(0)] * (2 * m - r))
            assert len(f_wit) == dim_u
            for j in range(r):
                assert dot(phis[j], f_wit) == 0
            expected_pr = hom_eval(qz, a0, Fraction(1)) * ((a0 - b0) ** m) * ((a0 - c0) ** m)
            assert expected_pr != 0
            assert dot(phis[r], f_wit) == expected_pr

        # Directly check Theta is surjective: rank(Q_Z * k[S,T]_{D-2} union ...):
        # Easier: kernel of r_Z on W has codimension 2 iff dim(W cap Q_Z*U_{D-2}) == dim(W) - 2.
        # Compute W cap Q_Z*U_{D-2} by checking rows of [Phi_0..Phi_{m-1}] on Q_Z*U_{D-2}!
        q_basis = []
        for e in range(deg_d - 1):
            mon = [Fraction(0)] * e + [Fraction(1)] + [Fraction(0)] * (deg_d - 2 - e)
            q_basis.append(hom_mul(qz, mon))
        assert len(q_basis) == deg_d - 1
        mat_q = [[dot(phis[j], qb) for qb in q_basis] for j in range(m)]
        _, pivs_q = rref(mat_q)
        assert len(pivs_q) == m, f"m={m}, Theta not surjective for qz={qz}"

    # --- Step 3: exact curve identity gamma(s) ---
    for s in (Fraction(1), Fraction(2), Fraction(-1), Fraction(1, 2), Fraction(-1, 3)):
        sm = s ** m
        nonzero = False
        for wv in w_basis:
            lhs = hom_eval(wv, s, Fraction(1)) + hom_eval(wv, 1 + s, Fraction(1)) + hom_eval(wv, -1 + s, Fraction(1))
            rhs = Fraction(0)
            for j in range(m, deg_d + 1):
                rhs += (s ** (j - m)) * dot(phis[j], wv)
            assert lhs == sm * rhs
            if rhs != 0:
                nonzero = True
        assert nonzero, f"gamma({s}) unexpectedly 0 for m={m}"

    # --- Step 4: witness F for every length-r divisor Q (1 <= r <= m) ---
    # Include S, S-T, S+T, S-2T, T (degree 1) and S^2+T^2 (degree 2)
    deg1_pool = [
        [Fraction(0), Fraction(1)],      # S
        [Fraction(-1), Fraction(1)],     # S - T
        [Fraction(1), Fraction(1)],      # S + T
        [Fraction(-2), Fraction(1)],     # S - 2T
        [Fraction(1), Fraction(0)],      # T
    ]
    sample_qs = []
    if m <= 3:
        for r in range(1, m + 1):
            for combo in combinations_with_replacement(deg1_pool, r):
                q = [Fraction(1)]
                for fac in combo:
                    q = hom_mul(q, fac)
                sample_qs.append((r, q))
    else:
        # Representative extreme & mixed cases for m = 4..8
        for r in (1, m // 2, m - 1, m):
            # S^r, T^r, (S-T)^r, (S+T)^r, S^{r-1}(S-T), S^{k}(S-T)^{r-k}, T(S^2+T^2)...
            sample_qs.append((r, hom_pow([Fraction(0), Fraction(1)], r)))
            sample_qs.append((r, hom_pow([Fraction(1), Fraction(0)], r)))
            sample_qs.append((r, hom_pow([Fraction(-1), Fraction(1)], r)))
            sample_qs.append((r, hom_pow([Fraction(1), Fraction(1)], r)))
            sample_qs.append((r, hom_mul(hom_pow([Fraction(0), Fraction(1)], r - 1), [Fraction(-1), Fraction(1)])))
            sample_qs.append((r, hom_mul(hom_pow([Fraction(-1), Fraction(1)], r - 1), [Fraction(1), Fraction(0)])))
            sample_qs.append((r, hom_mul(hom_pow([Fraction(-2), Fraction(1)], r), [Fraction(1)])))
    # Add irreducible quadratic factors if m >= 2
    if m >= 2:
        sample_qs.append((2, [Fraction(1), Fraction(0), Fraction(1)]))  # S^2 + T^2
        if m >= 3:
            sample_qs.append((3, hom_mul([Fraction(0), Fraction(1)], [Fraction(1), Fraction(0), Fraction(1)])))
            sample_qs.append((3, hom_mul([Fraction(1), Fraction(0)], [Fraction(1), Fraction(1), Fraction(1)])))

    for r, q in sample_qs:
        assert len(q) == r + 1
        # Compute k0 = max i such that S^i | q
        k0 = 0
        while k0 < len(q) and q[k0] == 0:
            k0 += 1
        assert 0 <= k0 <= r <= m
        q_tilde = q[k0:]
        assert q_tilde[0] != 0
        f = hom_mul(q, [Fraction(0)] * (m - k0) + [Fraction(1)])
        f = hom_mul(f, base_pow)
        f = hom_mul(f, [Fraction(1)] + [Fraction(0)] * (m - r + k0))
        assert len(f) == dim_u
        # Check exact divisibility Q | F
        _, rem = poly_divmod(poly_trim(f), poly_trim(q))
        assert rem == [Fraction(0)]
        # Check F in W and Phi_m(F) != 0
        for j in range(m):
            assert dot(phis[j], f) == 0
        assert dot(phis[m], f) == diag_val * q_tilde[0] and dot(phis[m], f) != 0

    # --- Step 5: Q_0 = S^{m+1}(S^2-T^2)^{m+1} contains p ---
    q0 = hom_mul([Fraction(0)] * (m + 1) + [Fraction(1)], base_pow)
    assert len(q0) == 3 * m + 4
    rem_deg = deg_d - (3 * m + 3)
    assert rem_deg == m - 1 >= 0
    for e in range(rem_deg + 1):
        mon = [Fraction(0)] * e + [Fraction(1)] + [Fraction(0)] * (rem_deg - e)
        f0 = hom_mul(q0, mon)
        assert len(f0) == dim_u
        assert dot(phis[m], f0) == 0

    # Bonus diagnostic: check if Q_1 = S^{m+1}(S^2-T^2)^m (len 3m+1) or S^m(S^2-T^2)^m (len 3m) contains p
    q_diag_3m1 = hom_mul([Fraction(0)] * (m + 1) + [Fraction(1)], hom_pow(s2_minus_t2, m))
    r_deg = deg_d - (3 * m + 1)
    q1_basis = [hom_mul(q_diag_3m1, [Fraction(0)] * e + [Fraction(1)] + [Fraction(0)] * (r_deg - e)) for e in range(r_deg + 1)]
    # Check if Phi_m is in span(Phi_0..Phi_{m-1}) on q1_basis
    rows_q1 = [[dot(phis[j], fb) for fb in q1_basis] for j in range(m)]
    rows_q1_ext = rows_q1 + [[dot(phis[m], fb) for fb in q1_basis]]
    _, p1 = rref(rows_q1)
    _, p2 = rref(rows_q1_ext)
    in_3m1 = (len(p1) == len(p2))

    print(
        f"  m={m}: D={deg_d}, dimW={len(w_basis)}, step1=LOWER-TRI PASS, "
        f"step2({len(quad_zs)} Zs)=PASS, step3=PASS, step4({len(sample_qs)} Qs)=PASS, "
        f"step5(3m+3)=PASS [p in <Q(3m+1)>? {in_3m1}]"
    )


def main():
    for m in range(1, 7):
        verify_m(m)
    print("CHECK-3 ALL CHECKS PASSED")


if __name__ == "__main__":
    main()
