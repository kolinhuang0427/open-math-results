"""Exact-arithmetic verification for Margulies & Morton (arXiv:1311.4066v1) §6 Open Question 1."""

from itertools import combinations
import sympy as sp


def pfaffian_exact(M: sp.Matrix) -> sp.Expr:
    """Exact recursive Laplace expansion of the Pfaffian of a skew-symmetric matrix."""
    n = M.rows
    assert M.cols == n
    if n == 0:
        return sp.Integer(1)
    if n % 2 == 1:
        return sp.Integer(0)
    if n == 2:
        return M[0, 1]
    total = sp.Integer(0)
    for j in range(1, n):
        entry = M[0, j]
        if entry == 0:
            continue
        indices = [k for k in range(1, n) if k != j]
        sub = M.extract(indices, indices)
        sign = sp.Integer(1) if (j - 1) % 2 == 0 else sp.Integer(-1)
        total += sign * entry * pfaffian_exact(sub)
    return sp.expand(total)


def sPf_vec(Xi: sp.Matrix) -> list[sp.Expr]:
    """Return length-2^n vector of sPf(Xi) in bitstring order 0..2^n-1 (MSB=wire 1)."""
    n = Xi.rows
    vec = []
    for mask in range(1 << n):
        I = [i for i in range(n) if (mask >> (n - 1 - i)) & 1]
        sub = Xi.extract(I, I)
        vec.append(pfaffian_exact(sub))
    return vec


def sPf_star_vec(Theta: sp.Matrix) -> list[sp.Expr]:
    """Return length-2^n vector of sPf*(Theta) in bitstring order 0..2^n-1."""
    n = Theta.rows
    vec = []
    for mask in range(1 << n):
        Jc = [i for i in range(n) if not ((mask >> (n - 1 - i)) & 1)]
        sub = Theta.extract(Jc, Jc)
        vec.append(pfaffian_exact(sub))
    return vec


def apply_gate_cob(mats: list[sp.Matrix], vec: list[sp.Expr]) -> list[sp.Expr]:
    """Apply (A_1 otimes ... otimes A_n) to a gate coordinate vector per Eq. (eq_g_cob)."""
    n = len(mats)
    out = [sp.Integer(0)] * (1 << n)
    for out_mask in range(1 << n):
        total = sp.Integer(0)
        for in_mask in range(1 << n):
            coeff = vec[in_mask]
            if coeff == 0:
                continue
            prod = coeff
            for i in range(n):
                r = (out_mask >> (n - 1 - i)) & 1
                c = (in_mask >> (n - 1 - i)) & 1
                prod *= mats[i][r, c]
            total += prod
        out[out_mask] = sp.expand(total)
    return out


def apply_cogate_cob(B_mats: list[sp.Matrix], vec: list[sp.Expr]) -> list[sp.Expr]:
    """
    Apply (B_1^{-1} otimes ... otimes B_n^{-1}) to a cogate coordinate vector
    using exact dual action from 1311.4066 L374-380:
      B^{-1}<0| = det(B)^{-1} (b11 <0| - b01 <1|)
      B^{-1}<1| = det(B)^{-1} (-b10 <0| + b00 <1|),
    i.e., matrix (B^{-1})^T acting on the bra coordinate vector.
    """
    dual_mats = [(B.inv()).T for B in B_mats]
    return apply_gate_cob(dual_mats, vec)


def check_symbolic_duality() -> None:
    X = sp.Matrix([[0, 1], [1, 0]])
    T = sp.Matrix([[0, -1], [1, 0]])
    assert sp.det(T) == 1

    # 1. Symbolic check of X^{\otimes n} sPf(Xi) == sPf*(Xi) and T^{\otimes n} sPf(Xi) == sPf*(Xi)
    #    for all n = 1, 2, 3, 4, 5, 6 (odd and even!)
    for n in range(1, 7):
        Xi = sp.zeros(n, n)
        for i in range(n):
            for j in range(i + 1, n):
                s = sp.Symbol(f"xi_{i+1}{j+1}")
                Xi[i, j] = s
                Xi[j, i] = -s
        spf = sPf_vec(Xi)
        spf_star = sPf_star_vec(Xi)
        x_spf = apply_gate_cob([X] * n, spf)
        t_spf = apply_gate_cob([T] * n, spf)
        for idx in range(1 << n):
            assert sp.expand(x_spf[idx] - spf_star[idx]) == 0, f"X failed at n={n}, idx={idx}"
            assert sp.expand(t_spf[idx] - spf_star[idx]) == 0, f"T failed at n={n}, idx={idx}"

    # 2. Symbolic check of heterogeneous gate <-> cogate equivalence for n = 1, 2, 3
    for n in range(1, 4):
        Xi = sp.zeros(n, n)
        for i in range(n):
            for j in range(i + 1, n):
                s = sp.Symbol(f"xi_{i+1}{j+1}")
                Xi[i, j] = s
                Xi[j, i] = -s
        alpha = sp.Symbol("alpha")
        A_mats = []
        for k in range(n):
            a00, a01, a10, a11 = sp.symbols(f"a{k}_00 a{k}_01 a{k}_10 a{k}_11")
            A_mats.append(sp.Matrix([[a00, a01], [a10, a11]]))
        # G = (A_1^{-1} otimes ... otimes A_n^{-1}) (alpha * sPf(Xi))
        spf_scaled = [alpha * c for c in sPf_vec(Xi)]
        G = apply_gate_cob([A.inv() for A in A_mats], spf_scaled)
        # Check forward gate action recovers alpha * sPf(Xi)
        G_prime = apply_gate_cob(A_mats, G)
        for idx in range(1 << n):
            assert sp.simplify(G_prime[idx] - spf_scaled[idx]) == 0

        # Corresponding cogate C has identical coordinate vector G in bra basis
        for P in (X, T):
            B_mats = [P * (A.inv()).T for A in A_mats]
            C_prime = apply_cogate_cob(B_mats, G)
            expected = [alpha * c for c in sPf_star_vec(Xi)]
            for idx in range(1 << n):
                assert sp.simplify(C_prime[idx] - expected[idx]) == 0

    # 3. Exact rational non-symmetric test for n = 5 (odd) and n = 6 (even)
    for n in (5, 6):
        Xi = sp.zeros(n, n)
        val = 1
        for i in range(n):
            for j in range(i + 1, n):
                Xi[i, j] = sp.Rational(val, i + j + 1)
                Xi[j, i] = -Xi[i, j]
                val += 1
        alpha = sp.Rational(7, 3)
        A_mats = [
            sp.Matrix([[sp.Rational(k + 2, 1), sp.Rational(1, k + 2)],
                       [sp.Rational(-1, k + 3), sp.Rational(k + 3, 2)]])
            for k in range(n)
        ]
        for A in A_mats:
            assert sp.det(A) != 0
        spf_scaled = [alpha * c for c in sPf_vec(Xi)]
        G = apply_gate_cob([A.inv() for A in A_mats], spf_scaled)
        for P in (X, T):
            B_mats = [P * (A.inv()).T for A in A_mats]
            C_prime = apply_cogate_cob(B_mats, G)
            expected = [alpha * c for c in sPf_star_vec(Xi)]
            assert C_prime == expected


def check_asymmetric_3arity_example() -> None:
    """
    Check the motivating 3-arity example from 1311.4066 L1508 & L1563:
      G = |010> + |001> + |110> + |101> + |011> + |111>
    1. Solve (A otimes B otimes C) G = alpha sPf(Xi) explicitly.
    2. Prove (A^{-1} otimes B^{-1} otimes C_tilde^{-1}) C_gate = beta sPf*(Theta) has NO invertible solution C_tilde.
    3. Verify B_1 = T (A^{-1})^T, B_2 = T (B^{-1})^T, B_3 = T (C^{-1})^T makes C_gate Pfaffian!
    """
    X = sp.Matrix([[0, 1], [1, 0]])
    T = sp.Matrix([[0, -1], [1, 0]])
    A = sp.Matrix([[1, 1], [1, -1]])
    B = sp.Matrix([[1, -1], [sp.Rational(1, 2), sp.Rational(1, 2)]])

    # Verify thm_bt_pair_hom relation: (B^{-1})^T = diag(1/2, 1) * X * A
    assert (B.inv()).T == sp.diag(sp.Rational(1, 2), 1) * X * A

    # G = |010> + |001> + |110> + |101> + |011> + |111>
    # Bitstring indices (MSB = wire 1):
    # 000(0):0, 001(1):1, 010(2):1, 011(3):1, 100(4):0, 101(5):1, 110(6):1, 111(7):1
    G = [sp.Integer(0), sp.Integer(1), sp.Integer(1), sp.Integer(1),
         sp.Integer(0), sp.Integer(1), sp.Integer(1), sp.Integer(1)]

    c00, c01, c10, c11 = sp.symbols("c00 c01 c10 c11")
    C_sym = sp.Matrix([[c00, c01], [c10, c11]])

    # 1. Solve odd-weight entries of (A otimes B otimes C_sym) G == 0
    Gp = apply_gate_cob([A, B, C_sym], G)
    odd_indices = [m for m in range(8) if m.bit_count() % 2 == 1]
    odd_eqs = [Gp[m] for m in odd_indices]
    # Note: for n=3, ANY vector supported only on even weights with nonzero 000-entry is alpha * sPf(Xi)
    # Solve odd_eqs + [Gp[0] - 1]
    sol = sp.solve(odd_eqs + [Gp[0] - 1], [c00, c01, c10, c11], dict=True)
    assert len(sol) >= 1
    # Check an explicit invertible solution
    C_num = sp.Matrix([[sp.Rational(1, 2), sp.Rational(1, 2)],
                       [sp.Rational(1, 2), sp.Rational(-1, 2)]])
    # Let's check if C_sym = sol[0] gives an invertible C; if parameterized, pick free var = 1
    s0 = sol[0]
    free_syms = list({sym for expr in s0.values() for sym in expr.free_symbols})
    sub_map = {sym: sp.Integer(1) for sym in free_syms}
    C_sol = C_sym.subs(s0).subs(sub_map)
    assert sp.det(C_sol) != 0

    Gp_sol = apply_gate_cob([A, B, C_sol], G)
    assert Gp_sol[0] == 1
    for m in odd_indices:
        assert Gp_sol[m] == 0
    Xi_sol = sp.Matrix([
        [0, Gp_sol[0b110], Gp_sol[0b101]],
        [-Gp_sol[0b110], 0, Gp_sol[0b011]],
        [-Gp_sol[0b101], -Gp_sol[0b011], 0],
    ])
    assert Gp_sol == sPf_vec(Xi_sol)

    # 2. Prove C_gate = G (as bra) has NO invertible C_tilde under (A^{-1} otimes B^{-1} otimes C_tilde^{-1})
    # Recall cogate action is (M^{-1})^T, so M_1 = (A^{-1})^T, M_2 = (B^{-1})^T, M_3 = (C_tilde^{-1})^T
    d00, d01, d10, d11 = sp.symbols("d00 d01 d10 d11")
    D_sym = sp.Matrix([[d00, d01], [d10, d11]])  # stands for (C_tilde^{-1})^T
    Cp_sym = apply_gate_cob([(A.inv()).T, (B.inv()).T, D_sym], G)
    # In sPf*(Theta), even Hamming weight entries (0, 3, 5, 6) are 0!
    even_indices = [m for m in range(8) if m.bit_count() % 2 == 0]
    even_eqs = [Cp_sym[m] for m in even_indices]
    det_D, det_D_inv, beta_inv = sp.symbols("det_D det_D_inv beta_inv")
    gb = sp.groebner(
        even_eqs + [
            d00 * d11 - d01 * d10 - det_D,
            det_D * det_D_inv - 1,
            Cp_sym[7] * beta_inv - 1,
        ],
        d00, d01, d10, d11, det_D, det_D_inv, beta_inv,
        order="grevlex",
    )
    assert list(gb) == [1], f"Expected inconsistent ideal [1], got {list(gb)}"

    # 3. Verify unrestricted heterogeneous basis B_i = T (A_i^{-1})^T and B_i = X (A_i^{-1})^T work!
    for P in (X, T):
        B1 = P * (A.inv()).T
        B2 = P * (B.inv()).T
        B3 = P * (C_sol.inv()).T
        assert sp.det(B1) != 0 and sp.det(B2) != 0 and sp.det(B3) != 0
        C_out = apply_cogate_cob([B1, B2, B3], G)
        assert C_out == sPf_star_vec(Xi_sol)


if __name__ == "__main__":
    check_symbolic_duality()
    check_asymmetric_3arity_example()
    print("PASS")
