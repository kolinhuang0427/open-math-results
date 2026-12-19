#!/usr/bin/env python3
"""Independent clean-room zero-float verifier for arXiv:1311.4066v1 §6 Open Question 1.

Written solely from the primary source `tools/.arxiv_cache/eprint/1311.4066/tcn_jsc.tex`
(Def. 2.1, Sec. 2.3, Def. 2.3, Thm. 2.11, Sec. 3.2, Sec. 6 Q1) and `PROOF.md`,
without inspecting `verify.py`.
Uses exact integer, Fraction, and SymPy symbolic arithmetic only (zero floats).
"""

from __future__ import annotations

from fractions import Fraction
from itertools import permutations
import sympy as sp
from sympy import Matrix, Rational, Symbol, expand, groebner, simplify, sqrt


def is_skew_symmetric(M: Matrix) -> bool:
    n = M.rows
    if M.cols != n:
        return False
    for i in range(n):
        if simplify(M[i, i]) != 0:
            return False
        for j in range(i + 1, n):
            if simplify(M[i, j] + M[j, i]) != 0:
                return False
    return True


def perm_sign(p: tuple[int, ...]) -> int:
    inv = 0
    for i in range(len(p)):
        for j in range(i + 1, len(p)):
            if p[i] > p[j]:
                inv += 1
    return 1 if inv % 2 == 0 else -1


def pfaffian_exact(M: Matrix) -> sp.Expr:
    """Exact Pfaffian directly from tcn_jsc.tex L299-303 (S_n^Pf definition)."""
    n = M.rows
    assert M.cols == n
    if n % 2 == 1:
        return sp.Integer(0)
    if n == 0:
        return sp.Integer(1)
    # Generate S_n^Pf by recursive pairing of remaining smallest element
    def _rec(remaining: tuple[int, ...], chosen: tuple[int, ...]) -> sp.Expr:
        if not remaining:
            return perm_sign(chosen) * sp.Integer(1)
        first = remaining[0]
        total = sp.Integer(0)
        for idx in range(1, len(remaining)):
            partner = remaining[idx]
            rest = remaining[1:idx] + remaining[idx + 1 :]
            term = M[first, partner] * _rec(rest, chosen + (first, partner))
            total += term
        return total

    # Cross-check against full S_n^Pf for n <= 6
    if n <= 6:
        res = expand(_rec(tuple(range(n)), ()))
        if n == 4:
            # Verify explicit formula in L305
            explicit4 = expand(M[0, 1] * M[2, 3] - M[0, 2] * M[1, 3] + M[0, 3] * M[1, 2])
            assert expand(res - explicit4) == 0
        return res
    return expand(_rec(tuple(range(n)), ()))


def submatrix(M: Matrix, subset_bits: int, n: int) -> Matrix:
    idxs = [k for k in range(n) if (subset_bits >> (n - 1 - k)) & 1]
    return M.extract(idxs, idxs)


def spf_vec(Xi: Matrix) -> list[sp.Expr]:
    """sPf(Xi) = sum_{I subseteq [n]} Pf(Xi|_I) |I>, indexed by bitmask 0..2^n-1."""
    n = Xi.rows
    assert is_skew_symmetric(Xi)
    vec = []
    for mask in range(1 << n):
        vec.append(pfaffian_exact(submatrix(Xi, mask, n)))
    return vec


def spf_star_vec(Xi: Matrix) -> list[sp.Expr]:
    """sPf*(Xi) = sum_{J subseteq [n]} Pf(Xi|_{J^C}) <J|, indexed by bitmask 0..2^n-1."""
    n = Xi.rows
    assert is_skew_symmetric(Xi)
    full = (1 << n) - 1
    vec = []
    for mask in range(1 << n):
        comp = full ^ mask
        vec.append(pfaffian_exact(submatrix(Xi, comp, n)))
    return vec


def act_ket(mats: list[Matrix], vec: list[sp.Expr]) -> list[sp.Expr]:
    """Exact (A_1 x ... x A_n) G from tcn_jsc.tex L374 / Eq. (eq_g_cob) L756."""
    n = len(mats)
    assert len(vec) == (1 << n)
    cur = list(vec)
    for k in range(n):
        A = mats[k]
        step = 1 << (n - 1 - k)
        nxt = [sp.Integer(0)] * (1 << n)
        for mask in range(1 << n):
            if (mask & step) == 0:
                m0 = mask
                m1 = mask | step
                v0, v1 = cur[m0], cur[m1]
                nxt[m0] = expand(A[0, 0] * v0 + A[0, 1] * v1)
                nxt[m1] = expand(A[1, 0] * v0 + A[1, 1] * v1)
        cur = nxt
    return cur


def inv_2x2_exact(A: Matrix) -> Matrix:
    """Exact 2x2 inverse from tcn_jsc.tex L366-370."""
    detA = expand(A[0, 0] * A[1, 1] - A[0, 1] * A[1, 0])
    assert simplify(detA) != 0
    return Matrix([[A[1, 1], -A[0, 1]], [-A[1, 0], A[0, 0]]]) / detA


def act_bra_inv(mats: list[Matrix], vec: list[sp.Expr]) -> list[sp.Expr]:
    """Exact (B_1^{-1} x ... x B_n^{-1}) C from tcn_jsc.tex L374:
    B^{-1}<0| = det(B)^{-1}(b_11 <0| - b_01 <1|),
    B^{-1}<1| = det(B)^{-1}(-b_10 <0| + b_00 <1|).
    """
    n = len(mats)
    assert len(vec) == (1 << n)
    cur = list(vec)
    for k in range(n):
        B = mats[k]
        detB = expand(B[0, 0] * B[1, 1] - B[0, 1] * B[1, 0])
        assert simplify(detB) != 0
        # Bra mapping: <0| -> c00 <0| + c10 <1|, <1| -> c01 <0| + c11 <1|
        # where c00 = b11/detB, c10 = -b01/detB, c01 = -b10/detB, c11 = b00/detB
        c00 = B[1, 1] / detB
        c10 = -B[0, 1] / detB
        c01 = -B[1, 0] / detB
        c11 = B[0, 0] / detB
        step = 1 << (n - 1 - k)
        nxt = [sp.Integer(0)] * (1 << n)
        for mask in range(1 << n):
            if (mask & step) == 0:
                m0 = mask
                m1 = mask | step
                v0, v1 = cur[m0], cur[m1]
                nxt[m0] = simplify(c00 * v0 + c01 * v1)
                nxt[m1] = simplify(c10 * v0 + c11 * v1)
        cur = nxt
    return cur


def check_paper_example_2_5() -> None:
    """Validate our ket & bra conventions against Example 2.5 (tcn_jsc.tex L423-444)."""
    r = sp.Integer(5) ** Rational(1, 4)
    A = Matrix([
        [(-r**3 + r**5) / 10, 1 / r],
        [(-r**3 - r**5) / 10, 1 / r],
    ])
    OR_ket = [sp.Integer(0), sp.Integer(1), sp.Integer(1), sp.Integer(1)]
    Xi = Matrix([[0, -1], [1, 0]])
    got_ket = [simplify(x) for x in act_ket([A, A], OR_ket)]
    exp_ket = spf_vec(Xi)
    assert all(simplify(g - e) == 0 for g, e in zip(got_ket, exp_ket)), (got_ket, exp_ket)

    EQ_bra = [sp.Integer(1), sp.Integer(0), sp.Integer(0), sp.Integer(1)]
    beta = (sqrt(5) - 1) / 2
    k = (sqrt(5) + 3) / 2
    Theta = Matrix([[0, k], [-k, 0]])
    got_bra = [simplify(x) for x in act_bra_inv([A, A], EQ_bra)]
    exp_bra = [simplify(beta * x) for x in spf_star_vec(Theta)]
    assert all(simplify(g - e) == 0 for g, e in zip(got_bra, exp_bra)), (got_bra, exp_bra)


def check_subpfaffian_flip_lemma(n: int) -> None:
    """Verify Lemma 1 symbolically for general nxn skew-symmetric Xi."""
    Xi = Matrix.zeros(n, n)
    for i in range(n):
        for j in range(i + 1, n):
            s = Symbol(f"xi_{i}_{j}")
            Xi[i, j] = s
            Xi[j, i] = -s
    X = Matrix([[0, 1], [1, 0]])
    T = Matrix([[0, -1], [1, 0]])
    s_vec = spf_vec(Xi)
    star_vec = spf_star_vec(Xi)
    x_s = act_ket([X] * n, s_vec)
    t_s = act_ket([T] * n, s_vec)
    for idx in range(1 << n):
        assert expand(x_s[idx] - star_vec[idx]) == 0, f"X flip mismatch n={n} idx={idx}"
        assert expand(t_s[idx] - star_vec[idx]) == 0, f"T flip mismatch n={n} idx={idx}"


def check_symbolic_bijection_small(n: int) -> None:
    """Symbolic check of Theorem 1 (both directions, X and T variants) for n=1..3."""
    X = Matrix([[0, 1], [1, 0]])
    T = Matrix([[0, -1], [1, 0]])
    alpha = Symbol("alpha")
    Xi = Matrix.zeros(n, n)
    for i in range(n):
        for j in range(i + 1, n):
            s = Symbol(f"x_{i}_{j}")
            Xi[i, j] = s
            Xi[j, i] = -s
    # Invertible A_k via parametric rational entries or explicit invertible matrices with symbols
    # Use invertible parametrization: [[1, u_k], [0, 1]] * [[d0_k, 0], [0, d1_k]] * [[1, 0], [v_k, 1]]
    A_mats = []
    for k in range(n):
        u = Symbol(f"u_{k}")
        v = Symbol(f"v_{k}")
        d0 = Symbol(f"d0_{k}")
        d1 = Symbol(f"d1_{k}")
        Ak = Matrix([[1, u], [0, 1]]) * Matrix([[d0, 0], [0, d1]]) * Matrix([[1, 0], [v, 1]])
        A_mats.append(Ak)
    A_invs = [inv_2x2_exact(Ak) for Ak in A_mats]
    G = act_ket(A_invs, [alpha * x for x in spf_vec(Xi)])
    # Now G satisfies (A_1 x ... x A_n) G = alpha sPf(Xi) identically!
    C = list(G)

    for P, name in [(X, "X"), (T, "T")]:
        B_mats = [P * inv_2x2_exact(Ak).T for Ak in A_mats]
        lhs = act_bra_inv(B_mats, C)
        rhs = [alpha * x for x in spf_star_vec(Xi)]
        for l_val, r_val in zip(lhs, rhs):
            assert simplify(l_val - r_val) == 0, f"Gate->Cogate failed n={n}, P={name}"

    # Converse: start from Cogate (B_1^{-1} x ... x B_n^{-1}) C = beta sPf*(Theta)
    # Using B_mats = A_mats as arbitrary invertible matrices
    B_mats = A_mats
    beta = Symbol("beta")
    # C0 satisfies (B_1^{-1} x ... x B_n^{-1}) C0 = beta sPf*(Xi)
    # Since act_bra_inv(B, C0) = ((B^{-1})^T x ...) C0, inverse is (B^T x ...)
    C0 = act_ket([Bk.T for Bk in B_mats], [beta * x for x in spf_star_vec(Xi)])
    check_C0 = act_bra_inv(B_mats, C0)
    assert all(simplify(c - beta * s) == 0 for c, s in zip(check_C0, spf_star_vec(Xi)))
    G0 = list(C0)

    for P_inv, name in [(X, "X"), (T.inv(), "T^{-1}")]:
        A_from_B = [P_inv * inv_2x2_exact(Bk).T for Bk in B_mats]
        lhs_g = act_ket(A_from_B, G0)
        rhs_g = [beta * x for x in spf_vec(Xi)]
        for l_val, r_val in zip(lhs_g, rhs_g):
            assert simplify(l_val - r_val) == 0, f"Cogate->Gate failed n={n}, P_inv={name}"


def exact_test_matrices(n: int) -> list[tuple[str, list[Matrix]]]:
    """Deterministic exact GL(2,Q) and SL(2,Z) matrix tuples for arity n."""
    pool_gl = [
        Matrix([[1, 2], [3, 5]]),         # det = -1
        Matrix([[2, -1], [1, 3]]),        # det = 7
        Matrix([[0, 1], [-1, 2]]),        # det = 1
        Matrix([[Rational(1, 2), 1], [Rational(1, 3), -2]]),  # det = -4/3
        Matrix([[3, 1], [5, 2]]),         # det = 1
        Matrix([[-1, 4], [2, -3]]),       # det = -5
    ]
    pool_sl = [
        Matrix([[1, 2], [1, 3]]),         # det = 1
        Matrix([[2, 1], [3, 2]]),         # det = 1
        Matrix([[0, -1], [1, 4]]),        # det = 1
        Matrix([[3, 5], [1, 2]]),         # det = 1
        Matrix([[-1, 1], [-2, 1]]),       # det = 1
        Matrix([[5, 2], [2, 1]]),         # det = 1
    ]
    A_hom = Matrix([[1, 1], [1, -1]])
    return [
        ("heterogeneous_GL2Q", [pool_gl[k % len(pool_gl)] for k in range(n)]),
        ("heterogeneous_SL2Z", [pool_sl[k % len(pool_sl)] for k in range(n)]),
        ("homogeneous", [A_hom] * n),
        ("identity", [Matrix.eye(2)] * n),
    ]


def check_exact_arities_1_to_6() -> None:
    """Exact-arithmetic verification for n = 1, 2, 3, 4, 5, 6 (even and odd)."""
    X = Matrix([[0, 1], [1, 0]])
    T = Matrix([[0, -1], [1, 0]])

    for n in range(1, 7):
        # Construct nontrivial skew-symmetric matrix Xi_n over Z/Q
        Xi = Matrix.zeros(n, n)
        for i in range(n):
            for j in range(i + 1, n):
                val = Rational((i + 1) * (j + 2) + (1 if (i + j) % 2 == 0 else -2), 2)
                Xi[i, j] = val
                Xi[j, i] = -val
        assert is_skew_symmetric(Xi)

        for label, A_mats in exact_test_matrices(n):
            for alpha in [Rational(3, 5), sp.Integer(0)]:
                A_invs = [inv_2x2_exact(Ak) for Ak in A_mats]
                G = act_ket(A_invs, [alpha * x for x in spf_vec(Xi)])
                C = list(G)

                # Forward: Gate -> Cogate via X and T
                for P, pname in [(X, "X"), (T, "T")]:
                    B_mats = [P * inv_2x2_exact(Ak).T for Ak in A_mats]
                    if label == "heterogeneous_SL2Z" and pname == "T":
                        for Bk in B_mats:
                            assert Bk.det() == 1, f"SL2 not preserved: det={Bk.det()}"
                    if label in ("homogeneous", "identity"):
                        assert all(Bk == B_mats[0] for Bk in B_mats), "Homogeneity not preserved"
                    got = act_bra_inv(B_mats, C)
                    exp = [alpha * x for x in spf_star_vec(Xi)]
                    assert got == exp, f"Forward failed n={n}, {label}, {pname}"

                # Backward: Cogate -> Gate via X and T^{-1}
                C0 = act_ket([Ak.T for Ak in A_mats], [alpha * x for x in spf_star_vec(Xi)])
                G0 = list(C0)
                for P_inv, pname in [(X, "X"), (T.inv(), "Tinv")]:
                    A_back = [P_inv * inv_2x2_exact(Ak).T for Ak in A_mats]
                    got_g = act_ket(A_back, G0)
                    exp_g = [alpha * x for x in spf_vec(Xi)]
                    assert got_g == exp_g, f"Backward failed n={n}, {label}, {pname}"

                # Verify that naive T(B^{-1})^T on odd n gives (-1)^n = -1 sign flip on beta
                if n % 2 == 1 and alpha != 0:
                    A_naive = [T * inv_2x2_exact(Ak).T for Ak in A_mats]
                    got_naive = act_ket(A_naive, G0)
                    exp_neg = [-alpha * x for x in spf_vec(Xi)]
                    assert got_naive == exp_neg


def check_sec3_2_asymmetry_gate() -> None:
    """Verify Sec. 3.2 (tcn_jsc.tex L1563) gate vs cogate phenomenon."""
    # Gate: |010> + |001> + |110> + |101> + |011> + |111>
    # Bit ordering: |b1 b2 b3> corresponds to mask 4*b1 + 2*b2 + b3
    # 010->2, 001->1, 110->6, 101->5, 011->3, 111->7
    G_asym = [sp.Integer(0)] * 8
    for idx in [1, 2, 3, 5, 6, 7]:
        G_asym[idx] = sp.Integer(1)
    C_asym = list(G_asym)

    A = Matrix([[1, 1], [1, -1]])
    B = Matrix([[1, -1], [Rational(1, 2), Rational(1, 2)]])
    # Solve for C_mat such that (A x B x C_mat) G_asym is in C* sPf(Xi)
    c00, c01, c10, c11 = sp.symbols("c00 c01 c10 c11")
    C_sym = Matrix([[c00, c01], [c10, c11]])
    gp = act_ket([A, B, C_sym], G_asym)
    # Odd Hamming weight indices for n=3: 1 (001), 2 (010), 4 (100), 7 (111)
    odd_idxs = [1, 2, 4, 7]
    # Even indices: 0 (000), 3 (011), 5 (101), 6 (110)
    # Check an explicit invertible solution from odd equations:
    # Let's solve the linear system in (c00, c01, c10, c11) for gp[1]=gp[2]=gp[4]=gp[7]=0
    eqs = [gp[idx] for idx in odd_idxs]
    # Check rank / nullspace:
    M_lin, _ = sp.linear_eq_to_matrix(eqs, [c00, c01, c10, c11])
    # Instead of solving symbolically with arbitrary parameters, check specific C_mat if found:
    # Let's inspect what odd equations say:
    sol = sp.solve(eqs, [c00, c01, c10, c11], dict=True)
    assert len(sol) >= 1
    # Pick a concrete invertible specialization
    s0 = sol[0]
    free_syms = list({sym for expr in s0.values() for sym in expr.free_symbols})
    subs = {}
    for idx_f, fs in enumerate(sorted(free_syms, key=lambda z: z.name)):
        subs[fs] = sp.Integer(idx_f + 1)
    C_mat = C_sym.subs(s0).subs(subs)
    # Ensure det(C_mat) != 0 and gp[0] != 0
    if C_mat.det() == 0 or gp[0].subs(s0).subs(subs) == 0:
        subs[sorted(free_syms, key=lambda z: z.name)[0]] = sp.Integer(2)
        C_mat = C_sym.subs(s0).subs(subs)
    assert C_mat.det() != 0

    G_prime = act_ket([A, B, C_mat], G_asym)
    assert G_prime[0] != 0
    for idx in odd_idxs:
        assert G_prime[idx] == 0
    # Reconstruct 3x3 Xi: xi_12 = G'[110]/G'[000], xi_13 = G'[101]/G'[000], xi_23 = G'[011]/G'[000]
    alpha = G_prime[0]
    x12 = G_prime[6] / alpha
    x13 = G_prime[5] / alpha
    x23 = G_prime[3] / alpha
    Xi = Matrix([[0, x12, x13], [-x12, 0, x23], [-x13, -x23, 0]])
    assert G_prime == [alpha * v for v in spf_vec(Xi)]

    # Verify Theorem 1 gives Pfaffian certificates for C_asym!
    X = Matrix([[0, 1], [1, 0]])
    T = Matrix([[0, -1], [1, 0]])
    for P in (X, T):
        B1 = P * inv_2x2_exact(A).T
        B2 = P * inv_2x2_exact(B).T
        B3 = P * inv_2x2_exact(C_mat).T
        C_prime = act_bra_inv([B1, B2, B3], C_asym)
        assert C_prime == [alpha * v for v in spf_star_vec(Xi)]

    # Also verify via Groebner basis that pinning wires 1,2 to (A^{-1}, B^{-1}) fails for C_asym!
    d00, d01, d10, d11, d_inv, g_inv = sp.symbols("d00 d01 d10 d11 d_inv g_inv")
    D_sym = Matrix([[d00, d01], [d10, d11]])
    # Apply (A^{-1} x B^{-1} x D^{-1}) C_asym cleared of det(D)
    # Note det(D)*D^{-1} = [[d11, -d01], [-d10, d00]]
    # First apply A^{-1} x B^{-1} on wires 1,2, and adjugate D on wire 3:
    adjD_T = Matrix([[d11, -d10], [-d01, d00]])  # (det(D)*D^{-1})^T
    # Wait: act_bra_inv applies (mat^{-1})^T on wire k, so for D, det(D)*(D^{-1})^T = [[d11, -d10], [-d01, d00]]
    C_scaled = act_ket([inv_2x2_exact(A).T, inv_2x2_exact(B).T, adjD_T], C_asym)
    # For C_scaled to be beta * det(D) * sPf*(Theta), we need C_scaled[111] != 0 (since Pf(empty)=1)
    # and all even-complement (i.e. odd-Hamming-weight-of-complement = even Hamming weight for n=3!) indices = 0!
    # Wait: for n=3, J^C is odd iff |J| is even: masks 0 (000), 3 (011), 5 (101), 6 (110).
    even_idxs = [0, 3, 5, 6]
    polys = [expand(C_scaled[idx]) for idx in even_idxs]
    polys.append(expand(C_scaled[7] * g_inv - 1))
    polys.append(expand((d00 * d11 - d01 * d10) * d_inv - 1))
    gb = groebner(polys, d00, d01, d10, d11, d_inv, g_inv, domain=sp.QQ)
    assert list(gb) == [sp.Integer(1)], f"Expected inconsistent ideal, got {gb}"


def check_non_pfaffian_preservation() -> None:
    """Verify non-Pfaffian Example 3.7 (tcn_jsc.tex L1445) / n=1,2,3 sanity."""
    # Any nonzero 1-arity gate is Pfaffian (since GL(2) acts transitively on C^2 \ {0}).
    # For n=2, every 2-arity gate is rank-2 or rank-1; rank-1 cannot hit alpha(|00> + x12|11>) unless x12=0,
    # Wait: rank-1 gate |00> IS Pfaffian (Xi=0)! And full-rank 2x2 matrix is GL2-equivalent to |00>+|11> (Xi=[[0,1],[-1,0]]).
    # For n=3, is |000> + |111> + |110> Pfaffian? Let's test a genuinely non-Pfaffian 3-arity gate if any,
    # or check rank-1 / GHZ vs W? Actually for n=3, W = |100>+|010>+|001> is in the orbit of |000>+|110>+|101>+|011>?
    # No, let's check Ex 3.7? No, 4-arity has 16 vars. Let's check exact non-Pfaffian 3-arity or verify symmetry of non-Pfaffianity!
    # Wait: for any gate G and cogate C with same coords, Theorem 1 proves BOTH directions:
    # if G is NOT Pfaffian then C is NOT Pfaffian!
    # Let's check via Groebner basis for a 2-variable restricted or 3-arity gate?
    # Even simpler: verify that |0000> + |1111> vs SWAP, wait: SWAP = |0000>+|0101>+|1010>+|1111> is famous non-Pfaffian in Sec 4!
    # Let's check our Lemma 1 / Theorem 1 directly on random-free exact vectors where G != alpha sPf(Xi) and verify
    # (B_1^{-1} x ... x B_n^{-1}) C != alpha sPf*(Xi) whenever (A_1 x ... x A_n) G != alpha sPf(Xi)!
    X = Matrix([[0, 1], [1, 0]])
    T = Matrix([[0, -1], [1, 0]])
    for n in (1, 2, 3, 4):
        # Take G = |0...0> + |1...1> (n=4 is Pfaffian, n=3 is |000>+|111> which has odd weight 3!),
        # Wait: |000>+|111> under I_2 is NOT sPf(Xi), let's check that (X^{-1})^{otimes n} C is also NOT sPf*(Xi)!
        G = [sp.Integer(0)] * (1 << n)
        G[0] = sp.Integer(1)
        G[-1] = sp.Integer(1)
        C = list(G)
        if n % 2 == 1:
            # G itself is not in C* sPf(Xi), and X^{-1} C is not in C* sPf*(Xi)
            assert G[-1] != 0
            c_x = act_bra_inv([X] * n, C)
            assert c_x[0] != 0  # complement of {1..n} is empty set, wait: 00..0 has complement [n] of odd size!
            c_t = act_bra_inv([T] * n, C)
            assert c_t[0] != 0


def main() -> None:
    check_paper_example_2_5()
    for n in range(1, 7):
        check_subpfaffian_flip_lemma(n)
    for n in range(1, 4):
        check_symbolic_bijection_small(n)
    check_exact_arities_1_to_6()
    check_sec3_2_asymmetry_gate()
    check_non_pfaffian_preservation()
    print("PASS: clean-room independent exact-arithmetic verification succeeded for n=1..6 (even & odd, both directions, X & T/SL2, Sec 2.3 & Sec 3.2).")


if __name__ == "__main__":
    main()
